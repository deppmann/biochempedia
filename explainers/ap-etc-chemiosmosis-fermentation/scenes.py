"""Chapter 1: The Dam and the Turbine (AP Biology, electron transport chain and chemiosmosis).

One world carried through the film: an edge-on strip of inner membrane, intermembrane space above, matrix below
(see CHAPTERS.md for the colour map). The `World` class below holds ALL of that world's state in base coordinates
(band x -6.3..4.8, y 0); `P()` maps base coordinates to the screen, so the same world can be drawn full size,
shrunk above a chart (s12-s15), squeezed into the left half (s16) or mirrored (the thylakoid) without rebuilding.

Everything on the strip is a schematic: the proton counts, the electron staircase, the gauges and every cartoon.
Nothing is a molecular structure; the chain is four unlabelled GREEN blocks (CED: never named or numbered).
The only data are the lesson's hypothetical oxygen-use table (10, 50, 12, 90, 1), drawn as bars and labelled so.
"""
import math
import random
from bp_style import *

ORANGE = "#F2A154"   # oxygen, oxygen-use bars (same hex as oxidative-phosphorylation/scenes.py)
PURPLE = "#B58CD9"   # NADH / FADH2 donors

# ---- base geometry of the membrane world -------------------------------------------------------------
BAND_X = (-6.3, 4.8)
BX = [-5.0, -3.9, -2.8, -1.7]          # four unlabelled carrier blocks, left to right
BY = [0.45, 0.15, -0.15, -0.45]        # each block a little lower: the electron staircase
BWID, BHT = 0.95, 1.25
SXB = 2.4                              # ATP synthase x (stem in the band, head hangs into the matrix)
HEAD_Y = -1.15
OXP = (-0.9, -2.1)                    # oxygen chip, matrix side
GX = 5.8                               # proton gauge x
XL, XR = -6.0, 4.6                     # wandering region for protons
ENTRY = (-6.1, -1.3)
VALS = (10, 50, 12, 90, 1)             # the lesson's hypothetical oxygen-use table


def tag(txt, x, y, size=28, color=TEXT, fill=0.9):
    """A label with a dark backing so drifting dots never make it hard to read."""
    t = T(txt, size, color)
    bg = RoundedRectangle(corner_radius=0.1, width=t.width + 0.3, height=t.height + 0.2, stroke_width=0,
                          fill_color=BG, fill_opacity=fill).move_to(t)
    g = VGroup(bg, t).move_to([x, y, 0])
    g.set_z_index(20)
    return g


class World:
    """The membrane strip: band, carrier blocks, ATP synthase, oxygen chip, proton gauge, wandering protons,
    hopping electrons. Updated every frame by one updater, so the strip is alive whenever time passes."""

    def __init__(s, sc, xs=1.0, xo=0.0, ys=1.0, yo=0.0, ntop=22, nbot=22, seed=1, blocks=1.0, synth=0.0, ox=0.0,
                 gauge=False, ytop=2.9, alpha=1.0, chans=(0.6, 3.9), pump_blocks=(0, 1, 2), dots=True):
        s.sc, s.xs, s.xo, s.ys, s.yo = sc, xs, xo, ys, yo
        s.rng = random.Random(seed)
        s.t = 0.0
        s.bf, s.sf, s.of, s.cf, s.alpha = blocks, synth, ox, 0.0, alpha
        s.ytop = ytop
        s.pump_on, s.e_rate, s.flow = False, 0.0, 1.0
        s.synth_open, s.atp_on, s.sink = False, False, "fade"
        s.floor, s.k_syn, s.k_mem, s.k_ch = 4, 0.12, 0.012, 0.0
        s.heat, s.hold, s.max_atp_every = False, False, 4
        s.show_water = True
        s.pump_blocks, s.chan_x = pump_blocks, list(chans)
        s.ramps, s.fxs, s.pending, s.queue = {}, [], [], []
        s.occ = [None] * 4
        s.es, s.dots = [], []
        s.acc_e = s.acc_syn = s.acc_mem = s.acc_ch = 0.0
        s.transits = s.o2n = 0
        s.lbl_busy = False
        s.label_water = True
        s._key, s._alpha_set = None, None
        s.sh = []
        rs = max(0.5, min(abs(xs), ys)) ** 0.6
        s.rs0 = rs

        def U(color, fo, sw=3):
            return RoundedRectangle(width=1, height=1, corner_radius=0.15, stroke_color=color, stroke_width=sw,
                                    fill_color=color, fill_opacity=fo)
        band = U(GREY, 0.55)
        s.sh.append((band, (BAND_X[0] + BAND_X[1]) / 2, 0, BAND_X[1] - BAND_X[0], 0.7, None, -3, 0.55))
        for i in range(4):
            m = U(GREEN, 0.5)
            s.sh.append((m, BX[i], BY[i], BWID, BHT, "bf", -2, 0.5))
        s.sh.append((U(TEAL, 0.35), SXB, 0.0, 1.0, 1.1, "sf", -2, 0.35))
        slit = Rectangle(width=1, height=1, stroke_width=0, fill_color=BG, fill_opacity=1)
        s.sh.append((slit, SXB, 0.0, 0.22, 1.1, "sf", -1, 1.0))
        head = Circle(radius=0.5, stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.45)
        s.sh.append((head, SXB, HEAD_Y, 1.2, 1.2, "sf", -2, 0.45))
        s.sh.append((Circle(radius=0.5, stroke_color=ORANGE, stroke_width=3, fill_color=ORANGE, fill_opacity=0.4),
                     OXP[0], OXP[1], 0.9, 0.9, "of", -2, 0.4))
        for cx in s.chan_x:
            m = U(RED, 0.8)
            s.sh.append((m, cx, 0.0, 0.4, 0.8, "cf", -1, 0.8))
        s.mobs = [e[0] for e in s.sh]
        for e in s.sh:
            e[0].set_z_index(e[6])
        s.gbar = None
        if gauge:
            s.gbar = [Rectangle(width=0.5, height=0.1, stroke_width=0, fill_color=BLUE, fill_opacity=0.9),
                      Rectangle(width=0.5, height=0.1, stroke_width=0, fill_color=BLUE, fill_opacity=0.9)]
            s.mobs += s.gbar
        s.root = Mobject()
        s.root.set_z_index(-100)   # lowest z: Manim caches mobjects that sort before the first updater as static
        s.root.add_updater(lambda m, dt: s.step(dt))
        sc.add(s.root, *s.mobs)   # root first: Manim caches anything added before an updater as static
        if dots:
            for reg, n in (("top", ntop), ("bot", nbot)):
                for _ in range(n):
                    s._new_dot(reg)
        s.place(force=True)

    # ---- geometry ------------------------------------------------------------------------------------
    def P(s, x, y):
        return np.array([s.xo + s.xs * x, s.yo + s.ys * y, 0.0])

    def rs(s):
        return max(0.5, min(abs(s.xs), s.ys)) ** 0.6

    def place(s, force=False):
        counts = (len([d for d in s.dots if d['reg'] == 'top' and not d['route']]),
                  len([d for d in s.dots if d['reg'] == 'bot' and not d['route']])) if s.gbar else (0, 0)
        key = (round(s.xs, 3), round(s.xo, 3), round(s.ys, 3), round(s.yo, 3), round(s.bf, 3), round(s.sf, 3),
               round(s.of, 3), round(s.cf, 3), counts)
        if key == s._key and not force:
            return
        s._key = key
        for m, cx, cy, w, h, fk, z, fo in s.sh:
            f = getattr(s, fk) if fk else 1.0
            if fk == "bf":
                ww, hh = w, h * f
            elif fk:
                ww, hh = w * f, h * f
            else:
                ww, hh = w, h
            m.stretch_to_fit_width(max(abs(s.xs) * ww, 0.012))
            m.stretch_to_fit_height(max(s.ys * hh, 0.012))
            m.move_to(s.P(cx, cy))
            if fk and f < 0.04:
                m.set_opacity(0)
            else:
                m.set_fill(opacity=fo)
                m.set_stroke(opacity=1)
        if s.gbar:
            for k, (bar, n, sgn) in enumerate(((s.gbar[0], counts[0], 1), (s.gbar[1], counts[1], -1))):
                h = max(0.02, 0.058 * n * s.ys)
                bar.stretch_to_fit_height(h)
                bar.move_to(s.P(GX, 0.35 * sgn) + np.array([0, sgn * h / 2, 0]))

    # ---- creation of dots ------------------------------------------------------------------------------
    def _new_dot(s, reg, x=None, y=None):
        r = 0.125 * s.rs()
        m = Dot(radius=r, color=BLUE)
        m.set_z_index(2)
        if x is None:
            x = s.rng.uniform(XL, XR)
        if y is None:
            y = s.rng.uniform(0.9, s.ytop) if reg == "top" else -s.rng.uniform(0.9, s.ytop)
        d = dict(m=m, x=x, y=y, reg=reg, route=None, vx=0.0, vy=0.0, tt=0.0, sp=2.5, dest=reg, cb=None)
        m.move_to(s.P(x, y))
        if s.alpha < 1:
            m.set_opacity(s.alpha)
        s.sc.add(m)
        s.dots.append(d)
        return d

    def ramp(s, attr, target, dur):
        s.ramps[attr] = (getattr(s, attr), target, s.t, max(dur, 0.01))

    def fx(s, m, dur, fn):
        s.sc.add(m)
        s.fxs.append([m, 0.0, dur, fn])

    def ring(s, x, y, color=YELLOW, r0=0.12, grow=2.2, dur=0.45, w=3):
        c = Circle(radius=r0, stroke_color=color, stroke_width=w, fill_opacity=0).move_to(s.P(x, y))
        c.set_z_index(6)

        def fn(m, u, r0=r0):
            m.set_width(2 * r0 * (1 + grow * u) * max(s.rs(), 0.6))
            m.set_stroke(opacity=1 - u)
        s.fx(c, dur, fn)

    # ---- state counts -------------------------------------------------------------------------------
    def stationary(s, reg):
        return [d for d in s.dots if d['reg'] == reg and not d['route']]

    def ntop(s):
        return len(s.stationary("top"))

    def nbot(s):
        return len(s.stationary("bot"))

    # ---- movements -----------------------------------------------------------------------------------
    def send(s, d, route, dest, sp=3.0, cb=None):
        d['route'], d['dest'], d['sp'], d['cb'] = list(route), dest, sp, cb
        d['m'].set_z_index(5)

    def _nearest(s, reg, x, k=3):
        c = s.stationary(reg)
        if not c:
            return None
        c.sort(key=lambda d: abs(d['x'] - x))
        return s.rng.choice(c[:k])

    def pump(s, i):
        if not s.pump_on or s.nbot() <= s.floor:
            return
        d = s._nearest("bot", BX[i])
        if d is None:
            return
        bx, by = BX[i], BY[i]
        s.send(d, [(bx, by - BHT / 2 - 0.1), (bx, by + BHT / 2 + 0.12)], "top", 3.2)
        s.ring(bx, by, BLUE, 0.2, 1.6, 0.5)

    def through_synth(s):
        d = s._nearest("top", SXB, 4)
        if d is None:
            return

        def done(d=d):
            s.transits += 1
            s.ring(SXB, HEAD_Y, TEAL, 0.5, 0.6, 0.4, 4)
            if s.atp_on and s.transits % s.max_atp_every == 0:
                s.atp_chip()
        s.send(d, [(SXB, 0.9), (SXB, 0.1), (SXB, -0.6), (SXB, -1.15), (SXB + s.rng.uniform(-0.6, 0.6), -2.0)],
               "bot", 2.8, done)

    def atp_chip(s):
        if s.t - getattr(s, "last_atp", -9.0) < 1.0:   # at most one new chip a second, so chips never stack
            return
        s.last_atp = s.t
        g = chip("ATP", TEAL, 22, 0.1)
        g.set_z_index(7)
        sg = 1 if s.xs > 0 else -1
        s.n_atp = getattr(s, "n_atp", 0) + 1
        yy = (-0.25, 0.2)[s.n_atp % 2] + s.rng.uniform(-0.05, 0.05)
        off = 0.6 + 0.75 / max(abs(s.xs), 0.3)          # clear of the synthase head at any strip scale
        x0, y0, x1, y1 = SXB + sg * off, -2.05 + yy, SXB + sg * (off + 1.0), -2.35 + yy

        def fn(m, u):
            m.move_to(s.P(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u))
            o = 1 - max(0, (u - 0.6) / 0.4)
            m[0].set_fill(opacity=0.16 * o)
            m[0].set_stroke(opacity=o)
            m[1].set_opacity(o)
        s.fx(g, 2.4, fn)

    def mem_leak(s):
        d = s._nearest("top", 0.0, 6)
        if d is None:
            return
        x = s.rng.choice([-0.4, 0.9, 1.1, 3.5, 3.8, 4.2])
        s.send(d, [(x, 0.85), (x, -0.85)], "bot", 1.0)

    def ch_leak(s):
        if not s.chan_x:
            return
        d = s._nearest("top", s.rng.choice(s.chan_x), 4)
        if d is None:
            return
        cx = min(s.chan_x, key=lambda c: abs(c - d['x']))

        def done(cx=cx):
            if s.heat:
                s.heat_puff(cx)
        s.send(d, [(cx, 0.9), (cx, -0.9)], "bot", 3.0, done)

    def heat_puff(s, cx):
        m = Circle(radius=0.09 * s.rs(), stroke_width=0, fill_color=RED, fill_opacity=0.9)
        m.set_z_index(6)
        ph = s.rng.uniform(0, 6)

        def fn(mm, u):
            mm.move_to(s.P(cx + 0.22 * math.sin(ph + 9 * u), 0.5 + 1.8 * u))
            mm.set_opacity(1 - u)
        s.fx(m, 1.6, fn)

    def flash_bounce(s):
        for d in s.dots:
            if d['reg'] == 'top' and not d['route'] and d['y'] < 1.3:
                s.ring(d['x'], d['y'], TEXT, 0.1, 2.0, 0.5, 2)

    # ---- electrons ----------------------------------------------------------------------------------
    def node(s, k):
        return (BX[k], BY[k])

    def emit(s, pos=None, node=0):
        pos = pos or ENTRY
        if s.occ[node] is not None:
            s.queue.append((pos, node))
            return False
        m = Dot(radius=0.14 * s.rs(), color=YELLOW)
        m.set_z_index(8)
        e = dict(m=m, x=pos[0], y=pos[1], k=-1, nk=node, st="move", dw=0.0, tx=BX[node], ty=BY[node], sp=4.0)
        s.occ[node] = e
        m.move_to(s.P(e['x'], e['y']))
        s.sc.add(m)
        s.es.append(e)
        return True

    def fill_chain(s):
        for k in range(4):
            if s.occ[k] is None:
                m = Dot(radius=0.14 * s.rs(), color=YELLOW)
                m.set_z_index(8)
                e = dict(m=m, x=BX[k], y=BY[k], k=k, nk=k, st="sit", dw=0.0, tx=BX[k], ty=BY[k], sp=4.0)
                s.occ[k] = e
                m.move_to(s.P(e['x'], e['y']))
                s.sc.add(m)
                s.es.append(e)

    def _remove_e(s, e):
        s.sc.remove(e['m'])
        s.es.remove(e)

    def _try_advance(s, e):
        k = e['k']
        nk = k + 1
        if nk <= 3:
            if s.occ[nk] is None:
                s.occ[k] = None
                s.occ[nk] = e
                e.update(nk=nk, st="move", tx=BX[nk], ty=BY[nk])
        elif s.sink == "o2":
            if s.of > 0.5:
                s.occ[k] = None
                e.update(nk=4, st="move", tx=OXP[0], ty=OXP[1])
        elif s.sink == "fade":
            s.occ[k] = None
            e.update(nk=9, st="fade", dw=0.0)
        # sink == "hold": stay put

    def _arrive(s, e):
        k = e['nk']
        e['k'] = k
        if k == 4:
            s.ring(OXP[0], OXP[1], ORANGE, 0.35, 0.8, 0.5)
            s._remove_e(e)
            s.o2n += 1
            if s.o2n % 2 == 0:
                s.water()
            return
        e['st'] = "sit"
        e['dw'] = 0.3 / max(s.flow, 0.05)
        s.ring(BX[k], BY[k], YELLOW, 0.25, 1.4, 0.45)
        if k in s.pump_blocks:
            s.pump(k)

    def water(s):
        for _ in range(2):
            d = s._nearest("bot", OXP[0], 6)
            if d is not None:
                def gone(d=d):
                    s.sc.remove(d['m'])
                    s.dots.remove(d)
                    s.pending.append(s.t + 1.5)
                s.send(d, [OXP], "gone", 2.4, gone)
        if not s.show_water:
            return
        g = VGroup(Circle(radius=0.17, stroke_width=0, fill_color=TEXT, fill_opacity=1),
                   Polygon([0, 0.45, 0], [-0.15, 0.1, 0], [0.15, 0.1, 0], stroke_width=0, fill_color=TEXT, fill_opacity=1))
        g.set_z_index(9)
        if s.label_water and not s.lbl_busy:
            lab = T("water", 24, TEXT)
            lab.set_z_index(9)
            g.add(lab.next_to(g, LEFT, buff=0.1))
            s.lbl_busy = True

        def fn(m, u):
            m.move_to(s.P(OXP[0] - 0.6 - 1.3 * u, OXP[1] - 0.3 - 0.45 * u))
            m.set_opacity(1 - max(0, (u - 0.7) / 0.3))
            if u >= 0.999:
                s.lbl_busy = False if s.label_water else s.lbl_busy
        s.fx(g, 2.6, fn)

    # ---- the per-frame update -----------------------------------------------------------------------------
    def step(s, dt):
        dt = min(dt, 0.1)
        if dt <= 0:
            return
        s.t += dt
        for a, (v0, v1, t0, du) in list(s.ramps.items()):
            u = min((s.t - t0) / du, 1.0)
            u = u * u * (3 - 2 * u)
            setattr(s, a, v0 + (v1 - v0) * u)
            if u >= 1.0:
                del s.ramps[a]
        # dots
        for d in list(s.dots):
            if d['route']:
                tx, ty = d['route'][0]
                dx, dy = tx - d['x'], ty - d['y']
                dist = math.hypot(dx, dy)
                st = d['sp'] * dt
                if dist <= st:
                    d['x'], d['y'] = tx, ty
                    d['route'].pop(0)
                    if not d['route']:
                        d['reg'] = d['dest']
                        d['m'].set_z_index(2)
                        if d['cb']:
                            d['cb']()
                else:
                    d['x'] += dx / dist * st
                    d['y'] += dy / dist * st
            else:
                d['tt'] -= dt
                if d['tt'] <= 0:
                    a = s.rng.uniform(0, 2 * math.pi)
                    sp = s.rng.uniform(0.25, 0.7)
                    d['vx'], d['vy'], d['tt'] = math.cos(a) * sp, math.sin(a) * sp, s.rng.uniform(0.6, 1.8)
                d['x'] += d['vx'] * dt
                d['y'] += d['vy'] * dt
                lo, hi = (0.85, s.ytop) if d['reg'] == "top" else (-s.ytop, -0.85)
                if d['x'] < XL or d['x'] > XR:
                    d['x'] = min(max(d['x'], XL), XR)
                    d['vx'] *= -1
                if d['y'] < lo or d['y'] > hi:
                    d['y'] = min(max(d['y'], lo), hi)
                    d['vy'] *= -1
            d['m'].move_to(s.P(d['x'], d['y']))
        if s.alpha != s._alpha_set:
            for d in s.dots:
                d['m'].set_opacity(s.alpha)
            s._alpha_set = s.alpha
        # respawn matrix protons consumed by water
        for t in list(s.pending):
            if s.t >= t:
                s.pending.remove(t)
                s._new_dot("bot")
        # electrons
        if s.e_rate > 0:
            s.acc_e = min(s.acc_e + s.e_rate * dt, 1.5)
            if s.acc_e >= 1 and s.emit():
                s.acc_e -= 1
        if s.queue and not s.hold:
            pos, node = s.queue[0]
            if s.occ[node] is None:
                s.queue.pop(0)
                s.emit(pos, node)
        for e in list(s.es):
            if e['st'] == "move":
                dx, dy = e['tx'] - e['x'], e['ty'] - e['y']
                dist = math.hypot(dx, dy)
                st = e['sp'] * dt
                if dist <= st:
                    e['x'], e['y'] = e['tx'], e['ty']
                    s._arrive(e)
                else:
                    e['x'] += dx / dist * st
                    e['y'] += dy / dist * st
            elif e['st'] == "sit":
                if not s.hold:
                    e['dw'] -= dt
                    if e['dw'] <= 0:
                        s._try_advance(e)
            elif e['st'] == "fade":
                e['dw'] += dt
                e['m'].set_opacity(max(0, 1 - e['dw'] / 0.4))
                if e['dw'] >= 0.4:
                    s._remove_e(e)
                    continue
            if e in s.es:
                e['m'].move_to(s.P(e['x'], e['y']))
        # proton flows
        diff = max(s.ntop() - s.nbot(), 0)
        if s.synth_open and s.sf > 0.5:
            s.acc_syn += s.k_syn * diff * dt
            while s.acc_syn >= 1:
                s.acc_syn -= 1
                s.through_synth()
        s.acc_mem += s.k_mem * diff * dt
        while s.acc_mem >= 1:
            s.acc_mem -= 1
            s.mem_leak()
        if s.k_ch > 0 and s.cf > 0.5:
            s.acc_ch += s.k_ch * diff * dt
            while s.acc_ch >= 1:
                s.acc_ch -= 1
                s.ch_leak()
        # effects
        for f in list(s.fxs):
            f[1] += dt
            u = min(f[1] / f[2], 1.0)
            f[3](f[0], u)
            if u >= 1.0:
                s.sc.remove(f[0])
                s.fxs.remove(f)
        s.place()
        # Manim draws the moving-mobject list captured when a play/wait starts: refresh it so electrons and
        # protons removed mid-call vanish (no frozen strays) and ones added mid-call are drawn at once.
        if getattr(s.sc, "moving_mobjects", None) is not None:
            s.sc.moving_mobjects = list(s.sc.mobjects) + [m for m in s.sc.foreground_mobjects if m not in s.sc.mobjects]


class Drift:
    """Small random-walking dots inside a rectangle (ambient life for scenes without a World)."""

    def __init__(s, sc, n, box, color=GREY, r=0.06, seed=3, opacity=0.8):
        s.rng = random.Random(seed)
        s.box, s.items = box, []
        for _ in range(n):
            m = Dot(radius=r, color=color).set_opacity(opacity)
            x, y = s.rng.uniform(box[0], box[1]), s.rng.uniform(box[2], box[3])
            m.move_to([x, y, 0])
            s.items.append([m, x, y, s.rng.uniform(-.4, .4), s.rng.uniform(-.4, .4)])
        s.root = Mobject()
        s.root.set_z_index(-100)
        s.root.add_updater(lambda m, dt: s.step(dt))
        sc.add(s.root, *[i[0] for i in s.items])

    def step(s, dt):
        dt = min(dt, 0.1)
        for it in s.items:
            if s.rng.random() < dt * 0.8:
                it[3], it[4] = s.rng.uniform(-.5, .5), s.rng.uniform(-.5, .5)
            it[1] += it[3] * dt
            it[2] += it[4] * dt
            if it[1] < s.box[0] or it[1] > s.box[1]:
                it[3] *= -1
                it[1] = min(max(it[1], s.box[0]), s.box[1])
            if it[2] < s.box[2] or it[2] > s.box[3]:
                it[4] *= -1
                it[2] = min(max(it[2], s.box[2]), s.box[3])
            it[0].move_to([it[1], it[2], 0])


class Spoken(SpokenScene):
    def until(self, t):
        rest = t - self.elapsed()
        if rest > 0.02:
            self.wait(rest)

    def grow(self, ch, i, dur=1.0):
        self.play(AnimationGroup(ch.vt[i].animate.set_value(VALS[i]), ch.live.animate.set_value(VALS[i])), run_time=dur)
        n = ch.num(i)
        ch.nums[i] = n
        self.play(FadeIn(n, shift=UP * 0.1), run_time=0.3)


# ---- shared screen-level pieces -----------------------------------------------------------------------------
def region_labels(upper=True, lower=True):
    out = VGroup()
    if upper:
        out.add(tag("intermembrane space", -3.6, 3.4, 30))
    if lower:
        out.add(tag("matrix", -5.35, -3.4, 30))
    return out


def clamp_at(x, y, scale=1.0):
    """A RED bar with an X above it: cyanide at the last handoff, or the synthase blocker."""
    bar = Rectangle(width=0.9 * scale, height=0.16 * scale, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([0, -0.2 * scale, 0])
    x1 = Line([-0.25 * scale, 0.0, 0], [0.25 * scale, 0.5 * scale, 0], color=RED, stroke_width=8 * scale)
    x2 = Line([-0.25 * scale, 0.5 * scale, 0], [0.25 * scale, 0.0, 0], color=RED, stroke_width=8 * scale)
    g = VGroup(bar, x1, x2).move_to([x, y, 0])
    g.set_z_index(15)
    return g


class Chart:
    """The lesson's hypothetical oxygen-use table as five ORANGE bars (values are the lesson's own numbers)."""
    X = [-3.9, -1.7, 0.5, 2.7, 4.9]
    BASE, K = -2.75, 0.024
    NAMES = ["1 fuel", "2 ADP", "3 synthase\nblocker", "4 uncoupler", "5 cyanide"]

    def __init__(s, sc, vals=(0, 0, 0, 0, 0), numbers=None):
        s.sc = sc
        s.vt = [ValueTracker(v) for v in vals]
        s.live = ValueTracker(0)
        s.axes = VGroup(Line([-5.2, s.BASE, 0], [-5.2, s.BASE + 100 * s.K + 0.05, 0], color=GREY, stroke_width=2.5),
                        Line([-5.2, s.BASE, 0], [6.1, s.BASE, 0], color=GREY, stroke_width=2.5))
        for v in (0, 50, 100):
            y = s.BASE + v * s.K
            s.axes.add(Line([-5.3, y, 0], [-5.2, y, 0], color=GREY, stroke_width=2.5),
                       T(str(v), 22, TEXT).move_to([-5.62, y, 0]))
        s.titles = VGroup(T("oxygen use (arbitrary units)", 22, TEXT).move_to([-3.95, 0.5, 0]),
                          T("hypothetical data, from the lesson's table", 22, TEXT).move_to([3.4, 0.5, 0]))
        s.names = VGroup(*[T(n, 22, TEXT, line_spacing=0.7).move_to([x, s.BASE - 0.5 if "\n" not in n else s.BASE - 0.62, 0])
                           for x, n in zip(s.X, s.NAMES)])
        s.bars = VGroup(*[always_redraw(lambda i=i: Rectangle(width=1.1, height=max(0.012, s.vt[i].get_value() * s.K),
                                                               stroke_width=0, fill_color=ORANGE, fill_opacity=0.92)
                                         .move_to([s.X[i], s.BASE + max(0.012, s.vt[i].get_value() * s.K) / 2, 0]))
                          for i in range(5)])
        s.nums = {}
        for i, v in enumerate(vals):
            if v:
                s.nums[i] = s.num(i)
        s.all = VGroup(s.axes, s.titles, s.names, s.bars, *s.nums.values())

    def num(s, i):
        return M(str(VALS[i]), 26, ORANGE).move_to([s.X[i], s.BASE + VALS[i] * s.K + 0.3, 0])



def dial(x, y, live):
    """A small oxygen-sensor dial (schematic): needle follows the live value."""
    ring = Circle(radius=0.5, stroke_color=ORANGE, stroke_width=4, fill_color=BG, fill_opacity=1)
    needle = always_redraw(lambda: Line([x, y - 0.18, 0],
                                        [x + 0.42 * math.cos(math.radians(150 - 120 * live.get_value() / 100)),
                                         y - 0.18 + 0.42 * math.sin(math.radians(150 - 120 * live.get_value() / 100)), 0],
                                        color=ORANGE, stroke_width=5))
    ring.move_to([x, y, 0])
    return VGroup(ring, needle)


def chamber(sc, fade_in=True):
    """Sealed chamber with isolated mitochondria (schematic cartoon) at the top right."""
    box = RoundedRectangle(width=5.7, height=2.65, corner_radius=0.35, stroke_color=GREY, stroke_width=4,
                           fill_color=GREY, fill_opacity=0.07).move_to([3.4, 2.3, 0])
    rng = random.Random(7)
    mito = []
    for i in range(6):
        e = Ellipse(width=0.62, height=0.36, stroke_color=TEXT, stroke_width=2.5, fill_opacity=0)
        mito.append(e.move_to([rng.uniform(3.0, 5.9), rng.uniform(1.6, 2.7), 0]))
    cap = T("isolated mitochondria", 24, TEXT).move_to([4.35, 3.12, 0])
    for k, e in enumerate(mito):
        e.home = e.get_center().copy()
        e.ph = k * 1.3
        e.tt = 0.0

        def drift(m, dt):
            m.tt += dt
            m.move_to(m.home + np.array([0.25 * math.sin(0.7 * m.tt + m.ph), 0.18 * math.cos(0.9 * m.tt + m.ph), 0]))
            m.rotate(0.3 * dt)
        e.add_updater(drift)
    return box, VGroup(*mito), cap


class _S(Spoken):
    pass


# ================================================================================================
class S00Title(TitleCard):
    TITLE = "The Dam and the Turbine"
    LESSON = "The Electron Transport Chain, Chemiosmosis and Fermentation"


class S01Question(Spoken):
    def construct(self):
        # 26 Dec: close-up of the inner mitochondrial membrane; ATP synthase spans it, head on the matrix side (below)
        by = 0.0
        mem = VGroup(Rectangle(width=12.7, height=0.6, stroke_width=0, fill_color="#3a4452", fill_opacity=0.8).move_to([-1.65, by, 0]),
                    Line([-8, by + 0.3, 0], [4.7, by + 0.3, 0], color=GREY, stroke_width=3), Line([-8, by - 0.3, 0], [4.7, by - 0.3, 0], color=GREY, stroke_width=3))
        mem.set_z_index(-1)
        sx = -3.4
        ch = RoundedRectangle(width=0.9, height=0.8, corner_radius=0.15, stroke_color=TEAL, stroke_width=3,
                              fill_color=TEAL, fill_opacity=0.4).move_to([sx, by, 0])
        stalk = Rectangle(width=0.22, height=0.55, stroke_width=0, fill_color=TEAL, fill_opacity=0.6).move_to([sx, by - 0.55, 0])
        head = Ellipse(width=2.2, height=1.1, stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.5).move_to([sx, by - 1.2, 0])
        syn = VGroup(ch, stalk, head)
        syn.set_z_index(4)
        synlab = tag("ATP synthase", sx + 2.6, by - 1.2, 28, TEAL)
        memlab = tag("inner mitochondrial membrane (close-up)", 0.4, 0.8, 24, TEXT)
        ims = tag("intermembrane space", -5.2, 1.45, 24, GREY)
        mtx = tag("matrix", -5.6, -2.6, 24, GREY)
        badge = tag("untouched", sx, -2.25, 28, TEAL)
        cy = chip("cyanide", RED, 32).move_to([-5.0, 2.6, 0])
        gx, gy, gh = 5.7, -0.3, 5.0
        lv = ValueTracker(1.0)
        frame = Rectangle(width=0.9, height=gh, stroke_color=TEAL, stroke_width=3.5).move_to([gx, gy, 0])
        fill = always_redraw(lambda: Rectangle(width=0.9, height=max(0.01, gh * lv.get_value()), stroke_width=0,
                                               fill_color=TEAL, fill_opacity=0.8)
                             .move_to([gx, gy - gh / 2 + max(0.01, gh * lv.get_value()) / 2, 0]))
        glab = T("ATP supply\n(schematic)", 24, TEXT, line_spacing=0.8).move_to([gx, gy + gh / 2 + 0.6, 0])
        self.add(mem, memlab, ims, mtx, syn, synlab, frame, fill, glab, cy)
        self.at("cyanide")
        self.play(cy.animate.move_to([-0.2, 1.7, 0]), run_time=2.4, rate_func=smooth)
        self.at("machine that makes")
        self.play(Indicate(syn, color=TEAL, scale_factor=1.06), FadeIn(badge), run_time=1.0)
        self.at("supply collapses")
        self.play(lv.animate.set_value(0.07), run_time=2.6, rate_func=smooth)
        self.until(11.9)
        q = T("?", 160, TEXT).move_to([1.6, -1.9, 0])
        self.play(FadeIn(q, scale=0.7), run_time=0.5)
        self.finish()


class S02World(Spoken):
    def construct(self):
        def inner(t):
            s = 1 - 0.30 * (0.5 + 0.5 * math.cos(9 * t)) ** 3
            return np.array([3.75 * s * math.cos(t), 2.05 * s * math.sin(t), 0])
        outer = Ellipse(width=9.4, height=5.5, stroke_color=GREY, stroke_width=6, fill_color=GREY, fill_opacity=0.06)
        ridge = ParametricFunction(inner, t_range=[0, TAU, 0.01], color=GREY, stroke_width=6)
        ridge.set_fill(GREY, 0.18)
        mito = VGroup(outer, ridge)
        cell = RoundedRectangle(width=9.8, height=6.5, corner_radius=1.1, stroke_color=GREY, stroke_width=5,
                                fill_color=GREY, fill_opacity=0.07).move_to([-1.5, -0.1, 0])
        self.add(cell)
        self.play(FadeOut(cell), FadeIn(mito), run_time=1.3)
        name = tag("mitochondrion (schematic)", 0, 3.45, 30)
        self.at("mitochondrion")
        self.play(FadeIn(name), run_time=0.4)
        self.at("many ridges")
        self.play(Indicate(ridge, color=TEXT, scale_factor=1.04), run_time=1.2)
        self.at("Now zoom")
        c = np.array([2.3, 1.3, 0])
        box = DashedVMobject(Rectangle(width=2.0, height=1.3, color=TEXT, stroke_width=4).move_to(c), num_dashes=24)
        self.play(FadeIn(box), FadeOut(name), run_time=0.6)
        self.at("seen edge on")
        band = RoundedRectangle(width=11.1, height=0.5, corner_radius=0.15, stroke_color=GREY, stroke_width=3,
                                fill_color=GREY, fill_opacity=0.55).move_to([(BAND_X[0] + BAND_X[1]) / 2, 0, 0])
        grp = VGroup(outer, ridge, box)
        self.play(grp.animate.scale(7, about_point=c).shift(-c).set_opacity(0), FadeIn(band, scale=0.3), run_time=1.5)
        self.finish()


def sides_world(sc, **kw):
    W = World(sc, ntop=22, nbot=22, seed=11, blocks=0.0, synth=0.0, ox=0.0, gauge=True, **kw)
    return W


def gauge_label(color=TEXT):
    return T("protons\n(schematic)", 22, color, line_spacing=0.8).move_to([5.85, -3.35, 0])


class S03Sides(Spoken):
    def construct(self):
        W = World(self, ntop=22, nbot=22, seed=11, blocks=0.0, gauge=True, alpha=0.0)
        W.ramp("alpha", 1.0, 1.6)
        gl = gauge_label()
        self.add(gl)
        self.wait(0.3)
        self.at("membrane", 0.1)
        inner = tag("inner membrane", -4.6, 0.8, 28)
        self.play(FadeIn(inner), run_time=0.4)
        self.at("narrow space")
        ims = tag("intermembrane space", -3.6, 3.4, 30)
        self.play(FadeIn(ims), run_time=0.5)
        self.at("Below it")
        self.play(FadeOut(inner), run_time=0.3)
        self.at("matrix")
        mat = tag("matrix", -5.35, -3.4, 30)
        self.play(FadeIn(mat), run_time=0.5)
        self.at("inner compartment")
        self.play(Indicate(mat, color=TEXT, scale_factor=1.15), run_time=0.8)
        self.finish()


class S04Chain(Spoken):
    def construct(self):
        W = World(self, ntop=22, nbot=22, seed=12, blocks=0.0, gauge=True)
        W.sink, W.hold = "fade", True
        self.add(gauge_label(), region_labels())
        self.at("fuel arrives")
        W.ramp("bf", 1.0, 1.6)
        self.wait(0.5)
        def token(txt, x):
            lab = T(txt, 30, PURPLE)
            box = RoundedRectangle(corner_radius=0.14, width=lab.width + 1.25, height=lab.height + 0.45, stroke_color=PURPLE,
                                   stroke_width=2.5, fill_color=PURPLE, fill_opacity=0.16)
            back = RoundedRectangle(corner_radius=0.14, width=box.width, height=box.height, stroke_width=0,
                                    fill_color=BG, fill_opacity=1)
            g = VGroup(back, box, lab.move_to(box.get_left() + RIGHT * (0.2 + lab.width / 2)))
            dd = VGroup(*[Dot(radius=0.12, color=YELLOW).move_to(box.get_right() + LEFT * (0.3 + 0.32 * j)) for j in range(2)])
            grp = VGroup(g, dd).move_to([x, -1.9, 0])
            grp.set_z_index(12)
            dd.set_z_index(13)
            return grp, dd
        cn, dots_n = token("NADH", -4.6)
        cf_, dots_f = token("FADH2", -1.9)
        self.at("NADH")
        self.play(FadeIn(cn, shift=UP * 0.8), run_time=0.9)
        self.at("FADH2")
        self.play(FadeIn(cf_, shift=UP * 0.8), run_time=0.9)
        self.at("hand")
        # electrons from the chips: base coordinates equal screen coordinates for this full-size world
        for j, dd in enumerate(dots_n):
            W.emit((dd.get_center()[0], dd.get_center()[1]), j)
        for j, dd in enumerate(dots_f):
            W.emit((dd.get_center()[0], dd.get_center()[1]), 2 + j)
        self.play(FadeOut(dots_n), FadeOut(dots_f), run_time=0.4)
        self.at("chain of carriers")
        lab = tag("chain of carriers", -3.35, 2.05, 28)
        self.play(FadeIn(lab), run_time=0.4)
        self.play(FadeOut(cn, shift=DOWN * 0.8), FadeOut(cf_, shift=DOWN * 0.8), run_time=1.0)
        self.at("The electrons fall")
        W.hold = False
        W.e_rate = 0.8
        self.at("step by step")
        self.at("releasing energy")
        for i in range(4):
            W.ring(BX[i], BY[i], YELLOW, 0.3, 2.2, 0.8, 5)
        self.finish()


class S05Pump(Spoken):
    def construct(self):
        W = World(self, ntop=22, nbot=22, seed=13, blocks=1.0, gauge=True)
        W.sink, W.e_rate, W.floor = "fade", 1.3, 5
        W.fill_chain()
        self.add(gauge_label(), region_labels(), tag("chain of carriers", -3.35, 2.05, 28))
        self.at("pushing protons out")
        arrows = VGroup(*[Arrow([W.P(BX[i], BY[i] + 0.7)[0], W.P(BX[i], BY[i] + 0.7)[1], 0],
                                [W.P(BX[i], BY[i] + 1.3)[0], W.P(BX[i], BY[i] + 1.3)[1], 0], color=BLUE, buff=0,
                                stroke_width=7, max_tip_length_to_length_ratio=0.5) for i in range(3)])
        arrows.set_z_index(10)
        self.play(FadeIn(arrows), run_time=0.6)
        W.pump_on = True
        self.at("Protons pile up")
        glow = Ellipse(width=11.0, height=2.5, stroke_width=0, fill_color=BLUE, fill_opacity=0.0).move_to([-0.7, 1.75, 0])
        glow.set_z_index(-4)
        self.add(glow)
        self.play(glow.animate.set_fill(BLUE, 0.2), run_time=1.0)
        self.at("lower pH")
        lo = tag("lower pH (more H+)", 2.2, 3.4, 28, BLUE)
        hi = tag("higher pH (fewer H+)", 2.9, -3.4, 26, TEXT)
        self.play(FadeIn(lo), FadeIn(hi), run_time=0.6)
        self.at("acidic side")
        self.play(Indicate(lo, color=BLUE, scale_factor=1.08), run_time=0.9)
        self.finish()


class S06Oxygen(Spoken):
    def construct(self):
        W = World(self, ntop=39, nbot=5, seed=14, blocks=1.0, gauge=True)
        W.sink, W.hold, W.e_rate, W.floor, W.pump_on = "hold", False, 1.3, 5, True
        W.fill_chain()
        self.add(gauge_label(), region_labels(), tag("lower pH (more H+)", 2.2, 3.4, 28, BLUE),
                 tag("higher pH (fewer H+)", 2.9, -3.4, 26, TEXT))
        self.at("end somewhere")
        W.ramp("of", 1.0, 1.0)
        self.at("oxygen", 0.0)
        ol = tag("oxygen", 0.75, -2.1, 28, ORANGE)
        self.play(FadeIn(ol), run_time=0.4)
        self.at("takes them")
        W.sink = "o2"
        self.play(FadeIn(tag("final electron acceptor", 0.55, -2.7, 24, TEXT)), run_time=0.5)
        self.at("picks up protons")
        self.play(Indicate(ol, color=ORANGE, scale_factor=1.1), run_time=0.8)
        self.finish()


class S07Turbine(Spoken):
    def construct(self):
        W = World(self, ntop=39, nbot=5, seed=15, blocks=1.0, ox=1.0, gauge=True)
        W.sink, W.e_rate, W.floor, W.pump_on = "o2", 1.1, 5, True
        W.fill_chain()
        W.label_water = False
        self.add(gauge_label(), region_labels(), tag("oxygen", 0.75, -2.1, 28, ORANGE),
                 tag("lower pH (more H+)", 2.2, 3.4, 28, BLUE), tag("higher pH (fewer H+)", 2.9, -3.4, 26, TEXT))
        self.at("barely lets")
        W.flash_bounce()
        self.at("on their own")
        W.flash_bounce()
        self.at("way home")
        W.ramp("sf", 1.0, 1.5)
        self.at("flow through it")
        W.synth_open = True
        self.at("and phosphate", 0.5)
        sx, sy = W.P(SXB, -2.7)[0], W.P(SXB, -2.7)[1]
        adp = chip("ADP", TEXT, 26).move_to([sx - 1.5, sy, 0])
        pi = chip("phosphate", TEXT, 24).move_to([sx + 1.5, sy, 0])
        self.play(FadeIn(adp), FadeIn(pi), run_time=0.6)
        self.at("into a")
        atp = chip("ATP", TEAL, 28).move_to([sx, sy, 0])
        self.play(ReplacementTransform(VGroup(adp, pi), atp), run_time=0.8)
        self.play(atp.animate.shift(RIGHT * 1.5 + UP * 0.2).set_opacity(0), run_time=1.2)
        W.atp_on = True
        self.at("matrix side")
        self.play(FadeIn(tag("ATP synthase", SXB, 1.25, 28, TEAL)), run_time=0.5)
        self.finish()


class S08Idea(Spoken):
    def construct(self):
        W = World(self, ntop=39, nbot=5, seed=16, blocks=1.0, synth=1.0, ox=1.0, gauge=True)
        W.sink, W.e_rate, W.floor, W.pump_on, W.synth_open, W.atp_on = "o2", 1.1, 5, True, True, True
        W.label_water = False
        W.fill_chain()
        self.add(gauge_label(), tag("ATP synthase", SXB, 1.25, 28, TEAL), tag("oxygen", 0.75, -2.1, 28, ORANGE))
        # the dam inset (schematic)
        back = RoundedRectangle(width=4.7, height=2.4, corner_radius=0.2, stroke_color=GREY, stroke_width=3,
                                fill_color=BG, fill_opacity=0.95).move_to([-3.95, 2.6, 0])
        pool = Rectangle(width=1.1, height=0.55, stroke_width=0, fill_color=BLUE, fill_opacity=0.7).move_to([-5.55, 2.1, 0])
        pump = RoundedRectangle(width=0.9, height=0.75, corner_radius=0.12, stroke_color=GREEN, stroke_width=3,
                                fill_color=GREEN, fill_opacity=0.45).move_to([-4.4, 2.45, 0])
        up = Arrow([-4.4, 2.85, 0], [-4.4, 3.4, 0], color=BLUE, buff=0, stroke_width=6, max_tip_length_to_length_ratio=0.5)
        res = Rectangle(width=1.5, height=0.7, stroke_width=0, fill_color=BLUE, fill_opacity=0.7).move_to([-3.4, 3.4, 0])
        turb = Circle(radius=0.38, stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.35).move_to([-2.2, 2.5, 0])
        blades = VGroup(*[Line(ORIGIN, 0.34 * np.array([math.cos(a), math.sin(a), 0]), color=TEAL, stroke_width=4)
                          for a in (0, 2.09, 4.19)]).move_to(turb)
        blades.add_updater(lambda m, dt: m.rotate(dt * 2.2))
        flow = Arrow([-2.7, 3.15, 0], [-2.3, 2.9, 0], color=BLUE, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.6)
        cap = T("dam (schematic)", 22, TEXT).move_to([-3.95, 1.72, 0])
        dam = VGroup(back, pool, pump, up, res, turb, blades, flow, cap)
        dam.set_z_index(25)
        self.wait(0.8)
        self.play(FadeIn(dam, shift=DOWN * 0.3), run_time=0.7)
        self.at("Electrons falling")
        box1 = DashedVMobject(RoundedRectangle(width=5.0, height=2.7, corner_radius=0.2, color=GREEN, stroke_width=4)
                              .move_to([-3.35, 0.0, 0]), num_dashes=40)
        m1 = tag("machine 1:\nbuilds the gradient", -4.55, -2.15, 26, GREEN)
        self.play(FadeIn(box1), FadeIn(m1), run_time=0.8)
        self.at("push protons")
        self.play(FadeOut(dam), FadeIn(tag("makes no ATP", -3.35, 2.3, 26, GREEN)), run_time=0.5)
        self.at("Protons flowing")
        box2 = DashedVMobject(RoundedRectangle(width=1.7, height=3.2, corner_radius=0.2, color=TEAL, stroke_width=4)
                              .move_to([SXB, -0.5, 0]), num_dashes=36)
        m2 = tag("machine 2: spends it", 2.5, -2.9, 26, TEAL)
        self.play(FadeIn(box2), FadeIn(m2), run_time=0.8)
        self.at("gradient")
        glow = Ellipse(width=11.0, height=2.5, stroke_width=0, fill_color=BLUE, fill_opacity=0.0).move_to([-0.7, 1.75, 0])
        glow.set_z_index(-4)
        bracket = VGroup(Line([-3.35, 1.6, 0], [-3.35, 1.95, 0]), Line([-3.35, 1.95, 0], [SXB, 1.95, 0]),
                         Line([SXB, 1.95, 0], [SXB, 1.6, 0])).set_color(BLUE).set_stroke(width=7)
        bracket.set_z_index(15)
        self.add(glow)
        self.play(glow.animate.set_fill(BLUE, 0.3), Create(bracket), run_time=1.0)
        self.at("only link")
        self.play(Indicate(bracket, color=BLUE, scale_factor=1.04), run_time=0.8)
        self.finish()


class S09Predict(Spoken):
    def construct(self):
        W = World(self, ntop=39, nbot=5, seed=17, blocks=1.0, synth=1.0, ox=1.0, gauge=True)
        W.sink, W.e_rate, W.floor, W.pump_on, W.synth_open, W.atp_on = "o2", 1.1, 5, True, True, True
        W.label_water = False
        W.fill_chain()
        self.add(gauge_label(), tag("ATP synthase", SXB, 1.25, 28, TEAL), tag("oxygen", 0.75, -2.1, 28, ORANGE))
        self.at("Back to cyanide")
        self.at("blocks the last")
        cl = clamp_at(-1.55, -1.45, 1.1)
        self.play(FadeIn(cl, scale=1.6), run_time=0.5)
        W.sink = "hold"
        W.synth_open = False
        W.atp_on = False
        self.at("no longer reach")
        self.play(Indicate(cl, color=RED, scale_factor=1.25), run_time=0.8)
        self.at("untouched")
        self.play(FadeIn(tag("untouched", SXB, -2.75, 28, TEAL)), run_time=0.5)
        self.at("What happens")
        q = tag("Cyanide blocks the last handoff.\nWhat happens to ATP?", 0, 3.05, 34, TEXT, 1.0)
        self.play(FadeIn(q), run_time=0.5)
        self.finish()


class S10Pause(NarratedScene):
    def construct(self):
        W = World(self, ntop=40, nbot=4, seed=19, blocks=1.0, synth=1.0, ox=1.0, gauge=True)
        W.sink, W.floor, W.pump_on, W.synth_open, W.atp_on = "hold", 5, False, False, False
        W.fill_chain()
        self.add(gauge_label(), tag("ATP synthase", SXB, 1.25, 28, TEAL), tag("oxygen", 0.75, -2.1, 28, ORANGE),
                 clamp_at(-1.55, -1.45, 1.1), tag("untouched", SXB, -2.75, 28, TEAL),
                 tag("Cyanide blocks the last handoff.\nWhat happens to ATP?", 0, 3.05, 34, TEXT, 1.0))
        lv = ValueTracker(1.0)
        back = Circle(radius=0.32, stroke_color=GREY, stroke_width=4).move_to([-6.0, 3.1, 0])
        arc = always_redraw(lambda: Arc(radius=0.32, start_angle=PI / 2, angle=max(0.001, TAU * lv.get_value()),
                                        stroke_color=TEAL, stroke_width=7, arc_center=[-6.0, 3.1, 0]))
        self.add(back, arc)
        self.play(lv.animate.set_value(0.0), run_time=5.0, rate_func=linear)
        self.finish()


class S11Cyanide(Spoken):
    def construct(self):
        W = World(self, ntop=39, nbot=5, seed=18, blocks=1.0, synth=1.0, ox=1.0, gauge=True)
        W.sink, W.floor, W.pump_on, W.synth_open, W.atp_on = "hold", 5, True, False, False
        W.k_syn = 0.1
        W.fill_chain()
        self.add(gauge_label(), tag("ATP synthase", SXB, 1.25, 28, TEAL), tag("oxygen", 0.75, -2.1, 28, ORANGE),
                 clamp_at(-1.55, -1.45, 1.1))
        unt = tag("untouched", SXB, -2.75, 28, TEAL)
        self.add(unt)
        self.at("carriers stop pumping")
        self.play(FadeIn(tag("stop the pump", -3.35, 2.05, 28, RED)), run_time=0.5)
        self.at("Protons keep leaking")
        W.synth_open, W.atp_on = True, True
        W.k_mem = 0.03
        self.at("gradient runs down")
        gx, gh, gy = 6.55, 4.6, -0.5
        lv = ValueTracker(0.9)
        frame = Rectangle(width=0.4, height=gh, stroke_color=TEAL, stroke_width=3).move_to([gx, gy, 0])
        fill = always_redraw(lambda: Rectangle(width=0.4, height=max(0.01, gh * lv.get_value()), stroke_width=0,
                                               fill_color=TEAL, fill_opacity=0.8)
                             .move_to([gx, gy - gh / 2 + max(0.01, gh * lv.get_value()) / 2, 0]))
        glab = T("ATP supply\n(schematic)", 22, TEXT, line_spacing=0.8).move_to([6.0, 3.35, 0])
        self.play(FadeIn(frame), FadeIn(fill), FadeIn(glab), run_time=0.6)
        self.at("nothing to spend")
        W.atp_on = False
        self.play(lv.animate.set_value(0.08), run_time=3.0, rate_func=smooth)
        self.at("turbine stops")
        self.play(FadeOut(unt), run_time=0.25)
        self.play(FadeIn(tag("turbine stops", SXB, -2.75, 28, TEAL)), run_time=0.4)
        self.finish()


# ---- chapter 1 chart scenes -----------------------------------------------------------------------------
STRIP = dict(xs=0.58, ys=0.58, xo=-2.965, yo=2.25)


def strip_world(sc, ntop=34, nbot=9, **kw):
    W = World(sc, ntop=ntop, nbot=nbot, seed=21, blocks=1.0, synth=1.0, ox=1.0, gauge=False, ytop=2.5, **STRIP, **kw)
    W.sink, W.e_rate, W.pump_on, W.floor = "o2", 1.2, True, 7
    W.label_water = False
    W.show_water = False
    W.fill_chain()
    return W


def strip_state(W, name):
    W.synth_open = W.atp_on = False
    if name == "fuel":
        W.e_rate, W.floor, W.sink = 0.5, 6, "o2"
    elif name == "working":
        W.e_rate, W.floor, W.sink, W.synth_open, W.atp_on = 1.5, 7, "o2", True, True
    elif name == "blocked":
        W.e_rate, W.floor, W.sink = 0.25, 1, "o2"
    elif name == "leaking":
        W.e_rate, W.floor, W.sink, W.cf, W.k_ch, W.heat = 2.5, 6, "o2", 1.0, 0.5, True
    elif name == "cyanide":
        W.e_rate, W.sink = 0.0, "hold"


def chart_scene_common(sc, vals, ns):
    ch = Chart(sc, vals)
    sc.add(ch.axes, ch.titles, ch.names, ch.bars, *ch.nums.values())
    box, mito, cap = chamber(sc)
    d = dial(1.7, 2.55, ch.live)
    dlab = T("oxygen\nsensor", 22, TEXT, line_spacing=0.8).move_to([1.7, 1.55, 0])
    for m in (box, mito, cap, d, dlab):
        sc.add(m)
    ch.live.set_value(ns)
    ch.extra = VGroup(box, mito, cap, d, dlab)
    return ch


class S12Chamber(Spoken):
    def construct(self):
        W = World(self, ntop=34, nbot=9, seed=21, blocks=1.0, synth=1.0, ox=1.0, gauge=False, ytop=2.9)
        W.sink, W.e_rate, W.pump_on, W.floor = "o2", 1.2, True, 7
        W.label_water = False
        W.synth_open = W.atp_on = True
        W.fill_chain()
        W.ramp("ytop", 2.5, 1.4)
        W.show_water = False
        ch = Chart(self, (0, 0, 0, 0, 0))
        W.ramp("xs", STRIP['xs'], 1.4)
        W.ramp("ys", STRIP['ys'], 1.4)
        W.ramp("xo", STRIP['xo'], 1.4)
        W.ramp("yo", STRIP['yo'], 1.4)
        self.wait(1.4)
        box, mito, cap = chamber(self)
        self.add(ch.bars)
        self.play(FadeIn(ch.axes), FadeIn(ch.titles), FadeIn(ch.names), FadeIn(box), FadeIn(mito), FadeIn(cap), run_time=0.7)
        self.at("sensor that reads")
        d = dial(1.7, 2.55, ch.live)
        dlab = T("oxygen\nsensor", 22, TEXT, line_spacing=0.8).move_to([1.7, 1.55, 0])
        self.play(FadeIn(d), FadeIn(dlab), run_time=0.6)
        self.at("Give them fuel")
        strip_state(W, "fuel")
        self.grow(ch, 0, 0.9)
        self.at("then")
        adp = chip("ADP", TEXT, 26).move_to([3.4, 1.3, 0])
        self.play(FadeIn(adp, scale=0.4), run_time=0.5)
        self.play(Indicate(adp, color=TEXT, scale_factor=1.15), run_time=0.4)
        self.play(FadeOut(adp, shift=UP * 0.4), run_time=0.3)
        self.at("gives the turbine work")
        strip_state(W, "working")
        self.grow(ch, 1, 1.8)
        self.at("jumps")
        self.play(Indicate(ch.bars[1], color=ORANGE, scale_factor=1.05), run_time=0.8)
        self.finish()


class S13Blocker(Spoken):
    def construct(self):
        W = strip_world(self)
        W.synth_open = W.atp_on = True
        ch = chart_scene_common(self, (10, 50, 0, 0, 0), 50)
        self.at("block")
        cx, cy = W.P(SXB, 0.0)[0], W.P(SXB, 0.0)[1]
        cl = clamp_at(cx, cy - 0.05, 0.6)
        self.play(FadeIn(cl, scale=1.8), run_time=0.5)
        W.synth_open = W.atp_on = False
        self.at("Protons pile up")
        W.floor = 1
        W.ramp("e_rate", 0.25, 3.0)
        self.at("Electron flow slows")
        self.at("oxygen use drops")
        self.grow(ch, 2, 1.4)
        self.finish()


class S14Uncoupler(Spoken):
    def construct(self):
        W = strip_world(self, 40, 3)
        W.floor = 1
        W.e_rate = 0.25
        ch = chart_scene_common(self, (10, 50, 12, 0, 0), 12)
        cx, cy = W.P(SXB, 0.0)[0], W.P(SXB, 0.0)[1]
        cl = clamp_at(cx, cy - 0.05, 0.6)
        self.add(cl)
        self.at("add an uncoupler")
        W.ramp("cf", 1.0, 1.0)
        W.k_ch = 0.5
        W.heat = True
        ux, uy = W.P(0.6, 1.5)[0], W.P(0.6, 1.5)[1]
        self.play(FadeIn(tag("uncoupler", ux + 0.3, uy + 0.25, 22, RED)), run_time=0.5)
        self.at("Nothing holds")
        W.floor = 6
        W.ramp("e_rate", 2.6, 2.0)
        self.at("rises past")
        self.grow(ch, 3, 2.0)
        self.at("But the protons skip")
        self.play(FadeIn(tag("no ATP: heat", -0.45, 3.45, 22, RED)), run_time=0.6)
        self.finish()


class S15CyanideBar(Spoken):
    def construct(self):
        W = strip_world(self, 26, 17)
        W.cf = 1.0
        W.k_ch = 0.5
        W.heat = True
        W.floor, W.e_rate = 6, 2.6
        ch = chart_scene_common(self, (10, 50, 12, 90, 0), 90)
        self.add(clamp_at(W.P(SXB, 0.0)[0], W.P(SXB, 0.0)[1] - 0.05, 0.6))   # the blocker is still in the chamber
        self.at("add cyanide")
        W.ramp("cf", 0.0, 0.8)
        W.k_ch = 0.0
        W.sink = "hold"
        W.ramp("e_rate", 0.0, 0.5)
        cl = clamp_at(W.P(-1.55, -1.45)[0], W.P(-1.55, -1.45)[1], 0.5)
        self.play(FadeIn(cl, scale=1.8), run_time=0.5)
        self.at("Oxygen use stops")
        self.grow(ch, 4, 1.0)
        words = ["fuel only", "working", "blocked", "leaking", "stopped"]
        for i, (w, ph) in enumerate(zip(words, ["Fuel only", "working", "blocked", "leaking", "stopped"])):
            self.at(ph)
            if i == 3:
                t = T(w, 22, BG).move_to([ch.X[i], ch.BASE + VALS[i] * ch.K * 0.5, 0])
            else:
                t = tag(w, ch.X[i], ch.BASE + VALS[i] * ch.K + 0.72, 22, ORANGE)
            self.play(FadeIn(t), Indicate(ch.bars[i], color=ORANGE, scale_factor=1.06), run_time=0.35)
        self.at("one gradient")
        self.play(Indicate(ch.bars, color=ORANGE, scale_factor=1.03), run_time=0.7)
        self.finish()


class S16Chloroplast(Spoken):
    def construct(self):
        W = strip_world(self, 22, 22)
        W.sink, W.e_rate = "hold", 0.0
        ch = chart_scene_common(self, VALS, 1)
        self.wait(0.2)
        self.play(FadeOut(ch.all), FadeOut(ch.extra), run_time=0.6)
        for tg in ("xs", "ys", "xo", "yo"):
            pass
        L = dict(xs=0.55, ys=1.0, xo=-3.09, yo=0.0)
        for k, v in L.items():
            W.ramp(k, v, 1.3)
        W.ytop = 2.9
        self.at("chloroplast")
        self.play(FadeIn(tag("mitochondrion", -2.2, -3.55, 26)), FadeIn(tag("chloroplast", 1.9, -3.55, 26)), run_time=0.4)
        # the mitochondrion half, running
        W.floor, W.sink, W.pump_on, W.synth_open, W.atp_on = 7, "o2", True, True, True
        W.ramp("e_rate", 1.2, 1.0)
        W2 = World(self, xs=-0.55, xo=2.94, ys=1.0, yo=0.0, ntop=22, nbot=22, seed=33, blocks=0.0, synth=0.0, ox=0.0,
                   alpha=0.0, gauge=False)
        W2.sink, W2.floor = "fade", 7
        W2.ramp("alpha", 1.0, 1.2)
        self.at("same machine")
        W2.ramp("bf", 1.0, 1.2)
        W2.ramp("sf", 1.0, 1.2)
        self.at("Light")
        rays = VGroup(*[Arrow([sx_, 3.65, 0], [W2.P(BX[i], BY[i] + 0.7)[0], W2.P(BX[i], BY[i] + 0.7)[1], 0],
                              color=GOLD, buff=0.05, stroke_width=7, max_tip_length_to_length_ratio=0.18)
                        for i, sx_ in ((0, 6.45), (2, 5.9))])
        rays.set_z_index(12)
        rays.add_updater(lambda m, dt: m.set_opacity(0.6 + 0.4 * math.sin(self.elapsed() * 6)))
        self.play(FadeIn(rays), run_time=0.6)
        self.at("energizes its electrons")
        W2.e_rate = 1.2
        W2.pump_on = True
        self.at("Protons pile up")
        self.play(FadeIn(tag("intermembrane space:\nlow pH", -3.55, 3.2, 24, TEXT)),
                  FadeIn(tag("matrix:\nhigh pH", -4.7, -3.25, 24, TEXT)), run_time=0.6)
        self.at("inside the thylakoid")
        self.play(FadeIn(tag("lumen (inside the thylakoid):\nlow pH", 2.25, 3.2, 24, BLUE)), run_time=0.6)
        self.at("thylakoid")
        self.play(FadeIn(tag("thylakoid membrane", 1.9, 1.15, 24, TEXT)), run_time=0.5)
        self.at("is made")
        W2.synth_open = W2.atp_on = True
        self.at("stroma")
        self.play(FadeIn(tag("stroma:\nhigh pH", 4.9, -3.25, 24, TEXT)), run_time=0.6)
        self.at("Calvin")
        hd1 = W.P(SXB, -1.0)
        hd2 = W2.P(SXB, -1.0)
        self.play(FadeIn(tag("faces the side\nwith fewer protons", hd1[0], -2.75, 22, TEAL)),
                  FadeIn(tag("faces the side\nwith fewer protons", hd2[0], -2.75, 22, TEAL)), run_time=0.7)
        self.finish()


class S17Return(Spoken):
    def construct(self):
        W = World(self, xs=0.55, xo=-3.09, ntop=34, nbot=9, seed=41, blocks=1.0, synth=1.0, ox=1.0, gauge=False)
        W.sink, W.e_rate, W.pump_on, W.synth_open, W.atp_on, W.floor = "o2", 1.2, True, True, True, 7
        W.label_water = False
        W.fill_chain()
        W2 = World(self, xs=-0.55, xo=2.94, ntop=34, nbot=9, seed=42, blocks=1.0, synth=1.0, gauge=False)
        W2.sink, W2.e_rate, W2.pump_on, W2.synth_open, W2.atp_on, W2.floor = "fade", 1.2, True, True, False, 7
        W2.fill_chain()
        self.at("one design")
        for w in (W, W2):
            w.ramp("xs", 1.0, 2.2)
            w.ramp("xo", 0.75, 2.2)
        self.wait(2.4)
        self.at("never drives")
        a = DashedLine(W.P(-1.2, -0.9), W.P(SXB - 0.7, -0.9), color=GREY, stroke_width=5)   # last carrier -> synthase head
        x = clamp_at(a.get_center()[0], a.get_center()[1], 0.7)
        t = tag("no direct drive", a.get_center()[0] + 0.3, a.get_center()[1] - 0.58, 24, RED)
        self.play(FadeIn(a), FadeIn(x), FadeIn(t), run_time=0.7)
        self.at("talk only")
        self.play(FadeOut(a), FadeOut(x), FadeOut(t), run_time=0.4)
        self.at("gradient")
        bracket = VGroup(Line(W.P(-3.35, 1.1), W.P(-3.35, 1.55)), Line(W.P(-3.35, 1.55), W.P(SXB, 1.55)),
                         Line(W.P(SXB, 1.55), W.P(SXB, 1.1))).set_color(BLUE).set_stroke(width=7)
        bracket.set_z_index(15)
        glow = Ellipse(width=6.0, height=2.5, stroke_width=0, fill_color=BLUE, fill_opacity=0.0).move_to([-3.2, 1.75, 0])
        glow.set_z_index(-4)
        self.add(glow)
        self.play(Create(bracket), glow.animate.set_fill(BLUE, 0.3), run_time=1.0)
        self.finish()


class S18End(EndCard):
    LINE = "The chain builds the gradient; ATP synthase spends it to make ATP."
