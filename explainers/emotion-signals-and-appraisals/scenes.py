"""Same Racing Heart, Different Feelings — finished student illustrations plus vector overlays.

Color map: ORANGE = bodily arousal, TEAL = brain appraisal, GOLD = inner feeling,
BLUE (house light blue) = outward expression, TEXT = neutral labels, SLATE #29303C ground.
"""
import json
import os
import sys
from pathlib import Path

# head_overlays lives in explainers/_pipeline (render.py runs with PYTHONPATH=_pipeline)
from head_overlays import brain_shape, body_brain_path

from bp_parts import *
from bp_style import EndCard, SpokenScene, TitleCard

# Reference palette kept from the original film.
AROUSAL = ORANGE
APPRAISAL = TEAL
FEELING = GOLD
EXPRESSION = BLUE

SLATE = "#29303C"
INK = "#1B222D"
CARD_BORDER = "#536379"
WARM_SHEEN = "#FFE1C2"
WARM_AMBER = "#FFB84D"
ICON_FILL = "#214B54"
ICON_STROKE = "#6EF2E0"

FILM_DIR = Path(__file__).resolve().parent
IMG_DIR = FILM_DIR / "img"
L = json.load(open(FILM_DIR / "redo" / "landmarks.json"))

# Re-anchored heart center for crouched sprinter pose (raised to chest under the shoulder).
HEART_OVERRIDES = {
    "p3": (758, 398),
}

# Right-third and far-left safe anchors (clear of the student in all six poses p1-p6).
GAUGE = np.array([-6.00, 0.05, 0.0])
RIGHT_X = 4.35
HEAD_RIGHT_X = 4.05
HEAD_Y_POS = 3.20
CHOICES = ("excited", "angry", "afraid")


def p(x, y):
    return np.array([x, y, 0.0])


def picture(path):
    im = ImageMobject(str(path))
    im.scale_to_fit_width(config.frame_width)
    if im.height < config.frame_height:
        im.scale_to_fit_height(config.frame_height)
    im.move_to(ORIGIN)
    im.set_z_index(-5)
    return im


def px(im, x, y):  # pixel (x, y) on the picture -> point in the scene
    H, W = im.pixel_array.shape[0], im.pixel_array.shape[1]
    return im.get_corner(UL) + RIGHT * (x / W) * im.width + DOWN * (y / H) * im.height


def brain_anchor(im, name="p1"):
    return brain_shape(px, im, L[name])[0].get_center()


def brain_exit_pts(im, name="p1"):
    """Connector origin points from brain_shape's upper edge that never cross eyes, nose, mouth, cheeks, or forehead."""
    b = brain_shape(px, im, L[name])
    c = b[0].get_center()
    bw, bh = b[0].width, b[0].height
    if name == "p4":
        # Startled pose looks left: exit cleanly out the upper-back (right) edge of the cranium.
        start = c + np.array([0.36 * bw, 0.34 * bh, 0.0])
        clear = start + np.array([1.05, 0.08, 0.0])
        return [start, clear]
    head_top = px(im, *L[name]["head_top"])
    face_right_x = px(im, *L[name]["eye_left"])[0] + 0.65
    start = c + np.array([0.22 * bw, 0.45 * bh, 0.0])
    over_crown = np.array([c[0] + 0.72 * bw, min(head_top[1] - 0.14, start[1] + 0.28), 0.0])
    clear_right = np.array([face_right_x + 0.45, min(head_top[1] - 0.36, start[1] + 0.06), 0.0])
    return [start, over_crown, clear_right]


def pose(name):
    return picture(IMG_DIR / f"{name}.png")


def swap_pose(scene, old_pose, new_pose):
    scene.remove(old_pose)
    scene.add(new_pose)
    scene.bring_to_back(new_pose)


def outline(start, curves, color=TEXT, width=3.5, fill=BG, opacity=0):
    shape = VMobject(stroke_color=color, stroke_width=width, fill_color=fill, fill_opacity=opacity)
    shape.start_new_path(p(*start))
    for a, b, c in curves:
        shape.add_cubic_bezier_curve_to(p(*a), p(*b), p(*c))
    return shape


def tag_mark():
    return scope_tag(size=28, color=TEXT).set_z_index(20)


# ------------------------------------------------------------------ anatomical overlays
def make_heart(im, name="p1", scale=1.0):
    """High-contrast ORANGE heart with a dark-slate halo so it reads clearly on the yellow top."""
    heart_xy = HEART_OVERRIDES.get(name, L[name]["heart"])
    center = px(im, *heart_xy)
    s = scale * (0.68 if name == "p3" else 0.96)
    backing = Ellipse(width=0.98 * s, height=0.88 * s, stroke_width=0,
                      fill_color=INK, fill_opacity=0.68).move_to(center)
    glow = Ellipse(width=1.24 * s, height=1.10 * s, stroke_width=0,
                   fill_color=AROUSAL, fill_opacity=0.22).move_to(center)
    casing = outline(
        (0, 0.11),
        [
            ((-0.16, 0.34), (-0.43, 0.10), (-0.29, -0.07)),
            ((-0.22, -0.17), (-0.10, -0.27), (0, -0.33)),
            ((0.10, -0.27), (0.22, -0.17), (0.29, -0.07)),
            ((0.43, 0.10), (0.16, 0.34), (0, 0.11)),
        ], INK, 7.5, INK, 0.45,
    ).scale(s).move_to(center)
    core = outline(
        (0, 0.11),
        [
            ((-0.16, 0.34), (-0.43, 0.10), (-0.29, -0.07)),
            ((-0.22, -0.17), (-0.10, -0.27), (0, -0.33)),
            ((0.10, -0.27), (0.22, -0.17), (0.29, -0.07)),
            ((0.43, 0.10), (0.16, 0.34), (0, 0.11)),
        ], WARM_SHEEN, 2.2, AROUSAL, 0.96,
    ).scale(s).move_to(center)
    sheen = Dot(center + np.array([-0.10 * s, 0.08 * s, 0.0]),
                radius=0.048 * s, color=WARM_SHEEN, fill_opacity=0.88)
    g = VGroup(glow, backing, casing, core, sheen)
    g.set_z_index(4)
    return g


def _cased_curve(pts, color=AROUSAL, width=5.5, casing_w=12.0, sheen=True):
    """Smooth curve with dark-slate casing so ORANGE strokes pop over the yellow sweatshirt."""
    base = VMobject(fill_opacity=0)
    base.set_points_smoothly([np.array(q, dtype=float) for q in pts])
    dark = base.copy().set_stroke(color=INK, width=casing_w, opacity=0.72)
    halo = base.copy().set_stroke(color=color, width=width * 1.9, opacity=0.30)
    core = base.copy().set_stroke(color=color, width=width, opacity=0.98)
    parts = [dark, halo, core]
    if sheen:
        parts.append(base.copy().set_stroke(color=WARM_SHEEN, width=1.6, opacity=0.72))
    return VGroup(*parts)


def make_lungs(im, name="p1"):
    """Bilateral ORANGE lung lobes and ribcage arcs sized to stay cleanly inside the 3/4-turned ribcage."""
    lr = px(im, *L[name]["lung_right"])
    ll = px(im, *L[name]["lung_left"])

    # Viewer's left lung (anatomical right lung): shifted rightward and tightened clear of the sleeve crease.
    lc = lr + np.array([0.08, 0.0, 0.0])
    left_lobe_pts = [
        lc + np.array([0.12, 0.58, 0.0]),
        lc + np.array([-0.18, 0.36, 0.0]),
        lc + np.array([-0.34, -0.05, 0.0]),
        lc + np.array([-0.32, -0.52, 0.0]),
        lc + np.array([-0.04, -0.62, 0.0]),
        lc + np.array([0.20, -0.52, 0.0]),
        lc + np.array([0.22, -0.05, 0.0]),
        lc + np.array([0.12, 0.58, 0.0]),
    ]
    left_fill = VMobject(stroke_width=0, fill_color=AROUSAL, fill_opacity=0.16)
    left_fill.set_points_smoothly(left_lobe_pts)
    left_outer = [
        lc + np.array([0.12, 0.58, 0.0]),
        lc + np.array([-0.18, 0.36, 0.0]),
        lc + np.array([-0.34, -0.05, 0.0]),
        lc + np.array([-0.32, -0.52, 0.0]),
        lc + np.array([-0.02, -0.62, 0.0]),
        lc + np.array([0.20, -0.52, 0.0]),
    ]
    left_rib = [
        lc + np.array([-0.28, 0.28, 0.0]),
        lc + np.array([-0.43, -0.06, 0.0]),
        lc + np.array([-0.38, -0.44, 0.0]),
    ]
    left_lung = VGroup(
        left_fill,
        _cased_curve(left_outer, color=AROUSAL, width=4.4, casing_w=9.0),
        _cased_curve(left_rib, color=AROUSAL, width=3.0, casing_w=6.4, sheen=False),
    )

    # Viewer's right lung (anatomical left lung, foreshortened in 3/4 view): tightened cleanly inside right ribcage.
    rc = ll + np.array([0.08, 0.0, 0.0])
    right_lobe_pts = [
        rc + np.array([-0.06, 0.54, 0.0]),
        rc + np.array([0.15, 0.32, 0.0]),
        rc + np.array([0.24, -0.06, 0.0]),
        rc + np.array([0.21, -0.50, 0.0]),
        rc + np.array([0.00, -0.58, 0.0]),
        rc + np.array([-0.14, -0.48, 0.0]),
        rc + np.array([-0.13, -0.05, 0.0]),
        rc + np.array([-0.06, 0.54, 0.0]),
    ]
    right_fill = VMobject(stroke_width=0, fill_color=AROUSAL, fill_opacity=0.16)
    right_fill.set_points_smoothly(right_lobe_pts)
    right_outer = [
        rc + np.array([-0.06, 0.54, 0.0]),
        rc + np.array([0.15, 0.32, 0.0]),
        rc + np.array([0.24, -0.06, 0.0]),
        rc + np.array([0.21, -0.50, 0.0]),
        rc + np.array([0.00, -0.58, 0.0]),
        rc + np.array([-0.14, -0.48, 0.0]),
    ]
    right_rib = [
        rc + np.array([0.23, 0.25, 0.0]),
        rc + np.array([0.33, -0.08, 0.0]),
        rc + np.array([0.28, -0.44, 0.0]),
    ]
    right_lung = VGroup(
        right_fill,
        _cased_curve(right_outer, color=AROUSAL, width=4.4, casing_w=9.0),
        _cased_curve(right_rib, color=AROUSAL, width=3.0, casing_w=6.4, sheen=False),
    )

    g = VGroup(left_lung, right_lung)
    g.set_z_index(3)
    return g


def make_shoulders(im, name="p1"):
    """High-contrast ORANGE muscle-tension arcs hugging both shoulders and upper arms."""
    tr_r = px(im, *L[name]["trapezius_right"])
    sh_r = px(im, *L[name]["shoulder_right"])
    ua_r = px(im, *L[name]["upper_arm_right"])
    mid_r = sh_r + 0.52 * (ua_r - sh_r)

    tr_l = px(im, *L[name]["trapezius_left"])
    sh_l = px(im, *L[name]["shoulder_left"])
    ua_l = px(im, *L[name]["upper_arm_left"])
    mid_l = sh_l + 0.52 * (ua_l - sh_l)

    inner_curves = [
        [tr_r + np.array([0.04, 0.00, 0.0]), sh_r + np.array([0.04, 0.00, 0.0]), mid_r + np.array([0.04, -0.02, 0.0])],
        [tr_l + np.array([-0.04, 0.00, 0.0]), sh_l + np.array([-0.04, 0.00, 0.0]), mid_l + np.array([-0.04, -0.02, 0.0])],
    ]
    mid_curves = [
        [tr_r + np.array([-0.10, 0.15, 0.0]), sh_r + np.array([-0.18, 0.12, 0.0]), mid_r + np.array([-0.18, 0.04, 0.0])],
        [tr_l + np.array([0.10, 0.15, 0.0]), sh_l + np.array([0.18, 0.12, 0.0]), mid_l + np.array([0.18, 0.04, 0.0])],
    ]
    outer_curves = [
        [tr_r + np.array([-0.22, 0.30, 0.0]), sh_r + np.array([-0.34, 0.24, 0.0]), mid_r + np.array([-0.34, 0.12, 0.0])],
        [tr_l + np.array([0.22, 0.30, 0.0]), sh_l + np.array([0.34, 0.24, 0.0]), mid_l + np.array([0.34, 0.12, 0.0])],
    ]
    g = VGroup(
        *(_cased_curve(pts, color=AROUSAL, width=5.2, casing_w=10.5) for pts in inner_curves),
        *(_cased_curve(pts, color=AROUSAL, width=5.4, casing_w=10.0) for pts in mid_curves),
        *(_cased_curve(pts, color=AROUSAL, width=3.8, casing_w=7.2, sheen=True) for pts in outer_curves),
    )
    g.set_z_index(5)
    return g


def make_palms(im, name="p1"):
    """Shimmering ORANGE droplets directly on the visible upturned palms."""
    def drop(center, scale):
        tear = outline(
            (0, 0.15),
            [
                ((-0.05, 0.05), (-0.15, -0.02), (-0.08, -0.10)),
                ((-0.04, -0.16), (0.04, -0.16), (0.08, -0.10)),
                ((0.15, -0.02), (0.05, 0.05), (0, 0.15)),
            ],
            INK, 2.8, AROUSAL, 0.98,
        ).scale(scale).move_to(center)
        glint = Dot(center + np.array([-0.03 * scale, -0.02 * scale, 0.0]),
                    radius=0.028 * scale, color=WARM_SHEEN, fill_opacity=0.90)
        return VGroup(tear, glint)

    pr = px(im, *L[name]["palm_right"])
    fr = px(im, *L[name]["fingertips_right"])
    pl = px(im, *L[name]["palm_left"])
    fl = px(im, *L[name]["fingertips_left"])
    coords = (
        (pr, 0.90),
        (pr + 0.34 * (fr - pr), 0.70),
        (pl, 0.90),
        (pl + 0.34 * (fl - pl), 0.70),
    )
    g = VGroup(*(drop(c, s) for c, s in coords))
    g.set_z_index(5)
    return g


def make_brain_glow(im, name="p1"):
    """Translucent TEAL brain anchored inside the upper cranium via shared head_overlays geometry."""
    g = brain_shape(px, im, L[name], color=APPRAISAL, opacity=0.34, stroke=3.4)
    g.set_z_index(5)
    return g


def make_whole_body_halo(im, name="p1"):
    """Wide, soft-feathered warm-GOLD aura cradling the student cleanly outside arms and head."""
    head_top = px(im, *L[name]["head_top"])
    sh_r = px(im, *L[name]["shoulder_right"])
    sh_l = px(im, *L[name]["shoulder_left"])
    elbow_r = px(im, *L[name]["elbow_right"])
    tips_l = px(im, *L[name]["fingertips_left"])
    halo_left = elbow_r[0] - 1.05
    halo_right = tips_l[0] + 0.85
    halo_top_y = min(3.86, head_top[1] + 0.30)
    halo_pts = [
        p(halo_left - 0.14, -4.35),
        p(halo_left - 0.08, elbow_r[1]),
        p(halo_left + 0.45, sh_r[1] + 0.35),
        p(head_top[0] - 1.45, halo_top_y - 0.45),
        p(head_top[0], halo_top_y),
        p(head_top[0] + 1.55, halo_top_y - 0.50),
        p(halo_right - 0.50, sh_l[1] + 0.35),
        p(halo_right + 0.04, tips_l[1] + 0.40),
        p(halo_right + 0.12, -4.35),
    ]
    rim_base = VMobject(fill_opacity=0)
    rim_base.set_points_smoothly(halo_pts)
    halo = VGroup(
        rim_base.copy().set_stroke(color="#FFE082", width=34.0, opacity=0.07),
        rim_base.copy().set_stroke(color=FEELING, width=20.0, opacity=0.14),
        rim_base.copy().set_stroke(color=FEELING, width=10.0, opacity=0.24),
        rim_base.copy().set_stroke(color="#FFE9A3", width=4.2, opacity=0.42),
    ).set_z_index(2)
    return halo


def make_core_glow(im, name="p1"):
    """Subtle warm-GOLD whole-body aura and head-to-torso link for inner feeling (not a heart orb)."""
    halo = make_whole_body_halo(im, name)
    brain = brain_shape(px, im, L[name], color=FEELING, opacity=0.26, stroke=2.8)
    link_glow = body_brain_path(px, im, L[name], "heart", color=FEELING, width=16, reverse=True).set_stroke(opacity=0.20)
    link_mid = body_brain_path(px, im, L[name], "heart", color="#FFE082", width=8, reverse=True).set_stroke(opacity=0.42)
    link_core = body_brain_path(px, im, L[name], "heart", color="#FFF3C4", width=3.2, reverse=True).set_stroke(opacity=0.86)
    g = VGroup(halo, link_glow, link_mid, link_core, brain)
    g.set_z_index(4)
    return g


def make_smile_accents(im):
    """Clean LIGHT BLUE smile highlight and raised-fist accents for p2 (no stray cheek arcs)."""
    mrc = px(im, *L["p2"]["mouth_right_corner"])
    m_mid = px(im, *L["p2"]["mouth"])
    mlc = px(im, *L["p2"]["mouth_left_corner"])
    chin = px(im, *L["p2"]["chin"])
    fist = px(im, *L["p2"]["fist_left"])
    fist_out = px(im, *L["p2"]["fist_left_outer"])
    below_y = 0.55 * m_mid[1] + 0.45 * chin[1]
    smile_pts = [
        np.array([mrc[0] + 0.04, mrc[1] - 0.16, 0.0]),
        np.array([m_mid[0] - 0.12, below_y - 0.03, 0.0]),
        np.array([m_mid[0] + 0.06, below_y - 0.04, 0.0]),
        np.array([mlc[0] - 0.02, mlc[1] - 0.14, 0.0]),
    ]
    smile_arc = _face_curve(smile_pts, width=3.4, opacity=0.92)
    fist_outer = ArcBetweenPoints(
        fist + np.array([0.14, 0.56, 0.0]), fist_out + np.array([0.38, 0.08, 0.0]),
        angle=-0.45, color=EXPRESSION, stroke_width=4.2, stroke_opacity=0.92,
    )
    fist_inner = ArcBetweenPoints(
        fist + np.array([0.34, 0.66, 0.0]), fist_out + np.array([0.52, 0.22, 0.0]),
        angle=-0.45, color=EXPRESSION, stroke_width=3.0, stroke_opacity=0.72,
    )
    g = VGroup(smile_arc, fist_outer, fist_inner)
    g.set_z_index(5)
    return g


def _face_curve(pts, width=3.2, opacity=0.92):
    base = VMobject(fill_opacity=0)
    base.set_points_smoothly([np.array(q, dtype=float) for q in pts])
    dark = base.copy().set_stroke(color=INK, width=width + 2.8, opacity=0.55)
    core = base.copy().set_stroke(color=EXPRESSION, width=width, opacity=opacity)
    return VGroup(dark, core)


def make_p6_cues(im):
    """Subtle LIGHT BLUE feature highlight contours/brackets with clean callout pointers off the face edge."""
    def cue_group(arc_pts_list, start, label_text, label_y=None, elbow_x=None):
        arcs = VGroup(*(_face_curve(pts, width=3.0, opacity=0.92) for pts in arc_pts_list))
        y_end = start[1] if label_y is None else label_y
        end = p(1.06, y_end)
        if elbow_x is not None:
            pointer = VMobject(stroke_color=EXPRESSION, stroke_width=2.6, stroke_opacity=0.88, fill_opacity=0)
            pointer.set_points_as_corners([start, p(elbow_x, y_end), end])
        else:
            pointer = Line(start, end, color=EXPRESSION, stroke_width=2.6, stroke_opacity=0.88)
        dot = Dot(start, radius=0.048, color=EXPRESSION, fill_opacity=0.95, stroke_color=INK, stroke_width=1.4)
        lbl = T(label_text, 26, EXPRESSION, weight=SEMIBOLD).move_to(p(1.24, y_end), aligned_edge=LEFT)
        g = VGroup(arcs, dot, pointer, lbl)
        g.set_z_index(6)
        return g

    eye_ro = px(im, *L["p6"]["eye_right_outer"])
    eye_lo = px(im, *L["p6"]["eye_left_outer"])

    brow_r = [
        px(im, *L["p6"]["brow_right_outer"]) + UP * 0.05,
        px(im, *L["p6"]["brow_right_peak"]) + UP * 0.06,
        px(im, *L["p6"]["brow_right_inner"]) + UP * 0.05,
    ]
    brow_l = [
        px(im, *L["p6"]["brow_left_inner"]) + UP * 0.05,
        px(im, *L["p6"]["brow_left_peak"]) + UP * 0.06,
        px(im, *L["p6"]["brow_left_outer"]) + UP * 0.05,
    ]
    brows = cue_group(
        [brow_r, brow_l],
        brow_l[-1] + RIGHT * 0.16,
        "brows",
    )

    # Clean curved side brackets framing the eye pair (never drooping under the eyes).
    eye_left_bracket = [
        eye_ro + np.array([0.02, 0.24, 0.0]),
        eye_ro + np.array([-0.14, 0.14, 0.0]),
        eye_ro + np.array([-0.16, 0.00, 0.0]),
        eye_ro + np.array([-0.14, -0.14, 0.0]),
        eye_ro + np.array([0.02, -0.24, 0.0]),
    ]
    eye_right_bracket = [
        eye_lo + np.array([-0.02, 0.24, 0.0]),
        eye_lo + np.array([0.16, 0.14, 0.0]),
        eye_lo + np.array([0.20, 0.00, 0.0]),
        eye_lo + np.array([0.16, -0.14, 0.0]),
        eye_lo + np.array([-0.02, -0.24, 0.0]),
    ]
    eyes = cue_group(
        [eye_left_bracket, eye_right_bracket],
        eye_lo + np.array([0.20, 0.0, 0.0]),
        "eyes",
    )

    # Fuller upper + lower lip contour framing the entire mouth cleanly; leader begins off the jaw edge.
    mrc = px(im, *L["p6"]["mouth_right_corner"])
    mlc = px(im, *L["p6"]["mouth_left_corner"])
    m_mid = px(im, *L["p6"]["mouth"])
    m_bot = px(im, *L["p6"]["mouth_bottom"])
    m_top = m_mid + (m_mid - m_bot) * 0.90
    mouth_upper = [
        mrc + np.array([-0.05, 0.01, 0.0]),
        m_top + np.array([-0.12, 0.04, 0.0]),
        m_top + np.array([0.00, 0.02, 0.0]),
        m_top + np.array([0.10, 0.04, 0.0]),
        mlc + np.array([0.05, 0.01, 0.0]),
    ]
    mouth_lower = [
        mrc + np.array([-0.05, -0.01, 0.0]),
        m_bot + np.array([-0.14, -0.03, 0.0]),
        m_bot + np.array([0.00, -0.05, 0.0]),
        m_bot + np.array([0.12, -0.03, 0.0]),
        mlc + np.array([0.05, -0.01, 0.0]),
    ]
    mouth = cue_group(
        [mouth_upper, mouth_lower],
        np.array([max(mlc[0] + 0.34, eye_lo[0] + 0.14), mlc[1], 0.0]),
        "mouth",
    )
    return brows, eyes, mouth


def track_lines(im):
    """Minimal horizontal track starting lines strictly beneath p3's shoes and fingertips."""
    y_top = px(im, *L["p3"]["fingertips_right"])[1] - 0.12
    y_bot = y_top - 0.28
    line_a = Line(p(-5.6, y_top), p(2.0, y_top), color=CARD_BORDER, stroke_width=2.6)
    line_b = Line(p(-5.6, y_bot), p(2.0, y_bot), color=CARD_BORDER, stroke_width=2.2, stroke_opacity=0.75)
    g = VGroup(line_a, line_b)
    g.set_z_index(1)
    return g


# ------------------------------------------------------------------ motion & route helpers
def beats(shape, count, scale=1.22):
    """Finite set of contractions or pulses, returning to the exact resting shape."""
    resting = shape.copy()
    return UpdateFromAlphaFunc(
        shape,
        lambda m, a: m.become(
            resting.copy().scale(1 + (scale - 1) * np.sin(np.pi * count * a) ** 2)
        ),
        rate_func=linear,
    )


def breathe(lungs, count=2, expand=0.14):
    """Visible bilateral ribcage expansion and contraction kept strictly inside the ribcage."""
    resting = lungs.copy()

    def upd(m, a):
        s = np.sin(np.pi * count * a) ** 2
        fresh = resting.copy()
        fresh[0].stretch(1.0 + expand * 0.85 * s, 0).stretch(1.0 + expand * 0.65 * s, 1).shift(
            LEFT * (0.045 * s) + UP * (0.025 * s)
        )
        fresh[1].stretch(1.0 + expand * 0.85 * s, 0).stretch(1.0 + expand * 0.65 * s, 1).shift(
            RIGHT * (0.045 * s) + UP * (0.025 * s)
        )
        m.become(fresh)

    return UpdateFromAlphaFunc(lungs, upd, rate_func=linear)


def box_outline_pulse(box, color, scale=1.03):
    """Gentle colored outline glow pulse on an empty badge box (never flashes opaque fill)."""
    resting = box.copy()
    bright = interpolate_color(ManimColor(color), WHITE, 0.35)

    def upd(m, a):
        s = np.sin(np.pi * a) ** 2
        m.become(resting.copy().scale(1.0 + (scale - 1.0) * s))
        m.set_stroke(
            color=interpolate_color(ManimColor(color), bright, s),
            width=3.0 + 3.2 * s,
        )
        m.set_fill(INK, opacity=0.88)

    return UpdateFromAlphaFunc(box, upd, rate_func=linear)


def smooth_trace(pts, color=AROUSAL, width=4.8, opacity=0.88, cased=False):
    """Soft glowing anatomical route built from smooth Bezier curves."""
    core = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
    core.set_points_smoothly([np.array(q, dtype=float) for q in pts])
    glow = core.copy().set_stroke(color=color, width=width * 2.5, opacity=opacity * 0.28)
    if cased:
        dark = core.copy().set_stroke(color=INK, width=width * 2.3, opacity=0.68)
        g = VGroup(dark, glow, core)
    else:
        g = VGroup(glow, core)
    g.set_z_index(4)
    return g


def draw_trace(trace, run_time=0.65):
    return AnimationGroup(*(Create(sub) for sub in trace), run_time=run_time)


def send_pulse(scene, trace, seconds=1.4, color=AROUSAL, scale=1.0, *, during=()):
    """Send one luminous comet pulse smoothly along a trace's core curve."""
    core = trace[-1]
    progress = ValueTracker(0.0)

    def comet():
        f = progress.get_value()
        g = VGroup()
        for i in range(5, -1, -1):
            u = float(np.clip(f * 1.16 - i * 0.028, 0.0, 1.0))
            env = min(1.0, u * 16.0, (1.0 - u) * 16.0)
            if env <= 0.01:
                continue
            pos = core.point_from_proportion(u)
            r = max(0.02, (0.125 - i * 0.013) * scale)
            g.add(Dot(pos, radius=r, color=color, fill_opacity=env * (0.92 - i * 0.12), stroke_width=0))
        u0 = float(np.clip(f * 1.16, 0.0, 1.0))
        env0 = min(1.0, u0 * 16.0, (1.0 - u0) * 16.0)
        if env0 > 0.01:
            pos0 = core.point_from_proportion(u0)
            g.add(Dot(pos0, radius=0.22 * scale, color=color, fill_opacity=0.26 * env0, stroke_width=0))
            g.add(Dot(pos0, radius=0.056 * scale, color=TEXT, fill_opacity=0.95 * env0, stroke_width=0))
        g.set_z_index(8)
        return g

    packet = always_redraw(comet)
    scene.add(packet)
    scene.play(progress.animate.set_value(1.0), *during, run_time=seconds, rate_func=linear)
    scene.remove(packet)


def leader_line(start, end, color):
    shadow = Line(start, end, color=INK, stroke_width=5.2, stroke_opacity=0.42)
    ln = Line(start, end, color=color, stroke_width=3.6, stroke_opacity=0.96)
    g = VGroup(shadow, ln)
    g.set_z_index(3)
    return g


def curved_leader(pts, color):
    base = VMobject(fill_opacity=0)
    base.set_points_smoothly([np.array(q, dtype=float) for q in pts])
    shadow = base.copy().set_stroke(color=INK, width=5.2, opacity=0.42)
    ln = base.copy().set_stroke(color=color, width=3.6, opacity=0.96)
    g = VGroup(shadow, ln)
    g.set_z_index(3)
    return g


def make_student_veil():
    """Dark-slate veil dimming the student/scene area while leaving the far-left gauge bright."""
    return Rectangle(
        width=12.40, height=8.20, stroke_width=0,
        fill_color="#141B26", fill_opacity=0.76,
    ).move_to(p(1.10, 0.0)).set_z_index(1)


def scene_mask():
    """Intentional framed dark shutter covering the right-side scene area with a subtle footer cue."""
    panel = RoundedRectangle(
        width=4.65, height=4.95, corner_radius=0.22,
        stroke_color=CARD_BORDER, stroke_width=2.0, stroke_opacity=0.60,
        fill_color="#141B26", fill_opacity=0.90,
    ).move_to(p(RIGHT_X, -0.28)).set_z_index(2)
    footer = T("Scene hidden", 22, "#8A9BB0", weight=SEMIBOLD).move_to(p(RIGHT_X, -2.40)).set_z_index(8)
    return VGroup(panel, footer)


def masked_context_cover():
    """Centered '? Scene hidden' cover displayed over the hidden scene before choice slots appear."""
    ring = Circle(radius=0.46, stroke_color=CARD_BORDER, stroke_width=2.6,
                  fill_color=INK, fill_opacity=0.95).move_to(p(RIGHT_X, 0.65))
    q = T("?", 46, "#A9B8CC", font=TITLE_FONT).move_to(ring.get_center())
    lbl = T("Scene hidden", 28, "#A9B8CC", weight=SEMIBOLD).next_to(ring, DOWN, buff=0.28)
    g = VGroup(ring, q, lbl)
    g.set_z_index(8)
    return g


def order_rows():
    """Two explicit directional order rows under 'Order can vary': Body->Appraisal and Appraisal->Body."""
    def mini_pill(text, color, w, pos):
        g = boxed_label(text, color, size=26, box=(w, 0.72), min_size=24,
                        stroke=3.0, fill_opacity=0.16)
        g.box.set_fill(INK, opacity=0.90)
        g.label.set_color(WHITE)
        g.move_to(pos)
        g.set_z_index(9)
        return g

    y1, y2 = 1.45, -0.15
    body_1 = mini_pill("Body", AROUSAL, 1.70, p(2.85, y1))
    appr_1 = mini_pill("Appraisal", APPRAISAL, 2.05, p(5.52, y1))
    arrow_1 = Arrow(
        body_1.box.get_right() + RIGHT * 0.08,
        appr_1.box.get_left() + LEFT * 0.08,
        buff=0.0, color=AROUSAL, stroke_width=4.0, max_tip_length_to_length_ratio=0.34,
    ).set_z_index(9)
    appr_2 = mini_pill("Appraisal", APPRAISAL, 2.05, p(3.02, y2))
    body_2 = mini_pill("Body", AROUSAL, 1.70, p(5.70, y2))
    arrow_2 = Arrow(
        appr_2.box.get_right() + RIGHT * 0.08,
        body_2.box.get_left() + LEFT * 0.08,
        buff=0.0, color=APPRAISAL, stroke_width=4.0, max_tip_length_to_length_ratio=0.34,
    ).set_z_index(9)
    return (body_1, arrow_1, appr_1), (appr_2, arrow_2, body_2)


def appraisal_branches(im, nerves, excitement):
    """Shared-trunk TEAL branches exiting above p1's crown before splitting cleanly to nerves/excitement."""
    exit_pts = brain_exit_pts(im, "p1")
    p_knee = np.array([1.15, 2.35, 0.0])
    p_split = np.array([1.45, 0.95, 0.0])
    branch_n = smooth_trace(
        [
            *exit_pts,
            p_knee,
            p_split,
            nerves.box.get_left() + np.array([-0.55, 0.12, 0.0]),
            nerves.box.get_left() + LEFT * 0.15,
        ],
        color=APPRAISAL, width=4.2, opacity=0.88,
    )
    branch_e = smooth_trace(
        [
            *exit_pts,
            p_knee,
            p_split,
            np.array([1.52, -0.55, 0.0]),
            excitement.box.get_left() + np.array([-0.55, 0.08, 0.0]),
            excitement.box.get_left() + LEFT * 0.15,
        ],
        color=APPRAISAL, width=4.2, opacity=0.88,
    )
    return branch_n, branch_e


# ------------------------------------------------------------------ gauge, cards & UI panels
def arousal_gauge(level):
    """Qualitative vertical ORANGE arousal gauge in the clear far-left margin."""
    tracker = ValueTracker(level)
    frame = RoundedRectangle(
        width=0.76, height=3.00, corner_radius=0.14, stroke_width=3.0,
        stroke_color=AROUSAL, fill_color=INK, fill_opacity=0.92,
    ).move_to(GAUGE).set_z_index(6)
    base = frame.get_bottom() + UP * 0.08
    frame.signal = 0.0

    def draw_fill():
        height = max(0.08, 2.84 * float(np.clip(tracker.get_value(), 0.03, 1.0)))
        dim = max(0.35, float(frame.get_stroke_opacity()))
        bar = RoundedRectangle(
            width=0.60, height=height, corner_radius=min(0.10, height / 2),
            stroke_width=0,
            fill_color=interpolate_color(ManimColor(AROUSAL), ManimColor(WARM_AMBER), 0.48 * frame.signal),
            fill_opacity=(0.88 + 0.10 * frame.signal) * dim,
        ).move_to(base + UP * height / 2)
        bar.set_z_index(7)
        return bar

    interior = always_redraw(draw_fill)
    label = T("bodily\narousal", 28, AROUSAL, line_spacing=0.85).next_to(frame, UP, buff=0.22)
    if label.get_left()[0] < -6.55:
        label.shift(RIGHT * (-6.55 - label.get_left()[0]))
    label.set_z_index(7)
    return tracker, frame, interior, label


def gauge_emphasis(frame, count=1):
    def highlight(mob, alpha):
        mob.signal = np.sin(np.pi * count * alpha) ** 2
        mob.set_stroke(width=3.0 + 1.8 * mob.signal)

    return UpdateFromAlphaFunc(frame, highlight, rate_func=linear)


def top_heading(text, color=TEXT, x=HEAD_RIGHT_X, y=HEAD_Y_POS, max_w=5.5, size=36):
    t = fit_text(text, max_w=max_w, size=size, min_size=28, color=color, weight=BOLD, max_lines=2)
    t.move_to(p(x, y))
    if t.get_right()[0] > 6.60:
        t.shift(LEFT * (t.get_right()[0] - 6.60))
    t.set_z_index(10)
    return t


def context_card(kind, y=1.35):
    """Compact flat schematic context card in the empty right third (no invented numbers)."""
    label_text = "Class speech" if kind == "classroom" else "Championship game"
    lbl = T(label_text, size=28, color=TEXT)
    w = max(4.10, lbl.width + 0.56)
    h = 1.56
    card = RoundedRectangle(
        width=w, height=h, corner_radius=0.18,
        stroke_color=CARD_BORDER, stroke_width=2.4,
        fill_color=INK, fill_opacity=0.92,
    ).move_to(p(RIGHT_X, y))
    if kind == "classroom":
        # Legible classroom chalkboard with chalk notes + speaking podium with gooseneck microphone.
        board = RoundedRectangle(
            width=1.24, height=0.58, corner_radius=0.05,
            stroke_color=TEXT, stroke_width=2.2, fill_color="#1D3338", fill_opacity=1.0,
        ).move_to(p(RIGHT_X - 0.54, y + 0.27))
        rail = Line(
            board.get_corner(DL) + LEFT * 0.04 + DOWN * 0.02,
            board.get_corner(DR) + RIGHT * 0.04 + DOWN * 0.02,
            color=TEXT, stroke_width=2.8,
        )
        chalk_1 = Line(p(RIGHT_X - 0.98, y + 0.40), p(RIGHT_X - 0.24, y + 0.40),
                       color=TEXT, stroke_width=2.0, stroke_opacity=0.82)
        chalk_2 = Line(p(RIGHT_X - 0.98, y + 0.27), p(RIGHT_X - 0.14, y + 0.27),
                       color=TEXT, stroke_width=2.0, stroke_opacity=0.68)
        chalk_3 = Line(p(RIGHT_X - 0.98, y + 0.14), p(RIGHT_X - 0.42, y + 0.14),
                       color=TEXT, stroke_width=2.0, stroke_opacity=0.68)

        px_pod = RIGHT_X + 0.64
        pod_base = RoundedRectangle(
            width=0.56, height=0.07, corner_radius=0.02,
            stroke_color=TEXT, stroke_width=1.6, fill_color="#34495E", fill_opacity=1.0,
        ).move_to(p(px_pod, y - 0.01))
        pod_stand = Rectangle(
            width=0.34, height=0.35,
            stroke_color=TEXT, stroke_width=2.0, fill_color="#2B3D50", fill_opacity=1.0,
        ).move_to(p(px_pod, y + 0.20))
        pod_desk = Polygon(
            p(px_pod - 0.30, y + 0.43), p(px_pod + 0.30, y + 0.47),
            p(px_pod + 0.26, y + 0.37), p(px_pod - 0.26, y + 0.37),
            stroke_color=TEXT, stroke_width=2.0, fill_color="#3B5168", fill_opacity=1.0,
        )
        mic_stem = VMobject(stroke_color=TEXT, stroke_width=2.4, fill_opacity=0)
        mic_stem.set_points_smoothly([
            p(px_pod + 0.16, y + 0.46),
            p(px_pod + 0.18, y + 0.59),
            p(px_pod + 0.04, y + 0.59),
        ])
        mic_head = Ellipse(
            width=0.11, height=0.075, stroke_width=0, fill_color=FEELING, fill_opacity=0.95,
        ).move_to(p(px_pod + 0.01, y + 0.59))
        icon = VGroup(board, rail, chalk_1, chalk_2, chalk_3, pod_base, pod_stand, pod_desk, mic_stem, mic_head)
    else:
        board = RoundedRectangle(
            width=1.70, height=0.50, corner_radius=0.07,
            stroke_color=TEXT, stroke_width=2.0, fill_color="#182534", fill_opacity=1.0,
        ).move_to(p(RIGHT_X, y + 0.28))
        left_box = RoundedRectangle(
            width=0.46, height=0.24, corner_radius=0.04,
            stroke_color=AROUSAL, stroke_width=2.0, fill_color=AROUSAL, fill_opacity=0.24,
        ).move_to(p(RIGHT_X - 0.46, y + 0.28))
        right_box = RoundedRectangle(
            width=0.46, height=0.24, corner_radius=0.04,
            stroke_color=EXPRESSION, stroke_width=2.0, fill_color=EXPRESSION, fill_opacity=0.24,
        ).move_to(p(RIGHT_X + 0.46, y + 0.28))
        mid_bar = RoundedRectangle(
            width=0.26, height=0.10, corner_radius=0.03,
            stroke_width=0, fill_color=FEELING, fill_opacity=0.85,
        ).move_to(p(RIGHT_X, y + 0.28))
        icon = VGroup(board, left_box, right_box, mid_bar)
    lbl.move_to(p(RIGHT_X, y - 0.42))
    g = VGroup(card, icon, lbl)
    g.set_z_index(9)
    return g


def hook_question():
    question = T("Nervous or excited?", 34, FEELING, weight=SEMIBOLD).move_to(p(RIGHT_X, -0.35))
    mark = T("?", 106, FEELING, font=TITLE_FONT).move_to(p(RIGHT_X, -1.65))
    question.set_z_index(10)
    mark.set_z_index(10)
    return question, mark


def title_overlay():
    title = T("Same Racing Heart,\nDifferent Feelings", 40, TEXT, font=TITLE_FONT,
              line_spacing=0.92).move_to(p(RIGHT_X, 1.15))
    fit(title, max_w=4.6)
    rule = Line(LEFT * 1.1, RIGHT * 1.1, color=FEELING, stroke_width=3.6).next_to(title, DOWN, buff=0.22)
    g = VGroup(title, rule)
    g.set_z_index(11)
    return g


def right_badge(text, color, y, box=(3.85, 0.90), size=31, fill_opacity=0.88):
    g = boxed_label(text, color, size=size, box=box, min_size=28, stroke=3.0, fill_opacity=0.15)
    g.box.set_fill(INK, opacity=fill_opacity)
    g.label.set_color(WHITE)
    g.move_to(p(RIGHT_X, y))
    g.set_z_index(9)
    return g


def parts_badges():
    specs = (
        ("body changes", AROUSAL, 2.05),
        ("judgment", APPRAISAL, 0.75),
        ("inner feeling", FEELING, -0.55),
        ("outward actions", EXPRESSION, -1.85),
    )
    return [right_badge(txt, col, y) for txt, col, y in specs]


def predict_question():
    q = T("Body signals alone:\nwhich feeling?", 32, FEELING, weight=BOLD,
          line_spacing=0.92).move_to(p(RIGHT_X, 2.95))
    q.set_z_index(10)
    return q


def slots():
    g = VGroup(*[
        boxed_label(text, FEELING, size=34, box=(3.30, 0.90), min_size=28,
                    stroke=4.8, fill_opacity=0.0).move_to(p(RIGHT_X, y))
        for text, y in zip(CHOICES, (1.15, -0.15, -1.45))
    ])
    g.set_z_index(9)
    return g


def feeling_badge(text, y=-0.35, x=RIGHT_X):
    g = boxed_label(text, FEELING, size=32, box=(3.55, 0.88), min_size=28,
                    stroke=3.4, fill_opacity=0.16).move_to(p(x, y))
    g.box.set_fill(INK, opacity=0.90)
    g.label.set_color(FEELING)
    g.set_z_index(9)
    return g


def appraisal_badge(text, y=0.80, x=RIGHT_X, box=(3.55, 0.88)):
    g = boxed_label(text, APPRAISAL, size=32, box=box, min_size=28,
                    stroke=3.2, fill_opacity=0.16).move_to(p(x, y))
    g.box.set_fill(INK, opacity=0.90)
    g.label.set_color(WHITE)
    g.set_z_index(9)
    return g


def falling_book(at=None):
    """Unmistakable dropped hardcover book with spine, fanned pages, and subtle ground line."""
    pos = p(RIGHT_X, 1.98) if at is None else at
    floor_line = Line(p(-1.05, -0.38), p(1.05, -0.38),
                      color=CARD_BORDER, stroke_width=2.4, stroke_opacity=0.80)
    shadow = Ellipse(width=1.42, height=0.12, stroke_width=0,
                     fill_color=INK, fill_opacity=0.72).move_to(p(0.02, -0.38))
    ground = VGroup(floor_line, shadow)

    back_cover = Polygon(
        p(-0.62, -0.34), p(0.56, -0.34), p(0.76, -0.18), p(-0.42, -0.18),
        stroke_color=TEXT, stroke_width=2.2, fill_color="#2B4C5E", fill_opacity=1.0,
    )
    page_block = Polygon(
        p(-0.56, -0.31), p(0.54, -0.31), p(0.68, -0.15), p(0.62, -0.05), p(-0.48, -0.11),
        stroke_color=CARD_BORDER, stroke_width=1.6, fill_color="#ECEAE2", fill_opacity=1.0,
    )
    page_edge_1 = Line(p(-0.46, -0.24), p(0.58, -0.24), color=CARD_BORDER, stroke_width=1.4, stroke_opacity=0.75)
    page_edge_2 = Line(p(-0.46, -0.18), p(0.61, -0.16), color=CARD_BORDER, stroke_width=1.4, stroke_opacity=0.65)

    fan_1 = VMobject(stroke_color=TEXT, stroke_width=2.0, fill_color="#F7F5EE", fill_opacity=0.96)
    fan_1.set_points_as_corners([p(-0.50, -0.16), p(0.10, 0.04), p(0.54, 0.08), p(0.58, -0.06), p(-0.46, -0.14)])
    fan_2 = VMobject(stroke_color=TEXT, stroke_width=2.0, fill_color="#EFECE4", fill_opacity=0.96)
    fan_2.set_points_as_corners([p(-0.50, -0.15), p(0.02, 0.16), p(0.42, 0.24), p(0.48, 0.10), p(-0.46, -0.13)])

    front_cover = Polygon(
        p(-0.56, -0.16), p(0.28, 0.34), p(0.50, 0.36), p(-0.34, -0.12),
        stroke_color=TEXT, stroke_width=2.4, fill_color="#356278", fill_opacity=1.0,
    )
    spine = RoundedRectangle(
        width=0.16, height=0.26, corner_radius=0.07,
        stroke_color=TEXT, stroke_width=2.2, fill_color="#1F3A48", fill_opacity=1.0,
    ).rotate(0.22).move_to(p(-0.56, -0.24))
    puff_1 = Arc(radius=0.16, start_angle=0.25, angle=0.95, arc_center=p(0.66, -0.14),
                 color=TEXT, stroke_width=2.0, stroke_opacity=0.65)
    puff_2 = Arc(radius=0.26, start_angle=0.20, angle=0.90, arc_center=p(0.66, -0.14),
                 color=TEXT, stroke_width=1.6, stroke_opacity=0.45)

    body = VGroup(back_cover, page_block, page_edge_1, page_edge_2,
                  fan_1, fan_2, front_cover, spine, puff_1, puff_2)
    g = VGroup(ground, body).move_to(pos)
    g.set_z_index(9)
    return g


def merge_routes(im, badge):
    """Smooth ORANGE chest route and TEAL brain route meeting cleanly left of inner_feeling."""
    heart_pt = px(im, *L["p1"]["heart"])
    node = np.array([badge.box.get_left()[0] - 0.62, badge.get_center()[1], 0.0])
    orange = smooth_trace(
        [
            heart_pt + np.array([0.12, -0.04, 0.0]),
            heart_pt + np.array([1.10, -0.58, 0.0]),
            node + np.array([-0.85, -0.22, 0.0]),
            node,
        ],
        color=AROUSAL, width=6.2, opacity=0.94, cased=True,
    )
    teal = smooth_trace(
        [
            *brain_exit_pts(im, "p1"),
            node + np.array([-0.85, 1.80, 0.0]),
            node,
        ],
        color=APPRAISAL, width=6.2, opacity=0.94, cased=False,
    )
    link = Line(node + RIGHT * 0.24, badge.box.get_left() + LEFT * 0.14,
                color=FEELING, stroke_width=4.4).set_z_index(6)
    glow = VGroup(
        Dot(node, radius=0.40, color=FEELING, fill_opacity=0.24, stroke_width=0),
        Dot(node, radius=0.22, color=FEELING, fill_opacity=0.96, stroke_width=0),
        Dot(node, radius=0.09, color=TEXT, fill_opacity=0.90, stroke_width=0),
    ).set_z_index(7)
    return orange, teal, glow, link


# ------------------------------------------------------------------ scenes
class S00Hook(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p1 = pose("p1")
        tag = tag_mark()
        question, mark = hook_question()
        class_card = context_card("classroom")
        gym_card = context_card("gym")
        h = make_heart(p1, "p1")
        breath = make_lungs(p1, "p1")
        palms = make_palms(p1, "p1")
        self.add(p1)
        self.add_foreground_mobject(tag)

        self.at("how does your brain")
        self.play(FadeIn(question, shift=UP * 0.12), GrowFromCenter(mark), run_time=0.85)

        self.at("your name is next")
        self.play(FadeIn(class_card, shift=UP * 0.12), run_time=0.75)
        self.play(mark.animate.scale(1.07), rate_func=there_and_back, run_time=1.20)

        self.at("your heart pounds", lead=0.45)
        self.play(FadeIn(h), run_time=0.35)
        self.play(beats(h, 2, 1.22), run_time=0.72)

        self.at("your breathing speeds", lead=0.35)
        self.play(FadeIn(breath, scale=0.88), run_time=0.45)
        self.play(breathe(breath, 2, 0.15), beats(h, 2, 1.16), run_time=0.80)

        self.at("your palms grow damp", lead=0.30)
        self.play(LaggedStart(*(GrowFromCenter(d) for d in palms), lag_ratio=0.35),
                  beats(h, 2, 1.15), run_time=1.15)

        self.at("those same body changes")
        self.play(beats(h, 3, 1.18), breathe(breath, 2, 0.14), run_time=2.05)

        self.at("championship game", lead=0.50)
        self.play(swap(class_card, gym_card, run_time=0.65),
                  beats(h, 2, 1.18), breathe(breath, 2, 0.14))
        self.finish()


class S01Title(TitleCard):
    TITLE = "Same Racing Heart, Different Feelings"
    LESSON = "Emotions as Body Signals and Appraisals"

    def construct(self):
        self.camera.background_color = SLATE
        p1 = pose("p1")
        tag = tag_mark()
        h = make_heart(p1, "p1")
        breath = make_lungs(p1, "p1")
        palms = make_palms(p1, "p1")
        gym_card = context_card("gym")
        question, mark = hook_question()
        title = title_overlay()
        self.add(p1, h, breath, palms, gym_card, question, mark)
        self.add_foreground_mobject(tag)
        self.play(
            FadeOut(VGroup(gym_card, question, mark), rate_func=squish_rate_func(smooth, 0.0, 0.18)),
            FadeIn(title, shift=UP * 0.08, rate_func=squish_rate_func(smooth, 0.18, 0.40)),
            beats(h, 3, 1.16),
            breathe(breath, 2, 0.12),
            run_time=2.0,
        )


class S02MeetEmotion(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p1 = pose("p1")
        p2 = pose("p2")
        tag = tag_mark()
        h = make_heart(p1, "p1")
        breath = make_lungs(p1, "p1")
        palms = make_palms(p1, "p1")
        title = title_overlay()
        body, judgment, feeling, outward = parts_badges()
        badge_cols = (AROUSAL, APPRAISAL, FEELING, EXPRESSION)
        placeholders = [
            T(str(i + 1), 28, col, weight=BOLD).set_opacity(0.62).move_to(b.box.get_center()).set_z_index(10)
            for i, (b, col) in enumerate(zip((body, judgment, feeling, outward), badge_cols))
        ]
        self.add(p1, h, breath, palms, title)
        self.add_foreground_mobject(tag)

        self.at("to answer that")
        self.play(FadeOut(VGroup(title, h, breath, palms)), run_time=0.80)

        self.at("what an emotion")
        self.play(
            LaggedStart(
                *(FadeIn(VGroup(b.box, ph), shift=LEFT * 0.14)
                  for b, ph in zip((body, judgment, feeling, outward), placeholders)),
                lag_ratio=0.16,
            ),
            run_time=1.25,
        )

        self.at("an emotion is a short")
        self.play(
            LaggedStart(
                *(box_outline_pulse(b.box, col, scale=1.03)
                  for b, col in zip((body, judgment, feeling, outward), badge_cols)),
                lag_ratio=0.14,
            ),
            run_time=1.35,
        )

        self.at("four connected parts", lead=0.45)
        self.play(
            AnimationGroup(
                *(box_outline_pulse(b.box, col, scale=1.04)
                  for b, col in zip((body, judgment, feeling, outward), badge_cols))
            ),
            run_time=1.10,
        )

        self.at("body changes", lead=0.40)
        body_link = leader_line(
            px(p1, *L["p1"]["heart"]) + RIGHT * 0.35,
            body.box.get_left() + LEFT * 0.14,
            AROUSAL,
        )
        self.play(FadeOut(placeholders[0]), run_time=0.18)
        self.play(
            FadeIn(body.label),
            body.box.animate.set_fill(AROUSAL, opacity=0.30).set_stroke(width=4.2),
            FadeIn(VGroup(h, breath, palms)),
            FadeIn(body_link),
            run_time=0.37,
        )
        self.play(beats(h, 2, 1.20), breathe(breath, 1, 0.14), run_time=0.70)

        self.at("a judgment of", lead=0.40)
        brain = make_brain_glow(p1, "p1")
        judg_link = curved_leader(
            [
                *brain_exit_pts(p1, "p1"),
                p(1.25, 2.10),
                p(1.75, 1.10),
                judgment.box.get_left() + LEFT * 0.14,
            ],
            APPRAISAL,
        )
        self.play(
            FadeOut(placeholders[1]),
            FadeOut(VGroup(h, breath, palms, body_link)),
            run_time=0.25,
        )
        self.play(
            FadeIn(judgment.label),
            judgment.box.animate.set_fill(APPRAISAL, opacity=0.30).set_stroke(width=4.2),
            FadeIn(brain),
            FadeIn(judg_link),
            run_time=0.65,
        )

        self.at("inner feeling", lead=0.35)
        core = make_core_glow(p1, "p1")
        feel_link = leader_line(
            p(1.76, feeling.get_center()[1]),
            feeling.box.get_left() + LEFT * 0.14,
            FEELING,
        )
        self.play(
            FadeOut(placeholders[2]),
            FadeOut(VGroup(brain, judg_link)),
            run_time=0.25,
        )
        self.play(
            FadeIn(feeling.label),
            feeling.box.animate.set_fill(FEELING, opacity=0.30).set_stroke(width=4.2),
            FadeIn(core),
            FadeIn(feel_link),
            run_time=0.75,
        )

        self.at("outward actions", lead=0.45)
        self.play(
            FadeOut(placeholders[3]),
            FadeOut(VGroup(core, feel_link)),
            run_time=0.25,
        )
        self.play(
            FadeIn(outward.label),
            outward.box.animate.set_fill(EXPRESSION, opacity=0.30).set_stroke(width=4.2),
            run_time=0.60,
        )

        self.at("smiling after a win", lead=0.25)
        accents = make_smile_accents(p2)
        out_link = leader_line(
            px(p2, *L["p2"]["fist_left_outer"]) + np.array([0.46, -0.12, 0.0]),
            outward.box.get_left() + LEFT * 0.14,
            EXPRESSION,
        )
        p2.set_z_index(-4)
        self.play(
            FadeIn(p2),
            FadeIn(accents),
            FadeIn(out_link),
            run_time=0.38,
        )
        self.remove(p1)
        p2.set_z_index(-5)
        self.bring_to_back(p2)
        self.wait(0.82)
        p1.set_z_index(-4)
        self.play(
            FadeIn(p1),
            FadeOut(VGroup(
                judgment.box, judgment.label,
                feeling.box, feeling.label,
                outward.box, outward.label,
                accents, out_link,
            )),
            run_time=0.48,
        )
        self.remove(p2)
        p1.set_z_index(-5)
        self.bring_to_back(p1)
        self.finish()


class S03BodilyArousal(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p1 = pose("p1")
        p3 = pose("p3")
        tag = tag_mark()
        body, _, _, _ = parts_badges()
        body.box.set_fill(AROUSAL, opacity=0.30).set_stroke(width=4.2)
        h = make_heart(p1, "p1")
        breath = make_lungs(p1, "p1")
        tension = make_shoulders(p1, "p1")
        palms = make_palms(p1, "p1")
        level, frame, fill, label = arousal_gauge(0.16)
        self.add(p1, body)
        self.add_foreground_mobject(tag)

        self.at("begin with the body changes")
        self.play(Indicate(body.box, color=AROUSAL, scale_factor=1.05), run_time=0.95)

        self.at("scientists call bodily arousal", lead=0.25)
        self.play(FadeOut(body, shift=LEFT * 0.5), run_time=0.40)
        fill.suspend_updating()
        self.play(FadeIn(VGroup(frame, fill, label), shift=RIGHT * 0.2), run_time=0.75)
        fill.resume_updating()

        self.at("means physical shifts")
        self.play(gauge_emphasis(frame, 1), run_time=0.95)

        self.at("faster heartbeat", lead=0.45)
        self.play(FadeIn(h), run_time=0.32)
        self.play(beats(h, 2, 1.22), level.animate.set_value(0.32), run_time=0.90)

        self.at("quick breathing", lead=0.35)
        self.play(FadeIn(breath, scale=0.88), run_time=0.35)
        self.play(breathe(breath, 2, 0.15), level.animate.set_value(0.48), run_time=0.65)

        self.at("tense muscles", lead=0.35)
        self.play(FadeIn(tension, scale=0.92), level.animate.set_value(0.62), run_time=0.35)
        self.play(beats(tension, 2, 1.08), run_time=0.42)

        self.at("damp palms", lead=0.35)
        self.play(
            LaggedStart(*(GrowFromCenter(d) for d in palms), lag_ratio=0.25),
            level.animate.set_value(0.76),
            run_time=1.00,
        )

        self.at("those shifts ready your body")
        sh_r = px(p1, *L["p1"]["shoulder_right"])
        link = smooth_trace(
            [
                sh_r + np.array([-0.55, 0.15, 0.0]),
                np.array([-4.95, 0.56, 0.0]),
                frame.get_right() + np.array([0.08, 0.28, 0.0]),
            ],
            color=AROUSAL, width=4.8, opacity=0.86, cased=False,
        )
        self.play(draw_trace(link, run_time=0.35))
        send_pulse(self, link, seconds=1.35, color=AROUSAL,
                   during=(level.animate.set_value(0.88),))
        self.play(FadeOut(link), run_time=0.30)

        self.at("getting set before", lead=0.45)
        tracks = track_lines(p3)
        h_p3 = make_heart(p3, "p3")
        p3.set_z_index(-4)
        self.play(
            FadeOut(VGroup(h, breath, tension, palms), run_time=0.24),
            FadeOut(p1, shift=DOWN * 0.16 + RIGHT * 0.24, run_time=0.55),
            FadeIn(p3, scale=1.05, run_time=0.55),
        )
        p3.set_z_index(-5)
        self.bring_to_back(p3)
        self.play(Create(tracks), FadeIn(h_p3, scale=0.88), run_time=0.42)
        self.play(gauge_emphasis(frame, 1), beats(h_p3, 2, 1.20), run_time=0.75)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p1 = pose("p1")
        tag = tag_mark()
        _, frame, fill, label = arousal_gauge(0.88)
        class_card = context_card("classroom", y=1.15)
        class_card.set_z_index(8)
        student_veil = make_student_veil()
        mask = scene_mask()
        hidden_cover = masked_context_cover()
        h_p1 = make_heart(p1, "p1")
        breath_p1 = make_lungs(p1, "p1")
        tension_p1 = make_shoulders(p1, "p1")
        palms_p1 = make_palms(p1, "p1")
        question, options = predict_question(), slots()
        self.add(p1, frame, fill, label)
        self.add_foreground_mobject(tag)

        self.at("now test a common belief")
        self.play(
            FadeIn(class_card, shift=UP * 0.08),
            gauge_emphasis(frame, 1),
            run_time=1.10,
        )

        self.at("cover the scene", lead=0.35)
        self.play(FadeOut(class_card), run_time=0.25)
        self.play(
            FadeIn(student_veil),
            FadeIn(hidden_cover, scale=0.92),
            run_time=0.55,
        )

        self.at("show only the orange")
        self.play(gauge_emphasis(frame, 2), run_time=1.40)

        self.at("heart pounding", lead=0.15)
        self.play(FadeIn(h_p1, scale=0.85), run_time=0.20)
        self.play(beats(h_p1, 2, 1.22), gauge_emphasis(frame, 1), run_time=0.45)

        self.at("breathing fast", lead=0.15)
        self.play(FadeIn(breath_p1, scale=0.88), gauge_emphasis(frame, 1), run_time=0.40)
        self.play(breathe(breath_p1, 1, 0.15), run_time=0.40)

        self.at("muscles tense", lead=0.20)
        self.play(FadeIn(tension_p1, scale=0.92), gauge_emphasis(frame, 1), run_time=0.35)
        self.play(beats(tension_p1, 2, 1.08), run_time=0.35)

        self.at("palms damp", lead=0.15)
        self.play(
            LaggedStart(*(GrowFromCenter(d) for d in palms_p1), lag_ratio=0.22),
            gauge_emphasis(frame, 1),
            run_time=0.80,
        )

        self.at("can those body signals", lead=0.40)
        self.play(
            FadeIn(question, shift=DOWN * 0.12),
            run_time=0.85,
        )

        self.at("student feels excited", lead=0.35)
        self.play(FadeOut(hidden_cover), run_time=0.18)
        self.play(FadeIn(mask), FadeIn(options[0]), run_time=0.40)

        self.at("angry", lead=0.30)
        self.play(FadeIn(options[1]), run_time=0.45)

        self.at("or afraid", lead=0.25)
        self.play(
            FadeIn(options[2], rate_func=squish_rate_func(smooth, 0.0, 0.45)),
            beats(h_p1, 2, 1.14),
            breathe(breath_p1, 1, 0.12),
            gauge_emphasis(frame, 1),
            run_time=1.05,
        )
        self.finish()


def prediction_world():
    p1 = pose("p1")
    _, frame, fill, label = arousal_gauge(0.88)
    return p1, tag_mark(), make_student_veil(), scene_mask(), frame, fill, label, predict_question(), slots()


class S05PredictPause(Scene):
    def construct(self):
        self.camera.background_color = SLATE
        p1, tag, veil, mask, frame, fill, label, question, options = prediction_world()
        h = make_heart(p1, "p1")
        breath = make_lungs(p1, "p1")
        tension = make_shoulders(p1, "p1")
        palms = make_palms(p1, "p1")
        self.add(p1, veil, mask, frame, fill, label, question, options, h, breath, tension, palms)
        self.add_foreground_mobject(tag)
        dur = float(os.environ.get("KX_DURATION", "4.5"))
        self.play(
            beats(h, 4, 1.14),
            breathe(breath, 2, 0.12),
            gauge_emphasis(frame, 2),
            run_time=dur,
        )


class S06Reveal(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p1, tag, veil, mask, frame, fill, label, old_q, options = prediction_world()
        reveal_head = top_heading("Several feelings can fit", TEXT, x=HEAD_RIGHT_X, y=3.15, max_w=5.3)
        h = make_heart(p1, "p1")
        breath = make_lungs(p1, "p1")
        tension = make_shoulders(p1, "p1")
        palms = make_palms(p1, "p1")
        hub = p(1.65, -0.15)
        origin_bracket = ArcBetweenPoints(
            p(0.58, 0.42), p(0.58, -0.72), angle=-0.32,
            color=AROUSAL, stroke_width=4.6, stroke_opacity=0.90,
        ).set_z_index(4)
        origin_pt = origin_bracket.point_from_proportion(0.5)
        shared_stem = smooth_trace(
            [
                origin_pt,
                p(1.18, -0.15),
                hub,
            ],
            color=AROUSAL, width=5.0, opacity=0.90, cased=False,
        ).set_z_index(4)
        hub_dot = VGroup(
            Dot(hub, radius=0.20, color=AROUSAL, fill_opacity=0.30, stroke_width=0),
            Dot(hub, radius=0.10, color=AROUSAL, fill_opacity=0.96, stroke_width=0),
        ).set_z_index(6)
        fan = [
            smooth_trace(
                [
                    hub,
                    p(2.12, 0.55 * (1 - i) - 0.15),
                    options[i].box.get_left() + LEFT * 0.10,
                ],
                color=AROUSAL, width=4.4, opacity=0.90,
            ).set_z_index(5)
            for i in range(3)
        ]
        self.add(p1, veil, mask, frame, fill, label, old_q, options, h, breath, tension, palms)
        self.add_foreground_mobject(tag)

        self.at("now")
        self.play(swap(old_q, reveal_head, run_time=0.72), gauge_emphasis(frame, 1))

        self.at("a pounding heart", lead=0.20)
        self.play(FadeOut(VGroup(breath, tension, palms)), run_time=0.25)
        self.play(beats(h, 2, 1.24), gauge_emphasis(frame, 2), run_time=1.05)

        self.at("sign of fear", lead=0.15)
        self.play(
            Indicate(options[2].box, color=AROUSAL, scale_factor=1.07),
            Indicate(options[2].label, color=WHITE, scale_factor=1.07),
            beats(h, 1, 1.22),
            run_time=0.95,
        )

        self.at("yet bodily arousal")
        self.play(FadeIn(tension, scale=0.92), gauge_emphasis(frame, 1), run_time=0.65)

        self.at("general")
        self.play(
            beats(h, 2, 1.18),
            beats(tension, 2, 1.07),
            gauge_emphasis(frame, 1),
            run_time=1.35,
        )
        self.play(FadeOut(tension), run_time=0.35)

        self.at("the same fast pulse", lead=0.15)
        self.play(beats(h, 2, 1.24), gauge_emphasis(frame, 1), run_time=0.85)

        self.at("quick breathing", lead=0.25)
        self.play(FadeIn(breath, scale=0.88), beats(h, 1, 1.16), run_time=0.55)

        self.at("overlap", lead=0.10)
        self.play(
            Create(origin_bracket, run_time=0.35),
            draw_trace(shared_stem, run_time=0.45),
            GrowFromCenter(hub_dot, run_time=0.40),
            gauge_emphasis(frame, 1),
        )

        self.at("excitement", lead=0.25)
        self.play(
            draw_trace(fan[0], run_time=0.45),
            options[0].box.animate.set_stroke(width=7.2).set_fill(FEELING, opacity=0.20),
            run_time=0.65,
        )

        self.at("anger", lead=0.20)
        self.play(
            draw_trace(fan[1], run_time=0.38),
            options[1].box.animate.set_stroke(width=7.2).set_fill(FEELING, opacity=0.20),
            run_time=0.52,
        )

        self.at("and fear", lead=0.12)
        self.play(
            draw_trace(fan[2], run_time=0.42),
            options[2].box.animate.set_stroke(width=7.2).set_fill(FEELING, opacity=0.20),
            run_time=0.65,
        )

        self.at("body signals alone")
        self.play(gauge_emphasis(frame, 2), beats(h, 2, 1.16), breathe(breath, 1, 0.14), run_time=1.50)
        self.play(FadeOut(VGroup(origin_bracket, shared_stem, hub_dot, *fan, h, breath)), run_time=0.55)
        self.finish()


class S07AppraisalAndGuidingIdea(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p1, tag, veil, mask, frame, fill, label, _, options = prediction_world()
        for option in options:
            option.box.set_stroke(width=7.2).set_fill(FEELING, opacity=0.20)
        old_head = top_heading("Several feelings can fit", TEXT, x=HEAD_RIGHT_X, y=3.15, max_w=5.3)
        appraisal_head = top_heading("Appraisal", APPRAISAL, x=RIGHT_X, y=3.15)
        brain = make_brain_glow(p1, "p1")
        bc = brain[0].get_center()
        bw, bh = brain[0].width, brain[0].height
        head_top = px(p1, *L["p1"]["head_top"])
        face_right_x = px(p1, *L["p1"]["eye_left"])[0] + 0.65
        self.add(p1, veil, mask, frame, fill, label, old_head, options)
        self.add_foreground_mobject(tag)

        self.at("so how does your brain")
        self.play(FadeOut(VGroup(options, old_head, mask, veil)), run_time=0.85)

        self.at("it uses appraisal", lead=0.40)
        self.play(FadeIn(brain, scale=0.85), FadeIn(appraisal_head, shift=DOWN * 0.12), run_time=0.95)

        self.at("quick judgment")
        self.play(brain.animate.scale(1.10), rate_func=there_and_back, run_time=1.35)

        goals = appraisal_badge("Goals", y=1.25, box=(2.70, 0.86))
        safety = appraisal_badge("Safety", y=-0.15, box=(2.70, 0.86))
        self.at("for your goals", lead=0.40)
        self.play(FadeIn(goals, shift=LEFT * 0.14), run_time=0.55)

        self.at("or safety", lead=0.25)
        self.play(FadeIn(safety, shift=LEFT * 0.14), run_time=0.55)

        self.at("your brain blends")
        self.play(FadeOut(VGroup(goals, safety)), run_time=0.55)

        def make_stream(pts):
            guide = VMobject(stroke_color=APPRAISAL, stroke_width=3.2, stroke_opacity=0.78, fill_opacity=0)
            guide.set_points_smoothly(pts).set_z_index(6)
            d = pts[-1] - pts[-2]
            ang = np.arctan2(d[1], d[0])
            tip = Triangle(
                color=APPRAISAL, fill_color=APPRAISAL, fill_opacity=0.92, stroke_width=0,
            ).scale(0.09).rotate(ang - PI / 2).move_to(pts[-1]).set_z_index(7)
            flash = VMobject(stroke_color=TEXT, stroke_width=5.8, fill_opacity=0)
            flash.set_points_smoothly(pts).set_z_index(7)
            return guide, tip, flash

        # High-contrast matching 'senses' icon (stylized eye + incoming sensory waves).
        eye_fill = Ellipse(width=0.86, height=0.42, stroke_width=0,
                           fill_color=ICON_FILL, fill_opacity=0.96)
        eye_top = VMobject(stroke_color=ICON_STROKE, stroke_width=3.4, fill_opacity=0)
        eye_top.set_points_smoothly([p(-0.46, 0.0), p(-0.18, 0.24), p(0.18, 0.24), p(0.46, 0.0)])
        eye_bot = VMobject(stroke_color=ICON_STROKE, stroke_width=3.4, fill_opacity=0)
        eye_bot.set_points_smoothly([p(-0.46, 0.0), p(-0.18, -0.24), p(0.18, -0.24), p(0.46, 0.0)])
        iris = Circle(radius=0.14, stroke_color=ICON_STROKE, stroke_width=2.6,
                      fill_color=APPRAISAL, fill_opacity=0.55)
        pupil = Dot(ORIGIN, radius=0.055, color=TEXT, fill_opacity=0.96)
        wave_1 = Arc(radius=0.22, start_angle=-0.65, angle=1.30, arc_center=p(0.42, 0.0),
                     color=ICON_STROKE, stroke_width=2.6)
        wave_2 = Arc(radius=0.35, start_angle=-0.65, angle=1.30, arc_center=p(0.42, 0.0),
                     color=ICON_STROKE, stroke_width=2.2, stroke_opacity=0.85)
        senses_icon = VGroup(eye_fill, eye_top, eye_bot, iris, pupil, wave_1, wave_2).scale(0.84).move_to(p(4.85, 2.02))
        senses_lbl = T("senses", 28, ICON_STROKE, weight=SEMIBOLD).next_to(senses_icon, DOWN, buff=0.14)
        senses = VGroup(senses_icon, senses_lbl).set_z_index(8)
        senses_x = senses_icon.get_left()[0] - 0.14

        # Sensory rays route clear of the face and forehead into the upper edge of the brain.
        ray_guides = []
        ray_tips = []
        ray_flashes = []
        ray_specs = (
            (0.20, -0.04, -0.18, 0.10, 0.49),
            (0.00, -0.12, -0.26, 0.20, 0.46),
            (-0.20, -0.20, -0.34, 0.28, 0.41),
        )
        for dy_s, crown_off, right_off, ex_f, ey_f in ray_specs:
            pts = [
                p(senses_x, 2.02 + dy_s),
                p(2.35, 2.65 + dy_s * 0.60),
                np.array([face_right_x + 0.45, head_top[1] + right_off, 0.0]),
                np.array([bc[0] + 0.68 * bw, head_top[1] + crown_off, 0.0]),
                bc + np.array([ex_f * bw, ey_f * bh, 0.0]),
            ]
            guide, tip, flash = make_stream(pts)
            ray_guides.append(guide)
            ray_tips.append(tip)
            ray_flashes.append(flash)

        self.at("nerve messages from", lead=0.35)
        self.play(
            FadeIn(senses, scale=0.92),
            *(Create(g) for g in ray_guides),
            *(FadeIn(t) for t in ray_tips),
            run_time=0.50,
        )
        self.play(
            *(ShowPassingFlash(rf.copy(), time_width=0.55) for rf in ray_flashes),
            beats(brain, 1, 1.08),
            run_time=0.65,
        )

        # Brightened high-contrast 'thoughts' cloud icon.
        cloud = outline(
            (-0.52, -0.24),
            [
                ((-0.18, -0.32), (0.20, -0.32), (0.52, -0.24)),
                ((0.80, -0.18), (0.82, 0.20), (0.48, 0.24)),
                ((0.46, 0.54), (0.04, 0.58), (-0.08, 0.36)),
                ((-0.36, 0.54), (-0.70, 0.34), (-0.58, 0.10)),
                ((-0.82, 0.02), (-0.78, -0.26), (-0.52, -0.24)),
            ],
            ICON_STROKE, 3.6, ICON_FILL, 0.96,
        )
        cloud_detail_a = Line(p(-0.28, 0.08), p(0.28, 0.08), color=TEXT, stroke_width=2.4, stroke_opacity=0.82)
        cloud_detail_b = Line(p(-0.18, -0.08), p(0.18, -0.08), color=TEXT, stroke_width=2.2, stroke_opacity=0.68)
        thought_icon = VGroup(
            cloud, cloud_detail_a, cloud_detail_b,
            Circle(radius=0.11, color=ICON_STROKE, stroke_width=2.8,
                   fill_color=ICON_FILL, fill_opacity=0.96).move_to(p(-0.92, -0.18)),
            Circle(radius=0.07, color=ICON_STROKE, stroke_width=2.4,
                   fill_color=ICON_FILL, fill_opacity=0.96).move_to(p(-1.18, -0.10)),
        ).scale(0.80).move_to(p(4.85, 0.42))
        thought_lbl = T("thoughts", 28, ICON_STROKE, weight=SEMIBOLD).next_to(thought_icon[0], DOWN, buff=0.14)
        thought = VGroup(thought_icon, thought_lbl).set_z_index(8)
        thought_start = np.array([thought_icon.get_left()[0] - 0.14, thought_icon.get_center()[1], 0.0])
        # Route strictly right of the face and clear of the forehead into the brain's upper edge.
        thought_guide, thought_tip, thought_flash = make_stream([
            thought_start,
            p(2.45, 0.95),
            np.array([max(1.25, face_right_x + 1.05), 2.40, 0.0]),
            np.array([face_right_x + 0.35, head_top[1] - 0.16, 0.0]),
            np.array([bc[0] + 0.45 * bw, head_top[1] - 0.08, 0.0]),
            bc + np.array([0.02 * bw, 0.50 * bh, 0.0]),
        ])

        # Brightened high-contrast 'memories' photo-stack icon.
        back_card = RoundedRectangle(
            width=1.18, height=0.84, corner_radius=0.08,
            stroke_color=ICON_STROKE, stroke_width=2.8, fill_color="#1A3E46", fill_opacity=0.96,
        ).rotate(-0.16).shift(p(-0.18, 0.14))
        front_card = RoundedRectangle(
            width=1.18, height=0.84, corner_radius=0.08,
            stroke_color=ICON_STROKE, stroke_width=3.6, fill_color=ICON_FILL, fill_opacity=0.98,
        )
        photo_frame = Rectangle(
            width=0.92, height=0.52, stroke_color=TEXT, stroke_width=1.8,
            stroke_opacity=0.75, fill_opacity=0,
        ).shift(UP * 0.06)
        peaks = VMobject(stroke_color=TEXT, stroke_width=2.6, fill_opacity=0)
        peaks.set_points_as_corners([
            p(-0.38, -0.16), p(-0.14, 0.12), p(0.06, -0.06), p(0.24, 0.16), p(0.40, -0.16),
        ])
        sun = Dot(p(-0.26, 0.20), radius=0.06, color=WARM_SHEEN, fill_opacity=0.95)
        memory_icon = VGroup(
            back_card, front_card, photo_frame, peaks, sun,
        ).scale(0.82).move_to(p(4.85, -1.25))
        mem_lbl = T("memories", 28, ICON_STROKE, weight=SEMIBOLD).next_to(memory_icon, DOWN, buff=0.14)
        memory = VGroup(memory_icon, mem_lbl).set_z_index(8)
        mem_start = np.array([memory_icon.get_left()[0] - 0.14, memory_icon.get_center()[1] + 0.08, 0.0])
        # Route strictly right of the face and clear of the forehead into the brain's upper edge.
        mem_guide, mem_tip, mem_flash = make_stream([
            mem_start,
            p(2.65, -0.40),
            np.array([max(1.70, face_right_x + 1.50), 2.05, 0.0]),
            np.array([face_right_x + 0.55, head_top[1] - 0.24, 0.0]),
            np.array([bc[0] + 0.22 * bw, head_top[1] - 0.12, 0.0]),
            bc + np.array([-0.14 * bw, 0.48 * bh, 0.0]),
        ])

        self.at("internal thoughts", lead=0.35)
        self.play(
            FadeIn(thought, scale=0.90),
            Create(thought_guide),
            FadeIn(thought_tip),
            run_time=0.42,
        )
        self.play(
            ShowPassingFlash(thought_flash.copy(), time_width=0.55),
            beats(brain, 1, 1.08),
            run_time=0.52,
        )

        self.at("and memories", lead=0.20)
        self.play(
            FadeIn(memory, scale=0.90),
            Create(mem_guide),
            FadeIn(mem_tip),
            run_time=0.45,
        )
        self.play(
            *(ShowPassingFlash(rf.copy(), time_width=0.55) for rf in ray_flashes),
            ShowPassingFlash(thought_flash.copy(), time_width=0.55),
            ShowPassingFlash(mem_flash.copy(), time_width=0.55),
            beats(brain, 1, 1.12),
            run_time=0.85,
        )

        blend_group = VGroup(
            senses, *ray_guides, *ray_tips,
            thought, thought_guide, thought_tip,
            memory, mem_guide, mem_tip,
        )
        h = make_heart(p1, "p1")
        inner = feeling_badge("inner feeling", y=-0.35, x=4.60)
        orange, teal, glow, link = merge_routes(p1, inner)

        self.at("emotions combine bodily", lead=0.25)
        fill.suspend_updating()
        self.play(
            FadeOut(blend_group, run_time=0.45),
            FadeIn(h, run_time=0.35),
            draw_trace(orange, run_time=1.30),
            FadeOut(VGroup(frame, fill, label), run_time=0.75),
        )

        self.at("with how the brain")
        self.play(draw_trace(teal, run_time=1.10), beats(h, 1, 1.16))
        self.play(GrowFromCenter(glow), Create(link), FadeIn(inner, shift=RIGHT * 0.12), run_time=0.72)
        self.finish()


class S08SameArousalTwoAppraisals(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p1 = pose("p1")
        p4 = pose("p4")
        p5 = pose("p5")
        tag = tag_mark()
        h_p1 = make_heart(p1, "p1")
        brain = make_brain_glow(p1, "p1")
        appraisal_head = top_heading("Appraisal", APPRAISAL, x=RIGHT_X, y=3.15)
        inner = feeling_badge("inner feeling", y=-0.35, x=4.60)
        orange, teal, glow, link = merge_routes(p1, inner)
        level, frame, fill, label = arousal_gauge(0.36)
        self.add(p1, h_p1, brain, appraisal_head, orange, teal, glow, link, inner)
        self.add_foreground_mobject(tag)

        self.at("watch appraisal steer")
        self.play(FadeOut(VGroup(orange, teal, glow, link, inner, h_p1)), run_time=0.60)
        fill.suspend_updating()
        self.play(FadeIn(VGroup(frame, fill, label)), run_time=0.85)
        fill.resume_updating()

        sound_origin = px(p4, *L["p4"]["eye_right"]) + np.array([-2.05, -0.15, 0.0])
        sound = VGroup(*[
            Arc(radius=r, start_angle=-0.52, angle=1.04, arc_center=sound_origin,
                color=TEXT, stroke_width=4.4)
            for r in (0.28, 0.56, 0.88)
        ]).set_z_index(7)

        self.at("a sudden bang", lead=0.40)
        p4.set_z_index(-4)
        self.play(
            FadeIn(p4, run_time=0.18),
            Transform(brain, make_brain_glow(p4, "p4"), run_time=0.18),
            LaggedStart(*(Create(arc) for arc in sound), lag_ratio=0.35, run_time=0.70),
        )
        self.remove(p1)
        p4.set_z_index(-5)
        self.bring_to_back(p4)
        self.play(FadeOut(sound, shift=RIGHT * 0.9), run_time=0.40)

        h_p4 = make_heart(p4, "p4")
        tension_p4 = make_shoulders(p4, "p4")
        self.at("your heart jump", lead=0.35)
        self.play(FadeIn(h_p4), level.animate.set_value(0.86), run_time=0.45)
        self.play(beats(h_p4, 2, 1.24), run_time=0.60)

        self.at("muscles tense", lead=0.20)
        self.play(FadeIn(tension_p4, scale=0.92), run_time=0.32)
        self.play(beats(tension_p4, 2, 1.07), run_time=0.38)

        danger = appraisal_badge("real danger", y=0.85)
        rising = feeling_badge("fear can rise", y=-0.75)
        down_1 = Arrow(
            danger.box.get_bottom() + DOWN * 0.10,
            rising.box.get_top() + UP * 0.10,
            buff=0.0, color=FEELING, stroke_width=3.6, max_tip_length_to_length_ratio=0.30,
        ).set_z_index(8)
        branch_p4 = smooth_trace(
            [
                *brain_exit_pts(p4, "p4"),
                danger.box.get_left() + np.array([-1.05, 0.65, 0.0]),
                danger.box.get_left() + LEFT * 0.15,
            ],
            color=APPRAISAL, width=4.4, opacity=0.90,
        )

        self.at("judging that bang", lead=0.25)
        self.play(draw_trace(branch_p4, run_time=0.68))
        self.play(FadeIn(danger, shift=RIGHT * 0.10), run_time=0.45)

        self.at("can feed fear", lead=0.20)
        self.play(GrowArrow(down_1), run_time=0.38)
        self.play(FadeIn(rising, shift=DOWN * 0.10), run_time=0.65)

        safe = appraisal_badge("seems safe", y=0.65)
        easing = feeling_badge("fear can ease", y=-0.88)
        down_2 = Arrow(
            safe.box.get_bottom() + DOWN * 0.10,
            easing.box.get_top() + UP * 0.10,
            buff=0.0, color=FEELING, stroke_width=3.6, max_tip_length_to_length_ratio=0.30,
        ).set_z_index(8)
        branch_p5 = smooth_trace(
            [
                *brain_exit_pts(p5, "p5"),
                p(1.10, 2.25),
                safe.box.get_left() + np.array([-0.85, 0.40, 0.0]),
                safe.box.get_left() + LEFT * 0.15,
            ],
            color=APPRAISAL, width=4.4, opacity=0.90,
        )
        book = falling_book(p(RIGHT_X, 1.98))

        self.at("a dropped book", lead=0.30)
        p5.set_z_index(-4)
        self.play(
            FadeIn(p5, run_time=0.35),
            Transform(brain, make_brain_glow(p5, "p5"), run_time=0.35),
            Transform(h_p4, make_heart(p5, "p5"), run_time=0.35),
            FadeOut(VGroup(danger, rising, down_1, tension_p4, branch_p4), run_time=0.45),
        )
        self.remove(p4)
        p5.set_z_index(-5)
        self.bring_to_back(p5)
        self.play(
            FadeIn(book[0], run_time=0.25),
            FadeIn(book[1], shift=DOWN * 0.42, run_time=0.55),
            draw_trace(branch_p5, run_time=0.55),
            run_time=0.58,
        )
        self.play(FadeIn(safe, shift=RIGHT * 0.10), run_time=0.48)

        self.at("so fear can ease", lead=0.20)
        self.play(GrowArrow(down_2), run_time=0.36)
        self.play(FadeIn(easing, shift=DOWN * 0.10), level.animate.set_value(0.50), run_time=0.72)

        order_head = top_heading("Order can vary", TEXT, x=RIGHT_X, y=3.15)
        (body_1, arrow_1, appr_1), (appr_2, arrow_2, body_2) = order_rows()
        self.at("body changes and appraisal")
        p1.set_z_index(-4)
        self.play(
            FadeIn(p1, run_time=0.38),
            Transform(brain, make_brain_glow(p1, "p1"), run_time=0.38),
            FadeOut(VGroup(branch_p5, safe, easing, book, down_2, h_p4), run_time=0.45),
            swap(appraisal_head, order_head, run_time=0.48),
        )
        self.remove(p5)
        p1.set_z_index(-5)
        self.bring_to_back(p1)
        self.play(FadeIn(body_1, shift=UP * 0.08), gauge_emphasis(frame, 1), run_time=0.48)
        self.play(GrowArrow(arrow_1), FadeIn(appr_1, shift=RIGHT * 0.08), beats(brain, 1, 1.18), run_time=0.52)

        self.at("in different orders", lead=0.45)
        self.play(
            body_1.animate.set_opacity(0.42),
            arrow_1.animate.set_opacity(0.42),
            appr_1.animate.set_opacity(0.42),
            FadeIn(appr_2, shift=UP * 0.08),
            beats(brain, 1, 1.18),
            run_time=0.52,
        )
        self.play(GrowArrow(arrow_2), FadeIn(body_2, shift=RIGHT * 0.08), gauge_emphasis(frame, 1), run_time=0.55)
        self.play(
            body_1.animate.set_opacity(1.0),
            arrow_1.animate.set_opacity(1.0),
            appr_1.animate.set_opacity(1.0),
            run_time=0.35,
        )
        self.finish()


class S09WhatShapesAppraisal(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p1 = pose("p1")
        tag = tag_mark()
        brain = make_brain_glow(p1, "p1")
        order_head = top_heading("Order can vary", TEXT, x=RIGHT_X, y=3.15)
        appraisal_head = top_heading("Appraisal", APPRAISAL, x=RIGHT_X, y=3.15)
        r1, r2 = order_rows()
        row1, row2 = VGroup(*r1), VGroup(*r2)
        level, frame, fill, label = arousal_gauge(0.50)
        factors = [
            appraisal_badge(txt, y=y, box=(3.75, 0.86))
            for txt, y in (("past experience", 1.55), ("knowledge", 0.25), ("culture", -1.05))
        ]
        self.add(p1, frame, fill, label, brain, order_head, row1, row2)
        self.add_foreground_mobject(tag)

        self.at("not every brain judges")
        self.play(
            swap(order_head, appraisal_head, run_time=0.62),
            FadeOut(VGroup(row1, row2)),
            level.animate.set_value(0.28),
            frame.animate.set_stroke(opacity=0.42),
            label.animate.set_opacity(0.42),
            run_time=0.70,
        )
        self.play(beats(brain, 1, 1.10), run_time=0.85)

        for phrase, badge in zip(("past experience", "knowledge", "and culture"), factors):
            self.at(phrase, lead=0.40)
            self.play(FadeIn(badge, shift=LEFT * 0.12), run_time=0.42)

        self.at("all shape each appraisal", lead=0.10)
        exit_rev = list(reversed(brain_exit_pts(p1, "p1")))
        for badge in factors:
            start_pt = badge.box.get_left() + LEFT * 0.22
            arc_path = VMobject().set_points_smoothly([
                start_pt,
                np.array([1.20, max(start_pt[1] + 0.95, 2.05), 0.0]),
                *exit_rev,
            ])
            ring = VGroup(
                Circle(radius=0.18, color=APPRAISAL, stroke_width=3.2),
                Dot(ORIGIN, radius=0.07, color=TEXT, fill_opacity=0.90),
            ).move_to(start_pt).set_z_index(8)
            base_ring = ring.copy()
            self.add(ring)

            def _drift(m, a, _base=base_ring, _arc=arc_path):
                op = max(0.0, 1.0 - max(0.0, (a - 0.65) / 0.35))
                m.become(_base.copy().scale(max(0.22, 1.0 - 0.78 * a)).move_to(_arc.point_from_proportion(a)))
                m[0].set_stroke(opacity=op)
                m[1].set_fill(opacity=0.90 * op)

            self.play(UpdateFromAlphaFunc(ring, _drift), run_time=0.52)
            self.remove(ring)

        class_card = context_card("classroom", y=1.85)
        self.at("return to waiting")
        self.play(FadeOut(VGroup(*factors)), run_time=0.45)
        self.play(
            FadeIn(class_card, shift=UP * 0.12),
            frame.animate.set_stroke(opacity=1.0),
            label.animate.set_opacity(1.0),
            level.animate.set_value(0.58),
            run_time=0.75,
        )

        h = make_heart(p1, "p1")
        palms = make_palms(p1, "p1")
        self.at("that pounding heart", lead=0.35)
        self.play(FadeIn(h), level.animate.set_value(0.88), run_time=0.55)
        self.play(beats(h, 2, 1.22), gauge_emphasis(frame, 1), run_time=0.72)

        self.at("those damp palms", lead=0.30)
        self.play(LaggedStart(*(GrowFromCenter(d) for d in palms), lag_ratio=0.28), run_time=0.80)

        nerves = feeling_badge("nerves", y=0.15)
        excitement = feeling_badge("excitement", y=-1.20)
        branch_n, branch_e = appraisal_branches(p1, nerves, excitement)

        self.at("fit nerves", lead=0.25)
        self.play(draw_trace(branch_n, run_time=0.45), FadeIn(nerves, shift=RIGHT * 0.10), run_time=0.60)

        self.at("or excitement", lead=0.20)
        self.play(draw_trace(branch_e, run_time=0.48), FadeIn(excitement, shift=RIGHT * 0.10), run_time=0.65)

        self.at("your brain's judgment")
        self.play(
            Indicate(branch_n[-1], color=TEXT, scale_factor=1.0),
            Indicate(nerves.box, color=FEELING, scale_factor=1.03),
            run_time=0.52,
        )
        self.play(
            Indicate(branch_e[-1], color=TEXT, scale_factor=1.0),
            Indicate(excitement.box, color=FEELING, scale_factor=1.03),
            brain.animate.scale(1.08),
            rate_func=there_and_back,
            run_time=0.58,
        )
        self.finish()


class S10ReturnAndHandoff(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        p1 = pose("p1")
        p6 = pose("p6")
        tag = tag_mark()
        brain = make_brain_glow(p1, "p1")
        appraisal_head = top_heading("Appraisal", APPRAISAL, x=RIGHT_X, y=3.15)
        class_card = context_card("classroom", y=1.85)
        _, frame, fill, label = arousal_gauge(0.88)
        h = make_heart(p1, "p1")
        palms = make_palms(p1, "p1")
        nerves = feeling_badge("nerves", y=0.15)
        excitement = feeling_badge("excitement", y=-1.20)
        branch_n, branch_e = appraisal_branches(p1, nerves, excitement)
        self.add(p1, brain, appraisal_head, class_card, frame, fill, label,
                 h, palms, nerves, excitement, branch_n, branch_e)
        self.add_foreground_mobject(tag)

        heart_pt = px(p1, *L["p1"]["heart"])
        meet_pt = p(2.45, 0.55)
        orange_arc = smooth_trace(
            [heart_pt + np.array([0.16, 0.02, 0.0]), p(0.20, -0.58), p(1.45, -0.15), meet_pt],
            color=AROUSAL, width=6.0, opacity=0.94, cased=True,
        )
        teal_arc = smooth_trace(
            [
                *brain_exit_pts(p1, "p1"),
                p(1.45, 2.05),
                meet_pt,
            ],
            color=APPRAISAL, width=5.6, opacity=0.94,
        )
        meet_glow = VGroup(
            Dot(meet_pt, radius=0.52, color=FEELING, fill_opacity=0.28, stroke_width=0),
            Dot(meet_pt, radius=0.28, color=FEELING, fill_opacity=0.92, stroke_width=0),
            Dot(meet_pt, radius=0.11, color=WARM_SHEEN, fill_opacity=0.94, stroke_width=0),
        ).set_z_index(6)

        halo = make_whole_body_halo(p1, "p1")

        self.at("emotions pair body signals")
        fill.suspend_updating()
        self.play(
            FadeOut(VGroup(class_card, nerves, excitement, branch_n, branch_e,
                           appraisal_head, frame, fill, label)),
            run_time=0.50,
        )
        self.play(draw_trace(orange_arc, run_time=0.90))

        self.at("with your brain's appraisal")
        self.play(draw_trace(teal_arc, run_time=0.68))
        self.play(GrowFromCenter(meet_glow), run_time=0.32)
        self.play(beats(meet_glow, 1, 1.16), run_time=0.95)

        scope_note = top_heading("Everyday whole-body view", TEXT, x=HEAD_RIGHT_X, y=3.15, max_w=5.3, size=34)
        self.at("this whole body view")
        self.play(FadeOut(VGroup(orange_arc, teal_arc, meet_glow)), run_time=0.35)
        self.play(
            FadeIn(halo),
            FadeIn(scope_note, shift=DOWN * 0.10),
            run_time=0.65,
        )

        self.at("aside", lead=-0.25)
        self.play(FadeOut(VGroup(scope_note, halo)), run_time=0.65)

        brows_cue, eyes_cue, mouth_cue = make_p6_cues(p6)
        features = VGroup(brows_cue, eyes_cue, mouth_cue)

        def reveal_cue(cue, run_time=0.46):
            # Fade contour, dot, leader line, and label together so no stray cyan stub protrudes.
            return FadeIn(cue, run_time=run_time)

        self.at("outward expressions", lead=0.45)
        p1_face = px(p1, *L["p1"]["face_center"])
        p6_face = px(p6, *L["p6"]["face_center"])
        p1_head_h = np.linalg.norm(px(p1, *L["p1"]["chin"]) - px(p1, *L["p1"]["head_top"]))
        p6_head_h = np.linalg.norm(px(p6, *L["p6"]["chin"]) - px(p6, *L["p6"]["head_top"]))
        face_scale = p6_head_h / p1_head_h
        self.play(FadeOut(VGroup(h, palms, brain)), run_time=0.22)
        p6.set_z_index(-4)
        self.play(
            p1.animate(rate_func=smooth).scale(face_scale, about_point=p1_face).shift(p6_face - p1_face),
            FadeIn(p6, rate_func=squish_rate_func(smooth, 0.42, 1.0)),
            run_time=0.92,
        )
        self.remove(p1)
        p6.set_z_index(-5)
        self.bring_to_back(p6)
        self.play(reveal_cue(brows_cue, run_time=0.46))
        self.play(reveal_cue(eyes_cue, run_time=0.46))
        self.play(reveal_cue(mouth_cue, run_time=0.46))

        zoom_pivot = px(p6, *L["p6"]["face_center"])
        self.at("someone sees your face")
        self.play(
            p6.animate.scale(1.12, about_point=zoom_pivot),
            features.animate.scale(1.12, about_point=zoom_pivot),
            run_time=1.95,
            rate_func=smooth,
        )

        self.at("can one expression alone", lead=0.35)
        disc_c = p(4.55, 0.35)
        disc = VGroup(
            Circle(radius=1.12, stroke_width=0, fill_color=FEELING, fill_opacity=0.16).move_to(disc_c),
            Circle(radius=0.94, color=FEELING, stroke_width=4.0,
                   fill_color=INK, fill_opacity=0.88).move_to(disc_c),
        ).set_z_index(9)
        mark = T("?", 108, FEELING, font=TITLE_FONT).move_to(disc_c).set_z_index(10)
        self.play(GrowFromCenter(disc), GrowFromCenter(mark), run_time=0.85)
        self.finish()


class S11End(EndCard):
    LINE = "Emotions pair body signals with your brain's appraisal."
