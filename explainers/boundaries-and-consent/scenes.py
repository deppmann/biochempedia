"""Words, cues, and everyday boundaries: illustrated figures plus minimal vector overlays.

Colour map: BLUE marks spoken or written words, GOLD marks wordless nonverbal cues,
TEAL marks active listening and direct checking, GREEN marks personal boundary rings
and clear permission, RED marks crossed limits, uncertainty, or pressure, and white
(TEXT) marks sensory signals and labels on the dark-slate #29303C ground.
"""

import json
import sys
from pathlib import Path
from bp_parts import *
from bp_style import EndCard, SpokenScene, TitleCard

# head_overlays lives in explainers/_pipeline (render.py runs with PYTHONPATH=_pipeline)
from head_overlays import brain_shape, body_brain_path

SLATE = "#29303C"
FLOOR_FILL = "#343D49"
FLOOR_EDGE = "#AEB7C5"

BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
L = json.load(open(BASE_DIR / "redo/landmarks.json"))
L["p3_speak"] = L["p3"]
L["p3_no"] = L["p3"]

# Two-person hallway landmarks calibrated to img/p1.png .. img/p8.png.
FLOOR_Y = -3.08
RING_Y = -2.92
RING_H = 0.52
STUDENT_X = -3.53
CLASSMATE_X = 3.48
CLASSMATE_STEPBACK_X = 4.45
RING_W = 3.25
RING_W_WIDE = 4.45
RING_W_HIGHFIVE = 7.20
BANNER_Y = 3.22

# Shift p4 profile right so the left side has open room for the "Ear receptors" label.
P4_SHIFT_U = 0.123
P4_ZOOM = 1.12
P4_PIVOT = np.array([-0.80, 2.35, 0.0])

# Crop half-widths (in normalized frame width) around each figure's shoe center.
CROP_A = (0.155, 0.115)
CROP_B = (0.150, 0.125)

_PIC_CACHE = {}
_FOOT_U_CACHE = {}
_BG_HEX_CACHE = None


def _make_p3_speaking(calm=False):
    """Build Person A's active open-mouth speaking pose on p3's raised-hand body."""
    arr = _load_rgba("p3").copy()
    H, W, _ = arr.shape
    mx3, my3 = int(round(L["p3"]["student_mouth"][0])), int(round(L["p3"]["student_mouth"][1]))
    bg = np.median(arr[:24, :24, :3].reshape(-1, 3), axis=0).astype(np.float32)

    if not calm:
        p5 = _load_rgba("p5")
        mx5, my5 = int(round(L["p5"]["student_mouth"][0])), int(round(L["p5"]["student_mouth"][1]))
        rx_l, rx_r, ry = 16, 13, 10
        y3_0, y3_1 = max(0, my3 - ry), min(H, my3 + ry + 1)
        x3_0, x3_1 = max(0, mx3 - rx_l), min(W, mx3 + rx_r + 1)
        h_p, w_p = y3_1 - y3_0, x3_1 - x3_0
        y5_0 = my5 - (my3 - y3_0)
        x5_0 = mx5 - (mx3 - x3_0)
        patch3 = arr[y3_0:y3_1, x3_0:x3_1, :3].astype(np.float32)
        patch5 = p5[y5_0:y5_0 + h_p, x5_0:x5_0 + w_p, :3].astype(np.float32)

        yy, xx = np.mgrid[0:h_p, 0:w_p]
        dy = (yy - (my3 - y3_0)) / float(ry)
        dx_px = xx - (mx3 - x3_0)
        dx = np.where(dx_px >= 0, dx_px / float(rx_r), dx_px / float(rx_l))
        r = np.sqrt(dx * dx + dy * dy)

        fg3 = np.linalg.norm(patch3 - bg, axis=-1) > 25.0
        fg5 = np.linalg.norm(patch5 - bg, axis=-1) > 25.0
        ring_mask = (r >= 0.72) & (r <= 1.0) & fg3 & fg5
        if np.any(ring_mask):
            delta = np.median(patch3[ring_mask], axis=0) - np.median(patch5[ring_mask], axis=0)
            patch5 = np.clip(patch5 + delta, 0.0, 255.0)

        alpha = np.clip((1.0 - r) / 0.28, 0.0, 1.0) * (fg3 & fg5)
        blended = (1.0 - alpha[..., None]) * patch3 + alpha[..., None] * patch5
        arr[y3_0:y3_1, x3_0:x3_1, :3] = np.round(blended).astype(np.uint8)
        return arr

    # Calm open-mouth speaking pose (for saying "No" cleanly without a wide high-five grin).
    rx_s, ry_s = 13, 8
    y0, y1 = max(0, my3 - ry_s), min(H, my3 + ry_s + 1)
    x0, x1 = max(0, mx3 - rx_s), min(W, mx3 + rx_s + 1)
    patch = arr[y0:y1, x0:x1, :3].astype(np.float32)
    yy, xx = np.mgrid[0:(y1 - y0), 0:(x1 - x0)]
    dx_px = xx - (mx3 - x0)
    dy_px = yy - (my3 - y0)
    r_skin = np.sqrt((dx_px / float(rx_s)) ** 2 + (dy_px / float(ry_s)) ** 2)
    fg = np.linalg.norm(patch - bg, axis=-1) > 25.0
    skin_ring = (r_skin >= 0.72) & (r_skin <= 1.0) & fg
    skin_rgb = np.median(patch[skin_ring], axis=0) if np.any(skin_ring) else np.array([178.0, 122.0, 84.0])

    clear_a = np.clip((0.78 - r_skin) / 0.24, 0.0, 1.0) * fg
    patch = (1.0 - clear_a[..., None]) * patch + clear_a[..., None] * skin_rgb

    r_mouth = np.sqrt((dx_px / 6.2) ** 2 + (dy_px / 4.2) ** 2)
    lip_rgb = np.array([82.0, 42.0, 38.0], dtype=np.float32)
    inner_rgb = np.array([112.0, 50.0, 48.0], dtype=np.float32)
    lip_a = np.clip((1.16 - r_mouth) / 0.22, 0.0, 1.0) * fg
    inner_a = np.clip((0.88 - r_mouth) / 0.20, 0.0, 1.0) * fg
    patch = (1.0 - lip_a[..., None]) * patch + lip_a[..., None] * lip_rgb
    patch = (1.0 - inner_a[..., None]) * patch + inner_a[..., None] * inner_rgb
    arr[y0:y1, x0:x1, :3] = np.round(np.clip(patch, 0.0, 255.0)).astype(np.uint8)
    return arr


def _load_rgba(pic_id):
    if pic_id not in _PIC_CACHE:
        if pic_id == "p3_speak":
            _PIC_CACHE[pic_id] = _make_p3_speaking(calm=False)
            return _PIC_CACHE[pic_id]
        if pic_id == "p3_no":
            _PIC_CACHE[pic_id] = _make_p3_speaking(calm=True)
            return _PIC_CACHE[pic_id]
        im = ImageMobject(str(IMG_DIR / f"{pic_id}.png"))
        arr = np.array(im.pixel_array, dtype=np.uint8)
        if arr.ndim == 2:
            arr = np.stack([arr, arr, arr, np.full_like(arr, 255)], axis=-1)
        elif arr.shape[2] == 3:
            arr = np.concatenate([arr, np.full((*arr.shape[:2], 1), 255, dtype=np.uint8)], axis=-1)
        _PIC_CACHE[pic_id] = arr
    return _PIC_CACHE[pic_id]


def base_bg():
    """Exact background hex sampled from p1.png so feathered sprites blend seamlessly."""
    global _BG_HEX_CACHE
    if _BG_HEX_CACHE is None:
        arr = _load_rgba("p1")
        rgb = np.median(arr[:24, :24, :3].reshape(-1, 3), axis=0).astype(int)
        _BG_HEX_CACHE = f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"
    return _BG_HEX_CACHE


def _measure_foot_u(pic_id, side):
    key = (pic_id, side)
    if key not in _FOOT_U_CACHE:
        arr = _load_rgba(pic_id)
        _, W, _ = arr.shape
        lm_key = "student_feet_center" if side == "a" else "classmate_feet_center"
        _FOOT_U_CACHE[key] = float(L[pic_id][lm_key][0]) / float(W)
    return _FOOT_U_CACHE[key]


def natural_x(side, pic_id):
    """Scene x-coordinate of a figure's shoes as drawn in pic_id."""
    return (_measure_foot_u(pic_id, side) - 0.5) * config.frame_width


def _crop_horizontal(arr, c0, c1, feather_px=28):
    H, W, _ = arr.shape
    out_w = max(1, c1 - c0)
    bg = np.median(arr[:24, :24, :3].reshape(-1, 3), axis=0).astype(np.uint8)
    out = np.empty((H, out_w, 4), dtype=np.uint8)
    out[:, :, :3] = bg
    out[:, :, 3] = 255
    src_l = max(0, c0)
    src_r = min(W, c1)
    dst_l = src_l - c0
    dst_r = dst_l + (src_r - src_l)
    if src_r > src_l:
        out[:, dst_l:dst_r, :] = arr[:, src_l:src_r, :]
    if feather_px > 0 and out_w > 2 * feather_px:
        ramp = np.linspace(0.0, 1.0, feather_px, dtype=np.float32)
        out[:, :feather_px, 3] = np.round(out[:, :feather_px, 3] * ramp).astype(np.uint8)
        out[:, -feather_px:, 3] = np.round(out[:, -feather_px:, 3] * ramp[::-1]).astype(np.uint8)
    return out


def load_sprite(side, pic_id, x=None):
    """Load Person A ('a') or Person B ('b') from pic_id anchored consistently by foot center."""
    arr = _load_rgba(pic_id)
    H, W, _ = arr.shape
    u_anchor = _measure_foot_u(pic_id, side)
    left_u, right_u = CROP_A if side == "a" else CROP_B
    c0 = int(round((u_anchor - left_u) * W))
    c1 = int(round((u_anchor + right_u) * W))
    crop = _crop_horizontal(arr, c0, c1, feather_px=28)

    scale = config.frame_width / float(W)
    if H * scale < config.frame_height:
        scale = config.frame_height / float(H)
    full_w = W * scale

    mob = ImageMobject(crop)
    mob.scale_to_fit_height(H * scale)
    anchor_x = (STUDENT_X if side == "a" else CLASSMATE_X) if x is None else float(x)
    center_x = anchor_x + ((right_u - left_u) * 0.5) * full_w
    mob.move_to(np.array([center_x, 0.0, 0.0]))
    if pic_id == "p6" and side == "a":
        # Match Person A's standing height and head scale to p1/p2/p7 while keeping shoes on the floor line.
        mob.scale(1.06, about_point=point(anchor_x, FLOOR_Y))
    elif pic_id == "p6" and side == "b":
        # Lift Person B's mid-stride sprite slightly so her front white shoe stays grounded on the floor line.
        mob.shift(UP * 0.15)
    mob.set_z_index(-5)
    mob._anchor_x = anchor_x
    mob._side = side
    mob._pic_id = pic_id
    mob._x_offset_px = -c0
    return mob


def transition_cast(
    scene, a_mob, b_mob, *, a_id=None, ax=None, b_id=None, bx=None, extra=(), run_time=0.70, swap_time=0.12, **kw
):
    """Swap poses briskly (<= 0.15 s) or slide characters cleanly without lingering ghost limbs."""
    swap_time = min(float(swap_time), 0.15)
    x0_a = a_mob._anchor_x
    x1_a = x0_a if ax is None else float(ax)
    dx_a = x1_a - x0_a

    x0_b = b_mob._anchor_x
    x1_b = x0_b if bx is None else float(bx)
    dx_b = x1_b - x0_b

    has_slide = abs(dx_a) > 1e-4 or abs(dx_b) > 1e-4
    has_swap = a_id is not None or b_id is not None

    new_a, new_b = a_mob, b_mob

    if has_slide and has_swap:
        # Perform the brisk pose swap first, then slide the active sprite cleanly in its own play call.
        pose_rt = min(swap_time, run_time * 0.35)
        slide_rt = max(0.05, run_time - pose_rt)
        swap_anims = []
        to_remove = []
        if a_id is not None:
            nxt_a = load_sprite("a", a_id, x=x0_a).set_z_index(-4)
            swap_anims.append(FadeIn(nxt_a, run_time=pose_rt))
            to_remove.append((a_mob, nxt_a))
            new_a = nxt_a
        if b_id is not None:
            nxt_b = load_sprite("b", b_id, x=x0_b).set_z_index(-4)
            swap_anims.append(FadeIn(nxt_b, run_time=pose_rt))
            to_remove.append((b_mob, nxt_b))
            new_b = nxt_b
        scene.play(*swap_anims, run_time=pose_rt, **kw)
        for old_m, new_m in to_remove:
            scene.remove(old_m)
            if new_m not in scene.mobjects:
                scene.add(new_m)
            new_m.set_z_index(-5)

        slide_anims = []
        if abs(dx_a) > 1e-4:
            slide_anims.append(new_a.animate(run_time=slide_rt, rate_func=smooth).shift(RIGHT * dx_a))
            new_a._anchor_x = x1_a
        if abs(dx_b) > 1e-4:
            slide_anims.append(new_b.animate(run_time=slide_rt, rate_func=smooth).shift(RIGHT * dx_b))
            new_b._anchor_x = x1_b
        if extra:
            slide_anims.append(AnimationGroup(*extra, run_time=slide_rt))
        if slide_anims:
            scene.play(*slide_anims, **kw)
        return new_a, new_b

    anims = []
    to_remove = []
    max_rt = 0.0

    if a_id is not None:
        pose_rt = min(swap_time, run_time)
        nxt_a = load_sprite("a", a_id, x=x1_a).set_z_index(-4)
        anims.append(FadeIn(nxt_a, run_time=pose_rt))
        anims.append(
            Succession(
                Animation(a_mob, run_time=pose_rt),
                FadeOut(a_mob, run_time=0.01),
            )
        )
        max_rt = max(max_rt, pose_rt + 0.01)
        to_remove.append((a_mob, nxt_a))
        new_a = nxt_a
    elif abs(dx_a) > 1e-4:
        anims.append(a_mob.animate(run_time=run_time, rate_func=smooth).shift(RIGHT * dx_a))
        a_mob._anchor_x = x1_a
        max_rt = max(max_rt, run_time)

    if b_id is not None:
        pose_rt = min(swap_time, run_time)
        nxt_b = load_sprite("b", b_id, x=x1_b).set_z_index(-4)
        anims.append(FadeIn(nxt_b, run_time=pose_rt))
        anims.append(
            Succession(
                Animation(b_mob, run_time=pose_rt),
                FadeOut(b_mob, run_time=0.01),
            )
        )
        max_rt = max(max_rt, pose_rt + 0.01)
        to_remove.append((b_mob, nxt_b))
        new_b = nxt_b
    elif abs(dx_b) > 1e-4:
        anims.append(b_mob.animate(run_time=run_time, rate_func=smooth).shift(RIGHT * dx_b))
        b_mob._anchor_x = x1_b
        max_rt = max(max_rt, run_time)

    if extra:
        anims.append(AnimationGroup(*extra, run_time=run_time))
        max_rt = max(max_rt, run_time)

    if anims:
        scene.play(*anims, **kw)
    for old_m, new_m in to_remove:
        scene.remove(old_m)
        if new_m not in scene.mobjects:
            scene.add(new_m)
        new_m.set_z_index(-5)
    if run_time - max_rt > 0.01:
        scene.wait(run_time - max_rt)
    return new_a, new_b


def picture(path):
    im = ImageMobject(path)
    im.scale_to_fit_width(config.frame_width)
    if im.height < config.frame_height:
        im.scale_to_fit_height(config.frame_height)
    return im


def px(im, x, y):  # pixel (x, y) on the picture -> point in the scene
    H, W = im.pixel_array.shape[0], im.pixel_array.shape[1]
    return im.get_corner(UL) + RIGHT * (x / W) * im.width + DOWN * (y / H) * im.height


def px_shifted(im, x, y):
    """Scene point for an unshifted picture pixel (x, y), accounting for crop/shift and scale."""
    return px(im, x + getattr(im, "_x_offset_px", 0), y)


def pt(im, pic_id, key):
    """Scene point for a landmark in redo/landmarks.json, accounting for crop/shift and scale."""
    x, y = L[pic_id][key]
    return px_shifted(im, x, y)


def load_pic(pic_id):
    im = picture(str(IMG_DIR / f"{pic_id}.png"))
    im.move_to(ORIGIN)
    im.set_z_index(-5)
    im._pic_id = pic_id
    im._x_offset_px = 0
    return im


def load_p4():
    """Load p4 side-profile shifted right to open clean space on the left for ear overlays."""
    arr = _load_rgba("p4")
    H, W, _ = arr.shape
    shift_px = int(round(P4_SHIFT_U * W))
    bg = np.median(arr[:24, :24, :3].reshape(-1, 3), axis=0).astype(np.uint8)
    shifted = np.empty_like(arr)
    shifted[:, :, :3] = bg
    shifted[:, :, 3] = 255
    shifted[:, shift_px:, :] = arr[:, :W - shift_px, :]
    im = ImageMobject(shifted)
    im.scale_to_fit_width(config.frame_width)
    if im.height < config.frame_height:
        im.scale_to_fit_height(config.frame_height)
    im.move_to(ORIGIN).set_z_index(-5)
    im._pic_id = "p4"
    im._x_offset_px = shift_px
    return im


def point(x, y):
    return np.array([x, y, 0.0])


def ink_line(start, end, color=TEXT, width=5):
    return Line(point(*start), point(*end), color=color, stroke_width=width).set_cap_style(CapStyleType.ROUND)


def solid(vertices, color=TEXT):
    return Polygon(*[point(*v) for v in vertices], stroke_width=0, fill_color=color, fill_opacity=1)


def floor_track():
    return Line(
        point(-6.52, FLOOR_Y), point(6.52, FLOOR_Y),
        color=FLOOR_EDGE, stroke_width=2.2, stroke_opacity=0.30,
    ).set_z_index(1)


def boundary(x, width=RING_W, opacity=0.16):
    return Ellipse(
        width=width, height=RING_H, color=GREEN, stroke_width=4.5,
        stroke_opacity=0.88, fill_color=GREEN, fill_opacity=opacity,
    ).move_to(point(x, RING_Y)).set_z_index(2)


def make_tag():
    return scope_tag(size=28, color=TEXT).shift(LEFT * 0.18).set_z_index(12)


def hallway(a_id="p1", b_id=None, *, ax=STUDENT_X, bx=CLASSMATE_X, ring_width=RING_W):
    """Build the carried hallway world with independently anchored Person A and Person B sprites."""
    b_pic = a_id if b_id is None else b_id
    a = load_sprite("a", a_id, x=ax)
    b = load_sprite("b", b_pic, x=bx)
    track = floor_track()
    ring = boundary(ax, ring_width)
    other_ring = boundary(CLASSMATE_X, RING_W)
    tag = make_tag()
    return a, b, track, ring, other_ring, tag


def banner(text, color=TEXT, *, size=36, y=BANNER_Y):
    return fit_text(text, max_w=11.0, size=size, color=color, min_size=28, max_lines=1).move_to(point(0, y)).set_z_index(12)


def word_tile(label=None, at=(0.0, 0.45)):
    if label:
        message = chip(label, BLUE, size=30, fill_opacity=0.20)
    else:
        box = RoundedRectangle(
            width=2.16, height=1.08, corner_radius=0.18,
            color=BLUE, stroke_width=3.5, fill_color=BLUE, fill_opacity=0.34,
        )
        lines = VGroup(
            ink_line((-0.70, 0.19), (0.72, 0.19), BLUE, 6.5),
            ink_line((-0.70, -0.19), (0.34, -0.19), BLUE, 6.5),
        )
        message = VGroup(box, lines)
    return message.move_to(point(*at)).set_z_index(6)


def check_mark(color, width=0.68):
    mark = VMobject(color=color, stroke_width=8).set_points_as_corners([
        point(-0.30, 0), point(-0.08, -0.20), point(0.35, 0.25),
    ])
    return mark.set_cap_style(CapStyleType.ROUND).scale_to_fit_width(width).set_z_index(8)


def cross_mark(color=RED, size=0.60):
    mark = VGroup(
        ink_line((-0.28, -0.28), (0.28, 0.28), color, 7),
        ink_line((-0.28, 0.28), (0.28, -0.28), color, 7),
    )
    return mark.scale_to_fit_width(size).set_z_index(8)


def arrow_path(start, end, color, angle=0.5, width=5):
    path = ArcBetweenPoints(point(*start), point(*end), angle=angle, color=color, stroke_width=width)
    direction = path.get_end() - path.point_from_proportion(0.95)
    norm = np.linalg.norm(direction)
    unit = direction / (norm if norm > 1e-6 else 1.0)
    back = path.get_end() - 0.24 * unit
    normal = np.array([-unit[1], unit[0], 0.0])
    tip = solid([(p[0], p[1]) for p in (path.get_end(), back + 0.13 * normal, back - 0.13 * normal)], color)
    return VGroup(path, tip).set_z_index(6)


def draw_arrow(arrow):
    return Succession(Create(arrow[0], run_time=0.86), FadeIn(arrow[1], run_time=0.14))


def trace(arrow, color):
    token = Dot(arrow[0].get_start(), radius=0.18, color=color).set_z_index(9)
    return Succession(
        FadeIn(token, run_time=0.11),
        MoveAlongPath(token, arrow[0], run_time=0.76),
        FadeOut(token, run_time=0.13),
    )


def lean_cue(a_mob):
    back = pt(a_mob, a_mob._pic_id, "student_back_mid")
    head_back = pt(a_mob, a_mob._pic_id, "student_head_back")
    start = (back[0] - 0.92, back[1] + 0.08)
    end = (head_back[0] - 1.88, head_back[1] - 0.34)
    return arrow_path(start, end, GOLD, angle=-0.35, width=7)


def mouth_wave_pos(mob):
    key = "student_mouth" if mob._side == "a" else "classmate_mouth"
    m = pt(mob, mob._pic_id, key)
    dx = 0.32 if mob._side == "a" else -0.44
    return (m[0] + dx, m[1] + 0.04)


def gesture_cue(b_mob):
    tip = pt(b_mob, b_mob._pic_id, "classmate_fingertips_right")
    return arrow_path((tip[0] - 0.30, tip[1] - 0.58), (tip[0] - 0.60, tip[1] + 0.36), GOLD, -0.36, width=5.5)


def head_center(mob):
    role = "student" if mob._side == "a" else "classmate"
    face = pt(mob, mob._pic_id, f"{role}_face_center")
    top = pt(mob, mob._pic_id, f"{role}_head_top")
    chin = pt(mob, mob._pic_id, f"{role}_chin")
    cx = 0.60 * face[0] + 0.40 * top[0]
    cy = 0.50 * face[1] + 0.50 * (0.5 * (top[1] + chin[1]))
    return np.array([cx, cy, 0.0])


def headphone_halo(a_mob):
    band_top = pt(a_mob, a_mob._pic_id, "headphones_band_top")
    return Arc(
        radius=0.88, start_angle=0.55, angle=2.04,
        color=GOLD, stroke_width=5.5, arc_center=band_top + DOWN * 0.38,
    ).set_z_index(7)


def tone_rings(at, color=GOLD, facing=-1, radii=(0.24, 0.45, 0.68)):
    return VGroup(*[
        Arc(
            radius=r, start_angle=-0.66 if facing == 1 else PI - 0.66, angle=1.32,
            arc_center=point(*at), color=color, stroke_width=4.8,
        )
        for r in radii
    ]).set_z_index(6)


def floor_spacing():
    left, right, height = -2.15, 2.15, -2.42
    return VGroup(
        ink_line((left, height), (right, height), GOLD, 4.8),
        ink_line((left, height - 0.16), (left, height + 0.16), GOLD, 4.8),
        ink_line((right, height - 0.16), (right, height + 0.16), GOLD, 4.8),
    ).set_z_index(6)


def smooth_trace(pts, color=TEXT, width=3.8, opacity=0.82):
    """Soft glowing internal anatomical nerve path."""
    core = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
    core.set_points_smoothly([np.array(p, dtype=float) for p in pts])
    glow = core.copy().set_stroke(color=color, width=width * 2.5, opacity=opacity * 0.28)
    return VGroup(glow, core).set_z_index(6)


def draw_trace(tr, run_time=0.8):
    return AnimationGroup(Create(tr[0]), Create(tr[1]), run_time=run_time)


def send_pulses(scene, traces, seconds=1.5, color=TEXT, scale=0.82, *, during=()):
    """Send synchronized luminous comet pulses along one or more smooth_trace paths."""
    progress = ValueTracker(0.0)

    def comets():
        f = progress.get_value()
        g = VGroup()
        for tr in traces:
            core = tr[1]
            for i in range(5, -1, -1):
                u = float(np.clip(f * 1.18 - i * 0.030, 0.0, 1.0))
                env = min(1.0, u * 16.0, (1.0 - u) * 16.0)
                if env <= 0.01:
                    continue
                pos = core.point_from_proportion(u)
                r = max(0.02, (0.115 - i * 0.012) * scale)
                g.add(Dot(pos, radius=r, color=color, fill_opacity=env * (0.88 - i * 0.12), stroke_width=0))
            u0 = float(np.clip(f * 1.18, 0.0, 1.0))
            env0 = min(1.0, u0 * 16.0, (1.0 - u0) * 16.0)
            if env0 > 0.01:
                pos0 = core.point_from_proportion(u0)
                g.add(Dot(pos0, radius=0.22 * scale, color=color, fill_opacity=0.24 * env0, stroke_width=0))
                g.add(Dot(pos0, radius=0.055 * scale, color=WHITE, fill_opacity=0.95 * env0, stroke_width=0))
        g.set_z_index(8)
        return g

    mob = always_redraw(comets)
    scene.add(mob)
    scene.play(progress.animate.set_value(1.0), *during, run_time=seconds, rate_func=linear)
    scene.remove(mob)


def ear_sound_waves_travel(scene, origin, receiver, seconds=0.95, count=3, spread=0.30):
    """Travelling white acoustic wavefronts approaching the outer ear opening from open space."""
    progress = ValueTracker(0.0)
    dist = float(np.linalg.norm(receiver - origin))
    direction = angle_of_vector(receiver - origin)

    def fronts():
        g = VGroup()
        for i in range(count):
            frac = float(np.clip(1.25 * progress.get_value() - 0.12 * i, 0.0, 1.02))
            op = min(1.0, frac * 10.0, (1.02 - frac) * 10.0)
            if op <= 0.01 or frac <= 0.02:
                continue
            r = max(0.05, dist * frac)
            arc_spread = min(spread, 0.34 / max(r, 0.45))
            arc = Arc(
                radius=r, start_angle=direction - arc_spread, angle=2 * arc_spread,
                arc_center=origin, color=TEXT, stroke_width=4.0, stroke_opacity=0.88 * op,
            )
            g.add(arc)
        g.set_z_index(6)
        return g

    mob = always_redraw(fronts)
    scene.add(mob)
    scene.play(progress.animate.set_value(1.0), run_time=seconds, rate_func=linear)
    scene.remove(mob)


def p4_sensory_rig(p4_img, zoomed=False):
    """Landmark-calibrated anatomical overlays for shifted img/p4.png."""
    inner_ear = pt(p4_img, "p4", "inner_ear")
    ear_opening = pt(p4_img, "p4", "ear_opening")
    ear_pinna = pt(p4_img, "p4", "ear_pinna")

    eye_front = pt(p4_img, "p4", "eye_front")
    # Place eye-receptor marker posteriorly inside the orbit at the retina, clear of the visible cornea/eye surface.
    eye_retina = px_shifted(p4_img, 616, 372)

    # Subtle schematic receptor marker just inside the ear canal (not a solid earbud).
    ear_marker = VGroup(
        Circle(
            radius=0.10, color=TEXT, stroke_width=2.6, stroke_opacity=0.90,
            fill_color=TEAL, fill_opacity=0.22,
        ),
        Dot(ORIGIN, radius=0.028, color=TEXT, fill_opacity=0.92),
    ).move_to(inner_ear).set_z_index(7)

    # Subtle schematic receptor marker at the posterior eye/retina, matching ear_marker.
    eye_marker = VGroup(
        Circle(
            radius=0.09, color=TEXT, stroke_width=2.4, stroke_opacity=0.90,
            fill_color=TEAL, fill_opacity=0.22,
        ),
        Dot(ORIGIN, radius=0.026, color=TEXT, fill_opacity=0.92),
    ).move_to(eye_retina).set_z_index(7)

    # Incoming white speech-vibration arcs placed cleanly in open dark space to the left of the head at ear level,
    # curving rightward toward the ear with a subtle directional arrowhead (never touching cheek or face).
    wave_origin = np.array([-5.35, ear_opening[1], 0.0])
    wave_center = np.array([-5.45, ear_opening[1], 0.0])
    wave_tip = solid(
        [
            (-3.76, ear_opening[1]),
            (-3.96, ear_opening[1] + 0.095),
            (-3.96, ear_opening[1] - 0.095),
        ],
        TEXT,
    ).set_fill(opacity=0.90)
    ear_waves = VGroup(
        *[
            Arc(
                radius=r, start_angle=-0.36, angle=0.72,
                arc_center=wave_center, color=TEXT, stroke_width=3.6, stroke_opacity=0.62 + 0.14 * idx,
            )
            for idx, r in enumerate((0.76, 1.06, 1.36))
        ],
        wave_tip,
    ).set_z_index(6)

    # Clean callout from lower-left "Ear receptors" label directly to the inner-ear canal marker.
    ear_label_anchor = point(-3.80, -1.42)
    inner_ear_zoomed = P4_PIVOT + P4_ZOOM * (inner_ear - P4_PIVOT)
    leader_u = (inner_ear - ear_label_anchor) / np.linalg.norm(inner_ear - ear_label_anchor)
    leader_uz = (inner_ear_zoomed - ear_label_anchor) / np.linalg.norm(inner_ear_zoomed - ear_label_anchor)
    ear_leader_unzoomed = Line(
        ear_label_anchor, inner_ear - 0.14 * leader_u,
        color=TEXT, stroke_width=2.2, stroke_opacity=0.58,
    ).set_z_index(5)
    ear_leader_zoomed = Line(
        ear_label_anchor, inner_ear_zoomed - (0.14 * P4_ZOOM) * leader_uz,
        color=TEXT, stroke_width=2.2, stroke_opacity=0.58,
    ).set_z_index(5)
    ear_leader = ear_leader_zoomed.copy() if zoomed else ear_leader_unzoomed.copy()

    # Clean callout from upper-right "Eye receptors" label directly to the eye/retina receptor marker.
    eye_label_anchor = point(3.22, 2.15)
    eye_retina_zoomed = P4_PIVOT + P4_ZOOM * (eye_retina - P4_PIVOT)
    eye_lu = (eye_retina - eye_label_anchor) / np.linalg.norm(eye_retina - eye_label_anchor)
    eye_luz = (eye_retina_zoomed - eye_label_anchor) / np.linalg.norm(eye_retina_zoomed - eye_label_anchor)
    eye_leader_unzoomed = Line(
        eye_label_anchor, eye_retina - 0.13 * eye_lu,
        color=TEXT, stroke_width=2.2, stroke_opacity=0.58,
    ).set_z_index(5)
    eye_leader_zoomed = Line(
        eye_label_anchor, eye_retina_zoomed - (0.13 * P4_ZOOM) * eye_luz,
        color=TEXT, stroke_width=2.2, stroke_opacity=0.58,
    ).set_z_index(5)
    eye_leader = eye_leader_zoomed.copy() if zoomed else eye_leader_unzoomed.copy()

    # Crisp white light rays with inward arrowheads converging from open right space into the front of the eye.
    def _inward_light_ray(dy_start, dy_end):
        p0 = point(2.90, eye_front[1] + dy_start)
        p1 = eye_front + np.array([0.12, dy_end, 0.0])
        vec = p1 - p0
        unit = vec / np.linalg.norm(vec)
        normal = np.array([-unit[1], unit[0], 0.0])
        shaft = Line(
            p0, p1 - 0.14 * unit,
            color=TEXT, stroke_width=3.4, stroke_opacity=0.90,
        ).set_cap_style(CapStyleType.ROUND)
        tip = solid(
            [(p[0], p[1]) for p in (p1, p1 - 0.19 * unit + 0.075 * normal, p1 - 0.19 * unit - 0.075 * normal)],
            TEXT,
        ).set_fill(opacity=0.92)
        return VGroup(shaft, tip)

    light_rays = VGroup(*[
        _inward_light_ray(dy_start, dy_end)
        for dy_start, dy_end in ((0.22, 0.06), (-0.02, 0.0), (-0.26, -0.06))
    ]).set_z_index(6)

    # Internal cranial nerve pathways: auditory routes inward/upward from inner ear into temporal brain without looping
    # behind the ear; optic runs smoothly posteriorly from retina back to the posterior visual cortex.
    auditory_nerve = smooth_trace(
        [inner_ear, px_shifted(p4_img, 530, 376), px_shifted(p4_img, 546, 322)],
        color=TEXT, width=3.8, opacity=0.82,
    )
    optic_nerve = smooth_trace(
        [eye_retina, px_shifted(p4_img, 572, 360), px_shifted(p4_img, 512, 342), px_shifted(p4_img, 464, 306)],
        color=TEXT, width=3.8, opacity=0.82,
    )

    # Schematic brain seated anatomically inside the cranium using head_overlays.brain_shape,
    # lowered and expanded forward behind the forehead while clearing the brow and eye.
    p4_head_lm = {**L["p4"], "heart": L["p4"]["sternum_top"]}
    brain_glow = brain_shape(px_shifted, p4_img, p4_head_lm, color=TEXT, opacity=0.24, stroke=3.0).set_z_index(5)
    brain_shift = px_shifted(p4_img, 552, 278) - px_shifted(p4_img, 535.2, 272.6)
    brain_glow.stretch(1.14, dim=0).stretch(1.19, dim=1).shift(brain_shift)

    if zoomed:
        for mob in (ear_marker, eye_marker, ear_waves, light_rays, auditory_nerve, optic_nerve, brain_glow):
            mob.scale(P4_ZOOM, about_point=P4_PIVOT)

    # Stationary side labels and top label above the head.
    def side_label(text, x, y):
        lbl = T(text, size=32, color=TEXT).move_to(point(x, y))
        rule = Line(LEFT * 0.65, RIGHT * 0.65, color=TEXT, stroke_width=2.8, stroke_opacity=0.55)
        rule.next_to(lbl, DOWN, buff=0.16)
        return VGroup(lbl, rule).set_z_index(12)

    ear_lbl = side_label("Ear receptors", -5.25, -1.45)
    eye_lbl = side_label("Eye receptors", 4.65, 2.15)
    context_lbl = T("Context and memory", size=34, color=TEXT).move_to(point(-0.80, 3.30)).set_z_index(12)

    return {
        "ear_opening": ear_opening,
        "ear_pinna": ear_pinna,
        "wave_origin": wave_origin,
        "ear_marker": ear_marker,
        "eye_marker": eye_marker,
        "ear_waves": ear_waves,
        "ear_leader": ear_leader,
        "ear_leader_zoomed": ear_leader_zoomed,
        "eye_leader": eye_leader,
        "eye_leader_zoomed": eye_leader_zoomed,
        "light_rays": light_rays,
        "auditory_nerve": auditory_nerve,
        "optic_nerve": optic_nerve,
        "brain_glow": brain_glow,
        "ear_lbl": ear_lbl,
        "eye_lbl": eye_lbl,
        "context_lbl": context_lbl,
    }


def thought_pair():
    """Two crossed-out nonverbal cue icons: missing audible tone (left) and missing posture (right)."""
    def no_badge(glyph, caption_text, at):
        cx, cy = at
        ring = Circle(
            radius=0.48, color=RED, stroke_width=4.0,
            fill_color=RED, fill_opacity=0.14,
        )
        slash = ink_line((-0.33, 0.33), (0.33, -0.33), RED, 4.5)
        badge = VGroup(ring, glyph, slash).move_to(point(cx, cy))
        lbl = T(caption_text, 22, RED).next_to(ring, DOWN, buff=0.15)
        return VGroup(badge, lbl)

    speaker = solid(
        [(-0.24, -0.07), (-0.13, -0.07), (-0.01, -0.17), (-0.01, 0.17), (-0.13, 0.07), (-0.24, 0.07)],
        GOLD,
    )
    waves = VGroup(
        Arc(radius=0.13, start_angle=-0.65, angle=1.30, arc_center=point(0.01, 0.0), color=GOLD, stroke_width=3.6),
        Arc(radius=0.24, start_angle=-0.65, angle=1.30, arc_center=point(0.01, 0.0), color=GOLD, stroke_width=3.6),
    )
    tone_glyph = VGroup(speaker, waves)

    head = Circle(radius=0.095, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to(point(-0.02, 0.18))
    torso = RoundedRectangle(
        width=0.30, height=0.23, corner_radius=0.10,
        stroke_width=0, fill_color=GOLD, fill_opacity=1,
    ).move_to(point(-0.02, -0.08))
    arm = ink_line((0.11, -0.02), (0.26, 0.10), GOLD, 4.8)
    posture_glyph = VGroup(head, torso, arm)

    return VGroup(
        no_badge(tone_glyph, "tone", (-1.28, 1.50)),
        no_badge(posture_glyph, "posture", (1.28, 1.50)),
    ).set_z_index(7)


def face_cue_bracket(center, size=1.10):
    """Minimal gold corner brackets framing the real illustrated face."""
    c = np.array(center, dtype=float)
    h = size / 2.0
    arm = 0.24
    corners = VGroup()
    for sx in (-1, 1):
        for sy in (-1, 1):
            p0 = c + np.array([sx * h, sy * (h - arm), 0.0])
            p1 = c + np.array([sx * h, sy * h, 0.0])
            p2 = c + np.array([sx * (h - arm), sy * h, 0.0])
            m = VMobject(color=GOLD, stroke_width=4.5, stroke_opacity=0.85).set_points_as_corners([p0, p1, p2])
            corners.add(m)
    return corners.set_z_index(7)


def plan(at, alternate=False, color=BLUE, scale_factor=0.95):
    bars = VGroup(*[
        RoundedRectangle(
            width=w, height=0.15, corner_radius=0.07,
            stroke_width=0, fill_color=color, fill_opacity=1,
        ).move_to(point(-0.39 + w / 2, 0.33 - 0.32 * i))
        for i, w in enumerate((0.80, 0.38, 0.62) if alternate else (0.38, 0.80, 0.62))
    ])
    card = RoundedRectangle(
        width=1.18, height=1.30, corner_radius=0.16,
        color=color, stroke_width=3, fill_color=color, fill_opacity=0.30,
    )
    return VGroup(card, bars).scale(scale_factor).move_to(point(*at)).set_z_index(7)


def space_bar():
    desk_edge = RoundedRectangle(
        width=2.48, height=0.88, corner_radius=0.12, color=GREEN,
        stroke_width=3, fill_color=GREEN, fill_opacity=0.28,
    )
    span = VGroup(
        ink_line((-0.90, 0.0), (0.90, 0.0), GREEN, 5),
        ink_line((-0.90, -0.17), (-0.90, 0.17), GREEN, 5),
        ink_line((0.90, -0.17), (0.90, 0.17), GREEN, 5),
    )
    return VGroup(desk_edge, span).move_to(point(0.0, -0.35)).set_z_index(7)


def sketchbook():
    cover = RoundedRectangle(
        width=1.40, height=1.74, corner_radius=0.14, color=GREEN,
        stroke_width=4.5, fill_color=FLOOR_FILL, fill_opacity=1,
    )
    spine = ink_line((-0.42, -0.84), (-0.42, 0.84), GREEN, 3.2).set_stroke(opacity=0.85)
    rings = VGroup(*[
        RoundedRectangle(
            width=0.30, height=0.11, corner_radius=0.055,
            color=TEXT, stroke_width=3.0, fill_color=SLATE, fill_opacity=1,
        ).move_to(point(-0.70, ry))
        for ry in (-0.58, -0.29, 0.0, 0.29, 0.58)
    ])
    label_box = RoundedRectangle(
        width=0.76, height=0.46, corner_radius=0.07,
        color=GREEN, stroke_width=2.8, fill_color=SLATE, fill_opacity=1,
    ).move_to(point(0.14, 0.24))
    label_lines = VGroup(
        ink_line((-0.11, 0.31), (0.39, 0.31), TEXT, 3.0),
        ink_line((-0.11, 0.17), (0.25, 0.17), TEXT, 3.0),
    )
    bookmark = Polygon(
        point(0.22, -0.87), point(0.46, -0.87),
        point(0.46, -1.14), point(0.34, -1.03), point(0.22, -1.14),
        color=GREEN, stroke_width=2.5, fill_color=GREEN, fill_opacity=0.85,
    )
    return VGroup(bookmark, cover, spine, rings, label_box, label_lines).move_to(point(0.0, -0.25)).set_z_index(7)


def prediction_card():
    card = question_card(
        "Is the high-five enough?", ("○  yes", "○  no"),
        y=3.25, size=44, chip_size=34,
    )
    card.question.set_x(0)
    card.chips.arrange(RIGHT, buff=0.45).move_to(point(-0.65, 2.05))
    card.set_z_index(12)
    return card


def consent_gate(opened, center=(0.0, -0.15), scale_factor=0.92):
    """Immediately legible permission badge: bold green checkmark circle or red X circle."""
    color = GREEN if opened else RED
    outer = Circle(
        radius=1.08, color=color, stroke_width=6.5,
        fill_color=color, fill_opacity=0.22 if opened else 0.20,
    )
    inner = Circle(
        radius=0.86, color=color, stroke_width=2.4,
        stroke_opacity=0.45, fill_opacity=0.0,
    )
    mark = check_mark(color, 1.02) if opened else cross_mark(color, 0.86)
    mark.move_to(ORIGIN)
    return VGroup(outer, inner, mark).scale(scale_factor).move_to(point(*center)).set_z_index(7)


def calculator(at=(-1.25, -0.55)):
    case = RoundedRectangle(
        width=1.28, height=1.64, corner_radius=0.16, color=TEXT,
        stroke_width=4, fill_color=FLOOR_FILL, fill_opacity=1,
    )
    display = RoundedRectangle(
        width=0.86, height=0.26, corner_radius=0.05,
        color=TEXT, stroke_width=2.5, fill_color=SLATE, fill_opacity=1,
    ).move_to(UP * 0.45)
    keys = VGroup(*[
        Dot(point(0.33 * col, 0.05 - row * 0.27), radius=0.058, color=TEXT)
        for col in (-1, 0, 1) for row in range(3)
    ])
    return VGroup(case, display, keys).move_to(point(*at)).set_z_index(7)


def calendar_page(at=(1.05, -0.55)):
    cover = RoundedRectangle(
        width=1.06, height=1.14, corner_radius=0.11, color=TEXT,
        stroke_width=4, fill_color=FLOOR_FILL, fill_opacity=1,
    )
    header = ink_line((-0.52, 0.20), (0.52, 0.20), TEXT, 3)
    tabs = VGroup(
        ink_line((-0.26, 0.40), (-0.26, 0.66), TEXT, 5),
        ink_line((0.26, 0.40), (0.26, 0.66), TEXT, 5),
    )
    days = VGroup(*[
        Dot(point(col * 0.23, 0.01 - 0.24 * row), radius=0.044, color=TEXT)
        for col in (-1, 0, 1) for row in range(2)
    ])
    return VGroup(cover, header, tabs, days).move_to(point(*at)).set_z_index(7)


class S00Hook(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        a, b, track, ring, _, tag = hallway("p1")
        question = banner("Same step, different reaction?", GOLD, size=40)
        lean = lean_cue(load_sprite("a", "p2", x=STUDENT_X))
        self.add(a, b, track, ring, tag, question)

        self.at("one step closer")
        a, b = transition_cast(
            self, a, b,
            b_id="p2", bx=natural_x("b", "p2"),
            run_time=0.90,
        )

        self.at("feel friendly")
        self.play(ring.animate.set_fill(opacity=0.26), run_time=1.05, rate_func=there_and_back)

        self.at("yet uncomfortable")
        a, b = transition_cast(
            self, a, b,
            a_id="p2",
            extra=(draw_arrow(lean), ring.animate.set_fill(opacity=0.25)),
            run_time=1.15,
        )

        self.at("Or why")
        tile = word_tile(at=(0.0, 0.45))
        # Transition Person B out of her forward-step pose into neutral BEFORE sliding her rightward.
        a, b = transition_cast(
            self, a, b,
            a_id="p1",
            b_id="p1",
            bx=CLASSMATE_X,
            extra=(
                FadeOut(question, run_time=0.30),
                FadeOut(lean, run_time=0.30),
                ring.animate(run_time=0.66).set_fill(opacity=0.16),
            ),
            run_time=0.78,
            swap_time=0.12,
        )
        self.play(FadeIn(tile, shift=RIGHT * 0.70, scale=0.65), run_time=0.45)

        self.at("reading opposite meanings")
        doubt = T("?", 54, RED, weight=BOLD).move_to(point(0.0, 1.65)).set_z_index(12)
        self.play(GrowFromCenter(doubt), run_time=0.65)

        self.at("Everyday choices")
        self.play(
            tile.animate.scale(1.04),
            ring.animate.set_fill(opacity=0.22),
            run_time=0.80,
            rate_func=there_and_back,
        )

        self.at("stop guessing")
        reply = arrow_path((2.05, -0.60), (-2.05, -0.60), TEAL, -0.42, width=8.5)
        self.play(FadeOut(doubt, run_time=0.35), draw_arrow(reply), run_time=0.85)
        self.wait(0.60)
        self.play(FadeOut(reply), run_time=0.30)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Words, Cues, and Everyday Boundaries"
    LESSON = "Communication, Boundaries and Consent"

    def construct(self):
        self.camera.background_color = base_bg()
        a, b, track, ring, _, tag = hallway("p1")
        tile = word_tile(at=(0.0, 0.45))
        title = T(self.TITLE, 46, TEXT, font=TITLE_FONT)
        fit(title, max_w=12.2)
        title.move_to(point(0, BANNER_Y)).set_z_index(12)
        self.add(a, b, track, ring, tag, tile)
        self.play(FadeIn(title), run_time=0.40)
        self.play(
            ring.animate.set_fill(opacity=0.28),
            tile.animate.scale(1.04),
            run_time=1.25,
            rate_func=there_and_back,
        )
        self.play(FadeOut(title), run_time=0.35)


class S02SensesAndChannels(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        a, b, track, ring, _, tag = hallway("p1")
        tile = word_tile(at=(0.0, 0.45))
        self.add(a, b, track, ring, tag, tile)

        self.at("talk pairs two")
        speech = arrow_path((2.05, 2.05), (-2.25, 2.05), BLUE, 0.42, width=8.5)
        self.play(draw_arrow(speech), run_time=1.40)

        self.at("Spoken or written")
        waves = tone_rings(mouth_wave_pos(load_sprite("b", "p3", x=b._anchor_x)), TEXT)
        a, b = transition_cast(
            self, a, b,
            b_id="p3",
            extra=(Create(waves), tile.animate.move_to(point(0.0, -0.85))),
            run_time=1.25,
        )

        self.at("verbal communication")
        verbal = banner("Verbal communication", BLUE)
        self.play(FadeOut(tile), FadeIn(verbal), run_time=0.60)

        self.at("Tone posture", lead=0.25)
        self.play(FadeOut(waves), FadeOut(verbal), FadeOut(speech), run_time=0.28)
        tone = tone_rings(mouth_wave_pos(b), GOLD)
        a, b = transition_cast(
            self, a, b,
            a_id="p3",
            extra=(Create(tone),),
            run_time=0.65,
        )

        self.at("gestures and spacing")
        gesture_arc = gesture_cue(b)
        spacing_bar = floor_spacing()
        self.play(draw_arrow(gesture_arc), Create(spacing_bar), run_time=1.05)

        self.at("nonverbal cues")
        nonverbal = banner("Nonverbal cues", GOLD)
        self.play(FadeIn(nonverbal), run_time=0.50)

        self.at("Inner ear receptors", lead=0.45)
        p4 = load_p4().set_z_index(-4)
        rig = p4_sensory_rig(p4, zoomed=False)
        self.play(
            FadeIn(p4, run_time=0.45),
            FadeOut(track, run_time=0.32),
            FadeOut(ring, run_time=0.32),
            FadeOut(tone, run_time=0.32),
            FadeOut(gesture_arc, run_time=0.32),
            FadeOut(spacing_bar, run_time=0.32),
            FadeOut(nonverbal, run_time=0.32),
            run_time=0.45,
        )
        self.remove(a, b)
        p4.set_z_index(-5)

        self.play(
            FadeIn(rig["ear_lbl"], shift=UP * 0.10),
            Create(rig["ear_leader"]),
            FadeIn(rig["ear_marker"], scale=0.6),
            run_time=0.65,
        )

        self.at("speech vibrations")
        ear_sound_waves_travel(self, rig["wave_origin"], rig["ear_opening"], seconds=0.80, spread=0.30)
        self.play(
            LaggedStart(
                Create(rig["ear_waves"][0]),
                Create(rig["ear_waves"][1]),
                Create(rig["ear_waves"][2]),
                FadeIn(rig["ear_waves"][3]),
                lag_ratio=0.25,
            ),
            run_time=0.55,
        )

        self.at("while eye receptors")
        self.play(
            FadeIn(rig["eye_lbl"], shift=UP * 0.10),
            Create(rig["eye_leader"]),
            FadeIn(rig["eye_marker"], scale=0.6),
            run_time=0.65,
        )

        self.at("respond to light")
        self.play(
            LaggedStart(
                *[Succession(Create(r[0], run_time=0.65), FadeIn(r[1], run_time=0.14)) for r in rig["light_rays"]],
                lag_ratio=0.22,
            ),
            run_time=1.10,
        )

        self.at("Nerves carry both")
        self.play(
            draw_trace(rig["auditory_nerve"], run_time=1.05),
            draw_trace(rig["optic_nerve"], run_time=1.05),
            run_time=1.05,
        )

        self.at("the brain")
        rig["brain_glow"].scale(P4_ZOOM, about_point=P4_PIVOT)
        zoom_targets = [
            p4, rig["ear_marker"], rig["eye_marker"], rig["ear_waves"],
            rig["light_rays"], rig["auditory_nerve"], rig["optic_nerve"],
        ]
        self.play(
            *[m.animate.scale(P4_ZOOM, about_point=P4_PIVOT) for m in zoom_targets],
            Transform(rig["ear_leader"], rig["ear_leader_zoomed"]),
            Transform(rig["eye_leader"], rig["eye_leader_zoomed"]),
            FadeIn(rig["brain_glow"]),
            run_time=1.15,
            rate_func=smooth,
        )

        self.at("context and memory")
        self.play(FadeIn(rig["context_lbl"], shift=UP * 0.08), run_time=0.45)
        send_pulses(
            self,
            (rig["auditory_nerve"], rig["optic_nerve"]),
            seconds=1.50,
            color=TEXT,
            during=(rig["brain_glow"].animate(run_time=1.50, rate_func=there_and_back).scale(1.08),),
        )
        self.finish()


class S03MissingCues(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        p4 = load_p4()
        rig = p4_sensory_rig(p4, zoomed=True)
        p4.scale(P4_ZOOM, about_point=P4_PIVOT)
        tag = make_tag()
        sensory_geo = VGroup(
            rig["ear_marker"], rig["ear_waves"], rig["ear_leader"],
            rig["eye_marker"], rig["eye_leader"], rig["light_rays"],
            rig["auditory_nerve"], rig["optic_nerve"], rig["brain_glow"],
        )
        sensory_lbls = VGroup(rig["ear_lbl"], rig["eye_lbl"], rig["context_lbl"])
        self.add(p4, sensory_geo, sensory_lbls, tag)

        self.at("brain combines both")
        send_pulses(
            self,
            (rig["auditory_nerve"], rig["optic_nerve"]),
            seconds=1.35,
            color=TEXT,
            during=(rig["brain_glow"].animate(run_time=1.35, rate_func=there_and_back).scale(1.07),),
        )

        self.at("missing one channel")
        # Smooth pull-back before revealing the wide hallway (never ghost giant head over wide shot).
        pull_shift = LEFT * 1.60 + DOWN * 0.15
        self.play(
            FadeOut(p4, scale=0.45, shift=pull_shift),
            FadeOut(sensory_geo, scale=0.45, shift=pull_shift),
            FadeOut(sensory_lbls),
            run_time=0.48,
            rate_func=smooth,
        )

        a, b, track, ring, _, _ = hallway("p3")
        tones = tone_rings(mouth_wave_pos(b), GOLD)
        gesture = gesture_cue(b)
        self.play(
            FadeIn(a), FadeIn(b), FadeIn(track), FadeIn(ring),
            FadeIn(tones), FadeIn(gesture),
            run_time=0.42,
        )
        # Land the missing-channel divider and guesswork '?' cue right on "missing one channel invites guesswork".
        divider = DashedLine(
            point(0.0, -2.65), point(0.0, 1.65),
            color=GREY, stroke_width=3.5, dash_length=0.18,
        ).set_z_index(5)
        doubt = T("?", 46, RED, weight=BOLD).move_to(point(0.0, 2.35)).set_z_index(12)
        self.play(
            Create(divider),
            GrowFromCenter(doubt),
            tones.animate.set_stroke(opacity=0.30),
            gesture.animate.set_opacity(0.30),
            run_time=0.65,
        )

        self.at("Written texts keep")
        divider_split = VGroup(
            DashedLine(point(0.0, -2.65), point(0.0, -1.00), color=GREY, stroke_width=3.5, dash_length=0.18),
            DashedLine(point(0.0, 0.25), point(0.0, 1.65), color=GREY, stroke_width=3.5, dash_length=0.18),
        ).set_z_index(5)
        written = chip("written words", BLUE, size=28, fill_opacity=0.20).move_to(point(0.0, -0.38)).set_z_index(12)
        self.play(
            ReplacementTransform(divider, divider_split),
            FadeIn(written, shift=LEFT * 0.30),
            run_time=1.05,
        )
        divider = divider_split

        self.at("but leave out")
        thoughts = thought_pair()
        a, b = transition_cast(
            self, a, b,
            a_id="p1", b_id="p1",
            extra=(
                FadeOut(tones, run_time=0.35),
                FadeOut(gesture, run_time=0.35),
                GrowFromCenter(thoughts[0][0]),
                FadeIn(thoughts[0][1]),
                GrowFromCenter(thoughts[1][0]),
                FadeIn(thoughts[1][1]),
            ),
            run_time=0.80,
        )
        self.remove(thoughts[0][0], thoughts[0][1], thoughts[1][0], thoughts[1][1])
        self.add(thoughts)

        self.at("posture")
        self.play(
            thoughts.animate.scale(1.06),
            doubt.animate.scale(1.08),
            run_time=0.65,
            rate_func=there_and_back,
        )

        self.at("Even face -to -face")
        self.play(
            FadeOut(divider), FadeOut(written), FadeOut(thoughts),
            doubt.animate.move_to(point(0.0, 2.55)),
            run_time=0.70,
        )

        self.at("facial expressions")
        bracket_a = face_cue_bracket(head_center(load_sprite("a", "p3", x=a._anchor_x)))
        bracket_b = face_cue_bracket(head_center(b))
        a, b = transition_cast(
            self, a, b,
            a_id="p3",
            extra=(FadeIn(bracket_a), FadeIn(bracket_b)),
            run_time=0.50,
        )

        self.at("vary widely")
        target_a = head_center(load_sprite("a", "p2", x=a._anchor_x))
        target_b = head_center(load_sprite("b", "p3", x=b._anchor_x))
        a, b = transition_cast(
            self, a, b,
            a_id="p2", b_id="p3",
            extra=(
                bracket_a.animate(run_time=0.20).move_to(target_a),
                bracket_b.animate(run_time=0.20).move_to(target_b),
            ),
            run_time=0.20,
        )
        bracket_a.move_to(target_a)
        bracket_b.move_to(target_b)

        self.at("people and situations")
        target_a = head_center(load_sprite("a", "p8", x=a._anchor_x))
        target_b = head_center(load_sprite("b", "p8", x=b._anchor_x))
        a, b = transition_cast(
            self, a, b,
            a_id="p8", b_id="p8",
            extra=(
                bracket_a.animate(run_time=0.20).move_to(target_a),
                bracket_b.animate(run_time=0.20).move_to(target_b),
            ),
            run_time=0.20,
        )
        bracket_a.move_to(target_a)
        bracket_b.move_to(target_b)

        self.at("cues alone")
        target_a = head_center(load_sprite("a", "p1", x=a._anchor_x))
        target_b = head_center(load_sprite("b", "p1", x=b._anchor_x))
        a, b = transition_cast(
            self, a, b,
            a_id="p1", b_id="p1",
            extra=(
                bracket_a.animate(run_time=0.20).move_to(target_a),
                bracket_b.animate(run_time=0.20).move_to(target_b),
            ),
            run_time=0.20,
        )
        bracket_a.move_to(target_a)
        bracket_b.move_to(target_b)
        self.play(
            doubt.animate.scale(1.14),
            bracket_a.animate.scale(1.05),
            bracket_b.animate.scale(1.05),
            run_time=0.70,
            rate_func=there_and_back,
        )
        rem = self.narration_s - 0.42 - self.elapsed()
        if rem > 0.02:
            self.wait(rem)
        self.play(FadeOut(bracket_a), FadeOut(bracket_b), FadeOut(doubt), run_time=0.38)
        self.finish()


class S04ActiveListening(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        a, b, track, ring, _, tag = hallway("p1")
        self.add(a, b, track, ring, tag)

        self.at("careful listening")
        message = arrow_path((2.15, 1.90), (-2.25, 1.90), BLUE, 0.44, width=8.5)
        a, b = transition_cast(
            self, a, b,
            b_id="p3",
            extra=(draw_arrow(message),),
            run_time=1.15,
        )

        self.at("active listening")
        sent = plan((1.05, -0.10))
        self.play(FadeIn(sent), run_time=0.30)
        self.play(sent.animate.move_to(point(-0.95, -0.10)), run_time=1.30)

        self.at("Staying quiet")
        quiet = chip("Quiet only", TEXT, size=30).move_to(point(0.0, 3.18)).set_z_index(12)
        intended = plan((0.95, -0.10))
        heard = plan((-0.95, -0.10), alternate=True, color=RED)
        self.play(FadeIn(quiet), FadeIn(intended, shift=RIGHT * 0.28), run_time=1.00)

        self.at("never checks")
        self.play(ReplacementTransform(sent, heard), run_time=1.05)

        self.at("Instead focus fully")
        # Person A engages attentively with raised hand gesture while Person B listens calmly.
        a, b = transition_cast(
            self, a, b,
            a_id="p3",
            b_id="p1",
            extra=(FadeOut(quiet),),
            run_time=1.05,
        )

        self.at("restate the main point")
        response = arrow_path((-2.25, -1.35), (2.15, -1.35), TEAL, -0.40, width=8.5)
        paraphrase_waves = tone_rings(mouth_wave_pos(a), TEAL, facing=1, radii=(0.20, 0.36, 0.52))
        a, b = transition_cast(
            self, a, b,
            a_id="p3_speak",
            extra=(draw_arrow(response), Create(paraphrase_waves)),
            run_time=1.55,
        )

        self.at("ask if you got it right")
        echo = plan((-1.15, -1.85), alternate=True, color=TEAL, scale_factor=0.68)
        self.play(FadeIn(echo), run_time=0.30)
        self.play(echo.animate.move_to(point(1.15, -1.85)), run_time=1.00)
        self.play(FadeOut(echo), run_time=0.28)

        self.at("A paraphrase check")
        label = banner("Paraphrase check", TEAL)
        a, b = transition_cast(
            self, a, b,
            a_id="p1",
            b_id="p3",
            extra=(FadeOut(paraphrase_waves), FadeIn(label), trace(message, BLUE)),
            run_time=1.15,
        )

        self.at("catch mix -ups")
        self.play(
            Transform(heard, plan((-0.95, -0.10), color=TEAL)),
            Transform(intended, plan((0.95, -0.10), color=TEAL)),
            run_time=0.80,
        )

        self.at("acts on a guess")
        self.play(FadeOut(message), run_time=0.60)
        rem = self.narration_s - 0.35 - self.elapsed()
        if rem > 0.02:
            self.wait(rem)
        self.play(FadeOut(heard), FadeOut(intended), FadeOut(label), run_time=0.33)
        self.finish()


class S05GuidingIdeaAndBoundaries(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        a, b, track, ring, _, tag = hallway("p1", "p3")
        response = arrow_path((-2.25, -1.35), (2.15, -1.35), TEAL, -0.40, width=8.5)
        self.add(a, b, track, ring, tag, response)

        self.at("clear messages")
        pillar = chip("Clear words", BLUE, size=30, fill_opacity=0.20).move_to(point(0.0, 1.85)).set_z_index(12)
        self.play(FadeIn(pillar, shift=LEFT * 0.45), run_time=1.05)

        self.at("careful listening")
        pillar_listen = chip("Active listening", TEAL, size=30, fill_opacity=0.20).move_to(point(0.0, 1.85)).set_z_index(12)
        self.play(swap(pillar, pillar_listen), trace(response, TEAL), run_time=1.20)

        self.at("respected boundaries")
        pillar_bound = chip("Respected boundaries", GREEN, size=30, fill_opacity=0.20).move_to(point(0.0, 1.85)).set_z_index(12)
        if pillar_bound.width > 4.6:
            pillar_bound.scale_to_fit_width(4.6)
        self.play(
            swap(pillar_listen, pillar_bound),
            Transform(ring, boundary(STUDENT_X, RING_W_WIDE, opacity=0.32).set_stroke(width=6.0)),
            run_time=1.25,
        )

        self.at("coordinate without guessing")
        confirm = check_mark(TEAL, 0.78).move_to(point(0.0, 0.15))
        self.play(Create(confirm), run_time=0.95)

        self.at("Boundary is")
        label = caption("Personal boundary", size=28, color=TEXT, y=-3.54).set_x(STUDENT_X).set_z_index(12)
        a, b = transition_cast(
            self, a, b,
            b_id="p1",
            extra=(FadeOut(response), FadeOut(confirm), FadeOut(pillar_bound), FadeIn(label)),
            run_time=1.05,
        )

        self.at("space belongings time")
        limits = boxed_label(
            "Space · belongings\nTime · privacy", color=GREEN, size=28,
            pad=0.26, fill_opacity=0.26,
        ).move_to(point(0.0, 2.50)).set_z_index(12)
        limits.label.set_color(TEXT)
        self.play(
            FadeIn(limits),
            ring.animate.set_stroke(width=8.5).set_fill(opacity=0.45),
            run_time=1.60,
        )

        self.at("or privacy")
        self.play(ring.animate.set_stroke(width=4.5).set_fill(opacity=0.16), run_time=0.95)

        self.at("Wanting arms length")
        spacing = space_bar()
        space_label = banner("Space", GREEN)
        self.play(Create(spacing), FadeOut(limits), run_time=0.65)
        self.play(FadeIn(space_label), run_time=0.45)

        self.at("keeping a sketchbook")
        notebook = sketchbook()
        private_label = banner("Belongings and privacy", GREEN)
        self.play(ReplacementTransform(spacing, notebook), swap(space_label, private_label), run_time=1.25)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        a, b, track, ring, _, tag = hallway("p1", ring_width=RING_W_WIDE)
        notebook = sketchbook()
        private_label = banner("Belongings and privacy", GREEN)
        boundary_label = caption("Personal boundary", size=28, color=TEXT, y=-3.54).set_x(STUDENT_X).set_z_index(12)
        self.add(a, b, track, ring, tag, notebook, private_label, boundary_label)

        self.at("Personal limits can change")
        self.play(
            FadeOut(notebook), FadeOut(private_label), FadeOut(boundary_label),
            Transform(ring, boundary(STUDENT_X, RING_W)),
            run_time=1.20,
        )

        self.at("a teammate enjoys")
        p5 = load_pic("p5").set_z_index(-5)
        p5_feet_raw = px(p5, *L["p5"]["pair_feet_center"])
        # Match standing head/body height rather than total bounding-box height, letting raised hands extend higher.
        p5.scale(1.11, about_point=point(p5_feet_raw[0], FLOOR_Y))
        ax_p5 = px(p5, *L["p5"]["student_feet_center"])[0]
        bx_p5 = px(p5, *L["p5"]["classmate_feet_center"])[0]
        p5_feet = px(p5, *L["p5"]["pair_feet_center"])
        self.play(
            a.animate.shift(RIGHT * (ax_p5 - a._anchor_x)),
            b.animate.shift(RIGHT * (bx_p5 - b._anchor_x)),
            Transform(ring, boundary(p5_feet[0], RING_W_HIGHFIVE, opacity=0.18)),
            run_time=0.75,
            rate_func=smooth,
        )
        self.remove(a, b)
        self.add(p5)

        self.at("right after a win")
        self.play(ring.animate.set_fill(opacity=0.28), run_time=1.05, rate_func=there_and_back)

        self.at("Minutes later")
        bx_halt = natural_x("b", "p6")
        a = load_sprite("a", "p6", x=STUDENT_X).set_z_index(-5)
        b = load_sprite("b", "p6", x=bx_halt + 0.60).set_z_index(-5)
        self.remove(p5, ring)
        ring = boundary(STUDENT_X, RING_W)
        self.add(a, b, ring)
        self.play(
            b.animate.shift(LEFT * 0.60),
            run_time=0.65,
            rate_func=smooth,
        )
        b._anchor_x = bx_halt

        self.at("carrying books")
        # Settle Person B into a halted, weight-planted stance before the question and thinking pause.
        a, b = transition_cast(
            self, a, b,
            b_id="p1",
            extra=(ring.animate(rate_func=there_and_back).set_fill(opacity=0.22),),
            run_time=0.65,
        )

        self.at("lean away")
        cue = lean_cue(a)
        self.play(draw_arrow(cue), run_time=1.05)

        self.at("Does that earlier")
        card = prediction_card()
        self.play(FadeIn(card.question), run_time=0.70)

        self.at("whether stepping close")
        self.play(FadeIn(card.chips[0]), FadeIn(card.chips[1]), run_time=0.90)

        self.at("fits their boundary")
        self.play(ring.animate.set_fill(opacity=0.22), run_time=1.55, rate_func=there_and_back)
        self.finish()


class S07PredictPause(NarratedScene):
    def construct(self):
        self.camera.background_color = base_bg()
        a, b, track, ring, _, tag = hallway("p6", "p1", ax=STUDENT_X, bx=natural_x("b", "p6"))
        cue = lean_cue(a)
        card = prediction_card()
        ring._t = 0.0

        def neutral_shimmer(mob, dt):
            mob._t += dt
            s = 0.5 - 0.5 * np.cos(1.6 * mob._t)
            mob.set_fill(opacity=0.15 + 0.07 * s)
            mob.set_stroke(width=4.3 + 0.6 * s)

        b._t = 0.0
        b._base_h = b.height
        b._base_bottom = b.get_bottom()[1]
        breath_omega = (4.0 * PI / self.narration_s) if self.narration_s > 0.5 else 1.6

        def gentle_breath(mob, dt):
            mob._t += dt
            s = 0.5 - 0.5 * np.cos(breath_omega * mob._t)
            mob.stretch_to_fit_height(mob._base_h * (1.0 + 0.005 * s))
            mob.shift(UP * (mob._base_bottom - mob.get_bottom()[1]))

        ring.add_updater(neutral_shimmer)
        b.add_updater(gentle_breath)
        self.add(a, b, track, ring, tag, cue, card)
        self.wait(self.narration_s)


class S08Reveal(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        a, b, track, ring, _, tag = hallway("p6", "p1", ax=STUDENT_X, bx=natural_x("b", "p6"))
        cue = lean_cue(a)
        card = prediction_card()
        yes, no = card.chips
        self.add(a, b, track, ring, tag, cue, card)

        # Spoken "No." lands right at t = 0.0 s.
        selected = chip("●  no", TEAL, size=34, fill_opacity=0.60).move_to(no.get_center()).set_z_index(12)
        selected[1].set_color(TEXT)
        self.remove(no)
        self.add(selected)
        self.play(selected.animate.scale(1.06), run_time=0.65, rate_func=there_and_back)

        self.at("boundaries shift")
        # Person B is already in her neutral weight-planted stance before stepping smoothly back to the right.
        dx_b = CLASSMATE_X - b._anchor_x
        self.play(
            b.animate(run_time=0.80, rate_func=smooth).shift(RIGHT * dx_b),
            ring.animate(run_time=0.80, rate_func=there_and_back).set_fill(opacity=0.26),
            run_time=0.80,
        )
        b._anchor_x = CLASSMATE_X

        self.at("the moment")
        self.play(FadeOut(card.question), FadeOut(yes), FadeOut(selected), run_time=0.65)

        self.at("Wordless cues")
        self.play(cue[0].animate.set_stroke(width=10.5), run_time=1.05, rate_func=there_and_back)

        self.at("wearing headphones")
        self.play(FadeOut(cue), run_time=0.25)
        a, b = transition_cast(
            self, a, b,
            a_id="p7",
            run_time=0.80,
        )

        self.at("signal a limit")
        # Open gold cue arc floating cleanly above the illustrated headband.
        halo = headphone_halo(a)
        self.play(Create(halo), ring.animate.set_fill(opacity=0.34), run_time=1.15)

        self.at("cues can still be misread")
        doubt = boxed_label("?", color=RED, size=72, pad=0.40, fill_opacity=0.28).move_to(point(0.0, 0.70)).set_z_index(12)
        self.play(FadeIn(doubt), FadeOut(halo), ring.animate.set_fill(opacity=0.16), run_time=1.00)

        self.at("checking directly", lead=0.15)
        self.play(FadeOut(doubt), run_time=0.28)
        question = arrow_path((2.10, 1.65), (-2.20, 1.65), TEAL, 0.44, width=8.5)
        a, b = transition_cast(
            self, a, b,
            a_id="p1", b_id="p3",
            extra=(draw_arrow(question),),
            run_time=0.88,
        )
        lab = banner("Ask directly", TEAL)
        self.play(FadeIn(lab), run_time=0.50)
        self.finish()


class S09ConsentRules(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        a, b, track, ring, _, tag = hallway("p1", "p3")
        question = arrow_path((2.10, 1.65), (-2.20, 1.65), TEAL, 0.44, width=8.5)
        ask = banner("Ask directly", TEAL)
        self.add(a, b, track, ring, tag, question, ask)

        self.at("Checking directly")
        permission_tile = word_tile(at=(1.10, -1.15)).scale(0.75)
        self.play(FadeIn(permission_tile), run_time=0.35)
        self.play(permission_tile.animate.move_to(point(-1.10, -1.15)), run_time=1.15)

        self.at("everyday consent")
        consent = banner("Everyday consent", TEAL)
        self.play(swap(ask, consent), FadeOut(permission_tile), run_time=0.75)

        self.at("Consent is clear")
        self.play(ring.animate.set_fill(opacity=0.36), run_time=0.60)

        self.at("freely given permission", lead=0.45)
        reply = arrow_path((-2.20, -1.05), (2.10, -1.05), GREEN, -0.30, width=8.5)
        freely = boxed_label(
            "Freely given", color=GREEN, size=32, pad=0.24, fill_opacity=0.26,
        ).move_to(point(0.0, 0.25)).set_z_index(12)
        self.play(
            FadeIn(freely, run_time=0.35),
            draw_arrow(reply),
            ring.animate(run_time=0.95).set_fill(opacity=0.16),
            run_time=1.05,
        )

        self.at("specific action and scope")
        action = chip("What action?", TEAL, size=30).move_to(point(0.0, 0.25)).set_z_index(12)
        self.play(swap(freely, action), run_time=0.95)

        self.at("Scope means what")
        when = chip("When?", TEAL, size=30).move_to(point(0.0, -1.95)).set_z_index(12)
        self.play(FadeIn(when, scale=0.65), trace(question, TEAL), run_time=1.40)

        self.at("Wait for a clear yes", lead=0.45)
        # Clear all previous overlays completely before introducing the Clear yes graphic.
        self.play(
            FadeOut(reply), FadeOut(question), FadeOut(action), FadeOut(when), FadeOut(consent),
            run_time=0.25,
        )
        gate = consent_gate(True, center=(0.0, -0.15), scale_factor=0.92)
        clear = banner("Clear yes", GREEN, size=40)
        yes_waves = tone_rings(mouth_wave_pos(a), GREEN, facing=1, radii=(0.22, 0.40, 0.58))
        # Swap Person A to her warm, smiling, open-mouth speaking/affirming pose during "Clear yes".
        a, b = transition_cast(
            self, a, b,
            a_id="p3_speak",
            b_id="p1",
            extra=(
                FadeIn(gate, scale=0.88),
                FadeIn(clear),
                Create(yes_waves),
                ring.animate.set_fill(opacity=0.32).set_stroke(width=6.0),
            ),
            run_time=0.50,
        )

        self.at("silence", lead=0.25)
        self.play(FadeOut(yes_waves), run_time=0.18)
        silence = banner("Silence is not yes", RED, size=40)
        barred = consent_gate(False, center=(0.0, -0.15), scale_factor=0.92)
        a, b = transition_cast(
            self, a, b,
            a_id="p8", b_id="p8",
            extra=(
                ReplacementTransform(gate, barred),
                swap(clear, silence, run_time=0.52),
                ring.animate.set_fill(opacity=0.16).set_stroke(width=4.5),
            ),
            run_time=0.55,
        )

        self.at("looking away")
        self.play(barred.animate.scale(1.04), run_time=0.65, rate_func=there_and_back)

        self.at("a shrug")
        self.play(barred[-1].animate.scale(1.16), run_time=0.75, rate_func=there_and_back)
        self.finish()


class S10ScopeAndUpdates(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        a, b, track, ring, _, tag = hallway("p8")
        gate = consent_gate(False, center=(0.0, -0.15), scale_factor=0.92)
        silence = banner("Silence is not yes", RED, size=40)
        self.add(a, b, track, ring, tag, gate, silence)

        self.at("matches the scope")
        scope = banner("Match the scope", TEAL)
        a, b = transition_cast(
            self, a, b,
            a_id="p1", b_id="p3",
            extra=(FadeOut(gate), swap(silence, scope)),
            run_time=1.05,
        )

        self.at("allows updates")
        bookend = arrow_path((2.10, 1.55), (-2.20, 1.55), TEAL, -0.34, width=8.0)
        self.play(draw_arrow(bookend), run_time=1.10)

        self.at("borrow a calculator")
        device = calculator((-1.25, -0.55))
        self.play(FadeOut(bookend), FadeIn(device, shift=UP * 0.24), run_time=0.65)

        self.at("once")
        today = chip("Today only", GREEN, size=30).move_to(point(0.0, 1.75)).set_z_index(12)
        self.play(FadeIn(today), run_time=0.50)

        self.at("does not cover")
        calendar = calendar_page((1.05, -0.55))
        self.play(FadeIn(calendar, shift=UP * 0.22), run_time=0.60)

        self.at("next week")
        blocked = cross_mark(RED, 0.72).move_to(point(-0.10, -0.55))
        next_week = chip("Next week", TEXT, size=30).move_to(point(0.0, 1.75)).set_z_index(12)
        self.play(
            Rotate(calendar, angle=-0.18, rate_func=there_and_back),
            swap(today, next_week),
            FadeIn(blocked),
            run_time=0.95,
        )

        self.at("ongoing permission")
        ongoing = banner("Ask about ongoing use", TEAL, size=34)
        self.play(swap(scope, ongoing), run_time=1.05)

        self.at("And people can update")
        update = banner("Allow updates", TEAL, size=38)
        a, b = transition_cast(
            self, a, b,
            a_id="p3", b_id="p8",
            extra=(
                FadeOut(device), FadeOut(calendar), FadeOut(next_week), FadeOut(blocked),
                swap(ongoing, update),
            ),
            run_time=0.58,
        )

        self.at("update their choice")
        limit = chip("No", BLUE, size=32).move_to(point(-1.45, 1.45)).set_z_index(12)
        no_waves = tone_rings(mouth_wave_pos(a), BLUE, facing=1, radii=(0.20, 0.36, 0.52))
        a, b = transition_cast(
            self, a, b,
            a_id="p3_no",
            extra=(
                FadeIn(limit, shift=RIGHT * 0.28),
                Create(no_waves),
                Transform(ring, boundary(STUDENT_X, RING_W_WIDE, opacity=0.30).set_stroke(width=6.2)),
            ),
            run_time=0.80,
        )

        self.at("accept they're no calmly")
        a, b = transition_cast(
            self, a, b,
            a_id="p1",
            b_id="p1", bx=CLASSMATE_STEPBACK_X,
            extra=(
                FadeOut(no_waves, run_time=0.30),
                ring.animate.set_fill(opacity=0.20).set_stroke(width=4.8),
            ),
            run_time=1.10,
        )

        self.at("without pushing")
        rem = self.narration_s - 0.35 - self.elapsed()
        if rem > 0.02:
            self.wait(rem)
        self.play(FadeOut(update), FadeOut(limit), run_time=0.32)
        self.finish()


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        self.camera.background_color = base_bg()
        a, b, track, ring, other_ring, tag = hallway(
            "p1", ax=STUDENT_X, bx=CLASSMATE_STEPBACK_X, ring_width=RING_W_WIDE,
        )
        self.add(a, b, track, ring, tag)

        self.at("clear words")
        tile = word_tile(at=(0.0, 1.65))
        a, b = transition_cast(
            self, a, b,
            b_id="p3", bx=CLASSMATE_X,
            extra=(FadeIn(tile, shift=LEFT * 0.40),),
            run_time=0.60,
        )

        self.at("with cues")
        cue = tone_rings(mouth_wave_pos(b), GOLD, facing=-1)
        self.play(Create(cue), run_time=0.65)

        self.at("checking meaning aloud")
        response = arrow_path((-2.15, -1.10), (2.15, -1.10), TEAL, -0.34, width=8.0)
        self.play(draw_arrow(response), run_time=1.20)

        self.at("asking permission")
        request = arrow_path((1.35, 0.50), (-2.15, 0.50), TEAL, 0.28, width=8.0)
        self.play(draw_arrow(request), run_time=1.05)

        self.at("replace guesswork")
        checked = plan((0.0, -0.05), color=TEAL, scale_factor=0.78)
        self.play(FadeIn(checked, shift=RIGHT * 0.45), FadeOut(request), run_time=1.15)

        self.at("Boundaries work both ways")
        a, b = transition_cast(
            self, a, b,
            b_id="p1",
            extra=(
                FadeOut(checked),
                FadeOut(cue, run_time=0.30),
                Transform(ring, boundary(STUDENT_X, RING_W)),
            ),
            run_time=0.95,
        )

        self.at("for space")
        self.play(Create(other_ring), run_time=0.90)

        self.at("belongings and privacy")
        self.play(
            ring.animate.set_fill(opacity=0.30).set_stroke(width=6.0),
            other_ring.animate.set_fill(opacity=0.30).set_stroke(width=6.0),
            run_time=1.40,
        )

        self.at("Next how can you")
        self.play(
            FadeOut(tile), FadeOut(response),
            ring.animate.set_fill(opacity=0.16).set_stroke(width=4.5),
            other_ring.animate.set_fill(opacity=0.16).set_stroke(width=4.5),
            run_time=0.80,
        )

        self.at("limit under pressure")
        pressure = solid(
            [(4.95, 0.85), (5.56, 0.28), (5.56, 0.60), (6.28, 0.60),
             (6.28, 1.10), (5.56, 1.10), (5.56, 1.42)],
            RED,
        ).set_opacity(0.78).set_z_index(6)
        self.play(FadeIn(pressure, shift=LEFT * 0.40), run_time=1.05)

        self.at("personal space differ")
        baseline = ink_line((-3.75, -3.68), (3.75, -3.68), FLOOR_EDGE, 3.6).set_z_index(5)
        ticks = [
            ink_line((i * 0.44, -3.68), (i * 0.44, -3.48 if i % 3 == 0 else -3.57), FLOOR_EDGE, 3.6).set_z_index(5)
            for i in range(-8, 9)
        ]
        self.play(
            Create(baseline),
            LaggedStart(*[Create(tk) for tk in ticks], lag_ratio=0.09),
            run_time=1.60,
        )
        self.finish()


class S12End(EndCard):
    LINE = "Clear words, active listening, and consent reduce guesswork about boundaries."
