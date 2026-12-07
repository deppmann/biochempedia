"""Four Theories of Emotion — finished editorial illustrations plus minimal vector overlays.

Color map follows the lesson's visual script: white for event and context, gold
for arousal, teal for appraisal, violet for feeling, and coral for expression,
on a plain dark-slate #29303C ground. All paths are schematic. The three
numerical readouts are the lesson's study means.
"""

import json
import sys
from pathlib import Path

# head_overlays lives in explainers/_pipeline (render.py runs with PYTHONPATH=_pipeline)
from head_overlays import brain_shape, body_brain_path

from bp_parts import *
from bp_style import EndCard, TitleCard


SLATE = "#29303C"
EVENT = WHITE
AROUSAL = GOLD
APPRAISAL = TEAL
APPRAISAL_TEXT = "#86EBEE"
FEELING = "#A888E0"
FEELING_LIGHT = "#F4EFFF"
EXPRESSION = RED
ARCH = "#343F58"
ARCH_LIGHT = "#526481"
CARD_INK = "#171E2C"

FILM_DIR = Path(__file__).resolve().parent
IMG_DIR = FILM_DIR / "img"
L = json.load(open(FILM_DIR / "redo/landmarks.json"))

# Scene-space layout anchors in the empty thirds (clear of every figure and safe margin).
HEADING_XY = (4.05, 3.22)
FEELING_XY = (3.55, 2.00)
APPRAISAL_XY = (-5.38, 2.28)
INJECTION_XY = (3.65, 0.10)

QUESTION = "Which pair tests warnings?"
GROUPS = ("Adrenaline, warned", "Adrenaline, unwarned", "Salt water")

GROUP_X = 0.0
RESULT_LEFT = -0.35
RESULT_RIGHT = 3.55
RESULT_CENTER = (RESULT_LEFT + RESULT_RIGHT) / 2.0
RESULT_Y = 0.33
RESULT_WIDTH = 3.52
RESULT_HEIGHT = 2.19
DATA_CENTER_SHIFT = RESULT_CENTER
CENTER_LEFT = RESULT_LEFT - DATA_CENTER_SHIFT
CENTER_RIGHT = RESULT_RIGHT - DATA_CENTER_SHIFT

# Normalized (left_u, top_v, scale, flip_x) placement for the three fallen books settled on the lowest landing.
_LOWER_BOOKS = (
    (0.032, 0.916, 0.78, False),
    (0.122, 0.892, 0.80, True),
    (0.194, 0.922, 0.76, False),
)
# Starting (left_u, top_v, scale, flip_x, start_angle_deg) on the upper step stack in p1.
_STACK_BOOKS = (
    (0.084, 0.772, 0.78, False, -10.0),
    (0.095, 0.718, 0.80, True, 14.0),
    (0.115, 0.648, 0.76, False, 26.0),
)
_LOWER_BOOKS_BOUNDS = (0.032, 0.892, 0.274, 0.984)

_PIC_ARRAY_CACHE = {}


def xy(x, y):
    return np.array([x, y, 0.0])


def picture(path):
    im = ImageMobject(path)
    im.scale_to_fit_width(config.frame_width)
    if im.height < config.frame_height:
        im.scale_to_fit_height(config.frame_height)
    return im


def _fit_frame(im):
    im.scale_to_fit_width(config.frame_width)
    if im.height < config.frame_height:
        im.scale_to_fit_height(config.frame_height)
    return im


def px(im, x, y):   # pixel (x, y) on the picture -> point in the scene
    H, W = im.pixel_array.shape[0], im.pixel_array.shape[1]
    return im.get_corner(UL) + RIGHT * (x / W) * im.width + DOWN * (y / H) * im.height


def _uv(im, u, v):
    """Scene-space point for normalized (u, v) coordinates on `im`."""
    return im.get_corner(UL) + RIGHT * u * im.width + DOWN * v * im.height


def lm(im, key, pose=None):
    """Scene-space point for a calibrated pixel landmark from redo/landmarks.json."""
    p = pose or getattr(im, "pose", "p2")
    return px(im, *L[p][key])


def im_scale(im):
    """Current scale factor of the picture relative to full-frame width."""
    return im.width / config.frame_width


def _facing_right(im):
    """True when the student faces viewer-right (p1, p2, p5); False when turned viewer-left (p3, p4)."""
    return lm(im, "forehead")[0] > lm(im, "ear")[0]


def heart_pt(im):
    """Calibrated upper-mid chest position for the active pose."""
    pose = getattr(im, "pose", "p2")
    return px(im, *L[pose]["heart"])


def brain_overlay(im, color=FEELING, opacity=0.28, stroke=3.0):
    """Translucent brain silhouette inside the upper cranium via head_overlays.brain_shape."""
    pose = getattr(im, "pose", "p2")
    return brain_shape(px, im, L[pose], color=color, opacity=opacity, stroke=stroke).set_z_index(4)


def brain_anchor(im):
    """Inner-cranium brain anchor (exact brain endpoint of head_overlays.body_brain_path, above/behind ear)."""
    pose = getattr(im, "pose", "p2")
    return body_brain_path(px, im, L[pose], "heart").get_start()


def brain_opacity_anims(brain, fill_op=0.28, factor=1.0):
    """Dim or restore a head_overlays.brain_shape without filling its open cortical fold arcs."""
    return [
        brain[0].animate.set_fill(opacity=fill_op * factor).set_stroke(opacity=factor),
        brain[1].animate.set_stroke(opacity=0.7 * factor),
    ]


def _dilate(mask, r=2):
    """Pure-numpy morphological box dilation of a 2D boolean mask."""
    out = mask.copy()
    h, w = mask.shape
    for dy in range(-r, r + 1):
        y0, y1 = max(0, dy), min(h, h + dy)
        sy0, sy1 = max(0, -dy), min(h, h - dy)
        for dx in range(-r, r + 1):
            x0, x1 = max(0, dx), min(w, w + dx)
            sx0, sx1 = max(0, -dx), min(w, w - dx)
            out[y0:y1, x0:x1] |= mask[sy0:sy1, sx0:sx1]
    return out


def _box_blur(img, r=2):
    """Pure-numpy separable box blur for soft floor contact shadows."""
    h, w = img.shape
    tmp = np.zeros((h, w), dtype=np.float32)
    for dx in range(-r, r + 1):
        x0, x1 = max(0, dx), min(w, w + dx)
        sx0, sx1 = max(0, -dx), min(w, w - dx)
        tmp[:, x0:x1] += img[:, sx0:sx1]
    tmp /= float(2 * r + 1)
    out = np.zeros((h, w), dtype=np.float32)
    for dy in range(-r, r + 1):
        y0, y1 = max(0, dy), min(h, h + dy)
        sy0, sy1 = max(0, -dy), min(h, h - dy)
        out[y0:y1, :] += tmp[sy0:sy1, :]
    return out / float(2 * r + 1)


def _resize_rgba(patch_rgb, patch_a, scale):
    """Pure-numpy resize for stamping a slightly smaller flat book."""
    bh, bw = patch_a.shape
    nh, nw = max(1, int(round(bh * scale))), max(1, int(round(bw * scale)))
    ys = np.clip(np.round(np.linspace(0, bh - 1, nh)).astype(int), 0, bh - 1)
    xs = np.clip(np.round(np.linspace(0, bw - 1, nw)).astype(int), 0, bw - 1)
    return patch_rgb[ys][:, xs], patch_a[ys][:, xs]


def _stamp_book(canvas, fg_protect, book_rgb, book_a, top_y, left_x):
    """Composite an extracted flat book with a soft floor contact shadow onto `canvas`."""
    H, W = canvas.shape[:2]
    bh, bw = book_a.shape
    y0, x0 = int(top_y), int(left_x)
    y1, x1 = min(H, y0 + bh), min(W, x0 + bw)
    cy0, cx0 = max(0, y0), max(0, x0)
    if cy0 >= y1 or cx0 >= x1:
        return
    by0, bx0 = cy0 - y0, cx0 - x0
    by1, bx1 = by0 + (y1 - cy0), bx0 + (x1 - cx0)

    sh_y0 = min(H, cy0 + 4)
    sh_y1 = min(H, y1 + 4)
    if sh_y0 < sh_y1:
        sby1 = min(bh, by0 + (sh_y1 - sh_y0))
        sh_y1 = sh_y0 + (sby1 - by0)
        if sh_y0 < sh_y1:
            sh_a = _box_blur(book_a[by0:sby1, bx0:bx1], r=3)
            sh_a = sh_a * (1.0 - fg_protect[sh_y0:sh_y1, cx0:x1])
            canvas[sh_y0:sh_y1, cx0:x1, :3] *= (1.0 - 0.28 * sh_a[:, :, None])

    a = book_a[by0:by1, bx0:bx1] * (1.0 - fg_protect[cy0:y1, cx0:x1])
    canvas[cy0:y1, cx0:x1, :3] = (
        canvas[cy0:y1, cx0:x1, :3] * (1.0 - a[:, :, None])
        + book_rgb[by0:by1, bx0:bx1] * a[:, :, None]
    )


def _get_book_sprite():
    """Extract and cache the flat illustrated textbook sprite (RGB, alpha) from raw p2.png."""
    if "_book_sprite" not in _PIC_ARRAY_CACHE:
        p2_arr = ImageMobject(str(IMG_DIR / "p2.png")).pixel_array
        H, W = p2_arr.shape[:2]
        u = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :]
        v = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
        rgb = p2_arr[:, :, :3].astype(np.float32)
        R, B = rgb[:, :, 0], rgb[:, :, 2]

        box1 = (u >= 0.055) & (u <= 0.171) & (v >= 0.750) & (v <= 0.858)
        b1_core = box1 & ((R - B) > 4.0) & (R > 95.0)
        b1_d2 = _dilate(b1_core, r=2)
        b1_outline = b1_d2 & (~b1_core) & (R < 95.0)
        b1_alpha = np.clip(b1_core.astype(np.float32) + 0.85 * b1_outline.astype(np.float32), 0.0, 1.0)
        ys, xs = np.where(b1_alpha > 0.05)
        y0, y1 = int(ys.min()), int(ys.max()) + 1
        x0, x1 = int(xs.min()), int(xs.max()) + 1
        _PIC_ARRAY_CACHE["_book_sprite"] = (rgb[y0:y1, x0:x1].copy(), b1_alpha[y0:y1, x0:x1].copy())
    return _PIC_ARRAY_CACHE["_book_sprite"]


def _get_clean_stairs():
    """Build and cache the continuous, empty descending staircase patch from p1.png and p2.png."""
    if "_clean_stairs" not in _PIC_ARRAY_CACHE:
        p1_arr = ImageMobject(str(IMG_DIR / "p1.png")).pixel_array
        p2_arr = ImageMobject(str(IMG_DIR / "p2.png")).pixel_array
        H, W = p2_arr.shape[:2]
        p2_rgb = p2_arr[:, :, :3].astype(np.float32)
        if p1_arr.shape[:2] != (H, W):
            _PIC_ARRAY_CACHE["_clean_stairs"] = p2_rgb
            return _PIC_ARRAY_CACHE["_clean_stairs"]

        p1_rgb = p1_arr[:, :, :3].astype(np.float32)
        u = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :]
        v = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]

        # Start from p2 (clean slate + handrail above v=0.755 and clean Step 4 right edge past u=0.275).
        stairs = p2_rgb.copy()

        # Copy clean stair sections from p1: left of stack (keeps handrail post base), right of stack on Step 3,
        # and the completely unobstructed lower stairs (v >= 0.832) with a soft horizontal feather at u=0.275.
        left_clean = (u <= 0.083) & (v >= 0.748)
        stairs[left_clean] = p1_rgb[left_clean]
        right_step3 = (u >= 0.186) & (u <= 0.275) & (v >= 0.785) & (v < 0.832)
        stairs[right_step3] = p1_rgb[right_step3]

        blend_x = np.clip((0.278 - u) / 0.010, 0.0, 1.0)
        lower_mask = (v >= 0.832).astype(np.float32) * blend_x
        stairs = stairs * (1.0 - lower_mask[:, :, None]) + p1_rgb * lower_mask[:, :, None]

        # Cleanly reconstruct the small upper-step footprint (u in [0.083, 0.188]) where the stack rested,
        # stopping above Step 3's crisp front lip so the step edge and riser stay completely intact.
        y_top = int(round(0.748 * H))
        x_l = int(round(0.083 * W))
        x_r = int(round(0.188 * W))
        xa = int(round(0.194 * W))
        xb = int(round(0.238 * W))

        def _find_back_edge(xc):
            for y in range(int(round(0.760 * H)), int(round(0.835 * H))):
                if p1_rgb[y, xc].mean() > 78.0:
                    return y
            return None

        ya = _find_back_edge(xa)
        yb = _find_back_edge(xb)
        if ya is None or yb is None or not (-0.05 <= (yb - ya) / float(max(1, xb - xa)) <= 0.35):
            ya = int(round(0.809 * H))
            yb = int(round(0.816 * H))
        slope = (yb - ya) / float(max(1, xb - xa))

        bg_col = np.median(
            p2_rgb[int(0.58 * H):int(0.66 * H), int(0.12 * W):int(0.18 * W)],
            axis=(0, 1),
        )
        top_col_r = p1_rgb[min(H - 1, ya + 3), xa]
        x_lp = int(round(0.062 * W))
        y_lp = int(round(ya + slope * (x_lp - xa)))
        cand_l = p1_rgb[int(np.clip(y_lp + 4, 0, H - 1)), x_lp]
        top_col_l = cand_l if cand_l.mean() > 88.0 else top_col_r

        for x in range(x_l, x_r):
            u_x = x / float(W)
            y_bot_x = int(round(min(0.836, 0.832 + max(0.0, 0.188 - u_x) * 0.20) * H))
            yb_i = int(round(ya + slope * (x - xa)))
            yb_i = max(y_top + 1, min(y_bot_x - 2, yb_i))
            tx = (x - x_l) / float(max(1, x_r - x_l))
            col_top = (1.0 - tx) * top_col_l + tx * top_col_r
            cand_bot = p1_rgb[y_bot_x, x]
            col_bot = cand_bot if cand_bot.mean() >= col_top.mean() * 0.85 else col_top * 0.96
            stairs[y_top:yb_i, x] = bg_col
            stairs[yb_i, x] = 0.45 * bg_col + 0.55 * col_top
            span = max(1, y_bot_x - (yb_i + 1))
            ty = np.linspace(0.0, 1.0, span, dtype=np.float32)[:, None]
            stairs[yb_i + 1:y_bot_x, x] = (1.0 - ty) * col_top[None, :] + ty * col_bot[None, :]

        _PIC_ARRAY_CACHE["_clean_stairs"] = stairs
    return _PIC_ARRAY_CACHE["_clean_stairs"]


def _compose_stairs_scene(student_arr, with_fallen_books=True, is_p1_body=False):
    """Keep the exact descending staircase continuous and optionally place the 3 fallen books on the lowest landing."""
    H, W = student_arr.shape[:2]
    stairs = _get_clean_stairs()
    if stairs.shape[:2] != (H, W):
        return student_arr.copy()

    u = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :]
    v = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]

    # Protect the student's hands, arms, and jeans from any staircase or book pixels.
    s_rgb = student_arr[:, :, :3].astype(np.float32)
    sR, sB = s_rgb[:, :, 0], s_rgb[:, :, 2]
    leg_start_u = 0.280 if is_p1_body else 0.295
    leg_warm = (u >= leg_start_u) & (u <= 0.420) & ((sR - sB) > 5.0) & (sR > 80.0)
    past_leg = _dilate(np.maximum.accumulate(leg_warm, axis=1), r=3)
    hand_warm = (u >= 0.250) & (v <= 0.820) & ((sR - sB) > 5.0) & (sR > 80.0)
    fg_protect = (past_leg | _dilate(hand_warm, r=3)).astype(np.float32)

    canvas = student_arr.astype(np.float32).copy()
    if is_p1_body:
        stair_region = ((u <= 0.245) & (v >= 0.560)) | ((u <= 0.310) & (v >= 0.795))
    else:
        stair_region = ((u <= 0.262) & (v >= 0.745)) | ((u <= 0.310) & (v >= 0.795))

    in_stairs = stair_region.astype(np.float32) * (1.0 - fg_protect)
    canvas[:, :, :3] = canvas[:, :, :3] * (1.0 - in_stairs[:, :, None]) + stairs * in_stairs[:, :, None]

    if with_fallen_books:
        b_rgb, b_a = _get_book_sprite()
        for left_u, top_v, sc, flip in _LOWER_BOOKS:
            br = b_rgb[:, ::-1].copy() if flip else b_rgb.copy()
            ba = b_a[:, ::-1].copy() if flip else b_a.copy()
            br_s, ba_s = _resize_rgba(br, ba, sc)
            _stamp_book(canvas, fg_protect, br_s, ba_s, int(round(top_v * H)), int(round(left_u * W)))

    return np.clip(np.round(canvas), 0, 255).astype(np.uint8)


def load_pic(name, ref_im=None):
    if name in ("p2", "p3", "p4"):
        if name not in _PIC_ARRAY_CACHE:
            raw = ImageMobject(str(IMG_DIR / f"{name}.png"))
            _PIC_ARRAY_CACHE[name] = _compose_stairs_scene(raw.pixel_array, with_fallen_books=True, is_p1_body=False)
        im = _fit_frame(ImageMobject(_PIC_ARRAY_CACHE[name]))
    else:
        im = picture(str(IMG_DIR / f"{name}.png"))
    if ref_im is not None:
        im.match_width(ref_im).move_to(ref_im.get_center())
    else:
        im.move_to(ORIGIN)
    im.pose = name
    im.set_z_index(-10)
    return im


def load_calm_pic(ref_im=None):
    """Relaxed p1 student pose on the continuous staircase with the fallen books resting on the lowest landing."""
    if "calm" not in _PIC_ARRAY_CACHE:
        p1 = ImageMobject(str(IMG_DIR / "p1.png"))
        _PIC_ARRAY_CACHE["calm"] = _compose_stairs_scene(p1.pixel_array, with_fallen_books=True, is_p1_body=True)
    im = _fit_frame(ImageMobject(_PIC_ARRAY_CACHE["calm"]))
    if ref_im is not None:
        im.match_width(ref_im).move_to(ref_im.get_center())
    else:
        im.move_to(ORIGIN)
    im.pose = "p1"
    im.set_z_index(-10)
    return im


def load_empty_stairs_pic(name="p1", ref_im=None):
    """Student pose on the exact continuous staircase with no books (used during the falling-books tumble)."""
    key = f"{name}_empty_stairs"
    if key not in _PIC_ARRAY_CACHE:
        raw = ImageMobject(str(IMG_DIR / f"{name}.png"))
        _PIC_ARRAY_CACHE[key] = _compose_stairs_scene(
            raw.pixel_array, with_fallen_books=False, is_p1_body=(name == "p1")
        )
    im = _fit_frame(ImageMobject(_PIC_ARRAY_CACHE[key]))
    if ref_im is not None:
        im.match_width(ref_im).move_to(ref_im.get_center())
    else:
        im.move_to(ORIGIN)
    im.pose = name
    im.set_z_index(-10)
    return im


def load_actor_cutout(ref_im=None):
    """Transparent-background RGBA cutout of the seated playful actor from p7 for smooth entry over p5."""
    if "actor_cutout" not in _PIC_ARRAY_CACHE:
        p7 = ImageMobject(str(IMG_DIR / "p7.png")).pixel_array
        H, W = p7.shape[:2]
        u = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :]
        rgb = p7[:, :, :3].astype(np.float32)
        bg = np.median(rgb[:, int(0.60 * W):int(0.90 * W)], axis=(0, 1))
        dist = np.abs(rgb - bg[None, None, :]).max(axis=-1)
        fg = (dist > 6.0) & (u <= 0.305)
        alpha = np.clip((dist - 4.0) / 10.0, 0.0, 1.0)
        alpha = np.where((u <= 0.305) & _dilate(fg, r=1), alpha, 0.0)
        solid = _dilate(fg, r=2) & (u <= 0.305)
        alpha = np.where(solid & (dist > 10.0), 1.0, alpha)
        rgba = np.zeros((H, W, 4), dtype=np.uint8)
        rgba[:, :, :3] = p7[:, :, :3]
        rgba[:, :, 3] = np.clip(np.round(alpha * 255.0), 0, 255).astype(np.uint8)
        _PIC_ARRAY_CACHE["actor_cutout"] = rgba
    im = _fit_frame(ImageMobject(_PIC_ARRAY_CACHE["actor_cutout"]))
    if ref_im is not None:
        im.match_width(ref_im).move_to(ref_im.get_center())
    else:
        im.move_to(ORIGIN)
    im.pose = "p7"
    im.set_z_index(-9)
    return im


def _book_tumble_anim(mob, start_c, end_c, start_ang, hop_y, run_time):
    """Rigid parabolic tumble of an RGBA book sprite from the upper step down to its lowest landing spot."""
    state = {"pos": start_c.copy(), "ang": start_ang}

    def _step(m, alpha):
        pos = (1.0 - alpha) * start_c + alpha * end_c + UP * (hop_y * 4.0 * alpha * (1.0 - alpha))
        ang = start_ang * (1.0 - alpha)
        m.rotate(ang - state["ang"], about_point=state["pos"])
        m.shift(pos - state["pos"])
        state["pos"] = pos
        state["ang"] = ang

    return UpdateFromAlphaFunc(mob, _step, run_time=run_time, rate_func=rush_into)


def animate_books_crash(scene, im, target_pose="p2", fall_time=0.30, flash_time=0.36):
    """Keep the staircase continuous while tumbling all three books down onto the lowest landing."""
    empty_im = load_empty_stairs_pic(im.pose, ref_im=im)
    b_rgb, b_a = _get_book_sprite()
    H_full, W_full = empty_im.pixel_array.shape[:2]
    s = im_scale(empty_im)

    sprites = []
    anims = []
    hops = (0.12 * s, 0.22 * s, 0.30 * s)
    for (su, sv, sc, flip, ang_deg), (eu, ev, _, _), hop_y in zip(_STACK_BOOKS, _LOWER_BOOKS, hops):
        br = b_rgb[:, ::-1].copy() if flip else b_rgb.copy()
        ba = b_a[:, ::-1].copy() if flip else b_a.copy()
        br_s, ba_s = _resize_rgba(br, ba, sc)
        rgba = np.zeros((ba_s.shape[0], ba_s.shape[1], 4), dtype=np.uint8)
        rgba[:, :, :3] = np.clip(np.round(br_s), 0, 255).astype(np.uint8)
        rgba[:, :, 3] = np.clip(np.round(ba_s * 255.0), 0, 255).astype(np.uint8)
        mob = ImageMobject(rgba)
        mob.set_width((ba_s.shape[1] / float(W_full)) * empty_im.width)
        half_u = ba_s.shape[1] / (2.0 * W_full)
        half_v = ba_s.shape[0] / (2.0 * H_full)
        start_c = _uv(empty_im, su + half_u, sv + half_v)
        end_c = _uv(empty_im, eu + half_u, ev + half_v)
        start_ang = ang_deg * DEGREES
        mob.move_to(start_c)
        if start_ang:
            mob.rotate(start_ang, about_point=start_c)
        mob.set_z_index(-5)
        sprites.append(mob)
        anims.append(_book_tumble_anim(mob, start_c, end_c, start_ang, hop_y, fall_time))

    scene.remove(im)
    scene.add(empty_im, *sprites)
    scene.play(*anims)

    if target_pose == "calm":
        landed_im = load_calm_pic(ref_im=empty_im)
    else:
        landed_im = load_pic(target_pose, ref_im=empty_im)
    scene.remove(empty_im, *sprites)
    scene.add(landed_im)
    scene.play(ShowPassingFlash(impact_flash(landed_im), time_width=0.85), run_time=flash_time)
    return landed_im


def add_actor_idle(im, breath_period=3.6, sway_period=7.2, breath_amp=0.010, sway_amp=0.018, tilt_amp=0.0):
    """Gentle continuous breathing and weight shift on the seated actor (p7) so she never freezes."""
    pivot = px(im, *L["p7"]["idle_pivot"])
    state = {"t": 0.0, "s": 1.0, "dx": 0.0, "dy": 0.0, "ang": 0.0}

    def _idle(mob, dt):
        state["t"] += dt
        t = state["t"]
        breath = 0.5 * (1.0 - np.cos(2.0 * PI * t / breath_period))
        sway = np.sin(2.0 * PI * t / sway_period)
        s = 1.0 + breath_amp * breath
        dx = sway_amp * sway
        dy = 0.014 * breath
        ang = tilt_amp * np.sin(PI * t / sway_period) if tilt_amp else 0.0
        mob.shift(xy(-state["dx"], -state["dy"]))
        mob.scale(s / state["s"], about_point=pivot)
        if tilt_amp:
            mob.rotate(ang - state["ang"], about_point=pivot)
        mob.shift(xy(dx, dy))
        state["s"] = s
        state["dx"] = dx
        state["dy"] = dy
        state["ang"] = ang

    im.add_updater(_idle)
    return im


def cut_pic(scene, old_im, new_name):
    """Clean cut to a new pose at the exact same size and position (no ghost frames)."""
    new_im = load_pic(new_name, ref_im=old_im)
    scene.remove(old_im)
    scene.add(new_im)
    return new_im


def cut_calm_pic(scene, old_im):
    """Clean cut to the relaxed student pose with fallen books on the lowest landing."""
    new_im = load_calm_pic(ref_im=old_im)
    scene.remove(old_im)
    scene.add(new_im)
    return new_im


def crossfade_pic(scene, old_im, new_name, run_time=0.12, extra=()):
    """Crisp pose swap (no ghosted double-exposure blend) while playing any companion animations."""
    new_im = cut_pic(scene, old_im, new_name)
    if extra:
        scene.play(*extra)
    return new_im


def slab(width, height, x, y, color, radius=0.0):
    if radius:
        shape = RoundedRectangle(width=width, height=height, corner_radius=radius)
    else:
        shape = Rectangle(width=width, height=height)
    return shape.set_stroke(width=0).set_fill(color, 1).move_to(xy(x, y))


def heart_shape(size=0.62, color=AROUSAL):
    shape = VMobject(stroke_width=0, fill_color=color, fill_opacity=1)
    shape.start_new_path(xy(0, -0.54))
    shape.add_cubic_bezier_curve_to(xy(-0.16, -0.39), xy(-0.65, -0.09), xy(-0.65, 0.24))
    shape.add_cubic_bezier_curve_to(xy(-0.65, 0.57), xy(-0.22, 0.70), xy(0, 0.37))
    shape.add_cubic_bezier_curve_to(xy(0.22, 0.70), xy(0.65, 0.57), xy(0.65, 0.24))
    shape.add_cubic_bezier_curve_to(xy(0.65, -0.09), xy(0.16, -0.39), xy(0, -0.54))
    return shape.set_width(size)


def heart_glow(center, size=0.64):
    """Layered gold anatomical heart glow anchored on the upper-mid chest."""
    outer = Circle(radius=size * 0.92, stroke_width=0, fill_color=AROUSAL, fill_opacity=0.14)
    mid = Circle(radius=size * 0.64, stroke_width=0, fill_color=AROUSAL, fill_opacity=0.28)
    core = heart_shape(size=size, color=AROUSAL)
    spark = heart_shape(size=size * 0.44, color="#FFF3BA").set_fill(opacity=0.45).shift(UP * size * 0.05)
    return VGroup(outer, mid, core, spark).move_to(center).set_z_index(4)


def calm_heart(center, size=0.48):
    """Subtle, clearly readable baseline heart (no bright arousal halo) for calm or resting beats."""
    shell = heart_shape(size=size, color=AROUSAL)
    shell.set_fill(AROUSAL, opacity=0.36)
    shell.set_stroke("#FFF2BD", width=3.4, opacity=0.95)
    return shell.move_to(center).set_z_index(4)


def card_heart(x, y, size=0.36):
    """Crisp small gold heart icon for the study-group cards and score plates."""
    return heart_shape(size=size, color=AROUSAL).move_to(xy(x, y)).set_z_index(5)


def beats(icon, seconds, count, amplitude=0.24):
    """Smooth rhythmic heartbeat contraction and release about the heart's center."""
    base = icon.copy()

    def contract(mob, alpha):
        strength = np.sin(PI * ((count * alpha) % 1.0)) ** 1.6
        expanded = base.copy().scale(1.0 + amplitude * strength)
        color = interpolate_color(ManimColor(AROUSAL), ManimColor("#FFF0A8"), 0.55 * strength)
        if len(expanded) >= 3:
            expanded[2].set_fill(color)
        else:
            expanded.set_fill(color)
        mob.become(expanded)

    return UpdateFromAlphaFunc(icon, contract, run_time=seconds, rate_func=linear)


def heart_halo_pulse(center, seconds, count):
    """Breathing gold glow behind a small card heart, starting and ending at zero opacity."""
    halo = Circle(radius=0.20, stroke_width=0, fill_color=AROUSAL, fill_opacity=0.0).move_to(center).set_z_index(4)

    def _pulse(mob, alpha):
        strength = np.sin(PI * ((count * alpha) % 1.0)) ** 1.6
        mob.become(
            Circle(
                radius=0.20 + 0.16 * strength,
                stroke_width=0,
                fill_color=AROUSAL,
                fill_opacity=0.26 * strength,
            ).move_to(center).set_z_index(4)
        )

    return halo, UpdateFromAlphaFunc(halo, _pulse, run_time=seconds, rate_func=linear)


def tipping_arcs(im):
    """Subtle white motion arcs hinting at the tipping top textbook on p1."""
    t_pt = px(im, *L["p1"]["tipping_book_top"])
    s = im_scale(im)
    a1 = CubicBezier(
        t_pt + xy(-0.42, 0.24) * s,
        t_pt + xy(-0.18, 0.36) * s,
        t_pt + xy(0.10, 0.30) * s,
        t_pt + xy(0.28, 0.12) * s,
        color=EVENT, stroke_width=3.5, stroke_opacity=0.85,
    )
    a2 = CubicBezier(
        t_pt + xy(-0.32, 0.42) * s,
        t_pt + xy(-0.08, 0.54) * s,
        t_pt + xy(0.20, 0.46) * s,
        t_pt + xy(0.40, 0.24) * s,
        color=EVENT, stroke_width=2.6, stroke_opacity=0.60,
    )
    return VGroup(a1, a2).set_z_index(4)


def impact_flash(im):
    """Brief white radial impact burst over the scattered books on the lowest landing."""
    u0, v0, u1, v1 = _LOWER_BOOKS_BOUNDS
    origin = _uv(im, 0.5 * (u0 + u1), 0.5 * (v0 + v1) - 0.012)
    s = im_scale(im)
    dirs = (
        np.array([-0.85, 0.52, 0.0]),
        np.array([-0.42, 0.90, 0.0]),
        np.array([0.12, 0.98, 0.0]),
        np.array([0.65, 0.75, 0.0]),
        np.array([0.92, 0.26, 0.0]),
    )
    rays = VGroup(*(
        Line(origin + 0.26 * s * d, origin + 0.78 * s * d, color=EVENT, stroke_width=4.0)
        for d in dirs
    ))
    ring = Circle(radius=0.48 * s, color=EVENT, stroke_width=3.5, stroke_opacity=0.85).move_to(origin)
    return VGroup(rays, ring).set_z_index(5)


def _coral_stroke(curve, width=5.5):
    """Crisp coral accent stroke paired with a soft coral glow halo."""
    glow = curve.copy().set_stroke(color=EXPRESSION, width=width * 2.4, opacity=0.34)
    core = curve.set_stroke(color=EXPRESSION, width=width, opacity=0.98)
    return VGroup(glow, core)


def shoulder_arcs(im):
    """Brief glowing coral tension arcs tracing the raised shoulders on p2 from landmarks.json."""
    sr = lm(im, "shoulder_right")
    sr_out = lm(im, "shoulder_right_outer")
    sl = lm(im, "shoulder_left")
    sl_out = lm(im, "shoulder_left_outer")
    nm_bot = lm(im, "neck_midline_bottom")
    s = im_scale(im)
    left = _coral_stroke(
        CubicBezier(
            sr_out + xy(-0.08, -0.10) * s,
            sr_out + xy(-0.04, 0.34) * s,
            sr + xy(-0.02, 0.12) * s,
            0.72 * sr + 0.28 * nm_bot + UP * 0.08 * s,
        ),
        width=5.8,
    )
    right = _coral_stroke(
        CubicBezier(
            0.72 * sl + 0.28 * nm_bot + UP * 0.08 * s,
            sl + xy(0.04, 0.12) * s,
            sl_out + xy(0.06, 0.24) * s,
            sl_out + xy(0.08, -0.14) * s,
        ),
        width=5.8,
    )
    ticks = VGroup(
        _coral_stroke(Line(sr + xy(-0.24, 0.18) * s, sr + xy(-0.34, 0.36) * s), width=4.2),
        _coral_stroke(Line(sr + xy(0.02, 0.20) * s, sr + xy(0.00, 0.40) * s), width=4.2),
        _coral_stroke(Line(sl + xy(0.18, 0.16) * s, sl + xy(0.30, 0.34) * s), width=4.2),
        _coral_stroke(Line(sl + xy(-0.04, 0.18) * s, sl + xy(-0.02, 0.38) * s), width=4.2),
    )
    return VGroup(left, right, ticks).set_z_index(6)


def eye_arcs(im):
    """Brief glowing coral accent arcs framing the raised brows and wide eyes on p2 from landmarks.json."""
    br = lm(im, "brow_right")
    bl = lm(im, "brow_left")
    er = lm(im, "eye_right")
    el = lm(im, "eye_left")
    s = im_scale(im)
    left_brow = _coral_stroke(
        CubicBezier(
            br + xy(-0.17, 0.02) * s,
            br + xy(-0.06, 0.13) * s,
            br + xy(0.06, 0.13) * s,
            br + xy(0.17, 0.03) * s,
        ),
        width=4.6,
    )
    right_brow = _coral_stroke(
        CubicBezier(
            bl + xy(-0.16, 0.03) * s,
            bl + xy(-0.05, 0.13) * s,
            bl + xy(0.06, 0.13) * s,
            bl + xy(0.16, 0.02) * s,
        ),
        width=4.6,
    )
    left_lid = _coral_stroke(
        CubicBezier(
            er + xy(-0.14, 0.06) * s,
            er + xy(-0.05, 0.13) * s,
            er + xy(0.05, 0.13) * s,
            er + xy(0.14, 0.06) * s,
        ),
        width=3.8,
    )
    right_lid = _coral_stroke(
        CubicBezier(
            el + xy(-0.13, 0.06) * s,
            el + xy(-0.05, 0.13) * s,
            el + xy(0.05, 0.13) * s,
            el + xy(0.13, 0.06) * s,
        ),
        width=3.8,
    )
    return VGroup(left_brow, right_brow, left_lid, right_lid).set_z_index(6)


def brain_core(im):
    """High-contrast white subcortical hub dot centered inside the cranium at the brain-path origin."""
    pt = brain_anchor(im)
    s = im_scale(im)
    halo = Circle(radius=0.22 * s, stroke_width=0, fill_color=EVENT, fill_opacity=0.28).move_to(pt)
    casing = Circle(radius=0.14 * s, stroke_width=0, fill_color=CARD_INK, fill_opacity=0.60).move_to(pt)
    core = Dot(pt, radius=0.105 * s, color=EVENT)
    return VGroup(halo, casing, core).set_z_index(7)


def books_bracket(im, tipping=False):
    """Teal attention bracket framing either the tipping stack (p1) or the fallen books on the lowest landing."""
    s = im_scale(im)
    if tipping:
        p_ul = lm(im, "books_top_left")
        p_dr = lm(im, "books_bottom_right")
        pad_x = 0.14 * s
        pad_y = 0.10 * s
    else:
        u0, v0, u1, v1 = _LOWER_BOOKS_BOUNDS
        p_ul = _uv(im, u0, v0)
        p_dr = _uv(im, u1, min(0.990, v1))
        pad_x = 0.10 * s
        pad_y = 0.05 * s
    w = (p_dr[0] - p_ul[0]) + 2.0 * pad_x
    h = (p_ul[1] - p_dr[1]) + 2.0 * pad_y
    center = 0.5 * (p_ul + p_dr)
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.14 * s,
        stroke_color=APPRAISAL, stroke_width=4.0,
        fill_color=APPRAISAL, fill_opacity=0.18,
    ).move_to(center).set_z_index(4)


def gaze_line(im):
    """Dashed teal gaze line from the turned eyes down-left to the fallen books on the lowest landing."""
    s = im_scale(im)
    u0, v0, u1, _ = _LOWER_BOOKS_BOUNDS
    target = _uv(im, 0.5 * (u0 + u1), v0) + UP * 0.06 * s
    return DashedLine(
        lm(im, "gaze_origin"),
        target,
        color=APPRAISAL, stroke_width=3.6, dash_length=0.16,
    ).set_z_index(4)


def heading(text):
    t = fit_text(text, max_w=4.9, size=38, color=TEXT, font=TITLE_FONT)
    return t.move_to(xy(*HEADING_XY)).set_z_index(8)


def schematic():
    return scope_tag("Schematic", size=28, color=TEXT).set_z_index(8)


def darken_label(chip_mob, color=CARD_INK):
    chip_mob.box.set_fill(color, 1)
    return chip_mob


def emotion(word="Fear", pos=FEELING_XY):
    box_w = 2.08 if len(word) > 4 else 1.75
    chip_mob = boxed_label(word, FEELING, size=33, box=(box_w, 0.80), pad=0.18, stroke=3)
    return darken_label(chip_mob, "#332650").move_to(xy(*pos)).set_z_index(7)


def open_chip(chip_mob, seconds):
    return Succession(
        GrowFromCenter(chip_mob.box, run_time=0.65 * seconds),
        FadeIn(chip_mob.label, run_time=0.35 * seconds),
    )


def appraisal_chip(word):
    chip_mob = boxed_label(word, APPRAISAL, size=30, box=(2.46, 0.78), pad=0.16, stroke=3)
    chip_mob.label.set_color(APPRAISAL_TEXT)
    return darken_label(chip_mob, CARD_INK).move_to(xy(*APPRAISAL_XY)).set_z_index(7)


def _window(a, b):
    """Smooth ramp active over [a, b] within [0, 1]."""
    span = max(1e-6, b - a)
    return lambda t: smooth(float(np.clip((t - a) / span, 0.0, 1.0)))


def _arrow_polygon(tip_pt, direction, length=0.30, half_width=0.145, notch=0.07):
    """Crisp filled stealth arrowhead pointing along `direction`."""
    u = direction / np.linalg.norm(direction)
    perp = np.array([-u[1], u[0], 0.0])
    left_wing = tip_pt - u * length + perp * half_width
    inner = tip_pt - u * (length - notch)
    right_wing = tip_pt - u * length - perp * half_width
    return Polygon(tip_pt, left_wing, inner, right_wing)


def _curve_length(mob, samples=24):
    pts = [mob.point_from_proportion(i / samples) for i in range(samples + 1)]
    return sum(float(np.linalg.norm(pts[i + 1] - pts[i])) for i in range(samples))


def _decorate_route(core, color, arrow=True, width=5.2, opacity=0.95, mid_arrow=True):
    """Wrap a VMobject curve with subtle glow, dark casing, and unmistakable directional arrowheads."""
    core.set_stroke(color=color, width=width, opacity=opacity).set_fill(opacity=0)
    glow = core.copy().set_stroke(color=color, width=width * 2.5, opacity=opacity * 0.28)
    casing = core.copy().set_stroke(color=CARD_INK, width=width + 3.4, opacity=0.72)

    tips = []
    if arrow:
        if mid_arrow and _curve_length(core) >= 1.35:
            p_mid = core.point_from_proportion(0.52)
            d_mid = core.point_from_proportion(0.57) - core.point_from_proportion(0.47)
            if np.linalg.norm(d_mid) > 1e-5:
                u_mid = d_mid / np.linalg.norm(d_mid)
                mid_tip = _arrow_polygon(
                    p_mid + u_mid * 0.11, u_mid,
                    length=0.23, half_width=0.115, notch=0.06,
                )
                mid_tip.set_fill(color, opacity=1.0).set_stroke(CARD_INK, width=1.6, opacity=0.78)
                tips.append(("mid", mid_tip))

        p_end = core.point_from_proportion(1.0)
        p_prev = core.point_from_proportion(0.93)
        d_end = p_end - p_prev
        if np.linalg.norm(d_end) > 1e-5:
            u_end = d_end / np.linalg.norm(d_end)
            end_tip = _arrow_polygon(
                p_end + u_end * 0.06, u_end,
                length=0.30, half_width=0.145, notch=0.07,
            )
            end_tip.set_fill(color, opacity=1.0).set_stroke(CARD_INK, width=1.8, opacity=0.80)
            tips.append(("end", end_tip))

    g = VGroup(glow, casing, core)
    for _, tip_mob in tips:
        g.add(tip_mob)
    g.glow = glow
    g.casing = casing
    g.core = core
    g.route_width = width
    g.route_opacity = opacity
    g.tips = tips
    return g.set_z_index(5)


def smooth_route(points, color, arrow=True, width=5.2, opacity=0.95, mid_arrow=True):
    """High-contrast glowing schematic route with unmistakable directional arrowheads."""
    pts = [np.array(p, dtype=float) for p in points]
    core = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
    core.set_points_smoothly(pts)
    return _decorate_route(core, color, arrow=arrow, width=width, opacity=opacity, mid_arrow=mid_arrow)


def body_brain_route(im, end="heart", color=AROUSAL, width=5.4, reverse=False, arrow=True):
    """Body-brain signal path built exclusively with head_overlays.body_brain_path."""
    pose = getattr(im, "pose", "p2")
    core = body_brain_path(px, im, L[pose], end, color=color, width=width, reverse=reverse)
    return _decorate_route(core, color, arrow=arrow, width=width)


def _chip_left_pt(chip_mob=None, word="Fear"):
    """Left connection anchor for the right-third feeling chip."""
    if chip_mob is not None:
        return chip_mob.box.get_left() + LEFT * 0.14
    box_w = 2.08 if len(word) > 4 else 1.75
    return xy(FEELING_XY[0] - box_w / 2.0 - 0.14, FEELING_XY[1])


def brain_to_chip_route(im, chip_mob=None, word="Fear", from_edge=False, arrow=True, width=5.2, opacity=0.95):
    """Violet path from brain_shape (edge or inner anchor) to the right-third chip, clearing the forehead."""
    pose = getattr(im, "pose", "p2")
    b = brain_shape(px, im, L[pose])
    bc = b[0].get_center()
    bw, bh = b[0].width, b[0].height
    s = im_scale(im)
    target = _chip_left_pt(chip_mob, word=word)
    if _facing_right(im):
        ht = lm(im, "head_top")
        fh = lm(im, "forehead")
        crown_y = ht[1] - 0.08 * s
        clear_x = fh[0] + max(0.75 * bw, 0.72 * s)
        if from_edge:
            start = bc + RIGHT * (0.30 * bw) + UP * (0.40 * bh)
            pts = [
                start,
                np.array([bc[0] + 0.72 * bw, crown_y, 0.0]),
                np.array([clear_x, crown_y - 0.14 * s, 0.0]),
                np.array([0.45 * clear_x + 0.55 * target[0], 0.45 * crown_y + 0.55 * target[1] + 0.18, 0.0]),
                target,
            ]
        else:
            start = brain_anchor(im)
            pts = [
                start,
                bc + RIGHT * (0.12 * bw) + UP * (0.34 * bh),
                np.array([bc[0] + 0.70 * bw, crown_y, 0.0]),
                np.array([clear_x, crown_y - 0.14 * s, 0.0]),
                target,
            ]
    else:
        start = (bc + RIGHT * (0.50 * bw)) if from_edge else brain_anchor(im)
        exit_pt = bc + RIGHT * (0.54 * bw) + UP * (0.04 * bh)
        mid_x = 0.45 * exit_pt[0] + 0.55 * target[0]
        if from_edge:
            pts = [
                start,
                np.array([exit_pt[0] + 0.70 * s, exit_pt[1] - 0.06, 0.0]),
                np.array([mid_x, 0.55 * exit_pt[1] + 0.45 * target[1], 0.0]),
                target,
            ]
        else:
            pts = [
                start,
                exit_pt,
                np.array([mid_x, 0.50 * exit_pt[1] + 0.50 * target[1] + 0.08, 0.0]),
                target,
            ]
    return smooth_route(pts, FEELING, arrow=arrow, width=width, opacity=opacity)


def appraisal_cue_route(im):
    """Teal appraisal path from the left chip to the inner cranium anchor, entering clear of brow and forehead."""
    pose = getattr(im, "pose", "p4")
    b = brain_shape(px, im, L[pose])
    bc = b[0].get_center()
    bw, bh = b[0].width, b[0].height
    s = im_scale(im)
    anchor = brain_anchor(im)
    cue_start = xy(APPRAISAL_XY[0] + 1.32, APPRAISAL_XY[1] + 0.20)
    if _facing_right(im):
        # Back of skull is on viewer-left: enter directly into the skull outline behind the face.
        entry = bc - RIGHT * (0.50 * bw)
        cue_pts = [
            cue_start,
            np.array([0.62 * cue_start[0] + 0.38 * entry[0], 0.55 * cue_start[1] + 0.45 * entry[1] + 0.24 * s, 0.0]),
            entry,
            anchor,
        ]
    else:
        # Facing left: arch from above the hairline over the crown and drop down into the cranium.
        ht = lm(im, "head_top")
        fh = lm(im, "forehead")
        top_y = ht[1] + 0.04 * s
        left_clear_x = fh[0] - max(0.75 * bw, 0.72 * s)
        cue_pts = [
            cue_start,
            np.array([left_clear_x, top_y - 0.08 * s, 0.0]),
            np.array([ht[0] + 0.14 * bw, top_y, 0.0]),
            bc + RIGHT * (0.10 * bw) + UP * (0.34 * bh),
            anchor,
        ]
    return smooth_route(cue_pts, APPRAISAL, width=5.2)


def draw_route(route, run_time=0.60):
    """Reveal each pathway continuously from its origin outward, adding directional tips as it travels."""
    if hasattr(route, "core"):
        anims = [
            Create(route.glow, run_time=run_time, rate_func=_window(0.0, 0.86)),
            Create(route.casing, run_time=run_time, rate_func=_window(0.0, 0.86)),
            Create(route.core, run_time=run_time, rate_func=_window(0.0, 0.86)),
        ]
        for kind, tip in route.tips:
            if kind == "mid":
                anims.append(FadeIn(tip, scale=0.75, run_time=run_time, rate_func=_window(0.42, 0.62)))
            else:
                anims.append(FadeIn(tip, scale=0.75, run_time=run_time, rate_func=_window(0.78, 1.00)))
        return AnimationGroup(*anims, lag_ratio=0.0, run_time=run_time)
    return AnimationGroup(*(Create(part) for part in route), lag_ratio=0.0, run_time=run_time)


def route_emphasis_anims(route, level=1.0):
    """Adjust stroke/tip emphasis on a route safely without filling open curves."""
    w = route.route_width
    op = route.route_opacity
    boost = 1.24 if level > 1.0 else 1.0
    anims = [
        route.glow.animate.set_stroke(opacity=min(0.48, op * 0.28 * level), width=w * 2.5 * boost),
        route.casing.animate.set_stroke(opacity=min(0.85, 0.72 * level), width=(w + 3.4) * boost),
        route.core.animate.set_stroke(opacity=min(1.0, op * level), width=w * boost),
    ]
    for _, tip in route.tips:
        anims.append(
            tip.animate.set_fill(opacity=min(1.0, level)).set_stroke(opacity=min(0.85, 0.80 * level))
        )
    return anims


def glow_opacity_anims(group, base_opacities, factor=1.0):
    """Scale multi-layer glow fill opacities while preserving each layer's relative translucency."""
    return [mob.animate.set_fill(opacity=op * factor) for mob, op in zip(group, base_opacities)]


def chip_opacity_anims(chip_mob, factor=1.0):
    """Adjust opacity of a boxed_label chip without disturbing other styling."""
    return [
        chip_mob.box.animate.set_fill(opacity=factor).set_stroke(opacity=factor),
        chip_mob.label.animate.set_fill(opacity=factor),
    ]


def send_pulse(scene, route, seconds=1.10, color=AROUSAL, scale=0.95, during=()):
    """Send one luminous comet pulse smoothly along a route's core curve."""
    core = getattr(route, "core", route[1])
    progress = ValueTracker(0.0)

    def comet():
        f = progress.get_value()
        g = VGroup()
        for i in range(5, -1, -1):
            u = float(np.clip(f * 1.16 - i * 0.028, 0.0, 1.0))
            env = min(1.0, u * 18.0, (1.0 - u) * 18.0)
            if env <= 0.01:
                continue
            pos = core.point_from_proportion(u)
            r = max(0.02, (0.12 - i * 0.013) * scale)
            g.add(Dot(pos, radius=r, color=color, fill_opacity=env * (0.90 - i * 0.12), stroke_width=0))
        u0 = float(np.clip(f * 1.16, 0.0, 1.0))
        env0 = min(1.0, u0 * 18.0, (1.0 - u0) * 18.0)
        if env0 > 0.01:
            pos0 = core.point_from_proportion(u0)
            g.add(Dot(pos0, radius=0.21 * scale, color=color, fill_opacity=0.24 * env0, stroke_width=0))
            g.add(Dot(pos0, radius=0.052 * scale, color=EVENT, fill_opacity=0.92 * env0, stroke_width=0))
        return g.set_z_index(7)

    packet = always_redraw(comet)
    scene.add(packet)
    scene.play(progress.animate.set_value(1.0), *during, run_time=seconds, rate_func=linear)
    scene.remove(packet)


def body_feedback_routes(im):
    """James-Lange: gold body_brain_path heart -> cranium anchor, plus violet anchor -> right-third Fear."""
    up = body_brain_route(im, end="heart", color=AROUSAL, width=5.4, reverse=True)
    to_chip = brain_to_chip_route(im, word="Fear", from_edge=False, arrow=True, width=5.2)
    return up, to_chip


def parallel_routes(im):
    """Cannon-Bard: simultaneous fork from deep cranium anchor up to Fear and down body_brain_path to heart."""
    up = brain_to_chip_route(im, word="Fear", from_edge=False, arrow=True, width=5.2)
    down = body_brain_route(im, end="heart", color=AROUSAL, width=5.8, reverse=False)
    return up, down


def appraisal_routes(im, include_down=True):
    """Cognitive appraisal: teal cue -> cranium anchor, then violet -> Fear/Calm and gold body_brain_path -> heart."""
    cue = appraisal_cue_route(im)
    up = brain_to_chip_route(im, word="Fear" if include_down else "Calm", from_edge=False, arrow=True, width=5.2)
    if not include_down:
        return cue, up, None
    down = body_brain_route(im, end="heart", color=AROUSAL, width=5.4, reverse=False)
    return cue, up, down


def paired_routes(im):
    """Two-factor: gold body_brain_path + teal hairline-clearing Danger arrow converge inside cranium -> Fear."""
    gold = body_brain_route(im, end="heart", color=AROUSAL, width=5.4, reverse=True)
    teal = appraisal_cue_route(im)
    j_pt = brain_anchor(im)
    s = im_scale(im)
    dot = VGroup(
        Circle(radius=0.14 * s, stroke_width=0, fill_color=CARD_INK, fill_opacity=0.65).move_to(j_pt),
        Dot(j_pt, radius=0.11 * s, color=FEELING),
    ).set_z_index(7)
    joined = brain_to_chip_route(im, word="Fear", from_edge=False, arrow=True, width=5.2)
    return gold, teal, dot, joined


def injection_card():
    """Minimal white syringe icon and Adrenaline chip in the empty right third."""
    cx, cy = INJECTION_XY
    icon = VGroup(
        RoundedRectangle(width=0.92, height=0.26, corner_radius=0.04, stroke_width=3,
                         stroke_color=EVENT).shift(LEFT * 0.05),
        Line(xy(-0.51, 0), xy(-0.88, 0), color=EVENT, stroke_width=3),
        Line(xy(-0.88, -0.20), xy(-0.88, 0.20), color=EVENT, stroke_width=3),
        Line(xy(0.41, 0), xy(0.90, 0), color=EVENT, stroke_width=2),
    ).rotate(PI / 8).move_to(xy(cx, cy + 0.88))
    card = darken_label(boxed_label("Adrenaline", EVENT, size=34, box=(3.05, 0.78), pad=0.19))
    card.move_to(xy(cx, cy))
    return VGroup(icon, card).set_z_index(6)


def group_chip(index, x=GROUP_X):
    y = 1.52 - 1.43 * index
    tile = darken_label(
        boxed_label(GROUPS[index], EVENT, size=30, box=(4.80, 1.20), pad=0.19, stroke=2.5, min_size=28),
        ARCH,
    )
    tile.move_to(xy(x, y))
    if index < 2:
        tile.label.shift(UP * 0.18)
        tile.add(card_heart(x, y - 0.29, 0.35))
    return tile.set_z_index(5)


def prediction(x=GROUP_X):
    card = question_card(QUESTION, y=-3.05, size=36, color=EVENT)
    card.question.set_x(x)
    plate = slab(7.43, 0.84, x, -3.05, ARCH, 0.16)
    return VGroup(plate, card.question).set_z_index(6)


def score_plate(x, color=ARCH, width=RESULT_WIDTH):
    return slab(width, RESULT_HEIGHT, x, RESULT_Y, color, 0.22).set_z_index(3)


def score_header(word, x):
    lines = VGroup(*(T(line, 31, EVENT) for line in word.splitlines())).arrange(DOWN, buff=0.09)
    return lines.move_to(xy(x, 0.87)).set_z_index(5)


def score_value(value, x):
    return M(value, size=52, color=EVENT).move_to(xy(x, -0.23)).set_z_index(5)


def score_border(x, color=EVENT):
    return RoundedRectangle(
        width=RESULT_WIDTH, height=RESULT_HEIGHT, corner_radius=0.22,
        stroke_width=3, stroke_color=color,
    ).move_to(xy(x, RESULT_Y)).set_z_index(4)


def score_formula(center_x=RESULT_CENTER):
    """Place all four formula terms on a single shared typographic baseline."""
    start = T("Score =", 33, EVENT)
    happiness = T("Happiness", 33, EVENT)
    minus = T("−", 33, EVENT)
    irritation = T("Irritation", 33, EVENT)
    terms = VGroup(start, happiness, minus, irritation)
    terms.arrange(RIGHT, buff=0.20)
    ref_s = T("HS", 33, EVENT)
    ref_m = T("H−", 33, EVENT)
    base_y = start[0].get_bottom()[1] - (ref_s[1].get_bottom()[1] - ref_s[0].get_bottom()[1])
    happiness.shift(UP * (base_y - happiness[0].get_bottom()[1]))
    irritation.shift(UP * (base_y - irritation[0].get_bottom()[1]))
    minus.set_y(base_y + (ref_m[-1].get_center()[1] - ref_m[0].get_bottom()[1]))
    return terms.move_to(xy(center_x, 2.43)).set_z_index(5)


def comparison_bracket(text, left_x=RESULT_LEFT, right_x=RESULT_RIGHT):
    center_x = (left_x + right_x) / 2.0
    bracket = VMobject(stroke_color=EVENT, stroke_width=3).set_points_as_corners([
        xy(left_x, -0.99), xy(left_x, -1.20),
        xy(right_x, -1.20), xy(right_x, -0.99),
    ]).set_z_index(5)
    label = T(text, 31, EVENT).move_to(xy(center_x, -1.70)).set_z_index(5)
    return bracket, label


class S00Crash(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = load_pic("p1")
        self.add(im)

        zoom = 1.08
        pivot = xy(-1.35, -0.35)
        tips = tipping_arcs(im)

        self.at("falling books", lead=0.35)
        self.play(
            FadeIn(tips, run_time=0.45),
            im.animate(run_time=2.05, rate_func=smooth).scale(zoom, about_point=pivot),
            tips.animate(run_time=2.05, rate_func=smooth).scale(zoom, about_point=pivot),
        )

        # Books tumble down the continuous stairs to the lowest landing and trigger an immediate startle (p2).
        self.at("a crash behind", lead=0.15)
        self.play(FadeOut(tips, run_time=0.08))
        im = animate_books_crash(self, im, target_pose="p2", fall_time=0.30, flash_time=0.36)

        pulse_icon = heart_glow(heart_pt(im), size=0.64 * im_scale(im))
        self.at("your heart pounding", lead=0.30)
        self.play(FadeIn(pulse_icon, scale=0.82), run_time=0.30)
        self.play(beats(pulse_icon, 1.15, 2))

        self.at("your shoulders tense", lead=0.15)
        sh = shoulder_arcs(im)
        self.play(Create(sh, run_time=0.42), beats(pulse_icon, 0.95, 2))

        eyes = eye_arcs(im)
        self.at("your eyes widen", lead=0.15)
        self.play(Create(eyes, run_time=0.38), beats(pulse_icon, 1.05, 2))
        self.play(FadeOut(sh), FadeOut(eyes), run_time=0.28)

        self.at("you turn and see", lead=0.20)
        im = cut_pic(self, im, "p3")
        pulse_icon.move_to(heart_pt(im))

        self.at("books on the floor", lead=0.15)
        self.play(
            im.animate.scale(1.0 / zoom, about_point=pivot),
            pulse_icon.animate.scale(1.0 / zoom, about_point=pivot),
            run_time=1.05,
            rate_func=smooth,
        )

        self.at("what gave that jolt", lead=0.10)
        self.play(beats(pulse_icon, 1.80, 3))
        self.finish()


class S01Title(TitleCard):
    LESSON = "Emotion"
    TITLE = "Four Theories of Emotion"

    def construct(self):
        self.camera.background_color = SLATE
        im = load_pic("p3")
        pulse_icon = heart_glow(heart_pt(im), size=0.64)
        self.add(im, pulse_icon)

        title_lines = VGroup(
            T("Four Theories", size=48, color=TEXT, font=TITLE_FONT),
            T("of Emotion", size=48, color=TEXT, font=TITLE_FONT),
        ).arrange(DOWN, buff=0.18)
        rule = Line(LEFT * 1.4, RIGHT * 1.4, color=AROUSAL, stroke_width=4)
        title_block = VGroup(title_lines, rule).arrange(DOWN, buff=0.30).move_to(xy(3.95, 1.35)).set_z_index(8)

        self.play(FadeIn(title_block, shift=UP * 0.12), run_time=0.40)
        self.play(beats(pulse_icon, 1.15, 1))
        rem = self.narration_s - self.elapsed()
        if rem > 0.02:
            self.wait(rem)


class S02Components(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = load_pic("p3")
        pulse_icon = heart_glow(heart_pt(im), size=0.64)
        heart_ops = (0.14, 0.28, 1.0, 0.45)
        self.add(im, pulse_icon)

        self.at("the pounding heart")
        self.play(beats(pulse_icon, 1.05, 2))

        h_pt = heart_pt(im)
        arousal_chip = darken_label(boxed_label("Bodily arousal", AROUSAL, size=32, pad=0.18))
        arousal_chip.move_to(xy(3.85, h_pt[1])).set_z_index(7)
        arousal_link = Line(
            h_pt + RIGHT * 0.45 * im_scale(im),
            arousal_chip.box.get_left() + LEFT * 0.14,
            color=AROUSAL, stroke_width=3.5,
        ).set_z_index(5)

        self.at("bodily arousal", lead=0.15)
        self.play(Create(arousal_link, run_time=0.35), FadeIn(arousal_chip, run_time=0.40),
                  beats(pulse_icon, 1.75, 3))

        self.at("checking what the noise", lead=0.15)
        gaze = gaze_line(im)
        b_frame = books_bracket(im)
        self.play(FadeOut(arousal_chip), FadeOut(arousal_link), run_time=0.35)
        self.play(Create(gaze), run_time=0.70)
        self.play(Create(b_frame), run_time=0.70)

        app_chip = appraisal_chip("Appraisal")
        self.at("or appraisal", lead=0.15)
        self.play(FadeIn(app_chip, shift=UP * 0.10), run_time=0.50)
        self.play(beats(pulse_icon, 1.35, 2, amplitude=0.16))

        self.at("wide eyes and", lead=0.45)
        self.play(FadeOut(gaze), FadeOut(b_frame), FadeOut(app_chip), run_time=0.22)
        im = cut_pic(self, im, "p2")
        p2_heart = heart_pt(im)
        s = im_scale(im)
        eyes = eye_arcs(im)
        sh = shoulder_arcs(im)
        # Dim the heart glow so the coral eye/shoulder highlights and callouts hold focus.
        self.play(
            *glow_opacity_anims(pulse_icon, heart_ops, 0.22),
            pulse_icon.animate.move_to(p2_heart),
            Create(eyes),
            run_time=0.40,
        )
        self.play(Create(sh), run_time=0.40)

        express_label = VGroup(T("Outward", 32, EXPRESSION), T("expression", 32, EXPRESSION))
        express_label.arrange(DOWN, buff=0.10).move_to(xy(3.85, 1.35))
        express_box = slab(
            express_label.width + 0.44, express_label.height + 0.36,
            3.85, 1.35, CARD_INK, 0.14,
        ).set_stroke(EXPRESSION, width=2.5)
        express = VGroup(express_box, express_label).set_z_index(7)

        eye_anchor = lm(im, "eye_left") + RIGHT * 0.34 * s + UP * 0.04 * s
        sh_anchor = lm(im, "shoulder_left") + RIGHT * 0.26 * s + UP * 0.08 * s
        eye_link = smooth_route(
            [express_box.get_left() + UP * 0.24, xy(0.95, eye_anchor[1]), eye_anchor],
            EXPRESSION, arrow=False, width=3.4, opacity=0.92,
        )
        sh_link = smooth_route(
            [express_box.get_left() + DOWN * 0.14, xy(0.95, sh_anchor[1] - 0.12), sh_anchor],
            EXPRESSION, arrow=False, width=3.4, opacity=0.92,
        )
        express_dots = VGroup(
            Dot(eye_anchor, radius=0.075 * s, color=EXPRESSION),
            Dot(sh_anchor, radius=0.075 * s, color=EXPRESSION),
        ).set_z_index(7)
        express_links = VGroup(eye_link, sh_link, express_dots)

        self.at("outward expression", lead=0.15)
        self.play(
            FadeIn(express, shift=UP * 0.08, run_time=0.38),
            draw_route(eye_link, run_time=0.40),
            draw_route(sh_link, run_time=0.40),
            FadeIn(express_dots, scale=0.75, run_time=0.40, rate_func=_window(0.55, 1.0)),
        )
        self.play(
            eyes.animate.scale(1.06),
            sh.animate.scale(1.04),
            run_time=0.80,
            rate_func=there_and_back,
        )

        self.at("fear is what", lead=0.45)
        self.play(FadeOut(express), FadeOut(express_links), FadeOut(eyes), FadeOut(sh), run_time=0.30)
        c_glow = brain_overlay(im, color=FEELING)
        felt = emotion("Fear")
        c_link = brain_to_chip_route(im, chip_mob=felt, from_edge=True, arrow=False, width=3.5, opacity=0.75)
        self.play(FadeIn(c_glow, run_time=0.45), draw_route(c_link, run_time=0.45), open_chip(felt, 0.95))
        self.play(c_glow.animate.scale(1.09), run_time=0.90, rate_func=there_and_back)
        self.finish()


class S03JamesLange(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = load_pic("p1")
        self.add(im)

        tips = tipping_arcs(im)
        self.at("what the crash does", lead=0.25)
        self.play(FadeIn(tips), run_time=0.20)
        self.play(FadeOut(tips), run_time=0.08)
        im = animate_books_crash(self, im, target_pose="p2", fall_time=0.30, flash_time=0.36)

        pulse_icon = heart_glow(heart_pt(im), size=0.64)
        self.at("your pulse races", lead=0.35)
        self.play(FadeIn(pulse_icon, scale=0.82), run_time=0.30)
        self.play(beats(pulse_icon, 0.95, 2))

        self.at("your shoulders tense", lead=0.15)
        sh = shoulder_arcs(im)
        self.play(Create(sh, run_time=0.38), beats(pulse_icon, 1.20, 3))

        name = heading("James-Lange")
        tag = schematic()
        self.at("james' lange theory", lead=0.15)
        self.play(FadeIn(name), FadeIn(tag), FadeOut(sh), run_time=0.50)

        fb_up, fb_chip = body_feedback_routes(im)
        self.at("sensing those bodily changes", lead=0.20)
        self.play(draw_route(fb_up, run_time=0.60), beats(pulse_icon, 0.60, 1))
        send_pulse(self, fb_up, seconds=1.20, color=AROUSAL, scale=1.15, during=(beats(pulse_icon, 1.20, 2),))

        c_glow = brain_overlay(im, color=FEELING)
        felt = emotion("Fear")
        self.at("you experience as fear", lead=0.15)
        self.play(FadeIn(c_glow, run_time=0.40), draw_route(fb_chip, run_time=0.45), open_chip(felt, 0.90))
        self.play(c_glow.animate.scale(1.08), run_time=0.85, rate_func=there_and_back)

        self.at("cannon and bard", lead=0.15)
        self.play(
            FadeOut(VGroup(fb_up, fb_chip, c_glow, felt, pulse_icon, name, tag)),
            run_time=0.75,
        )

        self.at("different route from", lead=0.10)
        im = cut_pic(self, im, "p1")
        self.finish()


class S04CannonBard(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = load_pic("p1")
        self.add(im)

        name = heading("Cannon-Bard")
        tag = schematic()
        self.at("in cannon barred", lead=0.0)
        self.play(FadeIn(name), FadeIn(tag), run_time=0.30)
        # Hold neutral (not yet fearful) pose on the crash until the dual brain signals fire.
        im = animate_books_crash(self, im, target_pose="calm", fall_time=0.30, flash_time=0.36)

        core = brain_core(im)
        self.at("circuits deep in", lead=0.15)
        self.play(FadeIn(core, scale=0.75), run_time=0.55)

        heart_ops = (0.14, 0.28, 1.0, 0.45)

        self.at("two signals at once", lead=0.15)
        self.play(Indicate(core, color=EVENT, scale_factor=1.35), run_time=0.35)
        # Switch to the startled/fearful pose right as the two simultaneous signals fire.
        im = cut_pic(self, im, "p2")
        core.move_to(brain_anchor(im))
        up_route, down_route = parallel_routes(im)
        c_glow = brain_overlay(im, color=FEELING)
        felt = emotion("Fear")
        pulse_icon = heart_glow(heart_pt(im), size=0.64)
        self.play(draw_route(up_route, run_time=0.65), draw_route(down_route, run_time=0.65))
        self.play(FadeIn(c_glow, run_time=0.45), open_chip(felt, 0.45), FadeIn(pulse_icon, scale=0.82, run_time=0.45))

        self.at("one goes up", lead=0.15)
        self.play(
            *route_emphasis_anims(up_route, 1.30),
            *route_emphasis_anims(down_route, 0.26),
            *glow_opacity_anims(pulse_icon, heart_ops, 0.32),
            run_time=0.25,
        )
        send_pulse(
            self, up_route, seconds=1.05, color=FEELING, scale=1.25,
            during=(c_glow.animate(run_time=1.05, rate_func=there_and_back).scale(1.15),),
        )
        self.play(Indicate(felt.box, color=FEELING, scale_factor=1.08), run_time=0.55)

        self.at("the other goes down", lead=0.15)
        self.play(
            *route_emphasis_anims(up_route, 0.26),
            *route_emphasis_anims(down_route, 1.32),
            *brain_opacity_anims(c_glow, fill_op=0.28, factor=0.30),
            *chip_opacity_anims(felt, 0.35),
            *glow_opacity_anims(pulse_icon, heart_ops, 1.0),
            run_time=0.25,
        )
        send_pulse(self, down_route, seconds=0.95, color=AROUSAL, scale=1.30)

        self.at("speed your heart", lead=0.15)
        self.play(beats(pulse_icon, 1.40, 3, amplitude=0.30))

        self.at("that gives the feeling", lead=0.15)
        self.play(
            *route_emphasis_anims(up_route, 1.0),
            *route_emphasis_anims(down_route, 1.0),
            *brain_opacity_anims(c_glow, fill_op=0.28, factor=1.0),
            *chip_opacity_anims(felt, 1.0),
            run_time=0.30,
        )
        self.play(
            beats(pulse_icon, 1.65, 4),
            c_glow.animate(run_time=1.65, rate_func=there_and_back).scale(1.08),
        )

        self.at("a common start", lead=0.15)
        self.play(Indicate(core, color=EVENT, scale_factor=1.60), run_time=0.55)
        self.play(
            FadeOut(VGroup(core, up_route, down_route, c_glow, felt, pulse_icon, name, tag)),
            run_time=0.55,
        )
        self.finish()


class S05Appraisal(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = load_pic("p1")
        self.add(im)

        pulse_icon = heart_glow(heart_pt(im), size=0.64)
        b_tip = books_bracket(im, tipping=True)
        feeling_chip = emotion("Feeling")

        self.at("bodily arousal and", lead=0.20)
        self.play(FadeIn(pulse_icon, scale=0.82), run_time=0.32)
        self.play(beats(pulse_icon, 0.90, 2, amplitude=0.18))

        self.at("interpretation lead to", lead=0.15)
        self.play(Create(b_tip), run_time=0.75)

        self.at("to a feeling", lead=0.15)
        self.play(open_chip(feeling_chip, 0.55))
        self.play(FadeOut(VGroup(pulse_icon, b_tip, feeling_chip)), run_time=0.60)

        name = heading("Cognitive appraisal")
        tag = schematic()
        self.at("cognitive appraisal theory", lead=0.20)
        self.play(FadeIn(name), FadeIn(tag), run_time=0.30)
        # Attentive look-back pose (p4) while evaluating the sound before any danger judgment lands.
        im = animate_books_crash(self, im, target_pose="p4", fall_time=0.30, flash_time=0.36)

        gaze = gaze_line(im)
        b_fallen = books_bracket(im, tipping=False)
        self.at("meaning first", lead=0.20)
        self.play(Create(gaze), run_time=0.45)
        self.play(Create(b_fallen), run_time=0.50)

        danger = appraisal_chip("Dangerous")
        self.at("the noise dangerous", lead=0.30)
        self.play(FadeOut(gaze, run_time=0.30), swap(b_fallen, danger, run_time=0.65))

        cue_route, up_route, down_route = appraisal_routes(im, include_down=True)
        fear = emotion("Fear")
        pulse_icon = heart_glow(lm(im, "heart", pose="p3"), size=0.64)

        self.at("brings fear and", lead=0.15)
        self.play(draw_route(cue_route, run_time=0.26))
        self.play(draw_route(up_route, run_time=0.38), draw_route(down_route, run_time=0.38))
        # Crisp hard cut to startled pose (p3) so differing limbs and heads never ghost over each other.
        im = cut_pic(self, im, "p3")
        c_glow = brain_overlay(im, color=FEELING)
        self.play(
            FadeIn(c_glow, run_time=0.26),
            open_chip(fear, 0.28),
            FadeIn(pulse_icon, scale=0.82, run_time=0.26),
        )

        self.at("racing heart", lead=0.15)
        send_pulse(
            self, down_route, seconds=1.00, color=AROUSAL, scale=1.15,
            during=(beats(pulse_icon, 1.00, 2),),
        )
        self.play(FadeOut(VGroup(cue_route, up_route, down_route, c_glow, fear, pulse_icon)), run_time=0.50)

        harmless = appraisal_chip("Harmless")
        self.at("judging it harmless", lead=0.30)
        im = cut_calm_pic(self, im)
        pulse_calm = calm_heart(heart_pt(im), size=0.48)
        self.play(swap(danger, harmless, run_time=0.45), FadeIn(pulse_calm, run_time=0.45))

        cue_calm, up_calm, _ = appraisal_routes(im, include_down=False)
        self.play(draw_route(cue_calm, run_time=0.28))
        self.play(draw_route(up_calm, run_time=0.32))

        c_calm = brain_overlay(im, color=FEELING)
        calm = emotion("Calm")
        self.at("leave you calm", lead=0.15)
        self.play(FadeIn(c_calm, run_time=0.30), open_chip(calm, 0.38))
        self.play(pulse_calm.animate(run_time=0.85, rate_func=there_and_back).scale(1.05))
        self.finish()


class S06TwoFactor(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        # Hold neutral/calm poses while arousal is undifferentiated; transition to fearful p3 only at 'Fear'.
        im = load_calm_pic()
        self.add(im)

        name = heading("Two-factor")
        tag = schematic()
        self.at("two factor theory", lead=0.0)
        self.play(FadeIn(name), FadeIn(tag), run_time=0.50)

        pulse_icon = heart_glow(heart_pt(im), size=0.64)
        self.at("pairs bodily arousal", lead=0.15)
        self.play(FadeIn(pulse_icon, scale=0.82), run_time=0.40)
        self.play(beats(pulse_icon, 1.45, 3))

        self.at("a label drawn", lead=0.15)
        im = cut_pic(self, im, "p4")
        pulse_icon.move_to(heart_pt(im))
        gaze = gaze_line(im)
        b_fallen = books_bracket(im, tipping=False)
        self.play(Create(gaze), run_time=0.50)
        self.play(Create(b_fallen), run_time=0.55)

        self.at("erasing heart supplies", lead=0.20)
        pulse_ring = Circle(
            radius=0.38, color=AROUSAL, stroke_width=4.0, stroke_opacity=0.85,
        ).move_to(heart_pt(im)).set_z_index(5)
        self.play(
            FadeOut(gaze, run_time=0.25),
            FadeOut(b_fallen, run_time=0.25),
            pulse_ring.animate(run_time=0.55).scale(2.1).set_stroke(opacity=0.0),
            beats(pulse_icon, 2.15, 4, amplitude=0.30),
        )
        self.remove(pulse_ring)

        meaning = appraisal_chip("Danger")
        b_fallen = books_bracket(im, tipping=False)
        self.at("you read danger", lead=0.20)
        self.play(FadeIn(b_fallen, run_time=0.22))
        self.play(swap(b_fallen, meaning, run_time=0.65))

        gold_r, teal_r, join_dot, joined_r = paired_routes(im)
        self.at("and that interpretation", lead=0.15)
        self.play(draw_route(gold_r, run_time=0.75), draw_route(teal_r, run_time=0.75))
        self.play(FadeIn(join_dot, scale=0.7, run_time=0.22), draw_route(joined_r, run_time=0.52))

        self.at("into fear", lead=0.15)
        im = cut_pic(self, im, "p3")
        pulse_icon.move_to(heart_pt(im))
        c_glow = brain_overlay(im, color=FEELING)
        fear = emotion("Fear")
        self.play(FadeIn(c_glow, run_time=0.45), open_chip(fear, 0.65))

        self.at("to test that idea", lead=0.15)
        self.play(
            FadeOut(VGroup(name, tag, meaning, c_glow, fear, gold_r, teal_r, join_dot, joined_r, pulse_icon)),
            run_time=0.45,
        )
        self.play(FadeOut(im), run_time=0.15)
        im = load_pic("p5")
        baseline_heart = calm_heart(heart_pt(im), size=0.46)
        self.play(FadeIn(im, run_time=0.15), FadeIn(baseline_heart, run_time=0.25))

        shot = injection_card()
        self.at("gave students adrenaline", lead=0.15)
        self.play(FadeIn(shot, shift=LEFT * 0.35), run_time=0.70)

        active_heart = heart_glow(heart_pt(im), size=0.52)
        self.at("which speeds the heart", lead=0.18)
        self.play(
            FadeOut(baseline_heart, run_time=0.18),
            FadeIn(active_heart, scale=0.78, run_time=0.26),
        )
        self.play(beats(active_heart, 1.55, 4, amplitude=0.30))
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = load_pic("p5")
        pulse_icon = heart_glow(heart_pt(im), size=0.52)
        shot = injection_card()
        self.add(im, pulse_icon, shot)

        warned, unwarned, saline = (group_chip(i, x=GROUP_X) for i in range(3))

        self.at("in one room", lead=0.0)
        self.play(FadeOut(shot), FadeOut(pulse_icon), run_time=0.40)

        # Keep the seated student continuously visible (no blank frame) while the playful actor enters on the left.
        self.at("a playful actor", lead=0.15)
        actor = load_actor_cutout(ref_im=im)
        self.play(FadeIn(actor, shift=RIGHT * 0.55), run_time=0.50)
        p6_im = load_pic("p6", ref_im=im)
        self.remove(im, actor)
        im = p6_im
        self.add(im)

        # Fade the room shot out cleanly while the study-group cards occupy the centered frame.
        self.at("some students got", lead=0.15)
        self.play(
            FadeOut(im, run_time=0.45),
            FadeIn(warned, shift=LEFT * 0.34, run_time=0.55),
        )
        self.play(beats(warned[2], 2.20, 3, amplitude=0.24))

        self.at("others got adrenaline", lead=0.15)
        self.play(FadeIn(unwarned, shift=LEFT * 0.34), run_time=0.80)
        self.play(beats(warned[2], 1.50, 2, amplitude=0.24), beats(unwarned[2], 1.50, 2, amplitude=0.24))

        self.at("a third group", lead=0.15)
        self.play(FadeIn(saline, shift=LEFT * 0.34), run_time=0.80)

        self.at("which groups isolate", lead=0.35)
        self.play(FadeIn(prediction(), shift=UP * 0.10), run_time=0.50)
        self.play(beats(warned[2], 1.60, 2, amplitude=0.24), beats(unwarned[2], 1.60, 2, amplitude=0.24))
        self.finish()


class S08Think(Scene):
    def construct(self):
        self.camera.background_color = SLATE
        warned, unwarned, saline = (group_chip(i) for i in range(3))
        ques = prediction()

        bar_w = 6.95
        bar_y = -3.66
        bar_track = Line(
            xy(GROUP_X - bar_w / 2, bar_y), xy(GROUP_X + bar_w / 2, bar_y),
            color=ARCH_LIGHT, stroke_width=3.0, stroke_opacity=0.45,
        ).set_z_index(7)
        bar_fill = Line(
            xy(GROUP_X - bar_w / 2, bar_y), xy(GROUP_X + bar_w / 2, bar_y),
            color=EVENT, stroke_width=3.0, stroke_opacity=0.65,
        ).set_z_index(7)

        halo_w, halo_w_anim = heart_halo_pulse(warned[2].get_center(), 4.5, 4)
        halo_u, halo_u_anim = heart_halo_pulse(unwarned[2].get_center(), 4.5, 4)

        self.add(halo_w, halo_u, warned, unwarned, saline, ques, bar_track)
        self.play(
            beats(warned[2], 4.5, 4, amplitude=0.28),
            beats(unwarned[2], 4.5, 4, amplitude=0.28),
            halo_w_anim,
            halo_u_anim,
            Create(bar_fill, run_time=4.5, rate_func=linear),
        )


class S09WarningResult(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        warned, unwarned, saline = (group_chip(i) for i in range(3))
        ques = prediction()
        left, right = score_plate(CENTER_LEFT), score_plate(CENTER_RIGHT)
        h_left = score_header("Adrenaline\nwarned", CENTER_LEFT)
        h_right = score_header("Adrenaline\nunwarned", CENTER_RIGHT)
        p_left = card_heart(CENTER_LEFT, -0.23, 0.55)
        p_right = card_heart(CENTER_RIGHT, -0.23, 0.55)

        w_box, w_lbl, w_heart = warned.box, warned.label, warned[2]
        u_box, u_lbl, u_heart = unwarned.box, unwarned.label, unwarned[2]
        w_box.set_z_index(3)
        u_box.set_z_index(3)
        w_lbl.set_z_index(5)
        u_lbl.set_z_index(5)
        w_heart.set_z_index(5)
        u_heart.set_z_index(5)
        self.add(w_box, w_lbl, w_heart, u_box, u_lbl, u_heart, saline, ques)

        self.at("compare the two")
        self.play(FadeOut(saline, shift=DOWN * 0.30), FadeOut(ques, shift=RIGHT * 0.32), run_time=0.48)
        self.play(FadeOut(w_lbl), FadeOut(u_lbl), run_time=0.22)
        self.play(
            ReplacementTransform(w_box, left, path_arc=0.30),
            ReplacementTransform(u_box, right, path_arc=0.30),
            ReplacementTransform(w_heart, p_left, path_arc=0.30),
            ReplacementTransform(u_heart, p_right, path_arc=0.30),
            run_time=0.65,
            rate_func=smooth,
        )
        self.play(FadeIn(h_left), FadeIn(h_right), run_time=0.28)

        self.at("both got the drug")
        self.play(beats(p_left, 1.65, 3, amplitude=0.30), beats(p_right, 1.65, 3, amplitude=0.30))

        self.at("only the warned group")
        border = score_border(CENTER_LEFT, APPRAISAL)
        warning = T("Expect jitters", 36, APPRAISAL_TEXT).next_to(left, UP, buff=0.22).set_z_index(5)
        self.play(Create(border), FadeIn(warning), left.animate.set_fill("#2D6170"), run_time=0.85)

        self.at("to expect jitters")
        self.play(beats(p_left, 1.30, 3, amplitude=0.30), beats(p_right, 1.30, 3, amplitude=0.30))
        self.play(FadeOut(warning), FadeOut(border), left.animate.set_fill(ARCH), run_time=0.55)

        self.at("the score was")
        start, happiness, minus, irritation = score_formula(center_x=0.0)
        self.play(FadeIn(start), FadeOut(p_left), FadeOut(p_right), run_time=0.45)
        self.at("happiness minus")
        self.play(FadeIn(happiness), run_time=0.35)
        self.at("minus irritation")
        self.play(FadeIn(minus), run_time=0.32)
        self.at("irritation")
        self.play(FadeIn(irritation), run_time=0.42)

        self.at("warned group averaged")
        left_border = score_border(CENTER_LEFT)
        self.play(Create(left_border), run_time=0.78)
        mean_left = score_value("0.98", CENTER_LEFT)
        self.at("0 .98", lead=0.13)
        self.play(FadeIn(mean_left, shift=UP * 0.14), run_time=0.58)

        self.at("the unwarned group")
        self.play(FadeOut(left_border), run_time=0.35)
        right_border = score_border(CENTER_RIGHT)
        self.play(Create(right_border), right.animate.set_fill("#536583"), run_time=1.35)
        mean_right = score_value("1.78", CENTER_RIGHT)
        self.at("1 .78", lead=0.17)
        self.play(FadeIn(mean_right, shift=UP * 0.14), run_time=0.60)
        self.play(FadeOut(right_border), right.animate.set_fill(ARCH), run_time=0.58)

        self.at("significant means")
        bracket, gap = comparison_bracket("Statistically significant gap", CENTER_LEFT, CENTER_RIGHT)
        self.play(Create(bracket), run_time=0.80)
        self.at("that gap would")
        self.play(FadeIn(gap), left.animate.set_fill("#536583"), right.animate.set_fill("#536583"),
                  run_time=0.58)
        self.at("rarely arise")
        self.play(left.animate.set_fill(ARCH), right.animate.set_fill(ARCH), run_time=0.58)
        self.finish()


class S10PlaceboResult(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        left, right = score_plate(CENTER_LEFT), score_plate(CENTER_RIGHT)
        warned = score_header("Adrenaline\nwarned", CENTER_LEFT)
        unwarned = score_header("Adrenaline\nunwarned", CENTER_RIGHT)
        mean_left, mean_right = score_value("0.98", CENTER_LEFT), score_value("1.78", CENTER_RIGHT)
        old_bracket, old_gap = comparison_bracket("Statistically significant gap", CENTER_LEFT, CENTER_RIGHT)
        formula = score_formula(center_x=0.0)
        self.add(left, right, warned, unwarned, mean_left, mean_right, old_bracket, old_gap, formula)

        self.at("now compare the")
        self.play(FadeOut(VGroup(left, warned, mean_left, old_bracket, old_gap), shift=DOWN * 0.18),
                  run_time=0.82)

        salt, header_salt = score_plate(CENTER_LEFT), score_header("Salt water", CENTER_LEFT)
        self.at("the saltwater group", lead=0.40)
        self.play(FadeIn(VGroup(salt, header_salt), shift=DOWN * 0.18), run_time=0.72)

        self.at("called the placebo")
        placebo = score_header("Placebo", CENTER_LEFT)
        self.play(swap(header_salt, placebo, run_time=0.75))

        self.at("its average was")
        border = score_border(CENTER_LEFT)
        self.play(Create(border), run_time=0.68)

        self.at("1 .61")
        new_mean = score_value("1.61", CENTER_LEFT)
        self.play(FadeIn(new_mean, shift=UP * 0.14), run_time=0.62)
        self.play(FadeOut(border), run_time=0.45)

        self.at("the gap was not")
        bracket, gap = comparison_bracket("No statistically significant gap", CENTER_LEFT, CENTER_RIGHT)
        self.play(Create(bracket), run_time=0.55)
        self.at("not statistically significant", lead=0.25)
        self.play(FadeIn(gap), run_time=0.40)

        # Bring the playful actor back in a cleanly framed, unclipped shot on 'In the playful room'.
        self.at("in the playful room")
        im = load_pic("p7")
        others = VGroup(placebo, unwarned, new_mean, mean_right, formula, bracket, gap)
        self.play(
            others.animate.shift(RIGHT * DATA_CENTER_SHIFT),
            salt.animate.shift(RIGHT * DATA_CENTER_SHIFT).set_fill("#485773"),
            right.animate.shift(RIGHT * DATA_CENTER_SHIFT).set_fill("#485773"),
            FadeIn(im, shift=RIGHT * 0.16),
            run_time=0.75,
            rate_func=smooth,
        )
        add_actor_idle(im)
        self.play(
            salt.animate.set_fill(ARCH),
            right.animate.set_fill(ARCH),
            run_time=0.55,
        )

        self.at("placebo comparison gave")
        b_left = score_border(RESULT_LEFT, EVENT)
        b_right = score_border(RESULT_RIGHT, EVENT)
        self.play(
            Create(b_left, run_time=0.45),
            Create(b_right, run_time=0.45),
            new_mean.animate(run_time=0.80, rate_func=there_and_back).scale(1.15),
            mean_right.animate(run_time=0.80, rate_func=there_and_back).scale(1.15),
        )
        self.play(FadeOut(b_left), FadeOut(b_right), run_time=0.35)

        self.at("unexplained adrenaline raised")
        self.play(
            bracket.animate(run_time=1.35, rate_func=there_and_back).set_stroke(width=5.8, color="#C8DCFF"),
            gap.animate(run_time=1.35, rate_func=there_and_back).scale(1.08),
        )
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        im = load_pic("p7")
        left, right = score_plate(RESULT_LEFT), score_plate(RESULT_RIGHT)
        prior = VGroup(
            score_header("Placebo", RESULT_LEFT),
            score_header("Adrenaline\nunwarned", RESULT_RIGHT),
            score_value("1.61", RESULT_LEFT),
            score_value("1.78", RESULT_RIGHT),
            score_formula(),
            *comparison_bracket("No statistically significant gap"),
        )
        self.add(im, left, right, prior)

        fu_left, fu_right, fu_width = -2.60, 2.60, 4.65
        happiness = VGroup(
            score_plate(fu_left, "#392C50", width=fu_width),
            T("Happiness", 29, FEELING_LIGHT).move_to(xy(fu_left, 0.87)).set_z_index(5),
            T("No increase", 30, TEXT).move_to(xy(fu_left, -0.23)).set_z_index(5),
        )
        negative = VGroup(
            score_plate(fu_right, "#392C50", width=fu_width),
            T("Negative feelings", 29, FEELING_LIGHT).move_to(xy(fu_right, 0.87)).set_z_index(5),
            T("Signs of a tilt", 30, TEXT).move_to(xy(fu_right, -0.23)).set_z_index(5),
        )

        self.at("studies found")
        self.play(FadeOut(VGroup(left, right, prior)), FadeOut(im), run_time=0.42)
        self.remove(im)
        self.at("found no added", lead=0.05)
        self.play(FadeIn(happiness), run_time=0.50)
        self.at("negative feelings", lead=0.20)
        self.play(FadeIn(negative), run_time=0.60)

        self.at("researchers disputed how", lead=0.15)
        caveat = darken_label(boxed_label("Procedures disputed", EVENT, size=30, pad=0.16))
        caveat.move_to(xy(0.0, -1.45)).set_z_index(6)
        self.play(FadeIn(caveat, shift=UP * 0.12), run_time=0.62)

        self.at("back at the crash", lead=0.15)
        im = load_pic("p3")
        self.play(
            FadeIn(im, run_time=0.55),
            FadeOut(VGroup(happiness, negative, caveat), run_time=0.35),
        )
        self.play(ShowPassingFlash(impact_flash(im), time_width=0.85), run_time=0.38)

        pulse_icon = heart_glow(heart_pt(im), size=0.64)
        self.at("what gave the jolt", lead=0.10)
        self.play(FadeIn(pulse_icon, scale=0.82), run_time=0.28)
        self.play(beats(pulse_icon, 1.20, 2))

        tag = schematic()
        self.at("the theories point to", lead=0.15)
        im = cut_pic(self, im, "p2")
        pulse_icon.move_to(heart_pt(im))
        self.play(FadeIn(tag), run_time=0.14)

        # 1. James-Lange: body feedback (15.36..16.12 s, next at 16.62 s)
        lbl1 = heading("James-Lange")
        fb_up, fb_chip = body_feedback_routes(im)
        c_glow = brain_overlay(im, color=FEELING)
        fear = emotion("Fear")
        self.at("body feedback", lead=0.22)
        self.play(FadeIn(lbl1, run_time=0.14), draw_route(fb_up, run_time=0.24), draw_route(fb_chip, run_time=0.24))
        self.play(FadeIn(c_glow, run_time=0.16), FadeIn(fear, scale=0.90, run_time=0.16))
        self.play(beats(pulse_icon, 0.42, 1, amplitude=0.20))
        self.play(FadeOut(VGroup(lbl1, pulse_icon, fb_up, fb_chip, c_glow, fear)), run_time=0.12)

        # 2. Cannon-Bard: parallel brain signals (16.62..17.94 s, next at 18.32 s)
        lbl2 = heading("Cannon-Bard")
        core = brain_core(im)
        cb_up, cb_down = parallel_routes(im)
        c_glow = brain_overlay(im, color=FEELING)
        fear = emotion("Fear")
        pulse_icon = heart_glow(heart_pt(im), size=0.64)
        self.at("parallel brain signals", lead=0.35)
        self.play(
            FadeIn(lbl2, run_time=0.14),
            FadeIn(core, scale=0.82, run_time=0.14, rate_func=_window(0.0, 0.50)),
            draw_route(cb_up, run_time=0.26),
            draw_route(cb_down, run_time=0.26),
            FadeIn(c_glow, run_time=0.28, rate_func=_window(0.30, 1.0)),
            FadeIn(fear, scale=0.92, run_time=0.28, rate_func=_window(0.30, 1.0)),
            FadeIn(pulse_icon, scale=0.88, run_time=0.28, rate_func=_window(0.30, 1.0)),
        )
        self.play(beats(pulse_icon, 0.72, 1, amplitude=0.22))
        self.play(FadeOut(VGroup(lbl2, core, cb_up, cb_down, c_glow, fear, pulse_icon)), run_time=0.12)

        # 3. Cognitive appraisal: judging danger first -> both outputs branch out (18.32..18.98 s, next at 19.46 s)
        self.at("judging danger", lead=0.52)
        im = cut_pic(self, im, "p4")
        lbl3 = heading("Cognitive appraisal")
        danger = appraisal_chip("Dangerous")
        app_cue, app_up, app_down = appraisal_routes(im, include_down=True)
        fear = emotion("Fear")
        pulse_icon = heart_glow(lm(im, "heart", pose="p3"), size=0.64)
        self.play(
            FadeIn(lbl3, run_time=0.12),
            FadeIn(danger, scale=0.92, run_time=0.12),
            draw_route(app_cue, run_time=0.24),
        )
        self.play(draw_route(app_up, run_time=0.22), draw_route(app_down, run_time=0.22))
        im = cut_pic(self, im, "p3")
        c_glow = brain_overlay(im, color=FEELING)
        self.play(
            FadeIn(c_glow, run_time=0.16),
            FadeIn(fear, scale=0.90, run_time=0.16),
            FadeIn(pulse_icon, scale=0.85, run_time=0.16),
        )
        self.play(beats(pulse_icon, 0.50, 1, amplitude=0.20))
        self.play(FadeOut(VGroup(lbl3, app_cue, app_up, app_down, danger, c_glow, fear, pulse_icon)), run_time=0.12)

        # 4. Two-factor: arousal + Danger label converge inside cranium -> Fear (19.46..20.86 s, hold to 21.98 s)
        self.at("arousal paired with", lead=0.20)
        im = cut_pic(self, im, "p4")
        lbl4 = heading("Two-factor")
        danger = appraisal_chip("Danger")
        pulse_icon = heart_glow(heart_pt(im), size=0.64)
        gold_r, teal_r, join_dot, joined_r = paired_routes(im)
        self.play(
            FadeIn(lbl4, run_time=0.16),
            FadeIn(pulse_icon, scale=0.85, run_time=0.20),
            FadeIn(danger, scale=0.92, run_time=0.20),
        )
        self.play(
            draw_route(gold_r, run_time=0.36),
            draw_route(teal_r, run_time=0.36),
            beats(pulse_icon, 0.36, 1, amplitude=0.20),
        )
        self.play(FadeIn(join_dot, scale=0.75, run_time=0.14), draw_route(joined_r, run_time=0.30))
        im = cut_pic(self, im, "p3")
        pulse_icon.move_to(heart_pt(im))
        c_glow = brain_overlay(im, color=FEELING)
        fear = emotion("Fear")
        self.play(FadeIn(c_glow, run_time=0.22), FadeIn(fear, scale=0.90, run_time=0.22))
        self.play(beats(pulse_icon, 0.80, 1, amplitude=0.16))
        self.finish()


class S12End(EndCard):
    LINE = "Emotion theories draw different paths from events to feelings."
