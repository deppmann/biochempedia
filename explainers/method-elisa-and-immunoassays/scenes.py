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
#   s02_g7_analogy    : Anchored orange hook catches a teal target; second hook + blue dye maker docks; wash sweeps loose shapes; white substrate dots convert into gold dye dots while liquid tints gold.
#   s03_hs_antibody   : Hook morphs into schematic Y-shaped orange antibody; target docks lower notch while gray shapes pass; zooms out to 4 floor antibodies catching 3 targets; wash sweeps gray away.
#   s04_hs_sandwich   : Detector antibodies with blue badges descend onto the 3 caught targets (skipping empty one); wash sweeps unbound detectors; white dots become gold dots; mini pair compares few vs many sandwiches with identical stopwatches.
#   s05_hs_uses       : Gold well shrinks left; 3 small schematic object groups pop in per clause (tube rack, two-band strip, food jar).
#   s06_col_curve     : Light beam dims through well while absorbance bar rises; 5 wells (0, 10, 20, 40, 60) collapse onto the computed curve y = 2*(1-exp(-x/12)); saturation inset appears as right tail highlights.
#   s07_col_predict   : Sample A (undiluted) and deep-gold Sample B wells; 4 cups (1 B + 3 clear) pour into a 1/4-strength well that lightens; dashed guide hits curve at x=10; question card appears.
#   s09_col_answer    : Question card clears; Sample A reads 10 ng/mL; math builds beside B (10 x 4 = 40 ng/mL); curve dot stays at 10 (no point plotted at 40).
#   s10_grad_controls : Two control wells play in sequence: blank (stray detector causes unwanted gold dye -> failed) then known target (substrate dots fail to convert -> stays pale -> failed).
#   s11_grad_limits   : Magenta look-alike docks into capture + detector sandwich and adds gold dye; receptor schematic appears at right with "?" ("activity untested"); look-alike sandwich pulses once.
#   s12_grad_enabled  : Orange antibody icon feeds 3 schematic objects per clause (blood typing wells, hormone pulse wave, western blot membrane strip).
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
    """Build capture antibodies anchored on well floor, optional targets and detector antibodies."""
    caps = VGroup()
    targs = VGroup()
    dets = VGroup()
    floor_y = well.y0 + 0.04
    for i, x in enumerate(xs):
        cap = make_antibody(scale=scale, detector=False)
        cap.move_to([x, floor_y + cap.height / 2, 0])
        caps.add(cap)
        if i < len(with_targets) and with_targets[i]:
            tg = make_target(scale=scale * 1.02)
            tg.move_to([x, cap.get_top()[1] + tg.height * 0.24, 0])
            targs.add(tg)
            if with_detectors:
                det = make_antibody(scale=scale, detector=True, with_enzyme=with_enzymes)
                det.move_to([x, tg.get_top()[1] + det.height * 0.35, 0])
                dets.add(det)
    return caps, targs, dets


def build_mini_well(n_sandwiches=2, dye_opacity=0.14, center=(0, 0, 0), w=2.3, h=1.85):
    well = make_well(width=w, height=h, center=center, dye_opacity=dye_opacity, fill_level=0.84)
    xs = np.linspace(well.x0 + 0.42, well.x1 - 0.42, max(n_sandwiches, 2))
    caps, targs, dets = VGroup(), VGroup(), VGroup()
    for i in range(n_sandwiches):
        x = xs[i] if n_sandwiches > 1 else well.cx
        c = make_antibody(scale=0.45, detector=False)
        c.move_to([x, well.y0 + 0.04 + c.height / 2, 0])
        t = make_target(scale=0.45)
        t.move_to([x, c.get_top()[1] + t.height * 0.22, 0])
        d = make_antibody(scale=0.45, detector=True, with_enzyme=True)
        d.move_to([x, t.get_top()[1] + d.height * 0.32, 0])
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
        rng = np.random.default_rng(12)
        badge = level_badge(0)
        well = make_well(width=8.8, height=4.15, center=(0.55, -0.78, 0), dye_opacity=0.0)
        tag = scope_tag("schematic")

        # Carry blood sample molecules
        bounds = (well.x0 + 0.5, well.x1 - 0.5, well.y0 + 0.55, well.y1 - 0.85)
        others = VGroup()
        for i in range(10):
            sh = make_other_shape(i % 5, scale=0.8)
            sh.move_to([rng.uniform(bounds[0], bounds[1]), rng.uniform(well.cy, bounds[3]), 0])
            vel = rng.uniform(-0.38, 0.38, size=2)
            if abs(vel[0]) < 0.14:
                vel[0] = 0.22
            add_drift_updater(sh, vel, bounds)
            others.add(sh)

        self.add(badge, well, tag, others)

        self.at("enzyme linked")
        hdr = T("ELISA = enzyme-linked immunosorbent assay", size=28, color=DYE, weight=BOLD)
        if hdr.width > 9.4:
            hdr.scale(9.4 / hdr.width)
        hdr.move_to([1.35, 3.05, 0])
        self.play(FadeIn(hdr, shift=UP * 0.1), run_time=0.6)

        self.at("one kind of immunoassay")
        sub = T("immunoassay: a test using antibodies", size=24, color=TEXT)
        sub.next_to(hdr, DOWN, buff=0.14)
        self.play(FadeIn(sub, shift=UP * 0.08), run_time=0.6)

        self.at("custom hooks")
        hook1 = make_hook(scale=1.25)
        hook1.move_to([well.cx - 1.1, well.y0 + 0.04 + hook1.height / 2, 0])
        hook_lab = T("custom hook", size=26, color=ANTIBODY, weight=BOLD).move_to([hook1.get_x(), well.y0 - 0.36, 0])
        target1 = make_target(scale=1.18).move_to([hook1.get_x() + 0.55, well.y1 - 0.75, 0])
        self.play(FadeIn(hook1), FadeIn(hook_lab), FadeIn(target1), run_time=0.5)
        dock_pt = [hook1.get_x(), hook1.get_top()[1] + target1.height * 0.25, 0]
        self.play(target1.animate.move_to(dock_pt), run_time=0.8)

        self.at("a second hook")
        hook2 = make_hook(scale=1.2, flipped=True, with_enzyme=True)
        hook2.move_to([hook1.get_x() + 0.35, well.y1 - 0.35, 0])
        loose_hook = make_hook(scale=1.0, flipped=True, with_enzyme=True)
        loose_hook.move_to([well.cx + 2.2, well.cy + 0.4, 0])
        dye_lab = T("dye maker", size=26, color=ENZYME, weight=BOLD).move_to([hook1.get_x() - 1.65, target1.get_y() + 0.85, 0])
        self.play(FadeIn(hook2), FadeIn(loose_hook), FadeIn(dye_lab), run_time=0.5)
        dock2_pt = [hook1.get_x(), target1.get_top()[1] + hook2.height * 0.35, 0]
        self.play(hook2.animate.move_to(dock2_pt), run_time=0.7)

        # Quick wash sweeps loose hook and gray shapes out
        for o in others:
            o.clear_updaters()
        wave = make_wash_wave(well)
        self.play(FadeIn(wave), run_time=0.2)
        self.play(
            wave.animate.move_to([well.x1 - 0.35, wave.get_y(), 0]),
            others.animate.shift(RIGHT * 5.0).set_opacity(0.0),
            loose_hook.animate.shift(RIGHT * 5.0).set_opacity(0.0),
            run_time=0.85,
        )
        self.remove(wave, others, loose_hook)

        self.at("keeps making dye")
        e_pos = [hook2.enzyme.get_center()]
        make_enzyme_reaction_dots(self, e_pos, n_per_enzyme=4, run_time=1.4, seed=21,
                                  convert_to_gold=True, well=well, final_dye_opacity=0.14)

        self.at("small amounts show up")
        # Show two more caught stacks pouring out gold dye
        extras = VGroup()
        extra_enz_pos = []
        for ex in (well.cx + 1.0, well.cx + 2.75):
            eh1 = make_hook(scale=1.15).move_to([ex, well.y0 + 0.04 + 0.56 * 1.15 / 2, 0])
            eh1.align_to([0, well.y0 + 0.04, 0], DOWN)
            et = make_target(scale=1.08).move_to([ex, eh1.get_top()[1] + 0.25, 0])
            eh2 = make_hook(scale=1.08, flipped=True, with_enzyme=True)
            eh2.move_to([ex, et.get_top()[1] + eh2.height * 0.32, 0])
            extras.add(eh1, et, eh2)
            extra_enz_pos.append(eh2.enzyme.get_center())
        self.play(FadeIn(extras), run_time=0.35)
        make_enzyme_reaction_dots(self, e_pos + extra_enz_pos, n_per_enzyme=3, run_time=1.3, seed=22,
                                  convert_to_gold=True, well=well, final_dye_opacity=0.30)
        self.finish()


class S03HsAntibody(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(31)
        badge = level_badge(0)  # Start on Grade 7 so hop is visible
        well = make_well(width=8.8, height=4.15, center=(0.55, -0.65, 0), dye_opacity=0.0)
        tag = scope_tag("schematic")

        # Start zoomed on one hook + target
        hook = make_hook(scale=1.85).move_to([well.cx - 0.5, -1.15, 0])
        target_zoom = make_target(scale=1.65).move_to([well.cx + 2.0, 0.35, 0])
        self.add(badge, well, tag, hook, target_zoom)

        self.at("the hook is")
        badge_hop(self, badge, 1, run_time=0.6)

        self.at("antibody")
        ab_zoom = make_antibody(scale=1.85, detector=False).move_to(hook.get_center())
        ab_lab = T("antibody", size=30, color=ANTIBODY, weight=BOLD).move_to([ab_zoom.get_x() - 1.8, ab_zoom.get_y() - 0.2, 0])
        self.play(ReplacementTransform(hook, ab_zoom), FadeIn(ab_lab), run_time=0.8)

        self.at("recognize a matching spot")
        dock_pt = [ab_zoom.get_x(), ab_zoom.get_top()[1] + target_zoom.height * 0.25, 0]
        bounds = (well.x0 + 0.55, well.x1 - 0.55, well.cy - 0.2, well.y1 - 0.55)
        passers = VGroup()
        for i in range(6):
            sh = make_other_shape(i % 5, scale=0.88)
            sh.move_to([rng.uniform(well.x0 + 0.8, well.cx + 1.5), rng.uniform(0.0, well.y1 - 0.6), 0])
            add_drift_updater(sh, (float(rng.uniform(0.35, 0.65)), float(rng.uniform(-0.18, 0.18))), bounds)
            passers.add(sh)
        self.play(target_zoom.animate.move_to(dock_pt), FadeIn(passers), run_time=1.0)

        self.at("antibodies coating")
        xs = np.linspace(well.x0 + 1.35, well.x1 - 1.35, 4)
        caps, targs, _ = build_sandwich_row(well, xs, scale=0.95, with_targets=(True, True, True, False))
        # Fade zoomed view into the 4-antibody row
        self.play(
            FadeOut(ab_zoom), FadeOut(ab_lab), FadeOut(target_zoom),
            FadeIn(caps),
            run_time=0.7,
        )
        self.play(FadeIn(targs, shift=DOWN * 0.45), run_time=0.8)

        self.at("a rinse washes")
        for p in passers:
            p.clear_updaters()
        wave = make_wash_wave(well)
        self.play(FadeIn(wave), run_time=0.2)
        self.play(
            wave.animate.move_to([well.x1 - 0.35, wave.get_y(), 0]),
            passers.animate.shift(RIGHT * 5.8).set_opacity(0.0),
            run_time=1.2,
        )
        self.remove(wave, passers)
        self.finish()


class S04HsSandwich(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        well = make_well(width=8.8, height=4.15, center=(0.55, -0.65, 0), dye_opacity=0.0)
        tag = scope_tag("schematic")
        xs = np.linspace(well.x0 + 1.35, well.x1 - 1.35, 4)
        caps, targs, _ = build_sandwich_row(well, xs, scale=0.95, with_targets=(True, True, True, False))
        self.add(badge, well, tag, caps, targs)

        self.at("second antibody")
        dets = VGroup()
        det_starts = []
        for i in range(3):
            d = make_antibody(scale=0.95, detector=True, with_enzyme=True)
            tx = xs[i]
            d.move_to([tx, well.y1 - 0.25, 0])
            dets.add(d)
            det_starts.append([tx, targs[i].get_top()[1] + d.height * 0.35, 0])
        loose_det = make_antibody(scale=0.95, detector=True, with_enzyme=True)
        loose_det.move_to([xs[3], well.y1 - 0.5, 0])
        enz_lab = T("enzyme = dye maker", size=26, color=ENZYME, weight=BOLD).move_to([well.cx, well.y1 + 0.62, 0])
        self.play(FadeIn(dets, shift=DOWN * 0.3), FadeIn(loose_det, shift=DOWN * 0.25), FadeIn(enz_lab), run_time=0.8)

        self.at("binds another spot")
        self.play(
            *[dets[i].animate.move_to(det_starts[i]) for i in range(3)],
            loose_det.animate.move_to([xs[3], well.cy + 0.35, 0]),
            run_time=1.0,
        )

        self.at("forming a sandwich")
        sw_lab = T("sandwich", size=28, color=TARGET, weight=BOLD).move_to([well.x0 - 0.95, targs[0].get_y(), 0])
        sw_arrow = Arrow(sw_lab.get_right() + RIGHT * 0.08, [xs[0] - 0.45, targs[0].get_y(), 0],
                         color=TARGET, stroke_width=3, buff=0.05)
        self.play(FadeIn(sw_lab), Create(sw_arrow), run_time=0.5)

        self.at("rinsing off loose antibodies")
        wave = make_wash_wave(well)
        self.play(FadeIn(wave), run_time=0.2)
        self.play(
            wave.animate.move_to([well.x1 - 0.35, wave.get_y(), 0]),
            loose_det.animate.shift(RIGHT * 2.2).set_opacity(0.0),
            run_time=1.1,
        )
        self.remove(wave, loose_det)

        self.at("added colorless chemical")
        enz_centers = [d.enzyme.get_center() for d in dets]
        s4_subs, s4_dyes = make_enzyme_reaction_dots(self, enz_centers, n_per_enzyme=3, run_time=1.8, seed=41,
                                                     convert_to_gold=True, well=well, final_dye_opacity=0.24)

        self.at("more target makes more color")
        few = build_mini_well(n_sandwiches=1, dye_opacity=0.14, center=(well.cx - 1.85, well.cy + 0.15, 0), w=2.7, h=2.2)
        many = build_mini_well(n_sandwiches=3, dye_opacity=0.48, center=(well.cx + 1.85, well.cy + 0.15, 0), w=2.7, h=2.2)
        few_lbl = T("few targets", size=26, color=TEXT).next_to(few, DOWN, buff=0.18)
        many_lbl = T("more targets", size=26, color=DYE).next_to(many, DOWN, buff=0.18)
        self.play(FadeOut(sw_lab), FadeOut(sw_arrow), FadeOut(enz_lab),
                  FadeOut(well), FadeOut(caps), FadeOut(targs), FadeOut(dets),
                  FadeOut(s4_subs), FadeOut(s4_dyes), run_time=0.35)
        self.play(FadeIn(few), FadeIn(many), FadeIn(few_lbl), FadeIn(many_lbl), run_time=0.6)
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        well = make_well(width=8.8, height=4.15, center=(0.55, -0.65, 0), dye_opacity=0.26)
        xs = np.linspace(well.x0 + 1.35, well.x1 - 1.35, 4)
        caps, targs, dets = build_sandwich_row(well, xs, scale=0.95, with_targets=(True, True, True, False),
                                               with_detectors=True, with_enzymes=True)
        main_well = VGroup(well, caps, targs, dets)
        tag = scope_tag("schematic")
        self.add(badge, tag, main_well)

        # Shrink gold well to the left
        self.play(main_well.animate.scale(0.36).move_to([-4.75, -0.45, 0]), run_time=0.7)

        # Object 1: tube rack beside gold well -> hospital lab technician
        rack_base = RoundedRectangle(width=1.8, height=0.28, corner_radius=0.06, fill_color=TEXT, fill_opacity=0.2,
                                     stroke_color=TEXT, stroke_width=2.5)
        tubes = VGroup(*[
            RoundedRectangle(width=0.28, height=1.15, corner_radius=0.14, fill_color=DYE,
                             fill_opacity=0.22 + 0.14 * i, stroke_color=TEXT, stroke_width=2.2)
            for i in range(3)
        ]).arrange(RIGHT, buff=0.2).next_to(rack_base, UP, buff=-0.08)
        obj1 = VGroup(rack_base, tubes)
        lab1 = T("hospital lab\ntechnician", size=24, color=TEXT, line_spacing=0.9).next_to(obj1, DOWN, buff=0.24)
        g1 = VGroup(obj1, lab1).move_to([-1.15, -0.5, 0])

        # Object 2: clinical test strip showing two bands -> clinician
        strip = RoundedRectangle(width=0.85, height=1.8, corner_radius=0.1, fill_color=TEXT, fill_opacity=0.12,
                                 stroke_color=TEXT, stroke_width=2.5)
        band1 = Line([-0.28, 0.35, 0], [0.28, 0.35, 0], color=TARGET, stroke_width=7)
        band2 = Line([-0.28, -0.1, 0], [0.28, -0.1, 0], color=DYE, stroke_width=7)
        obj2 = VGroup(strip, band1, band2)
        lab2 = T("clinician", size=24, color=TEXT).next_to(obj2, DOWN, buff=0.24)
        g2 = VGroup(obj2, lab2).move_to([2.0, -0.5, 0])

        # Object 3: food jar beside micro-well -> food inspector
        jar_body = RoundedRectangle(width=1.0, height=1.2, corner_radius=0.16, fill_color=DYE, fill_opacity=0.22,
                                    stroke_color=TEXT, stroke_width=2.5)
        jar_lid = RoundedRectangle(width=0.86, height=0.24, corner_radius=0.05, fill_color=TEXT, fill_opacity=0.35,
                                   stroke_color=TEXT, stroke_width=2.0).next_to(jar_body, UP, buff=-0.03)
        micro = RoundedRectangle(width=0.55, height=0.5, corner_radius=0.06, fill_color=DYE, fill_opacity=0.38,
                                 stroke_color=TEXT, stroke_width=2.0).next_to(jar_body, RIGHT, buff=0.18).align_to(jar_body, DOWN)
        obj3 = VGroup(jar_body, jar_lid, micro)
        lab3 = T("food inspector", size=24, color=TEXT).next_to(obj3, DOWN, buff=0.24)
        g3 = VGroup(obj3, lab3).move_to([4.9, -0.5, 0])

        self.at("hospital lab technicians")
        self.play(FadeIn(g1, shift=UP * 0.15), run_time=0.55)
        self.at("clinicians")
        self.play(FadeIn(g2, shift=UP * 0.15), run_time=0.55)
        self.at("food inspectors")
        self.play(FadeIn(g3, shift=UP * 0.15), run_time=0.55)
        self.finish()


class S06ColCurve(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Start on High school -> hop to College
        tag = scope_tag("schematic")
        well = make_well(width=3.2, height=2.9, center=(-2.2, -0.45, 0), dye_opacity=0.18)
        self.add(badge, tag, well)

        self.at("how much target")
        badge_hop(self, badge, 2, run_time=0.6)

        self.at("measures absorbance")
        beam_top = Arrow([-2.2, 2.25, 0], [-2.2, well.y1 - 0.1, 0], color=TEXT, stroke_width=7, buff=0)
        beam_bot = Arrow([-2.2, well.y0 - 0.06, 0], [-2.2, -2.85, 0], color=TEXT, stroke_width=3.5,
                         stroke_opacity=0.55, buff=0)
        light_lab = T("light", size=24, color=TEXT).next_to(beam_top, RIGHT, buff=0.15)
        abs_val = ValueTracker(0.35)
        bar_bg = Rectangle(width=0.55, height=2.4, stroke_color=TEXT, stroke_width=2.2, fill_opacity=0.05).move_to([0.9, -0.45, 0])
        bar_fill = always_redraw(lambda: Rectangle(
            width=0.47,
            height=max(0.08, 2.32 * abs_val.get_value()),
            fill_color=DYE,
            fill_opacity=0.88,
            stroke_width=0,
        ).move_to([0.9, bar_bg.get_bottom()[1] + 0.04 + max(0.08, 2.32 * abs_val.get_value()) / 2, 0]))
        bar_lab = T("absorbance", size=26, color=TEXT).next_to(bar_bg, UP, buff=0.18)
        self.play(Create(beam_top), Create(beam_bot), FadeIn(light_lab), FadeIn(bar_bg), FadeIn(bar_fill), FadeIn(bar_lab), run_time=0.7)
        self.play(
            well.liquid.animate.set_fill(DYE, opacity=0.62),
            abs_val.animate.set_value(0.86),
            beam_bot.animate.set_stroke(opacity=0.22, width=2.2),
            run_time=1.3,
        )

        self.at("known concentrations of target")
        p, curve, dots = make_std_plot()
        # Show 5 known-concentration wells (pale -> deep GOLD) that collapse into the white dots
        mini_wells = VGroup()
        for i, x in enumerate(STD_XS):
            op = 0.04 + 0.72 * (std_curve(x) / 2.0)
            mw = make_well(width=0.66, height=0.82, center=(-5.5 + i * 0.92, -0.45, 0), dye_opacity=op)
            mini_wells.add(mw)
        bar_fill.clear_updaters()
        self.play(
            FadeOut(beam_top), FadeOut(beam_bot), FadeOut(light_lab), FadeOut(well),
            FadeOut(bar_bg), FadeOut(bar_fill), FadeOut(bar_lab),
            FadeIn(mini_wells),
            run_time=0.45,
        )
        self.play(Create(p), Create(curve), run_time=0.75)
        curve_lab = T("standard curve", size=26, color=TEXT, weight=BOLD).move_to(p.pt(38, 1.48))
        self.play(
            *[ReplacementTransform(mini_wells[i], dots[i]) for i in range(len(STD_XS))],
            FadeIn(curve_lab),
            run_time=1.0,
        )

        self.at("once antibodies fill up")
        # Brief saturation inset at left below badge
        inset_well = make_well(width=3.6, height=2.1, center=(-4.25, -0.6, 0), dye_opacity=0.52)
        ixs = np.linspace(inset_well.x0 + 0.72, inset_well.x1 - 0.72, 3)
        icaps, itargs, _ = build_sandwich_row(inset_well, ixs, scale=0.68, with_targets=(True, True, True))
        inset_lab = T("antibodies filled", size=24, color=ANTIBODY, weight=BOLD).next_to(inset_well, UP, buff=0.14)
        flat_seg = p.curve(std_curve, x0=40, x1=64, color=DYE, width=8)
        self.play(FadeIn(inset_well), FadeIn(icaps), FadeIn(itargs), FadeIn(inset_lab), Create(flat_seg), run_time=0.8)

        self.at("hard to tell apart")
        ring40 = Circle(radius=0.19, color=DYE, stroke_width=3.5).move_to(dots[3].get_center())
        ring60 = Circle(radius=0.19, color=DYE, stroke_width=3.5).move_to(dots[4].get_center())
        self.play(Create(ring40), Create(ring60), run_time=0.55)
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

        self.at("sample b")
        dark_b_col = "#221604"
        well_b = make_well(width=1.75, height=1.75, center=(-2.35, -0.1, 0), dye_opacity=0.0)
        well_b.liquid.set_fill(dark_b_col, opacity=0.96)
        meniscus_b = Line(
            [well_b.x0 + 0.05, well_b.liquid.get_top()[1], 0],
            [well_b.x1 - 0.05, well_b.liquid.get_top()[1], 0],
            color="#6E4E18",
            stroke_width=3.5,
        )
        lab_b = T("Sample B", size=24, color=TEXT).next_to(well_b, DOWN, buff=0.18)
        dark_tag = T("too dark to read reliably", size=22, color=DYE).next_to(well_b, UP, buff=0.15)
        self.play(FadeIn(well_b), FadeIn(meniscus_b), FadeIn(lab_b), FadeIn(dark_tag), run_time=0.6)

        self.at("one part b")
        cups = VGroup()
        for i in range(4):
            c = make_well(width=0.62, height=0.68, center=(-4.75 + i * 0.92, -2.35, 0), dye_opacity=0.0)
            if i == 0:
                c.liquid.set_fill(dark_b_col, opacity=0.96)
                cm = Line(
                    [c.x0 + 0.05, c.liquid.get_top()[1], 0],
                    [c.x1 - 0.05, c.liquid.get_top()[1], 0],
                    color="#6E4E18",
                    stroke_width=2.5,
                )
                c.add(cm)
            else:
                c.liquid.set_fill(TEXT, opacity=0.22)
            cups.add(c)
        cup_b_lab = T("1 B", size=22, color=DYE).next_to(cups[0], DOWN, buff=0.10)
        cup_c_lab = T("3 clear", size=22, color=TEXT).next_to(VGroup(cups[1], cups[2], cups[3]), DOWN, buff=0.10)
        self.play(FadeIn(cups), FadeIn(cup_b_lab), FadeIn(cup_c_lab), FadeOut(dark_tag), run_time=0.45)

        # Clearly lift, tilt, and pour each cup into Sample B well (lightening step by step)
        pour_pos = np.array([well_b.cx - 0.52, well_b.y1 + 0.42, 0])
        stream_colors = [dark_b_col, "#B8C4D4", "#B8C4D4", "#B8C4D4"]
        step_fills = [
            (dark_b_col, 0.96),
            ("#32250F", 0.90),
            ("#41341B", 0.72),
            (DYE, 0.32),
        ]
        new_lab_b = T("Sample B\n(1/4 strength)", size=24, color=TEXT, line_spacing=0.9).next_to(well_b, DOWN, buff=0.18)
        for i, c in enumerate(cups):
            self.play(c.animate.move_to(pour_pos).rotate(-PI * 0.34), run_time=0.26)
            stream = Line(
                [well_b.cx - 0.16, well_b.y1 + 0.12, 0],
                [well_b.cx - 0.16, well_b.liquid.get_top()[1] - 0.15, 0],
                color=stream_colors[i],
                stroke_width=5.5,
                stroke_opacity=0.88,
            )
            stream.layout_ok = True
            col_i, op_i = step_fills[i]
            anims = [
                Create(stream, run_time=0.16),
                well_b.liquid.animate(run_time=0.32).set_fill(col_i, opacity=op_i),
                c.liquid.animate(run_time=0.32).set_fill(opacity=0.02),
            ]
            if i == 3:
                anims.append(FadeOut(meniscus_b, run_time=0.32))
            self.play(*anims, run_time=0.34)
            self.play(FadeOut(stream), FadeOut(c), run_time=0.16)
        self.play(
            FadeOut(cup_b_lab), FadeOut(cup_c_lab),
            swap(lab_b, new_lab_b, run_time=0.5),
            run_time=0.5,
        )
        self.remove(cups)

        self.at("both then read")
        y10 = std_curve(10)
        pt10 = p.pt(10, y10)
        hguide = DashedLine(p.pt(0, y10), pt10, color=DYE, stroke_width=3, dash_length=0.12)
        vguide = DashedLine(pt10, p.pt(10, 0), color=DYE, stroke_width=3, dash_length=0.12)
        dot_a = Dot(pt10 + LEFT * 0.08, radius=0.11, color=TEXT, stroke_color=DYE, stroke_width=3)
        dot_b = Dot(pt10 + RIGHT * 0.08, radius=0.11, color=TEXT, stroke_color=DYE, stroke_width=3)
        ab_tag = T("A, B: 10 ng/mL", size=24, color=DYE, weight=BOLD).move_to(p.pt(36, 0.72))
        ab_ptr = Line(ab_tag.get_left() + LEFT * 0.08, pt10 + RIGHT * 0.2, color=DYE, stroke_width=2.5)
        ab_ptr.layout_ok = True
        self.play(Create(hguide), Create(vguide), FadeIn(dot_a), FadeIn(dot_b), Create(ab_ptr), FadeIn(ab_tag), run_time=1.0)

        self.at("which started")
        qc = question_card("Which started with more target, and how much?", max_w=9.2, left=-6.05, y=-3.12)
        self.play(FadeIn(qc), run_time=0.5)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Which started with more target, and how much?"
    CARD = {"max_w": 9.2, "left": -6.05, "y": -3.12}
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
        qc = question_card("Which started with more target, and how much?", max_w=9.2, left=-6.05, y=-3.12)
        self.add(badge, tag, p, curve, dots, curve_lab, well_a, lab_a, well_b, lab_b, hguide, vguide, dot_a, dot_b, ab_ptr, ab_tag, qc)

        self.at("sample b")
        self.play(FadeOut(qc), lab_b.animate.set_color(DYE), run_time=0.45)

        self.at("sample a was undiluted")
        a_res = M("A: 10 ng/mL", size=24, color=TEXT).next_to(well_a, UP, buff=0.16)
        self.play(FadeIn(a_res), run_time=0.45)

        self.at("if both behave like the standards")
        assume = T("assumes samples behave like the standards", size=22, color=TEXT).move_to([-3.65, -3.36, 0])
        self.play(FadeIn(assume), run_time=0.45)

        self.at("10 times 4 gives 40")
        orig_hdr = T("Original B", size=24, color=DYE, weight=BOLD).move_to([-2.35, -2.32, 0])
        t1 = M("10", size=30, color=TEXT)
        t2 = M(" × 4", size=30, color=TEXT)
        t3 = M(" = 40 ng/mL", size=30, color=DYE)
        eq = VGroup(t1, t2, t3).arrange(RIGHT, buff=0.05).next_to(orig_hdr, DOWN, buff=0.08)
        self.play(FadeIn(orig_hdr), FadeIn(t1), run_time=0.3)
        self.play(FadeIn(t2), run_time=0.35)
        self.play(FadeIn(t3), run_time=0.45)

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
        tag = scope_tag("schematic")
        well = make_well(width=7.4, height=3.85, center=(-1.55, -0.65, 0), dye_opacity=0.20)
        xs = np.linspace(well.x0 + 1.25, well.x1 - 1.25, 3)
        caps, targs, dets = build_sandwich_row(well, xs, scale=0.86, with_targets=(True, True, False),
                                               with_detectors=True, with_enzymes=True)
        self.add(badge, tag, well, caps, targs, dets)

        self.at("look")
        la = make_target(scale=0.86, color=LOOKALIKE, lookalike=True)
        la.move_to([xs[2], well.y1 - 0.35, 0])
        la_lab = T("look-alike", size=24, color=LOOKALIKE, weight=BOLD).move_to([xs[2], well.y0 - 0.34, 0])
        self.play(FadeIn(la), FadeIn(la_lab), run_time=0.45)
        self.play(la.animate.move_to([xs[2], caps[2].get_top()[1] + la.height * 0.24, 0]), run_time=0.65)
        la_det = make_antibody(scale=0.86, detector=True, with_enzyme=True)
        la_det.move_to([xs[2], la.get_top()[1] + la_det.height * 0.35, 0])
        self.play(FadeIn(la_det, shift=DOWN * 0.4), run_time=0.5)
        make_enzyme_reaction_dots(self, [la_det.enzyme.get_center()], n_per_enzyme=3, run_time=1.0, seed=61,
                                  convert_to_gold=True, well=well, final_dye_opacity=0.38)

        self.at("reports what antibodies recognize")
        rec_lab = T("counts what antibodies recognize", size=26, color=TEXT, weight=BOLD).move_to([well.cx, well.y1 + 0.34, 0])
        self.play(FadeIn(rec_lab), run_time=0.5)

        self.at("whether the caught molecules are active")
        # Schematic receptor at right with TEAL target beside it and '?' over response
        rec_arc = Arc(radius=0.55, start_angle=PI, angle=PI, stroke_color=TEXT, stroke_width=6).move_to([4.4, -0.35, 0])
        rec_stem = Line([4.4, -0.9, 0], [4.4, -1.65, 0], stroke_color=TEXT, stroke_width=6)
        rec_t = make_target(scale=0.8).move_to([4.4, 0.25, 0])
        rec_q = T("?", size=42, color=DYE, weight=BOLD).move_to([4.95, -1.25, 0])
        rec_lbl = T("activity untested", size=24, color=TEXT).move_to([4.4, -2.05, 0])
        self.play(Create(rec_arc), Create(rec_stem), FadeIn(rec_t), FadeIn(rec_q), FadeIn(rec_lbl), run_time=0.7)

        self.at("surprising results")
        la_stack = VGroup(la, la_det)
        self.play(la_stack.animate.scale(1.12), run_time=0.35, rate_func=there_and_back)
        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        ab = make_antibody(scale=1.35, detector=False).move_to([-4.6, -0.5, 0])
        self.add(badge, tag, ab)

        # 1. Blood typing: clumped vs evenly spread pale discs
        w_clump = make_well(width=1.05, height=1.05, center=(-1.85, -0.45, 0), dye_opacity=0.04, fill_level=0.88)
        d_clump = VGroup(*[Dot(w_clump.get_center() + p, radius=0.075, color=TEXT)
                           for p in ([0, 0, 0], [0.12, 0.08, 0], [-0.11, 0.07, 0], [0.02, -0.13, 0], [-0.09, -0.10, 0])])
        w_even = make_well(width=1.05, height=1.05, center=(-0.6, -0.45, 0), dye_opacity=0.04, fill_level=0.88)
        d_even = VGroup(*[Dot(w_even.get_center() + p, radius=0.075, color=TEXT)
                          for p in ([-0.25, 0.2, 0], [0.22, 0.24, 0], [0, -0.02, 0], [-0.22, -0.22, 0], [0.26, -0.2, 0])])
        obj1 = VGroup(w_clump, d_clump, w_even, d_even)
        l1 = T("blood typing", size=24, color=TEXT).next_to(obj1, DOWN, buff=0.26)
        g1 = VGroup(obj1, l1)

        # 2. Hormone pulses: pulsing wave above row of tiny wells
        wave = FunctionGraph(lambda x: 0.36 * np.abs(np.sin(x * 2.2)), x_range=[-1.15, 1.15],
                             color=DYE, stroke_width=4).move_to([2.1, 0.05, 0])
        tiny_wells = VGroup(*[
            make_well(width=0.38, height=0.45, center=(1.25 + i * 0.56, -0.7, 0), dye_opacity=0.12 + 0.25 * (i % 2))
            for i in range(4)
        ])
        obj2 = VGroup(wave, tiny_wells)
        l2 = T("hormone pulses", size=24, color=TEXT).next_to(obj2, DOWN, buff=0.26)
        g2 = VGroup(obj2, l2)

        # 3. Western blot: vertical membrane strip with lit horizontal bands
        mem = RoundedRectangle(width=0.95, height=1.85, corner_radius=0.08, fill_color=TEXT, fill_opacity=0.12,
                               stroke_color=TEXT, stroke_width=2.5).move_to([5.0, -0.4, 0])
        bands = VGroup(
            Line([4.68, 0.12, 0], [5.32, 0.12, 0], color=ANTIBODY, stroke_width=8),
            Line([4.68, -0.28, 0], [5.32, -0.28, 0], color=DYE, stroke_width=6),
            Line([4.68, -0.78, 0], [5.32, -0.78, 0], color=TARGET, stroke_width=7),
        )
        obj3 = VGroup(mem, bands)
        l3 = T("western blot", size=24, color=TEXT).next_to(obj3, DOWN, buff=0.26)
        g3 = VGroup(obj3, l3)

        self.at("blood typing")
        self.play(FadeIn(g1, shift=UP * 0.15), run_time=0.55)
        self.at("hormone pulses")
        self.play(FadeIn(g2, shift=UP * 0.15), run_time=0.55)
        self.at("western blot")
        self.play(FadeIn(g3, shift=UP * 0.15), run_time=0.55)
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
        # Magnify middle sandwich slightly
        caps[1].scale(1.18)
        targs[1].scale(1.18).move_to([xs[1], caps[1].get_top()[1] + targs[1].height * 0.24, 0])
        dets[1].scale(1.18).move_to([xs[1], targs[1].get_top()[1] + dets[1].height * 0.35, 0])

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
