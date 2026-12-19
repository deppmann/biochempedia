"""
COLOUR MAP — Optogenetics, From Light Switches to Controls (one colour per concept):
  C_TYPE_A = TEAL (#3FB8C0)    type A chosen neurons
  C_TYPE_B = #8B93A1 (GREY)    type B neighboring neurons
  C_WHITE  = #E8EAF0 (TEXT)    opsin gene tile (rectangular), switch tags, axes, neutral labels, result tags
  C_OPSIN  = #B07EF0 (PURPLE)  opsin proteins and opsin-group data bars
  C_BLUE   = #4AA8FF (BLUE)    activating blue light cone and pulse strip
  C_YELLOW = #F5D547 (YELLOW)  silencing light cone and pulse strip
  C_POS    = #FF9F43 (ORANGE)  positive '+' circular charge badges
  C_NEG    = #E0F2FE (ICE)     negative '−' circular charge badges
  C_VOLT   = #5CE07E (GREEN)   voltage trace and electrical spikes
  C_WARM   = #FC6255 (RED)     tissue warming halo only
  C_MARKER = #F48FB1 (PINK)    marker-only control group glow and bars
  GOLD     = #D4A843           reserved for the level badge rung/name and PredictPause countdown ring

ONE CARRIED WORLD:
  A schematic brain-tissue patch containing intermingled type A (TEAL) and type B (GRAY) neurons
  under a poised optical fiber tip. Scenes zoom into one pair of neurons, into the type A membrane,
  out to voltage recordings and 10-second movement bar charts, and back to the patch for controls
  and expression checks.

SCENE PLAN (what changes on screen and what it is computed from):
  s00_g7_hook       Brain patch opens immediately; type A/B axons extend into the shared patch; '?' + 'more movement?' appear on cue.
  s01_title         Standard TitleCard.
  s02_g7_switch     PURPLE switches slide onto TEAL cells; BLUE cone expands across patch; switches blink; 10 ms pulse draws; GREEN pulse travels computed axon path.
  s03_hs_target     Hex hops 0->1; virus carriers fly into both cells, release WHITE 'opsin gene' tiles; switch flips ON/OFF; PURPLE opsins move to TEAL membrane; fiber cone triggers GREEN pulse on TEAL axon.
  s04_hs_opsins     PURPLE channel gate parts under BLUE cone; ORANGE '+' charges flow inward; inset + computed voltage trace spikes with BLUE pulses; clears to silencing trial with rotating PURPLE pump, ICE '−' charges, YELLOW light suppressing spikes.
  s05_hs_careers    Top optical fiber sends beams down to three neutral schematic slice cards (neuroscientist, pain researcher, physiologist), beams sweep across each slice.
  s06_col_readout   Hex hops 1->2; computed voltage trace shows 2 spikes, then rapid BLUE pulses with missed spike; clears to YELLOW silencing rebound extra spikes; clears to empty zero-based 10 s bar chart.
  s07_col_predict   Computed zero-based bars rise smoothly to 2 s (light off) and 7 s (blue light) with live ValueTracker labels; prompt card appears.
  s08_pause         PredictPause holds 2 s and 7 s bars and question steady with 4.5 s countdown ring.
  s09_col_answer    Bracket draws from 2 s to 7 s as '7 − 2 = 5 s' builds; 'if type A activated' appears then clears; separate silencing test panel with empty bar slot enters.
  s10_grad_controls Hex hops 2->3; continuous BLUE light on bare TEAL cell grows RED warming halo while computed spontaneous spikes slow; clears to matched opsin vs marker-only patches with shared fiber and check tags.
  s11_grad_checks   Patch expression check blinks stray PURPLE opsin on GRAY neighbor; clears to 4-bar chart where PINK marker-only bars rise to 2 s and 2 s, computing '5 − 0 = 5 s'.
  s11b_grad_fail    Same 4-bar chart: PINK blue-light bar rises from 2 s to 7 s with live tracker, '+5 s' bracket draws, formula updates to '5 − 5 = 0 s'.
  s12_grad_unlocked Fiber feeds three schematic application cards (movement, waking, sight); clears to channelrhodopsin-2 gate returning above '2026 Nobel Prize · Physiology or Medicine' badge.
  s13_close         Corner badge grows into full HopLadder (here=3); four rung titles fill in on spoken cues.
  s14_end           Standard EndCard.
"""

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film Color Map
C_TYPE_A = TEAL          # #3FB8C0
C_TYPE_B = "#8B93A1"     # GRAY
C_WHITE  = TEXT          # #E8EAF0
C_OPSIN  = "#B07EF0"     # PURPLE
C_BLUE   = "#4AA8FF"     # BLUE
C_YELLOW = "#F5D547"     # YELLOW
C_POS    = "#FF9F43"     # ORANGE
C_NEG    = "#E0F2FE"     # ICE
C_VOLT   = "#5CE07E"     # GREEN
C_WARM   = "#FC6255"     # RED
C_MARKER = "#F48FB1"     # PINK
PATCH_BG = "#161C26"
PATCH_ST = "#4C586E"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Level Badge Helper
def _badge_label(idx, x, half, y_bot, spacing):
    lab = T(LEVEL_NAMES[idx], size=28, color=GOLD, weight=BOLD)
    if lab.width > 1.85:
        lab.scale(1.85 / lab.width)
    lab.move_to([x + half + 0.16, y_bot + 1.5 * spacing + 0.04, 0], aligned_edge=LEFT)
    return lab


def level_badge(level_index):
    """Mini hop ladder inside x [-6.3, -3.6], y [1.7, 3.5].
    Four rungs (simplest at bottom): Grade 7, High school, College, Graduate.
    Current rung laid in GOLD, Hex standing on it, level name to the right in GOLD bold.
    """
    x = -5.92
    y_bot = 1.94
    spacing = 0.34
    half = 0.19
    top_y = y_bot + 3 * spacing
    rails = VGroup(
        Line([x - half, y_bot - 0.14, 0], [x - half, top_y + 0.36, 0], color=C_WHITE, stroke_width=2.6),
        Line([x + half, y_bot - 0.14, 0], [x + half, top_y + 0.36, 0], color=C_WHITE, stroke_width=2.6),
    )
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0], color=C_WHITE, stroke_width=3.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line(
        [x - half * 0.85, y_bot + level_index * spacing, 0],
        [x + half * 0.85, y_bot + level_index * spacing, 0],
        color=GOLD, stroke_width=4.0,
    )
    gold.layout_ok = True
    hx = hex_mascot(0.34)
    hx.move_to([x, y_bot + level_index * spacing + hx.height / 2 + 0.02, 0])
    hx.layout_ok = True
    label = _badge_label(level_index, x, half, y_bot, spacing)
    g = VGroup(rails, rungs, gold, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = label
    g.x = x
    g.y_bot = y_bot
    g.spacing = spacing
    g.half = half
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_index, run_time=0.6):
    """Hex hops up one rung in a short arc, gold slides up, level name swaps cleanly with zero overlap."""
    target_y = badge.y_bot + new_index * badge.spacing
    stand_pt = np.array([badge.x, target_y + badge.hex.height / 2 + 0.02, 0])
    old_lab = badge.label
    new_lab = _badge_label(new_index, badge.x, badge.half, badge.y_bot, badge.spacing)
    badge.remove(old_lab)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(stand_pt),
        badge.gold.animate.move_to([badge.x, target_y, 0]),
        FadeOut(old_lab, run_time=run_time * 0.4),
        run_time=run_time * 0.65,
        rate_func=smooth,
    )
    scene.remove(old_lab)
    scene.play(FadeIn(new_lab, run_time=run_time * 0.35))
    badge.add(new_lab)
    badge.label = new_lab
    badge.level_index = new_index
    scene.play(badge.animate.scale(1.10), run_time=0.14, rate_func=there_and_back)


# ------------------------------------------------------------------ Optical Fiber & Cone
def build_fiber_tip(tip_x=0.3, tip_y=1.95, top_y=3.05, w_top=0.52, w_tip=0.22):
    body = Polygon(
        [tip_x - w_top / 2, top_y, 0],
        [tip_x + w_top / 2, top_y, 0],
        [tip_x + w_tip / 2, tip_y + 0.35, 0],
        [tip_x - w_tip / 2, tip_y + 0.35, 0],
        stroke_color=C_WHITE, stroke_width=2.5, fill_color="#3A4352", fill_opacity=0.95,
    )
    ferrule = Rectangle(
        width=w_tip, height=0.35,
        stroke_color=C_WHITE, stroke_width=2.5, fill_color="#5A667A", fill_opacity=0.95,
    ).move_to([tip_x, tip_y + 0.175, 0])
    tip_glow = Line(
        [tip_x - w_tip / 2, tip_y, 0], [tip_x + w_tip / 2, tip_y, 0],
        color=C_BLUE, stroke_width=4,
    )
    g = VGroup(body, ferrule, tip_glow)
    g.tip = np.array([tip_x, tip_y, 0.0])
    g.tip_glow = tip_glow
    return g


def light_cone(tip_pt, bottom_y, half_w, color=C_BLUE, opacity=0.22, top_half_w=0.10, stroke_opacity=None):
    tx, ty = tip_pt[0], tip_pt[1]
    so = min(1.0, opacity * 2.0) if stroke_opacity is None else stroke_opacity
    return Polygon(
        [tx - top_half_w, ty, 0],
        [tx + top_half_w, ty, 0],
        [tx + half_w, bottom_y, 0],
        [tx - half_w, bottom_y, 0],
        stroke_color=color, stroke_width=1.5, stroke_opacity=so,
        fill_color=color, fill_opacity=opacity,
    )


# ------------------------------------------------------------------ Opsins, Switches, Virus
def opsin_switch_icon(size=0.22, color=C_OPSIN):
    bar_l = RoundedRectangle(corner_radius=0.04, width=size * 0.42, height=size * 1.1,
                             stroke_color=color, stroke_width=2, fill_color=color, fill_opacity=0.85)
    bar_r = bar_l.copy()
    return VGroup(bar_l, bar_r).arrange(RIGHT, buff=size * 0.16)


def virus_carrier(radius=0.24, color=C_WHITE):
    core = RegularPolygon(n=6, radius=radius, stroke_color=color, stroke_width=2.5,
                          fill_color=color, fill_opacity=0.18)
    spikes = VGroup(*[
        Line(core.get_center() + radius * np.array([np.cos(a), np.sin(a), 0]),
             core.get_center() + (radius + 0.09) * np.array([np.cos(a), np.sin(a), 0]),
             color=color, stroke_width=2)
        for a in np.linspace(0, TAU, 6, endpoint=False)
    ])
    return VGroup(spikes, core)


def charge_badge(sign="+", radius=0.24):
    """Circle sized so the sign sits well inside with zero overflow."""
    color = C_POS if sign == "+" else C_NEG
    circ = Circle(radius=radius, stroke_color=color, stroke_width=2.5, fill_color=BG, fill_opacity=0.95)
    txt = M(sign, size=22, color=color).move_to(circ)
    g = VGroup(circ, txt)
    g.layout_ok = True
    return g


def pump_wheel(radius=0.46, color=C_OPSIN):
    """Distinct rotating-wheel pump icon (not a pore)."""
    outer = Circle(radius=radius, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.18)
    hub = Circle(radius=radius * 0.28, stroke_color=color, stroke_width=3, fill_color=BG, fill_opacity=1.0)
    spokes = VGroup(*[
        Line(
            hub.get_center() + radius * 0.28 * np.array([np.cos(a), np.sin(a), 0]),
            outer.get_center() + radius * 0.96 * np.array([np.cos(a), np.sin(a), 0]),
            color=color, stroke_width=4,
        )
        for a in np.linspace(0, TAU, 4, endpoint=False) + PI / 4
    ])
    g = VGroup(outer, spokes, hub)
    g.rotor = spokes
    return g


# ------------------------------------------------------------------ Shared Brain Patch
def _polyline_path(pts, color, width=3.5):
    m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
    m.set_points_smoothly([np.array([x, y, 0.0]) for x, y in pts])
    return m


def _neuron_mini(soma_xy, axon_pts, dend_offsets, color, r=0.34):
    sx, sy = soma_xy
    axon = _polyline_path([soma_xy] + axon_pts, color=color, width=3.6)
    dends = VGroup(*[
        Line([sx, sy, 0], [sx + dx, sy + dy, 0], color=color, stroke_width=2.6)
        for dx, dy in dend_offsets
    ])
    soma = Circle(radius=r, stroke_color=color, stroke_width=3.2, fill_color=color, fill_opacity=0.22).move_to([sx, sy, 0])
    nuc = Dot([sx, sy, 0], radius=0.09, color=color).set_opacity(0.65)
    g = VGroup(axon, dends, soma, nuc)
    g.axon = axon
    g.dends = dends
    g.soma = soma
    return g


def build_brain_patch(center=(0.3, -0.55), width=8.6, height=4.1, show_labels=True, include_label=True):
    """Schematic living-brain tissue patch with 3 TEAL type A and 3 GRAY type B neurons.
    Every soma is >= 1.5 units from every other soma; axons never cross another cell's soma.
    """
    cx, cy = center
    bg = RoundedRectangle(
        corner_radius=0.32, width=width, height=height,
        stroke_color=PATCH_ST, stroke_width=2.8, fill_color=PATCH_BG, fill_opacity=0.92,
    ).move_to([cx, cy, 0])

    # Fit cleanly inside 8.6 x 4.1
    a_specs = [
        ((-2.65,  0.60), [(-1.95,  0.52), (-1.45,  0.12), (-1.35, -0.32)], [(-0.52, 0.35), (-0.56, -0.14), (-0.18, 0.52)]),
        ((-0.05, -0.70), [( 0.62, -0.75), ( 1.20, -0.52), ( 1.62, -0.08)], [(-0.50, -0.28), (-0.40, 0.32), (0.05, -0.52)]),
        (( 2.35,  0.52), [( 3.00,  0.46), ( 3.45,  0.18), ( 3.75, -0.22)], [(-0.46, 0.38), (-0.48, -0.12), (0.12, 0.52)]),
    ]
    b_specs = [
        ((-2.35, -1.08), [(-1.72, -1.18), (-1.28, -1.42), (-0.82, -1.52)], [(-0.50, -0.18), (-0.44, 0.32), (-0.08, -0.50)]),
        (( 0.05,  0.86), [( 0.68,  0.90), ( 1.18,  1.12), ( 1.70,  1.22)], [(-0.50, 0.25), (-0.44, -0.28), (0.02, 0.50)]),
        (( 2.45, -1.08), [( 3.06, -1.14), ( 3.52, -1.36), ( 3.82, -1.52)], [(-0.48, -0.14), (-0.38, 0.32), (0.08, -0.50)]),
    ]

    type_a = VGroup(*[
        _neuron_mini((cx + sx, cy + sy), [(cx + px, cy + py) for px, py in ax], dends, C_TYPE_A)
        for (sx, sy), ax, dends in a_specs
    ])
    type_b = VGroup(*[
        _neuron_mini((cx + sx, cy + sy), [(cx + px, cy + py) for px, py in ax], dends, C_TYPE_B)
        for (sx, sy), ax, dends in b_specs
    ])

    g = VGroup(bg, type_b, type_a)
    g.bg = bg
    g.type_a = type_a
    g.type_b = type_b

    if show_labels:
        lab_a = T("type A", size=26, color=C_TYPE_A, weight=BOLD).move_to([cx - 2.65, cy + 1.50, 0])
        lab_b = T("type B", size=26, color=C_TYPE_B, weight=BOLD).move_to([cx + 0.05, cy + 1.62, 0])
        g.add(lab_a, lab_b)
        g.lab_a = lab_a
        g.lab_b = lab_b

    if include_label:
        tag = T("patch in living brain (schematic)", size=24, color=C_WHITE).move_to([cx, cy - height / 2 - 0.34, 0])
        g.add(tag)
        g.tag = tag

    return g


# ------------------------------------------------------------------ Voltage Trace Helpers
def _spike_wave(dt):
    if dt < 0 or dt > 0.55:
        return 0.0
    if dt < 0.08:
        return (dt / 0.08) ** 2 * 1.05
    if dt < 0.22:
        return 1.05 - ((dt - 0.08) / 0.14) * 1.28
    return -0.23 * np.exp(-(dt - 0.22) / 0.11)


def _blue_depol_trace(t, pulses, spike_on=None):
    v = 0.0
    for idx, (t0, t1) in enumerate(pulses):
        if t0 <= t <= t1:
            v += 0.42 * (1.0 - np.exp(-(t - t0) / 0.16))
        elif t > t1:
            v += 0.42 * (1.0 - np.exp(-(t1 - t0) / 0.16)) * np.exp(-(t - t1) / 0.22)
        if spike_on is None or spike_on[idx]:
            if t >= t0 + 0.12:
                v += 0.85 * _spike_wave(t - (t0 + 0.12))
    return float(np.clip(v, -0.35, 1.35))


def _silencing_trace(t, y_start, y_end, spont_spikes, rebound_spikes=()):
    v = 0.0
    if y_start <= t <= y_end:
        v = -0.30 * (1.0 - np.exp(-(t - y_start) / 0.18))
    elif t > y_end:
        v = -0.30 * (1.0 - np.exp(-(y_end - y_start) / 0.18)) * np.exp(-(t - y_end) / 0.20)
    for ts in spont_spikes:
        if t >= ts:
            v += 1.05 * _spike_wave(t - ts)
    for tr in rebound_spikes:
        if t >= tr:
            v += 1.05 * _spike_wave(t - tr)
    return float(np.clip(v, -0.42, 1.35))


def build_bar_chart(box=(-2.7, 3.0, -2.0, 2.0), x_labels=("light off", "blue light"), max_y=10.0, subtitle="10 s tests · example (schematic)"):
    x0, x1, y0, y1 = box
    y_axis = Line([x0, y0, 0], [x0, y1, 0], color=C_WHITE, stroke_width=3)
    x_axis = Line([x0, y0, 0], [x1, y0, 0], color=C_WHITE, stroke_width=3)
    ticks = VGroup()
    tlabels = VGroup()
    for val in [0, 2, 4, 6, 8, 10]:
        py = y0 + (val / max_y) * (y1 - y0)
        ticks.add(Line([x0 - 0.1, py, 0], [x0, py, 0], color=C_WHITE, stroke_width=2.5))
        tlabels.add(M(str(val), size=24, color=C_WHITE).next_to([x0 - 0.12, py, 0], LEFT, buff=0.08))
    y_title = T("seconds moving", size=26, color=C_WHITE, weight=BOLD).next_to([x0, y1, 0], UP, buff=0.22)
    y_title.align_to([x0 - 0.45, 0, 0], LEFT)
    sub = T(subtitle, size=24, color=C_WHITE).move_to([(x0 + x1) / 2 + 0.55, y1 + 0.78, 0])

    n = len(x_labels)
    xs = np.linspace(x0 + (x1 - x0) / (n + 1), x1 - (x1 - x0) / (n + 1), n)
    slots = VGroup()
    for lx, lab in zip(xs, x_labels):
        lbl = T(lab, size=26, color=C_WHITE).move_to([lx, y0 - 0.42, 0])
        slots.add(lbl)

    def y_of(val):
        return y0 + (val / max_y) * (y1 - y0)

    g = VGroup(y_axis, x_axis, ticks, tlabels, y_title, sub, slots)
    g.x0, g.x1, g.y0, g.y1 = x0, x1, y0, y1
    g.max_y = max_y
    g.xs = xs
    g.y_of = y_of
    g.slots = slots
    g.y_title = y_title
    g.subtitle = sub
    return g


def fiber_icon(x, y, lit=False, cone_h=0.42, cone_hw=0.26):
    """Small reusable optical fiber icon for bar charts (unlit gray or lit with downward BLUE cone)."""
    col = C_BLUE if lit else C_TYPE_B
    body = Polygon(
        [x - 0.14, y + 0.34, 0],
        [x + 0.14, y + 0.34, 0],
        [x + 0.08, y + 0.12, 0],
        [x - 0.08, y + 0.12, 0],
        stroke_color=C_WHITE if lit else C_TYPE_B,
        stroke_width=2.0,
        fill_color="#3A4352" if lit else "#2A303C",
        fill_opacity=0.95,
    )
    ferrule = Rectangle(
        width=0.16, height=0.12,
        stroke_color=C_WHITE if lit else C_TYPE_B,
        stroke_width=1.8,
        fill_color="#5A667A" if lit else "#3A404C",
        fill_opacity=0.95,
    ).move_to([x, y + 0.06, 0])
    tip = Line([x - 0.08, y, 0], [x + 0.08, y, 0], color=col, stroke_width=3.5)
    g = VGroup(body, ferrule, tip)
    if lit:
        cone = light_cone([x, y, 0], bottom_y=y - cone_h, half_w=cone_hw, color=C_BLUE, opacity=0.48, top_half_w=0.05, stroke_opacity=0.75)
        cone.set_z_index(-1)
        g.add(cone)
    return g


def build_4bar_chart(box=(-3.75, 5.10, -1.55, 1.55)):
    """Shared zero-based 4-bar chart for s11_grad_checks and s11b_grad_fail, clear of the top-left badge."""
    x0, x1, y0, y1 = box
    max_y = 10.0
    y_axis = Line([x0, y0, 0], [x0, y1, 0], color=C_WHITE, stroke_width=3)
    x_axis = Line([x0, y0, 0], [x1, y0, 0], color=C_WHITE, stroke_width=3)
    ticks = VGroup()
    tlabels = VGroup()
    for val in [0, 2, 4, 6, 8, 10]:
        py = y0 + (val / max_y) * (y1 - y0)
        ticks.add(Line([x0 - 0.1, py, 0], [x0, py, 0], color=C_WHITE, stroke_width=2.5))
        tlabels.add(M(str(val), size=22, color=C_WHITE).next_to([x0 - 0.12, py, 0], LEFT, buff=0.08))
    y_title = T("seconds moving", size=24, color=C_WHITE, weight=BOLD).next_to([x0, y1, 0], UP, buff=0.18)
    y_title.align_to([x0 - 0.05, 0, 0], LEFT)
    sub = T("10 s tests · example (schematic)", size=22, color=C_WHITE).move_to([(x0 + x1) / 2 + 1.55, y1 + 0.56, 0])

    xs = [-2.85, -1.35, 2.15, 3.65]
    grp_ops = T("opsin", size=24, color=C_OPSIN, weight=BOLD).move_to([(xs[0] + xs[1]) / 2, y0 - 0.86, 0])
    grp_mrk = T("marker only", size=24, color=C_MARKER, weight=BOLD).move_to([(xs[2] + xs[3]) / 2, y0 - 0.86, 0])
    lbls = VGroup(
        T("light off", size=22, color=C_WHITE).move_to([xs[0], y0 - 0.36, 0]),
        T("blue light", size=22, color=C_WHITE).move_to([xs[1], y0 - 0.36, 0]),
        T("light off", size=22, color=C_WHITE).move_to([xs[2], y0 - 0.36, 0]),
        T("blue light", size=22, color=C_WHITE).move_to([xs[3], y0 - 0.36, 0]),
    )
    divider = DashedLine([(xs[1] + xs[2]) / 2, y0, 0], [(xs[1] + xs[2]) / 2, y1, 0],
                         color=PATCH_ST, stroke_width=2, dash_length=0.12)

    def y_of(val):
        return y0 + (val / max_y) * (y1 - y0)

    g = VGroup(y_axis, x_axis, ticks, tlabels, y_title, sub, grp_ops, grp_mrk, lbls, divider)
    g.xs = xs
    g.y0, g.y1 = y0, y1
    g.y_of = y_of
    g.max_y = max_y
    return g


def live_bar(x, y0, y_of, tracker, width=0.90, color=C_OPSIN, filled=True, val_fmt="{:.0f} s", show_label=True):
    def mk_bar():
        v = max(0.02, tracker.get_value())
        h = max(0.02, y_of(v) - y0)
        return Rectangle(
            width=width, height=h,
            stroke_color=color, stroke_width=3.5,
            fill_color=color, fill_opacity=(0.82 if filled else 0.14),
        ).move_to([x, y0 + h / 2, 0])

    if not show_label:
        return always_redraw(mk_bar), None

    def mk_lbl():
        v = tracker.get_value()
        py = y_of(max(0.02, v))
        return M(val_fmt.format(v), size=28, color=C_WHITE).move_to([x, py + 0.28, 0])

    return always_redraw(mk_bar), always_redraw(mk_lbl)


def bracket_between(x, y_low, y_high, label_text, color=C_WHITE, side=RIGHT, label_size=26):
    d = 1.0 if side is RIGHT else -1.0
    stem = Line([x, y_low, 0], [x, y_high, 0], color=color, stroke_width=3.2)
    cap_lo = Line([x - 0.14 * d, y_low, 0], [x, y_low, 0], color=color, stroke_width=3.2)
    cap_hi = Line([x - 0.14 * d, y_high, 0], [x, y_high, 0], color=color, stroke_width=3.2)
    lab = M(label_text, size=label_size, color=color).next_to([x, (y_low + y_high) / 2, 0], side, buff=0.14)
    return VGroup(stem, cap_lo, cap_hi, lab)


# ================================================================== SCENES
class S00G7Hook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        patch = build_brain_patch(center=(-0.15, -0.52), width=8.2, height=3.95, show_labels=False)
        fiber = build_fiber_tip(tip_x=-0.15, tip_y=1.78, top_y=2.95)
        self.add(patch, fiber)
        self.play(FadeIn(badge), run_time=0.45)

        self.at("two kinds")
        lab_a = T("type A", size=28, color=C_TYPE_A, weight=BOLD).move_to([-2.78, 0.98, 0])
        lab_b = T("type B", size=28, color=C_TYPE_B, weight=BOLD).move_to([-0.10, 1.08, 0])
        self.play(
            FadeIn(lab_a, shift=UP * 0.1),
            FadeIn(lab_b, shift=UP * 0.1),
            patch.type_a.animate.set_stroke(width=4.6),
            run_time=0.7,
        )
        self.play(
            patch.type_a.animate.set_stroke(width=3.2),
            patch.type_b.animate.set_stroke(width=4.6),
            run_time=0.6,
        )

        self.at("mixed together")
        self.play(
            patch.type_b.animate.set_stroke(width=3.2),
            *[ShowPassingFlash(n.axon.copy().set_stroke(C_TYPE_A, 5.5), time_width=0.45) for n in patch.type_a],
            *[ShowPassingFlash(n.axon.copy().set_stroke(C_TYPE_B, 5.0), time_width=0.45) for n in patch.type_b],
            run_time=1.3,
        )

        self.at("Can one kind")
        q_circ = Circle(radius=0.58, stroke_color=C_WHITE, stroke_width=3.5, fill_color=PATCH_BG, fill_opacity=0.95).move_to([5.15, 0.10, 0])
        q_mark = T("?", size=54, color=C_WHITE, weight=BOLD).move_to(q_circ)
        q_lab = T("more movement?", size=22, color=C_WHITE).next_to(q_circ, DOWN, buff=0.22)
        self.play(
            FadeIn(q_circ, scale=0.8),
            Write(q_mark),
            FadeIn(q_lab, shift=UP * 0.10),
            run_time=0.6,
        )

        self.at("move more")
        self.play(patch.type_a.animate.set_stroke(width=4.8), run_time=0.5)
        self.play(patch.type_a.animate.set_stroke(width=3.2), run_time=0.4)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Optogenetics, From Light Switches to Controls"


class S02G7Switch(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        patch = build_brain_patch(center=(0.45, -0.35), width=8.6, height=4.0, show_labels=True, include_label=False)
        patch_tag = T("patch in living brain (schematic)", size=22, color=C_WHITE).move_to([-0.2, -2.68, 0])
        fiber = build_fiber_tip(tip_x=0.45, tip_y=2.24, top_y=2.92)
        self.add(badge, patch, patch_tag, fiber)

        self.at("optogenetics")
        title = T("Optogenetics", size=38, color=C_WHITE, weight=BOLD).move_to([0.45, 3.30, 0])
        self.play(FadeIn(title, shift=DOWN * 0.12), run_time=0.6)

        self.at("wiring a light")
        switches = VGroup()
        starts = [[-4.8, 0.4, 0], [-0.8, 2.3, 0], [5.4, 0.5, 0]]
        for n, st in zip(patch.type_a, starts):
            sw = opsin_switch_icon(size=0.20, color=C_OPSIN)
            target = n.soma.get_center() + np.array([-0.24, 0.30, 0])
            sw.move_to(st)
            sw.target_pt = target
            switches.add(sw)
        self.play(
            *[sw.animate.move_to(sw.target_pt) for sw in switches],
            run_time=1.35,
            rate_func=smooth,
        )

        self.at("A flash covers")
        cone = light_cone(fiber.tip, bottom_y=patch.bg.get_bottom()[1] + 0.08, half_w=4.15, color=C_BLUE, opacity=0.20, stroke_opacity=0.28)
        self.play(FadeIn(cone, run_time=0.35), fiber.tip_glow.animate.set_stroke(C_BLUE, 7), run_time=0.35)
        self.wait(0.75)
        self.play(FadeOut(cone, run_time=0.35), fiber.tip_glow.animate.set_stroke(C_BLUE, 4), run_time=0.35)

        self.at("only wired cells")
        self.play(patch.type_b.animate.set_opacity(0.42), run_time=0.25)
        for sw in switches:
            halo = Circle(radius=0.34, stroke_color=C_WHITE, stroke_width=3.0, fill_color=C_OPSIN, fill_opacity=0.45).move_to(sw.get_center())
            self.play(
                FadeIn(halo, scale=0.7),
                sw.animate.scale(1.55).set_color(C_WHITE),
                run_time=0.26,
            )
            self.play(
                FadeOut(halo, scale=1.2),
                sw.animate.scale(1 / 1.55).set_color(C_OPSIN),
                run_time=0.28,
            )

        self.at("flash lasting")
        px0, py0 = -5.85, -3.28
        pulse_line = VMobject(stroke_color=C_BLUE, stroke_width=4.5)
        pulse_line.set_points_as_corners([
            [px0, py0, 0], [px0 + 0.38, py0, 0],
            [px0 + 0.38, py0 + 0.38, 0], [px0 + 0.68, py0 + 0.38, 0],
            [px0 + 0.68, py0, 0], [px0 + 1.12, py0, 0],
        ])
        self.play(Create(pulse_line), run_time=0.55)

        self.at("one hundredth of a second")
        pulse_badge = T("flash: 1/100 s", size=24, color=C_BLUE, weight=BOLD).next_to(pulse_line, RIGHT, buff=0.20)
        pulse_badge.set_opacity(1.0)
        self.play(FadeIn(pulse_badge, scale=1.15), run_time=0.35)

        self.at("send a signal")
        axon = patch.type_a[1].axon
        sig_dot = Dot(axon.get_start(), radius=0.14, color=C_VOLT, stroke_color=C_WHITE, stroke_width=2)
        ex_tag = T("example response (schematic)", size=24, color=C_WHITE).move_to([3.55, -3.22, 0])
        self.add(sig_dot)
        self.play(
            MoveAlongPath(sig_dot, axon),
            ShowPassingFlash(axon.copy().set_stroke(C_VOLT, 6.5), time_width=0.5),
            FadeIn(ex_tag),
            run_time=1.35,
            rate_func=linear,
        )
        self.play(FadeOut(sig_dot), run_time=0.3)
        self.finish()


class S03HsTarget(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        scope = scope_tag("schematic")
        self.add(badge, scope)

        def big_cell(cx, cy, color, label_text):
            axon = _polyline_path(
                [(cx, cy - 1.30), (cx, cy - 1.98), (cx + 0.55, cy - 2.30)],
                color=color, width=5.5,
            )
            soma = Circle(radius=1.32, stroke_color=color, stroke_width=5,
                          fill_color=color, fill_opacity=0.16).move_to([cx, cy, 0])
            lbl = T(label_text, size=30, color=color, weight=BOLD).next_to(soma, UP, buff=0.22)
            g = VGroup(axon, soma, lbl)
            g.axon = axon
            g.soma = soma
            g.lbl = lbl
            return g

        cell_a = big_cell(-2.05, -0.35, C_TYPE_A, "type A")
        cell_b = big_cell( 2.25, -0.35, C_TYPE_B, "type B")
        self.add(cell_a, cell_b)

        self.at("a virus carries")
        hop_badge(self, badge, 1, run_time=0.55)

        v_a = virus_carrier(0.26, C_WHITE).move_to([-4.6, 1.85, 0])
        v_b = virus_carrier(0.26, C_WHITE).move_to([4.8, 1.85, 0])
        self.play(FadeIn(v_a), FadeIn(v_b), run_time=0.3)
        self.play(
            v_a.animate.move_to(cell_a.soma.get_center() + UP * 0.25),
            v_b.animate.move_to(cell_b.soma.get_center() + UP * 0.25),
            run_time=1.05,
            rate_func=smooth,
        )

        gene_a = boxed_label("opsin gene", color=C_WHITE, size=24, pad=0.14, stroke=2.5, fill_opacity=0.12, corner_radius=0.05)
        gene_b = gene_a.copy()
        gene_a.move_to(cell_a.soma.get_center() + UP * 0.25)
        gene_b.move_to(cell_b.soma.get_center() + UP * 0.25)
        self.play(
            FadeOut(v_a, scale=1.4),
            FadeOut(v_b, scale=1.4),
            FadeIn(gene_a, scale=0.6),
            FadeIn(gene_b, scale=0.6),
            run_time=0.65,
        )

        self.at("Genetic targeting")
        sw_a = boxed_label("ON", color=C_WHITE, size=26, pad=0.12, stroke=2.5, fill_opacity=0.22, corner_radius=0.06)
        sw_b = boxed_label("OFF", color=C_WHITE, size=26, pad=0.12, stroke=2.5, fill_opacity=0.06, corner_radius=0.06)
        sw_a.move_to(cell_a.soma.get_center() + DOWN * 0.48)
        sw_b.move_to(cell_b.soma.get_center() + DOWN * 0.48)
        intent = T("intended targeting", size=26, color=C_WHITE).move_to([0.1, -3.18, 0])
        self.play(FadeIn(sw_a, shift=UP * 0.1), FadeIn(sw_b, shift=UP * 0.1), FadeIn(intent), run_time=0.65)

        self.at("build opsins")
        opsins_a = VGroup()
        angles = [0.6, 1.57, 2.54, 3.65, -0.5]
        for ang in angles:
            op = opsin_switch_icon(size=0.22, color=C_OPSIN)
            op.move_to(cell_a.soma.get_center())
            op.dest = cell_a.soma.get_center() + 1.32 * np.array([np.cos(ang), np.sin(ang), 0])
            opsins_a.add(op)
        ops_lbl = T("opsin", size=26, color=C_OPSIN, weight=BOLD).move_to([cell_a.soma.get_left()[0] - 0.72, -0.1, 0])
        self.play(
            *[op.animate.move_to(op.dest) for op in opsins_a],
            FadeIn(ops_lbl),
            run_time=1.05,
        )

        self.at("An optical fiber")
        fiber = build_fiber_tip(tip_x=0.1, tip_y=2.35, top_y=3.35)
        fib_lbl = T("optical fiber", size=26, color=C_WHITE).next_to(fiber, RIGHT, buff=0.22)
        self.play(FadeIn(fiber, shift=DOWN * 0.3), FadeIn(fib_lbl), run_time=0.65)

        self.at("brings light")
        # Wide cone covering both cells cleanly with soft background z-index
        cone = light_cone(fiber.tip, bottom_y=-1.68, half_w=4.45, color=C_BLUE, opacity=0.15, stroke_opacity=0.22)
        cone.set_z_index(-2)
        self.play(FadeIn(cone), fiber.tip_glow.animate.set_stroke(C_BLUE, 7), run_time=0.45)

        sig = Dot(cell_a.axon.get_start(), radius=0.15, color=C_VOLT, stroke_color=C_WHITE, stroke_width=2)
        self.add(sig)
        self.play(
            MoveAlongPath(sig, cell_a.axon),
            ShowPassingFlash(cell_a.axon.copy().set_stroke(C_VOLT, 7.5), time_width=0.55),
            run_time=1.1,
            rate_func=linear,
        )
        self.play(FadeOut(sig), run_time=0.25)
        self.finish()


class S04HsOpsins(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        scope = scope_tag("schematic")
        self.add(badge, scope)

        # --- BEAT 1: Large close-up of TEAL membrane + PURPLE channelrhodopsin-2 gate
        mem_y = -0.35
        mem_h = 0.42
        mem_left = Rectangle(width=4.6, height=mem_h, stroke_color=C_TYPE_A, stroke_width=3,
                             fill_color=C_TYPE_A, fill_opacity=0.26).move_to([-2.92, mem_y, 0])
        mem_right = mem_left.copy().move_to([2.92, mem_y, 0])
        out_lbl = T("outside", size=24, color=C_WHITE).move_to([-4.25, mem_y + 0.56, 0])
        in_lbl_b1 = T("inside", size=24, color=C_WHITE).move_to([-4.25, mem_y - 0.56, 0])
        gate_l = RoundedRectangle(corner_radius=0.08, width=0.52, height=1.22,
                                  stroke_color=C_OPSIN, stroke_width=3.5, fill_color=C_OPSIN, fill_opacity=0.85).move_to([-0.30, mem_y, 0])
        gate_r = gate_l.copy().move_to([0.30, mem_y, 0])
        gate_lbl = T("channelrhodopsin-2", size=28, color=C_OPSIN, weight=BOLD).move_to([3.35, mem_y - 0.95, 0])
        fiber = build_fiber_tip(tip_x=0.0, tip_y=2.05, top_y=3.10)
        cone = light_cone(fiber.tip, bottom_y=mem_y + 0.25, half_w=1.45, color=C_BLUE, opacity=0.24)
        cone.set_z_index(-2)

        # ORANGE '+' badges already waiting in outside space beside the cone, never touching the fiber
        charges = VGroup(*[charge_badge("+", radius=0.23) for _ in range(5)])
        wait_pts = [(-2.35, 1.40), (2.25, 1.35), (-2.05, 0.92), (2.05, 0.92), (-2.95, 1.05)]
        end_pts  = [(-1.05, -1.85), (1.05, -1.85), (-0.48, -2.35), (0.48, -2.35), (0.0, -1.95)]
        for ch, (wx, wy) in zip(charges, wait_pts):
            ch.move_to([wx, wy, 0])

        self.add(mem_left, mem_right, out_lbl, in_lbl_b1, gate_l, gate_r, gate_lbl, fiber, charges)

        self.at("Blue light opens")
        self.play(FadeIn(cone), fiber.tip_glow.animate.set_stroke(C_BLUE, 7), run_time=0.45)
        self.play(
            gate_l.animate.shift(LEFT * 0.56),
            gate_r.animate.shift(RIGHT * 0.56),
            run_time=0.7,
        )

        self.at("positive charges")
        # Route strictly through x=0 center of open pore (clear of gate top 0.26, bottom -0.96, walls +-0.60)
        charge_anims = []
        for ch, (wx, wy), (ex, ey) in zip(charges, wait_pts, end_pts):
            pth = VMobject()
            pth.set_points_as_corners([
                np.array([wx, wy, 0.0]),
                np.array([0.0, max(wy - 0.12, mem_y + 1.02), 0.0]),
                np.array([0.0, mem_y + 0.96, 0.0]),
                np.array([0.0, mem_y - 1.02, 0.0]),
                np.array([ex, ey, 0.0]),
            ])
            charge_anims.append(MoveAlongPath(ch, pth, run_time=1.10, rate_func=smooth))
        self.play(LaggedStart(*charge_anims, lag_ratio=0.22))

        # --- BEAT 2: Shrink membrane close-up to inset; enter scrolling voltage trace synced to t_tr
        self.at("voltage rises")
        beat1_grp = VGroup(charges, mem_left, mem_right, out_lbl, in_lbl_b1, gate_l, gate_r, gate_lbl, fiber, cone)
        self.play(FadeOut(beat1_grp), run_time=0.32)

        inset_box = RoundedRectangle(corner_radius=0.14, width=3.55, height=1.85,
                                     stroke_color=PATCH_ST, stroke_width=2.2, fill_color=PATCH_BG, fill_opacity=0.92).move_to([3.95, 1.45, 0])
        in_mem_l = Rectangle(width=1.18, height=0.18, stroke_color=C_TYPE_A, stroke_width=2, fill_color=C_TYPE_A, fill_opacity=0.35).move_to([3.05, 1.42, 0])
        in_mem_r = in_mem_l.copy().move_to([4.85, 1.42, 0])
        in_lbl = T("channelrhodopsin-2", size=22, color=C_OPSIN).move_to([3.95, 0.84, 0])

        pulses = [(0.6, 1.4), (2.9, 3.6), (5.2, 5.9)]
        t_tr = ValueTracker(0.0)

        def _gate_open_frac(tv):
            for t0, t1 in pulses:
                if t0 <= tv <= t1:
                    ramp = min(1.0, (tv - t0) / 0.12)
                    return ramp
                if t1 < tv < t1 + 0.12:
                    return max(0.0, 1.0 - (tv - t1) / 0.12)
            return 0.0

        def _mk_in_gl():
            dx = 0.15 * _gate_open_frac(t_tr.get_value())
            return RoundedRectangle(corner_radius=0.04, width=0.22, height=0.52, stroke_color=C_OPSIN, stroke_width=2.5,
                                    fill_color=C_OPSIN, fill_opacity=0.85).move_to([3.82 - dx, 1.42, 0])

        def _mk_in_gr():
            dx = 0.15 * _gate_open_frac(t_tr.get_value())
            return RoundedRectangle(corner_radius=0.04, width=0.22, height=0.52, stroke_color=C_OPSIN, stroke_width=2.5,
                                    fill_color=C_OPSIN, fill_opacity=0.85).move_to([4.08 + dx, 1.42, 0])

        def _mk_in_cone():
            f = _gate_open_frac(t_tr.get_value())
            c = light_cone([3.95, 2.22, 0], bottom_y=1.52, half_w=0.68, color=C_BLUE, opacity=0.30 * f, top_half_w=0.05, stroke_opacity=0.55 * f)
            c.set_z_index(-1)
            return c

        # Static closed gate halves fade in together with the teal membrane bars so they never vanish
        in_gl_init = RoundedRectangle(corner_radius=0.04, width=0.22, height=0.52, stroke_color=C_OPSIN, stroke_width=2.5,
                                      fill_color=C_OPSIN, fill_opacity=0.85).move_to([3.82, 1.42, 0])
        in_gr_init = RoundedRectangle(corner_radius=0.04, width=0.22, height=0.52, stroke_color=C_OPSIN, stroke_width=2.5,
                                      fill_color=C_OPSIN, fill_opacity=0.85).move_to([4.08, 1.42, 0])
        in_gl = always_redraw(_mk_in_gl)
        in_gr = always_redraw(_mk_in_gr)
        in_cone = always_redraw(_mk_in_cone)
        in_static = VGroup(inset_box, in_mem_l, in_mem_r, in_lbl)

        P = Plot(box=(-5.2, 4.9, -1.85, 0.30), xr=(0, 8.0), yr=(-0.45, 1.35),
                 xticks=(), yticks=(), xlabel="time", ylabel="voltage", color=C_WHITE, label_size=24)
        thresh_line = P.hline(0.35, label="firing level", color=C_WHITE, size=22, dashed=True)
        ex_lbl = T("example response (schematic)", size=22, color=C_WHITE).move_to([0.0, 2.55, 0])

        strip_y = -2.80
        strip_lbl = T("light on", size=22, color=C_BLUE).move_to([-5.95, strip_y, 0])
        pulse_bars = VGroup(*[
            Rectangle(width=P.pt(t1, 0)[0] - P.pt(t0, 0)[0], height=0.24,
                      stroke_width=0, fill_color=C_BLUE, fill_opacity=0.88).move_to(
                [(P.pt(t0, 0)[0] + P.pt(t1, 0)[0]) / 2, strip_y, 0]
            )
            for t0, t1 in pulses
        ])

        trace = P.live_curve(lambda t: _blue_depol_trace(t, pulses), t_tr, color=C_VOLT, width=4.8)

        self.play(
            FadeIn(in_static), FadeIn(in_gl_init), FadeIn(in_gr_init),
            FadeIn(P), FadeIn(thresh_line), FadeIn(strip_lbl), FadeIn(pulse_bars), FadeIn(ex_lbl),
            run_time=0.40,
        )
        self.remove(in_gl_init, in_gr_init)
        self.add(in_cone, in_gl, in_gr, trace)
        self.play(t_tr.animate.set_value(0.82), run_time=0.95, rate_func=linear)

        self.at("At firing level")
        self.play(t_tr.animate.set_value(1.55), run_time=0.8, rate_func=linear)
        spike_lbl = T("spike", size=24, color=C_VOLT, weight=BOLD).next_to(P.pt(0.8, 1.15), UP, buff=0.08)
        self.play(FadeIn(spike_lbl), t_tr.animate.set_value(2.15), run_time=0.5, rate_func=linear)
        # Gate and cone automatically open/close strictly in sync with pulses 2 & 3 via t_tr!
        self.play(t_tr.animate.set_value(7.85), run_time=3.4, rate_func=linear)

        # --- BEAT 3: Yellow silencing trial with membrane-embedded rotating pump wheel
        self.at("Yellow light")
        beat2_grp = VGroup(in_static, in_cone, in_gl, in_gr, P, thresh_line, strip_lbl, pulse_bars, trace, spike_lbl, ex_lbl)
        self.play(FadeOut(beat2_grp), run_time=0.28)

        sil_title = T("separate silencing trial", size=28, color=C_YELLOW, weight=BOLD).move_to([-0.55, 2.55, 0])
        P2 = Plot(box=(-5.2, 4.9, -1.85, 0.30), xr=(0, 8.0), yr=(-0.45, 1.35),
                  xticks=(), yticks=(), xlabel="time", ylabel="voltage", color=C_WHITE, label_size=24)
        thresh2 = P2.hline(0.35, label="firing level", color=C_WHITE, size=22, dashed=True)
        y_start, y_end = 1.6, 6.8
        y_strip_lbl = T("yellow", size=22, color=C_YELLOW).move_to([-5.95, strip_y, 0])
        y_bar = Rectangle(
            width=P2.pt(y_end, 0)[0] - P2.pt(y_start, 0)[0], height=0.24,
            stroke_width=0, fill_color=C_YELLOW, fill_opacity=0.88,
        ).move_to([(P2.pt(y_start, 0)[0] + P2.pt(y_end, 0)[0]) / 2, strip_y, 0])

        pump_box = RoundedRectangle(corner_radius=0.14, width=3.95, height=2.05,
                                    stroke_color=PATCH_ST, stroke_width=2.2, fill_color=PATCH_BG, fill_opacity=0.92).move_to([3.95, 1.48, 0])
        pump_box.set_z_index(-2)
        pm_l = Rectangle(width=1.32, height=0.20, stroke_color=C_TYPE_A, stroke_width=2, fill_color=C_TYPE_A, fill_opacity=0.35).move_to([2.85, 1.48, 0])
        pm_r = pm_l.copy().move_to([5.05, 1.48, 0])
        p_out = T("outside", size=22, color=C_WHITE).move_to([2.74, 1.94, 0])
        p_in = T("inside", size=22, color=C_WHITE).move_to([2.74, 1.00, 0])
        pw = pump_wheel(radius=0.38, color=C_OPSIN).move_to([3.95, 1.48, 0])
        pw.set_z_index(2)
        pw_lbl = T("pump", size=22, color=C_OPSIN, weight=BOLD).move_to([4.98, 0.90, 0])
        # Yellow fiber tip + bright yellow light cone in FRONT of pump_box (behind pump wheel)
        y_fib = Polygon(
            [3.82, 2.50, 0], [4.08, 2.50, 0], [4.02, 2.34, 0], [3.88, 2.34, 0],
            stroke_color=C_WHITE, stroke_width=1.8, fill_color="#5A667A", fill_opacity=0.95,
        )
        y_fib_tip = Line([3.88, 2.34, 0], [4.02, 2.34, 0], color=C_YELLOW, stroke_width=4.0)
        y_cone = light_cone([3.95, 2.34, 0], bottom_y=1.52, half_w=0.78, color=C_YELLOW, opacity=0.38, top_half_w=0.06, stroke_opacity=0.72)
        y_cone.set_z_index(1)

        spont = [0.65, 1.25, 7.35]
        t_s = ValueTracker(0.0)
        trace2 = P2.live_curve(lambda t: _silencing_trace(t, y_start, y_end, spont), t_s, color=C_VOLT, width=4.8)

        # Clean sequential fade-in of Beat 3 with zero overlap
        self.play(
            FadeIn(VGroup(sil_title, P2, thresh2, y_strip_lbl, y_bar, pump_box, pm_l, pm_r, p_out, p_in, y_cone, y_fib, y_fib_tip, pw, pw_lbl)),
            run_time=0.32,
        )
        self.add(trace2)
        self.play(t_s.animate.set_value(2.6), run_time=1.20, rate_func=linear)

        self.at("pump")
        # Stream multiple negative '−' charge badges inward as the pump wheel turns
        negs = [charge_badge("−", radius=0.17).move_to([3.95, 2.16, 0]) for _ in range(4)]
        for ng in negs:
            ng.set_z_index(3)
        self.add(negs[0])
        self.play(
            Rotate(pw.rotor, angle=-PI, about_point=pw.get_center()),
            t_s.animate.set_value(4.0),
            negs[0].animate.move_to([3.95, 0.78, 0]),
            run_time=0.75,
            rate_func=linear,
        )
        self.add(negs[1])
        self.play(
            FadeOut(negs[0], run_time=0.15),
            Rotate(pw.rotor, angle=-PI, about_point=pw.get_center()),
            t_s.animate.set_value(5.1),
            negs[1].animate.move_to([3.95, 0.78, 0]),
            run_time=0.75,
            rate_func=linear,
        )

        self.at("below firing")
        self.add(negs[2])
        self.play(
            FadeOut(negs[1], run_time=0.15),
            Rotate(pw.rotor, angle=-PI, about_point=pw.get_center()),
            t_s.animate.set_value(6.3),
            negs[2].animate.move_to([3.95, 0.78, 0]),
            run_time=0.78,
            rate_func=linear,
        )
        self.add(negs[3])
        self.play(
            FadeOut(negs[2], run_time=0.15),
            Rotate(pw.rotor, angle=-PI, about_point=pw.get_center()),
            t_s.animate.set_value(7.4),
            negs[3].animate.move_to([3.95, 0.78, 0]),
            run_time=0.78,
            rate_func=linear,
        )
        self.play(FadeOut(negs[3]), run_time=0.20)
        self.finish()


class S05HsCareers(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        top_fiber = build_fiber_tip(tip_x=0.0, tip_y=2.36, top_y=3.15, w_top=0.44, w_tip=0.20)
        self.add(badge, top_fiber)

        def make_card(cx, job_title, sub_title, icon_mob, cone_bottom_y=0.05):
            cy = -0.42
            box = RoundedRectangle(
                corner_radius=0.18, width=3.55, height=3.65,
                stroke_color=PATCH_ST, stroke_width=2.6,
                fill_color=PATCH_BG, fill_opacity=0.92,
            ).move_to([cx, cy, 0])
            box.set_z_index(-2)
            # Small optical fiber tip inside top of card emitting a translucent BLUE beam
            fib_tip_y = cy + 1.32
            fib_stub = VGroup(
                Polygon(
                    [cx - 0.12, fib_tip_y + 0.30, 0],
                    [cx + 0.12, fib_tip_y + 0.30, 0],
                    [cx + 0.07, fib_tip_y + 0.08, 0],
                    [cx - 0.07, fib_tip_y + 0.08, 0],
                    stroke_color=C_WHITE, stroke_width=1.8, fill_color="#4A5568", fill_opacity=0.95,
                ),
                Line([cx - 0.07, fib_tip_y + 0.08, 0], [cx + 0.07, fib_tip_y + 0.08, 0], color=C_BLUE, stroke_width=3.5),
            )
            cone = light_cone([cx, fib_tip_y + 0.08, 0], bottom_y=cone_bottom_y, half_w=0.95,
                              color=C_BLUE, opacity=0.22, top_half_w=0.06, stroke_opacity=0.38)
            cone.set_z_index(-1)
            icon_mob.move_to([cx, cy + 0.10, 0])
            lbl = T(job_title, size=24, color=C_WHITE, weight=BOLD).move_to([cx, cy - 1.12, 0])
            sub = T(sub_title, size=22, color=C_WHITE).move_to([cx, cy - 1.52, 0])
            feed = Line(top_fiber.tip, [cx, cy + 1.82, 0], color=C_BLUE, stroke_width=2.2, stroke_opacity=0.45)
            feed.set_z_index(-3)
            card = VGroup(box, cone, fib_stub, icon_mob, lbl, sub)
            card.cone = cone
            card.feed = feed
            return card

        # (1) Schematic brain slice (bilateral lobes with cortical folds)
        lobe_l = Ellipse(width=1.08, height=1.28, stroke_color=C_WHITE, stroke_width=2.8, fill_color=C_WHITE, fill_opacity=0.07).shift(LEFT * 0.44)
        lobe_r = Ellipse(width=1.08, height=1.28, stroke_color=C_WHITE, stroke_width=2.8, fill_color=C_WHITE, fill_opacity=0.07).shift(RIGHT * 0.44)
        brain = VGroup(
            lobe_l, lobe_r,
            Line([0, 0.56, 0], [0, -0.56, 0], color=C_WHITE, stroke_width=2.2),
            Arc(radius=0.32, start_angle=0.5, angle=1.9, stroke_color=C_WHITE, stroke_width=2.0).shift(LEFT * 0.48 + UP * 0.16),
            Arc(radius=0.30, start_angle=3.4, angle=1.9, stroke_color=C_WHITE, stroke_width=2.0).shift(LEFT * 0.48 + DOWN * 0.18),
            Arc(radius=0.32, start_angle=0.7, angle=1.9, stroke_color=C_WHITE, stroke_width=2.0).shift(RIGHT * 0.46 + UP * 0.16),
            Arc(radius=0.30, start_angle=3.7, angle=1.9, stroke_color=C_WHITE, stroke_width=2.0).shift(RIGHT * 0.46 + DOWN * 0.18),
            Dot([0.32, 0.12, 0], radius=0.09, color=C_BLUE),
        )
        card1 = make_card(-4.05, "neuroscientist", "brain circuits", brain, cone_bottom_y=-0.35)

        # (2) Microscope slide holding spinal cord cross-section with butterfly/H gray matter
        slide = RoundedRectangle(corner_radius=0.06, width=2.55, height=1.42,
                                 stroke_color=C_WHITE, stroke_width=2.4, fill_color=C_WHITE, fill_opacity=0.04)
        cord_outer = Ellipse(width=1.68, height=1.08, stroke_color=C_WHITE, stroke_width=2.8, fill_color=C_WHITE, fill_opacity=0.08)
        butterfly = VMobject(stroke_color=C_WHITE, stroke_width=2.4, fill_color=C_WHITE, fill_opacity=0.22)
        butterfly.set_points_smoothly([
            np.array([-0.46,  0.34, 0]),
            np.array([-0.24,  0.14, 0]),
            np.array([ 0.00,  0.10, 0]),
            np.array([ 0.24,  0.14, 0]),
            np.array([ 0.46,  0.34, 0]),
            np.array([ 0.34,  0.00, 0]),
            np.array([ 0.50, -0.32, 0]),
            np.array([ 0.20, -0.14, 0]),
            np.array([ 0.00, -0.10, 0]),
            np.array([-0.20, -0.14, 0]),
            np.array([-0.50, -0.32, 0]),
            np.array([-0.34,  0.00, 0]),
            np.array([-0.46,  0.34, 0]),
        ])
        cord_canal = Dot([0, 0, 0], radius=0.05, color=BG)
        cord = VGroup(slide, cord_outer, butterfly, cord_canal)
        card2 = make_card(0.0, "pain researcher", "spinal pathways", cord, cone_bottom_y=-0.35)

        # (3) Cutaway gut-tube cross-section with glowing nerve line along the tube wall
        gut_outer = Ellipse(width=1.88, height=1.18, stroke_color=C_WHITE, stroke_width=2.8, fill_color=C_WHITE, fill_opacity=0.06)
        gut_inner = Ellipse(width=1.16, height=0.66, stroke_color=C_WHITE, stroke_width=2.2, fill_color=BG, fill_opacity=0.90)
        # Small mucosal folds around the lumen ring
        folds = VGroup(*[
            Line(
                [0.58 * np.cos(a), 0.33 * np.sin(a), 0],
                [0.72 * np.cos(a), 0.42 * np.sin(a), 0],
                color=C_WHITE, stroke_width=2.0,
            )
            for a in np.linspace(0, TAU, 10, endpoint=False)
        ])
        nerve_line = Arc(radius=0.80, start_angle=-0.25, angle=PI + 0.5,
                         stroke_color=C_VOLT, stroke_width=4.0).stretch(0.68, dim=1)
        gut = VGroup(gut_outer, folds, gut_inner, nerve_line)
        card3 = make_card(4.05, "physiologist", "gut signals", gut, cone_bottom_y=-0.35)

        self.at("neuroscientists")
        self.play(Create(card1.feed), FadeIn(card1, scale=0.92), run_time=0.50)
        self.play(
            ShowPassingFlash(card1.feed.copy().set_stroke(C_BLUE, 5.5), time_width=0.55),
            card1.cone.animate.set_fill(opacity=0.38),
            run_time=0.45,
        )
        self.play(card1.cone.animate.set_fill(opacity=0.20), run_time=0.45)

        self.at("pain researchers")
        self.play(Create(card2.feed), FadeIn(card2, scale=0.92), run_time=0.50)
        self.play(
            ShowPassingFlash(card2.feed.copy().set_stroke(C_BLUE, 5.5), time_width=0.55),
            card2.cone.animate.set_fill(opacity=0.38),
            run_time=0.45,
        )
        self.play(card2.cone.animate.set_fill(opacity=0.20), run_time=0.45)

        self.at("physiologists")
        self.play(Create(card3.feed), FadeIn(card3, scale=0.92), run_time=0.50)
        self.play(
            ShowPassingFlash(card3.feed.copy().set_stroke(C_BLUE, 5.5), time_width=0.55),
            card3.cone.animate.set_fill(opacity=0.38),
            run_time=0.45,
        )
        self.play(card3.cone.animate.set_fill(opacity=0.20), run_time=0.45)

        self.at("signals")
        self.wait(0.25)
        self.play(FadeOut(VGroup(top_fiber, card1.feed, card2.feed, card3.feed, card1, card2, card3)), run_time=0.30)
        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        scope = scope_tag("schematic")

        # Show plot immediately from t=0 so no empty frame while Hex hops
        P = Plot(box=(-5.2, 5.1, -1.60, 1.15), xr=(0, 8.5), yr=(-0.45, 1.35),
                 xticks=(), yticks=(), xlabel="time", ylabel="voltage", color=C_WHITE, label_size=24)
        thresh = P.hline(0.35, label="firing level", color=C_WHITE, size=22, dashed=True)
        pulses = [(0.7, 1.3), (2.4, 3.0), (4.6, 5.0), (5.35, 5.75), (6.1, 6.5), (6.85, 7.25)]
        spike_on = [True, True, True, False, True, False]
        strip_y = -2.62
        strip_lbl = T("light on", size=22, color=C_BLUE).move_to([-5.95, strip_y, 0])
        pbars = VGroup(*[
            Rectangle(width=P.pt(t1, 0)[0] - P.pt(t0, 0)[0], height=0.24,
                      stroke_width=0, fill_color=C_BLUE, fill_opacity=0.88).move_to(
                [(P.pt(t0, 0)[0] + P.pt(t1, 0)[0]) / 2, strip_y, 0]
            )
            for t0, t1 in pulses
        ])
        t_tr = ValueTracker(0.0)
        trace = P.live_curve(lambda t: _blue_depol_trace(t, pulses, spike_on=spike_on), t_tr, color=C_VOLT, width=4.8)

        self.add(badge, scope, P, thresh, strip_lbl, pbars, trace)

        self.at("record voltage during")
        hop_badge(self, badge, 2, run_time=0.50)
        # Finish drawing the blue trace BEFORE "miss fast flashes" (3.62 s)
        self.play(t_tr.animate.set_value(8.2), run_time=2.25, rate_func=linear)

        self.at("miss fast flashes")
        miss_lbl = T("missed spike", size=24, color=C_WHITE, weight=BOLD).move_to([P.pt(5.55, 0)[0] + 0.1, 1.50, 0])
        miss_arr = Arrow(miss_lbl.get_bottom(), P.pt(5.55, 0.45), buff=0.06, color=C_WHITE, stroke_width=2.5, max_tip_length_to_length_ratio=0.26)
        self.play(FadeIn(miss_lbl), GrowArrow(miss_arr), run_time=0.40)

        # Build yellow trial ahead of cue so we cross-fade directly with zero blank frame
        P2 = Plot(box=(-5.2, 5.1, -1.60, 1.15), xr=(0, 8.5), yr=(-0.45, 1.35),
                  xticks=(), yticks=(), xlabel="time", ylabel="voltage", color=C_WHITE, label_size=24)
        thresh2 = P2.hline(0.35, label="firing level", color=C_WHITE, size=22, dashed=True)
        ys, ye = 0.4, 3.9
        ylbl = T("yellow", size=22, color=C_YELLOW).move_to([-5.95, strip_y, 0])
        ybar = Rectangle(width=P2.pt(ye, 0)[0] - P2.pt(ys, 0)[0], height=0.24,
                         stroke_width=0, fill_color=C_YELLOW, fill_opacity=0.88).move_to(
            [(P2.pt(ys, 0)[0] + P2.pt(ye, 0)[0]) / 2, strip_y, 0]
        )
        t_r = ValueTracker(0.0)
        trace2 = P2.live_curve(lambda t: _silencing_trace(t, ys, ye, spont_spikes=[], rebound_spikes=[4.30, 5.15]), t_r, color=C_VOLT, width=4.8)

        self.at("or fire extra spikes")
        blue_grp = VGroup(P, thresh, strip_lbl, pbars, trace, miss_lbl, miss_arr)
        yellow_grp = VGroup(P2, thresh2, ylbl, ybar)
        self.play(FadeOut(blue_grp), FadeIn(yellow_grp), run_time=0.35)
        self.add(trace2)
        self.play(t_r.animate.set_value(3.95), run_time=0.75, rate_func=linear)

        self.at("extra spikes")
        ex_lbl = T("extra spikes", size=24, color=C_VOLT, weight=BOLD).move_to([P2.pt(4.75, 0)[0], 1.48, 0])
        self.play(t_r.animate.set_value(7.8), FadeIn(ex_lbl), run_time=0.95, rate_func=linear)

        # Hold "extra spikes" at full brightness until "Then measure", then clear cleanly before chart
        self.at("Then measure time")
        self.play(FadeOut(VGroup(P2, thresh2, ylbl, ybar, trace2, ex_lbl, scope)), run_time=0.30)
        chart = build_bar_chart(box=(-2.7, 3.0, -2.0, 2.0))
        cue_cell = Circle(radius=0.22, stroke_color=C_TYPE_A, stroke_width=3, fill_color=C_TYPE_A, fill_opacity=0.28).move_to([0.2, 3.30, 0])
        cue_op = opsin_switch_icon(size=0.12, color=C_OPSIN).move_to(cue_cell.get_right() + LEFT * 0.02)
        cue_lbl = T("type A + opsin", size=22, color=C_TYPE_A).next_to(cue_op, RIGHT, buff=0.16)
        self.play(
            Create(chart), FadeIn(cue_cell), FadeIn(cue_op), FadeIn(cue_lbl),
            run_time=0.52,
        )

        self.at("equal")
        timer_c = np.array([4.35, 1.45, 0.0])
        t_bg = Circle(radius=0.58, stroke_color=PATCH_ST, stroke_width=4).move_to(timer_c)
        t_txt = M("10 s", size=22, color=C_WHITE).move_to(timer_c)
        t_prog = ValueTracker(0.001)
        t_arc = always_redraw(lambda: Arc(
            radius=0.58, start_angle=PI / 2, angle=-max(0.001, t_prog.get_value()) * TAU,
            color=C_WHITE, stroke_width=6, arc_center=timer_c,
        ))
        self.add(t_bg, t_arc, t_txt)
        self.play(t_prog.animate.set_value(1.0), run_time=1.05, rate_func=linear)

        self.at("light off")
        fib_off = fiber_icon(chart.xs[0], chart.y0 + 0.72, lit=False)
        self.play(
            FadeIn(fib_off, shift=DOWN * 0.12),
            chart.slots[0].animate.set_color(C_WHITE).scale(1.12),
            run_time=0.38,
        )

        self.at("blue light on")
        fib_on = fiber_icon(chart.xs[1], chart.y0 + 0.72, lit=True)
        self.play(
            FadeIn(fib_on, shift=DOWN * 0.12),
            chart.slots[1].animate.set_color(C_BLUE).scale(1.12),
            run_time=0.38,
        )
        self.finish()


def _predict_scene_setup(with_prompt=True):
    badge = level_badge(2)
    chart = build_bar_chart(box=(-2.7, 3.0, -2.0, 2.0))
    cue_cell = Circle(radius=0.22, stroke_color=C_TYPE_A, stroke_width=3, fill_color=C_TYPE_A, fill_opacity=0.28).move_to([0.2, 3.30, 0])
    cue_op = opsin_switch_icon(size=0.12, color=C_OPSIN).move_to(cue_cell.get_right() + LEFT * 0.02)
    cue_lbl = T("type A + opsin", size=22, color=C_TYPE_A).next_to(cue_op, RIGHT, buff=0.16)
    g_base = VGroup(chart, cue_cell, cue_op, cue_lbl)
    prompt = None
    if with_prompt:
        prompt = question_card("How many extra seconds?", y=-3.12, color=GOLD, size=30)
    return badge, chart, g_base, prompt


class S07ColPredict(SpokenScene):
    def construct(self):
        badge, chart, g_base, prompt = _predict_scene_setup(with_prompt=True)
        self.add(badge, g_base)

        t_off = ValueTracker(0.0)
        t_on = ValueTracker(0.0)
        b_off, _ = live_bar(chart.xs[0], chart.y0, chart.y_of, t_off, width=1.15, color=C_OPSIN, filled=False, show_label=False)
        b_on, _ = live_bar(chart.xs[1], chart.y0, chart.y_of, t_on, width=1.15, color=C_OPSIN, filled=True, show_label=False)
        l_off = M("2 s", size=28, color=C_WHITE).move_to([chart.xs[0], chart.y_of(2.0) + 0.28, 0])
        l_on = M("7 s", size=28, color=C_WHITE).move_to([chart.xs[1], chart.y_of(7.0) + 0.28, 0])
        blue_fib = fiber_icon(chart.xs[1], chart.y_of(7.0) + 0.96, lit=True)

        self.at("2 seconds")
        self.add(b_off)
        self.play(t_off.animate.set_value(2.0), run_time=0.95, rate_func=smooth)
        self.play(FadeIn(l_off, shift=UP * 0.08), run_time=0.25)

        self.at("7")
        self.add(b_on)
        self.play(t_on.animate.set_value(7.0), FadeIn(blue_fib), run_time=1.15, rate_func=smooth)
        self.play(FadeIn(l_on, shift=UP * 0.08), run_time=0.25)

        self.at("How many extra")
        self.play(FadeIn(prompt, shift=UP * 0.12), run_time=0.55)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "How many extra seconds?"
    SECONDS = 4.5
    CARD = {"y": -3.12, "size": 30}

    def backdrop(self):
        badge = level_badge(2)
        chart = build_bar_chart(box=(-2.7, 3.0, -2.0, 2.0))
        cue_cell = Circle(radius=0.22, stroke_color=C_TYPE_A, stroke_width=3, fill_color=C_TYPE_A, fill_opacity=0.28).move_to([0.2, 3.30, 0])
        cue_op = opsin_switch_icon(size=0.12, color=C_OPSIN).move_to(cue_cell.get_right() + LEFT * 0.02)
        cue_lbl = T("type A + opsin", size=22, color=C_TYPE_A).next_to(cue_op, RIGHT, buff=0.16)
        b_off = Rectangle(width=1.15, height=chart.y_of(2.0) - chart.y0, stroke_color=C_OPSIN, stroke_width=3.5,
                          fill_color=C_OPSIN, fill_opacity=0.14).move_to([chart.xs[0], (chart.y0 + chart.y_of(2.0)) / 2, 0])
        l_off = M("2 s", size=28, color=C_WHITE).move_to([chart.xs[0], chart.y_of(2.0) + 0.28, 0])
        b_on = Rectangle(width=1.15, height=chart.y_of(7.0) - chart.y0, stroke_color=C_OPSIN, stroke_width=3.5,
                         fill_color=C_OPSIN, fill_opacity=0.82).move_to([chart.xs[1], (chart.y0 + chart.y_of(7.0)) / 2, 0])
        l_on = M("7 s", size=28, color=C_WHITE).move_to([chart.xs[1], chart.y_of(7.0) + 0.28, 0])
        blue_fib = fiber_icon(chart.xs[1], chart.y_of(7.0) + 0.96, lit=True)
        return VGroup(badge, chart, cue_cell, cue_op, cue_lbl, b_off, l_off, b_on, l_on, blue_fib)


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge, chart, g_base, _ = _predict_scene_setup(with_prompt=False)
        b_off = Rectangle(width=1.15, height=chart.y_of(2.0) - chart.y0, stroke_color=C_OPSIN, stroke_width=3.5,
                          fill_color=C_OPSIN, fill_opacity=0.14).move_to([chart.xs[0], (chart.y0 + chart.y_of(2.0)) / 2, 0])
        l_off = M("2 s", size=28, color=C_WHITE).move_to([chart.xs[0], chart.y_of(2.0) + 0.28, 0])
        b_on = Rectangle(width=1.15, height=chart.y_of(7.0) - chart.y0, stroke_color=C_OPSIN, stroke_width=3.5,
                         fill_color=C_OPSIN, fill_opacity=0.82).move_to([chart.xs[1], (chart.y0 + chart.y_of(7.0)) / 2, 0])
        l_on = M("7 s", size=28, color=C_WHITE).move_to([chart.xs[1], chart.y_of(7.0) + 0.28, 0])
        blue_fib = fiber_icon(chart.xs[1], chart.y_of(7.0) + 0.96, lit=True)
        self.add(badge, g_base, b_off, l_off, b_on, l_on, blue_fib)

        self.at("Seven minus two")
        guide_2 = DashedLine([chart.xs[0] + 0.58, chart.y_of(2.0), 0], [chart.xs[1] + 0.85, chart.y_of(2.0), 0],
                             color=C_WHITE, stroke_width=2, dash_length=0.12)
        brk = bracket_between(chart.xs[1] + 0.85, chart.y_of(2.0), chart.y_of(7.0), "7 − 2 = 5 s", color=C_WHITE, side=RIGHT)
        self.play(Create(guide_2), Create(brk[:3]), run_time=1.0)
        self.play(Write(brk[3]), run_time=0.9)

        self.at("activating them increased")
        act_lbl = T("if type A activated", size=24, color=C_OPSIN, weight=BOLD).next_to(brk[3], DOWN, buff=0.26).align_to(brk[3], LEFT)
        self.play(
            FadeIn(act_lbl, shift=UP * 0.1),
            b_on.animate.set_stroke(C_WHITE, 5),
            run_time=0.65,
        )
        self.play(b_on.animate.set_stroke(C_OPSIN, 3.5), run_time=0.55)

        self.at("Silencing them")
        self.play(FadeOut(act_lbl), FadeOut(brk[3]), run_time=0.35)
        brk_short = M("+5 s", size=26, color=C_WHITE).next_to(brk[0], RIGHT, buff=0.12)
        self.play(FadeIn(brk_short), run_time=0.3)

        panel = RoundedRectangle(corner_radius=0.18, width=3.20, height=3.40,
                                 stroke_color=C_YELLOW, stroke_width=2.6, fill_color=PATCH_BG, fill_opacity=0.92).move_to([4.68, -0.35, 0])
        pw = pump_wheel(radius=0.38, color=C_OPSIN).move_to([4.68, 0.72, 0])
        yc = light_cone([4.68, 1.25, 0], bottom_y=0.65, half_w=0.55, color=C_YELLOW, opacity=0.26, top_half_w=0.05)
        slot = DashedVMobject(
            Rectangle(width=1.05, height=1.10, stroke_color=C_YELLOW, stroke_width=2.8, fill_opacity=0),
            num_dashes=16,
        ).move_to([4.68, -0.45, 0])
        p_lbl = T("needed?\ntest by silencing", size=22, color=C_YELLOW).move_to([4.68, -1.52, 0])
        self.play(FadeIn(VGroup(panel, yc, pw, slot, p_lbl), shift=LEFT * 0.2), run_time=0.8)
        self.play(Rotate(pw.rotor, angle=-PI, about_point=pw.get_center()), run_time=1.3, rate_func=linear)
        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        scope = scope_tag("schematic")

        # --- BEAT 1: Bare TEAL cell under continuous BLUE light + RED warming halo + slowing spikes
        cell_a = Circle(radius=1.02, stroke_color=C_TYPE_A, stroke_width=4.5,
                        fill_color=C_TYPE_A, fill_opacity=0.18).move_to([-3.75, -0.60, 0])
        cell_lbl = T("type A (bare)", size=24, color=C_TYPE_A, weight=BOLD).next_to(cell_a, DOWN, buff=0.20)
        fib = build_fiber_tip(tip_x=-3.75, tip_y=1.10, top_y=1.95, w_top=0.40, w_tip=0.18)
        cone = light_cone(fib.tip, bottom_y=-1.45, half_w=1.50, color=C_BLUE, opacity=0.20, top_half_w=0.08)
        cone.set_z_index(-2)
        cl_lbl = T("continuous light", size=24, color=C_BLUE, weight=BOLD).move_to([-1.85, 1.92, 0])
        halo = Circle(radius=0.15, stroke_width=0, fill_color=C_WARM, fill_opacity=0.38).move_to(cell_a.get_center())
        warm_lbl = T("warming", size=26, color=C_WARM, weight=BOLD).next_to(cell_a, RIGHT, buff=0.25).shift(UP * 0.25)

        P = Plot(box=(-0.3, 5.6, -1.60, 0.90), xr=(0, 8.0), yr=(-0.4, 1.3),
                 xticks=(), yticks=(), xlabel="time", ylabel="voltage", color=C_WHITE, label_size=24)
        cont_bar = Rectangle(width=5.6, height=0.24, stroke_width=0, fill_color=C_BLUE, fill_opacity=0.88).move_to([2.65, -2.55, 0])
        spont_slow = [0.55, 1.25, 2.25, 3.65, 5.55, 7.65]
        t_tr = ValueTracker(0.0)
        trace = P.live_curve(lambda t: _silencing_trace(t, 99, 100, spont_spikes=spont_slow), t_tr, color=C_VOLT, width=4.8)

        self.add(badge, scope, cell_a, cell_lbl, fib, cone, cl_lbl, P, cont_bar, halo, trace)

        self.at("light itself can")
        hop_badge(self, badge, 3, run_time=0.55)

        self.at("warm tissue")
        self.play(
            halo.animate.scale(8.8).set_fill(opacity=0.30),
            FadeIn(warm_lbl),
            t_tr.animate.set_value(7.8),
            run_time=2.2,
            rate_func=linear,
        )

        # --- BEAT 2: Fade out Beat 1 completely; build two matched patches side by side
        self.at("To test light alone")
        self.play(FadeOut(VGroup(cell_a, cell_lbl, fib, cone, cl_lbl, halo, warm_lbl, P, cont_bar, trace)), run_time=0.45)

        # Build at full 8.6x4.1 size, then scale uniformly to 0.55 so neurons stay inside their borders!
        p_left = build_brain_patch(center=(0, 0), width=8.6, height=4.1, show_labels=False, include_label=False)
        p_left.scale(0.55).move_to([-2.75, -0.55, 0])
        p_right = build_brain_patch(center=(0, 0), width=8.6, height=4.1, show_labels=False, include_label=False)
        p_right.scale(0.55).move_to([2.75, -0.55, 0])
        # Headings BELOW their patches so fibers & cones above have total clear space
        lbl_l = T("opsin", size=28, color=C_OPSIN, weight=BOLD).move_to([-2.75, -2.02, 0])
        lbl_r = T("marker only", size=28, color=C_MARKER, weight=BOLD).move_to([2.75, -2.02, 0])
        self.play(FadeIn(p_left), FadeIn(p_right), FadeIn(lbl_l), FadeIn(lbl_r), run_time=0.6)

        self.at("matching virus")
        vl_list = VGroup(*[virus_carrier(0.14, C_WHITE).move_to(n.soma.get_center() + UP * 0.72) for n in p_left.type_a])
        vr_list = VGroup(*[virus_carrier(0.14, C_WHITE).move_to(n.soma.get_center() + UP * 0.72) for n in p_right.type_a])
        self.play(FadeIn(vl_list), FadeIn(vr_list), run_time=0.25)
        self.play(
            *[v.animate.move_to(n.soma.get_center()) for v, n in zip(vl_list, p_left.type_a)],
            *[v.animate.move_to(n.soma.get_center()) for v, n in zip(vr_list, p_right.type_a)],
            run_time=0.85,
            rate_func=smooth,
        )
        ops_l = VGroup(*[opsin_switch_icon(0.15, C_OPSIN).move_to(n.soma.get_center() + UP * 0.16 + LEFT * 0.12) for n in p_left.type_a])
        self.play(FadeOut(vl_list), FadeOut(vr_list), FadeIn(ops_l), run_time=0.4)

        self.at("glowing marker")
        glow_r = VGroup(*[Circle(radius=0.27, stroke_width=0, fill_color=C_MARKER, fill_opacity=0.48).move_to(n.soma.get_center()) for n in p_right.type_a])
        self.play(FadeIn(glow_r), run_time=0.65)

        self.at("no switch")
        empty_rings = VGroup(*[Circle(radius=0.23, stroke_color=C_WHITE, stroke_width=3.2, fill_opacity=0).move_to(n.soma.get_center()) for n in p_right.type_a])
        no_sw_lbl = T("no switch", size=22, color=C_WHITE).move_to([2.75, -2.42, 0])
        self.play(FadeIn(empty_rings), FadeIn(no_sw_lbl), run_time=0.45)
        self.play(
            *[op.animate.scale(1.35) for op in ops_l],
            run_time=0.45,
            rate_func=there_and_back,
        )
        self.play(FadeOut(empty_rings), run_time=0.45)

        self.at("Match light")
        self.play(FadeOut(no_sw_lbl), run_time=0.20)
        # Patch top is -0.55 + 4.1*0.55/2 = +0.58; fiber tips sit clearly above at y = 1.48
        fl = build_fiber_tip(tip_x=-2.75, tip_y=1.48, top_y=2.22, w_top=0.36, w_tip=0.16)
        fr = build_fiber_tip(tip_x=2.75, tip_y=1.48, top_y=2.22, w_top=0.36, w_tip=0.16)
        cl = light_cone(fl.tip, bottom_y=p_left.bg.get_bottom()[1] + 0.08, half_w=2.15, color=C_BLUE, opacity=0.20, top_half_w=0.06, stroke_opacity=0.32)
        cr = light_cone(fr.tip, bottom_y=p_right.bg.get_bottom()[1] + 0.08, half_w=2.15, color=C_BLUE, opacity=0.20, top_half_w=0.06, stroke_opacity=0.32)
        cl.set_z_index(-2)
        cr.set_z_index(-2)
        self.play(FadeIn(fl), FadeIn(fr), FadeIn(cl), FadeIn(cr), run_time=0.40)

        t_loc = boxed_label("✓ location", color=C_WHITE, size=24, pad=0.12).move_to([-2.4, -2.85, 0])
        t_pow = boxed_label("✓ power", color=C_WHITE, size=24, pad=0.12).move_to([0.0, -2.85, 0])
        t_tim = boxed_label("✓ timing", color=C_WHITE, size=24, pad=0.12).move_to([2.4, -2.85, 0])
        self.at("location")
        self.play(FadeIn(t_loc, shift=UP * 0.1), run_time=0.28)
        # Brief matched pulse off/on to visibly show identical power and timing across both groups
        self.at("power")
        self.play(
            FadeIn(t_pow, shift=UP * 0.1),
            cl.animate.set_fill(opacity=0.02).set_stroke(opacity=0.04),
            cr.animate.set_fill(opacity=0.02).set_stroke(opacity=0.04),
            fl.tip_glow.animate.set_stroke(width=3),
            fr.tip_glow.animate.set_stroke(width=3),
            run_time=0.25,
        )
        self.at("timing")
        self.play(
            FadeIn(t_tim, shift=UP * 0.1),
            cl.animate.set_fill(opacity=0.28).set_stroke(opacity=0.45),
            cr.animate.set_fill(opacity=0.28).set_stroke(opacity=0.45),
            fl.tip_glow.animate.set_stroke(width=7),
            fr.tip_glow.animate.set_stroke(width=7),
            run_time=0.28,
        )
        for _ in range(2):
            self.play(
                cl.animate.set_fill(opacity=0.02).set_stroke(opacity=0.04),
                cr.animate.set_fill(opacity=0.02).set_stroke(opacity=0.04),
                fl.tip_glow.animate.set_stroke(width=3),
                fr.tip_glow.animate.set_stroke(width=3),
                run_time=0.26,
            )
            self.play(
                cl.animate.set_fill(opacity=0.28).set_stroke(opacity=0.45),
                cr.animate.set_fill(opacity=0.28).set_stroke(opacity=0.45),
                fl.tip_glow.animate.set_stroke(width=7),
                fr.tip_glow.animate.set_stroke(width=7),
                run_time=0.26,
            )
        self.finish()


class S11GradChecks(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        patch = build_brain_patch(center=(0.35, -0.58), width=8.6, height=4.0, show_labels=True, include_label=False)
        expr_tag = T("expression check (schematic)", size=24, color=C_WHITE, weight=BOLD).move_to([2.15, 2.38, 0])
        ops_a = VGroup(*[opsin_switch_icon(0.20, C_OPSIN).move_to(n.soma.get_center() + np.array([-0.22, 0.28, 0])) for n in patch.type_a])
        exp_lbl = T("expected", size=24, color=C_OPSIN, weight=BOLD).move_to([-2.30, -0.58, 0])
        self.add(patch, ops_a, expr_tag, exp_lbl)

        self.at("wrong cells")
        stray_pt = patch.type_b[1].soma.get_center() + np.array([0.24, 0.24, 0])
        stray = opsin_switch_icon(0.22, C_OPSIN).move_to(stray_pt)
        off_lbl = T("off-target?", size=24, color=C_WHITE, weight=BOLD).move_to([2.35, 1.78, 0])
        leader = Line(off_lbl.get_bottom() + LEFT * 0.35, stray_pt + UP * 0.16 + RIGHT * 0.16, color=C_WHITE, stroke_width=2.4)
        self.play(FadeIn(stray), Create(leader), FadeIn(off_lbl), run_time=0.4)
        self.play(stray.animate.scale(1.5).set_stroke(C_WHITE, 3), run_time=0.32)
        self.play(stray.animate.scale(1 / 1.5).set_stroke(C_OPSIN, 2), run_time=0.32)

        self.at("Suppose controls move")
        self.play(FadeOut(VGroup(patch, ops_a, expr_tag, exp_lbl, stray, leader, off_lbl)), run_time=0.45)

        chart = build_4bar_chart()
        t_o0, t_o1 = ValueTracker(2.0), ValueTracker(7.0)
        t_m0, t_m1 = ValueTracker(0.0), ValueTracker(0.0)
        bo0, lo0 = live_bar(chart.xs[0], chart.y0, chart.y_of, t_o0, width=0.78, color=C_OPSIN, filled=False)
        bo1, lo1 = live_bar(chart.xs[1], chart.y0, chart.y_of, t_o1, width=0.78, color=C_OPSIN, filled=True)
        bm0, _ = live_bar(chart.xs[2], chart.y0, chart.y_of, t_m0, width=0.78, color=C_MARKER, filled=False, show_label=False)
        bm1, _ = live_bar(chart.xs[3], chart.y0, chart.y_of, t_m1, width=0.78, color=C_MARKER, filled=True, show_label=False)
        lm0 = M("2 s", size=26, color=C_WHITE).move_to([chart.xs[2], chart.y_of(2.0) + 0.28, 0])
        lm1 = M("2 s", size=26, color=C_WHITE).move_to([chart.xs[3], chart.y_of(2.0) + 0.28, 0])
        brk_ops = bracket_between(chart.xs[1] + 0.58, chart.y_of(2.0), chart.y_of(7.0), "+5 s", color=C_OPSIN, side=RIGHT, label_size=22)

        self.play(FadeIn(chart), FadeIn(bo0), FadeIn(lo0), FadeIn(bo1), FadeIn(lo1), FadeIn(brk_ops), run_time=0.55)
        self.add(bm0, bm1)
        self.play(t_m0.animate.set_value(2.0), t_m1.animate.set_value(2.0), run_time=0.95, rate_func=smooth)
        self.play(FadeIn(lm0), FadeIn(lm1), run_time=0.25)

        self.at("Five extra seconds")
        form = M("5 − 0 = 5 s", size=34, color=C_WHITE).move_to([0.40, -2.85, 0])
        self.play(Write(form), run_time=0.9)

        self.at("supporting a type")
        tag = T("supports a type A effect", size=26, color=C_WHITE, weight=BOLD).next_to(form, DOWN, buff=0.14)
        self.play(FadeIn(tag, shift=UP * 0.08), run_time=0.5)
        self.finish()


class S11bGradFail(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        chart = build_4bar_chart()
        t_o0, t_o1 = ValueTracker(2.0), ValueTracker(7.0)
        t_m0, t_m1 = ValueTracker(2.0), ValueTracker(2.0)
        bo0, lo0 = live_bar(chart.xs[0], chart.y0, chart.y_of, t_o0, width=0.78, color=C_OPSIN, filled=False)
        bo1, lo1 = live_bar(chart.xs[1], chart.y0, chart.y_of, t_o1, width=0.78, color=C_OPSIN, filled=True)
        bm0, _ = live_bar(chart.xs[2], chart.y0, chart.y_of, t_m0, width=0.78, color=C_MARKER, filled=False, show_label=False)
        bm1, _ = live_bar(chart.xs[3], chart.y0, chart.y_of, t_m1, width=0.78, color=C_MARKER, filled=True, show_label=False)
        lm0 = M("2 s", size=26, color=C_WHITE).move_to([chart.xs[2], chart.y_of(2.0) + 0.28, 0])
        lm1_old = M("2 s", size=26, color=C_WHITE).move_to([chart.xs[3], chart.y_of(2.0) + 0.28, 0])
        lm1_new = M("7 s", size=26, color=C_WHITE).move_to([chart.xs[3], chart.y_of(7.0) + 0.28, 0])
        brk_ops = bracket_between(chart.xs[1] + 0.58, chart.y_of(2.0), chart.y_of(7.0), "+5 s", color=C_OPSIN, side=RIGHT, label_size=22)
        form = M("5 − 0 = 5 s", size=34, color=C_WHITE).move_to([0.40, -2.85, 0])
        tag = T("supports a type A effect", size=26, color=C_WHITE, weight=BOLD).next_to(form, DOWN, buff=0.14)
        self.add(badge, chart, bo0, lo0, bo1, lo1, brk_ops, bm0, lm0, bm1, lm1_old, form, tag)

        # FIRST clear the old formula and tag BEFORE raising the PINK bar!
        self.at("controls also gain")
        self.play(FadeOut(form), FadeOut(tag), FadeOut(lm1_old), run_time=0.35)
        self.play(t_m1.animate.set_value(7.0), run_time=1.0, rate_func=smooth)
        self.play(FadeIn(lm1_new, shift=UP * 0.08), run_time=0.22)
        brk_mrk = bracket_between(chart.xs[3] + 0.58, chart.y_of(2.0), chart.y_of(7.0), "+5 s", color=C_MARKER, side=RIGHT, label_size=22)
        self.play(Create(brk_mrk), run_time=0.45)

        self.at("5 minus 5")
        f1 = M("5 − ", size=34, color=C_WHITE)
        f2 = M("5", size=34, color=C_WHITE)
        f3 = M(" = 0 s", size=34, color=C_WHITE)
        new_form = VGroup(f1, f2, f3).arrange(RIGHT, buff=0.06).move_to([0.40, -2.85, 0])
        self.play(FadeIn(f1), run_time=0.28)
        self.play(FadeIn(f2), run_time=0.32)
        self.play(FadeIn(f3), run_time=0.38)

        self.at("light alone")
        new_tag = T("light alone could explain it", size=26, color=C_WHITE, weight=BOLD).next_to(new_form, DOWN, buff=0.14)
        self.play(FadeIn(new_tag, shift=UP * 0.08), run_time=0.55)
        self.finish()


class S12GradUnlocked(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        def make_small_icon(cx, title, icon_mob):
            icon_mob.move_to([cx, 0.05, 0])
            lbl = T(title, size=24, color=C_WHITE, weight=BOLD).move_to([cx, -1.02, 0])
            return VGroup(icon_mob, lbl)

        circ_lines = VGroup(
            Line([-0.82, 0.0, 0], [0.0, 0.0, 0], color=C_WHITE, stroke_width=3.2),
            Line([0.0, 0.0, 0], [0.72, 0.44, 0], color=C_WHITE, stroke_width=3.2),
            Line([0.0, 0.0, 0], [0.72, -0.44, 0], color=C_WHITE, stroke_width=3.2),
            Dot([0.0, 0.0, 0], radius=0.10, color=C_BLUE),
            Dot([0.72, 0.44, 0], radius=0.10, color=C_WHITE),
            Dot([0.72, -0.44, 0], radius=0.10, color=C_WHITE),
        )
        i1 = make_small_icon(-4.0, "movement circuits", circ_lines)

        cells = VGroup(
            Circle(radius=0.22, stroke_color=C_WHITE, stroke_width=2.5, fill_color=C_WHITE, fill_opacity=0.15).shift(LEFT * 0.42 + UP * 0.25),
            Circle(radius=0.22, stroke_color=C_WHITE, stroke_width=2.5, fill_color=C_WHITE, fill_opacity=0.15).shift(RIGHT * 0.40 + UP * 0.22),
            Circle(radius=0.22, stroke_color=C_WHITE, stroke_width=2.5, fill_color=C_WHITE, fill_opacity=0.15).shift(DOWN * 0.04),
            T("sleep → waking", size=22, color=C_WHITE).shift(DOWN * 0.56),
        )
        i2 = make_small_icon(0.0, "waking cells", cells)

        retina = VGroup(
            RoundedRectangle(corner_radius=0.10, width=1.80, height=1.02, stroke_color=C_WHITE, stroke_width=2.5),
            *[Dot([x, y, 0], radius=0.08, color=C_BLUE) for x in (-0.52, 0.0, 0.52) for y in (-0.22, 0.22)],
        )
        i3 = make_small_icon(4.0, "restoring sight\n(attempts)", retina)

        # Pop first icon right away (no empty 1.5 s lead-in)
        self.play(FadeIn(i1, scale=0.88), run_time=0.45)

        self.at("waking cells")
        self.play(FadeIn(i2, scale=0.88), run_time=0.45)

        self.at("attempts")
        self.play(FadeIn(i3, scale=0.88), run_time=0.45)

        self.at("sight")
        self.wait(0.32)
        self.play(FadeOut(VGroup(i1, i2, i3)), run_time=0.35)

        # Redraw s04 close-up small at center
        mem_y = 0.25
        m_left = Rectangle(width=2.8, height=0.28, stroke_color=C_TYPE_A, stroke_width=2.8,
                           fill_color=C_TYPE_A, fill_opacity=0.28).move_to([-1.85, mem_y, 0])
        m_right = m_left.copy().move_to([1.85, mem_y, 0])
        g_l = RoundedRectangle(corner_radius=0.06, width=0.36, height=0.88,
                               stroke_color=C_OPSIN, stroke_width=3, fill_color=C_OPSIN, fill_opacity=0.85).move_to([-0.22, mem_y, 0])
        g_r = g_l.copy().move_to([0.22, mem_y, 0])
        fib = build_fiber_tip(tip_x=0.0, tip_y=2.05, top_y=2.85, w_top=0.40, w_tip=0.18)
        cone = light_cone(fib.tip, bottom_y=mem_y + 0.16, half_w=1.05, color=C_BLUE, opacity=0.24, top_half_w=0.07)
        cone.set_z_index(-2)
        g_lbl = T("channelrhodopsin-2", size=24, color=C_OPSIN, weight=BOLD).move_to([2.45, mem_y - 0.68, 0])

        self.play(FadeIn(VGroup(m_left, m_right, g_l, g_r, fib, g_lbl)), run_time=0.45)
        self.play(FadeIn(cone), fib.tip_glow.animate.set_stroke(C_BLUE, 7), run_time=0.3)
        self.play(g_l.animate.shift(LEFT * 0.34), g_r.animate.shift(RIGHT * 0.34), run_time=0.45)

        # Route strictly through x=0 center of open pore (clear of gate top 0.69, bottom -0.19, walls +-0.38)
        ch1 = charge_badge("+", radius=0.19).move_to([-1.35, 1.32, 0])
        ch2 = charge_badge("+", radius=0.19).move_to([1.35, 1.32, 0])
        p1 = VMobject().set_points_as_corners([
            np.array([-1.35, 1.32, 0.0]),
            np.array([0.0, 1.05, 0.0]),
            np.array([0.0, -0.58, 0.0]),
            np.array([-0.55, -0.82, 0.0]),
        ])
        p2 = VMobject().set_points_as_corners([
            np.array([1.35, 1.32, 0.0]),
            np.array([0.0, 1.05, 0.0]),
            np.array([0.0, -0.58, 0.0]),
            np.array([0.55, -0.82, 0.0]),
        ])
        self.add(ch1, ch2)
        self.play(LaggedStart(MoveAlongPath(ch1, p1, run_time=0.9), MoveAlongPath(ch2, p2, run_time=0.9), lag_ratio=0.35))
        self.play(FadeOut(ch1), FadeOut(ch2), run_time=0.2)

        self.at("2026 Nobel")
        nobel = boxed_label("2026 Nobel Prize · Physiology or Medicine", color=C_WHITE, size=28, pad=0.24, stroke=3, fill_opacity=0.12).move_to([0, -1.85, 0])
        self.play(FadeIn(nobel, shift=UP * 0.14), run_time=0.55)
        # Pulse both cone fill AND stroke cleanly (no leftover cyan wireframe outline) with a live charge crossing each open pulse
        for _ in range(3):
            self.play(
                g_l.animate.shift(RIGHT * 0.22),
                g_r.animate.shift(LEFT * 0.22),
                cone.animate.set_fill(opacity=0.0).set_stroke(opacity=0.0),
                fib.tip_glow.animate.set_stroke(width=3.0),
                run_time=0.45,
                rate_func=smooth,
            )
            c_ion = charge_badge("+", radius=0.18).move_to([0.0, 1.05, 0])
            self.play(
                g_l.animate.shift(LEFT * 0.22),
                g_r.animate.shift(RIGHT * 0.22),
                cone.animate.set_fill(opacity=0.26).set_stroke(opacity=0.48),
                fib.tip_glow.animate.set_stroke(width=7.0),
                FadeIn(c_ion, run_time=0.2),
                run_time=0.45,
                rate_func=smooth,
            )
            self.play(
                c_ion.animate.move_to([0.0, -0.78, 0]),
                run_time=0.55,
                rate_func=linear,
            )
            self.play(FadeOut(c_ion), run_time=0.15)
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.2,
            y_bottom=-2.85,
            spacing=1.50,
            text_w=8.6,
            hex_h=0.82,
            level_size=24,
            title_size=28,
        )
        self.add(badge)
        self.play(FadeOut(badge, run_time=0.22))
        self.play(FadeIn(lad, run_time=0.35))

        self.at("optogenetics")
        self.play(FadeIn(lad.fill(0, "Light switch on chosen neurons"), shift=RIGHT * 0.15), run_time=0.45)
        self.at("is")
        self.play(FadeIn(lad.fill(1, "Opsins turn light into charge flow"), shift=RIGHT * 0.15), run_time=0.45)
        self.at("neurons")
        self.play(FadeIn(lad.fill(2, "Check spikes and compare behavior"), shift=RIGHT * 0.15), run_time=0.45)
        self.at("light")
        self.play(FadeIn(lad.fill(3, "Match light and confirm targeting"), shift=RIGHT * 0.15), run_time=0.45)
        self.finish()


class S14End(EndCard):
    LINE = "Optogenetics switches chosen neurons with light;\nmatched controls test what they cause."
