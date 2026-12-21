# =============================================================================
# Voltage Clamp: Reading a Cell's Currents  (method-voltage-clamp-ladder)
# =============================================================================
#
# COLOUR MAP (one colour per concept for the entire film):
#   C_MEMB = GREY (#8B93A1)  — membrane band, glass electrodes, reference wire,
#                              dish outline, feedback box, replacement ions,
#                              sperm cell, patch pipette, hill slope
#   C_VOLT = TEAL (#3FB8C0)  — membrane voltage, held target voltage, live/flat
#                              voltage trace, cruise-control speed needle
#   C_CURR = #F59E3D (ORANGE)— clamp / injected current, membrane current trace,
#                              cruise-control push bar, patch-clamp step blips
#   C_NA   = #4B8BFA (BLUE)  — sodium (Na+) ions, Na+ pores/channels, +60 mV
#                              equilibrium mark, Na+ driving force & dip shading
#   C_K    = #B57BFF (PURPLE)— potassium (K+) ions, K+ pores/channels, -90 mV
#                              equilibrium mark, K+ driving force & rise shading
#   C_OK   = GREEN (#83C167) — healthy sealed holding trace, "vanished: Na+" panel
#   C_BAD  = RED (#FC6255)   — leak trace, "stays: other ion" panel, branch drift
#   C_GOLD = GOLD (#D4A843)  — level badge active rung, level name, predict
#                              question card, countdown ring, Hex inner bonds
#   C_TEXT = TEXT (#E8EAF0)  — primary labels, ladder rails/rungs, formulas
#
# ONE WORLD CARRIED ACROSS SCENES:
#   A schematic nerve-cell membrane cross-section (outside bath above, GRAY
#   membrane band with selective BLUE Na+ and PURPLE K+ pores, inside cytoplasm
#   below) paired with stacked voltage (TEAL) and current (ORANGE) plots.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
#   s00_g7_hook      — dish of nerve cells zooms into one membrane cross-section;
#                      Na+/K+ ion dots stream through pores while a flickering
#                      TEAL voltage trace draws from a computed spike/burst model.
#   s02_g7_analogy   — geometric block rolls up a computed hill h(x) with a pinned
#                      TEAL speed dial and an ORANGE push bar proportional to dh/dx;
#                      morphs back to the cell with flat voltage, inward Na+ stream,
#                      and equal outward ORANGE clamp arrow.
#   s03_hs_problem   — Hex hops G7 -> HS; glass electrode pierces membrane; Na+
#                      ions rush inward causing a computed upward TEAL voltage jump
#                      with feedback arrows popping neighboring pores open.
#   s04_hs_clamp     — loop arrows dissolve; target dashed line locks TEAL voltage
#                      flat; feedback box drives a second electrode's equal opposite
#                      ORANGE arrow while a computed Hodgkin-Huxley-like membrane
#                      current trace draws below.
#   s05_hs_uses      — clamped cell holds left; nerve fiber + spike, heart outline
#                      + rhythmic wave, and vial + pore pop in sequentially on cue.
#   s06_col_readout  — Hex hops HS -> Col; vertical voltage scale appears with
#                      moving cell mark V and equilibrium E; bracket flips sign as
#                      V moves above/below E; padlock clicks onto V; pores open as
#                      computed ORANGE current draws.
#   s07_col_predict  — voltage trace steps -70 -> 0 mV and locks flat; bottom plot
#                      stays blank; +60 mV (Na+) and -90 mV (K+) marks light on the
#                      vertical scale; question card appears.
#   s09_col_answer   — computed driving forces (0 - 60 = -60 mV, 0 - (-90) = +90 mV)
#                      animate with brackets and inward/outward arrows; computed
#                      I_Na + I_K current draws with BLUE dip and PURPLE rise shading.
#   s10_grad_controls— Hex hops Col -> Grad; bath Na+ dots swap to GRAY replacement
#                      ions; two control panels animate vanished dip (GREEN) vs
#                      persisting GRAY dip (RED).
#   s11_grad_limits  — top: sealed electrode (flat GREEN trace near 0) breaks open
#                      into a leak gap (GRAY dots stream in, RED downward current
#                      step). Bottom: branched cell color computed from cable decay
#                      exp(-x / lambda), TEAL near body fading to RED at distant tip.
#   s12_grad_enabled — clamped cell holds left; nerve impulse curve, single-channel
#                      pipette with ORANGE square steps, and egg with flat TEAL
#                      voltage lock + GRAY sperm pop in sequentially on cue.
#   s13_close        — corner badge expands into full HopLadder (here=3) while the
#                      clamped cell + flat TEAL voltage + live ORANGE current hold
#                      at right; all four rung titles fill in on their spoken cues.
# =============================================================================

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# Concept colours (explicit, distinct hues — BLUE is royal blue, far from TEAL)
C_MEMB = GREY
C_VOLT = TEAL
C_CURR = "#F59E3D"   # orange
C_NA   = "#4B8BFA"   # blue (distinct from TEAL #3FB8C0)
C_K    = "#B57BFF"   # purple
C_OK   = GREEN
C_BAD  = RED
C_GOLD = GOLD
C_TEXT = TEXT

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# =============================================================================
# Biophysical & geometric helpers (all computed from explicit equations)
# =============================================================================

def hh_ionic_current(t, v_step=0.0, e_na=60.0, e_k=-90.0):
    """Schematic Hodgkin-Huxley-like ionic currents (inward negative, outward positive)
    for a voltage step from -70 mV to v_step at t = 0.8 ms (t in ms, 0..10)."""
    tau = max(0.0, t - 0.8)
    if tau <= 0.0:
        return 0.0, 0.0, 0.0
    # Gating approximations (dimensionless 0..1)
    m = 1.0 - np.exp(-tau / 0.55)
    h = np.exp(-tau / 1.15)
    g_na = 0.088 * (m ** 3) * h
    n = 1.0 - np.exp(-tau / 1.8)
    g_k = 0.032 * (n ** 4)
    i_na = g_na * (v_step - e_na)    # negative (inward) when v_step < +60
    i_k = g_k * (v_step - e_k)       # positive (outward) when v_step > -90
    return i_na, i_k, i_na + i_k


def hh_total(t):
    return hh_ionic_current(t)[2]


def hh_na(t):
    return hh_ionic_current(t)[0]


def hh_k(t):
    return hh_ionic_current(t)[1]


def hill_height(x):
    """Smooth rising hill profile y = h(x) for cruise-control analogy (x in 0..1)."""
    return 0.15 + 0.55 * (x ** 2) + 0.25 * (1.0 - np.exp(-3.0 * x)) * 0.6


def hill_slope(x):
    """Derivative dh/dx normalized roughly to 0.15..0.95 for push bar height."""
    dh = 1.10 * x + 0.45 * np.exp(-3.0 * x)
    return float(np.clip(dh / 1.25, 0.12, 0.96))


# =============================================================================
# Level badge helper (one shared helper for every spoken ladder scene)
# =============================================================================

def level_badge(level_index):
    """Mini hop ladder inside x in [-6.3, -3.6], y in [1.7, 3.5].
    Returns a VGroup with attributes: .hex, .gold, .label, .rung_ys, .ladder_x, .level_index."""
    x = -6.0
    half = 0.22
    y_bot = 2.02
    dy = 0.38
    rung_ys = [y_bot + i * dy for i in range(4)]

    rails = VGroup(
        Line([x - half, y_bot - 0.16, 0], [x - half, rung_ys[-1] + 0.28, 0], color=C_TEXT, stroke_width=3.2),
        Line([x + half, y_bot - 0.16, 0], [x + half, rung_ys[-1] + 0.28, 0], color=C_TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x - half, ry, 0], [x + half, ry, 0], color=C_TEXT, stroke_width=4.0)
        for ry in rung_ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold = Line([x - half * 0.85, rung_ys[level_index], 0],
                [x + half * 0.85, rung_ys[level_index], 0],
                color=C_GOLD, stroke_width=4.6)
    gold.layout_ok = True

    hx = hex_mascot(0.36)
    hx.move_to([x, rung_ys[level_index] + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    # Level name to the right, GOLD, BOLD, size 30-32 (sized so "High school" stays inside x <= -3.5)
    lbl = T(LEVEL_NAMES[level_index], size=28, color=C_GOLD, weight=BOLD)
    lbl.move_to([-5.60, 2.58, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold, hx, lbl)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = lbl
    g.rung_ys = rung_ys
    g.ladder_x = x
    g.level_index = level_index
    return g


def animate_hop(scene, badge, new_level, run_time=0.6):
    """Hex hops up one rung in a short arc, gold moves up, label swaps, brief 1.25x pulse."""
    ry = badge.rung_ys[new_level]
    target_hex = np.array([badge.ladder_x, ry + badge.hex.height / 2 + 0.03, 0])
    target_gold = np.array([badge.ladder_x, ry, 0])
    new_lbl = T(LEVEL_NAMES[new_level], size=28, color=C_GOLD, weight=BOLD)
    new_lbl.move_to([-5.60, 2.58, 0], aligned_edge=LEFT)

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to(target_gold),
        swap(badge.label, new_lbl, run_time=run_time),
        run_time=run_time,
    )
    badge.label = new_lbl
    badge.submobjects[-1] = new_lbl
    badge.level_index = new_level
    scene.play(badge.animate.scale(1.18), rate_func=there_and_back, run_time=0.28)


# =============================================================================
# Reusable schematic building blocks
# =============================================================================

def make_membrane_cell(center=(-2.8, -0.5, 0), width=5.0, memb_y_offset=0.2,
                       pore_xs=(-1.2, -0.3, 0.7, 1.5), pore_colors=(C_NA, C_K, C_NA, C_K),
                       pore_gap=0.44, height=3.1, show_labels=True):
    """Schematic nerve-cell cross-section: outside bath above, GRAY membrane band
    with selective pore gaps, inside cytoplasm below. Returns a VGroup with metadata."""
    cx, cy, _ = center
    my = cy + memb_y_offset
    half_w = width / 2.0
    x_left, x_right = cx - half_w, cx + half_w

    # Subtle region tint for bath (outside) and cytoplasm (inside)
    bath = Rectangle(width=width, height=height * 0.48,
                     fill_color="#1A2230", fill_opacity=0.65, stroke_width=0)
    bath.move_to([cx, my + 0.14 + height * 0.24, 0])
    cyto = Rectangle(width=width, height=height * 0.48,
                     fill_color="#141821", fill_opacity=0.85, stroke_width=0)
    cyto.move_to([cx, my - 0.14 - height * 0.24, 0])
    bath.layout_ok = True
    cyto.layout_ok = True

    # Build GRAY membrane segments with gaps at each pore
    sorted_pores = sorted(zip(pore_xs, pore_colors), key=lambda p: p[0])
    segments = VGroup()
    pores = VGroup()
    cursor = x_left
    thick = 0.22
    for px_rel, pcol in sorted_pores:
        px = cx + px_rel
        p_l = px - pore_gap / 2
        p_r = px + pore_gap / 2
        if p_l > cursor + 0.02:
            seg = Rectangle(width=p_l - cursor, height=thick,
                            fill_color=C_MEMB, fill_opacity=0.92,
                            stroke_color=C_MEMB, stroke_width=1.5)
            seg.move_to([(cursor + p_l) / 2, my, 0])
            segments.add(seg)
        # Schematic channel flanking bars (top-down slit walls)
        left_wall = RoundedRectangle(width=0.10, height=0.44, corner_radius=0.04,
                                     fill_color=pcol, fill_opacity=0.9,
                                     stroke_color=pcol, stroke_width=1.5).move_to([p_l + 0.03, my, 0])
        right_wall = RoundedRectangle(width=0.10, height=0.44, corner_radius=0.04,
                                      fill_color=pcol, fill_opacity=0.9,
                                      stroke_color=pcol, stroke_width=1.5).move_to([p_r - 0.03, my, 0])
        # Subtle gate bar (can fade when open)
        gate = Line([p_l + 0.07, my - 0.02, 0], [p_r - 0.07, my - 0.02, 0],
                    color=pcol, stroke_width=3.5)
        gate.layout_ok = True
        pgrp = VGroup(left_wall, right_wall, gate)
        pgrp.gate = gate
        pgrp.px = px
        pgrp.py = my
        pgrp.pcol = pcol
        pores.add(pgrp)
        cursor = p_r
    if x_right > cursor + 0.02:
        seg = Rectangle(width=x_right - cursor, height=thick,
                        fill_color=C_MEMB, fill_opacity=0.92,
                        stroke_color=C_MEMB, stroke_width=1.5)
        seg.move_to([(cursor + x_right) / 2, my, 0])
        segments.add(seg)

    border = RoundedRectangle(width=width, height=height, corner_radius=0.18,
                              stroke_color=C_MEMB, stroke_width=2.2, fill_opacity=0)
    border.move_to([cx, cy + memb_y_offset - 0.0, 0])

    g = VGroup(bath, cyto, segments, pores, border)
    g.cx, g.cy, g.my = cx, cy, my
    g.width_val = width
    g.height_val = height
    g.bath = bath
    g.cyto = cyto
    g.segments = segments
    g.pores = pores
    g.border = border

    if show_labels:
        out_lbl = T("outside", size=22, color=C_MEMB).move_to([x_left + 1.62, my + height * 0.40, 0])
        in_lbl = T("inside", size=22, color=C_MEMB).move_to([x_left + 0.62, my - height * 0.40, 0])
        g.out_lbl = out_lbl
        g.in_lbl = in_lbl
        g.add(out_lbl, in_lbl)

    return g


def make_electrode(tip_pt, top_pt=None, color=C_MEMB):
    """Fine tapered glass electrode drawn with simple geometric lines (no hand/person)."""
    tx, ty = tip_pt[0], tip_pt[1]
    if top_pt is None:
        top_pt = np.array([tx + 0.45, ty + 1.85, 0.0])
    d = top_pt - tip_pt
    n = np.array([-d[1], d[0], 0.0])
    n = n / (np.linalg.norm(n) + 1e-9)
    tip_half = 0.025
    top_half = 0.13
    poly = Polygon(
        tip_pt + n * tip_half,
        top_pt + n * top_half,
        top_pt - n * top_half,
        tip_pt - n * tip_half,
        color=color, stroke_width=2.4, fill_color=color, fill_opacity=0.22,
    )
    wire = Line(tip_pt + d * 0.25, top_pt + d * 0.12, color=C_TEXT, stroke_width=2.0)
    g = VGroup(poly, wire)
    g.tip = np.array(tip_pt)
    g.top = np.array(top_pt)
    return g


def make_ref_wire(pt, height=0.9, color=C_MEMB):
    """Small bath reference wire + ground symbol."""
    x, y = pt[0], pt[1]
    shaft = Line([x, y, 0], [x, y + height, 0], color=color, stroke_width=3.0)
    top = Line([x, y + height, 0], [x + 0.35, y + height, 0], color=color, stroke_width=3.0)
    gnd1 = Line([x + 0.23, y + height - 0.14, 0], [x + 0.47, y + height - 0.14, 0], color=color, stroke_width=2.4)
    gnd2 = Line([x + 0.27, y + height - 0.22, 0], [x + 0.43, y + height - 0.22, 0], color=color, stroke_width=2.2)
    gnd3 = Line([x + 0.31, y + height - 0.30, 0], [x + 0.39, y + height - 0.30, 0], color=color, stroke_width=2.0)
    g = VGroup(shaft, top, gnd1, gnd2, gnd3)
    return g


def make_padlock(center=ORIGIN, size=0.34, color=C_VOLT):
    """Simple geometric padlock icon."""
    body = RoundedRectangle(width=size, height=size * 0.78, corner_radius=0.05,
                            fill_color=color, fill_opacity=0.92,
                            stroke_color=BG, stroke_width=1.8).move_to(center)
    shackle = Arc(radius=size * 0.30, start_angle=0, angle=PI,
                  arc_center=body.get_top() + DOWN * 0.02,
                  color=color, stroke_width=3.6)
    g = VGroup(shackle, body)
    g.layout_ok = True
    return g


def make_ion_stream(pore_x, y_start, y_end, color, count=5, seed=7, speed=1.4):
    """Fixed-seed stream of ion dots travelling vertically through a pore."""
    rng = np.random.default_rng(seed)
    dots = VGroup()
    t_tracker = ValueTracker(0.0)
    phases = rng.uniform(0.0, 1.0, size=count)
    x_jitters = rng.uniform(-0.07, 0.07, size=count)
    for ph, xj in zip(phases, x_jitters):
        d = Dot(radius=0.065, color=color, fill_opacity=0.95)
        d.layout_ok = True

        def make_updater(ph=ph, xj=xj):
            def upd(mob):
                u = (ph + t_tracker.get_value() * speed) % 1.0
                y = y_start + u * (y_end - y_start)
                # Smooth fade near ends so dots appear cleanly inside bath/cytoplasm
                alpha = float(np.clip(min(u / 0.12, (1.0 - u) / 0.12), 0.0, 1.0))
                mob.move_to([pore_x + xj, y, 0])
                mob.set_fill(opacity=0.95 * alpha)
            return upd
        upd_fn = make_updater()
        upd_fn(d)
        d.add_updater(upd_fn)
        dots.add(d)
    dots.tracker = t_tracker
    return dots


def make_static_ions(cx, y_lo, y_hi, half_w, color, count=8, seed=11, radius=0.06):
    """Fixed-seed ion dots inside a compartment (bath or cytoplasm)."""
    rng = np.random.default_rng(seed)
    dots = VGroup()
    for _ in range(count):
        x = cx + rng.uniform(-half_w, half_w)
        y = rng.uniform(y_lo, y_hi)
        d = Dot([x, y, 0], radius=radius, color=color, fill_opacity=0.88)
        d.layout_ok = True
        dots.add(d)
    return dots


def make_voltage_scale(x=-0.8, y_bot=-1.95, y_top=1.75, v_min=-100.0, v_max=80.0):
    """Vertical millivolt scale mapping v in [v_min, v_max] to scene y."""
    line = Line([x, y_bot, 0], [x, y_top, 0], color=C_MEMB, stroke_width=4.0)

    def y_of(v):
        frac = (v - v_min) / (v_max - v_min)
        return y_bot + frac * (y_top - y_bot)

    ticks = VGroup()
    for v in (-90, 0, 60):
        yt = y_of(v)
        ticks.add(Line([x - 0.14, yt, 0], [x + 0.14, yt, 0], color=C_MEMB, stroke_width=3.0))

    title = T("mV", size=22, color=C_MEMB).next_to(line, UP, buff=0.14)
    g = VGroup(line, ticks, title)
    g.x = x
    g.y_bot = y_bot
    g.y_top = y_top
    g.y_of = y_of
    g.line = line
    return g


# =============================================================================
# S00: Grade 7 Hook (NO level badge per TASK.md ladder override)
# =============================================================================

class S00G7Hook(SpokenScene):
    def construct(self):
        # Top-down schematic dish of GRAY nerve cells filling most of the frame
        dish = Circle(radius=3.1, color=C_MEMB, stroke_width=4.5,
                      fill_color="#141821", fill_opacity=0.75).move_to([0, -0.05, 0])
        dish_lbl = T("nerve cells (schematic)", size=24, color=C_MEMB).next_to(dish, DOWN, buff=0.16)

        rng = np.random.default_rng(7)
        cell_specs = [
            (np.array([-1.2, 0.9, 0]), 0.42),
            (np.array([1.15, 0.85, 0]), 0.38),
            (np.array([-0.15, -0.25, 0]), 0.48),   # focal cell
            (np.array([-1.45, -1.2, 0]), 0.36),
            (np.array([1.25, -1.05, 0]), 0.40),
        ]
        cells = VGroup()
        for pos, rad in cell_specs:
            body = Circle(radius=rad, color=C_MEMB, stroke_width=3.0,
                          fill_color=C_MEMB, fill_opacity=0.22).move_to(pos)
            branches = VGroup()
            for k in range(5):
                ang = k * TAU / 5.0 + rng.uniform(-0.25, 0.25)
                end = pos + np.array([np.cos(ang), np.sin(ang), 0]) * (rad + rng.uniform(0.55, 0.95))
                branches.add(Line(pos + np.array([np.cos(ang), np.sin(ang), 0]) * rad,
                                  end, color=C_MEMB, stroke_width=2.6))
            cells.add(VGroup(branches, body))

        dish_group = VGroup(dish, cells, dish_lbl)
        self.play(FadeIn(dish_group), run_time=0.55)

        # Zoom smoothly into focal cell cross-section on left + live flickering voltage trace on right
        cell = make_membrane_cell(center=(-2.75, -0.15, 0), width=5.6, memb_y_offset=0.0,
                                  pore_xs=(-1.6, -0.5, 0.6, 1.65),
                                  pore_colors=(C_NA, C_K, C_NA, C_K), height=3.8)
        vplot = Plot(box=(0.95, 6.0, -1.6, 1.55), xr=(0, 8), yr=(-85, 45),
                     xticks=(), yticks=(), xlabel="time (ms)", ylabel="voltage (schematic)",
                     color=C_VOLT, size=22, label_size=24)

        def hook_v(t):
            # Two brief millisecond electrical bursts
            b1 = 85.0 * np.exp(-((t - 2.3) / 0.42) ** 2) - 18.0 * np.exp(-((t - 3.0) / 0.65) ** 2)
            b2 = 92.0 * np.exp(-((t - 5.6) / 0.42) ** 2) - 20.0 * np.exp(-((t - 6.3) / 0.65) ** 2)
            return -70.0 + b1 + b2

        t_tr = ValueTracker(0.0)
        v_curve = vplot.live_curve(hook_v, t_tr, color=C_VOLT, width=5.5)
        v_dot = vplot.dot(lambda: t_tr.get_value(), lambda: hook_v(t_tr.get_value()),
                          color=C_TEXT, ring=C_VOLT, radius=0.10)

        na_stream1 = make_ion_stream(cell.pores[0].px, cell.my + 1.25, cell.my - 1.25, C_NA, count=5, seed=1, speed=0.55)
        k_stream1 = make_ion_stream(cell.pores[1].px, cell.my - 1.25, cell.my + 1.25, C_K, count=4, seed=2, speed=0.45)
        na_stream2 = make_ion_stream(cell.pores[2].px, cell.my + 1.25, cell.my - 1.25, C_NA, count=5, seed=3, speed=0.55)

        self.play(
            ReplacementTransform(dish_group, cell),
            FadeIn(vplot),
            run_time=1.35,
        )
        self.add(v_curve, v_dot, na_stream1, k_stream1, na_stream2)

        # Animate the burst trace and ion streams up to the question cue
        t_q = self.t_of("how can scientists") - 0.2
        dt1 = max(0.5, t_q - self.elapsed())
        self.play(
            t_tr.animate.set_value(6.8),
            na_stream1.tracker.animate.set_value(2.6),
            k_stream1.tracker.animate.set_value(2.6),
            na_stream2.tracker.animate.set_value(2.6),
            run_time=dt1,
            rate_func=linear,
        )

        self.at("how can scientists")
        q_chip = RoundedRectangle(width=1.05, height=1.05, corner_radius=0.18,
                                  stroke_color=C_GOLD, stroke_width=4.0,
                                  fill_color=C_GOLD, fill_opacity=0.18).move_to([5.25, 2.25, 0])
        q_txt = T("?", size=56, color=C_GOLD, weight=BOLD).move_to(q_chip)
        q_grp = VGroup(q_chip, q_txt)
        dt_end = max(0.8, self.narration_s - self.elapsed())
        self.play(
            FadeIn(q_grp, scale=0.7),
            t_tr.animate.set_value(8.0),
            na_stream1.tracker.animate.set_value(3.8),
            k_stream1.tracker.animate.set_value(3.8),
            na_stream2.tracker.animate.set_value(3.8),
            run_time=dt_end,
            rate_func=linear,
        )
        self.finish()


# =============================================================================
# S01: Standard TitleCard (NO level badge)
# =============================================================================

class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Voltage Clamp: Reading a Cell's Currents"


# =============================================================================
# S02: Grade 7 Analogy (Cruise control -> voltage clamp)
# =============================================================================

class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge)

        # Carry cell cross-section from S00 on the left
        cell = make_membrane_cell(center=(-2.75, -0.45, 0), width=5.2, memb_y_offset=0.0,
                                  pore_xs=(-1.2, 0.0, 1.2), pore_colors=(C_NA, C_K, C_NA),
                                  height=3.4, show_labels=False)
        self.play(FadeIn(cell), run_time=0.4)

        self.at("cruise control for")
        # Slide cell left and shrink while building cruise-control strip at center-right
        x_prog = ValueTracker(0.0)
        slope_box = Plot(box=(-2.1, 2.7, -1.9, 1.2), xr=(0, 1), yr=(0, 1.1),
                         xticks=(), yticks=(), xlabel="hill (schematic)", ylabel="",
                         color=C_MEMB, size=22, label_size=24)
        hill_curve = slope_box.curve(hill_height, color=C_MEMB, width=5.5)

        # Block tilted to match curved slope tangent in scene coordinates
        def make_block():
            x = float(x_prog.get_value())
            eps = 0.015
            x0 = max(0.0, x - eps)
            x1 = min(1.0, x + eps)
            p0 = slope_box.pt(x0, hill_height(x0))
            p1 = slope_box.pt(x1, hill_height(x1))
            theta = float(np.arctan2(p1[1] - p0[1], p1[0] - p0[0]))
            p = slope_box.pt(x, hill_height(x))
            n = np.array([-np.sin(theta), np.cos(theta), 0.0])
            blk = RoundedRectangle(
                width=0.72, height=0.44, corner_radius=0.08,
                fill_color=C_TEXT, fill_opacity=0.88, stroke_color=C_VOLT, stroke_width=3.0
            )
            blk.rotate(theta)
            blk.move_to(p + n * 0.24)
            return blk

        block = always_redraw(make_block)

        # Pinned-needle speed gauge (no unscripted percentage, no partial arc)
        gauge_c = np.array([4.6, 1.32, 0.0])
        gauge_r = 0.92
        gauge_track = Arc(radius=gauge_r, start_angle=PI, angle=-PI,
                          arc_center=gauge_c, stroke_color=C_MEMB, stroke_width=9)
        gauge_mark = Line(
            gauge_c + np.array([0.0, gauge_r - 0.18, 0.0]),
            gauge_c + np.array([0.0, gauge_r + 0.16, 0.0]),
            color=C_GOLD, stroke_width=5.0,
        )
        gauge_needle = Line(
            gauge_c,
            gauge_c + np.array([0.0, gauge_r * 0.86, 0.0]),
            color=C_VOLT, stroke_width=6.0,
        )
        gauge_pivot = Dot(gauge_c, radius=0.08, color=C_TEXT)
        gauge_lbl = T("speed", size=28, color=C_VOLT, weight=BOLD).move_to(gauge_c + DOWN * 0.52)
        speed_dial = VGroup(gauge_track, gauge_mark, gauge_needle, gauge_pivot, gauge_lbl)

        # ORANGE push bar proportional to hill slope dh/dx
        push_bg = Rectangle(width=0.72, height=1.42, stroke_color=C_MEMB, stroke_width=2.2,
                            fill_opacity=0).move_to([4.6, -1.58, 0])
        push_bar = always_redraw(lambda: Rectangle(
            width=0.64,
            height=max(0.12, 1.34 * hill_slope(x_prog.get_value())),
            fill_color=C_CURR, fill_opacity=0.9, stroke_width=0,
        ).move_to([4.6, push_bg.get_bottom()[1] + 0.04 + max(0.12, 1.34 * hill_slope(x_prog.get_value())) / 2, 0]))
        push_lbl = T("push", size=26, color=C_CURR, weight=BOLD).next_to(push_bg, DOWN, buff=0.14)

        cruise_grp = VGroup(slope_box, hill_curve, speed_dial, push_bg, push_lbl)
        self.play(
            cell.animate.scale(0.55).move_to([-4.6, -0.8, 0]),
            FadeIn(cruise_grp),
            run_time=0.8,
        )
        self.add(block, push_bar)

        dt_hold = max(0.5, self.t_of("holds speed steady") - 0.2 - self.elapsed())
        self.play(x_prog.animate.set_value(0.25), run_time=dt_hold, rate_func=linear)
        self.at("holds speed steady")
        dt_rev = max(0.5, self.t_of("reveals a") - 0.2 - self.elapsed())
        self.play(x_prog.animate.set_value(0.58), run_time=dt_rev, rate_func=linear)
        self.at("reveals a")
        dt_clamp = max(0.5, self.t_of("a clamp holds voltage") - 0.2 - self.elapsed())
        self.play(x_prog.animate.set_value(0.95), run_time=dt_clamp, rate_func=linear)

        # Morph cruise strip back to clamped cell cross-section
        self.at("a clamp holds voltage")
        self.remove(block, push_bar)
        big_cell = make_membrane_cell(center=(-2.55, -0.55, 0), width=5.6, memb_y_offset=0.0,
                                      pore_xs=(-0.9,), pore_colors=(C_NA,), pore_gap=0.56,
                                      height=3.45)
        elec = make_electrode(tip_pt=np.array([big_cell.cx + 1.25, big_cell.my - 0.55, 0]),
                              top_pt=np.array([big_cell.cx + 1.75, big_cell.my + 1.55, 0]))

        vplot = Plot(box=(1.2, 6.0, 0.05, 1.85), xr=(0, 6), yr=(-100, 40),
                     xticks=(), yticks=(), xlabel="time (ms)", ylabel="voltage (flat)",
                     color=C_VOLT, size=22, label_size=24)
        vt = ValueTracker(0.0)
        flat_v = vplot.live_curve(lambda t: -70.0, vt, color=C_VOLT, width=5.5)

        self.play(
            FadeOut(cruise_grp),
            run_time=0.35,
        )
        self.play(
            ReplacementTransform(cell, big_cell),
            FadeIn(elec),
            FadeIn(vplot),
            run_time=0.60,
        )
        self.add(flat_v)

        # Stream of BLUE Na+ ions pours inward + equal ORANGE outward clamp arrow
        na_in = make_ion_stream(big_cell.pores[0].px, big_cell.my + 1.2, big_cell.my - 1.2,
                                C_NA, count=6, seed=21, speed=0.55)
        in_arrow = Arrow([big_cell.pores[0].px, big_cell.my + 0.55, 0],
                         [big_cell.pores[0].px, big_cell.my - 0.95, 0],
                         color=C_NA, stroke_width=6, buff=0.0)
        clamp_arrow = Arrow([big_cell.cx + 1.25, big_cell.my - 0.95, 0],
                            [big_cell.cx + 1.25, big_cell.my + 0.55, 0],
                            color=C_CURR, stroke_width=6, buff=0.0)
        clamp_lbl = T("clamp", size=24, color=C_CURR, weight=BOLD).move_to([big_cell.cx + 1.25, big_cell.my - 1.28, 0])
        self.add(na_in)
        dt_10m = max(0.5, self.t_of("10 million a second") - 0.2 - self.elapsed())
        self.play(
            GrowArrow(in_arrow),
            GrowArrow(clamp_arrow),
            FadeIn(clamp_lbl),
            vt.animate.set_value(4.5),
            na_in.tracker.animate.set_value(3.0),
            run_time=dt_10m,
            rate_func=linear,
        )

        self.at("10 million a second")
        rate_box = Readout(
            [("flow", lambda: 10.0, "~{:.0f}M /s", C_CURR)],
            at=[3.6, -1.62, 0], size=28, title=None, color=C_CURR, widest=[10.0],
        )
        rate_sub = T("per open pore", size=24, color=C_MEMB).next_to(rate_box, DOWN, buff=0.14)
        dt_end = max(0.5, self.narration_s - self.elapsed())
        self.play(
            FadeIn(rate_box),
            FadeIn(rate_sub),
            vt.animate.set_value(6.0),
            na_in.tracker.animate.set_value(4.8),
            run_time=dt_end,
            rate_func=linear,
        )
        self.finish()


# =============================================================================
# S03: High School Problem (Hex hops G7 -> HS on "a glass electrode")
# =============================================================================

class S03HsProblem(SpokenScene):
    def construct(self):
        badge = level_badge(0)   # starts on Grade 7 so hop is visible
        self.add(badge)

        cell = make_membrane_cell(center=(-2.85, -0.55, 0), width=5.5, memb_y_offset=0.0,
                                  pore_xs=(-1.6, -0.35, 0.95), pore_colors=(C_NA, C_K, C_NA),
                                  height=3.4)
        vplot = Plot(box=(0.95, 6.0, -1.75, 1.55), xr=(0, 10), yr=(-85, 45),
                     xticks=(), yticks=(), xlabel="time (ms)", ylabel="membrane potential",
                     color=C_VOLT, size=22, label_size=24)
        self.add(cell, vplot)

        self.at("a glass electrode")
        elec = make_electrode(tip_pt=np.array([cell.cx + 1.95, cell.my - 0.65, 0]),
                              top_pt=np.array([cell.cx + 2.35, cell.my + 1.55, 0]))
        ref = make_ref_wire(pt=np.array([cell.cx - 2.35, cell.my + 0.55, 0]), height=0.85)
        elec_start = elec.copy().shift(UP * 1.4)
        animate_hop(self, badge, 1, run_time=0.6)
        self.play(
            ReplacementTransform(elec_start, elec),
            FadeIn(ref),
            run_time=0.8,
        )

        # Live voltage trace starts flat at rest
        t_tr = ValueTracker(0.0)

        def tangled_v(t):
            if t < 3.0:
                return -70.0
            tau = t - 3.0
            return -70.0 + 78.0 * (1.0 - np.exp(-tau / 1.4)) - 12.0 * np.exp(-((tau - 5.2) / 1.0) ** 2)

        v_curve = vplot.live_curve(tangled_v, t_tr, color=C_VOLT, width=5.5)
        v_dot = vplot.dot(lambda: t_tr.get_value(), lambda: tangled_v(t_tr.get_value()),
                          color=C_TEXT, ring=C_VOLT, radius=0.10)
        self.add(v_curve, v_dot)

        self.at("inside minus outside")
        diff_lbl = T("inside − outside", size=26, color=C_VOLT, weight=BOLD).move_to([3.45, 2.55, 0])
        schem = scope_tag("schematic")
        dt_ion = max(0.5, self.t_of("ion channels") - 0.2 - self.elapsed())
        self.play(FadeIn(diff_lbl), FadeIn(schem), t_tr.animate.set_value(3.0), run_time=dt_ion, rate_func=linear)

        self.at("ion channels")
        ch_lbl = T("ion channels", size=24, color=C_TEXT).move_to([cell.cx - 0.35, cell.my - 1.25, 0])
        dt_sh = max(0.5, self.t_of("shift that voltage") - 0.2 - self.elapsed())
        self.play(FadeIn(ch_lbl), t_tr.animate.set_value(3.6), run_time=dt_sh, rate_func=linear)

        # Positive BLUE ions rush in -> voltage trace jumps up
        self.at("shift that voltage")
        na_in = make_ion_stream(cell.pores[0].px, cell.my + 1.2, cell.my - 1.2,
                                C_NA, count=5, seed=31, speed=0.55)
        self.add(na_in)
        dt_sh2 = max(0.5, self.t_of("shifting voltage then") - 0.2 - self.elapsed())
        self.play(
            t_tr.animate.set_value(6.0),
            na_in.tracker.animate.set_value(2.2),
            run_time=dt_sh2,
            rate_func=linear,
        )

        # Curved arrows loop back cleanly below/above without cutting across the electrode
        self.at("shifting voltage then")
        loop1 = CurvedArrow(vplot.pt(4.8, -28), [cell.pores[2].px + 0.05, cell.my - 0.30, 0],
                            angle=-0.45, color=C_BAD, stroke_width=4.0)
        loop2 = CurvedArrow([cell.pores[2].px, cell.my + 0.30, 0], vplot.pt(2.4, 38),
                            angle=-1.08, color=C_BAD, stroke_width=4.0)
        # Ensure arc clears well above the sensing electrode tip
        loop2.shift(UP * 0.22)
        loop1.layout_ok = True
        loop2.layout_ok = True
        na_in2 = make_ion_stream(cell.pores[2].px, cell.my + 1.2, cell.my - 1.2,
                                 C_NA, count=5, seed=32, speed=0.60)
        self.add(na_in2)
        dt_end = max(0.5, self.narration_s - self.elapsed())
        self.play(
            Create(loop1),
            Create(loop2),
            t_tr.animate.set_value(9.8),
            na_in.tracker.animate.set_value(4.8),
            na_in2.tracker.animate.set_value(3.0),
            run_time=dt_end,
            rate_func=linear,
        )
        self.finish()


# =============================================================================
# S04: High School Clamp (voltage clamp breaks the loop)
# =============================================================================

class S04HsClamp(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        cell = make_membrane_cell(center=(-2.9, -0.55, 0), width=5.4, memb_y_offset=0.0,
                                  pore_xs=(-1.55, -0.45), pore_colors=(C_NA, C_K),
                                  height=3.4)
        elec_s = make_electrode(tip_pt=np.array([cell.cx + 0.9, cell.my - 0.65, 0]),
                                top_pt=np.array([cell.cx + 1.25, cell.my + 1.45, 0]))
        ref = make_ref_wire(pt=np.array([cell.cx - 2.25, cell.my + 0.55, 0]), height=0.8)

        vplot = Plot(box=(1.0, 6.0, 0.35, 2.05), xr=(0, 10), yr=(-85, 45),
                     xticks=(), yticks=(), xlabel="", ylabel="voltage (held flat)",
                     color=C_VOLT, size=22, label_size=24)
        iplot = Plot(box=(1.0, 6.0, -2.35, -0.45), xr=(0, 10), yr=(-2.6, 2.6),
                     xticks=(), yticks=[(0, "0")], xlabel="time (ms)", ylabel="current (out ↑ / in ↓)",
                     color=C_CURR, size=22, label_size=24)
        schem = scope_tag("schematic")

        # Brief carried tangling arrow that starts dissolving immediately (never freezes)
        loop_old = CurvedArrow(vplot.pt(1.5, -28), [cell.pores[1].px + 0.1, cell.my - 0.30, 0],
                               angle=-0.42, color=C_BAD, stroke_width=4.0)
        loop_old.layout_ok = True
        self.add(cell, elec_s, ref, vplot, iplot, schem, loop_old)

        self.play(FadeOut(loop_old), run_time=0.75)

        self.at("target voltage")
        target_line = vplot.hline(0.0, label="target", color=C_VOLT, size=24, dashed=True)
        self.play(Create(target_line), run_time=0.6)

        self.at("a circuit tracks")
        fb_box = boxed_label("feedback", color=C_MEMB, size=22, box=(1.85, 0.56))
        fb_box.move_to([cell.cx + 1.55, cell.my + 2.0, 0])
        # Connect bath reference wire, sensing electrode, and dashed target line into feedback box
        ref_wire_top = ref[1]
        ref_conn = VMobject(stroke_color=C_MEMB, stroke_width=2.6).set_points_as_corners([
            [cell.cx - 2.25, cell.my + 1.35, 0],
            [cell.cx - 2.25, cell.my + 2.0, 0],
            fb_box.get_left(),
        ])
        sense_conn = Line(elec_s.top, [elec_s.top[0], fb_box.get_bottom()[1], 0],
                          color=C_TEXT, stroke_width=2.6)
        target_pt = vplot.pt(0.0, 0.0)
        tgt_conn = VMobject(stroke_color=C_VOLT, stroke_width=2.6).set_points_as_corners([
            fb_box.get_right(),
            [target_pt[0] - 0.45, fb_box.get_right()[1], 0],
            [target_pt[0] - 0.45, target_pt[1], 0],
            target_pt,
        ])
        ref_conn.layout_ok = True
        sense_conn.layout_ok = True
        tgt_conn.layout_ok = True

        # Signal pulse dot travels along sensing/target connection while circuit tracks
        t_tr = ValueTracker(0.0)
        v_flat = vplot.live_curve(lambda t: 0.0, t_tr, color=C_VOLT, width=5.5)
        sig_dot = Dot(radius=0.075, color=C_VOLT, fill_opacity=0.95).move_to(fb_box.get_right())
        sig_dot.layout_ok = True

        dt_sec = max(0.5, self.t_of("a second electrode") - 0.2 - self.elapsed())
        self.play(
            FadeIn(fb_box),
            Create(ref_conn),
            Create(sense_conn),
            Create(tgt_conn),
            run_time=0.75,
        )
        self.add(sig_dot, v_flat)
        rem_dt = max(0.4, dt_sec - 0.75)
        self.play(
            MoveAlongPath(sig_dot, tgt_conn),
            t_tr.animate.set_value(1.2),
            run_time=rem_dt,
            rate_func=linear,
        )
        self.remove(sig_dot)

        self.at("a second electrode")
        elec_i = make_electrode(tip_pt=np.array([cell.cx + 1.85, cell.my - 0.65, 0]),
                                top_pt=np.array([cell.cx + 2.10, cell.my + 1.45, 0]),
                                color=C_CURR)
        inj_conn = Line([elec_i.top[0], fb_box.get_bottom()[1], 0], elec_i.top,
                        color=C_CURR, stroke_width=2.8)
        inj_conn.layout_ok = True
        i_curve = iplot.live_curve(hh_total, t_tr, color=C_CURR, width=5.5)
        self.play(FadeIn(elec_i, shift=DOWN * 0.4), Create(inj_conn), run_time=0.7)
        self.add(i_curve)

        # Ions nudge voltage -> equal opposite ORANGE injected current arrow offset beside elec_i
        self.at("opposite current")
        na_in = make_ion_stream(cell.pores[0].px, cell.my + 1.2, cell.my - 1.2,
                                C_NA, count=5, seed=41, speed=0.55)
        arr_x = cell.cx + 2.38
        inj_out = Arrow([arr_x, cell.my - 1.00, 0],
                        [arr_x, cell.my + 0.35, 0],
                        color=C_CURR, stroke_width=6, buff=0.0)
        inj_lbl = T("injected", size=22, color=C_CURR, weight=BOLD).move_to([cell.cx + 1.55, cell.my - 1.32, 0])
        self.add(na_in)
        dt_bal = max(0.5, self.t_of("balancing current") - 0.2 - self.elapsed())
        self.play(
            GrowArrow(inj_out),
            FadeIn(inj_lbl),
            t_tr.animate.set_value(3.8),
            na_in.tracker.animate.set_value(2.4),
            run_time=dt_bal,
            rate_func=linear,
        )

        # Now K+ leaves (outward) -> quick crisp flip of injected arrow inward (no long stub)
        self.at("balancing current")
        k_out = make_ion_stream(cell.pores[1].px, cell.my - 1.2, cell.my + 1.2,
                                C_K, count=5, seed=42, speed=0.55)
        inj_in = Arrow([arr_x, cell.my + 0.35, 0],
                       [arr_x, cell.my - 1.00, 0],
                       color=C_CURR, stroke_width=6, buff=0.0)
        self.remove(na_in)
        self.add(k_out)
        dt_end = max(0.5, self.narration_s - self.elapsed())
        flip_t = min(0.45, dt_end * 0.35)
        frac = flip_t / dt_end
        t_mid = 3.8 + (9.8 - 3.8) * frac
        k_mid = 3.2 * frac
        self.play(
            ReplacementTransform(inj_out, inj_in),
            t_tr.animate.set_value(t_mid),
            k_out.tracker.animate.set_value(k_mid),
            run_time=flip_t,
            rate_func=linear,
        )
        self.play(
            t_tr.animate.set_value(9.8),
            k_out.tracker.animate.set_value(3.2),
            run_time=max(0.2, dt_end - flip_t),
            rate_func=linear,
        )
        self.finish()


# =============================================================================
# S05: High School Uses (3 small labeled objects popping in one per clause)
# =============================================================================

class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # Clamped cell carried and shrunk to left
        cell = make_membrane_cell(center=(-3.85, -0.55, 0), width=4.3, memb_y_offset=0.0,
                                  pore_xs=(-0.9, 0.2), pore_colors=(C_NA, C_K),
                                  height=2.85, show_labels=False)
        elec_s = make_electrode(tip_pt=np.array([cell.cx + 0.95, cell.my - 0.45, 0]),
                                top_pt=np.array([cell.cx + 1.25, cell.my + 1.25, 0]))
        elec_i = make_electrode(tip_pt=np.array([cell.cx + 1.55, cell.my - 0.45, 0]),
                                top_pt=np.array([cell.cx + 1.8, cell.my + 1.25, 0]), color=C_CURR)
        na_in = make_ion_stream(cell.pores[0].px, cell.my + 0.95, cell.my - 0.95,
                                C_NA, count=4, seed=51, speed=0.5)
        self.add(cell, elec_s, elec_i, na_in)

        # Three small labeled objects on the right side (no people, no big cards)
        # 1. Neuroscientist: tiny nerve fiber with flat TEAL voltage above ORANGE current blip
        self.at("neuroscientists")
        fiber = Line([-0.6, 1.55, 0], [1.9, 1.55, 0], color=C_MEMB, stroke_width=6)
        n_v = Line([-0.4, 1.95, 0], [1.7, 1.95, 0], color=C_VOLT, stroke_width=4)
        n_xs = np.linspace(-0.4, 1.7, 40)
        n_pts = [np.array([x, 1.15 - 0.35 * np.exp(-((x - 0.45) / 0.22) ** 2) + 0.28 * np.exp(-((x - 0.95) / 0.32) ** 2), 0]) for x in n_xs]
        n_i = VMobject(stroke_color=C_CURR, stroke_width=4).set_points_as_corners(n_pts)
        n_lbl = T("neuroscientist", size=26, color=C_TEXT).move_to([2.45, 1.55, 0], aligned_edge=LEFT)
        use1 = VGroup(fiber, n_v, n_i, n_lbl)
        dt1 = max(0.5, self.t_of("heart researchers") - 0.2 - self.elapsed())
        self.play(FadeIn(use1, shift=RIGHT * 0.2), na_in.tracker.animate.set_value(1.8), run_time=dt1, rate_func=linear)

        # 2. Heart researcher: stylized heart outline with rhythmic ORANGE wave
        self.at("heart researchers")
        ts = np.linspace(0, TAU, 80)
        hx = 0.036 * (16 * np.sin(ts) ** 3)
        hy = 0.036 * (13 * np.cos(ts) - 5 * np.cos(2 * ts) - 2 * np.cos(3 * ts) - np.cos(4 * ts))
        heart = VMobject(stroke_color=C_BAD, stroke_width=3.8, fill_color=C_BAD, fill_opacity=0.14)
        heart.set_points_as_corners([np.array([x + 0.65, y - 0.2, 0]) for x, y in zip(hx, hy)])
        w_xs = np.linspace(-0.15, 1.45, 50)
        w_pts = [np.array([x, -0.2 + 0.22 * np.sin(10.0 * x) * (0.4 + 0.6 * np.exp(-((x - 0.65) / 0.35) ** 2)), 0]) for x in w_xs]
        h_wave = VMobject(stroke_color=C_CURR, stroke_width=3.8).set_points_as_corners(w_pts)
        h_lbl = T("heart researcher", size=26, color=C_TEXT).move_to([2.45, -0.2, 0], aligned_edge=LEFT)
        use2 = VGroup(heart, h_wave, h_lbl)
        dt2 = max(0.5, self.t_of("pharmacologists") - 0.2 - self.elapsed())
        self.play(FadeIn(use2, shift=RIGHT * 0.2), na_in.tracker.animate.set_value(3.4), run_time=dt2, rate_func=linear)

        # 3. Pharmacologist: small medicine vial beside schematic pore
        self.at("pharmacologists")
        vial_body = RoundedRectangle(width=0.58, height=0.82, corner_radius=0.08,
                                     stroke_color=C_TEXT, stroke_width=3,
                                     fill_color=C_OK, fill_opacity=0.22).move_to([0.1, -1.95, 0])
        vial_cap = Rectangle(width=0.38, height=0.18, fill_color=C_MEMB, fill_opacity=0.95,
                             stroke_width=0).next_to(vial_body, UP, buff=0.02)
        p_left = RoundedRectangle(width=0.12, height=0.56, corner_radius=0.04,
                                  fill_color=C_NA, fill_opacity=0.9, stroke_width=0).move_to([1.15, -1.95, 0])
        p_right = RoundedRectangle(width=0.12, height=0.56, corner_radius=0.04,
                                   fill_color=C_NA, fill_opacity=0.9, stroke_width=0).move_to([1.55, -1.95, 0])
        p_lbl = T("pharmacologist", size=26, color=C_TEXT).move_to([2.45, -1.95, 0], aligned_edge=LEFT)
        use3 = VGroup(vial_body, vial_cap, p_left, p_right, p_lbl)
        dt3 = max(0.5, self.narration_s - self.elapsed())
        self.play(FadeIn(use3, shift=RIGHT * 0.2), na_in.tracker.animate.set_value(5.2), run_time=dt3, rate_func=linear)
        self.finish()


# =============================================================================
# S06: College Readout (Hex hops HS -> College on "platts show held")
# =============================================================================

class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)   # starts on High school
        self.add(badge)

        cell = make_membrane_cell(center=(-3.85, -0.55, 0), width=4.2, memb_y_offset=0.0,
                                  pore_xs=(-0.9, 0.0, 0.9), pore_colors=(C_NA, C_K, C_NA),
                                  height=2.9)
        vplot = Plot(box=(0.55, 5.95, 0.22, 1.78), xr=(0, 10), yr=(-100, 60),
                     xticks=(), yticks=(), xlabel="", ylabel="voltage (held flat)",
                     color=C_VOLT, size=22, label_size=24)
        iplot = Plot(box=(0.55, 5.95, -2.05, -0.35), xr=(0, 10), yr=(-2.6, 2.6),
                     xticks=(), yticks=[(0, "0")], xlabel="time (ms)", ylabel="current (out ↑ / in ↓)",
                     color=C_CURR, size=22, label_size=24)
        schem = scope_tag("schematic")
        self.add(cell, vplot, iplot, schem)

        # Hop to College on first words
        self.at("platts show held")
        animate_hop(self, badge, 2, run_time=0.6)

        t_tr = ValueTracker(0.0)
        v_flat = vplot.live_curve(lambda t: 0.0, t_tr, color=C_VOLT, width=5.5)
        i_live = iplot.live_curve(hh_total, t_tr, color=C_CURR, width=5.5)
        self.add(v_flat, i_live)

        self.at("current below")
        dt_eq = max(0.5, self.t_of("equilibrium potential") - 0.2 - self.elapsed())
        self.play(t_tr.animate.set_value(2.4), run_time=dt_eq, rate_func=linear)

        # Vertical voltage scale + formula
        self.at("equilibrium potential")
        vscale = make_voltage_scale(x=-1.15, y_bot=-1.95, y_top=1.55, v_min=-100, v_max=80)
        eq_y = vscale.y_of(0.0)
        v_tracker = ValueTracker(45.0)

        eq_dot = Dot([vscale.x, eq_y, 0], radius=0.10, color=C_MEMB)
        eq_lbl = T("E", size=24, color=C_MEMB, weight=BOLD).next_to(eq_dot, LEFT, buff=0.22)
        v_dot = always_redraw(lambda: Dot([vscale.x, vscale.y_of(v_tracker.get_value()), 0],
                                          radius=0.12, color=C_VOLT))
        v_lbl = always_redraw(lambda: T("V", size=24, color=C_VOLT, weight=BOLD).next_to(
            [vscale.x, vscale.y_of(v_tracker.get_value()), 0], RIGHT, buff=0.18))

        formula = T("Driving force = voltage − equilibrium", size=24, color=C_TEXT, weight=BOLD)
        formula.move_to([1.85, 3.12, 0])
        rem = T("(+ → out, − → in)", size=22, color=C_GOLD).move_to([1.85, 2.70, 0])
        dt_pos = max(0.5, self.t_of("positive pushes") - 0.2 - self.elapsed())
        self.play(
            FadeIn(vscale), FadeIn(eq_dot), FadeIn(eq_lbl), FadeIn(formula), FadeIn(rem),
            t_tr.animate.set_value(4.5),
            run_time=dt_pos,
            rate_func=linear,
        )
        self.add(v_dot, v_lbl)

        # Positive pushes positive ions out
        self.at("positive pushes")
        pos_arrow = Arrow([vscale.x + 0.56, eq_y, 0], [vscale.x + 0.56, vscale.y_of(45.0), 0],
                          color=C_K, stroke_width=5.5, buff=0.04)
        dt_neg = max(0.5, self.t_of("negative pushes") - 0.2 - self.elapsed())
        self.play(GrowArrow(pos_arrow), t_tr.animate.set_value(5.6), run_time=dt_neg, rate_func=linear)

        # Negative pushes positive ions in
        self.at("negative pushes")
        neg_arrow = Arrow([vscale.x + 0.56, eq_y, 0], [vscale.x + 0.56, vscale.y_of(-55.0), 0],
                          color=C_NA, stroke_width=5.5, buff=0.04)
        dt_lock = max(0.5, self.t_of("flat voltage locks") - 0.2 - self.elapsed())
        self.play(
            v_tracker.animate.set_value(-55.0),
            ReplacementTransform(pos_arrow, neg_arrow),
            t_tr.animate.set_value(6.8),
            run_time=dt_lock,
            rate_func=linear,
        )

        # Lock icon clicks onto TEAL mark clearly away from E (non-zero locked driving force)
        self.at("flat voltage locks")
        v_lock_val = 35.0
        padlock = make_padlock(center=[vscale.x + 0.96, vscale.y_of(v_lock_val), 0], size=0.28, color=C_VOLT)
        df_span = Line([vscale.x + 0.56, eq_y, 0], [vscale.x + 0.56, vscale.y_of(v_lock_val), 0],
                       color=C_VOLT, stroke_width=4.0)
        df_span.layout_ok = True
        dt_tr = max(0.5, self.t_of("track open channels") - 0.2 - self.elapsed())
        self.play(
            FadeOut(neg_arrow),
            v_tracker.animate.set_value(v_lock_val),
            FadeIn(padlock, scale=0.7),
            Create(df_span),
            t_tr.animate.set_value(7.8),
            run_time=dt_tr,
            rate_func=linear,
        )

        # Pores open & current curve moves
        self.at("track open channels")
        na_stream = make_ion_stream(cell.pores[0].px, cell.my + 1.1, cell.my - 1.1,
                                    C_NA, count=5, seed=61, speed=0.6)
        k_stream = make_ion_stream(cell.pores[1].px, cell.my - 1.1, cell.my + 1.1,
                                   C_K, count=5, seed=62, speed=0.55)
        self.add(na_stream, k_stream)
        dt_end = max(0.5, self.narration_s - self.elapsed())
        self.play(
            t_tr.animate.set_value(9.8),
            na_stream.tracker.animate.set_value(2.6),
            k_stream.tracker.animate.set_value(2.6),
            run_time=dt_end,
            rate_func=linear,
        )
        self.finish()


# =============================================================================
# Helper to build shared S07/S08/S09 state so pause frame matches identically
# =============================================================================

def build_predict_world(with_badge=True, show_marks=True):
    grp = VGroup()
    if with_badge:
        grp.add(level_badge(2))

    cell = make_membrane_cell(center=(-4.35, -0.5, 0), width=3.55, memb_y_offset=0.0,
                              pore_xs=(-0.8, 0.8), pore_colors=(C_NA, C_K),
                              height=2.8, show_labels=False)
    na_dots = make_static_ions(cell.cx - 0.8, cell.my + 0.55, cell.my + 1.15, 0.65, C_NA, count=6, seed=71)
    k_dots = make_static_ions(cell.cx + 0.8, cell.my - 1.15, cell.my - 0.55, 0.65, C_K, count=6, seed=72)

    vscale = make_voltage_scale(x=-1.15, y_bot=-1.95, y_top=1.55, v_min=-100, v_max=80)
    v_mark = Dot([vscale.x, vscale.y_of(0.0), 0], radius=0.12, color=C_VOLT)
    v_lbl = M("0 mV", size=22, color=C_VOLT).next_to(v_mark, LEFT, buff=0.16)
    lock = make_padlock(center=[vscale.x + 0.52, vscale.y_of(0.0), 0], size=0.26, color=C_VOLT)

    vplot = Plot(box=(1.85, 6.05, 0.25, 1.75), xr=(0, 10), yr=(-100, 30),
                 xticks=(), yticks=[(-70, "-70"), (0, "0")], xlabel="", ylabel="voltage (mV)",
                 color=C_VOLT, size=22, label_size=24)
    iplot = Plot(box=(1.85, 6.05, -1.95, -0.35), xr=(0, 10), yr=(-2.6, 2.6),
                 xticks=(), yticks=[(0, "0")], xlabel="time (ms)", ylabel="current (out ↑ / in ↓)",
                 color=C_CURR, size=22, label_size=24)

    formula = T("Driving force = voltage − equilibrium", size=24, color=C_TEXT, weight=BOLD).move_to([1.65, 3.12, 0])
    rem = T("(+ → out, − → in)", size=22, color=C_GOLD).move_to([1.65, 2.70, 0])
    grp.add(cell, na_dots, k_dots, vscale, v_mark, v_lbl, lock, vplot, iplot, formula, rem)

    if show_marks:
        na_dot = Dot([vscale.x, vscale.y_of(60.0), 0], radius=0.12, color=C_NA)
        na_lbl = M("+60 Na+", size=22, color=C_NA).next_to(na_dot, RIGHT, buff=0.38)
        k_dot = Dot([vscale.x, vscale.y_of(-90.0), 0], radius=0.12, color=C_K)
        k_lbl = M("−90 K+", size=22, color=C_K).next_to(k_dot, RIGHT, buff=0.38)
        grp.add(na_dot, na_lbl, k_dot, k_lbl)

    grp.cell = cell
    grp.vscale = vscale
    grp.vplot = vplot
    grp.iplot = iplot
    return grp


# =============================================================================
# S07: College Predict (step -70 -> 0 mV; blank current plot; question card)
# =============================================================================

class S07ColPredict(SpokenScene):
    def construct(self):
        world = build_predict_world(with_badge=True, show_marks=False)
        self.add(world)

        t_tr = ValueTracker(0.0)

        def step_v(t):
            return -70.0 if t < 1.8 else 0.0

        step_curve = world.vplot.live_curve(step_v, t_tr, color=C_VOLT, width=5.5)
        self.add(step_curve)

        self.at("minus 70 to zero")
        dt_na = max(0.5, self.t_of("plus 60") - 0.2 - self.elapsed())
        self.play(t_tr.animate.set_value(9.8), run_time=dt_na, rate_func=linear)

        self.at("plus 60")
        na_dot = Dot([world.vscale.x, world.vscale.y_of(60.0), 0], radius=0.12, color=C_NA)
        na_lbl = M("+60 Na+", size=22, color=C_NA).next_to(na_dot, RIGHT, buff=0.38)
        self.play(FadeIn(na_dot), FadeIn(na_lbl), run_time=0.6)

        self.at("minus 90")
        k_dot = Dot([world.vscale.x, world.vscale.y_of(-90.0), 0], radius=0.12, color=C_K)
        k_lbl = M("−90 K+", size=22, color=C_K).next_to(k_dot, RIGHT, buff=0.38)
        self.play(FadeIn(k_dot), FadeIn(k_lbl), run_time=0.6)

        self.at("which way is")
        q = question_card("Which way is each ion pushed?", y=-3.05, color=C_GOLD, size=30, max_w=10.5)
        self.play(FadeIn(q, shift=UP * 0.15), run_time=0.6)
        self.finish()


# =============================================================================
# S08: Silent Predict Pause (4.5 s, NO level badge)
# =============================================================================

class S08Pause(PredictPause):
    QUESTION = "Which way is each ion pushed?"
    CARD = {"y": -3.05, "color": C_GOLD, "size": 30, "max_w": 10.5}
    RING_AT = (5.95, -3.05, 0)
    SECONDS = 4.5

    def backdrop(self):
        w = build_predict_world(with_badge=False, show_marks=True)
        # Include the completed voltage step -70 -> 0 mV
        step = w.vplot.curve(lambda t: -70.0 if t < 1.8 else 0.0, color=C_VOLT, width=5.5, n=200)
        return VGroup(w, step)


# =============================================================================
# S09: College Answer (computed driving forces + shaded Na+ dip / K+ rise)
# =============================================================================

class S09ColAnswer(SpokenScene):
    def construct(self):
        world = build_predict_world(with_badge=True, show_marks=True)
        step = world.vplot.curve(lambda t: -70.0 if t < 0.8 else 0.0, color=C_VOLT, width=5.5, n=200)
        schem = scope_tag("schematic")
        self.add(world, step, schem)

        # Na+ driving force: 0 - 60 = -60 mV (inward)
        self.at("0 minus 60")
        eq_na = M("Na+: 0 − 60 = −60 mV", size=24, color=C_NA).move_to([-3.85, -2.55, 0])
        na_br = Arrow([world.vscale.x + 0.22, world.vscale.y_of(60.0), 0],
                      [world.vscale.x + 0.22, world.vscale.y_of(0.0), 0],
                      color=C_NA, stroke_width=5.0, buff=0.05)
        dt_nin = max(0.5, self.t_of("pushing sodium in") - 0.2 - self.elapsed())
        self.play(FadeIn(eq_na), GrowArrow(na_br), run_time=dt_nin)

        self.at("pushing sodium in")
        na_in = make_ion_stream(world.cell.pores[0].px, world.cell.my + 1.05, world.cell.my - 1.05,
                                C_NA, count=5, seed=91, speed=0.6)
        self.add(na_in)
        dt_k = max(0.5, self.t_of("0 minus negative 90") - 0.2 - self.elapsed())
        self.play(na_in.tracker.animate.set_value(2.2), run_time=dt_k, rate_func=linear)

        # K+ driving force: 0 - (-90) = +90 mV (outward)
        self.at("0 minus negative 90")
        eq_k = M("K+: 0 − (−90) = +90 mV", size=24, color=C_K).move_to([-3.75, -3.05, 0])
        k_br = Arrow([world.vscale.x + 0.22, world.vscale.y_of(-90.0), 0],
                     [world.vscale.x + 0.22, world.vscale.y_of(0.0), 0],
                     color=C_K, stroke_width=5.0, buff=0.05)
        dt_kout = max(0.5, self.t_of("pushing potassium out") - 0.2 - self.elapsed())
        self.play(FadeIn(eq_k), GrowArrow(k_br), na_in.tracker.animate.set_value(3.8), run_time=dt_kout, rate_func=linear)

        self.at("pushing potassium out")
        k_out = make_ion_stream(world.cell.pores[1].px, world.cell.my - 1.05, world.cell.my + 1.05,
                                C_K, count=5, seed=92, speed=0.6)
        self.add(k_out)
        dt_dip = max(0.5, self.t_of("inward dip") - 0.2 - self.elapsed())
        self.play(
            na_in.tracker.animate.set_value(5.6),
            k_out.tracker.animate.set_value(2.0),
            run_time=dt_dip,
            rate_func=linear,
        )

        # Computed ionic current with BLUE inward dip and PURPLE outward rise shading
        t_tr = ValueTracker(0.0)
        i_curve = world.iplot.live_curve(hh_total, t_tr, color=C_CURR, width=5.5)

        def make_shade(fn, col):
            def mk():
                x1 = t_tr.get_value()
                if x1 < 0.85:
                    return VMobject()
                xs = np.linspace(0.8, x1, 100)
                top_pts = [world.iplot.pt(x, 0.0) for x in xs]
                bot_pts = [world.iplot.pt(x, float(np.clip(fn(x), -2.55, 2.55))) for x in xs[::-1]]
                poly = Polygon(*top_pts, *bot_pts, fill_color=col, fill_opacity=0.30, stroke_width=0)
                poly.layout_ok = True
                return poly
            return always_redraw(mk)

        # Shade strictly between 0 and the actual total orange curve (zero gap)
        na_shade = make_shade(lambda x: min(0.0, hh_total(x)), C_NA)
        k_shade = make_shade(lambda x: max(0.0, hh_total(x)), C_K)
        self.add(na_shade, k_shade, i_curve)

        self.at("inward dip")
        dt_rise = max(0.5, self.t_of("outward rise") - 0.2 - self.elapsed())
        self.play(
            t_tr.animate.set_value(2.6),
            na_in.tracker.animate.set_value(6.5),
            k_out.tracker.animate.set_value(2.8),
            run_time=dt_rise,
            rate_func=linear,
        )
        self.at("outward rise")
        dt_end = max(0.5, self.narration_s - self.elapsed())
        self.play(
            t_tr.animate.set_value(9.8),
            na_in.tracker.animate.set_value(9.2),
            k_out.tracker.animate.set_value(5.6),
            run_time=dt_end,
            rate_func=linear,
        )
        self.finish()


# =============================================================================
# S10: Graduate Controls (Hex hops Col -> Grad on "what could fool")
# =============================================================================

class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)   # starts at College
        self.add(badge)

        # Clamped cell on left
        cell = make_membrane_cell(center=(-3.85, -0.55, 0), width=4.0, memb_y_offset=0.0,
                                  pore_xs=(-0.85, 0.85), pore_colors=(C_NA, C_K),
                                  height=2.85, show_labels=False)
        na_bath = make_static_ions(cell.cx, cell.my + 0.45, cell.my + 1.15, 1.45, C_NA, count=10, seed=101, radius=0.07)
        schem = scope_tag("schematic")
        self.add(cell, na_bath, schem)

        # Carried total-current plot on the right while explaining "total current only"
        tot_plot = Plot(box=(0.45, 5.85, -1.65, 1.35), xr=(0, 10), yr=(-2.6, 2.6),
                        xticks=(), yticks=[(0, "0")], xlabel="time (ms)",
                        ylabel="total current (out ↑ / in ↓)",
                        color=C_CURR, size=22, label_size=24)
        tot_zero = DashedLine(tot_plot.pt(0, 0), tot_plot.pt(10, 0),
                              color=C_MEMB, stroke_width=1.8, dash_length=0.14)
        tot_t = ValueTracker(0.0)
        tot_curve = tot_plot.live_curve(hh_total, tot_t, color=C_CURR, width=5.5)
        self.add(tot_plot, tot_zero, tot_curve)

        # Hop to Graduate on first words
        self.at("what could fool")
        animate_hop(self, badge, 3, run_time=0.6)
        dt_nev = max(0.5, self.t_of("never which ion") - 0.2 - self.elapsed())
        self.play(tot_t.animate.set_value(9.8), run_time=dt_nev, rate_func=linear)

        # Build two side-by-side schematic control panels at right
        hdr = T("swap out outside Na+", size=26, color=C_TEXT, weight=BOLD).move_to([2.65, 2.35, 0])
        p_left_box = RoundedRectangle(width=3.25, height=3.6, corner_radius=0.16,
                                      stroke_color=C_OK, stroke_width=3.0).move_to([0.9, -0.1, 0])
        p_left_lbl = T("if vanished: Na+", size=24, color=C_OK, weight=BOLD).move_to([0.9, 1.32, 0])
        p_left_plot = Plot(box=(-0.45, 2.25, -1.55, 0.85), xr=(0, 10), yr=(-2.5, 2.5),
                           xticks=(), yticks=(), color=C_MEMB, size=22)
        p_left_zero = DashedLine(p_left_plot.pt(0, 0), p_left_plot.pt(10, 0),
                                 color=C_MEMB, stroke_width=1.8, dash_length=0.12)

        p_right_box = RoundedRectangle(width=3.25, height=3.6, corner_radius=0.16,
                                       stroke_color=C_BAD, stroke_width=3.0).move_to([4.5, -0.1, 0])
        p_right_lbl = T("if stays: other ion", size=24, color=C_BAD, weight=BOLD).move_to([4.5, 1.32, 0])
        p_right_plot = Plot(box=(3.15, 5.85, -1.55, 0.85), xr=(0, 10), yr=(-2.5, 2.5),
                            xticks=(), yticks=(), color=C_MEMB, size=22)
        p_right_zero = DashedLine(p_right_plot.pt(0, 0), p_right_plot.pt(10, 0),
                                  color=C_MEMB, stroke_width=1.8, dash_length=0.12)

        self.at("never which ion")
        tot_lbl = T("total current only", size=24, color=C_CURR).move_to([-3.85, -2.4, 0])
        self.play(FadeIn(tot_lbl), run_time=0.6)

        self.at("swap out outside")
        gray_bath = make_static_ions(cell.cx, cell.my + 0.45, cell.my + 1.15, 1.45, C_MEMB, count=10, seed=101, radius=0.07)
        self.play(
            FadeOut(tot_plot), FadeOut(tot_zero), FadeOut(tot_curve),
            ReplacementTransform(na_bath, gray_bath),
            FadeIn(hdr),
            FadeIn(p_left_box), FadeIn(p_left_lbl), FadeIn(p_left_plot), FadeIn(p_left_zero),
            FadeIn(p_right_box), FadeIn(p_right_lbl), FadeIn(p_right_plot), FadeIn(p_right_zero),
            run_time=0.95,
        )

        # Left panel: inward dip vanishes, outward PURPLE rise remains
        self.at("inward dip vanishes")
        c_left_orig = p_left_plot.curve(hh_total, color=C_CURR, width=3.5, opacity=0.35)
        c_left_new = p_left_plot.curve(hh_k, color=C_K, width=5.5)
        self.add(c_left_orig)
        self.play(Create(c_left_new), run_time=1.3)

        # Right panel: inward dip persists in GRAY (not BLUE), outward PURPLE rise remains
        # Clip both curves cleanly at the zero crossing so no thick gray bar runs along y=0
        self.at("if it stays")
        xs_all = np.linspace(0.0, 10.0, 240)
        vals = [hh_total(x) for x in xs_all]
        t_cross = next((xs_all[i] for i in range(1, len(xs_all)) if xs_all[i] > 1.2 and vals[i] >= 0.0), 3.2)
        xs_in = np.linspace(0.0, t_cross, 90)
        xs_out = np.linspace(t_cross, 10.0, 90)
        c_right_in = VMobject(stroke_color=C_MEMB, stroke_width=5.5).set_points_as_corners(
            [p_right_plot.pt(x, float(hh_total(x))) for x in xs_in]
        )
        c_right_out = VMobject(stroke_color=C_K, stroke_width=5.5).set_points_as_corners(
            [p_right_plot.pt(x, float(hh_total(x))) for x in xs_out]
        )
        self.play(Create(c_right_in), Create(c_right_out), run_time=1.3)
        self.finish()


# =============================================================================
# S11: Graduate Limits (seal leak top panel; branched cell decay bottom panel)
# =============================================================================

class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        schem = scope_tag("schematic")
        self.add(schem)

        # Top panel: electrode seal close-up + holding current trace (-70 mV)
        top_frame = RoundedRectangle(width=9.6, height=2.65, corner_radius=0.16,
                                     stroke_color=C_MEMB, stroke_width=2.4).move_to([1.3, 1.45, 0])
        m_left = Rectangle(width=1.45, height=0.28, fill_color=C_MEMB, fill_opacity=0.95, stroke_width=0).move_to([-2.4, 1.35, 0])
        m_right = Rectangle(width=1.45, height=0.28, fill_color=C_MEMB, fill_opacity=0.95, stroke_width=0).move_to([-0.55, 1.35, 0])
        elec = make_electrode(tip_pt=np.array([-1.47, 0.85, 0]), top_pt=np.array([-1.47, 2.55, 0]))
        hold_lbl = M("held −70 mV", size=22, color=C_VOLT).move_to([-1.47, 0.45, 0])

        hplot = Plot(box=(0.8, 5.75, 0.55, 2.15), xr=(0, 10), yr=(-2.8, 0.8),
                     xticks=(), yticks=[(0, "0")], xlabel="", ylabel="holding current",
                     color=C_MEMB, size=22, label_size=24)

        self.add(top_frame, m_left, m_right, elec, hold_lbl, hplot)

        self.at("a healthy cell")
        t_tr = ValueTracker(0.0)

        def hold_i(t):
            if t < 4.8:
                return -0.05
            return -0.05 - 2.15 * (1.0 - np.exp(-(t - 4.8) / 0.35))

        healthy_tr = ValueTracker(0.0)
        healthy_line = hplot.live_curve(lambda t: -0.05, healthy_tr, color=C_OK, width=5.0)
        h_tag = T("healthy", size=24, color=C_OK, weight=BOLD).move_to([4.95, 2.10, 0])
        self.add(healthy_line)
        dt_lk = max(0.5, self.t_of("signals a leak") - 0.2 - self.elapsed())
        self.play(FadeIn(h_tag), healthy_tr.animate.set_value(4.8), t_tr.animate.set_value(4.8), run_time=dt_lk, rate_func=linear)

        self.at("signals a leak")
        leak_curve = hplot.live_curve(hold_i, t_tr, color=C_BAD, width=5.5)
        leak_tag = T("leak", size=24, color=C_BAD, weight=BOLD).move_to([4.95, 1.48, 0])
        leak_dots_l = make_ion_stream(-1.74, 1.95, 0.78, C_MEMB, count=4, seed=111, speed=0.65)
        leak_dots_r = make_ion_stream(-1.20, 1.95, 0.78, C_MEMB, count=4, seed=112, speed=0.65)
        leak_dots = VGroup(leak_dots_l, leak_dots_r)
        self.add(leak_curve, leak_dots)
        dt_br = max(0.5, self.t_of("branch cells") - 0.2 - self.elapsed())
        self.play(
            m_left.animate.shift(LEFT * 0.28),
            m_right.animate.shift(RIGHT * 0.28),
            FadeIn(leak_tag),
            t_tr.animate.set_value(9.8),
            leak_dots_l.tracker.animate.set_value(2.6),
            leak_dots_r.tracker.animate.set_value(2.6),
            run_time=dt_br,
            rate_func=linear,
        )

        # Bottom panel: branched nerve cell with electrotonic decay V(x) = V0 * exp(-x / lambda)
        self.at("branch cells")
        bot_frame = RoundedRectangle(width=9.6, height=2.65, corner_radius=0.16,
                                     stroke_color=C_MEMB, stroke_width=2.4).move_to([1.3, -1.65, 0])
        # Cell body (do NOT label it "soma")
        body = Circle(radius=0.58, color=C_VOLT, stroke_width=4.0,
                      fill_color=C_VOLT, fill_opacity=0.65).move_to([-1.85, -1.65, 0])
        b_elec = make_electrode(tip_pt=np.array([-1.85, -1.65, 0]), top_pt=np.array([-2.55, -0.55, 0]))

        # Long main branch segmented smoothly by cable decay exp(-x / lambda)
        branch = VGroup()
        n_seg = 14
        x0, x1 = -1.27, 4.95
        lam = 2.6
        def y_axon(x):
            return -1.65 + 0.12 * np.sin(0.9 * (x - x0))

        for i in range(n_seg):
            xa = x0 + (x1 - x0) * (i / n_seg)
            xb = x0 + (x1 - x0) * ((i + 1) / n_seg)
            xm = 0.5 * (xa + xb) - x0
            frac = float(np.exp(-xm / lam))
            col = interpolate_color(ManimColor(C_BAD), ManimColor(C_VOLT), frac)
            ya = y_axon(xa)
            yb = y_axon(xb)
            seg = Line([xa, ya, 0], [xb, yb, 0], color=col, stroke_width=14 - 7 * (i / n_seg))
            seg.set_cap_style(CapStyleType.ROUND)
            branch.add(seg)
        # Secondary forks attached directly onto the axon curve (no gap)
        x_f1, x_f2 = 3.1, 3.5
        fork_col1 = interpolate_color(ManimColor(C_BAD), ManimColor(C_VOLT), float(np.exp(-(x_f1 - x0) / lam)))
        fork_col2 = interpolate_color(ManimColor(C_BAD), ManimColor(C_VOLT), float(np.exp(-(x_f2 - x0) / lam)))
        fork = Line([x_f1, y_axon(x_f1), 0], [4.55, -0.88, 0], color=fork_col1, stroke_width=7)
        fork2 = Line([x_f2, y_axon(x_f2), 0], [4.85, -2.35, 0], color=fork_col2, stroke_width=6)
        fork.set_cap_style(CapStyleType.ROUND)
        fork2.set_cap_style(CapStyleType.ROUND)

        near_lbl = T("at target", size=22, color=C_VOLT, weight=BOLD).move_to([-1.85, -2.55, 0])
        far_lbl = T("voltage drifts", size=22, color=C_BAD, weight=BOLD).move_to([4.55, -2.65, 0])

        self.play(FadeIn(bot_frame), FadeIn(body), FadeIn(b_elec), FadeIn(near_lbl),
                  leak_dots_l.tracker.animate.set_value(3.4),
                  leak_dots_r.tracker.animate.set_value(3.4),
                  run_time=0.9, rate_func=linear)

        self.at("distant branches")
        dt_end = max(0.5, self.narration_s - self.elapsed())
        self.play(
            ShowIncreasingSubsets(branch),
            Create(fork),
            Create(fork2),
            FadeIn(far_lbl),
            leak_dots_l.tracker.animate.set_value(5.6),
            leak_dots_r.tracker.animate.set_value(5.6),
            run_time=dt_end,
            rate_func=linear,
        )
        self.finish()


# =============================================================================
# S12: Graduate Enabled (3 small labeled objects popping in one per clause)
# =============================================================================

class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        cell = make_membrane_cell(center=(-4.15, -0.55, 0), width=3.9, memb_y_offset=0.0,
                                  pore_xs=(-0.85, 0.2), pore_colors=(C_NA, C_K),
                                  height=2.8, show_labels=False)
        elec_s = make_electrode(tip_pt=np.array([cell.cx + 0.85, cell.my - 0.45, 0]),
                                top_pt=np.array([cell.cx + 1.15, cell.my + 1.25, 0]))
        na_in = make_ion_stream(cell.pores[0].px, cell.my + 0.95, cell.my - 0.95,
                                C_NA, count=4, seed=121, speed=0.5)
        self.add(cell, elec_s, na_in)

        # 1. Nerve impulse equations
        self.at("nerve impulse")
        xs = np.linspace(-1.05, 0.75, 50)
        pts = [np.array([x, 1.4 + 0.85 * np.exp(-((x + 0.35) / 0.18) ** 2) - 0.24 * np.exp(-((x - 0.12) / 0.30) ** 2), 0]) for x in xs]
        spike = VMobject(stroke_color=C_VOLT, stroke_width=4.5).set_points_as_corners(pts)
        sym = M("I(t)", size=24, color=C_TEXT).move_to([1.3, 1.58, 0])
        lbl1 = T("nerve impulse equations", size=24, color=C_TEXT).move_to([1.95, 1.58, 0], aligned_edge=LEFT)
        g1 = VGroup(spike, sym, lbl1)
        dt1 = max(0.5, self.t_of("single channel") - 0.2 - self.elapsed())
        self.play(FadeIn(g1, shift=RIGHT * 0.2), na_in.tracker.animate.set_value(1.5), run_time=dt1, rate_func=linear)

        # 2. Single-channel patch clamp
        self.at("single channel")
        pip = make_electrode(tip_pt=np.array([-0.55, -0.25, 0]), top_pt=np.array([-0.55, 0.55, 0]), color=C_MEMB)
        pore = VGroup(
            Rectangle(width=0.12, height=0.28, fill_color=C_NA, fill_opacity=0.9, stroke_width=0).move_to([-0.74, -0.35, 0]),
            Rectangle(width=0.12, height=0.28, fill_color=C_NA, fill_opacity=0.9, stroke_width=0).move_to([-0.36, -0.35, 0]),
        )
        sq_pts = [
            [0.05, -0.35, 0], [0.30, -0.35, 0], [0.30, 0.05, 0], [0.60, 0.05, 0],
            [0.60, -0.35, 0], [0.90, -0.35, 0], [0.90, 0.05, 0], [1.30, 0.05, 0],
            [1.30, -0.35, 0], [1.55, -0.35, 0],
        ]
        steps = VMobject(stroke_color=C_CURR, stroke_width=4.0).set_points_as_corners(sq_pts)
        lbl2 = T("single-channel patch clamp", size=24, color=C_TEXT).move_to([1.95, -0.15, 0], aligned_edge=LEFT)
        g2 = VGroup(pip, pore, steps, lbl2)
        dt2 = max(0.5, self.t_of("egg voltage") - 0.2 - self.elapsed())
        self.play(FadeIn(g2, shift=RIGHT * 0.2), na_in.tracker.animate.set_value(3.0), run_time=dt2, rate_func=linear)

        # 3. Egg voltage and extra sperm
        self.at("egg voltage")
        egg = Circle(radius=0.46, color=C_VOLT, stroke_width=3.8, fill_color=C_VOLT, fill_opacity=0.15).move_to([-0.40, -1.95, 0])
        lock = make_padlock(center=[-0.40, -1.95, 0], size=0.24, color=C_VOLT)
        sperm_head = Ellipse(width=0.26, height=0.16, color=C_MEMB, fill_color=C_MEMB, fill_opacity=0.9).move_to([0.62, -1.95, 0])
        sperm_tail = Line([0.75, -1.95, 0], [1.35, -1.95, 0], color=C_MEMB, stroke_width=2.8)
        lbl3 = T("egg voltage and extra sperm", size=24, color=C_TEXT).move_to([1.95, -1.95, 0], aligned_edge=LEFT)
        g3 = VGroup(egg, lock, sperm_head, sperm_tail, lbl3)
        dt3 = max(0.5, self.narration_s - self.elapsed())
        self.play(FadeIn(g3, shift=RIGHT * 0.2), na_in.tracker.animate.set_value(4.8), run_time=dt3, rate_func=linear)
        self.finish()


# =============================================================================
# S13: Close (corner badge grows into full HopLadder, 4 rung lines fill in)
# =============================================================================

class S13Close(SpokenScene):
    def construct(self):
        # Full HopLadder at frame left (here=3 = Graduate)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.9,
            y_bottom=-2.45,
            spacing=1.38,
            text_w=6.85,
            hex_h=0.72,
            level_size=22,
            title_size=22,
        )

        # Clamped cell + flat TEAL voltage + moving ORANGE current at right
        cell = make_membrane_cell(center=(4.2, 1.72, 0), width=3.55, memb_y_offset=0.0,
                                  pore_xs=(-0.75, 0.25), pore_colors=(C_NA, C_K),
                                  height=1.85, show_labels=False)
        vplot = Plot(box=(2.5, 6.05, -1.05, -0.15), xr=(0, 10), yr=(-100, 50),
                     xticks=(), yticks=(), ylabel="voltage", color=C_VOLT, size=22, label_size=22)
        iplot = Plot(box=(2.5, 6.05, -2.65, -1.60), xr=(0, 10), yr=(-2.6, 2.6),
                     xticks=(), yticks=(), ylabel="current", color=C_CURR, size=22, label_size=22)

        t_tr = ValueTracker(0.0)
        v_flat = vplot.live_curve(lambda t: 0.0, t_tr, color=C_VOLT, width=5.0)
        i_live = iplot.live_curve(hh_total, t_tr, color=C_CURR, width=5.0)
        na_in = make_ion_stream(cell.pores[0].px, cell.my + 0.85, cell.my - 0.85,
                                C_NA, count=4, seed=131, speed=0.55)

        self.play(FadeIn(lad), FadeIn(cell), FadeIn(vplot), FadeIn(iplot), run_time=0.5)
        self.add(v_flat, i_live, na_in)

        # Fill rungs in order on the exact cues from TASK.md
        self.at("voltage")
        self.play(
            FadeIn(lad.fill(0, "Cruise control for a cell's voltage")),
            t_tr.animate.set_value(2.5),
            na_in.tracker.animate.set_value(0.9),
            run_time=0.7,
        )

        self.at("measures")
        self.play(
            FadeIn(lad.fill(1, "Injected current matches membrane current")),
            t_tr.animate.set_value(5.0),
            na_in.tracker.animate.set_value(1.8),
            run_time=0.7,
        )

        self.at("cell's")
        self.play(
            FadeIn(lad.fill(2, "Fixed voltage locks driving force")),
            t_tr.animate.set_value(7.5),
            na_in.tracker.animate.set_value(2.7),
            run_time=0.7,
        )

        self.at("ion")
        self.play(
            FadeIn(lad.fill(3, "Controls name ions and catch leaks")),
            t_tr.animate.set_value(9.8),
            na_in.tracker.animate.set_value(3.8),
            run_time=0.9,
        )
        self.finish()


# =============================================================================
# S14: Standard EndCard (NO level badge, NO construct override)
# =============================================================================

class S14End(EndCard):
    LINE = "Voltage clamp measures a cell's hidden ion currents\nby holding its membrane voltage steady."
