/* Learner accounts, browser side. The server half is worker/learner.js.

   An account is optional. Everything still lives in this browser's localStorage
   first (the notebook, src/lib/notebook.ts, and progress, src/lib/progress.ts);
   signing in only copies it to the server and back so the learner's devices agree.

   Sync: syncNow() sends this device's notebook and progress, the server merges them
   with what it holds (rules in learner-merge.mjs), sends the merged state back, and
   that is merged into this device. One request does pull, merge and push.
   Auto-sync, when signed in: once on page load (at most every 5 minutes), and 5 s
   after the notebook or progress changes.

   Whether to try at all comes from a readable cookie, bp_signed_in=1, that the server
   sets beside the real (HttpOnly) session cookie. It holds no secret. Signed-out
   visitors therefore make no account requests at all. */

import { startRegistration, startAuthentication } from '@simplewebauthn/browser';
import { loadNotebook, mergeItems, NOTEBOOK_KEY, NOTEBOOK_EVENT } from './notebook';
import { load as loadProgress, STORAGE_KEY as PROGRESS_KEY, CHANGE_EVENT as PROGRESS_EVENT, type Progress } from './progress';
import { mergeProgress, sameJson } from './learner-merge.mjs';
import { isRole, type Role } from './prefs';
import { switchAccount, hasSetAside, clearAside } from './set-aside.mjs';

const CACHE_KEY = 'biochempedia:learner:v1';
export const LEARNER_EVENT = 'bp-learner';
const AUTO_MS = 5 * 60 * 1000;
const DEBOUNCE_MS = 5000;
const MAX_BYTES = 1024 * 1024;

export interface Me {
  signedIn: boolean;
  googleAvailable?: boolean;
  name?: string;
  email?: string;
  methods?: ('google' | 'passkey')[];
  passkeys?: number;
  created?: number;
  lastSynced?: number | null;
  /** Present (true) only once the server keeps roles; until then the account page asks nothing. */
  roleSupported?: boolean;
  /** The learner's own optional answer: student, parent or teacher. null when not given. */
  role?: Role | null;
}

/** `acct` is the server's non-secret tag for the account this device's notebook and progress were last synced with. */
interface Cache { name?: string; lastSync?: number; acct?: string; asideFull?: boolean }

function readCache(): Cache {
  try { return JSON.parse(window.localStorage.getItem(CACHE_KEY) || '{}') || {}; } catch { return {}; }
}
function writeCache(c: Cache | null) {
  try {
    if (c) window.localStorage.setItem(CACHE_KEY, JSON.stringify(c));
    else window.localStorage.removeItem(CACHE_KEY);
  } catch { /* storage blocked */ }
  window.dispatchEvent(new CustomEvent(LEARNER_EVENT));
}

/** True when the server said this browser is signed in (no request needed). */
export function signedInHint(): boolean {
  try { return /(?:^|;\s*)bp_signed_in=1(?:;|$)/.test(document.cookie); } catch { return false; }
}

/** The name to show in the header, from the last /me answer on this device. */
export const cachedName = (): string | undefined => readCache().name;
export const lastSyncAt = (): number | undefined => readCache().lastSync;
/** What the person is told when another account's notes could not be set aside (storage full or blocked). */
export const SET_ASIDE_FAILED = 'This browser holds notes from another account, and there was no room to set them aside. Nothing was synced. To keep the two apart, sign out with “Also remove my notes and progress from this device” ticked, then sign in again.';
/** True while the last sync stopped for that reason. */
export const setAsideFailed = (): boolean => readCache().asideFull === true;
/** True when notes from another account are set aside on this browser (the account page says so in one sentence). */
export function otherAccountsNotesHere(): boolean {
  try { return hasSetAside(window.localStorage, readCache().acct ?? ''); } catch { return false; }
}

async function api(path: string, init: RequestInit = {}): Promise<{ status: number; data: any }> {
  const res = await fetch(`/api/learner${path}`, {
    credentials: 'same-origin',
    ...init,
    headers: { ...(init.body ? { 'Content-Type': 'application/json' } : {}), ...(init.headers || {}) },
  });
  let data: any = null;
  try { data = await res.json(); } catch { /* not JSON */ }
  return { status: res.status, data };
}
const post = (path: string, body: unknown = {}) => api(path, { method: 'POST', body: JSON.stringify(body) });

export async function getMe(): Promise<Me> {
  try {
    const { status, data } = await api('/me');
    if (status !== 200 || !data) return { signedIn: false, googleAvailable: false };
    if (data.signedIn) writeCache({ ...readCache(), name: data.name });
    else if (readCache().name) writeCache(null);
    return data as Me;
  } catch {
    return { signedIn: false, googleAvailable: false };
  }
}

// ---- sync --------------------------------------------------------------------------
let applying = false;   // true while we write merged data, so our own events don't re-trigger a sync
let inFlight: Promise<SyncResult> | null = null;

export type SyncResult = { ok: true; at: number; changed: boolean } | { ok: false; status: number; error: string };

function writeProgress(p: Progress) {
  try { window.localStorage.setItem(PROGRESS_KEY, JSON.stringify(p)); } catch { return; }
  window.dispatchEvent(new CustomEvent(PROGRESS_EVENT));
}

export function syncNow(): Promise<SyncResult> {
  if (inFlight) return inFlight;
  inFlight = (async (): Promise<SyncResult> => {
    const localItems = loadNotebook().items;
    const localProgress = loadProgress();
    const known = readCache().acct;
    const body = JSON.stringify({ notebook: { items: localItems }, progress: localProgress, ...(known ? { acct: known } : {}) });
    if (body.length > MAX_BYTES) return { ok: false, status: 413, error: 'Your notebook is too big to sync (over 1 MB).' };
    let r;
    try { r = await api('/sync', { method: 'PUT', body }); } catch { return { ok: false, status: 0, error: 'No connection. Your work is saved on this device.' }; }
    if (r.status === 401) { writeCache(null); return { ok: false, status: 401, error: 'Not signed in.' }; }
    if (r.status === 409 && r.data?.accountChanged && typeof r.data.acct === 'string') {
      // A different account is signed in than the one this device's notes and progress belong to.
      // The server merged nothing. Nothing is deleted here either: the outgoing account's notebook
      // and progress are MOVED to a set-aside entry under its tag (src/lib/set-aside.mjs) and come
      // back when that account signs in on this browser again. The calendar and the preferences are
      // the device's own and are not touched. If the copy cannot be set aside, we stop: no sync.
      let moved = false;
      applying = true;
      try { moved = switchAccount(window.localStorage, known || 'unknown', r.data.acct, [NOTEBOOK_KEY, PROGRESS_KEY]); } catch { moved = false; } finally { applying = false; }
      if (!moved) {
        // Remembered, so the account page and the header can say so after an automatic sync too.
        if (!readCache().asideFull) writeCache({ ...readCache(), asideFull: true });
        return { ok: false, status: 409, error: SET_ASIDE_FAILED };
      }
      window.dispatchEvent(new CustomEvent(NOTEBOOK_EVENT));
      window.dispatchEvent(new CustomEvent(PROGRESS_EVENT));
      writeCache({ ...readCache(), acct: r.data.acct, asideFull: false });   // the name shown stays; only the tag changes
      // Sync again as this account, with its own copy if one was set aside here earlier.
      try { r = await api('/sync', { method: 'PUT', body: JSON.stringify({ notebook: { items: loadNotebook().items }, progress: loadProgress(), acct: r.data.acct }) }); } catch { return { ok: false, status: 0, error: 'No connection.' }; }
    }
    if (r.status !== 200 || !r.data) return { ok: false, status: r.status, error: r.data?.error || 'Sync failed. Your work is saved on this device.' };

    // Merge the server's merged state into this device (another device may have added things).
    let changed = false;
    applying = true;
    try {
      changed = mergeItems(r.data.notebook?.items) || changed;
      const merged = mergeProgress(r.data.progress, loadProgress());   // this device's path/last win
      if (!sameJson(merged, loadProgress())) { writeProgress(merged as Progress); changed = true; }
    } finally { applying = false; }
    const at = Date.now();
    writeCache({ ...readCache(), lastSync: at, ...(typeof r.data.acct === 'string' ? { acct: r.data.acct } : {}) });
    return { ok: true, at, changed };
  })();
  inFlight.finally(() => { inFlight = null; });
  return inFlight;
}

let started = false;
/** Called once per page by the header. Does nothing when signed out. */
export function startAutoSync() {
  if (started || !signedInHint()) return;
  started = true;
  if (!cachedName()) getMe();
  const last = lastSyncAt() ?? 0;
  if (Date.now() - last > AUTO_MS) syncNow();
  let timer: number | undefined;
  const soon = () => {
    if (applying || !signedInHint()) return;
    window.clearTimeout(timer);
    timer = window.setTimeout(() => { syncNow(); }, DEBOUNCE_MS);
  };
  window.addEventListener(NOTEBOOK_EVENT, soon);
  window.addEventListener(PROGRESS_EVENT, soon);
}

// ---- sign-in ------------------------------------------------------------------------
export type Outcome = { ok: true; name?: string } | { ok: false; error: string };

function passkeyError(e: unknown): string {
  const name = (e as { name?: string })?.name;
  if (name === 'NotAllowedError' || name === 'AbortError') return 'Canceled, or the passkey prompt timed out.';
  if (name === 'InvalidStateError') return 'This device already has a passkey for this account.';
  if (name === 'NotSupportedError') return 'This browser cannot use passkeys.';
  return 'The passkey did not work. Please try again.';
}

export const passkeysSupported = () => typeof window !== 'undefined' && typeof window.PublicKeyCredential === 'function';

/** Make a passkey. Signed out: creates a new account with `displayName` (and the optional role). Signed in: adds one. */
export async function registerPasskey(displayName?: string, age13?: boolean, role?: Role | null): Promise<Outcome> {
  const o = await post('/passkey/register/options', { displayName, age13, ...(role ? { role } : {}) });
  if (o.status !== 200) return { ok: false, error: o.data?.error || 'Could not start. Please try again.' };
  let response;
  try { response = await startRegistration({ optionsJSON: o.data.options }); } catch (e) { return { ok: false, error: passkeyError(e) }; }
  const v = await post('/passkey/register/verify', { response });
  if (v.status !== 200) return { ok: false, error: v.data?.error || 'The passkey could not be saved.' };
  writeCache({ ...readCache(), name: v.data.name });
  return { ok: true, name: v.data.name };
}

export async function signInWithPasskey(): Promise<Outcome> {
  const o = await post('/passkey/login/options');
  if (o.status !== 200) return { ok: false, error: o.data?.error || 'Could not start. Please try again.' };
  let response;
  try { response = await startAuthentication({ optionsJSON: o.data.options }); } catch (e) { return { ok: false, error: passkeyError(e) }; }
  const v = await post('/passkey/login/verify', { response });
  if (v.status !== 200) return { ok: false, error: v.data?.error || 'Sign-in failed.' };
  writeCache({ name: v.data.name, ...(readCache().acct ? { acct: readCache().acct } : {}) });   // keep the tag of the account this device's data belongs to
  return { ok: true, name: v.data.name };
}

/** Where "Sign in with Google" goes. `link` is only for the signed-in account page's "Link Google" button:
 *  without it the server signs in AS the Google account and never attaches it to whoever is signed in here. */
export const googleStartUrl = (ret = '/account/', age13 = false, link = false) =>
  `/api/learner/google/start?${new URLSearchParams({ return: ret, ...(age13 ? { age: '1' } : {}), ...(link ? { link: '1' } : {}) })}`;

export const EXPORT_URL = '/api/learner/export';

// ---- role: the one optional question (student, parent or teacher) --------------------------
/** Set, change or clear (null) the signed-in learner's role. */
export async function setRole(role: Role | null): Promise<Outcome> {
  try {
    const r = await api('/role', { method: 'PUT', body: JSON.stringify({ role }) });
    if (r.status !== 200) return { ok: false, error: r.data?.error || 'Could not save that. Please try again.' };
  } catch { return { ok: false, error: 'No connection. Please try again.' }; }
  return { ok: true };
}
/* The account's role lives on the server and nowhere else. It is NOT copied into this device's
   preferences (src/lib/prefs.ts): those are set only by the visitor's own choice on the page that
   shows them, and clearing or deleting the account's answer leaves nothing behind in the browser. */

/* Sign-in with Google leaves the page and comes back. A role chosen before leaving waits here, in
   this tab only, and is sent once the learner is signed in. It is never put in a web address. */
const PENDING_ROLE = 'stemhop:role-pending';
const PENDING_MS = 10 * 60 * 1000;   // as long as a sign-in may take (worker/learner.js FLOW_MS)
export function holdRole(role: Role | null): void {
  try {
    if (role) window.sessionStorage.setItem(PENDING_ROLE, `${role}|${Date.now()}`);
    else window.sessionStorage.removeItem(PENDING_ROLE);
  } catch { /* storage blocked: the account page will offer the question again */ }
}
/** The role held for this tab's sign-in, once. Older than ten minutes, it is dropped: on a shared
 *  computer it must not land on the next person's account. */
export function takeHeldRole(): Role | null {
  try {
    const [r, at] = (window.sessionStorage.getItem(PENDING_ROLE) || '').split('|');
    window.sessionStorage.removeItem(PENDING_ROLE);
    return isRole(r) && Date.now() - Number(at) < PENDING_MS ? r : null;
  } catch { return null; }
}

import { clearCalendar } from './calendar/store';
import { clearPrefs } from './prefs';
import { clearDiagnostic } from './mcat-diagnostic';

/** Remove this device's own copy of the notebook and progress, anything set aside for another account, the calendar's plans, the MCAT diagnostic result, and the saved role. */
function clearDevice() {
  try { window.localStorage.removeItem(NOTEBOOK_KEY); window.localStorage.removeItem(PROGRESS_KEY); } catch { /* blocked */ }
  try { clearAside(window.localStorage); } catch { /* blocked */ }   // and any other account's notes set aside here
  clearCalendar();
  clearDiagnostic();
  clearPrefs();
  window.dispatchEvent(new CustomEvent(NOTEBOOK_EVENT));
  window.dispatchEvent(new CustomEvent(PROGRESS_EVENT));
}

export async function signOut(clearThisDevice = false): Promise<void> {
  try { await post('/logout'); } catch { /* offline: the cookie stays until next time */ }
  writeCache(null);
  if (clearThisDevice) clearDevice();
}

export async function deleteAccount(confirm: string): Promise<Outcome> {
  const r = await post('/delete', { confirm });
  if (r.status !== 200) return { ok: false, error: r.data?.error || 'Could not delete. Please try again.' };
  writeCache(null);
  try { clearAside(window.localStorage); } catch { /* blocked */ }   // nothing set aside outlives a deleted account on this device
  return { ok: true };
}
