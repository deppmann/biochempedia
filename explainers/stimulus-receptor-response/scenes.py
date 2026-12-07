"""Stimulus to Signal: finished runner illustrations with minimal vector overlays.

Color map: white text/clock/time scale/angle arc, gold sound/stimulus,
orange force/push, yellow light, green chemicals, teal receptors,
blue nerve messages, purple brain, red muscle, dark slate #29303C ground.
"""

import json
import sys
from pathlib import Path

from PIL import Image as PILImage

from bp_parts import *
from bp_style import EndCard, SpokenScene, TitleCard

# head_overlays lives in explainers/_pipeline (render.py runs with PYTHONPATH=_pipeline)
from head_overlays import body_brain_path, brain_shape

ORANGE = "#FF9D62"
PURPLE = "#A888E0"
FIELD = "#29303C"
RAIL = "#536379"
INK = "#171E29"

FILM_DIR = Path(__file__).resolve().parent
IMG_DIR = FILM_DIR / "img"
with open(FILM_DIR / "redo" / "landmarks.json", encoding="utf-8") as _f:
    L = json.load(_f)

# Calm push-in onto the runner's head/ear/brain in s02 -> s03 -> s04.
# Pivot sits inside the frame so all four edges expand outward with no seam,
# hips stay comfortably inside the frame (only lower legs/feet leave),
# and the entire right third remains open #29303C for insets, labels, and clock.
ZOOM = 1.22
ZOOM_PIVOT = np.array([2.20, 1.35, 0.0])

# Fixed HUD / inset anchors inside the safe frame and clear of the runner.
# Consistent ~65 deg stop angle (0.18 of dial) across all sprint reaction replays.
CLOCK_AT = np.array([5.45, 2.25, 0.0])
CLOCK_S02_END = 0.075
CLOCK_S03_END = 0.13
CLOCK_STOP = 0.18

INSET_RACE = np.array([4.35, -1.15, 0.0])
INSET_RACE_R = 1.45
INSET_STAND = np.array([4.15, -0.15, 0.0])
INSET_STAND_R = 1.55
LABEL_X = 4.35

GUN_MUZZLE = np.array([-5.15, 2.82, 0.0])
ELBOW_QUESTION = "Where would a receptor have to be?"

P2_BLOCK_ANGLE = -0.92
MAX_BEND_RAD = 2.02

# Calibrated internal mid-back spine, anterior rear-thigh (quadriceps), and shoe-block contact anchors on p1 / p2.
P1_SPINE_MID = [558, 424]
P1_SPINE_LOWER = [476, 456]
P1_PELVIS = [436, 496]
P1_THIGH_UPPER = [398, 578]
P1_QUAD = [388, 626]
P2_QUAD = [390, 548]
P2_REAR_CONTACT = [156, 808]
P2_FRONT_CONTACT = [458, 814]

_PIVOT_ARM_CACHE = None
_P2_PUSH_CACHE = None


def _smoothstep(v, e0, e1):
    t = np.clip((v - e0) / max(1e-6, float(e1 - e0)), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def _bilinear_sample(img_f, xs, ys):
    H, W = img_f.shape[:2]
    xs = np.clip(xs, 0.0, W - 1.001)
    ys = np.clip(ys, 0.0, H - 1.001)
    x0 = np.floor(xs).astype(np.int32)
    y0 = np.floor(ys).astype(np.int32)
    x1 = x0 + 1
    y1 = y0 + 1
    fx = (xs - x0)[:, :, None]
    fy = (ys - y0)[:, :, None]
    c00 = img_f[y0, x0]
    c10 = img_f[y0, x1]
    c01 = img_f[y1, x0]
    c11 = img_f[y1, x1]
    return (c00 * (1.0 - fx) + c10 * fx) * (1.0 - fy) + (c01 * (1.0 - fx) + c11 * fx) * fy


def _p2_push_rgba():
    """Return p2.png RGBA directly (no rectangular matte box around head/shoulders) with the front
    lower leg smoothly planted driving against the front starting block so both feet remain driving
    against their blocks during the initial push."""
    global _P2_PUSH_CACHE
    if _P2_PUSH_CACHE is not None:
        return _P2_PUSH_CACHE

    p2 = np.asarray(PILImage.open(IMG_DIR / "p2.png").convert("RGBA"), dtype=np.uint8)
    H, W = p2.shape[:2]
    p2_f = p2[:, :, :3].astype(np.float32)

    bg = np.median(
        p2_f[int(0.68 * H):int(0.76 * H), int(0.58 * W):int(0.68 * W)].reshape(-1, 3),
        axis=0,
    )

    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

    foot_dx = float(L["p1"]["foot_right"][0] - L["p2"]["foot_right"][0])
    foot_dy = float(L["p1"]["foot_right"][1] - L["p2"]["foot_right"][1]) - 5.0

    # Smooth spatial gates isolating ONLY the front thigh/knee/shin/shoe; head, torso,
    # arms, rear leg, and starting blocks remain bit-for-bit untouched.
    g_y = _smoothstep(yy, 465.0, 560.0)
    g_right = 1.0 - _smoothstep(xx, 738.0, 772.0)
    d_rear = (xx - 455.0) * 0.85 + (yy - 525.0) * 0.52
    g_rear = _smoothstep(d_rear, -10.0, 45.0)
    gate = g_y * g_right * g_rear

    s_leg = 0.38 + 0.62 * _smoothstep(yy, 540.0, 745.0)
    dx = gate * s_leg * foot_dx
    dy = gate * s_leg * foot_dy

    # Protect the front starting block and track baseline from being dragged into the leg layer.
    is_block = (
        (yy >= 842.0)
        | (
            (xx >= 375.0) & (xx <= 496.0) & (yy >= 752.0)
            & ((yy - 752.0) > 0.92 * (xx - 432.0))
        )
    )
    src_clean = p2_f.copy()
    src_clean[is_block] = bg
    diff = np.max(np.abs(src_clean - bg), axis=-1)
    src_fg = np.clip((diff - 8.0) / 14.0, 0.0, 1.0).astype(np.float32)

    src_x = xx - dx
    src_y = yy - dy
    warped_rgb = _bilinear_sample(src_clean, src_x, src_y)
    warped_fg = _bilinear_sample(src_fg[:, :, None], src_x, src_y)[:, :, 0]

    in_front = gate > 1e-4
    out_rgb = p2_f.copy()
    mask_free = in_front & (~is_block)
    out_rgb[mask_free] = warped_rgb[mask_free]
    mask_blk = in_front & is_block
    a_blk = warped_fg[mask_blk, None]
    out_rgb[mask_blk] = warped_rgb[mask_blk] * a_blk + p2_f[mask_blk] * (1.0 - a_blk)

    out = p2.copy()
    out[:, :, :3] = np.clip(out_rgb, 0, 255).astype(np.uint8)
    out[:, :, 3] = 255
    _P2_PUSH_CACHE = out
    return _P2_PUSH_CACHE


def _build_pivoting_arm_assets():
    """Split p4.png into stationary body (rounded elbow cap) + rotatable forearm RGBA patch."""
    global _PIVOT_ARM_CACHE
    if _PIVOT_ARM_CACHE is not None:
        return _PIVOT_ARM_CACHE

    p4 = np.asarray(PILImage.open(IMG_DIR / "p4.png").convert("RGBA"), dtype=np.uint8)
    H, W = p4.shape[:2]
    bg = p4[10, W - 10, :3].astype(np.float32)

    sx, sy = map(float, L["p4"]["shoulder_left_joint"])
    ex, ey = map(float, L["p4"]["elbow_left"])
    wx, wy = map(float, L["p4"]["wrist_left"])
    fx, fy = map(float, L["p4"]["fingertips_left"])
    icx, icy = int(round(ex)), int(round(ey))

    v1 = np.array([ex - sx, ey - sy], dtype=np.float32)
    v1 /= np.linalg.norm(v1)
    v2 = np.array([wx - ex, wy - ey], dtype=np.float32)
    v2 /= np.linalg.norm(v2)
    u = v1 + v2
    u /= np.linalg.norm(u)

    r_cap = 0.0145 * W
    yy, xx = np.mgrid[0:H, 0:W]
    dx_e = xx - ex
    dy_e = yy - ey
    d_along = dx_e * u[0] + dy_e * u[1]
    r_e = np.hypot(dx_e, dy_e)

    p4_rgb = p4[:, :, :3].astype(np.float32)
    diff = np.max(np.abs(p4_rgb - bg), axis=-1)
    fg = np.clip((diff - 4.0) / 10.0, 0.0, 1.0)

    arm_x0 = int(ex - 0.025 * W)
    arm_x1 = int(fx + 0.045 * W)
    arm_y0 = int(ey - 0.045 * H)
    arm_y1 = int(fy + 0.065 * H)
    in_arm = (xx >= arm_x0) & (xx <= arm_x1) & (yy >= arm_y0) & (yy <= arm_y1)

    # Stationary body with extended forearm erased beyond rounded elbow cap.
    erase = (
        in_arm.astype(np.float32)
        * np.clip(d_along / 3.0, 0.0, 1.0)
        * np.clip((r_e - r_cap * 0.90) / 3.0, 0.0, 1.0)
    )
    body_rgba = p4.copy()
    body_rgb = p4_rgb * (1.0 - erase[:, :, None]) + bg * erase[:, :, None]
    body_rgba[:, :, :3] = np.clip(body_rgb, 0, 255).astype(np.uint8)

    # Square RGBA forearm patch centered strictly on (icx, icy) for distortion-free PIL rotation.
    R_px = int(np.ceil(np.hypot(arm_x1 - icx, arm_y1 - icy)))
    patch = np.zeros((2 * R_px, 2 * R_px, 4), dtype=np.uint8)
    sx0, sx1 = max(0, icx - R_px), min(W, icx + R_px)
    sy0, sy1 = max(0, icy - R_px), min(H, icy + R_px)
    px0, py0 = sx0 - (icx - R_px), sy0 - (icy - R_px)
    px1, py1 = px0 + (sx1 - sx0), py0 + (sy1 - sy0)

    d_sub = d_along[sy0:sy1, sx0:sx1]
    r_sub = r_e[sy0:sy1, sx0:sx1]
    fg_sub = fg[sy0:sy1, sx0:sx1]
    arm_sub = in_arm[sy0:sy1, sx0:sx1].astype(np.float32)
    cap_mask = np.where(d_sub >= 0.0, 1.0, np.clip((r_cap * 0.96 - r_sub) / 4.0, 0.0, 1.0))
    alpha_sub = fg_sub * cap_mask * arm_sub

    patch[py0:py1, px0:px1, :3] = p4[sy0:sy1, sx0:sx1, :3]
    patch[py0:py1, px0:px1, 3] = np.clip(alpha_sub * 255.0, 0, 255).astype(np.uint8)
    patch_pil = PILImage.fromarray(patch, mode="RGBA")

    _PIVOT_ARM_CACHE = (body_rgba, patch_pil, icx, icy, R_px, W, H)
    return _PIVOT_ARM_CACHE


def _fit_picture(im):
    im.scale_to_fit_width(config.frame_width)
    if im.height < config.frame_height:
        im.scale_to_fit_height(config.frame_height)
    im.move_to(ORIGIN)
    im.set_z_index(-5)
    return im


def picture(path):
    return _fit_picture(ImageMobject(path))


def px(im, x, y):  # pixel (x, y) on the picture -> point in the scene
    H, W = im.pixel_array.shape[0], im.pixel_array.shape[1]
    return im.get_corner(UL) + RIGHT * (x / W) * im.width + DOWN * (y / H) * im.height


def pose(name):
    if name == "p2":
        return _fit_picture(ImageMobject(_p2_push_rgba().copy()))
    return picture(str(IMG_DIR / f"{name}.png"))


class PivotingArmRunner:
    """Standing runner (p4 eyes-closed) whose illustrated forearm pivots smoothly around the elbow."""

    def __init__(self, bend_init=0.0):
        body_rgba, patch_pil, icx, icy, R_px, W, _ = _build_pivoting_arm_assets()
        self.patch_pil = patch_pil
        self.bend = ValueTracker(bend_init)
        self.body = _fit_picture(ImageMobject(body_rgba.copy()))
        self.elbow_pt = px(self.body, *L["p4"]["elbow_left"])
        self.shoulder_pt = px(self.body, *L["p4"]["shoulder_left_joint"])
        wrist_pt = px(self.body, *L["p4"]["wrist_left"])
        self.open_ang = float(angle_of_vector(wrist_pt - self.elbow_pt))
        self.upper_ang = float(angle_of_vector(self.shoulder_pt - self.elbow_pt))

        init_arr = self._rotated_array(bend_init)
        self.forearm = ImageMobject(init_arr)
        side = (2.0 * R_px / float(W)) * self.body.width
        self.forearm.set_width(side)
        self.forearm.move_to(px(self.body, icx, icy))
        self.forearm.set_z_index(-4)
        self._last_deg = None

    def _rotated_array(self, bend_val):
        deg = float(np.degrees(np.clip(bend_val, 0.0, 1.0) * MAX_BEND_RAD))
        rot = self.patch_pil.rotate(deg, resample=PILImage.BICUBIC)
        return np.asarray(rot, dtype=np.uint8)

    def _update_arm(self, mob):
        deg = round(float(np.degrees(np.clip(self.bend.get_value(), 0.0, 1.0) * MAX_BEND_RAD)), 2)
        if deg != self._last_deg:
            self._last_deg = deg
            rot = self.patch_pil.rotate(deg, resample=PILImage.BICUBIC)
            mob.pixel_array = np.asarray(rot, dtype=np.uint8)
        mob.set_z_index(-4)

    def start_pivoting(self):
        self.forearm.add_updater(self._update_arm)
        return self

    def stop_pivoting(self):
        self.forearm.clear_updaters()
        return self

    def baked_image(self):
        """Composite current rotated forearm onto body as one flat ImageMobject (no double-cap fade artifact)."""
        body_rgba, _, icx, icy, R_px, W, H = _build_pivoting_arm_assets()
        out = body_rgba.copy()
        rot = self._rotated_array(self.bend.get_value())
        sx0, sx1 = max(0, icx - R_px), min(W, icx + R_px)
        sy0, sy1 = max(0, icy - R_px), min(H, icy + R_px)
        px0, py0 = sx0 - (icx - R_px), sy0 - (icy - R_px)
        px1, py1 = px0 + (sx1 - sx0), py0 + (sy1 - sy0)
        sub = rot[py0:py1, px0:px1]
        a = sub[:, :, 3:4].astype(np.float32) / 255.0
        dst = out[sy0:sy1, sx0:sx1, :3].astype(np.float32)
        src = sub[:, :, :3].astype(np.float32)
        out[sy0:sy1, sx0:sx1, :3] = np.clip(src * a + dst * (1.0 - a), 0, 255).astype(np.uint8)
        return _fit_picture(ImageMobject(out))


def point(xy):
    return np.array([xy[0], xy[1], 0.0], dtype=float)


def keep_above(mob, z):
    """Pin z-index and keep mob in the foreground rendering pass above moving images."""
    mob.set_z_index(z)
    mob.add_updater(lambda m: m.set_z_index(z))
    return mob


def redraw_at_z(fn, z):
    """always_redraw wrapper that preserves z_index across every become() call."""
    mob = always_redraw(fn)
    mob.set_z_index(z)
    mob.add_updater(lambda m: m.set_z_index(z))
    return mob


def tag():
    t = scope_tag(size=28, color=TEXT)
    t.set_z_index(100)
    t.add_updater(lambda m, dt: m.set_z_index(100))
    return t


def add_watermark(scene):
    scene.add_foreground_mobject(tag())


def label(words, xy, color=TEXT, size=30):
    t = T(words, size, color, weight=SEMIBOLD).move_to(point(xy))
    t.set_z_index(16)
    return t


def step_label(words, color=TEXT, y=0.35, size=32, x=LABEL_X):
    txt = T(words, size=size, color=color, weight=SEMIBOLD).move_to([x, y, 0.0])
    rule = Line(LEFT * 0.60, RIGHT * 0.60, color=color, stroke_width=3.5, stroke_opacity=0.85)
    rule.next_to(txt, DOWN, buff=0.16)
    g = VGroup(txt, rule)
    g.set_z_index(16)
    return g


def anatomy_callout(words, label_xy, target_pt, color=TEXT, size=30, start_offset=None, end_gap=0.14):
    """Label positioned near its anatomical target with a clean leader line and target dot."""
    txt = T(words, size=size, color=color, weight=SEMIBOLD).move_to(point(label_xy))
    rule = Line(LEFT * 0.52, RIGHT * 0.52, color=color, stroke_width=3.0, stroke_opacity=0.85)
    rule.next_to(txt, DOWN, buff=0.12)
    p0 = rule.get_bottom() + DOWN * 0.14 if start_offset is None else point(label_xy) + point(start_offset)
    vec = target_pt - p0
    dist = float(np.linalg.norm(vec))
    u = vec / max(1e-4, dist)
    p1 = target_pt - u * end_gap
    ln = Line(p0, p1, color=color, stroke_width=2.4, stroke_opacity=0.82)
    dot = Dot(p1, radius=0.055, color=color, fill_opacity=0.95)
    g = VGroup(ln, dot, txt, rule)
    g.set_z_index(16)
    return g


def make_sensory_receptor_callout(ear_pt_z):
    """Close-in teal 'sensory receptor' label with a clean leader line directly to the teal ear glow."""
    txt = T("sensory receptor", size=30, color=TEAL, weight=SEMIBOLD).move_to(point((-2.90, 2.55)))
    p0 = np.array([-1.65, 2.22, 0.0])
    p1 = ear_pt_z + np.array([-0.22, 0.10, 0.0])
    ln = Line(p0, p1, color=TEAL, stroke_width=2.4, stroke_opacity=0.85)
    dot = Dot(p1, radius=0.055, color=TEAL, fill_opacity=0.95)
    g = VGroup(ln, dot, txt)
    return keep_above(g, 16)


def make_brain_callout(brain_glow):
    """Purple 'brain' label in the right third with a clean leader line to the brain shape's upper-right edge."""
    txt = T("brain", size=34, color=PURPLE, weight=SEMIBOLD).move_to(point((3.45, 2.55)))
    p0 = txt.get_left() + LEFT * 0.14
    p1 = np.array([brain_glow.get_right()[0] - 0.06, brain_glow.get_top()[1] - 0.08, 0.0])
    ln = Line(p0, p1, color=PURPLE, stroke_width=2.6, stroke_opacity=0.85)
    dot = Dot(p1, radius=0.055, color=PURPLE, fill_opacity=0.95)
    g = VGroup(ln, dot, txt)
    return keep_above(g, 16)


def stroke(a, b, color=TEXT, width=6):
    return Line(a, b, stroke_width=width, color=color)


def switch_pose(scene, old_im, new_im, seconds=0.14, extra=()):
    """Quick pose change (at most 0.15 s fade; never a long ghostly double-exposure cross-fade)."""
    dt = min(0.15, max(0.0, float(seconds)))
    if dt <= 0.01:
        new_im.set_z_index(-5)
        scene.remove(old_im)
        scene.add(new_im)
        if extra:
            scene.play(*extra, run_time=0.14)
        return
    new_im.set_z_index(-4.8)
    scene.play(FadeIn(new_im, run_time=dt, rate_func=smooth), *extra, run_time=dt)
    scene.remove(old_im)
    new_im.set_z_index(-5)


def animate_push(scene, old_im, new_im, *, reverse=False, thigh_pos=None, seconds=0.20, extra=()):
    """Crisp single-frame pose snap between crouched p1 and pushing p2 (no ghosted double-exposure)."""
    new_im.set_z_index(-5)
    scene.remove(old_im)
    scene.add(new_im)
    if thigh_pos is not None:
        thigh_pos.set_value(0.0 if reverse else 1.0)
    if extra:
        scene.play(*extra, run_time=seconds, rate_func=smooth)


def dip_pose(scene, old_ims, new_ims, out_time=0.14, in_time=0.15, out_extra=(), in_extra=()):
    """Clean dip-through-slate transition (<= 0.15 s each) so two bodies never overlap."""
    out_dt = min(0.15, float(out_time))
    in_dt = min(0.15, float(in_time))
    olds = list(old_ims) if isinstance(old_ims, (list, tuple)) else [old_ims]
    news = list(new_ims) if isinstance(new_ims, (list, tuple)) else [new_ims]
    scene.play(*(FadeOut(m) for m in olds), *out_extra, run_time=out_dt)
    scene.remove(*olds)
    for m in news:
        m.set_z_index(-5)
    scene.play(*(FadeIn(m) for m in news), *in_extra, run_time=in_dt)


def _curve_mob(pts, color=BLUE, width=4.0):
    m = VMobject(color=color, stroke_width=width, fill_opacity=0)
    m.set_points_smoothly([np.array(p, dtype=float) for p in pts])
    return m


def make_trace_from_curves(curves, color=BLUE, width=4.0, opacity=0.56):
    cores = VGroup()
    glows = VGroup()
    for seg in curves:
        core = seg.copy().set_stroke(color=color, width=width, opacity=opacity).set_fill(opacity=0)
        glow = seg.copy().set_stroke(color=color, width=width * 2.2, opacity=opacity * 0.26).set_fill(opacity=0)
        cores.add(core)
        glows.add(glow)
    g = VGroup(glows, cores)
    g.set_z_index(4)
    return g


def smooth_trace(pts, color=BLUE, width=4.0, opacity=0.56):
    return make_trace_from_curves([_curve_mob(pts, color=color, width=width)], color=color, width=width, opacity=opacity)


def draw_trace(trace, run_time=0.50):
    glows, cores = trace[0], trace[1]
    n = len(cores)
    if n == 1:
        return AnimationGroup(Create(glows[0]), Create(cores[0]), run_time=run_time)
    seg_t = run_time / float(n)
    return Succession(*[
        AnimationGroup(Create(glows[i]), Create(cores[i]), run_time=seg_t)
        for i in range(n)
    ])


def _sample_trace(cores, u):
    segs = list(cores)
    if len(segs) == 1:
        return segs[0].point_from_proportion(float(np.clip(u, 0.0, 1.0)))
    cum = getattr(cores, "_cum_lens", None)
    if cum is None:
        lens = []
        for s in segs:
            pts = [s.point_from_proportion(k / 24.0) for k in range(25)]
            lens.append(sum(float(np.linalg.norm(pts[k + 1] - pts[k])) for k in range(24)))
        total = max(1e-6, sum(lens))
        cum = [0.0]
        acc = 0.0
        for ln in lens:
            acc += ln / total
            cum.append(acc)
        cum[-1] = 1.0
        cores._cum_lens = cum
    u = float(np.clip(u, 0.0, 1.0))
    for i in range(len(segs)):
        if u <= cum[i + 1] or i == len(segs) - 1:
            span = max(1e-6, cum[i + 1] - cum[i])
            local_u = float(np.clip((u - cum[i]) / span, 0.0, 1.0))
            return segs[i].point_from_proportion(local_u)
    return segs[-1].point_from_proportion(1.0)


def make_ear_glow(pt, scale=1.0, alpha=1.0):
    """Soft translucent teal inner-ear receptor ring/halo (never an opaque earbud)."""
    outer = Circle(radius=0.28 * scale, stroke_width=0, fill_color=TEAL, fill_opacity=0.14 * alpha).move_to(pt)
    mid = Circle(radius=0.18 * scale, stroke_width=0, fill_color=TEAL, fill_opacity=0.26 * alpha).move_to(pt)
    ring = Circle(radius=0.115 * scale, stroke_color=TEAL, stroke_width=3.2, stroke_opacity=0.92 * alpha,
                  fill_color=TEAL, fill_opacity=0.16 * alpha).move_to(pt)
    g = VGroup(outer, mid, ring)
    g.set_z_index(7)
    return g


def make_receptor_glow(pt, radius=0.11):
    outer = Circle(radius=radius * 2.5, stroke_width=0, fill_color=TEAL, fill_opacity=0.18).move_to(pt)
    mid = Circle(radius=radius * 1.6, stroke_width=0, fill_color=TEAL, fill_opacity=0.36).move_to(pt)
    core = Dot(pt, radius=radius, color=TEAL, fill_opacity=0.96)
    g = VGroup(outer, mid, core)
    g.set_z_index(7)
    return g


def make_eye_glow(pt):
    """Tight teal eye-receptor highlight sitting cleanly on the eye without bleeding."""
    outer = Circle(radius=0.10, stroke_width=0, fill_color=TEAL, fill_opacity=0.20).move_to(pt)
    mid = Circle(radius=0.065, stroke_width=0, fill_color=TEAL, fill_opacity=0.42).move_to(pt)
    core = Dot(pt, radius=0.036, color=TEAL, fill_opacity=0.96)
    g = VGroup(outer, mid, core)
    g.set_z_index(7)
    return g


def _p3_brain_landmarks(pose_key):
    """Calibrated cranial-vault landmarks for standing poses (p3/p4) so brain_shape sits
    entirely inside the cranium: behind the forehead contour, above the eyebrows/eye,
    and clear of the hair bun."""
    return {
        **L[pose_key],
        "head_top": [520, 40],
        "chin": [572, 168],
        "ear": [500, 120],
        "forehead": [562, 84],
    }


def _p3_path_landmarks(pose_key):
    """Calibrated central-neck/spinal-cord landmarks for standing poses (p3/p4) so
    body_brain_path ascends strictly inside the central neck/spinal cord into the base
    of the purple brain, never bulging outside the neck and never detouring through the ear."""
    return {
        **L[pose_key],
        "head_top": [520, 40],
        "chin": [572, 168],
        "ear": [524, 122],
        "forehead": [574, 84],
        "neck_midline_top": [540, 160],
        "neck_midline_bottom": [536, 198],
        "sternum_top": [532, 236],
        "shoulder_left_joint": [596, 266],
        "shoulder_right_joint": [448, 266],
    }


def make_brain_overlay(im, pose_key):
    """Translucent purple anatomical brain inside the upper skull via head_overlays.brain_shape."""
    lm = _p3_brain_landmarks(pose_key) if pose_key in ("p3", "p4", "p5", "p6") else L[pose_key]
    b = brain_shape(px, im, lm, color=PURPLE, opacity=0.34, stroke=3.0)
    b.set_z_index(7)
    return b


def quad_angle(im, pose_key):
    if pose_key == "p1":
        v = px(im, 382, 672) - px(im, 394, 580)
    else:
        v = px(im, 345, 610) - px(im, 462, 518)
    ang = float(np.arctan2(v[1], v[0]))
    while ang < 0.0:
        ang += PI
    return ang


def make_thigh_glow(alpha_tracker, tighten_tracker, pos_tracker, p1_im, p2_im):
    """Translucent red quadriceps muscle-belly glow strictly inside the anterior rear thigh."""
    p1_pt = px(p1_im, *P1_QUAD)
    p2_pt = px(p2_im, *P2_QUAD)
    ang1 = quad_angle(p1_im, "p1")
    ang2 = quad_angle(p2_im, "p2")

    def draw():
        a = float(np.clip(alpha_tracker.get_value(), 0.0, 1.0))
        if a <= 0.01:
            return VGroup()
        k = float(np.clip(tighten_tracker.get_value(), 0.0, 1.0))
        u = float(np.clip(pos_tracker.get_value(), 0.0, 1.0))
        c = interpolate(p1_pt, p2_pt, u)
        ang = interpolate(ang1, ang2, u)
        size_s = interpolate(0.85, 0.94, u)
        w_s = (1.0 - 0.22 * k) * size_s
        h_s = (1.0 + 0.16 * k) * size_s
        boost = 1.0 + 0.38 * k
        outer = Ellipse(width=0.66 * w_s, height=0.22 * h_s, stroke_width=0,
                        fill_color=RED, fill_opacity=min(0.92, 0.24 * boost * a))
        mid = Ellipse(width=0.49 * w_s, height=0.16 * h_s, stroke_width=0,
                      fill_color=RED, fill_opacity=min(0.92, 0.44 * boost * a))
        inner = Ellipse(width=0.32 * w_s, height=0.10 * h_s, stroke_width=0,
                        fill_color=RED, fill_opacity=min(0.92, 0.66 * boost * a))
        return VGroup(outer, mid, inner).rotate(ang).move_to(c)

    return redraw_at_z(draw, 8)


def make_block_glow(pt, scale=1.0):
    outer = Ellipse(width=0.68 * scale, height=0.22 * scale, stroke_width=0, fill_color=ORANGE, fill_opacity=0.34)
    mid = Ellipse(width=0.46 * scale, height=0.14 * scale, stroke_width=0, fill_color=ORANGE, fill_opacity=0.72)
    core = Ellipse(width=0.24 * scale, height=0.07 * scale, stroke_width=0, fill_color=TEXT, fill_opacity=0.94)
    g = VGroup(outer, mid, core).rotate(P2_BLOCK_ANGLE).move_to(pt)
    g.set_z_index(10)
    return g


def make_block_glow_pair(rear_pt, front_pt):
    g = VGroup(make_block_glow(rear_pt, scale=1.0), make_block_glow(front_pt, scale=0.88))
    g.set_z_index(10)
    return g


def starter():
    g = VGroup(
        RoundedRectangle(width=0.62, height=0.22, corner_radius=0.06,
                         stroke_width=0, fill_color=GOLD, fill_opacity=1),
        Polygon(point((-0.20, 0)), point((-0.02, 0)), point((-0.14, -0.35)),
                point((-0.35, -0.35)), stroke_width=0, fill_color=GOLD, fill_opacity=1),
    ).move_to(GUN_MUZZLE + point((-0.38, -0.05)))
    return keep_above(g, 12)


class Clock:
    """Unnumbered white schematic stopwatch locked to CLOCK_AT with a single dt updater."""

    def __init__(self, phase=0.0):
        self.phase = ValueTracker(float(phase))
        self._running = False
        self._target = float(phase)
        self._speed = 0.0
        self.art = self.draw()
        self.art.add_updater(self._update)

    def _update(self, mob, dt):
        if self._running and dt > 0:
            nxt = min(self._target, self.phase.get_value() + self._speed * dt)
            self.phase.set_value(nxt)
            if nxt >= self._target:
                self._running = False
        mob.become(self.draw())
        mob.set_z_index(20)

    def draw(self):
        c = CLOCK_AT
        a = float(self.phase.get_value()) * TAU
        r = 0.58
        rim = Circle(radius=r, color=TEXT, stroke_width=3.6, fill_color=INK, fill_opacity=0.94).move_to(c)
        stem = RoundedRectangle(width=0.30, height=0.13, corner_radius=0.04,
                                color=TEXT, stroke_width=2.2, fill_color=INK, fill_opacity=0.94).next_to(rim, UP, buff=0.04)
        ticks = VGroup(*[
            Line(c + (r - 0.11) * d, c + (r - 0.03) * d, color=TEXT, stroke_width=2.0, stroke_opacity=0.55)
            for d in (UP, RIGHT, DOWN, LEFT)
        ])
        fill = Sector(radius=r - 0.10, start_angle=PI / 2 - a, angle=max(0.001, a),
                      arc_center=c, stroke_width=0, fill_color=TEXT,
                      fill_opacity=0.42 if a > 0.0005 else 0.0)
        hand = Line(c, c + (r - 0.16) * np.array([np.sin(a), np.cos(a), 0.0]),
                    color=TEXT, stroke_width=4.2)
        pin = Dot(c, radius=0.06, color=TEXT)
        g = VGroup(rim, stem, ticks, fill, hand, pin)
        g.set_z_index(20)
        return g

    def run(self, scene, until=None, stop=CLOCK_STOP, extra_time=0.0, duration=None, kick=0.0):
        if duration is not None:
            remaining = float(duration)
        else:
            remaining = float(scene.t_of(until) - scene.elapsed()) + float(extra_time)
        self._target = float(stop)
        if kick > 0.0 and float(self.phase.get_value()) < kick:
            self.phase.set_value(min(self._target, float(kick)))
            self.art.become(self.draw())
            self.art.set_z_index(20)
        self._speed = max(0.0, (self._target - float(self.phase.get_value())) / max(0.15, remaining))
        self._running = True
        self.art.resume_updating()

    def stop(self, at=CLOCK_STOP):
        self._running = False
        self.phase.set_value(float(at))
        self.art.become(self.draw())
        self.art.set_z_index(20)


def make_clock_start_pulse(total_seconds):
    """Brief crisp white pulse ring at CLOCK_AT padded to match a parent play()'s run_time."""
    ring = Circle(radius=0.60, color=TEXT, stroke_width=3.6, stroke_opacity=0.88).move_to(CLOCK_AT)
    ring.set_z_index(22)
    tail = max(0.01, float(total_seconds) - 0.44)
    anim = Succession(
        FadeIn(ring, run_time=0.08),
        ring.animate(run_time=0.36).scale(1.25).set_opacity(0.0),
        Wait(tail),
    )
    return ring, anim


def make_sound_arcs(progress, origin_or_fn, receiver_or_fn, count=4, spread=0.28, color=GOLD, z=14):
    """Tight concentric acoustic wavefronts aimed from origin directly to receiver, ending on target."""
    def fronts():
        origin = origin_or_fn() if callable(origin_or_fn) else origin_or_fn
        receiver = receiver_or_fn() if callable(receiver_or_fn) else receiver_or_fn
        vec = receiver - origin
        dist = float(np.linalg.norm(vec))
        if dist < 1e-4:
            return VGroup()
        direction = angle_of_vector(vec)
        long_range = dist > 2.0
        step = 0.08 if long_range else 0.11
        max_frac = 1.03 if long_range else 1.02
        scale_p = max_frac + step * max(0, count - 1)
        g = VGroup()
        for i in range(count):
            frac = float(np.clip(scale_p * progress.get_value() - step * i, 0.0, max_frac))
            fade_end = (max_frac - frac) / 0.03 if long_range else (max_frac - frac) * 14.0  # full strength at the ear, fade just past it
            op = min(1.0, frac * 11.0, fade_end)
            if op <= 0.01 or frac <= 0.008:
                continue
            r = max(0.05, dist * frac)
            if long_range:
                half_ang = min(spread, 0.085, 0.20 / max(0.40, r))
            else:
                half_ang = spread
            glow = Arc(radius=r, start_angle=direction - half_ang, angle=2 * half_ang,
                       arc_center=origin, color=color, stroke_width=8.5, stroke_opacity=0.22 * op)
            core = Arc(radius=r, start_angle=direction - half_ang, angle=2 * half_ang,
                       arc_center=origin, color=color, stroke_width=4.2, stroke_opacity=0.96 * op)
            g.add(glow, core)
        return g

    return redraw_at_z(fronts, z)


def sound_waves(scene, origin, receiver, seconds=2.6, count=4, spread=0.28, color=GOLD, *, during=()):
    """Concentric acoustic wavefronts travelling smoothly from origin to receiver."""
    progress = ValueTracker(0.0)
    arcs = make_sound_arcs(progress, origin, receiver, count=count, spread=spread, color=color, z=14)
    scene.add(arcs)
    scene.play(progress.animate.set_value(1.0), *during, run_time=seconds, rate_func=linear)
    scene.remove(arcs)


def ripple_ring(scene, center, color, r0=0.12, r1=0.52, seconds=0.75, stroke_w=4.0, *, during=()):
    p = ValueTracker(0.0)

    def mk():
        v = float(np.clip(p.get_value(), 0.0, 1.0))
        op = (1.0 - v) * min(1.0, v * 8.0)
        if op <= 0.01:
            return VGroup()
        return Circle(radius=r0 + (r1 - r0) * v, color=color,
                      stroke_width=stroke_w * (1.0 - 0.45 * v), stroke_opacity=op).move_to(center)

    mob = redraw_at_z(mk, 14)
    scene.add(mob)
    scene.play(p.animate.set_value(1.0), *during, run_time=seconds, rate_func=rush_from)
    scene.remove(mob)


def stop_clock_beat(scene, clock, stop=CLOCK_STOP, extra=()):
    clock.stop(stop)
    ring = Circle(radius=0.62, color=TEXT, stroke_width=4.0, stroke_opacity=0.9).move_to(CLOCK_AT)
    ring.set_z_index(22)
    scene.play(
        *extra,
        Succession(
            FadeIn(ring, run_time=0.12),
            ring.animate(run_time=0.48).scale(1.35).set_opacity(0.0),
        ),
    )
    scene.remove(ring)


def send_pulse(scene, trace, seconds=1.6, color=BLUE, scale=1.0, *, during=()):
    """Send one luminous comet pulse smoothly along a trace's core curve(s)."""
    cores = trace[1]
    progress = ValueTracker(0.0)

    def comet():
        f = progress.get_value()
        g = VGroup()
        for i in range(6, -1, -1):
            u = float(np.clip(f * 1.18 - i * 0.026, 0.0, 1.0))
            env = min(1.0, u * 18.0, (1.0 - u) * 18.0)
            if env <= 0.01:
                continue
            pos = _sample_trace(cores, u)
            r = max(0.02, (0.12 - i * 0.011) * scale)
            g.add(Dot(pos, radius=r, color=color, fill_opacity=env * (0.90 - i * 0.11), stroke_width=0))
        u0 = float(np.clip(f * 1.18, 0.0, 1.0))
        env0 = min(1.0, u0 * 18.0, (1.0 - u0) * 18.0)
        if env0 > 0.01:
            pos0 = _sample_trace(cores, u0)
            g.add(Dot(pos0, radius=0.20 * scale, color=color, fill_opacity=0.24 * env0, stroke_width=0))
            g.add(Dot(pos0, radius=0.052 * scale, color=TEXT, fill_opacity=0.92 * env0, stroke_width=0))
        return g

    packet = redraw_at_z(comet, 14)
    scene.add(packet)
    scene.play(progress.animate.set_value(1.0), *during, run_time=seconds, rate_func=linear)
    scene.remove(packet)


def send_line_pulse(scene, a, b, seconds=1.0, color=BLUE, scale=0.92, *, during=()):
    tr = smooth_trace([a, (a + b) / 2.0, b], color=color, width=4.0, opacity=0.0)
    send_pulse(scene, tr, seconds=seconds, color=color, scale=scale, during=during)


def make_bundle_pulses(progress, fibers, waves=1):
    """Bright comet pulse wave(s) travelling along every parallel fiber in nerve_inset."""
    def wave():
        f_total = progress.get_value() * waves
        g = VGroup()
        for w_idx in range(waves):
            f = f_total - w_idx
            if f < -0.05 or f > 1.15:
                continue
            for idx, fiber in enumerate(fibers):
                stagger = 0.020 * abs(idx - 2)
                for tail in range(4, -1, -1):
                    u = float(np.clip(f * 1.14 - stagger - tail * 0.032, 0.0, 1.0))
                    env = min(1.0, u * 16.0, (1.0 - u) * 16.0)
                    if env <= 0.01:
                        continue
                    pos = fiber.point_from_proportion(u)
                    r = 0.082 - tail * 0.012
                    g.add(Dot(pos, radius=r, color=BLUE, fill_opacity=env * (0.95 - tail * 0.17), stroke_width=0))
                u0 = float(np.clip(f * 1.14 - stagger, 0.0, 1.0))
                env0 = min(1.0, u0 * 16.0, (1.0 - u0) * 16.0)
                if env0 > 0.01:
                    pos0 = fiber.point_from_proportion(u0)
                    g.add(Dot(pos0, radius=0.16, color=BLUE, fill_opacity=0.28 * env0, stroke_width=0))
                    g.add(Dot(pos0, radius=0.044, color=TEXT, fill_opacity=0.96 * env0, stroke_width=0))
        return g

    return redraw_at_z(wave, 14)


def send_bundle_pulses(scene, fibers, seconds=2.2, waves=2, *, during=()):
    progress = ValueTracker(0.0)
    dots = make_bundle_pulses(progress, fibers, waves=waves)
    scene.add(dots)
    scene.play(progress.animate.set_value(1.0), *during, run_time=seconds, rate_func=linear)
    scene.remove(dots)


def inset_ring(center, radius):
    ring = Circle(radius=radius, stroke_color=RAIL, stroke_width=3,
                  fill_color=INK, fill_opacity=0.94).move_to(center)
    ring.set_z_index(5)
    return ring


def leader_line(body_pt, inset_center, inset_radius, gap=0.26):
    vec = inset_center - body_pt
    dist = float(np.linalg.norm(vec))
    if dist < 1e-4:
        return VGroup()
    u = vec / dist
    ln = Line(body_pt + u * gap, inset_center - u * inset_radius,
              color=RAIL, stroke_width=2.4, stroke_opacity=0.80)
    ln.set_z_index(4)
    return ln


def arched_leader_line(p1_im, body_pt, inset_center, inset_radius):
    """Smooth leader line curving behind the jaw and below the chin into the inset without crossing face or skull."""
    neck_pt = px(p1_im, *L["p1"]["neck_midline_top"])
    chin_pt = px(p1_im, *L["p1"]["chin"])
    p0 = body_pt + np.array([-0.14, -0.14, 0.0])
    p1 = np.array([min(body_pt[0] - 0.18, neck_pt[0] + 0.24), neck_pt[1] - 0.10, 0.0])
    p2 = np.array([chin_pt[0] - 0.55, chin_pt[1] - 0.28, 0.0])
    p3 = np.array([1.55, -1.00, 0.0])
    v_rim = p3 - inset_center
    v_rim = v_rim / max(1e-4, float(np.linalg.norm(v_rim)))
    p_rim = inset_center + v_rim * inset_radius

    ln = VMobject(stroke_color=RAIL, stroke_width=2.4, stroke_opacity=0.82, fill_opacity=0)
    ln.set_points_smoothly([p0, p1, p2, p3, p_rim])
    ln.set_z_index(4)
    return ln


def nerve_leader_line(p1_im, body_mid_pt, inset_center, inset_radius):
    """Leader line anchored directly onto the blue ear-to-brain nerve segment, arching over the
    crown (clear of face, earlobe, and inset title) into the circular nerve inset rim."""
    head_top = px(p1_im, *L["p1"]["head_top"])
    forehead = px(p1_im, *L["p1"]["forehead"])
    p0 = body_mid_pt.copy()
    p1 = np.array([body_mid_pt[0] + 0.06, head_top[1] - 0.12, 0.0])
    p2 = np.array([forehead[0] + 0.10, head_top[1] + 0.32, 0.0])
    p3 = np.array([forehead[0] + 1.15, forehead[1] + 0.05, 0.0])
    p4 = np.array([inset_center[0] - inset_radius - 0.50, -0.05, 0.0])
    rim_dir = np.array([np.cos(2.70), np.sin(2.70), 0.0])
    p_rim = inset_center + rim_dir * inset_radius

    ln = VMobject(stroke_color=RAIL, stroke_width=2.4, stroke_opacity=0.82, fill_opacity=0)
    ln.set_points_smoothly([p0, p1, p2, p3, p4, p_rim])
    ln.set_z_index(4)
    anchor = Dot(p0, radius=0.055, color=BLUE, fill_opacity=0.95)
    anchor.set_z_index(8)
    return VGroup(ln, anchor)


def ear_inset(p1_im, body_ear_pt):
    """Flat schematic receptor-cell close-up (gold wavefronts -> teal cell -> blue fiber)."""
    c = INSET_RACE
    ring = inset_ring(c, INSET_RACE_R)
    link = arched_leader_line(p1_im, body_ear_pt, c, INSET_RACE_R)
    cell_x = c[0] - 0.08
    cell_body = RoundedRectangle(
        width=0.38, height=0.92, corner_radius=0.16,
        stroke_color=TEAL, stroke_width=3.0, fill_color=TEAL, fill_opacity=0.30,
    ).move_to([cell_x, c[1], 0.0])
    nucleus = Circle(radius=0.10, stroke_width=0, fill_color=TEAL, fill_opacity=0.88).move_to([cell_x, c[1], 0.0])
    cilia = VGroup(*[
        Line([cell_x - 0.36, c[1] + dy, 0.0], [cell_x - 0.19, c[1] + dy, 0.0],
             color=TEAL, stroke_width=3.6)
        for dy in (-0.22, 0.0, 0.22)
    ])
    fiber_start = np.array([cell_x + 0.20, c[1], 0.0])
    fiber_end = np.array([c[0] + 1.18, c[1], 0.0])
    fiber = Line(fiber_start, fiber_end, color=BLUE, stroke_width=5.0)
    title = T("ear: receptor cells\nstart a signal", 28, TEAL, weight=SEMIBOLD).move_to([c[0], 0.86, 0.0])
    g = VGroup(link, ring, cilia, cell_body, nucleus, fiber, title)
    g.set_z_index(6)
    wave_origin = np.array([c[0] - 1.24, c[1], 0.0])
    wave_target = np.array([cell_x - 0.30, c[1], 0.0])
    return g, wave_origin, wave_target, fiber_start, fiber_end


def nerve_inset(p1_im, body_mid_pt):
    c = INSET_RACE
    ring = inset_ring(c, INSET_RACE_R)
    link = nerve_leader_line(p1_im, body_mid_pt, c, INSET_RACE_R)
    fibers = VGroup(*[
        Line([c[0] - 1.12, c[1] + dy, 0.0], [c[0] + 1.12, c[1] + dy, 0.0],
             color=BLUE, stroke_width=3.8, stroke_opacity=0.80)
        for dy in (-0.44, -0.22, 0.0, 0.22, 0.44)
    ])
    title = T("nerve: fiber bundle", 28, BLUE, weight=SEMIBOLD).move_to([c[0], 0.68, 0.0])
    g = VGroup(link, ring, fibers, title)
    g.set_z_index(6)
    return g, fibers


def _p1_head_landmarks():
    """Calibrated brainstem, internal neck, and mid-back spine anchor points so body_brain_path
    starts cleanly at the base of the skull/brain and routes down the middle of the back
    inside the torso silhouette."""
    return {
        **L["p1"],
        "ear": L["p1"]["ear"],
        "neck_midline_top": [862, 392],
        "neck_midline_bottom": [762, 398],
        "sternum_top": [650, 405],
        "spine_mid": P1_SPINE_MID,
    }


def p1_ear_trace(im, opacity=0.56):
    return smooth_trace([
        px(im, *L["p1"]["ear"]),
        px(im, *L["p1"]["ear_to_brain_mid"]),
        px(im, *L["p1"]["brain_center"]),
    ], opacity=opacity)


def p1_spine_trace(im, opacity=0.56):
    head_seg = body_brain_path(px, im, _p1_head_landmarks(), end="spine_mid", color=BLUE, width=4.0)
    sp_mid = px(im, *P1_SPINE_MID)
    sp_low = px(im, *P1_SPINE_LOWER)
    pelvis = px(im, *P1_PELVIS)
    lower_seg = _curve_mob([sp_mid, sp_low, pelvis], color=BLUE, width=4.0)
    return make_trace_from_curves([head_seg, lower_seg], opacity=opacity)


def p1_leg_trace(im, opacity=0.56):
    return smooth_trace([
        px(im, *P1_PELVIS),
        px(im, 416, 538),
        px(im, *P1_THIGH_UPPER),
        px(im, *P1_QUAD),
    ], opacity=opacity)


def p1_motor_trace(im, opacity=0.56):
    head_seg = body_brain_path(px, im, _p1_head_landmarks(), end="spine_mid", color=BLUE, width=4.0)
    body_seg = _curve_mob([
        px(im, *P1_SPINE_MID),
        px(im, *P1_SPINE_LOWER),
        px(im, *P1_PELVIS),
        px(im, 416, 538),
        px(im, *P1_THIGH_UPPER),
        px(im, *P1_QUAD),
    ], color=BLUE, width=4.0)
    return make_trace_from_curves([head_seg, body_seg], opacity=opacity)


def p3_right_arm_trace(im):
    arm_seg = _curve_mob([
        px(im, *L["p3"]["fingertips_left"]),
        px(im, 792, 444),
        px(im, 758, 418),
        px(im, 716, 386),
        px(im, 674, 348),
        px(im, 648, 322),
        px(im, 622, 294),
        px(im, 596, 266),
    ], color=BLUE, width=4.0)
    head_seg = body_brain_path(
        px, im, _p3_path_landmarks("p3"), end="shoulder_left_joint", color=BLUE, width=4.0, reverse=True,
    )
    return make_trace_from_curves([arm_seg, head_seg])


def p3_left_arm_trace(im):
    arm_seg = _curve_mob([
        px(im, *L["p3"]["forearm_right"]),
        px(im, *L["p3"]["elbow_right"]),
        px(im, 408, 298),
        px(im, 448, 266),
    ], color=BLUE, width=4.0)
    head_seg = body_brain_path(
        px, im, _p3_path_landmarks("p3"), end="shoulder_right_joint", color=BLUE, width=4.0, reverse=True,
    )
    return make_trace_from_curves([arm_seg, head_seg])


def p3_blood_trace(im):
    seg = body_brain_path(
        px, im, _p3_path_landmarks("p3"), end="chest_blood_vessel", color=BLUE, width=4.0, reverse=True,
    )
    return make_trace_from_curves([seg])


def p3_eye_trace(im):
    eye_pt = px(im, *L["p3"]["eye"])
    brain_pt = px(im, 526, 84)
    mid_pt = interpolate(eye_pt, brain_pt, 0.5)
    return smooth_trace([eye_pt, mid_pt, brain_pt])


def p3_elbow_trace(im):
    arm_seg = _curve_mob([
        px(im, *L["p4"]["elbow_left"]),
        px(im, 648, 314),
        px(im, 622, 290),
        px(im, 596, 266),
    ], color=BLUE, width=4.0)
    head_seg = body_brain_path(
        px, im, _p3_path_landmarks("p4"), end="shoulder_left_joint", color=BLUE, width=4.0, reverse=True,
    )
    return make_trace_from_curves([arm_seg, head_seg])


class S00Hook(SpokenScene):
    def construct(self):
        self.camera.background_color = FIELD
        p1, p2 = pose("p1"), pose("p2")
        clock = Clock(0.0)
        gun = starter()
        question = keep_above(label("Gun to push: what happens?", (-2.05, 3.38), TEXT, 37), 16)
        self.add(p1, gun, clock.art, question)
        add_watermark(self)

        p1_ear = px(p1, *L["p1"]["ear"])
        p2_rear_block = px(p2, *P2_REAR_CONTACT)
        p2_front_block = px(p2, *P2_FRONT_CONTACT)

        thigh_alpha = ValueTracker(0.0)
        thigh_tighten = ValueTracker(0.0)
        thigh_pos = ValueTracker(0.0)
        thigh_glow = make_thigh_glow(thigh_alpha, thigh_tighten, thigh_pos, p1, p2)

        self.at("starting gun")
        sound_waves(self, GUN_MUZZLE, p1_ear, seconds=2.60)

        self.at("a certified system")
        clock.run(self, "the block sends", stop=CLOCK_STOP, extra_time=0.45, kick=0.010)
        c_ring, c_anim = make_clock_start_pulse(2.55)
        sound_waves(self, GUN_MUZZLE, p1_ear, seconds=2.55, during=(c_anim,))
        self.remove(c_ring)

        self.at("the block sends")
        self.add(thigh_glow)
        self.play(thigh_alpha.animate.set_value(1.0), thigh_tighten.animate.set_value(1.0), run_time=0.22)
        contact = make_block_glow_pair(p2_rear_block, p2_front_block)
        animate_push(
            self, p1, p2, reverse=False, thigh_pos=thigh_pos, seconds=0.20,
            extra=(FadeIn(contact, run_time=0.16),),
        )
        stop_clock_beat(self, clock, stop=CLOCK_STOP, extra=(FadeOut(contact, run_time=0.45),))
        self.remove(contact)

        self.at("before that push")
        p1_back = pose("p1")
        animate_push(
            self, p2, p1_back, reverse=True, thigh_pos=thigh_pos, seconds=0.28,
            extra=(question.animate.set_opacity(0.55), thigh_alpha.animate.set_value(0.0)),
        )
        self.remove(thigh_glow)

        # Subtle internal-pathway preview during the closing tease ("several steps happen inside the runner").
        rem = self.narration_s - self.elapsed()
        if rem > 2.2:
            t_scale = min(1.0, (rem - 0.25) / 3.40)
            pre_ear = make_ear_glow(p1_ear, alpha=0.55)
            pre_ear_tr = p1_ear_trace(p1_back, opacity=0.34)
            pre_brain = brain_shape(px, p1_back, L["p1"], color=PURPLE, opacity=0.22, stroke=2.4)
            pre_brain.set_z_index(7)
            pre_motor = p1_motor_trace(p1_back, opacity=0.32)

            self.play(FadeIn(pre_ear), draw_trace(pre_ear_tr, run_time=0.45 * t_scale), run_time=0.45 * t_scale)
            send_pulse(
                self, pre_ear_tr, seconds=0.80 * t_scale, scale=0.68,
                during=(Succession(Wait(0.35 * t_scale), FadeIn(pre_brain, run_time=0.40 * t_scale)),),
            )
            self.play(draw_trace(pre_motor, run_time=0.50 * t_scale))
            send_pulse(self, pre_motor, seconds=1.10 * t_scale, scale=0.66)
            self.play(
                FadeOut(pre_ear), FadeOut(pre_ear_tr), FadeOut(pre_brain), FadeOut(pre_motor),
                run_time=0.50 * t_scale,
            )
            self.remove(pre_ear, pre_ear_tr, pre_brain, pre_motor)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Stimulus to Signal: Why Reactions Take Time"
    LESSON = "Stimulus, Receptor, Message, Response"

    def construct(self):
        self.camera.background_color = FIELD
        p1 = pose("p1")
        title = fit_text(self.TITLE, max_w=11.6, size=44, min_size=34, font=TITLE_FONT)
        title.move_to([0.0, 3.38, 0.0])
        keep_above(title, 16)
        self.add(p1)
        add_watermark(self)
        self.play(FadeIn(title), run_time=0.35)
        self.wait(max(0.05, self.narration_s - 0.35))


class S02EarReceptor(SpokenScene):
    def construct(self):
        self.camera.background_color = FIELD
        p1 = pose("p1")
        clock = Clock(0.0)
        gun = starter()
        self.add(p1, gun, clock.art)
        add_watermark(self)

        # Visual engagement during the stimulus definition ("First comes a stimulus...").
        self.at("comes a stimulus")
        gun_halo = Circle(
            radius=0.56, stroke_color=GOLD, stroke_width=3.0, stroke_opacity=0.68,
            fill_color=GOLD, fill_opacity=0.14,
        ).move_to(gun.get_center())
        keep_above(gun_halo, 11)
        self.play(FadeIn(gun_halo, run_time=0.45))
        self.play(
            gun.animate.scale(1.08),
            gun_halo.animate.scale(1.16),
            run_time=0.80,
            rate_func=there_and_back,
        )

        self.at("any detectable change")
        ripple_ring(self, GUN_MUZZLE, GOLD, r0=0.10, r1=0.48, seconds=1.05, stroke_w=3.2)
        self.play(gun_halo.animate.scale(1.14), run_time=1.05, rate_func=there_and_back)
        ripple_ring(self, GUN_MUZZLE, GOLD, r0=0.10, r1=0.52, seconds=0.95, stroke_w=3.2)

        # Fire the gun right on "Here, that stimulus", attach "stimulus" to the wavefronts,
        # and immediately start the stopwatch sweeping from zero on the gun-fire frame.
        self.at("here that stimulus")
        wave_p = ValueTracker(0.0)
        waves = make_sound_arcs(
            wave_p, GUN_MUZZLE, lambda: px(p1, *L["p1"]["ear"]),
            count=4, spread=0.28, color=GOLD, z=14,
        )
        stim_word = keep_above(label("stimulus", (-3.55, 3.05), GOLD, 32), 16)
        spark = Dot(GUN_MUZZLE, radius=0.14, color=GOLD, fill_opacity=0.95).set_z_index(15)
        self.add(waves)

        travel_pre = max(1.00, self.t_of("reaches the ear") - self.elapsed())
        clock.run(self, stop=0.042, duration=travel_pre, kick=0.010)
        c_ring, c_anim = make_clock_start_pulse(travel_pre)
        fade_in_t = min(0.35, travel_pre * 0.25)
        glide_t = max(0.20, travel_pre - fade_in_t)
        stim_track = Succession(
            FadeIn(stim_word, run_time=fade_in_t, rate_func=smooth),
            stim_word.animate(run_time=glide_t, rate_func=linear).move_to([-1.85, 2.58, 0.0]),
        )
        spark_anim = Succession(
            FadeIn(spark, run_time=0.06),
            spark.animate(run_time=0.24).scale(1.7).set_opacity(0.0),
            Wait(max(0.01, travel_pre - 0.30)),
        )
        halo_out = Succession(
            FadeOut(gun_halo, run_time=0.20),
            Wait(max(0.01, travel_pre - 0.20)),
        )
        self.play(
            wave_p.animate.set_value(0.79),
            stim_track,
            c_anim,
            spark_anim,
            halo_out,
            run_time=travel_pre,
            rate_func=linear,
        )
        self.remove(c_ring, spark, gun_halo)

        # Leading wavefront arrives right on the ear at "reaches the ear" as the ear illuminates and camera zooms in.
        self.at("reaches the ear")
        clock.run(self, stop=CLOCK_S02_END, duration=max(0.5, self.narration_s + 0.35 - self.elapsed()))
        p1_zoomed = pose("p1").scale(ZOOM, about_point=ZOOM_PIVOT)
        ear_pt_z = px(p1_zoomed, *L["p1"]["ear"])
        ear_glow = make_ear_glow(ear_pt_z, scale=ZOOM)
        ear_trace = p1_ear_trace(p1_zoomed)

        ear_glow_alpha = ValueTracker(0.0)
        live_ear_glow = redraw_at_z(
            lambda: make_ear_glow(
                px(p1, *L["p1"]["ear"]),
                scale=p1.width / float(config.frame_width),
                alpha=ear_glow_alpha.get_value(),
            ) if ear_glow_alpha.get_value() > 0.01 else VGroup(),
            7,
        )
        self.add(live_ear_glow)

        self.play(
            p1.animate.scale(ZOOM, about_point=ZOOM_PIVOT),
            wave_p.animate.set_value(1.0),
            ear_glow_alpha.animate.set_value(1.0),
            FadeOut(gun),
            FadeOut(stim_word),
            run_time=1.10,
            rate_func=smooth,
        )
        self.remove(waves, gun, stim_word, live_ear_glow)
        self.add(ear_glow)

        inset, w_orig, w_dst, f_a, f_b = ear_inset(p1_zoomed, ear_pt_z)
        self.play(FadeIn(inset), run_time=0.45)
        sound_waves(self, w_orig, w_dst, seconds=1.35, count=3, spread=0.38)

        self.at("sensory receptor")
        rec_callout = make_sensory_receptor_callout(ear_pt_z)
        self.play(FadeIn(rec_callout), run_time=0.40)

        self.at("detects the change")
        in_p = ValueTracker(0.0)
        in_waves = make_sound_arcs(in_p, w_orig, w_dst, count=2, spread=0.38, color=GOLD, z=14)
        self.add(in_waves)
        ripple_ring(self, ear_pt_z, TEAL, r0=0.14 * ZOOM, r1=0.50 * ZOOM, seconds=0.85,
                    during=(in_p.animate.set_value(1.0),))
        self.remove(in_waves)

        self.at("starts a signal")
        self.play(draw_trace(ear_trace, run_time=0.38))
        send_line_pulse(self, f_a, f_b, seconds=1.15)
        self.finish()


class S03NerveToBrain(SpokenScene):
    def construct(self):
        self.camera.background_color = FIELD
        p1 = pose("p1").scale(ZOOM, about_point=ZOOM_PIVOT)
        ear_pt_z = px(p1, *L["p1"]["ear"])
        mid_pt_z = px(p1, *L["p1"]["ear_to_brain_mid"])

        ear_glow = make_ear_glow(ear_pt_z, scale=ZOOM)
        ear_trace = p1_ear_trace(p1)
        brain_glow = make_brain_overlay(p1, "p1")
        clock = Clock(CLOCK_S02_END)
        prev_inset, _, _, _, _ = ear_inset(p1, ear_pt_z)
        rec_callout = make_sensory_receptor_callout(ear_pt_z)

        self.add(p1, ear_trace, ear_glow, prev_inset, rec_callout, clock.art)
        add_watermark(self)
        clock.run(self, stop=CLOCK_S03_END, duration=max(0.5, self.narration_s + 0.35 - self.elapsed()))

        bundle, fibers = nerve_inset(p1, mid_pt_z)
        self.play(swap(prev_inset, bundle, run_time=0.60), FadeOut(rec_callout, run_time=0.40))

        self.at("a nerve carries")
        b_prog = ValueTracker(0.0)
        b_dots = make_bundle_pulses(b_prog, fibers, waves=1)
        self.add(b_dots)
        send_pulse(self, ear_trace, seconds=2.10, scale=1.12,
                   during=(b_prog.animate.set_value(1.0),))
        self.remove(b_dots)

        self.at("is a bundle")
        send_bundle_pulses(self, fibers, seconds=3.00, waves=2)

        self.at("from the ear receptor")
        self.play(FadeOut(bundle), run_time=0.45)

        self.at("into the brain")
        brain_arrive = Succession(Wait(1.05), FadeIn(brain_glow, run_time=0.55))
        send_pulse(self, ear_trace, seconds=1.60, scale=1.12, during=(brain_arrive,))

        self.at("sorts incoming signals")
        brain_word = make_brain_callout(brain_glow)
        halo = Circle(radius=0.62, color=PURPLE, stroke_width=3.2, stroke_opacity=0.68).move_to(brain_glow.get_center())
        halo.set_z_index(8)
        self.play(FadeIn(brain_word), FadeIn(halo), run_time=0.55)
        self.play(brain_glow.animate.scale(1.08), run_time=1.05, rate_func=there_and_back)

        self.at("coordinates the next")
        self.play(
            FadeOut(halo, run_time=0.70, rate_func=smooth),
            FadeOut(ear_glow, run_time=0.55, rate_func=smooth),
            FadeOut(ear_trace, run_time=0.55, rate_func=smooth),
            brain_glow.animate(run_time=1.10, rate_func=there_and_back).scale(1.05),
        )
        self.remove(halo, ear_glow, ear_trace)
        self.finish()


class S04BrainToPush(SpokenScene):
    def construct(self):
        self.camera.background_color = FIELD
        p1 = pose("p1").scale(ZOOM, about_point=ZOOM_PIVOT)
        brain_glow = make_brain_overlay(p1, "p1")
        brain_word = make_brain_callout(brain_glow)
        clock = Clock(CLOCK_S03_END)

        self.add(p1, brain_glow, brain_word, clock.art)
        add_watermark(self)
        clock.run(self, "pushes against the blocks", stop=CLOCK_STOP, extra_time=0.22)

        p1_full = pose("p1")
        p2 = pose("p2")
        spine_trace = p1_spine_trace(p1_full)
        leg_trace = p1_leg_trace(p1_full)
        spine_mid_pt = px(p1_full, *P1_SPINE_MID)
        p1_thigh = px(p1_full, *P1_QUAD)
        p2_rear_block = px(p2, *P2_REAR_CONTACT)
        p2_front_block = px(p2, *P2_FRONT_CONTACT)

        thigh_alpha = ValueTracker(0.0)
        thigh_tighten = ValueTracker(0.0)
        thigh_pos = ValueTracker(0.0)
        thigh_glow = make_thigh_glow(thigh_alpha, thigh_tighten, thigh_pos, p1_full, p2)

        spinal_lbl = anatomy_callout("spinal cord", (-2.35, 2.35), spine_mid_pt, BLUE, size=30, end_gap=0.14)
        muscle_lbl = anatomy_callout("leg muscle", (-4.85, 0.90), p1_thigh, RED, size=30, start_offset=(0.25, -0.46), end_gap=0.18)
        push_lbl = anatomy_callout("push", (-4.62, -2.42), p2_rear_block, ORANGE, size=30, start_offset=(-0.56, -0.08), end_gap=0.22)

        self.play(
            p1.animate.scale(1.0 / ZOOM, about_point=ZOOM_PIVOT),
            brain_glow.animate.scale(1.0 / ZOOM, about_point=ZOOM_PIVOT),
            FadeOut(brain_word),
            run_time=1.35,
            rate_func=smooth,
        )
        self.remove(brain_word)

        self.at("brain sends a new")
        self.play(draw_trace(spine_trace, run_time=0.48), FadeIn(spinal_lbl, shift=UP * 0.10, run_time=0.45))
        send_pulse(self, spine_trace, seconds=2.15, scale=0.72)

        self.at("out along a nerve")
        self.add(thigh_glow)
        self.play(draw_trace(leg_trace, run_time=0.40))
        lbl_swap = Succession(Wait(0.75), swap(spinal_lbl, muscle_lbl, run_time=0.55))
        thigh_on = Succession(Wait(1.20), thigh_alpha.animate(run_time=0.55).set_value(1.0))
        send_pulse(self, leg_trace, seconds=1.90, scale=0.70, during=(lbl_swap, thigh_on))

        self.at("muscles tighten")
        tense_ring = Circle(radius=0.14, color=RED, stroke_width=3.2, stroke_opacity=0.82).move_to(p1_thigh).set_z_index(9)
        self.play(
            thigh_tighten.animate(run_time=0.48, rate_func=rush_from).set_value(1.0),
            Succession(FadeIn(tense_ring, run_time=0.10), tense_ring.animate(run_time=0.45).scale(2.4).set_opacity(0.0)),
            FadeOut(brain_glow, run_time=0.40),
            FadeOut(spine_trace, run_time=0.40),
            FadeOut(leg_trace, run_time=0.40),
        )
        self.remove(tense_ring, brain_glow, spine_trace, leg_trace)

        # Hold crouched tension on "straightening the leg" and land the push transition right on
        # "pushes against the blocks" together with the "push" label, block highlight, and clock stop.
        self.at("straightening the leg")
        ripple_ring(self, p1_thigh, RED, r0=0.12, r1=0.46, seconds=0.85, stroke_w=3.2)

        self.at("pushes against the blocks")
        contact = make_block_glow_pair(p2_rear_block, p2_front_block)
        animate_push(
            self, p1, p2, reverse=False, thigh_pos=thigh_pos, seconds=0.22,
            extra=(
                FadeIn(contact, run_time=0.16),
                swap(muscle_lbl, push_lbl, run_time=0.22),
            ),
        )
        o_ring = Circle(radius=0.14, color=ORANGE, stroke_width=4.0, stroke_opacity=0.90).move_to(p2_rear_block).set_z_index(14)
        stop_clock_beat(
            self, clock, stop=CLOCK_STOP,
            extra=(
                FadeOut(contact, run_time=0.50),
                Succession(FadeIn(o_ring, run_time=0.10), o_ring.animate(run_time=0.50).scale(4.0).set_opacity(0.0)),
            ),
        )
        self.remove(contact, o_ring)
        self.finish()


class S05ChainTime(SpokenScene):
    def construct(self):
        self.camera.background_color = FIELD
        p1, p2 = pose("p1"), pose("p2")
        clock = Clock(0.0)
        gun = starter()
        self.add(p1, gun, clock.art)
        add_watermark(self)

        ear_pt = px(p1, *L["p1"]["ear"])
        p2_rear_block = px(p2, *P2_REAR_CONTACT)
        p2_front_block = px(p2, *P2_FRONT_CONTACT)

        ear_glow = make_ear_glow(ear_pt)
        ear_trace = p1_ear_trace(p1)
        brain_glow = make_brain_overlay(p1, "p1")
        motor_trace = p1_motor_trace(p1)

        thigh_alpha = ValueTracker(0.0)
        thigh_tighten = ValueTracker(0.0)
        thigh_pos = ValueTracker(0.0)
        thigh_glow = make_thigh_glow(thigh_alpha, thigh_tighten, thigh_pos, p1, p2)

        self.at("starting gun")
        clock.run(self, "toward movement takes", stop=CLOCK_STOP, extra_time=0.45, kick=0.010)
        c_ring, c_anim = make_clock_start_pulse(2.55)
        ear_on = Succession(Wait(1.92), FadeIn(ear_glow, run_time=0.35), Wait(0.28))
        sound_waves(self, GUN_MUZZLE, ear_pt, seconds=2.55, during=(c_anim, ear_on))
        self.remove(c_ring)

        self.at("specialized receptors")
        ripple_ring(self, ear_pt, TEAL, r0=0.12, r1=0.45, seconds=0.55)

        self.at("start nerve messages")
        self.play(draw_trace(ear_trace, run_time=0.28))
        brain_on = Succession(Wait(0.90), FadeIn(brain_glow, run_time=0.38))
        send_pulse(self, ear_trace, seconds=1.30, during=(brain_on,))

        self.at("the brain and each")
        self.add(thigh_glow)
        self.play(FadeOut(ear_glow), FadeOut(ear_trace), draw_trace(motor_trace, run_time=0.35), run_time=0.35)
        self.remove(ear_glow, ear_trace)
        thigh_on = Succession(Wait(0.90), thigh_alpha.animate(run_time=0.40).set_value(1.0))
        send_pulse(self, motor_trace, seconds=1.32, scale=0.72, during=(thigh_on,))

        self.at("toward movement takes")
        self.play(FadeOut(brain_glow), FadeOut(motor_trace), thigh_tighten.animate.set_value(1.0), run_time=0.22)
        self.remove(brain_glow, motor_trace)
        contact = make_block_glow_pair(p2_rear_block, p2_front_block)
        animate_push(
            self, p1, p2, reverse=False, thigh_pos=thigh_pos, seconds=0.20,
            extra=(FadeIn(contact, run_time=0.16),),
        )
        stop_clock_beat(self, clock, stop=CLOCK_STOP, extra=(FadeOut(contact, run_time=0.45),))
        self.remove(contact)
        self.finish()


def time_scale():
    center_x = 4.25
    panel = RoundedRectangle(width=4.64, height=2.98, corner_radius=0.23,
                             stroke_color=RAIL, stroke_width=3,
                             fill_color=INK, fill_opacity=0.95).move_to(point((center_x, -1.35)))
    title = label("time scale", (center_x, -0.40), TEXT, 30)
    edges = np.linspace(center_x - 1.93, center_x + 1.93, 11)
    bar = Rectangle(width=edges[-1] - edges[0], height=0.34, color=TEXT,
                    stroke_width=2.5, fill_color=TEXT, fill_opacity=0.30).move_to(point((center_x, -1.56)))
    whole = M("1 s = 1,000 ms", 32, TEXT).move_to(point((center_x, -1.00)))
    ticks = VGroup(*[stroke(point((x, -1.72)), point((x, -1.40)), TEXT, 3) for x in edges[1:-1]])
    first = Rectangle(width=edges[1] - edges[0], height=0.34, stroke_width=0,
                      fill_color=TEXT, fill_opacity=1).move_to(point(((edges[0] + edges[1]) / 2, -1.56)))
    eq_left = M("1,000 ÷ 10", 28, TEXT)
    eq_right = M("= 100 ms", 28, TEXT)
    result = VGroup(eq_left, eq_right).arrange(RIGHT, buff=0.14).move_to(point((center_x, -2.22)))
    g = VGroup(panel, title, bar, whole, ticks, first, result)
    g.set_z_index(9)
    return g


class S06Milliseconds(SpokenScene):
    def construct(self):
        self.camera.background_color = FIELD
        p1 = pose("p1")
        clock = Clock(CLOCK_STOP)
        self.add(p1, clock.art)
        add_watermark(self)

        panel, title, bar, whole, ticks, first, result = time_scale()
        eq_left, eq_right = result[0], result[1]

        self.at("fraction of a second")
        frac_ring = Circle(radius=0.62, color=TEXT, stroke_width=2.8, stroke_opacity=0.72).move_to(CLOCK_AT).set_z_index(22)
        self.play(
            Succession(
                FadeIn(frac_ring, run_time=0.14),
                frac_ring.animate(run_time=0.52).scale(1.22).set_opacity(0.0),
            ),
        )
        self.remove(frac_ring)

        self.at("counted in milliseconds")
        ring = Circle(radius=0.62, color=TEXT, stroke_width=3.2, stroke_opacity=0.85).move_to(CLOCK_AT).set_z_index(22)
        self.play(
            Succession(
                FadeIn(ring, run_time=0.14),
                ring.animate(run_time=0.52).scale(1.28).set_opacity(0.0),
            ),
        )
        self.remove(ring)

        self.at("one second equals")
        self.play(
            FadeIn(panel, shift=UP * 0.25),
            FadeIn(title, shift=UP * 0.25),
            FadeIn(whole, shift=UP * 0.25),
            GrowFromEdge(bar, LEFT),
            run_time=0.90,
        )

        self.at("divide 1000 by 10")
        self.play(LaggedStart(*(Create(tick) for tick in ticks), lag_ratio=0.15), run_time=1.15)
        self.play(FadeIn(eq_left), run_time=0.48)

        self.at("tenth of a second")
        self.play(
            FadeIn(first),
            FadeIn(eq_right),
            run_time=0.75,
        )
        self.finish()


def force_arrow(tip, length=1.70, width=8):
    arr = Arrow(tip + RIGHT * length, tip + RIGHT * 0.16, buff=0,
                color=ORANGE, stroke_width=width, max_tip_length_to_length_ratio=0.24)
    arr.set_z_index(9)
    return arr


def chemical_inset(blood_pt):
    c = INSET_STAND
    ring = inset_ring(c, INSET_STAND_R)
    link = leader_line(blood_pt, c, INSET_STAND_R)
    rec_pt = np.array([c[0] + 0.50, c[1], 0.0])
    fiber = Line(rec_pt, np.array([c[0] + 1.30, c[1], 0.0]), color=BLUE, stroke_width=5.0)
    receptor = make_receptor_glow(rec_pt, radius=0.13)
    dots = VGroup(*[
        Dot(np.array([c[0] + dx, c[1] + dy, 0.0]), radius=0.11, color=GREEN)
        for dx, dy in ((-1.05, 0.43), (-0.80, -0.47), (-0.91, -0.01), (-0.43, 0.31), (-0.41, -0.33))
    ])
    dots.set_z_index(10)
    title = T("chemical: molecules in blood", 28, GREEN, weight=SEMIBOLD).move_to([c[0], 1.88, 0.0])
    g = VGroup(link, ring, fiber, receptor, title)
    g.set_z_index(6)
    contacts = (np.array([c[0] + 0.30, c[1] + 0.10, 0.0]), np.array([c[0] + 0.30, c[1] - 0.10, 0.0]))
    return g, dots, contacts


class S07ThreeInputs(SpokenScene):
    def construct(self):
        self.camera.background_color = FIELD
        p1, p3 = pose("p1"), pose("p3")
        clock = Clock(CLOCK_STOP)
        scale = time_scale()
        self.add(p1, clock.art, scale)
        add_watermark(self)

        self.at("your body senses")
        self.play(FadeOut(scale), FadeOut(clock.art), run_time=0.50)
        dip_pose(self, p1, p3, out_time=0.14, in_time=0.15)

        eye_pt = px(p3, *L["p3"]["eye"])
        blood_pt = px(p3, *L["p3"]["chest_blood_vessel"])
        r_tip = px(p3, *L["p3"]["fingertips_left"])

        brain_glow = make_brain_overlay(p3, "p3")
        self.play(FadeIn(brain_glow), run_time=0.55)

        self.at("different receptors pick")
        pre_tip = make_receptor_glow(r_tip, radius=0.09)
        pre_eye = make_eye_glow(eye_pt)
        pre_blood = make_receptor_glow(blood_pt, radius=0.10)
        rings = [
            Circle(radius=0.11, color=TEAL, stroke_width=2.8, stroke_opacity=0.85).move_to(r_tip).set_z_index(8),
            Circle(radius=0.08, color=TEAL, stroke_width=2.6, stroke_opacity=0.85).move_to(eye_pt).set_z_index(8),
            Circle(radius=0.12, color=TEAL, stroke_width=2.8, stroke_opacity=0.85).move_to(blood_pt).set_z_index(8),
        ]
        self.play(
            LaggedStart(FadeIn(pre_tip), FadeIn(pre_eye), FadeIn(pre_blood), lag_ratio=0.45, run_time=1.25),
            brain_glow.animate(run_time=1.25, rate_func=there_and_back).scale(1.08),
        )
        self.play(
            LaggedStart(
                *(
                    Succession(FadeIn(r, run_time=0.12), r.animate(run_time=0.68).scale(3.0).set_opacity(0.0))
                    for r in rings
                ),
                lag_ratio=0.30,
            ),
        )
        self.remove(*rings)
        self.play(FadeOut(pre_tip), FadeOut(pre_eye), FadeOut(pre_blood), run_time=0.42)
        self.remove(pre_tip, pre_eye, pre_blood)

        # 1. Mechanical pressure at extended fingertip
        self.at("pressure on your fingertip")
        touch = make_receptor_glow(r_tip, radius=0.10)
        push = force_arrow(r_tip, length=1.70, width=8)
        mech_lbl = label("mechanical: pressure", (4.15, r_tip[1]), ORANGE, 30)
        arm_trace = p3_right_arm_trace(p3)
        self.play(FadeIn(touch, run_time=0.25), GrowArrow(push, run_time=0.60))
        self.play(FadeIn(mech_lbl), draw_trace(arm_trace, run_time=0.35), run_time=0.35)
        send_pulse(self, arm_trace, seconds=1.90, scale=0.68)

        self.at("a physical force")
        self.play(push.animate.shift(LEFT * 0.10), run_time=0.50)
        self.play(FadeOut(push), FadeOut(mech_lbl), FadeOut(touch), FadeOut(arm_trace), run_time=0.45)

        # 2. Electromagnetic light at visible eye
        self.at("light is an electromagnetic")
        eye_glow = make_eye_glow(eye_pt)
        ray = Line([1.15, eye_pt[1], 0.0], eye_pt + RIGHT * 0.36, color=YELLOW, stroke_width=7.5)
        ray.set_z_index(8)
        light_lbl = label("electromagnetic: light", (4.05, eye_pt[1] - 0.06), YELLOW, 30)
        eye_trace = p3_eye_trace(p3)
        self.play(FadeIn(eye_glow, run_time=0.25), Create(ray, run_time=0.65))
        self.play(FadeIn(light_lbl), draw_trace(eye_trace, run_time=0.35), run_time=0.35)
        send_pulse(self, eye_trace, seconds=1.90, scale=0.68)
        self.play(FadeOut(ray), FadeOut(light_lbl), FadeOut(eye_glow), FadeOut(eye_trace), run_time=0.48)

        # 3. Chemical molecules in blood
        self.at("inside your body")
        inset, dots, contacts = chemical_inset(blood_pt)
        blood_glow = make_receptor_glow(blood_pt, radius=0.11)
        blood_trace = p3_blood_trace(p3)
        self.play(FadeIn(inset), FadeIn(dots), FadeIn(blood_glow), run_time=0.65)

        self.at("chemical receptors detect")
        self.play(
            dots[3].animate.move_to(contacts[0]),
            dots[4].animate.move_to(contacts[1]),
            draw_trace(blood_trace, run_time=0.45),
            run_time=1.45,
        )
        send_pulse(self, blood_trace, seconds=1.90, scale=0.76)
        self.finish()


def gradient_swatch(center, width=1.36, height=0.36):
    colors = color_gradient([BLUE, TEXT, ORANGE], 10)
    cell_w = width / len(colors)
    cells = VGroup(*[
        Rectangle(width=cell_w, height=height, stroke_width=0, fill_color=col, fill_opacity=1)
        for col in colors
    ])
    cells.arrange(RIGHT, buff=0).move_to(point(center))
    cells.set_z_index(10)
    return cells


def multi_input_inset():
    c = INSET_STAND
    ring = inset_ring(c, INSET_STAND_R)
    dot_pt = np.array([c[0] - 0.03, c[1], 0.0])
    fiber_end = np.array([c[0] + 1.28, c[1], 0.0])
    fiber = Line(dot_pt, fiber_end, color=BLUE, stroke_width=5.0)
    dot = make_receptor_glow(dot_pt, radius=0.13)
    title = T("multi-input nerve ending", 28, TEAL, weight=SEMIBOLD).move_to([c[0], 1.88, 0.0])
    g = VGroup(ring, fiber, dot, title)
    g.set_z_index(6)
    return g, dot_pt, fiber_end


class S08TempAndHarm(SpokenScene):
    def construct(self):
        self.camera.background_color = FIELD
        p3 = pose("p3")
        blood_pt = px(p3, *L["p3"]["chest_blood_vessel"])
        l_forearm = px(p3, *L["p3"]["forearm_right"])
        r_tip = px(p3, *L["p3"]["fingertips_left"])

        brain_glow = make_brain_overlay(p3, "p3")
        inset, dots, contacts = chemical_inset(blood_pt)
        dots[3].move_to(contacts[0])
        dots[4].move_to(contacts[1])
        blood_glow = make_receptor_glow(blood_pt, radius=0.11)
        blood_trace = p3_blood_trace(p3)

        self.add(p3, brain_glow, blood_trace, inset, dots, blood_glow)
        add_watermark(self)
        self.play(FadeOut(inset), FadeOut(dots), FadeOut(blood_glow), FadeOut(blood_trace), run_time=0.45)

        # 1. Thermoreceptor on left-side forearm with label clear above the shoulder and leader to forearm dot
        self.at("detect temperature changes")
        thermal_glow = make_receptor_glow(l_forearm, radius=0.10)
        swatch = gradient_swatch((-5.55, l_forearm[1]), width=1.18)
        thermal_trace = p3_left_arm_trace(p3)
        self.play(FadeIn(thermal_glow, run_time=0.25), GrowFromEdge(swatch, LEFT, run_time=0.85))

        self.at("called thermoreceptors")
        temp_lbl = anatomy_callout("thermoreceptor", (-5.28, 2.86), l_forearm, TEAL, size=28, end_gap=0.16)
        self.play(FadeIn(temp_lbl), draw_trace(thermal_trace, run_time=0.35), run_time=0.38)
        send_pulse(self, thermal_trace, seconds=1.90, scale=0.70)

        # 2. Nociceptor on extended right-side fingertip
        self.at("some forces temperatures")
        self.play(FadeOut(temp_lbl), FadeOut(swatch), FadeOut(thermal_glow), FadeOut(thermal_trace), run_time=0.45)
        harm_arrow = force_arrow(r_tip, length=2.05, width=10)
        harm_lbl = label("potentially harmful force", (4.15, -0.78), ORANGE, 28)
        self.play(GrowArrow(harm_arrow), run_time=1.15)
        self.play(FadeIn(harm_lbl), run_time=0.50)
        self.play(harm_arrow.animate.shift(LEFT * 0.08), run_time=0.55, rate_func=there_and_back)

        self.at("called nociceptors")
        noc_glow = make_receptor_glow(r_tip, radius=0.11)
        noc_lbl = label("nociceptor", (3.85, 0.85), TEAL, 30)
        noc_trace = p3_right_arm_trace(p3)
        self.play(FadeIn(noc_glow), FadeIn(noc_lbl), draw_trace(noc_trace, run_time=0.45), run_time=0.48)
        send_pulse(self, noc_trace, seconds=2.10, scale=0.68)

        # 3. Multi-input nerve ending inset
        self.at("some nerve endings")
        self.play(
            FadeOut(harm_arrow), FadeOut(harm_lbl), FadeOut(noc_glow),
            FadeOut(noc_lbl), FadeOut(noc_trace),
            run_time=0.50,
        )
        m_inset, dot_pt, fiber_end = multi_input_inset()
        self.play(FadeIn(m_inset), run_time=0.62)

        self.at("more than one kind")
        mini_swatch = gradient_swatch((INSET_STAND[0] - 0.80, INSET_STAND[1] + 0.44), width=1.02, height=0.30)
        self.play(FadeIn(mini_swatch, shift=DOWN * 0.14), run_time=0.30)
        send_line_pulse(self, dot_pt, fiber_end, seconds=0.75)

        short_arrow = Arrow(
            [INSET_STAND[0] - 1.22, INSET_STAND[1], 0.0],
            dot_pt + LEFT * 0.16,
            buff=0, color=ORANGE, stroke_width=7, max_tip_length_to_length_ratio=0.28,
        )
        short_arrow.set_z_index(10)
        self.play(swap(mini_swatch, short_arrow, run_time=0.50))
        send_line_pulse(self, dot_pt, fiber_end, seconds=0.75)
        self.finish()


def _build_elbow_angle_indicator(elbow_pt, open_ang, bend_val, radius=2.12):
    """Clean exterior motion arc well outside the fingertip sweep in open dark-slate space."""
    b = float(np.clip(bend_val, 0.0, 1.0))
    if b < 0.025:
        return VGroup()
    op = float(np.clip((b - 0.025) / 0.12, 0.0, 1.0))
    c = elbow_pt
    start_a = open_ang
    fore = open_ang + b * MAX_BEND_RAD
    end_a = max(start_a + 0.14, fore - 0.08)
    arc_sweep = max(0.06, end_a - start_a - 0.06)

    arc = Arc(radius=radius, arc_center=c, start_angle=start_a, angle=arc_sweep,
              color="#FFFFFF", stroke_width=4.2, stroke_opacity=0.95 * op)

    d0 = np.array([np.cos(start_a), np.sin(start_a), 0.0])
    start_tick = Line(c + (radius - 0.11) * d0, c + (radius + 0.11) * d0,
                      color="#FFFFFF", stroke_width=3.4, stroke_opacity=0.85 * op)

    rad = np.array([np.cos(end_a), np.sin(end_a), 0.0])
    tan = np.array([-np.sin(end_a), np.cos(end_a), 0.0])
    tip = c + radius * rad
    base = tip - 0.22 * tan
    head = Polygon(tip, base + 0.095 * rad, base - 0.095 * rad,
                   stroke_width=0, fill_color="#FFFFFF", fill_opacity=0.98 * op)

    g = VGroup(start_tick, arc, head)
    g.set_z_index(12)
    return g


def elbow_angle_arc_live(elbow_pt, open_ang, bend_tracker):
    return redraw_at_z(lambda: _build_elbow_angle_indicator(elbow_pt, open_ang, bend_tracker.get_value()), 12)


def elbow_angle_arc_static(elbow_pt, open_ang, bend_val):
    return _build_elbow_angle_indicator(elbow_pt, open_ang, bend_val)


def predict_card():
    card = question_card(ELBOW_QUESTION, max_w=5.6, size=40, color=GOLD)
    card.move_to([3.65, 2.35, 0.0])
    card.set_z_index(16)
    return card


def eyes_closed():
    txt = T("eyes closed", size=28, color=TEXT, weight=SEMIBOLD).move_to(point((0.75, 3.46)))
    p0 = txt.get_left() + LEFT * 0.14
    p1 = np.array([-1.60, 3.04, 0.0])
    ln = Line(p0, p1, color=TEXT, stroke_width=2.2, stroke_opacity=0.80)
    dot = Dot(p1, radius=0.045, color=TEXT, fill_opacity=0.90)
    g = VGroup(ln, dot, txt)
    g.set_z_index(16)
    return g


class S09ElbowPredict(SpokenScene):
    def construct(self):
        self.camera.background_color = FIELD
        p3 = pose("p3")
        p4 = pose("p4")
        brain_glow = make_brain_overlay(p3, "p3")
        m_inset, dot_pt, _ = multi_input_inset()
        short_arrow = Arrow(
            [INSET_STAND[0] - 1.22, INSET_STAND[1], 0.0],
            dot_pt + LEFT * 0.16,
            buff=0, color=ORANGE, stroke_width=7, max_tip_length_to_length_ratio=0.28,
        )
        short_arrow.set_z_index(10)

        self.add(p3, brain_glow, m_inset, short_arrow)
        add_watermark(self)
        self.play(FadeOut(m_inset), FadeOut(short_arrow), FadeOut(brain_glow), run_time=0.45)

        self.at("with your eyes closed")
        eyes_lbl = keep_above(eyes_closed(), 16)
        switch_pose(self, p3, p4, seconds=0.14, extra=(FadeIn(eyes_lbl),))

        runner = PivotingArmRunner(bend_init=0.0)
        runner.body.set_z_index(-5)
        runner.forearm.set_z_index(-4)
        self.remove(p4)
        self.add(runner.body, runner.forearm)
        runner.start_pivoting()

        self.at("picture bending your elbow")
        arc = elbow_angle_arc_live(runner.elbow_pt, runner.open_ang, runner.bend)
        self.add(arc)
        self.play(runner.bend.animate.set_value(0.58), run_time=1.40, rate_func=smooth)

        self.at("bringing your hand")
        self.play(runner.bend.animate.set_value(1.0), run_time=1.20, rate_func=smooth)

        self.at("where would a receptor")
        self.play(FadeIn(predict_card()), run_time=0.60)
        self.finish()


class S10PredictPause(Scene):
    def construct(self):
        self.camera.background_color = FIELD
        runner = PivotingArmRunner(bend_init=1.0)
        runner_flat = runner.baked_image()
        arc = elbow_angle_arc_static(runner.elbow_pt, runner.open_ang, 1.0)
        self.add(runner_flat, arc, eyes_closed(), predict_card())
        add_watermark(self)
        self.wait(5.0)


def elbow_inset(bend_tracker, elbow_pt, open_ang, upper_ang):
    c = INSET_STAND
    ring = inset_ring(c, INSET_STAND_R)
    link = leader_line(elbow_pt, c, INSET_STAND_R)
    upper = Line(c, c + 1.15 * np.array([np.cos(upper_ang), np.sin(upper_ang), 0.0]),
                 color=TEXT, stroke_width=7.5)

    def make_fore():
        ang = open_ang + float(np.clip(bend_tracker.get_value(), 0.0, 1.0)) * MAX_BEND_RAD
        return Line(c, c + 1.15 * np.array([np.cos(ang), np.sin(ang), 0.0]),
                    color=TEXT, stroke_width=7.5)

    forearm = redraw_at_z(make_fore, 9)
    dot = make_receptor_glow(c, radius=0.14)
    title = T("elbow joint", 28, TEAL, weight=SEMIBOLD).move_to([c[0], 1.88, 0.0])
    g = VGroup(link, ring, upper, forearm, dot, title)
    g.set_z_index(6)
    forearm.set_z_index(9)
    dot.set_z_index(10)
    return g


class S11ElbowReveal(SpokenScene):
    def construct(self):
        self.camera.background_color = FIELD
        runner = PivotingArmRunner(bend_init=1.0).start_pivoting()
        q_card = keep_above(predict_card(), 16)
        eyes_lbl = keep_above(eyes_closed(), 16)
        arc = elbow_angle_arc_static(runner.elbow_pt, runner.open_ang, 1.0)
        self.add(runner.body, runner.forearm, arc, eyes_lbl, q_card)
        add_watermark(self)

        elbow_pt = runner.elbow_pt

        joint_glow = keep_above(make_receptor_glow(elbow_pt, radius=0.12), 10)
        joint_lbl = keep_above(label("joint receptor", (0.85, -0.75), TEAL, 28), 16)
        inset = elbow_inset(runner.bend, elbow_pt, runner.open_ang, runner.upper_ang)
        nerve_trace = p3_elbow_trace(runner.body)
        brain_glow = keep_above(make_brain_overlay(runner.body, "p4"), 10)

        self.at("receptors in your joints")
        self.play(FadeOut(q_card), FadeOut(eyes_lbl), FadeOut(arc), run_time=0.40)
        self.play(FadeIn(joint_glow), FadeIn(inset), FadeIn(joint_lbl), run_time=0.55)
        self.play(runner.bend.animate.set_value(0.45), run_time=1.35, rate_func=smooth)

        self.at("as your elbow bends")
        self.play(runner.bend.animate.set_value(1.0), run_time=1.35, rate_func=smooth)

        self.at("send a message")
        self.play(draw_trace(nerve_trace, run_time=0.35))
        brain_on = Succession(Wait(1.45), FadeIn(brain_glow, run_time=0.55))
        send_pulse(self, nerve_trace, seconds=2.00, scale=0.70, during=(brain_on,))
        self.finish()


class S12ReturnToGun(SpokenScene):
    def construct(self):
        self.camera.background_color = FIELD
        runner = PivotingArmRunner(bend_init=1.0)
        runner_flat = runner.baked_image()
        p1, p2 = pose("p1"), pose("p2")

        elbow_pt = runner.elbow_pt
        inset = elbow_inset(runner.bend, elbow_pt, runner.open_ang, runner.upper_ang)
        joint_glow = make_receptor_glow(elbow_pt, radius=0.12)
        joint_lbl = label("joint receptor", (0.85, -0.75), TEAL, 28)
        elbow_trace = p3_elbow_trace(runner.body)
        p3_brain = make_brain_overlay(runner.body, "p4")

        self.add(runner_flat, elbow_trace, p3_brain, joint_glow, inset, joint_lbl)
        add_watermark(self)

        clock = Clock(0.0)
        gun = starter()
        ear_pt = px(p1, *L["p1"]["ear"])
        ear_glow = make_ear_glow(ear_pt)
        ear_trace = p1_ear_trace(p1)
        brain_glow = make_brain_overlay(p1, "p1")
        motor_trace = p1_motor_trace(p1)
        p2_rear_block = px(p2, *P2_REAR_CONTACT)
        p2_front_block = px(p2, *P2_FRONT_CONTACT)

        thigh_alpha = ValueTracker(0.0)
        thigh_tighten = ValueTracker(0.0)
        thigh_pos = ValueTracker(0.0)
        thigh_glow = make_thigh_glow(thigh_alpha, thigh_tighten, thigh_pos, p1, p2)

        self.at("back at the starting blocks")
        self.play(
            FadeOut(inset), FadeOut(joint_glow), FadeOut(joint_lbl),
            FadeOut(elbow_trace), FadeOut(p3_brain),
            run_time=0.28,
        )
        self.remove(inset, joint_glow, joint_lbl, elbow_trace, p3_brain)
        dip_pose(self, runner_flat, p1, out_time=0.14, in_time=0.15,
                 in_extra=(FadeIn(gun), FadeIn(clock.art)))

        # Delay gun fire until just before "ear receptors detect the gun" so sound arcs reach
        # the ear right as the narrator says "ear receptors detect the gun", and start the
        # stopwatch immediately on the gun-fire frame.
        pre_wait = self.t_of("ear receptors") - self.elapsed() - 0.55
        if pre_wait > 0.05:
            self.wait(pre_wait)

        clock.run(self, "signals the leg muscles", stop=CLOCK_STOP, extra_time=1.78, kick=0.010)
        c_ring, c_anim = make_clock_start_pulse(1.65)
        ear_on = Succession(Wait(1.20), FadeIn(ear_glow, run_time=0.30), Wait(0.15))
        sound_waves(self, GUN_MUZZLE, ear_pt, seconds=1.65, during=(c_anim, ear_on))
        self.remove(c_ring)

        self.at("nerves carry the message")
        self.play(draw_trace(ear_trace, run_time=0.25))
        brain_on = Succession(Wait(0.90), FadeIn(brain_glow, run_time=0.40))
        send_pulse(self, ear_trace, seconds=1.35, during=(brain_on,))

        self.at("signals the leg muscles")
        self.add(thigh_glow)
        self.play(FadeOut(ear_glow), FadeOut(ear_trace), draw_trace(motor_trace, run_time=0.28), run_time=0.28)
        self.remove(ear_glow, ear_trace)
        thigh_on = Succession(Wait(0.75), thigh_alpha.animate(run_time=0.30).set_value(1.0))
        send_pulse(self, motor_trace, seconds=1.08, scale=0.72, during=(thigh_on,))
        self.play(FadeOut(brain_glow), FadeOut(motor_trace), thigh_tighten.animate.set_value(1.0), run_time=0.24)
        self.remove(brain_glow, motor_trace)
        contact = make_block_glow_pair(p2_rear_block, p2_front_block)
        animate_push(
            self, p1, p2, reverse=False, thigh_pos=thigh_pos, seconds=0.20,
            extra=(FadeIn(contact, run_time=0.16),),
        )
        stop_clock_beat(self, clock, stop=CLOCK_STOP, extra=(FadeOut(contact, run_time=0.45),))
        self.remove(contact)
        self.finish()


class S13End(EndCard):
    LINE = "Specialized receptors start nerve messages, and each step toward movement takes time."
