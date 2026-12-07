"""The Body's Two-Speed Alarm — finished illustrations with minimal anatomical overlays.

Color map: WHITE sensory cues, brain and autonomic trunk, ORANGE sympathetic alarm and adrenaline,
BLUE parasympathetic recovery, GOLD cortisol, GREY/VESSEL anatomy and circulation, SUGAR blood sugar.
"""
import json
from collections import deque
from pathlib import Path
from bp_parts import *
from bp_style import EndCard, SpokenScene, TitleCard
import sys  # head_overlays lives in explainers/_pipeline
from head_overlays import brain_shape, body_brain_path


BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
with open(BASE_DIR / "redo" / "landmarks.json") as _f:
    L = json.load(_f)

# Calibrated anatomical overrides: raise kidneys and adrenal caps to upper-abdomen/lower-ribcage level,
# center arm muscle glows on the upper-arm biceps, wrap the blood-pressure cuff squarely on p5's left
# bicep, and position p5's cotton swab cleanly beside the mouth without touching the lips or cheek.
L["p1"].update({
    "spine_upper": [375, 228],
    "spine_mid": [375, 286],
    "spine_lower": [374, 332],
    "kidney_right": [342, 352],
    "kidney_left": [400, 352],
    "adrenal_right": [342, 330],
    "adrenal_left": [400, 330],
    "shoulder_right": [262, 214],
    "upper_arm_right": [248, 272],
    "elbow_right": [236, 336],
    "shoulder_left": [454, 214],
    "upper_arm_left": [466, 276],
    "elbow_left": [478, 338],
})
L["p5"].update({
    "spine_upper": [375, 228],
    "spine_mid": [375, 286],
    "spine_lower": [374, 332],
    "kidney_right": [342, 352],
    "kidney_left": [400, 352],
    "adrenal_right": [342, 330],
    "adrenal_left": [400, 330],
    "shoulder_left": [456, 214],
    "upper_arm_left": [460, 282],
    "arm_cuff_center": [460, 282],
    "elbow_left": [466, 354],
    "mouth_swab_tip": [468, 122],
    "mouth_swab_end": [534, 138],
})

SLATE = "#29303C"
INK = "#141A23"
ANATOMY = "#485563"
VESSEL = "#9DAFBE"
BOARD = "#252E3A"
SUGAR = "#B7DC99"
VEIL = "#8495A7"

# Calm camera push-in in S06AdrenalTwoSpeeds (keeps head with clear top margin and legs in frame).
ZOOM = 1.08
ZOOM_PIVOT = np.array([-3.95, 5.20, 0.0])

# Normalized ear bounding boxes (u0, u1, v0, v1) to remove baked-in white ear-highlight artifacts.
EAR_CLEAN_ROIS = {
    "p1": (0.188, 0.214, 0.080, 0.130),
    "p2": (0.252, 0.278, 0.095, 0.145),
    "p3": (0.292, 0.318, 0.105, 0.155),
    "p4": (0.174, 0.205, 0.075, 0.130),
    "p5": (0.188, 0.214, 0.080, 0.130),
    "p6": (0.188, 0.214, 0.080, 0.130),
}


def _clean_baked_ear_highlight(raw, name):
    """Remove baked-in neutral white/silver C-shaped ear highlight from character artwork."""
    roi = EAR_CLEAN_ROIS.get(name)
    if roi is None:
        return raw
    H, W = raw.shape[0], raw.shape[1]
    u0, u1, v0, v1 = roi
    x0, x1 = max(0, int(u0 * W)), min(W, int(u1 * W))
    y0, y1 = max(0, int(v0 * H)), min(H, int(v1 * H))
    ph, pw = y1 - y0, x1 - x0
    if ph <= 4 or pw <= 4:
        return raw

    patch = raw[y0:y1, x0:x1, :3].astype(np.float32)
    r, g, b = patch[..., 0], patch[..., 1], patch[..., 2]
    chroma = np.maximum(np.maximum(r, g), b) - np.minimum(np.minimum(r, g), b)
    lum = (r + g + b) / 3.0
    mask = (lum > 100.0) & (chroma < 58.0)
    if not mask.any():
        return raw

    # Dilate mask by 2 px so anti-aliased edges and thin dark border around the artifact blend away.
    m = mask.copy()
    for _ in range(2):
        nxt = m.copy()
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dy == 0 and dx == 0:
                    continue
                ys0, ys1 = max(0, dy), ph + min(0, dy)
                xs0, xs1 = max(0, dx), pw + min(0, dx)
                yd0, yd1 = max(0, -dy), ph + min(0, -dy)
                xd0, xd1 = max(0, -dx), pw + min(0, -dx)
                nxt[yd0:yd1, xd0:xd1] |= m[ys0:ys1, xs0:xs1]
        m = nxt

    known = ~m
    work = patch.copy()
    for _ in range(28):
        acc = np.zeros_like(work)
        cnt = np.zeros((ph, pw, 1), dtype=np.float32)
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)):
            w = 1.0 if (dy == 0 or dx == 0) else 0.5
            ys0, ys1 = max(0, dy), ph + min(0, dy)
            xs0, xs1 = max(0, dx), pw + min(0, dx)
            yd0, yd1 = max(0, -dy), ph + min(0, -dy)
            xd0, xd1 = max(0, -dx), pw + min(0, -dx)
            k = known[ys0:ys1, xs0:xs1, None].astype(np.float32) * w
            acc[yd0:yd1, xd0:xd1] += work[ys0:ys1, xs0:xs1] * k
            cnt[yd0:yd1, xd0:xd1] += k
        upd = m & (cnt[..., 0] > 0)
        if not upd.any():
            break
        work[upd] = acc[upd] / cnt[upd]
        known = known | upd

    for _ in range(16):
        acc = np.zeros_like(work)
        cnt = np.zeros((ph, pw, 1), dtype=np.float32)
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ys0, ys1 = max(0, dy), ph + min(0, dy)
            xs0, xs1 = max(0, dx), pw + min(0, dx)
            yd0, yd1 = max(0, -dy), ph + min(0, -dy)
            xd0, xd1 = max(0, -dx), pw + min(0, -dx)
            acc[yd0:yd1, xd0:xd1] += work[ys0:ys1, xs0:xs1]
            cnt[yd0:yd1, xd0:xd1] += 1.0
        work[m] = acc[m] / cnt[m]

    out = raw.copy()
    out[y0:y1, x0:x1, :3] = np.clip(work, 0, 255).astype(np.uint8)
    return out


def _composite_open_eyed_p5(raw_p5):
    """Graft p6's natural open-eyed relieved head seamlessly onto p5's clean relaxed-arms body."""
    p6_path = IMG_DIR / "p6.png"
    if not p6_path.exists():
        return raw_p5
    raw_p6 = _clean_baked_ear_highlight(ImageMobject(str(p6_path)).pixel_array, "p6")
    if raw_p6.shape[:2] != raw_p5.shape[:2]:
        return raw_p5
    H, W = raw_p5.shape[0], raw_p5.shape[1]
    c = min(raw_p5.shape[2], raw_p6.shape[2])
    out = raw_p5.copy()

    bg5 = raw_p5[10, W - 10, :3].astype(np.int16)
    bg6 = raw_p6[10, W - 10, :3].astype(np.int16)
    ny0, ny1 = int(0.140 * H), int(0.166 * H)
    nx0, nx1 = int(0.170 * W), int(0.270 * W)
    fg5 = np.max(np.abs(raw_p5[ny0:ny1, nx0:nx1, :3].astype(np.int16) - bg5), axis=-1) > 16
    fg6 = np.max(np.abs(raw_p6[ny0:ny1, nx0:nx1, :3].astype(np.int16) - bg6), axis=-1) > 16
    dx = 0
    if fg5.any() and fg6.any():
        cx5 = float(np.where(fg5)[1].mean())
        cx6 = float(np.where(fg6)[1].mean())
        dx = int(np.clip(round(cx5 - cx6), -8, 8))

    # Head/neck region strictly inside the pedestrian column (clear of p6's midground cyclist at u > 0.32).
    y0, y1 = int(0.005 * H), int(0.170 * H)
    x0, x1 = int(0.155 * W), int(0.285 * W)
    bh, bw = y1 - y0, x1 - x0
    if bh <= 10 or bw <= 10:
        return raw_p5

    vy = np.ones((bh, 1), dtype=np.float32)
    fade_rows = max(4, int(0.015 * H))
    if fade_rows < bh:
        vy[bh - fade_rows:, 0] = np.linspace(1.0, 0.0, fade_rows, dtype=np.float32)
    vx = np.ones((1, bw), dtype=np.float32)
    fade_cols = max(4, int(0.012 * W))
    if 2 * fade_cols < bw:
        vx[0, :fade_cols] = np.linspace(0.0, 1.0, fade_cols, dtype=np.float32)
        vx[0, bw - fade_cols:] = np.linspace(1.0, 0.0, fade_cols, dtype=np.float32)
    alpha = (vy * vx)[..., None]

    src_x0 = x0 - dx
    src_x1 = x1 - dx
    if src_x0 < 0 or src_x1 > W:
        src_x0, src_x1 = x0, x1

    p5_patch = out[y0:y1, x0:x1, :c].astype(np.float32)
    p6_patch = raw_p6[y0:y1, src_x0:src_x1, :c].astype(np.float32)
    blended = p6_patch * alpha + p5_patch * (1.0 - alpha)
    out[y0:y1, x0:x1, :c] = np.clip(blended, 0, 255).astype(np.uint8)
    return out


def _dilate_mask(mask, iters=3):
    h, w = mask.shape
    m = mask.copy()
    for _ in range(iters):
        nxt = m.copy()
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ys0, ys1 = max(0, dy), h + min(0, dy)
            xs0, xs1 = max(0, dx), w + min(0, dx)
            yd0, yd1 = max(0, -dy), h + min(0, -dy)
            xd0, xd1 = max(0, -dx), w + min(0, -dx)
            nxt[yd0:yd1, xd0:xd1] |= m[ys0:ys1, xs0:xs1]
        m = nxt
    return m


def _shift_p3_pedestrian(raw, du=0.032):
    """Shift the isolated mid-air hopping pedestrian in p3 slightly right/away from the bicycle."""
    H, W = raw.shape[0], raw.shape[1]
    y_cut = min(H, int(L["p3"]["crosswalk_top"][1]))
    bg = raw[10, W - 10, :3].astype(np.int16)
    fg = np.max(np.abs(raw[:y_cut, :, :3].astype(np.int16) - bg), axis=-1) > 14
    step = 4
    fg_s = fg[::step, ::step]
    hs, ws = fg_s.shape
    sy = int(L["p3"]["spine_mid"][1]) // step
    sx = int(L["p3"]["spine_mid"][0]) // step
    if not (0 <= sy < hs and 0 <= sx < ws and fg_s[sy, sx]):
        return raw

    comp = np.zeros((hs, ws), dtype=bool)
    q = deque([(sy, sx)])
    comp[sy, sx] = True
    min_x, max_x = sx, sx
    while q:
        cy, cx = q.popleft()
        if cx < min_x:
            min_x = cx
        if cx > max_x:
            max_x = cx
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < hs and 0 <= nx < ws and fg_s[ny, nx] and not comp[ny, nx]:
                comp[ny, nx] = True
                q.append((ny, nx))

    if (min_x * step) / W < 0.12 or (max_x * step) / W > 0.45:
        return raw

    mask = _dilate_mask(np.repeat(np.repeat(comp, step, axis=0), step, axis=1)[:y_cut, :W], iters=3)
    shift_px = int(du * W)
    out = raw.copy()
    bg_px = raw[10, W - 10].copy()
    ys, xs = np.where(mask)
    out[ys, xs] = bg_px
    nx = xs + shift_px
    valid = nx < W
    out[ys[valid], nx[valid]] = raw[ys[valid], xs[valid]]
    return out


def _fit_frame(im):
    im.scale_to_fit_width(config.frame_width)
    if im.height < config.frame_height:
        im.scale_to_fit_height(config.frame_height)
    return im


def load_p2_layers():
    """Split p2 into sliding parallax crosswalk stripes and foreground walker/cyclist."""
    im = ImageMobject(str(IMG_DIR / "p2.png"))
    raw = _clean_baked_ear_highlight(im.pixel_array, "p2")
    if raw.shape[2] == 3:
        raw = np.concatenate([raw, np.full((raw.shape[0], raw.shape[1], 1), 255, dtype=np.uint8)], axis=2)
    H, W = raw.shape[0], raw.shape[1]
    bg = raw[10, W - 10, :3].astype(np.int16)

    y_floor = int(0.848 * H)
    band = raw[y_floor:, :int(0.50 * W), :3].astype(np.int16)
    lum_b = band.mean(axis=-1)
    chroma_b = band.max(axis=-1) - band.min(axis=-1)
    dist_bg_b = np.max(np.abs(band - bg), axis=-1)
    sample_mask = (lum_b > 68) & (lum_b < 126) & (chroma_b < 28) & (dist_bg_b > 18)
    if sample_mask.any():
        stripe_rgb = np.median(band[sample_mask], axis=0).astype(np.int16)
    else:
        stripe_rgb = np.array([84, 91, 102], dtype=np.int16)

    fg_arr = raw.copy()
    floor_rgb = fg_arr[y_floor:, :, :3].astype(np.int16)
    floor_lum = floor_rgb.mean(axis=-1)
    is_bg = np.max(np.abs(floor_rgb - bg), axis=-1) <= 16
    is_stripe = (np.max(np.abs(floor_rgb - stripe_rgb), axis=-1) <= 24) & (floor_lum < 140)
    cut_mask = _dilate_mask(is_bg | is_stripe, iters=1) & (floor_lum < 145)
    fg_arr[y_floor:, :, 3][cut_mask] = 0

    fg_im = _fit_frame(ImageMobject(fg_arr)).move_to(ORIGIN).set_z_index(-5)

    stripe_hex = "#{:02X}{:02X}{:02X}".format(
        int(np.clip(stripe_rgb[0], 0, 255)),
        int(np.clip(stripe_rgb[1], 0, 255)),
        int(np.clip(stripe_rgb[2], 0, 255)),
    )
    crosswalk = VGroup()
    top_y = fg_im.get_top()[1] - 0.852 * fg_im.height
    bot_y = fg_im.get_top()[1] - 0.966 * fg_im.height
    left_x = fg_im.get_left()[0]
    fw = fg_im.width
    for u_top in (0.080, 0.215, 0.350, 0.485):
        u_bot = 0.25 + (u_top - 0.25) * 1.24
        w_top = 0.082 * fw
        w_bot = 0.104 * fw
        x_tl = left_x + u_top * fw
        x_bl = left_x + u_bot * fw
        poly = Polygon(
            point(x_tl, top_y),
            point(x_tl + w_top, top_y),
            point(x_bl + w_bot, bot_y),
            point(x_bl, bot_y),
            stroke_width=0,
            fill_color=stripe_hex,
            fill_opacity=0.92,
        )
        crosswalk.add(poly)
    crosswalk.set_z_index(-6)
    return fg_im, crosswalk


def make_wheel_spokes(im_ref, wheel_key, angle_tracker, pose="p2"):
    """Subtle rotating spoke highlights locked to the foreshortened bicycle front wheel."""
    def _draw():
        c = px(im_ref, *L[pose][wheel_key])
        ang = angle_tracker.get_value()
        rx = 0.52 * (im_ref.width / config.frame_width)
        ry = 0.88 * (im_ref.height / config.frame_height)
        g = VGroup()
        for k in range(6):
            theta = ang + k * (PI / 3.0)
            dx, dy = np.cos(theta), np.sin(theta)
            p0 = c + np.array([dx * rx * 0.14, dy * ry * 0.14, 0.0])
            p1 = c + np.array([dx * rx, dy * ry, 0.0])
            g.add(Line(p0, p1, color="#A8B4C2", stroke_width=1.4, stroke_opacity=0.45))
        return g.set_z_index(-4)

    return always_redraw(_draw)


def walk_step(mob, shift_vec, bob_height=0.04, steps=1):
    """Translate smoothly with a subtle sinusoidal walking bob returning cleanly to baseline."""
    start = mob.get_center().copy()
    vec = np.asarray(shift_vec, dtype=float)

    def _update(m, alpha):
        m.move_to(start + vec * alpha + UP * (bob_height * abs(np.sin(PI * steps * alpha))))

    return UpdateFromAlphaFunc(mob, _update, rate_func=linear)


def load_p3_layers():
    """Split p3 into crosswalk backdrop, cyclist/bicycle, and hopping pedestrian for live hop-and-land motion."""
    im = ImageMobject(str(IMG_DIR / "p3.png"))
    raw = _clean_baked_ear_highlight(im.pixel_array, "p3")
    if raw.shape[2] == 3:
        raw = np.concatenate([raw, np.full((raw.shape[0], raw.shape[1], 1), 255, dtype=np.uint8)], axis=2)
    H, W = raw.shape[0], raw.shape[1]
    y_cut = min(H, int(L["p3"]["crosswalk_top"][1]))
    bg = raw[10, W - 10, :3].astype(np.int16)
    fg = np.max(np.abs(raw[:y_cut, :, :3].astype(np.int16) - bg), axis=-1) > 14
    step = 4
    fg_s = fg[::step, ::step]
    hs, ws = fg_s.shape
    sy = int(L["p3"]["spine_mid"][1]) // step
    sx = int(L["p3"]["spine_mid"][0]) // step
    if not (0 <= sy < hs and 0 <= sx < ws and fg_s[sy, sx]):
        fallback = _fit_frame(ImageMobject(_shift_p3_pedestrian(raw, du=0.032))).move_to(ORIGIN).set_z_index(-5)
        return fallback, None, None

    comp = np.zeros((hs, ws), dtype=bool)
    q = deque([(sy, sx)])
    comp[sy, sx] = True
    min_x, max_x = sx, sx
    while q:
        cy, cx = q.popleft()
        if cx < min_x:
            min_x = cx
        if cx > max_x:
            max_x = cx
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < hs and 0 <= nx < ws and fg_s[ny, nx] and not comp[ny, nx]:
                comp[ny, nx] = True
                q.append((ny, nx))

    if (min_x * step) / W < 0.12 or (max_x * step) / W > 0.45:
        fallback = _fit_frame(ImageMobject(_shift_p3_pedestrian(raw, du=0.032))).move_to(ORIGIN).set_z_index(-5)
        return fallback, None, None

    ped_mask = _dilate_mask(np.repeat(np.repeat(comp, step, axis=0), step, axis=1)[:y_cut, :W], iters=3)
    bike_raw = fg & (~ped_mask)
    bike_raw[:, int(0.22 * W):] = False
    bike_mask = _dilate_mask(bike_raw, iters=3) & (~ped_mask)

    bg_px = raw[10, W - 10].copy()
    bg_arr = raw.copy()
    bg_arr[:y_cut][ped_mask | bike_mask] = bg_px

    bike_arr = np.zeros_like(raw)
    bike_arr[:y_cut][bike_mask] = raw[:y_cut][bike_mask]
    bike_arr[:y_cut][bike_mask, 3] = 255

    ped_arr = np.zeros_like(raw)
    ped_arr[:y_cut][ped_mask] = raw[:y_cut][ped_mask]
    ped_arr[:y_cut][ped_mask, 3] = 255

    bg_im = _fit_frame(ImageMobject(bg_arr)).move_to(ORIGIN).set_z_index(-5)
    bike_im = _fit_frame(ImageMobject(bike_arr)).move_to(ORIGIN).set_z_index(-4)
    ped_im = _fit_frame(ImageMobject(ped_arr)).move_to(ORIGIN).set_z_index(-3)
    return bg_im, bike_im, ped_im


def picture(path, name=None):
    im = ImageMobject(path)
    if name in EAR_CLEAN_ROIS:
        raw = _clean_baked_ear_highlight(im.pixel_array, name)
        if name == "p3":
            raw = _shift_p3_pedestrian(raw, du=0.032)
        elif name == "p5":
            raw = _composite_open_eyed_p5(raw)
        im = ImageMobject(raw)
    return _fit_frame(im)


def px(im, x, y):   # pixel (x, y) on the picture -> point in the scene
    H, W = im.pixel_array.shape[0], im.pixel_array.shape[1]
    return im.get_corner(UL) + RIGHT * (x / W) * im.width + DOWN * (y / H) * im.height


def lm_lerp(im, pose, key_a, key_b, t=0.5):
    """Interpolate linearly between two landmark pixels on the given pose."""
    ax, ay = L[pose][key_a]
    bx, by = L[pose][key_b]
    return px(im, ax + (bx - ax) * t, ay + (by - ay) * t)


def load_pic(name):
    return picture(str(IMG_DIR / f"{name}.png"), name=name).move_to(ORIGIN).set_z_index(-5)


def point(x, y):
    return np.array([x, y, 0.0])


def zoom_pt(p, scale=ZOOM, pivot=ZOOM_PIVOT):
    return pivot + scale * (np.asarray(p, dtype=float) - pivot)


def crossfade_pose(scene, old_pic, new_pic, run_time=0.0, extra=()):
    """Switch two full-frame pictures cleanly with a quick cut or fade of at most 0.15 s."""
    rt = min(float(run_time), 0.15)
    if rt <= 0.0:
        scene.remove(old_pic)
        scene.add(new_pic)
        if extra:
            scene.play(*extra, run_time=0.22)
        return new_pic
    new_pic.set_z_index(-4)
    scene.play(
        FadeIn(new_pic, rate_func=smooth),
        *extra,
        run_time=rt,
    )
    scene.remove(old_pic)
    new_pic.set_z_index(-5)
    return new_pic


def outline(start, curves, color=GREY, fill=ANATOMY, stroke=2.5, fill_opacity=1.0):
    shape = VMobject(
        stroke_color=color,
        stroke_width=stroke,
        fill_color=fill,
        fill_opacity=fill_opacity,
    )
    shape.start_new_path(point(*start))
    for control_a, control_b, end in curves:
        shape.add_cubic_bezier_curve_to(point(*control_a), point(*control_b), point(*end))
    shape.close_path()
    return shape


# ------------------------------------------------------------------ anatomical overlays
def brain_icon_shape(scale=0.27, fill_opacity=0.74, stroke=1.7, fold_width=1.3, with_halo=True):
    """Schematic folded brain icon for right-side callout panels only."""
    shell = outline((-0.52, -0.08), [
        ((-0.70, 0.08), (-0.52, 0.30), (-0.31, 0.29)),
        ((-0.20, 0.45), (-0.01, 0.41), (0.10, 0.35)),
        ((0.28, 0.44), (0.48, 0.30), (0.47, 0.21)),
        ((0.66, 0.14), (0.64, -0.12), (0.43, -0.19)),
        ((0.32, -0.30), (0.14, -0.26), (0.06, -0.22)),
        ((-0.11, -0.32), (-0.37, -0.22), (-0.52, -0.08)),
    ], WHITE, "#D5DDEA", stroke=stroke, fill_opacity=fill_opacity)
    folds = VGroup(
        ArcBetweenPoints(point(-0.28, 0.18), point(-0.26, -0.06), angle=1.05,
                         color=ANATOMY, stroke_width=fold_width, stroke_opacity=0.88),
        ArcBetweenPoints(point(0.02, 0.24), point(-0.04, -0.09), angle=1.05,
                         color=ANATOMY, stroke_width=fold_width, stroke_opacity=0.88),
        ArcBetweenPoints(point(0.26, 0.18), point(0.28, -0.08), angle=1.05,
                         color=ANATOMY, stroke_width=fold_width, stroke_opacity=0.88),
    )
    if with_halo:
        halo = shell.copy().set_stroke(INK, width=4.2, opacity=0.72).set_fill(opacity=0)
        return VGroup(halo, shell, folds).scale(scale)
    return VGroup(shell, folds).scale(scale)


def ear_callout_icon(scale=1.0):
    """High-contrast schematic outer ear silhouette for the S02 ear-to-brain callout."""
    pinna = outline((0.18, 0.42), [
        ((-0.02, 0.56), (-0.34, 0.46), (-0.36, 0.12)),
        ((-0.38, -0.16), (-0.24, -0.44), (-0.04, -0.46)),
        ((0.14, -0.48), (0.24, -0.32), (0.20, -0.16)),
        ((0.17, -0.02), (0.24, 0.24), (0.18, 0.42)),
    ], WHITE, "#7E93A8", stroke=3.0, fill_opacity=0.88)
    inner = VMobject(stroke_color=INK, stroke_width=2.6, stroke_opacity=0.82, fill_opacity=0)
    inner.set_points_smoothly([
        point(0.06, 0.28),
        point(-0.15, 0.24),
        point(-0.20, 0.02),
        point(-0.08, -0.18),
        point(0.08, -0.14),
    ])
    canal = Dot(point(0.04, -0.04), radius=0.075, color=INK, fill_opacity=0.78)
    return VGroup(pinna, inner, canal).scale(scale)


def hand_raise_graphic(scale=1.0):
    """Clean flat editorial raising-hand schematic for the S02 voluntary-choice side callout card."""
    start = (-0.35, -0.60)
    edge = [
        (-0.47, -0.27), (-0.50, -0.03), (-0.77, 0.18), (-0.77, 0.33),
        (-0.64, 0.35), (-0.40, 0.13), (-0.40, 0.73), (-0.29, 0.84),
        (-0.18, 0.73), (-0.18, 0.33), (-0.09, 0.92), (0.04, 0.93),
        (0.12, 0.83), (0.10, 0.35), (0.21, 0.77), (0.33, 0.75),
        (0.39, 0.65), (0.33, 0.27), (0.47, 0.52), (0.57, 0.48),
        (0.60, 0.38), (0.49, -0.16), (0.30, -0.37), (0.28, -0.60), start,
    ]
    hand = VMobject(stroke_color=WHITE, stroke_width=2.6, fill_color="#7E93A8", fill_opacity=0.90)
    hand.set_points_as_corners([point(*p) for p in [start, *edge]])
    motion = VGroup(
        Arc(radius=0.82, start_angle=0.22 * PI, angle=0.56 * PI, arc_center=point(-0.04, 0.30),
            color=WHITE, stroke_width=2.4, stroke_opacity=0.65),
        Arc(radius=1.02, start_angle=0.28 * PI, angle=0.44 * PI, arc_center=point(-0.04, 0.30),
            color=WHITE, stroke_width=2.0, stroke_opacity=0.42),
    )
    return VGroup(hand, motion).scale(scale)


def damp_palm_graphic(scale=1.0):
    """Clean flat editorial open-palm silhouette with clearly visible orange sweat droplets."""
    palm = hand_raise_graphic(scale=1.0)[0].copy().set_fill("#536475", opacity=0.72).set_stroke(VESSEL, width=2.2)
    palm.scale(1.08).move_to(ORIGIN)
    drops = sweat_drops(
        [point(-0.24, 0.16), point(0.24, 0.02), point(-0.04, -0.32)],
        scale=1.95, rim=INK,
    )
    g = VGroup(palm, drops).scale(scale)
    g.drops = drops
    return g


def heart_shape(color=GREY, scale=0.62):
    """Minimal schematic heart with subtle dark casing so it reads clearly on coral clothing."""
    base = outline((0, -0.36), [
        ((-0.22, -0.21), (-0.53, 0.06), (-0.38, 0.25)),
        ((-0.27, 0.41), (-0.08, 0.37), (0.01, 0.19)),
        ((0.16, 0.39), (0.36, 0.38), (0.42, 0.17)),
        ((0.52, -0.03), (0.25, -0.27), (0, -0.36)),
    ], color, color, stroke=2.2)
    halo = base.copy().set_stroke(INK, width=7.5, opacity=0.65).set_fill(INK, opacity=0.22)
    return VGroup(halo, base).scale(scale)


def heart_overlay(im, pose="p1", color=GREY, scale=0.54):
    return heart_shape(color=color, scale=scale).move_to(px(im, *L[pose]["heart"])).set_z_index(6)


def set_heart_color(heart, color):
    return heart[1].animate.set_fill(color, opacity=1.0).set_stroke(color)


def airways_shape(wide=False, scale=0.52):
    """Minimal schematic lungs and airways with dark backing for crisp torso contrast."""
    lung_l = outline((-0.20, 0.51), [
        ((-0.47, 0.68), (-0.76, 0.27), (-0.78, -0.03)),
        ((-0.86, -0.44), (-0.70, -0.61), (-0.44, -0.54)),
        ((-0.22, -0.52), (-0.17, -0.30), (-0.17, -0.06)),
        ((-0.17, 0.14), (-0.12, 0.42), (-0.20, 0.51)),
    ], INK, "#536475", stroke=2.6, fill_opacity=0.62)
    lung_r = lung_l.copy().flip(UP, about_point=ORIGIN)
    lungs = VGroup(lung_l, lung_r).flip(RIGHT)
    casing = VGroup(
        Line(point(0, 0.80), point(0, 0.31)),
        Line(point(0, 0.36), point(-0.47, 0.01)),
        Line(point(0, 0.36), point(0.47, 0.01)),
    ).set_stroke(INK, width=11 if wide else 7, opacity=0.72)
    tubes = VGroup(
        Line(point(0, 0.80), point(0, 0.31)),
        Line(point(0, 0.36), point(-0.47, 0.01)),
        Line(point(0, 0.36), point(0.47, 0.01)),
    ).set_stroke(ORANGE if wide else VESSEL, width=6.5 if wide else 3.8)
    g = VGroup(lungs, casing, tubes).scale(scale)
    if wide:
        g.stretch(1.10, 0)
    return g


def airways_overlay(im, pose="p1", wide=False, scale=0.52):
    return airways_shape(wide=wide, scale=scale).move_to(px(im, *L[pose]["airways_center"])).set_z_index(4)


def sweat_drops(positions, scale=0.82, rim=ORANGE):
    drop = outline((0, 0.12), [
        ((-0.08, 0.01), (-0.11, -0.06), (-0.05, -0.10)),
        ((0.02, -0.15), (0.11, -0.10), (0.08, -0.03)),
        ((0.06, 0.02), (0.02, 0.09), (0, 0.12)),
    ], rim, ORANGE, stroke=1.6)
    return VGroup(*[drop.copy().scale(scale).move_to(p) for p in positions]).set_z_index(8)


def palm_sweat_positions(im, pose="p1"):
    """Three sweat-drop positions tightly clustered on the open palm from landmarks."""
    p = px(im, *L[pose]["palm_left"])
    return [
        p + LEFT * 0.08 + UP * 0.06,
        p + RIGHT * 0.07 + DOWN * 0.02,
        p + LEFT * 0.02 + DOWN * 0.12,
    ]


def pupil_graphic(wide=False):
    """Clean flat editorial eye/pupil schematic for right-side close-up panel."""
    sclera = Ellipse(width=1.65, height=0.86, stroke_color=WHITE, stroke_width=2.8,
                     fill_color="#DCE4EE", fill_opacity=0.95)
    iris = Circle(radius=0.36, stroke_color=ANATOMY, stroke_width=2.0,
                  fill_color="#53687E", fill_opacity=1.0)
    pupil_r = 0.25 if wide else 0.12
    pupil_dot = Circle(radius=pupil_r, stroke_color=ORANGE if wide else INK,
                       stroke_width=3.0 if wide else 0.0,
                       fill_color=INK, fill_opacity=1.0)
    glint = Dot(point(-0.08, 0.08), radius=0.045, color=WHITE, fill_opacity=0.9)
    return VGroup(sclera, iris, pupil_dot, glint)


def muscle_energy_graphic(scale=1.0):
    """Clean flat editorial skeletal-muscle and blood-energy schematic for right-side panels."""
    belly = outline((-0.95, 0.0), [
        ((-0.55, 0.56), (0.55, 0.56), (0.95, 0.0)),
        ((0.55, -0.56), (-0.55, -0.56), (-0.95, 0.0)),
    ], ORANGE, "#C95B2B", stroke=2.6, fill_opacity=0.88)
    tendon_l = RoundedRectangle(width=0.42, height=0.16, corner_radius=0.06,
                                stroke_color=VESSEL, stroke_width=2.0,
                                fill_color=VESSEL, fill_opacity=0.85).move_to(point(-1.08, 0.0))
    tendon_r = tendon_l.copy().move_to(point(1.08, 0.0))
    fibers = VGroup(
        ArcBetweenPoints(point(-0.68, 0.18), point(0.68, 0.18), angle=-0.38,
                         color=WHITE, stroke_width=1.8, stroke_opacity=0.55),
        Line(point(-0.74, 0.0), point(0.74, 0.0),
             color=WHITE, stroke_width=1.8, stroke_opacity=0.55),
        ArcBetweenPoints(point(-0.68, -0.18), point(0.68, -0.18), angle=0.38,
                         color=WHITE, stroke_width=1.8, stroke_opacity=0.55),
    )
    flow_arrow = Arrow(point(-0.85, -0.66), point(0.85, -0.66), color=ORANGE,
                       buff=0, stroke_width=5.0, max_tip_length_to_length_ratio=0.16)
    return VGroup(tendon_l, tendon_r, belly, fibers, flow_arrow).scale(scale)


def bell_scare_graphic(scale=1.0):
    """Minimal schematic bicycle bell and acoustic arcs for S05's opening beat."""
    dome = outline((-0.42, -0.18), [
        ((-0.34, -0.06), (-0.30, 0.04), (-0.28, 0.16)),
        ((-0.22, 0.48), (0.22, 0.48), (0.28, 0.16)),
        ((0.30, 0.04), (0.34, -0.06), (0.42, -0.18)),
        ((0.18, -0.23), (-0.18, -0.23), (-0.42, -0.18)),
    ], WHITE, ANATOMY, stroke=2.6, fill_opacity=0.95)
    clapper = Dot(point(0.0, -0.32), radius=0.065, color=WHITE)
    arcs = VGroup(*[
        Arc(radius=r, start_angle=-0.52, angle=1.04, arc_center=point(0.18, 0.10),
            color=WHITE, stroke_width=3.2, stroke_opacity=0.80)
        for r in (0.58, 0.88)
    ])
    return VGroup(dome, clapper, arcs).shift(LEFT * 0.22).scale(scale)


def bike_icon(scale=1.0):
    """Minimal flat schematic bicycle for the departing-bike inset in S08Predict."""
    rear, front, crank, seat, fork = [
        point(*p) for p in [(-0.48, -0.14), (0.48, -0.14), (0.02, -0.14), (-0.16, 0.22), (0.33, 0.22)]
    ]
    wheels = [Circle(radius=0.23, stroke_color=WHITE, stroke_width=4.2,
                     fill_color=ANATOMY, fill_opacity=0.55).move_to(p) for p in (rear, front)]
    frame = VMobject(stroke_color=WHITE, stroke_width=2.6).set_points_as_corners(
        [rear, seat, fork, crank, rear, seat, crank]
    )
    parts = VGroup(
        *wheels, frame,
        Line(front, point(0.27, 0.40), color=WHITE, stroke_width=2.6),
        Line(point(0.24, 0.40), point(0.42, 0.40), color=WHITE, stroke_width=2.6),
        Line(point(-0.28, 0.24), point(-0.06, 0.24), color=WHITE, stroke_width=3.0),
    )
    return parts.scale(scale)


def upkeep_shape(scale=0.58):
    base = outline((0.08, 0.48), [
        ((0.05, 0.26), (0.20, 0.22), (0.31, 0.32)),
        ((0.64, 0.42), (0.69, -0.01), (0.52, -0.20)),
        ((0.36, -0.39), (0.02, -0.34), (-0.13, -0.49)),
        ((-0.32, -0.43), (-0.14, -0.20), (0.04, -0.14)),
        ((0.19, -0.04), (0.09, 0.06), (0.01, 0.17)),
        ((-0.09, 0.29), (-0.10, 0.41), (-0.08, 0.48)),
        ((-0.03, 0.52), (0.03, 0.52), (0.08, 0.48)),
    ], VESSEL, "#8290A0", stroke=2.4)
    casing = base.copy().set_stroke(INK, width=6.5, opacity=0.65).set_fill(opacity=0)
    return VGroup(casing, base).scale(scale)


def upkeep_overlay(im, pose="p1"):
    return upkeep_shape(scale=0.46).move_to(px(im, *L[pose]["stomach"])).set_z_index(5)


def kidney_shape():
    return outline((0.27, -0.02), [
        ((0.03, 0.03), (0.03, 0.22), (0.25, 0.31)),
        ((0.22, 0.59), (-0.27, 0.58), (-0.39, 0.25)),
        ((-0.57, -0.05), (-0.40, -0.53), (-0.07, -0.47)),
        ((0.13, -0.45), (0.29, -0.27), (0.27, -0.02)),
    ], VESSEL, "#687788", stroke=2.4)


def adrenal_cap_shape(color=GOLD):
    return outline((-0.31, -0.10), [
        ((-0.30, 0.08), (-0.10, 0.36), (0.04, 0.31)),
        ((0.16, 0.21), (0.23, 0.02), (0.32, -0.08)),
        ((0.13, -0.17), (-0.14, -0.17), (-0.31, -0.10)),
    ], color, color, stroke=2.0)


def adrenal_organs(im, pose="p1"):
    """Kidneys and adrenal caps tucked inside the upper lumbar flanks below the lower ribcage."""
    k_l = kidney_shape().scale(0.36).move_to(px(im, *L[pose]["kidney_right"]))
    k_r = kidney_shape().flip(UP).scale(0.36).move_to(px(im, *L[pose]["kidney_left"]))
    kidneys = VGroup(k_l, k_r).set_z_index(5)
    c_l = adrenal_cap_shape(VESSEL).scale(0.34).move_to(px(im, *L[pose]["adrenal_right"]))
    c_r = adrenal_cap_shape(VESSEL).scale(0.34).move_to(px(im, *L[pose]["adrenal_left"]))
    caps = VGroup(c_l, c_r).set_z_index(6)
    return kidneys, caps


def torso_backdrop(im, pose="p1"):
    """Subtle dark translucent backing inside the shirt so active blood-loop signals stay crisp."""
    top = px(im, *L[pose]["spine_upper"])
    bot = px(im, 374, 386)
    left = px(im, 316, 375)
    right = px(im, 424, 375)
    width = 0.96 * abs(right[0] - left[0])
    height = 1.08 * abs(top[1] - bot[1])
    center = np.array([(left[0] + right[0]) * 0.5, (top[1] + bot[1]) * 0.5, 0.0])
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.34,
        stroke_width=0, fill_color=INK, fill_opacity=0.44,
    ).move_to(center).set_z_index(3)


def smooth_trace(pts, color=WHITE, width=4.0, opacity=0.92, z=4):
    """Thin anatomical route with dark casing and soft glow for clarity over clothing."""
    arr = [np.array(p, dtype=float) for p in pts]
    core = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
    core.set_points_smoothly(arr)
    casing = core.copy().set_stroke(color=INK, width=width + 4.2, opacity=0.68)
    glow = core.copy().set_stroke(color=color, width=width * 2.1, opacity=opacity * 0.24)
    return VGroup(casing, glow, core).set_z_index(z)


def style_body_path(core, color=None, width=None, opacity=0.92, casing_pad=3.0, casing_opacity=0.55, z=5):
    """Wrap a head_overlays.body_brain_path curve with subtle dark casing and soft glow."""
    col = color if color is not None else core.get_stroke_color()
    w = width if width is not None else core.get_stroke_width()
    core.set_stroke(color=col, width=w, opacity=opacity)
    casing = core.copy().set_stroke(color=INK, width=w + casing_pad, opacity=casing_opacity)
    glow = core.copy().set_stroke(color=col, width=w * 1.9, opacity=opacity * 0.22)
    return VGroup(casing, glow, core).set_z_index(z)


def _nearest_on_curve(curve, target_pt, samples=60):
    """Find the closest point on a curve to anchor chest organ branches seamlessly."""
    t_arr = np.asarray(target_pt, dtype=float)
    best_p = curve.point_from_proportion(0.0)
    best_d = float(np.linalg.norm(best_p - t_arr))
    for i in range(1, samples + 1):
        p = curve.point_from_proportion(i / samples)
        d = float(np.linalg.norm(p - t_arr))
        if d < best_d:
            best_d = d
            best_p = p
    return best_p


def draw_trace(trace, run_time=0.6):
    if isinstance(trace, VGroup) and len(trace) == 3:
        return AnimationGroup(Create(trace[0]), Create(trace[1]), Create(trace[2]), run_time=run_time)
    return Create(trace, run_time=run_time)


def body_nerves(im, pose="p1"):
    """Sympathetic (ORANGE) and parasympathetic (BLUE) routes built with head_overlays.body_brain_path."""
    sym_core = body_brain_path(px, im, L[pose], "spine_lower", color=ORANGE, width=4.0)
    sym_trunk = style_body_path(sym_core, color=ORANGE, width=4.0, z=5)
    mid_pt = _nearest_on_curve(sym_core, px(im, *L[pose]["spine_mid"]))
    upper_pt = _nearest_on_curve(sym_core, px(im, *L[pose]["spine_upper"]))
    heart_pt = px(im, *L[pose]["heart"])
    lung_pt = px(im, *L[pose]["lung_right"])
    sym_heart = smooth_trace([mid_pt, 0.5 * (mid_pt + heart_pt), heart_pt], ORANGE, width=3.4, z=5)
    sym_air = smooth_trace([upper_pt, 0.45 * upper_pt + 0.55 * lung_pt, lung_pt], ORANGE, width=3.4, z=5)
    fast = VGroup(sym_trunk, sym_air, sym_heart)

    calm_core = body_brain_path(px, im, L[pose], "heart", color=BLUE, width=4.0)
    calm = style_body_path(calm_core, color=BLUE, width=4.0, z=5).shift(RIGHT * 0.045)
    return fast, calm


def blood_loop(im, pose="p1"):
    """Schematic closed torso circulation loop centered inside the ribcage and upper abdomen."""
    top = px(im, 374, 244)
    upper_l = px(im, 336, 266)
    mid_l = px(im, 328, 310)
    lower_l = px(im, *L[pose]["kidney_right"])
    bot = px(im, 374, 376)
    lower_r = px(im, 406, 352)
    mid_r = px(im, 416, 310)
    upper_r = px(im, 408, 266)
    pts = [top, upper_l, mid_l, lower_l, bot, lower_r, mid_r, upper_r, top]
    vessel = VMobject(stroke_color=VESSEL, stroke_width=3.0, fill_opacity=0)
    vessel.set_points_smoothly(pts)
    casing = vessel.copy().set_stroke(INK, width=6.8, opacity=0.68)
    return VGroup(casing, vessel).set_z_index(4)


def flow_chevrons(curve, fractions=(0.12, 0.50, 0.86), color=VESSEL, scale=0.095, z=10):
    """Subtle directional flow ticks oriented along the bloodstream curve."""
    ticks = VGroup()
    for f in fractions:
        p0 = curve.point_from_proportion((f - 0.01) % 1.0)
        p1 = curve.point_from_proportion((f + 0.01) % 1.0)
        ang = angle_of_vector(p1 - p0)
        tri = Triangle(stroke_width=0, fill_color=color, fill_opacity=0.90).scale(scale)
        tri.rotate(ang - PI / 2).move_to(curve.point_from_proportion(f % 1.0))
        ticks.add(tri)
    return ticks.set_z_index(z)


def loop_curve(path):
    return path[-1] if isinstance(path, VGroup) else path


def messenger_dots(color, fractions, path, radius=0.095):
    curve = loop_curve(path)
    colors = color if isinstance(color, (list, tuple)) else [color] * len(fractions)
    dots = VGroup()
    for f, col in zip(fractions, colors):
        p = curve.point_from_proportion(f % 1.0)
        d = Dot(p, radius=radius, color=col, stroke_color=INK, stroke_width=2.4)
        dots.add(d)
    return dots.set_z_index(7)


def blood_motion(dots, start_fractions, distance, path):
    curve = loop_curve(path)

    def move(group, alpha):
        for dot, start in zip(group, start_fractions):
            dot.move_to(curve.point_from_proportion((start + distance * alpha) % 1.0))

    return UpdateFromAlphaFunc(dots, move, rate_func=linear)


def muscle_belly_glow(center, width, height, angle, color=ORANGE, contrast_rim=False):
    """Soft layered glow directly on an arm or thigh muscle belly."""
    layers = []
    if contrast_rim:
        layers.append(Ellipse(width=width * 1.14, height=height * 1.10, stroke_width=0,
                              fill_color=INK, fill_opacity=0.40))
    layers.extend([
        Ellipse(width=width, height=height, stroke_width=0, fill_color=color, fill_opacity=0.34),
        Ellipse(width=width * 0.74, height=height * 0.72, stroke_width=0, fill_color=color, fill_opacity=0.62),
        Ellipse(width=width * 0.46, height=height * 0.44, stroke_width=0, fill_color=color, fill_opacity=0.92),
    ])
    return VGroup(*layers).rotate(angle).move_to(center).set_z_index(5)


def _limb_angle(im, pose, top_key, bot_key):
    vec = px(im, *L[pose][bot_key]) - px(im, *L[pose][top_key])
    return angle_of_vector(vec) + PI / 2


def limb_muscle_glows(im, pose="p1", scale=1.0):
    """Soft layered muscle-belly glows centered squarely inside upper-arm biceps and thighs."""
    return VGroup(
        muscle_belly_glow(
            px(im, *L[pose]["upper_arm_right"]),
            0.24 * scale, 0.56 * scale,
            _limb_angle(im, pose, "shoulder_right", "elbow_right"), ORANGE, contrast_rim=True,
        ),
        muscle_belly_glow(
            px(im, *L[pose]["upper_arm_left"]),
            0.24 * scale, 0.56 * scale,
            _limb_angle(im, pose, "shoulder_left", "elbow_left"), ORANGE, contrast_rim=True,
        ),
        muscle_belly_glow(
            px(im, *L[pose]["thigh_right"]),
            0.44 * scale, 1.14 * scale,
            _limb_angle(im, pose, "thigh_right", "knee_right"), ORANGE,
        ),
        muscle_belly_glow(
            px(im, *L[pose]["thigh_left"]),
            0.44 * scale, 1.14 * scale,
            _limb_angle(im, pose, "thigh_left", "knee_left"), ORANGE,
        ),
    )


def travel(path, color, scale=1.0):
    """Luminous comet pulse + passing flash along a smooth_trace or VMobject."""
    core = path[-1] if isinstance(path, VGroup) else path
    start = core.get_start()
    halo = Dot(start, radius=0.21 * scale, color=color, fill_opacity=0.0, stroke_width=0)
    body = Dot(start, radius=0.095 * scale, color=color, fill_opacity=0.0, stroke_width=0)
    spark = Dot(start, radius=0.042 * scale, color=TEXT, fill_opacity=0.0, stroke_width=0)
    comet = VGroup(halo, body, spark).set_z_index(12)
    flash = core.copy().set_stroke(color, width=15 * scale, opacity=0.65).set_z_index(11)

    def move(mob, alpha):
        u = float(np.clip(alpha, 0.0, 1.0))
        pos = core.point_from_proportion(u)
        env = min(1.0, u * 10.0, (1.0 - u) * 10.0)
        mob.move_to(pos)
        mob[0].set_fill(opacity=0.28 * env)
        mob[1].set_fill(opacity=0.96 * env)
        mob[2].set_fill(opacity=0.90 * env)

    return AnimationGroup(
        ShowPassingFlash(flash, time_width=0.42, rate_func=linear),
        UpdateFromAlphaFunc(comet, move, rate_func=linear, remover=True),
    )


def play_sound_waves(scene, origin, receiver, seconds=1.25, count=4, spread=0.34,
                     min_frac=0.06, max_frac=0.46, color=WHITE, extra=()):
    """Concentric acoustic wavefronts originating directly at the bicycle bell and aiming up-right toward the ear."""
    progress = ValueTracker(0.0)

    def _pt(v):
        return v() if callable(v) else v

    def fronts():
        g = VGroup()
        p = progress.get_value()
        o = _pt(origin)
        rec = _pt(receiver)
        vec = rec - o
        dist = float(np.linalg.norm(vec))
        direction = angle_of_vector(vec)
        for i in range(count):
            local = (p * 1.45) - 0.18 * i
            if local <= 0.01 or local >= 0.99:
                continue
            frac = min_frac + (max_frac - min_frac) * local
            op = min(1.0, local * 8.0, (0.99 - local) * 6.5)
            if op <= 0.01:
                continue
            r = max(0.06, dist * frac)
            glow = Arc(radius=r, start_angle=direction - spread, angle=2 * spread,
                       arc_center=o, color=color, stroke_width=8.0, stroke_opacity=0.22 * op)
            core = Arc(radius=r, start_angle=direction - spread, angle=2 * spread,
                       arc_center=o, color=color, stroke_width=3.6, stroke_opacity=0.95 * op)
            g.add(glow, core)
        g.set_z_index(6)
        return g

    arcs = always_redraw(fronts)
    scene.add(arcs)
    scene.play(progress.animate.set_value(1.0), *extra, run_time=seconds, rate_func=linear)
    scene.remove(arcs)


def faint_ear_arcs(im, pose="p1", opacity=0.34):
    """Subtle white sound arcs aligned directly beside the visible ear for auditory beats only."""
    c = px(im, *L[pose]["ear"])
    return VGroup(*[
        Arc(radius=r, start_angle=PI - 0.45, angle=0.90, arc_center=c,
            color=WHITE, stroke_width=3.0, stroke_opacity=opacity)
        for r in (0.20, 0.36)
    ]).set_z_index(5)


def beat_heart(heart, count=3, expansion=1.26):
    def systole(alpha):
        return 0.5 - 0.5 * np.cos(TAU * count * alpha)
    return heart.animate(rate_func=systole).scale(expansion)


def breathing(airways, count=1, expansion=1.14):
    def inhale(alpha):
        return 0.5 - 0.5 * np.cos(TAU * count * alpha)
    return airways.animate(rate_func=inhale).stretch(expansion, 0)


# ------------------------------------------------------------------ right-half panels & labels
def stress_label(label, color, x=3.48, y=1.8, size=32):
    return fit_text(label, max_w=5.55, size=size, min_size=28, color=color).move_to(point(x, y)).set_z_index(10)


def inset_panel(center, width, height, content=None, stroke=VESSEL, radius=0.22):
    """Clean flat editorial close-up panel in the right half."""
    box = RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        stroke_color=stroke, stroke_width=2.2,
        fill_color=BOARD, fill_opacity=0.96,
    ).move_to(center).set_z_index(8)
    g = VGroup(box)
    g.box = box
    if content is not None:
        content.move_to(center).set_z_index(9)
        g.add(content)
        g.content = content
    return g


def elbow_leader(pts, color=VESSEL, width=2.2, dot_start=True):
    """Thin dark-cased leader line with crisp anchor dot tying a close-up panel to the body."""
    arr = [np.array(p, dtype=float) for p in pts]
    line = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=0.92, fill_opacity=0)
    line.set_points_as_corners(arr)
    casing = line.copy().set_stroke(color=INK, width=width + 2.6, opacity=0.58)
    g = VGroup(casing, line)
    if dot_start:
        g.add(Dot(arr[0], radius=0.064, color=WHITE, fill_opacity=0.98,
                  stroke_color=INK, stroke_width=1.8))
    return g.set_z_index(11)


def organ_leader(anchor_pt, panel_left_pt, exit_x=-2.25, elbow_x=-0.35, color=VESSEL, width=2.2):
    """Exit horizontally from an organ at organ height before angling cleanly to the right-side panel."""
    a = np.array(anchor_pt, dtype=float)
    b = np.array(panel_left_pt, dtype=float)
    if abs(a[1] - b[1]) < 0.15:
        return elbow_leader([a, b], color=color, width=width)
    return elbow_leader([a, point(exit_x, a[1]), point(elbow_x, b[1]), b], color=color, width=width)


def crowd_panel(center=point(3.48, 1.05), width=4.30, height=3.45):
    """Cropped p7 attentive crowd framed symmetrically in a clean white-bordered inset panel."""
    raw = ImageMobject(str(IMG_DIR / "p7.png")).pixel_array
    crop_w = int(raw.shape[1] * 0.68)
    img = ImageMobject(raw[:, :crop_w].copy())
    inner_w, inner_h = width - 0.16, height - 0.16
    img.scale_to_fit_width(inner_w)
    if img.height > inner_h:
        img.scale_to_fit_height(inner_h)
    back = RoundedRectangle(
        width=width, height=height, corner_radius=0.20,
        stroke_color=WHITE, stroke_width=2.8,
        fill_color=SLATE, fill_opacity=1.0,
    ).move_to(center).set_z_index(8)
    border = RoundedRectangle(
        width=width, height=height, corner_radius=0.20,
        stroke_color=WHITE, stroke_width=2.8,
        fill_opacity=0.0,
    ).move_to(center).set_z_index(10)
    img.move_to(center).align_to(back.get_bottom() + UP * 0.08, DOWN).set_z_index(9)
    return Group(back, img, border)


def adrenal_detail(anchor_pt):
    """Kidney, adrenal gland, and bottom-right blood-vessel segment magnified inside a flat panel."""
    board = RoundedRectangle(
        width=5.00, height=5.50, corner_radius=0.24, stroke_width=2.0,
        stroke_color=VESSEL, fill_color=BOARD, fill_opacity=0.98,
    ).move_to(point(3.48, 0.22)).set_z_index(8)
    enlarged_kidney = kidney_shape().scale(2.25).move_to(point(3.12, -0.58)).set_fill("#8495A7").set_z_index(9)
    rim = adrenal_cap_shape(VESSEL).scale(3.75).move_to(point(3.13, 0.98)).set_fill("#939EB2").set_z_index(9)
    core = adrenal_cap_shape(ORANGE).scale(2.15).move_to(point(3.16, 0.88)).set_z_index(10)
    vessel_pts = [point(4.35, -1.45), point(5.08, -1.22), point(5.55, -0.52)]
    vessel_wall = VMobject(stroke_color=VESSEL, stroke_width=24, stroke_opacity=0.92, fill_opacity=0)
    vessel_wall.set_points_smoothly(vessel_pts)
    vessel_lumen = vessel_wall.copy().set_stroke("#16202A", width=16, opacity=1.0)
    vessel_seg = VGroup(vessel_wall, vessel_lumen).set_z_index(9)
    link = organ_leader(anchor_pt, point(0.98, 0.45), exit_x=-2.10, elbow_x=0.15, color=VESSEL, width=2.4)
    return board, enlarged_kidney, rim, core, vessel_seg, link


def alarm_gauge(label, color, y, value):
    """A schematic bar. The fill has one tracker and stays inside its track."""
    x = 3.47
    frame = RoundedRectangle(
        width=5.60, height=1.72, corner_radius=0.20, fill_color=BOARD,
        fill_opacity=0.98, stroke_color=VESSEL, stroke_width=1.8,
    ).move_to(point(x, y)).set_z_index(6)
    heading = fit_text(label, max_w=4.90, size=32, min_size=28, color=color).move_to(point(x, y + 0.34)).set_z_index(7)
    track = RoundedRectangle(
        width=4.72, height=0.62, corner_radius=0.12, stroke_width=0,
        fill_color="#101820", fill_opacity=1.0,
    ).move_to(point(x, y - 0.32)).set_z_index(7)
    left = track.get_left() + RIGHT * 0.07
    level = ValueTracker(value)

    def fill():
        width = max(0.08, 4.58 * float(np.clip(level.get_value(), 0.0, 1.0)))
        return RoundedRectangle(
            width=width, height=0.48, corner_radius=min(0.10, width / 2),
            stroke_width=0, fill_color=color, fill_opacity=1.0,
        ).move_to(left + RIGHT * width / 2).set_z_index(8)

    gauge = VGroup(frame, heading, track)
    gauge.heading = heading
    gauge.track = track
    gauge.level = level
    gauge.bar = always_redraw(fill)
    return gauge


def clocks(fast, slow):
    upper = alarm_gauge("Fast signals · seconds", ORANGE, 1.85, fast)
    lower = alarm_gauge("Cortisol · tens of minutes", GOLD, -0.08, slow)
    tag = scope_tag(size=28, color=TEXT).set_z_index(10)
    return upper, lower, tag


def cortisol_cover(track):
    """Clearly styled mystery cover with dashed gold border and '?' over the cortisol track."""
    bg = RoundedRectangle(
        width=4.72, height=0.62, corner_radius=0.12, stroke_width=0,
        fill_color="#1A232E", fill_opacity=0.98,
    ).move_to(track)
    border = DashedVMobject(
        RoundedRectangle(
            width=4.66, height=0.56, corner_radius=0.10,
            stroke_color=GOLD, stroke_width=2.0, fill_opacity=0,
        ).move_to(track),
        num_dashes=34, dashed_ratio=0.55,
    )
    q_mark = T("?", size=28, color=GOLD).move_to(track)
    return VGroup(bg, border, q_mark).set_z_index(9)


def torso_cortisol_cover(loop):
    """Compact '?' hold badge over the lower torso bloodstream matching the covered cortisol gauge."""
    center = loop[1].get_center() + DOWN * 0.26
    bg = RoundedRectangle(
        width=0.68, height=0.42, corner_radius=0.10, stroke_width=0,
        fill_color="#1A232E", fill_opacity=0.96,
    ).move_to(center)
    border = DashedVMobject(
        RoundedRectangle(
            width=0.62, height=0.36, corner_radius=0.08,
            stroke_color=GOLD, stroke_width=1.8, fill_opacity=0,
        ).move_to(center),
        num_dashes=16, dashed_ratio=0.55,
    )
    q_mark = T("?", size=24, color=GOLD).move_to(center)
    return VGroup(bg, border, q_mark).set_z_index(9)


def blood_sugar_panel():
    """Upper-right bloodstream and blood-sugar panel occupying the upper gauge slot in S07."""
    frame = RoundedRectangle(
        width=5.60, height=1.72, corner_radius=0.20, fill_color=BOARD,
        fill_opacity=0.98, stroke_color=VESSEL, stroke_width=1.8,
    ).move_to(point(3.47, 1.85)).set_z_index(6)
    lumen = RoundedRectangle(
        width=4.68, height=0.46, corner_radius=0.22, stroke_color=VESSEL,
        stroke_width=2.2, fill_color="#16202A", fill_opacity=1.0,
    ).move_to(point(3.47, 2.18)).set_z_index(7)
    vessel_path = Line(point(1.30, 2.18), point(5.64, 2.18))
    dot_fracs = [0.06, 0.30, 0.54, 0.78]
    vessel_dots = VGroup(*[
        Dot(vessel_path.point_from_proportion(f), radius=0.11, color=GOLD,
            stroke_color=INK, stroke_width=2.0)
        for f in dot_fracs
    ]).set_z_index(8)
    sugar_fracs = [0.18, 0.42, 0.66]
    crystals = VGroup(*[
        Square(side_length=0.18, stroke_width=1.5, stroke_color=INK,
               fill_color=SUGAR, fill_opacity=0.92).rotate(PI / 4).move_to(
            vessel_path.point_from_proportion(f)
        )
        for f in sugar_fracs
    ]).set_z_index(8)
    cort_swatch = Dot(point(1.22, 1.40), radius=0.10, color=GOLD, stroke_color=INK, stroke_width=1.6)
    cort_lbl = T("cortisol", size=28, color=GOLD).next_to(cort_swatch, RIGHT, buff=0.16)
    cort_legend = VGroup(cort_swatch, cort_lbl).set_z_index(8)
    sugar_swatch = Square(
        side_length=0.18, stroke_width=1.4, stroke_color=INK,
        fill_color=SUGAR, fill_opacity=0.92,
    ).rotate(PI / 4).move_to(point(3.32, 1.40))
    sugar_lbl = T("blood sugar", size=28, color=SUGAR).next_to(sugar_swatch, RIGHT, buff=0.16)
    sugar_legend = VGroup(sugar_swatch, sugar_lbl).set_z_index(8)
    return frame, lumen, vessel_path, vessel_dots, dot_fracs, crystals, sugar_fracs, cort_legend, sugar_legend


PREDICT_QUESTION = "How does cortisol clear?"
PREDICT_OPTIONS = ["Right away", "Separately"]


def prediction_card():
    """Prediction prompt with two strictly identical unselected answer buttons."""
    q = fit_text(
        PREDICT_QUESTION, max_w=5.56, size=36, color=TEXT, max_lines=2,
    ).move_to(point(3.47, -1.55))
    q.align_to(point(0.67, 0.0), LEFT)
    chips = VGroup()
    for text, x, w in ((PREDICT_OPTIONS[0], 2.00, 2.66), (PREDICT_OPTIONS[1], 4.94, 2.66)):
        box = RoundedRectangle(
            corner_radius=0.14, width=w, height=0.82,
            stroke_color=VESSEL, stroke_width=2.2,
            fill_color=BOARD, fill_opacity=0.95,
        )
        lab = fit_text(text, max_w=w - 0.36, size=30, min_size=26, color=TEXT).move_to(box)
        chips.add(VGroup(box, lab).move_to(point(x, -2.48)))
    card = VGroup(q, chips).set_z_index(10)
    card.question = q
    card.chips = chips
    return card


def build_p1_organs(im, wide=False, alarm=False, blood=False, brain=True, pose="p1"):
    """Build aligned anatomical overlays for standing p1/p5 poses strictly from landmarks."""
    data = {}
    if brain:
        data["brain"] = brain_shape(px, im, L[pose], color=WHITE).set_z_index(7)
    data["airways"] = airways_overlay(im, pose=pose, wide=wide)
    data["heart"] = heart_overlay(im, pose=pose, color=ORANGE if alarm else GREY)
    data["loop"] = blood_loop(im, pose=pose)
    data["kidneys"], data["caps"] = adrenal_organs(im, pose=pose)
    data["fast"], data["calm"] = body_nerves(im, pose=pose)
    return data


def recovery_setup(pic_name="p5", fast_level=0.54, slow_level=0.78, start_offset=0.0):
    pic = load_pic(pic_name)
    pose = "p5" if pic_name == "p5" else "p1"
    org = build_p1_organs(pic, wide=True, alarm=True, blood=True, brain=True, pose=pose)
    org["kidneys"].set_opacity(0.68)
    org["caps"][1].set_fill(GOLD).set_stroke(GOLD)
    org["torso_bg"] = torso_backdrop(pic, pose=pose)
    fast, slow, tag = clocks(fast_level, slow_level)
    base_fractions = [0.04, 0.13, 0.25, 0.38, 0.52, 0.64, 0.76, 0.89]
    fractions = [(f + start_offset) % 1.0 for f in base_fractions]
    gold = messenger_dots(GOLD, fractions, org["loop"])
    cover = cortisol_cover(slow.track)
    loop_veil = org["loop"][1].copy().set_stroke(VEIL, width=9.0, opacity=0.32).set_z_index(6)
    return pic, org, fast, slow, tag, gold, cover, loop_veil, fractions


def veil_cortisol_state(gold, loop, caps=None):
    """Apply neutral masked state to the torso blood loop and adrenal cap during the prediction hold."""
    loop[1].set_stroke(VEIL, opacity=0.45)
    if caps is not None:
        caps[1].set_fill(VEIL).set_stroke(VEIL)


def arm_cuff_on_body(im, pose="p5"):
    """Contoured upper-arm blood-pressure cuff wrapping cleanly around p5's left bicep."""
    cuff_center = px(im, *L[pose]["arm_cuff_center"])
    arm_angle = _limb_angle(im, pose, "shoulder_left", "elbow_left")
    sleeve = RoundedRectangle(
        width=0.28, height=0.36, corner_radius=0.055,
        stroke_color=WHITE, stroke_width=2.0,
        fill_color="#384656", fill_opacity=0.94,
    )
    seam_top = ArcBetweenPoints(point(-0.13, 0.10), point(0.13, 0.10), angle=0.22,
                                color=VESSEL, stroke_width=1.2)
    seam_bot = ArcBetweenPoints(point(-0.13, -0.10), point(0.13, -0.10), angle=0.22,
                                color=VESSEL, stroke_width=1.2)
    flap = Line(point(-0.05, 0.17), point(-0.05, -0.17), color=VESSEL, stroke_width=1.4)
    cuff_wrap = VGroup(sleeve, flap, seam_top, seam_bot).rotate(arm_angle).move_to(cuff_center)
    return cuff_wrap.set_z_index(10)


def mouth_swab_on_body(im, pose="p5"):
    """Gentle near-mouth schematic cotton-swab indicator positioned cleanly beside the lips and cheek."""
    tip_pt = px(im, *L[pose]["mouth_swab_tip"])
    end_pt = px(im, *L[pose]["mouth_swab_end"])
    stick = Line(tip_pt, end_pt, color=WHITE, stroke_width=2.5)
    angle = angle_of_vector(end_pt - tip_pt)
    tip = Ellipse(width=0.20, height=0.10, stroke_color=INK, stroke_width=1.0,
                  fill_color=WHITE, fill_opacity=0.98).rotate(angle).move_to(tip_pt)
    cue_arc = Arc(radius=0.14, start_angle=PI - 0.55, angle=1.10, arc_center=tip_pt,
                  color=WHITE, stroke_width=1.8, stroke_opacity=0.55)
    return VGroup(cue_arc, stick, tip).set_z_index(10)


def cuff_badge_icon():
    """Unmistakable upper-arm blood-pressure cuff with arm sleeve, velcro wrap, external dial, and bulb."""
    arm = RoundedRectangle(width=0.40, height=1.06, corner_radius=0.18,
                           stroke_color=VESSEL, stroke_width=2.0,
                           fill_color="#435060", fill_opacity=0.90).move_to(point(-0.24, 0.0))
    wrap = RoundedRectangle(width=0.54, height=0.52, corner_radius=0.09,
                            stroke_color=WHITE, stroke_width=2.4,
                            fill_color="#384656", fill_opacity=0.98).move_to(point(-0.24, 0.04))
    flap = Line(point(-0.34, 0.29), point(-0.34, -0.21), color=VESSEL, stroke_width=1.8)
    seam_top = Line(point(-0.49, 0.15), point(0.01, 0.15), color=VESSEL, stroke_width=1.4)
    seam_bot = Line(point(-0.49, -0.07), point(0.01, -0.07), color=VESSEL, stroke_width=1.4)
    tube_dial = ArcBetweenPoints(point(0.03, 0.14), point(0.32, 0.16), angle=0.25,
                                 color=VESSEL, stroke_width=2.2)
    dial = Circle(radius=0.15, stroke_color=WHITE, stroke_width=2.0,
                  fill_color=INK, fill_opacity=1.0).move_to(point(0.47, 0.18))
    needle = Line(point(0.47, 0.18), point(0.55, 0.26), color=ORANGE, stroke_width=2.2)
    tube_bulb = ArcBetweenPoints(point(0.02, -0.14), point(0.36, -0.30), angle=0.45,
                                 color=VESSEL, stroke_width=2.2)
    bulb = Ellipse(width=0.16, height=0.25, stroke_color=WHITE, stroke_width=1.8,
                   fill_color=BOARD, fill_opacity=1.0).rotate(-0.25).move_to(point(0.43, -0.24))
    return VGroup(arm, wrap, flap, seam_top, seam_bot, tube_dial, dial, needle, tube_bulb, bulb).shift(LEFT * 0.08)


def swab_badge_icon():
    stick = Line(point(-0.56, -0.18), point(0.56, 0.18), color=WHITE, stroke_width=3.2)
    tip = Ellipse(width=0.42, height=0.20, stroke_width=0, fill_color=WHITE,
                  fill_opacity=0.98).rotate(0.31).move_to(point(-0.56, -0.18))
    return VGroup(stick, tip)


# ------------------------------------------------------------------ scenes
class S00Hook(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p2_fg, p2_crosswalk = load_p2_layers()
        p2_fg.scale(1.06).shift(LEFT * 0.26)
        wheel_angle = ValueTracker(0.0)
        p2_spokes = make_wheel_spokes(p2_fg, "bicycle_front_wheel_center", wheel_angle, pose="p2")
        tag = scope_tag(size=28, color=TEXT).set_z_index(10)
        self.add(p2_crosswalk, p2_fg, p2_spokes, tag)

        # Subtle forward walking motion, spinning front wheel, and crosswalk parallax before the ring.
        self.play(
            walk_step(p2_fg, RIGHT * 0.12, bob_height=0.04, steps=1),
            p2_crosswalk.animate(rate_func=linear).shift(LEFT * 0.18),
            wheel_angle.animate(rate_func=linear).increment_value(-1.2),
            run_time=0.72,
        )

        self.at("bell rings", lead=0.10)
        play_sound_waves(
            self,
            lambda: px(p2_fg, 232, 338),
            lambda: px(p2_fg, 416, 108),
            seconds=1.25, count=4, spread=0.34, min_frac=0.06, max_frac=0.46, color=WHITE,
            extra=(
                walk_step(p2_fg, RIGHT * 0.18, bob_height=0.04, steps=2),
                p2_crosswalk.animate(rate_func=linear).shift(LEFT * 0.28),
                wheel_angle.animate(rate_func=linear).increment_value(-2.0),
            ),
        )
        # Immediate ear-arrival shimmer aligned beside the ear, then continue smooth approach into the crosswalk.
        ear_cue = faint_ear_arcs(p2_fg, pose="p2", opacity=0.46)
        self.play(
            FadeIn(ear_cue),
            walk_step(p2_fg, RIGHT * 0.03, bob_height=0.02, steps=1),
            p2_crosswalk.animate(rate_func=linear).shift(LEFT * 0.05),
            wheel_angle.animate(rate_func=linear).increment_value(-0.4),
            run_time=0.25,
        )
        self.play(
            FadeOut(ear_cue),
            walk_step(p2_fg, RIGHT * 0.04, bob_height=0.02, steps=1),
            p2_crosswalk.animate(rate_func=linear).shift(LEFT * 0.06),
            wheel_angle.animate(rate_func=linear).increment_value(-0.5),
            run_time=0.35,
        )
        self.play(
            walk_step(p2_fg, RIGHT * 0.07, bob_height=0.025, steps=2),
            p2_crosswalk.animate(rate_func=smooth).shift(LEFT * 0.12),
            wheel_angle.animate(rate_func=smooth).increment_value(-1.1),
            run_time=1.70,
        )

        # Hold crosswalk scene until 'You hop back' (0:04.7-0:06), hop backward away from bike, then transition cleanly to p1.
        self.at("hop back", lead=0.06)
        p3_bg, p3_bike, p3_ped = load_p3_layers()
        p1 = load_pic("p1")
        org = build_p1_organs(p1, wide=False, alarm=True, brain=True, pose="p1")
        question = stress_label("How does your\nheart settle?", TEXT, y=2.05, size=44)
        self.remove(p2_spokes, p2_fg, p2_crosswalk)
        if p3_bike is not None and p3_ped is not None:
            p3_bike.shift(LEFT * 0.16)
            p3_ped.shift(DOWN * 0.16 + LEFT * 0.24)
            self.add(p3_bg, p3_bike, p3_ped)
            self.play(
                p3_ped.animate(rate_func=rush_from).shift(UP * 0.34 + RIGHT * 0.38),
                p3_bike.animate(rate_func=linear).shift(RIGHT * 0.20),
                run_time=0.38,
            )
            self.play(
                p3_ped.animate(rate_func=rush_into).shift(DOWN * 0.32 + RIGHT * 0.14),
                p3_bike.animate(rate_func=linear).shift(RIGHT * 0.18),
                run_time=0.42,
            )
            # Clear cyclist and crosswalk separately while pedestrian settles toward p1's standing position, then cut cleanly.
            self.play(
                FadeOut(p3_bike, rate_func=smooth),
                FadeOut(p3_bg, rate_func=smooth),
                p3_ped.animate(rate_func=smooth).shift(LEFT * 0.48),
                run_time=0.40,
            )
            self.remove(p3_ped)
            self.add(p1)
            pic = p1
            self.play(FadeIn(question), run_time=0.35)
        else:
            self.add(p3_bg)
            self.wait(1.10)
            self.remove(p3_bg)
            self.add(p1)
            pic = p1
            self.play(FadeIn(question), run_time=0.35)

        self.at("your heart pounds")
        heart_inset = inset_panel(point(3.48, -0.75), 3.70, 2.40, heart_shape(ORANGE, scale=1.85))
        heart_link = organ_leader(org["heart"].get_center(), point(1.63, -0.75))
        self.play(FadeIn(org["heart"]), FadeIn(heart_inset), FadeIn(heart_link), run_time=0.30)
        self.play(beat_heart(org["heart"], 2), beat_heart(heart_inset.content, 2), run_time=0.72)

        self.at("breaths deepen")
        air_wide = airways_overlay(pic, pose="p1", wide=True)
        air_inset = inset_panel(point(3.48, -0.75), 3.70, 2.40, airways_shape(wide=True, scale=1.35))
        air_link = organ_leader(px(pic, *L["p1"]["airways_center"]), point(1.63, -0.75))
        self.play(
            FadeIn(org["airways"], run_time=0.28),
            FadeOut(heart_inset, run_time=0.28), FadeOut(heart_link, run_time=0.28),
            FadeIn(air_inset, run_time=0.35), FadeIn(air_link, run_time=0.35),
            run_time=0.36,
        )
        self.play(Transform(org["airways"], air_wide), run_time=0.28)
        self.play(breathing(org["airways"], 1, 1.14), breathing(air_inset.content, 1, 1.14), run_time=0.35)

        self.at("palms turn damp")
        palm_drops = sweat_drops(palm_sweat_positions(pic, "p1"), scale=0.52, rim=INK)
        sweat_inset = inset_panel(point(3.48, -0.75), 3.70, 2.40, damp_palm_graphic(scale=1.0))
        sweat_link = elbow_leader([px(pic, *L["p1"]["palm_left"]), point(0.45, -0.75), point(1.63, -0.75)])
        self.play(FadeOut(air_inset), FadeOut(air_link), run_time=0.28)
        self.play(
            FadeIn(sweat_inset), FadeIn(sweat_link), FadeIn(palm_drops),
            run_time=0.35,
        )
        self.play(
            LaggedStart(*[d.animate(rate_func=there_and_back).scale(1.16) for d in palm_drops], lag_ratio=0.18),
            LaggedStart(*[d.animate(rate_func=there_and_back).scale(1.16) for d in sweat_inset.content.drops], lag_ratio=0.18),
            run_time=0.80,
        )

        self.at("how does your brain")
        final_heart_inset = inset_panel(point(3.48, -0.75), 3.70, 2.40, heart_shape(ORANGE, scale=1.85))
        final_link = organ_leader(org["heart"].get_center(), point(1.63, -0.75))
        self.play(
            FadeOut(VGroup(palm_drops, sweat_inset, sweat_link)),
            FadeIn(org["brain"]), FadeIn(final_heart_inset), FadeIn(final_link),
            run_time=0.45,
        )
        self.play(
            org["brain"].animate(rate_func=there_and_back).scale(1.16),
            beat_heart(org["heart"], 4),
            beat_heart(final_heart_inset.content, 4),
            run_time=1.85,
        )
        self.finish()


class S01Title(TitleCard):
    TITLE = "The Body's Two-Speed Alarm"
    LESSON = "The Body's Alarm System"

    def construct(self):
        self.camera.background_color = SLATE
        pic = load_pic("p1")
        org = build_p1_organs(pic, wide=True, alarm=True, brain=True, pose="p1")
        tag = scope_tag(size=28, color=TEXT).set_z_index(10)
        title = fit_text(
            self.TITLE.replace(" Two-Speed", "\nTwo-Speed"), max_w=5.65, size=47,
            min_size=35, font=TITLE_FONT,
        ).move_to(point(3.36, 1.25)).set_z_index(10)
        rule = Line(point(2.24, 0.17), point(4.48, 0.17), color=GOLD, stroke_width=3).set_z_index(10)
        self.add(pic, org["brain"], org["airways"], org["heart"], tag, title, rule)
        self.play(
            breathing(org["airways"], 1),
            beat_heart(org["heart"], 4),
            run_time=self.narration_s,
        )


class S02Autonomic(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pic = load_pic("p1")
        org = build_p1_organs(pic, wide=True, alarm=True, brain=True, pose="p1")
        tag = scope_tag(size=28, color=TEXT).set_z_index(10)
        self.add(pic, org["brain"], org["airways"], org["heart"], tag)

        self.at("a nerve signal")
        # Route auditory pulse behind/above the ear over the hair into the base of brain_shape,
        # and route the callout leader from the brain shape's top edge up and over the crown.
        ear_cue = faint_ear_arcs(pic, pose="p1", opacity=0.52)
        brain_base = org["brain"][0].get_bottom() + LEFT * (org["brain"][0].width * 0.18)
        ear_route = smooth_trace([
            px(pic, *L["p1"]["ear_behind"]),
            px(pic, 324, 82),
            brain_base,
        ], WHITE, width=3.2, z=8)
        inset_center = point(3.48, 1.05)
        ear_icon = ear_callout_icon(scale=0.92).move_to(point(2.08, 1.24)).set_z_index(10)
        brain_mini = brain_icon_shape(
            scale=1.12, fill_opacity=0.90, stroke=2.4, fold_width=2.0, with_halo=False,
        ).move_to(point(4.56, 1.24)).set_z_index(10)
        ear_lbl = T("ear", size=28, color=TEXT).move_to(point(2.08, 0.22)).set_z_index(10)
        brain_lbl = T("brain", size=28, color=TEXT).move_to(point(4.56, 0.22)).set_z_index(10)
        detail_route = smooth_trace([point(2.44, 1.24), point(3.00, 1.32), point(3.48, 1.34), point(3.84, 1.26)],
                                    WHITE, width=4.8, z=10)
        ear_panel = inset_panel(inset_center, 4.65, 2.75)
        brain_top = org["brain"][0].get_top()
        crown_over = np.array([brain_top[0], px(pic, 375, 14)[1], 0.0])
        ear_link = elbow_leader([
            brain_top,
            crown_over,
            point(-1.85, crown_over[1]),
            point(0.35, 1.05),
            point(1.155, 1.05),
        ])
        self.play(
            FadeIn(ear_panel), FadeIn(ear_link), FadeIn(ear_icon), FadeIn(brain_mini),
            FadeIn(ear_lbl), FadeIn(brain_lbl), FadeIn(ear_cue),
            draw_trace(ear_route, run_time=0.55), draw_trace(detail_route, run_time=0.55),
            run_time=0.65,
        )
        self.play(
            travel(ear_route, WHITE, scale=0.68),
            travel(detail_route, WHITE, scale=1.15),
            org["brain"].animate(rate_func=there_and_back).scale(1.12),
            run_time=1.85,
        )

        self.at("raising a hand")
        # Keep the base body and internal organ overlays intact; illustrate voluntary hand raise in a side callout card.
        choice_lbl = stress_label("voluntary choice", TEXT, y=2.20, size=36)
        choice_rule = Line(LEFT * 1.1, RIGHT * 1.1, color=WHITE, stroke_width=3.0).next_to(choice_lbl, DOWN, buff=0.16).set_z_index(10)
        choice_hand = hand_raise_graphic(scale=0.86).move_to(point(3.48, -0.05)).set_z_index(9)
        choice_hand[1].set_opacity(0.0)
        choice_panel = inset_panel(point(3.48, 0.25), 3.70, 2.55)
        self.play(
            FadeOut(VGroup(
                ear_panel, ear_link, ear_icon, brain_mini, ear_lbl, brain_lbl,
                detail_route, ear_route, ear_cue,
            )),
            run_time=0.25,
        )
        self.play(
            FadeIn(choice_lbl), FadeIn(choice_rule), FadeIn(choice_panel), FadeIn(choice_hand[0]),
            run_time=0.35,
        )
        self.play(
            choice_hand.animate(rate_func=smooth).shift(UP * 0.28),
            choice_hand[1].animate(rate_func=smooth).set_opacity(1.0),
            run_time=0.65,
        )

        self.at("many internal organs")
        organ_content = VGroup(
            airways_shape(wide=True, scale=1.22).move_to(point(3.48, -0.35)),
            heart_shape(ORANGE, scale=0.95).move_to(point(3.75, -0.58)),
        ).set_z_index(9)
        organ_panel = inset_panel(point(3.48, -0.45), 4.10, 2.65)
        organ_link = organ_leader(px(pic, *L["p1"]["heart"]), point(1.43, -0.45))
        self.play(
            FadeOut(VGroup(choice_lbl, choice_rule, choice_panel, choice_hand)),
            FadeIn(organ_panel), FadeIn(organ_content), FadeIn(organ_link),
            run_time=0.28,
        )
        self.play(
            beat_heart(organ_content[1], 4), beat_heart(org["heart"], 4),
            breathing(organ_content[0], 1, 1.18), breathing(org["airways"], 1, 1.14),
            run_time=2.05,
        )

        self.at("an automatic nerve network")
        # Route autonomic spinal trunk via head_overlays.body_brain_path behind the ear and jawline.
        trunk_core = body_brain_path(px, pic, L["p1"], "spine_lower", color=WHITE, width=4.0)
        trunk = style_body_path(trunk_core, color=WHITE, width=4.0, z=6)
        mid_pt = _nearest_on_curve(trunk_core, px(pic, *L["p1"]["spine_mid"]))
        upper_pt = _nearest_on_curve(trunk_core, px(pic, *L["p1"]["spine_upper"]))
        heart_pt = px(pic, *L["p1"]["heart"])
        lung_pt = px(pic, *L["p1"]["lung_right"])
        to_heart = smooth_trace([mid_pt, 0.5 * (mid_pt + heart_pt), heart_pt], WHITE, width=3.4, z=6)
        to_airways = smooth_trace([upper_pt, 0.45 * upper_pt + 0.55 * lung_pt, lung_pt], WHITE, width=3.4, z=6)
        self.play(draw_trace(trunk, run_time=1.10), FadeOut(VGroup(organ_panel, organ_content, organ_link)), run_time=1.15)

        self.at("the autonomic nervous system")
        name = stress_label("autonomic\nnervous system", TEXT, y=1.85, size=40)
        self.play(FadeIn(name), travel(trunk, WHITE, scale=0.80), run_time=0.85)

        self.at("adjusts your heart")
        heart_panel = inset_panel(point(3.48, -0.75), 3.80, 2.40, heart_shape(ORANGE, scale=1.75))
        heart_link = organ_leader(px(pic, *L["p1"]["heart"]), point(1.58, -0.75))
        self.play(draw_trace(to_heart, run_time=0.45), travel(to_heart, WHITE, scale=0.80),
                  FadeIn(heart_panel), FadeIn(heart_link), run_time=0.65)
        self.play(beat_heart(heart_panel.content, 2), beat_heart(org["heart"], 2), run_time=0.85)
        air_panel = inset_panel(point(3.48, -0.75), 3.80, 2.40, airways_shape(wide=True, scale=1.28))
        air_link = organ_leader(px(pic, *L["p1"]["airways_center"]), point(1.58, -0.75))
        self.play(
            FadeOut(heart_panel), FadeOut(heart_link),
            draw_trace(to_airways, run_time=0.45), travel(to_airways, WHITE, scale=0.80),
            FadeIn(air_panel), FadeIn(air_link),
            run_time=0.65,
        )
        self.play(breathing(air_panel.content, 1, 1.18), breathing(org["airways"], 1, 1.14), run_time=1.40)
        self.finish()


class S03TwoBranches(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pic = load_pic("p1")
        org = build_p1_organs(pic, wide=False, alarm=False, brain=True, pose="p1")
        fast, calm = org["fast"], org["calm"]
        tag = scope_tag(size=28, color=TEXT).set_z_index(10)
        self.add(pic, org["brain"], org["airways"], org["heart"], tag)

        self.at("two opposing nerve branches")
        branch_box = inset_panel(point(3.48, -0.55), 4.20, 3.45)
        sym_mini = VGroup(
            smooth_trace([point(2.65, 0.85), point(2.65, -0.25), point(2.40, -1.75)], ORANGE, width=5.5, z=10),
            smooth_trace([point(2.65, 0.15), point(3.15, -0.10), point(3.45, -0.35)], ORANGE, width=4.6, z=10),
            smooth_trace([point(2.65, -0.55), point(3.15, -0.75), point(3.45, -0.95)], ORANGE, width=4.6, z=10),
        )
        calm_mini = smooth_trace([point(4.30, 0.85), point(4.35, 0.05), point(4.15, -0.65), point(3.65, -1.15)],
                                 BLUE, width=5.5, z=10)
        self.play(
            FadeIn(branch_box),
            draw_trace(fast[0], 0.95), draw_trace(fast[1], 0.95), draw_trace(fast[2], 0.95),
            draw_trace(sym_mini[0], 0.95), draw_trace(sym_mini[1], 0.95), draw_trace(sym_mini[2], 0.95),
            run_time=1.15,
        )
        self.play(draw_trace(calm, 1.05), draw_trace(calm_mini, 1.05), run_time=1.15)

        self.at("orange sympathetic nervous system")
        fast_name = stress_label("sympathetic · action", ORANGE, y=2.55, size=36)
        self.play(FadeIn(fast_name), run_time=0.55)

        self.at("your alarm branch")
        self.play(travel(fast[0], ORANGE, scale=0.90), travel(sym_mini[0], ORANGE, scale=1.25), run_time=1.80)

        self.at("speeds up your heart")
        heart_panel = inset_panel(point(3.48, -0.55), 3.80, 2.45, heart_shape(ORANGE, scale=1.80))
        heart_link = organ_leader(px(pic, *L["p1"]["heart"]), point(1.58, -0.55))
        self.play(
            FadeOut(VGroup(branch_box, sym_mini, calm_mini)),
            set_heart_color(org["heart"], ORANGE),
            FadeIn(heart_panel), FadeIn(heart_link),
            run_time=0.38,
        )
        self.play(beat_heart(org["heart"], 2), beat_heart(heart_panel.content, 2), run_time=0.68)

        self.at("widens airways and pupils")
        pupil_closed = pupil_graphic(wide=False)
        pupil_open = pupil_graphic(wide=True)
        pupil_panel = inset_panel(point(3.48, 0.78), 3.80, 1.38, pupil_closed)
        eye_link = organ_leader(px(pic, 434, 82), point(1.58, 0.78), exit_x=-2.25, elbow_x=-0.30)

        air_panel = inset_panel(point(3.48, -1.25), 3.80, 1.85, airways_shape(wide=True, scale=1.08))
        air_link = organ_leader(px(pic, *L["p1"]["airways_center"]), point(1.58, -1.25), exit_x=-2.25, elbow_x=-0.30)

        self.play(FadeOut(VGroup(heart_panel, heart_link)), run_time=0.25)
        self.play(
            Transform(org["airways"], airways_overlay(pic, pose="p1", wide=True)),
            FadeIn(air_panel), FadeIn(air_link),
            run_time=0.55,
        )
        self.play(FadeIn(pupil_panel), FadeIn(eye_link), run_time=0.35)
        pupil_open.move_to(pupil_panel.box.get_center()).set_z_index(9)
        self.play(Transform(pupil_panel.content, pupil_open), run_time=0.50)

        self.at("activates sweat glands")
        palm_drops = sweat_drops(palm_sweat_positions(pic, "p1"), scale=0.52, rim=INK)
        sweat_panel = inset_panel(point(3.48, -0.65), 3.80, 2.25, damp_palm_graphic(scale=0.96))
        sweat_link = elbow_leader([px(pic, *L["p1"]["palm_left"]), point(0.40, -0.65), point(1.58, -0.65)])
        self.play(FadeOut(VGroup(pupil_panel, eye_link, air_panel, air_link)), run_time=0.28)
        self.play(
            FadeIn(sweat_panel), FadeIn(sweat_link), FadeIn(palm_drops),
            run_time=0.35,
        )
        self.play(
            LaggedStart(*[d.animate(rate_func=there_and_back).scale(1.16) for d in palm_drops], lag_ratio=0.18),
            LaggedStart(*[d.animate(rate_func=there_and_back).scale(1.16) for d in sweat_panel.content.drops], lag_ratio=0.18),
            run_time=0.80,
        )

        self.at("blue parasympathetic nervous system")
        calm_name = stress_label("parasympathetic · calming", BLUE, y=1.35, size=36)
        calm_heart_panel = inset_panel(point(3.48, -1.10), 3.80, 2.35, heart_shape(ORANGE, scale=1.50), stroke=BLUE)
        calm_heart_link = organ_leader(px(pic, *L["p1"]["heart"]), point(1.58, -1.10), color=BLUE)
        inset_calm_nerve = smooth_trace(
            [point(1.94, -0.34), point(2.42, -0.66), point(2.96, -1.00)],
            BLUE, width=4.2, z=10,
        )
        calm_down_arrow = Arrow(
            point(4.78, -0.64), point(4.78, -1.56),
            color=BLUE, buff=0, stroke_width=5.5,
        ).set_z_index(10)
        self.play(FadeOut(VGroup(palm_drops, sweat_panel, sweat_link)), run_time=0.30)
        self.play(
            fast_name.animate.set_opacity(0.35),
            fast.animate.set_opacity(0.40),
            FadeIn(calm_name),
            FadeIn(calm_heart_panel), FadeIn(calm_heart_link),
            draw_trace(inset_calm_nerve, 0.40),
            GrowArrow(calm_down_arrow),
            calm[2].animate.set_stroke(width=6.0),
            run_time=0.45,
        )

        self.at("calming branch for recovery")
        self.play(
            travel(calm, BLUE, scale=0.95),
            travel(inset_calm_nerve, BLUE, scale=1.15),
            calm_heart_panel.content[0].animate.set_stroke(BLUE, width=8.5, opacity=0.80),
            run_time=0.75,
        )
        self.play(
            beat_heart(org["heart"], 1, expansion=1.10),
            beat_heart(calm_heart_panel.content, 1, expansion=1.10),
            run_time=1.05,
        )
        self.finish()


class S04NotAllSpeedUp(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pic = load_pic("p1")
        org = build_p1_organs(pic, wide=True, alarm=True, brain=True, pose="p1")
        fast = org["fast"]
        upkeep = upkeep_overlay(pic, pose="p1")
        tag = scope_tag(size=28, color=TEXT).set_z_index(10)
        self.add(pic, org["brain"], org["airways"], org["heart"], fast, tag)

        self.at("here is a surprise")
        self.play(FadeIn(upkeep), run_time=0.60)

        self.at("the alarm does not")
        heart_panel = inset_panel(point(3.48, 1.15), 3.40, 2.20, heart_shape(ORANGE, scale=1.60))
        heart_link = organ_leader(px(pic, *L["p1"]["heart"]), point(1.78, 1.15))
        up_arrow = Arrow(point(5.65, 0.65), point(5.65, 1.65), color=ORANGE, buff=0, stroke_width=6).set_z_index(10)
        self.play(FadeIn(heart_panel), FadeIn(heart_link), GrowArrow(up_arrow), run_time=0.58)
        self.play(beat_heart(org["heart"], 4), beat_heart(heart_panel.content, 4), run_time=1.95)

        self.at("to send blood")
        # Route pulses cleanly into both upper-arm biceps and thighs, synchronizing all four muscle glows.
        arm_l_path = smooth_trace([
            px(pic, *L["p1"]["spine_upper"]),
            px(pic, *L["p1"]["shoulder_right"]),
            px(pic, *L["p1"]["upper_arm_right"]),
        ], ORANGE, width=3.2, z=5)
        arm_r_path = smooth_trace([
            px(pic, *L["p1"]["spine_upper"]),
            px(pic, *L["p1"]["shoulder_left"]),
            px(pic, *L["p1"]["upper_arm_left"]),
        ], ORANGE, width=3.2, z=5)
        leg_l_path = smooth_trace([
            px(pic, *L["p1"]["spine_mid"]),
            lm_lerp(pic, "p1", "hip", "hip_right", 0.55),
            px(pic, *L["p1"]["thigh_right"]),
        ], ORANGE, width=3.2, z=5)
        leg_r_path = smooth_trace([
            px(pic, *L["p1"]["spine_mid"]),
            lm_lerp(pic, "p1", "hip", "hip_left", 0.55),
            px(pic, *L["p1"]["thigh_left"]),
        ], ORANGE, width=3.2, z=5)
        muscle_glows = limb_muscle_glows(pic, pose="p1", scale=1.0)
        muscle_panel = inset_panel(point(3.48, 0.85), 3.60, 2.35, muscle_energy_graphic(scale=0.95), stroke=ORANGE)
        muscle_link = organ_leader(px(pic, *L["p1"]["thigh_left"]), point(1.68, 0.85), exit_x=-1.60, elbow_x=0.45, color=ORANGE)
        muscle_lbl = stress_label("blood to muscles", ORANGE, y=-0.90, size=32)
        self.play(FadeOut(VGroup(heart_panel, heart_link, up_arrow)), run_time=0.20)
        self.play(FadeIn(muscle_panel), FadeIn(muscle_link), FadeIn(muscle_lbl), run_time=0.28)
        self.play(
            LaggedStart(
                travel(arm_l_path, ORANGE, scale=0.68),
                travel(arm_r_path, ORANGE, scale=0.68),
                travel(leg_l_path, ORANGE, scale=0.72),
                travel(leg_r_path, ORANGE, scale=0.72),
                lag_ratio=0.04,
            ),
            FadeIn(muscle_glows, run_time=0.65),
            muscle_panel.content[2].animate(rate_func=there_and_back).scale(1.06),
            run_time=1.74,
        )

        self.at("it turns down")
        upkeep_panel = inset_panel(point(3.48, 0.15), 3.40, 2.20, upkeep_shape(scale=1.55))
        upkeep_link = organ_leader(px(pic, *L["p1"]["stomach"]), point(1.78, 0.15), elbow_x=0.40)
        down_arrow = Arrow(point(5.65, 0.65), point(5.65, -0.35), color=ORANGE, buff=0, stroke_width=6).set_z_index(10)
        upkeep_name = stress_label("routine upkeep", TEXT, y=-1.75, size=36)
        self.play(FadeOut(VGroup(muscle_glows, muscle_panel, muscle_link, muscle_lbl)), run_time=0.24)
        self.play(FadeIn(upkeep_panel), FadeIn(upkeep_link), GrowArrow(down_arrow), run_time=0.30)
        self.play(
            upkeep[1].animate.set_fill("#495662").set_stroke("#87919D"),
            upkeep_panel.content[1].animate.set_fill("#495662").set_stroke("#87919D"),
            FadeIn(upkeep_name),
            run_time=1.00,
        )

        self.at("the calming branch")
        to_upkeep = style_body_path(
            body_brain_path(px, pic, L["p1"], "stomach", color=BLUE, width=4.0),
            color=BLUE, width=4.0, z=6,
        )
        self.play(FadeOut(down_arrow), draw_trace(to_upkeep, 0.35), travel(to_upkeep, BLUE, scale=0.95), run_time=0.78)

        self.at("restores that upkeep")
        self.play(
            upkeep[1].animate.set_fill("#7BACC2").set_stroke(BLUE),
            upkeep_panel.content[1].animate.set_fill("#7BACC2").set_stroke(BLUE),
            run_time=1.40,
        )
        self.finish()


class S05SocialAndHormones(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pic = load_pic("p1")
        org = build_p1_organs(pic, wide=True, alarm=True, brain=True, pose="p1")
        fast = org["fast"]
        tag = scope_tag(size=28, color=TEXT).set_z_index(10)
        fading_arcs = faint_ear_arcs(pic, pose="p1")
        bell_panel = inset_panel(point(3.48, 1.05), 3.60, 2.35, bell_scare_graphic(scale=1.10), stroke=VESSEL)
        bell_lbl = stress_label("physical scare", TEXT, y=-0.75, size=34)
        self.add(pic, org["brain"], fading_arcs, bell_panel, bell_lbl, tag)

        self.at("physical scares")
        self.play(
            FadeOut(fading_arcs),
            bell_panel.animate.set_opacity(0.45),
            bell_lbl.animate.set_opacity(0.45),
            run_time=1.15,
        )

        self.at("expecting a crowd")
        c_panel = crowd_panel(center=point(3.48, 1.05), width=4.30, height=3.45)
        # Arc thought-bubble tail cleanly over the top of the crown into the brain shape's top edge.
        brain_top = org["brain"][0].get_top()
        thought_path = smooth_trace(
            [point(1.33, 1.85), point(-0.85, 3.55), point(-3.15, 3.86), brain_top],
            WHITE, width=2.8, opacity=0.80, z=6,
        )
        thought_dots = VGroup(
            Dot(point(1.00, 2.15), radius=0.08, color=WHITE),
            Dot(point(0.62, 2.45), radius=0.055, color=WHITE),
        ).set_z_index(7)
        crowd_lbl = stress_label("expecting a crowd", TEXT, y=-1.35, size=34)
        self.play(FadeOut(VGroup(bell_panel, bell_lbl)), run_time=0.28)
        self.play(
            FadeIn(c_panel), FadeIn(thought_dots), Create(thought_path[2]), FadeIn(crowd_lbl),
            run_time=0.67,
        )

        self.at("switch on your body's alarm")
        self.play(
            travel(thought_path, WHITE, scale=0.85),
            org["brain"].animate(rate_func=there_and_back).scale(1.20),
            run_time=1.10,
        )
        # Fade lungs and heart in cleanly together at their final scale/position before beating the heart.
        self.play(
            draw_trace(fast[0], 0.65), draw_trace(fast[1], 0.65), draw_trace(fast[2], 0.65),
            travel(fast[0], ORANGE, scale=0.90),
            FadeIn(org["airways"], run_time=0.50),
            FadeIn(org["heart"], run_time=0.50),
            run_time=0.80,
        )
        self.play(beat_heart(org["heart"], 2), run_time=1.00)

        self.at("nerves are only part")
        detail_loop = (
            org["loop"][1].copy()
            .scale(2.20)
            .stretch(1.18, 0)
            .move_to(point(4.24, 0.55))
            .set_stroke(VESSEL, width=5.5)
            .set_z_index(9)
        )
        detail_ticks = flow_chevrons(detail_loop, fractions=(0.12, 0.50, 0.86), color=VESSEL, scale=0.095, z=10)
        detail_blood_lbl = T("blood", size=26, color=TEXT).move_to(point(4.24, 0.55)).set_z_index(10)
        detail_kidney = kidney_shape().scale(0.84).move_to(point(2.02, 0.08)).set_fill("#77889A").set_z_index(9)
        blood_panel = inset_panel(point(3.48, 0.55), 4.60, 3.55)
        blood_link = organ_leader(org["loop"][1].point_from_proportion(0.75), point(1.18, 0.55), elbow_x=0.25)
        self.play(
            FadeOut(c_panel), FadeOut(thought_dots), FadeOut(thought_path[2]), FadeOut(crowd_lbl),
            FadeOut(org["airways"]), FadeOut(org["heart"]),
            run_time=0.35,
        )
        self.play(
            Create(org["loop"][0]), Create(org["loop"][1]),
            FadeIn(blood_panel), FadeIn(blood_link), Create(detail_loop),
            FadeIn(detail_ticks), FadeIn(detail_blood_lbl),
            run_time=1.00,
        )
        self.play(FadeIn(org["kidneys"]), FadeIn(detail_kidney), run_time=0.60)

        self.at("the brain also signals glands")
        detail_cap = adrenal_cap_shape(VESSEL).set_fill("#9AA9BA", opacity=1.0).scale(0.95).move_to(
            point(2.02, 0.72)
        ).set_z_index(10)
        detail_gland_lbl = T("gland", size=28, color=WHITE).move_to(point(2.02, 1.42)).set_z_index(10)
        self.play(
            travel(fast[0], ORANGE, scale=0.90),
            FadeIn(org["caps"]),
            FadeIn(detail_cap, run_time=0.45), FadeIn(detail_gland_lbl, run_time=0.40),
            run_time=1.55,
        )

        self.at("release hormones")
        fractions = [0.28, 0.33, 0.38, 0.43]
        hormone_colors = [ORANGE, GOLD, ORANGE, GOLD]
        messengers = messenger_dots(hormone_colors, fractions, org["loop"], radius=0.095)
        detail_dots = messenger_dots(hormone_colors, fractions, detail_loop, radius=0.15).set_z_index(11)
        body_targets = [d.get_center().copy() for d in messengers]
        detail_targets = [d.get_center().copy() for d in detail_dots]
        body_origin = org["caps"][0].get_center()
        detail_origin = detail_cap.get_center()
        for d in messengers:
            d.move_to(body_origin).set_opacity(0.0)
        for d in detail_dots:
            d.move_to(detail_origin).set_opacity(0.0)
        self.add(messengers, detail_dots)
        release_arrow = Arrow(
            point(2.40, 0.68),
            detail_loop.point_from_proportion(0.25) + LEFT * 0.14,
            color=VESSEL, buff=0, stroke_width=3.2, max_tip_length_to_length_ratio=0.24,
        ).set_z_index(10)
        hormone_lbl = stress_label("hormones in blood", TEXT, y=-1.85, size=36)
        self.play(
            GrowArrow(release_arrow),
            FadeIn(hormone_lbl),
            LaggedStart(
                *[d.animate.move_to(t).set_opacity(1.0) for d, t in zip(messengers, body_targets)],
                lag_ratio=0.16,
            ),
            LaggedStart(
                *[d.animate.move_to(t).set_opacity(1.0) for d, t in zip(detail_dots, detail_targets)],
                lag_ratio=0.16,
            ),
            run_time=0.85,
        )
        self.play(
            blood_motion(messengers, fractions, 0.52, path=org["loop"]),
            blood_motion(detail_dots, fractions, 0.52, path=detail_loop),
            run_time=2.20,
        )
        self.finish()


class S06AdrenalTwoSpeeds(SpokenScene):
    def construct(self):
        pic = load_pic("p1")
        bg_rgb = pic.pixel_array[10, pic.pixel_array.shape[1] - 10, :3]
        self.camera.background_color = "#{:02X}{:02X}{:02X}".format(int(bg_rgb[0]), int(bg_rgb[1]), int(bg_rgb[2]))
        org = build_p1_organs(pic, wide=False, alarm=False, blood=True, brain=True, pose="p1")
        fast = org["fast"]
        tag = scope_tag(size=28, color=TEXT).set_z_index(10)
        body_overlays = VGroup(org["brain"], org["loop"], org["kidneys"], org["caps"], fast)
        self.add(pic, body_overlays, tag)

        # Pre-compute zoomed anchor directly from the viewer-right adrenal landmark before pic is scaled.
        adrenal_r_zoomed = zoom_pt(org["caps"][1].get_center())
        board, enlarged_kidney, rim, core, vessel_seg, link = adrenal_detail(adrenal_r_zoomed)
        gland_name = stress_label("adrenal gland", TEXT, y=2.26, size=37).set_z_index(10)

        self.at("one adrenal gland")
        self.play(
            pic.animate.scale(ZOOM, about_point=ZOOM_PIVOT),
            body_overlays.animate.scale(ZOOM, about_point=ZOOM_PIVOT),
            FadeIn(board), FadeIn(enlarged_kidney), FadeIn(vessel_seg), FadeIn(link),
            run_time=1.05,
            rate_func=smooth,
        )
        self.play(FadeIn(rim, shift=DOWN * 0.45), FadeIn(gland_name), run_time=0.75)

        self.at("under sudden stress")
        # pic is already scaled by ZOOM, so px(pic, ...) inside body_brain_path returns zoomed coordinates directly.
        to_adrenal = style_body_path(
            body_brain_path(px, pic, L["p1"], "adrenal_left", color=ORANGE, width=4.0),
            color=ORANGE, width=4.0, z=6,
        )
        inset_nerve = smooth_trace([point(1.55, 1.62), point(2.00, 1.52), point(2.45, 1.20), point(2.94, 0.92)],
                                   ORANGE, width=5.0, z=10)
        self.play(draw_trace(to_adrenal, 0.45), travel(to_adrenal, ORANGE, scale=0.95), run_time=1.25)
        self.play(draw_trace(inset_nerve, 0.35), travel(inset_nerve, ORANGE, scale=1.25), run_time=1.15)

        self.at("its orange core")
        self.play(GrowFromCenter(core), run_time=0.65)

        self.at("release adrenaline")
        adrenaline_name = stress_label("adrenaline · seconds", ORANGE, y=-2.01, size=32).set_z_index(10)
        fractions = [0.70, 0.74, 0.78, 0.82]
        adrenaline = messenger_dots(ORANGE, fractions, org["loop"], radius=0.105)
        release_path = VMobject()
        release_path.set_points_smoothly([
            point(3.16, 0.88),
            point(4.25, 0.40),
            point(5.05, -0.45),
            point(5.20, -1.05),
            point(4.55, -1.40),
        ])
        self.play(FadeIn(adrenaline), FadeIn(adrenaline_name), run_time=0.40)
        self.play(
            blood_motion(adrenaline, fractions, 0.55, path=org["loop"]),
            travel(release_path, ORANGE, scale=1.35),
            run_time=2.35,
        )

        self.at("adrenaline boosts your pulse")
        gland_detail = VGroup(enlarged_kidney, rim, core, vessel_seg, inset_nerve)
        zoomed_heart = heart_overlay(pic, pose="p1", color=ORANGE, scale=0.54 * ZOOM)
        heart_detail = heart_shape(ORANGE, scale=2.15).move_to(point(3.47, 0.22)).set_z_index(10)
        self.play(FadeOut(VGroup(gland_detail, gland_name, link)), run_time=0.22)
        self.play(FadeIn(zoomed_heart), FadeIn(heart_detail), run_time=0.24)
        self.play(beat_heart(zoomed_heart, 2), beat_heart(heart_detail, 2), run_time=0.84)

        self.at("widens airways")
        zoomed_air = airways_overlay(pic, pose="p1", wide=False, scale=0.52 * ZOOM)
        zoomed_air_wide = airways_overlay(pic, pose="p1", wide=True, scale=0.52 * ZOOM)
        lungs_detail = airways_shape(wide=True, scale=1.65).move_to(point(3.47, 0.22)).set_z_index(10)
        self.add(zoomed_air)
        self.play(FadeOut(heart_detail), run_time=0.20)
        self.play(Transform(zoomed_air, zoomed_air_wide), FadeIn(lungs_detail), run_time=0.52)

        self.at("rushes energy to muscles")
        # Split downward arterial flow symmetrically from lower torso into left and right thighs (clear of groin).
        m_glows = limb_muscle_glows(pic, pose="p1", scale=ZOOM)
        bifurcation = px(pic, *L["p1"]["navel"])
        leg_l_path = smooth_trace([
            bifurcation,
            lm_lerp(pic, "p1", "hip", "hip_right", 0.62),
            px(pic, *L["p1"]["thigh_right"]),
        ], ORANGE, width=3.2, z=6)
        leg_r_path = smooth_trace([
            bifurcation,
            lm_lerp(pic, "p1", "hip", "hip_left", 0.62),
            px(pic, *L["p1"]["thigh_left"]),
        ], ORANGE, width=3.2, z=6)
        muscle_detail = muscle_energy_graphic(scale=1.35).move_to(point(3.47, 0.32)).set_z_index(10)
        self.play(FadeOut(lungs_detail), run_time=0.18)
        self.play(FadeIn(muscle_detail), run_time=0.22)
        self.play(
            travel(leg_l_path, ORANGE, scale=0.78),
            travel(leg_r_path, ORANGE, scale=0.78),
            FadeIn(m_glows, run_time=0.70),
            muscle_detail[2].animate(rate_func=there_and_back).scale(1.06),
            blood_motion(adrenaline, [f + 0.55 for f in fractions], 0.44, path=org["loop"]),
            run_time=1.45,
        )

        self.at("for ongoing challenges")
        self.play(
            FadeOut(VGroup(adrenaline, adrenaline_name, m_glows, zoomed_heart, zoomed_air, muscle_detail, to_adrenal)),
            run_time=0.32,
        )
        self.play(
            FadeIn(VGroup(enlarged_kidney, rim, core, vessel_seg, gland_name, link)),
            run_time=0.40,
        )

        self.at("the gold outer part")
        cortisol_lbl = stress_label("cortisol · slower", GOLD, y=-2.01, size=32).set_z_index(10)
        self.play(
            rim.animate.set_fill(GOLD).set_stroke(GOLD),
            org["caps"][1].animate.set_fill(GOLD).set_stroke(GOLD),
            FadeIn(cortisol_lbl),
            run_time=0.72,
        )

        self.at("can release a slower hormone")
        gold = messenger_dots(GOLD, [0.69, 0.73, 0.77], org["loop"], radius=0.105)
        gold_release = VMobject()
        gold_release.set_points_smoothly([
            point(3.80, 1.05),
            point(4.65, 0.45),
            point(5.25, -0.35),
            point(5.25, -1.02),
            point(4.55, -1.40),
        ])
        self.play(
            LaggedStart(*[FadeIn(dot) for dot in gold], lag_ratio=0.55),
            travel(gold_release, GOLD, scale=1.35),
            run_time=1.55,
        )

        self.at("called cortisol")
        self.play(Indicate(cortisol_lbl, color=GOLD, scale_factor=1.04), run_time=0.45)

        # Calmly pull camera back out to full frame ready for S07.
        body_overlays.add(gold)
        self.play(
            pic.animate.scale(1.0 / ZOOM, about_point=ZOOM_PIVOT),
            body_overlays.animate.scale(1.0 / ZOOM, about_point=ZOOM_PIVOT),
            FadeOut(VGroup(board, enlarged_kidney, rim, core, vessel_seg, gland_name, link, cortisol_lbl)),
            run_time=1.05,
            rate_func=smooth,
        )
        self.finish()


class S07CortisolAndGuiding(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pic = load_pic("p1")
        org = build_p1_organs(pic, wide=True, alarm=True, blood=True, brain=True, pose="p1")
        org["kidneys"].set_opacity(0.68)
        org["caps"][1].set_fill(GOLD).set_stroke(GOLD)
        torso_bg = torso_backdrop(pic, pose="p1")
        fast, slow, tag = clocks(0.12, 0.10)
        fractions = [0.04, 0.13, 0.25, 0.38, 0.52, 0.64, 0.76, 0.89]
        gold = messenger_dots(GOLD, fractions, org["loop"])
        (
            s_frame, s_lumen, s_path, s_dots, s_fracs,
            s_crystals, s_sugar_fracs, s_cort_legend, s_sugar_legend,
        ) = blood_sugar_panel()
        s_link = organ_leader(
            org["loop"][1].point_from_proportion(0.75),
            point(0.67, 1.85), exit_x=-2.25, elbow_x=-0.20,
        )
        self.add(pic, org["brain"], torso_bg, org["loop"], org["kidneys"], org["caps"], org["heart"], tag)

        self.at("cortisol travels in blood")
        self.play(
            LaggedStart(*[FadeIn(dot) for dot in gold], lag_ratio=0.16),
            FadeIn(s_frame), FadeIn(s_lumen), FadeIn(s_dots), FadeIn(s_cort_legend), FadeIn(s_link),
            run_time=1.00,
        )

        self.at("keep blood sugar available")
        self.play(
            FadeIn(s_crystals),
            blood_motion(gold, fractions, 0.14, path=org["loop"]),
            blood_motion(s_dots, s_fracs, 0.10, path=s_path),
            blood_motion(s_crystals, s_sugar_fracs, 0.10, path=s_path),
            run_time=0.92,
        )
        self.play(FadeIn(s_sugar_legend), run_time=0.58)

        self.at("building and clearing")
        self.play(FadeIn(slow), run_time=0.68)
        self.add(slow.bar)
        self.play(
            slow.level.animate.set_value(0.43),
            blood_motion(gold, [f + 0.14 for f in fractions], 0.14, path=org["loop"]),
            blood_motion(s_dots, [f + 0.10 for f in s_fracs], 0.10, path=s_path),
            blood_motion(s_crystals, [f + 0.10 for f in s_sugar_fracs], 0.10, path=s_path),
            run_time=2.20,
        )

        self.at("two alarm speeds")
        sugar_group = VGroup(s_frame, s_lumen, s_dots, s_crystals, s_cort_legend, s_sugar_legend, s_link)
        self.play(FadeOut(sugar_group), run_time=0.28)
        self.play(FadeIn(fast), run_time=0.34)
        self.add(fast.bar)
        self.play(fast.level.animate.set_value(0.93), slow.level.animate.set_value(0.55), run_time=0.85)

        self.at("fast signals and slower cortisol")
        self.play(
            beat_heart(org["heart"], 6),
            slow.level.animate.set_value(0.78),
            blood_motion(gold, [f + 0.28 for f in fractions], 0.72, path=org["loop"]),
            run_time=5.40,
        )
        self.finish()


class S08Predict(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pic, org, fast, slow, tag, gold, cover, loop_veil, fractions = recovery_setup(
            "p1", fast_level=0.93, slow_level=0.78, start_offset=0.0,
        )
        self.add(
            pic, org["brain"], org["torso_bg"], org["loop"], org["kidneys"], org["caps"],
            org["heart"], fast, fast.bar, slow, slow.bar, tag, gold,
        )

        self.at("the bicycle rolls past")
        road = Line(point(1.95, -2.42), point(5.00, -2.42), color=VESSEL, stroke_width=2.2, stroke_opacity=0.65).set_z_index(9)
        bike = bike_icon(scale=1.18).move_to(point(2.55, -2.00)).set_z_index(10)
        bike_panel = inset_panel(point(3.47, -2.02), 3.60, 1.50)
        self.play(
            FadeIn(bike_panel), FadeIn(road), FadeIn(bike),
            blood_motion(gold, fractions, 0.06, path=org["loop"]),
            run_time=0.45,
        )
        self.play(
            bike.animate(rate_func=linear).shift(RIGHT * 1.65),
            blood_motion(gold, [f + 0.06 for f in fractions], 0.08, path=org["loop"]),
            run_time=1.05,
        )
        self.play(
            FadeOut(bike, shift=RIGHT * 0.45),
            FadeOut(VGroup(bike_panel, road)),
            run_time=0.35,
        )

        self.at("the scare ends")
        # Smoothly crossfade into the natural open-eyed relaxed pose while aligning the brain_shape anchor.
        p5 = load_pic("p5")
        _, calm = body_nerves(p5, pose="p5")
        p5_brain = brain_shape(px, p5, L["p5"], color=WHITE).set_z_index(7)
        pic = crossfade_pose(
            self, pic, p5, run_time=0.15,
            extra=(org["brain"].animate.move_to(p5_brain.get_center()),),
        )
        self.play(
            draw_trace(calm, run_time=0.80),
            blood_motion(gold, [f + 0.14 for f in fractions], 0.06, path=org["loop"]),
            run_time=0.80,
        )

        self.at("blue calming nerves")
        settling_panel = inset_panel(point(3.47, -2.02), 3.20, 1.50, heart_shape(ORANGE, scale=1.22))
        settling_link = organ_leader(px(pic, *L["p5"]["heart"]), point(1.87, -2.02))
        self.play(travel(calm, BLUE, scale=0.95), FadeIn(settling_panel), FadeIn(settling_link), run_time=0.60)
        self.play(
            beat_heart(settling_panel.content, 3), beat_heart(org["heart"], 3),
            blood_motion(gold, [f + 0.20 for f in fractions], 0.06, path=org["loop"]),
            run_time=1.55,
        )

        self.at("racing heart")
        self.play(
            beat_heart(org["heart"], 2),
            beat_heart(settling_panel.content, 2),
            fast.level.animate.set_value(0.54),
            blood_motion(gold, [f + 0.26 for f in fractions], 0.06, path=org["loop"]),
            run_time=1.35,
        )

        self.at("does that calming branch")
        question = prediction_card()
        torso_cover = torso_cortisol_cover(org["loop"])
        # Mask both the right cortisol bar and the torso cortisol dots behind a '?' hold state until reveal.
        self.play(
            FadeOut(VGroup(settling_panel, settling_link)),
            FadeIn(cover, shift=LEFT * 0.40),
            FadeOut(gold),
            FadeIn(loop_veil),
            FadeIn(torso_cover),
            org["loop"][1].animate.set_stroke(VEIL, opacity=0.45),
            org["caps"][1].animate.set_fill(VEIL).set_stroke(VEIL),
            run_time=0.45,
        )
        self.play(FadeIn(question.question), run_time=0.55)

        self.at("gold cortisol right away")
        self.play(FadeIn(question.chips[0]), run_time=0.50)

        self.at("clear separately", lead=0.10)
        self.play(FadeIn(question.chips[1]), run_time=0.50)
        self.finish()


class S09PredictPause(Scene):
    def construct(self):
        self.camera.background_color = SLATE
        pic, org, fast, slow, tag, gold, cover, loop_veil, fractions = recovery_setup(
            "p5", fast_level=0.54, slow_level=0.78, start_offset=0.32,
        )
        veil_cortisol_state(gold, org["loop"], org["caps"])
        torso_cover = torso_cortisol_cover(org["loop"])
        calm = org["calm"]
        self.add(
            pic, org["brain"], org["torso_bg"], org["loop"], loop_veil, torso_cover,
            org["kidneys"], org["caps"], org["heart"], calm, fast, fast.bar,
            slow, slow.bar, tag, cover, prediction_card(),
        )
        # 4.5 s deliberate thinking pause with gentle BLUE calming pulses while torso cortisol stays masked.
        self.wait(0.55)
        self.play(
            travel(calm, BLUE, scale=0.90),
            run_time=1.40,
        )
        self.wait(0.60)
        self.play(
            travel(calm, BLUE, scale=0.90),
            run_time=1.40,
        )
        self.wait(0.55)


class S10Reveal(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pic, org, fast, slow, tag, gold, cover, loop_veil, fractions = recovery_setup(
            "p5", fast_level=0.54, slow_level=0.78, start_offset=0.32,
        )
        veil_cortisol_state(gold, org["loop"], org["caps"])
        torso_cover = torso_cortisol_cover(org["loop"])
        calm = org["calm"]
        question = prediction_card()
        self.add(
            pic, org["brain"], org["torso_bg"], org["loop"], loop_veil, torso_cover,
            org["kidneys"], org["caps"], org["heart"], calm, fast, fast.bar,
            slow, tag, cover, question,
        )

        self.at("separately")
        wrong = question.chips[0]
        choice = question.chips[1]
        self.play(
            wrong[0].animate.set_fill(BOARD, opacity=0.35).set_stroke(VESSEL, opacity=0.28),
            wrong[1].animate.set_opacity(0.24),
            choice[0].animate.set_fill(GOLD, opacity=0.26).set_stroke(GOLD, width=3.0),
            choice[1].animate.set_color(GOLD),
            run_time=0.32,
        )
        self.play(
            FadeOut(cover),
            FadeOut(loop_veil),
            FadeOut(torso_cover),
            FadeOut(question),
            run_time=0.18,
        )
        bar_in = slow.bar.copy().clear_updaters()
        self.play(
            FadeIn(bar_in),
            org["loop"][1].animate.set_stroke(VESSEL, opacity=1.0),
            org["caps"][1].animate.set_fill(GOLD).set_stroke(GOLD),
            FadeIn(gold),
            run_time=0.22,
        )
        self.remove(bar_in)
        self.add(slow.bar)

        self.at("calming nerves act directly")
        settling_panel = inset_panel(point(3.47, -2.02), 3.20, 1.50, heart_shape(ORANGE, scale=1.22))
        settling_link = organ_leader(px(pic, *L["p5"]["heart"]), point(1.87, -2.02))
        self.play(travel(calm, BLUE, scale=0.95), FadeIn(settling_panel), FadeIn(settling_link), run_time=1.65)

        self.at("your pulse begins settling")
        self.play(
            beat_heart(org["heart"], 3),
            beat_heart(settling_panel.content, 3),
            fast.level.animate.set_value(0.31),
            run_time=2.25,
        )

        self.at("your pulse can approach")
        self.play(
            beat_heart(org["heart"], 2),
            beat_heart(settling_panel.content, 2, expansion=1.18),
            fast.level.animate.set_value(0.15),
            run_time=2.00,
        )

        self.at("cortisol is still circulating")
        self.play(
            FadeOut(VGroup(settling_panel, settling_link)),
            blood_motion(gold, fractions, 0.30, path=org["loop"]),
            run_time=2.85,
        )

        self.at("gold cortisol already rides")
        circulation = org["loop"][1].copy().set_stroke(GOLD, width=18, opacity=0.65).set_z_index(8)
        rim_kidney = kidney_shape().scale(0.78).move_to(point(3.47, -2.30)).set_fill("#77889A").set_z_index(9)
        rim_cap = adrenal_cap_shape(GOLD).scale(1.18).move_to(point(3.47, -1.74)).set_z_index(10)
        rim_panel = inset_panel(point(3.47, -2.02), 3.20, 1.50)
        # Anchor leader line directly onto the left adrenal gland cap atop the left kidney.
        rim_link = organ_leader(org["caps"][1].get_center(), point(1.87, -2.02))
        self.play(
            blood_motion(gold, [f + 0.30 for f in fractions], 0.25, path=org["loop"]),
            ShowPassingFlash(circulation, time_width=0.35, rate_func=linear),
            run_time=2.45,
        )
        self.play(
            FadeIn(rim_panel), FadeIn(rim_kidney), FadeIn(rim_cap), FadeIn(rim_link),
            blood_motion(gold, [f + 0.55 for f in fractions], 0.05, path=org["loop"]),
            run_time=0.55,
        )

        self.at("release drops")
        self.play(
            org["caps"][1].animate.set_fill(VESSEL).set_stroke(VESSEL),
            rim_cap.animate.set_fill(ANATOMY).set_stroke(VESSEL),
            slow.level.animate.set_value(0.70),
            run_time=1.05,
        )

        self.at("your body clears it")
        # Hold the dimming adrenal callout through clearance so it stays readable for ~3 seconds.
        self.play(
            FadeOut(gold[3]), FadeOut(gold[5]),
            slow.level.animate.set_value(0.57),
            run_time=1.35,
        )
        self.play(FadeOut(VGroup(rim_panel, rim_kidney, rim_cap, rim_link)), run_time=0.30)
        self.finish()


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pic, org, fast, slow, tag, _, _, _, _ = recovery_setup("p5", fast_level=0.15, slow_level=0.57)
        org["caps"][1].set_fill(VESSEL).set_stroke(VESSEL)
        calm = org["calm"]
        # Six dots remaining after S10Reveal's circulation and clearance.
        remaining = [0.04, 0.13, 0.25, 0.52, 0.76, 0.89]
        fractions = [f for f in remaining]
        gold = messenger_dots(GOLD, [f % 1.0 for f in fractions], org["loop"])
        self.add(
            pic, org["brain"], org["torso_bg"], org["loop"], org["kidneys"], org["caps"],
            org["heart"], calm, fast, fast.bar, slow, slow.bar, tag, gold,
        )

        self.at("wind down on two clocks")
        resting_panel = inset_panel(point(3.47, -2.02), 3.20, 1.50, heart_shape(ORANGE, scale=1.22))
        resting_link = organ_leader(px(pic, *L["p5"]["heart"]), point(1.87, -2.02))
        self.play(FadeIn(resting_panel), FadeIn(resting_link), run_time=0.52)
        self.play(
            beat_heart(org["heart"], 1),
            beat_heart(resting_panel.content, 1, expansion=1.16),
            slow.level.animate.set_value(0.49),
            blood_motion(gold, fractions, 0.16, path=org["loop"]),
            run_time=1.60,
        )

        self.at("fast signals fire in seconds")
        # Briefly pulse the fast-signal clock, sympathetic nerve, and heart on 'fire in seconds', then settle swiftly.
        self.play(
            Indicate(fast.heading, color=ORANGE, scale_factor=1.035),
            fast.level.animate(rate_func=rush_from).set_value(0.72),
            travel(org["fast"][0], ORANGE, scale=0.80),
            beat_heart(org["heart"], 2, expansion=1.28),
            beat_heart(resting_panel.content, 2, expansion=1.28),
            run_time=0.55,
        )
        self.play(
            fast.level.animate(rate_func=smooth).set_value(0.12),
            beat_heart(org["heart"], 1, expansion=1.14),
            beat_heart(resting_panel.content, 1, expansion=1.14),
            run_time=0.95,
        )

        self.at("calming nerves and slow cortisol clearance")
        self.play(FadeOut(VGroup(resting_panel, resting_link)), run_time=0.30)
        self.play(
            travel(calm, BLUE, scale=0.95),
            beat_heart(org["heart"], 3, expansion=1.16),
            slow.level.animate.set_value(0.31),
            blood_motion(gold, [f + 0.16 for f in fractions], 0.27, path=org["loop"]),
            run_time=3.10,
        )

        self.at("on separate clocks")
        remaining_gold = VGroup(gold[1], gold[3], gold[5])
        remaining_fractions = [f + 0.43 for f in fractions[1::2]]
        self.play(
            LaggedStart(FadeOut(gold[0]), FadeOut(gold[2]), FadeOut(gold[4]), lag_ratio=0.60),
            blood_motion(remaining_gold, remaining_fractions, 0.24, path=org["loop"]),
            slow.level.animate(rate_func=linear).set_value(0.15),
            run_time=2.60,
        )

        self.at("scientists measure both clocks")
        torso_overlays = VGroup(
            org["brain"], org["torso_bg"], org["loop"], org["kidneys"], org["caps"],
            org["heart"], calm, remaining_gold,
        )
        arm_cuff = arm_cuff_on_body(pic, pose="p5")
        cuff_panel = inset_panel(point(2.15, -2.05), 2.00, 1.40, cuff_badge_icon(), stroke=WHITE, radius=0.18)
        self.play(FadeOut(torso_overlays), run_time=0.35)
        self.remove(torso_overlays)
        self.play(FadeIn(arm_cuff, shift=LEFT * 0.08), FadeIn(cuff_panel, shift=RIGHT * 0.18), run_time=0.62)

        self.at("during a speaking test")
        mouth_swab = mouth_swab_on_body(pic, pose="p5")
        swab_panel = inset_panel(point(4.45, -2.05), 2.00, 1.40, swab_badge_icon(), stroke=WHITE, radius=0.18)
        self.play(FadeIn(mouth_swab, shift=LEFT * 0.08), FadeIn(swab_panel, shift=UP * 0.18), run_time=0.95)

        self.at("without adding extra stress")
        mark = T("?", size=50, color=WHITE).move_to(point(6.05, -2.05)).set_z_index(10)
        self.play(
            FadeIn(mark),
            slow.level.animate.set_value(0.12),
            run_time=1.65,
        )
        self.finish()


class S12End(EndCard):
    LINE = "Calming nerves slow your heart while cortisol clears on a slower clock."
