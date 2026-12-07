"""Faces, Voices and Posture Clues, animated over finished illustrations against locked Kokoro narration."""

import json
import random
import sys
from pathlib import Path

# head_overlays lives in explainers/_pipeline (render.py runs with PYTHONPATH=_pipeline)
from head_overlays import brain_shape, body_brain_path

from bp_parts import *
from bp_style import EndCard, SpokenScene, TitleCard

# Color map carried from the lesson:
# GOLD = face, BLUE = voice, GREEN = posture, PURPLE = context,
# CREAM = activity materials & schematic bones/tethers, TEAL = verbal check-ins.
SLATE = "#29303C"
INK = "#1B222D"
PURPLE = "#A888E0"
CREAM = "#F4DDB2"
ROOM_EDGE = "#46536B"
TITLE = "More Than a Face: Four Clues"
LESSON = "Faces, Voices and Posture Clues"

FILM_DIR = Path(__file__).resolve().parent
IMG_DIR = FILM_DIR / "img"
L = json.load(open(FILM_DIR / "redo/landmarks.json"))

# Z-order layers: room backdrops behind cutouts, illustrations next, translucent cues & routes on top, props & text highest.
IMG_LAYER = -5
MOTE_LAYER = -3
FRAME_LAYER = 1
OVERLAY_LAYER = 3
PROP = 6
TEXT_LAYER = 10

# Right-third clean column anchor for labels, waves, inset panels, chips, and bubbles.
RIGHT_X = 4.50

# Calm camera push-in onto the child's face in s02 (mathematically seam-free on all 4 edges).
FACE_ZOOM = 1.75
FACE_PIVOT = np.array([-2.85, 3.85, 0.0])

_BG_RGB_CACHE = {}
_CUTOUT_CACHE = {}
_P3_SPLIT_CACHE = None
_POSTURE_PTS_CACHE = {}


def pt(x, y):
    return np.array([x, y, 0.0])


def _resolve_img(path):
    p = Path(path)
    if not p.is_absolute():
        p = IMG_DIR / p
    return p


def _load_rgba(path):
    src = ImageMobject(str(_resolve_img(path)))
    arr = src.pixel_array
    if arr.shape[2] == 3:
        alpha = np.full(arr.shape[:2] + (1,), 255, dtype=np.uint8)
        return np.concatenate([arr, alpha], axis=2)
    return arr.copy()


def _bg_rgb_of(path="p1.png"):
    key = str(_resolve_img(path))
    if key not in _BG_RGB_CACHE:
        arr = _load_rgba(path)
        H, W = arr.shape[:2]
        patch = arr[int(0.10 * H):int(0.90 * H), int(0.68 * W):int(0.96 * W), :3].astype(np.float32)
        _BG_RGB_CACHE[key] = np.median(patch.reshape(-1, 3), axis=0)
    return _BG_RGB_CACHE[key]


def picture_bg_hex(path="p1.png"):
    try:
        r, g, b = [int(round(float(v))) for v in _bg_rgb_of(path)]
        return f"#{r:02X}{g:02X}{b:02X}"
    except Exception:
        return SLATE


def _flood_bg_mask(is_bg):
    """Return boolean mask of background pixels connected to the top, left, or right edges."""
    H, W = is_bg.shape
    try:
        from scipy.ndimage import label as _cc_label
        labeled, _ = _cc_label(is_bg)
        seeds = set(np.unique(labeled[0, :])) | set(np.unique(labeled[:, 0])) | set(np.unique(labeled[:, -1]))
        seeds.discard(0)
        if not seeds:
            return np.zeros_like(is_bg, dtype=bool)
        return np.isin(labeled, list(seeds))
    except Exception:
        mask = np.zeros_like(is_bg, dtype=bool)
        mask[0, :] = is_bg[0, :]
        mask[:, 0] = is_bg[:, 0]
        mask[:, -1] = is_bg[:, -1]
        for _ in range(8):
            prev = mask.copy()
            for y in range(1, H):
                mask[y] |= mask[y - 1] & is_bg[y]
            for y in range(H - 2, -1, -1):
                mask[y] |= mask[y + 1] & is_bg[y]
            for x in range(1, W):
                mask[:, x] |= mask[:, x - 1] & is_bg[:, x]
            for x in range(W - 2, -1, -1):
                mask[:, x] |= mask[:, x + 1] & is_bg[:, x]
            if np.array_equal(mask, prev):
                break
        return mask


def _dilate_mask(mask, radius=4):
    out = mask.copy()
    for _ in range(radius):
        nxt = out.copy()
        nxt[1:, :] |= out[:-1, :]
        nxt[:-1, :] |= out[1:, :]
        nxt[:, 1:] |= out[:, :-1]
        nxt[:, :-1] |= out[:, 1:]
        out = nxt
    return out


def _erode_mask(mask, radius=3):
    out = mask.copy()
    for _ in range(radius):
        nxt = out.copy()
        nxt[1:, :] &= out[:-1, :]
        nxt[:-1, :] &= out[1:, :]
        nxt[:, 1:] &= out[:, :-1]
        nxt[:, :-1] &= out[:, 1:]
        nxt[0, :] = False
        nxt[-1, :] = False
        nxt[:, 0] = False
        nxt[:, -1] = False
        out = nxt
    return out


def _cutout_rgba(path, clear_upper_islands=True):
    """Return RGBA array with the flat dark-slate background keyed cleanly to transparent."""
    key = (str(_resolve_img(path)), clear_upper_islands)
    if key in _CUTOUT_CACHE:
        return _CUTOUT_CACHE[key]
    arr = _load_rgba(path)
    H, W = arr.shape[:2]
    rgb = arr[:, :, :3].astype(np.float32)
    bg_rgb = _bg_rgb_of(path)
    dist = np.sqrt(((rgb - bg_rgb) ** 2).sum(axis=-1))
    is_bg = dist < 15.0
    bg_mask = _flood_bg_mask(is_bg)
    if clear_upper_islands:
        cut_y = int(0.75 * H)
        cool_slate = (rgb[:cut_y, :, 2] - rgb[:cut_y, :, 0]) > 5.0
        bg_mask[:cut_y, :] |= (dist[:cut_y, :] < 12.5) & cool_slate
    near = _dilate_mask(bg_mask, radius=1)
    rim = near & (~bg_mask)
    alpha = np.full((H, W), 255, dtype=np.uint8)
    alpha[bg_mask] = 0
    alpha[rim] = np.clip((dist[rim] - 8.0) / 14.0 * 255.0, 0.0, 255.0).astype(np.uint8)
    arr[:, :, 3] = alpha
    _CUTOUT_CACHE[key] = arr
    return arr


def _fit_fullscreen(im, z=IMG_LAYER):
    im.scale_to_fit_width(config.frame_width)
    if im.height < config.frame_height:
        im.scale_to_fit_height(config.frame_height)
    im.move_to(ORIGIN)
    im.set_z_index(z)
    return im


def picture(path):
    im = ImageMobject(str(_resolve_img(path)))
    return _fit_fullscreen(im, z=IMG_LAYER)


def picture_cutout(path, clear_upper_islands=True):
    """Full-frame portrait composited with a clean alpha silhouette so backdrops layer behind it."""
    im = ImageMobject(_cutout_rgba(path, clear_upper_islands=clear_upper_islands).copy())
    return _fit_fullscreen(im, z=IMG_LAYER)


def picture_cutout_wide_eyes():
    """p7 cutout with crisped eye whites so the wide-eyed expression reads clearly at video scale."""
    arr = _cutout_rgba("p7.png", clear_upper_islands=True).copy()
    H, W = arr.shape[:2]
    Y, X = np.mgrid[0:H, 0:W]
    rgb = arr[:, :, :3].astype(np.float32)
    lm = L["p7"]
    for key in ("eye_right", "eye_left"):
        ex, ey = float(lm[key][0]), float(lm[key][1])
        in_eye = ((X - ex) ** 2 + (Y - ey) ** 2) <= (20.0 ** 2)
        spread = rgb.max(axis=-1) - rgb.min(axis=-1)
        is_sclera = in_eye & (rgb[:, :, 0] > 185.0) & (rgb[:, :, 1] > 180.0) & (rgb[:, :, 2] > 175.0) & (spread < 28.0)
        if np.any(is_sclera):
            arr[is_sclera, 0] = np.clip(np.round(0.35 * rgb[is_sclera, 0] + 0.65 * 252.0), 0, 255).astype(np.uint8)
            arr[is_sclera, 1] = np.clip(np.round(0.35 * rgb[is_sclera, 1] + 0.65 * 250.0), 0, 255).astype(np.uint8)
            arr[is_sclera, 2] = np.clip(np.round(0.35 * rgb[is_sclera, 2] + 0.65 * 246.0), 0, 255).astype(np.uint8)
    return _fit_fullscreen(ImageMobject(arr), z=IMG_LAYER)


def _p3_split_hand():
    """Return (no_hand_rgba, hand_only_rgba) from p3.png so s04 starts hand-down and raises fingers on cue."""
    global _P3_SPLIT_CACHE
    if _P3_SPLIT_CACHE is not None:
        return _P3_SPLIT_CACHE

    arr = _load_rgba("p3.png")
    H, W = arr.shape[:2]
    rgb = arr[:, :, :3].astype(np.float32)
    bg = _bg_rgb_of("p3.png")
    bg_u8 = np.clip(np.round(bg), 0, 255).astype(np.uint8)

    lm = L["p3"]
    dist_bg = np.sqrt(((rgb - bg) ** 2).sum(axis=-1))
    is_bg = dist_bg < 18.0
    is_skin = (rgb[:, :, 0] > 148.0) & ((rgb[:, :, 0] - rgb[:, :, 2]) > 22.0) & (rgb[:, :, 0] > rgb[:, :, 1])
    is_shirt = ((rgb[:, :, 1] - rgb[:, :, 0]) > 14.0) & ((rgb[:, :, 2] - rgb[:, :, 0]) > 14.0) & (rgb[:, :, 1] > 95.0)
    is_hair = (rgb[:, :, 0] < 115.0) & (rgb[:, :, 1] < 95.0) & (rgb[:, :, 2] < 85.0) & (~is_bg)
    real_hair = _dilate_mask(_erode_mask(is_hair, radius=3), radius=3)

    # Locate the exact front edge of her neck above the upper finger by finding where the
    # chin-to-neck contour reaches its minimum x right before the fingers protrude rightward.
    x_mid_neck = max(int(lm["neck_midline_top"][0]), 0)
    x_chin = min(int(lm["chin"][0]) + 10, W)
    y_top_lo = max(int(lm["chin"][1]) + 6, 0)
    y_top_hi = min(int(lm["finger_middle_tip"][1]) + 8, H - 2)
    top_candidates = {}
    for y in range(y_top_lo, y_top_hi + 1):
        bgs = np.flatnonzero(is_bg[y, x_mid_neck:x_chin])
        if len(bgs) > 0:
            top_candidates[y] = x_mid_neck + int(bgs[0])
    if top_candidates:
        y_min = min(top_candidates, key=lambda y: (top_candidates[y], -y))
        y_top = y_min - 2 if (y_min - 2 in top_candidates and top_candidates[y_min - 2] <= top_candidates[y_min] + 4) else y_min
        x_neck_top = float(top_candidates[y_top] - 1)
    else:
        y_top = max(int(lm["finger_middle_tip"][1]) - 18, int(lm["chin"][1]) + 10)
        x_neck_top = float(lm["throat"][0] + 15)

    # Locate the exact front edge of her neck just below the index finger by scanning rightward
    # from the lower neck interior until we hit the front braid or background (never jumping onto the hand).
    x_bot_start = max(int(lm["neck_midline_bottom"][0]), 0)
    x_bot_end = min(int(round(x_neck_top)) + 16, W - 6)
    y_bot_lo = min(int(lm["finger_index_tip"][1]) + 22, H - 2)
    y_bot_hi = min(int(lm["finger_index_tip"][1]) + 74, H - 2)
    bot_candidates = {}
    for y in range(y_bot_lo, y_bot_hi + 1):
        for x in range(x_bot_start, x_bot_end):
            if not np.any(is_skin[y, x:x + 6]) and np.any(real_hair[y, x:x + 6] | is_bg[y, x:x + 6]):
                bot_candidates[y] = x
                break
    if bot_candidates:
        y_first = min(bot_candidates.keys())
        y_bot = y_first + 3 if (y_first + 3 in bot_candidates) else y_first
        x_neck_bot = float(bot_candidates[y_bot])
    else:
        y_bot = min(int(lm["finger_index_tip"][1]) + 42, H - 2)
        x_neck_bot = min(x_neck_top - 12.0, float(lm["throat"][0] + 2))

    ys_idx = np.arange(H, dtype=np.float32)
    t_neck = np.clip((ys_idx - y_top) / max(float(y_bot - y_top), 1.0), 0.0, 1.0)
    x_neck_col = (1.0 - t_neck) * x_neck_top + t_neck * x_neck_bot

    Y, X = np.mgrid[0:H, 0:W]
    outside_neck = (Y >= y_top) & (X > (x_neck_col[:, None] + 1.0))
    skin_candidate = is_skin & outside_neck

    # Keep only the connected component(s) belonging to the raised hand, fingers, wrist, forearm, and elbow.
    seeds_xy = [
        (x_neck_top + 14, lm["finger_middle_tip"][1] + 6),
        (x_neck_top + 18, lm["finger_index_tip"][1] + 12),
        (lm["finger_middle_tip"][0] + 28, lm["finger_middle_tip"][1] + 16),
        (lm["finger_index_tip"][0] + 34, lm["finger_index_tip"][1] + 18),
        lm["knuckles_left"], lm["palm_left"], lm["wrist_left"],
        lm["forearm_left"], lm["elbow_left"],
    ]
    hand_skin = np.zeros((H, W), dtype=bool)
    try:
        from scipy.ndimage import label as _cc_label
        labeled, _ = _cc_label(skin_candidate)
        keep_ids = set()
        for sx, sy in seeds_xy:
            ix, iy = int(np.clip(round(sx), 0, W - 1)), int(np.clip(round(sy), 0, H - 1))
            patch = labeled[max(iy - 14, 0):min(iy + 15, H), max(ix - 14, 0):min(ix + 15, W)]
            for cid in np.unique(patch):
                if cid > 0:
                    keep_ids.add(int(cid))
        if keep_ids:
            hand_skin = np.isin(labeled, list(keep_ids))
    except Exception:
        for sx, sy in seeds_xy:
            ix, iy = int(np.clip(round(sx), 0, W - 1)), int(np.clip(round(sy), 0, H - 1))
            hand_skin[max(iy - 14, 0):min(iy + 15, H), max(ix - 14, 0):min(ix + 15, W)] = True
        hand_skin &= skin_candidate
        for _ in range(360):
            nxt = _dilate_mask(hand_skin, radius=2) & skin_candidate
            if np.array_equal(nxt, hand_skin):
                break
            hand_skin = nxt

    # Also capture any protruding finger nails/outlines in the corridor right outside her neck.
    finger_corridor = (
        outside_neck
        & (Y <= y_bot + 16)
        & (X <= float(lm["knuckles_left"][0]) + 25.0)
        & (~is_bg)
        & (~is_shirt)
        & (~real_hair)
    )
    hand_outer = (_dilate_mask(hand_skin, radius=6) | _dilate_mask(finger_corridor, radius=3)) & outside_neck & (~is_shirt) & (~real_hair)

    no_hand = arr.copy()
    no_hand[hand_outer, :3] = bg_u8

    # Restore the neck-skin strip behind the two resting fingertips with a smooth vertical gradient & clean front rim.
    for y in range(y_top + 1, y_bot):
        t = (y - y_top) / max(float(y_bot - y_top), 1.0)
        xc = int(round((1.0 - t) * x_neck_top + t * x_neck_bot))
        for dx in range(-54, 2):
            x = xc + dx
            if not (0 <= x < W) or real_hair[y, x] or is_shirt[y, x]:
                continue
            xt = int(np.clip(round(x_neck_top) + dx, 0, W - 1))
            xb = int(np.clip(round(x_neck_bot) + dx, 0, W - 1))
            c_top = arr[y_top, xt, :3].astype(np.float32)
            c_bot = arr[y_bot, xb, :3].astype(np.float32)
            if dx >= -2 or real_hair[y_bot, xb] or is_bg[y_bot, xb] or is_shirt[y_bot, xb]:
                c_bot = c_top
            if real_hair[y_top, xt] or is_shirt[y_top, xt]:
                c_top = c_bot
            interp_rgb = (1.0 - t) * c_top + t * c_bot
            if dx < -40:
                w = (dx + 54) / 14.0
                blended = (1.0 - w) * no_hand[y, x, :3].astype(np.float32) + w * interp_rgb
                no_hand[y, x, :3] = np.clip(np.round(blended), 0, 255).astype(np.uint8)
            else:
                no_hand[y, x, :3] = np.clip(np.round(interp_rgb), 0, 255).astype(np.uint8)

    def _capsule_mask(p0, p1, rad):
        x0, y0 = float(p0[0]), float(p0[1])
        x1, y1 = float(p1[0]), float(p1[1])
        vx, vy = x1 - x0, y1 - y0
        l2 = max(vx * vx + vy * vy, 1e-6)
        proj = np.clip(((X - x0) * vx + (Y - y0) * vy) / l2, 0.0, 1.0)
        px_c = x0 + proj * vx
        py_c = y0 + proj * vy
        return ((X - px_c) ** 2 + (Y - py_c) ** 2) <= (rad * rad)

    f1 = _capsule_mask(
        (lm["finger_middle_tip"][0] - 12, lm["finger_middle_tip"][1] + 2),
        (lm["knuckles_left"][0] - 18, lm["knuckles_left"][1] - 18),
        12.0,
    )
    f2 = _capsule_mask(
        (lm["finger_index_tip"][0] - 12, lm["finger_index_tip"][1] + 2),
        (lm["knuckles_left"][0] - 24, lm["knuckles_left"][1] + 2),
        12.0,
    )
    tips_on_neck = (f1 | f2) & (Y >= y_top + 1) & (Y <= y_bot - 1) & (X <= x_neck_col[:, None] + 3.0)
    hand_all = hand_outer | tips_on_neck

    hand_alpha = np.zeros((H, W), dtype=np.uint8)
    hand_fg = hand_all & (dist_bg >= 18.0)
    hand_alpha[hand_fg] = 255
    hand_rim = _dilate_mask(hand_fg, radius=1) & (~hand_fg) & hand_all & (dist_bg > 8.0)
    hand_alpha[hand_rim] = np.clip((dist_bg[hand_rim] - 8.0) / 10.0 * 255.0, 0.0, 255.0).astype(np.uint8)

    hand_only = arr.copy()
    hand_only[:, :, 3] = hand_alpha

    _P3_SPLIT_CACHE = (no_hand, hand_only)
    return _P3_SPLIT_CACHE


def picture_p3_no_hand():
    no_hand, _ = _p3_split_hand()
    return _fit_fullscreen(ImageMobject(no_hand.copy()), z=IMG_LAYER)


def picture_p3_hand():
    _, hand_only = _p3_split_hand()
    im = _fit_fullscreen(ImageMobject(hand_only.copy()), z=IMG_LAYER + 0.1)
    im.layout_ok = True
    return im


def _mask_behind_folder(im, center, width, height, radius=0.16, inset=0.04):
    """Return a copy of ImageMobject `im` with pixels strictly behind the folder keyed transparent."""
    arr = im.pixel_array.copy()
    if arr.shape[2] == 3:
        arr = np.concatenate([arr, np.full(arr.shape[:2] + (1,), 255, dtype=np.uint8)], axis=2)
    H, W = arr.shape[:2]
    ul = im.get_corner(UL)
    u = (np.arange(W, dtype=np.float32) + 0.5) / float(W)
    v = (np.arange(H, dtype=np.float32) + 0.5) / float(H)
    xs = ul[0] + u * im.width
    ys = ul[1] - v * im.height
    r = max(radius - inset, 0.0)
    bx = max(width * 0.5 - inset - r, 0.0)
    by = max(height * 0.5 - inset - r, 0.0)
    dx = np.abs(xs[None, :] - center[0]) - bx
    dy = np.abs(ys[:, None] - center[1]) - by
    sdf = np.hypot(np.maximum(dx, 0.0), np.maximum(dy, 0.0)) + np.minimum(np.maximum(dx, dy), 0.0) - r
    arr[sdf <= 0.0, 3] = 0
    out = ImageMobject(arr)
    out.scale_to_fit_width(im.width)
    out.move_to(im.get_center())
    out.set_z_index(im.z_index)
    return out


def px(im, x, y):   # pixel (x, y) on the picture -> point in the scene (scales automatically with im)
    H, W = im.pixel_array.shape[0], im.pixel_array.shape[1]
    return im.get_corner(UL) + RIGHT * (x / W) * im.width + DOWN * (y / H) * im.height


def lp(im, pose, name):
    """Scene point for landmark `name` on `pose`, tracking any zoom or shift applied to `im`."""
    return px(im, *L[pose][name])


def lpx(im, pose, name, dx=0.0, dy=0.0):
    """Scene point for landmark `name` on `pose` offset by `(dx, dy)` pixels in picture space."""
    x, y = L[pose][name]
    return px(im, x + dx, y + dy)


def folder_center(im, pose):
    """Landmark-derived face-cover center for the CREAM stiff folder on p1, p4, or p5."""
    fc = L[pose]["face_center"]
    fh = L[pose]["forehead"]
    ch = L[pose]["chin"]
    return px(im, fc[0], 0.5 * (fh[1] + ch[1]))


def cropped_picture(name, u0=0.10, v0=0.02, u1=0.56, v1=0.98):
    """Crop the child with a true transparent background so comparison cards show zero seam."""
    rgba = _cutout_rgba(f"{name}.png", clear_upper_islands=True)
    H, W = rgba.shape[0], rgba.shape[1]
    arr = rgba[int(v0 * H):int(v1 * H), int(u0 * W):int(u1 * W)].copy()
    im = ImageMobject(arr)
    im.set_z_index(IMG_LAYER + 1)
    return im


def crossfade_pic(scene, old_pic, new_pic, *extra_anims, run_time=0.14, fade_old=False):
    """Switch poses with a crisp fade of at most 0.15 s so two poses never double-expose."""
    dt = min(float(run_time), 0.15)
    new_pic.set_z_index(old_pic.z_index + 0.05)
    anims = [FadeIn(new_pic), *extra_anims]
    if fade_old:
        anims.append(FadeOut(old_pic))
    scene.play(*anims, run_time=dt)
    scene.remove(old_pic)
    new_pic.set_z_index(IMG_LAYER)
    return new_pic


def curve(start, segments, color, width=3.5, fill=None, opacity=1.0):
    shape = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    shape.start_new_path(np.array(start, dtype=float))
    for c1, c2, end in segments:
        shape.add_cubic_bezier_curve_to(
            np.array(c1, dtype=float),
            np.array(c2, dtype=float),
            np.array(end, dtype=float),
        )
    if fill is not None:
        shape.close_path().set_fill(fill, opacity=opacity)
    return shape


def box(w, h, at, fill, edge=None, radius=0.16, fill_opacity=1.0, stroke_width=2.2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius,
        stroke_color=edge or fill, stroke_width=stroke_width if edge else 0,
        fill_color=fill, fill_opacity=fill_opacity,
    ).move_to(pt(*at))


def label(words, x, y, color=TEXT, size=34, width=3.80):
    return fit_text(
        words, max_w=width, size=size, min_size=28, color=color,
        weight=SEMIBOLD, max_lines=3,
    ).move_to(pt(x, y)).set_z_index(TEXT_LAYER)


def tag():
    return scope_tag(size=28, color=TEXT).set_z_index(TEXT_LAYER)


def scene_frame(color=ROOM_EDGE, opacity=0.55, width=2.4):
    """Subtle dark-slate room border hugging the outer safe frame."""
    border = RoundedRectangle(
        width=13.70, height=7.55, corner_radius=0.24,
        stroke_color=color, stroke_width=width, stroke_opacity=opacity,
        fill_opacity=0,
    ).move_to(ORIGIN).set_z_index(FRAME_LAYER)
    border.layout_ok = True
    return border


def context_frame(lit=False):
    """PURPLE context glow around the carried frame when context is active."""
    glow_op = 0.28 if lit else 0.16
    core_op = 0.92 if lit else 0.72
    outer = RoundedRectangle(
        width=13.70, height=7.55, corner_radius=0.24,
        stroke_color=PURPLE, stroke_width=14.0 if lit else 9.0, stroke_opacity=glow_op,
        fill_opacity=0,
    ).move_to(ORIGIN)
    inner = RoundedRectangle(
        width=13.70, height=7.55, corner_radius=0.24,
        stroke_color=PURPLE, stroke_width=3.8 if lit else 2.8, stroke_opacity=core_op,
        fill_opacity=0,
    ).move_to(ORIGIN)
    g = VGroup(outer, inner).set_z_index(FRAME_LAYER)
    g.layout_ok = True
    return g


def ambient_motes(seed="motes", count=14):
    """Quiet drifting motes for calm ambient motion on opening & title beats."""
    rng = random.Random(seed)
    W, H = config.frame_width, config.frame_height
    motes = VGroup()
    for _ in range(count):
        d = Dot(
            radius=rng.uniform(0.024, 0.048),
            color=rng.choice([GOLD, TEXT, GREY]),
        ).set_opacity(rng.uniform(0.10, 0.22))
        d.move_to([rng.uniform(-W / 2 + 0.5, W / 2 - 0.5), rng.uniform(-H / 2 + 0.4, H / 2 - 0.4), 0])
        d.v = (rng.uniform(-0.07, 0.07), rng.uniform(0.05, 0.14))

        def drift(m, dt, W=W, H=H):
            m.shift([m.v[0] * dt, m.v[1] * dt, 0])
            if m.get_y() > H / 2 + 0.15:
                m.shift(DOWN * (H + 0.3))
            if abs(m.get_x()) > W / 2 + 0.15:
                m.shift(LEFT * (W + 0.3) * (1 if m.get_x() > 0 else -1))

        d.add_updater(drift)
        motes.add(d)
    motes.set_z_index(MOTE_LAYER)
    motes.layout_ok = True
    return motes


def face_halo(im, color=GOLD, pose="p1", scale=1.0):
    """Soft concentric GOLD focus halo anchored to landmarks around the child's face."""
    c = px(im, *L[pose]["face_center"])
    fh = abs(px(im, *L[pose]["head_top"])[1] - px(im, *L[pose]["chin"])[1])
    fw = abs(px(im, *L[pose]["glasses_left_outer"])[0] - px(im, *L[pose]["ear_right"])[0])
    inner_w, inner_h = fw * 1.12 * scale, fh * 0.94 * scale
    outer = Ellipse(
        width=inner_w + 0.24 * scale, height=inner_h + 0.24 * scale,
        stroke_color=color, stroke_width=8.0, stroke_opacity=0.18,
        fill_color=color, fill_opacity=0.06,
    ).move_to(c)
    inner = Ellipse(
        width=inner_w, height=inner_h,
        stroke_color=color, stroke_width=2.8, stroke_opacity=0.72,
        fill_opacity=0,
    ).move_to(c)
    g = VGroup(outer, inner).set_z_index(OVERLAY_LAYER)
    g.layout_ok = True
    return g


def wide_eyes_glow(im, opacity=1.0):
    """Unmistakable GOLD face halo, twin eye rings, and lifted-brow arcs from L['p7']."""
    g = VGroup()
    lm = L["p7"]

    # Soft GOLD face focus halo so the GOLD face channel reads clearly alongside GREEN posture & BLUE voice.
    c = px(im, *lm["face_center"])
    fh = abs(px(im, *lm["head_top"])[1] - px(im, *lm["chin"])[1])
    fw = abs(px(im, *lm["glasses_left_outer"])[0] - px(im, *lm["ear_right"])[0])
    inner_w, inner_h = fw * 1.12, fh * 0.94
    halo_outer = Ellipse(
        width=inner_w + 0.24, height=inner_h + 0.24,
        stroke_color=GOLD, stroke_width=8.0, stroke_opacity=0.16 * opacity,
        fill_color=GOLD, fill_opacity=0.05 * opacity,
    ).move_to(c)
    halo_inner = Ellipse(
        width=inner_w, height=inner_h,
        stroke_color=GOLD, stroke_width=2.6, stroke_opacity=0.62 * opacity,
        fill_opacity=0,
    ).move_to(c)
    g.add(halo_outer, halo_inner)

    # Twin crisp GOLD rings framing both wide-open eyes tightly around the round glasses rims.
    r_center = px(im, lm["glasses_right_top"][0], 0.5 * (lm["glasses_right_top"][1] + lm["glasses_right_bottom"][1]))
    r_h = abs(lp(im, "p7", "glasses_right_top")[1] - lp(im, "p7", "glasses_right_bottom")[1]) * 1.12
    r_w = abs(lp(im, "p7", "glasses_right_outer")[0] - lp(im, "p7", "glasses_bridge")[0]) * 0.96
    l_center = px(im, lm["glasses_left_top"][0], 0.5 * (lm["glasses_left_top"][1] + lm["glasses_left_bottom"][1]))
    l_h = abs(lp(im, "p7", "glasses_left_top")[1] - lp(im, "p7", "glasses_left_bottom")[1]) * 1.12
    l_w = abs(lp(im, "p7", "glasses_left_outer")[0] - lp(im, "p7", "glasses_bridge")[0]) * 0.96
    for ec, ew, eh in ((r_center, r_w, r_h), (l_center, l_w, l_h)):
        ring_core = Ellipse(
            width=ew, height=eh,
            stroke_color="#FFE89E", stroke_width=3.6, stroke_opacity=0.92 * opacity,
            fill_opacity=0,
        ).move_to(ec)
        ring_glow = Ellipse(
            width=ew, height=eh,
            stroke_color=GOLD, stroke_width=10.0, stroke_opacity=0.28 * opacity,
            fill_opacity=0,
        ).move_to(ec)
        g.add(ring_glow, ring_core)

    # Bold lifted-brow arcs strictly above her arched eyebrows.
    arc_specs = (
        [
            lpx(im, "p7", "brow_right_outer", -4, -8),
            lpx(im, "p7", "brow_right_mid", 0, -10),
            lpx(im, "p7", "brow_right_inner", 2, -8),
        ],
        [
            lpx(im, "p7", "brow_left_inner", -2, -8),
            lpx(im, "p7", "brow_left_mid", 0, -10),
            lpx(im, "p7", "brow_left_outer", 4, -8),
        ],
    )
    for pts in arc_specs:
        core = VMobject(
            stroke_color="#FFE89E", stroke_width=4.2,
            stroke_opacity=0.95 * opacity, fill_opacity=0,
        ).set_points_smoothly(pts).set_cap_style(CapStyleType.ROUND)
        glow = core.copy().set_stroke(GOLD, width=9.5, opacity=0.32 * opacity).set_fill(opacity=0)
        g.add(glow, core)

    g.set_z_index(OVERLAY_LAYER)
    g.layout_ok = True
    return g


def _standing_arm_contours(pose):
    """Return (right_side_px_pts, left_side_px_pts) tightly tracing the real outer shoulder, sleeve, and arm silhouette."""
    if pose in _POSTURE_PTS_CACHE:
        return _POSTURE_PTS_CACHE[pose]

    rgba = _cutout_rgba(f"{pose}.png", clear_upper_islands=True)
    H, W = rgba.shape[:2]
    opaque = rgba[:, :, 3] > 128
    lm = L[pose]

    x_min = max(int(0.10 * W), 0)
    x_max = min(int(0.55 * W), W)
    nbr = lm["neck_base_right"]
    nbl = lm["neck_base_left"]
    wr_y = int(lm["wrist_right_outer"][1])
    wl_y = int(lm["wrist_left_outer"][1])

    def _trace_side(side):
        y_start = int(nbr[1] if side == "right" else nbl[1]) + 18
        y_end = wr_y if side == "right" else wl_y
        raw = []
        for y in range(y_start, y_end + 1, 4):
            xs = np.flatnonzero(opaque[y, x_min:x_max])
            if len(xs) == 0:
                continue
            xe = float(x_min + (xs[0] if side == "right" else xs[-1]))
            # Wait until the silhouette clears her braids onto the teal shoulder slope.
            if side == "right" and xe > nbr[0] - 42:
                continue
            if side == "left" and xe < nbl[0] + 42:
                continue
            raw.append((xe, float(y)))
        if len(raw) < 6:
            if side == "right":
                return [
                    tuple(lm["wrist_right_outer"]), tuple(lm["elbow_right_outer"]),
                    tuple(lm["upper_arm_right"]), tuple(lm["shoulder_right_outer"]),
                    tuple(nbr),
                ]
            return [
                tuple(nbl), tuple(lm["shoulder_left_outer"]),
                tuple(lm["upper_arm_left"]), tuple(lm["elbow_left_outer"]),
                tuple(lm["wrist_left_outer"]),
            ]
        xs_arr = np.array([p[0] for p in raw], dtype=np.float32)
        ys_arr = np.array([p[1] for p in raw], dtype=np.float32)
        med = xs_arr.copy()
        for i in range(1, len(xs_arr) - 1):
            med[i] = float(np.median(xs_arr[i - 1:i + 2]))
        pts = [(float(nbr[0]), float(nbr[1] + 8))] if side == "right" else [(float(nbl[0]), float(nbl[1] + 8))]
        for i in range(len(med)):
            is_step = (i > 0 and abs(med[i] - med[i - 1]) > 6.0) or (i + 1 < len(med) and abs(med[i + 1] - med[i]) > 6.0)
            if i == 0 or i == len(med) - 1 or (i % 3 == 0) or is_step:
                pts.append((float(med[i]), float(ys_arr[i])))
        if side == "right":
            pts.reverse()
        return pts

    res = (_trace_side("right"), _trace_side("left"))
    _POSTURE_PTS_CACHE[pose] = res
    return res


def _slumped_arm_contours():
    """Return (right_side_px_pts, left_side_px_pts) tracing the real outer slumped shoulder, sleeve, and hanging arm on p4."""
    if "p4" in _POSTURE_PTS_CACHE:
        return _POSTURE_PTS_CACHE["p4"]

    rgba = _cutout_rgba("p4.png", clear_upper_islands=True)
    H, W = rgba.shape[:2]
    rgb = rgba[:, :, :3].astype(np.float32)
    opaque = rgba[:, :, 3] > 128
    is_shirt = opaque & ((rgb[:, :, 1] - rgb[:, :, 0]) > 14.0) & ((rgb[:, :, 2] - rgb[:, :, 0]) > 14.0) & (rgb[:, :, 1] > 95.0)
    is_skin = opaque & (rgb[:, :, 0] > 148.0) & ((rgb[:, :, 0] - rgb[:, :, 2]) > 22.0) & (rgb[:, :, 0] > rgb[:, :, 1])
    lm = L["p4"]

    x_min = max(int(0.10 * W), 0)
    x_max = min(int(0.55 * W), W)
    nbr = lm["neck_base_right"]
    nbl = lm["neck_base_left"]
    mid_x = int(0.5 * (nbr[0] + nbl[0]))
    wr_y = int(lm["wrist_right_outer"][1])
    wl_y = int(lm["wrist_left_outer"][1])
    arm_y_min = int(lm["shoulder_right_outer"][1]) + 80

    def _trace_side(side):
        y_start = int(nbr[1] if side == "right" else nbl[1]) + 14
        y_end = wr_y if side == "right" else wl_y
        x0 = x_min if side == "right" else mid_x
        x1 = mid_x if side == "right" else x_max
        skin_x0 = x_min if side == "right" else max(int(nbl[0]) + 15, mid_x)
        skin_x1 = min(int(nbr[0]) - 15, mid_x) if side == "right" else x_max
        raw = []
        for y in range(y_start, y_end + 1, 4):
            skin_xs = np.flatnonzero(is_skin[y, skin_x0:skin_x1]) if y >= arm_y_min else np.array([], dtype=int)
            if len(skin_xs) >= 12:
                xe = float(skin_x0 + (skin_xs[0] if side == "right" else skin_xs[-1])) + (-2.0 if side == "right" else 2.0)
            else:
                shirt_xs = np.flatnonzero(is_shirt[y, x0:x1])
                if len(shirt_xs) == 0:
                    continue
                xe = float(x0 + (shirt_xs[0] if side == "right" else shirt_xs[-1])) + (-2.0 if side == "right" else 2.0)
            if side == "right" and xe > nbr[0] - 25:
                continue
            if side == "left" and xe < nbl[0] + 22:
                continue
            raw.append((xe, float(y)))
        if len(raw) < 6:
            if side == "right":
                return [
                    tuple(lm["wrist_right_outer"]), tuple(lm["elbow_right_outer"]),
                    tuple(lm["upper_arm_right"]), tuple(lm["shoulder_right_outer"]),
                    tuple(nbr),
                ]
            return [
                tuple(nbl), tuple(lm["shoulder_left_outer"]),
                tuple(lm["upper_arm_left"]), tuple(lm["elbow_left_outer"]),
                tuple(lm["wrist_left_outer"]),
            ]
        xs_arr = np.array([p[0] for p in raw], dtype=np.float32)
        ys_arr = np.array([p[1] for p in raw], dtype=np.float32)
        med = xs_arr.copy()
        for i in range(1, len(xs_arr) - 1):
            med[i] = float(np.median(xs_arr[i - 1:i + 2]))
        pts = [(float(nbr[0]), float(nbr[1] + 8))] if side == "right" else [(float(nbl[0]), float(nbl[1] + 8))]
        for i in range(len(med)):
            is_step = (i > 0 and abs(med[i] - med[i - 1]) > 6.0) or (i + 1 < len(med) and abs(med[i + 1] - med[i]) > 6.0)
            if i == 0 or i == len(med) - 1 or (i % 3 == 0) or is_step:
                pts.append((float(med[i]), float(ys_arr[i])))
        if side == "right":
            pts.reverse()
        return pts

    res = (_trace_side("right"), _trace_side("left"))
    _POSTURE_PTS_CACHE["p4"] = res
    return res


def posture_contour(im, pose="p1", opacity=1.0):
    """Crisp glowing GREEN rim trace hugging the child's real shoulders, sleeves, and outer arm contours."""
    if pose in ("p1", "p7", "p4"):
        r_px, l_px = _slumped_arm_contours() if pose == "p4" else _standing_arm_contours(pose)
        paths = [
            [px(im, x, y) for x, y in r_px],
            [px(im, x, y) for x, y in l_px],
        ]
    else:  # "p5"
        paths = [
            [
                lpx(im, "p5", "wrist_right", 4, 22),
                lpx(im, "p5", "forearm_right", 0, 26),
                lp(im, "p5", "elbow_right_outer"),
                lpx(im, "p5", "upper_arm_right", -28, -8),
                lp(im, "p5", "shoulder_right_outer"),
                lp(im, "p5", "neck_base_right"),
            ],
            [
                lp(im, "p5", "neck_base_left"),
                lp(im, "p5", "shoulder_left_outer"),
                lpx(im, "p5", "upper_arm_left", 22, 0),
                lp(im, "p5", "elbow_left_outer"),
                lpx(im, "p5", "forearm_left", 12, 22),
                lpx(im, "p5", "wrist_left", 12, 18),
            ],
        ]
    g = VGroup()
    for pts in paths:
        core = VMobject(stroke_color=GREEN, stroke_width=4.4, stroke_opacity=0.90 * opacity, fill_opacity=0)
        if pose in ("p1", "p7", "p4"):
            core.set_points_as_corners(pts).set_cap_style(CapStyleType.ROUND)
        else:
            core.set_points_smoothly(pts).set_cap_style(CapStyleType.ROUND)
        glow = core.copy().set_stroke(
            GREEN, width=11.0 if pose in ("p1", "p7", "p4") else 13.0, opacity=0.24 * opacity
        ).set_fill(opacity=0)
        g.add(glow, core)
    g.set_z_index(OVERLAY_LAYER)
    g.layout_ok = True
    return g


def bouncy_energy_arcs(im):
    """Upbeat GREEN motion/bounce arcs anchored to L['p5'] beside the lifted shoulders and leaning arms."""
    arcs = VGroup()
    specs = (
        (lpx(im, "p5", "shoulder_right_outer", -55, -20), 0.34, 2.10, 0.95),
        (lpx(im, "p5", "shoulder_right_outer", -78, -32), 0.50, 2.15, 0.85),
        (lpx(im, "p5", "fingertips_left", -28, -42), 0.36, 0.15, 0.95),
        (lpx(im, "p5", "fingertips_left", -6, -54), 0.52, 0.18, 0.85),
    )
    for center, r, start_ang, ang in specs:
        a = Arc(
            radius=r, start_angle=start_ang, angle=ang, arc_center=center,
            color=GREEN, stroke_width=4.0, stroke_opacity=0.88,
        ).set_cap_style(CapStyleType.ROUND)
        arcs.add(a)
    arcs.set_z_index(OVERLAY_LAYER + 1)
    arcs.layout_ok = True
    return arcs


def sound(force=0.58, x=RIGHT_X, y=0.75, opacity=1.0):
    """Schematic BLUE sound wave in the right third with variable amplitude."""
    half_width = 1.32
    points = [
        pt(x + half_width * u, y + force * np.cos(PI * u / 2) ** 2 * np.sin(3 * PI * u))
        for u in np.linspace(-1, 1, 65)
    ]
    core = VMobject(stroke_color=BLUE, stroke_width=7.5, stroke_opacity=opacity, fill_opacity=0).set_points_smoothly(points)
    core.set_cap_style(CapStyleType.ROUND)
    glow = core.copy().set_stroke(BLUE, width=15.0, opacity=0.22 * opacity).set_fill(opacity=0)
    return VGroup(glow, core).set_z_index(PROP)


def calm_voice(x=RIGHT_X, y=0.78, opacity=1.0):
    """Gentle, wide-wavelength continuous smooth BLUE wave for a slow, calm voice."""
    half_width = 1.42
    points = [
        pt(x + half_width * u, y + 0.32 * np.cos(PI * u / 2) ** 2 * np.sin(1.5 * PI * u))
        for u in np.linspace(-1, 1, 65)
    ]
    core = VMobject(stroke_color=BLUE, stroke_width=7.0, stroke_opacity=opacity, fill_opacity=0).set_points_smoothly(points)
    core.set_cap_style(CapStyleType.ROUND)
    glow = core.copy().set_stroke(BLUE, width=14.0, opacity=0.22 * opacity).set_fill(opacity=0)
    return VGroup(glow, core).set_z_index(PROP)


def stiff_folder(center, width=3.15, height=1.96):
    """Crisp flat CREAM stiff folder covering the child's face across p1/p4/p5."""
    cx, cy = center[0], center[1]
    cover = box(width, height, (cx, cy), CREAM, "#A98666", radius=0.16, stroke_width=2.6)
    tab = box(width * 0.30, height * 0.12, (cx - width * 0.28, cy + height * 0.50 + height * 0.03),
              CREAM, "#A98666", radius=0.08, stroke_width=2.0)
    fold = Line(
        pt(cx - width * 0.42, cy - height * 0.36),
        pt(cx + width * 0.42, cy - height * 0.36),
        stroke_width=2.4, color="#A98666",
    )
    return VGroup(tab, cover, fold).set_z_index(PROP)


def posture_question():
    """Predict-beat question cleanly in the upper right with clearly labeled Yes / No choice markers."""
    question = fit_text(
        "Posture alone: still a clue?", max_w=7.4, size=34, min_size=28,
        color=TEXT, weight=SEMIBOLD, max_lines=1,
    ).move_to(pt(2.75, 3.22)).set_z_index(TEXT_LAYER)
    markers = VGroup()
    for mx, choice in ((3.70, "Yes"), (5.20, "No")):
        circ = Circle(
            radius=0.54, stroke_color=TEXT, stroke_width=3.0,
            fill_color="#343E50", fill_opacity=0.96,
        ).move_to(pt(mx, 1.85)).set_z_index(PROP)
        txt = T(choice, size=28, color=TEXT, weight=SEMIBOLD).move_to(circ).set_z_index(TEXT_LAYER)
        markers.add(VGroup(circ, txt))
    return question, markers


def sunlight_glow(strength=1.0):
    """Soft feathered diagonal GOLD sunlight glow behind the figure, fading naturally with zero seams."""
    H, W = 270, 480
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    u = x / float(W - 1)
    v = y / float(H - 1)

    cos_a, sin_a = 0.848, 0.530
    along = u * cos_a + v * sin_a
    across = -u * sin_a + v * cos_a

    broad = np.exp(-((u / 0.52) ** 2 + (v / 0.74) ** 2))
    shafts = (
        0.55 * np.exp(-((across - 0.02) / 0.14) ** 2)
        + 0.34 * np.exp(-((across + 0.18) / 0.11) ** 2)
        + 0.30 * np.exp(-((across - 0.22) / 0.11) ** 2)
    ) * np.exp(-((along / 0.90) ** 2))

    right_taper = np.clip((0.72 - u) / 0.30, 0.0, 1.0)
    right_taper = right_taper * right_taper * (3.0 - 2.0 * right_taper)

    alpha = np.clip((0.46 * broad + 0.42 * shafts) * right_taper * strength, 0.0, 0.52)
    rgba = np.zeros((H, W, 4), dtype=np.uint8)
    rgba[:, :, 0] = 252
    rgba[:, :, 1] = 222
    rgba[:, :, 2] = 132
    rgba[:, :, 3] = (alpha * 255.0).astype(np.uint8)

    im = _fit_fullscreen(ImageMobject(rgba), z=IMG_LAYER - 2)
    im.layout_ok = True
    return im


def _purple_wash(rgb=(156, 122, 224), center=(0.31, 0.42), rx=0.40, ry=0.58, peak=0.34):
    """Soft feathered PURPLE ambient backdrop wash behind the left two-thirds, fading cleanly to zero."""
    H, W = 270, 480
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    u = x / float(W - 1)
    v = y / float(H - 1)

    rad = np.exp(-(((u - center[0]) / rx) ** 2 + ((v - center[1]) / ry) ** 2))
    right_taper = np.clip((0.72 - u) / 0.24, 0.0, 1.0)
    right_taper = right_taper * right_taper * (3.0 - 2.0 * right_taper)

    alpha = np.clip(peak * rad * right_taper, 0.0, 0.48)
    rgba = np.zeros((H, W, 4), dtype=np.uint8)
    rgba[:, :, 0] = rgb[0]
    rgba[:, :, 1] = rgb[1]
    rgba[:, :, 2] = rgb[2]
    rgba[:, :, 3] = (alpha * 255.0).astype(np.uint8)
    im = _fit_fullscreen(ImageMobject(rgba), z=IMG_LAYER - 2)
    im.layout_ok = True
    return im


def purple_room_scene(variant="indoor"):
    """Distinct PURPLE context backdrop layered strictly BEHIND the figure's alpha silhouette."""
    if variant == "ambient":
        wash = _purple_wash(rgb=(162, 124, 226), center=(0.30, 0.36), rx=0.42, ry=0.56, peak=0.36)
        arch = Arc(
            radius=3.55, start_angle=0.12, angle=PI - 0.24, arc_center=pt(-2.55, -0.55),
            color=PURPLE, stroke_width=2.6, stroke_opacity=0.38,
        )
        horizon = Line(pt(-6.45, -1.65), pt(0.75, -1.65), color=PURPLE, stroke_width=2.0, stroke_opacity=0.28)
        orbs = VGroup(
            Circle(radius=0.55, stroke_width=0, fill_color=PURPLE, fill_opacity=0.11).move_to(pt(-5.20, 1.95)),
            Circle(radius=0.38, stroke_width=0, fill_color=PURPLE, fill_opacity=0.10).move_to(pt(-0.30, 2.20)),
            Circle(radius=0.42, stroke_width=0, fill_color=PURPLE, fill_opacity=0.09).move_to(pt(-5.55, -0.20)),
        )
        cues = VGroup(orbs, arch, horizon).set_z_index(IMG_LAYER - 1)
        cues.layout_ok = True
        g = Group(wash, cues).set_z_index(IMG_LAYER - 1)
        wash.set_z_index(IMG_LAYER - 2)
        g.layout_ok = True
        return g

    if variant == "p8_cool":
        return _purple_wash(rgb=(132, 108, 212), center=(0.34, 0.44), rx=0.46, ry=0.58, peak=0.30)

    if variant == "p8_warm":
        return _purple_wash(rgb=(176, 128, 214), center=(0.34, 0.42), rx=0.46, ry=0.58, peak=0.34)

    if variant == "puzzle_desk":
        wash = _purple_wash(rgb=(138, 110, 216), center=(0.30, 0.42), rx=0.42, ry=0.58, peak=0.36)
        wx0, wx1, wy0, wy1 = -6.05, 0.65, -0.35, 3.62
        wcx, wcy = (wx0 + wx1) / 2.0, (wy0 + wy1) / 2.0
        pane = RoundedRectangle(
            width=wx1 - wx0, height=wy1 - wy0, corner_radius=0.14,
            stroke_color=PURPLE, stroke_width=2.6, stroke_opacity=0.55,
            fill_color="#493870", fill_opacity=0.28,
        ).move_to(pt(wcx, wcy))
        sill = RoundedRectangle(
            width=(wx1 - wx0) + 0.46, height=0.14, corner_radius=0.05,
            stroke_width=0, fill_color=PURPLE, fill_opacity=0.34,
        ).move_to(pt(wcx, wy0 - 0.10))
        # Recognizable indoor desk lamp (left, clear of body) and puzzle board grid (right, clear of body).
        lamp_head = Polygon(
            pt(-5.68, 2.55), pt(-5.16, 2.55), pt(-4.96, 2.08), pt(-5.88, 2.08),
            stroke_color="#D0BAFF", stroke_width=2.4, fill_color="#67509B", fill_opacity=0.65,
        )
        lamp_stem = VMobject(stroke_color="#C4ABF7", stroke_width=3.2).set_points_as_corners([
            pt(-5.42, 2.55), pt(-5.62, 2.86), pt(-5.90, 2.25), pt(-5.90, -0.30),
        ])
        lamp_cone = Polygon(
            pt(-5.84, 2.06), pt(-5.00, 2.06), pt(-4.58, 0.10), pt(-6.02, 0.10),
            stroke_width=0, fill_color="#D8C8FF", fill_opacity=0.11,
        )
        board = RoundedRectangle(
            width=1.42, height=1.42, corner_radius=0.12,
            stroke_color="#D0BAFF", stroke_width=2.6, fill_color="#3B2D5C", fill_opacity=0.72,
        ).move_to(pt(-0.22, 1.55))
        grid = VGroup(
            Line(pt(-0.22, 2.18), pt(-0.22, 0.92), color="#C4ABF7", stroke_width=2.2, stroke_opacity=0.78),
            Line(pt(-0.85, 1.55), pt(0.41, 1.55), color="#C4ABF7", stroke_width=2.2, stroke_opacity=0.78),
            Circle(radius=0.11, stroke_color="#D0BAFF", stroke_width=2.0, fill_color="#533F82", fill_opacity=0.95).move_to(pt(-0.22, 1.86)),
            Circle(radius=0.11, stroke_color="#D0BAFF", stroke_width=2.0, fill_color="#533F82", fill_opacity=0.95).move_to(pt(0.09, 1.55)),
            Circle(radius=0.11, stroke_color="#D0BAFF", stroke_width=2.0, fill_color="#3B2D5C", fill_opacity=0.95).move_to(pt(-0.54, 1.55)),
        )
        desk_line = Line(pt(-6.45, -1.85), pt(0.85, -1.85), color=PURPLE, stroke_width=2.2, stroke_opacity=0.35)
        room_cues = VGroup(pane, sill, lamp_cone, lamp_stem, lamp_head, board, grid, desk_line).set_z_index(IMG_LAYER - 1)
        room_cues.layout_ok = True
        g = Group(wash, room_cues).set_z_index(IMG_LAYER - 1)
        wash.set_z_index(IMG_LAYER - 2)
        g.layout_ok = True
        return g

    # Default: "indoor" subtle purple room & frosted window behind the figure (strictly behind IMG_LAYER).
    wash = _purple_wash(rgb=(136, 108, 210), center=(0.30, 0.40), rx=0.40, ry=0.55, peak=0.32)
    wx0, wx1, wy0, wy1 = -6.05, 0.65, -0.35, 3.62
    wcx, wcy = (wx0 + wx1) / 2.0, (wy0 + wy1) / 2.0
    pane = RoundedRectangle(
        width=wx1 - wx0, height=wy1 - wy0, corner_radius=0.14,
        stroke_color=PURPLE, stroke_width=2.6, stroke_opacity=0.52,
        fill_color="#53407C", fill_opacity=0.22,
    ).move_to(pt(wcx, wcy))
    mullion_v = Line(pt(wcx, wy1), pt(wcx, wy0), color=PURPLE, stroke_width=2.0, stroke_opacity=0.34)
    mullion_h = Line(pt(wx0, wcy), pt(wx1, wcy), color=PURPLE, stroke_width=2.0, stroke_opacity=0.34)
    sill = RoundedRectangle(
        width=(wx1 - wx0) + 0.46, height=0.14, corner_radius=0.05,
        stroke_width=0, fill_color=PURPLE, fill_opacity=0.30,
    ).move_to(pt(wcx, wy0 - 0.10))
    wall_rail = Line(pt(-6.45, -1.85), pt(0.85, -1.85), color=PURPLE, stroke_width=1.8, stroke_opacity=0.25)
    room_cues = VGroup(pane, mullion_v, mullion_h, sill, wall_rail).set_z_index(IMG_LAYER - 1)
    room_cues.layout_ok = True
    g = Group(wash, room_cues).set_z_index(IMG_LAYER - 1)
    wash.set_z_index(IMG_LAYER - 2)
    g.layout_ok = True
    return g


def context_sun_backdrop():
    """Bright outdoor sun + warm rays layered strictly BEHIND the cutout figure for s09 context contrast."""
    rays = sunlight_glow(0.88)
    sun_c = pt(-5.55, 2.70)
    glow = Circle(radius=0.82, stroke_width=0, fill_color=GOLD, fill_opacity=0.22).move_to(sun_c)
    disc = Circle(
        radius=0.46, stroke_color="#FFE8A3", stroke_width=2.6,
        fill_color=GOLD, fill_opacity=0.82,
    ).move_to(sun_c)
    spokes = VGroup(*[
        Line(
            sun_c + np.array([np.cos(a), np.sin(a), 0.0]) * 0.58,
            sun_c + np.array([np.cos(a), np.sin(a), 0.0]) * 0.90,
            color="#FFE8A3", stroke_width=3.2, stroke_opacity=0.85,
        ).set_cap_style(CapStyleType.ROUND)
        for a in np.linspace(0, 2 * PI, 8, endpoint=False)
    ])
    sun_art = VGroup(glow, disc, spokes).set_z_index(IMG_LAYER - 1)
    sun_art.layout_ok = True
    g = Group(rays, sun_art).set_z_index(IMG_LAYER - 1)
    rays.set_z_index(IMG_LAYER - 2)
    g.layout_ok = True
    return g


def context_cue_badge(words, accent, icon="sun"):
    """Crisp high-contrast context cue card in the right third pairing an icon with a brief scene label."""
    if icon == "sun":
        fill_col, border_col, txt_col = "#4E4025", "#FFE08A", "#FFF7DC"
        glyph = VGroup(
            Circle(radius=0.14, stroke_color="#FFE08A", stroke_width=2.2, fill_color=GOLD, fill_opacity=0.88),
            *[
                Line(
                    np.array([np.cos(a), np.sin(a), 0.0]) * 0.19,
                    np.array([np.cos(a), np.sin(a), 0.0]) * 0.27,
                    color="#FFE08A", stroke_width=2.2,
                ).set_cap_style(CapStyleType.ROUND)
                for a in np.linspace(0, 2 * PI, 8, endpoint=False)
            ],
        )
    else:
        fill_col, border_col, txt_col = "#4B3873", "#D0BAFF", "#F6F2FF"
        sq = RoundedRectangle(
            width=0.46, height=0.46, corner_radius=0.06,
            stroke_color="#D0BAFF", stroke_width=2.2, fill_color="#382A59", fill_opacity=0.95,
        )
        glyph = VGroup(
            sq,
            Line(UP * 0.21, DOWN * 0.21, color="#D0BAFF", stroke_width=1.8),
            Line(LEFT * 0.21, RIGHT * 0.21, color="#D0BAFF", stroke_width=1.8),
            Dot(UP * 0.10, radius=0.045, color="#D0BAFF"),
            Dot(RIGHT * 0.10, radius=0.045, color="#D0BAFF"),
        )
    txt = T(words, size=31, color=txt_col, weight=SEMIBOLD)
    content = VGroup(glyph, txt).arrange(RIGHT, buff=0.22)
    card = RoundedRectangle(
        width=max(content.width + 0.56, 3.25), height=content.height + 0.44, corner_radius=0.18,
        stroke_color=border_col, stroke_width=3.2, fill_color=fill_col, fill_opacity=0.82,
    )
    content.move_to(card)
    return VGroup(card, content).move_to(pt(RIGHT_X, 0.75)).set_z_index(TEXT_LAYER)


def check_bubble():
    bubble = boxed_label(
        "ask in\nclear words", TEAL, size=31, pad=0.22,
        fill_opacity=0.30, stroke=3.2,
    )
    bubble.move_to(pt(RIGHT_X, -0.35)).set_z_index(TEXT_LAYER)
    return bubble


def paper_stack(count, x, y):
    cards = VGroup()
    for index in range(count):
        card = box(1.38, 1.00, (0, 0), CREAM, "#AE8A65", radius=0.10)
        card.rotate((index - (count - 1) / 2) * 0.22)
        card.shift(pt(x + (index - (count - 1) / 2) * 0.27, y + index * 0.07))
        cards.add(card)
    return cards.set_z_index(PROP)


def observation_sheet(x=3.85, y=0.65):
    page = box(1.65, 1.87, (x, y), CREAM, "#AE8A65", radius=0.10)
    rules = VGroup(*[
        Line(pt(x - 0.48, y + dy), pt(x + 0.53, y + dy), color="#896A55", stroke_width=2.3)
        for dy in (0.47, 0.13, -0.21, -0.55)
    ])
    return VGroup(page, rules).set_z_index(PROP)


# ------------------------------------------------------------------ S00 & S01
class S00Hook(SpokenScene, TitleCard):
    """Spoken opening of the two-part title beat."""

    LESSON = LESSON
    TITLE = TITLE

    def construct(self):
        self.camera.background_color = SLATE
        p1 = picture("p1.png")
        p2 = picture("p2.png")
        frame = scene_frame()
        motes = ambient_motes("s00")
        self.add(p1, frame, motes, tag())

        halo = face_halo(p1, GOLD, pose="p1")
        self.at("watch that silent face")
        self.play(FadeIn(halo), run_time=1.35)

        question = label("face alone?", RIGHT_X, -0.15, GOLD, size=38)
        mark = label("?", RIGHT_X, 1.05, GOLD, size=74)
        self.at("can one face tell")
        self.play(FadeIn(question, shift=UP * 0.10), GrowFromCenter(mark), run_time=1.25)

        self.at("narrow their eyes")
        p_cur = crossfade_pic(self, p1, p2, run_time=0.14)

        self.at("while everything else")
        self.play(Indicate(halo[1], color="#F4D081", scale_factor=1.05), run_time=1.10)

        self.at("even that clear look")
        self.play(
            Indicate(mark, color="#F4D081", scale_factor=1.16),
            Indicate(halo[1], color="#F4D081", scale_factor=1.04),
            run_time=1.65,
        )
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON
    TITLE = TITLE

    def construct(self):
        self.camera.background_color = SLATE
        p2 = picture("p2.png")
        frame = scene_frame()
        motes = ambient_motes("s01")
        self.add(p2, frame, motes, tag())

        title_words = self.TITLE.replace(" a Face:", "\na Face:").replace(" Clues", "\nClues")
        title = label(title_words, RIGHT_X, 0.45, TEXT, size=40, width=3.65)
        rule = Line(
            pt(RIGHT_X - 1.40, -0.68), pt(RIGHT_X + 1.40, -0.68),
            color=GOLD, stroke_width=3.6,
        ).set_z_index(TEXT_LAYER)

        self.play(FadeIn(title, shift=UP * 0.10), Create(rule), run_time=0.30)
        self.wait(1.75)
        self.play(FadeOut(title), FadeOut(rule), run_time=0.35)
        self.finish()


# ------------------------------------------------------------------ S02
def _schematic_bone(p0, p1, scale=1.0):
    """High-contrast schematic CREAM bone shaft with flared epiphysis knobs and dark outline."""
    vec = p1 - p0
    length = max(float(np.linalg.norm(vec)), 1e-6)
    u = vec / length
    n = np.array([-u[1], u[0], 0.0])
    inset = min(0.065 * scale, length * 0.25)
    s0, s1 = p0 + u * inset, p1 - u * inset

    outline_shaft = Line(s0, s1, color=INK, stroke_width=11.0 * scale).set_cap_style(CapStyleType.ROUND)
    core_shaft = Line(s0, s1, color=CREAM, stroke_width=6.6 * scale).set_cap_style(CapStyleType.ROUND)

    knobs_out = VGroup()
    knobs_in = VGroup()
    for end in (p0, p1):
        for side in (-1, 1):
            c = end + n * (side * 0.038 * scale)
            knobs_out.add(Circle(radius=0.062 * scale, stroke_width=0, fill_color=INK, fill_opacity=1.0).move_to(c))
            knobs_in.add(Circle(radius=0.043 * scale, stroke_width=0, fill_color=CREAM, fill_opacity=1.0).move_to(c))
    return VGroup(outline_shaft, knobs_out, core_shaft, knobs_in)


def _rot_about(point, pivot, angle):
    v = point - pivot
    c, s = np.cos(angle), np.sin(angle)
    return pivot + np.array([c * v[0] - s * v[1], s * v[0] + c * v[1], 0.0])


def arm_muscle_overlay(im):
    """Schematic CREAM upper/lower arm bones + GREEN biceps strictly between L['p1'] shoulder, elbow, and wrist."""
    sh = lp(im, "p1", "shoulder_right")
    ua = lp(im, "p1", "upper_arm_right")
    el = lp(im, "p1", "elbow_right")
    el_out = lp(im, "p1", "elbow_right_outer")
    wr = lp(im, "p1", "wrist_right")

    # Size upper and lower bones strictly between shoulder, elbow, and wrist (never extending past wrist onto hand).
    hum_top = interpolate(sh, el, 0.14)
    hum_bot = interpolate(sh, el, 0.92)
    rad_top = interpolate(el, wr, 0.08)
    rad_bot = interpolate(el, wr, 0.90)

    humerus = _schematic_bone(hum_top, hum_bot, scale=0.80)
    forearm = _schematic_bone(rad_top, rad_bot, scale=0.80)

    arm_half_w = abs(el[0] - el_out[0])
    t_top = interpolate(hum_top, hum_bot, 0.14)
    t_bot = interpolate(rad_top, rad_bot, 0.22)
    belly_top = interpolate(hum_top, ua, 0.52)
    belly_bot = interpolate(ua, hum_bot, 0.62)
    bulge_in = ua + RIGHT * (0.42 * arm_half_w)
    bulge_out = ua + LEFT * (0.34 * arm_half_w)

    tendons = VGroup(
        Line(t_top, belly_top, color=INK, stroke_width=5.4).set_cap_style(CapStyleType.ROUND),
        Line(t_top, belly_top, color=CREAM, stroke_width=2.8).set_cap_style(CapStyleType.ROUND),
        Line(belly_bot, t_bot, color=INK, stroke_width=5.4).set_cap_style(CapStyleType.ROUND),
        Line(belly_bot, t_bot, color=CREAM, stroke_width=2.8).set_cap_style(CapStyleType.ROUND),
    )

    belly = VMobject(stroke_color="#234729", stroke_width=2.0, fill_color=GREEN, fill_opacity=0.88)
    belly.set_points_smoothly([belly_top, bulge_in, belly_bot, bulge_out, belly_top])
    belly.close_path()
    belly_glow = belly.copy().set_stroke(GREEN, width=6.0, opacity=0.26).set_fill(opacity=0)

    attach_dots = VGroup(
        Dot(t_top, radius=0.042, color=GREEN, stroke_color=INK, stroke_width=1.6),
        Dot(t_bot, radius=0.046, color=GREEN, stroke_color=INK, stroke_width=1.6),
    )

    anatomy = VGroup(humerus, forearm, tendons, belly_glow, belly, attach_dots).set_z_index(OVERLAY_LAYER + 1)
    anatomy.layout_ok = True
    return anatomy


def arm_flex_callout(pulled=False):
    """Clean right-third callout diagram showing a schematic muscle shortening and bending the forearm bone."""
    c = pt(RIGHT_X, 1.12)
    panel = RoundedRectangle(
        width=3.20, height=2.36, corner_radius=0.20,
        stroke_color=GREEN, stroke_width=2.8,
        fill_color=INK, fill_opacity=0.94,
    ).move_to(c).set_z_index(PROP)

    shoulder = c + np.array([-0.68, 0.82, 0.0])
    elbow = c + np.array([-0.68, -0.02, 0.0])
    elbow_top = elbow + UP * 0.08
    elbow_bot_rest = elbow + DOWN * 0.08
    wrist_rest = elbow + DOWN * 0.82

    flex_angle = 1.12 if pulled else 0.22
    elbow_bot = _rot_about(elbow_bot_rest, elbow, flex_angle)
    wrist = _rot_about(wrist_rest, elbow, flex_angle)

    humerus = _schematic_bone(shoulder, elbow_top, scale=0.95)
    forearm = _schematic_bone(elbow_bot, wrist, scale=0.95)

    t_top = interpolate(shoulder, elbow_top, 0.14)
    t_bot = interpolate(elbow_bot, wrist, 0.30)
    belly_top = c + np.array([-0.52, 0.62 if pulled else 0.58, 0.0])
    belly_bot = c + np.array([-0.50, 0.24 if pulled else 0.14, 0.0])
    bulge_in = c + np.array([-0.28 if pulled else -0.36, 0.44 if pulled else 0.36, 0.0])
    bulge_out = c + np.array([-0.62, 0.44 if pulled else 0.36, 0.0])

    tendons = VGroup(
        Line(t_top, belly_top, color=INK, stroke_width=6.0).set_cap_style(CapStyleType.ROUND),
        Line(t_top, belly_top, color=CREAM, stroke_width=3.2).set_cap_style(CapStyleType.ROUND),
        Line(belly_bot, t_bot, color=INK, stroke_width=6.0).set_cap_style(CapStyleType.ROUND),
        Line(belly_bot, t_bot, color=CREAM, stroke_width=3.2).set_cap_style(CapStyleType.ROUND),
    )

    belly = VMobject(stroke_color="#234729", stroke_width=2.2, fill_color=GREEN, fill_opacity=0.90)
    belly.set_points_smoothly([belly_top, bulge_in, belly_bot, bulge_out, belly_top])
    belly.close_path()
    belly_glow = belly.copy().set_stroke(GREEN, width=6.5, opacity=0.28).set_fill(opacity=0)

    attach_dots = VGroup(
        Dot(t_top, radius=0.048, color=GREEN, stroke_color=INK, stroke_width=1.6),
        Dot(t_bot, radius=0.052, color=GREEN, stroke_color=INK, stroke_width=1.6),
    )

    r_arc = 0.96
    a0 = -PI / 2 + 0.24
    a1 = -PI / 2 + 1.15
    arc_shaft = Arc(
        radius=r_arc, start_angle=a0, angle=(a1 - a0) - 0.04, arc_center=elbow,
        color=CREAM, stroke_width=4.2,
    ).set_cap_style(CapStyleType.ROUND)
    rad = np.array([np.cos(a1), np.sin(a1), 0.0])
    tang = np.array([-np.sin(a1), np.cos(a1), 0.0])
    tip_pt = elbow + r_arc * rad
    arc_head = Polygon(
        tip_pt + tang * 0.12,
        tip_pt - tang * 0.07 + rad * 0.085,
        tip_pt - tang * 0.07 - rad * 0.085,
        stroke_width=0, fill_color=CREAM, fill_opacity=1.0,
    )
    pull = VGroup(arc_shaft, arc_head).set_z_index(PROP + 2)
    diagram = VGroup(humerus, forearm, tendons, belly_glow, belly, attach_dots).set_z_index(PROP + 1)
    return panel, diagram, pull


def facial_muscle_bands(im, mode="rest"):
    """GOLD facial muscle bands ending cleanly at the brow line and outer cheek edge, clear of eyes and lips."""
    # Short brow bands strictly above the brow line and glasses top rims (never crossing the eyes).
    r_anchor = px(im, 508, 96)
    l_anchor = px(im, 584, 96)
    if mode == "rest":
        brow_pairs = [
            (r_anchor, px(im, 508, 124)),
            (l_anchor, px(im, 584, 124)),
        ]
    elif mode == "squint":
        brow_pairs = [
            (r_anchor, px(im, 514, 130)),
            (l_anchor, px(im, 580, 130)),
        ]
    else:  # "smile" (raised brows on p6: keep upper anchors fixed and contract upward)
        brow_pairs = [
            (r_anchor, px(im, 510, 118)),
            (l_anchor, px(im, 582, 118)),
        ]

    # Short outer-cheek bands strictly outside and below the glasses rims (never touching the eyes).
    if mode == "squint":
        lid_pairs = [
            (px(im, 438, 198), px(im, 464, 189)),
            (px(im, 618, 212), px(im, 604, 213)),
        ]
    elif mode == "smile":
        lid_pairs = [
            (px(im, 438, 198), px(im, 461, 194)),
            (px(im, 618, 212), px(im, 602, 216)),
        ]
    else:
        lid_pairs = [
            (px(im, 438, 198), px(im, 462, 192)),
            (px(im, 618, 212), px(im, 602, 216)),
        ]

    # Short zygomaticus bands at the outer cheek edge stopping well short of the mouth corners (never touching the lips).
    if mode == "squint":
        mouth_pairs = [
            (px(im, 466, 232), px(im, 494, 239)),
            (px(im, 608, 240), px(im, 594, 240)),
        ]
    elif mode == "smile":
        mouth_pairs = [
            (px(im, 466, 232), px(im, 488, 234)),
            (px(im, 608, 238), px(im, 596, 233)),
        ]
    else:
        mouth_pairs = [
            (px(im, 466, 232), px(im, 494, 237)),
            (px(im, 608, 240), px(im, 593, 238)),
        ]

    specs = {"brows": brow_pairs, "lids": lid_pairs, "mouth": mouth_pairs}
    groups = VGroup()
    tethers = []
    for key in ("brows", "lids", "mouth"):
        grp = VGroup()
        active = (mode == "squint" and key in ("brows", "lids")) or (mode == "smile" and key in ("brows", "mouth"))
        for start, end in specs[key]:
            col = "#FFE082" if active else GOLD
            sw = 4.4 if (active and key == "brows") else (5.0 if active else 3.8)
            band = Line(start, end, stroke_color=col, stroke_width=sw).set_cap_style(CapStyleType.ROUND)
            glow = band.copy().set_stroke(col, width=sw + 4.2, opacity=0.30 if active else 0.18)
            anchor = Dot(start, radius=0.026, color=col)
            dot = Dot(end, radius=0.042 if active else 0.036, color=CREAM)
            tethers.append(dot)
            grp.add(VGroup(glow, band, anchor, dot))
        groups.add(grp)
    groups.set_z_index(OVERLAY_LAYER + 2)
    groups.layout_ok = True
    return groups, tethers


class S02FaceMuscles(SpokenScene):
    def construct(self):
        self.camera.background_color = picture_bg_hex("p1.png")
        p2_open = picture("p2.png")
        p1 = picture("p1.png")
        frame = scene_frame()
        self.add(p2_open, frame, tag())

        intro_halo = face_halo(p1, GOLD, pose="p1")
        intro_lbl = label("how faces move", RIGHT_X, 0.45, GOLD, size=36)
        self.at("to see why")
        p_cur = crossfade_pic(self, p2_open, p1, run_time=0.14)
        self.play(
            FadeIn(intro_halo),
            FadeIn(intro_lbl, shift=UP * 0.10),
            run_time=0.85,
        )

        anatomy = arm_muscle_overlay(p_cur)
        callout_box, callout_arm, pull = arm_flex_callout(pulled=False)
        _, callout_arm_pulled, _ = arm_flex_callout(pulled=True)
        arm_label = label("body muscle\npulls bone", RIGHT_X, -0.88, GREEN, size=34)
        self.at("most muscles", lead=0.50)
        self.play(FadeOut(intro_halo), FadeOut(intro_lbl), run_time=0.35)
        self.play(FadeIn(anatomy), FadeIn(callout_box, scale=0.92), FadeIn(callout_arm), run_time=0.75)

        self.at("pull on bones")
        self.play(
            Create(pull),
            FadeIn(arm_label, shift=UP * 0.10),
            Transform(callout_arm, callout_arm_pulled),
            Indicate(anatomy[4], color="#B7E4A1", scale_factor=1.10),
            run_time=0.95,
        )

        self.at("many facial muscles", lead=0.30)
        self.play(
            FadeOut(anatomy), FadeOut(callout_box), FadeOut(callout_arm), FadeOut(pull), FadeOut(arm_label),
            p_cur.animate.scale(FACE_ZOOM, about_point=FACE_PIVOT),
            run_time=1.15,
            rate_func=smooth,
        )

        bands, tethers = facial_muscle_bands(p_cur, mode="rest")
        skin_label = label("facial muscle\npulls skin", RIGHT_X, 0.45, GOLD, size=34)
        self.at("attach to skin")
        self.play(FadeIn(bands), FadeIn(skin_label, shift=UP * 0.10), run_time=0.70)
        self.play(
            LaggedStart(*[Indicate(d, color=CREAM, scale_factor=1.55) for d in tethers], lag_ratio=0.14),
            run_time=1.20,
        )

        # Clean single-frame face swaps in close-up so two eyebrow/eye positions never ghost over each other.
        p2_zoom = picture_cutout("p2.png").scale(FACE_ZOOM, about_point=FACE_PIVOT)
        sq_bands, _ = facial_muscle_bands(p2_zoom, mode="squint")
        self.at("pulling skin moves")
        self.remove(p_cur)
        self.add(p2_zoom)
        p_cur = p2_zoom
        self.play(
            Transform(bands[0], sq_bands[0]),
            Transform(bands[1], sq_bands[1]),
            Transform(bands[2], sq_bands[2]),
            run_time=0.18,
        )

        self.at("eyelids", lead=0.25)
        self.play(Indicate(bands[1], color="#FFE6A8", scale_factor=1.08), run_time=0.45)

        p6_zoom = picture_cutout("p6.png").scale(FACE_ZOOM, about_point=FACE_PIVOT)
        sm_bands, _ = facial_muscle_bands(p6_zoom, mode="smile")
        self.at("and mouths", lead=0.15)
        self.remove(p_cur)
        self.add(p6_zoom)
        p_cur = p6_zoom
        self.play(
            Transform(bands[0], sm_bands[0]),
            Transform(bands[1], sm_bands[1]),
            Transform(bands[2], sm_bands[2]),
            run_time=0.18,
        )

        # Return cleanly to neutral before pulling back and hold 'everyday actions' through the sentence into s03.
        p1_zoom = picture_cutout("p1.png").scale(FACE_ZOOM, about_point=FACE_PIVOT)
        rays_hint = sunlight_glow(0.40)
        everyday_lbl = label("everyday actions", RIGHT_X, 0.85, GOLD, size=36)
        self.at("those same movements", lead=0.15)
        self.play(FadeOut(bands), FadeOut(skin_label), run_time=0.22)
        self.remove(p_cur)
        self.add(p1_zoom)
        p_cur = p1_zoom
        self.play(
            FadeIn(rays_hint),
            FadeIn(everyday_lbl, shift=UP * 0.10),
            p_cur.animate.scale(1.0 / FACE_ZOOM, about_point=FACE_PIVOT),
            run_time=0.95,
            rate_func=smooth,
        )
        self.at("everyday actions")
        self.play(Indicate(everyday_lbl, color="#FFF0B8", scale_factor=1.06), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S03
def squint_trace_arcs(im):
    """Crisp, visible GOLD motion highlight arcs & inward brow-scrunch cues anchored to L['p2'] without covering her eyes."""
    g = VGroup()
    brow_r = VMobject(stroke_color="#FFE89E", stroke_width=4.6).set_points_smoothly([
        lpx(im, "p2", "brow_right_outer", -2, -8),
        lpx(im, "p2", "brow_right_mid", 0, -8),
        lpx(im, "p2", "brow_right_inner", 2, -7),
    ])
    brow_l = VMobject(stroke_color="#FFE89E", stroke_width=4.6).set_points_smoothly([
        lpx(im, "p2", "brow_left_inner", -2, -7),
        lpx(im, "p2", "brow_left_mid", 0, -8),
        lpx(im, "p2", "brow_left_outer", 2, -8),
    ])
    lid_r = VMobject(stroke_color="#FFE89E", stroke_width=3.8).set_points_smoothly([
        lpx(im, "p2", "eye_right_outer", -2, 9),
        lpx(im, "p2", "eye_right", 0, 11),
        lpx(im, "p2", "eye_right_inner", 2, 9),
    ])
    lid_l = VMobject(stroke_color="#FFE89E", stroke_width=3.8).set_points_smoothly([
        lpx(im, "p2", "eye_left_inner", -2, 9),
        lpx(im, "p2", "eye_left", 0, 11),
        lpx(im, "p2", "eye_left_outer", 2, 9),
    ])
    # Clear inward-downward motion arrows strictly above the glasses top rims to show the exact squint movement.
    r_tip_y = L["p2"]["glasses_right_top"][1] - 5
    l_tip_y = L["p2"]["glasses_left_top"][1] - 5
    tick_r = Arrow(
        lpx(im, "p2", "forehead_right", -18, -16),
        px(im, L["p2"]["brow_right_mid"][0] + 6, r_tip_y),
        buff=0, color="#FFE89E", stroke_width=4.4, max_tip_length_to_length_ratio=0.38,
    )
    tick_l = Arrow(
        lpx(im, "p2", "forehead_left", 16, -16),
        px(im, L["p2"]["brow_left_mid"][0] - 6, l_tip_y),
        buff=0, color="#FFE89E", stroke_width=4.4, max_tip_length_to_length_ratio=0.38,
    )
    for idx, arc in enumerate((brow_r, brow_l, lid_r, lid_l)):
        arc.set_cap_style(CapStyleType.ROUND)
        glow_w, glow_op = (10.0, 0.34) if idx < 2 else (8.5, 0.30)
        glow = arc.copy().set_stroke(GOLD, width=glow_w, opacity=glow_op)
        g.add(VGroup(glow, arc))
    g.add(tick_r, tick_l)
    g.set_z_index(OVERLAY_LAYER + 2)
    g.layout_ok = True
    return g


class S03FaceOverlap(SpokenScene):
    def construct(self):
        self.camera.background_color = picture_bg_hex("p1.png")
        p1 = picture_cutout("p1.png")
        p2 = picture_cutout("p2.png")
        frame = scene_frame()
        rays_hint = sunlight_glow(0.40)
        everyday_lbl = label("everyday actions", RIGHT_X, 0.85, GOLD, size=36)
        self.add(p1, rays_hint, everyday_lbl, frame, tag())

        # Sweep full sunlight in and switch cleanly into one consistent squint on "narrow their eyes and scrunch their brows".
        rays = sunlight_glow(0.95)
        self.at("someone might narrow")
        self.play(FadeIn(rays), FadeOut(rays_hint), run_time=0.45)
        self.remove(p1)
        self.add(p2)
        p_cur = p2

        sun_label = label("bright sunlight", RIGHT_X, 0.85, GOLD, size=36)
        self.at("bright sunlight")
        self.play(FadeOut(everyday_lbl), run_time=0.22)
        self.play(FadeIn(sun_label, shift=UP * 0.10), run_time=0.45)

        # Subtle relax-and-scrunch repeat plus crisp GOLD brow/lid motion traces on "Start by noticing what actually moves".
        p1_relax = picture_cutout("p1.png")
        p2_repeat = picture_cutout("p2.png")
        self.at("start by noticing", lead=0.15)
        p_cur = crossfade_pic(self, p_cur, p1_relax, run_time=0.12)
        self.wait(0.28)
        p_cur = crossfade_pic(self, p_cur, p2_repeat, run_time=0.12)
        arcs = squint_trace_arcs(p_cur)
        self.play(
            LaggedStart(*[Create(a) for a in arcs[:4]], FadeIn(arcs[4]), FadeIn(arcs[5]), lag_ratio=0.08),
            run_time=0.60,
        )
        self.play(Indicate(arcs, color="#FFF0B8", scale_factor=1.08), run_time=0.80)

        sheet = observation_sheet(3.82, 0.68)
        card = paper_stack(1, 5.42, -0.58).rotate(-0.16)
        self.at("in the game", lead=0.35)
        # Finish fading out the squint traces, sunlight label, and glow before the game notepad enters (zero overlap).
        self.play(FadeOut(arcs), FadeOut(sun_label), FadeOut(rays), run_time=0.35)
        self.play(FadeIn(sheet, shift=UP * 0.32), run_time=0.70)

        check = VMobject(stroke_color="#694E45", stroke_width=4.2).set_points_as_corners([
            pt(3.16, 1.12), pt(3.25, 1.03), pt(3.38, 1.24),
        ]).set_z_index(PROP + 1)
        self.at("note the clue")
        self.play(Create(check), run_time=0.65)

        self.at("check their guess")
        self.play(FadeIn(card, shift=UP * 0.30), run_time=0.95)
        self.finish()


# ------------------------------------------------------------------ S04
def voice_anatomy(im):
    """True side-profile translucent BLUE lateral lung & anterior trachea inside L['p3'] front-to-mid chest cavity."""
    # Unmistakable side-profile lateral lung silhouette tucked inside the front-to-mid ribcage behind the sternum,
    # completely clear of the rear shoulder, sleeve, and upper arm.
    lung_pts = [
        px(im, 574, 678),  # rounded apex tucked below clavicle
        px(im, 616, 718),  # upper anterior (sternal) border
        px(im, 644, 782),  # mid anterior border right behind sternum (inside chest_front=655)
        px(im, 646, 854),  # lower anterior border
        px(im, 628, 892),  # anterior diaphragmatic corner
        px(im, 580, 886),  # concave upward-arched diaphragmatic base
        px(im, 532, 900),  # posterior diaphragmatic recess
        px(im, 522, 838),  # lower posterior border (well anterior to upper arm/sleeve & shoulder)
        px(im, 528, 758),  # upper posterior border
        px(im, 548, 702),  # upper posterosuperior curve
        px(im, 574, 678),
    ]
    lung_main = VMobject(
        stroke_color=BLUE, stroke_width=3.2, stroke_opacity=0.88,
        fill_color=BLUE, fill_opacity=0.22,
    ).set_points_smoothly(lung_pts)
    lung_main.close_path()

    # True lateral oblique & horizontal fissures (hallmark side-profile right-lung anatomy, never a front-view pair).
    oblique_fissure = VMobject(stroke_color=BLUE, stroke_width=2.2, stroke_opacity=0.52).set_points_smoothly([
        px(im, 530, 756),
        px(im, 582, 822),
        px(im, 628, 888),
    ]).set_cap_style(CapStyleType.ROUND)
    horiz_fissure = VMobject(stroke_color=BLUE, stroke_width=2.0, stroke_opacity=0.45).set_points_smoothly([
        px(im, 578, 816),
        px(im, 612, 810),
        px(im, 643, 812),
    ]).set_cap_style(CapStyleType.ROUND)

    # Single lateral bronchial tree entering from the trachea at the hilum and fanning forward into the lobes.
    carina = px(im, 568, 696)
    hilum = px(im, 574, 766)
    bronchus_upper = VMobject(stroke_color=BLUE, stroke_width=3.0, stroke_opacity=0.68).set_points_smoothly([
        carina,
        hilum,
        px(im, 614, 762),
    ]).set_cap_style(CapStyleType.ROUND)
    bronchus_lower = VMobject(stroke_color=BLUE, stroke_width=2.8, stroke_opacity=0.62).set_points_smoothly([
        hilum,
        px(im, 594, 818),
        px(im, 612, 858),
    ]).set_cap_style(CapStyleType.ROUND)
    lungs = VGroup(lung_main, oblique_fissure, horiz_fissure, bronchus_upper, bronchus_lower).set_z_index(OVERLAY_LAYER)

    # Route the trachea smoothly down the anterior neck directly into the lateral lung apex/hilum, stopping at the throat.
    trachea_pts = [
        carina,
        px(im, 548, 622),
        px(im, 526, 548),
        lp(im, "p3", "vocal_folds"),
    ]
    trachea_core = VMobject(stroke_color=BLUE, stroke_width=5.5, stroke_opacity=0.82, fill_opacity=0).set_points_smoothly(trachea_pts)
    trachea_core.set_cap_style(CapStyleType.ROUND)
    trachea_glow = trachea_core.copy().set_stroke(BLUE, width=13.0, opacity=0.22).set_fill(opacity=0)
    trachea = VGroup(trachea_glow, trachea_core).set_z_index(OVERLAY_LAYER)
    lungs.layout_ok = True
    trachea.layout_ok = True
    return lungs, trachea


def throat_vocal_folds(im, spread=0.035):
    """Two small BLUE vocal-fold bands hinged inside the throat at L['p3']['vocal_folds']."""
    apex = lp(im, "p3", "vocal_folds")
    bands = VGroup(
        Line(apex, apex + LEFT * 0.19 + UP * spread, color=BLUE, stroke_width=5.5).set_cap_style(CapStyleType.ROUND),
        Line(apex, apex + LEFT * 0.19 + DOWN * spread, color=BLUE, stroke_width=5.5).set_cap_style(CapStyleType.ROUND),
        Dot(apex, radius=0.036, color="#B9EEFA"),
    ).set_z_index(OVERLAY_LAYER + 2)
    bands.layout_ok = True
    return bands


def vocal_folds_inset(im, spread=0.08):
    """Clean flat close-up inset panel linked by a BLUE leader line directly to L['p3']['vocal_folds']."""
    panel_center = pt(RIGHT_X, 0.78)
    panel = RoundedRectangle(
        width=3.20, height=1.82, corner_radius=0.20,
        stroke_color=BLUE, stroke_width=2.8,
        fill_color=INK, fill_opacity=0.94,
    ).move_to(panel_center)
    tube = Ellipse(
        width=1.60, height=1.24, stroke_color=BLUE, stroke_width=2.0, stroke_opacity=0.45,
        fill_color="#233C50", fill_opacity=0.75,
    ).move_to(panel_center)
    apex = panel_center + UP * 0.38
    bands = VGroup(
        Line(apex, panel_center + DOWN * 0.34 + LEFT * spread, color=BLUE, stroke_width=10.5).set_cap_style(CapStyleType.ROUND),
        Line(apex, panel_center + DOWN * 0.34 + RIGHT * spread, color=BLUE, stroke_width=10.5).set_cap_style(CapStyleType.ROUND),
        Dot(apex, radius=0.062, color="#B9EEFA"),
    )
    larynx = lp(im, "p3", "vocal_folds")
    elbow = lpx(im, "p3", "throat", dx=125, dy=-82)
    anchor_dot = Dot(larynx, radius=0.065, color=BLUE)
    leader = VMobject(stroke_color=BLUE, stroke_width=2.6, stroke_opacity=0.85, fill_opacity=0).set_points_as_corners([
        larynx, elbow, panel.get_left(),
    ])
    inset = VGroup(panel, tube, bands).set_z_index(PROP)
    link = VGroup(leader, anchor_dot).set_z_index(PROP - 1)
    link.layout_ok = True
    return inset, bands, link


def send_airflow_dots(scene, im, seconds=1.35):
    """Rising pale-BLUE airflow dots travelling from the lateral lung interior up the anterior trachea to the vocal folds."""
    trips = []
    offsets = [(-22, 34), (24, 28), (-14, 10), (22, 6), (-4, 26), (12, 20)]
    for idx, (dx, dy) in enumerate(offsets):
        path = VMobject().set_points_smoothly([
            px(im, 584 + dx, 825 + dy),
            px(im, 568, 696),
            px(im, 548, 622),
            px(im, 526, 548),
            lp(im, "p3", "vocal_folds"),
        ])
        dot = Dot(path.get_start(), radius=0.085 + (idx % 2) * 0.018, color="#B9EEFA").set_z_index(OVERLAY_LAYER + 1)
        dot.layout_ok = True
        trips.append(Succession(
            FadeIn(dot, run_time=0.14),
            MoveAlongPath(dot, path, rate_func=linear, run_time=0.72),
            FadeOut(dot, run_time=0.16),
        ))
    scene.play(LaggedStart(*trips, lag_ratio=0.22), run_time=seconds)


def resonance_paths(im):
    """Short BLUE sound-outflow arrows strictly in front of the lips and nose (off the mouth and face)."""
    mouth_out = Arrow(
        lpx(im, "p3", "mouth", 34, 0),
        lpx(im, "p3", "mouth", 122, -4),
        buff=0, color=BLUE, stroke_width=5.0,
        max_tip_length_to_length_ratio=0.34,
    )
    nose_out = Arrow(
        lpx(im, "p3", "nose_tip", 24, 14),
        lpx(im, "p3", "nose_tip", 104, 18),
        buff=0, color=BLUE, stroke_width=4.6,
        max_tip_length_to_length_ratio=0.34,
    )
    g = VGroup(mouth_out, nose_out).set_z_index(OVERLAY_LAYER + 1)
    g.layout_ok = True
    return g


def fingertip_vibration(im):
    """Subtle BLUE glow + concentric vibration arcs right at L['p3']['throat_touch_point'] where her two fingers rest."""
    tip = lp(im, "p3", "throat_touch_point")
    glow = Circle(radius=0.18, stroke_width=0, fill_color=BLUE, fill_opacity=0.18).move_to(tip)
    arcs = VGroup(*[
        Arc(
            radius=r, start_angle=-0.65, angle=1.60, arc_center=tip,
            color=BLUE, stroke_width=3.6, stroke_opacity=0.90,
        ).set_cap_style(CapStyleType.ROUND)
        for r in (0.28, 0.44, 0.60)
    ])
    g = VGroup(glow, arcs).set_z_index(OVERLAY_LAYER + 2)
    g.layout_ok = True
    return glow, arcs


class S04VoiceMechanism(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p2 = picture("p2.png")
        p3_down = picture_p3_no_hand()
        p3_hand = picture_p3_hand()
        p3 = picture("p3.png")
        frame = scene_frame()
        self.add(p2, frame, tag())

        # Start side profile with the hand down so raising two fingers to the throat lands on cue at ~1:04.
        self.at("next comes a second clue")
        p_cur = crossfade_pic(self, p2, p3_down, run_time=0.14, fade_old=True)

        lungs, trachea = voice_anatomy(p_cur)
        self.at("air from the lungs")
        self.play(FadeIn(lungs), Create(trachea), run_time=0.80)

        folds = throat_vocal_folds(p_cur, spread=0.035)
        self.at("vibrates the vocal folds", lead=0.25)
        self.play(FadeIn(folds), run_time=0.30)
        send_airflow_dots(self, p_cur, seconds=1.20)

        inset, inset_bands, link = vocal_folds_inset(p_cur, spread=0.07)
        folds_label = label("vocal folds", RIGHT_X, -0.68, BLUE, size=34)
        self.at("two small bands")
        self.play(
            FadeIn(inset, scale=0.88),
            Create(link),
            FadeIn(folds_label, shift=UP * 0.08),
            run_time=0.75,
        )
        open_throat = throat_vocal_folds(p_cur, spread=0.11)
        _, open_inset_bands, _ = vocal_folds_inset(p_cur, spread=0.38)
        self.play(
            Transform(folds, open_throat),
            Transform(inset_bands, open_inset_bands),
            rate_func=lambda t: 0.5 - 0.5 * np.cos(8 * PI * t),
            run_time=1.70,
        )

        paths = resonance_paths(p_cur)
        wave = sound(0.56, x=RIGHT_X, y=0.75)
        mouth_label = label("mouth\nand nose", RIGHT_X, 2.25, BLUE, size=34, width=2.8)
        self.at("your mouth and nose", lead=0.35)
        self.play(
            FadeOut(inset), FadeOut(link),
            LaggedStart(Create(paths[0]), Create(paths[1]), lag_ratio=0.30),
            run_time=1.10,
        )

        self.at("then shape that sound")
        self.play(swap(folds_label, mouth_label, run_time=0.90), Create(wave), run_time=1.15)

        # Raise the two extended fingers gently onto her throat right on cue before humming.
        tip_glow, vib_arcs = fingertip_vibration(p_cur)
        self.at("rest two fingers", lead=0.25)
        self.play(
            FadeOut(mouth_label),
            FadeIn(p3_hand, shift=UP * 1.15 + LEFT * 0.25),
            run_time=0.85,
            rate_func=smooth,
        )
        self.remove(p_cur, p3_hand)
        self.add(p3)
        p_cur = p3
        self.play(FadeIn(tip_glow), run_time=0.35)

        self.at("while humming", lead=0.25)
        self.play(
            LaggedStart(*[Create(a) for a in vib_arcs], lag_ratio=0.25),
            Transform(wave, sound(0.84, x=RIGHT_X, y=0.75)),
            run_time=1.25,
        )
        self.play(
            Indicate(vib_arcs, color="#B9EEFA", scale_factor=1.08),
            Transform(wave, sound(0.58, x=RIGHT_X, y=0.75)),
            run_time=0.75,
        )
        self.finish()


# ------------------------------------------------------------------ S05
class S05VoiceToPosture(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p3 = picture("p3.png")
        p1 = picture("p1.png")
        p5 = picture("p5.png")
        frame = scene_frame()
        lungs, trachea = voice_anatomy(p3)
        folds = throat_vocal_folds(p3, spread=0.035)
        paths = resonance_paths(p3)
        wave = sound(0.58, x=RIGHT_X, y=0.75)
        self.add(p3, frame, lungs, trachea, folds, paths, wave, tag())

        loudness = label("loudness", RIGHT_X, 2.25, BLUE, size=38)
        self.at("loudness is one voice clue")
        self.play(FadeOut(lungs), FadeOut(trachea), FadeOut(folds), FadeOut(paths), run_time=0.25)
        p_cur = crossfade_pic(self, p3, p1, run_time=0.14, fade_old=True)
        self.play(
            Transform(wave, sound(0.80, x=RIGHT_X, y=0.75)),
            FadeIn(loudness, shift=UP * 0.08),
            run_time=0.65,
        )

        self.at("listen for how loud")
        self.play(Transform(wave, sound(1.06, x=RIGHT_X, y=0.75)), run_time=0.95)
        self.at("or soft the voice")
        self.play(Transform(wave, sound(0.26, x=RIGHT_X, y=0.75)), run_time=1.20)

        # Fade out both loudness and the voice waveform cleanly before presenting 'posture'.
        contour_p1 = posture_contour(p_cur, "p1", opacity=1.0)
        self.at("now bring in a third clue")
        self.play(
            FadeOut(loudness),
            FadeOut(wave),
            FadeIn(contour_p1),
            run_time=1.15,
        )

        posture_lbl = label("posture", RIGHT_X, 0.45, GREEN, size=38)
        self.at("posture meaning how")
        self.play(FadeIn(posture_lbl, shift=UP * 0.08), run_time=0.58)

        contour_p5 = posture_contour(p5, "p5", opacity=1.0)
        self.at("their shoulders back")
        p_cur = crossfade_pic(
            self, p_cur, p5,
            FadeOut(contour_p1), FadeIn(contour_p5),
            run_time=0.14,
            fade_old=True,
        )

        p1_back = picture("p1.png")
        contour_back = posture_contour(p1_back, "p1", opacity=0.85)
        self.at("let us test")
        p_cur = crossfade_pic(
            self, p_cur, p1_back,
            FadeOut(contour_p5), FadeIn(contour_back),
            run_time=0.14,
            fade_old=True,
        )
        self.play(FadeOut(posture_lbl), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S06 & S07
class S06PredictPosture(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p1 = picture("p1.png")
        p4 = picture("p4.png")
        p5 = picture("p5.png")
        frame = scene_frame()
        contour = posture_contour(p1, "p1", opacity=0.80)
        wave = sound(0.22, x=RIGHT_X, y=0.25, opacity=0.55)
        self.add(p1, frame, contour, tag())

        p1_fc = folder_center(p1, "p1")
        cover = stiff_folder(center=p1_fc)
        folder_lbl = label("stiff folder", p1_fc[0], p1_fc[1] + 0.08, INK, size=32, width=2.75)
        muted_lbl = label("voice muted", RIGHT_X, 0.95, BLUE, size=32, width=3.20)
        self.at("slide a folder")
        self.play(FadeIn(cover, shift=RIGHT * 2.20), run_time=0.95)
        self.play(FadeIn(folder_lbl), FadeIn(wave), run_time=0.45)

        self.at("silence the voice")
        self.play(
            Transform(wave, sound(0.0, x=RIGHT_X, y=0.25, opacity=0.65)),
            FadeIn(muted_lbl, shift=UP * 0.08),
            run_time=0.85,
        )

        self.at("watch only the shoulders")
        self.play(
            FadeOut(folder_lbl),
            Indicate(contour, color="#B7E4A1", scale_factor=1.02),
            run_time=0.85,
        )

        # Quick pose switch to slumped pose while tracking her face center from L['p4'].
        contour_p4 = posture_contour(p4, "p4", opacity=0.95)
        self.at("first slumped low", lead=0.65)
        p_cur = crossfade_pic(
            self, p1, p4,
            FadeOut(contour), FadeIn(contour_p4),
            cover.animate.move_to(folder_center(p4, "p4")),
            run_time=0.14,
            fade_old=True,
        )

        # Quick pose switch to bouncy pose plus lively upbeat green motion arcs, tracking her face center from L['p5'].
        contour_p5 = posture_contour(p5, "p5", opacity=0.95)
        bounce = bouncy_energy_arcs(p5)
        self.at("bouncy and leaning forward", lead=0.05)
        p_cur = crossfade_pic(
            self, p_cur, p5,
            FadeOut(contour_p4), FadeIn(contour_p5),
            cover.animate.move_to(folder_center(p5, "p5")),
            run_time=0.14,
            fade_old=True,
        )
        self.play(FadeIn(bounce, shift=UP * 0.16), run_time=0.35)
        self.play(Indicate(bounce, color="#C9EEAF", scale_factor=1.10), run_time=0.50)
        self.play(FadeOut(bounce), run_time=0.30)

        question, markers = posture_question()
        self.at("without a face or voice")
        self.play(FadeOut(wave), FadeOut(muted_lbl), FadeIn(question, shift=UP * 0.10), run_time=0.75)
        self.at("can posture alone")
        self.play(FadeIn(markers[0], scale=0.85), run_time=0.65)
        self.at("still send a clue")
        self.play(FadeIn(markers[1], scale=0.85), run_time=0.65)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = SLATE
        p5_a = picture("p5.png")
        p4 = picture("p4.png")
        p5_b = picture("p5.png")
        frame = scene_frame()
        c5_a = posture_contour(p5_a, "p5", opacity=0.65)
        c4 = posture_contour(p4, "p4", opacity=0.65)
        c5_b = posture_contour(p5_b, "p5", opacity=0.65)
        cover = stiff_folder(center=folder_center(p5_a, "p5"))
        question, markers = posture_question()
        self.add(p5_a, frame, c5_a, cover, question, markers, tag())

        self.wait(1.18)
        p_cur = crossfade_pic(
            self, p5_a, p4,
            FadeOut(c5_a), FadeIn(c4),
            cover.animate.move_to(folder_center(p4, "p4")),
            run_time=0.14,
            fade_old=True,
        )
        self.wait(1.86)
        p_cur = crossfade_pic(
            self, p_cur, p5_b,
            FadeOut(c4), FadeIn(c5_b),
            cover.animate.move_to(folder_center(p5_b, "p5")),
            run_time=0.14,
            fade_old=True,
        )
        self.wait(1.18)


# ------------------------------------------------------------------ S08
def cropped_screened_pose(name):
    """Transparent-background cropped p4 or p5 framed for TwoPanel with a landmark-aligned smaller CREAM folder."""
    u0, v0, u1, v1 = 0.10, 0.02, 0.56, 0.98
    rgba = _cutout_rgba(f"{name}.png", clear_upper_islands=True)
    H_full, W_full = rgba.shape[0], rgba.shape[1]
    x0_px, y0_px = int(u0 * W_full), int(v0 * H_full)
    im = cropped_picture(name, u0, v0, u1, v1)
    fc = L[name]["face_center"]
    fh = L[name]["forehead"]
    ch = L[name]["chin"]
    ear = L[name]["ear_right"]
    center = px(im, fc[0] - x0_px, 0.5 * (fh[1] + ch[1]) - y0_px)
    face_h = abs(px(im, fh[0] - x0_px, fh[1] - y0_px)[1] - px(im, ch[0] - x0_px, ch[1] - y0_px)[1])
    face_w = abs(px(im, fc[0] - x0_px, fc[1] - y0_px)[0] - px(im, ear[0] - x0_px, ear[1] - y0_px)[0]) * 2.0
    fw = max(face_w * 1.60, 0.46 * im.width)
    fh_box = max(face_h * 1.42, 0.25 * im.height)
    small_cover = stiff_folder(center=center, width=fw, height=fh_box)
    small_cover.set_z_index(PROP - 1)
    im = _mask_behind_folder(im, center, fw, fh_box, radius=0.16, inset=0.02)
    return Group(im, small_cover)


class S08RevealAndGuidingIdea(SpokenScene):
    def construct(self):
        self.camera.background_color = picture_bg_hex("p1.png")
        p5 = picture_cutout("p5.png")
        frame = scene_frame()
        contour_p5 = posture_contour(p5, "p5", opacity=0.80)
        p5_fc = folder_center(p5, "p5")
        cover = stiff_folder(center=p5_fc)
        question, markers = posture_question()
        self.add(p5, frame, contour_p5, cover, question, markers, tag())

        self.at("yes a clue")
        yes_lit = markers[0].copy()
        yes_lit[0].set_stroke(GREEN, 4.4).set_fill("#2E5B3E", opacity=1.0)
        yes_lit[1].set_color("#FFFFFF")
        no_dim = markers[1].copy()
        no_dim[0].set_stroke(GREY, 2.2, opacity=0.45).set_fill("#2A3240", opacity=0.55)
        no_dim[1].set_fill(opacity=0.40)
        energy = label("a clue about energy", RIGHT_X, -0.85, GREEN, size=34)
        self.play(Transform(markers[0], yes_lit), Transform(markers[1], no_dim), run_time=0.40)
        self.play(FadeIn(energy, shift=UP * 0.08), run_time=0.70)

        panels = TwoPanel(
            "suggests low energy", "suggests high energy",
            colors=(GREEN, GREEN), top=2.85, bottom=-2.75,
            width=12.0, size=32,
        )
        panels.left_frame.set_z_index(PROP)
        panels.right_frame.set_z_index(PROP)
        panels.left_head.set_z_index(TEXT_LAYER)
        panels.right_head.set_z_index(TEXT_LAYER)
        left_card_bg = panels.left_frame.copy().set_stroke(width=0).set_fill("#212834", opacity=0.92).set_z_index(IMG_LAYER)
        right_card_bg = panels.right_frame.copy().set_stroke(width=0).set_fill("#212834", opacity=0.92).set_z_index(IMG_LAYER)

        low_grp = cropped_screened_pose("p4")
        high_grp = cropped_screened_pose("p5")
        panels.put(low_grp, "left")
        panels.put(high_grp, "right")

        self.at("slumped shoulders suggest", lead=0.35)
        # Mask face pixels strictly behind the opaque folder before fading out so her face never ghosts through.
        p5_masked = _mask_behind_folder(p5, p5_fc, 3.15, 1.96)
        self.remove(p5)
        self.add(p5_masked)
        self.play(
            FadeOut(energy), FadeOut(question), FadeOut(markers),
            FadeOut(p5_masked), FadeOut(contour_p5), FadeOut(cover),
            run_time=0.45,
        )
        self.play(
            FadeIn(left_card_bg), FadeIn(panels.left_frame), FadeIn(low_grp, shift=DOWN * 0.22),
            FadeIn(panels.left_head),
            run_time=1.00,
        )

        self.at("bouncy leaning arms", lead=0.35)
        self.play(
            FadeIn(right_card_bg), FadeIn(panels.right_frame), FadeIn(high_grp, shift=UP * 0.22),
            FadeIn(panels.right_head),
            run_time=1.15,
        )

        p1 = picture_cutout("p1.png")
        p1_fc = folder_center(p1, "p1")
        p1_masked = _mask_behind_folder(p1, p1_fc, 3.15, 1.96)
        cover_back = stiff_folder(center=p1_fc)
        contour_p1 = posture_contour(p1, "p1", opacity=0.80)
        self.at("to see what those movements")
        # Finish fading out both comparison cards & headings before bringing in p1 + folder (zero overlap, zero ghosting).
        self.play(
            FadeOut(panels.left_head), FadeOut(panels.right_head),
            FadeOut(panels.left_frame), FadeOut(panels.right_frame),
            FadeOut(left_card_bg), FadeOut(right_card_bg),
            FadeOut(low_grp), FadeOut(high_grp),
            run_time=0.45,
        )
        self.play(
            FadeIn(p1_masked), FadeIn(cover_back), FadeIn(contour_p1),
            run_time=0.60,
        )
        # Swap masked p1 for full p1 while cover_back is 100% opaque so lowering the folder reveals her real face.
        self.remove(p1_masked)
        self.add(p1)

        ctx = context_frame(lit=False)
        self.at("add context")
        self.play(
            FadeOut(cover_back, shift=DOWN * 1.40),
            FadeOut(frame), FadeIn(ctx),
            run_time=1.15,
        )

        context_lbl = label("context", RIGHT_X, 1.85, PURPLE, size=38)
        self.at("the surrounding situation")
        self.play(FadeIn(context_lbl, shift=UP * 0.08), run_time=0.65)

        # Distinct PURPLE context scene layered behind the cutout figure (not sunlight rays).
        ctx_scene = purple_room_scene("ambient")
        self.at("what just happened")
        self.play(FadeIn(ctx_scene), run_time=1.15)

        halo = face_halo(p1, GOLD, pose="p1")
        wave = sound(0.58, x=RIGHT_X, y=0.15)
        ctx_lit = context_frame(lit=True)
        guiding_lbl = label("four clues\ntogether", RIGHT_X, 1.85, TEXT, size=38)
        self.at("faces voices posture")
        self.play(
            Succession(
                FadeIn(halo, run_time=0.45),
                Create(wave, run_time=0.55),
                Indicate(contour_p1, color="#C9EEAF", scale_factor=1.03, run_time=0.45),
                Transform(ctx, ctx_lit, run_time=0.45),
            )
        )

        self.at("work together as clues")
        self.play(swap(context_lbl, guiding_lbl, run_time=1.05))

        self.at("because no single clue")
        self.play(
            Transform(wave, sound(0.72, x=RIGHT_X, y=0.15)),
            run_time=1.40,
        )
        self.finish()


# ------------------------------------------------------------------ S09
def face_bracket_px(im, x0, y0, x1, y1, color=GOLD, tick=0.28, sw=3.6):
    """Four outer GOLD corner brackets placed from pixel coordinates strictly outside a head on `im`."""
    tl, bl = px(im, x0, y0), px(im, x0, y1)
    tr, br = px(im, x1, y0), px(im, x1, y1)
    corners = [
        [tl + DOWN * tick, tl, tl + RIGHT * tick],
        [tr + LEFT * tick, tr, tr + DOWN * tick],
        [bl + UP * tick, bl, bl + RIGHT * tick],
        [br + LEFT * tick, br, br + UP * tick],
    ]
    g = VGroup(*[
        VMobject(stroke_color=color, stroke_width=sw, fill_opacity=0)
        .set_points_as_corners(pts)
        .set_cap_style(CapStyleType.ROUND)
        for pts in corners
    ]).set_z_index(OVERLAY_LAYER + 1)
    g.layout_ok = True
    return g


def p8_face_brackets(im):
    """Symmetrically aligned GOLD outer corner brackets derived from L['p8'] strictly outside each head."""
    lm = L["p8"]
    t_x0 = lm["teen_ear_right"][0] - 28
    t_x1 = max(lm["teen_brow_left_outer"][0], lm["teen_cheek_left"][0]) + 32
    t_y0 = lm["teen_head_top"][1] - 18
    t_y1 = lm["teen_chin"][1] + 18
    teen_br = face_bracket_px(im, t_x0, t_y0, t_x1, t_y1, GOLD)

    a_x0 = lm["adult_ear_right"][0] - 32
    a_x1 = max(lm["adult_brow_left_outer"][0], lm["adult_cheek_left"][0]) + 36
    a_y0 = lm["adult_head_top"][1] - 18
    a_y1 = lm["adult_chin"][1] + 18
    adult_br = face_bracket_px(im, a_x0, a_y0, a_x1, a_y1, GOLD)
    return teen_br, adult_br


class S09ContextAndVariation(SpokenScene):
    def construct(self):
        self.camera.background_color = picture_bg_hex("p2.png")
        p2 = picture_cutout("p2.png")
        p8 = picture_cutout("p8.png", clear_upper_islands=False)
        p6 = picture_cutout("p6.png")
        ctx = context_frame(lit=False)
        self.add(p2, ctx, tag())

        # Show two unmistakable contrasting context scenes with a direct crossfade and zero blank gap.
        scene_a = context_sun_backdrop()
        sun_badge = context_cue_badge("bright sun", GOLD, icon="sun")
        self.play(FadeIn(scene_a), FadeIn(sun_badge, shift=UP * 0.08), run_time=0.35)

        scene_b = purple_room_scene("puzzle_desk")
        puzzle_badge = context_cue_badge("tricky puzzle", PURPLE, icon="puzzle")
        self.at("seems to mean")
        self.play(
            FadeOut(scene_a),
            FadeIn(scene_b),
            FadeOut(sun_badge),
            FadeIn(puzzle_badge),
            run_time=0.38,
        )

        # High-contrast 'People disagree' badge (bright off-white text + bright lavender border on rich purple fill).
        disagree_txt = T("People disagree", size=32, color="#F6F2FF", weight=SEMIBOLD)
        disagree_box = RoundedRectangle(
            width=disagree_txt.width + 0.56, height=disagree_txt.height + 0.40, corner_radius=0.18,
            stroke_color="#D0BAFF", stroke_width=3.6,
            fill_color="#4B3873", fill_opacity=0.88,
        )
        disagree = VGroup(disagree_box, disagree_txt).move_to(pt(RIGHT_X, 1.75)).set_z_index(TEXT_LAYER)
        p8_bg = purple_room_scene("p8_cool")
        self.at("people disagree")
        self.play(FadeOut(scene_b), FadeOut(puzzle_badge), run_time=0.25)
        p_cur = crossfade_pic(self, p2, p8, FadeIn(p8_bg), run_time=0.14, fade_old=True)
        self.play(FadeIn(disagree, shift=UP * 0.10), run_time=0.65)

        # Symmetrically aligned GOLD outer corner brackets placed from L['p8'] strictly outside both heads.
        teen_br, adult_br = p8_face_brackets(p_cur)
        self.at("the same specific feelings")
        self.play(
            Create(teen_br), Create(adult_br),
            Transform(ctx, context_frame(lit=True)),
            run_time=1.20,
        )

        varies = label("varies across people", RIGHT_X, 0.15, GOLD, size=34, width=3.70)
        self.at("facial movements vary")
        self.play(
            FadeIn(varies, shift=UP * 0.08),
            Indicate(teen_br, color="#FFE6A8", scale_factor=1.05),
            run_time=0.95,
        )
        self.play(
            Indicate(adult_br, color="#FFE6A8", scale_factor=1.05),
            run_time=1.00,
        )

        p8_bg_alt = purple_room_scene("p8_warm")
        self.at("situations and cultures")
        self.play(
            FadeOut(p8_bg), FadeIn(p8_bg_alt),
            Indicate(teen_br, color="#FFE6A8", scale_factor=1.04),
            Indicate(adult_br, color="#FFE6A8", scale_factor=1.04),
            Transform(ctx, context_frame(lit=False)),
            run_time=1.20,
        )

        self.at("people also smile", lead=0.45)
        self.play(
            FadeOut(p8_bg_alt),
            FadeOut(disagree), FadeOut(varies),
            FadeOut(teen_br), FadeOut(adult_br),
            run_time=0.35,
        )
        p_cur = crossfade_pic(self, p_cur, p6, run_time=0.14, fade_old=True)

        polite = chip("polite?", GOLD, size=32).move_to(pt(RIGHT_X, 0.85)).set_z_index(TEXT_LAYER)
        unsure = chip("unsure?", GOLD, size=32).move_to(pt(RIGHT_X, -0.35)).set_z_index(TEXT_LAYER)
        self.at("polite or unsure")
        self.play(LaggedStart(FadeIn(polite), FadeIn(unsure), lag_ratio=0.55), run_time=1.10)
        self.finish()


# ------------------------------------------------------------------ S10
class S10MismatchAndAsk(SpokenScene):
    def construct(self):
        self.camera.background_color = picture_bg_hex("p6.png")
        p6 = picture_cutout("p6.png")
        p7 = picture_cutout_wide_eyes()
        ctx = context_frame(lit=False)
        self.add(p6, ctx, tag())

        mismatch = label("clues disagree", RIGHT_X, 2.15, TEXT, size=36)
        self.at("clues can even disagree")
        self.play(FadeIn(mismatch, shift=UP * 0.10), run_time=0.80)

        # Switch cleanly to wide eyes + unmistakable GOLD eye/face highlight right on cue at ~2:32.
        self.at("wide eyes", lead=0.35)
        self.remove(p6)
        self.add(p7)
        p_cur = p7
        eyes = wide_eyes_glow(p_cur, opacity=1.0)
        self.play(FadeIn(eyes, scale=1.04), run_time=0.50)

        contour = posture_contour(p_cur, "p7", opacity=0.90)
        self.at("relaxed shoulders")
        self.play(FadeIn(contour), run_time=0.85)

        waves = calm_voice(x=RIGHT_X, y=0.78)
        self.at("a slow calm voice")
        self.play(Create(waves), run_time=1.65)

        # Offset '?' cleanly to x=1.65 so it sits well clear of the indoor purple scene frame (x1=0.65).
        mark = label("?", 1.65, 0.85, GOLD, size=72)
        self.at("because single clues overlap")
        self.play(
            GrowFromCenter(mark),
            Transform(contour, posture_contour(p_cur, "p7", opacity=0.28)),
            run_time=1.15,
        )

        self.at("missing a guess")
        self.play(
            Transform(eyes, wide_eyes_glow(p_cur, opacity=0.28)),
            Transform(contour, posture_contour(p_cur, "p7", opacity=0.90)),
            run_time=1.20,
        )

        # Reinforce the key takeaway with a crisp label during 2:42-2:45 before bringing in the scene outline.
        takeaway = label("guessing,\nnot mind-reading", RIGHT_X, 2.15, TEXT, size=34, width=4.05)
        self.at("reading clues means guessing")
        self.play(FadeOut(mismatch), run_time=0.25)
        self.play(
            FadeIn(takeaway, shift=UP * 0.08),
            Transform(eyes, wide_eyes_glow(p_cur, opacity=0.95)),
            mark.animate.set_color(TEXT).scale(0.82),
            run_time=0.95,
        )

        room_scene = purple_room_scene("indoor")
        self.at("checking the scene")
        self.play(
            FadeOut(takeaway),
            FadeIn(room_scene),
            Transform(ctx, context_frame(lit=True)),
            run_time=0.85,
        )

        # Carry the smooth calm blue voice wave upward into s11 handoff position above the check bubble.
        ask = check_bubble()
        self.at("asking in clear words")
        self.play(
            Transform(waves, calm_voice(x=RIGHT_X, y=1.15)),
            FadeIn(ask, shift=UP * 0.22),
            mark.animate.scale(0.76),
            run_time=1.05,
        )
        self.finish()


# ------------------------------------------------------------------ S11
def tabletop():
    return box(11.97, 2.86, (0, -1.48), "#3D3542", "#876E74", radius=0.25).set_z_index(OVERLAY_LAYER + 2)


def _mini_face_icon(cx, cy, color=GOLD, scale=1.0):
    """Compact schematic face icon for S11 trial cards."""
    s = scale
    head = Ellipse(
        width=0.34 * s, height=0.44 * s,
        stroke_color=color, stroke_width=2.4,
        fill_color="#29303C", fill_opacity=0.65,
    ).move_to(pt(cx, cy))
    eye_l = Dot(pt(cx - 0.062 * s, cy + 0.045 * s), radius=0.022 * s, color=color)
    eye_r = Dot(pt(cx + 0.062 * s, cy + 0.045 * s), radius=0.022 * s, color=color)
    brow_l = Line(
        pt(cx - 0.095 * s, cy + 0.105 * s), pt(cx - 0.030 * s, cy + 0.105 * s),
        color=color, stroke_width=1.8,
    ).set_cap_style(CapStyleType.ROUND)
    brow_r = Line(
        pt(cx + 0.030 * s, cy + 0.105 * s), pt(cx + 0.095 * s, cy + 0.105 * s),
        color=color, stroke_width=1.8,
    ).set_cap_style(CapStyleType.ROUND)
    mouth = Line(
        pt(cx - 0.055 * s, cy - 0.085 * s), pt(cx + 0.055 * s, cy - 0.085 * s),
        color=color, stroke_width=2.0,
    ).set_cap_style(CapStyleType.ROUND)
    g = VGroup(head, brow_l, brow_r, eye_l, eye_r, mouth)
    g.layout_ok = True
    return g


def trial_frame(x, mode="single"):
    y = -0.89
    if mode == "paired":
        cx_l, cx_r = x - 0.62, x + 0.62
        sun_box = box(1.08, 1.16, (cx_l, y), "#4E4025", PURPLE, radius=0.12, stroke_width=2.6)
        puz_box = box(1.08, 1.16, (cx_r, y), "#3B2D5C", PURPLE, radius=0.12, stroke_width=2.6)

        sx, sy = cx_l - 0.30, y + 0.34
        sun_icon = VGroup(
            Circle(radius=0.072, stroke_color="#FFE08A", stroke_width=1.8, fill_color=GOLD, fill_opacity=0.90).move_to(pt(sx, sy)),
            *[
                Line(
                    pt(sx, sy) + np.array([np.cos(a), np.sin(a), 0.0]) * 0.098,
                    pt(sx, sy) + np.array([np.cos(a), np.sin(a), 0.0]) * 0.138,
                    color="#FFE08A", stroke_width=1.6,
                ).set_cap_style(CapStyleType.ROUND)
                for a in np.linspace(0, 2 * PI, 8, endpoint=False)
            ],
        )
        sun_icon.layout_ok = True

        px_c, py_c = cx_r - 0.30, y + 0.34
        puz_sq = RoundedRectangle(
            width=0.22, height=0.22, corner_radius=0.035,
            stroke_color="#D0BAFF", stroke_width=1.8, fill_color="#4B3873", fill_opacity=0.95,
        ).move_to(pt(px_c, py_c))
        puz_icon = VGroup(
            puz_sq,
            Line(pt(px_c, py_c + 0.10), pt(px_c, py_c - 0.10), color="#D0BAFF", stroke_width=1.5),
            Line(pt(px_c - 0.10, py_c), pt(px_c + 0.10, py_c), color="#D0BAFF", stroke_width=1.5),
            Dot(pt(px_c, py_c + 0.05), radius=0.024, color="#D0BAFF"),
            Dot(pt(px_c + 0.05, py_c), radius=0.024, color="#D0BAFF"),
        )
        puz_icon.layout_ok = True

        face_l = _mini_face_icon(cx_l + 0.08, y - 0.12, color=GOLD, scale=0.92)
        face_r = _mini_face_icon(cx_r + 0.08, y - 0.12, color=GOLD, scale=0.92)
        return VGroup(sun_box, sun_icon, face_l, puz_box, puz_icon, face_r).set_z_index(PROP)

    if mode == "three":
        outer = box(2.38, 1.16, (x, y), "#443D52", CREAM, radius=0.13)
        slots = VGroup()
        glyphs = VGroup()
        for dx, col, kind in ((-0.72, GOLD, "face"), (0.0, BLUE, "voice"), (0.72, GREEN, "posture")):
            cx = x + dx
            slot = box(0.62, 0.80, (cx, y), "#332E40", col, radius=0.08, stroke_width=2.6)
            slot.layout_ok = True
            slots.add(slot)
            if kind == "face":
                glyph = _mini_face_icon(cx, y, color=col, scale=0.76)
            elif kind == "voice":
                w_pts = [
                    pt(cx + 0.18 * u, y + 0.12 * np.cos(PI * u / 2) ** 2 * np.sin(2 * PI * u))
                    for u in np.linspace(-1, 1, 25)
                ]
                glyph = VMobject(stroke_color=col, stroke_width=2.6, fill_opacity=0).set_points_smoothly(w_pts)
                glyph.set_cap_style(CapStyleType.ROUND)
            else:
                p_pts = [pt(cx - 0.18, y - 0.12), pt(cx - 0.14, y + 0.04), pt(cx, y + 0.10), pt(cx + 0.14, y + 0.04), pt(cx + 0.18, y - 0.12)]
                glyph = VMobject(stroke_color=col, stroke_width=2.6, fill_opacity=0).set_points_smoothly(p_pts)
                glyph.set_cap_style(CapStyleType.ROUND)
            glyph.layout_ok = True
            glyphs.add(glyph)
        return VGroup(outer, *slots, *glyphs).set_z_index(PROP)

    outer = box(2.28, 1.16, (x, y), "#443D52", CREAM, radius=0.13)
    slot = box(0.84, 0.84, (x, y), "#332E40", GOLD, radius=0.10, stroke_width=2.8)
    slot.layout_ok = True
    glyph = _mini_face_icon(x, y, color=GOLD, scale=1.0)
    return VGroup(outer, slot, glyph).set_z_index(PROP)


class S11Handoff(SpokenScene):
    def construct(self):
        self.camera.background_color = picture_bg_hex("p7.png")
        p7 = picture_cutout_wide_eyes()
        p1 = picture_cutout("p1.png")
        ctx = context_frame(lit=True)
        room_scene = purple_room_scene("indoor")
        eyes = wide_eyes_glow(p7, opacity=0.95)
        contour = posture_contour(p7, "p7", opacity=0.80)
        voice = calm_voice(x=RIGHT_X, y=1.15)
        mark = label("?", 1.65, 0.85, TEXT, size=45)
        ask = check_bubble()
        # Ensure room_scene (IMG_LAYER - 1 / -2) renders strictly behind character sprite p7 (IMG_LAYER).
        self.add(room_scene, p7, ctx, eyes, contour, voice, mark, ask, tag())

        # Return her face quickly to relaxed neutral expression as the four-clue recap begins.
        self.at("use face voice body")
        p_cur = crossfade_pic(self, p7, p1, FadeOut(eyes), run_time=0.14, fade_old=True)
        halo = face_halo(p_cur, GOLD, pose="p1")
        self.play(FadeIn(halo), run_time=0.50)

        # Gently highlight the carried calm blue voice wave instead of resetting/redrawing it.
        self.at("voice body and scene")
        self.play(
            Indicate(voice[1], color="#B9EEFA", scale_factor=1.08),
            Indicate(contour, color="#C9EEAF", scale_factor=1.03),
            run_time=0.92,
        )

        self.at("scene to form a guess")
        self.play(
            Transform(ctx, context_frame(lit=False)),
            FadeOut(halo),
            run_time=0.90,
        )

        self.at("clear words to check")
        self.play(
            FadeOut(mark),
            Indicate(ask.box, color="#71D9D8", scale_factor=1.04),
            run_time=1.05,
        )

        table = tabletop()
        self.at("now try it indoors", lead=0.55)
        # Finish fading out 'ask in clear words' and channel overlays cleanly before tabletop rises.
        self.play(
            FadeOut(voice), FadeOut(ask), FadeOut(contour), FadeOut(room_scene),
            run_time=0.45,
        )
        self.play(
            p_cur.animate.set_opacity(0.45),
            FadeIn(table, shift=UP * 0.44),
            run_time=0.65,
        )

        cards = paper_stack(4, -4.14, -0.92)
        card_label = label("four cue cards", -4.14, -1.98, CREAM, size=30, width=3.1)
        self.at("four acted cue cards")
        self.play(FadeIn(cards, shift=UP * 0.30), run_time=0.65)
        self.play(FadeIn(card_label), run_time=0.35)

        strip_box = box(2.16, 0.80, (0, -0.89), CREAM, "#AE8A65", radius=0.12)
        strip_rule = Line(pt(-0.68, -0.89), pt(0.68, -0.89), color="#967657", stroke_width=3.0)
        strip = VGroup(strip_box, strip_rule).set_z_index(PROP)
        strip_label = label("one plain sentence", 0, -1.98, CREAM, size=30, width=3.2)
        self.at("one plain sentence")
        self.play(FadeIn(strip, shift=UP * 0.30), run_time=0.60)
        self.play(FadeIn(strip_label), run_time=0.35)

        mini_folder = stiff_folder(center=pt(4.14, -0.89), width=1.52, height=1.06)
        folder_label = label("stiff folder", 4.14, -1.98, CREAM, size=30, width=3.1)
        self.at("a stiff folder")
        self.play(FadeIn(mini_folder, shift=UP * 0.30), run_time=0.65)
        self.play(FadeIn(folder_label), run_time=0.35)

        self.at("test each clue alone")
        single = label("each clue alone", -4.14, -1.98, CREAM, size=30, width=3.1)
        single_frame = trial_frame(-4.14, mode="single")
        self.play(
            Succession(FadeOut(cards, run_time=0.25), FadeIn(single_frame, run_time=0.45)),
            swap(card_label, single, run_time=0.70),
        )

        self.at("all three together")
        together = label("all three together", 0, -1.98, CREAM, size=30, width=3.2)
        three_frame = trial_frame(0, mode="three")
        self.play(
            Succession(FadeOut(strip, run_time=0.25), FadeIn(three_frame, run_time=0.45)),
            swap(strip_label, together, run_time=0.70),
        )

        self.at("one face in two scenes")
        two = fit_text(
            "one face in\ntwo scenes", max_w=2.9, size=28, min_size=26, color=PURPLE,
            weight=SEMIBOLD, max_lines=2, line_spacing=0.72,
        ).move_to(pt(4.14, -1.98)).align_to(single, UP).set_z_index(TEXT_LAYER)
        paired_frame = trial_frame(4.14, mode="paired")
        self.play(
            Succession(FadeOut(mini_folder, run_time=0.25), FadeIn(paired_frame, run_time=0.45)),
            swap(folder_label, two, run_time=0.70),
        )
        self.finish()


# ------------------------------------------------------------------ S12
class S12End(EndCard):
    LINE = "Faces, voices, posture, and context give clues, not mind-reading."
