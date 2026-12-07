"""Fast Labels and Fair Choices — illustrated gym world with schematic vector overlays."""

import json
import random
import sys
from pathlib import Path
from PIL import Image

# head_overlays lives in explainers/_pipeline (render.py runs with PYTHONPATH=_pipeline)
from head_overlays import brain_shape, body_brain_path

from bp_parts import *
from bp_style import EndCard, TitleCard

# GOLD: quick group labels. TEAL: the individual and their facts.
# BLUE: the in-group. RED: unfair attitudes and actions.
# GREEN: the fair path. GREY: the five quiet bystanders.
SLATE = "#29303C"
INK = "#1B222D"
WALL = "#202D3C"
LINEWORK = "#718894"
DEEP_GOLD = "#44351B"
DEEP_RED = "#4B292D"
DEEP_BLUE = "#143747"
DEEP_TEAL = "#173C43"
DEEP_GREEN = "#243E2C"
RIVAL = "#7B4FD4"
RIVAL_DARK = "#3A1E6B"
RIVAL_TRIM = "#F5C542"
COVER_AMBER = "#9B5A2E"
SPINE_AMBER = "#5C3216"

FILM_DIR = Path(__file__).resolve().parent
IMG_DIR = FILM_DIR / "img"
L = json.load(open(FILM_DIR / "redo/landmarks.json"))

GROUP_X = 3.75
GROUP_Y = -0.45
GATE_X = -0.92
BELIEF, ATTITUDE, ACTION = -4.65, 0.0, 4.65
QUESTION = "Flattering label: harmless or stereotype?"

_RGBA_CACHE = {}
_FG_CACHE = {}


def point(x, y):
    return np.array([x, y, 0.0])


def watermark():
    """Place the subtle 'schematic' watermark cleanly in the lower-right dark margin."""
    return scope_tag(size=24).move_to(point(6.05, -3.62)).set_z_index(7)


def _rgba(name, size=None):
    key = (name, size)
    if key in _RGBA_CACHE:
        return _RGBA_CACHE[key].copy()
    im = Image.open(IMG_DIR / f"{name}.png").convert("RGBA")
    if size is not None and im.size != size:
        resample = getattr(Image, "Resampling", Image).LANCZOS
        im = im.resize(size, resample)
    arr = np.asarray(im, dtype=np.uint8)
    _RGBA_CACHE[key] = arr
    return arr.copy()


def _opaque_rgba(name, size=None):
    arr = _rgba(name, size=size)
    arr[..., 3] = 255
    return arr


def _detect_floor_y(arr):
    H, W = arr.shape[:2]
    strip = arr[:, int(0.34 * W):int(0.46 * W), :3].astype(np.float32)
    lum = strip.mean(axis=(1, 2))
    wall_lum = float(np.median(lum[int(0.10 * H):int(0.50 * H)]))
    y_start = int(0.65 * H)
    y_end = int(0.85 * H)
    hits = np.where(lum[y_start:y_end] > wall_lum + 12.0)[0]
    return int(y_start + hits[0]) if len(hits) else int(0.768 * H)


def _dilate_mask(mask, r=2):
    pad = np.pad(mask, r, mode="edge")
    H, W = mask.shape
    out = np.zeros_like(mask, dtype=bool)
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dy * dy + dx * dx <= r * r:
                out |= pad[r + dy:r + dy + H, r + dx:r + dx + W]
    return out


def _exterior_bg_mask(passable, top_only=False):
    """4-connected flood fill of passable background pixels reachable from the crop border."""
    try:
        from scipy.ndimage import label as cc_label
        labeled, _ = cc_label(passable)
        if top_only:
            border_ids = np.unique(labeled[0, :])
        else:
            border_ids = np.unique(np.concatenate([
                labeled[0, :], labeled[-1, :], labeled[:, 0], labeled[:, -1],
            ]))
        border_ids = border_ids[border_ids > 0]
        return np.isin(labeled, border_ids)
    except Exception:
        from collections import deque
        h, w = passable.shape
        visited = np.zeros((h, w), dtype=bool)
        q = deque()
        for x in range(w):
            if passable[0, x] and not visited[0, x]:
                visited[0, x] = True
                q.append((0, x))
            if not top_only and passable[h - 1, x] and not visited[h - 1, x]:
                visited[h - 1, x] = True
                q.append((h - 1, x))
        if not top_only:
            for y in range(1, h - 1):
                if passable[y, 0] and not visited[y, 0]:
                    visited[y, 0] = True
                    q.append((y, 0))
                if passable[y, w - 1] and not visited[y, w - 1]:
                    visited[y, w - 1] = True
                    q.append((y, w - 1))
        while q:
            y, x = q.popleft()
            for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if 0 <= ny < h and 0 <= nx < w and passable[ny, nx] and not visited[ny, nx]:
                    visited[ny, nx] = True
                    q.append((ny, nx))
        return visited


def _feather_rect(h, w, edge, top=True, bottom=True, left=True, right=True):
    m = np.ones((h, w), dtype=np.float32)
    e = max(1, int(edge))
    if top:
        n = min(e, h)
        m[:n, :] *= np.linspace(0.0, 1.0, n, dtype=np.float32)[:, None]
    if bottom:
        n = min(e, h)
        m[h - n:, :] *= np.linspace(1.0, 0.0, n, dtype=np.float32)[:, None]
    if left:
        n = min(e, w)
        m[:, :n] *= np.linspace(0.0, 1.0, n, dtype=np.float32)[None, :]
    if right:
        n = min(e, w)
        m[:, w - n:] *= np.linspace(1.0, 0.0, n, dtype=np.float32)[None, :]
    return m


def _array_picture(arr):
    im = ImageMobject(arr)
    im.scale_to_fit_width(config.frame_width)
    if im.height < config.frame_height:
        im.scale_to_fit_height(config.frame_height)
    im.move_to(ORIGIN).set_z_index(-6)
    return im


def dimmed_p4():
    """Desaturated, dimmed version of p4 so the student's entire figure recedes cleanly into the slate ground."""
    arr = _opaque_rgba("p4").astype(np.float32)
    H, W = arr.shape[:2]
    rgb = arr[..., :3]
    bg = np.median(rgb[int(0.05 * H):int(0.15 * H), int(0.32 * W):int(0.46 * W)], axis=(0, 1))
    gray = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2])[..., None]
    desat = rgb * 0.20 + gray * 0.80
    dim = desat * 0.22 + bg * 0.78
    out = arr.copy()
    out[..., :3] = np.clip(dim, 0, 255)
    out[..., 3] = 255.0
    return _array_picture(out.astype(np.uint8))


def _neutral_court_array(include_newcomer=False):
    """Build p1's gym floor & hoop with p5's relaxed neutral players on the right."""
    p1 = _rgba("p1")
    H, W = p1.shape[:2]
    p5 = _rgba("p5", size=(W, H))
    y_floor = _detect_floor_y(p1)
    out = p1.astype(np.float32)

    # Erase newcomer on the left by mirror-tiling the spotless middle court strip.
    strip = p1[:, int(0.32 * W):int(0.46 * W), :3].astype(np.float32)
    mir = np.concatenate([strip, strip[:, ::-1, :]], axis=1)
    lx0, lx1 = int(0.01 * W), int(0.30 * W)
    span = lx1 - lx0
    reps = (span + mir.shape[1] - 1) // mir.shape[1]
    patch = np.tile(mir, (1, reps, 1))[:, :span, :]
    lm = _feather_rect(H, span, max(8, int(0.012 * W)), top=False, bottom=False, left=True, right=True)
    out[:, lx0:lx1, :3] = out[:, lx0:lx1, :3] * (1.0 - lm[..., None]) + patch * lm[..., None]

    # Wall region on the right: replace whispering players with p5's neutral pair, keeping p1's hoop.
    rx0, rx1 = int(0.54 * W), int(0.952 * W)
    ry0, ry1 = int(0.16 * H), max(int(0.17 * H), y_floor - 2)
    wall_m = _feather_rect(ry1 - ry0, rx1 - rx0, max(8, int(0.010 * W)), top=True, bottom=False, left=True, right=True)
    # Exclude p1's basketball hoop top-right box (backboard, rim, net).
    hoop_x = max(0, int(0.892 * W) - rx0)
    hoop_y = max(0, int(0.335 * H) - ry0)
    if hoop_x < wall_m.shape[1] and hoop_y > 0:
        wall_m[:hoop_y, hoop_x:] = 0.0
    bg1 = np.median(p1[int(0.05 * H):int(0.15 * H), int(0.32 * W):int(0.46 * W), :3].astype(np.float32), axis=(0, 1))
    bg5 = np.median(p5[int(0.05 * H):int(0.15 * H), int(0.05 * W):int(0.35 * W), :3].astype(np.float32), axis=(0, 1))
    p5_wall = p5[ry0:ry1, rx0:rx1, :3].astype(np.float32)
    near_bg5 = np.linalg.norm(p5_wall - bg5, axis=-1) < 16.0
    p5_wall = np.where(near_bg5[..., None], np.clip(p5_wall + (bg1 - bg5), 0, 255), p5_wall)
    out[ry0:ry1, rx0:rx1, :3] = (
        out[ry0:ry1, rx0:rx1, :3] * (1.0 - wall_m[..., None]) + p5_wall * wall_m[..., None]
    )

    # Floor region on the right: clear p1's old legs/shoes, then composite p5's legs/shoes + shadow.
    fy0, fy1 = ry1, int(0.945 * H)
    fx0, fx1 = int(0.555 * W), int(0.952 * W)
    floor_ref = np.median(p1[fy0:fy1, int(0.32 * W):int(0.46 * W), :3].astype(np.float32), axis=1)
    p1_fl = out[fy0:fy1, fx0:fx1, :3]
    r_ch, b_ch = p1_fl[..., 0], p1_fl[..., 2]
    is_old_leg = ((r_ch - b_ch) > 5.0) | (r_ch > 122.0) | (b_ch < 58.0)
    # Keep the crisp horizontal floor-edge line right at y_floor intact except on warm skin.
    edge_rows = min(5, fy1 - fy0)
    is_old_leg[:edge_rows, :] = (r_ch[:edge_rows, :] - b_ch[:edge_rows, :]) > 5.0
    is_old_leg = _dilate_mask(is_old_leg, r=max(2, int(0.002 * W)))
    clean_fl = np.where(is_old_leg[..., None], floor_ref[:, None, :], p1_fl)

    p5_fl = p5[fy0:fy1, fx0:fx1, :3].astype(np.float32)
    dist5 = np.linalg.norm(p5_fl - bg5, axis=-1)
    fg5 = np.clip((dist5 - 16.0) / 14.0, 0.0, 1.0)
    # Transfer p5's soft ground shadow directly beneath the sneakers onto the gym floor.
    bg5_lum = float(bg5.mean())
    p5_lum = p5_fl.mean(axis=-1)
    shadow_ratio = np.clip(p5_lum / max(bg5_lum, 1.0), 0.72, 1.0)
    shaded_fl = clean_fl * shadow_ratio[..., None]
    out[fy0:fy1, fx0:fx1, :3] = shaded_fl * (1.0 - fg5[..., None]) + p5_fl * fg5[..., None]

    if include_newcomer:
        p4 = _rgba("p4", size=(W, H)).astype(np.float32)
        bg4 = np.median(p4[int(0.05 * H):int(0.15 * H), int(0.32 * W):int(0.46 * W), :3], axis=(0, 1))
        nx0, nx1 = int(0.03 * W), int(0.23 * W)
        ny0, ny1 = int(0.20 * H), int(0.94 * H)
        y_cut = max(ny0 + 1, y_floor - int(0.025 * H))
        # Upper newcomer (wall region): feather crop boundary seamlessly.
        uw = _feather_rect(y_cut - ny0, nx1 - nx0, max(8, int(0.010 * W)), top=True, bottom=False, left=True, right=True)
        p4_top = p4[ny0:y_cut, nx0:nx1, :3]
        near_bg4 = np.linalg.norm(p4_top - bg4, axis=-1) < 16.0
        p4_top = np.where(near_bg4[..., None], np.clip(p4_top + (bg1 - bg4), 0, 255), p4_top)
        out[ny0:y_cut, nx0:nx1, :3] = (
            out[ny0:y_cut, nx0:nx1, :3] * (1.0 - uw[..., None]) + p4_top * uw[..., None]
        )
        # Lower newcomer (khaki pants & white sneakers over floor).
        p4_bot = p4[y_cut:ny1, nx0:nx1, :3]
        dist4 = np.linalg.norm(p4_bot - bg4, axis=-1)
        fg4 = np.clip((dist4 - 16.0) / 14.0, 0.0, 1.0)
        bg4_lum = float(bg4.mean())
        p4_sh = np.clip(p4_bot.mean(axis=-1) / max(bg4_lum, 1.0), 0.72, 1.0)
        out[y_cut:ny1, nx0:nx1, :3] = (
            out[y_cut:ny1, nx0:nx1, :3] * p4_sh[..., None] * (1.0 - fg4[..., None]) + p4_bot * fg4[..., None]
        )

    out[..., 3] = 255.0
    return np.clip(out, 0, 255).astype(np.uint8)


def court_neutral_empty_left():
    """Gym court with neutral players on the right and an open left side for newcomer's entrance."""
    return _array_picture(_neutral_court_array(include_newcomer=False))


def court_settled():
    """Gym court with relaxed standing newcomer (p4) and relaxed friendly players (p5)."""
    return _array_picture(_neutral_court_array(include_newcomer=True))


def p2_clean_notebook():
    """p2 with the floor notebook moved cleanly out from under newcomer's trailing sneaker heel."""
    p2 = _rgba("p2")
    H, W = p2.shape[:2]
    out = p2.astype(np.float32)

    sx0, sx1 = int(0.012 * W), int(0.112 * W)
    sy0, sy1 = int(0.876 * H), int(0.956 * H)
    ch, cw = sy1 - sy0, sx1 - sx0
    patch = out[sy0:sy1, sx0:sx1, :3]

    floor_ref = np.median(
        out[sy0:sy1, int(0.35 * W):int(0.48 * W), :3],
        axis=1,
    )

    r_ch, g_ch, b_ch = patch[..., 0], patch[..., 1], patch[..., 2]
    dist_fl = np.linalg.norm(patch - floor_ref[:, None, :], axis=-1)
    ys_abs = np.arange(sy0, sy1)[:, None]
    is_warm = (r_ch - b_ch) > 15.0
    is_below_shoe = ys_abs >= int(0.896 * H)
    is_cool_white = (r_ch > 180.0) & (g_ch > 180.0) & (b_ch > 180.0) & ((r_ch - b_ch) < 8.0) & (ys_abs < int(0.904 * H))
    is_nb = is_warm | (is_below_shoe & (dist_fl > 14.0) & (~is_cool_white))
    nb_erase = is_nb | (is_below_shoe & (~is_cool_white) & _dilate_mask(is_nb, r=max(2, int(0.0025 * W))))
    nb_erase |= (ys_abs >= int(0.912 * H)) & (dist_fl > 6.0)

    fg = is_nb.astype(np.float32)
    pad = np.pad(fg, 1, mode="edge")
    smooth_fg = (
        4.0 * pad[1:-1, 1:-1]
        + 2.0 * (pad[:-2, 1:-1] + pad[2:, 1:-1] + pad[1:-1, :-2] + pad[1:-1, 2:])
        + (pad[:-2, :-2] + pad[:-2, 2:] + pad[2:, :-2] + pad[2:, 2:])
    ) / 16.0
    nb_alpha = np.where((smooth_fg > 0.0) & (smooth_fg < 1.0), smooth_fg, fg)
    nb_rgb = patch.copy()

    erase_f = nb_erase.astype(np.float32)
    ep = np.pad(erase_f, 1, mode="edge")
    erase_s = (
        4.0 * ep[1:-1, 1:-1]
        + 2.0 * (ep[:-2, 1:-1] + ep[2:, 1:-1] + ep[1:-1, :-2] + ep[1:-1, 2:])
        + (ep[:-2, :-2] + ep[:-2, 2:] + ep[2:, :-2] + ep[2:, 2:])
    ) / 16.0
    out[sy0:sy1, sx0:sx1, :3] = (
        patch * (1.0 - erase_s[..., None]) + floor_ref[:, None, :] * erase_s[..., None]
    )

    # Set the lifted notebook neatly on the open gym floor clear of both shoes and bottom plates.
    dx0 = int(0.228 * W)
    dy0 = int(0.796 * H)
    dx1, dy1 = dx0 + cw, dy0 + ch
    if dx1 <= W and dy1 <= H:
        sh_mask = np.zeros((ch, cw), dtype=np.float32)
        shift_y = max(2, int(0.006 * H))
        if shift_y < ch:
            sh_mask[shift_y:, :] = nb_alpha[:-shift_y, :] * 0.24
        dst = out[dy0:dy1, dx0:dx1, :3] * (1.0 - sh_mask[..., None])
        out[dy0:dy1, dx0:dx1, :3] = dst * (1.0 - nb_alpha[..., None]) + nb_rgb * nb_alpha[..., None]

    out[..., 3] = 255.0
    return _array_picture(np.clip(out, 0, 255).astype(np.uint8))


def _place_crop_on_frame(crop_rgba, full_im, x0, x1, y0, y1, H, W, z_index=-5):
    crop_w = (x1 - x0) / W * full_im.width
    cx = full_im.get_left()[0] + ((x0 + x1) / 2.0 / W) * full_im.width
    cy = full_im.get_top()[1] - ((y0 + y1) / 2.0 / H) * full_im.height
    mob = ImageMobject(crop_rgba)
    mob.scale_to_fit_width(crop_w).move_to(point(cx, cy)).set_z_index(z_index)
    return mob


def _players_fg_data(name):
    """Extract a hole-free RGBA foreground cutout of the two players on the right side."""
    if name in _FG_CACHE:
        crop, bounds = _FG_CACHE[name]
        return crop.copy(), bounds
    p1 = _rgba("p1")
    H, W = p1.shape[:2]
    arr = _rgba(name, size=(W, H))
    x0, x1 = int(0.545 * W), int(0.975 * W)
    y0, y1 = int(0.180 * H), int(0.945 * H)
    crop = arr[y0:y1, x0:x1].copy()
    rgb = crop[..., :3].astype(np.float32)
    ch, cw = rgb.shape[:2]

    if name == "p5":
        bg = np.median(arr[int(0.05 * H):int(0.15 * H), int(0.05 * W):int(0.35 * W), :3].astype(np.float32), axis=(0, 1))
        dist = np.linalg.norm(rgb - bg, axis=-1)
        lum = rgb.mean(axis=-1)
        r_ch, b_ch = rgb[..., 0], rgb[..., 2]
        passable = dist < 14.0
        y_sh = max(0, int(0.84 * H) - y0)
        if y_sh < ch:
            passable[y_sh:, :] |= (
                (dist[y_sh:, :] < 24.0)
                & (lum[y_sh:, :] > 28.0)
                & (r_ch[y_sh:, :] < 80.0)
                & ((b_ch[y_sh:, :] - r_ch[y_sh:, :]) > 6.0)
            )
    else:
        y_floor = _detect_floor_y(arr)
        bg = np.median(arr[int(0.05 * H):int(0.15 * H), int(0.32 * W):int(0.46 * W), :3].astype(np.float32), axis=(0, 1))
        y_cut = int(np.clip(y_floor - y0, 0, ch))
        passable = np.zeros((ch, cw), dtype=bool)
        if y_cut > 0:
            dist_w = np.linalg.norm(rgb[:y_cut] - bg, axis=-1)
            passable[:y_cut] = dist_w < 14.0
        if y_cut < ch:
            floor_ref = np.median(arr[y0 + y_cut:y1, int(0.32 * W):int(0.46 * W), :3].astype(np.float32), axis=1)
            fl = rgb[y_cut:]
            dist_f = np.linalg.norm(fl - floor_ref[:, None, :], axis=-1)
            lum_f = fl.mean(axis=-1)
            r_f, b_f = fl[..., 0], fl[..., 2]
            passable[y_cut:] = (dist_f < 16.0) | ((lum_f > 40.0) & (r_f < 135.0) & ((b_f - r_f) > 5.0))
            edge_n = min(4, ch - y_cut)
            passable[y_cut:y_cut + edge_n] |= (r_f[:edge_n] < 135.0) & ((b_f[:edge_n] - r_f[:edge_n]) > 4.0)
        # Keep basketball hoop (top-right) and hoop pole (far right above floor) in the background layer.
        hx = max(0, int(0.892 * W) - x0)
        hy = max(0, int(0.340 * H) - y0)
        if hx < cw and hy > 0:
            passable[:hy, hx:] = True
        px_pole = max(0, int(0.968 * W) - x0)
        py_pole = min(ch, y_cut + max(4, int(0.015 * H)))
        if px_pole < cw and py_pole > 0:
            passable[:py_pole, px_pole:] = True

    ext_bg = _exterior_bg_mask(passable)
    if name == "p5":
        # Clear the tiny enclosed background triangle between taller boy's left elbow and waist.
        ax0, ax1 = max(0, int(0.715 * W) - x0), min(cw, int(0.775 * W) - x0)
        ay0, ay1 = max(0, int(0.440 * H) - y0), min(ch, int(0.560 * H) - y0)
        if ax1 > ax0 and ay1 > ay0:
            arm_dist = np.linalg.norm(rgb[ay0:ay1, ax0:ax1] - bg, axis=-1)
            ext_bg[ay0:ay1, ax0:ax1] |= arm_dist < 10.0

    fg = (~ext_bg).astype(np.float32)
    pad = np.pad(fg, 1, mode="edge")
    smooth_fg = (
        4.0 * pad[1:-1, 1:-1]
        + 2.0 * (pad[:-2, 1:-1] + pad[2:, 1:-1] + pad[1:-1, :-2] + pad[1:-1, 2:])
        + (pad[:-2, :-2] + pad[:-2, 2:] + pad[2:, :-2] + pad[2:, 2:])
    ) / 16.0
    edge = (smooth_fg > 0.0) & (smooth_fg < 1.0)
    alpha = np.where(edge, smooth_fg, fg)
    crop[..., 3] = np.clip(alpha * 255.0, 0, 255).astype(np.uint8)
    bounds = (x0, x1, y0, y1, H, W)
    _FG_CACHE[name] = (crop, bounds)
    return crop.copy(), bounds


def players_fg(name, ref_im, z_index=-2):
    """Registered foreground cutout of the two players so the in-group circle sits cleanly behind them."""
    crop, (x0, x1, y0, y1, H, W) = _players_fg_data(name)
    return _place_crop_on_frame(crop, ref_im, x0, x1, y0, y1, H, W, z_index=z_index)


def newcomer_walk_sprite(ref_im):
    """Movable cutout of the calm standing newcomer from p4 for walking onto the court."""
    p1 = _rgba("p1")
    H, W = p1.shape[:2]
    p4 = _rgba("p4", size=(W, H))
    y_floor = _detect_floor_y(p1)
    bg1 = np.median(p1[int(0.05 * H):int(0.15 * H), int(0.32 * W):int(0.46 * W), :3].astype(np.float32), axis=(0, 1))
    bg4 = np.median(p4[int(0.05 * H):int(0.15 * H), int(0.32 * W):int(0.46 * W), :3].astype(np.float32), axis=(0, 1))

    x0, x1 = int(0.03 * W), int(0.23 * W)
    y0, y1 = int(0.20 * H), int(0.94 * H)
    crop = p4[y0:y1, x0:x1].astype(np.float32)
    ch, cw = crop.shape[:2]
    y_cut_local = max(1, (y_floor - int(0.025 * H)) - y0)

    # Above floor margin: match p1 wall color and feather outer edges cleanly.
    top_rgb = crop[:y_cut_local, :, :3]
    near_bg = np.linalg.norm(top_rgb - bg4, axis=-1) < 16.0
    crop[:y_cut_local, :, :3] = np.where(near_bg[..., None], np.clip(top_rgb + (bg1 - bg4), 0, 255), top_rgb)
    alpha_top = _feather_rect(y_cut_local, cw, max(8, int(0.010 * W)), top=True, bottom=False, left=True, right=True)

    # Below floor margin: key out dark-slate background so khaki pants & white sneakers step over the gym floor.
    bot_rgb = crop[y_cut_local:, :, :3]
    dist_bot = np.linalg.norm(bot_rgb - bg4, axis=-1)
    alpha_bot = np.clip((dist_bot - 16.0) / 14.0, 0.0, 1.0)

    alpha = np.vstack([alpha_top, alpha_bot])
    crop[..., 3] = np.clip(alpha * 255.0, 0, 255)
    return _place_crop_on_frame(crop.astype(np.uint8), ref_im, x0, x1, y0, y1, H, W, z_index=-5)


def newcomer_ask_sprite(ref_im):
    """Registered cutout of the asking newcomer from p1 (raised hand & notebook)."""
    p1 = _rgba("p1")
    H, W = p1.shape[:2]
    x0, x1 = int(0.02 * W), int(0.29 * W)
    y0, y1 = int(0.18 * H), int(0.95 * H)
    crop = p1[y0:y1, x0:x1].copy()
    alpha = _feather_rect(y1 - y0, x1 - x0, max(8, int(0.010 * W)), top=True, bottom=True, left=True, right=True)
    crop[..., 3] = np.clip(alpha * 255.0, 0, 255).astype(np.uint8)
    return _place_crop_on_frame(crop, ref_im, x0, x1, y0, y1, H, W, z_index=-4)


def bystander_court():
    """p6 bystanders by a subtle gym wall looking toward the newcomer, barrier gap, and two players on court."""
    p6 = _rgba("p6")
    H, W = p6.shape[:2]
    p1 = _rgba("p1", size=(W, H))
    out = p6.astype(np.float32)

    bg1 = np.median(p1[int(0.05 * H):int(0.15 * H), int(0.32 * W):int(0.46 * W), :3].astype(np.float32), axis=(0, 1))
    bg6 = np.median(p6[int(0.05 * H):int(0.15 * H), int(0.70 * W):int(0.95 * W), :3].astype(np.float32), axis=(0, 1))

    # Subtle muted school gym wall behind the five classmates and bleachers.
    wall_h = int(0.74 * H)
    wall_w = int(0.70 * W)
    wall_dist = np.linalg.norm(p6[:wall_h, :wall_w, :3].astype(np.float32) - bg6, axis=-1)
    wall_bg = _exterior_bg_mask(wall_dist < 12.0, top_only=True)
    fade_x = np.ones((1, wall_w), dtype=np.float32)
    fx_start = int(0.58 * W)
    if wall_w > fx_start:
        fade_x[:, fx_start:] = np.linspace(1.0, 0.0, wall_w - fx_start, dtype=np.float32)[None, :]
    wm = wall_bg.astype(np.float32) * fade_x

    # Lower gym-wall wainscoting band and horizontal trim rail behind the bleachers.
    y_rail = int(0.46 * H)
    wall_boost = np.zeros((wall_h, wall_w), dtype=np.float32)
    wall_boost[y_rail:, :] += 6.0
    wall_boost[max(0, y_rail - 1):min(wall_h, y_rail + 2), :] += 12.0
    for frac in (0.14, 0.30, 0.46, 0.60):
        px_seam = int(frac * W)
        if 1 <= px_seam < wall_w - 1:
            wall_boost[int(0.06 * H):, px_seam - 1:px_seam + 1] += 6.5
    out[:wall_h, :wall_w, :3] = np.clip(
        out[:wall_h, :wall_w, :3] + (wall_boost * wm)[..., None], 0, 255
    )

    # Compacted midground court view in the right third keeping the excluded newcomer, gap, and two players in frame.
    sy0, sy1 = int(0.080 * H), int(0.920 * H)
    nx0, nx1 = int(0.030 * W), int(0.280 * W)
    mx0, mx1 = int(0.350 * W), int(0.430 * W)
    px0, px1 = int(0.580 * W), int(0.998 * W)
    s_new = p1[sy0:sy1, nx0:nx1, :3].astype(np.float32)
    s_gap = p1[sy0:sy1, mx0:mx1, :3].astype(np.float32)
    s_ply = p1[sy0:sy1, px0:px1, :3].astype(np.float32)
    b = max(2, int(0.004 * W))
    t = np.linspace(0.0, 1.0, b, dtype=np.float32)[None, :, None]
    s_new_gap = s_new[:, -b:, :] * (1.0 - t) + s_gap[:, :b, :] * t
    s_gap_ply = s_gap[:, -b:, :] * (1.0 - t) + s_ply[:, :b, :] * t
    strip = np.concatenate([
        s_new[:, :-b, :],
        s_new_gap,
        s_gap[:, b:-b, :],
        s_gap_ply,
        s_ply[:, b:, :],
    ], axis=1)

    dx0, dx1 = int(0.658 * W), W
    dw = dx1 - dx0
    scale = dw / float(strip.shape[1])
    dh = min(H - int(0.255 * H), int(round(strip.shape[0] * scale)))
    dy0, dy1 = int(0.255 * H), int(0.255 * H) + dh

    resample = getattr(Image, "Resampling", Image).LANCZOS
    court_im = Image.fromarray(np.clip(strip, 0, 255).astype(np.uint8)).resize((dw, dh), resample)
    court_rgb = np.asarray(court_im, dtype=np.float32)
    near_bg1 = np.linalg.norm(court_rgb - bg1, axis=-1) < 16.0
    court_rgb = np.where(near_bg1[..., None], np.clip(court_rgb + (bg6 - bg1), 0, 255), court_rgb)
    # Soft atmospheric depth so foreground bystanders stay primary while newcomer & players remain clear.
    court_rgb = court_rgb * 0.86 + bg6 * 0.14

    feather = _feather_rect(dh, dw, max(10, int(0.018 * W)), top=True, bottom=True, left=True, right=False)
    dst_rgb = p6[dy0:dy1, dx0:dx1, :3].astype(np.float32)
    xs_abs = np.arange(dx0, dx1)[None, :]
    dst_open = (np.linalg.norm(dst_rgb - bg6, axis=-1) < 16.0) | (xs_abs >= int(0.680 * W))
    alpha = feather * dst_open.astype(np.float32)
    out[dy0:dy1, dx0:dx1, :3] = out[dy0:dy1, dx0:dx1, :3] * (1.0 - alpha[..., None]) + court_rgb * alpha[..., None]

    out[..., 3] = 255.0
    return _array_picture(np.clip(out, 0, 255).astype(np.uint8))


def bystander_overlays():
    """Midground blue ring and red barrier aligned to the compacted exclusion scene in bystander_court()."""
    mini_ring = club_ring(width=2.28, height=2.40, cx=5.55, cy=0.16, stroke=2.6, z_index=-3)
    mini_ring.set_stroke(BLUE, 2.6, opacity=0.85)
    mini_gate = gate(x=4.13, y=0.05, width=0.38, height=1.28).set_z_index(4)
    mini_gate.set_opacity(0.92)
    return VGroup(mini_ring, mini_gate)


def picture(path):
    im = ImageMobject(str(path))
    im.scale_to_fit_width(config.frame_width)
    if im.height < config.frame_height:
        im.scale_to_fit_height(config.frame_height)
    im.move_to(ORIGIN).set_z_index(-6)
    return im


def px(im, x, y):
    """Pixel (x, y) on the picture -> point in the scene."""
    H, W = im.pixel_array.shape[0], im.pixel_array.shape[1]
    return im.get_corner(UL) + RIGHT * (x / W) * im.width + DOWN * (y / H) * im.height


def img(name):
    return picture(IMG_DIR / f"{name}.png")


def newcomer_cover_pos(p4_im):
    """Center of the newcomer's full silhouette in p4, anchored to redo/landmarks.json."""
    top_pt = px(p4_im, *L["p4"]["head_top"])
    bot_pt = px(p4_im, *L["p4"]["foot_left"])
    return point(top_pt[0], 0.5 * (top_pt[1] + bot_pt[1]))


def slab(w, h, x, y, color, radius=0.12):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_width=0,
        fill_color=color, fill_opacity=1,
    ).move_to(point(x, y))


def plate(text, color, x, y, size=30, ground=SLATE, pad=0.22):
    label = boxed_label(text, color=color, size=size, pad=pad, fill_opacity=1)
    label.box.set_fill(ground, opacity=1)
    return label.move_to(point(x, y)).set_z_index(6)


def notebook_plate(x=-3.20, y=-0.82, size=30, muted=False):
    label = boxed_label("Robotics", color=GOLD, size=size, pad=0.30, fill_opacity=1)
    label.box.set_fill(DEEP_GOLD, opacity=0.88 if muted else 1.0)
    if muted:
        label.box.set_stroke(GOLD, width=1.8, opacity=0.65)
    label.label.shift(RIGHT * 0.04)
    spine = slab(0.08, label.box.height - 0.18, label.box.get_left()[0] + 0.09, 0, GOLD, radius=0.03)
    spine.set_fill(GOLD, opacity=0.65 if muted else 1.0)
    spine.set_z_index(7)
    spine.layout_ok = True
    label.add(spine)
    return label.move_to(point(x, y)).set_z_index(6)


def opening_notebook(x=-3.75, y=0.08):
    """Crisp dark-amber hardcover notebook icon matching the student's notebook during the opening question."""
    cover = slab(0.96, 1.32, x + 0.05, y, COVER_AMBER, radius=0.08)
    spine = slab(0.21, 1.30, x - 0.36, y, SPINE_AMBER, radius=0.04)
    pages = slab(0.64, 0.09, x + 0.09, y + 0.58, TEXT, radius=0.025)
    band = slab(0.54, 0.08, x + 0.09, y - 0.12, GOLD, radius=0.02)
    return VGroup(cover, spine, pages, band).rotate(-8 * DEGREES).set_z_index(5)


def court_dust(seed="gym", count=16):
    """Subtle drifting gym-dust motes so held frames stay gently alive."""
    rng = random.Random(seed)
    W, H = config.frame_width, config.frame_height
    motes = VGroup()
    for _ in range(count):
        d = Dot(
            radius=rng.uniform(0.02, 0.042),
            color=rng.choice([TEXT, GREY, GOLD]),
        ).set_opacity(rng.uniform(0.10, 0.24))
        d.move_to(point(rng.uniform(-W / 2, W / 2), rng.uniform(-H / 2, H / 2)))
        d.v = (rng.uniform(-0.08, 0.08), rng.uniform(0.04, 0.13))

        def drift(m, dt, W=W, H=H):
            m.shift([m.v[0] * dt, m.v[1] * dt, 0.0])
            if m.get_y() > H / 2 + 0.1:
                m.shift(DOWN * (H + 0.2))
            if abs(m.get_x()) > W / 2 + 0.1:
                m.shift(LEFT * (W + 0.2) * (1 if m.get_x() > 0 else -1))

        d.add_updater(drift)
        motes.add(d)
    motes.set_z_index(1)
    motes.layout_ok = True
    return motes


def club_ring_parts(width=6.25, height=6.10, cx=GROUP_X, cy=GROUP_Y, open_side=False, stroke=4.5, z_index=-4):
    """Return (main_arc, gap_arc) so the in-group circle opens/closes in place without collapsing."""
    angle = 0.56
    main_arc = Arc(start_angle=PI + angle, angle=TAU - 2 * angle)
    gap_arc = Arc(start_angle=PI - angle, angle=2 * angle)
    for part in (main_arc, gap_arc):
        part.stretch(width / 2, 0, about_point=ORIGIN).stretch(height / 2, 1, about_point=ORIGIN)
        part.shift(point(cx, cy))
        part.set_stroke(GREEN if open_side else BLUE, stroke).set_z_index(z_index)
    return main_arc, gap_arc


def club_ring(width=6.25, height=6.10, cx=GROUP_X, cy=GROUP_Y, open_side=False, stroke=4.5, z_index=-4):
    angle = 0.56
    line = Arc(start_angle=PI + angle, angle=TAU - 2 * angle) if open_side else Circle()
    line.stretch(width / 2, 0, about_point=ORIGIN).stretch(height / 2, 1, about_point=ORIGIN)
    line.shift(point(cx, cy))
    return line.set_stroke(GREEN if open_side else BLUE, stroke).set_z_index(z_index)


def gate(x=GATE_X, y=-0.82, width=1.04, height=3.02):
    """Solid red blocking wall barrier with a 'do not enter' emblem (no ladder rungs)."""
    panel = RoundedRectangle(
        width=width, height=height, corner_radius=0.09,
        stroke_color=RED, stroke_width=4.0,
        fill_color="#8C2B32", fill_opacity=1.0,
    ).move_to(point(x, y))
    cap_h = min(0.20, height * 0.085)
    cap_w = width
    top_cap = slab(cap_w, cap_h, x, y + height / 2 - cap_h / 2, RED, radius=0.05)
    base_cap = slab(cap_w, cap_h, x, y - height / 2 + cap_h / 2, RED, radius=0.05)
    recess = slab(max(0.18, width - 0.24), max(0.60, height - 0.58), x, y, "#6D2127", radius=0.06)
    r = min(width * 0.34, 0.33)
    emblem_ring = Circle(
        radius=r, stroke_color="#FFD6D2", stroke_width=max(3.2, r * 13.0),
        fill_color=DEEP_RED, fill_opacity=1.0,
    ).move_to(point(x, y))
    emblem_bar = slab(r * 1.18, r * 0.36, x, y, "#FFD6D2", radius=0.03)
    emblem = VGroup(recess, emblem_ring, emblem_bar)
    return VGroup(panel, top_cap, base_cap, emblem).set_z_index(4)


def gate_label(x=GATE_X, y=1.38):
    return plate("Teams full", RED, x, y, size=30, ground=DEEP_RED)


def question_badge(x, y, w=1.22, h=1.26, font_size=82):
    box = slab(w, h, x, y, GOLD, radius=0.22)
    mark = T("?", size=font_size, color=BG, weight=BOLD).move_to(point(x, y))
    return VGroup(box, mark).set_z_index(6)


def smooth_trace(pts, color=TEAL, width=4.2, opacity=0.72):
    core = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
    core.set_points_smoothly([np.array(p, dtype=float) for p in pts])
    glow = core.copy().set_stroke(color=color, width=width * 2.8, opacity=opacity * 0.28)
    return VGroup(glow, core).set_z_index(4)


def draw_trace(trace, run_time=0.55):
    return AnimationGroup(Create(trace[0]), Create(trace[1]), run_time=run_time)


def send_pulse(scene, trace, seconds=0.90, color=TEAL, scale=1.0):
    core = trace[1]
    progress = ValueTracker(0.0)

    def comet():
        f = progress.get_value()
        g = VGroup()
        for i in range(5, -1, -1):
            u = float(np.clip(f * 1.15 - i * 0.028, 0.0, 1.0))
            env = min(1.0, u * 16.0, (1.0 - u) * 16.0)
            if env <= 0.01:
                continue
            pos = core.point_from_proportion(u)
            r = max(0.02, (0.13 - i * 0.014) * scale)
            g.add(Dot(pos, radius=r, color=color, fill_opacity=env * (0.90 - i * 0.12), stroke_width=0))
        u0 = float(np.clip(f * 1.15, 0.0, 1.0))
        env0 = min(1.0, u0 * 16.0, (1.0 - u0) * 16.0)
        if env0 > 0.01:
            pos0 = core.point_from_proportion(u0)
            g.add(Dot(pos0, radius=0.22 * scale, color=color, fill_opacity=0.25 * env0, stroke_width=0))
            g.add(Dot(pos0, radius=0.055 * scale, color=TEXT, fill_opacity=0.92 * env0, stroke_width=0))
        g.set_z_index(8)
        return g

    packet = always_redraw(comet)
    scene.add(packet)
    scene.play(progress.animate.set_value(1.0), run_time=seconds, rate_func=linear)
    scene.remove(packet)


def ripple_ring(scene, center, color, r0=0.12, r1=0.52, seconds=0.80, stroke_w=4.5):
    p = ValueTracker(0.0)

    def mk():
        v = float(np.clip(p.get_value(), 0.0, 1.0))
        op = (1.0 - v) * min(1.0, v * 8.0)
        if op <= 0.01:
            return VGroup()
        ring = Circle(
            radius=r0 + (r1 - r0) * v, color=color,
            stroke_width=stroke_w * (1.0 - 0.45 * v), stroke_opacity=op,
        ).move_to(center).set_z_index(8)
        return ring

    mob = always_redraw(mk)
    scene.add(mob)
    scene.play(p.animate.set_value(1.0), run_time=seconds, rate_func=rush_from)
    scene.remove(mob)


def clue_inset_panel(cx=-4.30, cy=0.55):
    """Flat notebook-clue inset card placed in the empty left third of p3."""
    card = RoundedRectangle(
        width=3.10, height=2.85, corner_radius=0.20,
        stroke_color=GOLD, stroke_width=2.5, fill_color=INK, fill_opacity=0.94,
    ).move_to(point(cx, cy))
    cover = slab(0.86, 1.18, cx + 0.04, cy + 0.42, COVER_AMBER, radius=0.07)
    spine = slab(0.19, 1.16, cx - 0.32, cy + 0.42, SPINE_AMBER, radius=0.04)
    pages = slab(0.58, 0.08, cx + 0.08, cy + 0.94, TEXT, radius=0.025)
    book_icon = VGroup(cover, spine, pages).rotate(-10 * DEGREES)
    label = T("Robotics", size=32, color=GOLD, weight=BOLD).move_to(point(cx, cy - 0.85))
    g = VGroup(card, book_icon, label).set_z_index(5)
    return g


def leader_line(start_pt, end_pt, color=GOLD):
    line = Line(start_pt, end_pt, color=color, stroke_width=3.0, stroke_opacity=0.88)
    tip = Dot(end_pt, radius=0.07, color=color)
    return VGroup(line, tip).set_z_index(5)


def fast_arrow(x0=-1.60, x1=1.80, y=2.55, stroke_width=15):
    return Arrow(
        point(x0, y), point(x1, y), buff=0, color=GOLD,
        stroke_width=stroke_width, max_tip_length_to_length_ratio=0.20,
    ).set_z_index(5)


def stamp(face, x, y):
    """Both sides of the same physical stamp share dimensions and placement."""
    warm = face == "Math whiz"
    border = GOLD if warm else RED
    surface = slab(3.36, 1.98, x, y, GOLD)
    face_ground = {"Math whiz": "#785A20", "No sports": "#53302B", "Stereotype": DEEP_GOLD}
    inset = slab(3.10, 1.74, x, y, face_ground[face])
    band = slab(2.86, 0.13, x, y + 0.68, "#F6CF69" if warm else border, radius=0.05)
    footer = slab(2.86, 0.09, x, y - 0.72, "#F6CF69" if warm else border, radius=0.04)
    body = VGroup(surface, inset, band, footer).set_z_index(4)
    label = T(face, size=40, color=TEXT, weight=BOLD).move_to(point(x, y)).set_z_index(5)
    return VGroup(body, label)


def skill_cards(y=-0.55):
    """Three individual-skill cards shown beside the newcomer before 'No sports' covers her."""
    cards = VGroup()
    xs = (-2.25, -0.30, 1.65)
    names = ("Passing", "Teamwork", "Hustle")
    for x, name in zip(xs, names):
        box = RoundedRectangle(
            width=1.76, height=1.56, corner_radius=0.14,
            stroke_color=TEAL, stroke_width=2.5, fill_color=DEEP_TEAL, fill_opacity=0.94,
        ).move_to(point(x, y))
        iy = y + 0.22
        if name == "Passing":
            ball_c = Circle(radius=0.23, stroke_color=INK, stroke_width=2, fill_color="#DF833C", fill_opacity=1).move_to(point(x - 0.14, iy))
            seam_h = Line(point(x - 0.35, iy), point(x + 0.07, iy), color=INK, stroke_width=1.8)
            seam_v = ArcBetweenPoints(point(x - 0.14, iy - 0.21), point(x - 0.14, iy + 0.21), angle=0.9, color=INK, stroke_width=1.8)
            arc = CurvedArrow(point(x + 0.14, iy - 0.06), point(x + 0.46, iy + 0.18), angle=-0.55, tip_length=0.13, color=TEAL, stroke_width=3.2)
            icon = VGroup(ball_c, seam_h, seam_v, arc)
        elif name == "Teamwork":
            pts = [point(x, iy + 0.24), point(x - 0.28, iy - 0.18), point(x + 0.28, iy - 0.18)]
            links = VGroup(
                Line(pts[0], pts[1], color=TEAL, stroke_width=3.2),
                Line(pts[1], pts[2], color=TEAL, stroke_width=3.2),
                Line(pts[2], pts[0], color=TEAL, stroke_width=3.2),
            )
            nodes = VGroup(*[Dot(p, radius=0.10, color=TEXT, stroke_color=TEAL, stroke_width=2.5) for p in pts])
            icon = VGroup(links, nodes)
        else:
            chevrons = VGroup()
            for dx in (-0.28, -0.02, 0.24):
                ch = VMobject(stroke_color=TEAL, stroke_width=4.5, fill_opacity=0)
                ch.set_points_as_corners([
                    point(x + dx - 0.10, iy + 0.22),
                    point(x + dx + 0.10, iy),
                    point(x + dx - 0.10, iy - 0.22),
                ])
                chevrons.add(ch)
            icon = chevrons
        label = T(name, size=22, color=TEXT, weight=BOLD).move_to(point(x, y - 0.44))
        cards.add(VGroup(box, icon, label))
    return cards.set_z_index(3)


def check_interrupt_cue():
    """Teal/green 'Check facts' badge and vertical pause bars interrupting the shortcut on court."""
    check_plate = plate("Check facts", TEAL, -0.58, 2.72, size=28, ground=DEEP_TEAL)
    badge_bg = Circle(
        radius=0.42, stroke_color=GREEN, stroke_width=4.5,
        fill_color=DEEP_GREEN, fill_opacity=1.0,
    ).move_to(point(-0.58, 1.75))
    tick = VMobject(stroke_color=TEXT, stroke_width=5.5, fill_opacity=0)
    tick.set_points_as_corners([
        point(-0.77, 1.74),
        point(-0.63, 1.59),
        point(-0.37, 1.91),
    ])
    badge = VGroup(badge_bg, tick).set_z_index(6)
    pause_bars = VGroup(
        slab(0.11, 1.12, 0.16, 0.25, GREEN, radius=0.04),
        slab(0.11, 1.12, 0.40, 0.25, GREEN, radius=0.04),
    ).set_z_index(6)
    return check_plate, badge, pause_bars


def level_no_bias_cue(x=-3.15):
    """Clean level-scale indicator illustrating 'many people show no bias' above the balance beam."""
    lbl = plate("Many show no bias", TEAL, x, 1.40, size=26, ground=DEEP_TEAL)
    bar = Line(point(x - 1.05, 0.70), point(x + 1.05, 0.70), color=TEAL, stroke_width=4.5)
    left_w = Dot(point(x - 0.90, 0.70), radius=0.09, color=TEAL)
    right_w = Dot(point(x + 0.90, 0.70), radius=0.09, color=TEAL)
    pivot_tri = Polygon(
        point(x - 0.14, 0.50), point(x + 0.14, 0.50), point(x, 0.68),
        stroke_width=0, fill_color=TEAL, fill_opacity=0.9,
    )
    icon = VGroup(bar, left_w, right_w, pivot_tri).set_z_index(6)
    return VGroup(lbl, icon)


def prediction():
    """The predict scene ends on the exact composition held for the pause and reveal."""
    p = Group()
    p.bg = img("p4")
    p.scope = watermark()
    p.stamp = stamp("Math whiz", 0.35, -0.55)
    p.grade = plate("Grade 8", GOLD, 0.35, 1.12, size=36, ground=DEEP_GOLD)
    p.question = question_card(QUESTION, y=3.24, size=38, max_w=11.0)
    p.question.move_to(point(0.0, 3.24)).set_z_index(6)
    p.options = VGroup(
        plate("Harmless", TEXT, -2.05, 2.25, size=33, ground=WALL),
        plate("Stereotype", TEXT, 2.55, 2.25, size=33, ground=WALL),
    )
    p.markers = VGroup()
    for choice in p.options:
        ring = Circle(radius=0.28, stroke_width=0, fill_color=TEXT, fill_opacity=1)
        blank = Circle(radius=0.14, stroke_width=0, fill_color=WALL, fill_opacity=1)
        p.markers.add(VGroup(ring, blank).next_to(choice, LEFT, buff=0.18).set_z_index(6))
    p.add(p.bg, p.scope, p.stamp, p.grade, p.question, p.options, p.markers)
    return p


def chosen_door(x=4.95):
    frame = slab(2.20, 3.00, x, -0.55, TEAL)
    opening = slab(1.96, 2.76, x, -0.55, DEEP_TEAL, radius=0.08)
    leaf = Polygon(
        point(x + 0.22, 0.72), point(x + 0.92, 0.80),
        point(x + 0.92, -1.90), point(x + 0.22, -1.78),
        fill_color="#1E525B", fill_opacity=0.95, stroke_color=TEAL, stroke_width=1.8,
    )
    knob = Dot(point(x + 0.36, -0.58), radius=0.07, color=TEAL)
    threshold = slab(2.36, 0.12, x, -2.02, TEAL, radius=0.04)
    label = plate("Chosen role", TEAL, x, 1.52, size=32, ground=DEEP_TEAL)
    return VGroup(frame, opening, leaf, knob, threshold, label).set_z_index(2)


def group_tag(x=GATE_X, y=0.25):
    tag = boxed_label("Robotics", color=GOLD, size=36, pad=0.32, fill_opacity=1)
    tag.box.set_fill(GOLD, opacity=1)
    tag.label.set_color(BG)
    return tag.move_to(point(x, y)).set_z_index(6)


def bias_beam():
    pivot = point(-3.15, -1.45)
    fulcrum = Polygon(
        point(-3.58, -2.35), point(-2.72, -2.35), pivot,
        stroke_width=0, fill_color=LINEWORK, fill_opacity=1,
    ).set_z_index(3)
    plank = slab(4.80, 0.24, pivot[0], pivot[1], TEXT, radius=0.07)
    left_box = slab(1.44, 0.56, -4.83, -1.04, GREY, radius=0.10)
    left_box.layout_ok = True
    left_lbl = T("Other", size=22, color=BG, weight=BOLD).move_to(left_box.get_center())
    right_box = slab(1.62, 0.56, -1.56, -1.04, BLUE, radius=0.10)
    right_box.layout_ok = True
    right_lbl = T("In-group", size=22, color=BG, weight=BOLD).move_to(right_box.get_center())
    beam = VGroup(plank, left_box, left_lbl, right_box, right_lbl).set_z_index(4)
    axle = Dot(pivot, radius=0.10, color=BG).set_z_index(5)
    return fulcrum, beam, axle, pivot


def _s07_final_group():
    """Exact end frame of S07Ingroup used for a direct cross-fade into S08PrejudiceDiscrimination."""
    p5 = _array_picture(_opaque_rgba("p5"))
    fg_p5 = players_fg("p5", p5)
    ring = club_ring(width=5.65, height=5.70, cx=3.35, cy=-0.55, stroke=8, z_index=-4).set_fill(BLUE, opacity=0.32)
    dashes = VGroup(*[
        Arc(start_angle=i * TAU / 18, angle=0.19, radius=1, color=BLUE, stroke_width=3)
        for i in range(18)
    ])
    dashes.stretch_to_fit_width(5.15).stretch_to_fit_height(5.20).move_to(point(3.35, -0.55)).set_z_index(-3)
    name = T("In-group", size=36, color=BLUE, weight=BOLD).move_to(point(3.35, 3.48)).set_z_index(6)
    fulcrum, beam, axle, pivot = bias_beam()
    beam.rotate(-12 * DEGREES, about_point=pivot)
    avg = T("Average judgment", size=32, color=TEXT, weight=BOLD).move_to(point(-3.15, 2.48)).set_z_index(6)
    example = T("One example", size=24, color=GREY).move_to(point(-1.50, -2.72)).set_z_index(6)
    meaningful = plate("Noticeable & meaningful", BLUE, -3.15, 1.35, size=26, ground=DEEP_BLUE)
    return Group(p5, fg_p5, ring, dashes, name, fulcrum, beam, axle, avg, example, meaningful)


def step_block(x, label, detail, color, fill):
    body = slab(3.26, 4.48, x, -0.05, fill, radius=0.24)
    header = slab(2.94, 0.12, x, 1.88, color, radius=0.055)
    title_size = 27 if len(label) > 11 else 32
    name = T(label, size=title_size, color=color, weight=BOLD)
    if name.width > 2.86:
        name.scale_to_fit_width(2.86)
    name.move_to(point(x, 1.37))
    meaning = T(detail, size=29).move_to(point(x, 0.80))
    return VGroup(body, header, name, meaning).set_z_index(1)


def dotted_arrow(x):
    dots = VGroup(*[
        Dot(point(x - 0.78 + i * 0.19, -0.12), radius=0.039, color=TEXT)
        for i in range(4)
    ])
    tip = Triangle(fill_color=TEXT, fill_opacity=1, stroke_width=0).scale(0.105).rotate(-PI / 2)
    tip.move_to(point(x - 0.02, -0.12))
    return VGroup(dots, tip).move_to(point(x, -0.12)).set_z_index(3)


def arrow_caption(x, y=0.50):
    """Compact centered two-line 'Can lead to' label positioned directly above a dotted arrow."""
    return VGroup(
        T("Can", size=24, color=TEXT),
        T("lead to", size=24, color=TEXT),
    ).arrange(DOWN, buff=0.06).move_to(point(x, y)).set_z_index(5)


def jersey(x, y):
    """Distinct rival-school varsity jersey in royal purple with bold gold and deep-purple stripes."""
    pts = [
        (-0.43, 0.59), (-0.24, 0.71), (-0.12, 0.51), (0.12, 0.51), (0.24, 0.71),
        (0.43, 0.59), (0.68, 0.32), (0.53, 0.11), (0.36, 0.20), (0.36, -0.66),
        (-0.36, -0.66), (-0.36, 0.20), (-0.53, 0.11), (-0.68, 0.32),
    ]
    shirt = Polygon(
        *[point(x + dx, y + dy) for dx, dy in pts],
        fill_color=RIVAL, fill_opacity=1, stroke_color=RIVAL_DARK, stroke_width=2.0,
    )
    collar = ArcBetweenPoints(
        point(x - 0.21, y + 0.65), point(x + 0.21, y + 0.65),
        angle=1.35, color=RIVAL_TRIM, stroke_width=4.5,
    )
    stripe_top = slab(0.68, 0.13, x, y + 0.05, RIVAL_TRIM, radius=0.03)
    stripe_mid = slab(0.68, 0.11, x, y - 0.10, RIVAL_DARK, radius=0.03)
    stripe_bot = slab(0.68, 0.10, x, y - 0.24, RIVAL_TRIM, radius=0.03)
    crest = Polygon(
        point(x, y + 0.39), point(x + 0.12, y + 0.27),
        point(x, y + 0.16), point(x - 0.12, y + 0.27),
        fill_color=RIVAL_TRIM, fill_opacity=1, stroke_width=0,
    )
    return VGroup(shirt, collar, stripe_top, stripe_mid, stripe_bot, crest).scale(0.86, about_point=point(x, y)).set_z_index(3)


def rejection_cue(x=-0.64, y=-0.65):
    """Clear red prohibition emblem and push-away chevrons rejecting the rival jersey."""
    r = 0.27
    ring = Circle(radius=r, stroke_color=RED, stroke_width=4.5, fill_color=DEEP_RED, fill_opacity=1.0).move_to(point(x, y))
    d = r * 0.66
    slash = Line(point(x - d, y + d), point(x + d, y - d), color=RED, stroke_width=4.5)
    chevrons = VGroup()
    for dx in (0.40, 0.56):
        ch = VMobject(stroke_color=RED, stroke_width=3.8, fill_opacity=0)
        ch.set_points_as_corners([
            point(x + dx - 0.07, y + 0.16),
            point(x + dx + 0.07, y),
            point(x + dx - 0.07, y - 0.16),
        ])
        chevrons.add(ch)
    return VGroup(ring, slash, chevrons).set_z_index(4)


def newcomer_inset(x=3.82, y=-0.92, height=2.02):
    """Framed portrait crop of newcomer from p4 with clean breathing room inside the card."""
    src = ImageMobject(str(IMG_DIR / "p4.png"))
    arr = src.pixel_array
    H, W = arr.shape[0], arr.shape[1]
    crop_arr = arr[int(0.22 * H):int(0.94 * H), int(0.04 * W):int(0.22 * W)]
    crop = ImageMobject(crop_arr)
    crop.scale_to_fit_height(height).move_to(point(x, y)).set_z_index(3)
    frame = RoundedRectangle(
        width=crop.width + 0.14, height=crop.height + 0.14, corner_radius=0.12,
        stroke_color=TEAL, stroke_width=2.0, stroke_opacity=0.75, fill_color=SLATE, fill_opacity=1,
    ).move_to(point(x, y)).set_z_index(2)
    return Group(frame, crop)


def chain(closed=True):
    """The three-step schematic chain before and during the rewind."""
    c = Group()
    c.scope = watermark()
    c.belief = step_block(BELIEF, "Stereotype", "Belief", GOLD, DEEP_GOLD)
    c.attitude = step_block(ATTITUDE, "Prejudice", "Unfair attitude", RED, DEEP_RED)
    c.action = step_block(ACTION, "Discrimination", "Unfair action", RED, DEEP_RED)
    tag_bg = slab(2.24, 1.15, BELIEF, -0.70, GOLD, radius=0.20).set_z_index(3)
    tag_lbl = T("Robotics", size=26, color=BG, weight=BOLD)
    if tag_lbl.width > 1.50:
        tag_lbl.scale_to_fit_width(1.50)
    tag_lbl.move_to(point(BELIEF + 0.16, -0.70)).set_z_index(4)
    c.tag = VGroup(tag_bg, tag_lbl)
    c.hole = Dot(point(BELIEF - 0.84, -0.70), radius=0.10, color=DEEP_GOLD).set_z_index(4)
    c.bubble = VGroup(
        Ellipse(width=2.74, height=1.95, stroke_color=RED, stroke_width=3.5).move_to(point(0, -0.65)),
        Dot(point(-1.00, -1.65), radius=0.09, color=RED),
        Dot(point(-1.14, -1.86), radius=0.05, color=RED),
    ).set_z_index(2)
    c.jersey = jersey(0.56 if closed else -0.08, -0.65)
    c.reject = rejection_cue(-0.64, -0.65)
    c.first_arrow, c.second_arrow = dotted_arrow(-2.325), dotted_arrow(2.325)
    c.can = arrow_caption(-2.325, 0.50)
    c.can2 = arrow_caption(2.325, 0.50)
    c.new = newcomer_inset(3.82, -0.92, height=2.02)
    c.gate = gate(4.92 if closed else 5.72, -0.92, width=0.48, height=2.06).set_z_index(5)
    c.items = Group(
        c.belief, c.attitude, c.action, c.tag, c.hole, c.bubble, c.jersey, c.reject,
        c.first_arrow, c.second_arrow, c.can, c.can2, c.new, c.gate,
    )
    c.add(c.scope, c.items)
    return c


def fair_path():
    return Arrow(
        point(-3.55, -2.20), point(1.05, -1.75), buff=0,
        color=GREEN, stroke_width=10, max_tip_length_to_length_ratio=0.14,
    ).set_z_index(3)


def basketball(x, y, radius=0.41):
    skin = Circle(radius=radius, stroke_width=2, stroke_color=INK, fill_color="#DF833C", fill_opacity=1).move_to(point(x, y))
    seam = Line(point(x - radius + 0.02, y), point(x + radius - 0.02, y), color=INK, stroke_width=2.2)
    curve = ArcBetweenPoints(
        point(x, y - radius + 0.02), point(x, y + radius - 0.02),
        angle=1.10, color=INK, stroke_width=2.2,
    )
    curve_r = ArcBetweenPoints(
        point(x, y - radius + 0.02), point(x, y + radius - 0.02),
        angle=-1.10, color=INK, stroke_width=2.2,
    )
    return VGroup(skin, seam, curve, curve_r).set_z_index(5)


class S00Hook(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        court_bg = court_neutral_empty_left()
        fg_p5 = players_fg("p5", court_bg)
        walk_shift = 0.45
        walk_girl = newcomer_walk_sprite(court_bg).shift(LEFT * walk_shift)
        scope = watermark()
        dust = court_dust("s00")
        self.add(court_bg, fg_p5, walk_girl, dust, scope)

        nb_pt = px(court_bg, *L["p1"]["notebook"])
        nb_start = px(court_bg, *L["p4"]["notebook"]) + LEFT * walk_shift
        book_tag = notebook_plate(-3.25, -0.72, size=30)
        mark = question_badge(-3.25, 0.72, w=0.92, h=0.96, font_size=62)

        self.at("why would")
        self.play(FadeIn(book_tag), GrowFromCenter(mark), run_time=0.65)
        self.play(mark.animate.scale(1.08), run_time=0.80, rate_func=there_and_back)

        self.at("keep someone out")
        ripple_ring(self, nb_start, GOLD, r0=0.35, r1=0.78, seconds=0.95)

        grp = px(court_bg, *L["p5"]["players_group_center"])
        ring = club_ring(width=6.15, height=5.88, cx=grp[0], cy=grp[1] - 0.08)
        walk_p = ValueTracker(0.0)
        walk_start = walk_girl.get_center().copy()

        def _update_walk(mob):
            a = float(walk_p.get_value())
            x = walk_start[0] + walk_shift * smooth(a)
            bob = 0.0 if a >= 1.0 else 0.06 * abs(np.sin(a * 2.0 * PI))
            mob.move_to(np.array([x, walk_start[1] + bob, 0.0]))

        self.at("a new student")
        walk_girl.add_updater(_update_walk)
        self.play(
            FadeOut(mark),
            FadeIn(ring),
            walk_p.animate.set_value(1.0),
            book_tag.animate.move_to(point(nb_pt[0] + 2.02, nb_pt[1] - 0.78)),
            run_time=1.45,
            rate_func=linear,
        )
        walk_girl.remove_updater(_update_walk)
        walk_girl.move_to(walk_start + RIGHT * walk_shift)

        ask_girl = newcomer_ask_sprite(court_bg).set_z_index(-5.5)
        self.at("asked to join")
        self.remove(walk_girl)
        self.add(ask_girl)
        ripple_ring(self, px(court_bg, *L["p1"]["newcomer_palm_left"]), TEAL, r0=0.12, r1=0.52, seconds=0.78)

        self.at("before anyone saw")
        ball_pt = px(court_bg, *L["p5"]["basketball"])
        ball_ring = Circle(radius=0.58, stroke_color=GOLD, stroke_width=5.0, fill_opacity=0).move_to(ball_pt).set_z_index(5)
        ball_glow = Circle(radius=0.66, stroke_color=GOLD, stroke_width=12.0, stroke_opacity=0.25, fill_opacity=0).move_to(ball_pt).set_z_index(4)
        ball_hl = VGroup(ball_glow, ball_ring)
        self.play(FadeIn(ball_hl), run_time=0.35)
        self.play(ball_hl.animate.scale(1.10), run_time=0.65, rate_func=there_and_back)
        self.play(FadeOut(ball_hl), run_time=0.35)

        p1 = img("p1")
        fg_p1 = players_fg("p1", p1)
        self.at("two players whispered")
        thought = plate("Robotics kids can’t play", GOLD, 3.25, 3.38, size=28, ground=DEEP_GOLD, pad=0.18)
        self.remove(court_bg, ask_girl, fg_p5)
        self.add(p1, fg_p1)
        self.play(FadeIn(thought, shift=UP * 0.12), run_time=0.65)
        self.play(thought.box.animate.set_fill("#62461E"), run_time=0.55)
        self.play(thought.box.animate.set_fill(DEEP_GOLD), run_time=0.35)

        bar_gate = gate()
        sign = gate_label()
        self.at("then they said")
        self.play(
            swap(thought, sign, run_time=1.05),
            GrowFromEdge(bar_gate, DOWN),
            run_time=1.15,
        )

        p6 = bystander_court().set_z_index(-5.5)
        p6_overlays = bystander_overlays()
        self.at("five nearby classmates")
        self.play(
            FadeOut(ring), FadeOut(fg_p1), FadeOut(book_tag), FadeOut(bar_gate), FadeOut(sign),
            FadeIn(p6), FadeIn(p6_overlays),
            run_time=0.60,
        )
        self.remove(p1)
        p6.set_z_index(-6)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Fast Labels and Fair Choices"
    LESSON = "Stereotypes, Fairness and Speaking Up"

    def construct(self):
        self.camera.background_color = SLATE
        p6 = bystander_court()
        p6_overlays = bystander_overlays()
        scope = watermark()
        dust = court_dust("s01")
        title = fit_text(self.TITLE, max_w=11.8, size=46, font=TITLE_FONT, min_size=32)
        title.move_to(point(0.0, 3.22)).set_z_index(7)
        self.add(p6, p6_overlays, dust, scope)
        self.play(FadeIn(title, shift=DOWN * 0.08), run_time=0.55)
        self.wait(1.45)


class S02Shortcuts(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p6 = bystander_court()
        p6_overlays = bystander_overlays()
        scope = watermark()
        self.add(p6, p6_overlays, scope)

        p3 = img("p3").set_z_index(-5.5)
        self.at("to see why")
        self.play(FadeOut(p6_overlays), FadeIn(p3), run_time=0.55)
        self.remove(p6)
        p3.set_z_index(-6)

        p3_head_L = {**L["p3"], "heart": L["p3"]["sternum_top"]}
        brain_contour = brain_shape(px, p3, p3_head_L, color=TEAL, opacity=0.26, stroke=3.0).set_z_index(2)
        brain_contour.scale(0.78)
        brain_contour.shift(px(p3, 1140, 190) - brain_contour[0].get_center())
        brain_center = brain_contour[0].get_center()
        self.at("inside")
        self.play(FadeIn(brain_contour), run_time=0.95)

        eye_pt = px(p3, *L["p3"]["eye"])
        inset = clue_inset_panel(-4.30, 0.55)
        eye_glow = VGroup(
            Circle(radius=0.22, stroke_width=0, fill_color=TEAL, fill_opacity=0.24).move_to(eye_pt),
            Dot(eye_pt, radius=0.075, color=TEAL, fill_opacity=0.92),
        ).set_z_index(6)

        self.at("the players saw")
        self.play(FadeIn(inset, shift=RIGHT * 0.14), run_time=0.65)
        self.play(FadeIn(eye_glow), run_time=0.25)
        ripple_ring(self, eye_pt, TEAL, r0=0.10, r1=0.46, seconds=0.75)

        pathway = smooth_trace([
            point(-2.70, 0.86),
            point(-1.10, 0.91),
            eye_pt,
            px(p3, 1025, 320),
            px(p3, 1095, 260),
            brain_center,
        ], color=TEAL, width=4.4, opacity=0.78)
        cx, cy = brain_center[0], brain_center[1]
        brain_edge = point(cx - 0.78, cy + 0.24)
        memories = VGroup(*[
            slab(0.32, 0.20, cx + dx, cy + dy, GOLD, radius=0.05)
            for dx, dy in [(-0.22, 0.13), (0.22, 0.13), (-0.22, -0.13), (0.22, -0.13)]
        ]).set_z_index(5)
        mem_label = plate("Stored memories", GOLD, -1.55, 3.05, size=28, ground=DEEP_GOLD)
        mem_leader = leader_line(mem_label.get_right() + RIGHT * 0.06, brain_edge, GOLD)

        self.at("a clue that brought")
        self.play(draw_trace(pathway, run_time=0.55))
        send_pulse(self, pathway, seconds=0.85, color=TEAL)
        self.play(LaggedStart(*[GrowFromCenter(tile) for tile in memories], lag_ratio=0.18), run_time=0.85)
        self.play(FadeIn(mem_label, shift=UP * 0.08), Create(mem_leader), run_time=0.45)

        self.at("brains save effort")
        self.play(
            FadeOut(pathway), FadeOut(eye_glow), FadeOut(mem_label), FadeOut(mem_leader),
            memories.animate.arrange_in_grid(rows=2, cols=2, buff=0.06).move_to(brain_center),
            run_time=1.10,
        )

        arrow = fast_arrow(cx - 0.52, cx + 0.56, cy, stroke_width=9)
        short_label = plate("Fast shortcut", GOLD, -1.55, 3.05, size=30, ground=DEEP_GOLD)
        short_leader = leader_line(short_label.get_right() + RIGHT * 0.06, brain_edge, GOLD)
        self.at("into groups quickly")
        self.play(
            ReplacementTransform(memories, arrow, run_time=0.90),
            FadeIn(short_label, run_time=0.60),
            Create(short_leader, run_time=0.60),
        )

        p1_back = img("p1")
        nh = px(p1_back, *L["p1"]["newcomer_head_top"])
        ph = px(p1_back, *L["p1"]["player_head_top"])
        th = px(p1_back, *L["p1"]["teammate_head_top"])
        ay = max(nh[1], ph[1], th[1]) + 0.54
        mini_arrows = VGroup(
            Arrow(point(nh[0] - 0.45, ay), point(nh[0] + 0.45, ay), color=GOLD, buff=0, stroke_width=8, max_tip_length_to_length_ratio=0.34),
            Arrow(point(ph[0] - 0.56, ay), point(ph[0] + 0.34, ay), color=GOLD, buff=0, stroke_width=8, max_tip_length_to_length_ratio=0.34),
            Arrow(point(th[0] - 0.42, ay), point(th[0] + 0.48, ay), color=GOLD, buff=0, stroke_width=8, max_tip_length_to_length_ratio=0.34),
        ).set_z_index(5)

        self.at("these shortcuts happen")
        self.play(
            FadeOut(p3), FadeOut(inset), FadeOut(brain_contour),
            FadeOut(arrow), FadeOut(short_label), FadeOut(short_leader),
            run_time=0.35,
        )
        self.play(FadeIn(p1_back), run_time=0.40)

        self.at("automatically")
        self.play(LaggedStart(*[GrowArrow(a) for a in mini_arrows], lag_ratio=0.22), run_time=0.85)

        handoff = fast_arrow(-1.80, 1.80, 2.55)
        self.at("use one")
        self.play(FadeOut(mini_arrows), FadeIn(handoff), run_time=0.75)
        self.finish()


class S03Stereotype(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p1 = img("p1")
        scope = watermark()
        arrow = fast_arrow(-1.80, 1.80, 2.55)
        self.add(p1, scope, arrow)

        p4 = img("p4")
        self.at("when a fast shortcut")
        self.remove(p1)
        self.add(p4)

        card = stamp("Stereotype", -1.80, 2.15)
        self.at("broad belief about")
        self.play(
            ReplacementTransform(arrow, card[0]),
            FadeIn(card[1]),
            run_time=1.35,
        )
        self.at("it is a stereotype")
        self.play(
            card[0].animate.scale(1.05, about_point=point(-1.80, 2.15)),
            card[1].animate.scale(1.05, about_point=point(-1.80, 2.15)),
            run_time=0.65,
            rate_func=there_and_back,
        )

        self.at("assuming robotic students")
        no_sports = stamp("No sports", -1.80, 2.15)
        self.play(
            swap(card[1], no_sports[1], run_time=1.20),
            Transform(card[0], no_sports[0], run_time=1.20),
        )

        skills = skill_cards(y=-0.55)
        self.at("one harsh example")
        self.play(LaggedStart(*[FadeIn(c, scale=0.90) for c in skills], lag_ratio=0.20), run_time=1.05)

        p4_dim = dimmed_p4().set_z_index(-5.5)
        cover_shift = newcomer_cover_pos(p4) - point(-1.80, 2.15)
        self.at("replaces a real person")
        self.play(
            FadeIn(p4_dim),
            card[0].animate.shift(cover_shift),
            no_sports[1].animate.shift(cover_shift),
            skills.animate.set_opacity(0.28),
            run_time=1.80,
        )

        self.at("anyone checks what")
        self.play(
            skills.animate.set_opacity(0.22),
            card[0][1].animate.set_fill("#643A34"),
            run_time=0.65,
        )
        self.play(card[0][1].animate.set_fill("#53302B"), run_time=0.55)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p = prediction()
        p4_dim = dimmed_p4().set_z_index(-5.5)
        cover_pos = newcomer_cover_pos(p.bg)
        harsh = stamp("No sports", cover_pos[0], cover_pos[1])
        skills = skill_cards(y=-0.55).set_opacity(0.22)
        self.add(p.bg, p4_dim, p.scope, skills, harsh)

        self.at("now test a twist")
        self.play(
            FadeOut(skills, run_time=0.55),
            FadeOut(p4_dim, run_time=1.15),
            harsh.animate.move_to(point(0.35, -0.55)),
            run_time=1.95,
        )
        self.remove(p4_dim)

        self.at("flip the harsh label")
        axis = harsh.get_center()
        self.play(FadeOut(harsh[1]), Rotate(harsh[0], angle=PI / 2, axis=UP, about_point=axis), run_time=0.68)
        self.remove(harsh[0])
        reverse = p.stamp[0].copy().rotate(-PI / 2, axis=UP, about_point=axis)
        self.add(reverse)
        self.play(Rotate(reverse, angle=PI / 2, axis=UP, about_point=axis), run_time=0.72)
        self.remove(reverse)
        self.add(p.stamp[0])

        self.at("that sounds positive")
        self.play(FadeIn(p.stamp[1]), run_time=0.75)

        self.at("imagine expecting")
        self.play(GrowFromCenter(p.grade.box), run_time=0.65)
        self.play(FadeIn(p.grade.label), run_time=0.45)

        self.at("to excel at math")
        self.play(Indicate(p.stamp[0][1], color="#9B782D", scale_factor=1.0), run_time=1.25)

        self.at("is that flattering label")
        self.play(FadeIn(p.question), run_time=0.85)
        self.at("harmless")
        self.play(FadeIn(p.options[0]), GrowFromCenter(p.markers[0]), run_time=0.72)
        self.at("or is it still")
        self.play(FadeIn(p.options[1]), GrowFromCenter(p.markers[1]), run_time=0.75)
        self.at("bends fairness")
        self.play(
            p.markers[0].animate.scale(1.07),
            p.markers[1].animate.scale(1.07),
            run_time=0.65,
            rate_func=there_and_back,
        )
        self.finish()


class S05PredictPause(Scene):
    def construct(self):
        self.camera.background_color = SLATE
        p = prediction()
        self.add(p)
        dur = float(os.environ.get("KX_DURATION", "4.5"))
        half = dur / 2.0
        for _ in range(2):
            self.play(
                p.stamp[0][1].animate.set_fill("#947028"),
                p.markers[0].animate.scale(1.07),
                p.markers[1].animate.scale(1.07),
                run_time=half,
                rate_func=there_and_back,
            )


class S06Reveal(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p = prediction()
        self.add(*p)

        self.at("still a stereotype")
        self.play(
            p.options[1].box.animate.set_stroke(GOLD).set_fill("#856522"),
            p.markers[1][0].animate.set_fill(GOLD, opacity=1),
            p.markers[1][1].animate.set_fill(DEEP_GOLD, opacity=1),
            run_time=0.65,
        )

        self.at("even a flattering belief")
        self.play(FadeOut(p.question), FadeOut(p.options), FadeOut(p.markers), run_time=0.50)
        self.play(
            p.stamp.animate.move_to(point(0.35, 0.55)),
            p.grade.animate.move_to(point(0.35, 2.15)),
            run_time=0.55,
        )

        door = chosen_door()
        direct_path = Arrow(
            point(-3.75, -1.05), point(3.65, -1.05), buff=0,
            color=TEAL, stroke_width=6.5, max_tip_length_to_length_ratio=0.04,
        ).set_z_index(1)
        self.at("instead of the individual")
        self.play(FadeIn(door), GrowArrow(direct_path), run_time=1.00)

        self.at("overlooks real strengths")
        self.play(
            p.stamp.animate.move_to(point(-1.35, 0.55)),
            p.grade.animate.move_to(point(-1.35, 2.15)),
            run_time=0.85,
        )
        self.play(FadeOut(p.grade), run_time=0.35)

        self.at("can steer someone")
        self.play(
            p.stamp.animate.move_to(point(1.65, 0.35)),
            direct_path.animate.set_opacity(0.28),
            run_time=1.10,
        )

        p1 = img("p1")
        fg_p1 = players_fg("p1", p1)
        grp = px(p1, *L["p5"]["players_group_center"])
        ring = club_ring(cx=grp[0], cy=grp[1])
        check_plate, check_badge, pause_bars = check_interrupt_cue()
        self.at("checking individual facts")
        self.play(FadeOut(p.stamp), FadeOut(door), FadeOut(direct_path), run_time=0.50)
        self.remove(p.bg)
        self.add(p1, fg_p1)
        self.play(
            FadeIn(ring), FadeIn(check_plate, shift=DOWN * 0.12), GrowFromCenter(check_badge),
            run_time=0.65,
        )

        ga = group_tag(-1.45, 0.25)
        self.at("fast group shortcuts")
        self.play(
            FadeIn(ga, shift=DOWN * 0.65),
            GrowFromCenter(pause_bars),
            run_time=0.85,
        )
        self.at("bend fairness")
        self.play(
            ga.animate.shift(LEFT * 0.15).set_opacity(0.55),
            check_badge.animate.scale(1.10),
            run_time=0.75,
        )
        self.play(check_badge.animate.scale(1.0 / 1.10), run_time=0.35)
        ripple_ring(self, check_badge.get_center(), TEAL, r0=0.38, r1=0.78, seconds=0.70)
        self.finish()


class S07Ingroup(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p1 = img("p1")
        fg_p1 = players_fg("p1", p1)
        scope = watermark()
        grp = px(p1, *L["p5"]["players_group_center"])
        ring = club_ring(cx=grp[0], cy=grp[1])
        label = group_tag(-1.60, 0.25).set_opacity(0.55)
        check_plate, check_badge, pause_bars = check_interrupt_cue()
        check_cue = VGroup(check_plate, check_badge, pause_bars)
        self.add(p1, fg_p1, scope, ring, label, check_cue)

        self.at("a label can also")
        self.play(FadeOut(label), FadeOut(check_cue), run_time=0.45)
        wide = club_ring(width=5.65, height=5.70, cx=3.35, cy=-0.55, z_index=-4).set_fill(BLUE, opacity=0.16)
        self.play(Transform(ring, wide), run_time=1.55)

        self.at("called an in")
        name = T("In-group", size=36, color=BLUE, weight=BOLD).move_to(point(3.35, 3.48)).set_z_index(6)
        self.play(FadeIn(name), run_time=0.90)

        self.at("belonging shapes")
        dashes = VGroup(*[
            Arc(start_angle=i * TAU / 18, angle=0.19, radius=1, color=BLUE, stroke_width=3)
            for i in range(18)
        ])
        dashes.stretch_to_fit_width(5.15).stretch_to_fit_height(5.20).move_to(point(3.35, -0.55)).set_z_index(-3)
        self.play(
            LaggedStart(*[Create(d) for d in dashes], lag_ratio=0.10),
            ring.animate.set_fill(BLUE, opacity=0.24),
            run_time=1.85,
        )

        self.at("the unwritten rules")
        norms = T("Unwritten norms", size=28, color=BLUE).move_to(point(3.35, 2.94)).set_z_index(6)
        self.play(FadeIn(norms), run_time=0.80)

        p5 = _array_picture(_opaque_rgba("p5"))
        fg_p5 = players_fg("p5", p5)
        fulcrum, beam, axle, pivot = bias_beam()
        avg = T("Average judgment", size=32, color=TEXT, weight=BOLD).move_to(point(-3.15, 2.48)).set_z_index(6)
        self.at("on average")
        self.remove(p1, fg_p1, norms)
        self.add(p5, fg_p5)
        self.play(
            FadeIn(fulcrum), FadeIn(beam), FadeIn(axle), FadeIn(avg),
            run_time=0.85,
        )

        self.at("judgment can tilt")
        self.play(Rotate(beam, angle=-8 * DEGREES, about_point=pivot), run_time=1.55)

        no_bias = level_no_bias_cue(-3.15)
        self.at("though many people")
        self.play(FadeIn(no_bias, shift=UP * 0.08), run_time=0.85)

        self.at("how much it tilts")
        example = T("One example", size=24, color=GREY).move_to(point(-1.50, -2.72)).set_z_index(6)
        self.play(FadeOut(no_bias), run_time=0.34)
        self.play(FadeIn(example), run_time=0.38)

        meaningful = plate("Noticeable & meaningful", BLUE, -3.15, 1.35, size=26, ground=DEEP_BLUE)
        self.at("noticeable and meaningful")
        self.play(
            FadeIn(meaningful, shift=UP * 0.08),
            ring.animate.set_stroke(width=8).set_fill(BLUE, opacity=0.32),
            Rotate(beam, angle=-4 * DEGREES, about_point=pivot),
            run_time=1.80,
        )
        self.finish()


class S08PrejudiceDiscrimination(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        prev = _s07_final_group()
        c = chain(closed=False)
        self.add(prev, c.scope)

        self.at("left unchecked")
        self.play(
            AnimationGroup(FadeOut(prev), run_time=0.45),
            AnimationGroup(GrowFromCenter(c.belief[0]), FadeIn(c.belief[1]), run_time=0.85),
        )
        self.remove(prev)
        self.at("a group belief")
        self.play(FadeIn(VGroup(*c.belief[2:], c.tag, c.hole)), run_time=0.65)
        self.at("can feed")
        self.play(FadeIn(c.can), GrowFromEdge(c.first_arrow, LEFT), run_time=0.50)
        self.play(FadeIn(c.attitude), Create(c.bubble[0]), FadeIn(c.bubble[1:]), run_time=0.80)
        self.at("and then an unfair")
        self.play(FadeIn(c.can2), GrowFromEdge(c.second_arrow, LEFT), run_time=0.48)
        self.play(FadeIn(c.action), FadeIn(c.new), GrowFromEdge(c.gate, DOWN), run_time=1.10)

        self.at("disliking a player")
        self.play(FadeIn(c.jersey), run_time=0.85)
        self.at("a rival school")
        self.play(
            c.jersey.animate.shift(RIGHT * 0.64),
            FadeIn(c.reject, shift=RIGHT * 0.12),
            run_time=1.45,
        )
        self.at("shutting our new student")
        self.play(c.gate.animate.shift(LEFT * 0.80), run_time=1.65)
        self.at("because of their club")
        self.play(
            Indicate(c.gate[1], color=TEXT, scale_factor=1.0),
            Indicate(c.gate[2], color=TEXT, scale_factor=1.0),
            run_time=1.50,
        )
        self.finish()


class S09CheckPerson(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        c = chain(closed=True)
        self.add(c)

        p1 = img("p1")
        fg_p1 = players_fg("p1", p1)
        grp = px(p1, *L["p5"]["players_group_center"])
        main_arc, gap_arc = club_ring_parts(cx=grp[0], cy=grp[1], open_side=False)
        nb_pt = px(p1, *L["p1"]["notebook"])
        full_book = notebook_plate(nb_pt[0] + 2.02, nb_pt[1] - 0.78, size=30)

        self.at("now rewind")
        self.play(
            c.gate.animate.shift(RIGHT * 0.80),
            c.jersey.animate.shift(LEFT * 0.64),
            FadeOut(c.reject),
            run_time=0.85,
        )
        c.items.remove(c.reject)
        self.play(FadeOut(c.items), run_time=0.45)
        self.play(FadeIn(p1), FadeIn(main_arc), FadeIn(gap_arc), FadeIn(fg_p1), FadeIn(full_book), run_time=0.50)

        p2 = p2_clean_notebook()
        fg_p2 = players_fg("p2", p2)
        strip_y = -3.38
        left_foot_x = px(p2, *L["p2"]["newcomer_foot_left"])[0]
        right_foot_x = px(p2, *L["p2"]["player_foot_right"])[0]
        strip_cx = 0.5 * (left_foot_x + right_foot_x)
        belief = plate("Stereotype", GOLD, 0, strip_y, size=22, ground=DEEP_GOLD, pad=0.16)
        pause = plate("Pause and check", GREEN, 0, strip_y, size=22, ground=DEEP_GREEN, pad=0.16)
        gap_w = 0.46
        total_w = belief.width + gap_w + pause.width
        belief.move_to(point(strip_cx - total_w / 2 + belief.width / 2, strip_y))
        pause.move_to(point(strip_cx + total_w / 2 - pause.width / 2, strip_y))
        branch = CurvedArrow(
            belief.get_right() + RIGHT * 0.06,
            pause.get_left() + LEFT * 0.06,
            angle=-0.26, tip_length=0.16, color=GREEN, stroke_width=5.0,
        ).set_z_index(5)

        self.at("a pause")
        self.play(FadeIn(belief), Create(branch), run_time=0.85)
        self.play(FadeIn(pause), run_time=0.55)

        small_book = notebook_plate(-5.55, 3.30, size=23, muted=True)
        self.at("instead of judging")
        self.play(FadeOut(full_book, scale=0.80), run_time=0.55)
        self.play(FadeIn(small_book), run_time=0.55)

        p1_ball = px(p1, *L["p1"]["basketball"])
        pass_start = px(p2, *L["p2"]["pass_start"])
        pass_end = px(p2, *L["p2"]["pass_end"])
        ball = basketball(p1_ball[0], p1_ball[1], radius=0.41)
        toss_to_girl = ArcBetweenPoints(p1_ball, pass_start, angle=0.35)
        wide_main, wide_gap = club_ring_parts(width=7.04, height=6.16, cx=3.55, cy=-0.74, open_side=False)

        self.at("a player checks")
        p2.set_z_index(-5.5)
        self.add(ball)
        self.play(
            FadeIn(p2),
            FadeOut(fg_p1),
            FadeIn(fg_p2),
            MoveAlongPath(ball, toss_to_girl),
            Transform(main_arc, wide_main),
            Transform(gap_arc, wide_gap),
            run_time=0.60,
        )
        self.remove(p1)
        p2.set_z_index(-6)
        ripple_ring(self, pass_start, TEAL, r0=0.32, r1=0.68, seconds=0.35)

        travel = ArcBetweenPoints(pass_start, pass_end, angle=-0.42)
        trace_glow = travel.copy().set_stroke(TEAL, width=16, opacity=0.26).set_z_index(2)
        trace_core = travel.copy().set_stroke(TEAL, width=7, opacity=0.95).set_z_index(3)
        self.at("real skills")
        self.play(
            MoveAlongPath(ball, travel),
            Create(trace_glow),
            Create(trace_core),
            run_time=0.85,
            rate_func=smooth,
        )
        self.play(FadeOut(trace_glow), FadeOut(trace_core), run_time=0.25)

        settled = court_settled()
        fg_p5 = players_fg("p5", settled)
        p5_ball = px(settled, *L["p5"]["basketball"])
        main_back, gap_back = club_ring_parts(cx=grp[0] - 0.45, cy=grp[1], open_side=False)
        facts = plate("Individual facts", TEAL, pause.get_x(), strip_y, size=22, ground=DEEP_TEAL, pad=0.16)
        prejudice = plate("Prejudice", RED, -3.15, 3.36, size=25, ground=DEEP_RED, pad=0.18)
        discrimination = plate("Discrimination", RED, -0.45, 3.36, size=25, ground=DEEP_RED, pad=0.18)
        self.at("checking individual facts")
        settled.set_z_index(-5.5)
        self.play(
            AnimationGroup(
                FadeIn(settled),
                FadeOut(fg_p2),
                FadeIn(fg_p5),
                ball.animate.move_to(p5_ball).set_opacity(0.0),
                Transform(main_arc, main_back),
                Transform(gap_arc, gap_back),
                run_time=0.55,
            ),
            swap(pause, facts, run_time=0.95),
            AnimationGroup(FadeIn(prejudice), FadeIn(discrimination), run_time=0.75),
        )
        self.remove(ball, p2, trace_glow, trace_core)
        settled.set_z_index(-6)

        self.at("from bending attitudes")
        self.play(FadeOut(prejudice), run_time=0.95)

        self.at("shutting someone out")
        self.play(FadeOut(discrimination), FadeOut(belief), FadeOut(branch), run_time=1.00)

        path = fair_path()
        self.at("looking past a quick label")
        self.play(
            Uncreate(gap_arc),
            main_arc.animate.set_stroke(GREEN, 4.5),
            GrowArrow(path),
            FadeOut(facts),
            run_time=1.95,
        )
        self.remove(gap_arc)
        self.finish()


class S10ReturnAndHandoff(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        settled = court_settled()
        fg_p5 = players_fg("p5", settled)
        scope = watermark()
        small_book = notebook_plate(-5.55, 3.30, size=23, muted=True)
        grp = px(settled, *L["p5"]["players_group_center"])
        main_arc, gap_arc = club_ring_parts(cx=grp[0] - 0.45, cy=grp[1], open_side=True)
        path = fair_path()
        self.add(settled, fg_p5, scope, small_book, main_arc, path)

        p1 = img("p1")
        fg_p1 = players_fg("p1", p1)
        bar_gate = gate()
        sign = gate_label()
        gap_arc.set_stroke(BLUE, 4.5)
        self.at("one quick label")
        self.remove(settled, fg_p5, path, small_book)
        main_arc.set_stroke(BLUE, 4.5)
        self.add(p1, fg_p1, gap_arc)
        self.play(
            GrowFromEdge(bar_gate, DOWN),
            FadeIn(sign, shift=DOWN * 0.08),
            run_time=0.65,
        )

        settled_back = court_settled()
        fg_p5_back = players_fg("p5", settled_back)
        path_back = fair_path()
        self.at("while checking")
        self.play(FadeOut(bar_gate), FadeOut(sign), run_time=0.35)
        self.remove(p1, fg_p1, gap_arc, bar_gate, sign)
        main_arc.set_stroke(GREEN, 4.5)
        self.add(settled_back, fg_p5_back)
        self.play(GrowArrow(path_back), run_time=0.85)

        p6 = bystander_court()
        p6_overlays = bystander_overlays()
        p6_group = Group(p6, p6_overlays)
        dust = court_dust("s10")
        self.at("next look back")
        self.remove(settled_back, main_arc, fg_p5_back, path_back)
        self.add(p6_group, dust)
        self.play(
            p6_group.animate.scale(1.04, about_point=point(0.0, -0.20)),
            run_time=3.20,
            rate_func=smooth,
        )

        mark = question_badge(-1.10, 2.86, w=1.28, h=1.32, font_size=88)
        self.at("why do witnesses hesitate")
        self.play(FadeIn(mark, shift=UP * 0.30), run_time=1.35)

        q = question_card("What helps witnesses speak up?", y=-3.28, size=36, max_w=9.8)
        q.move_to(point(-0.75, -3.28)).set_z_index(6)
        self.at("what safe steps")
        self.play(FadeIn(q, shift=UP * 0.14), run_time=1.35)
        self.finish()


class S11End(EndCard):
    LINE = "Checking individual facts can interrupt shortcuts that bend fairness."
