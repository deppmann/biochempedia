"""Randomized Controlled Trials, From Coin Flip to Limits
Ladder film: method-randomized-controlled-trials-ladder

COLOUR MAP (one colour per concept, used across every scene):
    TEAL          = "#3FB8C0"   Treated group / treatment card / treatment arm
    GOLD          = "#D4A843"   Control group (placebo) / active ladder rung & level name
    AMBER         = "#E88B2E"   Coin flip / random assignment gate (distinct from GOLD)
    SLATE_WHITE   = "#D8E0EA"   Mild patient severity shade (dots)
    BLUE_GRAY     = "#5B82B8"   Severe patient severity shade (dots)
    CORAL_RED     = "#FC6255"   Bias / non-random choice / dropout / blinding broken
    PURPLE        = "#A77BDB"   Double-blind lock covering the assignment list
    GREEN         = "#83C167"   Estimated effect / gap bracket / plausible range
    NEUTRAL_WHITE = "#F0F2F5"   Identical pill exteriors / 'Worsened' markers / 'No effect' line
    TEXT          = "#E8EAF0"   Primary labels (never grey-on-dark)

SHARED WORLD:
    A cohort of 200 patient dots (each keeping its fixed severity shade from SLATE_WHITE
    mild to BLUE_GRAY severe, fixed seed 42) enters on a schematic symptom track, is routed
    by a pre-shuffled 100/100 list past an AMBER coin gate into two 10x10 grids (upper TEAL
    Treated, lower GOLD Control), receives identical WHITE pills under a PURPLE double-blind
    lock, is counted at a shared follow-up line into a computed 0-to-100 bar chart (60 vs 80),
    is stress-tested for dropout and unblinding, and concludes as a schematic effect line
    alongside the HopLadder.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
    s00_g7_hook      Dots drift left-to-right on a seeded random walk, spreading up (Better)
                     and down (Worse) with no treatment; a TEAL 'Treatment' card and '?' chip appear.
    s02_g7_analogy   AMBER coin flips while 200 dots move from the cohort block along a pre-shuffled
                     100 TEAL / 100 GOLD assignment list into the two 10x10 grids; Treatment card
                     moves to upper grid and comparison arrow links both.
    s03_hs_randomize Hex hops to High school; inset replays the pool with a CORAL_RED choice arrow
                     sorting mild up and severe down, then clears to unchanged random grids;
                     identical WHITE pills open a brief cutaway (filled vs empty 'placebo').
    s04_hs_blind     CORAL_RED bias arrow runs from assignment list to report sheet & score bar;
                     PURPLE lock slides over assignment list while dots advance to a finish line,
                     then lifts on 'until scoring ends'.
    s05_hs_uses      Compact two-grid RCT emblem sends lines to 3 small labeled icons (medicine vial,
                     notebook+timer, vaccine vial+shield) popping in per clause and clearing.
    s06_col_readout  Hex hops to College; marked 'Worsened' dots feed schematic bar heights driven
                     by live ValueTrackers; spotlight isolates TEAL bar briefly, then GREEN bracket links tops.
    s07_col_predict  ValueTrackers drive TEAL bar 0->60 and GOLD bar 0->80 while exactly 60 and 80
                     dots in their grids gain the WHITE downward 'Worsened' marker; question card appears.
    s09_col_answer   GREEN bracket locks between 80 and 60; arithmetic builds token by token;
                     60 WHITE markers in the TEAL grid pulse once while the bracket stays bright.
    s10_grad_checks  Hex hops to Graduate; severe dots flash CORAL_RED and slide out leaving dashed
                     'outcome unknown' slots, then return ('analyzed as assigned'); CORAL_RED sparks
                     crack the PURPLE lock ('blinding broken') and bias arrow reaches the score bar.
    s11_grad_limits  Effect line dot jitters inside its plausible range, moves to 'No effect' as the
                     range widens across zero ('small or short trial'), then cohort block appears
                     beside dim unlike dots outside it.
    s12_grad_enabled Compact two-grid RCT emblem connects to 2 small labeled icons (folic acid capsule,
                     surfactant vial) popping in per clause and clearing.
    s13_close        Corner badge grows into the full HopLadder at left (here=3) while the two grids
                     and 60-vs-80 chart sit right; four rungs fill in order on the exact cues.
"""

from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder
import numpy as np

# ------------------------------------------------------------------ Colour map
AMBER = "#E88B2E"
SLATE_WHITE = "#D8E0EA"
BLUE_GRAY = "#5B82B8"
CORAL_RED = "#FC6255"
PURPLE = "#A77BDB"
NEUTRAL_WHITE = "#F0F2F5"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]

# ------------------------------------------------------------------ Fixed seeded cohort
# 200 patients, severity in [0, 1] (0 = mild SLATE_WHITE, 1 = severe BLUE_GRAY)
_RNG = np.random.default_rng(42)
N_PER_GROUP = 100
N_TOTAL = 2 * N_PER_GROUP

# Mix of severities so every random split visibly contains both mild and severe
_SEV = np.clip(_RNG.beta(1.1, 1.1, size=N_TOTAL), 0.0, 1.0)
# Pre-shuffled list of 100 TEAL (0) and 100 GOLD (1) assignments
_ASSIGN = np.array([0] * N_PER_GROUP + [1] * N_PER_GROUP)
_RNG.shuffle(_ASSIGN)

# Severity subsets for each 10x10 grid in fixed order
TREATED_SEVS = _SEV[_ASSIGN == 0]
CONTROL_SEVS = _SEV[_ASSIGN == 1]

# Deterministic indices for worsened counts (60 of 100 treated, 80 of 100 control)
_W_RNG = np.random.default_rng(101)
TREATED_W60 = set(_W_RNG.choice(N_PER_GROUP, size=60, replace=False).tolist())
CONTROL_W80 = set(_W_RNG.choice(N_PER_GROUP, size=80, replace=False).tolist())

# Schematic readout proportions (no numbers shown in s06)
TREATED_W_ORDER = _W_RNG.permutation(N_PER_GROUP).tolist()
CONTROL_W_ORDER = _W_RNG.permutation(N_PER_GROUP).tolist()


def sev_color(s):
    """Map severity s in [0, 1] to SLATE_WHITE (mild) .. BLUE_GRAY (severe)."""
    return interpolate_color(ManimColor(SLATE_WHITE), ManimColor(BLUE_GRAY), float(s))


# ------------------------------------------------------------------ Level badge helper
def level_badge(level_index):
    """Mini HopLadder inside x [-6.3, -3.6], y [1.7, 3.5] with level name in GOLD bold.
    Four rungs, simplest at the bottom. Never shown on hook, title, pause or end card."""
    x = -5.98
    half = 0.20
    y0 = 1.98
    step = 0.36
    top = y0 + 3 * step

    rails = VGroup(*[
        Line([x + side * half, y0 - 0.14, 0], [x + side * half, top + 0.36, 0],
             color=TEXT, stroke_width=3.2)
        for side in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y0 + i * step, 0], [x + half, y0 + i * step, 0],
             color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold_rung = Line([x - half * 0.85, y0 + level_index * step, 0],
                     [x + half * 0.85, y0 + level_index * step, 0],
                     color=GOLD, stroke_width=4.5)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.38)
    hx.move_to([x, y0 + level_index * step + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    # Keep right edge inside x <= -3.6
    max_lab_w = (-3.55) - (x + half + 0.16)
    if label.width > max_lab_w:
        label.scale(max_lab_w / label.width)
    label.move_to([x + half + 0.16, y0 + 1.5 * step + 0.08, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_rung, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold_rung = gold_rung
    g.hex = hx
    g.label = label
    g.x = x
    g.half = half
    g.y0 = y0
    g.step = step
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hop Hex up one rung with an arc, move gold rung, swap level name cleanly (no overlap), pulse scale once."""
    x, y0, step, half = badge.x, badge.y0, badge.step, badge.half
    new_y = y0 + new_level * step
    stand_pos = np.array([x, new_y + badge.hex.height / 2 + 0.03, 0])

    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_level], size=30, color=GOLD, weight=BOLD)
    max_lab_w = (-3.55) - (x + half + 0.16)
    if new_label.width > max_lab_w:
        new_label.scale(max_lab_w / new_label.width)
    new_label.move_to([x + half + 0.16, y0 + 1.5 * step + 0.08, 0], aligned_edge=LEFT)

    badge.remove(old_label)
    badge.level_index = new_level
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(stand_pos),
        badge.gold_rung.animate.move_to([x, new_y, 0]),
        FadeOut(old_label, run_time=run_time * 0.45),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_label
    badge.add(new_label)
    scene.play(FadeIn(new_label, run_time=0.22))
    anchor = badge.get_left()
    scene.play(
        badge.animate.scale(1.15, about_point=anchor),
        rate_func=there_and_back,
        run_time=0.22,
    )


# ------------------------------------------------------------------ Reusable picture builders
def make_grid(sevs, center, color, side=2.25, dot_r=0.068, title=None, title_pos=LEFT):
    """10x10 patient grid with fixed severity shades and concept-colored outline."""
    step = (side - 0.30) / 9.0
    x0 = center[0] - (side - 0.30) / 2.0
    y0 = center[1] - (side - 0.30) / 2.0
    frame = RoundedRectangle(
        corner_radius=0.14, width=side, height=side,
        stroke_color=color, stroke_width=3.2,
        fill_color=color, fill_opacity=0.06,
    ).move_to(center)
    dots = VGroup()
    positions = []
    for idx in range(100):
        row = idx // 10
        col = idx % 10
        p = np.array([x0 + col * step, y0 + (9 - row) * step, 0.0])
        positions.append(p)
        d = Dot(p, radius=dot_r, color=sev_color(sevs[idx]))
        d.set_opacity(0.95)
        d.layout_ok = True
        dots.add(d)
    g = VGroup(frame, dots)
    g.frame = frame
    g.dots = dots
    g.positions = positions
    g.dot_r = dot_r
    g.title = None
    if title:
        t = T(title, size=24, color=color, weight=BOLD)
        t.next_to(frame, title_pos, buff=0.18)
        g.add(t)
        g.title = t
    return g


def make_worsened_marker(dot, size=0.085):
    """Small outlined WHITE downward triangle marker on a patient dot."""
    tri = RegularPolygon(n=3, radius=size, start_angle=-PI / 2)
    tri.set_stroke(NEUTRAL_WHITE, width=2.0)
    tri.set_fill(NEUTRAL_WHITE, opacity=0.85)
    tri.move_to(dot.get_center())
    tri.layout_ok = True
    return tri


def make_cohort_block(center, sevs=_SEV, cols=10, rows=20, w=1.7, h=3.2, dot_r=0.052):
    """Compact block of the 200 enrolled patient dots."""
    frame = RoundedRectangle(
        corner_radius=0.16, width=w, height=h,
        stroke_color=SLATE_WHITE, stroke_width=2.5,
        fill_color=SLATE_WHITE, fill_opacity=0.05,
    ).move_to(center)
    sx = (w - 0.28) / max(cols - 1, 1)
    sy = (h - 0.28) / max(rows - 1, 1)
    x0 = center[0] - (w - 0.28) / 2.0
    y0 = center[1] - (h - 0.28) / 2.0
    dots = VGroup()
    for i in range(len(sevs)):
        r = i // cols
        c = i % cols
        d = Dot([x0 + c * sx, y0 + (rows - 1 - r) * sy, 0], radius=dot_r, color=sev_color(sevs[i]))
        d.set_opacity(0.95)
        d.layout_ok = True
        dots.add(d)
    g = VGroup(frame, dots)
    g.frame = frame
    g.dots = dots
    return g


def make_coin(center, radius=0.46):
    """AMBER coin gate icon."""
    outer = Circle(radius=radius, stroke_color=AMBER, stroke_width=4.0, fill_color=AMBER, fill_opacity=0.22)
    inner = Circle(radius=radius * 0.84, stroke_color=AMBER, stroke_width=2.0, fill_opacity=0.0)
    mark = T("?", size=26, color=AMBER, weight=BOLD)
    g = VGroup(outer, inner, mark).move_to(center)
    g.outer = outer
    g.inner = inner
    g.mark = mark
    return g


def make_pill(center, scale=1.0, filled=False):
    """Identical neutral WHITE pill capsule exterior; optional cutaway inside."""
    w, h = 0.74 * scale, 0.34 * scale
    shell = RoundedRectangle(
        corner_radius=h / 2, width=w, height=h,
        stroke_color=NEUTRAL_WHITE, stroke_width=2.8,
        fill_color=NEUTRAL_WHITE, fill_opacity=0.92,
    ).move_to(center)
    seam = Line(shell.get_top() + DOWN * 0.02, shell.get_bottom() + UP * 0.02,
                color=GREY, stroke_width=2.0)
    seam.layout_ok = True
    g = VGroup(shell, seam)
    g.shell = shell
    g.seam = seam
    return g


def make_pill_cutaway(center, scale=1.0, filled=True):
    """Open schematic cutaway pill: filled TEAL core vs empty hollow interior."""
    w, h = 0.80 * scale, 0.38 * scale
    shell = RoundedRectangle(
        corner_radius=h / 2, width=w, height=h,
        stroke_color=NEUTRAL_WHITE, stroke_width=2.8,
        fill_color=BG, fill_opacity=0.95,
    ).move_to(center)
    g = VGroup(shell)
    if filled:
        core = RoundedRectangle(
            corner_radius=h * 0.30, width=w * 0.74, height=h * 0.56,
            stroke_width=0, fill_color=TEAL, fill_opacity=0.95,
        ).move_to(center)
        g.add(core)
    else:
        hollow = DashedVMobject(
            RoundedRectangle(
                corner_radius=h * 0.30, width=w * 0.74, height=h * 0.56,
                stroke_color=GOLD, stroke_width=2.0, fill_opacity=0.0,
            ).move_to(center),
            num_dashes=10,
        )
        hollow.layout_ok = True
        g.add(hollow)
    return g


def make_treatment_card(center):
    c = boxed_label("Treatment", color=TEAL, size=26, box=(2.05, 0.66), pad=0.16)
    c.move_to(center)
    return c


def make_bar_chart(box=(1.8, 5.7, -1.9, 2.0), show_grid_ticks=True):
    """Schematic 0-to-100 bar chart axes for 'Patients worsened (of 100)'."""
    P = Plot(
        box=box,
        xr=(0, 3),
        yr=(0, 100),
        xticks=(),
        yticks=[(0, "0"), (50, "50"), (100, "100")] if show_grid_ticks else (),
        xlabel="",
        ylabel="Patients worsened (of 100)",
        color=TEXT,
        size=22,
        label_size=24,
        stroke=3.0,
    )
    return P


def bar_rect(plot, x_center, width, height_val, color):
    """Build a bar rectangle seated at y=0 in plot coordinates."""
    y_bot = plot.pt(0, 0)[1]
    y_top = plot.pt(0, max(height_val, 0.01))[1]
    h = max(y_top - y_bot, 0.02)
    r = Rectangle(
        width=width, height=h,
        stroke_color=color, stroke_width=2.6,
        fill_color=color, fill_opacity=0.72,
    )
    r.move_to([x_center, y_bot + h / 2.0, 0])
    return r


def make_vbracket(x, y_low, y_high, color=GREEN, tick=0.18, stroke=4.0):
    """Clean vertical bracket between y_low and y_high at x."""
    line = Line([x, y_low, 0], [x, y_high, 0], color=color, stroke_width=stroke)
    t_bot = Line([x - tick / 2, y_low, 0], [x + tick / 2, y_low, 0], color=color, stroke_width=stroke)
    t_top = Line([x - tick / 2, y_high, 0], [x + tick / 2, y_high, 0], color=color, stroke_width=stroke)
    return VGroup(line, t_bot, t_top)


def make_report_sheet(center):
    """Schematic symptom report sheet icon (no hands or people)."""
    paper = RoundedRectangle(corner_radius=0.10, width=1.45, height=1.70,
                             stroke_color=TEXT, stroke_width=2.6,
                             fill_color=TEXT, fill_opacity=0.07).move_to(center)
    lines = VGroup(*[
        Line(paper.get_left() + RIGHT * 0.22 + UP * dy,
             paper.get_right() + LEFT * 0.22 + UP * dy,
             color=TEXT, stroke_width=2.2)
        for dy in (0.42, 0.14, -0.14, -0.42)
    ])
    lines.layout_ok = True
    dots = VGroup(*[
        Dot(paper.get_left() + RIGHT * (0.45 + i * 0.25) + UP * dy, radius=0.055, color=TEAL if i == 1 else SLATE_WHITE)
        for i, dy in enumerate((0.42, 0.14, -0.14))
    ])
    dots.layout_ok = True
    lab = T("Symptom report", size=22, color=TEXT).next_to(paper, DOWN, buff=0.14)
    g = VGroup(paper, lines, dots, lab)
    g.paper = paper
    g.lab = lab
    return g


def make_score_bar(center, level=0.58):
    """Schematic rater score bar (vertical gauge with marker dot)."""
    bar_bg = RoundedRectangle(corner_radius=0.08, width=0.38, height=1.65,
                              stroke_color=TEXT, stroke_width=2.6,
                              fill_color=TEXT, fill_opacity=0.06).move_to(center)
    y_bot = bar_bg.get_bottom()[1] + 0.12
    y_top = bar_bg.get_top()[1] - 0.12
    fill_h = max(0.08, (y_top - y_bot) * level)
    fill = Rectangle(width=0.22, height=fill_h, stroke_width=0, fill_color=TEAL, fill_opacity=0.8)
    fill.move_to([center[0], y_bot + fill_h / 2.0, 0])
    fill.layout_ok = True
    marker = Dot([center[0], y_bot + fill_h, 0], radius=0.09, color=NEUTRAL_WHITE)
    marker.layout_ok = True
    lab = T("Rater score", size=22, color=TEXT).next_to(bar_bg, DOWN, buff=0.14)
    g = VGroup(bar_bg, fill, marker, lab)
    g.bar_bg = bar_bg
    g.fill = fill
    g.marker = marker
    g.lab = lab
    return g


def make_assignment_list(center):
    """Small card showing patient assignments ('patient 1: TEAL', 'patient 2: GOLD')."""
    card = RoundedRectangle(corner_radius=0.12, width=3.55, height=1.05,
                            stroke_color=TEXT, stroke_width=2.4,
                            fill_color=BG, fill_opacity=0.95).move_to(center)
    r1 = VGroup(T("patient 1:", size=22, color=TEXT), T("TEAL", size=22, color=TEAL, weight=BOLD)).arrange(RIGHT, buff=0.12)
    r2 = VGroup(T("patient 2:", size=22, color=TEXT), T("GOLD", size=22, color=GOLD, weight=BOLD)).arrange(RIGHT, buff=0.12)
    rows = VGroup(r1, r2).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to(card)
    g = VGroup(card, rows)
    g.card = card
    g.rows = rows
    return g


def make_purple_lock(center, width=3.75, height=1.22):
    """Opaque PURPLE lock panel covering the assignment list."""
    cover = RoundedRectangle(corner_radius=0.14, width=width, height=height,
                             stroke_color=PURPLE, stroke_width=3.2,
                             fill_color=PURPLE, fill_opacity=1.0).move_to(center)
    # Simple padlock icon at left
    shackle = Arc(radius=0.14, start_angle=0, angle=PI, color=NEUTRAL_WHITE, stroke_width=3.0)
    shackle.move_to(cover.get_left() + RIGHT * 0.48 + UP * 0.14)
    body = RoundedRectangle(corner_radius=0.05, width=0.38, height=0.30,
                            stroke_color=NEUTRAL_WHITE, stroke_width=2.4,
                            fill_color=NEUTRAL_WHITE, fill_opacity=0.9)
    body.move_to(cover.get_left() + RIGHT * 0.48 + DOWN * 0.08)
    shackle.layout_ok = True
    body.layout_ok = True
    lab = T("double-blind", size=26, color=NEUTRAL_WHITE, weight=BOLD)
    lab.next_to(body, RIGHT, buff=0.22).set_y(cover.get_y())
    g = VGroup(cover, shackle, body, lab)
    g.cover = cover
    g.lab = lab
    return g


def make_vial(color=TEAL, scale=1.0):
    body = RoundedRectangle(corner_radius=0.10, width=0.58 * scale, height=0.88 * scale,
                            stroke_color=color, stroke_width=3.0, fill_color=color, fill_opacity=0.18)
    cap = Rectangle(width=0.40 * scale, height=0.20 * scale, stroke_color=NEUTRAL_WHITE,
                    stroke_width=2.4, fill_color=NEUTRAL_WHITE, fill_opacity=0.85)
    cap.next_to(body, UP, buff=0.02)
    fill = Rectangle(width=0.46 * scale, height=0.42 * scale, stroke_width=0,
                     fill_color=color, fill_opacity=0.65)
    fill.move_to(body.get_bottom() + UP * 0.27 * scale)
    fill.layout_ok = True
    return VGroup(body, fill, cap)


def make_notebook_timer(color=GOLD, scale=1.0):
    nb = RoundedRectangle(corner_radius=0.08, width=0.72 * scale, height=0.86 * scale,
                          stroke_color=color, stroke_width=3.0, fill_color=color, fill_opacity=0.14)
    lines = VGroup(*[
        Line(nb.get_left() + RIGHT * 0.14 * scale + UP * dy * scale,
             nb.get_right() + LEFT * 0.14 * scale + UP * dy * scale,
             color=TEXT, stroke_width=2.0)
        for dy in (0.20, 0.0, -0.20)
    ])
    lines.layout_ok = True
    clk = Circle(radius=0.22 * scale, stroke_color=NEUTRAL_WHITE, stroke_width=2.6,
                 fill_color=BG, fill_opacity=0.95).move_to(nb.get_corner(DR) + LEFT * 0.06 + UP * 0.08)
    hand1 = Line(clk.get_center(), clk.get_center() + UP * 0.13 * scale, color=NEUTRAL_WHITE, stroke_width=2.2)
    hand2 = Line(clk.get_center(), clk.get_center() + RIGHT * 0.10 * scale, color=NEUTRAL_WHITE, stroke_width=2.2)
    hand1.layout_ok = True
    hand2.layout_ok = True
    return VGroup(nb, lines, clk, hand1, hand2)


def make_shield_vial(color=GREEN, scale=1.0):
    v = make_vial(color=color, scale=scale * 0.92)
    sh = Polygon(
        [0, 0.26 * scale, 0], [0.22 * scale, 0.18 * scale, 0],
        [0.18 * scale, -0.10 * scale, 0], [0, -0.26 * scale, 0],
        [-0.18 * scale, -0.10 * scale, 0], [-0.22 * scale, 0.18 * scale, 0],
        stroke_color=NEUTRAL_WHITE, stroke_width=2.6, fill_color=color, fill_opacity=0.88,
    ).move_to(v.get_corner(DR) + LEFT * 0.06 + UP * 0.12)
    sh.layout_ok = True
    return VGroup(v, sh)


def make_capsule(color=GREEN, scale=1.0):
    left_half = RoundedRectangle(corner_radius=0.18 * scale, width=0.52 * scale, height=0.36 * scale,
                                 stroke_color=color, stroke_width=2.8, fill_color=color, fill_opacity=0.85)
    right_half = RoundedRectangle(corner_radius=0.18 * scale, width=0.52 * scale, height=0.36 * scale,
                                  stroke_color=NEUTRAL_WHITE, stroke_width=2.8, fill_color=NEUTRAL_WHITE, fill_opacity=0.85)
    g = VGroup(left_half, right_half).arrange(RIGHT, buff=-0.12 * scale)
    return g


def make_compact_emblem(center, scale=0.60):
    """Compact two-grid RCT emblem for s05_hs_uses and s12_grad_enabled."""
    g_t = make_grid(TREATED_SEVS, center + UP * 0.92, TEAL, side=1.42, dot_r=0.042, title="Treated", title_pos=UP)
    g_c = make_grid(CONTROL_SEVS, center + DOWN * 0.92, GOLD, side=1.42, dot_r=0.042, title="Control", title_pos=DOWN)
    coin = make_coin(center + LEFT * 1.45, radius=0.30)
    coin.mark.set_opacity(0)
    arr_t = Line(coin.get_right() + RIGHT * 0.05, g_t.frame.get_left() + LEFT * 0.08, color=AMBER, stroke_width=2.6)
    arr_c = Line(coin.get_right() + RIGHT * 0.05, g_c.frame.get_left() + LEFT * 0.08, color=AMBER, stroke_width=2.6)
    return VGroup(g_t, g_c, coin, arr_t, arr_c)


# ------------------------------------------------------------------ S00: Hook (no badge)
class S00G7Hook(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(7)
        x_left, x_right = -5.6, 2.5
        y_bot, y_top = -2.35, 2.45
        y_mid = (y_bot + y_top) / 2.0

        # Schematic symptom track
        top_line = Line([x_left, y_top, 0], [x_right, y_top, 0], color=TEXT, stroke_width=3.0)
        bot_line = Line([x_left, y_bot, 0], [x_right, y_bot, 0], color=TEXT, stroke_width=3.0)
        mid_line = DashedLine([x_left, y_mid, 0], [x_right, y_mid, 0], color=GREY, stroke_width=2.0)
        track_bg = Rectangle(width=x_right - x_left, height=y_top - y_bot,
                             stroke_width=0, fill_color=SLATE_WHITE, fill_opacity=0.04).move_to([(x_left + x_right) / 2, y_mid, 0])
        top_line.layout_ok = True
        bot_line.layout_ok = True
        mid_line.layout_ok = True

        lbl_better = T("Better", size=30, color=TEXT, weight=BOLD).next_to(top_line, UP, buff=0.16).align_to(top_line, LEFT)
        lbl_worse = T("Worse", size=30, color=TEXT, weight=BOLD).next_to(bot_line, DOWN, buff=0.16).align_to(bot_line, LEFT)
        lbl_track = scope_tag("schematic")

        # 140 luminous patient dots drifting left-to-right on a computed random walk
        n_dots = 140
        xs = rng.uniform(x_left + 0.15, x_left + 3.8, size=n_dots)
        ys = rng.normal(y_mid, 0.35, size=n_dots)
        ys = np.clip(ys, y_bot + 0.2, y_top - 0.2)
        speeds = rng.uniform(0.65, 1.05, size=n_dots)
        drifts = rng.choice([-1.0, 1.0], size=n_dots) * rng.uniform(0.18, 0.42, size=n_dots)
        sevs = _SEV[:n_dots]

        t_tracker = ValueTracker(0.0)
        dots = VGroup()
        for i in range(n_dots):
            d = Dot([xs[i], ys[i], 0], radius=0.068, color=sev_color(sevs[i]))
            d.set_opacity(0.95)
            d.layout_ok = True
            d._x0, d._y0, d._vx, d._vy, d._phase = xs[i], ys[i], speeds[i], drifts[i], rng.uniform(0, 6.28)
            dots.add(d)

        def move_dots(mob):
            t = t_tracker.get_value()
            half_h = (y_top - y_bot) / 2.0 - 0.22
            for d in mob:
                nx = d._x0 + d._vx * t
                ny_raw = d._y0 + d._vy * t + 0.14 * np.sin(1.8 * t + d._phase)
                # Smooth reflection inside the track instead of piling against the rail
                rel = ny_raw - y_mid
                period = 4.0 * half_h
                rel = (rel + half_h) % period
                if rel > 2.0 * half_h:
                    rel = period - rel
                ny = y_mid + (rel - half_h)
                nx = min(nx, x_right - 0.20)
                d.move_to([nx, ny, 0])

        dots.add_updater(move_dots)
        self.add(track_bg, top_line, bot_line, mid_line, lbl_better, lbl_worse, lbl_track, dots)

        # Immediate motion on frame 0
        self.play(t_tracker.animate.set_value(1.2), run_time=1.0, rate_func=linear)

        self.at("better or worse on its own")
        self.play(t_tracker.animate.set_value(4.5), run_time=3.2, rate_func=linear)

        self.at("tell if a treatment works")
        treat_card = make_treatment_card([4.45, 0.25, 0])
        q_chip = boxed_label("?", color=GOLD, size=36, box=(0.76, 0.66), pad=0.10)
        q_chip.next_to(treat_card, DOWN, buff=0.28)
        self.play(
            FadeIn(treat_card, shift=LEFT * 0.2),
            FadeIn(q_chip, shift=UP * 0.15),
            t_tracker.animate.set_value(5.3),
            run_time=0.75,
            rate_func=linear,
        )
        # Single pulse on '?' as visual note calls for it, while dots finish drifting
        self.play(
            q_chip.animate.scale(1.16),
            t_tracker.animate.set_value(5.8),
            run_time=0.45,
            rate_func=there_and_back,
        )
        self.play(t_tracker.animate.set_value(6.3), run_time=0.5, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ S01: Title card
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Randomized Controlled Trials, From Coin Flip to Limits"


# ------------------------------------------------------------------ S02: Grade 7 analogy
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        cohort = make_cohort_block([-4.7, -0.55, 0], sevs=_SEV, cols=10, rows=20, w=1.75, h=3.2, dot_r=0.048)
        cohort_lab = T("Patients", size=24, color=TEXT).next_to(cohort.frame, DOWN, buff=0.14)
        coin = make_coin([-1.55, -0.25, 0], radius=0.48)
        tag = scope_tag("schematic")

        # Empty target 10x10 grid frames
        g_t_center = np.array([1.75, 1.05, 0])
        g_c_center = np.array([1.75, -1.55, 0])
        side = 2.22
        frame_t = RoundedRectangle(corner_radius=0.14, width=side, height=side,
                                   stroke_color=TEAL, stroke_width=3.2, fill_color=TEAL, fill_opacity=0.06).move_to(g_t_center)
        frame_c = RoundedRectangle(corner_radius=0.14, width=side, height=side,
                                   stroke_color=GOLD, stroke_width=3.2, fill_color=GOLD, fill_opacity=0.06).move_to(g_c_center)

        # Precompute target dot positions
        step = (side - 0.30) / 9.0
        pos_t = [np.array([g_t_center[0] - (side - 0.30) / 2 + (i % 10) * step,
                           g_t_center[1] + (side - 0.30) / 2 - (i // 10) * step, 0]) for i in range(100)]
        pos_c = [np.array([g_c_center[0] - (side - 0.30) / 2 + (i % 10) * step,
                           g_c_center[1] + (side - 0.30) / 2 - (i // 10) * step, 0]) for i in range(100)]

        # Pre-routed paths from cohort to grid via coin
        guide_t = Line(coin.get_right() + RIGHT * 0.08, frame_t.get_left() + LEFT * 0.1, color=TEAL, stroke_width=2.2).set_opacity(0.45)
        guide_c = Line(coin.get_right() + RIGHT * 0.08, frame_c.get_left() + LEFT * 0.1, color=GOLD, stroke_width=2.2).set_opacity(0.45)
        guide_in = Line(cohort.frame.get_right() + RIGHT * 0.08, coin.get_left() + LEFT * 0.08, color=AMBER, stroke_width=2.2).set_opacity(0.45)

        self.add(badge, cohort, cohort_lab, frame_t, frame_c, guide_in, guide_t, guide_c, coin, tag)

        # Show RCT label on first spoken words
        self.at("randomized controlled trial")
        rct_lab = T("RCT = randomized controlled trial", size=28, color=TEXT, weight=BOLD)
        rct_lab.move_to([0.95, 3.05, 0])
        self.play(FadeIn(rct_lab, shift=DOWN * 0.12), run_time=0.6)

        # Coin flips and dots stream from cohort past coin into both grids
        self.at("flipping a coin")
        t_idx = 0
        c_idx = 0
        target_pos = []
        entry_pos = []
        entry_t = np.array([frame_t.get_left()[0] + 0.02, g_t_center[1], 0.0])
        entry_c = np.array([frame_c.get_left()[0] + 0.02, g_c_center[1], 0.0])
        for i in range(N_TOTAL):
            if _ASSIGN[i] == 0:
                target_pos.append(pos_t[t_idx])
                entry_pos.append(entry_t)
                t_idx += 1
            else:
                target_pos.append(pos_c[c_idx])
                entry_pos.append(entry_c)
                c_idx += 1

        # Build moving copy of dots
        moving_dots = cohort.dots.copy()
        start_pos = [d.get_center().copy() for d in moving_dots]
        # Fade original dots slightly so cohort outline remains as source
        self.play(
            coin.animate.stretch(0.15, 0),
            cohort.dots.animate.set_opacity(0.12),
            run_time=0.22,
        )
        self.play(coin.animate.stretch(1.0 / 0.15, 0), run_time=0.22)
        self.add(moving_dots)
        self.bring_to_front(coin)

        # Animate dots along clean 3-stage lanes: cohort -> coin left -> entry port -> grid slot
        p_tracker = ValueTracker(0.0)
        coin_mid = coin.get_center().copy()
        coin_in = coin.get_left() + RIGHT * 0.04
        coin_out = coin.get_right() + LEFT * 0.04

        def route_dots(mob):
            prog = p_tracker.get_value()
            for i, d in enumerate(mob):
                # Each dot launches at its staggered start time in [0, 0.72]
                st = (i / N_TOTAL) * 0.72
                u = np.clip((prog - st) / 0.28, 0.0, 1.0)
                if u <= 0.0:
                    d.move_to(start_pos[i])
                    d.set_opacity(0.95)
                elif u < 0.34:
                    s = u / 0.34
                    d.move_to((1 - s) * start_pos[i] + s * coin_in)
                    d.set_opacity(0.95)
                elif u < 0.42:
                    # Pass inside the flipping coin gate (never cut across '?')
                    d.move_to(coin_mid)
                    d.set_opacity(0.0)
                elif u < 0.72:
                    s = (u - 0.42) / 0.30
                    d.move_to((1 - s) * coin_out + s * entry_pos[i])
                    d.set_opacity(0.95)
                else:
                    s = (u - 0.72) / 0.28
                    s = 1 - (1 - s) ** 2
                    d.move_to((1 - s) * entry_pos[i] + s * target_pos[i])
                    d.set_opacity(0.95)

        moving_dots.add_updater(route_dots)

        # Flip coin continuously around its center without distortion
        coin_parts = (coin.outer, coin.inner, coin.mark)
        coin_rest_pts = [m.get_points().copy() for m in coin_parts]

        def flip_coin(mob):
            prog = p_tracker.get_value()
            sx = max(0.14, abs(np.cos(prog * 6.0 * PI)))
            cx = coin_mid[0]
            for part, pts in zip(coin_parts, coin_rest_pts):
                new_pts = pts.copy()
                new_pts[:, 0] = cx + (pts[:, 0] - cx) * sx
                part.set_points(new_pts)

        coin.add_updater(flip_coin)

        self.play(p_tracker.animate.set_value(0.55), run_time=3.8, rate_func=linear)
        self.at("chance spreads mild")
        self.play(p_tracker.animate.set_value(1.0), run_time=3.2, rate_func=linear)
        moving_dots.remove_updater(route_dots)
        coin.remove_updater(flip_coin)
        # Ensure coin ends cleanly flat
        for part, pts in zip(coin_parts, coin_rest_pts):
            part.set_points(pts.copy())

        # Finalize grids visibly identical mix
        mix_note = T("Similar mix in both teams", size=26, color=TEXT)
        mix_note.move_to([0.95, -3.12, 0])
        self.play(FadeIn(mix_note, shift=UP * 0.1), run_time=0.5)

        self.at("one team gets the treatment")
        treat_card = make_treatment_card([4.55, 1.05, 0])
        arr_tr = Arrow(treat_card.get_left() + LEFT * 0.06, frame_t.get_right() + RIGHT * 0.06,
                       buff=0, color=TEAL, stroke_width=3.2, max_tip_length_to_length_ratio=0.18)
        self.play(FadeIn(treat_card, shift=LEFT * 0.18), GrowArrow(arr_tr), run_time=0.6)

        self.at("both are compared")
        cmp_arrow = DoubleArrow(
            frame_t.get_bottom() + DOWN * 0.05,
            frame_c.get_top() + UP * 0.05,
            buff=0, color=TEXT, stroke_width=3.0, tip_length=0.16,
        )
        cmp_lbl = T("compare", size=24, color=TEXT).next_to(cmp_arrow, RIGHT, buff=0.18)
        self.play(GrowFromCenter(cmp_arrow), FadeIn(cmp_lbl), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S03: High school randomize (HOP 0 -> 1)
class S03HsRandomize(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # Starts at Grade 7 so the hop is seen
        g_t = make_grid(TREATED_SEVS, [1.55, 1.05, 0], TEAL, side=2.18, dot_r=0.064)
        g_c = make_grid(CONTROL_SEVS, [1.55, -1.55, 0], GOLD, side=2.18, dot_r=0.064)
        coin = make_coin([-2.1, -0.25, 0], radius=0.48)
        coin_lab = T("random\nassignment", size=24, color=AMBER, weight=BOLD, line_spacing=0.9).next_to(coin, DOWN, buff=0.18)
        line_t = Line(coin.get_right() + RIGHT * 0.08, g_t.frame.get_left() + LEFT * 0.08, color=TEAL, stroke_width=2.6)
        line_c = Line(coin.get_right() + RIGHT * 0.08, g_c.frame.get_left() + LEFT * 0.08, color=GOLD, stroke_width=2.6)
        tag = scope_tag("schematic")

        main_world = VGroup(g_t, g_c, coin, line_t, line_c)
        self.add(badge, main_world, tag)

        # Cue: hop on "random assignment splits"
        self.at("random assignment splits")
        hop_badge(self, badge, 1, run_time=0.6)
        self.play(coin.animate.scale(1.22), FadeIn(coin_lab, shift=UP * 0.1), run_time=0.45, rate_func=smooth)
        self.play(coin.animate.scale(1.0 / 1.22), run_time=0.35, rate_func=smooth)

        # Wait briefly showing the random assignment flow
        self.at("if doctors or patients chose")
        # Dim/hide main world cleanly and show fully opaque inset "If people choose"
        inset_box = RoundedRectangle(corner_radius=0.18, width=7.85, height=5.0,
                                     stroke_color=CORAL_RED, stroke_width=3.2,
                                     fill_color=BG, fill_opacity=1.0).move_to([0.45, -0.28, 0])
        inset_title = T("If people choose  (schematic)", size=26, color=CORAL_RED, weight=BOLD)
        inset_title.move_to(inset_box.get_top() + DOWN * 0.40)

        # Mini biased pool & two biased target groups inside inset
        pool_dots = VGroup()
        sorted_sevs = np.sort(_SEV[::5])  # 40 dots: 20 mild, 20 severe
        for i in range(40):
            s = sorted_sevs[i]
            d = Dot(inset_box.get_left() + RIGHT * (0.72 + (i % 4) * 0.24) + UP * (-1.15 + (i // 4) * 0.24),
                    radius=0.068, color=sev_color(s))
            d.layout_ok = True
            pool_dots.add(d)

        bt_frame = RoundedRectangle(corner_radius=0.10, width=1.65, height=1.25,
                                    stroke_color=TEAL, stroke_width=2.4, fill_opacity=0.05).move_to(inset_box.get_center() + RIGHT * 0.95 + UP * 0.68)
        bc_frame = RoundedRectangle(corner_radius=0.10, width=1.65, height=1.25,
                                    stroke_color=GOLD, stroke_width=2.4, fill_opacity=0.05).move_to(inset_box.get_center() + RIGHT * 0.95 + DOWN * 0.98)
        bt_lab = T("mostly mild", size=22, color=SLATE_WHITE).next_to(bt_frame, RIGHT, buff=0.18)
        bc_lab = T("mostly severe", size=22, color=BLUE_GRAY).next_to(bc_frame, RIGHT, buff=0.18)

        # Place coral choice arrows cleanly above/below the dot streams so dots never bunch over arrowheads
        ch_up = Arrow(inset_box.get_left() + RIGHT * 1.85 + UP * 0.55,
                      bt_frame.get_left() + LEFT * 0.08 + UP * 0.42,
                      buff=0, color=CORAL_RED, stroke_width=3.2, max_tip_length_to_length_ratio=0.18)
        ch_dn = Arrow(inset_box.get_left() + RIGHT * 1.85 + DOWN * 0.72,
                      bc_frame.get_left() + LEFT * 0.08 + DOWN * 0.42,
                      buff=0, color=CORAL_RED, stroke_width=3.2, max_tip_length_to_length_ratio=0.18)

        inset_static = VGroup(inset_box, inset_title, bt_frame, bc_frame, bt_lab, bc_lab, ch_up, ch_dn)
        self.play(
            g_t.frame.animate.set_stroke(opacity=0.0),
            g_c.frame.animate.set_stroke(opacity=0.0),
            g_t.dots.animate.set_opacity(0.0),
            g_c.dots.animate.set_opacity(0.0),
            coin.outer.animate.set_stroke(opacity=0.0).set_fill(opacity=0.0),
            coin.inner.animate.set_stroke(opacity=0.0),
            coin.mark.animate.set_opacity(0.0),
            line_t.animate.set_stroke(opacity=0.0),
            line_c.animate.set_stroke(opacity=0.0),
            coin_lab.animate.set_opacity(0.0),
            FadeIn(inset_static),
            FadeIn(pool_dots),
            run_time=0.65,
        )

        # Animate mild dots UP to TEAL, severe dots DOWN to GOLD in staggered waves clear of arrowheads
        move_anims = []
        for i, d in enumerate(pool_dots):
            if i < 20:
                tx = bt_frame.get_left()[0] + 0.24 + (i % 5) * 0.28
                ty = bt_frame.get_top()[1] - 0.26 - (i // 5) * 0.24
                move_anims.append(d.animate(path_arc=-0.22).move_to([tx, ty, 0]))
            else:
                j = i - 20
                tx = bc_frame.get_left()[0] + 0.24 + (j % 5) * 0.28
                ty = bc_frame.get_top()[1] - 0.22 - (j // 5) * 0.24
                move_anims.append(d.animate(path_arc=0.22).move_to([tx, ty, 0]))
        self.play(LaggedStart(*move_anims, lag_ratio=0.035), run_time=2.2, rate_func=smooth)

        # Return to unchanged chance-made grids (restoring original fill/stroke opacities)
        self.at("a control group shows")
        ctrl_lbl = T("control group", size=24, color=GOLD, weight=BOLD).next_to(g_c.frame, DOWN, buff=0.16)
        self.play(
            FadeOut(inset_static),
            FadeOut(pool_dots),
            g_t.frame.animate.set_stroke(opacity=1.0),
            g_c.frame.animate.set_stroke(opacity=1.0),
            g_t.dots.animate.set_opacity(0.95),
            g_c.dots.animate.set_opacity(0.95),
            coin.outer.animate.set_stroke(opacity=1.0).set_fill(opacity=0.22),
            coin.inner.animate.set_stroke(opacity=1.0),
            coin.mark.animate.set_opacity(1.0),
            line_t.animate.set_stroke(opacity=1.0),
            line_c.animate.set_stroke(opacity=1.0),
            coin_lab.animate.set_opacity(1.0),
            FadeIn(ctrl_lbl, shift=UP * 0.10),
            run_time=0.75,
        )

        # Identical WHITE pills
        self.at("in drug trials")
        pill_t = make_pill([3.75, 1.05, 0], scale=1.18)
        pill_c = make_pill([3.75, -1.55, 0], scale=1.18)
        self.play(FadeIn(pill_t, shift=LEFT * 0.15), FadeIn(pill_c, shift=LEFT * 0.15), run_time=0.55)

        # Brief schematic cutaway on "placebo"
        self.at("placebo")
        cut_t = make_pill_cutaway([3.75, 1.05, 0], scale=1.18, filled=True)
        cut_c = make_pill_cutaway([3.75, -1.55, 0], scale=1.18, filled=False)
        placebo_lab = T("placebo", size=24, color=GOLD, weight=BOLD).next_to(cut_c, DOWN, buff=0.18)
        self.play(FadeOut(pill_t), FadeIn(cut_t), FadeOut(pill_c), FadeIn(cut_c), FadeIn(placebo_lab), run_time=0.45)
        self.wait(1.0)
        # Close cutaway back to identical white exteriors
        pill_t2 = make_pill([3.75, 1.05, 0], scale=1.18)
        pill_c2 = make_pill([3.75, -1.55, 0], scale=1.18)
        self.play(FadeOut(cut_t), FadeIn(pill_t2), FadeOut(cut_c), FadeIn(pill_c2), run_time=0.45)

        # Identical "expects help" tags beside each grid
        self.at("expecting help")
        exp_t = boxed_label("expects help", color=TEXT, size=22, box=(1.85, 0.48), pad=0.10)
        exp_c = boxed_label("expects help", color=TEXT, size=22, box=(1.85, 0.48), pad=0.10)
        exp_t.next_to(pill_t2, RIGHT, buff=0.22)
        exp_c.next_to(pill_c2, RIGHT, buff=0.22)
        self.play(FadeIn(exp_t, shift=LEFT * 0.1), FadeIn(exp_c, shift=LEFT * 0.1), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S04: High school blinding
class S04HsBlind(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        g_t = make_grid(TREATED_SEVS, [-3.85, 0.72, 0], TEAL, side=1.88, dot_r=0.054)
        g_c = make_grid(CONTROL_SEVS, [-3.85, -1.62, 0], GOLD, side=1.88, dot_r=0.054)
        pill_t = make_pill([-2.38, 0.72, 0], scale=0.92)
        pill_c = make_pill([-2.38, -1.62, 0], scale=0.92)

        assign_list = make_assignment_list([1.45, 2.38, 0])
        report = make_report_sheet([1.75, -0.35, 0])
        score_bar = make_score_bar([4.35, -0.35, 0], level=0.58)
        tag = scope_tag("schematic")

        # Vertical finish line dots advance toward while lock is shut
        finish_line = DashedLine([-0.68, -2.70, 0], [-0.68, 1.75, 0], color=TEXT, stroke_width=2.4)
        finish_line.layout_ok = True

        self.add(badge, g_t, g_c, pill_t, pill_c, assign_list, report, score_bar, finish_line, tag)

        # Bias arrow from visible assignment list to report sheet and score bar
        self.at("knowing who got the treatment")
        bias_arr1 = Arrow(assign_list.card.get_bottom() + LEFT * 0.35, report.paper.get_top() + UP * 0.08,
                          buff=0, color=CORAL_RED, stroke_width=3.6, max_tip_length_to_length_ratio=0.18)
        bias_arr2 = Arrow(assign_list.card.get_bottom() + RIGHT * 0.8, score_bar.bar_bg.get_top() + UP * 0.08,
                          buff=0, color=CORAL_RED, stroke_width=3.6, max_tip_length_to_length_ratio=0.16)
        self.play(GrowArrow(bias_arr1), GrowArrow(bias_arr2), run_time=0.7)

        # While narrator explains swaying reports & scores, gently sway the score marker
        self.play(
            score_bar.marker.animate.shift(UP * 0.22),
            score_bar.fill.animate.stretch(1.22, 1, about_edge=DOWN),
            g_t.animate.shift(RIGHT * 0.14),
            g_c.animate.shift(RIGHT * 0.14),
            pill_t.animate.shift(RIGHT * 0.14),
            pill_c.animate.shift(RIGHT * 0.14),
            run_time=2.6,
            rate_func=smooth,
        )
        self.play(
            score_bar.marker.animate.shift(DOWN * 0.22),
            score_bar.fill.animate.stretch(1.0 / 1.22, 1, about_edge=DOWN),
            g_t.animate.shift(RIGHT * 0.14),
            g_c.animate.shift(RIGHT * 0.14),
            pill_t.animate.shift(RIGHT * 0.14),
            pill_c.animate.shift(RIGHT * 0.14),
            run_time=2.6,
            rate_func=smooth,
        )

        # Double-blind lock covers assignment list cleanly (keep rows in scene at opacity 0 so they restore cleanly)
        self.at("double blind")
        lock = make_purple_lock([1.45, 2.38, 0])
        lock.shift(UP * 1.05)
        self.play(
            assign_list.rows.animate.set_opacity(0.0),
            lock.animate.move_to([1.45, 2.38, 0]),
            FadeOut(bias_arr1),
            FadeOut(bias_arr2),
            run_time=0.65,
            rate_func=smooth,
        )

        # Advance grids and pills clearly to the finish line while the lock is shut
        self.play(
            g_t.animate.shift(RIGHT * 1.06),
            g_c.animate.shift(RIGHT * 1.06),
            pill_t.animate.shift(RIGHT * 1.06),
            pill_c.animate.shift(RIGHT * 1.06),
            run_time=2.8,
            rate_func=linear,
        )

        # Lift lock only on "until scoring ends", cleanly restoring patient 1 / patient 2 text
        self.at("until scoring ends")
        self.play(
            lock.animate.shift(UP * 0.95).set_opacity(0.0),
            assign_list.rows.animate.set_opacity(1.0),
            run_time=0.65,
        )
        self.remove(lock)
        self.finish()


# ------------------------------------------------------------------ S05: High school uses
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        emblem = make_compact_emblem([-2.75, -0.35, 0])
        tag = scope_tag("schematic")
        self.add(badge, emblem, tag)

        # Three small labeled objects popping in one per spoken clause
        vial_pos = np.array([2.25, 1.55, 0])
        nb_pos = np.array([2.25, -0.35, 0])
        vac_pos = np.array([2.25, -2.25, 0])

        vial = make_vial(color=TEAL, scale=0.88).move_to(vial_pos)
        vial_lbl = T("hospital doctor", size=26, color=TEXT).next_to(vial, RIGHT, buff=0.28)
        line1 = Line([-1.95, 0.55, 0], vial.get_left() + LEFT * 0.16, color=TEAL, stroke_width=2.6)

        nb = make_notebook_timer(color=GOLD, scale=0.88).move_to(nb_pos)
        nb_lbl = T("psychologist", size=26, color=TEXT).next_to(nb, RIGHT, buff=0.28)
        line2 = Line([-1.95, -0.35, 0], nb.get_left() + LEFT * 0.16, color=GOLD, stroke_width=2.6)

        vac = make_shield_vial(color=GREEN, scale=0.88).move_to(vac_pos)
        vac_lbl = T("public health scientist", size=26, color=TEXT).next_to(vac, RIGHT, buff=0.28)
        line3 = Line([-1.95, -1.25, 0], vac.get_left() + LEFT * 0.16, color=GREEN, stroke_width=2.6)

        g1 = VGroup(line1, vial, vial_lbl)
        g2 = VGroup(line2, nb, nb_lbl)
        g3 = VGroup(line3, vac, vac_lbl)

        self.at("hospital doctors")
        self.play(Create(line1), FadeIn(vial, shift=LEFT * 0.12), FadeIn(vial_lbl, shift=LEFT * 0.12), run_time=0.6)

        self.at("psychologists")
        self.play(Create(line2), FadeIn(nb, shift=LEFT * 0.12), FadeIn(nb_lbl, shift=LEFT * 0.12), run_time=0.6)

        self.at("public health scientists")
        self.play(Create(line3), FadeIn(vac, shift=LEFT * 0.12), FadeIn(vac_lbl, shift=LEFT * 0.12), run_time=0.6)

        self.wait(1.0)
        self.play(FadeOut(g1), FadeOut(g2), FadeOut(g3), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S06: College readout (HOP 1 -> 2)
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Starts at High school so hop to College is seen
        g_t = make_grid(TREATED_SEVS, [-3.05, 0.55, 0], TEAL, side=1.96, dot_r=0.056, title="Treated", title_pos=LEFT)
        g_c = make_grid(CONTROL_SEVS, [-3.05, -1.78, 0], GOLD, side=1.96, dot_r=0.056, title="Control\n(placebo)", title_pos=LEFT)

        finish_line = DashedLine([-1.72, -2.85, 0], [-1.72, 1.65, 0], color=TEXT, stroke_width=2.6)
        finish_line.layout_ok = True
        finish_lbl = T("Same follow-up time", size=22, color=TEXT).next_to(finish_line, UP, buff=0.12)

        plot = make_bar_chart(box=(1.05, 5.45, -1.95, 1.85), show_grid_ticks=True)
        x_t, x_c = plot.pt(1.0, 0)[0], plot.pt(2.1, 0)[0]
        bar_w = 0.96
        lbl_t = T("Treated", size=24, color=TEAL, weight=BOLD).move_to([x_t, plot.pt(0, 0)[1] - 0.34, 0])
        lbl_c = T("Control", size=24, color=GOLD, weight=BOLD).move_to([x_c, plot.pt(0, 0)[1] - 0.34, 0])
        tag = scope_tag("schematic")

        # ValueTrackers driving schematic bar heights AND grid markers (no numbers printed in s06)
        vt_t = ValueTracker(0.0)
        vt_c = ValueTracker(0.0)

        bar_t = always_redraw(lambda: bar_rect(plot, x_t, bar_w, vt_t.get_value(), TEAL))
        bar_c = always_redraw(lambda: bar_rect(plot, x_c, bar_w, vt_c.get_value(), GOLD))

        # Legend for Worsened marker
        leg_tri = RegularPolygon(n=3, radius=0.09, start_angle=-PI / 2).set_stroke(NEUTRAL_WHITE, 2.0).set_fill(NEUTRAL_WHITE, 0.85)
        leg_txt = T("Worsened", size=22, color=TEXT)
        leg = VGroup(leg_tri, leg_txt).arrange(RIGHT, buff=0.12).move_to([-3.05, -3.12, 0])

        self.add(badge, g_t, g_c, finish_line, finish_lbl, plot, bar_t, bar_c, lbl_t, lbl_c, leg, tag)

        # Hop to College on "how do you"
        self.at("how do you")
        hop_badge(self, badge, 2, run_time=0.6)

        # Count patients who worsen (schematic levels, NO numbers shown)
        self.at("count patients who worsen")
        mk_t = VGroup(*[make_worsened_marker(g_t.dots[i], size=0.064) for i in TREATED_W_ORDER[:48]])
        mk_c = VGroup(*[make_worsened_marker(g_c.dots[i], size=0.064) for i in CONTROL_W_ORDER[:72]])
        self.play(
            vt_t.animate.set_value(48),
            vt_c.animate.set_value(72),
            LaggedStart(*[FadeIn(m) for m in mk_t], lag_ratio=0.02),
            LaggedStart(*[FadeIn(m) for m in mk_c], lag_ratio=0.015),
            run_time=2.8,
            rate_func=smooth,
        )

        # Never judge the treated group alone
        self.at("never judge the treated")
        q_chip = boxed_label("?", color=GOLD, size=34, box=(0.68, 0.62), pad=0.08)
        q_chip.next_to(plot.pt(1.0, 48), UP, buff=0.18)
        self.play(
            bar_c.animate.set_opacity(0.22),
            lbl_c.animate.set_opacity(0.25),
            FadeIn(q_chip, shift=DOWN * 0.1),
            run_time=0.55,
        )
        self.wait(1.0)
        self.play(
            bar_c.animate.set_opacity(0.72),
            lbl_c.animate.set_opacity(1.0),
            FadeOut(q_chip),
            run_time=0.5,
        )

        # The gap between treated and control groups
        self.at("the gap")
        y_top_t = plot.pt(0, 48)[1]
        y_top_c = plot.pt(0, 72)[1]
        bracket = make_vbracket(x_t + 0.54, y_top_t, y_top_c, color=GREEN, tick=0.18, stroke=4.2)
        est_lbl = T("estimate", size=24, color=GREEN, weight=BOLD).next_to(bracket, LEFT, buff=0.14)
        self.play(Create(bracket), FadeIn(est_lbl, shift=RIGHT * 0.1), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ S07: College predict (60 vs 80)
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        g_t = make_grid(TREATED_SEVS, [-3.05, 0.65, 0], TEAL, side=1.96, dot_r=0.056, title="Treated", title_pos=LEFT)
        g_c = make_grid(CONTROL_SEVS, [-3.05, -1.68, 0], GOLD, side=1.96, dot_r=0.056, title="Control\n(placebo)", title_pos=LEFT)

        plot = make_bar_chart(box=(1.05, 5.45, -1.85, 1.95), show_grid_ticks=True)
        x_t, x_c = plot.pt(1.0, 0)[0], plot.pt(2.1, 0)[0]
        bar_w = 0.96
        lbl_t = T("Treated", size=24, color=TEAL, weight=BOLD).move_to([x_t, plot.pt(0, 0)[1] - 0.34, 0])
        lbl_c = T("Control", size=24, color=GOLD, weight=BOLD).move_to([x_c, plot.pt(0, 0)[1] - 0.34, 0])
        tag = scope_tag("schematic")

        vt_t = ValueTracker(0.0)
        vt_c = ValueTracker(0.0)
        bar_t = always_redraw(lambda: bar_rect(plot, x_t, bar_w, vt_t.get_value(), TEAL))
        bar_c = always_redraw(lambda: bar_rect(plot, x_c, bar_w, vt_c.get_value(), GOLD))

        self.add(badge, g_t, g_c, plot, bar_t, bar_c, lbl_t, lbl_c, tag)

        # 60 of 100 treated worsen
        self.at("60 of the 100 treated")
        mk_t = VGroup(*[make_worsened_marker(g_t.dots[i], size=0.064) for i in sorted(TREATED_W60)])
        t_val_lbl = T("60 of 100", size=24, color=TEAL, weight=BOLD).move_to([x_t, plot.pt(0, 60)[1] + 0.28, 0])
        self.play(
            vt_t.animate.set_value(60),
            LaggedStart(*[FadeIn(m) for m in mk_t], lag_ratio=0.015),
            run_time=2.3,
            rate_func=smooth,
        )
        self.play(FadeIn(t_val_lbl, shift=UP * 0.08), run_time=0.35)

        # 80 of 100 control worsen
        self.at("while 80 of the 100 control")
        mk_c = VGroup(*[make_worsened_marker(g_c.dots[i], size=0.064) for i in sorted(CONTROL_W80)])
        c_val_lbl = T("80 of 100", size=24, color=GOLD, weight=BOLD).move_to([x_c, plot.pt(0, 80)[1] + 0.28, 0])
        self.play(
            vt_c.animate.set_value(80),
            LaggedStart(*[FadeIn(m) for m in mk_c], lag_ratio=0.012),
            run_time=2.3,
            rate_func=smooth,
        )
        self.play(FadeIn(c_val_lbl, shift=UP * 0.08), run_time=0.35)

        # Question card appears
        self.at("did the treatment help")
        q_card = question_card("Did it help? By how much?", y=-3.05, color=GOLD, size=32)
        self.play(FadeIn(q_card, shift=UP * 0.12), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S08: PredictPause (4.5 s, no badge)
class S08Pause(PredictPause):
    QUESTION = "Did it help? By how much?"
    SECONDS = 4.5
    CARD = {"y": -3.05, "size": 32}
    RING_AT = (5.85, -3.05, 0)

    def backdrop(self):
        g_t = make_grid(TREATED_SEVS, [-3.05, 0.65, 0], TEAL, side=1.96, dot_r=0.056, title="Treated", title_pos=LEFT)
        g_c = make_grid(CONTROL_SEVS, [-3.05, -1.68, 0], GOLD, side=1.96, dot_r=0.056, title="Control\n(placebo)", title_pos=LEFT)
        mk_t = VGroup(*[make_worsened_marker(g_t.dots[i], size=0.064) for i in sorted(TREATED_W60)])
        mk_c = VGroup(*[make_worsened_marker(g_c.dots[i], size=0.064) for i in sorted(CONTROL_W80)])

        plot = make_bar_chart(box=(1.05, 5.45, -1.85, 1.95), show_grid_ticks=True)
        x_t, x_c = plot.pt(1.0, 0)[0], plot.pt(2.1, 0)[0]
        bar_w = 0.96
        bar_t = bar_rect(plot, x_t, bar_w, 60, TEAL)
        bar_c = bar_rect(plot, x_c, bar_w, 80, GOLD)
        lbl_t = T("Treated", size=24, color=TEAL, weight=BOLD).move_to([x_t, plot.pt(0, 0)[1] - 0.34, 0])
        lbl_c = T("Control", size=24, color=GOLD, weight=BOLD).move_to([x_c, plot.pt(0, 0)[1] - 0.34, 0])
        t_val_lbl = T("60 of 100", size=24, color=TEAL, weight=BOLD).move_to([x_t, plot.pt(0, 60)[1] + 0.28, 0])
        c_val_lbl = T("80 of 100", size=24, color=GOLD, weight=BOLD).move_to([x_c, plot.pt(0, 80)[1] + 0.28, 0])
        tag = scope_tag("schematic").move_to([4.12, -3.22, 0])

        # Subtle vertical shimmer between y(60) and y(80) moving once slowly
        y60 = plot.pt(0, 60)[1]
        y80 = plot.pt(0, 80)[1]
        shimmer = Line([x_t + 0.56, y60, 0], [x_t + 0.56, y60 + 0.08, 0], color=NEUTRAL_WHITE, stroke_width=3.0).set_opacity(0.45)
        shimmer._t = 0.0

        def glide(m, dt):
            m._t += dt
            frac = min(1.0, m._t / 4.2)
            cy = y60 + frac * (y80 - y60)
            m.put_start_and_end_on([x_t + 0.56, max(y60, cy - 0.14), 0], [x_t + 0.56, min(y80, cy + 0.06), 0])

        shimmer.add_updater(glide)
        return VGroup(g_t, g_c, mk_t, mk_c, plot, bar_t, bar_c, lbl_t, lbl_c, t_val_lbl, c_val_lbl, tag, shimmer)


# ------------------------------------------------------------------ S09: College answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        # Compact grids tucked left to leave clean space for arithmetic
        g_t = make_grid(TREATED_SEVS, [-4.15, 0.45, 0], TEAL, side=1.68, dot_r=0.048, title="Treated", title_pos=UP)
        g_c = make_grid(CONTROL_SEVS, [-4.15, -1.85, 0], GOLD, side=1.68, dot_r=0.048, title="Control", title_pos=DOWN)
        mk_t = VGroup(*[make_worsened_marker(g_t.dots[i], size=0.056) for i in sorted(TREATED_W60)])
        mk_c = VGroup(*[make_worsened_marker(g_c.dots[i], size=0.056) for i in sorted(CONTROL_W80)])

        plot = make_bar_chart(box=(-1.85, 1.95, -1.75, 1.85), show_grid_ticks=True)
        x_t, x_c = plot.pt(1.0, 0)[0], plot.pt(2.1, 0)[0]
        bar_w = 0.86
        bar_t = bar_rect(plot, x_t, bar_w, 60, TEAL)
        bar_c = bar_rect(plot, x_c, bar_w, 80, GOLD)
        lbl_t = T("Treated", size=22, color=TEAL, weight=BOLD).move_to([x_t, plot.pt(0, 0)[1] - 0.34, 0])
        lbl_c = T("Control", size=22, color=GOLD, weight=BOLD).move_to([x_c, plot.pt(0, 0)[1] - 0.34, 0])
        t_val_lbl = T("60", size=24, color=TEAL, weight=BOLD).move_to([x_t, plot.pt(0, 60)[1] + 0.24, 0])
        c_val_lbl = T("80", size=24, color=GOLD, weight=BOLD).move_to([x_c, plot.pt(0, 80)[1] + 0.24, 0])
        tag = scope_tag("schematic")

        self.add(badge, g_t, g_c, mk_t, mk_c, plot, bar_t, bar_c, lbl_t, lbl_c, t_val_lbl, c_val_lbl, tag)

        # GREEN bracket locks between 80 and 60 on "Yes"
        self.at("yes")
        y60 = plot.pt(0, 60)[1]
        y80 = plot.pt(0, 80)[1]
        bracket = make_vbracket(x_t + 0.48, y60, y80, color=GREEN, tick=0.16, stroke=4.2)
        self.play(Create(bracket), run_time=0.6)

        # Arithmetic line 1 builds token by token
        self.at("80 minus 60")
        eq1 = VGroup(
            M("80", size=34, color=GOLD),
            M("−", size=34, color=TEXT),
            M("60", size=34, color=TEAL),
            M("=", size=34, color=TEXT),
            M("20", size=34, color=GREEN),
        ).arrange(RIGHT, buff=0.18).move_to([4.15, 0.72, 0])
        eq1_sub = T("fewer per 100", size=26, color=GREEN, weight=BOLD).next_to(eq1, DOWN, buff=0.14)
        self.play(FadeIn(eq1[:3], shift=RIGHT * 0.1), run_time=0.7)

        self.at("20 fewer")
        self.play(FadeIn(eq1[3:], shift=RIGHT * 0.1), FadeIn(eq1_sub, shift=UP * 0.08), run_time=0.65)

        # Arithmetic line 2 on "80 percent versus 60 percent"
        self.at("thats 80 percent")
        eq2 = VGroup(
            M("80%", size=30, color=GOLD),
            M("−", size=30, color=TEXT),
            M("60%", size=30, color=TEAL),
            M("=", size=30, color=TEXT),
            M("20", size=30, color=GREEN),
        ).arrange(RIGHT, buff=0.14).move_to([4.15, -0.78, 0])
        eq2_sub = T("percentage points", size=24, color=GREEN, weight=BOLD).next_to(eq2, DOWN, buff=0.14)
        self.play(FadeIn(eq2, shift=UP * 0.1), FadeIn(eq2_sub, shift=UP * 0.08), run_time=0.9)

        # Pulse the 60 WHITE markers in TEAL grid while arithmetic fades
        self.at("even though most treated")
        note = T("Most treated still worsened,\nyet the gap is lower risk.", size=26, color=TEXT, line_spacing=0.95)
        note.move_to([4.15, 0.0, 0])
        self.play(
            FadeOut(eq1), FadeOut(eq1_sub), FadeOut(eq2), FadeOut(eq2_sub),
            FadeIn(note, shift=UP * 0.1),
            mk_t.animate.scale(1.22),
            run_time=0.75,
        )
        self.play(mk_t.animate.scale(1.0 / 1.22), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S10: Graduate checks (HOP 2 -> 3)
class S10GradChecks(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Starts at College so hop to Graduate is seen
        g_t = make_grid(TREATED_SEVS, [-3.05, 0.65, 0], TEAL, side=2.04, dot_r=0.058, title="Treated", title_pos=LEFT)
        g_c = make_grid(CONTROL_SEVS, [-3.05, -1.68, 0], GOLD, side=2.04, dot_r=0.058, title="Control", title_pos=LEFT)

        assign_list = make_assignment_list([1.85, 2.38, 0])
        assign_list.rows.set_opacity(0.0)  # Hidden while opaque lock is shut
        lock = make_purple_lock([1.85, 2.38, 0])
        score_bar = make_score_bar([4.85, -0.55, 0], level=0.55)
        tag = scope_tag("schematic")

        self.add(badge, g_t, g_c, assign_list, lock, score_bar, tag)

        # Hop to Graduate on "what could fool"
        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # Identify several severe (BLUE_GRAY) dots in the TEAL grid to drop out
        severe_indices = np.argsort(TREATED_SEVS)[-14:][::-1].tolist()
        placeholders = VGroup()
        drop_dots = []
        orig_positions = []
        for idx in severe_indices:
            d = g_t.dots[idx]
            orig_positions.append(d.get_center().copy())
            drop_dots.append(d)
            ph = DashedVMobject(Circle(radius=0.068, stroke_color=CORAL_RED, stroke_width=2.0).move_to(d.get_center()), num_dashes=6)
            ph.layout_ok = True
            placeholders.add(ph)

        self.at("drop out over side effects")
        # Flash CORAL_RED and slide out right, leaving dashed placeholders
        self.play(*[d.animate.set_color(CORAL_RED) for d in drop_dots], run_time=0.45)
        self.add(placeholders)
        slide_anims = [
            d.animate.move_to([0.35 + (i % 4) * 0.34, 0.95 - (i // 4) * 0.32, 0])
            for i, d in enumerate(drop_dots)
        ]
        unknown_lbl = T("outcome unknown", size=24, color=CORAL_RED, weight=BOLD).move_to([0.85, -0.55, 0])
        fake_lbl = boxed_label("fake benefit?", color=CORAL_RED, size=24, box=(2.25, 0.54), pad=0.10)
        fake_lbl.move_to([0.85, -1.25, 0])
        self.play(*slide_anims, FadeIn(unknown_lbl), FadeIn(fake_lbl), run_time=1.45, rate_func=smooth)

        # Follow every patient: dots return to exact original slots
        self.at("follow every patient")
        return_anims = [
            d.animate.move_to(orig_positions[i]).set_color(sev_color(TREATED_SEVS[severe_indices[i]]))
            for i, d in enumerate(drop_dots)
        ]
        kept_lbl = boxed_label("analyzed as assigned", color=GREEN, size=24, box=(3.05, 0.54), pad=0.10)
        kept_lbl.move_to([1.35, -0.55, 0])
        self.play(
            *return_anims,
            FadeOut(placeholders),
            FadeOut(unknown_lbl, run_time=0.35),
            FadeOut(fake_lbl, run_time=0.35),
            run_time=1.0,
            rate_func=smooth,
        )
        self.play(FadeIn(kept_lbl, shift=UP * 0.1), run_time=0.45)

        # Side effects crack the PURPLE lock ("blinding broken"), clear previous pill, reveal assignment list & tilt score bar
        self.at("reveal who got the drug")
        lc = lock.cover.get_center()
        crack = VMobject(color=CORAL_RED, stroke_width=4.8)
        crack.set_points_as_corners([
            lc + np.array([-0.55, 0.62, 0]),
            lc + np.array([-0.22, 0.22, 0]),
            lc + np.array([0.08, 0.05, 0]),
            lc + np.array([-0.12, -0.25, 0]),
            lc + np.array([0.24, -0.62, 0]),
        ])
        crack.layout_ok = True
        spark_dirs = [
            np.array([-0.75, 0.85, 0]), np.array([0.55, 0.82, 0]),
            np.array([0.95, 0.22, 0]), np.array([-0.92, -0.18, 0]),
            np.array([0.62, -0.82, 0]), np.array([-0.55, -0.85, 0]),
        ]
        sparks = VGroup()
        for d in spark_dirs:
            sp = Line(lc + d * 0.28, lc + d * 0.72, color=CORAL_RED, stroke_width=3.8)
            sp.layout_ok = True
            sparks.add(sp)
        broken_lbl = T("blinding broken", size=24, color=CORAL_RED, weight=BOLD).next_to(assign_list.card, DOWN, buff=0.18)
        bias_arr = Arrow(assign_list.card.get_right() + RIGHT * 0.06, score_bar.bar_bg.get_top() + UP * 0.12,
                         buff=0, color=CORAL_RED, stroke_width=3.8, max_tip_length_to_length_ratio=0.16)
        self.play(
            FadeOut(kept_lbl, run_time=0.28),
            Create(crack, run_time=0.32),
            FadeIn(sparks, run_time=0.22),
        )
        self.play(
            FadeOut(sparks, run_time=0.28),
            FadeOut(crack, run_time=0.28),
            FadeOut(lock, run_time=0.36),
            assign_list.rows.animate.set_opacity(1.0),
            FadeIn(broken_lbl),
            GrowArrow(bias_arr),
            run_time=0.65,
        )

        # Tilt/shift Rater score bar when narrator says "tilting ratings"
        self.at("tilting")
        self.play(
            score_bar.marker.animate.shift(UP * 0.34),
            score_bar.fill.animate.stretch(1.42, 1, about_edge=DOWN),
            score_bar.bar_bg.animate.set_stroke(CORAL_RED),
            run_time=0.55,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------ S11: Graduate limits
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Horizontal schematic effect line (no numbers)
        axis_y = -0.15
        x_left, x_right = -3.6, 5.4
        axis_line = Line([x_left, axis_y, 0], [x_right, axis_y, 0], color=TEXT, stroke_width=3.0)
        zero_x = 0.2
        zero_line = DashedLine([zero_x, -1.85, 0], [zero_x, 1.55, 0], color=NEUTRAL_WHITE, stroke_width=2.8)
        zero_line.layout_ok = True
        zero_lbl = T("No effect", size=24, color=NEUTRAL_WHITE, weight=BOLD).next_to(zero_line, UP, buff=0.14)
        benefit_lbl = T("benefit →", size=24, color=GREEN).move_to([3.85, -1.45, 0])

        # ValueTrackers for dot position and half-width of plausible range
        est_x = ValueTracker(2.35)
        half_w = ValueTracker(0.95)

        range_bar = always_redraw(lambda: Line(
            [est_x.get_value() - half_w.get_value(), axis_y, 0],
            [est_x.get_value() + half_w.get_value(), axis_y, 0],
            color=GREEN, stroke_width=7.0,
        ))
        est_dot = always_redraw(lambda: Dot([est_x.get_value(), axis_y, 0], radius=0.15, color=GREEN))
        range_lbl = T("plausible range", size=24, color=GREEN, weight=BOLD).move_to([2.35, 0.55, 0])

        self.add(badge, axis_line, zero_line, zero_lbl, benefit_lbl, range_bar, est_dot, range_lbl, tag)

        # Jitter dot smoothly within its range
        self.at("chance can create a gap")
        self.play(est_x.animate.set_value(2.75), run_time=0.55, rate_func=smooth)
        self.play(est_x.animate.set_value(1.95), run_time=0.65, rate_func=smooth)
        self.play(est_x.animate.set_value(2.35), run_time=0.45, rate_func=smooth)

        self.at("researchers report a range")
        self.play(range_bar.animate.set_stroke(width=9.5), est_x.animate.set_value(2.55), run_time=1.2, rate_func=smooth)
        self.play(range_bar.animate.set_stroke(width=7.0), est_x.animate.set_value(2.35), run_time=1.2, rate_func=smooth)

        # Dot moves onto No effect and range widens across both sides
        self.at("no gap is not proof")
        small_lbl = boxed_label("small or short trial", color=GOLD, size=24, box=(2.85, 0.52), pad=0.10)
        small_lbl.move_to([0.95, -2.45, 0])
        self.play(
            est_x.animate.set_value(zero_x),
            half_w.animate.set_value(2.25),
            range_lbl.animate.move_to([zero_x, 0.55, 0]),
            FadeIn(small_lbl, shift=UP * 0.1),
            run_time=1.35,
            rate_func=smooth,
        )
        # Keep the estimate wandering gently across the widened range while explaining small/short trials
        self.play(est_x.animate.set_value(zero_x + 0.55), run_time=2.4, rate_func=smooth)
        self.play(est_x.animate.set_value(zero_x - 0.35), run_time=2.4, rate_func=smooth)
        self.play(est_x.animate.set_value(zero_x), run_time=1.8, rate_func=smooth)

        # Cohort block reappears at left ("People studied") with dim unlike dots outside
        self.at("people like those enrolled")
        cohort = make_cohort_block([-4.75, -0.65, 0], sevs=_SEV[:60], cols=6, rows=10, w=1.25, h=1.95, dot_r=0.05)
        cohort_lbl = T("People studied", size=24, color=TEXT, weight=BOLD).next_to(cohort.frame, DOWN, buff=0.16)
        unlike_dots = VGroup(*[
            Dot([-5.8 + (i % 2) * 0.28, -1.8 + (i // 2) * 0.42, 0], radius=0.072, color=GREY).set_opacity(0.35)
            for i in range(6)
        ])
        for d in unlike_dots:
            d.layout_ok = True
        self.play(
            FadeIn(cohort, shift=RIGHT * 0.15),
            FadeIn(cohort_lbl),
            FadeIn(unlike_dots),
            run_time=0.8,
        )
        self.finish()


# ------------------------------------------------------------------ S12: Graduate enabled
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        emblem = make_compact_emblem([-2.75, -0.35, 0])
        emblem[2].mark.set_opacity(1.0)  # Show '?' inside the amber coin
        tag = scope_tag("schematic")

        # Neutral collector bracket joining both grids so connectors originate from the RCT as a whole
        bx = -1.78
        spine = VGroup(
            Line([bx - 0.14, 0.57, 0], [bx, 0.57, 0], color=SLATE_WHITE, stroke_width=2.6),
            Line([bx - 0.14, -1.27, 0], [bx, -1.27, 0], color=SLATE_WHITE, stroke_width=2.6),
            Line([bx, 0.57, 0], [bx, -1.27, 0], color=SLATE_WHITE, stroke_width=2.6),
            Dot([bx, -0.35, 0], radius=0.06, color=SLATE_WHITE),
        )
        hub = np.array([bx, -0.35, 0.0])
        self.add(badge, emblem, spine, tag)

        cap_pos = np.array([1.18, 0.95, 0])
        vial_pos = np.array([1.18, -1.25, 0])

        cap = make_capsule(color=GREEN, scale=0.98).move_to(cap_pos)
        cap_lbl = T("folic acid: defect prevention", size=26, color=TEXT).next_to(cap, RIGHT, buff=0.28)
        line1 = Line(hub, cap.get_left() + LEFT * 0.16, color=GREEN, stroke_width=2.6)

        vial = make_vial(color=TEAL, scale=0.92).move_to(vial_pos)
        vial_lbl = T("surfactant: preterm infants", size=26, color=TEXT).next_to(vial, RIGHT, buff=0.28)
        line2 = Line(hub, vial.get_left() + LEFT * 0.16, color=TEAL, stroke_width=2.6)

        g1 = VGroup(line1, cap, cap_lbl)
        g2 = VGroup(line2, vial, vial_lbl)

        self.at("folic acid")
        self.play(Create(line1), FadeIn(cap, shift=LEFT * 0.12), FadeIn(cap_lbl, shift=LEFT * 0.12), run_time=0.65)

        self.at("surfactant")
        self.play(Create(line2), FadeIn(vial, shift=LEFT * 0.12), FadeIn(vial_lbl, shift=LEFT * 0.12), run_time=0.65)

        self.wait(0.8)
        self.play(FadeOut(g1), FadeOut(g2), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S13: Close (full HopLadder)
class S13Close(SpokenScene):
    def construct(self):
        # Corner badge starts on screen and grows into full HopLadder at frame left
        badge = level_badge(3)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.92,
            y_bottom=-2.45,
            spacing=1.28,
            text_w=6.05,
            hex_h=0.68,
            level_size=22,
            title_size=22,
        )

        # Compact right-hand summary: original two grids + 60-vs-80 bar chart with GREEN bracket
        g_t = make_grid(TREATED_SEVS, [1.80, 1.35, 0], TEAL, side=1.22, dot_r=0.034, title="Treated", title_pos=UP)
        g_c = make_grid(CONTROL_SEVS, [1.80, -1.05, 0], GOLD, side=1.22, dot_r=0.034, title="Control", title_pos=DOWN)

        plot = make_bar_chart(box=(3.88, 6.02, -1.55, 1.35), show_grid_ticks=True)
        if plot.ylabel is not None:
            plot.ylabel.move_to([4.62, 1.88, 0])
        x_t, x_c = plot.pt(1.0, 0)[0], plot.pt(2.1, 0)[0]
        bar_w = 0.68
        bar_t = bar_rect(plot, x_t, bar_w, 60, TEAL)
        bar_c = bar_rect(plot, x_c, bar_w, 80, GOLD)
        y60 = plot.pt(0, 60)[1]
        y80 = plot.pt(0, 80)[1]
        bracket = make_vbracket(x_t + 0.39, y60, y80, color=GREEN, tick=0.14, stroke=3.8)
        right_pic = VGroup(g_t, g_c, plot, bar_t, bar_c, bracket)

        self.add(badge, right_pic)

        # Exact single-word cues from TASK.md
        self.at("randomized")
        self.play(ReplacementTransform(badge, lad), run_time=0.65)
        f0 = lad.fill(0, "Assign groups by chance")
        self.play(FadeIn(f0, shift=RIGHT * 0.1), run_time=0.45)

        self.at("let")
        f1 = lad.fill(1, "Use controls and blinding")
        self.play(FadeIn(f1, shift=RIGHT * 0.1), run_time=0.45)

        self.at("fair")
        f2 = lad.fill(2, "Estimate effects from group differences")
        self.play(FadeIn(f2, shift=RIGHT * 0.1), run_time=0.45)

        self.at("so")
        f3 = lad.fill(3, "Check bias and uncertainty")
        self.play(FadeIn(f3, shift=RIGHT * 0.1), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S14: End card
class S14End(EndCard):
    LINE = "Randomized trials let chance pick fair groups,\nso their difference estimates what a treatment does."
