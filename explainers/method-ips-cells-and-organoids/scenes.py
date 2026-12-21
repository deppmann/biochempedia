# =============================================================================
# iPS Cells and Organoids — Ladder Film (method-ips-cells-and-organoids-ladder)
# =============================================================================
#
# COLOUR MAP (one distinct colour per concept, kept across every scene):
#   SKIN   = "#8E96A4"   flat skin cells (starting somatic cells)
#   IPS    = GOLD        (#D4A843) induced pluripotent stem cells (iPS cells)
#   TF     = BLUE        (#58C4DD) transcription factors
#   SIGNAL = "#A874F8"   purple — added guiding signals
#   PROG   = TEAL        (#3FB8C0) dividing progenitors (inner ring)
#   SPEC   = "#FF7A2F"   vivid orange — specialized cells (outer layer)
#   DRUG   = "#F038A8"   bright magenta — test drug ONLY (never used elsewhere)
#   DNA    = TEXT        (#E8EAF0) off-white DNA track, genome bracket, dish rims
#   ACCENT = WHITE       neutral highlights, reset arrow, dividing outlines
#
# WORLD picture carried across scenes:
#   A circular glass culture dish seen from above (dark interior, pale rim)
#   holding cells that transform: flat GRAY skin cells -> round GOLD iPS cell
#   -> hollow TEAL/ORANGE brain organoid cross-section -> paired untreated /
#   treated dishes -> division trees -> donor-control pairs -> tissue limits
#   -> full HopLadder close.
#
# PER-SCENE CHANGE SUMMARY (what moves and what drives it):
#   s00_g7_hook       6 GRAY skin cells glide into the central dish; '?' chip rises.
#   s01_title         Standard TitleCard.
#   s02_g7_analogy    Skin cell moves to center; white reset arrow sweeps; cell rounds
#                     into GOLD iPS sphere while DNA coil stays intact; 3 lineage
#                     outlines fan out and fade; PURPLE signal washes in; sphere
#                     divides into a cluster (1->2->4->8->12) and starts to arrange.
#   s03_hs_reprogram  Hex hops G7->HS. Zoomed nucleus shows 12-bar DNA track; skin
#                     bars glow, 4 BLUE TF dots land, bars switch to stem-cell pattern;
#                     bracket marks unchanged genome as cell rounds to GOLD.
#   s04_hs_selforg    GOLD cell divides into 14-cell clump; neighbor links flicker;
#                     PURPLE pulses wash over; cells sort themselves (computed polar
#                     targets) into hollow TEAL inner ring + ORANGE outer ring.
#   s05_hs_uses       Organoid shifts left; 3 schematic lab objects appear one per
#                     clause (multi-well plate+dropper, virus dish, folding ball).
#   s06_col_readout   Hex hops HS->College. Cells glow from within; zoom window with
#                     running clock shows 1 TEAL progenitor dividing 1->2->4, counter
#                     ticks with each division, daughters turn ORANGE and stop.
#   s07_col_predict   Two dishes (untreated vs treated). MAGENTA drug dots fall into
#                     treated dish and shrink its organoid. Matched clock windows
#                     step 3 divisions (left) vs 1 division (right). Question card.
#   s08_pause         PredictPause holding both dishes, clock windows, counters, and
#                     question with 4.5 s countdown ring. No totals shown.
#   s09_col_answer    Dishes shrink to top icons; two binary division trees branch
#                     1->2->4->8 (untreated, turns ORANGE) vs 1->2 (treated). Equation
#                     8 / 2 = 4 and '1/4 as many cells' build as spoken.
#   s10_grad_controls Hex hops College->Grad. Matched pair grows normally, then batch
#                     suspect case shrinks both, then Donor A (shrinks) vs Donor B
#                     (no shrink) pairs appear with neutral outlines.
#   s11_grad_limits   Organoid dish left; 3 missing items appear & dim right (vessels,
#                     immune dots, distant organ nodes); dashed arrow to native
#                     tissue strip and animal model text badge.
#   s12_grad_enabled  3 small schematic examples replace each other: Zika smaller
#                     organoid vs outline, mini-intestine with rare ORANGE sensor,
#                     human vs other ape layered spheres.
#   s13_close         Badge grows into full HopLadder (here=3); rungs fill upward
#                     on exact cues; dish recap traces GRAY -> GOLD -> organoid.
#   s14_end           Standard EndCard with exact take-home line.
# =============================================================================

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Colour Map
SKIN = "#8E96A4"     # flat skin cells
IPS = GOLD           # #D4A843 induced pluripotent stem cells
TF = BLUE            # #58C4DD transcription factors
SIGNAL = "#A874F8"   # purple: added guiding signals
PROG = TEAL          # #3FB8C0 dividing progenitors
SPEC = "#FF7A2F"     # vivid orange: specialized cells
DRUG = "#F038A8"     # bright magenta: test drug ONLY
DNA_COL = TEXT       # off-white DNA track, genome bracket, dish rims

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Shared Helpers
def level_badge(level_index=0):
    """Mini hop ladder in top-left corner: x in [-6.3, -3.6], y in [1.7, 3.5].
    Four rungs (simplest at bottom). Current rung in GOLD, Hex standing on it,
    level name to its right in GOLD bold size 32.
    """
    x_mid = -5.95
    half = 0.20
    y0 = 1.92
    sp = 0.42
    n = 4
    top_y = y0 + (n - 1) * sp

    rails = VGroup(
        Line([x_mid - half, y0 - 0.14, 0], [x_mid - half, top_y + 0.18, 0], color=TEXT, stroke_width=3.2),
        Line([x_mid + half, y0 - 0.14, 0], [x_mid + half, top_y + 0.18, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x_mid - half, y0 + i * sp, 0], [x_mid + half, y0 + i * sp, 0], color=TEXT, stroke_width=4.0)
        for i in range(n)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    def rung_y(i):
        return y0 + i * sp

    gold_bar = Line(
        [x_mid - half * 0.85, rung_y(level_index), 0],
        [x_mid + half * 0.85, rung_y(level_index), 0],
        color=GOLD, stroke_width=5.0,
    )
    gold_bar.layout_ok = True

    hx = hex_mascot(0.36)
    hx.layout_ok = True
    hx.move_to([x_mid, rung_y(level_index) + hx.height / 2 + 0.03, 0])

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x_mid + half + 0.22, (y0 + top_y) / 2, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_bar, hx, label)
    g.gold_bar = gold_bar
    g.hx = hx
    g.label = label
    g.rung_y = rung_y
    g.x_mid = x_mid
    g.half = half
    return g


def hop_badge(scene, badge, new_level):
    """Animate Hex hopping up one rung on the level badge and swap the level label."""
    target_y = badge.rung_y(new_level)
    new_hx_pos = np.array([badge.x_mid, target_y + badge.hx.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([badge.x_mid + badge.half + 0.22, badge.label.get_center()[1], 0], aligned_edge=LEFT)
    old_label = badge.label

    scene.play(
        badge.hx.animate(path_arc=-1.0).move_to(new_hx_pos),
        badge.gold_bar.animate.move_to([badge.x_mid, target_y, 0]),
        FadeOut(old_label, run_time=0.22),
        run_time=0.58,
        rate_func=smooth,
    )
    badge.label = new_label
    badge.add(new_label)
    scene.play(FadeIn(new_label), run_time=0.25)
    scene.play(badge.hx.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.18)


def make_dish(radius=2.1, center=ORIGIN, stroke_w=4.0, fill_opacity=0.55):
    """Circular glass culture dish seen from above."""
    outer = Circle(radius=radius, stroke_color=TEXT, stroke_width=stroke_w,
                   fill_color="#233046", fill_opacity=fill_opacity).move_to(center)
    rim = Circle(radius=radius * 0.94, stroke_color=GREY, stroke_width=2.0,
                 stroke_opacity=0.65, fill_opacity=0).move_to(center)
    rim.layout_ok = True
    g = VGroup(outer, rim)
    g.outer = outer
    g.rim = rim
    g.r = radius
    return g


def make_skin_cell(width=0.95, height=0.42, angle=0.0, pos=ORIGIN, color=SKIN):
    """Flat spindle-shaped skin cell with a small dark nucleus."""
    body = Ellipse(width=width, height=height, stroke_color=color, stroke_width=2.5,
                   fill_color=color, fill_opacity=0.48)
    nuc = Ellipse(width=width * 0.36, height=height * 0.48, stroke_color=TEXT, stroke_width=1.4,
                  fill_color=BG, fill_opacity=0.55)
    g = VGroup(body, nuc).rotate(angle).move_to(pos)
    g.body = body
    g.nuc = nuc
    return g


def make_dna_coil(center=ORIGIN, width=0.52, height=0.24, color=DNA_COL, stroke_w=2.4):
    """Simple schematic wavy DNA strand (no molecular structure)."""
    xs = np.linspace(-width / 2, width / 2, 32)
    ys = (height / 2) * np.sin(2.5 * PI * xs / width)
    pts = [np.array([center[0] + x, center[1] + y, 0.0]) for x, y in zip(xs, ys)]
    s = VMobject(stroke_color=color, stroke_width=stroke_w, fill_opacity=0)
    s.set_points_smoothly(pts)
    return s


def make_organoid(center=ORIGIN, outer_r=1.55, seed=7, n_prog=12, n_spec=20,
                  prog_color=PROG, spec_color=SPEC, cavity_fill="#101824"):
    """Schematic brain organoid cross-section: fluid-filled cavity, inner TEAL
    progenitor ring, outer ORANGE specialized cell layer.
    """
    rng = np.random.default_rng(seed)
    cav_r = outer_r * 0.36
    prog_r = outer_r * 0.54
    spec_r = outer_r * 0.80

    halo = Circle(radius=outer_r, stroke_color=spec_color, stroke_width=2.2,
                  stroke_opacity=0.55, fill_color=spec_color, fill_opacity=0.07).move_to(center)
    cavity = Circle(radius=cav_r, stroke_color=prog_color, stroke_width=2.0,
                    stroke_opacity=0.75, fill_color=cavity_fill, fill_opacity=0.95).move_to(center)

    progs = VGroup()
    p_rad = max(0.08, outer_r * 0.115)
    for i in range(n_prog):
        a = TAU * i / n_prog + rng.uniform(-0.07, 0.07)
        rr = prog_r + rng.uniform(-0.03, 0.03) * outer_r
        pos = np.array(center) + np.array([rr * np.cos(a), rr * np.sin(a), 0.0])
        c = Circle(radius=p_rad, stroke_color=prog_color, stroke_width=1.8,
                   fill_color=prog_color, fill_opacity=0.80).move_to(pos)
        progs.add(c)

    specs = VGroup()
    s_rad = max(0.07, outer_r * 0.105)
    for i in range(n_spec):
        a = TAU * i / n_spec + rng.uniform(-0.06, 0.06)
        rr = spec_r + rng.uniform(-0.04, 0.04) * outer_r
        pos = np.array(center) + np.array([rr * np.cos(a), rr * np.sin(a), 0.0])
        c = Circle(radius=s_rad, stroke_color=spec_color, stroke_width=1.6,
                   fill_color=spec_color, fill_opacity=0.72).move_to(pos)
        specs.add(c)

    g = VGroup(halo, specs, progs, cavity)
    g.halo = halo
    g.cavity = cavity
    g.progs = progs
    g.specs = specs
    return g


def make_clock(center=ORIGIN, radius=0.30, hand_angle_tracker=None, color=TEXT):
    """Minimal clock icon with rotating minute hand driven by ValueTracker."""
    face = Circle(radius=radius, stroke_color=color, stroke_width=2.4,
                  fill_color=BG, fill_opacity=0.92).move_to(center)
    ticks = VGroup(*[
        Line(
            np.array(center) + np.array([radius * 0.78 * np.cos(a), radius * 0.78 * np.sin(a), 0]),
            np.array(center) + np.array([radius * 0.94 * np.cos(a), radius * 0.94 * np.sin(a), 0]),
            stroke_color=GREY, stroke_width=1.6,
        )
        for a in [0, PI / 2, PI, 3 * PI / 2]
    ])
    c = np.array(center, dtype=float)
    if hand_angle_tracker is None:
        hand = Line(c, c + UP * radius * 0.65, stroke_color=GOLD, stroke_width=2.8)
    else:
        hand = always_redraw(lambda: Line(
            c,
            c + radius * 0.65 * np.array([
                np.sin(hand_angle_tracker.get_value()),
                np.cos(hand_angle_tracker.get_value()),
                0.0,
            ]),
            stroke_color=GOLD, stroke_width=2.8,
        ))
    pin = Dot(c, radius=0.03, color=TEXT)
    g = VGroup(face, ticks, hand, pin)
    g.hand = hand
    return g


def make_predict_backdrop():
    """Shared static/final state for S07ColPredict -> S08Pause."""
    badge = level_badge(2)
    stag = T("schematic", size=24, color=GREY).move_to([-5.65, -3.32, 0])

    # Left: untreated (shifted right so 'untreated' clears 'College' badge)
    dish_u = make_dish(radius=1.34, center=[-2.65, 0.88, 0])
    org_u = make_organoid(center=[-2.65, 0.88, 0], outer_r=1.02, seed=11, n_prog=10, n_spec=16)
    lab_u = T("untreated", size=28, color=TEXT, weight=BOLD).move_to([-2.65, 2.52, 0])

    # Right: treated
    dish_t = make_dish(radius=1.34, center=[3.15, 0.88, 0])
    org_t = make_organoid(center=[3.15, 0.88, 0], outer_r=0.68, seed=12, n_prog=8, n_spec=12)
    lab_t = T("treated", size=28, color=DRUG, weight=BOLD).move_to([3.15, 2.52, 0])

    # Drug dots settled in treated dish
    rng = np.random.default_rng(77)
    drug_dots = VGroup(*[
        Dot(
            point=[3.15 + rng.uniform(-0.98, 0.98), 0.88 + rng.uniform(-0.98, 0.98), 0],
            radius=0.055, color=DRUG,
        ).set_opacity(0.9)
        for _ in range(7)
    ])
    for d in drug_dots:
        d.layout_ok = True

    # Observation windows
    win_u = RoundedRectangle(corner_radius=0.14, width=4.6, height=1.55,
                             stroke_color=PROG, stroke_width=2.6, fill_color="#121822", fill_opacity=0.92).move_to([-2.65, -1.42, 0])
    clk_u = make_clock(center=[-4.40, -1.42, 0], radius=0.28)
    cnt_u = T("3 divisions", size=26, color=PROG, weight=BOLD).move_to([-1.40, -0.99, 0])
    u_row = VGroup(
        Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
        Arrow(LEFT * 0.16, RIGHT * 0.16, stroke_width=2.2, color=GREY, buff=0, max_tip_length_to_length_ratio=0.45),
        VGroup(
            Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
            Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
        ).arrange(RIGHT, buff=0.07),
        Arrow(LEFT * 0.16, RIGHT * 0.16, stroke_width=2.2, color=GREY, buff=0, max_tip_length_to_length_ratio=0.45),
        T("...", size=28, color=PROG, weight=BOLD),
    ).arrange(RIGHT, buff=0.14).move_to([-2.00, -1.69, 0])

    win_t = RoundedRectangle(corner_radius=0.14, width=4.6, height=1.55,
                             stroke_color=DRUG, stroke_width=2.6, fill_color="#121822", fill_opacity=0.92).move_to([3.15, -1.42, 0])
    clk_t = make_clock(center=[1.40, -1.42, 0], radius=0.28)
    cnt_t = T("1 division", size=26, color=SPEC, weight=BOLD).move_to([4.40, -0.99, 0])
    t_row = VGroup(
        Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
        Arrow(LEFT * 0.18, RIGHT * 0.18, stroke_width=2.2, color=GREY, buff=0, max_tip_length_to_length_ratio=0.45),
        VGroup(
            Circle(radius=0.11, color=SPEC, fill_color=SPEC, fill_opacity=0.85, stroke_width=1.5),
            Circle(radius=0.11, color=SPEC, fill_color=SPEC, fill_opacity=0.85, stroke_width=1.5),
        ).arrange(RIGHT, buff=0.09),
    ).arrange(RIGHT, buff=0.16).move_to([3.60, -1.69, 0])

    return VGroup(
        badge, stag,
        dish_u, org_u, lab_u,
        dish_t, org_t, lab_t, drug_dots,
        win_u, clk_u, cnt_u, u_row,
        win_t, clk_t, cnt_t, t_row,
    )


# =============================================================================
# S00: Hook (no level badge, per TASK.md override)
# =============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(7)
        stag = scope_tag("schematic")

        # Upper-left tissue patch behind dashed outline
        patch = VGroup(
            RoundedRectangle(corner_radius=0.25, width=1.45, height=1.05,
                             stroke_color=SPEC, stroke_width=2.2, fill_color=SPEC, fill_opacity=0.22),
            Circle(radius=0.14, color=PROG, fill_color=PROG, fill_opacity=0.4, stroke_width=1.2).shift(LEFT * 0.3 + UP * 0.15),
            Circle(radius=0.13, color=SPEC, fill_color=SPEC, fill_opacity=0.45, stroke_width=1.2).shift(RIGHT * 0.25 + DOWN * 0.12),
            Circle(radius=0.12, color=PROG, fill_color=PROG, fill_opacity=0.4, stroke_width=1.2).shift(RIGHT * 0.18 + UP * 0.22),
        ).move_to([-4.2, 1.9, 0])
        dash_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.3, width=1.8, height=1.4, stroke_color=GREY, stroke_width=2.5).move_to([-4.2, 1.9, 0]),
            num_dashes=20,
        )
        tissue_lab = T("living tissue", size=26, color=TEXT).next_to(dash_box, DOWN, buff=0.18)

        # Central glass culture dish (large, fills frame)
        dish = make_dish(radius=2.25, center=[0.1, -0.35, 0], stroke_w=4.5, fill_opacity=0.14)

        # 6 flat GRAY skin cells starting outside and gliding in
        offsets = [
            [-0.75, 0.55], [0.65, 0.65], [-0.95, -0.35],
            [0.85, -0.45], [-0.15, -0.95], [0.05, 0.12],
        ]
        angles = [0.22, -0.35, 0.55, -0.18, 0.10, -0.42]
        cells = VGroup()
        targets = []
        for (dx, dy), ang in zip(offsets, angles):
            tgt = np.array([0.1 + dx, -0.35 + dy, 0.0])
            start = tgt + np.array([rng.uniform(4.2, 5.4), rng.uniform(-0.8, 0.8), 0.0])
            c = make_skin_cell(width=0.95, height=0.40, angle=ang, pos=start, color=SKIN)
            cells.add(c)
            targets.append(tgt)

        self.add(stag)
        self.play(FadeIn(patch), Create(dish), run_time=0.8)

        self.at("hard to sample")
        self.play(Create(dash_box), FadeIn(tissue_lab, shift=UP * 0.1), patch.animate.set_opacity(0.45), run_time=0.9)

        self.at("skin cells")
        skin_lab = T("skin cells", size=28, color=SKIN, weight=BOLD).move_to([0.1, 2.30, 0])
        self.play(
            dish.outer.animate.set_fill(opacity=0.28),
            *[c.animate.move_to(t) for c, t in zip(cells, targets)],
            FadeIn(skin_lab, shift=DOWN * 0.1),
            run_time=1.8,
            rate_func=smooth,
        )

        # Gentle settling glide in dish
        self.play(
            *[c.animate.shift(RIGHT * (0.08 if i % 2 == 0 else -0.08) + UP * 0.06) for i, c in enumerate(cells)],
            run_time=0.9,
            rate_func=there_and_back,
        )

        self.at("how can scientists")
        q_circle = Circle(radius=0.58, stroke_color=GOLD, stroke_width=4.0,
                          fill_color=GOLD, fill_opacity=0.18).move_to([3.55, 0.6, 0])
        q_mark = T("?", size=52, color=GOLD, weight=BOLD).move_to(q_circle)
        q_chip = VGroup(q_circle, q_mark)
        self.play(FadeIn(q_chip, scale=0.6), run_time=0.6)
        self.play(q_chip.animate.scale(1.12), rate_func=there_and_back, run_time=0.7)
        self.finish()


# =============================================================================
# S01: Standard Title Card
# =============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "iPS Cells and Organoids"


# =============================================================================
# S02: Grade 7 Analogy — Factory reset -> iPS cell -> Organoid
# =============================================================================
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = scope_tag("schematic")
        dish = make_dish(radius=2.35, center=[0.35, -0.35, 0])

        skin_cell = make_skin_cell(width=2.1, height=0.88, angle=0.0, pos=[0.35, -0.35, 0], color=SKIN)
        dna = make_dna_coil(center=[0.35, -0.35, 0], width=0.72, height=0.34, color=DNA_COL, stroke_w=3.6)
        skin_tag = T("skin cell", size=28, color=SKIN, weight=BOLD).move_to([0.35, -3.05, 0])

        # Circular reset arrow
        reset_arc = Arc(radius=1.42, start_angle=PI / 2, angle=-TAU * 0.85,
                        arc_center=[0.35, -0.35, 0], stroke_color=TEXT, stroke_width=4.5)
        reset_tip = Triangle(fill_color=TEXT, fill_opacity=1.0, stroke_width=0).scale(0.16)
        end_pt = reset_arc.get_end()
        reset_tip.rotate(-PI / 2).move_to(end_pt)
        reset_arrow = VGroup(reset_arc, reset_tip)

        self.add(badge, stag, dish, skin_cell, dna, skin_tag)

        self.at("reset")
        self.play(Create(reset_arc), FadeIn(reset_tip), run_time=1.0, rate_func=smooth)

        self.at("induced pluripotent")
        full_name = T("induced pluripotent stem cell", size=28, color=IPS, weight=BOLD).move_to([0.35, 2.45, 0])
        ips_circle = Circle(radius=0.88, stroke_color=IPS, stroke_width=4.5,
                            fill_color=IPS, fill_opacity=0.38).move_to([0.35, -0.35, 0])
        ips_tag = T("iPS cell", size=30, color=IPS, weight=BOLD).move_to([0.35, -3.05, 0])
        self.play(
            FadeIn(full_name, shift=DOWN * 0.1),
            Transform(skin_cell.body, ips_circle),
            skin_cell.nuc.animate.become(
                Circle(radius=0.45, stroke_color=DNA_COL, stroke_width=1.8,
                       fill_color=BG, fill_opacity=0.55).move_to([0.35, -0.35, 0])
            ),
            swap(skin_tag, ips_tag, run_time=0.7),
            run_time=1.4,
        )

        self.at("factory reset")
        self.play(Rotate(reset_arrow, angle=-TAU * 0.85, about_point=[0.35, -0.35, 0]),
                  run_time=1.8, rate_func=smooth)

        self.at("keeps its DNA")
        dna_lab = T("DNA kept", size=26, color=DNA_COL, weight=BOLD).move_to([3.85, -0.35, 0])
        self.play(
            dna.animate.scale(1.22).set_stroke(color=WHITE, width=4.4),
            FadeIn(dna_lab, shift=LEFT * 0.1),
            run_time=0.65,
            rate_func=there_and_back,
        )
        dna.set_stroke(color=DNA_COL, width=3.2)
        self.play(FadeOut(reset_arrow), FadeOut(full_name), run_time=0.45)

        self.at("any body cell type")
        # Three faint schematic outlines fanning out (nerve, gut-lining, muscle)
        nerve_icon = VGroup(
            Circle(radius=0.22, stroke_color=TEXT, stroke_width=2.2, fill_opacity=0.08),
            Line([0.22, 0, 0], [0.75, 0, 0], stroke_color=TEXT, stroke_width=2.2),
            Line([0.75, 0, 0], [0.95, 0.16, 0], stroke_color=TEXT, stroke_width=1.8),
            Line([0.75, 0, 0], [0.95, -0.16, 0], stroke_color=TEXT, stroke_width=1.8),
        ).move_to([4.05, 1.15, 0])
        nerve_lab = T("nerve", size=24, color=TEXT).next_to(nerve_icon, DOWN, buff=0.10)
        nerve_g = VGroup(nerve_icon, nerve_lab)

        gut_icon = RoundedRectangle(corner_radius=0.12, width=0.9, height=0.44,
                                    stroke_color=TEXT, stroke_width=2.2, fill_opacity=0.08).move_to([4.1, -0.35, 0])
        gut_lab = T("gut lining", size=24, color=TEXT).next_to(gut_icon, DOWN, buff=0.10)
        gut_g = VGroup(gut_icon, gut_lab)

        muscle_icon = Ellipse(width=1.0, height=0.32, stroke_color=TEXT, stroke_width=2.2,
                              fill_opacity=0.08).move_to([4.05, -1.75, 0])
        muscle_lab = T("muscle", size=24, color=TEXT).next_to(muscle_icon, DOWN, buff=0.10)
        muscle_g = VGroup(muscle_icon, muscle_lab)

        fan_lines = VGroup(
            Line([1.28, 0.0, 0], [3.25, 1.10, 0], stroke_color=GREY, stroke_width=2.0),
            Line([1.30, -0.35, 0], [3.45, -0.35, 0], stroke_color=GREY, stroke_width=2.0),
            Line([1.28, -0.70, 0], [3.35, -1.70, 0], stroke_color=GREY, stroke_width=2.0),
        )
        self.play(
            FadeOut(dna_lab),
            Create(fan_lines),
            FadeIn(nerve_g, shift=RIGHT * 0.2),
            FadeIn(gut_g, shift=RIGHT * 0.2),
            FadeIn(muscle_g, shift=RIGHT * 0.2),
            run_time=1.3,
        )

        self.at("guided")
        sig_ring = Circle(radius=1.18, stroke_color=SIGNAL, stroke_width=5.0,
                          fill_color=SIGNAL, fill_opacity=0.18).move_to([0.35, -0.35, 0])
        self.play(
            FadeOut(fan_lines), FadeOut(nerve_g), FadeOut(gut_g), FadeOut(muscle_g),
            FadeIn(sig_ring, scale=0.8),
            run_time=0.65,
        )
        self.play(sig_ring.animate.scale(1.55).set_stroke(opacity=0.0).set_fill(opacity=0.0), run_time=0.95)
        self.remove(sig_ring)

        self.at("grow into organoids")
        # Divide from 1 sphere into a cluster of 12 cells arranging around a center
        rng = np.random.default_rng(19)
        cluster = VGroup()
        angles = np.linspace(0, TAU, 12, endpoint=False)
        for i, a in enumerate(angles):
            rr = 0.62 if i % 2 == 0 else 1.05
            col = PROG if i % 2 == 0 else SPEC
            pos = np.array([0.35 + rr * np.cos(a), -0.35 + rr * np.sin(a), 0.0])
            c = Circle(radius=0.22, stroke_color=col, stroke_width=2.0,
                       fill_color=col, fill_opacity=0.80).move_to([0.35, -0.35, 0])
            c.target_pos = pos
            cluster.add(c)

        org_lab = T("organoid: tiny organ-like tissue", size=28, color=TEXT, weight=BOLD).move_to([0.35, 2.45, 0])
        self.play(
            FadeOut(dna), FadeOut(skin_cell), FadeOut(ips_tag),
            FadeIn(cluster),
            FadeIn(org_lab, shift=DOWN * 0.1),
            run_time=0.45,
        )
        self.play(
            *[c.animate.move_to(c.target_pos) for c in cluster],
            run_time=1.4,
            rate_func=smooth,
        )
        # Gentle settling breathe
        self.play(
            *[c.animate.shift((c.target_pos - np.array([0.35, -0.35, 0.0])) * 0.08) for c in cluster],
            rate_func=there_and_back,
            run_time=0.8,
        )
        self.finish()


# =============================================================================
# S03: High school — Transcription factors reset gene switches (hop G7 -> HS)
# =============================================================================
class S03HsReprogram(SpokenScene):
    def construct(self):
        # Start on Grade 7 so hop is seen!
        badge = level_badge(0)
        stag = scope_tag("schematic")

        # Zoomed nucleus frame filling center
        nuc_ring = RoundedRectangle(corner_radius=0.85, width=9.6, height=3.8,
                                    stroke_color=SKIN, stroke_width=4.0,
                                    fill_color="#141923", fill_opacity=0.92).move_to([0.3, -0.25, 0])
        # Single long DNA track (never cut, never missing segments)
        dna_track = Line([-3.85, -0.25, 0], [4.45, -0.25, 0], stroke_color=DNA_COL, stroke_width=7.0)
        dna_track.set_cap_style(CapStyleType.ROUND)

        # 12 gene bars along the track: left 5 = skin program, right 5 = stem-cell program
        n_bars = 12
        xs = np.linspace(-3.35, 3.95, n_bars)
        bars = VGroup()
        for x in xs:
            b = RoundedRectangle(corner_radius=0.06, width=0.34, height=0.82,
                                 stroke_color=GREY, stroke_width=1.8,
                                 fill_color=GREY, fill_opacity=0.22).move_to([x, 0.25, 0])
            bars.add(b)
        skin_idx = [0, 1, 2, 3, 4]
        stem_idx = [7, 8, 9, 10, 11]

        self.add(badge, stag, nuc_ring, dna_track, bars)

        self.at("how are skin")
        hop_badge(self, badge, 1)

        self.at("use different genes")
        skin_prog_lab = T("skin program", size=28, color=SKIN, weight=BOLD).move_to([-2.05, 1.15, 0])
        self.play(
            *[bars[i].animate.set_fill(SKIN, opacity=0.92).set_stroke(WHITE, width=2.4) for i in skin_idx],
            FadeIn(skin_prog_lab, shift=DOWN * 0.1),
            run_time=1.2,
        )

        self.at("transcription factors")
        # 4 BLUE dots landing on the track
        tf_targets = [
            np.array([xs[1], -0.25, 0.0]),
            np.array([xs[3], -0.25, 0.0]),
            np.array([xs[8], -0.25, 0.0]),
            np.array([xs[10], -0.25, 0.0]),
        ]
        tf_dots = VGroup(*[
            Dot(point=t + UP * 2.15, radius=0.14, color=TF, stroke_color=WHITE, stroke_width=1.6)
            for t in tf_targets
        ])
        tf_lab = T("transcription factors", size=28, color=TF, weight=BOLD).move_to([2.3, 2.35, 0])
        self.play(
            FadeIn(tf_lab, shift=DOWN * 0.1),
            FadeIn(tf_dots),
            run_time=0.6,
        )
        self.play(
            *[d.animate.move_to(t + UP * 0.16) for d, t in zip(tf_dots, tf_targets)],
            run_time=1.5,
            rate_func=smooth,
        )

        self.at("restore the stem")
        stem_prog_lab = T("stem-cell program", size=28, color=IPS, weight=BOLD).move_to([2.55, 1.15, 0])
        self.play(
            *[bars[i].animate.set_fill(GREY, opacity=0.18).set_stroke(GREY, width=1.5) for i in skin_idx],
            *[bars[i].animate.set_fill(IPS, opacity=0.92).set_stroke(WHITE, width=2.4) for i in stem_idx],
            FadeOut(skin_prog_lab),
            FadeIn(stem_prog_lab, shift=DOWN * 0.1),
            run_time=1.8,
        )

        self.at("keep the donor's genome")
        brace = BraceBetweenPoints([-3.85, -0.58, 0], [4.45, -0.58, 0], direction=DOWN, color=DNA_COL)
        genome_lab = T("donor genome kept", size=28, color=DNA_COL, weight=BOLD).next_to(brace, DOWN, buff=0.14)
        self.play(
            Create(brace),
            FadeIn(genome_lab, shift=UP * 0.1),
            nuc_ring.animate.set_stroke(color=IPS, width=5.0),
            run_time=1.1,
        )

        self.at("that person's disease")
        pat_chip = chip("patient's cells", color=IPS, size=26).move_to([4.0, -2.75, 0])
        self.play(FadeIn(pat_chip, shift=UP * 0.1), run_time=0.65)
        self.play(brace.animate.shift(DOWN * 0.06), rate_func=there_and_back, run_time=0.8)
        self.finish()


# =============================================================================
# S04: High school — Clumping, signaling, self-organization -> Brain organoid
# =============================================================================
class S04HsSelforg(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        dish = make_dish(radius=2.35, center=[0.35, -0.25, 0])

        rng = np.random.default_rng(23)
        n_cells = 14
        cells = VGroup()
        clump_pts = []
        for i in range(n_cells):
            a = rng.uniform(0, TAU)
            rr = rng.uniform(0.18, 0.92)
            clump_pts.append(np.array([0.35 + rr * np.cos(a), -0.25 + rr * np.sin(a), 0.0]))
            c = Circle(radius=0.18, stroke_color=IPS, stroke_width=1.8,
                       fill_color=IPS, fill_opacity=0.82).move_to([0.35, -0.25, 0])
            cells.add(c)

        self.add(badge, stag, dish, cells)

        self.at("clump together")
        self.play(*[c.animate.move_to(p) for c, p in zip(cells, clump_pts)], run_time=1.4, rate_func=smooth)

        self.at("signal to each other")
        links = VGroup()
        for i in range(n_cells):
            for j in range(i + 1, n_cells):
                if np.linalg.norm(clump_pts[i] - clump_pts[j]) < 0.72:
                    ln = Line(clump_pts[i], clump_pts[j], stroke_color=TEXT, stroke_width=1.6, stroke_opacity=0.55)
                    ln.layout_ok = True
                    links.add(ln)
        self.play(FadeIn(links), run_time=0.4)
        self.play(FadeOut(links), run_time=0.4)
        self.play(FadeIn(links), run_time=0.35)
        self.play(FadeOut(links), run_time=0.4)

        self.at("added signals")
        sig_wave = Circle(radius=0.85, stroke_color=SIGNAL, stroke_width=5.5,
                          fill_color=SIGNAL, fill_opacity=0.18).move_to([0.35, -0.25, 0])
        sig_lab = T("added signals", size=28, color=SIGNAL, weight=BOLD).move_to([4.15, 0.85, 0])
        self.play(FadeIn(sig_wave), FadeIn(sig_lab, shift=LEFT * 0.1), run_time=0.5)
        self.play(sig_wave.animate.scale(2.3).set_stroke(opacity=0.0).set_fill(opacity=0.0), run_time=1.2)
        self.remove(sig_wave)

        self.at("self organize")
        # Compute hollow layered positions: inner ring (6 PROG), outer ring (8 SPEC)
        inner_r = 0.88
        outer_r = 1.48
        final_pts = []
        for i in range(6):
            a = TAU * i / 6
            final_pts.append(np.array([0.35 + inner_r * np.cos(a), -0.25 + inner_r * np.sin(a), 0.0]))
        for i in range(8):
            a = TAU * i / 8 + 0.2
            final_pts.append(np.array([0.35 + outer_r * np.cos(a), -0.25 + outer_r * np.sin(a), 0.0]))

        self_lab = T("self-organization", size=28, color=TEXT, weight=BOLD).move_to([0.35, 2.55, 0])
        self.play(
            FadeOut(sig_lab),
            FadeIn(self_lab, shift=DOWN * 0.1),
            *[c.animate.move_to(p) for c, p in zip(cells, final_pts)],
            run_time=1.6,
            rate_func=smooth,
        )

        self.at("in brain organoids")
        ex_lab = T("brain organoid (schematic)", size=26, color=GREY, weight=BOLD).move_to([0.35, -3.05, 0])
        cavity = Circle(radius=0.56, stroke_color=PROG, stroke_width=2.2,
                        fill_color="#101824", fill_opacity=0.95).move_to([0.35, -0.25, 0])
        self.play(FadeOut(self_lab), FadeIn(ex_lab), FadeIn(cavity, scale=0.4), run_time=0.8)

        self.at("progenitors")
        prog_lab = T("progenitors", size=28, color=PROG, weight=BOLD).move_to([4.25, 0.35, 0])
        self.play(
            *[cells[i].animate.set_fill(PROG, opacity=0.88).set_stroke(PROG, width=2.2) for i in range(6)],
            FadeIn(prog_lab, shift=LEFT * 0.1),
            run_time=0.85,
        )

        self.at("specialized cells")
        spec_lab = T("specialized cells", size=28, color=SPEC, weight=BOLD).move_to([4.45, -0.55, 0])
        self.play(
            *[cells[i].animate.set_fill(SPEC, opacity=0.82).set_stroke(SPEC, width=2.2) for i in range(6, 14)],
            FadeIn(spec_lab, shift=LEFT * 0.1),
            run_time=0.85,
        )
        # Subtle division pulse on inner progenitors
        self.play(*[cells[i].animate.scale(1.18) for i in range(6)], rate_func=there_and_back, run_time=0.7)
        self.finish()


# =============================================================================
# S05: High school — Uses (objects only, one per clause, replacing previous)
# =============================================================================
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        dish = make_dish(radius=2.15, center=[-2.85, -0.35, 0])
        org = make_organoid(center=[-2.85, -0.35, 0], outer_r=1.62, seed=23, n_prog=12, n_spec=20)
        self.add(badge, stag, dish, org)

        rx, ry = 2.85, -0.25

        # Object 1: multi-well plate + tiny dropper (pharmacologist)
        plate = RoundedRectangle(corner_radius=0.14, width=2.8, height=1.8,
                                 stroke_color=TEXT, stroke_width=3.0, fill_color="#1A2230", fill_opacity=0.85).move_to([rx, ry, 0])
        wells = VGroup(*[
            Circle(radius=0.22, stroke_color=GREY, stroke_width=2.0, fill_color=TEAL, fill_opacity=0.25)
            .move_to([rx - 0.8 + c * 0.8, ry + 0.42 - r * 0.84, 0])
            for r in range(2) for c in range(3)
        ])
        dropper = VGroup(
            Line([rx + 0.55, ry + 1.65, 0], [rx + 0.55, ry + 0.85, 0], stroke_color=TEXT, stroke_width=4.0),
            Dot([rx + 0.55, ry + 0.62, 0], radius=0.07, color=DRUG),
        )
        obj1_lab = T("pharmacologist", size=30, color=TEXT, weight=BOLD).move_to([rx, ry - 1.45, 0])
        obj1 = VGroup(plate, wells, dropper, obj1_lab)

        # Object 2: dish with dark virus dots near a tissue ring (virologist)
        v_dish = make_dish(radius=1.25, center=[rx, ry, 0], stroke_w=3.0)
        v_ring = Circle(radius=0.62, stroke_color=SPEC, stroke_width=10.0, fill_opacity=0).move_to([rx, ry, 0])
        v_dots = VGroup(*[
            Dot([rx + 0.96 * np.cos(a), ry + 0.96 * np.sin(a), 0], radius=0.11,
                color="#4A4E5A", stroke_color=TEXT, stroke_width=1.8)
            for a in [0.4, 1.5, 2.7, 4.0, 5.2]
        ])
        obj2_lab = T("virologist", size=30, color=TEXT, weight=BOLD).move_to([rx, ry - 1.72, 0])
        obj2 = VGroup(v_dish, v_ring, v_dots, obj2_lab)

        # Object 3: small cell ball folding into layers (developmental biologist)
        fold_outer = Arc(radius=1.05, start_angle=0.25, angle=TAU - 0.5,
                         arc_center=[rx, ry, 0], stroke_color=SPEC, stroke_width=12.0)
        fold_inner = Arc(radius=0.62, start_angle=0.45, angle=TAU - 0.9,
                         arc_center=[rx, ry, 0], stroke_color=PROG, stroke_width=10.0)
        obj3_lab = T("developmental biologist", size=30, color=TEXT, weight=BOLD).move_to([rx, ry - 1.65, 0])
        obj3 = VGroup(fold_outer, fold_inner, obj3_lab)

        self.at("pharmacologists")
        self.play(FadeIn(obj1, scale=0.88), run_time=0.55)
        self.play(dropper[1].animate.shift(DOWN * 0.22), run_time=0.5)

        self.at("virologists")
        self.play(FadeOut(obj1, run_time=0.25), FadeIn(obj2, scale=0.88, run_time=0.45))

        self.at("developmental biologists")
        self.play(FadeOut(obj2, run_time=0.25), FadeIn(obj3, scale=0.88, run_time=0.45))
        self.play(fold_inner.animate.scale(0.84), run_time=0.6)

        self.play(
            FadeOut(obj3, run_time=0.35),
            dish.animate.move_to([0.0, -0.35, 0]),
            org.animate.move_to([0.0, -0.35, 0]),
            run_time=0.85,
        )
        self.finish()


# =============================================================================
# S06: College — Glowing labels & filming progenitors (hop HS -> College)
# =============================================================================
class S06ColReadout(SpokenScene):
    def construct(self):
        # Start on High school so hop is seen!
        badge = level_badge(1)
        stag = scope_tag("schematic")
        dish = make_dish(radius=2.25, center=[-0.1, -0.35, 0])
        org = make_organoid(center=[-0.1, -0.35, 0], outer_r=1.72, seed=23, n_prog=12, n_spec=20)
        # Start slightly muted before glowing labels turn on
        org.progs.set_opacity(0.42)
        org.specs.set_opacity(0.42)
        self.add(badge, stag, dish, org)

        self.at("how do scientists")
        hop_badge(self, badge, 2)

        self.at("glowing labels")
        prog_lab = T("progenitors", size=28, color=PROG, weight=BOLD).move_to([3.75, 1.35, 0])
        spec_lab = T("specialized cells", size=28, color=SPEC, weight=BOLD).move_to([3.95, 0.55, 0])
        self.play(
            org.progs.animate.set_opacity(1.0),
            org.specs.animate.set_opacity(1.0),
            FadeIn(prog_lab, shift=LEFT * 0.1),
            FadeIn(spec_lab, shift=LEFT * 0.1),
            run_time=1.0,
        )

        self.at("filming")
        # Shift organoid slightly left to open zoom window at right
        self.play(
            dish.animate.scale(0.88).move_to([-2.3, -0.35, 0]),
            org.animate.scale(0.88).move_to([-2.3, -0.35, 0]),
            FadeOut(prog_lab), FadeOut(spec_lab),
            run_time=0.85,
        )

        # Zoom window on right
        win = RoundedRectangle(corner_radius=0.16, width=5.1, height=3.8,
                               stroke_color=PROG, stroke_width=3.2,
                               fill_color="#121822", fill_opacity=0.95).move_to([3.25, -0.25, 0])
        angle_tr = ValueTracker(0.0)
        clk = make_clock(center=[1.3, 1.05, 0], radius=0.32, hand_angle_tracker=angle_tr)
        count_tr = ValueTracker(1.0)
        cnt = counter("cells: {:.0f}", count_tr, at=[3.8, 1.05, 0], size=30, color=PROG)
        win_box = DashedVMobject(Square(side_length=0.68, stroke_color=TEXT, stroke_width=2.5).move_to([-1.45, -0.15, 0]), num_dashes=16)
        zoom_line = DashedLine([-1.11, -0.15, 0], [0.70, 0.35, 0], stroke_color=GREY, stroke_width=2.2)
        zoom_line.layout_ok = True

        # Initial progenitor cell inside window
        c0 = Circle(radius=0.26, stroke_color=WHITE, stroke_width=2.0,
                    fill_color=PROG, fill_opacity=0.90).move_to([3.25, -0.55, 0])
        self.play(Create(win_box), Create(zoom_line), FadeIn(win), FadeIn(clk), FadeIn(cnt), FadeIn(c0), run_time=0.85)

        # 1 -> 2 (step discretely so counter never shows intermediate decimals)
        c1a = Circle(radius=0.24, stroke_color=WHITE, stroke_width=1.8, fill_color=PROG, fill_opacity=0.90).move_to([2.45, -0.55, 0])
        c1b = Circle(radius=0.24, stroke_color=WHITE, stroke_width=1.8, fill_color=PROG, fill_opacity=0.90).move_to([4.05, -0.55, 0])
        self.play(
            angle_tr.animate.set_value(TAU * 0.6),
            TransformFromCopy(c0, c1a),
            Transform(c0, c1b),
            count_tr.animate(rate_func=lambda t: 1.0 if t >= 0.5 else 0.0).set_value(2.0),
            run_time=1.3,
        )

        # 2 -> 4 (step discretely from 2 to 4 so counter NEVER shows 3)
        c2 = VGroup(*[
            Circle(radius=0.22, stroke_color=WHITE, stroke_width=1.6, fill_color=PROG, fill_opacity=0.90)
            .move_to([x, -0.55, 0])
            for x in [1.75, 2.75, 3.75, 4.75]
        ])
        self.play(
            angle_tr.animate.set_value(TAU * 1.4),
            ReplacementTransform(VGroup(c1a, c0), c2),
            count_tr.animate(rate_func=lambda t: 1.0 if t >= 0.5 else 0.0).set_value(4.0),
            run_time=1.5,
        )

        # Some daughters specialize (turn ORANGE and stop)
        spec_note = T("specialized: stops", size=24, color=SPEC, weight=BOLD).move_to([3.25, -1.55, 0])
        self.play(
            c2[0].animate.set_fill(SPEC, opacity=0.92).set_stroke(SPEC, width=2.0),
            c2[3].animate.set_fill(SPEC, opacity=0.92).set_stroke(SPEC, width=2.0),
            FadeIn(spec_note, shift=UP * 0.1),
            angle_tr.animate.set_value(TAU * 1.9),
            run_time=1.1,
        )

        self.at("more divisions")
        self.play(
            c2[1].animate.scale(1.18),
            c2[2].animate.scale(1.18),
            angle_tr.animate.set_value(TAU * 2.5),
            rate_func=there_and_back,
            run_time=0.9,
        )
        self.finish()


# =============================================================================
# S07: College Predict — Drug reduces divisions 3 -> 1
# =============================================================================
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = T("schematic", size=24, color=GREY).move_to([-5.65, -3.32, 0])

        # Two dishes side by side (left dish shifted right to clear 'College' badge)
        dish_u = make_dish(radius=1.34, center=[-2.65, 0.88, 0])
        org_u = make_organoid(center=[-2.65, 0.88, 0], outer_r=1.02, seed=11, n_prog=10, n_spec=16)
        lab_u = T("untreated", size=28, color=TEXT, weight=BOLD).move_to([-2.65, 2.52, 0])

        dish_t = make_dish(radius=1.34, center=[3.15, 0.88, 0])
        org_t = make_organoid(center=[3.15, 0.88, 0], outer_r=1.02, seed=12, n_prog=8, n_spec=12)
        lab_t = T("treated", size=28, color=DRUG, weight=BOLD).move_to([3.15, 2.52, 0])

        self.add(badge, stag, dish_u, org_u, lab_u, dish_t, org_t, lab_t)

        self.at("test drug")
        rng = np.random.default_rng(77)
        final_pts = [
            np.array([3.15 + rng.uniform(-0.98, 0.98), 0.88 + rng.uniform(-0.98, 0.98), 0])
            for _ in range(7)
        ]
        drug_dots = VGroup(*[
            Dot(point=p + UP * 1.4, radius=0.055, color=DRUG).set_opacity(0.9)
            for p in final_pts
        ])
        for d in drug_dots:
            d.layout_ok = True
        self.play(
            FadeIn(drug_dots),
            *[d.animate.move_to(p) for d, p in zip(drug_dots, final_pts)],
            org_t.animate.scale(0.67),
            run_time=1.35,
        )

        self.at("filmed progenitors")
        win_u = RoundedRectangle(corner_radius=0.14, width=4.6, height=1.55,
                                 stroke_color=PROG, stroke_width=2.6, fill_color="#121822", fill_opacity=0.92).move_to([-2.65, -1.42, 0])
        ang_u = ValueTracker(0.0)
        clk_u = make_clock(center=[-4.40, -1.42, 0], radius=0.28, hand_angle_tracker=ang_u)

        win_t = RoundedRectangle(corner_radius=0.14, width=4.6, height=1.55,
                                 stroke_color=DRUG, stroke_width=2.6, fill_color="#121822", fill_opacity=0.92).move_to([3.15, -1.42, 0])
        ang_t = ValueTracker(0.0)
        clk_t = make_clock(center=[1.40, -1.42, 0], radius=0.28, hand_angle_tracker=ang_t)

        # Properly pluralized discrete counters (no '0 division' / '1 divisions' / skipped 2)
        cnt_u = T("0 divisions", size=26, color=PROG, weight=BOLD).move_to([-1.40, -0.99, 0])
        cnt_t = T("0 divisions", size=26, color=SPEC, weight=BOLD).move_to([4.40, -0.99, 0])

        # Build final positions matching make_predict_backdrop() for seamless S08Pause handoff
        u_row_final = VGroup(
            Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
            Arrow(LEFT * 0.16, RIGHT * 0.16, stroke_width=2.2, color=GREY, buff=0, max_tip_length_to_length_ratio=0.45),
            VGroup(
                Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
                Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
            ).arrange(RIGHT, buff=0.07),
            Arrow(LEFT * 0.16, RIGHT * 0.16, stroke_width=2.2, color=GREY, buff=0, max_tip_length_to_length_ratio=0.45),
            T("...", size=28, color=PROG, weight=BOLD),
        ).arrange(RIGHT, buff=0.14).move_to([-2.00, -1.69, 0])
        u_start, u_arr1, u_pair1, u_arr2, u_dots = u_row_final

        t_row_final = VGroup(
            Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
            Arrow(LEFT * 0.18, RIGHT * 0.18, stroke_width=2.2, color=GREY, buff=0, max_tip_length_to_length_ratio=0.45),
            VGroup(
                Circle(radius=0.11, color=SPEC, fill_color=SPEC, fill_opacity=0.85, stroke_width=1.5),
                Circle(radius=0.11, color=SPEC, fill_color=SPEC, fill_opacity=0.85, stroke_width=1.5),
            ).arrange(RIGHT, buff=0.09),
        ).arrange(RIGHT, buff=0.16).move_to([3.60, -1.69, 0])
        t_start, t_arr1, t_pair1 = t_row_final

        # Start both observation windows at 1 teal progenitor, 0 divisions
        self.play(
            FadeIn(win_u), FadeIn(clk_u), FadeIn(cnt_u), FadeIn(u_start),
            FadeIn(win_t), FadeIn(clk_t), FadeIn(cnt_t), FadeIn(t_start),
            run_time=0.65,
        )

        # Round 1: both progenitors divide once (treated daughters turn orange and stop)
        cnt_u_1 = T("1 division", size=26, color=PROG, weight=BOLD).move_to([-1.40, -0.99, 0])
        cnt_t_1 = T("1 division", size=26, color=SPEC, weight=BOLD).move_to([4.40, -0.99, 0])
        self.play(
            ang_u.animate.set_value(TAU * 0.5),
            ang_t.animate.set_value(TAU * 0.5),
            FadeIn(u_arr1), FadeIn(u_pair1, scale=0.6),
            FadeIn(t_arr1), FadeIn(t_pair1, scale=0.6),
            Transform(cnt_u, cnt_u_1),
            Transform(cnt_t, cnt_t_1),
            run_time=0.95,
            rate_func=smooth,
        )

        # Round 2: untreated divides a second time (counter 1 -> 2 divisions; treated stays at 1 division)
        cnt_u_2 = T("2 divisions", size=26, color=PROG, weight=BOLD).move_to([-1.40, -0.99, 0])
        self.play(
            ang_u.animate.set_value(TAU * 1.0),
            FadeIn(u_arr2), FadeIn(u_dots[0:2]),
            u_pair1.animate(rate_func=there_and_back).scale(1.22),
            Transform(cnt_u, cnt_u_2),
            run_time=0.85,
        )

        # Round 3: untreated divides a third time (counter 2 -> 3 divisions; no final cell total shown)
        cnt_u_3 = T("3 divisions", size=26, color=PROG, weight=BOLD).move_to([-1.40, -0.99, 0])
        self.play(
            ang_u.animate.set_value(TAU * 1.5),
            FadeIn(u_dots[2:]),
            u_pair1.animate(rate_func=there_and_back).scale(1.22),
            Transform(cnt_u, cnt_u_3),
            run_time=0.85,
        )

        self.at("how many cells")
        q = question_card("How many cells per progenitor?", y=-3.05, size=32)
        self.play(FadeIn(q.question, shift=UP * 0.12), run_time=0.6)
        self.finish()


# =============================================================================
# S08: Silent Predict Pause (no level badge)
# =============================================================================
class S08Pause(PredictPause):
    QUESTION = "How many cells per progenitor?"
    CARD = {"y": -3.05, "size": 32}
    RING_AT = (5.9, -2.95, 0)
    SECONDS = 4.5

    def backdrop(self):
        return make_predict_backdrop()


# =============================================================================
# S09: College Answer — Binary division trees (1->2->4->8 vs 1->2)
# =============================================================================
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic model")

        # Small dish icons at top with layered organoid detail (shifted clear of 'College' badge)
        icon_u = VGroup(
            Circle(radius=0.38, stroke_color=TEXT, stroke_width=2.2, fill_color="#233046", fill_opacity=0.85),
            make_organoid(center=ORIGIN, outer_r=0.28, seed=11, n_prog=6, n_spec=10),
        ).move_to([-3.0, 2.55, 0])
        lbl_u = T("untreated", size=26, color=TEXT, weight=BOLD).next_to(icon_u, RIGHT, buff=0.18)

        icon_t_org = make_organoid(center=ORIGIN, outer_r=0.27, seed=12, n_prog=6, n_spec=10)
        icon_t = VGroup(
            Circle(radius=0.38, stroke_color=DRUG, stroke_width=2.2, fill_color="#233046", fill_opacity=0.85),
            icon_t_org,
        ).move_to([2.4, 2.55, 0])
        lbl_t = T("treated", size=26, color=DRUG, weight=BOLD).next_to(icon_t, RIGHT, buff=0.18)

        self.add(badge, stag, icon_u, lbl_u, icon_t, lbl_t)

        # Untreated tree coords (left side)
        uy = [1.55, 0.65, -0.25, -1.15]
        u0 = np.array([-3.0, uy[0], 0.0])
        u1 = [np.array([-4.4, uy[1], 0.0]), np.array([-1.6, uy[1], 0.0])]
        u2 = [np.array([x, uy[2], 0.0]) for x in [-5.1, -3.7, -2.3, -0.9]]
        u3 = [np.array([x, uy[3], 0.0]) for x in [-5.45, -4.75, -4.05, -3.35, -2.65, -1.95, -1.25, -0.55]]

        # Treated tree coords (right side)
        t0 = np.array([3.3, uy[0], 0.0])
        t1 = [np.array([2.4, uy[1], 0.0]), np.array([4.2, uy[1], 0.0])]

        root_u = Circle(radius=0.17, color=PROG, fill_color=PROG, fill_opacity=0.92, stroke_width=1.8).move_to(u0)
        root_t = Circle(radius=0.17, color=PROG, fill_color=PROG, fill_opacity=0.92, stroke_width=1.8).move_to(t0)
        self.add(root_u, root_t)

        def branch(parent, children, color=PROG):
            lines = VGroup(*[Line(parent, c, stroke_color=GREY, stroke_width=2.0) for c in children])
            dots = VGroup(*[Circle(radius=0.15, color=color, fill_color=color, fill_opacity=0.92, stroke_width=1.6).move_to(c) for c in children])
            return lines, dots

        self.at("stop dividing")
        demo_spec = Circle(radius=0.16, color=SPEC, fill_color=SPEC, fill_opacity=0.92, stroke_width=1.8).move_to([3.3, -0.55, 0])
        stop_tag = T("stops dividing", size=24, color=SPEC, weight=BOLD).next_to(demo_spec, RIGHT, buff=0.16)
        self.play(FadeIn(demo_spec), FadeIn(stop_tag, shift=LEFT * 0.1), run_time=0.65)

        self.at("three times")
        l1, d1 = branch(u0, u1)
        self.play(Create(l1), FadeIn(d1, scale=0.6), run_time=0.55)
        l2a, d2a = branch(u1[0], u2[:2])
        l2b, d2b = branch(u1[1], u2[2:])
        self.play(Create(l2a), Create(l2b), FadeIn(d2a, scale=0.6), FadeIn(d2b, scale=0.6), run_time=0.55)
        l3 = VGroup()
        d3 = VGroup()
        for i in range(4):
            ll, dd = branch(u2[i], u3[2 * i:2 * i + 2])
            l3.add(ll)
            d3.add(dd)
        self.play(Create(l3), FadeIn(d3, scale=0.6), run_time=0.6)
        # All 8 turn ORANGE (specialized)
        self.play(*[c.animate.set_fill(SPEC, opacity=0.92).set_stroke(SPEC, width=1.6) for c in d3], run_time=0.45)

        self.at("eight cells")
        tot_u = M("= 8 cells", size=32, color=SPEC).move_to([-3.0, -1.90, 0])
        self.play(FadeIn(tot_u, shift=UP * 0.1), run_time=0.45)

        self.at("one division")
        tl1, td1 = branch(t0, t1, color=SPEC)
        self.play(
            FadeOut(demo_spec), FadeOut(stop_tag),
            Create(tl1), FadeIn(td1, scale=0.6),
            run_time=0.75,
        )

        self.at("makes two")
        tot_t = M("= 2 cells", size=32, color=SPEC).move_to([3.3, -0.15, 0])
        self.play(FadeIn(tot_t, shift=UP * 0.1), run_time=0.45)

        self.at("eight divided by two")
        eq = M("8 ÷ 2 = 4", size=40, color=TEXT).move_to([0.3, -2.55, 0])
        self.play(Write(eq), run_time=0.9)

        self.at("a quarter")
        q_lab = T("1/4 as many cells", size=32, color=GOLD, weight=BOLD).move_to([3.3, -1.65, 0])
        self.play(
            FadeIn(q_lab, shift=UP * 0.1),
            icon_t_org.animate.scale(0.66),
            rate_func=smooth,
            run_time=0.9,
        )
        self.play(
            icon_t_org.animate.scale(0.84),
            rate_func=there_and_back,
            run_time=0.6,
        )
        self.finish()


# =============================================================================
# S10: Graduate Controls — Same donor/batch, batch suspect, Donor A vs Donor B
# =============================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        # Start on College so hop to Graduate is seen!
        badge = level_badge(2)
        stag = scope_tag("schematic")

        # Main matched pair
        d_u = make_dish(radius=1.45, center=[-2.2, 0.15, 0])
        o_u = make_organoid(center=[-2.2, 0.15, 0], outer_r=0.65, seed=31, n_prog=10, n_spec=16)
        l_u = T("untreated", size=28, color=TEXT, weight=BOLD).move_to([-2.2, 1.92, 0])

        d_t = make_dish(radius=1.45, center=[2.4, 0.15, 0])
        o_t = make_organoid(center=[2.4, 0.15, 0], outer_r=0.65, seed=32, n_prog=8, n_spec=12)
        l_t = T("treated", size=28, color=DRUG, weight=BOLD).move_to([2.4, 1.92, 0])

        rng = np.random.default_rng(91)
        drug_dots = VGroup(*[
            Dot([2.4 + rng.uniform(-1.05, 1.05), 0.15 + rng.uniform(-1.05, 1.05), 0], radius=0.055, color=DRUG)
            for _ in range(6)
        ])
        for d in drug_dots:
            d.layout_ok = True

        self.add(badge, stag, d_u, o_u, l_u, d_t, o_t, l_t, drug_dots)

        self.at("what could fool")
        hop_badge(self, badge, 3)

        self.at("same donor")
        same_tag = T("same donor, same batch", size=28, color=TEXT, weight=BOLD).move_to([0.1, -1.95, 0])
        self.play(FadeIn(same_tag, shift=UP * 0.1), run_time=0.6)

        self.at("grow normally")
        self.play(
            o_u.animate.scale(1.66),  # 0.65 -> 1.08 (normal size)
            o_t.animate.scale(0.95),  # 0.65 -> 0.62 (smaller with drug)
            run_time=1.2,
            rate_func=smooth,
        )

        self.at("if they shrink too")
        ref_u = DashedVMobject(Circle(radius=1.08, stroke_color=GREY, stroke_width=2.0).move_to([-2.2, 0.15, 0]), num_dashes=24)
        ref_t = DashedVMobject(Circle(radius=1.08, stroke_color=GREY, stroke_width=2.0).move_to([2.4, 0.15, 0]), num_dashes=24)
        ref_u.layout_ok = True
        ref_t.layout_ok = True
        suspect_tag = T("batch suspect: drug effect unclear", size=28, color=GOLD, weight=BOLD).move_to([0.1, -1.95, 0])
        self.play(
            FadeIn(ref_u), FadeIn(ref_t),
            o_u.animate.scale(0.41),  # 1.08 -> 0.44 (visibly shrunken inside normal outline)
            o_t.animate.scale(0.71),  # 0.62 -> 0.44 (also visibly shrunken inside normal outline)
            swap(same_tag, suspect_tag, run_time=0.65),
            run_time=1.1,
        )

        self.at("only one donor's")
        pair_g = VGroup(d_u, o_u, l_u, ref_u, d_t, o_t, l_t, ref_t, drug_dots, suspect_tag)
        # Donor A (left): treated shrinks
        box_a = RoundedRectangle(corner_radius=0.16, width=5.4, height=3.1,
                                 stroke_color=GREY, stroke_width=2.5, fill_color="#121822", fill_opacity=0.88).move_to([-3.1, 0.05, 0])
        head_a = T("Donor A", size=28, color=TEXT, weight=BOLD).move_to([-3.1, 1.22, 0])
        au = make_organoid(center=[-4.3, -0.15, 0], outer_r=0.85, seed=41, n_prog=8, n_spec=12)
        at = make_organoid(center=[-1.9, -0.15, 0], outer_r=0.48, seed=42, n_prog=6, n_spec=10)
        au_l = T("untreated", size=22, color=TEXT).move_to([-4.3, -1.2, 0])
        at_l = T("treated", size=22, color=DRUG).move_to([-1.9, -1.2, 0])
        donor_a = VGroup(box_a, head_a, au, at, au_l, at_l)

        # Donor B (right): treated does NOT shrink
        box_b = RoundedRectangle(corner_radius=0.16, width=5.4, height=3.1,
                                 stroke_color=GREY, stroke_width=2.5, fill_color="#121822", fill_opacity=0.88).move_to([3.1, 0.05, 0])
        head_b = T("Donor B", size=28, color=TEXT, weight=BOLD).move_to([3.1, 1.22, 0])
        bu = make_organoid(center=[1.9, -0.15, 0], outer_r=0.85, seed=43, n_prog=8, n_spec=12)
        bt = make_organoid(center=[4.3, -0.15, 0], outer_r=0.83, seed=44, n_prog=8, n_spec=12)
        bu_l = T("untreated", size=22, color=TEXT).move_to([1.9, -1.2, 0])
        bt_l = T("treated", size=22, color=DRUG).move_to([4.3, -1.2, 0])
        donor_b = VGroup(box_b, head_b, bu, bt, bu_l, bt_l)

        may_tag = T("may depend on donor", size=28, color=GOLD, weight=BOLD).move_to([0.0, -2.35, 0])
        self.play(FadeOut(pair_g), run_time=0.4)
        self.play(FadeIn(donor_a, shift=UP * 0.15), run_time=0.75)
        self.play(FadeIn(donor_b, shift=UP * 0.15), FadeIn(may_tag, shift=UP * 0.1), run_time=0.85)
        self.play(at.animate.scale(0.88), rate_func=there_and_back, run_time=0.7)
        self.finish()


# =============================================================================
# S11: Graduate Limits — Tissue, not a whole body
# =============================================================================
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")

        dish = make_dish(radius=2.05, center=[-3.1, -0.35, 0])
        org = make_organoid(center=[-3.1, -0.35, 0], outer_r=1.52, seed=23, n_prog=12, n_spec=20)
        left_lab = T("tissue in a dish", size=28, color=TEXT, weight=BOLD).move_to([-3.1, -2.85, 0])
        self.add(badge, stag, dish, org, left_lab)

        # Right side heading
        head = T("often missing", size=30, color=GREY, weight=BOLD).move_to([2.9, 2.0, 0])

        # Item 1: branching tube (blood vessels)
        ves_icon = VGroup(
            Line([1.15, 0.85, 0], [1.95, 0.85, 0], stroke_color=SKIN, stroke_width=4.5),
            Line([1.95, 0.85, 0], [2.45, 1.15, 0], stroke_color=SKIN, stroke_width=3.2),
            Line([1.95, 0.85, 0], [2.45, 0.55, 0], stroke_color=SKIN, stroke_width=3.2),
        )
        ves_lab = T("blood vessels", size=28, color=SKIN).move_to([3.85, 0.85, 0])
        ves_g = VGroup(ves_icon, ves_lab)

        # Item 2: small patrol dots (immune cells)
        imm_icon = VGroup(*[
            Dot([1.45 + dx, -0.25 + dy, 0], radius=0.11, color=SKIN)
            for dx, dy in [(-0.18, 0.16), (0.28, 0.22), (0.05, -0.18), (0.48, -0.12)]
        ])
        imm_lab = T("immune cells", size=28, color=SKIN).move_to([3.85, -0.25, 0])
        imm_g = VGroup(imm_icon, imm_lab)

        # Item 3: linked distant nodes (other organs) — explicit color=SKIN so set_opacity never reveals default RED fill
        org_icon = VGroup(
            Circle(radius=0.18, color=SKIN, stroke_color=SKIN, stroke_width=2.6, fill_color=BG, fill_opacity=0.95).move_to([1.32, -1.35, 0]),
            Circle(radius=0.18, color=SKIN, stroke_color=SKIN, stroke_width=2.6, fill_color=BG, fill_opacity=0.95).move_to([2.15, -1.05, 0]),
            Circle(radius=0.18, color=SKIN, stroke_color=SKIN, stroke_width=2.6, fill_color=BG, fill_opacity=0.95).move_to([2.15, -1.65, 0]),
            Line([1.48, -1.29, 0], [1.99, -1.11, 0], stroke_color=SKIN, stroke_width=2.0),
            Line([1.48, -1.41, 0], [1.99, -1.59, 0], stroke_color=SKIN, stroke_width=2.0),
        )
        oth_lab = T("other organs", size=28, color=SKIN).move_to([3.85, -1.35, 0])
        oth_g = VGroup(org_icon, oth_lab)

        self.at("blood vessels")
        self.play(FadeIn(head), FadeIn(ves_g, shift=RIGHT * 0.12), run_time=0.8)
        self.play(ves_g.animate.set_opacity(0.65), run_time=0.5)

        self.at("immune cells")
        self.play(FadeIn(imm_g, shift=RIGHT * 0.12), run_time=0.8)
        self.play(imm_g.animate.set_opacity(0.65), run_time=0.5)

        self.at("other organs")
        self.play(FadeIn(oth_g, shift=RIGHT * 0.12), run_time=0.8)
        self.play(oth_g.animate.set_opacity(0.65), run_time=0.5)

        self.at("cannot show")
        limit_note = T("not whole-body risk", size=28, color=GOLD, weight=BOLD).move_to([2.9, -2.55, 0])
        dish_dash = DashedVMobject(
            Circle(radius=2.24, stroke_color=GOLD, stroke_width=2.8).move_to([-3.1, -0.35, 0]),
            num_dashes=36,
        )
        self.play(Create(dish_dash), FadeIn(limit_note, shift=UP * 0.1), run_time=1.0)

        self.at("native tissue")
        # Clear missing icons first to prevent overlap, then draw dashed arrow + native tissue + animal model
        next_arrow = DashedLine([-0.85, -0.35, 0], [1.35, -0.35, 0], stroke_color=TEXT, stroke_width=3.0)
        next_tip = Triangle(fill_color=TEXT, fill_opacity=1.0, stroke_width=0).scale(0.14).rotate(-PI / 2).move_to([1.42, -0.35, 0])
        next_lab = T("next test", size=24, color=TEXT).next_to(next_arrow, UP, buff=0.14)

        strip = VGroup(
            Rectangle(width=2.8, height=0.38, stroke_color=SPEC, stroke_width=1.8, fill_color=SPEC, fill_opacity=0.45),
            Rectangle(width=2.8, height=0.38, stroke_color=PROG, stroke_width=1.8, fill_color=PROG, fill_opacity=0.45),
        ).arrange(DOWN, buff=0.0).move_to([3.25, 0.55, 0])
        strip_lab = T("native tissue", size=26, color=TEXT, weight=BOLD).next_to(strip, UP, buff=0.16)

        animal_badge = boxed_label("animal model", color=TEXT, size=26, pad=0.22).move_to([3.25, -1.15, 0])

        self.play(FadeOut(head), FadeOut(ves_g), FadeOut(imm_g), FadeOut(oth_g), FadeOut(dish_dash), FadeOut(limit_note), run_time=0.4)
        self.play(
            Create(next_arrow), FadeIn(next_tip), FadeIn(next_lab),
            FadeIn(strip, shift=LEFT * 0.1), FadeIn(strip_lab),
            FadeIn(animal_badge, shift=LEFT * 0.1),
            run_time=1.0,
        )
        self.finish()


# =============================================================================
# S12: Graduate Enabled — 3 quick schematic examples (no people, no animals)
# =============================================================================
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        cx, cy = 0.2, -0.25

        # Example 1: Zika stunts growth (smaller brain organoid vs normal outline)
        ref_outline = DashedVMobject(
            Circle(radius=1.55, stroke_color=GREY, stroke_width=2.8).move_to([cx, cy, 0]),
            num_dashes=32,
        )
        small_org = make_organoid(center=[cx, cy, 0], outer_r=0.92, seed=51, n_prog=10, n_spec=12)
        ex1_lab = T("Zika stunts growth", size=32, color=TEXT, weight=BOLD).move_to([cx, -2.55, 0])
        ex1 = VGroup(ref_outline, small_org, ex1_lab)

        # Example 2: rare gut sensors (looped ring with 1 ORANGE cell in WHITE outline)
        gut_ring = Circle(radius=1.35, stroke_color=TEXT, stroke_width=14.0,
                          stroke_opacity=0.25, fill_opacity=0).move_to([cx, cy, 0])
        gut_rim = Circle(radius=1.35, stroke_color=SKIN, stroke_width=3.0, fill_opacity=0).move_to([cx, cy, 0])
        sensor = Circle(radius=0.20, stroke_color=WHITE, stroke_width=3.5,
                        fill_color=SPEC, fill_opacity=0.95).move_to([cx + 1.35, cy, 0])
        ex2_lab = T("rare gut sensors", size=32, color=TEXT, weight=BOLD).move_to([cx, -2.55, 0])
        ex2 = VGroup(gut_ring, gut_rim, sensor, ex2_lab)

        # Example 3: human vs other ape layered spheres
        hum = make_organoid(center=[cx - 1.95, cy, 0], outer_r=1.18, seed=61, n_prog=10, n_spec=16)
        hum_l = T("human", size=28, color=TEXT, weight=BOLD).move_to([cx - 1.95, -2.15, 0])
        ape = make_organoid(center=[cx + 1.95, cy, 0], outer_r=1.02, seed=62, n_prog=9, n_spec=14)
        ape_l = T("other ape", size=28, color=TEXT, weight=BOLD).move_to([cx + 1.95, -2.15, 0])
        ex3 = VGroup(hum, hum_l, ape, ape_l)

        self.add(ex1)
        self.at("zika")
        self.play(small_org.animate.scale(0.86), rate_func=there_and_back, run_time=0.9)

        self.at("gut sensor")
        self.play(FadeOut(ex1, run_time=0.25), FadeIn(ex2, scale=0.88, run_time=0.45))
        self.play(sensor.animate.scale(1.22), rate_func=there_and_back, run_time=0.7)

        self.at("human")
        self.play(FadeOut(ex2, run_time=0.25), FadeIn(ex3, scale=0.88, run_time=0.45))
        self.play(hum.animate.scale(1.06), ape.animate.scale(1.06), rate_func=there_and_back, run_time=0.8)
        self.finish()


# =============================================================================
# S13: Close — Full HopLadder at frame left, dish recap at right
# =============================================================================
class S13Close(SpokenScene):
    def construct(self):
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.55,
            y_bottom=-2.45,
            spacing=1.35,
            text_w=6.3,
            hex_h=0.65,
            level_size=22,
            title_size=24,
            note_size=22,
        )
        self.add(lad)

        # Quick recap visual on the right side
        dish = make_dish(radius=1.55, center=[4.1, -0.35, 0])
        skin_mini = make_skin_cell(width=0.95, height=0.38, pos=[4.1, -0.35, 0], color=SKIN)
        ips_mini = Circle(radius=0.52, stroke_color=IPS, stroke_width=3.5,
                          fill_color=IPS, fill_opacity=0.48).move_to([4.1, -0.35, 0])
        org_mini = make_organoid(center=[4.1, -0.35, 0], outer_r=1.18, seed=23, n_prog=10, n_spec=16)
        self.add(dish, skin_mini)

        # TASK.md cues for s13_close:
        #   rung 0 on "reset"
        #   rung 1 on "cells"
        #   rung 2 on "build"
        #   rung 3 on "into"
        self.at("reset")
        self.play(FadeIn(lad.fill(0, "Reset skin cells, grow mini-organs")), run_time=0.55)

        self.at("cells")
        self.play(
            FadeIn(lad.fill(1, "Gene switches reset; cells self-organize")),
            ReplacementTransform(skin_mini, ips_mini),
            run_time=0.6,
        )

        self.at("build")
        self.play(
            FadeIn(lad.fill(2, "Fewer divisions leave fewer cells")),
            ReplacementTransform(ips_mini, org_mini),
            run_time=0.6,
        )

        self.at("into")
        self.play(FadeIn(lad.fill(3, "Fair controls; tissue, not bodies")), run_time=0.6)
        self.play(org_mini.animate.scale(1.06), rate_func=there_and_back, run_time=0.9)
        self.finish()


# =============================================================================
# S14: Standard End Card (no construct override)
# =============================================================================
class S14End(EndCard):
    LINE = "Reset skin cells can build themselves into small models of living tissue."
