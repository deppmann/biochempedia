# COLOUR MAP (one colour per concept for the entire film):
#   TEAL   = #3FB8C0   target neuron group (left) and its spikes
#   VIOLET = #A67BF5   second neuron group (right) and its recorded spikes / traces / bars
#   STIM   = #F58C3B   (ORANGE) stimulation equipment, electrode, coil, applied current, fields
#   WARN   = #FC6255   (RED) warning / confound / alternative-explanation question marks
#   GREY   = #8B93A1   neutral non-target background fibers, skull outline, axes
#   TEXT   = #E8EAF0   high-contrast neutral labels, measurement windows, recording electrode body
#   GOLD   = #D4A843   level ladder active rung and level label
#   BG     = #0f1117   background
#
# CARRIED WORLD:
#   A schematic cross-section of brain tissue filling most of the frame: TEAL target neuron
#   fibers at left, VIOLET second neuron group at right, neutral GREY background fibers across
#   the map, never showing an unproven direct connection between TEAL and VIOLET.
#   Every curve, pulse, field gradient, tick train, and bar height is computed deterministically
#   from fixed seeds / formulas (or explicitly labelled "schematic" where qualitative).
#
# SCENE-BY-SCENE MOTION PLAN (what changes and what it is computed from):
#   s00_g7_hook       - Traveling pulses move along TEAL and VIOLET fiber curves (parametric paths)
#                       together; TEAL bracket forms, then a "?" appears between the groups.
#   s01_title         - Standard TitleCard ("Methods Library" / film title).
#   s02_g7_analogy    - Temporary doorbell circuit: ORANGE button depresses, pulse travels wire,
#                       VIOLET bell swings once. Removed; tissue map returns with ORANGE pulse
#                       triggering TEAL spikes while VIOLET stays at baseline with "behavior?".
#   s03_hs_electrical - Hex hops Grade 7 -> High school. TEAL spike travels; insulated ORANGE
#                       electrode lowers with soft exponentially fading field + return conductor.
#                       Zooms into a single fiber membrane (two lines) with computed schematic
#                       voltage trace rising to threshold and firing a TEAL spike.
#   s04_hs_magnetic   - Pulls back; electrode lifts; skull band appears with ORANGE figure-eight
#                       coil outside. Sinusoidal changing field grows dashed magnetic loops and
#                       solid curved induced-current arrows; superficial TEAL fibers fire spikes;
#                       graded surface patch glows once and fades with depth.
#   s05_hs_uses       - Three small labelled object icons pop in over the tissue map in sequence:
#                       neuroscientist (stimulating+recording probes), audiologist (implant array),
#                       neurologist (deep electrode + pulse generator), then clear together.
#   s06_col_readout   - Hex hops High school -> College. White recording electrode placed at VIOLET;
#                       live VIOLET trace below with ORANGE pulse, shaded Interference interval,
#                       equal measurement windows, ticks tied to traveling spikes; one window
#                       briefly stretches to grab extra ticks, then restores equal width.
#   s07_col_predict   - Repeated interleaved trials (Current off / Current on) with live spike
#                       pulses sorting VIOLET ticks into two equal-window panels from fixed arrays.
#   s08_pause         - PredictPause holding the exact two panels and question with countdown ring.
#   s09_col_answer    - Highlights ticks in a Current-on row, matching window edges, writes
#                       "rate = spikes ÷ time", draws VIOLET bars whose heights are computed as
#                       mean(row_counts)/window_width, highlights electrode + Current-on bar,
#                       then places white "?" between TEAL and VIOLET.
#   s10_grad_control  - Hex hops College -> Graduate. Side-by-side Real pulses vs Matched control
#                       coils above skull bands. Identical white sound ripples + contact taps on
#                       both; ORANGE induced-current arrows only in Real pulses. Below, computed
#                       equal-window VIOLET traces show baseline control then mild-rise control
#                       flagged with RED "?".
#   s11_grad_spread   - Enlarged map with ORANGE electrode and graded field exp(-r/lam) reaching
#                       neighboring and passing GRAY fibers. Spikes travel in TEAL + GRAY fibers;
#                       dotted possible routes lead to rising VIOLET trace; RED "?" flashes;
#                       white pin marks electrode site.
#   s12_grad_needed   - "Selective tests": first drives TEAL only with VIOLET open "?"; resets to
#                       baseline; then "Activity silenced" panel stops TEAL spikes only while
#                       VIOLET baseline trace continues with "?".
#   s13_grad_enabled  - Two small animated objects beside map: moving-dot patch (fixed RNG drift)
#                       with two choice arrows ("Motion decisions"), and ORANGE retinal electrode
#                       grid with elongated light shape ("Artificial vision").
#   s14_close         - Corner badge expands into full HopLadder at frame left while tissue map
#                       with ORANGE electrode, "Which cells fired?", and paired VIOLET readouts
#                       sits at right. Rungs 0..3 fill on the exact cues.
#   s15_end           - Standard EndCard with exact endLine.

import numpy as np
from bp_parts import *
from bp_ladder import HopLadder, fit_width

# Palette aliases
STIM = "#F58C3B"      # ORANGE: stimulation equipment, current, pulses, fields
VIOLET = "#A67BF5"    # VIOLET: second neuron group and its activity/readouts
WARN = RED            # RED: warning / confound cues
SKULL_COL = "#C8CCD6" # pale band for skull section

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]

# Fixed trial spike times (normalized in [0, 1] inside the measurement window) for s06-s09
# Used identically across s07_col_predict, s08_pause, and s09_col_answer so bars match ticks.
OFF_TRIALS = [
    [0.18, 0.72],
    [0.44],
    [0.26, 0.81],
    [0.58],
]
ON_TRIALS = [
    [0.10, 0.28, 0.49, 0.68, 0.88],
    [0.14, 0.36, 0.60, 0.84],
    [0.09, 0.24, 0.42, 0.61, 0.79],
    [0.12, 0.29, 0.46, 0.63, 0.77, 0.91],
]
# Window width (in arbitrary unit "time") for rate = mean_count / WIN_W
WIN_W = 1.0


# ------------------------------------------------------------------ shared helpers
def _safe_tag(text="schematic"):
    """High-contrast scope tag in the bottom-right corner."""
    return scope_tag(text, size=22, color=TEXT)


def level_badge(level_index=0):
    """Mini hop ladder badge inside x [-6.3, -3.6], y [1.7, 3.5] with Hex standing on the rung.
    Never moves unless a hop is explicitly animated via hop_badge()."""
    x_mid = -5.92
    half = 0.20
    y_bot = 2.02
    spacing = 0.40
    top = y_bot + 3 * spacing

    rails = VGroup(
        Line([x_mid - half, y_bot - 0.14, 0], [x_mid - half, top + 0.22, 0], color=TEXT, stroke_width=3.2),
        Line([x_mid + half, y_bot - 0.14, 0], [x_mid + half, top + 0.22, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x_mid - half, y_bot + i * spacing, 0], [x_mid + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line([x_mid - half * 0.85, y_bot + level_index * spacing, 0],
                [x_mid + half * 0.85, y_bot + level_index * spacing, 0],
                color=GOLD, stroke_width=5.0)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hx = hex_mascot(0.36)
    hx.move_to([x_mid, y_bot + level_index * spacing + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=28, color=GOLD, weight=BOLD)
    fit_width(label, 1.85)
    label.move_to([-5.54, y_bot + level_index * spacing + 0.18, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.62:
        label.align_to([-3.62, 0, 0], RIGHT)
    if label.get_top()[1] > 3.45:
        label.align_to([0, 3.45, 0], UP)

    g = VGroup(rails, rungs, gold, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = label
    g.x_mid = x_mid
    g.half = half
    g.y_bot = y_bot
    g.spacing = spacing
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung, moving the gold bar, and swapping the level name."""
    y_new = badge.y_bot + new_level * badge.spacing
    new_lab = T(LEVEL_NAMES[new_level], size=28, color=GOLD, weight=BOLD)
    fit_width(new_lab, 1.85)
    new_lab.move_to([-5.54, y_new + 0.18, 0], aligned_edge=LEFT)
    if new_lab.get_right()[0] > -3.62:
        new_lab.align_to([-3.62, 0, 0], RIGHT)
    if new_lab.get_top()[1] > 3.45:
        new_lab.align_to([0, 3.45, 0], UP)
    badge.level_index = new_level
    target_hex = np.array([badge.x_mid, y_new + badge.hex.height / 2 + 0.03, 0])
    target_gold = np.array([badge.x_mid, y_new, 0])
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to(target_gold),
        FadeOut(badge.label, run_time=run_time * 0.4),
        FadeIn(new_lab, run_time=run_time * 0.55),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_lab
    badge.submobjects[4] = new_lab
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)


def fiber_curve(p0, p1, bow=0.35, color=GREY, width=3.5, opacity=0.55):
    """Smooth quadratic Bezier-like neuron fiber."""
    p0 = np.array(p0, dtype=float)
    p1 = np.array(p1, dtype=float)
    mid = (p0 + p1) / 2.0 + np.array([0.0, bow, 0.0])
    c = CubicBezier(p0, (p0 + mid) / 2.0, (mid + p1) / 2.0, p1)
    c.set_stroke(color=color, width=width, opacity=opacity)
    c.layout_ok = True
    return c


def build_tissue_map(center=(0.0, -0.35, 0.0), scale=1.0, show_bg=True,
                     teal_w=5.0, violet_w=5.0, bg_opacity=0.42):
    """Build the carried schematic brain-tissue map.
    Returns VGroup with attributes:
      .teal_fibers, .violet_fibers, .gray_fibers, .bg_box, .teal_center, .violet_center
    """
    cx, cy, _ = center
    g = VGroup()

    bg_box = RoundedRectangle(
        corner_radius=0.28, width=11.4 * scale, height=4.4 * scale,
        stroke_color=GREY, stroke_width=2.0, stroke_opacity=0.45,
        fill_color="#171b26", fill_opacity=0.72,
    ).move_to(center)
    bg_box.layout_ok = True
    if show_bg:
        g.add(bg_box)

    gray_fibers = VGroup()
    gray_specs = [
        ((-5.2, 1.55), (-0.4, 1.65), 0.35),
        ((0.4, 1.60), (5.2, 1.35), -0.30),
        ((-5.3, -1.55), (0.3, -1.70), -0.28),
        ((-0.3, -1.65), (5.1, -1.45), 0.28),
        ((-5.0, 0.15), (-0.2, 0.35), -0.22),
        ((0.2, -0.25), (5.0, -0.05), 0.24),
        ((-1.2, 1.75), (1.3, 1.15), -0.22),
        ((-1.3, -1.25), (1.2, -1.75), 0.20),
    ]
    for p0, p1, bow in gray_specs:
        f = fiber_curve(
            [cx + p0[0] * scale, cy + p0[1] * scale, 0],
            [cx + p1[0] * scale, cy + p1[1] * scale, 0],
            bow=bow * scale, color=GREY, width=2.8 * scale, opacity=bg_opacity,
        )
        gray_fibers.add(f)
    g.add(gray_fibers)

    teal_fibers = VGroup()
    teal_specs = [
        ((-4.6, 0.92), (-1.1, 1.05), 0.24),
        ((-4.8, 0.42), (-0.95, 0.50), -0.18),
        ((-4.7, -0.12), (-1.05, -0.02), 0.20),
        ((-4.5, -0.68), (-1.15, -0.62), -0.20),
        ((-4.6, -1.18), (-1.0, -1.08), 0.16),
    ]
    for p0, p1, bow in teal_specs:
        f = fiber_curve(
            [cx + p0[0] * scale, cy + p0[1] * scale, 0],
            [cx + p1[0] * scale, cy + p1[1] * scale, 0],
            bow=bow * scale, color=TEAL, width=teal_w * scale, opacity=0.92,
        )
        teal_fibers.add(f)
    g.add(teal_fibers)

    violet_fibers = VGroup()
    violet_specs = [
        ((1.1, 1.02), (4.7, 0.92), -0.22),
        ((0.95, 0.48), (4.85, 0.42), 0.18),
        ((1.05, -0.05), (4.75, -0.12), -0.20),
        ((1.15, -0.60), (4.60, -0.66), 0.20),
        ((1.0, -1.10), (4.65, -1.15), -0.16),
    ]
    for p0, p1, bow in violet_specs:
        f = fiber_curve(
            [cx + p0[0] * scale, cy + p0[1] * scale, 0],
            [cx + p1[0] * scale, cy + p1[1] * scale, 0],
            bow=bow * scale, color=VIOLET, width=violet_w * scale, opacity=0.92,
        )
        violet_fibers.add(f)
    g.add(violet_fibers)

    g.bg_box = bg_box
    g.teal_fibers = teal_fibers
    g.violet_fibers = violet_fibers
    g.gray_fibers = gray_fibers
    g.teal_center = np.array([cx - 2.85 * scale, cy - 0.05 * scale, 0.0])
    g.violet_center = np.array([cx + 2.85 * scale, cy - 0.05 * scale, 0.0])
    return g


def pulse_anims(fibers, color, run_time=0.85, radius=0.11, lag=0.06, scene=None):
    """Build traveling pulse animations along each fiber in `fibers`.
    Each pulse dot is created, travels 0->1, and fades cleanly."""
    anims = []
    for i, f in enumerate(fibers):
        d = Dot(radius=radius, color=color).move_to(f.point_from_proportion(0))
        d.set_stroke(color=TEXT, width=1.6)
        d.layout_ok = True
        glow = Dot(radius=radius * 2.0, color=color, fill_opacity=0.28).move_to(d.get_center())
        glow.layout_ok = True
        grp = VGroup(glow, d)
        seq = Succession(
            Wait(i * lag),
            FadeIn(grp, run_time=0.06),
            MoveAlongPath(grp, f, run_time=run_time, rate_func=linear),
            FadeOut(grp, run_time=0.08),
        )
        anims.append(seq)
    return AnimationGroup(*anims)


def make_electrode(tip_pos, length=2.4, angle=-0.32, color=STIM, tip_len=0.24):
    """Insulated fine electrode shaft with only its tip exposed."""
    tip = np.array(tip_pos, dtype=float)
    d = np.array([np.sin(angle), np.cos(angle), 0.0])
    shaft_start = tip + d * tip_len
    shaft_end = tip + d * length
    lead_end = shaft_end + np.array([0.0, 0.35, 0.0])

    # Insulation jacket (solid white sheath with continuous orange core layered above)
    ins = Line(shaft_start, shaft_end, color=TEXT, stroke_width=11.0)
    core = Line(tip, shaft_end, color=color, stroke_width=5.8)
    lead = Line(shaft_end - d * 0.04, lead_end, color=color, stroke_width=4.6)
    exposed = Line(tip, shaft_start + d * 0.04, color=color, stroke_width=8.0)
    exposed_dot = Dot(tip, radius=0.07, color=color)
    ins.set_z_index(1)
    core.set_z_index(2)
    lead.set_z_index(2)
    exposed.set_z_index(2)
    exposed_dot.set_z_index(3)
    for m in (ins, core, lead, exposed, exposed_dot):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True
    g = VGroup(ins, core, lead, exposed, exposed_dot)
    g.tip_pos = tip
    g.top_pos = lead_end
    return g


def make_field_rings(center, max_r=1.85, n=26, color=STIM, peak_alpha=0.45, lam=0.85):
    """Smooth graded field radiating from `center` fading exponentially with distance: exp(-r / lam).
    Uses many low-opacity concentric disks so there is no sharp outer edge or bullseye banding."""
    g = VGroup()
    layers = max(n, 24)
    # Normalize per-layer opacity so overlapping sum feels soft and continuous
    per_scale = 3.2 / layers
    for i in range(layers, 0, -1):
        r = max_r * i / layers
        alpha = float(np.clip(peak_alpha * per_scale * np.exp(-r / lam), 0.008, 0.14))
        c = Circle(radius=r, stroke_width=0, fill_color=color, fill_opacity=alpha).move_to(center)
        c.layout_ok = True
        g.add(c)
    return g


def make_recording_electrode(tip_pos, length=2.2, angle=0.30):
    """Neutral white recording electrode body."""
    tip = np.array(tip_pos, dtype=float)
    d = np.array([np.sin(angle), np.cos(angle), 0.0])
    shaft_start = tip + d * 0.20
    shaft_end = tip + d * length
    body = Line(shaft_start, shaft_end, color=TEXT, stroke_width=9.0)
    exposed = Line(tip, shaft_start, color=VIOLET, stroke_width=5.5)
    tip_dot = Dot(tip, radius=0.06, color=VIOLET)
    for m in (body, exposed, tip_dot):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True
    g = VGroup(body, exposed, tip_dot)
    g.tip_pos = tip
    g.top_pos = shaft_end
    return g


def make_tms_coil(center, scale=1.0, color=STIM):
    """Figure-eight TMS coil: two horizontal overlapping loops with inner windings
    and a thin flexible cable exiting sideways from the outer left rim."""
    c = np.array(center, dtype=float)
    l_pos = c + LEFT * 0.48 * scale
    r_pos = c + RIGHT * 0.48 * scale

    casing = RoundedRectangle(
        corner_radius=0.52 * scale, width=2.16 * scale, height=1.18 * scale,
        stroke_color=color, stroke_width=4.5 * scale, stroke_opacity=0.85,
        fill_color=color, fill_opacity=0.10,
    ).move_to(c)
    l_outer = Circle(radius=0.46 * scale, color=color, stroke_width=7.5 * scale,
                     fill_color=color, fill_opacity=0.08).move_to(l_pos)
    r_outer = Circle(radius=0.46 * scale, color=color, stroke_width=7.5 * scale,
                     fill_color=color, fill_opacity=0.08).move_to(r_pos)
    l_inner = Circle(radius=0.28 * scale, color=color, stroke_width=3.2 * scale,
                     fill_opacity=0).move_to(l_pos)
    r_inner = Circle(radius=0.28 * scale, color=color, stroke_width=3.2 * scale,
                     fill_opacity=0).move_to(r_pos)
    # Thin angled power cord exiting cleanly from the outer-left edge (no central vertical handle)
    cord_start = c + np.array([-1.08 * scale, 0.06 * scale, 0.0])
    cord = CubicBezier(
        cord_start,
        cord_start + np.array([-0.55 * scale, 0.08 * scale, 0.0]),
        cord_start + np.array([-0.68 * scale, 0.48 * scale, 0.0]),
        cord_start + np.array([-1.05 * scale, 0.62 * scale, 0.0]),
    ).set_stroke(color=color, width=5.0 * scale)
    plug = RoundedRectangle(
        corner_radius=0.04 * scale, width=0.24 * scale, height=0.18 * scale,
        stroke_color=color, stroke_width=2.5 * scale, fill_color=color, fill_opacity=0.75,
    ).move_to(cord_start)
    for m in (casing, l_outer, r_outer, l_inner, r_inner, cord, plug):
        m.layout_ok = True
    g = VGroup(casing, l_outer, r_outer, l_inner, r_inner, cord, plug)
    return g


def make_skull_band(center, width=10.6, height=0.42):
    """Pale flat band representing a section of skull above the neural tissue."""
    b = RoundedRectangle(
        corner_radius=0.10, width=width, height=height,
        stroke_color=SKULL_COL, stroke_width=2.5,
        fill_color=SKULL_COL, fill_opacity=0.24,
    ).move_to(center)
    b.layout_ok = True
    return b


def spike_train_curve(x0, x1, y_base, spike_fracs, color=VIOLET, width=3.2, amp=0.52):
    """Build a schematic voltage trace VMobject with crisp upward spikes at `spike_fracs`."""
    n = 260
    xs = np.linspace(x0, x1, n)
    ys = np.full(n, y_base, dtype=float)
    w_s = 0.012 * (x1 - x0)
    for sf in spike_fracs:
        xc = x0 + sf * (x1 - x0)
        ys += amp * np.exp(-((xs - xc) / w_s) ** 2) - 0.14 * amp * np.exp(-((xs - (xc + w_s * 1.4)) / (w_s * 1.2)) ** 2)
    pts = [np.array([x, y, 0.0]) for x, y in zip(xs, ys)]
    m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
    m.set_points_as_corners(pts)
    m.layout_ok = True
    return m


# ------------------------------------------------------------------ S00 Hook
class S00G7Hook(SpokenScene):
    def construct(self):
        tmap = build_tissue_map(center=(0.0, -0.22, 0.0), scale=1.08)
        tag = _safe_tag("schematic")

        teal_lab = T("Target group", size=28, color=TEAL, weight=BOLD).move_to(
            [tmap.teal_center[0], tmap.bg_box.get_top()[1] + 0.30, 0.0]
        )
        violet_lab = T("Second group", size=28, color=VIOLET, weight=BOLD).move_to(
            [tmap.violet_center[0] - 0.1, tmap.bg_box.get_top()[1] + 0.30, 0.0]
        )

        self.add(tmap, tag)
        self.play(
            FadeIn(teal_lab), FadeIn(violet_lab),
            pulse_anims(tmap.teal_fibers[:2], TEAL, run_time=0.95, lag=0.08),
            pulse_anims(tmap.violet_fibers[:2], VIOLET, run_time=0.95, lag=0.08),
        )

        self.at("send signals together")
        self.play(
            pulse_anims(tmap.teal_fibers, TEAL, run_time=1.25, lag=0.07),
            pulse_anims(tmap.violet_fibers, VIOLET, run_time=1.25, lag=0.07),
        )

        self.at("find out what")
        bracket = Brace(tmap.teal_fibers, DOWN, color=TEAL, buff=0.14)
        bracket.layout_ok = True
        b_lab = T("What does this group cause?", size=28, color=TEXT).move_to(
            [tmap.teal_center[0] + 0.25, tmap.bg_box.get_bottom()[1] - 0.34, 0.0]
        )
        qmark = T("?", size=64, color=GOLD, weight=BOLD).move_to([0.0, -0.22, 0.0])
        self.play(
            Create(bracket),
            FadeIn(b_lab),
            FadeIn(qmark, scale=1.25),
            pulse_anims(tmap.teal_fibers, TEAL, run_time=1.1, lag=0.06),
            pulse_anims(tmap.violet_fibers, VIOLET, run_time=1.1, lag=0.06),
        )
        self.finish()


# ------------------------------------------------------------------ S01 Title
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Electrical and Magnetic Brain Stimulation"


# ------------------------------------------------------------------ S02 Analogy
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = _safe_tag("schematic")
        tmap = build_tissue_map(center=(0.0, -0.82, 0.0), scale=0.86)
        tmap.set_opacity(0.28)

        # Temporary doorbell schematic on an opaque card so dimmed fibers never cut through labels
        db_card = RoundedRectangle(
            corner_radius=0.22, width=9.4, height=2.95,
            stroke_color=GREY, stroke_width=2.0, fill_color=BG, fill_opacity=0.94,
        ).move_to([0.0, 0.38, 0.0])
        db_card.layout_ok = True

        btn_base = RoundedRectangle(corner_radius=0.14, width=1.1, height=1.25, color=TEXT,
                                    stroke_width=3.5, fill_color="#1d2230", fill_opacity=0.95).move_to([-3.3, 0.50, 0])
        btn_cap = RoundedRectangle(corner_radius=0.12, width=0.58, height=0.58, color=STIM,
                                   stroke_width=3, fill_color=STIM, fill_opacity=0.9).move_to([-3.3, 0.50, 0])
        btn_lbl = T("Button", size=26, color=STIM).next_to(btn_base, DOWN, buff=0.18)

        wire = Line([-2.75, 0.50, 0], [2.25, 0.50, 0], color=STIM, stroke_width=5)
        wire_lbl = T("Electrical signal", size=26, color=TEXT).move_to([-0.25, 1.12, 0])

        bell_arc = Arc(radius=0.65, start_angle=0.15, angle=PI - 0.3, color=VIOLET, stroke_width=6).move_to([2.9, 0.60, 0])
        bell_base = Line([2.25, 0.35, 0], [3.55, 0.35, 0], color=VIOLET, stroke_width=6)
        bell_clapper = Dot([2.9, 0.27, 0], radius=0.14, color=VIOLET)
        bell_top = Dot([2.9, 1.29, 0], radius=0.10, color=VIOLET)
        bell = VGroup(bell_arc, bell_base, bell_clapper, bell_top)
        bell_lbl = T("Bell", size=26, color=VIOLET).next_to(bell_base, DOWN, buff=0.28)
        doorbell_group = VGroup(db_card, btn_base, btn_cap, btn_lbl, wire, wire_lbl, bell, bell_lbl)

        self.add(tmap, badge, tag)
        self.play(FadeIn(doorbell_group), run_time=0.8)

        self.at("pressing a doorbell")
        self.play(btn_cap.animate.scale(0.82), run_time=0.28)
        self.play(btn_cap.animate.scale(1.0 / 0.82), run_time=0.28)

        # Gentle preview pulse on the button-to-wire edge while transitioning to the next phrase
        self.at("starts an electrical signal")
        sig = VGroup(
            Dot(radius=0.22, color=STIM, fill_opacity=0.28).move_to(wire.get_start()),
            Dot(radius=0.12, color=STIM).move_to(wire.get_start()),
        )
        sig.layout_ok = True
        self.play(FadeIn(sig, run_time=0.06), MoveAlongPath(sig, wire, run_time=1.35, rate_func=linear))
        self.play(FadeOut(sig, run_time=0.08))

        self.at("rings in response")
        ring_l = Arc(radius=0.88, start_angle=2.3, angle=0.7, color=VIOLET, stroke_width=3.5).move_to([2.25, 0.77, 0])
        ring_r = Arc(radius=0.88, start_angle=0.15, angle=0.7, color=VIOLET, stroke_width=3.5).move_to([3.55, 0.77, 0])
        self.play(
            Rotate(bell, 0.16, about_point=[2.9, 1.29, 0]),
            FadeIn(ring_l), FadeIn(ring_r),
            run_time=0.22,
        )
        self.play(Rotate(bell, -0.32, about_point=[2.9, 1.29, 0]), run_time=0.22)
        self.play(Rotate(bell, 0.16, about_point=[2.9, 1.29, 0]), FadeOut(ring_l), FadeOut(ring_r), run_time=0.22)

        # Remove doorbell before restoring neural groups
        self.at("scientists start signals")
        tmap_full = build_tissue_map(center=(0.0, -0.45, 0.0), scale=1.02)
        self.play(FadeOut(doorbell_group, run_time=0.45), ReplacementTransform(tmap, tmap_full, run_time=0.55))
        tmap = tmap_full

        stim_dot = Dot(radius=0.16, color=STIM).move_to(tmap.teal_fibers[2].get_left() + LEFT * 0.7)
        stim_glow = make_field_rings(tmap.teal_fibers[2].get_left() + LEFT * 0.15, max_r=0.95, n=4, peak_alpha=0.40, lam=0.5)
        self.play(FadeIn(stim_dot), FadeIn(stim_glow), run_time=0.35)
        self.play(pulse_anims(tmap.teal_fibers, TEAL, run_time=1.05, lag=0.06))

        self.at("called neurons")
        neurons_lbl = T("neurons", size=28, color=TEAL, weight=BOLD).move_to(
            [tmap.teal_center[0], tmap.bg_box.get_top()[1] + 0.28, 0.0]
        )
        self.play(FadeIn(neurons_lbl), FadeOut(stim_glow, run_time=0.4), FadeOut(stim_dot, run_time=0.4))

        self.at("other cells")
        self.play(
            pulse_anims(tmap.teal_fibers, TEAL, run_time=0.9, lag=0.06),
            pulse_anims([tmap.violet_fibers[1], tmap.violet_fibers[3]], VIOLET, run_time=0.9, lag=0.16),
        )

        self.at("or behavior")
        beh_tag = boxed_label("behavior?", color=TEXT, size=26, stroke=2.5, fill_opacity=0.22).move_to(
            [tmap.violet_center[0], tmap.bg_box.get_top()[1] + 0.34, 0.0]
        )
        qmark = T("?", size=56, color=TEXT, weight=BOLD).move_to([0.0, -0.45, 0.0])
        self.play(FadeIn(beh_tag), FadeIn(qmark), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S03 HS Electrical
class S03HsElectrical(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = _safe_tag("schematic")
        tmap = build_tissue_map(center=(0.0, -0.45, 0.0), scale=1.02)

        self.add(tmap, badge, tag)

        # Cue: Hex hops to High school on "neurons send brief"
        self.at("neurons send brief")
        hop_badge(self, badge, 1, run_time=0.6)
        self.play(pulse_anims([tmap.teal_fibers[1], tmap.teal_fibers[3]], TEAL, run_time=0.9, lag=0.1))

        self.at("called spikes")
        spike_lbl = T("spike", size=28, color=TEAL, weight=BOLD).move_to(
            [tmap.teal_center[0], tmap.bg_box.get_top()[1] + 0.28, 0.0]
        )
        self.play(FadeIn(spike_lbl), pulse_anims([tmap.teal_fibers[1]], TEAL, run_time=1.0, radius=0.13))

        self.at("electrical microstimulation")
        tip_pos = np.array([-1.95, -0.30, 0.0])
        elec = make_electrode(tip_pos, length=2.4, angle=-0.28)
        elec_start = elec.copy().shift(UP * 1.45)
        return_pad = RoundedRectangle(
            corner_radius=0.06, width=1.1, height=0.22,
            stroke_color=STIM, stroke_width=2.5, fill_color=STIM, fill_opacity=0.5,
        ).move_to([4.5, -2.25, 0.0])
        return_lbl = T("return", size=22, color=TEXT).next_to(return_pad, LEFT, buff=0.14)
        self.play(FadeOut(spike_lbl, run_time=0.25), Transform(elec_start, elec, run_time=0.85), FadeIn(return_pad), FadeIn(return_lbl))
        self.remove(elec_start)
        self.add(elec)

        self.at("called an electro")
        elec_lbl = T("electrode", size=28, color=STIM, weight=BOLD).move_to([-0.25, 2.22, 0.0])
        self.play(FadeIn(elec_lbl), run_time=0.4)

        self.at("weak current pulses")
        field = make_field_rings(tip_pos, max_r=1.65, n=6, color=STIM, peak_alpha=0.44, lam=0.72)
        self.play(FadeIn(field, run_time=0.35), pulse_anims(tmap.teal_fibers[1:4], TEAL, run_time=1.1, lag=0.06))
        self.play(FadeOut(field, run_time=0.45))

        # Zoom into one nearby fiber membrane (two boundaries) + schematic membrane voltage trace
        self.at("changes the voltage")
        membrane_grp = VGroup()
        m_left, m_right = -5.0, 5.0
        m_top = Line([m_left, 0.65, 0], [m_right, 0.65, 0], color=TEAL, stroke_width=5.5)
        m_bot = Line([m_left, -0.15, 0], [m_right, -0.15, 0], color=TEAL, stroke_width=5.5)
        m_fill = Rectangle(width=m_right - m_left, height=0.80, stroke_width=0,
                           fill_color=TEAL, fill_opacity=0.13).move_to([0, 0.25, 0])
        m_lbl = T("Neuron membrane (schematic)", size=24, color=TEAL, weight=BOLD).move_to([2.65, 1.05, 0])
        ext_elec = make_electrode([-1.45, 1.08, 0], length=1.65, angle=-0.22)
        ext_field = make_field_rings([-1.45, 1.08, 0], max_r=1.45, n=5, color=STIM, peak_alpha=0.36, lam=0.65)
        ext_lbl = T("outside cell", size=24, color=STIM, weight=BOLD).move_to([-3.35, 1.48, 0])

        # Schematic voltage trace below membrane
        tr_x0, tr_x1, tr_y = -4.6, 4.6, -2.25
        tr_axis = Line([tr_x0, tr_y, 0], [tr_x1, tr_y, 0], color=GREY, stroke_width=2.5)
        tr_lbl = T("Membrane voltage", size=26, color=TEXT, weight=BOLD).move_to([-2.7, -1.08, 0])
        tr_thresh = DashedLine([tr_x0, tr_y + 0.44, 0], [tr_x1, tr_y + 0.44, 0], color=GOLD, stroke_width=2.2)
        tr_thresh_lbl = T("threshold", size=22, color=GOLD).next_to(tr_thresh, RIGHT, buff=0.12)

        def vm_fn(x):
            u = (x - tr_x0) / (tr_x1 - tr_x0)
            depol = 0.46 * np.exp(-((u - 0.42) / 0.16) ** 2)
            spk = 0.96 * np.exp(-((u - 0.54) / 0.028) ** 2) - 0.18 * np.exp(-((u - 0.60) / 0.04) ** 2)
            return tr_y + 0.08 + depol + spk

        u_tr = ValueTracker(tr_x0 + 0.05)
        pts_live = always_redraw(lambda: (
            VMobject(stroke_color=TEAL, stroke_width=4.8, fill_opacity=0).set_points_as_corners(
                [np.array([x, vm_fn(x), 0.0]) for x in np.linspace(tr_x0, max(tr_x0 + 0.05, u_tr.get_value()), 200)]
            )
        ))
        tr_dot = always_redraw(lambda: Dot(
            [u_tr.get_value(), vm_fn(u_tr.get_value()), 0.0], radius=0.095, color=TEAL, stroke_color=TEXT, stroke_width=2
        ))

        membrane_grp.add(m_fill, m_top, m_bot, m_lbl, ext_elec, ext_lbl, tr_axis, tr_lbl, tr_thresh, tr_thresh_lbl)
        self.play(
            FadeOut(tmap, run_time=0.35),
            FadeOut(elec, run_time=0.35),
            FadeOut(elec_lbl, run_time=0.35),
            FadeOut(return_pad, run_time=0.35),
            FadeOut(return_lbl, run_time=0.35),
            FadeIn(membrane_grp, run_time=0.45),
        )
        self.add(ext_field, pts_live, tr_dot)
        # Slowly rise across the full interval up to "trigger spikes" so there is no dead freeze at threshold
        self.play(u_tr.animate.set_value(tr_x0 + 0.48 * (tr_x1 - tr_x0)), run_time=3.55, rate_func=smooth)

        self.at("trigger spikes")
        spk_path = Line([m_left + 0.2, 0.25, 0], [m_right - 0.2, 0.25, 0])
        spk_dot = VGroup(
            Dot(radius=0.22, color=TEAL, fill_opacity=0.32),
            Dot(radius=0.11, color=TEAL, stroke_color=TEXT, stroke_width=1.8),
        ).move_to(spk_path.get_start())
        spk_dot.layout_ok = True
        self.play(
            u_tr.animate.set_value(tr_x1),
            FadeIn(spk_dot, run_time=0.05),
            MoveAlongPath(spk_dot, spk_path, run_time=1.15, rate_func=linear),
            FadeOut(ext_field, run_time=0.65),
            run_time=1.2,
            rate_func=linear,
        )
        self.play(FadeOut(spk_dot, run_time=0.12))
        self.finish()


# ------------------------------------------------------------------ S04 HS Magnetic
class S04HsMagnetic(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = _safe_tag("schematic")
        tmap = build_tissue_map(center=(0.0, -0.78, 0.0), scale=0.96)
        skull = make_skull_band([0.0, 1.50, 0.0], width=10.9, height=0.38)
        skull_lbl = T("skull", size=24, color=TEXT).next_to(skull, RIGHT, buff=0.12)
        coil = make_tms_coil([-1.55, 2.28, 0.0], scale=0.88, color=STIM)

        self.add(tmap, badge, tag)
        coil_drop = coil.copy().shift(UP * 0.5)
        self.play(FadeIn(skull), FadeIn(skull_lbl), FadeIn(coil_drop), run_time=0.5)
        self.play(Transform(coil_drop, coil), run_time=0.7)
        self.remove(coil_drop)
        self.add(coil)

        tms_lbl = T("Transcranial magnetic stimulation", size=26, color=STIM, weight=BOLD).move_to([2.65, 2.72, 0.0])
        self.play(FadeIn(tms_lbl), run_time=0.45)

        self.at("or TMS")
        tms_short = T("TMS", size=34, color=STIM, weight=BOLD).move_to([1.2, 2.62, 0.0])
        self.play(swap(tms_lbl, tms_short, run_time=0.6))

        # Changing magnetic field loops (dashed ORANGE) + induced current arrows (solid curved ORANGE)
        self.at("changing magnetic field")
        b_loops = VGroup(
            DashedVMobject(Ellipse(width=1.4, height=2.2, color=STIM, stroke_width=3.5).move_to([-2.05, 1.12, 0]), num_dashes=18),
            DashedVMobject(Ellipse(width=1.4, height=2.2, color=STIM, stroke_width=3.5).move_to([-1.05, 1.12, 0]), num_dashes=18),
            DashedVMobject(Ellipse(width=2.6, height=3.0, color=STIM, stroke_width=3.0).move_to([-1.55, 0.92, 0]), num_dashes=26),
        )
        for m in b_loops:
            m.layout_ok = True
        b_lbl = T("Changing magnetic field", size=24, color=STIM, weight=BOLD).move_to([2.45, 2.08, 0.0])
        self.play(Create(b_loops, run_time=1.0), FadeIn(b_lbl, run_time=0.4))

        self.at("induces currents")
        cur_arrows = VGroup(
            CurvedArrow([-2.65, 0.50, 0], [-0.45, 0.50, 0], angle=-0.45, color=STIM, stroke_width=5.5, tip_length=0.22),
            CurvedArrow([-2.45, 0.06, 0], [-0.65, 0.06, 0], angle=-0.38, color=STIM, stroke_width=4.5, tip_length=0.20),
        )
        for m in cur_arrows:
            m.layout_ok = True
        cur_pill = boxed_label("Induced current", color=STIM, size=24, stroke=2.0, fill_opacity=0.16)
        cur_pill.box.set_fill(color=BG, opacity=0.90)
        cur_pill.move_to([2.45, 0.08, 0.0])
        self.play(Create(cur_arrows, run_time=0.85), FadeIn(cur_pill, run_time=0.35))

        self.at("trigger spikes")
        self.play(
            pulse_anims(tmap.teal_fibers[:3], TEAL, run_time=1.2, lag=0.07),
            b_loops.animate.scale(1.06),
            run_time=1.2,
        )
        self.play(b_loops.animate.scale(1.0 / 1.06), run_time=0.55)

        # Smooth fading superficial glow below the skull, staying cleanly inside the tissue box
        self.at("broader patch")
        patch_layers = VGroup()
        n_layers = 18
        for i in range(n_layers, 0, -1):
            frac = i / n_layers
            ew = 2.6 + 4.4 * frac
            eh = 0.28 + 1.05 * frac
            alpha = 0.045 * float(np.exp(-1.55 * frac))
            el = Ellipse(
                width=ew, height=eh, stroke_width=0,
                fill_color=STIM, fill_opacity=alpha,
            ).move_to([-1.45, 0.96 - 0.16 * frac, 0.0])
            el.layout_ok = True
            patch_layers.add(el)
        surf_lbl = T("Broad surface patch", size=24, color=STIM, weight=BOLD).move_to([2.85, 0.88, 0.0])
        self.play(FadeIn(patch_layers, run_time=0.65), FadeIn(surf_lbl, run_time=0.4))
        self.play(pulse_anims(tmap.teal_fibers[:2], TEAL, run_time=0.95, lag=0.06))
        self.play(
            FadeOut(b_loops, run_time=0.70),
            FadeOut(b_lbl, run_time=0.55),
            FadeOut(cur_arrows, run_time=0.70),
            FadeOut(cur_pill, run_time=0.55),
            FadeOut(patch_layers, run_time=0.80),
            FadeOut(surf_lbl, run_time=0.55),
        )
        self.finish()


# ------------------------------------------------------------------ S05 HS Uses
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = _safe_tag("schematic")
        tmap = build_tissue_map(center=(0.0, -0.55, 0.0), scale=0.94)
        tmap.set_opacity(0.28)

        self.add(tmap, badge, tag)

        def icon_card(x, title):
            lbl_box = boxed_label(title, color=TEXT, size=26, stroke=2.0, fill_opacity=0.14)
            lbl_box.box.set_fill(color=BG, opacity=0.92)
            lbl_box.move_to([x, -1.92, 0.0])
            return lbl_box

        # 1. Neuroscientist: small stimulating electrode + recording probe on tissue tile
        self.at("neuroscientists")
        tile = RoundedRectangle(corner_radius=0.14, width=2.2, height=1.25, color=GREY,
                                stroke_width=2.5, fill_color="#1c2230", fill_opacity=0.95).move_to([-3.8, -0.25, 0])
        tf = VGroup(
            Line([-4.7, -0.05, 0], [-2.9, -0.05, 0], color=TEAL, stroke_width=4),
            Line([-4.7, -0.45, 0], [-2.9, -0.45, 0], color=VIOLET, stroke_width=4),
        )
        e_stim = Line([-4.35, 1.05, 0], [-4.15, 0.00, 0], color=STIM, stroke_width=5)
        e_rec = Line([-3.25, 1.05, 0], [-3.45, -0.40, 0], color=TEXT, stroke_width=5)
        g1 = VGroup(tile, tf, e_stim, e_rec, icon_card(-3.8, "neuroscientist"))
        self.play(FadeIn(g1, scale=0.9), run_time=0.55)

        # 2. Audiologist: hearing implant contact array
        self.at("audiologists")
        arc = Arc(radius=0.78, start_angle=-0.5, angle=PI * 1.45, color=TEXT, stroke_width=5).move_to([0.0, -0.05, 0])
        contacts = VGroup(*[
            Dot(arc.point_from_proportion(u), radius=0.09, color=STIM)
            for u in np.linspace(0.12, 0.88, 6)
        ])
        lead = Line(arc.point_from_proportion(0.0), [0.0, -1.1, 0], color=STIM, stroke_width=3.5)
        g2 = VGroup(arc, contacts, lead, icon_card(0.0, "audiologist"))
        self.play(FadeIn(g2, scale=0.9), run_time=0.55)

        # 3. Neurologist: deep stimulation electrode + pulse generator
        self.at("neurologists")
        gen = RoundedRectangle(corner_radius=0.14, width=0.95, height=0.65, color=STIM,
                               stroke_width=3.5, fill_color=STIM, fill_opacity=0.25).move_to([4.35, 0.55, 0])
        d_lead = VMobject(stroke_color=STIM, stroke_width=4).set_points_as_corners(
            [[3.88, 0.55, 0], [3.35, 0.55, 0], [3.35, -0.85, 0]]
        )
        d_contacts = VGroup(*[Dot([3.35, y, 0], radius=0.065, color=STIM) for y in (-0.32, -0.52, -0.72)])
        d_box = RoundedRectangle(corner_radius=0.18, width=1.1, height=1.25, color=GREY,
                                 stroke_width=2.5, fill_color="#1c2230", fill_opacity=0.95).move_to([3.35, -0.35, 0])
        g3 = VGroup(d_box, gen, d_lead, d_contacts, icon_card(3.8, "neurologist"))
        self.play(FadeIn(g3, scale=0.9), run_time=0.55)

        self.at("using stimulation")
        self.wait(0.35)
        self.play(FadeOut(g1, run_time=0.45), FadeOut(g2, run_time=0.45), FadeOut(g3, run_time=0.45))
        self.finish()


# ------------------------------------------------------------------ S06 College Readout
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = _safe_tag("schematic")
        tmap = build_tissue_map(center=(0.0, 0.35, 0.0), scale=0.82)
        stim_e = make_electrode([-1.55, 0.48, 0.0], length=1.8, angle=-0.25)

        self.add(tmap, stim_e, badge, tag)

        # Cue: Hex hops to College on "a second electrode"
        self.at("a second electrode")
        hop_badge(self, badge, 2, run_time=0.6)
        rec_e = make_recording_electrode([2.35, 0.45, 0.0], length=1.7, angle=0.25)
        rec_lbl = T("recording electrode", size=24, color=TEXT, weight=BOLD).move_to([3.55, 2.30, 0.0])
        self.play(FadeIn(rec_e), FadeIn(rec_lbl), pulse_anims(tmap.teal_fibers[1:3], TEAL, run_time=0.8, lag=0.06))

        # Timeline below map
        tl_x0, tl_x1, tl_y = -5.2, 5.2, -2.15
        tl_axis = Line([tl_x0, tl_y, 0], [tl_x1, tl_y, 0], color=GREY, stroke_width=2.5)
        tl_pulse_x = -4.35
        pulse_mark = Line([tl_pulse_x, tl_y, 0], [tl_pulse_x, tl_y + 0.85, 0], color=STIM, stroke_width=6)
        pulse_lbl = T("pulse", size=22, color=STIM, weight=BOLD).move_to([tl_pulse_x, tl_y - 0.32, 0])

        # Shaded interference interval
        int_x0, int_x1 = tl_pulse_x + 0.08, -2.65
        interf = Rectangle(
            width=int_x1 - int_x0, height=1.15, stroke_width=0,
            fill_color=STIM, fill_opacity=0.24,
        ).move_to([(int_x0 + int_x1) / 2, tl_y + 0.56, 0])
        interf_lbl = T("Interference", size=24, color=STIM, weight=BOLD).next_to(interf, UP, buff=0.10)

        # Equal measurement windows with room to the right so Window 2 can genuinely widen
        w1_x0, w1_x1 = -2.45, 0.45
        w2_x0, w2_x1 = 0.75, 3.65
        w2_ext_x1 = 5.05
        win1 = Rectangle(width=w1_x1 - w1_x0, height=1.10, stroke_color=TEXT, stroke_width=3,
                         fill_opacity=0).move_to([(w1_x0 + w1_x1) / 2, tl_y + 0.55, 0])
        win2 = Rectangle(width=w2_x1 - w2_x0, height=1.10, stroke_color=TEXT, stroke_width=3,
                         fill_opacity=0).move_to([(w2_x0 + w2_x1) / 2, tl_y + 0.55, 0])
        win1_lbl = T("Window 1", size=22, color=TEXT).next_to(win1, DOWN, buff=0.10)
        win2_lbl = T("Window 2", size=22, color=TEXT).next_to(win2, DOWN, buff=0.10)

        # Distinct schematic spike trains inside windows (4 spikes vs 2 spikes)
        spikes_w1 = [0.14, 0.34, 0.56, 0.84]
        spikes_w2 = [0.26, 0.74]
        trace_w1 = spike_train_curve(w1_x0, w1_x1, tl_y + 0.22, spikes_w1, color=VIOLET)
        trace_w2 = spike_train_curve(w2_x0, w2_x1, tl_y + 0.22, spikes_w2, color=VIOLET)
        # Extra spike just past Window 2 that gets swept in when Window 2 widens
        extra_trace = spike_train_curve(w2_x1, w2_ext_x1, tl_y + 0.22, [0.52], color=VIOLET)
        extra_tx = w2_x1 + 0.52 * (w2_ext_x1 - w2_x1)
        extra_tick = Line([extra_tx, tl_y + 0.82, 0], [extra_tx, tl_y + 1.06, 0], color=GOLD, stroke_width=4.5)

        self.play(Create(tl_axis), FadeIn(pulse_mark), FadeIn(pulse_lbl), run_time=0.45)

        self.at("interference fades")
        self.play(FadeIn(interf), FadeIn(interf_lbl), FadeIn(win1), FadeIn(win1_lbl), run_time=0.55)

        self.at("mark each spike")
        ticks_w1 = VGroup()
        for sf in spikes_w1:
            tx = w1_x0 + sf * (w1_x1 - w1_x0)
            tk = Line([tx, tl_y + 0.82, 0], [tx, tl_y + 1.06, 0], color=VIOLET, stroke_width=4.5)
            ticks_w1.add(tk)
        self.play(
            pulse_anims(tmap.violet_fibers[1:4], VIOLET, run_time=1.0, lag=0.08),
            Create(trace_w1, run_time=1.0),
            LaggedStart(*[FadeIn(t) for t in ticks_w1], lag_ratio=0.18, run_time=1.0),
        )

        self.at("equal time windows")
        ticks_w2 = VGroup(*[
            Line([w2_x0 + sf * (w2_x1 - w2_x0), tl_y + 0.82, 0],
                 [w2_x0 + sf * (w2_x1 - w2_x0), tl_y + 1.06, 0],
                 color=VIOLET, stroke_width=4.5)
            for sf in spikes_w2
        ])
        self.play(FadeIn(win2), FadeIn(win2_lbl), Create(trace_w2, run_time=0.6), FadeIn(ticks_w2), run_time=0.75)

        self.at("a longer window")
        # Widen Window 2 to the RIGHT (never overlapping Window 1) to capture an extra spike
        win2_wide = Rectangle(width=w2_ext_x1 - w2_x0, height=1.10, stroke_color=GOLD, stroke_width=4,
                              fill_opacity=0).move_to([(w2_x0 + w2_ext_x1) / 2, tl_y + 0.55, 0])
        self.play(
            Transform(win2, win2_wide),
            Create(extra_trace),
            FadeIn(extra_tick),
            run_time=0.6,
        )
        self.wait(0.35)
        win2_rest = Rectangle(width=w2_x1 - w2_x0, height=1.10, stroke_color=TEXT, stroke_width=3,
                              fill_opacity=0).move_to([(w2_x0 + w2_x1) / 2, tl_y + 0.55, 0])
        self.play(
            Transform(win2, win2_rest),
            FadeOut(extra_trace),
            FadeOut(extra_tick),
            run_time=0.6,
        )
        self.finish()


# ------------------------------------------------------------------ helper for s07/s08/s09 panels
def build_trial_panels(show_question=True, highlight_on=False):
    """Build the two equal-duration trial raster panels ('Current off' / 'Current on')
    with identical interference intervals and measurement windows."""
    tp = TwoPanel("Current off", "Current on", colors=(TEXT, VIOLET),
                  top=1.55, bottom=-2.15, gap=0.45, width=12.4, size=30)

    def make_raster(trials, side, pulse_on):
        c, w, h = tp.area(side)
        x_left = c[0] - w / 2 + 0.15
        x_right = c[0] + w / 2 - 0.15
        p_x = x_left + 0.25
        int_x1 = p_x + 0.72
        win_x0 = int_x1 + 0.18
        win_x1 = x_right - 0.08
        win_w = win_x1 - win_x0

        g = VGroup()
        # Interference band spanning all rows
        ib = Rectangle(width=int_x1 - p_x, height=h - 0.55, stroke_width=0,
                       fill_color=STIM if pulse_on else GREY, fill_opacity=0.16).move_to(
            [(p_x + int_x1) / 2, c[1] + 0.10, 0]
        )
        ib.layout_ok = True
        g.add(ib)
        ib_lbl = T("Interf.", size=22, color=STIM if pulse_on else TEXT).next_to(ib, DOWN, buff=0.06)
        g.add(ib_lbl)

        # Measurement window outline
        wb = Rectangle(width=win_w, height=h - 0.55, stroke_color=TEXT, stroke_width=2.2,
                       fill_opacity=0).move_to([(win_x0 + win_x1) / 2, c[1] + 0.10, 0])
        wb.layout_ok = True
        g.add(wb)
        wb_lbl = T("equal window", size=22, color=TEXT).next_to(wb, DOWN, buff=0.06)
        g.add(wb_lbl)

        row_ys = np.linspace(c[1] + (h - 0.55) / 2 - 0.35, c[1] - (h - 0.55) / 2 + 0.35, len(trials))
        tick_rows = VGroup()
        for ry, spks in zip(row_ys, trials):
            base = Line([win_x0, ry, 0], [win_x1, ry, 0], color=GREY, stroke_width=1.8, stroke_opacity=0.5)
            base.layout_ok = True
            g.add(base)
            if pulse_on:
                pm = Line([p_x, ry - 0.16, 0], [p_x, ry + 0.16, 0], color=STIM, stroke_width=4.5)
                pm.layout_ok = True
                g.add(pm)
            row_ticks = VGroup()
            for sf in spks:
                tx = win_x0 + sf * win_w
                tk = Line([tx, ry - 0.18, 0], [tx, ry + 0.18, 0], color=VIOLET, stroke_width=4.5)
                tk.layout_ok = True
                row_ticks.add(tk)
            tick_rows.add(row_ticks)
            g.add(row_ticks)
        g.tick_rows = tick_rows
        g.win_box = wb
        g.win_x0 = win_x0
        g.win_x1 = win_x1
        return g

    left_r = make_raster(OFF_TRIALS, "left", False)
    right_r = make_raster(ON_TRIALS, "right", True)
    tp.left_raster = left_r
    tp.right_raster = right_r
    out = VGroup(tp, left_r, right_r)
    out.tp = tp
    out.left_raster = left_r
    out.right_raster = right_r
    if show_question:
        q = question_card("What did stimulation change?", y=BOTTOM_Y + 0.12, color=GOLD, size=32, max_w=10.0)
        out.add(q)
        out.question = q
    return out


# ------------------------------------------------------------------ S07 College Predict
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = _safe_tag("schematic")
        tmap_mini = build_tissue_map(center=(0.6, 2.55, 0.0), scale=0.40, bg_opacity=0.25)
        stim_e = make_electrode([0.05, 2.60, 0.0], length=0.75, angle=-0.22)
        rec_e = make_recording_electrode([1.45, 2.60, 0.0], length=0.72, angle=0.22)
        panels = build_trial_panels(show_question=False)

        self.add(badge, tag, tmap_mini, stim_e, rec_e, panels.tp)
        off_rows = panels.left_raster.tick_rows
        on_rows = panels.right_raster.tick_rows
        panels.left_raster.remove(off_rows)
        panels.right_raster.remove(on_rows)
        self.add(panels.left_raster, panels.right_raster)

        # Interleaved order spread across the narration so the raster fills continuously
        order = [
            (False, 0), (True, 0), (False, 1), (True, 1),
            (True, 2), (False, 2), (False, 3), (True, 3),
        ]
        for k, (is_on, idx) in enumerate(order):
            rows = on_rows if is_on else off_rows
            if is_on:
                dot = Dot(radius=0.09, color=STIM).move_to(stim_e.tip_pos)
                self.play(
                    FadeIn(dot, run_time=0.06),
                    pulse_anims(tmap_mini.violet_fibers[1:4], VIOLET, run_time=0.65, radius=0.06, lag=0.05),
                    FadeIn(rows[idx], run_time=0.32),
                    FadeOut(dot, run_time=0.12),
                    run_time=0.82,
                )
            else:
                self.play(
                    pulse_anims([tmap_mini.violet_fibers[2]], VIOLET, run_time=0.60, radius=0.06, lag=0.05),
                    FadeIn(rows[idx], run_time=0.32),
                    run_time=0.78,
                )
            if k == 3:
                self.at("mixing their order")
            elif k == 7:
                self.at("suppose the second group")
                self.play(
                    pulse_anims(tmap_mini.violet_fibers[1:4], VIOLET, run_time=0.95, radius=0.06, lag=0.05),
                )

        self.at("what did stimulation change")
        q = question_card("What did stimulation change?", y=BOTTOM_Y + 0.12, color=GOLD, size=32, max_w=10.0)
        self.play(FadeIn(q), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S08 Pause
class S08Pause(PredictPause):
    QUESTION = "What did stimulation change?"
    SECONDS = 4.5
    CARD = {"y": BOTTOM_Y + 0.12, "color": GOLD, "size": 32, "max_w": 10.0}
    RING_AT = (4.35, -3.05, 0)

    def backdrop(self):
        tmap_mini = build_tissue_map(center=(0.6, 2.55, 0.0), scale=0.40, bg_opacity=0.25)
        stim_e = make_electrode([0.05, 2.60, 0.0], length=0.75, angle=-0.22)
        rec_e = make_recording_electrode([1.45, 2.60, 0.0], length=0.72, angle=0.22)
        panels = build_trial_panels(show_question=False)
        tag = _safe_tag("schematic")
        return VGroup(tmap_mini, stim_e, rec_e, panels, tag)


# ------------------------------------------------------------------ S09 College Answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = _safe_tag("schematic")
        tmap_mini = build_tissue_map(center=(0.6, 2.55, 0.0), scale=0.40, bg_opacity=0.25)
        stim_e = make_electrode([0.05, 2.60, 0.0], length=0.75, angle=-0.22)
        rec_e = make_recording_electrode([1.45, 2.60, 0.0], length=0.72, angle=0.22)
        panels = build_trial_panels(show_question=False)

        self.add(badge, tag, tmap_mini, stim_e, rec_e, panels)

        self.at("more spikes")
        row0 = panels.right_raster.tick_rows[0]
        self.play(LaggedStart(*[tk.animate.scale(1.45).set_color(GOLD) for tk in row0], lag_ratio=0.14, run_time=0.95))

        self.at("same time")
        hl_l = panels.left_raster.win_box.copy().set_stroke(color=GOLD, width=4.5)
        hl_r = panels.right_raster.win_box.copy().set_stroke(color=GOLD, width=4.5)
        self.play(Create(hl_l), Create(hl_r), run_time=0.55)

        self.at("count divided by time")
        formula = T("rate = spikes ÷ time", size=34, color=TEXT, weight=BOLD).move_to([0.0, 1.38, 0.0])
        self.play(
            FadeOut(panels, run_time=0.35),
            FadeOut(hl_l, run_time=0.35),
            FadeOut(hl_r, run_time=0.35),
            FadeIn(formula, run_time=0.45),
        )

        # Compute bar heights directly from OFF_TRIALS and ON_TRIALS
        off_rate = float(np.mean([len(r) for r in OFF_TRIALS])) / WIN_W
        on_rate = float(np.mean([len(r) for r in ON_TRIALS])) / WIN_W
        max_rate = max(off_rate, on_rate) * 1.16
        base_y = -2.25
        bar_max_h = 2.85
        off_h = (off_rate / max_rate) * bar_max_h
        on_h = (on_rate / max_rate) * bar_max_h

        axis = Line([-4.4, base_y, 0], [4.4, base_y, 0], color=GREY, stroke_width=3.2)
        bar_title = T("Average spikes per time", size=30, color=TEXT, weight=BOLD).move_to([0.0, 0.78, 0.0])
        bar_off = Rectangle(width=2.0, height=max(0.05, off_h), stroke_color=TEXT, stroke_width=2.5,
                            fill_color=VIOLET, fill_opacity=0.55).move_to([-1.85, base_y + off_h / 2, 0])
        bar_on = Rectangle(width=2.0, height=max(0.05, on_h), stroke_color=VIOLET, stroke_width=3.2,
                           fill_color=VIOLET, fill_opacity=0.95).move_to([1.85, base_y + on_h / 2, 0])
        lbl_off = T("Current off", size=28, color=TEXT).next_to(bar_off, DOWN, buff=0.18)
        lbl_on = T("Current on", size=28, color=VIOLET, weight=BOLD).next_to(bar_on, DOWN, buff=0.18)

        self.play(
            Create(axis), FadeIn(bar_title),
            GrowFromEdge(bar_off, DOWN), GrowFromEdge(bar_on, DOWN),
            FadeIn(lbl_off), FadeIn(lbl_on),
            run_time=1.0,
        )

        self.at("stimulation raised")
        e_ring = Circle(radius=0.35, color=STIM, stroke_width=4).move_to(stim_e.tip_pos)
        b_ring = SurroundingRectangle(bar_on, color=STIM, stroke_width=4.5, buff=0.10)
        b_ring.layout_ok = True
        self.play(
            FadeIn(e_ring), Create(b_ring),
            pulse_anims(tmap_mini.violet_fibers[1:4], VIOLET, run_time=0.85, radius=0.06, lag=0.06),
            run_time=0.85,
        )
        self.play(FadeOut(e_ring), FadeOut(b_ring), run_time=0.45)

        self.at("still unknown")
        qmark = T("?", size=56, color=TEXT, weight=BOLD).move_to([0.6, 2.55, 0.0])
        unknown_lbl = T("Which cells\ncaused it?", size=24, color=TEXT, line_spacing=1.15)
        unknown_lbl.next_to(tmap_mini.bg_box, RIGHT, buff=0.30)
        self.play(FadeIn(qmark, scale=1.2), FadeIn(unknown_lbl), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S10 Graduate Control
class S10GradControl(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = _safe_tag("schematic")
        self.add(badge, tag)

        # Cue: Hex hops to Graduate on "a magnetic pulse"
        self.at("a magnetic pulse")
        hop_badge(self, badge, 3, run_time=0.6)

        real_x, ctrl_x = -2.85, 2.85
        skull_y = 0.85
        real_head = T("Real pulses", size=28, color=STIM, weight=BOLD).move_to([real_x, 2.50, 0.0])
        ctrl_head = T("Matched control", size=28, color=TEXT, weight=BOLD).move_to([ctrl_x, 2.50, 0.0])
        real_coil = make_tms_coil([real_x, 1.55, 0.0], scale=0.62, color=STIM)
        ctrl_coil = make_tms_coil([ctrl_x, 1.55, 0.0], scale=0.62, color=TEXT)
        real_skull = make_skull_band([real_x, skull_y, 0.0], width=4.6, height=0.28)
        ctrl_skull = make_skull_band([ctrl_x, skull_y, 0.0], width=4.6, height=0.28)

        self.play(
            FadeIn(real_head), FadeIn(real_coil), FadeIn(real_skull),
            FadeIn(ctrl_head), FadeIn(ctrl_coil), FadeIn(ctrl_skull),
            run_time=0.55,
        )

        def sound_ripples(x, y):
            return VGroup(
                Arc(radius=0.55, start_angle=0.55, angle=1.1, color=TEXT, stroke_width=2.8).move_to([x + 0.85, y, 0]),
                Arc(radius=0.80, start_angle=0.45, angle=1.3, color=TEXT, stroke_width=2.2).move_to([x + 0.95, y, 0]),
            )

        self.at("clicks and taps")
        sr_l = sound_ripples(real_x, 1.75)
        tap_l = Line([real_x - 0.55, skull_y + 0.18, 0], [real_x + 0.55, skull_y + 0.18, 0], color=TEXT, stroke_width=4.5)
        cur_l = VGroup(
            CurvedArrow([real_x - 0.85, 0.25, 0], [real_x + 0.85, 0.25, 0], angle=-0.38, color=STIM, stroke_width=4.8, tip_length=0.18),
            CurvedArrow([real_x - 0.65, -0.10, 0], [real_x + 0.65, -0.10, 0], angle=-0.32, color=STIM, stroke_width=4.0, tip_length=0.16),
        )
        for m in cur_l:
            m.layout_ok = True
        self.play(FadeIn(sr_l), FadeIn(tap_l), Create(cur_l), run_time=0.85)
        self.play(sr_l.animate.scale(1.12), run_time=0.45)
        self.play(sr_l.animate.scale(1.0 / 1.12), run_time=0.45)

        self.at("a control coil")
        sr_r = sound_ripples(ctrl_x, 1.75)
        tap_r = Line([ctrl_x - 0.55, skull_y + 0.18, 0], [ctrl_x + 0.55, skull_y + 0.18, 0], color=TEXT, stroke_width=4.5)
        no_cur_lbl = T("almost no current", size=24, color=TEXT).move_to([ctrl_x, 0.15, 0.0])
        self.play(FadeIn(sr_r), FadeIn(tap_r), FadeIn(no_cur_lbl), run_time=0.75)

        res_title = T("Possible control results", size=28, color=TEXT, weight=BOLD).move_to([0.0, -0.68, 0.0])
        base_y = -2.30
        real_spks = [0.12, 0.26, 0.41, 0.56, 0.72, 0.87]
        ctrl_base_spks = [0.28, 0.74]
        ctrl_rise_spks = [0.18, 0.42, 0.64, 0.85]

        tr_real = spike_train_curve(real_x - 1.9, real_x + 1.9, base_y, real_spks, color=VIOLET, width=3.8, amp=0.90)
        tr_ctrl_base = spike_train_curve(ctrl_x - 1.9, ctrl_x + 1.9, base_y, ctrl_base_spks, color=VIOLET, width=3.8, amp=0.45)
        tr_ctrl_rise = spike_train_curve(ctrl_x - 1.9, ctrl_x + 1.9, base_y, ctrl_rise_spks, color=VIOLET, width=3.8, amp=0.62)

        tr_real_lbl = T("Real-pulse trace", size=22, color=VIOLET, weight=BOLD).move_to([real_x, base_y - 0.46, 0.0])
        tr_ctrl_lbl = T("Control trace", size=22, color=VIOLET, weight=BOLD).move_to([ctrl_x, base_y - 0.46, 0.0])

        self.play(FadeIn(res_title), Create(tr_real), Create(tr_ctrl_base), FadeIn(tr_real_lbl), FadeIn(tr_ctrl_lbl), run_time=1.0)

        self.at("a rise during this control")
        red_q = T("?", size=58, color=WARN, weight=BOLD).move_to([ctrl_x + 2.15, base_y + 0.42, 0.0])
        self.play(Transform(tr_ctrl_base, tr_ctrl_rise), FadeIn(red_q, scale=1.3), run_time=0.8)

        self.at("a bigger rise")
        hl_real = SurroundingRectangle(tr_real, color=STIM, stroke_width=4.0, buff=0.12)
        hl_real.layout_ok = True
        self.play(Create(hl_real), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S11 Graduate Spread
class S11GradSpread(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = _safe_tag("schematic")
        tmap = build_tissue_map(center=(0.0, -0.30, 0.0), scale=1.05, bg_opacity=0.65)
        passing = fiber_curve([-4.9, -1.60, 0.0], [4.6, 1.00, 0.0], bow=-0.35, color=GREY, width=4.4, opacity=0.88)
        tmap.add(passing)

        tip_pos = np.array([-2.05, -0.10, 0.0])
        elec = make_electrode(tip_pos, length=2.2, angle=-0.28)
        field = make_field_rings(tip_pos, max_r=2.15, n=28, color=STIM, peak_alpha=0.45, lam=0.92)
        title = T("Possible activation", size=28, color=STIM, weight=BOLD).move_to([0.35, 2.55, 0.0])

        self.add(tmap, badge, tag, elec)
        self.play(
            FadeIn(field, run_time=0.65),
            FadeIn(title, run_time=0.45),
            pulse_anims(tmap.teal_fibers[1:3], TEAL, run_time=0.95, lag=0.06),
        )

        self.at("neighbors or passing")
        teal_br = Brace(tmap.teal_fibers, DOWN, color=TEAL, buff=0.10)
        teal_br.layout_ok = True
        teal_lbl = T("Target group", size=24, color=TEAL, weight=BOLD).move_to(
            [tmap.teal_center[0], tmap.bg_box.get_bottom()[1] - 0.34, 0.0]
        )
        self.play(
            Create(teal_br), FadeIn(teal_lbl),
            pulse_anims(tmap.teal_fibers[1:4], TEAL, run_time=1.1, lag=0.06),
            pulse_anims([tmap.gray_fibers[4], passing], TEXT, run_time=1.2, lag=0.12),
        )

        self.at("could cause the response")
        r1 = DashedLine(tmap.teal_fibers[2].get_right(), tmap.violet_fibers[2].get_left(),
                        color=TEXT, stroke_width=2.8, dash_length=0.12)
        r2 = DashedLine(tmap.gray_fibers[4].get_right(), tmap.violet_fibers[1].get_left(),
                        color=TEXT, stroke_width=2.8, dash_length=0.12)
        r3 = DashedLine(passing.point_from_proportion(0.46), tmap.violet_fibers[3].get_left(),
                        color=TEXT, stroke_width=2.8, dash_length=0.12)
        for m in (r1, r2, r3):
            m.add_tip(tip_length=0.16, tip_width=0.13)
            m.layout_ok = True
        routes = VGroup(r1, r2, r3)
        red_q = T("?", size=62, color=WARN, weight=BOLD).move_to(
            [tmap.violet_center[0], tmap.bg_box.get_top()[1] + 0.36, 0.0]
        )
        self.play(
            Create(routes, run_time=0.75),
            pulse_anims(tmap.violet_fibers[1:4], VIOLET, run_time=1.0, lag=0.07),
            FadeIn(red_q, scale=1.3),
        )
        # Keep subject-driven neural activity flowing until "credit the response to the site"
        self.play(
            pulse_anims([tmap.teal_fibers[1], tmap.teal_fibers[3]], TEAL, run_time=1.3, lag=0.10),
            pulse_anims([tmap.gray_fibers[4], passing], TEXT, run_time=1.4, lag=0.14),
            pulse_anims(tmap.violet_fibers[1:4], VIOLET, run_time=1.3, lag=0.09),
        )
        self.play(
            pulse_anims(tmap.violet_fibers[0:3], VIOLET, run_time=1.2, lag=0.10),
        )

        self.at("credit the response to the site")
        pin_stem = Line(tip_pos, tip_pos + UP * 1.15, color=TEXT, stroke_width=4)
        pin_head = Dot(tip_pos + UP * 1.15, radius=0.13, color=TEXT, stroke_color=STIM, stroke_width=3)
        pin_lbl = T("site", size=24, color=TEXT, weight=BOLD).next_to(pin_head, UP, buff=0.08)
        self.play(Create(pin_stem), FadeIn(pin_head), FadeIn(pin_lbl), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S12 Graduate Needed
class S12GradNeeded(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = _safe_tag("schematic")
        hdr = T("Selective tests", size=30, color=TEXT, weight=BOLD).move_to([0.3, 2.24, 0.0])
        # Lower top from 1.95 to 1.55 so the left panel clears the bottom of the Graduate ladder badge (y=1.88)
        tp = TwoPanel("Drive target only", "Activity silenced", colors=(TEAL, TEXT),
                      top=1.55, bottom=-2.35, gap=0.45, width=12.4, size=28)

        c_l, w_l, h_l = tp.area("left")
        t_left = VGroup(
            fiber_curve([c_l[0] - 2.35, c_l[1] + 0.68, 0], [c_l[0] - 0.15, c_l[1] + 0.72, 0], 0.14, TEAL, 4.8, 0.95),
            fiber_curve([c_l[0] - 2.35, c_l[1] + 0.25, 0], [c_l[0] - 0.15, c_l[1] + 0.27, 0], -0.13, TEAL, 4.8, 0.95),
            fiber_curve([c_l[0] - 2.35, c_l[1] - 0.18, 0], [c_l[0] - 0.15, c_l[1] - 0.16, 0], 0.13, TEAL, 4.8, 0.95),
        )
        t_lbl_l = T("target group", size=22, color=TEAL, weight=BOLD).move_to([c_l[0] - 1.25, c_l[1] - 0.62, 0])
        e_l = make_electrode([c_l[0] - 1.35, c_l[1] + 0.28, 0], length=1.05, angle=-0.24)
        # Driven panel: 4 distinct taller spikes
        v_tr_l = spike_train_curve(c_l[0] + 0.25, c_l[0] + 2.55, c_l[1] - 0.92,
                                   [0.12, 0.34, 0.58, 0.84], color=VIOLET, width=3.8, amp=0.64)
        v_lbl_l = T("Second group?", size=24, color=VIOLET, weight=BOLD).move_to([c_l[0] + 1.40, c_l[1] + 0.42, 0])
        q_l = T("?", size=54, color=GOLD, weight=BOLD).move_to([c_l[0] + 1.40, c_l[1] - 0.08, 0])

        c_r, w_r, h_r = tp.area("right")
        t_right_active = VGroup(
            fiber_curve([c_r[0] - 2.35, c_r[1] + 0.68, 0], [c_r[0] - 0.15, c_r[1] + 0.72, 0], 0.14, TEAL, 4.6, 0.85),
            fiber_curve([c_r[0] - 2.35, c_r[1] + 0.25, 0], [c_r[0] - 0.15, c_r[1] + 0.27, 0], -0.13, TEAL, 4.6, 0.85),
            fiber_curve([c_r[0] - 2.35, c_r[1] - 0.18, 0], [c_r[0] - 0.15, c_r[1] - 0.16, 0], 0.13, TEAL, 4.6, 0.85),
        )
        t_right_sil = VGroup(
            fiber_curve([c_r[0] - 2.35, c_r[1] + 0.68, 0], [c_r[0] - 0.15, c_r[1] + 0.72, 0], 0.14, GREY, 4.5, 0.65),
            fiber_curve([c_r[0] - 2.35, c_r[1] + 0.25, 0], [c_r[0] - 0.15, c_r[1] + 0.27, 0], -0.13, GREY, 4.5, 0.65),
            fiber_curve([c_r[0] - 2.35, c_r[1] - 0.18, 0], [c_r[0] - 0.15, c_r[1] - 0.16, 0], 0.13, GREY, 4.5, 0.65),
        )
        t_lbl_r = T("target (silenced)", size=22, color=TEXT).move_to([c_r[0] - 1.25, c_r[1] - 0.62, 0])
        sil_x = T("stopped", size=22, color=TEXT).move_to([c_r[0] - 1.25, c_r[1] - 1.32, 0])
        t_flat = Line([c_r[0] - 2.25, c_r[1] - 0.98, 0], [c_r[0] - 0.25, c_r[1] - 0.98, 0], color=GREY, stroke_width=3.5)
        # Silenced panel: clearly distinct low 2-spike baseline trace
        v_tr_r = spike_train_curve(c_r[0] + 0.25, c_r[0] + 2.55, c_r[1] - 0.92,
                                   [0.24, 0.78], color=VIOLET, width=3.8, amp=0.26)
        v_base_lbl = T("baseline?", size=22, color=VIOLET).move_to([c_r[0] + 1.40, c_r[1] - 1.32, 0])
        v_lbl_r = T("Second group?", size=24, color=VIOLET, weight=BOLD).move_to([c_r[0] + 1.40, c_r[1] + 0.42, 0])
        q_r = T("?", size=54, color=GOLD, weight=BOLD).move_to([c_r[0] + 1.40, c_r[1] - 0.08, 0])

        alt_head = T("Different test", size=28, color=TEXT, weight=BOLD).move_to(tp.right_head.get_center())

        self.add(badge, tag, hdr, tp.left_frame, tp.left_head, t_left, t_lbl_l, e_l)
        self.play(pulse_anims(t_left, TEAL, run_time=1.0, lag=0.07))

        self.at("what a group can do")
        self.play(
            pulse_anims(t_left, TEAL, run_time=1.1, lag=0.06),
            Create(v_tr_l, run_time=1.0),
            FadeIn(v_lbl_l), FadeIn(q_l),
        )

        # Bring in the right panel early so the right half never sits empty and frozen
        self.at("second group")
        self.play(
            FadeIn(tp.right_frame), FadeIn(alt_head), FadeIn(t_right_active),
            pulse_anims(t_left, TEAL, run_time=0.9, lag=0.06),
            run_time=0.9,
        )
        self.play(pulse_anims(t_right_active, TEAL, run_time=0.9, lag=0.07))

        self.at("silencing that group")
        self.play(
            Transform(alt_head, tp.right_head),
            Transform(t_right_active, t_right_sil),
            FadeIn(t_lbl_r), FadeIn(sil_x), Create(t_flat),
            Create(v_tr_r), FadeIn(v_base_lbl), FadeIn(v_lbl_r), FadeIn(q_r),
            run_time=0.85,
        )
        self.finish()


# ------------------------------------------------------------------ S13 Graduate Enabled
class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = _safe_tag("schematic")
        tmap = build_tissue_map(center=(0.0, -0.55, 0.0), scale=0.94)
        tmap.set_opacity(0.28)
        self.add(tmap, badge, tag)

        # 1. Moving-dot patch with two choice arrows
        self.at("motion decisions")
        rng = np.random.default_rng(7)
        box1 = RoundedRectangle(corner_radius=0.20, width=3.4, height=2.2, color=TEXT,
                                stroke_width=2.5, fill_color="#171c28", fill_opacity=0.95).move_to([-2.7, -0.15, 0])
        dots = VGroup(*[
            Dot(box1.get_center() + np.array([rng.uniform(-1.35, 1.35), rng.uniform(-0.82, 0.82), 0]),
                radius=0.07, color=TEXT)
            for _ in range(18)
        ])
        for d in dots:
            d.layout_ok = True
        arr_l = Arrow(box1.get_left() + LEFT * 0.1, box1.get_left() + LEFT * 0.85, color=TEAL, stroke_width=4.5, buff=0)
        arr_r = Arrow(box1.get_right() + RIGHT * 0.1, box1.get_right() + RIGHT * 0.85, color=STIM, stroke_width=4.5, buff=0)
        lbl1 = boxed_label("Motion decisions", color=TEXT, size=26, stroke=2.0, fill_opacity=0.14)
        lbl1.box.set_fill(color=BG, opacity=0.92)
        lbl1.next_to(box1, DOWN, buff=0.20)
        g1 = VGroup(box1, dots, arr_l, arr_r, lbl1)
        self.play(FadeIn(g1), run_time=0.4)
        self.play(*[d.animate.shift(RIGHT * 0.50) for d in dots], run_time=1.35, rate_func=linear)

        # 2. Retinal electrode grid with schematic elongated light shape
        self.at("artificial vision")
        box2 = RoundedRectangle(corner_radius=0.20, width=3.4, height=2.2, color=STIM,
                                stroke_width=2.5, fill_color="#171c28", fill_opacity=0.95).move_to([2.7, -0.15, 0])
        grid = VGroup(*[
            Dot([2.7 + (c - 1.5) * 0.48, -0.15 + (r - 1.0) * 0.48, 0], radius=0.085, color=STIM)
            for r in range(3) for c in range(4)
        ])
        light_bar = RoundedRectangle(corner_radius=0.14, width=0.44, height=1.35, stroke_width=0,
                                     fill_color=TEXT, fill_opacity=0.78).move_to([2.7, -0.15, 0]).rotate(0.28)
        lbl2 = boxed_label("Artificial vision", color=TEXT, size=26, stroke=2.0, fill_opacity=0.14)
        lbl2.box.set_fill(color=BG, opacity=0.92)
        lbl2.next_to(box2, DOWN, buff=0.20)
        g2 = VGroup(box2, grid, light_bar, lbl2)
        self.play(FadeIn(g2), run_time=0.55)
        self.wait(0.3)
        self.play(FadeOut(g1, run_time=0.4), FadeOut(g2, run_time=0.4))
        self.finish()


# ------------------------------------------------------------------ S14 Close
class S14Close(SpokenScene):
    def construct(self):
        # Full HopLadder at frame left (here=3), wide enough that every rung title stays >= 22 pt
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3, x=-5.95, y_bottom=-2.45, spacing=1.32, text_w=6.25,
            hex_h=0.62, level_size=22, title_size=22, note_size=22,
        )
        # Right-side summary tissue map with ORANGE electrode, "Which cells fired?", and paired VIOLET readouts
        tmap = build_tissue_map(center=(3.95, 0.35, 0.0), scale=0.46, bg_opacity=0.48)
        elec = make_electrode([2.55, 0.45, 0.0], length=1.25, angle=-0.28)
        field = make_field_rings([2.55, 0.45, 0.0], max_r=0.80, n=4, color=STIM, peak_alpha=0.40, lam=0.42)
        q_cells = T("Which cells fired?", size=24, color=TEXT, weight=BOLD).move_to([3.95, 1.80, 0.0])

        off_rate = float(np.mean([len(r) for r in OFF_TRIALS])) / WIN_W
        on_rate = float(np.mean([len(r) for r in ON_TRIALS])) / WIN_W
        mx = max(off_rate, on_rate) * 1.15
        by = -2.35
        bh = 1.25
        boff = Rectangle(width=1.0, height=(off_rate / mx) * bh, stroke_color=TEXT, stroke_width=2,
                         fill_color=VIOLET, fill_opacity=0.55).move_to([3.15, by + (off_rate / mx) * bh / 2, 0])
        bon = Rectangle(width=1.0, height=(on_rate / mx) * bh, stroke_color=VIOLET, stroke_width=2.5,
                        fill_color=VIOLET, fill_opacity=0.95).move_to([4.75, by + (on_rate / mx) * bh / 2, 0])
        baxis = Line([2.25, by, 0], [5.65, by, 0], color=GREY, stroke_width=2.5)
        loff = T("off", size=22, color=TEXT).next_to(boff, DOWN, buff=0.08)
        lon = T("on", size=22, color=VIOLET).next_to(bon, DOWN, buff=0.08)
        tag = _safe_tag("schematic")

        start_badge = level_badge(3)
        self.add(start_badge, tmap, elec, field, q_cells, baxis, boff, bon, loff, lon, tag)
        self.play(ReplacementTransform(start_badge, lad, run_time=0.65))

        r0 = lad.fill(0, "Start signals and watch")
        r1 = lad.fill(1, "Use currents to trigger spikes")
        r2 = lad.fill(2, "Compare activity across matched trials")
        r3 = lad.fill(3, "Check what else could explain it")

        self.at("stimulation")
        self.play(FadeIn(r0, run_time=0.45))

        self.at("what")
        self.play(FadeIn(r1, run_time=0.45))

        self.at("can")
        self.play(FadeIn(r2, run_time=0.45))

        self.at("if")
        self.play(FadeIn(r3, run_time=0.45))
        self.finish()


# ------------------------------------------------------------------ S15 End
class S15End(EndCard):
    LINE = "Stimulation shows what neurons can cause,\nif you know which neurons you actually stimulated."
