# COLOUR MAP (consistent across s00 to s13; dark background BG = #0f1117):
#   ANTIBODY  (#F28C38, orange)  : antibodies / custom hooks (capture and detector Y-shapes)
#   TARGET    (#3FB8C0, teal)    : intended target molecule (two distinct notches: lower & upper)
#   ENZYME    (#4D8BFF, blue)    : enzyme badge ("dye maker"), unchanged by catalysis
#   DYE       (#D4A843, gold)    : dye dots, dyed liquid, active ladder rung & level label
#   OTHER     (#8B93A1, gray)    : nonmatching sample molecules
#   TEXT      (#E8EAF0, white)   : colorless chemical dots (outlined), well rim/floor, standard curve & dots
#   PASS_COL  (#83C167, green)   : expected control result tag
#   FAIL_COL  (#FC6255, red)     : failed control tag
#   LOOKALIKE (#E052A0, magenta) : look-alike molecule (same notches, different middle)
#
# ONE WORLD CARRIED ACROSS SCENES:
#   A schematic clear sample well (neutral pale TEXT outline, never gray) sitting on the stage.
#   The same well is zoomed into capture hooks, filled with Y-shaped sandwiches, read by a light beam,
#   plotted on the computed standard curve y = 2.0 * (1 - exp(-x / 12)), duplicated for controls,
#   tested against a look-alike molecule, and held alongside the full HopLadder at the close.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what computes it):
#   s00_g7_hook       : 24 varied gray shapes and 3 identical teal notched targets drift (fixed-seed RNG) inside the well; leader lines track all 3 targets; "?" chip pops on cue.
#   s02_g7_analogy    : Large orange Y-shaped antibody rises from well floor; one teal target locks onto one arm tip while two gray shapes drift past; soft gold glow blooms around the caught target ("color signal").
#   s03_hs_antibody   : Badge hops to High school; glow fades; zooms out to 5 floor antibodies catching 3 teal targets; translucent wave washes unbound gray molecules away.
#   s04_hs_sandwich   : Detector antibodies with blue badges descend onto the 3 caught targets (skipping empty ones); wash sweeps unbound detectors; white dots become gold dye dots; mini pair compares few vs many sandwiches with identical stopwatches.
#   s05_hs_uses       : Gold well shrinks left ("immunoassays"); arrow connects right to test-tube rack beside a gold micro-well labeled "hormones in blood".
#   s06_col_curve     : Badge hops to College; light beam dims through cutout well while absorbance bar rises; 5 cylindrical wells (0, 10, 20, 40, 60 ng/mL) fill with computed gold optical depth; dots lift onto computed standard curve y = 2*(1-exp(-x/12)); 40 and 60 pulse together.
#   s07_col_predict   : Sample A (undiluted) and deep-gold Sample B wells; 4 cups (1 B + 3 clear) pour into a 1/4-strength well that lightens; dashed guide hits curve at x=10; question card appears.
#   s09_col_answer    : Question card clears; Sample A reads 10 ng/mL; math builds beside B (10 x 4 = 40 ng/mL); curve dot stays at 10 (no point plotted at 40).
#   s10_grad_controls : Two control wells play in sequence: blank (stray detector causes unwanted gold dye -> failed) then known target (substrate dots fail to convert -> stays pale -> failed).
#   s11_grad_limits   : Centered blood-sample well with teal sandwiches; magenta look-alike docks into open capture + detector sandwich and adds gold dye; look-alike sandwich pulses once.
#   s13_close         : Corner badge grows into full HopLadder (here=3) while well shows magnified sandwich generating gold dye; 4 rung lines fill on cue.

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder, fit_width

# ------------------------------------------------------------------ Film palette
ANTIBODY = "#F28C38"   # orange
TARGET = TEAL          # #3FB8C0 teal
ENZYME = "#4D8BFF"     # blue (distinct from teal)
DYE = GOLD             # #D4A843 gold
OTHER = GREY           # #8B93A1 gray
PASS_COL = GREEN       # #83C167 green
FAIL_COL = RED         # #FC6255 red
LOOKALIKE = "#E052A0"  # magenta

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Shared curve math
def std_curve(x):
    return 2.0 * (1.0 - np.exp(-x / 12.0))


STD_XS = [0, 10, 20, 40, 60]
CURVE_BOX = (-0.35, 5.75, -1.65, 2.25)


def make_std_plot():
    """Computed schematic standard curve shared across s06, s07, s08, s09."""
    p = Plot(
        box=CURVE_BOX,
        xr=(0, 66),
        yr=(0, 2.28),
        xticks=[(10, "10")],
        yticks=[],
        xlabel="Concentration (ng/mL)",
        ylabel="Absorbance",
        color=TEXT,
        size=24,
        label_size=26,
        stroke=3,
    )
    # Add unnumbered minor ticks along x and y for honesty
    for x in (0, 20, 40, 60):
        pt = p.pt(x, 0)
        p.ticks.add(Line(pt, pt + DOWN * 0.09, color=TEXT, stroke_width=2.5))
    for y in (0.5, 1.0, 1.5, 2.0):
        pt = p.pt(0, y)
        p.ticks.add(Line(pt, pt + LEFT * 0.09, color=TEXT, stroke_width=2.5))
    curve = p.curve(std_curve, x0=0, x1=64, color=TEXT, width=5)
    dots = VGroup(*[
        Dot(p.pt(x, std_curve(x)), radius=0.09, color=TEXT, stroke_color=BG, stroke_width=1.5)
        for x in STD_XS
    ])
    return p, curve, dots


# ------------------------------------------------------------------ Level badge (s00..s13)
def level_badge(level_idx):
    """Mini hop ladder inside x in [-6.3, -3.6], y in [1.7, 3.5].
    Four rungs, simplest (Grade 7 = 0) at the bottom. Hex stands on current rung."""
    lx = -5.92
    half = 0.22
    y_bot = 1.92
    spacing = 0.36
    rung_ys = [y_bot + i * spacing for i in range(4)]
    rails = VGroup(
        Line([lx - half, y_bot - 0.14, 0], [lx - half, rung_ys[3] + 0.32, 0], color=TEXT, stroke_width=3),
        Line([lx + half, y_bot - 0.14, 0], [lx + half, rung_ys[3] + 0.32, 0], color=TEXT, stroke_width=3),
    )
    rungs = VGroup(*[
        Line([lx - half, ry, 0], [lx + half, ry, 0], color=TEXT, stroke_width=3.5)
        for ry in rung_ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold_rung = Line(
        [lx - half * 0.85, rung_ys[level_idx], 0],
        [lx + half * 0.85, rung_ys[level_idx], 0],
        color=DYE,
        stroke_width=5,
    )
    gold_rung.layout_ok = True
    hx = hex_mascot(0.42)
    hx.layout_ok = True
    hx.move_to([lx, rung_ys[level_idx] + hx.height / 2 + 0.03, 0])

    lab = T(LEVEL_NAMES[level_idx], size=32, color=DYE, weight=BOLD)
    if lab.width > 1.85:
        lab.scale(1.85 / lab.width)
    lab.move_to([lx + half + 0.22, 2.52, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_rung, hx, lab)
    g.lx = lx
    g.half = half
    g.rung_ys = rung_ys
    g.gold_rung = gold_rung
    g.hex = hx
    g.label = lab
    g.level_idx = level_idx
    return g


def badge_hop(scene, badge, new_idx, run_time=0.6):
    """Hex hops up one rung with a short arc; gold moves up; level name swaps; gentle scale bump."""
    badge.level_idx = new_idx
    ry = badge.rung_ys[new_idx]
    target_hex = np.array([badge.lx, ry + badge.hex.height / 2 + 0.03, 0])
    new_lab = T(LEVEL_NAMES[new_idx], size=32, color=DYE, weight=BOLD)
    if new_lab.width > 1.85:
        new_lab.scale(1.85 / new_lab.width)
    new_lab.move_to([badge.lx + badge.half + 0.22, 2.52, 0], aligned_edge=LEFT)

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold_rung.animate.move_to([badge.lx, ry, 0]),
        FadeOut(badge.label, run_time=run_time * 0.4),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(badge.label)
    badge.label = new_lab
    badge.add(new_lab)
    scene.play(FadeIn(new_lab), run_time=0.25, rate_func=smooth)
    scene.play(badge.hex.animate.shift(DOWN * 0.04), run_time=0.22, rate_func=there_and_back)


# ------------------------------------------------------------------ Schematic parts
def make_well(width=8.4, height=4.1, center=(0.4, -0.45, 0), dye_opacity=0.0, fill_level=0.82):
    """Open-top schematic well with neutral pale outline (TEXT, never GREY) and tinted liquid."""
    cx, cy, _ = center
    x0, x1 = cx - width / 2, cx + width / 2
    y0, y1 = cy - height / 2, cy + height / 2
    liq_h = height * fill_level
    liquid = Rectangle(
        width=width - 0.08,
        height=liq_h,
        fill_color=DYE if dye_opacity > 0 else TEXT,
        fill_opacity=dye_opacity if dye_opacity > 0 else 0.05,
        stroke_width=0,
    ).move_to([cx, y0 + liq_h / 2 + 0.04, 0])
    rim = VMobject(stroke_color=TEXT, stroke_width=4.5, fill_opacity=0)
    rim.set_points_as_corners([
        [x0, y1, 0], [x0, y0, 0], [x1, y0, 0], [x1, y1, 0],
    ])
    rim.set_cap_style(CapStyleType.ROUND)
    g = VGroup(liquid, rim)
    g.liquid = liquid
    g.rim = rim
    g.cx, g.cy = cx, cy
    g.x0, g.x1, g.y0, g.y1 = x0, x1, y0, y1
    g.w, g.h = width, height
    return g


def make_target(scale=1.0, color=TARGET, lookalike=False):
    """Schematic target with two distinct sites:
    - Lower notch: triangular V-notch facing down (matches capture antibody tip)
    - Upper notch: rectangular U-slot facing up (matches detector antibody tip)
    Look-alike keeps the same lower & upper notches but has a pinched diamond middle."""
    if not lookalike:
        pts = [
            [-0.42, 0.28, 0], [-0.17, 0.28, 0], [-0.17, 0.12, 0],
            [0.17, 0.12, 0], [0.17, 0.28, 0], [0.42, 0.28, 0],
            [0.42, -0.26, 0], [0.18, -0.26, 0], [0.0, -0.06, 0],
            [-0.18, -0.26, 0], [-0.42, -0.26, 0],
        ]
    else:
        pts = [
            [-0.42, 0.28, 0], [-0.17, 0.28, 0], [-0.17, 0.12, 0],
            [0.17, 0.12, 0], [0.17, 0.28, 0], [0.42, 0.28, 0],
            [0.24, 0.01, 0],
            [0.42, -0.26, 0], [0.18, -0.26, 0], [0.0, -0.06, 0],
            [-0.18, -0.26, 0], [-0.42, -0.26, 0],
            [-0.24, 0.01, 0],
        ]
    m = Polygon(*pts, fill_color=color, fill_opacity=0.92, stroke_color=TEXT, stroke_width=2.0)
    m.scale(scale)
    return m


def make_hook(scale=1.0, color=ANTIBODY, flipped=False, with_enzyme=False):
    """Simple notched custom hook for Grade 7 analogy (morphs into Y-antibody in s03)."""
    stem = Line([0, -0.45, 0], [0, 0.02, 0], color=color, stroke_width=7 * scale)
    cup = VMobject(stroke_color=color, stroke_width=7 * scale, fill_opacity=0)
    cup.set_points_as_corners([
        [-0.26, 0.24, 0], [0.0, 0.02, 0], [0.26, 0.24, 0],
    ])
    g = VGroup(stem, cup)
    for m in g:
        m.set_cap_style(CapStyleType.ROUND)
        m.joint_type = LineJointType.ROUND
    g.scale(scale)
    if flipped:
        g.rotate(PI)
    if with_enzyme:
        enz = make_enzyme_badge(scale=scale * 0.78)
        if flipped:
            enz.move_to(g.get_top() + UP * 0.12 * scale)
        else:
            enz.move_to(g.get_bottom() + DOWN * 0.12 * scale)
        g.add(enz)
        g.enzyme = enz
    return g


def make_antibody(scale=1.0, color=ANTIBODY, detector=False, with_enzyme=False):
    """Schematic Y-shaped antibody (NO molecular structure).
    Capture (detector=False): arms point UP with pointed tip pads for lower V-notch.
    Detector (detector=True): arms point DOWN with square tip pads for upper U-slot."""
    sw = max(4.0, 7.5 * scale)
    stem = Line([0, -0.58, 0], [0, -0.02, 0], color=color, stroke_width=sw)
    l_arm = Line([0, -0.02, 0], [-0.36, 0.34, 0], color=color, stroke_width=sw)
    r_arm = Line([0, -0.02, 0], [0.36, 0.34, 0], color=color, stroke_width=sw)
    for ln in (stem, l_arm, r_arm):
        ln.set_cap_style(CapStyleType.ROUND)
    if not detector:
        l_tip = Polygon([-0.42, 0.28, 0], [-0.28, 0.42, 0], [-0.22, 0.26, 0],
                        fill_color=color, fill_opacity=1.0, stroke_width=0)
        r_tip = Polygon([0.42, 0.28, 0], [0.28, 0.42, 0], [0.22, 0.26, 0],
                        fill_color=color, fill_opacity=1.0, stroke_width=0)
    else:
        l_tip = Rectangle(width=0.22, height=0.14, fill_color=color, fill_opacity=1.0, stroke_width=0).move_to([-0.36, 0.36, 0])
        r_tip = Rectangle(width=0.22, height=0.14, fill_color=color, fill_opacity=1.0, stroke_width=0).move_to([0.36, 0.36, 0])
    g = VGroup(stem, l_arm, r_arm, l_tip, r_tip)
    g.scale(scale)
    if detector:
        g.rotate(PI)
    if with_enzyme:
        enz = make_enzyme_badge(scale=scale * 0.85)
        enz.move_to(g.get_top() + UP * 0.08 * scale)
        g.add(enz)
        g.enzyme = enz
    return g


def make_enzyme_badge(scale=1.0):
    """Distinct BLUE enzyme badge ('dye maker')."""
    b = Circle(radius=0.21 * scale, fill_color=ENZYME, fill_opacity=1.0, stroke_color=TEXT, stroke_width=2.0)
    # Small inner arc motif (not a molecule, just a badge mark)
    mark = Text("E", font=FONT, font_size=max(22, int(24 * scale)), color=TEXT, weight=BOLD).move_to(b)
    if mark.width > b.width * 0.65:
        mark.scale((b.width * 0.65) / mark.width)
    mark.layout_ok = True
    return VGroup(b, mark)


def make_other_shape(kind, scale=1.0):
    """Varied non-target sample molecules in GRAY (avoid hexagon so it doesn't resemble Hex)."""
    r = 0.2 * scale
    if kind == 0:
        m = Circle(radius=r * 0.9)
    elif kind == 1:
        m = Triangle().scale(r * 1.15)
    elif kind == 2:
        m = RoundedRectangle(width=r * 2.2, height=r * 1.1, corner_radius=r * 0.4)
    elif kind == 3:
        m = Polygon([0, r * 1.15, 0], [r, 0, 0], [0, -r * 1.15, 0], [-r, 0, 0])
    else:
        m = Square(side_length=r * 1.5).rotate(0.25)
    m.set_fill(OTHER, opacity=0.72).set_stroke(OTHER, width=1.5)
    return m


def make_substrate_dot(radius=0.085):
    """White outlined dot for the colorless chemical."""
    return Circle(radius=radius, fill_color=BG, fill_opacity=0.25, stroke_color=TEXT, stroke_width=2.5)


def make_dye_dot(radius=0.085):
    """Solid GOLD dye dot."""
    return Dot(radius=radius, color=DYE)


def make_stopwatch(scale=1.0, color=TEXT):
    """Small simple stopwatch icon (no numbers)."""
    ring = Circle(radius=0.24 * scale, stroke_color=color, stroke_width=2.8, fill_color=BG, fill_opacity=0.6)
    knob = Line(ring.get_top(), ring.get_top() + UP * 0.09 * scale, stroke_color=color, stroke_width=3.5)
    hand1 = Line(ring.get_center(), ring.get_center() + UP * 0.16 * scale, stroke_color=DYE, stroke_width=2.5)
    hand2 = Line(ring.get_center(), ring.get_center() + RIGHT * 0.11 * scale, stroke_color=color, stroke_width=2.5)
    return VGroup(ring, knob, hand1, hand2)


def make_wash_wave(well, x_start=None):
    """Translucent vertical wash wave band that sweeps left-to-right across a well."""
    if x_start is None:
        x_start = well.x0 + 0.35
    band = Rectangle(
        width=0.95,
        height=well.h * 0.88,
        fill_color=BLUE,
        fill_opacity=0.24,
        stroke_color=TEXT,
        stroke_width=2.0,
    ).move_to([x_start, well.y0 + well.h * 0.44 + 0.04, 0])
    wave_line = FunctionGraph(
        lambda y: 0.09 * np.sin(y * 5.0),
        x_range=[-well.h * 0.42, well.h * 0.42],
        color=TEXT,
        stroke_width=2.5,
    ).rotate(PI / 2).move_to(band.get_right())
    g = VGroup(band, wave_line)
    g.layout_ok = True
    return g


def add_drift_updater(mob, vel, bounds):
    """Deterministic drift inside well bounds (x0, x1, y0, y1) with gentle wall bounce."""
    x0, x1, y0, y1 = bounds
    vx, vy = float(vel[0]), float(vel[1])

    def _u(m, dt, state=[vx, vy]):
        m.shift([state[0] * dt, state[1] * dt, 0])
        c = m.get_center()
        if c[0] < x0 and state[0] < 0:
            state[0] = -state[0]
        elif c[0] > x1 and state[0] > 0:
            state[0] = -state[0]
        if c[1] < y0 and state[1] < 0:
            state[1] = -state[1]
        elif c[1] > y1 and state[1] > 0:
            state[1] = -state[1]

    mob.add_updater(_u)
    return mob


def make_enzyme_reaction_dots(scene, enzyme_centers, n_per_enzyme=3, run_time=1.8, seed=11,
                              convert_to_gold=True, well=None, final_dye_opacity=0.26):
    """White outlined substrate dots arrive at enzyme badges and convert to GOLD dye dots (or stay white)."""
    rng = np.random.default_rng(seed)
    anims = []
    subs = VGroup()
    dyes = VGroup()
    for ec in enzyme_centers:
        for j in range(n_per_enzyme):
            ang = rng.uniform(0.35, PI - 0.35)
            start = ec + np.array([np.cos(ang) * 1.15, np.sin(ang) * 0.95 + 0.35, 0])
            hit = ec + np.array([rng.uniform(-0.16, 0.16), rng.uniform(-0.12, 0.18), 0])
            out_ang = rng.uniform(-0.3, PI + 0.3)
            end = ec + np.array([np.cos(out_ang) * rng.uniform(0.65, 1.35),
                                 np.sin(out_ang) * rng.uniform(0.45, 0.95), 0])
            if well is not None:
                start[0] = np.clip(start[0], well.x0 + 0.25, well.x1 - 0.25)
                start[1] = np.clip(start[1], well.y0 + 0.35, well.y1 - 0.25)
                end[0] = np.clip(end[0], well.x0 + 0.25, well.x1 - 0.25)
                end[1] = np.clip(end[1], well.y0 + 0.35, well.y1 - 0.35)
            sd = make_substrate_dot(0.08).move_to(start)
            subs.add(sd)
            if convert_to_gold:
                dd = make_dye_dot(0.09).move_to(hit)
                dyes.add(dd)
                seq = Succession(
                    sd.animate(run_time=run_time * 0.32).move_to(hit),
                    ReplacementTransform(sd, dd, run_time=run_time * 0.16),
                    dd.animate(run_time=run_time * 0.42).move_to(end),
                )
            else:
                seq = Succession(
                    sd.animate(run_time=run_time * 0.38).move_to(hit),
                    sd.animate(run_time=run_time * 0.50).move_to(end),
                )
            anims.append(seq)
    if well is not None and convert_to_gold and final_dye_opacity > 0:
        anims.append(well.liquid.animate(run_time=run_time).set_fill(DYE, opacity=final_dye_opacity))
    scene.play(LaggedStart(*anims, lag_ratio=0.07), run_time=run_time + 0.2)
    return subs, dyes


def build_sandwich_row(well, xs, scale=0.88, with_targets=(True, True, True, False), with_detectors=False,
                       with_enzymes=False):
    """Build capture antibodies anchored on well floor, optional targets and detector antibodies.
    Only ONE arm tip (the right arm) of each capture antibody engages the target's lower notch,
    and only ONE arm tip (the right downward arm) of each detector antibody engages the upper notch;
    both left arms remain free."""
    caps = VGroup()
    targs = VGroup()
    dets = VGroup()
    floor_y = well.y0 + 0.04
    tip_dx = 0.36 * scale
    t_scale = scale * 0.72
    for i, x in enumerate(xs):
        cap = make_antibody(scale=scale, detector=False)
        cap.move_to([x, floor_y + cap.height / 2, 0])
        caps.add(cap)
        if i < len(with_targets) and with_targets[i]:
            tg = make_target(scale=t_scale)
            tg_x = x + tip_dx
            tg_y = cap.get_top()[1] + (tg.get_y() - (tg.get_bottom()[1] + 0.14 * t_scale))
            tg.move_to([tg_x, tg_y, 0])
            targs.add(tg)
            if with_detectors:
                det = make_antibody(scale=scale, detector=True, with_enzyme=with_enzymes)
                det_y = det.get_y() + ((tg.get_top()[1] - 0.12 * t_scale) - det.get_bottom()[1])
                det.move_to([x, det_y, 0])
                dets.add(det)
    return caps, targs, dets


def build_mini_well(n_sandwiches=2, dye_opacity=0.14, center=(0, 0, 0), w=2.3, h=1.85):
    well = make_well(width=w, height=h, center=center, dye_opacity=dye_opacity, fill_level=0.84)
    xs = np.linspace(well.x0 + 0.42, well.x1 - 0.42, max(n_sandwiches, 2))
    caps, targs, dets = VGroup(), VGroup(), VGroup()
    sc = 0.45
    tip_dx = 0.36 * sc
    t_sc = sc * 0.72
    for i in range(n_sandwiches):
        x = xs[i] if n_sandwiches > 1 else well.cx
        c = make_antibody(scale=sc, detector=False)
        c.move_to([x, well.y0 + 0.04 + c.height / 2, 0])
        t = make_target(scale=t_sc)
        t_y = c.get_top()[1] + (t.get_y() - (t.get_bottom()[1] + 0.14 * t_sc))
        t.move_to([x + tip_dx, t_y, 0])
        d = make_antibody(scale=sc, detector=True, with_enzyme=True)
        d_y = d.get_y() + ((t.get_top()[1] - 0.12 * t_sc) - d.get_bottom()[1])
        d.move_to([x, d_y, 0])
        caps.add(c)
        targs.add(t)
        dets.add(d)
    watch = make_stopwatch(scale=0.72).move_to([well.x1 - 0.32, well.y1 + 0.22, 0])
    return VGroup(well, caps, targs, dets, watch)


# ================================================================== SCENES
class S00G7Hook(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(7)
        badge = level_badge(0)
        well = make_well(width=8.8, height=4.4, center=(0.5, -0.45, 0), dye_opacity=0.0)
        well_label = T("blood sample", size=28, color=TEXT).move_to([well.cx, well.y1 + 0.34, 0])
        tag = scope_tag("schematic")

        bounds = (well.x0 + 0.45, well.x1 - 0.45, well.y0 + 0.45, well.y1 - 0.95)
        others = VGroup()
        for i in range(24):
            sh = make_other_shape(int(rng.integers(0, 5)), scale=float(rng.uniform(0.72, 1.05)))
            sh.move_to([rng.uniform(bounds[0], bounds[1]), rng.uniform(bounds[2], bounds[3]), 0])
            vel = rng.uniform(-0.45, 0.45, size=2)
            if np.linalg.norm(vel) < 0.18:
                vel = np.array([0.28, 0.16])
            add_drift_updater(sh, vel, bounds)
            others.add(sh)

        # Three identical teal targets
        t_pos = [
            [well.cx - 2.1, well.cy + 0.25, 0],
            [well.cx + 0.3, well.cy - 0.55, 0],
            [well.cx + 2.2, well.cy + 0.15, 0],
        ]
        targets = VGroup()
        t_vels = [(0.22, 0.12), (-0.18, 0.16), (-0.20, -0.14)]
        for p, v in zip(t_pos, t_vels):
            tg = make_target(scale=0.92)
            tg.move_to(p)
            add_drift_updater(tg, v, bounds)
            targets.add(tg)

        target_tag = T("target", size=28, color=TARGET, weight=BOLD).move_to([well.cx + 0.25, well.y0 + 0.48, 0])
        # Actually place target tag cleanly at top inside the well to avoid bottom edge
        target_tag.move_to([well.cx - 0.2, well.y1 - 0.55, 0])
        target_tag.layout_ok = True

        leaders = always_redraw(lambda: VGroup(*[
            Line(target_tag.get_bottom(), tg.get_top() + UP * 0.03, color=TARGET, stroke_width=2.2, stroke_opacity=0.85)
            for tg in targets
        ]))
        leaders.layout_ok = True

        self.play(FadeIn(badge), FadeIn(well), FadeIn(well_label), FadeIn(tag), run_time=0.6)
        self.play(FadeIn(others), FadeIn(targets), FadeIn(target_tag), FadeIn(leaders), run_time=0.7)

        self.at("measure just one kind")
        qchip = chip("?", color=DYE, size=40, pad=0.22, fill_opacity=0.22)
        qchip.move_to([well.x1 - 0.95, well.y1 - 0.62, 0])
        self.play(FadeIn(qchip, scale=0.8), run_time=0.5)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "ELISA and Immunoassays, From Custom Hook to Controls"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        well = make_well(width=8.6, height=4.45, center=(0.45, -0.78, 0), dye_opacity=0.0)
        tag = T("schematic", size=22, color=TEXT).move_to([-5.55, -3.28, 0])
        self.add(badge, well, tag)

        # Two smaller GRAY non-matching molecules that will drift past the left arm without docking
        g1 = make_other_shape(2, scale=0.82).move_to([well.x0 + 1.0, well.y1 - 0.95, 0])
        g2 = make_other_shape(3, scale=0.78).move_to([well.x0 + 0.7, well.cy + 0.15, 0])

        self.at("they use an")
        hdr = T("ELISA", size=40, color=DYE, weight=BOLD).move_to([0.45, 2.75, 0])
        self.play(FadeIn(hdr, shift=UP * 0.08), run_time=0.55)

        self.at("one y")
        ab_scale = 2.65
        ab = make_antibody(scale=ab_scale, detector=False)
        ab_end = np.array([well.cx - 0.35, well.y0 + 0.04 + ab.height / 2, 0])
        ab.move_to(ab_end)
        ab_lab = T("antibody", size=30, color=ANTIBODY, weight=BOLD).move_to([ab_end[0] - 1.95, ab_end[1] - 0.45, 0])
        self.play(
            FadeIn(ab, shift=UP * 0.28),
            FadeIn(ab_lab, shift=UP * 0.08),
            run_time=1.05,
        )

        self.at("gripping one matching target")
        tg = make_target(scale=1.58)
        # Right arm tip of the Y-shaped antibody
        r_tip_x = ab_end[0] + 0.32 * ab_scale
        r_tip_y = ab_end[1] + 0.38 * ab_scale
        tg_start = np.array([r_tip_x + 0.9, well.y1 + 0.25, 0])
        tg_dock = np.array([r_tip_x, r_tip_y + tg.height * 0.14, 0])
        tg.move_to(tg_start)
        self.play(FadeIn(tg), FadeIn(g1), FadeIn(g2), run_time=0.35)
        self.play(
            tg.animate.move_to(tg_dock),
            g1.animate.move_to([well.cx + 1.5, well.y1 - 0.65, 0]),
            g2.animate.move_to([well.cx - 2.35, well.cy - 0.25, 0]),
            run_time=1.15,
        )
        self.play(tg.animate.scale(1.07), run_time=0.22, rate_func=there_and_back)

        self.at("a later color step")
        # No gold glow and no 'color signal' label: keep liquid clear and target un-glowing
        later_note = T("color step comes later", size=22, color=TEXT).set_opacity(0.68)
        later_note.move_to([well.x1 - 1.95, well.y0 + 0.55, 0])
        self.play(
            FadeIn(later_note, shift=UP * 0.06),
            g1.animate.set_opacity(0.40).shift(RIGHT * 1.15),
            g2.animate.set_opacity(0.40).shift(LEFT * 0.95 + DOWN * 0.25),
            run_time=1.05,
        )
        self.finish()


class S03HsAntibody(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(31)
        badge = level_badge(0)  # Start on Grade 7 so hop is visible
        well = make_well(width=8.6, height=4.45, center=(0.45, -0.78, 0), dye_opacity=0.0)
        tag = T("schematic", size=22, color=TEXT).move_to([-5.55, -3.28, 0])

        # Match exact final frame of s02: large ORANGE Y-antibody gripping TEAL target in clear liquid (NO gold glow)
        ab_scale = 2.65
        ab_zoom = make_antibody(scale=ab_scale, detector=False)
        ab_end = np.array([well.cx - 0.35, well.y0 + 0.04 + ab_zoom.height / 2, 0])
        ab_zoom.move_to(ab_end)
        ab_lab = T("antibody", size=30, color=ANTIBODY, weight=BOLD).move_to([ab_end[0] - 1.95, ab_end[1] - 0.45, 0])

        tg_zoom = make_target(scale=1.58)
        r_tip_x = ab_end[0] + 0.32 * ab_scale
        r_tip_y = ab_end[1] + 0.38 * ab_scale
        tg_dock = np.array([r_tip_x, r_tip_y + tg_zoom.height * 0.14, 0])
        tg_zoom.move_to(tg_dock)

        self.add(badge, well, tag, ab_zoom, tg_zoom, ab_lab)

        # Hop to High school right as scene opens
        badge_hop(self, badge, 1, run_time=0.6)

        self.at("antibodies coat")
        # Pull back smoothly to reveal horizontal row of FIVE ORANGE Y-shaped antibodies anchored along the floor
        xs = np.linspace(well.x0 + 1.05, well.x1 - 1.05, 5)
        sc = 0.88
        tip_dx = 0.36 * sc
        t_sc = sc * 0.72
        caps, _, _ = build_sandwich_row(well, xs, scale=sc, with_targets=(False,) * 5)
        # Keep the captured TEAL target on the RIGHT arm tip only of antibody index 0 (left arm free)
        kept_tg = make_target(scale=t_sc)
        kept_y = caps[0].get_top()[1] + (kept_tg.get_y() - (kept_tg.get_bottom()[1] + 0.14 * t_sc))
        kept_tg.move_to([xs[0] + tip_dx, kept_y, 0])

        self.play(
            FadeOut(ab_lab),
            ReplacementTransform(ab_zoom, caps[0]),
            ReplacementTransform(tg_zoom, kept_tg),
            LaggedStart(*[FadeIn(caps[i], shift=DOWN * 0.15) for i in range(1, 5)], lag_ratio=0.12),
            run_time=1.2,
        )

        self.at("each arm tip binds")
        # Two more TEAL targets drop onto the RIGHT arm tip of antibodies 2 and 3 (left arms free; 1 and 4 empty)
        new_targs = VGroup()
        dock_pts = []
        for idx in (2, 3):
            tg = make_target(scale=t_sc)
            tg.move_to([xs[idx] + tip_dx, well.y1 - 0.15, 0])
            new_targs.add(tg)
            dy = caps[idx].get_top()[1] + (tg.get_y() - (tg.get_bottom()[1] + 0.14 * t_sc))
            dock_pts.append([xs[idx] + tip_dx, dy, 0])

        bounds = (well.x0 + 0.55, well.x1 - 0.55, well.cy + 0.15, well.y1 - 0.45)
        passers = VGroup()
        for i in range(6):
            sh = make_other_shape(i % 5, scale=0.80)
            sh.move_to([rng.uniform(well.x0 + 0.7, well.cx + 1.2), rng.uniform(well.cy + 0.35, well.y1 - 0.5), 0])
            add_drift_updater(sh, (float(rng.uniform(0.35, 0.65)), float(rng.uniform(-0.16, 0.16))), bounds)
            passers.add(sh)

        self.play(FadeIn(new_targs), FadeIn(passers), run_time=0.45)
        self.play(
            new_targs[0].animate.move_to(dock_pts[0]),
            new_targs[1].animate.move_to(dock_pts[1]),
            run_time=1.05,
        )

        self.at("a rinse washes unbound")
        for p in passers:
            p.clear_updaters()
        wave = make_wash_wave(well)
        self.play(FadeIn(wave), run_time=0.2)
        self.play(
            wave.animate.move_to([well.x1 - 0.35, wave.get_y(), 0]),
            passers.animate.shift(RIGHT * 5.8).set_opacity(0.0),
            run_time=1.25,
        )
        self.remove(wave, passers)
        self.finish()


class S04HsSandwich(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        well = make_well(width=8.6, height=4.45, center=(0.45, -0.78, 0), dye_opacity=0.0)
        tag = T("schematic", size=22, color=TEXT).move_to([-5.55, -3.28, 0])
        xs = np.linspace(well.x0 + 1.05, well.x1 - 1.05, 5)
        target_mask = (True, False, True, True, False)
        caps, targs, _ = build_sandwich_row(well, xs, scale=0.88, with_targets=target_mask)
        self.add(badge, well, tag, caps, targs)

        self.at("second antibody")
        sc = 0.88
        t_sc = sc * 0.72
        caught_idxs = [0, 2, 3]
        dets = VGroup()
        det_docks = []
        for k, idx in enumerate(caught_idxs):
            d = make_antibody(scale=sc, detector=True, with_enzyme=True)
            d.move_to([xs[idx], well.y1 - 0.15, 0])
            dets.add(d)
            d_y = d.get_y() + ((targs[k].get_top()[1] - 0.12 * t_sc) - d.get_bottom()[1])
            det_docks.append([xs[idx], d_y, 0])

        # Extra ORANGE+BLUE antibodies drift over empty capture antibodies (1 and 4) without sticking
        loose_dets = VGroup()
        for idx in (1, 4):
            ld = make_antibody(scale=0.88, detector=True, with_enzyme=True)
            ld.move_to([xs[idx], well.y1 - 0.35, 0])
            loose_dets.add(ld)

        enz_lab = T("enzyme = dye maker", size=28, color=ENZYME, weight=BOLD).move_to([well.cx, well.y1 + 0.90, 0])
        self.play(
            FadeIn(dets, shift=DOWN * 0.25),
            FadeIn(loose_dets, shift=DOWN * 0.25),
            FadeIn(enz_lab),
            run_time=0.8,
        )

        self.at("binds another spot")
        self.play(
            *[dets[k].animate.move_to(det_docks[k]) for k in range(3)],
            loose_dets[0].animate.move_to([xs[1], well.cy + 0.45, 0]),
            loose_dets[1].animate.move_to([xs[4], well.cy + 0.55, 0]),
            run_time=1.05,
        )

        self.at("forming a sandwich")
        sw_lab = T("sandwich", size=28, color=TARGET, weight=BOLD).move_to([well.x0 - 1.05, targs[0].get_y(), 0])
        sw_arrow = Arrow(
            sw_lab.get_right() + RIGHT * 0.08,
            [xs[0] - 0.42, targs[0].get_y(), 0],
            color=TARGET,
            stroke_width=3,
            buff=0.05,
        )
        self.play(FadeIn(sw_lab), Create(sw_arrow), run_time=0.5)

        self.at("rinsing off loose antibodies")
        wave = make_wash_wave(well)
        self.play(FadeIn(wave), run_time=0.2)
        self.play(
            wave.animate.move_to([well.x1 - 0.35, wave.get_y(), 0]),
            loose_dets.animate.shift(RIGHT * 4.2).set_opacity(0.0),
            run_time=1.15,
        )
        self.remove(wave, loose_dets)

        self.at("added colorless chemical")
        enz_centers = [d.enzyme.get_center() for d in dets]
        s4_subs, s4_dyes = make_enzyme_reaction_dots(
            self, enz_centers, n_per_enzyme=3, run_time=1.75, seed=41,
            convert_to_gold=True, well=well, final_dye_opacity=0.26,
        )

        self.at("more target makes more color")
        few = build_mini_well(n_sandwiches=1, dye_opacity=0.14, center=(well.cx - 1.95, well.cy + 0.15, 0), w=2.75, h=2.25)
        many = build_mini_well(n_sandwiches=3, dye_opacity=0.52, center=(well.cx + 1.95, well.cy + 0.15, 0), w=2.75, h=2.25)
        few_lbl = T("few targets", size=26, color=TEXT).next_to(few, DOWN, buff=0.18)
        many_lbl = T("more targets", size=26, color=DYE).next_to(many, DOWN, buff=0.18)
        self.play(
            FadeOut(sw_lab), FadeOut(sw_arrow), FadeOut(enz_lab),
            FadeOut(well), FadeOut(caps), FadeOut(targs), FadeOut(dets),
            FadeOut(s4_subs), FadeOut(s4_dyes),
            FadeIn(few), FadeIn(many), FadeIn(few_lbl), FadeIn(many_lbl),
            run_time=0.6,
        )
        # Brief fade out at the very end as requested before s05 opens
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = T("schematic", size=22, color=TEXT).move_to([-5.55, -3.28, 0])

        well = make_well(width=8.6, height=4.45, center=(0.45, -0.78, 0), dye_opacity=0.28)
        xs = np.linspace(well.x0 + 1.05, well.x1 - 1.05, 5)
        caps, targs, dets = build_sandwich_row(
            well, xs, scale=0.88, with_targets=(True, False, True, True, False),
            with_detectors=True, with_enzymes=True,
        )
        main_well = VGroup(well, caps, targs, dets)
        self.add(badge, tag, main_well)

        self.at("antibody tests like")
        target_pos = np.array([-3.85, -0.55, 0])
        self.play(main_well.animate.scale(0.46).move_to(target_pos), run_time=0.85)
        hdr = T("immunoassays", size=34, color=DYE, weight=BOLD).move_to([-3.85, 0.92, 0])
        sub = T("antibody tests (like ELISA)", size=24, color=TEXT).move_to([-3.85, -2.02, 0])
        self.play(FadeIn(hdr, shift=UP * 0.08), FadeIn(sub, shift=UP * 0.06), run_time=0.65)

        self.at("in hospitals")
        arr = Arrow([-1.65, -0.55, 0], [0.55, -0.55, 0], color=TEXT, stroke_width=4, buff=0.05)

        # Clean schematic object group: small test-tube rack beside a single GOLD micro-well
        rack_base = RoundedRectangle(
            width=2.3, height=0.34, corner_radius=0.08,
            fill_color=TEXT, fill_opacity=0.22, stroke_color=TEXT, stroke_width=2.8,
        )
        rack_top = RoundedRectangle(
            width=2.3, height=0.14, corner_radius=0.05,
            fill_color=TEXT, fill_opacity=0.16, stroke_color=TEXT, stroke_width=2.2,
        ).next_to(rack_base, UP, buff=0.72)
        tubes = VGroup(*[
            RoundedRectangle(
                width=0.36, height=1.55, corner_radius=0.18,
                fill_color=DYE if i == 1 else TEXT,
                fill_opacity=0.42 if i == 1 else 0.16,
                stroke_color=TEXT, stroke_width=2.6,
            )
            for i in range(3)
        ]).arrange(RIGHT, buff=0.26).next_to(rack_base, UP, buff=-0.08)
        rack = VGroup(tubes, rack_base, rack_top)

        micro = make_well(width=1.35, height=1.25, center=(0, 0, 0), dye_opacity=0.48, fill_level=0.78)
        micro.next_to(rack, RIGHT, buff=0.55).align_to(rack_base, DOWN)
        obj_group = VGroup(rack, micro).move_to([3.0, -0.45, 0])
        obj_lab = T("hormones in blood", size=30, color=DYE, weight=BOLD).next_to(obj_group, DOWN, buff=0.34)

        self.play(Create(arr), FadeIn(obj_group, shift=UP * 0.12), FadeIn(obj_lab), run_time=0.7)
        self.play(obj_group.animate.scale(1.07), run_time=0.35, rate_func=there_and_back)
        if self.renderer.time < 8.4:
            self.wait(8.4 - self.renderer.time)
        self.play(FadeOut(arr), FadeOut(obj_group), FadeOut(obj_lab), FadeOut(main_well), FadeOut(hdr), FadeOut(sub), run_time=0.45)
        self.finish()


class S06ColCurve(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Start on High school -> hop to College
        self.add(badge)

        # Single front-facing cutout well centered in the right half for the plate-reader absorbance demo
        abs_val = ValueTracker(0.14)

        def _abs_liquid_color(v):
            # Pale backlit clear -> rich gold -> dark amber-brown as absorbance rises
            c_low = np.array([240, 236, 224])   # pale clear (#F0ECE0)
            c_mid = np.array([212, 168, 67])    # gold (#D4A843)
            c_hi = np.array([78, 48, 8])        # dark amber-brown (#4E3008)
            t = float(np.clip((v - 0.14) / (0.88 - 0.14), 0.0, 1.0))
            if t < 0.5:
                rgb = c_low + (c_mid - c_low) * (t * 2.0)
            else:
                rgb = c_mid + (c_hi - c_mid) * ((t - 0.5) * 2.0)
            return f"#{int(rgb[0]):02x}{int(rgb[1]):02x}{int(rgb[2]):02x}"

        demo_well = make_well(width=2.6, height=2.6, center=(2.3, -0.35, 0), dye_opacity=0.0)
        demo_well.liquid.set_fill(_abs_liquid_color(0.14), opacity=0.95)
        self.add(demo_well)

        self.at("how much target")
        badge_hop(self, badge, 2, run_time=0.6)

        self.at("a plate reader measures absorbance")
        beam_top = Arrow([2.3, 2.35, 0], [2.3, demo_well.y1 - 0.05, 0], color=TEXT, stroke_width=8, buff=0)
        def _make_beam_bot():
            frac = float(np.clip((abs_val.get_value() - 0.14) / 0.74, 0.0, 1.0))
            op = 1.0 - 0.80 * frac
            sw = max(2.0, 8.0 * (1.0 - 0.76 * frac))
            arr = Arrow([2.3, demo_well.y0 - 0.08, 0], [2.3, -2.85, 0], color=TEXT, stroke_width=sw, buff=0)
            arr.set_stroke(opacity=op)
            arr.set_fill(opacity=op)
            if hasattr(arr, "tip"):
                arr.tip.set_stroke(opacity=op)
                arr.tip.set_fill(opacity=op)
            return arr

        beam_bot = always_redraw(_make_beam_bot)
        demo_liq_live = always_redraw(lambda: Rectangle(
            width=demo_well.w - 0.08,
            height=demo_well.h * 0.82,
            fill_color=_abs_liquid_color(abs_val.get_value()),
            fill_opacity=0.95,
            stroke_width=0,
        ).move_to(demo_well.liquid.get_center()))
        demo_well_rim = demo_well.rim
        demo_well_rim.set_z_index(2)
        bar_bg = Rectangle(width=0.62, height=2.5, stroke_color=TEXT, stroke_width=2.6, fill_opacity=0.05).move_to([4.75, -0.35, 0])
        bar_fill = always_redraw(lambda: Rectangle(
            width=0.54,
            height=max(0.08, 2.42 * abs_val.get_value()),
            fill_color=DYE,
            fill_opacity=0.90,
            stroke_width=0,
        ).move_to([4.75, bar_bg.get_bottom()[1] + 0.04 + max(0.08, 2.42 * abs_val.get_value()) / 2, 0]))
        bar_lab = T("absorbance", size=28, color=TEXT, weight=BOLD).next_to(bar_bg, UP, buff=0.22)
        self.remove(demo_well.liquid)
        self.add(demo_liq_live, demo_well_rim)
        self.play(
            FadeIn(beam_top), FadeIn(beam_bot),
            FadeIn(bar_bg), FadeIn(bar_fill), FadeIn(bar_lab),
            run_time=0.55,
        )
        self.play(
            abs_val.animate.set_value(0.88),
            run_time=1.45,
        )
        bar_fill.clear_updaters()
        beam_bot.clear_updaters()
        demo_liq_live.clear_updaters()

        # Build five cylindrical clear-walled ELISA wells in the lower-left (high-opacity backlit progression)
        well_cols = [
            ("#F2EFE8", 0.95),  # 0: pale clear backlit liquid
            ("#F2D37A", 0.96),  # 10: light pale gold
            ("#D4A843", 0.96),  # 20: medium rich gold
            ("#8F5D10", 0.97),  # 40: rich dark amber-gold
            ("#734808", 0.97),  # 60: almost identically rich dark amber-gold (distinct from dark BG)
        ]

        def _make_cyl_well(cx, cy, w=0.92, h=1.75):
            # Bright clear-glass outline + top rim ellipse
            body = RoundedRectangle(
                width=w, height=h, corner_radius=0.10,
                stroke_color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.04,
            ).move_to([cx, cy, 0])
            top_rim = Ellipse(width=w, height=0.20, stroke_color=TEXT, stroke_width=2.6, fill_opacity=0).move_to([cx, cy + h / 2 - 0.02, 0])
            # Empty liquid rectangle + meniscus (animated in from bottom)
            liq_h = h * 0.72
            liq = Rectangle(width=w - 0.08, height=0.02, fill_color=DYE, fill_opacity=0.0, stroke_width=0)
            liq.move_to([cx, cy - h / 2 + 0.05, 0])
            men = Ellipse(width=w - 0.08, height=0.16, stroke_color=TEXT, stroke_width=1.8, fill_color=DYE, fill_opacity=0.0)
            men.move_to([cx, cy - h / 2 + 0.06, 0])
            g = VGroup(liq, men, body, top_rim)
            g.liq = liq
            g.men = men
            g.body = body
            g.top_rim = top_rim
            g.cx, g.cy, g.w, g.h, g.liq_h = cx, cy, w, h, liq_h
            return g

        strip_xs = [-5.55 + i * 1.12 for i in range(5)]
        strip_y = -0.35
        wells = VGroup(*[_make_cyl_well(x, strip_y) for x in strip_xs])
        num_labels = VGroup(*[
            T(str(val), size=28, color=TEXT, weight=BOLD).move_to([strip_xs[i], strip_y - 1.24, 0])
            for i, val in enumerate(STD_XS)
        ])
        unit_lab = T("ng/mL", size=28, color=TEXT, weight=BOLD).move_to([strip_xs[2], strip_y - 1.78, 0])

        self.at("standards")
        self.play(
            FadeOut(beam_top), FadeOut(beam_bot), FadeOut(demo_liq_live), FadeOut(demo_well_rim),
            FadeOut(bar_bg), FadeOut(bar_fill), FadeOut(bar_lab),
            FadeIn(wells), FadeIn(num_labels), FadeIn(unit_lab),
            run_time=0.5,
        )

        # Fill each well as its number is spoken
        cues = ["0", "10", "20", "40", "60"]
        for i, cue in enumerate(cues):
            self.at(cue)
            w_obj = wells[i]
            col, op = well_cols[i]
            target_h = w_obj.liq_h
            target_y = w_obj.cy - w_obj.h / 2 + 0.04 + target_h / 2
            men_y = w_obj.cy - w_obj.h / 2 + 0.04 + target_h
            new_liq = Rectangle(
                width=w_obj.w - 0.08, height=target_h,
                fill_color=col, fill_opacity=op, stroke_width=0,
            ).move_to([w_obj.cx, target_y, 0])
            new_men = Ellipse(
                width=w_obj.w - 0.08, height=0.16,
                stroke_color=TEXT, stroke_width=1.8, fill_color=col, fill_opacity=min(1.0, op + 0.12),
            ).move_to([w_obj.cx, men_y, 0])
            self.play(
                Transform(w_obj.liq, new_liq),
                Transform(w_obj.men, new_men),
                run_time=0.45,
            )

        # White axes in the right half matching CURVE_BOX exactly so s07 carries the exact same plot
        p = Plot(
            box=CURVE_BOX,
            xr=(0, 66),
            yr=(0, 2.28),
            xticks=[(x, str(x)) for x in STD_XS],
            yticks=[],
            xlabel="Concentration (ng/mL)",
            ylabel="Absorbance",
            color=TEXT,
            size=28,
            label_size=28,
            stroke=3.2,
        )
        # Nudge x-axis tick labels slightly down so '0' clears the origin dot
        for mob in p.tick_labels:
            mob.shift(DOWN * 0.10)
        if p.xlabel is not None:
            p.xlabel.shift(DOWN * 0.08)
        # Small upward arrow at top of y-axis
        y_top = p.pt(0, 2.28)
        y_arrow = Arrow(y_top + DOWN * 0.25, y_top + UP * 0.12, color=TEXT, stroke_width=3.2, buff=0)
        p.add(y_arrow)
        curve = p.curve(std_curve, x0=0, x1=64, color=TEXT, width=5)
        dots = VGroup(*[
            Dot(p.pt(x, std_curve(x)), radius=0.10, color=TEXT, stroke_color=BG, stroke_width=1.6)
            for x in STD_XS
        ])
        curve_lab = T("standard curve", size=28, color=TEXT, weight=BOLD).move_to(p.pt(38, 1.48))

        self.play(Create(p), run_time=0.65)

        self.at("plot a standard curve")
        for i in range(5):
            travel = Dot(wells[i].men.get_center(), radius=0.10, color=TEXT, stroke_color=BG, stroke_width=1.6)
            self.add(travel)
            self.play(travel.animate.move_to(dots[i].get_center()), run_time=0.22)
            self.remove(travel)
            self.add(dots[i])
        self.play(Create(curve), FadeIn(curve_lab), run_time=0.75)

        self.at("flattens near the top")
        # Softly pulse 40 and 60 wells and their matching white dots together once
        self.play(
            wells[3].animate.scale(1.10),
            wells[4].animate.scale(1.10),
            dots[3].animate.scale(1.45),
            dots[4].animate.scale(1.45),
            run_time=0.55,
            rate_func=there_and_back,
        )
        # Clear well strip while keeping white standard curve in place for s07
        self.play(FadeOut(wells), FadeOut(num_labels), FadeOut(unit_lab), run_time=0.45)
        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        p, curve, dots = make_std_plot()
        curve_lab = T("standard curve", size=26, color=TEXT, weight=BOLD).move_to(p.pt(40, 1.48))

        well_a = make_well(width=1.75, height=1.75, center=(-5.2, -0.1, 0), dye_opacity=0.32)
        lab_a = T("Sample A\n(undiluted)", size=24, color=TEXT, line_spacing=0.9).next_to(well_a, DOWN, buff=0.18)

        self.add(badge, tag, p, curve, dots, curve_lab, well_a, lab_a)

        self.at("b is too dark")
        dark_b_col = "#221604"
        well_b = make_well(width=1.75, height=1.75, center=(-2.35, -0.1, 0), dye_opacity=0.0)
        well_b.liquid.set_fill(dark_b_col, opacity=0.96)
        meniscus_b = Line(
            [well_b.x0 + 0.05, well_b.liquid.get_top()[1], 0],
            [well_b.x1 - 0.05, well_b.liquid.get_top()[1], 0],
            color="#6E4E18",
            stroke_width=3.5,
        )
        well_b_grp = VGroup(well_b, meniscus_b)
        lab_b = T("Sample B", size=24, color=TEXT).next_to(well_b, DOWN, buff=0.18)
        dark_tag = T("too dark to read reliably", size=22, color=DYE).next_to(well_b, UP, buff=0.15)
        self.play(FadeIn(well_b_grp), FadeIn(lab_b), FadeIn(dark_tag), run_time=0.6)

        self.at("one part fresh b")
        # Keep the already-developed dark Sample B well separate (do NOT pour its gold dye)
        # Shrink and park it beside Sample A on the left while a fresh empty well sits beside it
        dark_b_park = np.array([-3.82, -0.1, 0])
        a_park = np.array([-5.38, -0.1, 0])
        b_dark_all = VGroup(well_b_grp, lab_b)
        fresh_b = make_well(width=1.55, height=1.55, center=(-2.00, -0.1, 0), dye_opacity=0.0, fill_level=0.82)
        fresh_b.liquid.set_fill("#E6ECF5", opacity=0.0)
        fresh_lab = T("Sample B\n(1/4 strength)", size=22, color=TEXT, line_spacing=0.9).move_to([-2.00, -1.52, 0])

        # Four equal small cups above fresh_b:
        #   cup 0: pale/clear original sample ('1 fresh B', NOT developed dye)
        #   cups 1..3: clear assay diluent ('3 assay diluent')
        cups = VGroup()
        for i in range(4):
            cx = -2.85 + i * 0.56
            c = make_well(width=0.44, height=0.48, center=(cx, 1.48, 0), dye_opacity=0.0)
            if i == 0:
                c.liquid.set_fill("#E8F2F2", opacity=0.52)
            else:
                c.liquid.set_fill("#E6ECF5", opacity=0.72)
            cups.add(c)
        cup_b_lab = T("1 fresh B", size=22, color=TARGET, weight=BOLD).next_to(cups[0], UP, buff=0.12)
        cup_b_lab.shift(LEFT * 0.22)
        cup_c_lab = T("3 assay\ndiluent", size=22, color=TEXT, weight=BOLD, line_spacing=0.85).next_to(
            VGroup(cups[1], cups[2], cups[3]), UP, buff=0.10
        )
        cup_c_lab.shift(RIGHT * 0.22)

        self.play(
            FadeOut(dark_tag),
            well_a.animate.scale(0.74).move_to(a_park),
            lab_a.animate.scale(0.92).move_to([a_park[0], -1.32, 0]),
            well_b_grp.animate.scale(0.74).move_to(dark_b_park),
            lab_b.animate.scale(0.92).move_to([dark_b_park[0], -1.12, 0]),
            FadeIn(fresh_b), FadeIn(fresh_lab),
            FadeIn(cups), FadeIn(cup_b_lab), FadeIn(cup_c_lab),
            run_time=0.6,
        )

        # Pour each pale/clear cup DOWN into the fresh empty well (no developed gold dye poured)
        full_liq_h = fresh_b.h * 0.82
        stream_colors = ["#E8F2F2", "#DCE5F2", "#DCE5F2", "#DCE5F2"]
        step_fills = [
            ("#E8F2F2", 0.34),
            ("#E8EFF5", 0.34),
            ("#E7EEF6", 0.34),
            ("#E6ECF5", 0.36),
        ]
        for i, c in enumerate(cups):
            pour_pos = np.array([fresh_b.cx - 0.26, fresh_b.y1 + 0.44, 0])
            self.play(c.animate.move_to(pour_pos).rotate(-PI * 0.32), run_time=0.22)
            target_h = full_liq_h * ((i + 1) / 4.0)
            target_liq = Rectangle(
                width=fresh_b.w - 0.08,
                height=target_h,
                fill_color=step_fills[i][0],
                fill_opacity=step_fills[i][1],
                stroke_width=0,
            ).move_to([fresh_b.cx, fresh_b.y0 + 0.04 + target_h / 2, 0])
            stream_end_y = fresh_b.y0 + 0.04 + target_h * 0.85
            stream = Line(
                [fresh_b.cx - 0.02, fresh_b.y1 + 0.14, 0],
                [fresh_b.cx - 0.02, stream_end_y, 0],
                color=stream_colors[i],
                stroke_width=5.0,
                stroke_opacity=0.88,
            )
            stream.layout_ok = True
            self.play(
                Create(stream, run_time=0.12),
                Transform(fresh_b.liquid, target_liq, run_time=0.30),
                c.liquid.animate(run_time=0.30).set_fill(opacity=0.02),
                run_time=0.32,
            )
            self.play(FadeOut(stream), FadeOut(c), run_time=0.14)
        self.remove(cups)

        # Brief 'rerun ELISA' step developing fresh_b's color to match Sample A's gold shade
        rerun_tag = chip("rerun ELISA", color=DYE, size=24, pad=0.14, fill_opacity=0.22)
        rerun_tag.next_to(fresh_b, UP, buff=0.18)
        self.play(
            FadeOut(cup_b_lab), FadeOut(cup_c_lab),
            FadeIn(rerun_tag, scale=0.88),
            run_time=0.35,
        )
        self.play(
            fresh_b.liquid.animate.set_fill(DYE, opacity=0.32),
            run_time=0.85,
        )

        self.at("both read 10")
        # Return Sample A and Sample B (1/4 strength) to match S08Pause positions; fade separate dark B out cleanly
        y10 = std_curve(10)
        pt10 = p.pt(10, y10)
        hguide = DashedLine(p.pt(0, y10), pt10, color=DYE, stroke_width=3, dash_length=0.12)
        vguide = DashedLine(pt10, p.pt(10, 0), color=DYE, stroke_width=3, dash_length=0.12)
        dot_a = Dot(pt10 + LEFT * 0.08, radius=0.11, color=TEXT, stroke_color=DYE, stroke_width=3)
        dot_b = Dot(pt10 + RIGHT * 0.08, radius=0.11, color=TEXT, stroke_color=DYE, stroke_width=3)
        ab_tag = T("A, B: 10 ng/mL", size=24, color=DYE, weight=BOLD).move_to(p.pt(36, 0.72))
        ab_ptr = Line(ab_tag.get_left() + LEFT * 0.08, pt10 + RIGHT * 0.2, color=DYE, stroke_width=2.5)
        ab_ptr.layout_ok = True
        self.play(
            FadeOut(rerun_tag),
            FadeOut(b_dark_all),
            well_a.animate.scale(1.0 / 0.74).move_to([-5.2, -0.1, 0]),
            lab_a.animate.scale(1.0 / 0.92).move_to([-5.2, -1.48, 0]),
            fresh_b.animate.scale(1.75 / 1.55).move_to([-2.35, -0.1, 0]),
            fresh_lab.animate.scale(24.0 / 22.0).move_to([-2.35, -1.48, 0]),
            Create(hguide), Create(vguide), FadeIn(dot_a), FadeIn(dot_b), Create(ab_ptr), FadeIn(ab_tag),
            run_time=0.95,
        )

        self.at("which started")
        qc = question_card("Which started with more target, and how much?", max_w=9.2, left=-6.05, y=-3.12, color=TEXT)
        self.play(FadeIn(qc), run_time=0.3)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Which started with more target, and how much?"
    CARD = {"max_w": 9.2, "left": -6.05, "y": -3.12, "color": TEXT}
    RING_AT = (4.35, -3.12, 0)
    SECONDS = 4.5

    def backdrop(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        p, curve, dots = make_std_plot()
        curve_lab = T("standard curve", size=26, color=TEXT, weight=BOLD).move_to(p.pt(40, 1.48))
        well_a = make_well(width=1.75, height=1.75, center=(-5.2, -0.1, 0), dye_opacity=0.32)
        lab_a = T("Sample A\n(undiluted)", size=24, color=TEXT, line_spacing=0.9).next_to(well_a, DOWN, buff=0.18)
        well_b = make_well(width=1.75, height=1.75, center=(-2.35, -0.1, 0), dye_opacity=0.32)
        lab_b = T("Sample B\n(1/4 strength)", size=24, color=TEXT, line_spacing=0.9).next_to(well_b, DOWN, buff=0.18)
        y10 = std_curve(10)
        pt10 = p.pt(10, y10)
        hguide = DashedLine(p.pt(0, y10), pt10, color=DYE, stroke_width=3, dash_length=0.12)
        vguide = DashedLine(pt10, p.pt(10, 0), color=DYE, stroke_width=3, dash_length=0.12)
        dot_a = Dot(pt10 + LEFT * 0.08, radius=0.11, color=TEXT, stroke_color=DYE, stroke_width=3)
        dot_b = Dot(pt10 + RIGHT * 0.08, radius=0.11, color=TEXT, stroke_color=DYE, stroke_width=3)
        ab_tag = T("A, B: 10 ng/mL", size=24, color=DYE, weight=BOLD).move_to(p.pt(36, 0.72))
        ab_ptr = Line(ab_tag.get_left() + LEFT * 0.08, pt10 + RIGHT * 0.2, color=DYE, stroke_width=2.5)
        ab_ptr.layout_ok = True
        return VGroup(badge, tag, p, curve, dots, curve_lab, well_a, lab_a, well_b, lab_b, hguide, vguide, dot_a, dot_b, ab_ptr, ab_tag)


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        p, curve, dots = make_std_plot()
        curve_lab = T("standard curve", size=26, color=TEXT, weight=BOLD).move_to(p.pt(40, 1.48))
        well_a = make_well(width=1.75, height=1.75, center=(-5.2, -0.1, 0), dye_opacity=0.32)
        lab_a = T("Sample A\n(undiluted)", size=24, color=TEXT, line_spacing=0.9).next_to(well_a, DOWN, buff=0.18)
        well_b = make_well(width=1.75, height=1.75, center=(-2.35, -0.1, 0), dye_opacity=0.32)
        lab_b = T("Sample B\n(1/4 strength)", size=24, color=TEXT, line_spacing=0.9).next_to(well_b, DOWN, buff=0.18)
        y10 = std_curve(10)
        pt10 = p.pt(10, y10)
        hguide = DashedLine(p.pt(0, y10), pt10, color=DYE, stroke_width=3, dash_length=0.12)
        vguide = DashedLine(pt10, p.pt(10, 0), color=DYE, stroke_width=3, dash_length=0.12)
        dot_a = Dot(pt10 + LEFT * 0.08, radius=0.11, color=TEXT, stroke_color=DYE, stroke_width=3)
        dot_b = Dot(pt10 + RIGHT * 0.08, radius=0.11, color=TEXT, stroke_color=DYE, stroke_width=3)
        ab_tag = T("A, B: 10 ng/mL", size=24, color=DYE, weight=BOLD).move_to(p.pt(36, 0.72))
        ab_ptr = Line(ab_tag.get_left() + LEFT * 0.08, pt10 + RIGHT * 0.2, color=DYE, stroke_width=2.5)
        ab_ptr.layout_ok = True
        qc = question_card("Which started with more target, and how much?", max_w=9.2, left=-6.05, y=-3.12, color=TEXT)
        self.add(badge, tag, p, curve, dots, curve_lab, well_a, lab_a, well_b, lab_b, hguide, vguide, dot_a, dot_b, ab_ptr, ab_tag, qc)

        self.at("sample b")
        self.play(FadeOut(qc), lab_b.animate.set_color(DYE), run_time=0.45)

        self.at("sample a was undiluted")
        a_res = M("A: 10 ng/mL", size=24, color=TEXT).next_to(well_a, UP, buff=0.16)
        self.play(FadeIn(a_res), run_time=0.45)

        self.at("if both behave like the standards")
        assume = T("assumes samples behave\nlike the standards", size=22, color=TEXT, line_spacing=0.95).move_to([2.05, -2.95, 0])
        self.play(FadeIn(assume), run_time=0.45)

        self.at("10 times 4 gives 40")
        orig_hdr = T("Original B", size=24, color=DYE, weight=BOLD).move_to([-2.35, -2.30, 0])
        t1 = M("10", size=28, color=TEXT)
        t2 = M("×", size=28, color=TEXT)
        t3 = M("4", size=28, color=TEXT)
        t4 = M("=", size=28, color=TEXT)
        t5 = M("40 ng/mL", size=28, color=DYE)
        eq = VGroup(t1, t2, t3, t4, t5).arrange(RIGHT, buff=0.14).next_to(orig_hdr, DOWN, buff=0.18)
        self.play(FadeIn(orig_hdr), FadeIn(t1), run_time=0.3)
        self.play(FadeIn(t2), FadeIn(t3), run_time=0.35)
        self.play(FadeIn(t4), FadeIn(t5), run_time=0.45)

        self.at("four times as much")
        fourx = T("4× as much", size=28, color=DYE, weight=BOLD).next_to(well_b, UP, buff=0.16)
        self.play(FadeIn(fourx, scale=1.1), run_time=0.45)
        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Start on College -> hop to Graduate
        tag = scope_tag("schematic")

        # Left control well: blank (no target)
        wl = make_well(width=4.2, height=3.1, center=(-2.9, -0.65, 0), dye_opacity=0.0)
        hl = T("blank (no target)", size=28, color=TEXT, weight=BOLD).next_to(wl, UP, buff=0.22)
        lxs = np.linspace(wl.x0 + 0.85, wl.x1 - 0.85, 3)
        lcaps, _, _ = build_sandwich_row(wl, lxs, scale=0.72, with_targets=(False, False, False))

        # Right control well: known target
        wr = make_well(width=4.2, height=3.1, center=(2.7, -0.65, 0), dye_opacity=0.0)
        hr = T("known target", size=28, color=TEXT, weight=BOLD).next_to(wr, UP, buff=0.22)
        rxs = np.linspace(wr.x0 + 0.85, wr.x1 - 0.85, 3)
        rcaps, rtargs, rdets = build_sandwich_row(wr, rxs, scale=0.72, with_targets=(True, True, True),
                                                  with_detectors=True, with_enzymes=True)

        left_vis = VGroup(hl, lcaps)
        right_vis = VGroup(hr, rcaps, rtargs, rdets)
        self.add(badge, tag, wl, hl, lcaps, wr, hr, rcaps, rtargs, rdets)

        self.at("can the color")
        badge_hop(self, badge, 3, run_time=0.6)

        self.at("a blank well")
        l_ok = chip("expected: little color", color=PASS_COL, size=24, pad=0.14).next_to(wl, DOWN, buff=0.22)
        self.play(
            right_vis.animate.set_opacity(0.28),
            wr.rim.animate.set_stroke(opacity=0.28),
            wr.liquid.animate.set_fill(TEXT, opacity=0.02),
            FadeIn(l_ok),
            run_time=0.5,
        )

        self.at("extra color warns")
        stray = make_antibody(scale=0.68, detector=True, with_enzyme=True)
        stray.move_to([(lxs[1] + lxs[2]) / 2, wl.y0 + 0.04 + stray.height / 2, 0])
        l_fail = chip("failed", color=FAIL_COL, size=26, pad=0.16).next_to(wl, DOWN, buff=0.22)
        self.play(FadeIn(stray, shift=DOWN * 0.4), run_time=0.5)
        self.play(swap(l_ok, l_fail, run_time=0.45))
        l_subs, l_dyes = make_enzyme_reaction_dots(
            self, [stray.enzyme.get_center()], n_per_enzyme=4, run_time=1.3, seed=51,
            convert_to_gold=True, well=wl, final_dye_opacity=0.28,
        )

        self.at("a well with a known amount")
        r_ok = chip("expected color", color=PASS_COL, size=24, pad=0.14).next_to(wr, DOWN, buff=0.22)
        self.play(
            left_vis.animate.set_opacity(0.28),
            wl.rim.animate.set_stroke(opacity=0.28),
            wl.liquid.animate.set_fill(TEXT, opacity=0.02),
            stray.animate.set_opacity(0.28),
            l_dyes.animate.set_opacity(0.28),
            l_fail.animate.set_opacity(0.28),
            right_vis.animate.set_opacity(1.0),
            wr.rim.animate.set_stroke(opacity=1.0),
            FadeIn(r_ok),
            run_time=0.55,
        )
        r_subs, r_dyes = make_enzyme_reaction_dots(
            self, [d.enzyme.get_center() for d in rdets], n_per_enzyme=2, run_time=1.2,
            seed=52, convert_to_gold=True, well=wr, final_dye_opacity=0.38,
        )

        self.at("little warns")
        r_fail = chip("failed", color=FAIL_COL, size=26, pad=0.16).next_to(wr, DOWN, buff=0.22)
        self.play(
            FadeOut(r_dyes),
            FadeOut(r_subs),
            wr.liquid.animate.set_fill(TEXT, opacity=0.05),
            swap(r_ok, r_fail, run_time=0.45),
            run_time=0.55,
        )
        # Arriving white outlined dots stay white above the enzyme badges (no overlap with 'E')
        no_rxn_anims = []
        for i, d in enumerate(rdets):
            ec = d.enzyme.get_center()
            for j, dx in enumerate((-0.26, 0.26)):
                start = np.array([np.clip(ec[0] + dx * 1.4, wr.x0 + 0.3, wr.x1 - 0.3), wr.y1 - 0.55, 0])
                approach = np.array([np.clip(ec[0] + dx * 0.7, wr.x0 + 0.3, wr.x1 - 0.3), ec[1] + 0.42, 0])
                drift = np.array([np.clip(ec[0] + dx * 1.7, wr.x0 + 0.3, wr.x1 - 0.3), ec[1] + 0.72 + 0.08 * j, 0])
                sd = make_substrate_dot(0.085).move_to(start)
                no_rxn_anims.append(Succession(
                    FadeIn(sd, run_time=0.12),
                    sd.animate(run_time=0.42).move_to(approach),
                    sd.animate(run_time=0.46).move_to(drift),
                ))
        self.play(LaggedStart(*no_rxn_anims, lag_ratio=0.08), run_time=1.15)
        self.finish()


class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = T("schematic", size=22, color=TEXT).move_to([-5.55, -3.28, 0])
        well = make_well(width=8.6, height=4.45, center=(0.45, -0.78, 0), dye_opacity=0.20)
        well.liquid.set_z_index(-2)
        xs = np.linspace(well.x0 + 1.05, well.x1 - 1.05, 5)
        caps, targs, dets = build_sandwich_row(
            well, xs, scale=0.88, with_targets=(True, True, False, True, False),
            with_detectors=True, with_enzymes=True,
        )
        self.add(badge, tag, well, caps, targs, dets)

        self.at("look")
        sc = 0.88
        tip_dx = 0.36 * sc
        t_sc = sc * 0.72
        la = make_target(scale=t_sc, color=LOOKALIKE, lookalike=True)
        la.move_to([xs[2] + tip_dx, well.y1 - 0.15, 0])
        la_lab = T("look-alike", size=28, color=LOOKALIKE, weight=BOLD).move_to([xs[2] + tip_dx, well.y0 - 0.42, 0])
        self.play(FadeIn(la), FadeIn(la_lab), run_time=0.45)
        la_y = caps[2].get_top()[1] + (la.get_y() - (la.get_bottom()[1] + 0.14 * t_sc))
        self.play(la.animate.move_to([xs[2] + tip_dx, la_y, 0]), run_time=0.75)

        la_det = make_antibody(scale=sc, detector=True, with_enzyme=True)
        la_det_y = la_det.get_y() + ((la.get_top()[1] - 0.12 * t_sc) - la_det.get_bottom()[1])
        la_det.move_to([xs[2], la_det_y, 0])
        self.play(FadeIn(la_det, shift=DOWN * 0.35), run_time=0.55)
        make_enzyme_reaction_dots(
            self, [la_det.enzyme.get_center()], n_per_enzyme=3, run_time=1.2, seed=61,
            convert_to_gold=True, well=well, final_dye_opacity=0.38,
        )

        self.at("surprising results")
        la_stack = VGroup(caps[2], la, la_det)
        self.play(la_stack.animate.scale(1.10), run_time=0.45, rate_func=there_and_back)
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.85,
            y_bottom=-2.8,
            spacing=1.55,
            text_w=6.15,
            hex_h=0.72,
            level_size=22,
            title_size=24,
            note_size=22,
        )
        # Well at right showing magnified sandwich generating gold dye
        well = make_well(width=4.35, height=3.8, center=(3.9, -0.45, 0), dye_opacity=0.14)
        xs = np.linspace(well.x0 + 0.95, well.x1 - 0.95, 3)
        caps, targs, dets = build_sandwich_row(well, xs, scale=0.88, with_targets=(True, True, True),
                                               with_detectors=True, with_enzymes=True)
        # Magnify middle sandwich slightly (preserving single-arm-tip binding)
        m_sc = 0.88 * 1.18
        m_t_sc = m_sc * 0.72
        caps[1].scale(1.18)
        targs[1].scale(1.18)
        targs[1].move_to([
            xs[1] + 0.36 * m_sc,
            caps[1].get_top()[1] + (targs[1].get_y() - (targs[1].get_bottom()[1] + 0.14 * m_t_sc)),
            0,
        ])
        dets[1].scale(1.18)
        dets[1].move_to([
            xs[1],
            dets[1].get_y() + ((targs[1].get_top()[1] - 0.12 * m_t_sc) - dets[1].get_bottom()[1]),
            0,
        ])

        self.add(badge, tag, well, caps, targs, dets)
        self.play(ReplacementTransform(badge, lad), run_time=0.55)

        r0 = lad.fill(0, "Catch targets, make a signal")
        r1 = lad.fill(1, "Sandwich ELISA holds the target")
        r2 = lad.fill(2, "Standard curve reads the amount")
        r3 = lad.fill(3, "Controls help; look-alikes can still fool")

        self.at("immunoassays")
        self.play(FadeIn(r0), run_time=0.4)
        self.at("one")
        self.play(FadeIn(r1), run_time=0.4)
        self.at("of")
        self.play(FadeIn(r2), run_time=0.4)
        self.at("by")
        self.play(FadeIn(r3), run_time=0.4)
        make_enzyme_reaction_dots(self, [d.enzyme.get_center() for d in dets], n_per_enzyme=3, run_time=1.3,
                                  seed=71, convert_to_gold=True, well=well, final_dye_opacity=0.32)
        self.finish()


class S14End(EndCard):
    LINE = "Immunoassays measure one kind of molecule by turning antibody binding into a signal."
