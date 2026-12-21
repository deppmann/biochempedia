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


def build_predict_state():
    """Build the exact divided-dish predict state shared by s07_col_predict, s08_pause, and s09_col_answer."""
    badge = level_badge(2)
    tag = scope_tag("schematic")

    # Compact timeline tucked at top right of badge
    tl = make_living_timeline(y=2.68, x0=-2.6, x1=5.4, compact=True)
    tl.marker_x.set_value(tl.xs[1])
    tl_tag = T("living nerve", size=22, color=GRAY).next_to(tl.dots[0], UP, buff=0.26).align_to([tl.xs[0] - 0.3, 0, 0], LEFT)

    dish = make_divided_dish(cx=0.0, cy=0.02, w=10.4, h=2.65, n_ch=3, wall_w=1.2)
    dish_tag = T("mouse sensory neurons", size=24, color=TEAL).next_to(dish, UP, buff=0.16).align_to(dish, LEFT)
    no_cells_tag = T("no surrounding cells", size=22, color=GRAY).next_to(dish, UP, buff=0.16).align_to(dish, RIGHT)

    somas = VGroup()
    ax_left = VGroup()
    frags = VGroup()
    cut_x = 1.75
    for i, cy in enumerate(dish.ch_ys):
        s = make_soma([dish.left_edge + 1.15, cy, 0], radius=0.28, color=TEAL, dendrite_scale=0.36)
        somas.add(s)
        ax = Line([dish.left_edge + 1.43, cy, 0], [cut_x - 0.16, cy, 0],
                  color=TEAL, stroke_width=6.5).set_cap_style(CapStyleType.ROUND)
        ax_left.add(ax)
        f = make_fragments(cut_x + 0.22, dish.right_edge - 0.35, cy, n=4, width=6.5, color=CORAL, seed=10 + i)
        frags.add(f)

    cut_mark = make_cut_mark(cut_x, dish.cy, h=2.25, color=AMBER)
    sw = make_stopwatch([cut_x, dish.bot_edge - 0.48, 0], radius=0.30, running=False, color=GRAY)
    sw.angle.set_value(TAU * 0.35)
    t_lab = T("24 h (one experiment)", size=22, color=GOLD).next_to(sw, RIGHT, buff=0.16)

    g = VGroup(tag, tl, tl_tag, dish, dish_tag, no_cells_tag, somas, ax_left, cut_mark, frags, sw, t_lab)
    g.badge = badge
    g.tl = tl
    g.dish = dish
    g.no_cells_tag = no_cells_tag
    g.frags = frags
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

        # Build clean cut right at t=0 so the frame is never empty during Hex's hop
        y = -0.35
        cut_x = 0.0
        cut_soma = make_soma([-4.6, y, 0], radius=0.66, color=TEAL)
        cut_l = Line([-3.96, y, 0], [cut_x - 0.55, y, 0], color=TEAL, stroke_width=12).set_cap_style(CapStyleType.ROUND)
        cut_r = Line([cut_x + 0.55, y, 0], [4.6, y, 0], color=TEAL, stroke_width=12).set_cap_style(CapStyleType.ROUND)
        cut_mark = make_cut_mark(cut_x, y, h=1.25, color=AMBER)
        cut_lab = T("cut", size=38, color=AMBER, weight=BOLD).move_to([0.0, y + 1.35, 0])
        cut_pulses = make_pulse_stream(-3.88, lambda: cut_x - 0.65, y, n_pulses=4, speed=2.2, radius=0.11, color=WHITE)
        cut_group = VGroup(cut_soma, cut_l, cut_r, cut_mark, cut_pulses)

        self.add(badge, tag, cut_group)

        # TASK.md cue: Hex hops from Grade 7 to High school on "researchers match the"
        self.at("researchers match the")
        hop_badge(self, badge, 0, 1)

        # --- Comparison 1: Clean cut label ---
        self.at("clean cut")
        self.play(FadeIn(cut_lab, shift=UP * 0.1), run_time=0.45)

        # --- Comparison 2: Severe crush ---
        self.at("severe crush")
        cut_pulses.clear_updaters()
        tube_w, tube_h = 8.4, 1.45
        tube = RoundedRectangle(corner_radius=0.28, width=tube_w, height=tube_h,
                                stroke_color=GRAY, stroke_width=4,
                                fill_color=GRAY, fill_opacity=0.12).move_to([0.2, y, 0])
        crush_ax_l = VGroup(*[
            Line([-3.85, y + dy, 0], [-0.45, y + dy, 0], color=TEAL, stroke_width=7).set_cap_style(CapStyleType.ROUND)
            for dy in (-0.34, 0.0, 0.34)
        ])
        crush_ax_r = VGroup(*[
            Line([0.85, y + dy, 0], [4.25, y + dy, 0], color=TEAL, stroke_width=7).set_cap_style(CapStyleType.ROUND)
            for dy in (-0.34, 0.0, 0.34)
        ])
        clamp_top = Rectangle(width=0.95, height=0.55, stroke_color=AMBER, stroke_width=3,
                              fill_color=AMBER, fill_opacity=0.35).move_to([0.2, y + 1.25, 0])
        clamp_bot = Rectangle(width=0.95, height=0.55, stroke_color=AMBER, stroke_width=3,
                              fill_color=AMBER, fill_opacity=0.35).move_to([0.2, y - 1.25, 0])
        crush_lab = T("crush", size=38, color=AMBER, weight=BOLD).move_to([0.2, y + 2.05, 0])
        crush_soma = make_soma([-4.6, y, 0], radius=0.66, color=TEAL)
        self.play(
            FadeOut(cut_group),
            FadeOut(cut_lab),
            FadeIn(VGroup(crush_soma, tube, crush_ax_l, crush_ax_r, clamp_top, clamp_bot, crush_lab)),
            run_time=0.55,
        )

        # Clamp pinches in and breaks axons inside while GRAY tube stays continuous
        self.play(
            clamp_top.animate.move_to([0.2, y + 0.78, 0]),
            clamp_bot.animate.move_to([0.2, y - 0.78, 0]),
            run_time=0.45,
        )
        green_tip = Line([-0.45, y, 0], [0.28, y, 0], color=GREEN, stroke_width=7.5).set_cap_style(CapStyleType.ROUND)
        may_grow_lab = T("may grow", size=28, color=GREEN, weight=BOLD).move_to([1.5, y - 1.35, 0])
        crush_frags = VGroup(*[
            make_fragments(0.85, 4.2, y + dy, n=5, width=7, color=CORAL, seed=20 + i)
            for i, dy in enumerate((-0.34, 0.0, 0.34))
        ])
        self.play(
            ReplacementTransform(crush_ax_r, crush_frags),
            Create(green_tip),
            FadeIn(may_grow_lab, shift=UP * 0.1),
            run_time=0.65,
        )
        crush_all = VGroup(crush_soma, tube, crush_ax_l, crush_frags, clamp_top, clamp_bot,
                           green_tip, may_grow_lab, crush_lab)

        # --- Comparison 3: Spared nerve injury ---
        self.at("spared nerve injury")
        # Trunk at left splitting into 3 GRAY branches holding separate TEAL axons
        trunk_box = RoundedRectangle(corner_radius=0.2, width=3.4, height=1.25,
                                     stroke_color=GRAY, stroke_width=3.5,
                                     fill_color=GRAY, fill_opacity=0.12).move_to([-3.2, -0.35, 0])
        branch_ys = [1.05, -0.35, -1.75]
        branches_bg = VGroup()
        trunk_axons = VGroup()
        branch_axons_l = VGroup()
        branch_axons_r = VGroup()
        for i, by in enumerate(branch_ys):
            # Angled connector inside trunk -> branch
            p_start = np.array([-4.7, -0.35 + (1 - i) * 0.28, 0])
            p_fork = np.array([-1.6, -0.35 + (1 - i) * 0.28, 0])
            p_mid = np.array([0.0, by, 0])
            p_end = np.array([4.6, by, 0])
            sheath = VMobject(stroke_color=GRAY, stroke_width=24, stroke_opacity=0.25)
            sheath.set_points_as_corners([p_fork, p_mid, p_end])
            sheath.set_cap_style(CapStyleType.ROUND)
            branches_bg.add(sheath)
            # Separate TEAL axon
            ta = VMobject(stroke_color=TEAL, stroke_width=8)
            ta.set_points_as_corners([p_start, p_fork, p_mid, [1.2, by, 0]])
            ta.set_cap_style(CapStyleType.ROUND)
            trunk_axons.add(ta)
            ba_r = Line([1.8, by, 0], [4.55, by, 0], color=TEAL, stroke_width=8).set_cap_style(CapStyleType.ROUND)
            ba_l = Line([1.2, by, 0], [1.8, by, 0], color=TEAL, stroke_width=8).set_cap_style(CapStyleType.ROUND)
            branch_axons_l.add(ba_l)
            branch_axons_r.add(ba_r)

        sni_lab = T("spared nerve injury", size=32, color=TEXT, weight=BOLD).move_to([1.6, 2.35, 0])
        self.play(
            FadeOut(crush_all),
            FadeIn(VGroup(trunk_box, branches_bg, trunk_axons, branch_axons_l, branch_axons_r, sni_lab)),
            run_time=0.6,
        )

        # On "cuts two of three": AMBER cuts sever top 2 branches; bottom branch stays spared with WHITE pulses
        self.at("cuts two of three")
        cut1 = make_cut_mark(1.5, branch_ys[0], h=0.85, color=AMBER)
        cut2 = make_cut_mark(1.5, branch_ys[1], h=0.85, color=AMBER)
        f0 = make_fragments(1.9, 4.55, branch_ys[0], n=5, width=8, color=CORAL, seed=31)
        f1 = make_fragments(1.9, 4.55, branch_ys[1], n=5, width=8, color=CORAL, seed=32)
        spared_lab = T("spared branch", size=28, color=TEAL, weight=BOLD).move_to([2.85, branch_ys[2] - 0.62, 0])
        spared_pulses = make_pulse_stream(0.05, lambda: 4.45, branch_ys[2], n_pulses=4, speed=2.4, radius=0.10, color=WHITE)
        self.play(
            FadeOut(branch_axons_l[0]), FadeOut(branch_axons_l[1]),
            ReplacementTransform(branch_axons_r[0], f0),
            ReplacementTransform(branch_axons_r[1], f1),
            FadeIn(cut1), FadeIn(cut2),
            FadeIn(spared_lab, shift=UP * 0.08),
            FadeIn(spared_pulses),
            run_time=0.65,
        )

        self.finish()


# =============================================================================
# s04_hs_setting
# =============================================================================
class S04HsSetting(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        y = -0.35
        cut_x = 0.25

        soma = make_soma([-4.6, y, 0], radius=0.66, color=TEAL)
        ax_l = Line([-3.96, y, 0], [cut_x - 0.45, y, 0], color=TEAL, stroke_width=11).set_cap_style(CapStyleType.ROUND)
        ax_r = Line([cut_x + 0.45, y, 0], [4.55, y, 0], color=TEAL, stroke_width=11).set_cap_style(CapStyleType.ROUND)
        cut_mark = make_cut_mark(cut_x, y, h=1.15, color=AMBER)
        pulses = make_pulse_stream(-3.88, lambda: cut_x - 0.55, y, n_pulses=4, speed=2.1, radius=0.11, color=WHITE)

        living_group = VGroup(soma, ax_l, ax_r, cut_mark, pulses)
        self.add(badge, tag, living_group)

        # On "surrounding cells": PURPLE cells appear along the cut TEAL fiber
        self.at("surrounding cells")
        p_cells = make_purple_cells([-2.8, -1.35, 1.55, 3.05], y)
        p_lab = T("surrounding cells", size=28, color=PURPLE, weight=BOLD).move_to([1.2, y + 1.28, 0])
        self.play(FadeIn(p_cells, shift=UP * 0.08), FadeIn(p_lab), run_time=0.6)

        # On "living animals": label "living nerve"
        self.at("living animals")
        living_lab = T("living nerve", size=34, color=TEXT, weight=BOLD).move_to([1.2, 2.25, 0])
        self.play(FadeIn(living_lab, shift=UP * 0.1), run_time=0.45)

        # On "divided dish": transform into GRAY divided dish with narrow channels
        self.at("divided dish")
        pulses.clear_updaters()
        dish = make_divided_dish(cx=0.0, cy=-0.45, w=10.2, h=3.45, n_ch=3, wall_w=1.35)
        dish_lab = T("divided dish", size=34, color=GRAY, weight=BOLD).move_to([1.2, 2.25, 0])
        d_somas = VGroup(*[
            make_soma([dish.left_edge + 1.15, cy, 0], radius=0.28, color=TEAL, dendrite_scale=0.36)
            for cy in dish.ch_ys
        ])
        self.play(
            FadeOut(VGroup(soma, ax_l, ax_r, cut_mark, pulses, p_cells, p_lab)),
            swap(living_lab, dish_lab, run_time=0.5),
            FadeIn(dish),
            FadeIn(d_somas),
            run_time=0.65,
        )

        # On "narrow channels": bare TEAL axons thread through channels into empty right chamber
        self.at("narrow channels")
        d_axons = VGroup(*[
            Line([dish.left_edge + 1.35, cy, 0], [dish.right_edge - 0.35, cy, 0],
                 color=TEAL, stroke_width=6.5).set_cap_style(CapStyleType.ROUND)
            for cy in dish.ch_ys
        ])
        is_cut = ValueTracker(0.0)
        cut_x_dish = 2.25
        dish_pulses = VGroup(*[
            make_pulse_stream(dish.left_edge + 1.40,
                              lambda: (dish.right_edge - 0.45 if is_cut.get_value() < 0.5 else cut_x_dish - 0.25),
                              cy, n_pulses=3, speed=1.9, radius=0.08, color=WHITE)
            for cy in dish.ch_ys
        ])
        ch_lab = T("bare axons", size=26, color=TEAL).move_to([3.70, dish.top_edge + 0.28, 0])
        self.play(Create(d_axons), FadeIn(ch_lab), run_time=0.9)
        self.add(dish_pulses)

        # On "cut them away": AMBER cut slices axons in the right chamber
        self.at("cut them away")
        dish_cut = make_cut_mark(cut_x_dish, dish.cy, h=2.40, color=AMBER)
        cut_r_segs = VGroup(*[
            Line([cut_x_dish + 0.26, cy, 0], [dish.right_edge - 0.35, cy, 0],
                 color=TEAL, stroke_width=6.5).set_cap_style(CapStyleType.ROUND)
            for cy in dish.ch_ys
        ])
        cut_l_segs = VGroup(*[
            Line([dish.left_edge + 1.35, cy, 0], [cut_x_dish - 0.20, cy, 0],
                 color=TEAL, stroke_width=6.5).set_cap_style(CapStyleType.ROUND)
            for cy in dish.ch_ys
        ])
        is_cut.set_value(1.0)
        self.play(
            ReplacementTransform(d_axons, VGroup(cut_l_segs, cut_r_segs)),
            FadeIn(dish_cut),
            run_time=0.55,
        )

        self.finish()


# =============================================================================
# s05_hs_uses
# =============================================================================
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        row_y = -0.15
        xs = [-4.1, 0.0, 4.1]

        # 1. Regeneration biologist: culture dish with growing GREEN fiber
        self.at("regeneration biologists")
        d1 = Circle(radius=0.82, stroke_color=GRAY, stroke_width=4,
                    fill_color=GRAY, fill_opacity=0.10).move_to([xs[0], row_y, 0])
        soma1 = make_soma([xs[0] - 0.26, row_y, 0], radius=0.17, color=TEAL, dendrite_scale=0.22)
        fiber_len = ValueTracker(0.12)
        g_fiber = always_redraw(lambda: Line(
            [xs[0] - 0.09, row_y, 0],
            [xs[0] - 0.09 + fiber_len.get_value(), row_y, 0],
            color=GREEN, stroke_width=6.5,
        ).set_cap_style(CapStyleType.ROUND))
        lab1 = T("regeneration\nbiologist", size=28, color=GREEN, weight=BOLD).next_to(d1, DOWN, buff=0.35)
        self.play(FadeIn(VGroup(d1, soma1, lab1), shift=UP * 0.12), run_time=0.45)
        self.add(g_fiber)
        self.play(fiber_len.animate.set_value(0.68), run_time=1.0)

        # 2. Pain researcher: single GRAY calibrated filament flexing slightly
        self.at("pain researchers")
        handle = RoundedRectangle(corner_radius=0.06, width=0.22, height=0.88,
                                  stroke_color=GRAY, stroke_width=2.5,
                                  fill_color=GRAY, fill_opacity=0.55).move_to([xs[1] - 0.48, row_y + 0.35, 0])
        base_pad = Line([xs[1] - 0.2, row_y - 0.62, 0], [xs[1] + 0.72, row_y - 0.62, 0],
                        color=GRAY, stroke_width=4)
        bend = ValueTracker(0.0)
        filament = always_redraw(lambda: CubicBezier(
            np.array([xs[1] - 0.37, row_y + 0.18, 0]),
            np.array([xs[1] + 0.05, row_y + 0.18 - bend.get_value() * 0.35, 0]),
            np.array([xs[1] + 0.18, row_y - 0.25, 0]),
            np.array([xs[1] + 0.26, row_y - 0.60, 0]),
            color=WHITE, stroke_width=4.5,
        ))
        lab2 = T("pain\nresearcher", size=28, color=TEXT, weight=BOLD).next_to(base_pad, DOWN, buff=0.56)
        self.play(FadeIn(VGroup(handle, base_pad, lab2), shift=UP * 0.12), run_time=0.45)
        self.add(filament)
        self.play(bend.animate.set_value(1.0), rate_func=there_and_back, run_time=0.9)

        # 3. Developmental biologist: microscope slide with one TEAL cell and axon
        self.at("developmental biologists")
        slide = RoundedRectangle(corner_radius=0.08, width=2.15, height=1.05,
                                 stroke_color=GRAY, stroke_width=3.5,
                                 fill_color=GRAY, fill_opacity=0.10).move_to([xs[2], row_y, 0])
        soma3 = make_soma([xs[2] - 0.52, row_y, 0], radius=0.18, color=TEAL, dendrite_scale=0.26)
        ax_len = ValueTracker(0.15)
        dev_ax = always_redraw(lambda: Line(
            [xs[2] - 0.34, row_y, 0],
            [xs[2] - 0.34 + ax_len.get_value(), row_y, 0],
            color=TEAL, stroke_width=6,
        ).set_cap_style(CapStyleType.ROUND))
        lab3 = T("developmental\nbiologist", size=28, color=TEAL, weight=BOLD).next_to(slide, DOWN, buff=0.62)
        self.play(FadeIn(VGroup(slide, soma3, lab3), shift=UP * 0.12), run_time=0.45)
        self.add(dev_ax)
        self.play(ax_len.animate.set_value(1.18), run_time=1.0)

        self.finish()


# =============================================================================
# s06_col_readout
# =============================================================================
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("illustration")

        # Large GRAY microscope-lens circle (>55% of frame height = 4.44 / 8.0)
        lens_c = np.array([-0.15, 0.78, 0.0])
        r_outer = 2.22
        r_inner = 2.08
        lens_bg = Circle(radius=r_outer, stroke_width=0,
                         fill_color="#07090D", fill_opacity=1.0).move_to(lens_c)
        lens = Circle(radius=r_outer, stroke_color=GRAY, stroke_width=7,
                      fill_opacity=0).move_to(lens_c)
        inner_ring = Circle(radius=r_inner, stroke_color=GRAY, stroke_width=1.8,
                            stroke_opacity=0.65, fill_opacity=0).move_to(lens_c)
        nerve_tag = T("living mouse nerve", size=24, color=TEAL).next_to(lens, UP, buff=0.14)

        # Faint fluorescence-micrograph speckle inside the circular viewport
        rng = np.random.default_rng(106)
        speckle = VGroup()
        for _ in range(160):
            ang = rng.uniform(0, TAU)
            rad = (r_inner - 0.10) * np.sqrt(rng.uniform(0, 1))
            pt = lens_c + np.array([rad * np.cos(ang), rad * np.sin(ang), 0.0])
            col = TEAL if rng.random() < 0.55 else GRAY
            d = Dot(pt, radius=rng.uniform(0.012, 0.028), color=col,
                    fill_opacity=rng.uniform(0.06, 0.20))
            d.layout_ok = True
            speckle.add(d)

        # 14 roughly parallel, slightly wavy, thin TEAL glowing axons of uneven brightness/thickness
        n_axons = 14
        dy_list = np.linspace(-1.58, 1.58, n_axons) + rng.uniform(-0.04, 0.04, n_axons)
        dy_list = np.clip(dy_list, -1.62, 1.62)

        axon_whole_groups = []
        axon_frag_groups = []
        for dy in dy_list:
            half_chord = np.sqrt(max(0.16, (r_inner - 0.10) ** 2 - dy ** 2))
            x0 = lens_c[0] - half_chord
            x1 = lens_c[0] + half_chord
            amp = rng.uniform(0.03, 0.085)
            freq = rng.uniform(1.1, 2.2)
            phase = rng.uniform(0, TAU)
            core_w = rng.uniform(2.2, 4.6)
            core_op = rng.uniform(0.55, 0.96)

            xs = np.linspace(x0, x1, 44)
            ys = lens_c[1] + dy + amp * np.sin(freq * (xs - lens_c[0]) + phase)
            pts = np.column_stack([xs, ys, np.zeros_like(xs)])

            glow = VMobject(stroke_color=TEAL, stroke_width=core_w * 2.8,
                            stroke_opacity=core_op * 0.22)
            glow.set_points_smoothly(pts)
            glow.set_cap_style(CapStyleType.ROUND)
            glow.layout_ok = True

            core = VMobject(stroke_color=TEAL, stroke_width=core_w,
                            stroke_opacity=core_op)
            core.set_points_smoothly(pts)
            core.set_cap_style(CapStyleType.ROUND)
            core.layout_ok = True

            whole_g = VGroup(glow, core)
            axon_whole_groups.append(whole_g)

            # Corresponding fragmented row of CORAL ovoids and dots with dark gaps
            frag_g = VGroup()
            xc = x0 + rng.uniform(0.04, 0.14)
            while xc < x1 - 0.08:
                seg_w = rng.uniform(0.09, 0.26)
                gap_w = rng.uniform(0.10, 0.28)
                xm = xc + seg_w * 0.5
                if xm > x1 - 0.06:
                    break
                ym = lens_c[1] + dy + amp * np.sin(freq * (xm - lens_c[0]) + phase)
                slope = amp * freq * np.cos(freq * (xm - lens_c[0]) + phase)
                ang = np.arctan(slope)
                f_op = rng.uniform(0.68, 0.98)

                if rng.random() < 0.26:
                    rd = rng.uniform(0.032, 0.055)
                    fg_halo = Dot([xm, ym, 0], radius=rd * 1.9, color=CORAL,
                                  fill_opacity=f_op * 0.20)
                    fg_core = Dot([xm, ym, 0], radius=rd, color=CORAL,
                                  fill_opacity=f_op)
                else:
                    oh = rng.uniform(0.055, 0.095)
                    ow = max(oh * 1.45, seg_w * rng.uniform(0.85, 1.15))
                    fg_halo = Ellipse(width=ow * 1.55, height=oh * 1.9,
                                      stroke_width=0, fill_color=CORAL,
                                      fill_opacity=f_op * 0.20).rotate(ang).move_to([xm, ym, 0])
                    fg_core = Ellipse(width=ow, height=oh,
                                      stroke_width=0, fill_color=CORAL,
                                      fill_opacity=f_op).rotate(ang).move_to([xm, ym, 0])
                fg_halo.layout_ok = True
                fg_core.layout_ok = True
                frag_g.add(fg_halo, fg_core)
                xc += seg_w + gap_w
            axon_frag_groups.append(frag_g)

        micrograph = VGroup(speckle, *axon_whole_groups)

        # Small state labels next to the lens (each shown only while its state is shown)
        state_pos = np.array([lens_c[0] + r_outer + 0.34, lens_c[1], 0.0])
        whole_state = T("smooth:\nstill whole", size=26, color=TEAL, weight=BOLD)
        whole_state.move_to(state_pos, aligned_edge=LEFT)
        frag_state = T("beads and gaps:\nbroken down", size=26, color=CORAL, weight=BOLD)
        frag_state.move_to(state_pos, aligned_edge=LEFT)

        sw = make_stopwatch([-4.15, 0.22, 0], radius=0.60, running=True, speed=2.0, color=GRAY)
        tl = make_living_timeline(y=-2.0, x0=-4.6, x1=4.6, compact=False)
        tl_prog = always_redraw(lambda: Line(
            [tl.xs[0], tl.y, 0],
            [max(tl.xs[0] + 0.01, tl.marker_x.get_value()), tl.y, 0],
            color=TEAL, stroke_width=6.5,
        ).set_cap_style(CapStyleType.ROUND))

        self.add(badge, tag, lens_bg, micrograph, lens, inner_ring,
                 nerve_tag, whole_state, sw, tl, tl_prog)

        # TASK.md cue: Hex hops High school -> College on "to read the"
        self.at("to read the")
        hop_badge(self, badge, 1, 2)

        # On "cut": AMBER mark appears on left edge of lens and timeline marker sits at station 0
        self.at("cut")
        cut_mark = make_cut_mark(lens_c[0] - r_outer - 0.28, lens_c[1], h=1.25, color=AMBER)
        self.play(FadeIn(cut_mark), tl.marker_x.animate.set_value(tl.xs[0]), run_time=0.45)

        # On "living mouse nerve": slide stopwatch marker slowly along timeline to 36-44 h station
        self.at("living mouse nerve")
        self.play(tl.marker_x.animate.set_value(tl.xs[1]), run_time=4.2, rate_func=linear)

        # On "latent phase": highlight the latent phase dot
        self.at("latent phase")
        lat_ring = Circle(radius=0.22, stroke_color=TEAL, stroke_width=3.5).move_to(tl.dots[1].get_center())
        self.play(FadeIn(lat_ring, scale=1.4), run_time=0.4)

        # On "rapidly break apart": axons bead & fragment asynchronously into CORAL ovoids/dots
        self.at("rapidly break apart")
        order = rng.permutation(n_axons)
        break_anims = [
            ReplacementTransform(axon_whole_groups[i], axon_frag_groups[i], run_time=0.45)
            for i in order
        ]
        self.play(
            tl.marker_x.animate.set_value(tl.xs[2]),
            FadeOut(lat_ring, run_time=0.35),
            Succession(
                FadeOut(whole_state, run_time=0.28),
                FadeIn(frag_state, run_time=0.38),
            ),
            LaggedStart(*break_anims, lag_ratio=0.10, run_time=1.95),
            run_time=2.2,
        )

        self.finish()


# =============================================================================
# s07_col_predict
# =============================================================================
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        # Compact timeline tucked at top
        tl = make_living_timeline(y=2.68, x0=-2.6, x1=5.4, compact=True)
        tl.marker_x.set_value(tl.xs[1])
        tl_tag = T("living nerve", size=22, color=GRAY).next_to(tl.dots[0], UP, buff=0.26).align_to([tl.xs[0] - 0.3, 0, 0], LEFT)

        dish = make_divided_dish(cx=0.0, cy=0.02, w=10.4, h=2.65, n_ch=3, wall_w=1.2)
        dish_tag = T("mouse sensory neurons", size=24, color=TEAL).next_to(dish, UP, buff=0.16).align_to(dish, LEFT)
        no_cells_tag = T("no surrounding cells", size=22, color=GRAY).next_to(dish, UP, buff=0.16).align_to(dish, RIGHT)

        somas = VGroup(*[
            make_soma([dish.left_edge + 1.15, cy, 0], radius=0.28, color=TEAL, dendrite_scale=0.36)
            for cy in dish.ch_ys
        ])
        cut_x = 1.75
        ax_left = VGroup(*[
            Line([dish.left_edge + 1.43, cy, 0], [cut_x - 0.16, cy, 0],
                 color=TEAL, stroke_width=6.5).set_cap_style(CapStyleType.ROUND)
            for cy in dish.ch_ys
        ])
        ax_right = VGroup(*[
            Line([cut_x + 0.22, cy, 0], [dish.right_edge - 0.35, cy, 0],
                 color=TEAL, stroke_width=6.5).set_cap_style(CapStyleType.ROUND)
            for cy in dish.ch_ys
        ])
        is_cut = ValueTracker(0.0)
        pulses = VGroup(*[
            make_pulse_stream(dish.left_edge + 1.38,
                              lambda: (dish.right_edge - 0.45 if is_cut.get_value() < 0.5 else cut_x - 0.26),
                              cy, n_pulses=3, speed=1.9, radius=0.08, color=WHITE)
            for cy in dish.ch_ys
        ])

        self.add(badge, tag, tl, tl_tag, dish, dish_tag, no_cells_tag, somas, ax_left, ax_right, pulses)

        # On "cut mouse sensory": AMBER cut appears
        self.at("cut mouse sensory")
        cut_mark = make_cut_mark(cut_x, dish.cy, h=2.25, color=AMBER)
        is_cut.set_value(1.0)
        self.play(FadeIn(cut_mark), run_time=0.5)

        # On "one experiment": stopwatch appears and sweeps, then fragments at "fragmented"
        self.at("one experiment")
        sw = make_stopwatch([cut_x, dish.bot_edge - 0.48, 0], radius=0.30, running=True, speed=2.2, color=GRAY)
        t_lab = T("24 h (one experiment)", size=22, color=GOLD).next_to(sw, RIGHT, buff=0.16)
        self.play(FadeIn(sw), run_time=0.4)

        self.at("fragmented")
        sw.rim.clear_updaters()
        sw.angle.set_value(TAU * 0.35)
        frags = VGroup(*[
            make_fragments(cut_x + 0.22, dish.right_edge - 0.35, cy, n=4, width=6.5, color=CORAL, seed=10 + i)
            for i, cy in enumerate(dish.ch_ys)
        ])
        self.play(
            ReplacementTransform(ax_right, frags),
            FadeIn(t_lab, shift=UP * 0.08),
            run_time=0.75,
        )

        # On "need surrounding cells": clean question card
        self.at("need surrounding cells")
        q = question_card("Need surrounding cells to break down?", y=-3.12, color=GOLD, size=28, left=-6.0, max_w=7.6)
        self.play(FadeIn(q, shift=UP * 0.1), run_time=0.5)

        self.finish()


# =============================================================================
# s08_pause
# =============================================================================
class S08Pause(PredictPause):
    QUESTION = "Need surrounding cells to break down?"
    CARD = {"y": -3.12, "size": 28, "left": -6.0, "max_w": 7.6}
    RING_AT = (5.85, -2.10, 0)
    SECONDS = 4.5

    def backdrop(self):
        # No level badge on the predict pause (per TASK.md)
        return build_predict_state()


# =============================================================================
# s09_col_answer
# =============================================================================
class S09ColAnswer(SpokenScene):
    def construct(self):
        state = build_predict_state()
        q = question_card("Need surrounding cells to break down?", y=-3.12, color=GOLD, size=28, left=-6.0, max_w=7.6)
        pulses = VGroup(*[
            make_pulse_stream(state.dish.left_edge + 1.38, lambda: state.cut_x - 0.26,
                              cy, n_pulses=3, speed=1.9, radius=0.08, color=WHITE)
            for cy in state.dish.ch_ys
        ])
        self.add(state.badge, state, q, pulses)

        # On "not in": small chip "not needed here" beside the question card (clear of "schematic")
        self.at("not in")
        ans_chip = chip("not needed here", color=GOLD, size=22, pad=0.14, fill_opacity=0.22)
        ans_chip.move_to([3.20, -3.12, 0])
        self.play(FadeIn(ans_chip, scale=0.85), run_time=0.45)

        # On "no support or immune": highlight empty right chamber & pulse CORAL fragments
        self.at("no support or immune")
        hl_box = RoundedRectangle(corner_radius=0.14, width=2.92, height=2.25,
                                  stroke_color=TEXT, stroke_width=3.5,
                                  fill_color=GRAY, fill_opacity=0.08).move_to([3.58, 0.02, 0])
        hl_box.layout_ok = True
        self.play(
            FadeIn(hl_box),
            state.no_cells_tag.animate.set_color(TEXT),
            run_time=0.5,
        )
        for f in state.frags:
            for seg in f:
                pulse(seg, base=6.5, amp=2.2, speed=4.2)

        # On "within the axon": tag "breakdown within the axon"
        self.at("within the axon")
        in_tag = T("breakdown within the axon", size=22, color=CORAL, weight=BOLD).move_to([3.35, -2.35, 0])
        self.play(FadeIn(in_tag, shift=UP * 0.08), run_time=0.45)

        # On "timing differs": re-highlight living nerve 36-44 h station
        self.at("timing differs")
        tl_hl = Circle(radius=0.20, stroke_color=TEAL, stroke_width=3.5).move_to(state.tl.dots[1].get_center())
        self.play(FadeIn(tl_hl, scale=1.4), run_time=0.45)

        # On "compare within one": short tag
        self.at("compare within one")
        cmp_tag = T("compare within one preparation", size=22, color=TEXT, weight=BOLD).move_to([-2.75, -2.35, 0])
        self.play(FadeIn(cmp_tag, shift=UP * 0.08), run_time=0.5)

        self.finish()


# =============================================================================
# s10_grad_controls
# =============================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        tp = TwoPanel("sham control", "tagged injured cells",
                      colors=(GRAY, TEAL), top=1.65, bottom=-2.85, gap=0.4, width=12.6, size=30)
        self.add(badge, tag, tp)

        # TASK.md cue: Hex hops College -> Graduate on "what could fool"
        self.at("what could fool")
        hop_badge(self, badge, 2, 3)

        # --- Left panel: sham control ---
        self.at("sham control")
        lc, lw, lh = tp.area("left")
        ly_main = lc[1] + 0.72
        sheath_top = Line([lc[0] - 2.1, ly_main + 0.42, 0], [lc[0] + 2.1, ly_main + 0.42, 0],
                          color=GRAY, stroke_width=4)
        sheath_bot = Line([lc[0] - 2.1, ly_main - 0.42, 0], [lc[0] + 2.1, ly_main - 0.42, 0],
                          color=GRAY, stroke_width=4)
        sham_axon = Line([lc[0] - 2.25, ly_main, 0], [lc[0] + 2.25, ly_main, 0],
                         color=TEAL, stroke_width=10).set_cap_style(CapStyleType.ROUND)
        sham_pulses = make_pulse_stream(lc[0] - 2.1, lambda: lc[0] + 2.1, ly_main,
                                        n_pulses=4, speed=2.0, radius=0.09, color=WHITE)
        exp_lab = T("expected: whole", size=26, color=TEAL).move_to([lc[0], ly_main - 0.85, 0])
        self.play(FadeIn(VGroup(sheath_top, sheath_bot, sham_axon, exp_lab)), run_time=0.55)
        self.add(sham_pulses)

        # On "any damage there": separate dashed inset with CORAL fragments labeled "surgical damage?"
        self.at("any damage there")
        iy = lc[1] - 1.15
        inset_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.14, width=4.9, height=1.32,
                             stroke_color=CORAL, stroke_width=2.5).move_to([lc[0], iy, 0]),
            num_dashes=26,
        )
        inset_frags = make_fragments(lc[0] - 2.0, lc[0] + 2.0, iy + 0.14,
                                     n=6, width=9, color=CORAL, seed=61)
        inset_lab = T("surgical damage?", size=24, color=CORAL, weight=BOLD).move_to([lc[0], iy - 0.34, 0])
        self.play(FadeIn(VGroup(inset_box, inset_frags, inset_lab)), run_time=0.55)

        # --- Right panel: tagged injured cells ---
        self.at("lasting tag")
        rc, rw, rh = tp.area("right")
        early_x = rc[0] - 1.35
        late_x = rc[0] + 1.35
        early_lab = T("early", size=26, color=TEXT).move_to([early_x, rc[1] + 1.32, 0])
        late_lab = T("late", size=26, color=TEXT).move_to([late_x, rc[1] + 1.32, 0])
        cell_ys = [rc[1] + 0.65, rc[1] - 0.12, rc[1] - 0.88]

        early_cells = VGroup()
        early_dots = VGroup()
        late_cells = VGroup()
        late_dots = VGroup()
        for cy in cell_ys:
            ec = Circle(radius=0.28, stroke_color=TEAL, stroke_width=3,
                        fill_color=TEAL, fill_opacity=0.22).move_to([early_x, cy, 0])
            ed = Dot([early_x, cy, 0], radius=0.10, color=WHITE)
            early_cells.add(ec)
            early_dots.add(ed)
            lc_c = Circle(radius=0.28, stroke_color=TEAL, stroke_width=3,
                          fill_color=TEAL, fill_opacity=0.22).move_to([late_x, cy, 0])
            ld = Dot([late_x, cy, 0], radius=0.10, color=WHITE)
            late_cells.add(lc_c)
            late_dots.add(ld)

        self.play(
            FadeIn(VGroup(early_lab, late_lab, early_cells, early_dots, late_cells, late_dots)),
            run_time=0.6,
        )

        # On "tagged cells vanish": some dots fade to hollow outlines & "died? check survival"
        self.at("tagged cells vanish")
        hollow = VGroup(*[
            Circle(radius=0.10, stroke_color=WHITE, stroke_width=2.5, fill_opacity=0)
            .move_to(late_dots[i].get_center())
            for i in (1, 2)
        ])
        died_lab = T("died? check survival", size=26, color=AMBER, weight=BOLD).move_to([rc[0], rc[1] - 1.52, 0])
        self.play(
            FadeOut(late_dots[1]), FadeOut(late_dots[2]),
            FadeIn(hollow),
            late_cells[1].animate.set_stroke(opacity=0.45).set_fill(opacity=0.05),
            late_cells[2].animate.set_stroke(opacity=0.45).set_fill(opacity=0.05),
            FadeIn(died_lab, shift=UP * 0.08),
            run_time=0.75,
        )

        self.finish()


# =============================================================================
# s11_grad_limits
# =============================================================================
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("illustration")
        y = -0.85
        cut_x = -0.55

        soma = make_soma([-4.65, y, 0], radius=0.62, color=TEAL)
        ax_l = Line([-4.03, y, 0], [cut_x - 0.48, y, 0], color=TEAL, stroke_width=11).set_cap_style(CapStyleType.ROUND)
        cut_mark = make_cut_mark(cut_x, y, h=1.08, color=AMBER)
        detached = Line([cut_x + 0.52, y, 0], [4.55, y, 0], color=TEAL, stroke_width=11).set_cap_style(CapStyleType.ROUND)
        pulses = make_pulse_stream(-3.95, lambda: cut_x - 0.58, y, n_pulses=4, speed=2.1, radius=0.11, color=WHITE)

        lens = Circle(radius=1.42, stroke_color=GRAY, stroke_width=5,
                      fill_color=GRAY, fill_opacity=0.06).move_to([2.25, y, 0])
        whole_lab = T("looks whole", size=28, color=TEAL, weight=BOLD).next_to(lens, UP, buff=0.18)

        self.add(badge, tag, soma, ax_l, cut_mark, detached, pulses, lens, whole_lab)

        # On "record whether": lens replaced by 2 GRAY electrode tips feeding a 2-trace recording box
        self.at("record whether")
        box_w, box_h = 5.75, 2.48
        box_cx, box_cy = 2.25, 1.02
        box_bot = box_cy - box_h / 2

        e1 = Line([1.45, box_bot, 0], [1.45, y + 0.14, 0], color=GRAY, stroke_width=5)
        e2 = Line([3.05, box_bot, 0], [3.05, y + 0.14, 0], color=GRAY, stroke_width=5)
        tip1 = Dot([1.45, y + 0.14, 0], radius=0.085, color=GRAY)
        tip2 = Dot([3.05, y + 0.14, 0], radius=0.085, color=GRAY)
        electrodes = VGroup(e1, e2, tip1, tip2)

        trace_box = RoundedRectangle(corner_radius=0.14, width=box_w, height=box_h,
                                     stroke_color=GRAY, stroke_width=3,
                                     fill_color="#07090D", fill_opacity=0.96).move_to([box_cx, box_cy, 0])
        divider = Line([box_cx - box_w / 2 + 0.18, box_cy, 0],
                       [box_cx + box_w / 2 - 0.18, box_cy, 0],
                       color=GRAY, stroke_width=1.4, stroke_opacity=0.35)
        divider.layout_ok = True

        y_top = box_cy + 0.56
        y_bot = box_cy - 0.58

        lab_conducts = T("conducts", size=24, color=TEAL, weight=BOLD)
        lab_conducts.move_to([box_cx - box_w / 2 + 0.24, y_top, 0], aligned_edge=LEFT)
        lab_silent = T("silent", size=24, color=GRAY, weight=BOLD)
        lab_silent.move_to([box_cx - box_w / 2 + 0.24, y_bot, 0], aligned_edge=LEFT)

        tx0 = 1.40
        tx1 = box_cx + box_w / 2 - 0.28
        span = tx1 - tx0
        u_stim = 0.10
        x_stim = tx0 + u_stim * span

        base_top = Line([tx0, y_top, 0], [tx1, y_top, 0],
                        color=GRAY, stroke_width=1.4, stroke_opacity=0.38)
        base_bot = Line([tx0, y_bot, 0], [tx1, y_bot, 0],
                        color=GRAY, stroke_width=1.4, stroke_opacity=0.38)
        base_top.layout_ok = True
        base_bot.layout_ok = True

        # Subtle vertical stimulus-alignment tick line (no numbers/units)
        stim_guide = DashedLine([x_stim, box_cy - box_h / 2 + 0.16, 0],
                                [x_stim, box_cy + box_h / 2 - 0.16, 0],
                                dash_length=0.08, dashed_ratio=0.5,
                                color=AMBER, stroke_width=1.6, stroke_opacity=0.5)
        stim_guide.layout_ok = True

        # Compute realistic unnumbered compound response and silent noisy baseline
        rng = np.random.default_rng(111)
        n_pts = 160
        us = np.linspace(0.0, 1.0, n_pts)
        xs = tx0 + us * span

        def stim_tick(u):
            # Sharp brief vertical artifact tick at u_stim
            return 0.17 * np.exp(-((u - u_stim) / 0.008) ** 2) - 0.12 * np.exp(-((u - (u_stim + 0.011)) / 0.008) ** 2)

        def cap_wave(u):
            # Smooth biphasic compound response after a short delay
            z = (u - 0.34) / 0.068
            return -0.92 * z * np.exp(-(z ** 2))

        noise_top = rng.normal(0.0, 0.014, n_pts)
        noise_bot = rng.normal(0.0, 0.016, n_pts)

        ys_top = y_top + stim_tick(us) + cap_wave(us) + noise_top
        ys_bot = y_bot + stim_tick(us) + noise_bot

        trace_conducts = VMobject(stroke_color=TEAL, stroke_width=3.6)
        trace_conducts.set_points_as_corners(np.column_stack([xs, ys_top, np.zeros(n_pts)]))
        trace_conducts.layout_ok = True

        trace_silent = VMobject(stroke_color=GRAY, stroke_width=3.0)
        trace_silent.set_points_as_corners(np.column_stack([xs, ys_bot, np.zeros(n_pts)]))
        trace_silent.layout_ok = True

        sweep_t = ValueTracker(0.0)
        scan_bar = always_redraw(lambda: Line(
            [tx0 + span * min(1.0, sweep_t.get_value()), box_cy - box_h / 2 + 0.16, 0],
            [tx0 + span * min(1.0, sweep_t.get_value()), box_cy + box_h / 2 - 0.16, 0],
            color=WHITE, stroke_width=2.2, stroke_opacity=0.35,
        ))
        scan_bar.layout_ok = True

        self.play(FadeOut(lens), FadeOut(whole_lab), run_time=0.22)
        self.play(
            FadeIn(electrodes),
            FadeIn(trace_box),
            FadeIn(divider),
            FadeIn(base_top),
            FadeIn(base_bot),
            FadeIn(stim_guide),
            FadeIn(lab_conducts),
            FadeIn(lab_silent),
            run_time=0.42,
        )
        self.add(scan_bar)
        self.play(
            Create(trace_conducts, rate_func=linear),
            Create(trace_silent, rate_func=linear),
            sweep_t.animate.set_value(1.0),
            run_time=2.6,
            rate_func=linear,
        )
        self.play(FadeOut(scan_bar), run_time=0.25)

        # On "structure and function": two chips
        self.at("structure and function")
        c1 = chip("looks whole", color=TEAL, size=28, pad=0.2, fill_opacity=0.18).move_to([-1.8, -2.35, 0])
        c2 = chip("carries signals?", color=WHITE, size=28, pad=0.2, fill_opacity=0.18).move_to([2.2, -2.35, 0])
        self.play(FadeIn(c1, shift=UP * 0.1), FadeIn(c2, shift=UP * 0.1), run_time=0.55)

        self.finish()


# =============================================================================
# s12_grad_enabled
# =============================================================================
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        row_y = -0.15
        xs = [-4.1, 0.0, 4.1]

        # 1. Gene reprogramming: TEAL cell body + gene-map strip lighting bands
        self.at("gene reprogramming")
        s1 = make_soma([xs[0] - 0.72, row_y, 0], radius=0.34, color=TEAL)
        strip = RoundedRectangle(corner_radius=0.06, width=0.55, height=1.55,
                                 stroke_color=GRAY, stroke_width=3,
                                 fill_color=GRAY, fill_opacity=0.12).move_to([xs[0] + 0.35, row_y, 0])
        bands = VGroup(*[
            Rectangle(width=0.40, height=0.14, stroke_width=0,
                      fill_color=TEAL if i % 2 == 0 else WHITE, fill_opacity=0.85)
            .move_to([xs[0] + 0.35, row_y - 0.50 + i * 0.25, 0])
            for i in range(5)
        ])
        lab1 = T("gene\nreprogramming", size=28, color=TEAL, weight=BOLD).next_to(strip, DOWN, buff=0.42).set_x(xs[0])
        self.play(FadeIn(VGroup(s1, strip, lab1), shift=UP * 0.12), run_time=0.35)
        self.play(LaggedStart(*[FadeIn(b, scale=0.8) for b in bands], lag_ratio=0.12), run_time=0.7)

        # 2. Spinal pain gates: neutral GRAY gate icon pivoting slightly
        self.at("spinal pain gates")
        post_l = Line([xs[1] - 0.72, row_y - 0.62, 0], [xs[1] - 0.72, row_y + 0.62, 0],
                      color=GRAY, stroke_width=7).set_cap_style(CapStyleType.ROUND)
        post_r = Line([xs[1] + 0.72, row_y - 0.62, 0], [xs[1] + 0.72, row_y + 0.62, 0],
                      color=GRAY, stroke_width=7).set_cap_style(CapStyleType.ROUND)
        pivot_pt = np.array([xs[1] - 0.66, row_y, 0])
        bar = Line(pivot_pt, np.array([xs[1] + 0.62, row_y, 0]), color=WHITE, stroke_width=6).set_cap_style(CapStyleType.ROUND)
        lab2 = T("spinal pain\ngates", size=28, color=TEXT, weight=BOLD).move_to([xs[1], row_y - 1.52, 0])
        self.play(FadeIn(VGroup(post_l, post_r, bar, lab2), shift=UP * 0.12), run_time=0.35)
        self.play(Rotate(bar, angle=0.52, about_point=pivot_pt), rate_func=there_and_back, run_time=0.8)

        # 3. Central repair tests: cut TEAL axon beside GRAY candidate bridge with '?'
        self.at("central nerve repair")
        ax_a = Line([xs[2] - 1.15, row_y, 0], [xs[2] - 0.48, row_y, 0], color=TEAL, stroke_width=8).set_cap_style(CapStyleType.ROUND)
        ax_b = Line([xs[2] + 0.48, row_y, 0], [xs[2] + 1.15, row_y, 0], color=TEAL, stroke_width=8).set_cap_style(CapStyleType.ROUND)
        bridge = DashedVMobject(
            RoundedRectangle(corner_radius=0.10, width=0.86, height=0.56,
                             stroke_color=GRAY, stroke_width=3).move_to([xs[2], row_y, 0]),
            num_dashes=16,
        )
        q = T("?", size=32, color=AMBER, weight=BOLD).move_to([xs[2], row_y, 0])
        lab3 = T("central repair\ntests", size=28, color=GRAY, weight=BOLD).move_to([xs[2], row_y - 1.52, 0])
        self.play(FadeIn(VGroup(ax_a, ax_b, bridge, q, lab3), shift=UP * 0.12), run_time=0.45)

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
