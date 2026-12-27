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
                  prog_color=PROG, spec_color=SPEC, cavity_fill="#101824", cell_ref_r=None):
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
    ref = outer_r if cell_ref_r is None else cell_ref_r  # cell size from reference radius
    p_rad = max(0.08, ref * 0.115)
    for i in range(n_prog):
        a = TAU * i / n_prog + rng.uniform(-0.07, 0.07)
        rr = prog_r + rng.uniform(-0.03, 0.03) * outer_r
        pos = np.array(center) + np.array([rr * np.cos(a), rr * np.sin(a), 0.0])
        c = Circle(radius=p_rad, stroke_color=prog_color, stroke_width=1.8,
                   fill_color=prog_color, fill_opacity=0.80).move_to(pos)
        progs.add(c)

    specs = VGroup()
    s_rad = max(0.07, ref * 0.105)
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
    org_t = make_organoid(center=[3.15, 0.88, 0], outer_r=0.86, seed=12, n_prog=8, n_spec=12, cell_ref_r=1.02)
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
    u_quad = VGroup(
        Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
        Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
        Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
        Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
    ).arrange_in_grid(rows=2, cols=2, buff=0.06)
    u_row = VGroup(
        Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
        Arrow(LEFT * 0.14, RIGHT * 0.14, stroke_width=2.2, color=GREY, buff=0, max_tip_length_to_length_ratio=0.45),
        VGroup(
            Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
            Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
        ).arrange(RIGHT, buff=0.06),
        Arrow(LEFT * 0.14, RIGHT * 0.14, stroke_width=2.2, color=GREY, buff=0, max_tip_length_to_length_ratio=0.45),
        u_quad,
        Arrow(LEFT * 0.14, RIGHT * 0.14, stroke_width=2.2, color=GREY, buff=0, max_tip_length_to_length_ratio=0.45),
        T("?", size=32, color=TEXT, weight=BOLD),
    ).arrange(RIGHT, buff=0.13).move_to([-2.22, -1.72, 0])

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
# S00: Hook — Grade 7 badge, method chip, dish, skin cells, living tissue, '?'
# =============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(7)
        badge = level_badge(0)
        stag = scope_tag("schematic")

        # Crisp WHITE method chip above the dish (names the method right away)
        method_chip = boxed_label(
            "iPS cells → organoids",
            color=WHITE,
            size=30,
            pad=0.22,
            stroke=2.8,
            fill_opacity=0.14,
        ).move_to([0.35, 2.38, 0])

        # ONE faint tissue-patch icon at upper left BELOW the level badge (y <= 1.7)
        patch_box = RoundedRectangle(
            corner_radius=0.26,
            width=1.60,
            height=1.08,
            stroke_color=GREY,
            stroke_width=2.4,
            fill_color=SPEC,
            fill_opacity=0.08,
        ).move_to([-4.65, 0.45, 0])
        patch_cells = VGroup(
            Circle(radius=0.15, color=PROG, fill_color=PROG, fill_opacity=0.25, stroke_width=1.3).move_to([-5.02, 0.62, 0]),
            Circle(radius=0.14, color=SPEC, fill_color=SPEC, fill_opacity=0.28, stroke_width=1.3).move_to([-4.35, 0.30, 0]),
            Circle(radius=0.13, color=PROG, fill_color=PROG, fill_opacity=0.24, stroke_width=1.3).move_to([-4.42, 0.68, 0]),
            Circle(radius=0.13, color=SPEC, fill_color=SPEC, fill_opacity=0.24, stroke_width=1.3).move_to([-4.95, 0.25, 0]),
        )
        patch = VGroup(patch_box, patch_cells)
        tissue_lab = T("living tissue", size=28, color=TEXT).next_to(patch_box, DOWN, buff=0.20)

        # Circular glass culture dish filling the lower center
        dish = make_dish(radius=2.12, center=[0.35, -0.45, 0], stroke_w=4.5, fill_opacity=0.14)

        # Flat GRAY skin cells gliding in from right/lower-right
        offsets = [
            [-0.78, 0.56], [0.68, 0.62], [-0.95, -0.32],
            [0.85, -0.42], [-0.14, -0.92], [0.06, 0.14],
        ]
        angles = [0.22, -0.35, 0.52, -0.18, 0.10, -0.40]
        cells = VGroup()
        targets = []
        for (dx, dy), ang in zip(offsets, angles):
            tgt = np.array([0.35 + dx, -0.45 + dy, 0.0])
            start = tgt + np.array([rng.uniform(4.2, 5.2), rng.uniform(-0.7, 0.7), 0.0])
            c = make_skin_cell(width=1.02, height=0.42, angle=ang, pos=start, color=SKIN)
            cells.add(c)
            targets.append(tgt)
        skin_lab = T("skin cells", size=30, color=SKIN, weight=BOLD).move_to([0.35, -3.02, 0])

        self.add(stag)
        self.play(
            FadeIn(badge),
            FadeIn(method_chip, shift=DOWN * 0.1),
            Create(dish),
            FadeIn(patch),
            run_time=0.85,
        )

        self.at("human tissue")
        self.play(
            patch_box.animate.set_stroke(color=SPEC, width=2.8).set_fill(opacity=0.26),
            patch_cells.animate.set_opacity(0.85),
            FadeIn(tissue_lab, shift=UP * 0.1),
            run_time=0.85,
        )

        self.at("a skin sample")
        self.play(
            dish.outer.animate.set_fill(opacity=0.34),
            *[c.animate.move_to(t) for c, t in zip(cells, targets)],
            FadeIn(skin_lab, shift=UP * 0.1),
            run_time=1.45,
            rate_func=smooth,
        )

        self.at("how can a skin cell")
        q_circle = Circle(
            radius=0.66,
            stroke_color=GOLD,
            stroke_width=4.2,
            fill_color=GOLD,
            fill_opacity=0.18,
        ).move_to([4.15, -0.15, 0])
        q_mark = T("?", size=56, color=GOLD, weight=BOLD).move_to(q_circle)
        q_chip = VGroup(q_circle, q_mark)
        self.play(FadeIn(q_chip, shift=UP * 0.35, scale=0.72), run_time=0.65)
        self.play(q_chip.animate.scale(1.13), rate_func=there_and_back, run_time=0.75)
        self.play(q_chip.animate.scale(1.10), rate_func=there_and_back, run_time=0.75)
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
# S03: High school — Gene switches reset gene program (hop G7 -> HS)
# =============================================================================
class S03HsReprogram(SpokenScene):
    def construct(self):
        # Start on Grade 7 so hop is seen!
        badge = level_badge(0)
        stag = scope_tag("schematic")

        # Flat GRAY skin cell shell (rounds into GOLD iPS cell on 'keeping the donor's genome')
        cell_shell = RoundedRectangle(
            corner_radius=1.25,
            width=10.6,
            height=4.20,
            stroke_color=SKIN,
            stroke_width=4.5,
            fill_color="#141923",
            fill_opacity=0.92,
        ).move_to([0.3, -0.25, 0])

        # Inner zoomed nucleus boundary holding the single whole DNA track
        nuc_outline = RoundedRectangle(
            corner_radius=0.95,
            width=9.3,
            height=3.40,
            stroke_color=GREY,
            stroke_width=2.0,
            stroke_opacity=0.55,
            fill_color="#10151F",
            fill_opacity=0.65,
        ).move_to([0.3, -0.25, 0])
        nuc_outline.layout_ok = True

        # Single long off-white DNA track (whole throughout: never cut or broken)
        dna_track = Line([-3.75, -0.35, 0], [4.35, -0.35, 0], stroke_color=DNA_COL, stroke_width=7.5)
        dna_track.set_cap_style(CapStyleType.ROUND)

        # 12 gene bars along the track
        n_bars = 12
        xs = np.linspace(-3.25, 3.85, n_bars)
        bars = VGroup()
        for x in xs:
            b = RoundedRectangle(
                corner_radius=0.07,
                width=0.36,
                height=0.88,
                stroke_color=GREY,
                stroke_width=1.8,
                fill_color=GREY,
                fill_opacity=0.22,
            ).move_to([x, 0.14, 0])
            bars.add(b)
        skin_idx = [0, 1, 2, 3, 4]
        stem_idx = [7, 8, 9, 10, 11]

        self.add(badge, stag, cell_shell, nuc_outline, dna_track, bars)

        self.at("how are skin")
        hop_badge(self, badge, 1)

        self.at("use different genes")
        skin_prog_lab = T("skin program", size=28, color=SKIN, weight=BOLD).move_to([-1.95, 1.00, 0])
        self.play(
            *[bars[i].animate.set_fill(SKIN, opacity=0.94).set_stroke(WHITE, width=2.4) for i in skin_idx],
            FadeIn(skin_prog_lab, shift=DOWN * 0.1),
            run_time=1.3,
        )

        self.at("added gene switches")
        # Few small BLUE dots tagged 'gene switches' land on the track
        sw_targets = [
            np.array([xs[1], -0.35, 0.0]),
            np.array([xs[3], -0.35, 0.0]),
            np.array([xs[8], -0.35, 0.0]),
            np.array([xs[10], -0.35, 0.0]),
        ]
        sw_dots = VGroup(*[
            Dot(point=t + UP * 2.45, radius=0.14, color=TF, stroke_color=WHITE, stroke_width=1.6)
            for t in sw_targets
        ])
        sw_lab = T("gene switches", size=28, color=TF, weight=BOLD).move_to([2.45, 2.42, 0])
        self.play(
            FadeOut(skin_prog_lab, run_time=0.4),
            FadeIn(sw_lab, shift=DOWN * 0.1),
            FadeIn(sw_dots),
            run_time=0.55,
        )
        self.play(
            *[d.animate.move_to(t + UP * 0.15) for d, t in zip(sw_dots, sw_targets)],
            run_time=1.25,
            rate_func=smooth,
        )

        # Over several seconds, skin-program bars dim and stem-cell-program bars brighten
        stem_prog_lab = T("stem-cell program", size=28, color=IPS, weight=BOLD).move_to([2.45, 1.00, 0])
        self.play(
            *[bars[i].animate.set_fill(GREY, opacity=0.18).set_stroke(GREY, width=1.4) for i in skin_idx],
            *[bars[i].animate.set_fill(IPS, opacity=0.94).set_stroke(WHITE, width=2.4) for i in stem_idx],
            FadeIn(stem_prog_lab, shift=DOWN * 0.1, run_time=0.65),
            run_time=2.2,
            rate_func=smooth,
        )

        self.at("keeping the donor's genome")
        brace = BraceBetweenPoints([-3.75, -0.62, 0], [4.35, -0.62, 0], direction=DOWN, color=WHITE)
        genome_lab = T("donor genome kept", size=28, color=WHITE, weight=BOLD).next_to(brace, DOWN, buff=0.14)
        round_shell = RoundedRectangle(
            corner_radius=2.20,
            width=10.2,
            height=4.40,
            stroke_color=IPS,
            stroke_width=5.2,
            fill_color="#1A1914",
            fill_opacity=0.92,
        ).move_to([0.3, -0.25, 0])
        self.play(
            Create(brace),
            FadeIn(genome_lab, shift=UP * 0.1),
            Transform(cell_shell, round_shell),
            nuc_outline.animate.set_stroke(color=IPS, opacity=0.45),
            run_time=1.35,
        )
        self.play(
            brace.animate.set_stroke(width=5.0),
            genome_lab.animate.scale(1.06),
            rate_func=there_and_back,
            run_time=0.85,
        )

        self.at("that person's disease")
        pat_chip = boxed_label("patient's cells", color=IPS, size=26, pad=0.18).move_to([0.3, -2.96, 0])
        self.play(FadeIn(pat_chip, shift=UP * 0.12), run_time=0.65)
        self.play(
            cell_shell.animate.scale(1.02),
            brace.animate.shift(DOWN * 0.06),
            rate_func=there_and_back,
            run_time=0.8,
        )
        self.finish()


# =============================================================================
# S04: High school — Zoomed-in clumping, signaling, self-organization -> ring
# =============================================================================
class S04HsSelforg(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        ex_tag = T("brain organoid example (schematic)", size=22, color=GREY).move_to([3.9, -3.38, 0])

        # Zoomed-in stage centered slightly left so right-side labels have room
        cx, cy = -0.35, -0.15
        rng = np.random.default_rng(23)

        # 14 large GOLD iPS cells drifting inward from the edges into a tight clump
        n_cells = 14
        cells = VGroup()
        start_pts = []
        clump_pts = []
        # Tight packed clump (2 concentric organic rings + 2 center cells)
        clump_offsets = [
            (0.0, 0.34), (0.0, -0.34),
            (0.68, 0.0), (-0.68, 0.0),
            (0.55, 0.62), (-0.55, 0.62),
            (0.55, -0.62), (-0.55, -0.62),
            (1.22, 0.42), (-1.22, 0.42),
            (1.22, -0.42), (-1.22, -0.42),
            (0.0, 1.05), (0.0, -1.05),
        ]
        for i in range(n_cells):
            ang = TAU * i / n_cells + rng.uniform(-0.18, 0.18)
            sr = rng.uniform(3.4, 4.3)
            sp = np.array([cx + sr * np.cos(ang), cy + min(2.4, max(-2.5, sr * np.sin(ang) * 0.72)), 0.0])
            ox, oy = clump_offsets[i]
            cp = np.array([cx + ox, cy + oy, 0.0])
            start_pts.append(sp)
            clump_pts.append(cp)
            c = Circle(
                radius=0.33,
                stroke_color=WHITE,
                stroke_width=1.8,
                fill_color=IPS,
                fill_opacity=0.88,
            ).move_to(sp)
            cells.add(c)

        # Additional 12 cells fade in subtly as the bold ring expands (total 26 cells: 10 inner + 16 outer)
        self.add(badge, ex_tag, cells)

        self.at("clump together")
        self.play(
            *[c.animate.move_to(p) for c, p in zip(cells, clump_pts)],
            run_time=1.45,
            rate_func=smooth,
        )

        self.at("signal to each other")
        # Short faint WHITE signal arcs flickering between neighboring borders
        signal_arcs = VGroup()
        for i in range(n_cells):
            for j in range(i + 1, n_cells):
                d = np.linalg.norm(clump_pts[i] - clump_pts[j])
                if 0.55 < d < 0.92:
                    mid = (clump_pts[i] + clump_pts[j]) / 2
                    vec = clump_pts[j] - clump_pts[i]
                    perp = np.array([-vec[1], vec[0], 0.0])
                    perp = perp / (np.linalg.norm(perp) + 1e-6)
                    arc = ArcBetweenPoints(
                        mid + perp * 0.12 - (vec / d) * 0.12,
                        mid + perp * 0.12 + (vec / d) * 0.12,
                        angle=0.85,
                        stroke_color=WHITE,
                        stroke_width=2.6,
                        stroke_opacity=0.72,
                    )
                    arc.layout_ok = True
                    signal_arcs.add(arc)
        self.play(FadeIn(signal_arcs), run_time=0.35)
        self.play(FadeOut(signal_arcs), run_time=0.35)
        self.play(FadeIn(signal_arcs), run_time=0.35)
        self.play(FadeOut(signal_arcs), run_time=0.35)

        self.at("added signals")
        # Soft PURPLE pulses washing across the clump from the outside
        pulse1 = Circle(radius=2.95, stroke_color=SIGNAL, stroke_width=8.0, stroke_opacity=0.75,
                        fill_color=SIGNAL, fill_opacity=0.10).move_to([cx, cy, 0])
        pulse2 = Circle(radius=2.95, stroke_color=SIGNAL, stroke_width=6.0, stroke_opacity=0.65,
                        fill_color=SIGNAL, fill_opacity=0.06).move_to([cx, cy, 0])
        self.play(FadeIn(pulse1, run_time=0.25))
        self.play(pulse1.animate.scale(0.32).set_stroke(opacity=0.0).set_fill(opacity=0.0), run_time=1.05)
        self.play(FadeIn(pulse2, run_time=0.20))
        self.play(pulse2.animate.scale(0.32).set_stroke(opacity=0.0).set_fill(opacity=0.0), run_time=0.95)
        self.remove(pulse1, pulse2)

        self.at("no one places")
        self_lab = T("self-organization", size=30, color=TEXT, weight=BOLD).move_to([cx, 2.86, 0])
        # Rearrange cells smoothly with NO pointer or arrow pushing any cell
        swapped_pts = [
            clump_pts[(i + 5) % n_cells] * 0.92 + np.array([cx, cy, 0.0]) * 0.08
            for i in range(n_cells)
        ]
        self.play(
            FadeIn(self_lab, shift=DOWN * 0.1),
            *[c.animate.move_to(p) for c, p in zip(cells, swapped_pts)],
            run_time=1.6,
            rate_func=smooth,
        )

        self.at("a ring forms")
        # Expand into a bold, frame-filling cross-section ring (~64% of frame height)
        inner_r = 1.28
        outer_r = 2.08
        n_inner = 10
        n_outer = 16

        hollow_center = Circle(
            radius=0.94,
            stroke_color=PROG,
            stroke_width=2.0,
            stroke_opacity=0.65,
            fill_color="#0D131D",
            fill_opacity=0.98,
        ).move_to([cx, cy, 0])
        outer_halo = Circle(
            radius=2.45,
            stroke_color=SPEC,
            stroke_width=2.2,
            stroke_opacity=0.45,
            fill_color=SPEC,
            fill_opacity=0.06,
        ).move_to([cx, cy, 0])

        inner_pts = [
            np.array([cx + inner_r * np.cos(TAU * i / n_inner), cy + inner_r * np.sin(TAU * i / n_inner), 0.0])
            for i in range(n_inner)
        ]
        outer_pts = [
            np.array([cx + outer_r * np.cos(TAU * i / n_outer + 0.12), cy + outer_r * np.sin(TAU * i / n_outer + 0.12), 0.0])
            for i in range(n_outer)
        ]

        # Repurpose the 14 existing cells into 10 inner + 4 outer, and fade in 12 more outer cells
        extra_outer = VGroup(*[
            Circle(radius=0.32, stroke_color=WHITE, stroke_width=1.6, fill_color=IPS, fill_opacity=0.82).move_to(outer_pts[i])
            for i in range(4, n_outer)
        ])
        inner_cells = VGroup(*[cells[i] for i in range(n_inner)])
        outer_cells = VGroup(*[cells[i] for i in range(n_inner, n_cells)], *extra_outer)

        self.play(
            FadeOut(self_lab, run_time=0.4),
            FadeIn(outer_halo, run_time=0.6),
            FadeIn(hollow_center, scale=0.3, run_time=0.9),
            *[cells[i].animate.move_to(inner_pts[i]) for i in range(n_inner)],
            *[cells[n_inner + j].animate.move_to(outer_pts[j]) for j in range(4)],
            FadeIn(extra_outer, scale=0.5, run_time=0.9),
            run_time=1.35,
            rate_func=smooth,
        )

        self.at("progenitors inside")
        prog_lab = T("progenitors", size=30, color=PROG, weight=BOLD).move_to([4.55, 0.95, 0])
        prog_lead = Line(
            [cx + inner_r * np.cos(0.45) + 0.25, cy + inner_r * np.sin(0.45) + 0.10, 0],
            [prog_lab.get_left()[0] - 0.12, 0.95, 0],
            stroke_color=PROG,
            stroke_width=2.6,
        )
        prog_lead.layout_ok = True
        self.play(
            *[c.animate.set_fill(PROG, opacity=0.92).set_stroke(PROG, width=2.2) for c in inner_cells],
            Create(prog_lead),
            FadeIn(prog_lab, shift=LEFT * 0.1),
            run_time=0.85,
        )
        self.play(
            *[c.animate.scale(1.14) for c in inner_cells],
            rate_func=there_and_back,
            run_time=0.65,
        )

        self.at("specialized cells outside")
        spec_lab = T("specialized cells", size=30, color=SPEC, weight=BOLD).move_to([4.55, -0.75, 0])
        spec_lead = Line(
            [cx + outer_r * np.cos(-0.28) + 0.28, cy + outer_r * np.sin(-0.28), 0],
            [spec_lab.get_left()[0] - 0.12, -0.75, 0],
            stroke_color=SPEC,
            stroke_width=2.6,
        )
        spec_lead.layout_ok = True
        self.play(
            *[c.animate.set_fill(SPEC, opacity=0.86).set_stroke(SPEC, width=2.2) for c in outer_cells],
            Create(spec_lead),
            FadeIn(spec_lab, shift=LEFT * 0.1),
            run_time=0.85,
        )
        self.play(
            *[c.animate.scale(1.10) for c in inner_cells],
            rate_func=there_and_back,
            run_time=0.7,
        )
        self.finish()


# =============================================================================
# S06: College — Microscope field stained-section readout & division bar chart
# =============================================================================
def make_plate_bg():
    """Load media/plate_microscope_field.png stretched to cover the full frame."""
    plate_path = Path(__file__).resolve().parent / "media" / "plate_microscope_field.png"
    img = ImageMobject(str(plate_path))
    img.set_width(config.frame_width)
    if img.height < config.frame_height:
        img.set_height(config.frame_height)
    img.move_to(ORIGIN)
    img.set_z_index(-5)
    return img


def _hex_to_rgb(hex_color):
    h = hex_color.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32)


def make_rosette_layers(
    size_px=560,
    seed=101,
    n_inner=72,
    n_outer=78,
    cav_r=0.22,
    inner_r_span=(0.24, 0.48),
    outer_r_span=(0.51, 0.86),
    aspect_y=0.90,
    prog_color=PROG,
    spec_color=SPEC,
    display_height=3.6,
    center=ORIGIN,
):
    """Code-drawn realistic fluorescence stained-section rosette.
    Returns (backing_img, prog_img, spec_img) ImageMobjects stacked at `center`
    so the TEAL progenitor ring and ORANGE outer layer can brighten separately.
    """
    from PIL import Image, ImageFilter

    rng = np.random.default_rng(seed)
    c = size_px / 2.0
    yy, xx = np.mgrid[0:size_px, 0:size_px]
    dx = (xx - c) / (size_px * 0.46)
    dy = (yy - c) / (size_px * 0.46 * aspect_y)
    rr = np.sqrt(dx * dx + dy * dy)
    theta = np.arctan2(dy, dx)

    p1 = rng.uniform(0, TAU)
    p2 = rng.uniform(0, TAU)
    mod = 1.0 + 0.045 * np.sin(2 * theta + p1) + 0.030 * np.cos(3 * theta + p2)
    rn = rr / mod

    # 1. Faint dark translucent tissue backing + hollow dark center
    back = np.zeros((size_px, size_px, 4), dtype=np.float32)
    outer_edge = np.clip((0.98 - rn) / 0.10, 0.0, 1.0)
    cav_edge = np.clip((rn - cav_r) / 0.06, 0.0, 1.0)
    tissue_mask = outer_edge * cav_edge
    back[..., 0] = 18.0
    back[..., 1] = 28.0
    back[..., 2] = 42.0
    back[..., 3] = tissue_mask * 195.0
    # Subtle soft tissue silhouette rim
    rim = np.exp(-((rn - 0.90) / 0.045) ** 2) * 0.28
    back[..., 0] += rim * 120.0
    back[..., 1] += rim * 135.0
    back[..., 2] += rim * 150.0
    back[..., 3] = np.clip(back[..., 3] + rim * 110.0, 0, 255)
    # Very faint dark inner cavity floor
    cav_floor = (1.0 - cav_edge) * 0.72
    back[..., 0] += cav_floor * 8.0
    back[..., 1] += cav_floor * 12.0
    back[..., 2] += cav_floor * 18.0
    back[..., 3] = np.clip(back[..., 3] + cav_floor * 210.0, 0, 255)
    backing_arr = np.clip(back, 0, 255).astype(np.uint8)

    def _render_band(n_nuclei, r_span, col_hex, len_range, wid_range, bright_range):
        field = np.zeros((size_px, size_px), dtype=np.float32)
        for i in range(n_nuclei):
            ang = TAU * i / n_nuclei + rng.uniform(-0.07, 0.07)
            m = 1.0 + 0.045 * np.sin(2 * ang + p1) + 0.030 * np.cos(3 * ang + p2)
            rad = rng.uniform(r_span[0], r_span[1]) * m
            cx_px = c + rad * np.cos(ang) * (size_px * 0.46)
            cy_px = c + rad * np.sin(ang) * (size_px * 0.46 * aspect_y)

            nlen = rng.uniform(*len_range) * size_px
            nwid = rng.uniform(*wid_range) * size_px
            jitter = ang + rng.uniform(-0.14, 0.14)
            ca, sa = np.cos(jitter), np.sin(jitter)
            bright = rng.uniform(*bright_range)

            pad = int(max(nlen, nwid) * 1.9) + 2
            x0 = max(0, int(cx_px) - pad)
            x1 = min(size_px, int(cx_px) + pad + 1)
            y0 = max(0, int(cy_px) - pad)
            y1 = min(size_px, int(cy_px) + pad + 1)
            ly = yy[y0:y1, x0:x1] - cy_px
            lx = xx[y0:y1, x0:x1] - cx_px
            u = lx * ca + ly * sa
            v = -lx * sa + ly * ca
            dist2 = (u / nlen) ** 2 + (v / nwid) ** 2
            nuc = np.exp(-2.4 * dist2) * bright
            field[y0:y1, x0:x1] = np.maximum(field[y0:y1, x0:x1], nuc)

        # Mask out hollow center softly
        field *= np.clip((rn - cav_r * 0.92) / 0.05, 0.0, 1.0)

        # Two-pass fluorescence halo bloom using PIL GaussianBlur
        im_f = Image.fromarray(np.clip(field * 255.0, 0, 255).astype(np.uint8), mode="L")
        bloom1 = np.asarray(im_f.filter(ImageFilter.GaussianBlur(radius=4.5)), dtype=np.float32) / 255.0
        bloom2 = np.asarray(im_f.filter(ImageFilter.GaussianBlur(radius=12.0)), dtype=np.float32) / 255.0
        intensity = np.clip(field * 1.15 + bloom1 * 0.55 + bloom2 * 0.35, 0.0, 1.25)

        rgb = _hex_to_rgb(col_hex)
        # Hot cores lift slightly toward white like real fluorescence microscopy
        hot = np.clip((field - 0.55) / 0.45, 0.0, 1.0)[..., None] * 0.45
        layer = np.zeros((size_px, size_px, 4), dtype=np.float32)
        layer[..., :3] = np.clip(rgb[None, None, :] * intensity[..., None] + 255.0 * hot, 0, 255)
        layer[..., 3] = np.clip(intensity * 235.0, 0, 255)
        return layer.astype(np.uint8)

    prog_arr = _render_band(
        n_inner, inner_r_span, prog_color,
        len_range=(0.036, 0.052), wid_range=(0.014, 0.020), bright_range=(0.62, 1.05),
    )
    spec_arr = _render_band(
        n_outer, outer_r_span, spec_color,
        len_range=(0.026, 0.042), wid_range=(0.017, 0.024), bright_range=(0.56, 1.00),
    )

    objs = []
    for arr in (backing_arr, prog_arr, spec_arr):
        im = ImageMobject(arr)
        im.set_height(display_height)
        im.move_to(center)
        objs.append(im)
    return objs  # (backing, prog, spec)


class S06ColReadout(SpokenScene):
    def construct(self):
        # Start on High school so hop is seen!
        badge = level_badge(1)
        plate = make_plate_bg()
        plate.set_opacity(0.0)
        tag = T("illustrative readout", size=22, color=GREY).move_to([4.95, -3.38, 0])

        # BEAT 1: Full-width side-by-side stained-section rosettes
        left_center = np.array([-3.05, -0.35, 0.0])
        l_back, l_prog, l_spec = make_rosette_layers(
            size_px=560, seed=101, n_inner=72, n_outer=78,
            cav_r=0.22, inner_r_span=(0.24, 0.48), outer_r_span=(0.51, 0.86),
            display_height=3.65, center=left_center,
        )
        l_prog.set_opacity(0.32)
        l_spec.set_opacity(0.32)
        left_lab = T("stained section", size=28, color=TEXT, weight=BOLD).move_to([-3.05, -2.55, 0])

        # Right half (dashed neutral box, smaller intact rosette)
        right_center = np.array([3.35, -0.25, 0.0])
        r_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.18, width=4.55, height=4.45,
                             stroke_color=GREY, stroke_width=2.6).move_to([3.35, -0.25, 0]),
            num_dashes=36,
        )
        r_back, r_prog, r_spec = make_rosette_layers(
            size_px=420, seed=104, n_inner=56, n_outer=62,
            cav_r=0.22, inner_r_span=(0.24, 0.48), outer_r_span=(0.51, 0.86),
            display_height=2.25, center=right_center,
        )
        right_lab = T("untreated, stayed small", size=26, color=TEXT, weight=BOLD).move_to([3.35, -2.10, 0])
        right_group = Group(r_box, r_back, r_prog, r_spec, right_lab)

        # Start with stained section visible and cross-fade background to microscope plate
        self.add(plate, badge, tag, l_back, l_prog, l_spec, left_lab)

        self.at("how do scientists")
        hop_badge(self, badge, 2)
        self.play(plate.animate.set_opacity(1.0), run_time=0.9)

        self.at("the progenitor ring")
        prog_lab = T("progenitors", size=26, color=PROG, weight=BOLD).move_to([-0.20, 1.38, 0])
        prog_lead = Line(
            left_center + np.array([0.72, 0.56, 0.0]),
            [prog_lab.get_left()[0] - 0.10, 1.38, 0.0],
            stroke_color=PROG,
            stroke_width=2.4,
        )
        prog_lead.layout_ok = True
        self.play(
            l_prog.animate.set_opacity(1.0),
            Create(prog_lead),
            FadeIn(prog_lab, shift=LEFT * 0.1),
            run_time=0.85,
        )

        self.at("outer specialized layer")
        spec_lab = T("specialized cells", size=26, color=SPEC, weight=BOLD).move_to([0.05, 0.45, 0])
        spec_lead = Line(
            left_center + np.array([1.28, 0.16, 0.0]),
            [spec_lab.get_left()[0] - 0.10, 0.45, 0.0],
            stroke_color=SPEC,
            stroke_width=2.4,
        )
        spec_lead.layout_ok = True
        self.play(
            l_spec.animate.set_opacity(1.0),
            Create(spec_lead),
            FadeIn(spec_lab, shift=LEFT * 0.1),
            run_time=0.85,
        )

        self.at("an untreated one")
        self.play(
            FadeOut(prog_lab, run_time=0.3),
            FadeOut(prog_lead, run_time=0.3),
            FadeOut(spec_lab, run_time=0.3),
            FadeOut(spec_lead, run_time=0.3),
            FadeIn(right_group, shift=LEFT * 0.2),
            run_time=0.9,
        )

        # BEAT 2: Cross-fade to large centered code-drawn bar chart
        self.at("filming")
        chart_title = T("divisions before specializing", size=32, color=TEXT, weight=BOLD).move_to([0.55, 2.55, 0])
        title_clock = make_clock(center=[-3.02, 2.55, 0], radius=0.26)
        chart_sub = T("example model", size=22, color=GREY).move_to([0.55, 2.02, 0])

        # Axes geometry
        ox, oy = -3.05, -1.95
        ax_w, ax_h = 7.20, 3.45
        y_axis = Line([ox, oy, 0], [ox, oy + ax_h, 0], stroke_color=WHITE, stroke_width=3.0)
        x_axis = Line([ox, oy, 0], [ox + ax_w, oy, 0], stroke_color=WHITE, stroke_width=3.0)

        grid_lines = VGroup()
        y_ticks = VGroup()
        for val in (0, 1, 2, 3):
            y_pos = oy + (val / 3.0) * (ax_h - 0.35)
            tick_lab = T(str(val), size=24, color=TEXT).move_to([ox - 0.42, y_pos, 0])
            y_ticks.add(tick_lab)
            if val > 0:
                gl = Line([ox, y_pos, 0], [ox + ax_w, y_pos, 0],
                          stroke_color=GREY, stroke_width=1.4, stroke_opacity=0.40)
                gl.layout_ok = True
                grid_lines.add(gl)

        bar_w = 1.65
        h_unit = (ax_h - 0.35) / 3.0
        u_x = ox + 1.95
        t_x = ox + 5.20

        u_bar = Rectangle(width=bar_w, height=3.0 * h_unit, stroke_color=PROG, stroke_width=2.4,
                          fill_color=PROG, fill_opacity=0.88).move_to([u_x, oy + 1.5 * h_unit, 0])
        u_val = T("3", size=34, color=PROG, weight=BOLD).move_to([u_x, oy + 3.0 * h_unit + 0.36, 0])
        u_lab = T("untreated", size=28, color=TEXT, weight=BOLD).move_to([u_x, oy - 0.48, 0])

        t_bar = Rectangle(width=bar_w, height=1.0 * h_unit, stroke_color=PROG, stroke_width=2.4,
                          fill_color=PROG, fill_opacity=0.88).move_to([t_x, oy + 0.5 * h_unit, 0])
        t_val = T("1", size=34, color=PROG, weight=BOLD).move_to([t_x, oy + 1.0 * h_unit + 0.36, 0])
        t_lab = T("drug-treated", size=28, color=TEXT, weight=BOLD).move_to([t_x, oy - 0.48, 0])
        drug_dot = Dot(t_lab.get_left() + LEFT * 0.22, radius=0.09, color=DRUG)
        drug_dot.layout_ok = True

        beat1 = Group(l_back, l_prog, l_spec, left_lab, right_group)
        axes_g = VGroup(grid_lines, y_axis, x_axis, y_ticks, chart_title, title_clock, chart_sub, u_lab, t_lab, drug_dot)

        self.play(
            FadeOut(beat1, run_time=0.55),
            FadeIn(axes_g, shift=UP * 0.12, run_time=0.65),
        )

        self.at("untreated")
        self.play(
            GrowFromEdge(u_bar, DOWN),
            FadeIn(u_val, shift=UP * 0.15),
            run_time=0.7,
            rate_func=smooth,
        )

        self.at("drug")
        self.play(
            GrowFromEdge(t_bar, DOWN),
            FadeIn(t_val, shift=UP * 0.15),
            drug_dot.animate.scale(1.35),
            run_time=0.6,
            rate_func=smooth,
        )
        self.play(drug_dot.animate.scale(1.0 / 1.35), run_time=0.25)
        # Hold Beat 2 steady until scene ends (~1.0-1.5 s)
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
        org_t = make_organoid(center=[3.15, 0.88, 0], outer_r=1.02, seed=11, n_prog=10, n_spec=16)
        org_t_small = make_organoid(center=[3.15, 0.88, 0], outer_r=0.86, seed=12, n_prog=8, n_spec=12, cell_ref_r=1.02)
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
            FadeOut(org_t), FadeIn(org_t_small),  # fewer cells, same cell diameter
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
        u_quad_final = VGroup(
            Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
            Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
            Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
            Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
        ).arrange_in_grid(rows=2, cols=2, buff=0.06)
        u_row_final = VGroup(
            Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
            Arrow(LEFT * 0.14, RIGHT * 0.14, stroke_width=2.2, color=GREY, buff=0, max_tip_length_to_length_ratio=0.45),
            VGroup(
                Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
                Circle(radius=0.11, color=PROG, fill_color=PROG, fill_opacity=0.85, stroke_width=1.5),
            ).arrange(RIGHT, buff=0.06),
            Arrow(LEFT * 0.14, RIGHT * 0.14, stroke_width=2.2, color=GREY, buff=0, max_tip_length_to_length_ratio=0.45),
            u_quad_final,
            Arrow(LEFT * 0.14, RIGHT * 0.14, stroke_width=2.2, color=GREY, buff=0, max_tip_length_to_length_ratio=0.45),
            T("?", size=32, color=TEXT, weight=BOLD),
        ).arrange(RIGHT, buff=0.13).move_to([-2.22, -1.72, 0])
        u_start, u_arr1, u_pair1, u_arr2, u_quad, u_arr3, u_qmark = u_row_final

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

        # Round 2: untreated divides a second time (2 -> 4 equal-diameter cells; treated stays at 1 division)
        cnt_u_2 = T("2 divisions", size=26, color=PROG, weight=BOLD).move_to([-1.40, -0.99, 0])
        self.play(
            ang_u.animate.set_value(TAU * 1.0),
            FadeIn(u_arr2), FadeIn(u_quad, scale=0.6),
            Transform(cnt_u, cnt_u_2),
            run_time=0.85,
            rate_func=smooth,
        )

        # Round 3: untreated divides a third time (held as '?' so no final total is shown before the pause)
        cnt_u_3 = T("3 divisions", size=26, color=PROG, weight=BOLD).move_to([-1.40, -0.99, 0])
        self.play(
            ang_u.animate.set_value(TAU * 1.5),
            FadeIn(u_arr3), FadeIn(u_qmark, scale=0.7),
            u_quad.animate(rate_func=there_and_back).scale(1.12),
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

        icon_t_org = make_organoid(center=ORIGIN, outer_r=0.27, seed=12, n_prog=4, n_spec=6, cell_ref_r=0.28)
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
            rate_func=smooth,
            run_time=0.9,
        )
        self.play(
            icon_t[0].animate.set_stroke(width=6.5),
            rate_func=there_and_back,
            run_time=0.6,
        )
        self.finish()


# =============================================================================
# S10: Graduate Controls — Same donor & batch vs failed control (hop Col -> Grad)
# =============================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        # Start on College so hop to Graduate is seen!
        badge = level_badge(2)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        # LEFT HALF: matched pair from same donor, same batch
        lu_x, lt_x, row_y = -4.50, -1.80, -0.05
        d_u = make_dish(radius=1.16, center=[lu_x, row_y, 0], stroke_w=3.2)
        o_u = make_organoid(center=[lu_x, row_y, 0], outer_r=0.46, seed=31, n_prog=10, n_spec=16)
        l_u = T("untreated", size=26, color=TEXT, weight=BOLD).move_to([lu_x, row_y + 1.44, 0])

        d_t = make_dish(radius=1.16, center=[lt_x, row_y, 0], stroke_w=3.2)
        o_t = make_organoid(center=[lt_x, row_y, 0], outer_r=0.46, seed=32, n_prog=8, n_spec=12)
        l_t = T("treated", size=26, color=TEXT, weight=BOLD).move_to([lt_x, row_y + 1.44, 0])

        rng = np.random.default_rng(91)
        dot_targets = [
            np.array([lt_x + rng.uniform(-0.82, 0.82), row_y + rng.uniform(-0.82, 0.82), 0.0])
            for _ in range(7)
        ]
        drug_dots = VGroup(*[
            Dot(p + UP * 1.1, radius=0.055, color=DRUG)
            for p in dot_targets
        ])
        for d in drug_dots:
            d.layout_ok = True

        left_brace = BraceBetweenPoints([lu_x - 0.85, -1.35, 0], [lt_x + 0.85, -1.35, 0], direction=DOWN, color=WHITE)
        left_tag = T("same donor, same batch", size=24, color=WHITE, weight=BOLD).next_to(left_brace, DOWN, buff=0.14)

        self.at("what could fool")
        hop_badge(self, badge, 3)

        self.at("always compare")
        self.play(
            FadeIn(d_u), FadeIn(o_u), FadeIn(l_u),
            FadeIn(d_t), FadeIn(o_t), FadeIn(l_t),
            FadeIn(drug_dots),
            *[d.animate.move_to(p) for d, p in zip(drug_dots, dot_targets)],
            run_time=1.25,
        )

        self.at("same donor")
        self.play(Create(left_brace), FadeIn(left_tag, shift=UP * 0.1), run_time=0.7)

        self.at("untreated ones")
        self.play(
            o_u.animate.scale(1.92),  # healthy thick TEAL-and-ORANGE ring (0.46 -> 0.88)
            o_t.animate.scale(1.12),  # smaller treated ring (0.46 -> 0.52)
            run_time=1.25,
            rate_func=smooth,
        )

        # RIGHT HALF: failed control (another batch where BOTH stay small, intact rings)
        ru_x, rt_x = 1.80, 4.50
        r_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.18, width=5.65, height=3.80,
                             stroke_color=WHITE, stroke_width=2.6).move_to([3.15, 0.15, 0]),
            num_dashes=42,
        )
        r_head = T("failed control", size=26, color=WHITE, weight=BOLD).move_to([3.15, 2.36, 0])

        rd_u = make_dish(radius=1.12, center=[ru_x, row_y, 0], stroke_w=3.0)
        ro_u = make_organoid(center=[ru_x, row_y, 0], outer_r=0.46, seed=41, n_prog=10, n_spec=16)
        rl_u = T("untreated", size=26, color=TEXT, weight=BOLD).move_to([ru_x, row_y + 1.40, 0])

        rd_t = make_dish(radius=1.12, center=[rt_x, row_y, 0], stroke_w=3.0)
        ro_t = make_organoid(center=[rt_x, row_y, 0], outer_r=0.46, seed=42, n_prog=10, n_spec=16)
        rl_t = T("treated", size=26, color=TEXT, weight=BOLD).move_to([rt_x, row_y + 1.40, 0])

        r_dots = VGroup(*[
            Dot([rt_x + rng.uniform(-0.78, 0.78), row_y + rng.uniform(-0.78, 0.78), 0.0], radius=0.055, color=DRUG)
            for _ in range(7)
        ])
        for d in r_dots:
            d.layout_ok = True

        right_panel = VGroup(r_box, r_head, rd_u, ro_u, rl_u, rd_t, ro_t, rl_t, r_dots)

        self.at("if they shrink too")
        self.play(FadeIn(right_panel, shift=LEFT * 0.35), run_time=0.95)

        self.at("the batch is suspect")
        banner = boxed_label(
            "batch suspect: drug effect unclear",
            color=WHITE,
            size=24,
            pad=0.18,
            stroke=2.6,
            fill_opacity=0.14,
        ).move_to([3.15, -2.35, 0])
        self.play(FadeIn(banner, shift=UP * 0.12), run_time=0.75)
        self.play(ro_u.animate.scale(0.92), ro_t.animate.scale(0.92), rate_func=there_and_back, run_time=0.75)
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
# S12: Graduate Enabled — Uninfected vs Zika-exposed fluorescence rosettes
# =============================================================================
def make_caliper_bracket(x_inner, x_outer, y, color=WHITE, tick_h=0.22):
    """Horizontal neutral caliper bracket (no numbers) highlighting layer thickness."""
    bar = Line([x_inner, y, 0], [x_outer, y, 0], stroke_color=color, stroke_width=3.0)
    t_l = Line([x_inner, y - tick_h / 2, 0], [x_inner, y + tick_h / 2, 0], stroke_color=color, stroke_width=3.0)
    t_r = Line([x_outer, y - tick_h / 2, 0], [x_outer, y + tick_h / 2, 0], stroke_color=color, stroke_width=3.0)
    g = VGroup(bar, t_l, t_r)
    for m in g:
        m.layout_ok = True
    return g


class S12GradEnabled(SpokenScene):
    def construct(self):
        plate = make_plate_bg()
        badge = level_badge(3)
        tag = T("one example (schematic)", size=22, color=GREY).move_to([4.65, -3.38, 0])

        # LEFT HALF: healthy full-size rosette ('uninfected')
        lx, ly = -2.85, -0.15
        lh = 3.85
        l_back, l_prog, l_spec = make_rosette_layers(
            size_px=560, seed=201, n_inner=74, n_outer=80,
            cav_r=0.22, inner_r_span=(0.24, 0.48), outer_r_span=(0.51, 0.87),
            display_height=lh, center=[lx, ly, 0],
        )
        l_lab = T("uninfected", size=30, color=TEXT, weight=BOLD).move_to([lx, 2.02, 0])

        # RIGHT HALF: smaller Zika-exposed rosette with sparser inner ring & thinner outer layer
        rx, ry = 3.15, -0.15
        rh = 2.55
        r_back, r_prog, r_spec = make_rosette_layers(
            size_px=460, seed=202, n_inner=44, n_outer=36,
            cav_r=0.26, inner_r_span=(0.28, 0.50), outer_r_span=(0.54, 0.72),
            display_height=rh, center=[rx, ry, 0],
        )
        r_lab = T("Zika-exposed", size=30, color=TEXT, weight=BOLD).move_to([rx, 2.02, 0])

        # Few small dark neutral virus dots scattering faintly outside the outer rim
        rng = np.random.default_rng(305)
        virus_dots = VGroup()
        for a in [0.35, 1.15, 2.10, 3.05, 4.15, 5.25]:
            dist = rh * 0.50 + rng.uniform(0.10, 0.34)
            pos = np.array([rx + dist * np.cos(a), ry + dist * np.sin(a) * 0.90, 0.0])
            vd = Dot(pos, radius=0.085, color="#3A3F4B", stroke_color=GREY, stroke_width=1.4)
            vd.set_opacity(0.82)
            vd.layout_ok = True
            virus_dots.add(vd)

        # Caliper brackets highlighting the outer ORANGE layer thickness on both sections
        l_cal = make_caliper_bracket(lx + lh * 0.46 * 0.51, lx + lh * 0.46 * 0.87, ly)
        r_cal = make_caliper_bracket(rx + rh * 0.46 * 0.54, rx + rh * 0.46 * 0.72, ry)

        bottom_lab = T("Zika stunts growth: thinner outer layer", size=30, color=WHITE, weight=BOLD).move_to([0.15, -2.62, 0])

        self.add(plate, badge, tag, l_back, l_prog, l_spec, l_lab)

        self.at("zika")
        self.play(
            FadeIn(Group(r_back, r_prog, r_spec), scale=0.88),
            FadeIn(r_lab, shift=DOWN * 0.1),
            FadeIn(virus_dots),
            run_time=1.05,
        )

        self.at("leaving a thinner outer layer")
        self.play(
            Create(l_cal),
            Create(r_cal),
            FadeIn(bottom_lab, shift=UP * 0.1),
            run_time=0.9,
        )
        self.play(
            l_cal.animate.shift(UP * 0.05),
            r_cal.animate.shift(UP * 0.05),
            rate_func=there_and_back,
            run_time=0.65,
        )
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
