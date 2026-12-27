# =============================================================================
# Axotomy and Nerve Injury, From Snipped Cable to Controls
# Method ladder film: method-nerve-injury-and-axotomy-ladder
#
# COLOUR MAP (one colour per concept for the entire film):
#   TEAL   (#3FB8C0) = axon and neuron cell body
#   WHITE  (#F5F7FA) = signal pulses and reporter dots
#   AMBER  (#F2A93B) = injury marks (cut slashes, gap edge, clamp)
#   CORAL  (#E86A5A) = fragmented / degenerated axon
#   GREEN  (#6CD17D) = possible regrowth only ("may grow")
#   PURPLE (#A87FE0) = surrounding support / immune cells only
#   GRAY   (#8B93A1) = nerve sheath, dish walls, microscope lens, electrodes,
#                      neutral objects
#   GOLD   (#D4A843) = level badge current rung & label, countdown ring
#
# CARRIED WORLD:
#   A schematic horizontal neuron (TEAL cell body at left, long TEAL axon
#   running rightward to a GRAY target zone) with WHITE signal pulses driven
#   along the fiber by a continuous phase updater.
#
# SCENE-BY-SCENE MOTION PLAN (what changes and what it is computed from):
#   s00_g7_hook       WHITE pulses glide continuously along the axon (phase
#                     updater); an AMBER gap opens at "When it breaks" and
#                     pulses stop strictly left of the gap.
#   s01_title         Standard TitleCard (silent, 2.0 s).
#   s02_g7_analogy    AMBER cut slices the fiber; a plain stopwatch hand sweeps
#                     continuously (angle updater); detached right piece stays
#                     TEAL while sweeping, then turns CORAL and separates into
#                     fragments; left tip extends a short GREEN "may grow" tip.
#   s03_hs_injury_types  Hex hops Grade 7 -> High school. Three computed views
#                     replace each other: clean cut (pulses blocked at gap),
#                     crush (AMBER clamp closes on GRAY tube, internal axons
#                     break, GREEN tip grows inside intact tube), and spared
#                     nerve injury (3 branches: 2 severed & fragmenting CORAL,
#                     1 spared with WHITE pulses gliding down it).
#   s04_hs_setting    PURPLE surrounding cells appear along the cut fiber; the
#                     world transforms into a divided GRAY dish with narrow
#                     channels; bare TEAL axons thread through into the empty
#                     right chamber; AMBER cut slices them and stops pulses.
#   s05_hs_uses       Three small labeled objects appear one per clause with
#                     live motion: dish with growing GREEN fiber, calibrating
#                     GRAY filament flexing, slide with extending TEAL axon.
#   s06_col_readout   Hex hops High school -> College. Microscope lens frames
#                     the cut-off fiber; stopwatch marker slides along a 3-stop
#                     timeline (cut -> 36-44 h latent phase -> Wallerian deg.)
#                     driven by a ValueTracker; fiber turns CORAL & fragments.
#   s07_col_predict   Mini timeline moves up; divided dish returns with empty
#                     right chamber; AMBER cut separates axons; marker advances
#                     to "24 h (one experiment)" as cut pieces turn CORAL and
#                     fragment; predict question card appears.
#   s08_pause         PredictPause (4.5 s) holding dish, fragments, 24 h marker
#                     and question card while the countdown ring empties.
#   s09_col_answer    "not needed here" chip appears; empty chamber highlights
#                     as CORAL fragments pulse; "breakdown within the axon" tag;
#                     timeline highlights 36-44 h beside 24 h marker.
#   s10_grad_controls Hex hops College -> Graduate. TwoPanel: sham control
#                     (opened GRAY sheath, intact TEAL fiber with pulses, plus
#                     dashed surgical-damage inset); tagged injured cells (WHITE
#                     reporter dots fading to hollow outlines at "late").
#   s11_grad_limits   Cut fiber with intact-looking detached piece in lens; lens
#                     swaps to two GRAY electrode tips and a live sweeping
#                     unnumbered trace box ("signal?"). Gap remains open.
#   s12_grad_enabled  Three small labeled objects appear one per clause: gene
#                     map strip highlighting bands, spinal gate pivoting, and
#                     cut axon beside candidate bridge with "?".
#   s13_close         Corner badge expands into full HopLadder (here=3) filled
#                     rung by rung on cues; right side holds the live schematic
#                     cut axon with sweeping stopwatch, CORAL fragments, GREEN
#                     "may grow" tip, and WHITE pulses blocked at the gap.
#   s14_end           Standard EndCard (silent, 3.5 s).
# =============================================================================

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# Film palette (override defaults where needed for exact visual separation)
TEAL   = "#3FB8C0"
WHITE  = "#F5F7FA"
AMBER  = "#F2A93B"
CORAL  = "#E86A5A"
GREEN  = "#6CD17D"
PURPLE = "#A87FE0"
GRAY   = "#8B93A1"
GOLD   = "#D4A843"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ level badge
def level_badge(level_index=0):
    """Mini HopLadder badge fixed in top-left safe box (x -6.3..-3.6, y 1.7..3.5).

    Returns a VGroup with attributes:
        .hex      Hex mascot standing on the current rung
        .gold     Gold highlight bar on the current rung
        .name     Level name text to the right of the ladder (GOLD, bold, 32 pt)
        .rungs    list of rung y-coordinates
        .ladder_x x-coordinate of the ladder centre
    """
    lx = -5.85
    half = 0.24
    y_bot = 1.98
    spacing = 0.36
    rungs_y = [y_bot + i * spacing for i in range(4)]

    rails = VGroup(*[
        Line([lx + s * half, y_bot - 0.14, 0], [lx + s * half, rungs_y[-1] + 0.22, 0],
             color=TEXT, stroke_width=2.6)
        for s in (-1, 1)
    ])
    rung_lines = VGroup(*[
        Line([lx - half, ry, 0], [lx + half, ry, 0], color=TEXT, stroke_width=3.2)
        for ry in rungs_y
    ])
    for m in (*rails, *rung_lines):
        m.set_cap_style(CapStyleType.ROUND)

    gold = Line([lx - half * 0.82, rungs_y[level_index], 0],
                [lx + half * 0.82, rungs_y[level_index], 0],
                color=GOLD, stroke_width=4.0)
    gold.layout_ok = True

    hexm = hex_mascot(height=0.38)
    hexm.move_to([lx, rungs_y[level_index] + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True

    name = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    name.move_to([lx + half + 0.22, (y_bot + rungs_y[-1]) / 2, 0], aligned_edge=LEFT)

    badge = VGroup(rails, rung_lines, gold, hexm, name)
    badge.hex = hexm
    badge.gold = gold
    badge.name = name
    badge.rungs = rungs_y
    badge.ladder_x = lx
    badge.half = half
    return badge


def hop_badge(scene, badge, from_idx, to_idx):
    """Animate Hex hopping up one rung on the corner badge and swapping its label."""
    new_y = badge.rungs[to_idx]
    target_hex = np.array([badge.ladder_x, new_y + badge.hex.height / 2 + 0.03, 0])
    new_name = T(LEVEL_NAMES[to_idx], size=32, color=GOLD, weight=BOLD)
    new_name.move_to([badge.ladder_x + badge.half + 0.22, badge.name.get_center()[1], 0],
                     aligned_edge=LEFT)
    old_name = badge.name
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to([badge.ladder_x, new_y, 0]),
        swap(old_name, new_name, run_time=0.6),
        run_time=0.65,
        rate_func=smooth,
    )
    badge.name = new_name
    badge.remove(old_name)
    badge.add(new_name)
    scene.play(
        badge.hex.animate.shift(DOWN * 0.035),
        rate_func=there_and_back,
        run_time=0.18,
    )


# ------------------------------------------------------------------ shared helpers
def make_soma(center, radius=0.68, color=TEAL, dendrite_scale=1.0):
    """Schematic neuron cell body with simple dendrites."""
    c = np.array(center, dtype=float)
    body = Circle(radius=radius, stroke_color=color, stroke_width=4,
                  fill_color=color, fill_opacity=0.22).move_to(c)
    nucleus = Circle(radius=radius * 0.34, stroke_color=color, stroke_width=2.5,
                     fill_color=color, fill_opacity=0.38).move_to(c)
    dendrites = VGroup()
    if dendrite_scale > 0:
        angles = [135, 165, 200, 232]
        lengths = [0.65 * dendrite_scale, 0.55 * dendrite_scale, 0.62 * dendrite_scale, 0.52 * dendrite_scale]
        for ang, ln in zip(angles, lengths):
            rad = np.deg2rad(ang)
            p0 = c + radius * 0.92 * np.array([np.cos(rad), np.sin(rad), 0])
            p1 = c + (radius + ln) * np.array([np.cos(rad), np.sin(rad), 0])
            p2 = p1 + 0.28 * dendrite_scale * np.array([np.cos(rad + 0.38), np.sin(rad + 0.38), 0])
            dendrites.add(Line(p0, p1, color=color, stroke_width=max(2.5, 5 * min(1.0, dendrite_scale + 0.2))).set_cap_style(CapStyleType.ROUND))
            dendrites.add(Line(p1, p2, color=color, stroke_width=max(2.0, 3.5 * min(1.0, dendrite_scale + 0.2))).set_cap_style(CapStyleType.ROUND))
    return VGroup(dendrites, body, nucleus)


def make_target(center, w=1.25, h=1.8, color=GRAY):
    """Schematic target zone at the right end of the carried axon."""
    c = np.array(center, dtype=float)
    box = RoundedRectangle(corner_radius=0.24, width=w, height=h,
                           stroke_color=color, stroke_width=3.5,
                           fill_color=color, fill_opacity=0.14).move_to(c)
    lab = T("target", size=24, color=color).next_to(box, DOWN, buff=0.18)
    return VGroup(box, lab)


def make_pulse_stream(x_start, x_end_fn, y, n_pulses=4, speed=2.1, radius=0.11, color=WHITE):
    """WHITE signal pulses gliding along a horizontal fiber from x_start to x_end_fn()."""
    phase = ValueTracker(0.0)
    dots = VGroup()
    for i in range(n_pulses):
        d = Dot(radius=radius, color=color)
        d.set_z_index(4)
        d.layout_ok = True
        dots.add(d)

    def update_pulses(mob, dt):
        phase.increment_value(dt * speed)
        x_end = x_end_fn()
        span = max(0.05, x_end - x_start)
        for i, d in enumerate(mob):
            u = ((phase.get_value() + i * (span / n_pulses)) % span) / span
            x = x_start + u * span
            d.move_to([x, y, 0])
            # Fade gently right at entry and exit so there is no pop
            op = min(1.0, u * 7.0, (1.0 - u) * 7.0)
            d.set_opacity(max(0.0, op) if span > 0.25 else 0.0)

    dots.add_updater(update_pulses)
    # Initialize positions
    update_pulses(dots, 0.0)
    return dots


def make_stopwatch(center, radius=0.52, running=True, speed=1.45, color=GRAY):
    """Plain unnumbered stopwatch icon with sweeping hand."""
    c = np.array(center, dtype=float)
    rim = Circle(radius=radius, stroke_color=color, stroke_width=3.5,
                 fill_color=BG, fill_opacity=0.92).move_to(c)
    stem = Line(c + UP * radius, c + UP * (radius + 0.16), color=color, stroke_width=4)
    cap = Line(c + UP * (radius + 0.16) + LEFT * 0.16,
               c + UP * (radius + 0.16) + RIGHT * 0.16,
               color=color, stroke_width=5).set_cap_style(CapStyleType.ROUND)
    ticks = VGroup()
    for k in range(12):
        ang = PI / 2 - k * TAU / 12
        r0 = radius * (0.76 if k % 3 == 0 else 0.84)
        p0 = c + r0 * np.array([np.cos(ang), np.sin(ang), 0])
        p1 = c + radius * 0.94 * np.array([np.cos(ang), np.sin(ang), 0])
        ticks.add(Line(p0, p1, color=color, stroke_width=2.5 if k % 3 == 0 else 1.5))
    pivot = Dot(c, radius=0.05, color=AMBER)
    angle = ValueTracker(0.0)
    hand = always_redraw(lambda: Line(
        c,
        c + radius * 0.72 * np.array([
            np.cos(PI / 2 - angle.get_value()),
            np.sin(PI / 2 - angle.get_value()),
            0,
        ]),
        color=AMBER, stroke_width=4,
    ).set_cap_style(CapStyleType.ROUND))
    if running:
        def sweep(mob, dt):
            angle.increment_value(dt * speed)
        rim.add_updater(sweep)
    g = VGroup(rim, stem, cap, ticks, hand, pivot)
    g.angle = angle
    g.rim = rim
    return g


def make_cut_mark(x, y, h=0.95, color=AMBER):
    """AMBER diagonal cut slash marking an injury site."""
    ln = Line([x - 0.16, y - h / 2, 0], [x + 0.16, y + h / 2, 0],
              color=color, stroke_width=5.5).set_cap_style(CapStyleType.ROUND)
    ln.set_z_index(5)
    return ln


def make_fragments(x0, x1, y, n=7, width=10, color=CORAL, seed=7):
    """Compute evenly spaced axon fragments across [x0, x1] with slight jitter."""
    rng = np.random.default_rng(seed)
    edges = np.linspace(x0, x1, n + 1)
    frags = VGroup()
    for i in range(n):
        a = edges[i] + rng.uniform(0.05, 0.12)
        b = edges[i + 1] - rng.uniform(0.05, 0.12)
        dy = rng.uniform(-0.08, 0.08)
        seg = Line([a, y + dy, 0], [max(a + 0.12, b), y + dy, 0],
                   color=color, stroke_width=width).set_cap_style(CapStyleType.ROUND)
        frags.add(seg)
    return frags


def make_purple_cells(xs, y, offsets=(0.56, -0.58)):
    """Simple schematic PURPLE surrounding cells along a nerve fiber."""
    cells = VGroup()
    for i, x in enumerate(xs):
        dy = offsets[i % len(offsets)]
        pill = RoundedRectangle(corner_radius=0.22, width=0.82, height=0.40,
                                stroke_color=PURPLE, stroke_width=2.8,
                                fill_color=PURPLE, fill_opacity=0.24)
        nuc = Dot(radius=0.07, color=PURPLE).move_to(pill.get_center())
        c = VGroup(pill, nuc).move_to([x, y + dy, 0])
        cells.add(c)
    return cells


def make_divided_dish(cx=0.3, cy=-0.35, w=9.8, h=3.45, n_ch=3, wall_w=1.25):
    """GRAY microfluidic divided dish with narrow parallel channels in the center wall."""
    left_edge = cx - w / 2
    right_edge = cx + w / 2
    top_edge = cy + h / 2
    bot_edge = cy - h / 2
    wall_l = cx - wall_w / 2
    wall_r = cx + wall_w / 2

    outer = RoundedRectangle(corner_radius=0.24, width=w, height=h,
                             stroke_color=GRAY, stroke_width=4,
                             fill_color=BG, fill_opacity=0.6).move_to([cx, cy, 0])
    ch_ys = np.linspace(cy - h * 0.27, cy + h * 0.27, n_ch)
    ch_h = 0.22
    # Solid wall blocks leaving narrow channels open
    wall_blocks = VGroup()
    y_cursor = bot_edge
    for chy in ch_ys:
        bh = (chy - ch_h / 2) - y_cursor
        if bh > 0.02:
            r = Rectangle(width=wall_w, height=bh, stroke_color=GRAY, stroke_width=2.5,
                          fill_color=GRAY, fill_opacity=0.35)
            r.move_to([cx, y_cursor + bh / 2, 0])
            wall_blocks.add(r)
        y_cursor = chy + ch_h / 2
    top_bh = top_edge - y_cursor
    if top_bh > 0.02:
        r = Rectangle(width=wall_w, height=top_bh, stroke_color=GRAY, stroke_width=2.5,
                      fill_color=GRAY, fill_opacity=0.35)
        r.move_to([cx, y_cursor + top_bh / 2, 0])
        wall_blocks.add(r)

    g = VGroup(outer, wall_blocks)
    g.left_edge = left_edge
    g.right_edge = right_edge
    g.top_edge = top_edge
    g.bot_edge = bot_edge
    g.wall_l = wall_l
    g.wall_r = wall_r
    g.ch_ys = ch_ys
    g.cx = cx
    g.cy = cy
    return g


def make_living_timeline(y=-2.05, x0=-4.6, x1=4.6, compact=False):
    """Horizontal 3-station timeline for living mouse nerve breakdown."""
    bar = Line([x0, y, 0], [x1, y, 0], color=GRAY, stroke_width=4).set_cap_style(CapStyleType.ROUND)
    xs = [x0 + 0.5, (x0 + x1) / 2, x1 - 0.8]
    dot_colors = [AMBER, TEAL, CORAL]
    dots = VGroup(*[
        Dot([x, y, 0], radius=0.11 if not compact else 0.09, color=col)
        for x, col in zip(xs, dot_colors)
    ])
    sz = 22 if compact else 24
    lab_cut = T("cut", size=sz, color=AMBER).next_to(dots[0], DOWN, buff=0.16)
    lab_lat = T("about 36–44 h" if compact else "about 36–44 h:\nlatent phase",
                size=sz, color=TEAL).next_to(dots[1], DOWN, buff=0.16)
    lab_deg = T("Wallerian deg." if compact else "Wallerian\ndegeneration",
                size=sz, color=CORAL).next_to(dots[2], DOWN, buff=0.16)
    labs = VGroup(lab_cut, lab_lat, lab_deg)
    marker_x = ValueTracker(xs[0])
    marker = always_redraw(lambda: Triangle(color=GOLD, fill_color=GOLD, fill_opacity=1.0)
                           .scale(0.14 if not compact else 0.11)
                           .rotate(PI)
                           .move_to([marker_x.get_value(), y + (0.24 if not compact else 0.20), 0]))
    g = VGroup(bar, dots, labs, marker)
    g.xs = xs
    g.marker_x = marker_x
    g.marker = marker
    g.dots = dots
    g.labs = labs
    g.y = y
    return g


def make_four_channel_dish(cx=0.0, cy=-0.72, w=10.6, h=3.70, n_ch=4, wall_w=1.45, wall_offset=-1.05):
    """Large top-down GRAY four-channel divided dish (~75% width, ~50% height).

    Thick GRAY outer walls and a solid vertical GRAY barrier wall just left of center,
    pierced by four wide, clearly visible parallel horizontal channels across the center third.
    """
    left_edge = cx - w / 2
    right_edge = cx + w / 2
    top_edge = cy + h / 2
    bot_edge = cy - h / 2
    wall_cx = cx + wall_offset
    wall_l = wall_cx - wall_w / 2
    wall_r = wall_cx + wall_w / 2

    outer = RoundedRectangle(
        corner_radius=0.26, width=w, height=h,
        stroke_color=GRAY, stroke_width=8.0,
        fill_color="#11151B", fill_opacity=0.88,
    ).move_to([cx, cy, 0])
    outer.layout_ok = True

    # Slightly higher vertical band leaves generous room below bottom fragments for s09 chip
    ch_ys = np.linspace(cy - h * 0.17, cy + h * 0.33, n_ch)
    ch_h = 0.28

    # Deep recessed dark channel tracks bored through the barrier wall
    ch_tracks = VGroup()
    for chy in ch_ys:
        tr = Rectangle(
            width=wall_w + 0.04, height=ch_h,
            stroke_width=0, fill_color="#05070B", fill_opacity=1.0,
        ).move_to([wall_cx, chy, 0])
        tr.layout_ok = True
        ch_tracks.add(tr)

    # Solid barrier wall blocks flush with outer dish walls so they read as one wall with channels
    wall_blocks = VGroup()
    wall_edges = VGroup()
    y_cursor = bot_edge
    for idx, chy in enumerate(ch_ys):
        ch_bot = chy - ch_h / 2
        bh = ch_bot - y_cursor
        if bh > 0.02:
            r = Rectangle(
                width=wall_w, height=bh,
                stroke_width=0,
                fill_color="#6E7786", fill_opacity=0.72,
            ).move_to([wall_cx, y_cursor + bh / 2, 0])
            r.layout_ok = True
            wall_blocks.add(r)
            # Crisp side and channel-facing edges only (no box seam against outer rim)
            wall_edges.add(
                Line([wall_l, y_cursor, 0], [wall_l, ch_bot, 0], color=GRAY, stroke_width=3.2),
                Line([wall_r, y_cursor, 0], [wall_r, ch_bot, 0], color=GRAY, stroke_width=3.2),
                Line([wall_l, ch_bot, 0], [wall_r, ch_bot, 0], color=GRAY, stroke_width=2.8),
            )
        ch_top = chy + ch_h / 2
        wall_edges.add(
            Line([wall_l, ch_top, 0], [wall_r, ch_top, 0], color=GRAY, stroke_width=2.8),
        )
        y_cursor = ch_top
    top_bh = top_edge - y_cursor
    if top_bh > 0.02:
        r = Rectangle(
            width=wall_w, height=top_bh,
            stroke_width=0,
            fill_color="#6E7786", fill_opacity=0.72,
        ).move_to([wall_cx, y_cursor + top_bh / 2, 0])
        r.layout_ok = True
        wall_blocks.add(r)
        wall_edges.add(
            Line([wall_l, y_cursor, 0], [wall_l, top_edge, 0], color=GRAY, stroke_width=3.2),
            Line([wall_r, y_cursor, 0], [wall_r, top_edge, 0], color=GRAY, stroke_width=3.2),
        )
    for ln in wall_edges:
        ln.layout_ok = True

    outer_rim = outer.copy().set_fill(opacity=0)
    outer_rim.layout_ok = True
    g = VGroup(outer, ch_tracks, wall_blocks, wall_edges, outer_rim)
    g.left_edge = left_edge
    g.right_edge = right_edge
    g.top_edge = top_edge
    g.bot_edge = bot_edge
    g.wall_cx = wall_cx
    g.wall_l = wall_l
    g.wall_r = wall_r
    g.ch_ys = ch_ys
    g.ch_h = ch_h
    g.cx = cx
    g.cy = cy
    g.w = w
    g.h = h
    return g


def make_channel_pointer(dish, size=24):
    """Label and arrow pointing cleanly into the bottommost dark open channel gap."""
    ch_lab = T("narrow channels", size=size, color=TEXT, weight=BOLD)
    ch_lab.move_to([dish.wall_cx + 0.35, dish.bot_edge - 0.42, 0])
    # Route arrow up from the right side of the label through the open right chamber
    # straight into the dark bottom channel gap — never through the solid barrier block.
    # Elbow route: up the open right chamber, then a short horizontal leg whose
    # arrowhead ends inside the open slot (on the axon path), not on a gray block.
    ey = dish.ch_ys[0]
    ex = dish.wall_r - 0.22
    cx_ = dish.wall_r + 0.75
    stem = Line([cx_, dish.bot_edge - 0.24, 0], [cx_, ey, 0], color=TEXT, stroke_width=3.5)
    head = Arrow([cx_, ey, 0], [ex, ey, 0], buff=0, color=TEXT, stroke_width=3.5,
                 max_tip_length_to_length_ratio=0.45, max_stroke_width_to_length_ratio=8)
    stem.layout_ok = True
    head.layout_ok = True
    ch_arrow = VGroup(stem, head)
    ch_arrow.layout_ok = True
    return ch_lab, ch_arrow


def make_dish_labels(dish, include_no_cells=True, include_channel_label=True):
    """Consistent phone-readable (size 28+) labels for the four-channel divided dish."""
    left_center_x = (dish.left_edge + dish.wall_l) / 2
    right_center_x = (dish.wall_r + dish.right_edge) / 2
    lab_y = dish.top_edge + 0.30

    lab_cells = T("cell bodies here", size=28, color=TEAL, weight=BOLD)
    lab_cells.move_to([left_center_x + 0.10, lab_y, 0])

    lab_axons = T("bare axons here", size=28, color=TEAL, weight=BOLD)
    lab_axons.move_to([right_center_x + 0.62, lab_y, 0])

    out = VGroup(lab_cells, lab_axons)
    out.lab_cells = lab_cells
    out.lab_axons = lab_axons

    if include_channel_label:
        ch_lab, ch_arrow = make_channel_pointer(dish, size=24)
        out.add(ch_lab, ch_arrow)
        out.ch_lab = ch_lab
        out.ch_arrow = ch_arrow

    if include_no_cells:
        no_cells = T("no surrounding cells", size=24, color=GRAY, weight=BOLD)
        no_cells.move_to([right_center_x + 0.45, dish.bot_edge - 0.42, 0])
        out.add(no_cells)
        out.no_cells = no_cells

    return out


def make_dish_neurons(dish, cut_x=2.25, cut=False, fragmented=False, frag_seed=10, soma_r=0.30):
    """Build four TEAL cell bodies in left third and bare TEAL axons through all four channels."""
    soma_x = dish.left_edge + 1.45
    somas = VGroup()
    ax_left = VGroup()
    ax_right = VGroup()
    frags = VGroup()

    for i, cy in enumerate(dish.ch_ys):
        s = make_soma([soma_x, cy, 0], radius=soma_r, color=TEAL, dendrite_scale=0.32)
        somas.add(s)
        if cut:
            al = Line([soma_x + soma_r * 0.96, cy, 0], [cut_x - 0.28, cy, 0],
                      color=TEAL, stroke_width=8.0).set_cap_style(CapStyleType.ROUND)
            ar = Line([cut_x + 0.34, cy, 0], [dish.right_edge - 0.38, cy, 0],
                      color=TEAL, stroke_width=8.0).set_cap_style(CapStyleType.ROUND)
            f = make_fragments(cut_x + 0.40, dish.right_edge - 0.38, cy,
                               n=4, width=9.5, color=CORAL, seed=frag_seed + i)
        else:
            al = Line([soma_x + soma_r * 0.96, cy, 0], [dish.right_edge - 0.38, cy, 0],
                      color=TEAL, stroke_width=8.0).set_cap_style(CapStyleType.ROUND)
            ar = VGroup()
            f = VGroup()
        ax_left.add(al)
        ax_right.add(ar)
        frags.add(f)

    res = VGroup(somas, ax_left)
    if cut:
        res.add(frags if fragmented else ax_right)
    res.somas = somas
    res.ax_left = ax_left
    res.ax_right = ax_right
    res.frags = frags
    res.soma_x = soma_x
    return res


def make_micrograph_panel(center, width, height, n_fibers=5, fragmented=False,
                          seed=106, border_color=GRAY, border_width=3.5, n_grain=130, n_bg=3):
    """Code-drawn dark fluorescence micrograph in a rounded rectangle.

    Deep charcoal-black field with subtle sensor grain, faint out-of-focus background
    strands, and crisp horizontal glowing focal-plane axons running edge to edge.
    """
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    x0 = c[0] - width / 2 + 0.14
    x1 = c[0] + width / 2 - 0.14
    y0 = c[1] - height / 2 + 0.14
    y1 = c[1] + height / 2 - 0.14

    bg = RoundedRectangle(
        corner_radius=0.22, width=width, height=height,
        stroke_color=border_color, stroke_width=border_width,
        fill_color="#090C11", fill_opacity=1.0,
    ).move_to(c)
    bg.layout_ok = True

    # Subtle sensor grain
    grain = VGroup()
    for _ in range(n_grain):
        gx = rng.uniform(x0, x1)
        gy = rng.uniform(y0, y1)
        col = TEAL if rng.random() < 0.45 else GRAY
        d = Dot([gx, gy, 0], radius=rng.uniform(0.011, 0.025), color=col,
                fill_opacity=rng.uniform(0.05, 0.18))
        d.layout_ok = True
        grain.add(d)

    # Faint blurry out-of-focus background strands
    bg_strands = VGroup()
    for _ in range(n_bg):
        by = rng.uniform(y0 + 0.28, y1 - 0.28)
        tilt = rng.uniform(-0.26, 0.26)
        amp = rng.uniform(0.06, 0.16)
        ph = rng.uniform(0, TAU)
        xs = np.linspace(x0, x1, 28)
        ys = np.clip(by + tilt * (xs - c[0]) / max(1.0, width * 0.5) + amp * np.sin(0.9 * (xs - c[0]) + ph),
                     y0 + 0.10, y1 - 0.10)
        pts = np.column_stack([xs, ys, np.zeros_like(xs)])
        s_line = VMobject(stroke_color=TEAL, stroke_width=rng.uniform(9, 14),
                          stroke_opacity=rng.uniform(0.07, 0.12))
        s_line.set_points_smoothly(pts)
        s_line.set_cap_style(CapStyleType.ROUND)
        s_line.layout_ok = True
        bg_strands.add(s_line)

    # Focal-plane horizontal glowing axons
    span_y = (y1 - y0) * 0.68
    dy_list = np.linspace(-span_y / 2, span_y / 2, n_fibers)
    whole_groups = []
    frag_groups = []
    for dy in dy_list:
        amp = rng.uniform(0.02, 0.055)
        freq = rng.uniform(0.85, 1.55)
        ph = rng.uniform(0, TAU)
        core_w = rng.uniform(3.4, 5.2)
        core_op = rng.uniform(0.68, 0.98)

        xs = np.linspace(x0, x1, 44)
        ys = c[1] + dy + amp * np.sin(freq * (xs - c[0]) + ph)
        pts = np.column_stack([xs, ys, np.zeros_like(xs)])

        glow = VMobject(stroke_color=TEAL, stroke_width=core_w * 2.9,
                        stroke_opacity=core_op * 0.24)
        glow.set_points_smoothly(pts)
        glow.set_cap_style(CapStyleType.ROUND)
        glow.layout_ok = True

        core = VMobject(stroke_color=TEAL, stroke_width=core_w,
                        stroke_opacity=core_op)
        core.set_points_smoothly(pts)
        core.set_cap_style(CapStyleType.ROUND)
        core.layout_ok = True

        whole_groups.append(VGroup(glow, core))

        # Fragmented state: irregular rounded CORAL glowing beads separated by uneven dark gaps
        fg = VGroup()
        xc = x0 + rng.uniform(0.05, 0.18)
        while xc < x1 - 0.12:
            bead_w = rng.uniform(0.11, 0.30)
            gap_w = rng.uniform(0.14, 0.36)
            xm = xc + bead_w * 0.5
            if xm > x1 - 0.10:
                break
            ym = c[1] + dy + amp * np.sin(freq * (xm - c[0]) + ph)
            slope = amp * freq * np.cos(freq * (xm - c[0]) + ph)
            ang = np.arctan(slope)
            f_op = rng.uniform(0.74, 0.99)

            if rng.random() < 0.30:
                rd = rng.uniform(0.048, 0.075)
                halo = Dot([xm, ym, 0], radius=rd * 1.95, color=CORAL, fill_opacity=f_op * 0.24)
                bead = Dot([xm, ym, 0], radius=rd, color=CORAL, fill_opacity=f_op)
            else:
                oh = rng.uniform(0.075, 0.115)
                ow = max(oh * 1.35, bead_w * rng.uniform(0.9, 1.15))
                halo = Ellipse(width=ow * 1.55, height=oh * 1.95, stroke_width=0,
                               fill_color=CORAL, fill_opacity=f_op * 0.24).rotate(ang).move_to([xm, ym, 0])
                bead = Ellipse(width=ow, height=oh, stroke_width=0,
                               fill_color=CORAL, fill_opacity=f_op).rotate(ang).move_to([xm, ym, 0])
            halo.layout_ok = True
            bead.layout_ok = True
            fg.add(halo, bead)
            xc += bead_w + gap_w
        frag_groups.append(fg)

    active_fibers = VGroup(*(frag_groups if fragmented else whole_groups))
    panel = VGroup(bg, grain, bg_strands, active_fibers)
    panel.bg = bg
    panel.grain = grain
    panel.bg_strands = bg_strands
    panel.active_fibers = active_fibers
    panel.whole_groups = whole_groups
    panel.frag_groups = frag_groups
    return panel


def make_readout_timeline(y=-2.05, x0=-5.2, x1=5.2):
    """Full-width slim timeline for s06_col_readout with size-28 two-line station labels."""
    bar = Line([x0, y, 0], [x1, y, 0], color=GRAY, stroke_width=5).set_cap_style(CapStyleType.ROUND)
    xs = [x0 + 0.55, (x0 + x1) / 2, x1 - 0.85]
    dot_colors = [AMBER, TEAL, CORAL]
    dots = VGroup(*[Dot([x, y, 0], radius=0.12, color=col) for x, col in zip(xs, dot_colors)])

    lab_cut = T("cut", size=28, color=AMBER, weight=BOLD).next_to(dots[0], DOWN, buff=0.18)
    lab_lat = T("36-44 h\nlatent phase", size=28, color=TEAL, weight=BOLD).next_to(dots[1], DOWN, buff=0.18)
    lab_deg = T("Wallerian\ndegeneration", size=28, color=CORAL, weight=BOLD).next_to(dots[2], DOWN, buff=0.18)
    labs = VGroup(lab_cut, lab_lat, lab_deg)

    marker_x = ValueTracker(xs[0])
    marker = always_redraw(lambda: VGroup(
        Circle(radius=0.16, stroke_color=AMBER, stroke_width=3.2, fill_color=BG, fill_opacity=0.95),
        Line([0, 0, 0], [0, 0.10, 0], color=AMBER, stroke_width=2.6),
        Line([0, 0, 0], [0.07, -0.02, 0], color=AMBER, stroke_width=2.6),
    ).move_to([marker_x.get_value(), y + 0.34, 0]))
    marker.layout_ok = True

    g = VGroup(bar, dots, labs, marker)
    g.bar = bar
    g.xs = xs
    g.dots = dots
    g.labs = labs
    g.marker_x = marker_x
    g.marker = marker
    g.y = y
    return g


PREDICT_CARD = {"y": 1.94, "size": 24, "left": -0.95, "max_w": 4.35}
MOUSE_TAG_POS = (-3.65, 1.98, 0)


def make_predict_question_card():
    """High-contrast GOLD-bordered question card clearly separated from the living-nerve timeline."""
    q = question_card("Need surrounding cells to break down?", color=GOLD, **PREDICT_CARD)
    box = RoundedRectangle(
        corner_radius=0.14,
        width=q.width + 0.34,
        height=q.height + 0.24,
        stroke_color=GOLD, stroke_width=2.4,
        fill_color="#1A160B", fill_opacity=0.92,
    ).move_to(q.get_center())
    card = VGroup(box, q)
    card.box = box
    card.q = q
    return card


def build_predict_state():
    """Build the exact large four-channel divided-dish predict state shared by s07, s08, and s09."""
    badge = level_badge(2)
    tag = scope_tag("schematic")

    # Compact timeline tucked neatly at top right of badge
    tl = make_living_timeline(y=3.04, x0=-1.6, x1=5.6, compact=True)
    tl.marker_x.set_value(tl.xs[1])
    tl_tag = T("living nerve", size=22, color=GRAY).next_to(tl.dots[0], UP, buff=0.22).align_to([tl.xs[0] - 0.2, 0, 0], LEFT)

    dish = make_four_channel_dish(cx=0.0, cy=-0.78, w=10.6, h=3.62, n_ch=4, wall_w=1.45, wall_offset=-1.05)
    dish_labels = make_dish_labels(dish, include_no_cells=True, include_channel_label=True)
    mouse_tag = T("mouse sensory neurons", size=22, color=TEAL, weight=BOLD)
    mouse_tag.move_to(MOUSE_TAG_POS)

    cut_x = 2.25
    neurons = make_dish_neurons(dish, cut_x=cut_x, cut=True, fragmented=True, frag_seed=10, soma_r=0.28)
    cut_mark = make_cut_mark(cut_x, dish.cy, h=dish.h - 0.45, color=AMBER)

    sw = make_stopwatch([dish.left_edge + 0.25, dish.bot_edge - 0.42, 0], radius=0.26, running=False, color=GRAY)
    sw.angle.set_value(TAU * 0.35)
    t_lab = T("24 h\n(one experiment)", size=22, color=GOLD, weight=BOLD).next_to(sw, RIGHT, buff=0.10)

    g = VGroup(tag, tl, tl_tag, mouse_tag, dish, dish_labels, neurons, cut_mark, sw, t_lab)
    g.badge = badge
    g.tl = tl
    g.tl_tag = tl_tag
    g.mouse_tag = mouse_tag
    g.dish = dish
    g.dish_labels = dish_labels
    g.neurons = neurons
    g.frags = neurons.frags
    g.cut_mark = cut_mark
    g.sw = sw
    g.t_lab = t_lab
    g.cut_x = cut_x
    return g


# =============================================================================
# s00_g7_hook
# =============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        tag = scope_tag("schematic")
        y = 0.0
        soma_c = [-4.6, y, 0]
        target_c = [4.9, y, 0]

        soma = make_soma(soma_c, radius=0.82, color=TEAL)
        target = make_target(target_c, w=1.45, h=2.2, color=GRAY)

        gap_x = ValueTracker(0.0)  # 0 = intact, 0.55 = broken
        cut_center = 0.2

        ax_left = Line([-3.82, y, 0], [4.18, y, 0], color=TEAL, stroke_width=13).set_cap_style(CapStyleType.ROUND)
        axon_label = T("axon", size=34, color=TEAL, weight=BOLD).next_to(ax_left, UP, buff=0.42).shift(LEFT * 1.6)
        cell_label = T("nerve cell", size=28, color=TEAL).next_to(soma, DOWN, buff=0.32)

        x_end_fn = lambda: (4.10 if gap_x.get_value() < 0.05 else cut_center - gap_x.get_value() - 0.14)
        pulses = make_pulse_stream(-3.75, x_end_fn, y, n_pulses=5, speed=2.6, radius=0.13, color=WHITE)

        self.add(tag, soma, ax_left, target, pulses, axon_label, cell_label)
        self.wait(0.1)

        # On "When it breaks", open an AMBER gap near center
        self.at("when it breaks")
        left_seg = Line([-3.82, y, 0], [cut_center - 0.55, y, 0], color=TEAL, stroke_width=13).set_cap_style(CapStyleType.ROUND)
        right_seg = Line([cut_center + 0.55, y, 0], [4.18, y, 0], color=TEAL, stroke_width=13).set_cap_style(CapStyleType.ROUND)
        cut_mark = make_cut_mark(cut_center, y, h=1.25, color=AMBER)
        gap_edges = VGroup(
            Line([cut_center - 0.55, y - 0.22, 0], [cut_center - 0.55, y + 0.22, 0], color=AMBER, stroke_width=4),
            Line([cut_center + 0.55, y - 0.22, 0], [cut_center + 0.55, y + 0.22, 0], color=AMBER, stroke_width=4),
        )
        gap_x.set_value(0.55)
        self.play(
            ReplacementTransform(ax_left, VGroup(left_seg, right_seg)),
            FadeIn(cut_mark, scale=0.8),
            FadeIn(gap_edges),
            run_time=0.55,
        )

        # On "how can scientists watch what follows", pop a '?' chip above the gap
        self.at("how can scientists watch what follows")
        q_chip = chip("?", color=AMBER, size=44, pad=0.26, fill_opacity=0.22).move_to([cut_center, y + 1.45, 0])
        self.play(FadeIn(q_chip, scale=0.75), run_time=0.4)

        self.finish()


# =============================================================================
# s01_title
# =============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Axotomy and Nerve Injury, From Snipped Cable to Controls"


# =============================================================================
# s02_g7_analogy
# =============================================================================
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        y = -0.35
        cut_x = 0.2

        soma = make_soma([-4.6, y, 0], radius=0.74, color=TEAL)
        target = make_target([4.95, y, 0], w=1.35, h=2.0, color=GRAY)
        axon = Line([-3.90, y, 0], [4.28, y, 0], color=TEAL, stroke_width=12).set_cap_style(CapStyleType.ROUND)
        is_cut = ValueTracker(0.0)
        x_end_fn = lambda: (4.18 if is_cut.get_value() < 0.5 else cut_x - 0.65)
        pulses = make_pulse_stream(-3.80, x_end_fn, y, n_pulses=4, speed=2.2, radius=0.12, color=WHITE)

        self.add(badge, tag, soma, axon, target, pulses)

        # On "cutting an axon": AMBER cut slices the fiber, label "axotomy"
        self.at("cutting an axon")
        left_seg = Line([-3.90, y, 0], [cut_x - 0.55, y, 0], color=TEAL, stroke_width=12).set_cap_style(CapStyleType.ROUND)
        right_seg = Line([cut_x + 0.55, y, 0], [4.28, y, 0], color=TEAL, stroke_width=12).set_cap_style(CapStyleType.ROUND)
        cut_mark = make_cut_mark(cut_x, y, h=1.15, color=AMBER)
        axo_lab = T("axotomy", size=32, color=AMBER, weight=BOLD).move_to([cut_x, y - 1.15, 0])
        is_cut.set_value(1.0)
        self.play(
            ReplacementTransform(axon, VGroup(left_seg, right_seg)),
            FadeIn(cut_mark),
            FadeIn(axo_lab, shift=UP * 0.12),
            run_time=0.6,
        )

        # On "snipping a cable": brief plain GRAY cable outline overlays fiber at cut, then fades
        self.at("snipping a cable")
        cable_l = RoundedRectangle(corner_radius=0.12, width=2.2, height=0.52,
                                   stroke_color=GRAY, stroke_width=3.5, fill_opacity=0).move_to([cut_x - 1.65, y, 0])
        cable_r = RoundedRectangle(corner_radius=0.12, width=2.2, height=0.52,
                                   stroke_color=GRAY, stroke_width=3.5, fill_opacity=0).move_to([cut_x + 1.65, y, 0])
        cable = VGroup(cable_l, cable_r)
        self.play(FadeIn(cable), run_time=0.45)

        # On "starting a stopwatch": stopwatch icon appears above gap and starts sweeping
        self.at("starting a stopwatch")
        sw = make_stopwatch([cut_x, y + 1.55, 0], radius=0.56, running=True, speed=1.9, color=GRAY)
        self.play(FadeIn(sw, scale=0.8), FadeOut(cable), run_time=0.55)

        # On "looks whole for a while": keep detached piece smooth TEAL while stopwatch sweeps
        self.at("looks whole for a while")
        whole_lab = T("looks whole", size=28, color=TEAL).move_to([2.45, y + 0.72, 0])
        self.play(FadeIn(whole_lab, shift=UP * 0.1), run_time=0.45)

        # On "then breaks apart": detached piece turns CORAL and separates into fragments
        self.at("then breaks apart")
        frags = make_fragments(cut_x + 0.55, 4.25, y, n=6, width=12, color=CORAL, seed=7)
        frag_lab = T("breaks apart", size=28, color=CORAL).move_to([2.45, y + 0.72, 0])
        self.play(
            ReplacementTransform(right_seg, frags),
            swap(whole_lab, frag_lab, run_time=0.6),
            run_time=0.75,
        )

        # On "may grow back": attached left tip extends short GREEN segment labeled "may grow"
        self.at("may grow back")
        grow_tip = Line([cut_x - 0.55, y, 0], [cut_x - 0.18, y, 0],
                        color=GREEN, stroke_width=12).set_cap_style(CapStyleType.ROUND)
        grow_lab = T("may grow", size=28, color=GREEN, weight=BOLD).move_to([-1.1, y + 0.78, 0])
        self.play(Create(grow_tip), FadeIn(grow_lab, shift=UP * 0.1), run_time=0.65)

        self.finish()


# =============================================================================
# s03_hs_injury_types
# =============================================================================
class S03HsInjuryTypes(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")

        # Side-by-side two-panel comparison across the frame
        panel_y = -0.45
        panel_w = 5.95
        panel_h = 3.85
        lx = -3.25
        rx = 3.25

        # Left panel: intact horizontal TEAL axon first so frame is never empty during hop
        left_frame = RoundedRectangle(
            corner_radius=0.22, width=panel_w, height=panel_h,
            stroke_color=GRAY, stroke_width=2.5, stroke_opacity=0.45,
            fill_color="#0D1117", fill_opacity=0.72,
        ).move_to([lx, panel_y, 0])
        left_frame.layout_ok = True

        l_soma = make_soma([lx - 2.32, panel_y, 0], radius=0.34, color=TEAL, dendrite_scale=0.38)
        l_ax_intact = Line([lx - 1.98, panel_y, 0], [lx + 2.52, panel_y, 0],
                           color=TEAL, stroke_width=11).set_cap_style(CapStyleType.ROUND)
        is_cut = ValueTracker(0.0)
        l_pulses = make_pulse_stream(
            lx - 1.92,
            lambda: (lx + 2.40 if is_cut.get_value() < 0.5 else lx - 0.58),
            panel_y, n_pulses=3, speed=2.0, radius=0.09, color=WHITE,
        )

        self.add(badge, tag, left_frame, l_soma, l_ax_intact, l_pulses)

        # TASK.md cue: Hex hops Grade 7 -> High school on "researchers match the"
        self.at("researchers match the")
        hop_badge(self, badge, 0, 1)

        # On "clean cut": sever horizontal TEAL axon near middle with AMBER slash & wide gap
        self.at("clean cut")
        l_seg_a = Line([lx - 1.98, panel_y, 0], [lx - 0.45, panel_y, 0],
                       color=TEAL, stroke_width=11).set_cap_style(CapStyleType.ROUND)
        l_seg_b = Line([lx + 0.65, panel_y, 0], [lx + 2.52, panel_y, 0],
                       color=TEAL, stroke_width=11).set_cap_style(CapStyleType.ROUND)
        l_cut_mark = make_cut_mark(lx + 0.10, panel_y, h=1.35, color=AMBER)
        l_title = T("clean cut", size=34, color=AMBER, weight=BOLD).next_to(left_frame, UP, buff=0.22)
        l_q = T("Q: severed piece?", size=28, color=TEXT, weight=BOLD).next_to(left_frame, DOWN, buff=0.24)
        is_cut.set_value(1.0)
        self.play(
            ReplacementTransform(l_ax_intact, VGroup(l_seg_a, l_seg_b)),
            FadeIn(l_cut_mark, scale=0.85),
            FadeIn(l_title, shift=UP * 0.1),
            FadeIn(l_q, shift=UP * 0.08),
            run_time=0.6,
        )

        # On "crush": left panel stays visible; right half draws GRAY sheath tube enclosing TEAL axons
        self.at("crush")
        right_frame = RoundedRectangle(
            corner_radius=0.22, width=panel_w, height=panel_h,
            stroke_color=GRAY, stroke_width=2.5, stroke_opacity=0.45,
            fill_color="#0D1117", fill_opacity=0.72,
        ).move_to([rx, panel_y, 0])
        right_frame.layout_ok = True

        r_title = T("crush", size=34, color=AMBER, weight=BOLD).next_to(right_frame, UP, buff=0.22)
        r_q = T("Q: regrowth?", size=28, color=TEXT, weight=BOLD).next_to(right_frame, DOWN, buff=0.24)

        tube = RoundedRectangle(
            corner_radius=0.28, width=5.15, height=1.55,
            stroke_color=GRAY, stroke_width=4.5,
            fill_color=GRAY, fill_opacity=0.14,
        ).move_to([rx, panel_y, 0])
        dys = (-0.42, 0.0, 0.42)
        r_ax_l = VGroup(*[
            Line([rx - 2.38, panel_y + dy, 0], [rx - 0.42, panel_y + dy, 0],
                 color=TEAL, stroke_width=7).set_cap_style(CapStyleType.ROUND)
            for dy in dys
        ])
        r_ax_r = VGroup(*[
            Line([rx + 0.56, panel_y + dy, 0], [rx + 2.38, panel_y + dy, 0],
                 color=TEAL, stroke_width=7).set_cap_style(CapStyleType.ROUND)
            for dy in dys
        ])
        clamp_top = Rectangle(
            width=0.72, height=0.48, stroke_color=AMBER, stroke_width=3,
            fill_color=AMBER, fill_opacity=0.42,
        ).move_to([rx + 0.06, panel_y + 1.32, 0])
        clamp_bot = Rectangle(
            width=0.72, height=0.48, stroke_color=AMBER, stroke_width=3,
            fill_color=AMBER, fill_opacity=0.42,
        ).move_to([rx + 0.06, panel_y - 1.32, 0])

        self.play(
            FadeIn(VGroup(right_frame, tube, r_ax_l, r_ax_r, clamp_top, clamp_bot, r_title, r_q)),
            run_time=0.55,
        )
        # Clamp pinches in, breaking TEAL axons inside while GRAY tube stays continuous
        self.play(
            clamp_top.animate.move_to([rx + 0.06, panel_y + 0.88, 0]),
            clamp_bot.animate.move_to([rx + 0.06, panel_y - 0.88, 0]),
            run_time=0.45,
        )
        r_frags = VGroup(*[
            make_fragments(rx + 0.58, rx + 2.35, panel_y + dy, n=3, width=7, color=CORAL, seed=20 + i)
            for i, dy in enumerate(dys)
        ])
        green_tip = Line([rx - 0.42, panel_y, 0], [rx + 0.24, panel_y, 0],
                         color=GREEN, stroke_width=8).set_cap_style(CapStyleType.ROUND)
        may_grow_lab = T("may grow", size=28, color=GREEN, weight=BOLD).move_to([rx - 0.65, panel_y - 1.42, 0])
        self.play(
            ReplacementTransform(r_ax_r, r_frags),
            Create(green_tip),
            FadeIn(may_grow_lab, shift=UP * 0.08),
            run_time=0.65,
        )

        right_panel_all = VGroup(right_frame, tube, r_ax_l, r_frags, clamp_top, clamp_bot,
                                 green_tip, may_grow_lab, r_title, r_q)

        # On "here we follow the clean cut": dim right panel to 25%, highlight left with TEAL outline + chip
        self.at("here we follow the clean cut")
        hl_outline = RoundedRectangle(
            corner_radius=0.22, width=panel_w, height=panel_h,
            stroke_color=TEAL, stroke_width=5.5, fill_opacity=0,
        ).move_to([lx, panel_y, 0])
        hl_outline.layout_ok = True
        followed_chip = chip("followed next", color=TEAL, size=28, pad=0.18, fill_opacity=0.24)
        followed_chip.move_to([lx, panel_y + 1.38, 0])
        self.play(
            right_panel_all.animate.set_opacity(0.25),
            Create(hl_outline),
            FadeIn(followed_chip, scale=0.88),
            run_time=0.6,
        )

        self.finish()


# =============================================================================
# s04_hs_setting
# =============================================================================
class S04HsSetting(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Initial view ("living animal"): horizontal bundle of TEAL axons + PURPLE cells inside faint GRAY outline
        ny = -0.35
        nerve_bg = RoundedRectangle(
            corner_radius=0.45, width=9.6, height=2.65,
            stroke_color=GRAY, stroke_width=3.5, stroke_opacity=0.65,
            fill_color=GRAY, fill_opacity=0.10,
        ).move_to([0.0, ny, 0])
        nerve_bg.layout_ok = True

        n_axons = VGroup(*[
            Line([-4.35, ny + dy, 0], [4.35, ny + dy, 0],
                 color=TEAL, stroke_width=8.5).set_cap_style(CapStyleType.ROUND)
            for dy in (-0.52, 0.0, 0.52)
        ])
        p_cells = VGroup(
            make_purple_cells([-3.0, -1.0, 1.0, 3.0], ny, offsets=(0.88, -0.88)),
            make_purple_cells([-2.0, 0.0, 2.0], ny, offsets=(-0.26, 0.26)),
        )
        living_title = T("living nerve", size=34, color=TEXT, weight=BOLD).next_to(nerve_bg, UP, buff=0.28)
        living_sub = T("axons + surrounding cells", size=28, color=PURPLE, weight=BOLD).next_to(nerve_bg, DOWN, buff=0.28)

        living_all = VGroup(nerve_bg, n_axons, p_cells, living_title, living_sub)
        self.add(badge, tag, living_all)

        # On "or in a divided dish": cross-fade cleanly to large top-down 4-channel divided dish
        self.at("or in a divided dish")
        dish = make_four_channel_dish(cx=0.0, cy=-0.68, w=10.6, h=4.05, n_ch=4, wall_w=1.45, wall_offset=-1.05)
        ch_lab, ch_arrow = make_channel_pointer(dish, size=26)
        self.play(
            FadeOut(living_all),
            FadeIn(dish),
            FadeIn(VGroup(ch_lab, ch_arrow)),
            run_time=0.7,
        )

        # On "bare axons grow into a second chamber": 4 TEAL cell bodies left, zero PURPLE cells, bare TEAL axons thread through all 4 channels
        self.at("bare axons grow into a second chamber")
        cut_x = 2.25
        soma_x = dish.left_edge + 1.45
        soma_r = 0.30
        somas = VGroup(*[
            make_soma([soma_x, cy, 0], radius=soma_r, color=TEAL, dendrite_scale=0.32)
            for cy in dish.ch_ys
        ])
        axons_full = VGroup(*[
            Line([soma_x + soma_r * 0.96, cy, 0], [dish.right_edge - 0.38, cy, 0],
                 color=TEAL, stroke_width=8.0).set_cap_style(CapStyleType.ROUND)
            for cy in dish.ch_ys
        ])
        labels = make_dish_labels(dish, include_no_cells=True, include_channel_label=False)
        self.play(
            FadeIn(somas),
            FadeIn(labels.lab_cells, shift=UP * 0.08),
            run_time=0.45,
        )
        self.play(
            Create(axons_full),
            FadeIn(labels.lab_axons, shift=UP * 0.08),
            FadeIn(labels.no_cells, shift=UP * 0.08),
            run_time=1.1,
        )

        # On "cut them away from surrounding cells": sharp AMBER vertical cut slices across all 4 bare axons
        self.at("cut them away from surrounding cells")
        cut_mark = make_cut_mark(cut_x, dish.cy, h=dish.h - 0.45, color=AMBER)
        cut_l = VGroup(*[
            Line([soma_x + soma_r * 0.96, cy, 0], [cut_x - 0.28, cy, 0],
                 color=TEAL, stroke_width=8.0).set_cap_style(CapStyleType.ROUND)
            for cy in dish.ch_ys
        ])
        cut_r = VGroup(*[
            Line([cut_x + 0.34, cy, 0], [dish.right_edge - 0.38, cy, 0],
                 color=TEAL, stroke_width=8.0).set_cap_style(CapStyleType.ROUND)
            for cy in dish.ch_ys
        ])
        self.play(
            ReplacementTransform(axons_full, VGroup(cut_l, cut_r)),
            FadeIn(cut_mark, scale=0.9),
            run_time=0.55,
        )

        self.finish()


# =============================================================================
# s06_col_readout
# =============================================================================
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Main rounded-rectangle fluorescence micrograph (left + center two-thirds)
        main_panel = make_micrograph_panel(
            center=(-2.05, 0.24, 0.0), width=7.95, height=2.56,
            n_fibers=5, fragmented=False, seed=106, border_color=GRAY, border_width=3.5,
        )
        main_label = T("living mouse nerve (cut end)", size=28, color=TEAL, weight=BOLD)
        main_label.move_to([main_panel.bg.get_center()[0] + 0.65, main_panel.bg.get_top()[1] + 0.28, 0])

        # Slim full-width horizontal timeline below both micrographs (clear of 'stays smooth' and 'schematic')
        tl = make_readout_timeline(y=-2.16, x0=-5.15, x1=4.85)
        tl_prog = always_redraw(lambda: Line(
            [tl.xs[0], tl.y, 0],
            [max(tl.xs[0] + 0.01, tl.marker_x.get_value()), tl.y, 0],
            color=TEAL, stroke_width=6.5,
        ).set_cap_style(CapStyleType.ROUND))
        tl_prog.layout_ok = True

        self.add(badge, tag, main_panel, main_label, tl, tl_prog)

        # Hex hops High school -> College on the scene's first spoken words
        self.at("under a microscope")
        hop_badge(self, badge, 1, 2)

        # On "stay smooth for about": marker glides to "36-44 h latent phase" while all 5 glowing fibers stay smooth
        self.at("stay smooth for about")
        self.play(tl.marker_x.animate.set_value(tl.xs[1]), run_time=3.2, rate_func=linear)

        # On "break into fragments": marker reaches "Wallerian degeneration" and axons break into irregular CORAL beads
        self.at("break into fragments")
        order = [2, 0, 4, 1, 3]
        break_anims = [
            ReplacementTransform(main_panel.whole_groups[i], main_panel.frag_groups[i], run_time=0.5)
            for i in order
        ]
        self.play(
            tl.marker_x.animate.set_value(tl.xs[2]),
            LaggedStart(*break_anims, lag_ratio=0.12, run_time=1.45),
            run_time=1.6,
        )

        # On "an uncut nerve stays smooth": matching smaller micrograph inset slides into right third
        self.at("an uncut nerve stays smooth")
        inset_panel = make_micrograph_panel(
            center=(4.25, 0.24, 0.0), width=3.95, height=2.56,
            n_fibers=3, fragmented=False, seed=206, border_color=TEAL, border_width=3.2,
            n_grain=75, n_bg=2,
        )
        inset_top = T("uncut control", size=28, color=TEAL, weight=BOLD)
        inset_top.move_to([inset_panel.bg.get_center()[0], inset_panel.bg.get_top()[1] + 0.28, 0])
        inset_bot = T("stays smooth", size=26, color=GREEN, weight=BOLD)
        inset_bot.move_to([inset_panel.bg.get_center()[0], inset_panel.bg.get_bottom()[1] - 0.28, 0])
        inset_group = VGroup(inset_panel, inset_top, inset_bot)
        self.play(FadeIn(inset_group, shift=LEFT * 0.45), run_time=0.7)

        self.finish()


# =============================================================================
# s07_col_predict
# =============================================================================
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        # Compact timeline tucked neatly at top right of badge
        tl = make_living_timeline(y=3.04, x0=-1.6, x1=5.6, compact=True)
        tl.marker_x.set_value(tl.xs[1])
        tl_tag = T("living nerve", size=22, color=GRAY).next_to(tl.dots[0], UP, buff=0.22).align_to([tl.xs[0] - 0.2, 0, 0], LEFT)

        dish = make_four_channel_dish(cx=0.0, cy=-0.78, w=10.6, h=3.62, n_ch=4, wall_w=1.45, wall_offset=-1.05)
        dish_labels = make_dish_labels(dish, include_no_cells=True, include_channel_label=True)
        mouse_tag = T("mouse sensory neurons", size=22, color=TEAL, weight=BOLD)
        mouse_tag.move_to(MOUSE_TAG_POS)

        cut_x = 2.25
        soma_x = dish.left_edge + 1.45
        soma_r = 0.28
        somas = VGroup(*[
            make_soma([soma_x, cy, 0], radius=soma_r, color=TEAL, dendrite_scale=0.32)
            for cy in dish.ch_ys
        ])
        ax_left = VGroup(*[
            Line([soma_x + soma_r * 0.96, cy, 0], [cut_x - 0.28, cy, 0],
                 color=TEAL, stroke_width=8.0).set_cap_style(CapStyleType.ROUND)
            for cy in dish.ch_ys
        ])
        ax_right = VGroup(*[
            Line([cut_x + 0.34, cy, 0], [dish.right_edge - 0.38, cy, 0],
                 color=TEAL, stroke_width=8.0).set_cap_style(CapStyleType.ROUND)
            for cy in dish.ch_ys
        ])
        ax_bridge = VGroup(*[
            Line([cut_x - 0.28, cy, 0], [cut_x + 0.34, cy, 0],
                 color=TEAL, stroke_width=8.0).set_cap_style(CapStyleType.ROUND)
            for cy in dish.ch_ys
        ])

        self.add(badge, tag, tl, tl_tag, mouse_tag, dish, dish_labels, somas, ax_left, ax_bridge, ax_right)

        # On "cut mouse sensory": AMBER vertical cut slices across all four bare axons
        self.at("cut mouse sensory")
        cut_mark = make_cut_mark(cut_x, dish.cy, h=dish.h - 0.45, color=AMBER)
        self.play(FadeOut(ax_bridge), FadeIn(cut_mark, scale=0.9), run_time=0.55)

        # On "24 hours": stopwatch marker labeled "24 h (one experiment)" appears & right pieces turn CORAL and fragment
        self.at("24 hours")
        sw = make_stopwatch([dish.left_edge + 0.25, dish.bot_edge - 0.42, 0], radius=0.26, running=False, color=GRAY)
        sw.angle.set_value(TAU * 0.35)
        t_lab = T("24 h\n(one experiment)", size=22, color=GOLD, weight=BOLD).next_to(sw, RIGHT, buff=0.10)
        frags = VGroup(*[
            make_fragments(cut_x + 0.40, dish.right_edge - 0.38, cy,
                           n=4, width=9.5, color=CORAL, seed=10 + i)
            for i, cy in enumerate(dish.ch_ys)
        ])
        self.play(
            ReplacementTransform(ax_right, frags),
            FadeIn(sw),
            FadeIn(t_lab, shift=UP * 0.08),
            run_time=0.75,
        )

        # On "need surrounding cells": crisp GOLD-bordered question card clearly separated from timeline
        self.at("need surrounding cells")
        q_card = make_predict_question_card()
        self.play(FadeIn(q_card, shift=UP * 0.08), run_time=0.35)

        self.finish()


# =============================================================================
# s08_pause
# =============================================================================
class S08Pause(PredictPause):
    QUESTION = "Need surrounding cells to break down?"
    CARD = PREDICT_CARD
    RING_AT = (6.05, -2.05, 0)
    SECONDS = 4.5

    def backdrop(self):
        # No level badge on the predict pause (per TASK.md)
        state = build_predict_state()
        q_card = make_predict_question_card()
        return VGroup(state, q_card.box)


# =============================================================================
# s09_col_answer
# =============================================================================
class S09ColAnswer(SpokenScene):
    def construct(self):
        state = build_predict_state()
        q_card = make_predict_question_card()
        self.add(state.badge, state, q_card)

        # On "no not here": crisp chip "not needed here" directly beside the question card
        self.at("no not here")
        ans_chip = chip("not needed here", color=GOLD, size=22, pad=0.14, fill_opacity=0.22)
        ans_chip.next_to(q_card, RIGHT, buff=0.24)
        self.play(FadeIn(ans_chip, scale=0.88), run_time=0.45)

        # On "without support or immune": highlight empty right chamber & pulse CORAL fragments
        self.at("without support or immune")
        right_w = state.dish.right_edge - state.dish.wall_r - 0.16
        right_cx = (state.dish.wall_r + state.dish.right_edge) / 2
        hl_box = RoundedRectangle(
            corner_radius=0.14, width=right_w, height=state.dish.h - 0.24,
            stroke_color=TEXT, stroke_width=3.5,
            fill_color=TEAL, fill_opacity=0.07,
        ).move_to([right_cx, state.dish.cy, 0])
        hl_box.layout_ok = True
        self.play(
            FadeIn(hl_box),
            state.dish_labels.no_cells.animate.set_color(TEXT),
            run_time=0.5,
        )
        for f in state.frags:
            for seg in f:
                pulse(seg, base=9.5, amp=2.8, speed=4.0)

        # On "breakdown can run within": generously padded 2-line chip cleanly inside right chamber
        self.at("breakdown can run within")
        in_txt = T("breakdown\nwithin the axon", size=22, color=CORAL)
        in_box = RoundedRectangle(
            corner_radius=0.14,
            width=in_txt.width + 0.34,
            height=in_txt.height + 0.26,
            stroke_color=CORAL, stroke_width=2.6,
            fill_color="#1D1213", fill_opacity=0.94,
        ).move_to([3.84, -1.97, 0])
        in_txt.move_to(in_box.get_center())
        in_chip = VGroup(in_box, in_txt)
        self.play(FadeIn(in_chip, shift=UP * 0.08), run_time=0.45)

        # On "timing depends on the setup": fade out old elements FIRST, then fade in shared axis (no crossfade pileup)
        self.at("timing depends on the setup")
        axis_y = 2.68
        ax_x0 = -1.75
        ax_x1 = 5.45
        span = ax_x1 - ax_x0
        # Same scale: 0 = cut, 24 h = 24/42 of span, 36-44 h = 36/44..44/44 of span
        x_cut = ax_x0
        x_24 = ax_x0 + span * (24.0 / 42.0)
        x_36 = ax_x0 + span * (36.0 / 44.0)
        x_44 = ax_x1

        shared_bar = Line([ax_x0, axis_y, 0], [ax_x1, axis_y, 0],
                          color=GRAY, stroke_width=5.5).set_cap_style(CapStyleType.ROUND)
        d_cut = Dot([x_cut, axis_y, 0], radius=0.11, color=TEXT)
        d_24 = Dot([x_24, axis_y, 0], radius=0.13, color=AMBER)
        band_living = Line([x_36, axis_y, 0], [x_44, axis_y, 0],
                           color=TEAL, stroke_width=13).set_cap_style(CapStyleType.ROUND)

        lbl_cut = T("cut", size=26, color=TEXT, weight=BOLD).next_to(d_cut, DOWN, buff=0.16)
        lbl_dish = T("dish: by 24 h", size=26, color=AMBER, weight=BOLD).next_to(d_24, UP, buff=0.16)
        lbl_living = T("living nerve: 36-44 h", size=26, color=TEAL, weight=BOLD)
        lbl_living.move_to([(x_36 + x_44) / 2 - 0.65, axis_y - 0.42, 0])

        shared_axis = VGroup(shared_bar, d_cut, d_24, band_living, lbl_cut, lbl_dish, lbl_living)
        self.play(
            FadeOut(VGroup(q_card, ans_chip, state.dish_labels.no_cells, in_chip, state.tl, state.tl_tag, state.mouse_tag, hl_box)),
            run_time=0.35,
        )
        self.play(
            FadeIn(shared_axis),
            run_time=0.45,
        )

        self.finish()


# =============================================================================
# s10_grad_controls
# =============================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        pw = 3.92
        ph = 3.25
        py = -0.25
        xs = [-4.22, 0.0, 4.22]

        # Left third: cut nerve (reference positive breakdown, CORAL beads/gaps)
        p_cut = make_micrograph_panel(
            center=(xs[0], py, 0.0), width=pw, height=ph,
            n_fibers=4, fragmented=True, seed=301, border_color=CORAL, border_width=3.2,
            n_grain=80, n_bg=2,
        )
        lab_cut = T("cut nerve", size=30, color=CORAL, weight=BOLD).next_to(p_cut.bg, UP, buff=0.24)

        # Center third: sham expected (no cut mark, smooth continuous TEAL fibers + 'intact' chip)
        p_exp = make_micrograph_panel(
            center=(xs[1], py, 0.0), width=pw, height=ph,
            n_fibers=4, fragmented=False, seed=302, border_color=TEAL, border_width=3.2,
            n_grain=80, n_bg=2,
        )
        lab_exp = T("sham: expected", size=30, color=TEAL, weight=BOLD).next_to(p_exp.bg, UP, buff=0.24)
        chip_intact = chip("intact", color=GREEN, size=28, pad=0.16, fill_opacity=0.22)
        chip_intact.next_to(p_exp.bg, DOWN, buff=0.28)

        # Right third: sham failed (starts dimmed at 15% opacity via BG veil to preserve micrograph strand opacity)
        p_fail = make_micrograph_panel(
            center=(xs[2], py, 0.0), width=pw, height=ph,
            n_fibers=4, fragmented=True, seed=303, border_color=AMBER, border_width=4.5,
            n_grain=80, n_bg=2,
        )
        lab_fail = T("sham: failed", size=30, color=AMBER, weight=BOLD).next_to(p_fail.bg, UP, buff=0.24)
        lab_dmg = T("surgical damage?", size=28, color=AMBER, weight=BOLD).next_to(p_fail.bg, DOWN, buff=0.30)
        fail_veil = Rectangle(
            width=pw + 0.35, height=ph + 1.55,
            stroke_width=0, fill_color=BG, fill_opacity=0.85,
        ).move_to([xs[2], py, 0])
        fail_veil.set_z_index(8)
        fail_veil.layout_ok = True

        self.add(badge, tag, p_cut, lab_cut, p_exp, lab_exp, chip_intact, p_fail, lab_fail, lab_dmg, fail_veil)

        # TASK.md cue: Hex hops College -> Graduate on "what could fool"
        self.at("what could fool")
        hop_badge(self, badge, 2, 3)

        # On "if it breaks apart": lift veil to brighten right panel to 100% with AMBER warning border
        self.at("if it breaks apart")
        self.play(fail_veil.animate.set_fill(opacity=0.0), run_time=0.65)
        self.remove(fail_veil)

        self.finish()


# =============================================================================
# s13_close
# =============================================================================
class S13Close(SpokenScene):
    def construct(self):
        tag = scope_tag("schematic")

        # Full HopLadder at frame left (here=3, Graduate)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.80,
            y_bottom=-2.45,
            spacing=1.32,
            text_w=5.8,
            hex_h=0.68,
            level_size=22,
            title_size=22,
        )

        # Right side: carried cut fiber with sweeping stopwatch, CORAL fragments, GREEN tip
        y = 0.0
        cut_x = 3.70
        soma = make_soma([1.75, y, 0], radius=0.44, color=TEAL)
        ax_l = Line([2.18, y, 0], [cut_x - 0.34, y, 0], color=TEAL, stroke_width=9).set_cap_style(CapStyleType.ROUND)
        green_tip = Line([cut_x - 0.34, y, 0], [cut_x - 0.12, y, 0], color=GREEN, stroke_width=9).set_cap_style(CapStyleType.ROUND)
        cut_mark = make_cut_mark(cut_x, y, h=0.92, color=AMBER)
        frags = make_fragments(cut_x + 0.36, 6.18, y, n=5, width=9, color=CORAL, seed=77)
        sw = make_stopwatch([cut_x, y + 1.38, 0], radius=0.46, running=True, speed=1.9, color=GRAY)
        grow_lab = T("may grow", size=24, color=GREEN, weight=BOLD).move_to([2.95, y - 0.68, 0])
        pulses = make_pulse_stream(2.22, lambda: cut_x - 0.42, y, n_pulses=3, speed=1.9, radius=0.09, color=WHITE)

        self.add(tag, lad, soma, ax_l, green_tip, cut_mark, frags, sw, grow_lab, pulses)

        # TASK.md cues for rung fills (single-word cues, first occurrence in scene)
        self.at("a")
        self.play(FadeIn(lad.fill(0, "Snip a fiber, watch both ends")), run_time=0.4)

        self.at("nerve")
        self.play(FadeIn(lad.fill(1, "Match the injury to the question")), run_time=0.4)

        self.at("starts")
        self.play(FadeIn(lad.fill(2, "Read breakdown over time")), run_time=0.4)

        self.at("clock")
        self.play(FadeIn(lad.fill(3, "Controls test alternative explanations")), run_time=0.45)

        self.finish()


# =============================================================================
# s14_end
# =============================================================================
class S14End(EndCard):
    LINE = "A controlled nerve injury starts the clock, so scientists can watch what follows."
