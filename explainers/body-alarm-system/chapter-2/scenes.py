"""Chapter 2 of The Body's Alarm System: Reading Fast Wires and Slow Hormones.

Finished volunteer illustrations (img/p1.png .. img/p6.png) on a dark-slate #29303C
ground with minimal vector overlays and carried data panels.

Colour map (carried): WHITE cues and brain, ORANGE fast signals and pulse,
BLUE calming branch and slow breathing, GOLD cortisol, GREY reference lines.
"""

import json
import sys  # head_overlays lives in explainers/_pipeline
from pathlib import Path

from head_overlays import brain_shape, body_brain_path

from bp_parts import *
from bp_style import EndCard, SpokenScene, TitleCard

IMG_DIR = Path(__file__).resolve().parent / "img"
with open(Path(__file__).resolve().parent / "redo" / "landmarks.json") as _f:
    L = json.load(_f)

SLATE = "#29303C"
INK = "#18202B"
ANATOMY = "#485563"
VESSEL = "#9DAFBE"
BOARD = "#252E3A"

# Right-hand workspace stays clear of all six poses (p1..p6 occupy leftmost ~40%).
BOARD_LEFT = -1.35
BOARD_RIGHT = 6.62
BOARD_X = (BOARD_LEFT + BOARD_RIGHT) / 2
BODY_CORTISOL = (0.26, 0.44, 0.62)
QUESTION = "Did everyone’s cortisol rise?"
OPTIONS = ("Yes", "No")

# Rounded published group means in the lesson. Negative x slots name stages
# before the end of the test. Only the 0–60 recovery section encodes minutes.
REST = -23
SPEECH = -6
PULSE = ((REST, 68), (SPEECH, 93), (35, 67))
CORTISOL = ((REST, 1.4), (40, 2.0), (60, 1.5))
PULSE_LABELS = ("baseline: 68", "speaking: 93", "35 min after: 67")
CORTISOL_LABELS = ("baseline: 1.4", "40 min: 2.0", "60 min: 1.5")

_P5_SHAPE = None


def _ref_shape():
    global _P5_SHAPE
    if _P5_SHAPE is None:
        _P5_SHAPE = picture(str(IMG_DIR / "p5.png")).pixel_array.shape[:2]
    return _P5_SHAPE


def point(x, y):
    return np.array([x, y, 0.0])


def picture(path):
    im = ImageMobject(path)
    im.scale_to_fit_width(config.frame_width)
    if im.height < config.frame_height:
        im.scale_to_fit_height(config.frame_height)
    return im


def px(im, x, y):   # pixel (x, y) on the picture -> point in the scene
    H, W = getattr(im, "_lm_shape", im.pixel_array.shape[:2])
    return im.get_corner(UL) + RIGHT * (x / W) * im.width + DOWN * (y / H) * im.height


def _anchor_p4_to_p3(im):
    """Anchor p4 to p3's exact head, hair, torso, right arm, cuff, and chair geometry
    so only the mouth, swab, and left-arm region change across seated <-> swab cuts."""
    p3 = picture(str(IMG_DIR / "p3.png"))
    base = p3.pixel_array.copy()
    p4_arr = im.pixel_array.copy()
    if base.shape != p4_arr.shape:
        return im
    H, W = base.shape[:2]
    ys = np.arange(H, dtype=np.float32)[:, None]
    xs = np.arange(W, dtype=np.float32)[None, :]

    def soft_box(x0, x1, y0, y1, f=12.0):
        mx = np.clip((xs - (x0 - f)) / (2.0 * f), 0.0, 1.0) * np.clip(((x1 + f) - xs) / (2.0 * f), 0.0, 1.0)
        my = np.clip((ys - (y0 - f)) / (2.0 * f), 0.0, 1.0) * np.clip(((y1 + f) - ys) / (2.0 * f), 0.0, 1.0)
        return mx * my

    mouth_x, mouth_y = L["p4"]["mouth"]
    m_mouth = soft_box(mouth_x - 36, mouth_x + 48, mouth_y - 20, mouth_y + 50, f=10.0)
    sh_x = L["p3"]["shoulder_left"][0]
    m_arm = soft_box(sh_x - 34, sh_x + 195, mouth_y - 26, L["p3"]["fingertips_left"][1] + 55, f=14.0)

    mask = np.maximum(m_mouth, m_arm)[:, :, None]
    blended = base.astype(np.float32) * (1.0 - mask) + p4_arr.astype(np.float32) * mask
    out = np.clip(np.round(blended), 0, 255).astype(np.uint8)
    anchored = ImageMobject(out)
    anchored.scale_to_fit_width(config.frame_width)
    if anchored.height < config.frame_height:
        anchored.scale_to_fit_height(config.frame_height)
    return anchored


def _prepare_p6(im):
    """Keep p6's cuff air tube intact (extending smoothly off-frame), match p3's proportions,
    and anchor p3's head above the collar so the cut to marching stays on-model."""
    arr = im.pixel_array.copy()
    H, W = arr.shape[:2]
    bg = arr[10, W - 10].copy()

    # 1. Extend ONLY the single dark cuff air tube smoothly past the bottom of the reframed
    # view, sampling strictly below the bent right forearm in pure dark-slate background so
    # forearm skin is never touched or smeared.
    bg_f = bg[:3].astype(np.float32)
    bg_lum = float(bg_f.mean())
    s_l, s_r = int(0.085 * W), int(0.112 * W)

    def _find_dark_tube(y_row):
        band = arr[y_row - 2:y_row + 3, s_l:s_r, :3].astype(np.float32)
        lum = band.mean(axis=-1)
        is_bright = np.any(band > bg_f[None, None, :] + 14.0, axis=-1)
        dark = np.where(is_bright, 0.0, np.maximum(0.0, bg_lum - lum)).mean(axis=0)
        idx = int(np.argmax(dark))
        if dark[idx] < 4.0:
            return None
        peak_d = float(dark[idx])
        l_i = idx
        while l_i > 0 and dark[l_i - 1] > 0.35 * peak_d:
            l_i -= 1
        r_i = idx
        while r_i < len(dark) - 1 and dark[r_i + 1] > 0.35 * peak_d:
            r_i += 1
        x_center = s_l + 0.5 * (l_i + r_i)
        half_w = float(np.clip(0.5 * (r_i - l_i + 1), 2.0, 4.5))
        return x_center, half_w

    y_top_probe = int(0.485 * H)
    y_ref = int(0.500 * H)
    y_bot_probe = int(0.515 * H)
    t_ref = _find_dark_tube(y_ref)
    if t_ref is not None:
        x_c, tube_r = t_ref
        t_top = _find_dark_tube(y_top_probe)
        t_bot = _find_dark_tube(y_bot_probe)
        if t_top is not None and t_bot is not None:
            slope = float(np.clip((t_bot[0] - t_top[0]) / max(1.0, float(y_bot_probe - y_top_probe)), -0.10, 0.10))
        else:
            slope = 0.0
        ix_c = int(round(x_c))
        tube_col = np.median(
            arr[y_ref - 2:y_ref + 3, max(0, ix_c - 1):min(W, ix_c + 2)],
            axis=(0, 1),
        ).astype(np.float32)
        tube_col[:3] = np.maximum(0.0, np.minimum(tube_col[:3], bg_f - 10.0))
        y_ext_end = min(H, int(0.75 * H))
        x_fist_guard = int(0.116 * W)
        clear_pad = int(max(10, round(tube_r * 3.0)))
        for y in range(y_ref, y_ext_end):
            dy = float(y - y_ref)
            x_cur = x_c + slope * (1.0 - np.exp(-dy / max(1.0, 0.08 * H))) * (0.08 * H)
            clear_t = min(1.0, dy / max(1.0, 0.015 * H))
            c_l = max(0, int(round(x_cur)) - clear_pad)
            c_r = min(x_fist_guard, int(round(x_cur)) + clear_pad + 1)
            if c_r > c_l:
                cur_bg = arr[y, c_l:c_r].astype(np.float32)
                safe = ~np.any(cur_bg[:, :3] > bg_f[None, :] + 14.0, axis=-1)
                cur_bg[safe] = cur_bg[safe] * (1.0 - clear_t) + bg.astype(np.float32) * clear_t
                arr[y, c_l:c_r] = np.clip(np.round(cur_bg), 0, 255).astype(np.uint8)
            p_l = max(0, int(np.floor(x_cur - tube_r - 2.0)))
            p_r = min(x_fist_guard, int(np.ceil(x_cur + tube_r + 2.0)) + 1)
            if p_r > p_l:
                xs_seg = np.arange(p_l, p_r, dtype=np.float32)
                dist = np.abs(xs_seg - x_cur)
                alpha = np.clip((tube_r + 0.8 - dist) / 1.4, 0.0, 1.0) * clear_t
                cur_seg = arr[y, p_l:p_r].astype(np.float32)
                blended = cur_seg * (1.0 - alpha[:, None]) + tube_col[None, :] * alpha[:, None]
                arr[y, p_l:p_r] = np.clip(np.round(blended), 0, 255).astype(np.uint8)

    # 2. Reframe waist/mid-thigh-up anchored at neck_midline_bottom to match p3's scale and build.
    p3_head_h = L["p3"]["chin"][1] - L["p3"]["head_top"][1]
    p6_head_h = L["p6"]["chin"][1] - L["p6"]["head_top"][1]
    scale_y = float(p3_head_h) / float(p6_head_h)
    scale_x = scale_y * 1.03
    arr_f = arr.astype(np.float32)
    ys = np.arange(H, dtype=np.float32)
    xs = np.arange(W, dtype=np.float32)
    src_y = L["p6"]["neck_midline_bottom"][1] + (ys - L["p3"]["neck_midline_bottom"][1]) / scale_y
    src_x = L["p6"]["neck_midline_bottom"][0] + (xs - L["p3"]["neck_midline_bottom"][0]) / scale_x
    y0 = np.floor(src_y).astype(np.int32)
    x0 = np.floor(src_x).astype(np.int32)
    wy = (src_y - y0)[:, None, None]
    wx = (src_x - x0)[None, :, None]
    y0c = np.clip(y0, 0, H - 1)
    y1c = np.clip(y0 + 1, 0, H - 1)
    x0c = np.clip(x0, 0, W - 1)
    x1c = np.clip(x0 + 1, 0, W - 1)
    out = (
        arr_f[y0c][:, x0c] * (1.0 - wy) * (1.0 - wx)
        + arr_f[y0c][:, x1c] * (1.0 - wy) * wx
        + arr_f[y1c][:, x0c] * wy * (1.0 - wx)
        + arr_f[y1c][:, x1c] * wy * wx
    )
    oob_y = (src_y < 0) | (src_y > H - 1)
    oob_x = (src_x < 0) | (src_x > W - 1)
    out[oob_y, :] = bg
    out[:, oob_x] = bg
    arr = np.clip(np.round(out), 0, 255).astype(np.uint8)

    # 3. Anchor p3's head/hair/jaw smoothly across the neck so facial structure stays consistent.
    p3 = picture(str(IMG_DIR / "p3.png"))
    p3_arr = p3.pixel_array
    if p3_arr.shape == arr.shape:
        yg = ys[:, None]
        xg = xs[None, :]
        ex = float(L["p3"]["ear"][0])
        tx = float(L["p3"]["throat"][0])
        ny = float(L["p3"]["neck_midline_bottom"][1])
        t_x = np.clip((xg - ex) / max(1.0, tx - ex), 0.0, 1.0)
        y_cut = (ny - 28.0) * (1.0 - t_x) + (ny - 6.0) * t_x
        m_y = np.clip((y_cut + 7.0 - yg) / 14.0, 0.0, 1.0)
        m_x = (
            np.clip((xg - (ex - 98.0)) / 16.0, 0.0, 1.0)
            * np.clip(((tx + 115.0) - xg) / 16.0, 0.0, 1.0)
        )
        head_mask = (m_x * m_y)[:, :, None]
        arr = np.clip(
            np.round(arr.astype(np.float32) * (1.0 - head_mask) + p3_arr.astype(np.float32) * head_mask),
            0, 255,
        ).astype(np.uint8)

    cleaned = ImageMobject(arr)
    cleaned.scale_to_fit_width(config.frame_width)
    if cleaned.height < config.frame_height:
        cleaned.scale_to_fit_height(config.frame_height)
    return cleaned


def load_pose(name):
    im = picture(str(IMG_DIR / f"{name}.png"))
    if name == "p1":
        im._lm_shape = _ref_shape()
    elif name == "p4":
        im = _anchor_p4_to_p3(im)
    elif name == "p6":
        im = _prepare_p6(im)
    return im.move_to(ORIGIN).set_z_index(-10)


def switch_pose(scene, old_im, new_name, *extra_anims, run_time=0.12):
    """Quick fade (<= 0.15 s) to a new full-frame pose without lingering double exposure."""
    new_im = load_pose(new_name).set_z_index(-9)
    scene.play(FadeIn(new_im), *extra_anims, run_time=min(run_time, 0.15))
    scene.remove(old_im)
    new_im.set_z_index(-10)
    return new_im


def cut_pose(scene, old_im, new_name, *extra_anims, run_time=0.35):
    """Instant clean cut to a new full-frame pose (no double-body ghosting)."""
    new_im = load_pose(new_name)
    scene.remove(old_im)
    scene.add(new_im)
    if extra_anims:
        scene.play(*extra_anims, run_time=run_time)
    return new_im


# ------------------------------------------------------------------ anatomical overlays
# All body overlays are placed from redo/landmarks.json via px(im, *L[pose][key]).
def _cased_path(path):
    """Add a subtle dark backing to a body_brain_path curve so it reads over the yellow shirt."""
    casing = path.copy().set_stroke(color=INK, width=path.get_stroke_width() + 3.8, opacity=0.68).set_z_index(2.8)
    path.set_z_index(3.2)
    g = VGroup(casing, path)
    g.core = path
    return g


def draw_trace(trace, run_time=0.6):
    return AnimationGroup(Create(trace[0]), Create(trace[1]), run_time=run_time)


def heart_glow(im, pose_name="p1", radius=0.30):
    c = px(im, *L[pose_name]["heart"])
    back = Circle(radius=radius * 1.12, stroke_width=0, fill_color=INK, fill_opacity=0.56).move_to(c)
    outer = Circle(radius=radius, stroke_width=0, fill_color=ORANGE, fill_opacity=0.38).move_to(c)
    mid = Circle(radius=radius * 0.62, stroke_width=0, fill_color=ORANGE, fill_opacity=0.84).move_to(c)
    spark = Dot(c, radius=radius * 0.24, color="#FFE2C2", fill_opacity=0.95)
    return VGroup(back, outer, mid, spark).set_z_index(6)


def beat_glow(glow, count=3, expansion=1.24):
    def systole(alpha):
        return 0.5 - 0.5 * np.cos(TAU * count * alpha)
    return glow.animate(rate_func=systole).scale(expansion)


def torso_blood_loop(im, pose_name="p1"):
    """Center-torso circulation loop from heart down to mid-torso/adrenal level."""
    lm = L[pose_name]
    p_heart = px(im, *lm["heart"])
    p_chest = px(im, *lm["chest_center"])
    p_spine = px(im, *lm["spine_mid"])
    p_stomach = px(im, *lm["stomach"])
    p_adr_l = px(im, *lm["adrenal_left"])
    p_adr_r = px(im, *lm["adrenal_right"])
    p_adr_mid = 0.50 * p_adr_l + 0.50 * p_adr_r
    pts = [
        p_heart,
        0.55 * p_heart + 0.45 * p_stomach,
        0.25 * p_heart + 0.75 * p_adr_l,
        0.25 * p_spine + 0.75 * p_adr_mid,
        0.35 * p_spine + 0.65 * p_adr_r,
        0.75 * p_spine + 0.25 * p_adr_r,
        0.55 * p_chest + 0.45 * p_spine,
        p_heart,
    ]
    path = VMobject(stroke_color="#FFF0C2", stroke_width=3.6, stroke_opacity=0.95, fill_opacity=0)
    path.set_points_smoothly(pts)
    casing = path.copy().set_stroke(color=INK, width=7.8, opacity=0.84)
    g = VGroup(casing, path).set_z_index(2)
    g.path = path
    return g


def cortisol_dots(loop, fractions=BODY_CORTISOL):
    dots = VGroup(*[
        Dot(loop.path.point_from_proportion(f % 1.0), radius=0.095,
            fill_color=GOLD, fill_opacity=1.0, stroke_color=INK, stroke_width=3.0)
        for f in fractions
    ]).set_z_index(7)
    return dots


def blood_motion(dots, start_fractions, distance, loop):
    def move(group, alpha):
        for dot, start in zip(group, start_fractions):
            dot.move_to(loop.path.point_from_proportion((start + distance * alpha) % 1.0))
    return UpdateFromAlphaFunc(dots, move, rate_func=linear)


def send_pulse(scene, trace, seconds=1.35, color=ORANGE, scale=1.0, *, during=()):
    """Send one luminous comet pulse smoothly along a cased trace's core curve."""
    core = getattr(trace, "core", trace)
    progress = ValueTracker(0.0).set_z_index(-100)

    def comet():
        f = progress.get_value()
        g = VGroup()
        for i in range(5, -1, -1):
            u = float(np.clip(f * 1.16 - i * 0.028, 0.0, 1.0))
            env = min(1.0, u * 16.0, (1.0 - u) * 16.0)
            if env <= 0.01:
                continue
            pos = core.point_from_proportion(u)
            r = max(0.02, (0.11 - i * 0.012) * scale)
            g.add(Dot(pos, radius=r, color=color, fill_opacity=env * (0.92 - i * 0.12), stroke_width=0))
        u0 = float(np.clip(f * 1.16, 0.0, 1.0))
        env0 = min(1.0, u0 * 16.0, (1.0 - u0) * 16.0)
        if env0 > 0.01:
            pos0 = core.point_from_proportion(u0)
            g.add(Dot(pos0, radius=0.20 * scale, color=color, fill_opacity=0.26 * env0, stroke_width=0))
            g.add(Dot(pos0, radius=0.052 * scale, color=WHITE, fill_opacity=0.92 * env0, stroke_width=0))
        if len(g) == 0:
            g.add(Dot(core.point_from_proportion(0.0), radius=0.001, fill_opacity=0, stroke_opacity=0))
        return g.set_z_index(8)

    packet = always_redraw(comet)
    scene.add(packet)
    scene.play(progress.animate(rate_func=linear).set_value(1.0), *during, run_time=seconds)
    scene.remove(packet)


def ripple_ring(scene, center, color, r0=0.14, r1=0.62, seconds=0.80, stroke_w=4.0, *, during=()):
    """A single calm expanding ring that fades out smoothly."""
    p = ValueTracker(0.0).set_z_index(-100)

    def mk():
        v = float(np.clip(p.get_value(), 0.0, 1.0))
        op = (1.0 - v) * min(1.0, v * 8.0)
        return Circle(
            radius=r0 + (r1 - r0) * v, color=color,
            stroke_width=stroke_w * (1.0 - 0.45 * v), stroke_opacity=max(0.0, op),
        ).move_to(center).set_z_index(8)

    mob = always_redraw(mk)
    scene.add(mob)
    scene.play(p.animate.set_value(1.0), *during, run_time=seconds, rate_func=rush_from)
    scene.remove(mob)


def cuff_glow(im, pose_name="p3"):
    lm = L[pose_name]
    c = px(im, *lm["cuff_center"])
    top = px(im, *lm["cuff_top"])
    bot = px(im, *lm["cuff_bottom"])
    outer_e = px(im, *lm["cuff_outer_edge"])
    inner_e = px(im, *lm["cuff_inner_edge"])
    w = float(np.linalg.norm(inner_e - outer_e)) * 1.04
    h = float(np.linalg.norm(top - bot)) * 1.04
    ang = float(np.arctan2(inner_e[1] - outer_e[1], inner_e[0] - outer_e[0]))
    halo = RoundedRectangle(width=w, height=h, corner_radius=0.16,
                            stroke_color=ORANGE, stroke_width=9.0, stroke_opacity=0.26,
                            fill_opacity=0).rotate(ang).move_to(c)
    rim = RoundedRectangle(width=w, height=h, corner_radius=0.16,
                           stroke_color=ORANGE, stroke_width=3.6, stroke_opacity=0.95,
                           fill_color=ORANGE, fill_opacity=0.12).rotate(ang).move_to(c)
    return VGroup(halo, rim).set_z_index(5)


def swab_highlight(im, pose_name="p4"):
    lm = L[pose_name]
    tip = px(im, *lm["swab_tip"])
    center = px(im, *lm["swab_center"])
    handle = px(im, *lm["swab_handle"])
    span = float(np.linalg.norm(handle - tip))
    ang = float(np.arctan2(handle[1] - tip[1], handle[0] - tip[0]))
    halo = Ellipse(width=max(0.70, span * 1.50), height=0.32, stroke_width=0, fill_color=GOLD,
                   fill_opacity=0.26).rotate(ang).move_to(center)
    rim = Ellipse(width=max(0.56, span * 1.22), height=0.24, stroke_color=GOLD, stroke_width=2.8,
                  stroke_opacity=0.92, fill_opacity=0).rotate(ang).move_to(center)
    return VGroup(halo, rim).set_z_index(5)


def chest_breath_glow(im, pose_name="p3"):
    lm = L[pose_name]
    c = px(im, *lm["chest_center"])
    lung_r = px(im, *lm["lung_right"])
    lung_l = px(im, *lm["lung_left"])
    lung_span = float(np.linalg.norm(lung_l - lung_r))
    ow = max(0.86, lung_span * 0.90)
    oh = ow * 0.80
    cyan = "#CBEFFF"
    outer_case = Ellipse(width=ow, height=oh, stroke_color=INK, stroke_width=6.2,
                         stroke_opacity=0.55, fill_opacity=0)
    outer = Ellipse(width=ow, height=oh, stroke_color=cyan, stroke_width=2.8,
                    stroke_opacity=0.92, fill_opacity=0)
    inner_case = Ellipse(width=ow * 0.60, height=oh * 0.61, stroke_color=INK, stroke_width=5.2,
                         stroke_opacity=0.45, fill_opacity=0)
    inner = Ellipse(width=ow * 0.60, height=oh * 0.61, stroke_color=BLUE, stroke_width=2.4,
                    stroke_opacity=0.90, fill_opacity=0)
    left_arc = Arc(radius=ow * 0.31, start_angle=0.68 * PI, angle=0.64 * PI,
                   stroke_color=cyan, stroke_width=2.2, stroke_opacity=0.80).shift(LEFT * 0.08)
    right_arc = Arc(radius=ow * 0.31, start_angle=-0.32 * PI, angle=0.64 * PI,
                    stroke_color=cyan, stroke_width=2.2, stroke_opacity=0.80).shift(RIGHT * 0.08)
    return VGroup(outer_case, inner_case, outer, inner, left_arc, right_arc).move_to(c).set_z_index(5)


# ------------------------------------------------------------------ gauges, icons & panels
def alarm_gauge(label, color, y, value, x=3.55):
    """A schematic gauge bar. The fill has one tracker and stays inside its track."""
    frame = RoundedRectangle(width=5.40, height=1.60, corner_radius=0.20, fill_color=BOARD,
                             fill_opacity=1, stroke_color=VESSEL, stroke_width=1.8).move_to(point(x, y))
    heading = fit_text(label, max_w=4.85, size=31, min_size=28, color=color).move_to(point(x, y + 0.30))
    track = RoundedRectangle(width=4.68, height=0.64, corner_radius=0.12, stroke_width=0,
                             fill_color="#101820", fill_opacity=1).move_to(point(x, y - 0.30))
    left = track.get_left() + RIGHT * 0.07
    level = ValueTracker(value).set_z_index(-100)

    def fill():
        width = max(0.08, 4.54 * float(np.clip(level.get_value(), 0.0, 1.0)))
        return RoundedRectangle(
            width=width, height=0.50, corner_radius=min(0.10, width / 2),
            stroke_width=0, fill_color=color, fill_opacity=1,
        ).move_to(left + RIGHT * width / 2)

    gauge = VGroup(frame, heading, track)
    gauge.heading = heading
    gauge.track = track
    gauge.level = level
    gauge.bar = always_redraw(fill)
    return gauge


def clocks(fast, slow):
    upper = alarm_gauge("Fast signals · seconds", ORANGE, 1.48, fast)
    lower = alarm_gauge("Cortisol · tens of minutes", GOLD, -0.46, slow)
    return upper, lower


def crossed_needle():
    center = point(3.55, -2.35)
    syringe = VGroup(
        RoundedRectangle(width=0.38, height=1.04, corner_radius=0.06,
                         stroke_color=VESSEL, stroke_width=3, fill_color=BOARD, fill_opacity=1),
        Line(point(0, 0.52), point(0, 0.86)),
        Line(point(-0.20, 0.86), point(0.20, 0.86)),
        Line(point(0, -0.52), point(0, -1.0)),
    ).set_stroke(VESSEL, width=3).scale(0.78).rotate(-PI / 3).move_to(center)
    ring = Circle(radius=0.80, color="#E05A5A", stroke_width=5.5).move_to(center)
    slash = Line(center + UL * 0.565, center + DR * 0.565, color="#E05A5A", stroke_width=6.5)
    strike = VGroup(ring, slash).set_z_index(6)
    return syringe, strike


def tag():
    return scope_tag(size=28, color=TEXT)


def board(top, bottom, left=BOARD_LEFT, right=BOARD_RIGHT):
    return RoundedRectangle(
        width=right - left, height=top - bottom, corner_radius=0.20,
        stroke_color=VESSEL, stroke_width=1.8, fill_color=BOARD, fill_opacity=1,
    ).move_to(point((left + right) / 2, (top + bottom) / 2))


def left_text(text, x, y, color=TEXT, size=28):
    return T(text, size, color).move_to(point(0, y)).align_to(point(x, y), LEFT)


def outline_shape(start, curves, color=GREY, fill=ANATOMY, stroke=2.5):
    shape = VMobject(stroke_color=color, stroke_width=stroke, fill_color=fill, fill_opacity=1)
    shape.start_new_path(point(*start))
    for control_a, control_b, end in curves:
        shape.add_cubic_bezier_curve_to(point(*control_a), point(*control_b), point(*end))
    shape.close_path()
    return shape


def data_panel(kind, *, focus=False):
    """One board per measurement, using the same recovery x transform in every view."""
    is_pulse = kind == "pulse"
    if focus:
        top, bottom, y0, y1, yr = 1.77, -3.40, -2.76, 0.94, (1.0, 2.3)
    elif is_pulse:
        top, bottom, y0, y1, yr = 3.40, 0.51, 1.32, 2.78, (60, 100)
    else:
        top, bottom, y0, y1, yr = 0.31, -2.77, -1.95, -0.40, (1.0, 3.4)

    color = ORANGE if is_pulse else GOLD
    readings, labels = (PULSE, PULSE_LABELS) if is_pulse else (CORTISOL, CORTISOL_LABELS)
    heading = "Heart rate (bpm)" if is_pulse else "Salivary cortisol (ng/mL)"
    count = "248 adults" if is_pulse else "246 adults"
    frame = board(top, bottom).set_z_index(-2)
    header_y = top - 0.34 if is_pulse else (top - 0.36 if focus else top - 0.32)
    title = left_text(heading, BOARD_LEFT + 0.36, header_y, color, 30).set_z_index(5)
    sample = T(count, 28, TEXT).move_to(point(5.52, header_y)).set_z_index(5)
    plot = Plot(box=(-0.88, 6.26, y0, y1), xr=(-31, 72), yr=yr, color=VESSEL, stroke=2).set_z_index(-0.2)
    baseline_y = readings[0][1]
    baseline = DashedLine(plot.pt(-29, baseline_y), plot.pt(70, baseline_y), dash_length=0.115,
                          dashed_ratio=0.55, color=GREY, stroke_width=2.7).set_z_index(-0.2)

    marks = VGroup(*[Dot(plot.pt(x, y), radius=0.107, color=color, stroke_color=SLATE,
                        stroke_width=2) for x, y in readings]).set_z_index(4)
    if is_pulse:
        ann_base = T(labels[0], 24, TEXT)
        ann_base.move_to(point(0, 1.99)).align_to(point(-0.82, 1.99), LEFT)
        ann_speak = left_text(labels[1], 1.14, 2.52, TEXT, size=25)
        ann_35 = T(labels[2], 24, TEXT).move_to(point(marks[2].get_x(), 2.03))
        annotations = VGroup(ann_base, ann_speak, ann_35).set_z_index(5)
    elif focus:
        annotations = VGroup(
            left_text(labels[0], -0.70, plot.pt(REST, 1.4)[1] + 0.47, color),
            T(labels[1], 33, color).move_to(marks[1].get_center() + UP * 0.48),
            T(labels[2], 28, color).move_to(marks[2].get_center() + UP * 0.50),
        ).set_z_index(5)
    else:
        ann_base = T(labels[0], 24, TEXT)
        ann_base.move_to(point(0, -1.22)).align_to(point(-0.82, -1.22), LEFT)
        ann_40 = T(labels[1], 25, TEXT).move_to(point(marks[1].get_x(), -0.76))
        ann_60 = T(labels[2], 25, TEXT).move_to(point(marks[2].get_x(), -1.20))
        annotations = VGroup(ann_base, ann_40, ann_60).set_z_index(5)

    early = Polygon(
        plot.pt(0, yr[0]) + UP * 0.035, plot.pt(20, yr[0]) + UP * 0.035,
        plot.pt(20, yr[1]), plot.pt(0, yr[1]),
        stroke_width=0, fill_color=GOLD, fill_opacity=0.22,
    ).set_z_index(-1.5)
    early_y = 0.52 * early.get_top()[1] + 0.48 * baseline.get_y()
    early_label = VGroup(
        T("early", 25, TEXT),
        T("checks", 25, TEXT),
    ).arrange(DOWN, buff=0.05).move_to(point(early.get_x(), early_y)).set_z_index(5)
    tick_slots = (REST, 0, 20, 40) if focus else (0, 20, 40, 60)
    ticks = VGroup(*[
        Line(plot.pt(t, yr[0]), plot.pt(t, yr[0]) + UP * 0.12, color=VESSEL, stroke_width=2.2)
        for t in tick_slots
    ]).set_z_index(-0.2)
    if focus:
        axis_labels = VGroup(
            T("baseline", 25, TEXT).move_to(point(plot.pt(REST, yr[0])[0], -3.08)),
            T("0", 25, TEXT).move_to(point(plot.pt(0, yr[0])[0], -3.08)),
            T("20", 25, TEXT).move_to(point(plot.pt(20, yr[0])[0], -3.08)),
            T("40 min", 25, TEXT).move_to(point(plot.pt(40, yr[0])[0], -3.08)),
        ).set_z_index(5)
    elif is_pulse:
        tick_y, title_y = 1.09, 0.72
        after_x = plot.pt(30, yr[0])[0]
        axis_labels = VGroup(
            *[T(str(t), 24, TEXT).move_to(point(plot.pt(t, yr[0])[0], tick_y)) for t in (0, 20, 40, 60)],
            T("Minutes after test", 24, TEXT).move_to(point(after_x, title_y)),
        ).set_z_index(5)
    else:
        tick_y, title_y = -2.18, -2.55
        after_x = plot.pt(30, yr[0])[0]
        axis_labels = VGroup(
            *[T(str(t), 24, TEXT).move_to(point(plot.pt(t, yr[0])[0], tick_y)) for t in (0, 20, 40, 60)],
            T("Minutes after test", 24, TEXT).move_to(point(after_x, title_y)),
        ).set_z_index(5)
    chart = VGroup(frame, plot, title, sample, ticks)
    chart.frame, chart.plot, chart.title, chart.sample, chart.ticks = frame, plot, title, sample, ticks
    chart.baseline, chart.marks, chart.annotations = baseline, marks, annotations
    chart.early, chart.early_label, chart.axis_labels = early, early_label, axis_labels
    return chart


def show_chart(scene, chart, *, early=False, axis_labels=False, points=(0, 1, 2)):
    scene.add(chart.frame)
    if early:
        scene.add(chart.early)
    scene.add(chart.plot, chart.title, chart.sample, chart.ticks, chart.baseline)
    if axis_labels:
        scene.add(chart.axis_labels)
    if early:
        scene.add(chart.early_label)
    for index in points:
        scene.add(chart.marks[index], chart.annotations[index])


def study_display(scene):
    upper, lower = data_panel("pulse"), data_panel("cortisol")
    show_chart(scene, upper, axis_labels=True)
    show_chart(scene, lower, early=True, axis_labels=True)
    return upper, lower


def ring_at(mark, color, radius=0.20):
    return Circle(radius=radius, color=color, stroke_width=3).move_to(mark).set_z_index(3)


def prediction_card():
    card = question_card(QUESTION, OPTIONS, y=2.95, color=TEXT, size=38, chip_size=31,
                         max_w=7.5, left=BOARD_LEFT + 0.45)
    for option, label, x in zip(card.chips, OPTIONS, (BOARD_X - 1.38, BOARD_X + 1.38)):
        button = boxed_label(label, TEXT, size=31, box=(2.20, 0.64), min_size=28,
                             fill_opacity=0.47)
        option.become(button.move_to(point(x, 2.28)))
    return card


def prediction_picture(scene):
    pose = load_pose("p3")
    chart = data_panel("cortisol", focus=True)
    card = prediction_card()
    highlight = ring_at(chart.marks[1], GOLD, 0.21)
    scene.add(pose)
    show_chart(scene, chart, axis_labels=True, points=(0, 1))
    scene.add(highlight, card.question, card.chips)
    return pose, chart, highlight, card


def math_strip():
    return boxed_label("Change = reading − baseline", size=28, min_size=26, color=TEXT,
                       pad=0.18, fill_opacity=0.15).move_to(point(1.48, -3.28))


def equation_terms(words):
    row = VGroup(*[T(word, 33, TEXT) for word in words]).arrange(RIGHT, buff=0.22)
    return row.move_to(point(BOARD_X, -3.26))


def observation_band(chart, index, color, opacity=0.55, *, half_w=0.36, top=None, bottom=None):
    """A momentary backlight under the one observation being introduced."""
    x = chart.marks[index].get_x()
    left = max(chart.plot.x0, x - half_w)
    right = min(chart.plot.x1, x + half_w)
    band_bottom = chart.plot.y0 + 0.045 if bottom is None else max(chart.plot.y0 + 0.045, bottom)
    band_top = chart.plot.y1 if top is None else min(chart.plot.y1, top)
    return Rectangle(
        width=right - left, height=max(0.10, band_top - band_bottom), stroke_width=0,
        fill_color=color, fill_opacity=opacity,
    ).move_to(point((left + right) / 2, (band_top + band_bottom) / 2)).set_z_index(-1)


def vertical_diff_bracket(chart, index, color=GOLD):
    """Vertical difference bar and bracket between a point and its dashed baseline."""
    mark_c = chart.marks[index].get_center()
    base_pt = np.array([mark_c[0], chart.baseline.get_y(), 0.0])
    h = max(0.04, abs(mark_c[1] - base_pt[1]))
    bar = Rectangle(
        width=0.32, height=h, stroke_width=0,
        fill_color=color, fill_opacity=0.30,
    ).move_to((base_pt + mark_c) / 2).set_z_index(-1)
    stem = Line(base_pt, mark_c, color=color, stroke_width=3.6).set_z_index(3)
    cap_b = Line(base_pt + LEFT * 0.14, base_pt + RIGHT * 0.14, color=color, stroke_width=3.2).set_z_index(3)
    cap_t = Line(mark_c + LEFT * 0.14, mark_c + RIGHT * 0.14, color=color, stroke_width=3.2).set_z_index(3)
    return VGroup(bar, stem, cap_b, cap_t)


def baseline_shimmer(chart, tracker):
    p0 = chart.baseline.get_left()
    p1 = chart.baseline.get_right()

    def mk():
        t = float(np.clip(tracker.get_value(), 0.0, 1.0))
        env = max(0.0, float(np.sin(PI * t)))
        a = max(0.0, t - 0.18)
        b = min(1.0, t + 0.18)
        if b - a < 1e-4:
            b = min(1.0, a + 1e-4)
        full_glow = Line(p0, p1, color=WHITE, stroke_width=6.0, stroke_opacity=0.18 * env)
        full_core = Line(p0, p1, color=VESSEL, stroke_width=2.8, stroke_opacity=0.38 * env)
        glint = Line(p0 + (p1 - p0) * a, p0 + (p1 - p0) * b,
                     color=WHITE, stroke_width=4.0, stroke_opacity=0.62 * env)
        return VGroup(full_glow, full_core, glint).set_z_index(-0.1)

    return always_redraw(mk)


def compare_baselines(scene, upper, lower, seconds=1.55):
    progress = ValueTracker(0.0).set_z_index(-100)
    shimmers = (baseline_shimmer(upper, progress), baseline_shimmer(lower, progress))
    scene.add(*shimmers)
    scene.play(progress.animate.set_value(1.0), run_time=seconds, rate_func=linear)
    scene.remove(*shimmers)


def add_measurement(scene, chart, index, color, *extra_anims):
    mark = chart.marks[index]
    halo = ring_at(mark, color, radius=0.14)
    scene.play(GrowFromCenter(mark), *extra_anims, run_time=0.50)
    scene.add(halo)
    scene.play(
        halo.animate.scale(2.15).set_stroke(opacity=0),
        FadeIn(chart.annotations[index]),
        run_time=0.46,
    )
    scene.remove(halo)


def expand_comparison(chart):
    bottom = chart.plot.pt(40, CORTISOL[0][1])
    top = chart.marks[1].get_center()
    difference = Rectangle(width=1.48, height=top[1] - bottom[1], stroke_width=0,
                           fill_color=GOLD, fill_opacity=0.55)
    return difference.move_to((bottom + top) / 2).set_z_index(-1)


def cuff_closeup():
    """Clean schematic upper-arm cuff wrapped around a subtle tapered arm contour."""
    # Subtle schematic upper-arm silhouette passing vertically through the cuff.
    arm_fill = VMobject(stroke_width=0, fill_color="#364252", fill_opacity=0.88)
    arm_fill.start_new_path(point(-0.56, 0.94))
    arm_fill.add_cubic_bezier_curve_to(point(-0.57, 0.28), point(-0.52, -0.32), point(-0.43, -0.88))
    arm_fill.add_line_to(point(0.43, -0.88))
    arm_fill.add_cubic_bezier_curve_to(point(0.52, -0.32), point(0.57, 0.28), point(0.56, 0.94))
    arm_fill.close_path()

    arm_left = VMobject(stroke_color=VESSEL, stroke_width=2.6, stroke_opacity=0.85, fill_opacity=0)
    arm_left.set_points_smoothly([point(-0.56, 0.94), point(-0.55, 0.04), point(-0.43, -0.88)])
    arm_right = VMobject(stroke_color=VESSEL, stroke_width=2.6, stroke_opacity=0.85, fill_opacity=0)
    arm_right.set_points_smoothly([point(0.56, 0.94), point(0.55, 0.04), point(0.43, -0.88)])

    # Wrapped cylindrical cuff band with gently bowed top/bottom rims.
    band = VMobject(stroke_color=ORANGE, stroke_width=3.6, fill_color=ANATOMY, fill_opacity=1)
    band.start_new_path(point(-0.70, 0.50))
    band.add_cubic_bezier_curve_to(point(-0.34, 0.38), point(0.34, 0.38), point(0.70, 0.50))
    band.add_cubic_bezier_curve_to(point(0.74, 0.16), point(0.72, -0.18), point(0.66, -0.48))
    band.add_cubic_bezier_curve_to(point(0.32, -0.60), point(-0.32, -0.60), point(-0.66, -0.48))
    band.add_cubic_bezier_curve_to(point(-0.72, -0.18), point(-0.74, 0.16), point(-0.70, 0.50))
    band.close_path()

    # Subtle curved wrap lines and Velcro overlap flap seam.
    wrap_hi = VMobject(stroke_color=ORANGE, stroke_width=1.8, stroke_opacity=0.62, fill_opacity=0)
    wrap_hi.set_points_smoothly([point(-0.64, 0.18), point(0.0, 0.09), point(0.64, 0.18)])
    wrap_lo = VMobject(stroke_color=ORANGE, stroke_width=1.8, stroke_opacity=0.62, fill_opacity=0)
    wrap_lo.set_points_smoothly([point(-0.62, -0.18), point(0.0, -0.27), point(0.62, -0.18)])

    flap = VMobject(stroke_color=ORANGE, stroke_width=2.2, stroke_opacity=0.85,
                    fill_color=BOARD, fill_opacity=0.35)
    flap.start_new_path(point(0.28, 0.43))
    flap.add_cubic_bezier_curve_to(point(0.46, 0.45), point(0.58, 0.47), point(0.68, 0.49))
    flap.add_cubic_bezier_curve_to(point(0.72, 0.16), point(0.70, -0.18), point(0.64, -0.47))
    flap.add_cubic_bezier_curve_to(point(0.54, -0.51), point(0.42, -0.53), point(0.26, -0.55))
    flap.add_cubic_bezier_curve_to(point(0.30, -0.20), point(0.31, 0.12), point(0.28, 0.43))
    flap.close_path()

    # Flexible curved air hose exiting the lower-left cuff edge.
    port = RoundedRectangle(width=0.14, height=0.14, corner_radius=0.04,
                            stroke_color=ORANGE, stroke_width=2.0,
                            fill_color=BOARD, fill_opacity=1).move_to(point(-0.38, -0.56))
    tube = VMobject(stroke_color=VESSEL, stroke_width=3.8, fill_opacity=0)
    tube.set_points_smoothly([point(-0.38, -0.62), point(-0.42, -0.82), point(-0.58, -1.00)])

    return VGroup(arm_fill, arm_left, arm_right, tube, band, flap, wrap_hi, wrap_lo, port).move_to(
        point(BOARD_X, 0.45)
    ).set_z_index(3)


def pulse_waves(cuff, seconds, number):
    start = cuff.get_center() + LEFT * 1.95
    waves = []
    for _ in range(number):
        front = AnnularSector(inner_radius=0.58, outer_radius=0.94, angle=1.82, start_angle=-0.91,
                              color=ORANGE, stroke_width=0, fill_opacity=0.92)
        front.shift(start).set_z_index(2)
        waves.append(Succession(
            FadeIn(front, run_time=0.16),
            front.animate(run_time=0.60).shift(RIGHT * 2.95),
            FadeOut(front, run_time=0.22),
        ))
    return LaggedStart(*waves, lag_ratio=0.67, run_time=seconds)


def transfer_picture():
    """Flat Blood -> Saliva transfer inset with dark-outlined gold cortisol dots."""
    vx = BOARD_X - 1.85
    sx = BOARD_X + 0.72
    vessel = RoundedRectangle(width=1.56, height=2.76, corner_radius=0.30,
                              stroke_color=VESSEL, stroke_width=3.5,
                              fill_color=ANATOMY, fill_opacity=1).move_to(point(vx, 0.30))
    saliva = outline_shape((0, 0.85), [
        ((-0.15, 0.49), (-0.67, 0.03), (-0.67, -0.33)),
        ((-0.68, -1.10), (0.68, -1.10), (0.67, -0.33)),
        ((0.67, 0.03), (0.15, 0.49), (0, 0.85)),
    ], GOLD, BOARD, 3.2).move_to(point(sx, 0.30))
    stay_dots = VGroup(*[
        Dot(point(vx + dx, 0.30 + dy), radius=0.115, fill_color=GOLD,
            fill_opacity=1.0, stroke_color=INK, stroke_width=2.6).set_z_index(4)
        for dx, dy in ((-0.32, 0.86), (-0.34, 0.18), (-0.30, -0.52), (0.06, -0.92), (0.28, -0.46))
    ])
    moving_dots = VGroup(*[
        Dot(point(vx + dx, 0.30 + dy), radius=0.115, fill_color=GOLD,
            fill_opacity=1.0, stroke_color=INK, stroke_width=2.6).set_z_index(4)
        for dx, dy in ((0.26, 0.72), (0.30, 0.14), (0.04, -0.20))
    ])
    names = VGroup(
        T("Blood", 30, TEXT).next_to(vessel, DOWN, buff=0.22),
        T("Saliva", 30, GOLD).move_to(point(sx, -1.58)),
    )
    return vessel, saliva, stay_dots, moving_dots, names, sx


def swab_closeup(x, y):
    stick = Line(point(-0.62, 0.0), point(0.74, -0.14), color=VESSEL, stroke_width=4.2)
    tip = Ellipse(width=0.58, height=0.28, stroke_color=GOLD, stroke_width=2.6,
                  fill_color=TEXT, fill_opacity=0.95).rotate(-0.10).move_to(point(-0.62, 0.0))
    g = VGroup(stick, tip).move_to(point(x, y)).set_z_index(5)
    g.tip = tip
    return g


# ------------------------------------------------------------------ scenes
class S00LinkAndHook(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pose = load_pose("p1")
        fast, slow = clocks(0.08, 0.08)
        brain = brain_shape(px, pose, L["p1"], color=WHITE).set_z_index(4)
        nerve_fast = _cased_path(body_brain_path(px, pose, L["p1"], "heart", color=ORANGE, width=4.0))
        nerve_calm = _cased_path(body_brain_path(px, pose, L["p1"], "heart", color=BLUE, width=3.8).shift(RIGHT * 0.065))
        heart = heart_glow(pose, "p1", radius=0.30)
        loop = torso_blood_loop(pose, "p1")
        gold = cortisol_dots(loop, BODY_CORTISOL)

        self.add(pose, fast, fast.bar, slow, slow.bar, tag())

        self.at("fast signals")
        self.play(
            FadeIn(brain),
            draw_trace(nerve_fast, run_time=0.55),
            draw_trace(nerve_calm, run_time=0.55),
            FadeIn(heart),
            run_time=0.60,
        )
        send_pulse(
            self, nerve_fast, seconds=1.95, color=ORANGE,
            during=(beat_glow(heart, 4, 1.24), fast.level.animate(rate_func=linear).set_value(0.88)),
        )

        self.at("while the slower")
        self.play(fast.level.animate.set_value(0.10), run_time=0.55)

        self.at("hormone cortisol takes")
        self.play(FadeIn(loop), FadeIn(gold), run_time=0.45)
        self.play(
            blood_motion(gold, BODY_CORTISOL, 0.26, loop),
            slow.level.animate.set_value(0.78),
            run_time=2.25,
        )

        self.at("scientists want to watch")
        self.play(
            fast.track.animate.set_fill(ORANGE, opacity=0.45),
            slow.track.animate.set_fill(GOLD, opacity=0.45),
            run_time=0.65,
        )
        self.play(
            fast.track.animate.set_fill("#101820", opacity=1),
            slow.track.animate.set_fill("#101820", opacity=1),
            run_time=0.65,
        )

        self.at("a real speaking test")
        mic_pt = px(pose, *L["p1"]["mic_head"])
        mic_ring = Circle(radius=0.36, color=WHITE, stroke_width=3.2, stroke_opacity=0.88).move_to(mic_pt).set_z_index(7)
        self.play(FadeIn(mic_ring), run_time=0.35)
        ripple_ring(self, mic_pt, WHITE, r0=0.36, r1=0.78, seconds=0.90, stroke_w=3.2)

        self.at("how can they measure")
        question = fit_text("Measure both without a needle?", max_w=6.20, size=35, min_size=28,
                            max_lines=1).move_to(point(3.55, 2.95))
        syringe, strike = crossed_needle()
        self.play(FadeIn(question), FadeOut(mic_ring), FadeIn(syringe), run_time=0.45)
        self.play(Create(strike), run_time=0.45)

        self.at("without a needle")
        self.play(Indicate(strike, color="#E05A5A", scale_factor=1.08), run_time=0.45)

        self.at("of its own", lead=0)
        self.play(
            FadeOut(syringe), FadeOut(strike), FadeOut(question),
            FadeOut(fast), FadeOut(fast.bar), FadeOut(slow), FadeOut(slow.bar),
            run_time=0.75,
        )
        self.finish()


class S01Title(TitleCard):
    TITLE = "Reading Fast Wires and Slow Hormones"
    LESSON = "The Body's Alarm System"

    def construct(self):
        self.camera.background_color = SLATE
        pose = load_pose("p1")
        brain = brain_shape(px, pose, L["p1"], color=WHITE).set_z_index(4)
        nerve_fast = _cased_path(body_brain_path(px, pose, L["p1"], "heart", color=ORANGE, width=4.0))
        nerve_calm = _cased_path(body_brain_path(px, pose, L["p1"], "heart", color=BLUE, width=3.8).shift(RIGHT * 0.065))
        heart = heart_glow(pose, "p1", radius=0.30)
        loop = torso_blood_loop(pose, "p1")
        carried = [f + 0.26 for f in BODY_CORTISOL]
        gold = cortisol_dots(loop, carried)

        title = fit_text("Reading Fast Wires\nand Slow Hormones", max_w=5.80, size=43,
                         min_size=35, font=TITLE_FONT).move_to(point(3.55, 1.55))
        rule = Line(point(2.35, 0.55), point(4.75, 0.55), color=GOLD, stroke_width=3)
        self.add(pose, brain, nerve_fast, nerve_calm, loop, heart, gold, title, rule, tag())
        self.play(
            beat_glow(heart, 3, 1.20),
            blood_motion(gold, carried, 0.14, loop),
            run_time=self.narration_s,
        )


class S02Baseline(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pose = load_pose("p2")
        heart = heart_glow(pose, "p2", radius=0.28)
        schematic = tag()
        self.add(pose, heart, schematic)

        self.at("first")
        scen_board = board(3.17, -2.77)
        axes = Plot(box=(-0.82, 6.22, -1.94, 2.42), xr=(0, 3), yr=(0, 1),
                    ylabel="Resting pulse", color=VESSEL, label_size=26)
        axes.ylabel.set_color(TEXT)
        marks, references, labels = VGroup(), VGroup(), VGroup()
        for x, height in zip((0.55, 1.50, 2.45), (0.38, 0.59, 0.48)):
            top = axes.pt(x, height)
            bottom = axes.pt(x, 0) + UP * 0.035
            bar = RoundedRectangle(width=1.00, height=top[1] - bottom[1], corner_radius=0.12,
                                   color=ORANGE, stroke_width=2.2, fill_opacity=0.65)
            bar.move_to((top + bottom) / 2)
            marks.add(bar)
            references.add(DashedLine(top + LEFT * 0.86, top + RIGHT * 0.86, color=VESSEL,
                                      dash_length=0.10, stroke_width=2.3))
            labels.add(T("baseline", 28, TEXT).move_to(top + UP * 0.38))
        self.play(
            FadeIn(scen_board), Create(axes.axes), FadeIn(axes.ylabel),
            beat_glow(heart, 2, 1.16),
            run_time=0.40,
        )

        self.at("resting pulse varies", lead=0.85)
        self.play(LaggedStart(*[GrowFromEdge(mark, DOWN) for mark in marks], lag_ratio=0.35),
                  run_time=1.85)

        self.at("to compare shifts")
        self.play(
            LaggedStart(*[Create(ref) for ref in references], lag_ratio=0.4),
            *[mark.animate.set_fill(opacity=0.36) for mark in marks],
            run_time=1.50,
        )

        self.at("record each person's")
        self.play(
            LaggedStart(*[mark.animate.set_fill(opacity=0.88) for mark in marks], lag_ratio=0.52),
            beat_glow(heart, 3, 1.15),
            run_time=2.25,
        )

        self.at("called a baseline")
        self.play(LaggedStart(*[FadeIn(label) for label in labels], lag_ratio=0.26), run_time=1.02)

        self.at("to compare levels")
        self.play(
            FadeOut(VGroup(marks[0], marks[2], references[0], references[2], labels[0], labels[2])),
            labels[1].animate.shift(LEFT * 0.18),
            run_time=0.50,
        )
        reading = marks[1].copy().stretch(1.36, 1, about_edge=DOWN).set_fill(opacity=0.22)
        reading.shift(RIGHT * 1.55)
        reading_label = T("reading", 28, ORANGE).next_to(reading, UP, buff=0.18)
        baseline_y = marks[1].get_top()[1]
        ref_ext = DashedLine(
            references[1].get_right(),
            point(reading.get_right()[0] + 0.45, baseline_y),
            color=VESSEL, dash_length=0.10, stroke_width=2.3,
        ).set_z_index(2)
        pulse_title = T("Change from baseline", 26, TEXT)
        pulse_title.move_to(axes.ylabel).align_to(axes.ylabel, LEFT)
        self.play(
            GrowFromEdge(reading, DOWN),
            Create(ref_ext),
            swap(axes.ylabel, pulse_title, run_time=0.78),
            run_time=0.78,
        )
        self.play(FadeIn(reading_label), run_time=0.40)

        self.at("change equals reading")
        extent = Rectangle(width=0.98, height=reading.get_top()[1] - baseline_y,
                           stroke_width=0, fill_color=ORANGE, fill_opacity=0.73)
        extent.move_to(point(reading.get_x(), baseline_y + extent.height / 2))
        self.play(GrowFromEdge(extent, DOWN), FadeIn(math_strip()), run_time=1.15)
        self.finish()


class S03Tools(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pose = load_pose("p2")
        heart = heart_glow(pose, "p2", radius=0.28)
        panel = board(3.17, -2.77)
        detail = cuff_closeup()
        detail.scale(0.84).move_to(point(BOARD_X - 1.55, 0.45))
        preview_swab = swab_closeup(BOARD_X + 1.55, 0.45).scale(1.12)
        self.add(pose, heart, tag())

        self.at("researchers track both clocks")
        self.play(FadeIn(panel), FadeIn(detail), FadeIn(preview_swab), run_time=0.70)

        self.at("with gentle tools")
        pose = cut_pose(self, pose, "p3")
        cuff_hl = cuff_glow(pose, "p3")
        self.play(
            FadeIn(cuff_hl),
            FadeOut(preview_swab),
            detail.animate.scale(1.0 / 0.84).move_to(point(BOARD_X, 0.45)),
            run_time=0.65,
        )

        self.at("an arm cuff")
        self.play(
            beat_glow(heart, 3, 1.22),
            pulse_waves(detail, 1.85, 3),
            Indicate(cuff_hl, color=ORANGE, scale_factor=1.06),
            run_time=1.85,
        )

        self.at("reports beats per minute")
        cuff_label = T("Upper-arm cuff (bpm)", 33, ORANGE).move_to(point(BOARD_X, 2.36))
        self.play(FadeIn(cuff_label), run_time=0.52)
        self.play(pulse_waves(detail, 1.55, 2), beat_glow(heart, 2, 1.20), run_time=1.55)

        self.at("cortisol enters saliva", lead=0.45)
        vessel, saliva, stay_dots, moving_dots, names, sx = transfer_picture()
        self.play(FadeOut(VGroup(detail, cuff_label, cuff_hl, heart)), run_time=0.38)
        self.play(FadeIn(vessel), FadeIn(saliva), FadeIn(stay_dots), FadeIn(moving_dots), run_time=0.62)
        self.play(
            LaggedStart(*[
                MoveAlongPath(dot, Line(dot.get_center(), point(sx + dx, 0.30 + dy)), rate_func=smooth)
                for dot, dx, dy in zip(moving_dots, (-0.14, 0.16, -0.02), (0.04, -0.10, -0.38))
            ], lag_ratio=0.22),
            FadeIn(names),
            run_time=1.65,
        )

        self.at("so a swab avoids")
        pose = cut_pose(self, pose, "p4")
        detail_swab = swab_closeup(BOARD_X + 2.35, 0.34)
        ripple_ring(
            self, px(pose, *L["p4"]["swab_tip"]), GOLD,
            r0=0.14, r1=0.46, seconds=0.80, stroke_w=2.8,
            during=(FadeIn(detail_swab, shift=LEFT * 0.45),),
        )
        self.play(detail_swab.animate.shift(LEFT * 0.55), run_time=0.75)

        self.at("salivary cortisol is cortisol")
        saliva_label = T("Saliva swab", 33, GOLD).move_to(point(BOARD_X, 2.36))
        self.play(FadeIn(saliva_label), saliva.animate.set_fill(GOLD, opacity=0.36), run_time=0.75)
        self.play(
            LaggedStart(*[
                dot.animate.move_to(detail_swab.tip.get_center() + point(dx, dy))
                for dot, dx, dy in zip(moving_dots, (-0.10, 0.08, 0.01), (-0.04, 0.03, -0.05))
            ], lag_ratio=0.28),
            run_time=1.65,
        )
        self.play(
            saliva.animate.set_fill(GOLD, opacity=0.12),
            detail_swab.tip.animate.set_fill(GOLD),
            run_time=0.70,
        )

        self.at("nanograms per milliliter")
        unit_label = T("Saliva swab (ng/mL)", 33, GOLD).move_to(saliva_label)
        self.play(swap(saliva_label, unit_label, run_time=0.70))
        self.play(
            detail_swab.animate.shift(RIGHT * 0.45),
            moving_dots.animate.shift(RIGHT * 0.45),
            run_time=1.00,
        )
        units = boxed_label("Mass per milliliter", GOLD, size=30, min_size=28,
                            fill_opacity=0.35, pad=0.15).move_to(point(BOARD_X, -2.28))
        self.play(FadeIn(units), run_time=0.75)
        self.finish()


class S04HeartRateData(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pose = load_pose("p3")
        cuff_hl = cuff_glow(pose, "p3")
        heart = heart_glow(pose, "p3", radius=0.28)
        chart = data_panel("pulse")
        study = left_text("Liang et al. (2026)", BOARD_LEFT + 0.36, -0.02, TEXT, 32)
        place = left_text("Speaking and math test · Hong Kong", BOARD_LEFT + 0.36, -0.60, TEXT, 28)
        self.add(pose, cuff_hl, heart, chart.frame, chart.title, chart.plot, chart.ticks, chart.axis_labels)

        self.at("in 2026")
        self.play(FadeIn(study), run_time=0.60)

        self.at("248 adults")
        self.play(FadeIn(chart.sample), run_time=0.50)

        self.at("a speaking and math test")
        self.play(FadeIn(place), beat_glow(heart, 2, 1.16), run_time=0.95)

        self.at("in hong kong", lead=-0.85)
        self.play(FadeOut(place), run_time=0.75)

        self.at("average pulse climbed")
        self.play(Create(chart.baseline), run_time=0.60)

        self.at("68 beats per minute")
        add_measurement(self, chart, 0, ORANGE, beat_glow(heart, 1, 1.15))

        self.at("to 93 while speaking")
        self.remove(cuff_hl, heart)
        pose = cut_pose(self, pose, "p5")
        cuff_hl = cuff_glow(pose, "p5")
        heart = heart_glow(pose, "p5", radius=0.30)
        self.play(FadeIn(cuff_hl), FadeIn(heart), run_time=0.28)
        add_measurement(self, chart, 1, ORANGE, beat_glow(heart, 3, 1.26))

        self.at("35 minutes after")
        recovery_tick = Line(chart.plot.pt(35, 60), chart.plot.pt(35, 65),
                             color=ORANGE, stroke_width=4)
        self.remove(cuff_hl, heart)
        pose = cut_pose(self, pose, "p3")
        cuff_hl = cuff_glow(pose, "p3")
        heart = heart_glow(pose, "p3", radius=0.28)
        self.play(FadeIn(cuff_hl), FadeIn(heart), Create(recovery_tick), run_time=0.45)

        self.at("pulse was 67")
        add_measurement(self, chart, 2, ORANGE, beat_glow(heart, 1, 1.14))
        self.play(FadeOut(recovery_tick), run_time=0.35)

        self.at("67 minus 68")
        terms = equation_terms(("67", "− 68", "= −1 bpm"))
        strip = board(-2.82, -3.62, left=BOARD_X - 3.15, right=BOARD_X + 3.15).set_fill(ORANGE, opacity=0.33)
        self.play(FadeIn(strip), FadeIn(terms[0]), run_time=0.45)

        self.at("minus 68 is")
        self.play(FadeIn(terms[1]), run_time=0.42)

        self.at("one beat per minute below")
        halo = ring_at(chart.marks[2], ORANGE)
        self.play(FadeIn(terms[2]), Create(halo), run_time=0.65)
        self.play(FadeOut(halo), FadeOut(study), run_time=0.55)
        self.finish()


class S05CortisolData(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pose = load_pose("p3")
        upper, lower = data_panel("pulse"), data_panel("cortisol")
        self.add(pose)
        show_chart(self, upper, axis_labels=True)

        self.at("salivary cortisol in")
        pose = cut_pose(
            self, pose, "p4",
            FadeIn(lower.frame), Create(lower.plot),
            run_time=0.70,
        )
        self.play(FadeIn(lower.title), run_time=0.45)

        self.at("246 adults")
        self.play(FadeIn(lower.sample), run_time=0.60)

        self.at("averaged 1 .4", lead=0.15)
        self.play(Create(lower.baseline), run_time=0.42)
        add_measurement(self, lower, 0, GOLD)

        self.at("at 40 minutes after")
        self.play(GrowFromEdge(lower.early, LEFT), FadeIn(lower.ticks), FadeIn(lower.axis_labels), run_time=0.82)
        self.play(FadeIn(lower.early_label), run_time=0.45)

        self.at("still 2 .0")
        add_measurement(self, lower, 1, GOLD)

        self.at("2 .0 minus")
        terms = equation_terms(("2.0", "− 1.4", "= +0.6 ng/mL"))
        strip = board(-2.82, -3.62, left=BOARD_X - 3.50, right=BOARD_X + 3.50).set_fill(GOLD, opacity=0.35)
        self.play(FadeIn(strip), FadeIn(terms[0]), run_time=0.55)

        self.at("minus 1 .4")
        diff_bracket = vertical_diff_bracket(lower, 1, GOLD)
        self.play(FadeIn(terms[1]), GrowFromEdge(diff_bracket, DOWN), run_time=0.72)

        self.at("0 .6 above baseline")
        halo = ring_at(lower.marks[1], GOLD)
        self.play(FadeIn(terms[2]), Create(halo), run_time=0.68)
        self.play(FadeOut(halo), FadeOut(diff_bracket), run_time=0.45)

        self.at("at 60 minutes")
        pose = cut_pose(
            self, pose, "p3",
            FadeOut(terms), FadeOut(strip),
            run_time=0.50,
        )

        self.at("baseline at 1 .5")
        add_measurement(self, lower, 2, GOLD)
        self.finish()


class S06GuidingIdea(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pose = load_pose("p3")
        self.add(pose)
        upper, lower = study_display(self)

        self.at("the averages shifted")
        during = ring_at(upper.marks[1], ORANGE)
        test_window = observation_band(
            upper, 1, ORANGE, 0.42, half_w=0.28,
            bottom=upper.annotations[0].get_top()[1] + 0.08,
        )
        pose = cut_pose(self, pose, "p5")
        heart = heart_glow(pose, "p5", radius=0.30)
        self.play(
            FadeIn(heart), Create(during), GrowFromEdge(test_window, DOWN),
            run_time=0.55,
        )
        self.play(beat_glow(heart, 3, 1.24), run_time=1.50)

        self.at("no physical danger")
        self.play(FadeOut(during), FadeOut(test_window), run_time=0.70)

        self.at("settled on different schedules")
        x = ValueTracker(upper.marks[2].get_x() - 0.45).set_z_index(-100)
        upper_top = upper.annotations[2].get_bottom()[1] - 0.10
        lower_top = lower.annotations[1].get_bottom()[1] - 0.12

        def time_cursor():
            x_now = x.get_value()
            u_bot, l_bot = upper.plot.y0 + 0.04, lower.plot.y0 + 0.04
            bands = VGroup(
                Rectangle(
                    width=0.22, height=max(0.08, upper_top - u_bot),
                    stroke_width=0, fill_color=VESSEL, fill_opacity=0.20,
                ).move_to(point(x_now, (upper_top + u_bot) / 2)),
                Rectangle(
                    width=0.22, height=max(0.08, lower_top - l_bot),
                    stroke_width=0, fill_color=VESSEL, fill_opacity=0.20,
                ).move_to(point(x_now, (lower_top + l_bot) / 2)),
            )
            lines = VGroup(
                Line(point(x_now, u_bot), point(x_now, upper_top), color=WHITE, stroke_width=2.8),
                Line(point(x_now, l_bot), point(x_now, lower_top), color=WHITE, stroke_width=2.8),
                Triangle(color=WHITE, stroke_width=0, fill_opacity=1).scale(0.08)
                .rotate(PI).move_to(point(x_now, 0.412)),
            )
            return VGroup(bands, lines).set_z_index(-1.2, family=True)

        self.remove(heart)
        pose = cut_pose(self, pose, "p3")
        cursor = always_redraw(time_cursor).set_z_index(-1.2, family=True)
        self.add(cursor)
        self.bring_to_front(*upper.annotations, *lower.annotations)
        self.play(x.animate.set_value(upper.marks[2].get_x()), run_time=0.72)
        upper_ring = ring_at(upper.marks[2], ORANGE)
        self.play(Create(upper_ring), run_time=0.52)
        self.play(x.animate.set_value(lower.marks[1].get_x()), run_time=1.08)
        lower_ring = ring_at(lower.marks[1], GOLD)
        self.play(Create(lower_ring), run_time=0.55)

        self.at("quiet baseline tracks")
        self.play(FadeOut(cursor), run_time=0.35)
        compare = boxed_label("Compare to a quiet baseline", TEXT, size=31, min_size=28,
                              fill_opacity=0.30, pad=0.18).move_to(point(BOARD_X, -3.28))
        self.play(FadeIn(compare), run_time=0.55)
        compare_baselines(self, upper, lower, seconds=1.55)

        self.at("fair tests and limits")
        honest = boxed_label("Fair tests & limits", TEXT, size=31, min_size=28,
                             fill_opacity=0.30, pad=0.18).move_to(point(BOARD_X, -3.28))
        self.play(
            FadeOut(upper_ring), FadeOut(lower_ring),
            swap(compare, honest, run_time=0.55),
            run_time=0.55,
        )
        self.play(
            Indicate(upper.sample, color=WHITE, scale_factor=1.045),
            Indicate(lower.sample, color=WHITE, scale_factor=1.045),
            run_time=1.15,
        )
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pose = load_pose("p3")
        self.add(pose)
        upper, lower = study_display(self)
        focus = data_panel("cortisol", focus=True)
        focus_title = VGroup(focus.title, focus.sample)

        self.at("look closely")
        self.play(FadeOut(VGroup(
            *upper, upper.baseline, upper.axis_labels, *upper.marks, *upper.annotations,
            lower.early, lower.early_label, lower.ticks, lower.axis_labels,
            lower.marks[2], *lower.annotations, lower.title, lower.sample,
        )), run_time=0.65)
        self.play(
            Transform(lower.frame, focus.frame), Transform(lower.plot, focus.plot),
            Transform(lower.baseline, focus.baseline),
            Transform(lower.marks[0], focus.marks[0]), Transform(lower.marks[1], focus.marks[1]),
            run_time=1.50,
        )
        self.play(
            FadeIn(focus_title), FadeIn(focus.ticks), FadeIn(focus.axis_labels),
            FadeIn(focus.annotations[0]),
            run_time=0.56,
        )

        self.at("its group average")
        highlight = ring_at(focus.marks[1], GOLD, 0.21)
        gap = expand_comparison(focus)
        self.play(GrowFromEdge(gap, DOWN), run_time=1.10)
        self.play(FadeIn(focus.annotations[1]), Create(highlight), run_time=0.80)

        self.at("does a raised group average")
        card = prediction_card()
        self.play(FadeIn(card.question), run_time=0.55)

        self.at("every single volunteer")
        self.play(FadeOut(gap), run_time=0.60)

        self.at("showed a cortisol rise", lead=0.10)
        self.play(FadeIn(card.chips, rate_func=linear), run_time=0.65)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = SLATE
        _, _, highlight, _ = prediction_picture(self)
        for _ in range(2):
            self.play(
                highlight.animate.scale(1.10).set_stroke(opacity=0.55),
                rate_func=there_and_back,
                run_time=2.25,
            )


EXAMPLE_RISES = (3.11, 3.58, 2.49, 0.39, 0.26)


def individual_examples():
    panel = board(2.87, -2.77).set_z_index(-2)
    title = left_text("Schematic examples", BOARD_LEFT + 0.36, 2.40, TEXT, 32)
    y = -1.63 + sum(EXAMPLE_RISES[:3]) / len(EXAMPLE_RISES)
    average = DashedLine(point(BOARD_LEFT + 0.50, y), point(BOARD_RIGHT - 0.50, y), color=GOLD,
                         dash_length=0.13, stroke_width=2.9)
    avg_label = T("group average", 28, GOLD).move_to(point(4.85, 0.77))
    xs = np.linspace(BOARD_LEFT + 1.05, BOARD_RIGHT - 1.05, 5)
    origins = VGroup(*[
        Circle(radius=0.14, color=VESSEL, stroke_width=3.3).move_to(point(x, -1.63))
        for x in xs
    ])
    marks = VGroup(*[Dot(origin.get_center(), radius=0.116, color=GOLD) for origin in origins])
    return panel, title, origins, marks, average, avg_label


class S09Reveal(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pose, chart, highlight, card = prediction_picture(self)

        self.at("now those numbers", lead=0.1)
        # The recording starts with "Now"; the visual answers the prior question.
        no = boxed_label("No", GOLD, size=31, box=(card.chips[1].width, card.chips[1].height),
                         pad=0.20, min_size=28, fill_opacity=0.20).move_to(card.chips[1])
        no.label.set_color(WHITE)
        yes_box, yes_label = card.chips[0]
        gap = expand_comparison(chart)
        self.play(
            swap(card.chips[1], no, run_time=0.68),
            yes_box.animate.set_fill(opacity=0.12).set_stroke(opacity=0.55),
            yes_label.animate.set_color(GREY),
            GrowFromEdge(gap, DOWN, rate_func=linear),
            run_time=0.68,
        )

        self.at("group averages from")
        self.play(FadeOut(gap), run_time=0.70)

        self.at("individuals varied widely")
        self.play(FadeOut(VGroup(
            *chart, chart.baseline, chart.axis_labels, chart.marks[0], chart.marks[1],
            chart.annotations[0], chart.annotations[1], highlight,
            card.question, card.chips[0], no,
        )), run_time=0.42)
        panel, title, origins, marks, average, avg_label = individual_examples()
        self.play(FadeIn(panel), FadeIn(title), run_time=0.56)
        self.play(
            LaggedStart(*[FadeIn(VGroup(origin, mark)) for origin, mark in zip(origins, marks)],
                        lag_ratio=0.22),
            run_time=1.20,
        )

        self.at("some large rises")
        self.play(*[mark.animate.shift(UP * rise) for mark, rise in zip(marks[:3], EXAMPLE_RISES[:3])],
                  run_time=1.35)
        self.play(Create(average), FadeIn(avg_label), run_time=0.62)

        self.at("others barely change")
        average_shift = sum(EXAMPLE_RISES[3:]) / len(EXAMPLE_RISES)
        self.play(
            *[mark.animate.shift(UP * rise) for mark, rise in zip(marks[3:], EXAMPLE_RISES[3:])],
            average.animate.shift(UP * average_shift),
            run_time=1.18,
        )

        self.at("the cuff gives pulse")
        cuff_hl = cuff_glow(pose, "p3")
        detail = cuff_closeup()
        self.play(
            FadeOut(VGroup(title, origins, marks, average, avg_label)),
            FadeIn(cuff_hl),
            run_time=0.42,
        )
        self.play(FadeIn(detail), pulse_waves(detail, 0.86, 1), run_time=0.86)

        self.at("the cause open")
        result = T("Pulse rate   ?", 38, ORANGE).move_to(point(BOARD_X, -1.02)).set_z_index(4)
        self.play(FadeIn(result), run_time=0.60)
        self.finish()


# ------------------------------------------------------------------ S10 fair-test helpers
def breath_panels():
    panels = TwoPanel(
        "Normal breathing", "Slow breathing", colors=(TEXT, BLUE),
        top=1.95, bottom=-2.18, width=BOARD_RIGHT - BOARD_LEFT, gap=0.30, size=30,
    ).shift(RIGHT * BOARD_X)
    panels.left_frame.set_fill(BOARD, opacity=1).set_stroke(VESSEL, width=2)
    panels.right_frame.set_fill(BOARD, opacity=1).set_stroke(BLUE, width=2)
    rails = VGroup(*[
        Line(point(frame.get_x() - 1.45, 0.05), point(frame.get_x() + 1.45, 0.05),
             color=VESSEL, stroke_width=2.0, stroke_opacity=0.45)
        for frame in (panels.left_frame, panels.right_frame)
    ])
    return panels, rails


def static_breath_wave(cx, cycles, color=BLUE, opacity=0.55):
    xs = np.linspace(cx - 1.45, cx + 1.45, 140)
    ys = 0.05 + 0.56 * np.sin(TAU * cycles * (xs - (cx - 1.45)) / 2.90)
    m = VMobject(stroke_color=color, stroke_width=4.0, stroke_opacity=opacity, fill_opacity=0)
    m.set_points_as_corners([point(x, y) for x, y in zip(xs, ys)])
    return m


def run_breath_waves(scene, specs, seconds, *, chest_glow=None, during=()):
    """Animate clean blue breathing-pace curves inside one or both columns."""
    progress = ValueTracker(0.0).set_z_index(-100)

    def draw():
        f = float(np.clip(progress.get_value(), 0.002, 1.0))
        g = VGroup()
        for cx, cycles, col in specs:
            x0 = cx - 1.45
            n = max(3, int(140 * f) + 2)
            us = np.linspace(0.0, f, n)
            pts = [point(x0 + 2.90 * u, 0.05 + 0.56 * np.sin(TAU * cycles * u)) for u in us]
            curve = VMobject(stroke_color=col, stroke_width=4.5, stroke_opacity=0.95, fill_opacity=0)
            curve.set_points_as_corners(pts)
            glow = curve.copy().set_stroke(color=col, width=10.5, opacity=0.22)
            head = Dot(pts[-1], radius=0.085, color=col, stroke_color=WHITE, stroke_width=1.8)
            g.add(glow, curve, head)
        return g.set_z_index(4)

    live = always_redraw(draw)
    scene.add(live)
    anims = [progress.animate.set_value(1.0), *during]
    if chest_glow is not None:
        def breathe_scale(alpha):
            return 0.5 - 0.5 * np.cos(TAU * alpha)
        anims.append(chest_glow.animate(rate_func=breathe_scale).scale(1.14))
    scene.play(*anims, run_time=seconds, rate_func=linear)
    scene.remove(live)
    return VGroup(*[static_breath_wave(cx, cycles, col, opacity=0.58) for cx, cycles, col in specs])


def blank_readout(label):
    # No trial result is assigned. A dash is the displayed reading at the planned check.
    return boxed_label(label, color=ORANGE, size=30, min_size=28, pad=0.22,
                       fill_opacity=0.21).move_to(point(BOARD_X, -2.92))


class S10FairTest(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pose = load_pose("p3")
        cuff_hl = cuff_glow(pose, "p3")
        detail = cuff_closeup()
        old_panel = board(2.87, -2.77).set_z_index(-2)
        previous = T("Pulse rate   ?", 38, ORANGE).move_to(point(BOARD_X, -1.02)).set_z_index(4)
        self.add(pose, cuff_hl, old_panel, detail, previous)

        self.at("could slow breathing")
        self.play(
            FadeOut(previous), FadeOut(detail), FadeOut(cuff_hl),
            FadeOut(old_panel),
            run_time=0.38,
        )
        panels, rails = breath_panels()
        lx, rx = panels.left_frame.get_x(), panels.right_frame.get_x()
        control = T("Control", 26, TEXT).move_to(point(lx, -1.32))
        left_trace = static_breath_wave(lx, 3, BLUE, opacity=0.58)
        self.play(
            FadeIn(panels.left_frame), FadeIn(panels.right_frame),
            FadeIn(panels.left_head), FadeIn(panels.right_head),
            FadeIn(control), FadeIn(rails), FadeIn(left_trace),
            run_time=0.58,
        )

        self.at("after marching", lead=0.25)
        conditions = board(3.00, 2.20, left=BOARD_LEFT, right=BOARD_RIGHT).set_fill(BOARD, opacity=1)
        cond_march = fit_text("Same marching", max_w=6.95, size=26, min_size=24, color=TEXT).move_to(conditions)
        pose = cut_pose(
            self, pose, "p6",
            FadeIn(conditions), FadeIn(cond_march),
            run_time=0.38,
        )

        self.at("at one minute")
        cond_full = fit_text("Same marching · Same chair · 1-minute check",
                             max_w=6.95, size=26, min_size=24, max_lines=1, color=TEXT).move_to(conditions)
        pose = cut_pose(self, pose, "p3")
        self.play(swap(cond_march, cond_full, run_time=0.45), run_time=0.45)
        right_trace = run_breath_waves(self, [(rx, 1, BLUE)], seconds=1.25)
        self.add(right_trace)

        self.at("plan a fair test")
        self.play(
            conditions.animate.set_stroke(WHITE, width=3.0),
            Indicate(cond_full, color=WHITE, scale_factor=1.03),
            run_time=1.05,
        )
        self.play(conditions.animate.set_stroke(VESSEL, width=1.8), run_time=0.40)

        self.at("change one factor")
        self.remove(right_trace)
        right_trace = run_breath_waves(
            self, [(rx, 1, BLUE)], seconds=1.65,
            during=(Indicate(panels.right_head, color=BLUE, scale_factor=1.06),),
        )
        self.add(right_trace)

        self.at("independent variable")
        independent = VGroup(
            T("Independent", 26, BLUE),
            T("variable", 26, BLUE),
        ).arrange(DOWN, buff=0.06).move_to(point(rx, -1.32))
        self.play(FadeIn(independent), run_time=0.55)

        self.at("breathing pace")
        self.remove(right_trace)
        right_trace = run_breath_waves(self, [(rx, 1, BLUE)], seconds=1.05)
        self.add(right_trace)

        self.at("keep the rest the same")
        controlled = T("Controlled", 26, WHITE, weight=BOLD).move_to(point(BOARD_X, 3.34))
        cond_pulse = conditions.copy().set_fill(opacity=0).set_stroke(WHITE, width=7.0, opacity=0.85)
        self.add(cond_pulse)
        self.play(
            conditions.animate.set_fill("#3D4D63", opacity=1).set_stroke(WHITE, width=4.6),
            cond_full.animate.set_color(WHITE),
            FadeIn(controlled, shift=DOWN * 0.10),
            cond_pulse.animate.scale(1.035).set_stroke(opacity=0),
            run_time=0.85,
        )
        self.remove(cond_pulse)
        self.play(
            conditions.animate.set_fill("#2B3646", opacity=1).set_stroke(WHITE, width=2.8),
            run_time=0.45,
        )

        self.at("normal breathing your control", lead=0.25)
        self.remove(left_trace, right_trace)
        traces = run_breath_waves(
            self, [(lx, 3, BLUE), (rx, 1, BLUE)], seconds=1.85,
            during=(
                Indicate(panels.left_head, color=WHITE, scale_factor=1.06),
                Indicate(control, color=WHITE, scale_factor=1.08),
            ),
        )
        self.add(traces)

        self.at("the measured pulse")
        cuff_p3 = cuff_glow(pose, "p3")
        self.play(FadeIn(cuff_p3), run_time=0.40)
        ripple_ring(self, px(pose, *L["p3"]["cuff_center"]), ORANGE, r0=0.35, r1=0.82, seconds=0.65, stroke_w=3.5)

        self.at("dependent variable")
        reading = blank_readout("Pulse (dependent variable)   —")
        self.play(FadeIn(reading), run_time=0.72)
        self.finish()


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        pose = load_pose("p3")
        cuff_hl = cuff_glow(pose, "p3")
        detail = cuff_closeup()
        question = T("Which nerve pathway?", 35, TEXT).move_to(point(BOARD_X, -0.97)).set_z_index(4)
        plate = board(2.87, -2.77).set_z_index(-2)
        self.add(pose, cuff_hl, plate, detail)

        self.at("pulse counts alone")
        self.play(pulse_waves(detail, 1.55, 2), run_time=1.55)

        self.at("which nerve pathway")
        self.play(FadeIn(question), run_time=0.58)
        ripple_ring(
            self, px(pose, *L["p3"]["cuff_center"]), ORANGE, r0=0.35, r1=0.82, seconds=0.90, stroke_w=3.5,
            during=(Indicate(cuff_hl, color=ORANGE, scale_factor=1.06),),
        )

        self.at("measuring against a baseline")
        self.play(
            FadeOut(question), FadeOut(detail), FadeOut(cuff_hl),
            FadeOut(plate),
            run_time=0.42,
        )
        upper, lower = study_display(self)
        compare_baselines(self, upper, lower, seconds=1.15)

        self.at("two recovery clocks")
        rings = VGroup(ring_at(upper.marks[2], ORANGE), ring_at(lower.marks[1], GOLD))
        bands = (
            observation_band(upper, 2, ORANGE, 0.42, half_w=0.36, top=upper.marks[2].get_y() + 0.30),
            observation_band(lower, 1, GOLD, 0.42, half_w=0.36, top=lower.marks[1].get_y() + 0.30),
        )
        self.play(
            LaggedStart(*[Create(ring) for ring in rings], lag_ratio=0.25),
            *[GrowFromEdge(band, DOWN) for band in bands],
            run_time=1.10,
        )

        self.at("fair tests and limits")
        caveat = caption("Group averages from one study", 31, y=-3.28).set_x(BOARD_X)
        self.play(FadeOut(rings), FadeIn(caveat), *[FadeOut(band) for band in bands], run_time=0.70)
        self.play(
            Indicate(upper.sample, color=WHITE, scale_factor=1.045),
            Indicate(lower.sample, color=WHITE, scale_factor=1.045),
            run_time=1.40,
        )

        self.at("next predict when")
        handoff = caption("When was average cortisol highest?", 32, GOLD, y=-3.28).set_x(BOARD_X)
        early_outline = lower.early.copy().set_fill(opacity=0).set_stroke(
            color=GOLD, width=3.2, opacity=0.0
        ).set_z_index(2)
        self.add(early_outline)
        self.play(
            swap(caveat, handoff, run_time=0.60),
            lower.early.animate.set_fill(opacity=0.34),
            early_outline.animate.set_stroke(opacity=0.92),
            lower.early_label.animate.set_color(WHITE),
            run_time=0.75,
        )
        self.play(
            lower.early.animate.set_fill(opacity=0.20),
            early_outline.animate.set_stroke(opacity=0.45),
            run_time=0.65,
        )
        self.play(
            lower.early.animate.set_fill(opacity=0.34),
            early_outline.animate.set_stroke(opacity=0.95),
            Indicate(lower.early_label, color=WHITE, scale_factor=1.06),
            run_time=0.75,
        )
        self.play(
            lower.early.animate.set_fill(opacity=0.26),
            early_outline.animate.set_stroke(opacity=0.68),
            run_time=0.55,
        )
        self.finish()


class S12End(EndCard):
    LINE = "Compare with resting levels to see which stress signals settle sooner."
