# =============================================================================
# CELL CULTURE: KEEPING CELLS ALIVE OUTSIDE THE BODY (method-cell-culture-ladder)
# =============================================================================
# COLOUR MAP (one colour per concept, kept across the entire film):
#   CELL_COLOR    = TEAL (#3FB8C0)    living cells from the original tissue
#   NUCLEUS_COLOR = #1A5E66           nuclei inside living cells
#   COND_COLOR    = #4A90D9 (BLUE)    supporting conditions (medium, liquid,
#                                     nutrients, salts, temperature, greenhouse
#                                     shelter/water, body signals)
#   SUBST_COLOR   = #E8A234 (AMBER)   the tested substance
#   HAZARD_COLOR  = RED               hazards, microbes, mycoplasma, failed
#                                     checks, unreliable bracket, mix-up warning
#   PASS_COLOR    = GREEN             passed checks ("none detected", "donor match")
#   OTHER_DONOR   = #A678D4 (PURPLE)  cells from a different donor (always)
#   GOLD          = #D4A843           level badge rung & name, HopLadder, question
#   TEXT          = pale off-white    dish outlines, labels, neutral indicators
#
# ONE WORLD CARRIED:
#   A schematic top-down culture dish holding living TEAL cells (with dark teal
#   nuclei), first as a close-packed tissue patch, then bathed in BLUE medium,
#   split into explant vs separated cells, then duplicated into a matched pair
#   of dishes ("control" vs "with substance") with live-count bars beneath them.
#
# PER-SCENE MOTION PLAN (what changes and what it is computed from):
#   s00_g7_hook            Tissue patch zooms in, then shifts into a clear dish
#                          beside the open question.
#   s01_title              Standard TitleCard (2.0 s).
#   s02_g7_culture         Greenhouse analogy appears; BLUE liquid fills the dish;
#                          unnumbered clock hand rotates as dish zooms; BLUE flow
#                          refreshes the liquid.
#   s03_hs_preparations    Hex hops 0->1. Left dish zooms on intact explant; right
#                          patch loosens into separated intact cells distributed
#                          with fixed seed; one cell is traced as it settles;
#                          bracket groups both as primary cultures.
#   s04_hs_conditions      Separated-cells dish enlarges; BLUE nutrient dots move
#                          inside medium; side-section shows cells settling and
#                          flattening vs one floating cell rounding/dimming;
#                          thermometer column rises and holds; sterile pipette
#                          delivers BLUE medium with lid lift/replace; brief RED
#                          microbe inset appears and clears.
#   s05_hs_uses            Three clause-timed objects beside the dish: drug vial
#                          + well, flask + tagged virus particle, neuron with
#                          extending fiber.
#   s06_col_comparison     Hex hops 1->2. Cells physically split evenly into two
#                          matching dishes; two pipettes add equal BLUE liquid,
#                          right carrying AMBER dots that disperse; matching
#                          condition indicators appear.
#   s07_col_predict        Shared clock advances; snapshot shifts from 6/6 cells
#                          to 8/12 cells with bars scaled strictly to exact
#                          counts (0.11 * count); question card appears.
#   s08_pause              PredictPause holding s07 final state + 4.5 s ring.
#   s09_col_answer         Right gain bar pulses; schematic inset shows division
#                          (+1 tally) and death (-1 tally); closed lid + formula
#                          gain = divisions - deaths; ? marks on both causes;
#                          3 tracked single cells with clock: 1 divides, 1 dims.
#   s10_grad_contamination Hex hops 2->3. Separate mycoplasma inset with RED specks
#                          and nudged growth bar; clears; test cards show GREEN
#                          "none detected" then right swaps to RED "detected" and
#                          comparison bracket turns RED "unreliable".
#   s11_grad_identity      Separate donor inset shows PURPLE cells multiplying
#                          among TEAL cells; clears; DNA strips align (GREEN
#                          "donor match"); two cell shapes share identical strips
#                          with ?; mismatching strips show RED "possible mix-up".
#   s12_grad_limit         "inside body" tissue cross-section receives BLUE signal
#                          pulses; only some reach dishes at right; AMBER dot
#                          enters body tissue beside GOLD ?.
#   s13_grad_enabled       Three clause-timed objects beside dish: cell fate
#                          (two contrasting shapes), nerve growth factor vial,
#                          porous tissue engineering scaffold with TEAL cells.
#   s14_close              Full HopLadder (here=3) expands at left beside the
#                          dish; four rung titles fill in on script cues.
#   s15_end                Standard EndCard with script.endLine (3.5 s).
# =============================================================================

import numpy as np
from bp_parts import *
from bp_ladder import HopLadder

# ---------------------------------------------------------------------------
# COLOUR PALETTE
# ---------------------------------------------------------------------------
CELL_COLOR = TEAL          # #3FB8C0
NUCLEUS_COLOR = "#1A5E66"  # dark teal
COND_COLOR = "#4A90D9"     # distinct medium blue (not aqua/teal)
SUBST_COLOR = "#E8A234"    # amber
HAZARD_COLOR = RED
PASS_COLOR = GREEN
OTHER_DONOR = "#A678D4"    # purple

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ---------------------------------------------------------------------------
# LEVEL BADGE (fixed position inside x: -6.3..-3.6, y: 1.7..3.5)
# ---------------------------------------------------------------------------
def level_badge(level_index):
    """Mini HopLadder in the top-left corner with level name in GOLD bold 32."""
    x = -5.92
    half = 0.20
    y_bot = 1.92
    sp = 0.38
    top = y_bot + 3 * sp
    rails = VGroup(
        Line([x - half, y_bot - 0.14, 0], [x - half, top + 0.32, 0], color=TEXT, stroke_width=2.8),
        Line([x + half, y_bot - 0.14, 0], [x + half, top + 0.32, 0], color=TEXT, stroke_width=2.8),
    )
    rungs = VGroup(*[
        Line([x - half, y_bot + i * sp, 0], [x + half, y_bot + i * sp, 0], color=TEXT, stroke_width=3.5)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold_rung = Line(
        [x - half * 0.85, y_bot + level_index * sp, 0],
        [x + half * 0.85, y_bot + level_index * sp, 0],
        color=GOLD, stroke_width=4.0,
    )
    hx = hex_mascot(0.32)
    hx.move_to([x, y_bot + level_index * sp + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True
    gold_rung.layout_ok = True
    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.14, (y_bot + top) / 2, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold_rung, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold_rung = gold_rung
    g.hex = hx
    g.label = label
    g.x = x
    g.y_bot = y_bot
    g.sp = sp
    g.level_index = level_index
    return g


def badge_hop(scene, badge, new_index, run_time=0.6):
    """Hex hops up one rung in a short arc; gold rung moves; label replaces cleanly."""
    target_y = badge.y_bot + new_index * badge.sp
    target_hex = np.array([badge.x, target_y + badge.hex.height / 2 + 0.03, 0])
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_index], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([badge.x + 0.20 + 0.14, (badge.y_bot + badge.y_bot + 3 * badge.sp) / 2, 0], aligned_edge=LEFT)
    badge.level_index = new_index
    badge.remove(old_label)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold_rung.animate.move_to([badge.x, target_y, 0]),
        FadeOut(old_label, run_time=run_time * 0.4),
        run_time=run_time * 0.7,
    )
    badge.add(new_label)
    badge.label = new_label
    scene.play(
        FadeIn(new_label, run_time=run_time * 0.35),
        run_time=run_time * 0.35,
    )
    scene.play(
        badge.animate.scale(1.12),
        run_time=0.14,
        rate_func=there_and_back,
    )


# ---------------------------------------------------------------------------
# REUSABLE BIOLOGICAL DRAWINGS (schematic)
# ---------------------------------------------------------------------------
def make_cell(radius=0.22, color=CELL_COLOR, nucleus_color=NUCLEUS_COLOR, stroke_color=TEXT, stroke_width=2.0, fill_opacity=0.88):
    """Single living cell with dark nucleus."""
    body = Circle(radius=radius, fill_color=color, fill_opacity=fill_opacity, stroke_color=stroke_color, stroke_width=stroke_width)
    nuc = Circle(radius=radius * 0.42, fill_color=nucleus_color, fill_opacity=0.95, stroke_width=0).move_to(body.get_center())
    g = VGroup(body, nuc)
    g.body = body
    g.nuc = nuc
    return g


def make_flat_cell(width=0.62, height=0.24, color=CELL_COLOR):
    """Side-view flattened cell attached to dish floor."""
    body = Ellipse(width=width, height=height, fill_color=color, fill_opacity=0.88, stroke_color=TEXT, stroke_width=1.8)
    nuc = Ellipse(width=width * 0.34, height=height * 0.55, fill_color=NUCLEUS_COLOR, fill_opacity=0.95, stroke_width=0).move_to(body)
    return VGroup(body, nuc)


def make_tissue_patch(center=ORIGIN, scale=1.0):
    """Close-packed hexagonal-ish patch of 13 TEAL cells with pale outline."""
    rng = np.random.default_rng(7)
    offsets = [(0, 0)]
    r_step = 0.42
    for k in range(6):
        ang = k * TAU / 6
        offsets.append((r_step * np.cos(ang), r_step * np.sin(ang)))
    for k in range(6):
        ang = k * TAU / 6 + TAU / 12
        offsets.append((r_step * 1.72 * np.cos(ang), r_step * 1.72 * np.sin(ang)))
    cells = VGroup()
    for ox, oy in offsets:
        j = rng.uniform(-0.02, 0.02, 2)
        c = make_cell(radius=0.215)
        c.move_to([ox + j[0], oy + j[1], 0])
        cells.add(c)
    outline = Circle(radius=0.98, stroke_color=TEXT, stroke_width=2.5, fill_color=CELL_COLOR, fill_opacity=0.14)
    outline.move_to(ORIGIN)
    g = VGroup(outline, cells)
    g.cells = cells
    g.outline = outline
    g.scale(scale).move_to(center)
    return g


def make_dish(radius=1.65, center=ORIGIN, liquid_opacity=0.0, liquid_color=COND_COLOR):
    """Clear top-down circular culture dish with optional BLUE liquid fill."""
    outer = Circle(radius=radius, stroke_color=TEXT, stroke_width=3.5, fill_color=BG, fill_opacity=0.55)
    rim = Circle(radius=radius * 0.94, stroke_color=GREY, stroke_width=1.4, fill_opacity=0)
    liquid = Circle(radius=radius * 0.91, stroke_width=0, fill_color=liquid_color, fill_opacity=liquid_opacity)
    g = VGroup(outer, liquid, rim).move_to(center)
    g.outer = outer
    g.liquid = liquid
    g.rim = rim
    g.radius = radius
    return g


def scattered_positions(n, radius, seed=42, min_dist=0.42):
    """Deterministic well-spaced positions inside a circle of given radius."""
    rng = np.random.default_rng(seed)
    pts = []
    attempts = 0
    while len(pts) < n and attempts < 2000:
        attempts += 1
        ang = rng.uniform(0, TAU)
        r = radius * np.sqrt(rng.uniform(0.02, 1.0))
        p = np.array([r * np.cos(ang), r * np.sin(ang), 0.0])
        if all(np.linalg.norm(p - q) >= min_dist for q in pts):
            pts.append(p)
    return pts


def make_clock(radius=0.46, center=ORIGIN, color=TEXT):
    """Unnumbered schematic clock face with hour and minute hands."""
    face = Circle(radius=radius, stroke_color=color, stroke_width=2.8, fill_color=BG, fill_opacity=0.92).move_to(center)
    ticks = VGroup(*[
        Line(
            face.get_center() + radius * 0.78 * np.array([np.cos(a), np.sin(a), 0]),
            face.get_center() + radius * 0.94 * np.array([np.cos(a), np.sin(a), 0]),
            color=color, stroke_width=2.0,
        )
        for a in np.linspace(0, TAU, 12, endpoint=False)
    ])
    hand_h = Line(face.get_center(), face.get_center() + UP * radius * 0.44, color=color, stroke_width=3.2)
    hand_m = Line(face.get_center(), face.get_center() + UP * radius * 0.68, color=GOLD, stroke_width=2.5)
    pivot = Dot(face.get_center(), radius=0.045, color=color)
    g = VGroup(face, ticks, hand_h, hand_m, pivot)
    g.face = face
    g.hand_h = hand_h
    g.hand_m = hand_m
    return g


def make_two_dishes(left_n=6, right_n=6, dish_r=1.42, y=0.35, dx=2.75, amber_dots=True, show_bars=False, start_n=6, bar_unit=0.11, bar_gap=1.55):
    """Matched left (control) and right (with substance) dishes, optionally with proportional count bars."""
    lc = np.array([-dx, y, 0.0])
    rc = np.array([dx, y, 0.0])
    d_left = make_dish(radius=dish_r, center=lc, liquid_opacity=0.34)
    d_right = make_dish(radius=dish_r, center=rc, liquid_opacity=0.34)

    l_pts = scattered_positions(left_n, dish_r * 0.72, seed=101, min_dist=0.36)
    r_pts = scattered_positions(right_n, dish_r * 0.72, seed=202, min_dist=0.36)
    c_rad = 0.16 if max(left_n, right_n) <= 8 else 0.145
    cells_left = VGroup(*[make_cell(radius=c_rad).move_to(lc + p) for p in l_pts])
    cells_right = VGroup(*[make_cell(radius=c_rad).move_to(rc + p) for p in r_pts])

    amber = VGroup()
    if amber_dots:
        rng = np.random.default_rng(303)
        for _ in range(18):
            ang = rng.uniform(0, TAU)
            rr = dish_r * 0.78 * np.sqrt(rng.uniform(0.05, 1.0))
            amber.add(Dot(rc + np.array([rr * np.cos(ang), rr * np.sin(ang), 0.0]), radius=0.042, color=SUBST_COLOR))

    lab_left = T("control", size=26, color=COND_COLOR, weight=BOLD).next_to(d_left, UP, buff=0.16)
    lab_right = T("with substance", size=26, color=SUBST_COLOR, weight=BOLD).next_to(d_right, UP, buff=0.16)

    g = VGroup(d_left, d_right, amber, cells_left, cells_right, lab_left, lab_right)
    g.d_left, g.d_right = d_left, d_right
    g.cells_left, g.cells_right = cells_left, cells_right
    g.amber = amber
    g.lab_left, g.lab_right = lab_left, lab_right

    if show_bars:
        bar_base_y = y - dish_r - bar_gap
        bar_w = 0.76
        lh = left_n * bar_unit
        rh = right_n * bar_unit
        sh = start_n * bar_unit
        base_l = Line([lc[0] - 0.65, bar_base_y, 0], [lc[0] + 0.65, bar_base_y, 0], color=TEXT, stroke_width=2.2)
        base_r = Line([rc[0] - 0.65, bar_base_y, 0], [rc[0] + 0.65, bar_base_y, 0], color=TEXT, stroke_width=2.2)
        bar_l = Rectangle(width=bar_w, height=lh, fill_color=CELL_COLOR, fill_opacity=0.88, stroke_color=TEXT, stroke_width=1.8)
        bar_l.move_to([lc[0], bar_base_y + lh / 2, 0])
        bar_r = Rectangle(width=bar_w, height=rh, fill_color=CELL_COLOR, fill_opacity=0.88, stroke_color=TEXT, stroke_width=1.8)
        bar_r.move_to([rc[0], bar_base_y + rh / 2, 0])
        tick_l = DashedLine([lc[0] - 0.56, bar_base_y + sh, 0], [lc[0] + 0.56, bar_base_y + sh, 0], color=TEXT, stroke_width=2.0, dash_length=0.08).set_opacity(0.65)
        tick_r = DashedLine([rc[0] - 0.56, bar_base_y + sh, 0], [rc[0] + 0.56, bar_base_y + sh, 0], color=TEXT, stroke_width=2.0, dash_length=0.08).set_opacity(0.65)
        bar_lab = T("living cells", size=24, color=TEXT).move_to([0, bar_base_y + 0.35, 0])
        bars = VGroup(base_l, base_r, bar_l, bar_r, tick_l, tick_r, bar_lab)
        g.add(bars)
        g.bars = bars
        g.bar_l, g.bar_r = bar_l, bar_r
        g.tick_l, g.tick_r = tick_l, tick_r
        g.bar_lab = bar_lab
        g.bar_base_y = bar_base_y
        g.bar_w = bar_w
        g.bar_unit = bar_unit
        g.start_n = start_n

    return g


def make_pipette(center=ORIGIN, carry_amber=False):
    """Simple schematic transfer pipette tilted downward."""
    tube = RoundedRectangle(width=0.18, height=1.15, corner_radius=0.04, fill_color=COND_COLOR, fill_opacity=0.45, stroke_color=TEXT, stroke_width=2.0)
    tip = Polygon([-0.09, -0.575, 0], [0.09, -0.575, 0], [0.02, -1.0, 0], [-0.02, -1.0, 0],
                  fill_color=COND_COLOR, fill_opacity=0.65, stroke_color=TEXT, stroke_width=2.0)
    bulb = RoundedRectangle(width=0.34, height=0.42, corner_radius=0.14, fill_color=GREY, fill_opacity=0.6, stroke_color=TEXT, stroke_width=2.0)
    bulb.next_to(tube, UP, buff=-0.02)
    g = VGroup(tube, tip, bulb)
    if carry_amber:
        dots = VGroup(*[Dot([0, -0.25 - i * 0.16, 0], radius=0.045, color=SUBST_COLOR) for i in range(4)])
        g.add(dots)
    return g.move_to(center)


# ---------------------------------------------------------------------------
# SCENES
# ---------------------------------------------------------------------------
class S00G7Hook(SpokenScene):
    def construct(self):
        tag = scope_tag("schematic")
        patch = make_tissue_patch(center=ORIGIN, scale=1.55)
        self.add(tag, patch)

        # Slowly zoom in as the narrator introduces living cells in tissue
        self.play(patch.animate.scale(1.18), run_time=max(0.5, self.t_of("how can scientists") - 0.2), rate_func=smooth)

        self.at("how can scientists")
        dish = make_dish(radius=2.0, center=LEFT * 1.9, liquid_opacity=0.0)
        q = VGroup(
            T("Keep them alive", size=34, color=GOLD, weight=BOLD),
            T("outside the body?", size=34, color=GOLD, weight=BOLD),
        ).arrange(DOWN, buff=0.16, aligned_edge=LEFT).move_to(RIGHT * 3.15)
        self.play(
            FadeIn(dish),
            patch.animate.scale(0.66).move_to(dish.get_center()),
            FadeIn(q, shift=LEFT * 0.2),
            run_time=1.4,
        )
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Cell Culture: Keeping Cells Alive Outside the Body"


class S02G7Culture(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        dish = make_dish(radius=1.95, center=LEFT * 0.55 + DOWN * 0.15, liquid_opacity=0.0)
        patch = make_tissue_patch(center=dish.get_center(), scale=1.08)
        self.add(badge, tag, dish, patch)

        self.at("greenhouse")
        # Side-view glass greenhouse analogy
        gh_base = Rectangle(width=2.1, height=1.05, stroke_color=COND_COLOR, stroke_width=2.8, fill_color=COND_COLOR, fill_opacity=0.16)
        gh_roof = Polygon(gh_base.get_corner(UL), gh_base.get_top() + UP * 0.55, gh_base.get_corner(UR),
                          stroke_color=COND_COLOR, stroke_width=2.8, fill_color=COND_COLOR, fill_opacity=0.16)
        plants = VGroup(*[
            VGroup(
                Line([x, -0.45, 0], [x, -0.05, 0], color=PASS_COLOR, stroke_width=3.0),
                Ellipse(width=0.22, height=0.12, fill_color=PASS_COLOR, fill_opacity=0.85, stroke_width=0).move_to([x - 0.1, -0.18, 0]).rotate(0.45),
                Ellipse(width=0.22, height=0.12, fill_color=PASS_COLOR, fill_opacity=0.85, stroke_width=0).move_to([x + 0.1, -0.12, 0]).rotate(-0.45),
            )
            for x in (-0.55, 0.0, 0.55)
        ]).move_to(gh_base.get_center() + DOWN * 0.2)
        water_pipe = Line(gh_base.get_right() + RIGHT * 0.45 + DOWN * 0.3, gh_base.get_right() + DOWN * 0.3, color=COND_COLOR, stroke_width=4.0)
        gh_lab = T("greenhouse analogy", size=24, color=COND_COLOR).next_to(gh_base, DOWN, buff=0.18)
        greenhouse = VGroup(gh_base, gh_roof, plants, water_pipe, gh_lab).move_to(RIGHT * 3.85 + DOWN * 0.1)
        self.play(FadeIn(greenhouse, shift=LEFT * 0.2), run_time=0.9)

        self.at("surroundings they need")
        self.play(
            FadeOut(greenhouse),
            dish.liquid.animate.set_fill(COND_COLOR, opacity=0.38),
            run_time=1.3,
        )
        liq_lab = T("culture liquid", size=26, color=COND_COLOR).next_to(dish, RIGHT, buff=0.35)
        self.play(FadeIn(liq_lab), run_time=0.6)

        self.at("watch the cells")
        clk = make_clock(radius=0.58, center=RIGHT * 3.45 + UP * 0.85)
        self.play(FadeOut(liq_lab), FadeIn(clk), run_time=0.6)
        self.play(
            Rotate(clk.hand_m, angle=-TAU * 1.15, about_point=clk.face.get_center()),
            Rotate(clk.hand_h, angle=-TAU * 0.18, about_point=clk.face.get_center()),
            dish.animate.scale(1.12),
            patch.animate.scale(1.12),
            run_time=2.0,
            rate_func=smooth,
        )

        self.at("change what surrounds")
        in_arrow = Arrow(dish.get_left() + LEFT * 0.95, dish.get_left() + LEFT * 0.12, color=COND_COLOR, stroke_width=4.5, buff=0)
        out_arrow = Arrow(dish.get_right() + RIGHT * 0.12, dish.get_right() + RIGHT * 0.95, color=COND_COLOR, stroke_width=4.5, buff=0)
        refresh_wave = Arc(radius=dish.radius * 0.82, start_angle=PI * 0.65, angle=PI * 0.7, arc_center=dish.get_center(),
                           color=COND_COLOR, stroke_width=6.0).set_opacity(0.85)
        self.play(
            FadeIn(in_arrow), FadeIn(out_arrow), Create(refresh_wave),
            dish.liquid.animate.set_fill(COND_COLOR, opacity=0.46),
            run_time=1.1,
        )
        self.play(FadeOut(refresh_wave), run_time=0.4)
        self.finish()


class S03HsPreparations(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        dish_l = make_dish(radius=1.65, center=LEFT * 1.2 + DOWN * 0.25, liquid_opacity=0.38)
        patch_l = make_tissue_patch(center=dish_l.get_center(), scale=0.95)
        self.add(badge, tag, dish_l, patch_l)

        self.at("keep a piece")
        badge_hop(self, badge, 1, run_time=0.6)
        self.play(
            dish_l.animate.move_to(LEFT * 2.55 + DOWN * 0.3),
            patch_l.animate.move_to(LEFT * 2.55 + DOWN * 0.3).scale(1.12),
            run_time=1.1,
        )

        self.at("explant")
        ex_lab = T("explant", size=28, color=CELL_COLOR, weight=BOLD).next_to(dish_l, UP, buff=0.18)
        self.play(FadeIn(ex_lab), run_time=0.5)

        self.at("or separate")
        dish_r = make_dish(radius=1.65, center=RIGHT * 2.55 + DOWN * 0.3, liquid_opacity=0.38)
        patch_r = make_tissue_patch(center=LEFT * 2.55 + DOWN * 0.3, scale=0.88)
        self.play(FadeIn(dish_r), patch_r.animate.move_to(dish_r.get_center()), run_time=1.0)
        self.bring_to_front(patch_r)

        self.at("into cells")
        pts = scattered_positions(len(patch_r.cells), dish_r.radius * 0.72, seed=55, min_dist=0.42)
        anims = [FadeOut(patch_r.outline)]
        for cell, p in zip(patch_r.cells, pts):
            anims.append(cell.animate.move_to(dish_r.get_center() + p).scale(0.84))
        self.play(*anims, run_time=1.6, rate_func=smooth)

        self.at("watch each cell")
        tracked = patch_r.cells[0]
        ring = Circle(radius=0.28, color=GOLD, stroke_width=3.5).move_to(tracked.get_center())
        self.play(Create(ring), run_time=0.45)
        self.play(
            tracked.animate.shift(UP * 0.14 + RIGHT * 0.12),
            ring.animate.shift(UP * 0.14 + RIGHT * 0.12),
            run_time=0.9,
        )

        self.at("primary cultures")
        both = VGroup(dish_l, dish_r)
        br = Brace(both, DOWN, color=TEXT, buff=0.18)
        br_lab = T("primary cultures", size=28, color=TEXT, weight=BOLD).next_to(br, DOWN, buff=0.12)
        self.play(FadeOut(ring), GrowFromCenter(br), FadeIn(br_lab), run_time=0.8)
        self.finish()


class S04HsConditions(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        dish = make_dish(radius=2.0, center=LEFT * 1.1 + DOWN * 0.25, liquid_opacity=0.38)
        pts = scattered_positions(10, dish.radius * 0.72, seed=77, min_dist=0.44)
        cells = VGroup(*[make_cell(radius=0.185).move_to(dish.get_center() + p) for p in pts])

        rng = np.random.default_rng(88)
        nutrients = VGroup()
        for _ in range(20):
            ang = rng.uniform(0, TAU)
            rr = dish.radius * 0.8 * np.sqrt(rng.uniform(0.05, 1.0))
            d = Dot(dish.get_center() + np.array([rr * np.cos(ang), rr * np.sin(ang), 0]), radius=0.04, color=COND_COLOR)
            d._vel = np.array([rng.uniform(-0.22, 0.22), rng.uniform(-0.22, 0.22), 0.0])
            nutrients.add(d)

        dc = dish.get_center().copy()
        dr = dish.radius * 0.82

        def move_nutrients(mob, dt):
            for dot in mob:
                dot.shift(dot._vel * dt)
                rel = dot.get_center() - dc
                if np.linalg.norm(rel) > dr:
                    dot._vel = -dot._vel
                    dot.move_to(dc + rel / np.linalg.norm(rel) * (dr - 0.02))

        nutrients.add_updater(move_nutrients)
        self.add(badge, tag, dish, nutrients, cells)

        self.at("liquid called medium")
        med_lab = T("medium", size=28, color=COND_COLOR, weight=BOLD).move_to(RIGHT * 2.3 + UP * 1.05)
        med_arrow = Arrow(med_lab.get_left() + LEFT * 0.08, dish.get_right() + LEFT * 0.35 + UP * 0.55,
                          color=COND_COLOR, stroke_width=3.0, buff=0)
        self.play(FadeIn(med_lab), Create(med_arrow), run_time=0.7)

        self.at("surface to attach")
        # Side-section inset at right
        box = RoundedRectangle(width=3.6, height=2.4, corner_radius=0.14, stroke_color=TEXT, stroke_width=2.2,
                               fill_color=COND_COLOR, fill_opacity=0.22).move_to(RIGHT * 3.85 + DOWN * 0.45)
        floor = Line(box.get_corner(DL) + UP * 0.35 + RIGHT * 0.15, box.get_corner(DR) + UP * 0.35 + LEFT * 0.15,
                     color=TEXT, stroke_width=3.5)
        ins_lab = T("dish floor (side view)", size=22, color=TEXT).next_to(box, UP, buff=0.12)
        sc1 = make_cell(radius=0.18).move_to(box.get_center() + LEFT * 0.85 + UP * 0.35)
        sc2 = make_cell(radius=0.18).move_to(box.get_center() + LEFT * 0.0 + UP * 0.45)
        sc_float = make_cell(radius=0.18).move_to(box.get_center() + RIGHT * 0.95 + UP * 0.42)
        inset = VGroup(box, floor, ins_lab, sc1, sc2, sc_float)
        self.play(FadeOut(med_lab), FadeOut(med_arrow), FadeIn(inset), run_time=0.6)
        fc1 = make_flat_cell().move_to([sc1.get_x(), floor.get_y() + 0.14, 0])
        fc2 = make_flat_cell().move_to([sc2.get_x(), floor.get_y() + 0.14, 0])
        self.play(Transform(sc1, fc1), Transform(sc2, fc2), run_time=1.0)

        self.at("or they die")
        self.play(
            sc_float.animate.scale(0.85),
            sc_float.body.animate.set_fill(opacity=0.25).set_stroke(GREY, opacity=0.45),
            sc_float.nuc.animate.set_fill(opacity=0.25),
            run_time=0.9,
        )

        self.at("suitable temperature")
        self.play(FadeOut(inset), run_time=0.4)
        # Simple unnumbered thermometer
        t_center = RIGHT * 3.75 + DOWN * 0.15
        stem = RoundedRectangle(width=0.38, height=2.1, corner_radius=0.19, stroke_color=TEXT, stroke_width=2.6, fill_color=BG, fill_opacity=0.9).move_to(t_center)
        bulb = Circle(radius=0.36, stroke_color=TEXT, stroke_width=2.6, fill_color=COND_COLOR, fill_opacity=0.9).move_to(stem.get_bottom() + DOWN * 0.14)
        col = Rectangle(width=0.18, height=0.25, fill_color=COND_COLOR, fill_opacity=0.95, stroke_width=0)
        col.move_to([stem.get_x(), bulb.get_top()[1] + 0.1, 0])
        t_lab = T("temperature", size=24, color=COND_COLOR).next_to(stem, UP, buff=0.18)
        thermo = VGroup(stem, bulb, col, t_lab)
        self.play(FadeIn(thermo), run_time=0.5)
        col_target = Rectangle(width=0.18, height=1.32, fill_color=COND_COLOR, fill_opacity=0.95, stroke_width=0)
        col_target.move_to([stem.get_x(), bulb.get_top()[1] + 0.62, 0])
        self.play(Transform(col, col_target), run_time=1.3)

        self.at("work cleanly")
        self.play(FadeOut(thermo), run_time=0.35)
        # Clean bottle & sterile pipette delivering BLUE medium
        pip = make_pipette(center=dish.get_top() + UP * 0.65 + RIGHT * 0.35, carry_amber=False)
        drop = Dot(pip.get_bottom() + DOWN * 0.08, radius=0.075, color=COND_COLOR)
        self.play(FadeIn(pip, shift=DOWN * 0.2), run_time=0.4)
        self.play(drop.animate.shift(DOWN * 0.85), run_time=0.45)
        self.play(FadeOut(drop), FadeOut(pip), run_time=0.3)

        self.at("stray microbes")
        m_box = RoundedRectangle(width=2.9, height=1.8, corner_radius=0.12, stroke_color=HAZARD_COLOR, stroke_width=2.4,
                                 fill_color=BG, fill_opacity=0.92).move_to(RIGHT * 3.85 + DOWN * 0.3)
        m_lab = T("schematic", size=22, color=GREY).next_to(m_box, UP, buff=0.1)
        m_title = T("microbes", size=24, color=HAZARD_COLOR).next_to(m_box, DOWN, buff=0.1)
        m_specks = VGroup(*[
            Dot(m_box.get_center() + p, radius=0.055, color=HAZARD_COLOR)
            for p in [[-0.6, 0.2, 0], [-0.2, -0.3, 0], [0.3, 0.25, 0], [0.65, -0.15, 0], [0.05, 0.45, 0], [-0.4, -0.05, 0]]
        ])
        m_inset = VGroup(m_box, m_lab, m_title, m_specks)
        self.play(FadeIn(m_inset), run_time=0.45)
        self.play(m_specks.animate.shift(DOWN * 0.14 + LEFT * 0.08), run_time=0.6)
        self.play(FadeOut(m_inset), run_time=0.35)
        nutrients.clear_updaters()
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        dish = make_dish(radius=1.42, center=UP * 0.25, liquid_opacity=0.38)
        pts = scattered_positions(8, dish.radius * 0.72, seed=91, min_dist=0.38)
        cells = VGroup(*[make_cell(radius=0.155).move_to(dish.get_center() + p) for p in pts])
        self.add(badge, tag, dish, cells)

        self.at("cancer researchers")
        # Drug vial beside small culture well
        vial = VGroup(
            RoundedRectangle(width=0.52, height=0.88, corner_radius=0.08, stroke_color=TEXT, stroke_width=2.2, fill_color=SUBST_COLOR, fill_opacity=0.55),
            Rectangle(width=0.36, height=0.18, fill_color=GREY, fill_opacity=0.9, stroke_color=TEXT, stroke_width=1.8).shift(UP * 0.52),
        )
        well = Circle(radius=0.34, stroke_color=TEXT, stroke_width=2.2, fill_color=COND_COLOR, fill_opacity=0.45).next_to(vial, RIGHT, buff=0.22).align_to(vial, DOWN)
        c_lab = T("cancer researchers", size=24, color=TEXT).next_to(VGroup(vial, well), DOWN, buff=0.16)
        g_cancer = VGroup(vial, well, c_lab).move_to(LEFT * 3.85 + DOWN * 0.45)
        self.play(FadeIn(g_cancer, shift=UP * 0.15), run_time=0.55)

        self.at("vaccine developers")
        # Flask of cells with small tagged virus particle
        flask = VGroup(
            Polygon([-0.55, -0.45, 0], [0.55, -0.45, 0], [0.18, 0.35, 0], [-0.18, 0.35, 0],
                    stroke_color=TEXT, stroke_width=2.2, fill_color=COND_COLOR, fill_opacity=0.38),
            Rectangle(width=0.36, height=0.3, stroke_color=TEXT, stroke_width=2.2, fill_color=BG, fill_opacity=0.5).move_to([0, 0.5, 0]),
            Circle(radius=0.11, fill_color=CELL_COLOR, fill_opacity=0.9, stroke_width=0).move_to([-0.16, -0.22, 0]),
            Circle(radius=0.11, fill_color=CELL_COLOR, fill_opacity=0.9, stroke_width=0).move_to([0.16, -0.2, 0]),
            RegularPolygon(n=6, radius=0.09, fill_color=SUBST_COLOR, fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.2).move_to([0.02, -0.02, 0]),
        )
        v_lab = T("vaccine developers", size=24, color=TEXT).next_to(flask, DOWN, buff=0.16)
        g_vaccine = VGroup(flask, v_lab).move_to(RIGHT * 3.85 + UP * 0.25)
        self.play(FadeIn(g_vaccine, shift=UP * 0.15), run_time=0.55)

        self.at("neuroscientists")
        # Single cultured neuron with extending fiber
        soma = make_cell(radius=0.22).move_to(LEFT * 0.95 + DOWN * 2.2)
        fiber_end = ValueTracker(-0.73)
        fiber = always_redraw(lambda: Line(
            [soma.get_right()[0] - 0.02, soma.get_y(), 0],
            [fiber_end.get_value(), soma.get_y(), 0],
            color=CELL_COLOR, stroke_width=4.0,
        ))
        n_lab = T("neuroscientists", size=24, color=TEXT).next_to(VGroup(soma, Line(soma.get_right(), RIGHT * 1.15 + DOWN * 2.2)), DOWN, buff=0.16)
        self.play(FadeIn(soma), FadeIn(n_lab), run_time=0.4)
        self.add(fiber)
        self.play(fiber_end.animate.set_value(1.15), run_time=1.0, rate_func=smooth)
        self.finish()


class S06ColComparison(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        center_dish = make_dish(radius=1.75, center=DOWN * 0.15, liquid_opacity=0.38)
        start_pts = scattered_positions(12, center_dish.radius * 0.72, seed=123, min_dist=0.38)
        all_cells = VGroup(*[make_cell(radius=0.165).move_to(center_dish.get_center() + p) for p in start_pts])
        self.add(badge, tag, center_dish, all_cells)

        self.at("now test whether")
        badge_hop(self, badge, 2, run_time=0.6)

        self.at("split the cells")
        d_left = make_dish(radius=1.42, center=LEFT * 2.75 + UP * 0.1, liquid_opacity=0.36)
        d_right = make_dish(radius=1.42, center=RIGHT * 2.75 + UP * 0.1, liquid_opacity=0.36)
        l_pts = scattered_positions(6, d_left.radius * 0.70, seed=101, min_dist=0.40)
        r_pts = scattered_positions(6, d_right.radius * 0.70, seed=202, min_dist=0.40)
        self.play(FadeOut(center_dish), FadeIn(d_left), FadeIn(d_right), run_time=0.65)
        self.bring_to_front(all_cells)
        split_anims = []
        for i in range(6):
            split_anims.append(all_cells[i].animate.move_to(d_left.get_center() + l_pts[i]))
            split_anims.append(all_cells[i + 6].animate.move_to(d_right.get_center() + r_pts[i]))
        self.play(*split_anims, run_time=1.3, rate_func=smooth)

        self.at("add the substance")
        pip_l = make_pipette(center=d_left.get_top() + UP * 0.7, carry_amber=False)
        pip_r = make_pipette(center=d_right.get_top() + UP * 0.7, carry_amber=True)
        drop_l = Dot(pip_l.get_bottom() + DOWN * 0.08, radius=0.07, color=COND_COLOR)
        drop_r = Dot(pip_r.get_bottom() + DOWN * 0.08, radius=0.07, color=SUBST_COLOR)
        self.play(FadeIn(pip_l, shift=DOWN * 0.15), FadeIn(pip_r, shift=DOWN * 0.15), run_time=0.4)
        self.play(drop_l.animate.move_to(d_left.get_center()), drop_r.animate.move_to(d_right.get_center()), run_time=0.55)
        rng = np.random.default_rng(303)
        amber_dots = VGroup()
        for _ in range(16):
            ang = rng.uniform(0, TAU)
            rr = d_right.radius * 0.76 * np.sqrt(rng.uniform(0.05, 1.0))
            amber_dots.add(Dot(d_right.get_center(), radius=0.042, color=SUBST_COLOR))
        targets = []
        for _ in range(16):
            ang = rng.uniform(0, TAU)
            rr = d_right.radius * 0.76 * np.sqrt(rng.uniform(0.05, 1.0))
            targets.append(d_right.get_center() + np.array([rr * np.cos(ang), rr * np.sin(ang), 0]))
        lab_right = T("with substance", size=26, color=SUBST_COLOR, weight=BOLD).next_to(d_right, UP, buff=0.16)
        self.play(
            FadeOut(drop_l), FadeOut(drop_r), FadeOut(pip_l), FadeOut(pip_r),
            FadeIn(lab_right),
            *[dot.animate.move_to(t) for dot, t in zip(amber_dots, targets)],
            run_time=1.0,
        )

        self.at("control")
        lab_left = T("control", size=26, color=COND_COLOR, weight=BOLD).next_to(d_left, UP, buff=0.16)
        self.play(FadeIn(lab_left), run_time=0.5)

        self.at("keep other conditions")
        def cond_row(cx):
            return VGroup(
                Dot(radius=0.09, color=COND_COLOR),
                T("medium", size=22, color=COND_COLOR),
                Line(ORIGIN, RIGHT * 0.35, color=TEXT, stroke_width=3.0),
                T("surface", size=22, color=TEXT),
                T("same temp", size=22, color=COND_COLOR),
            ).arrange(RIGHT, buff=0.16).move_to([cx, d_left.get_bottom()[1] - 0.52, 0])

        self.play(FadeIn(cond_row(-2.75)), FadeIn(cond_row(2.75)), run_time=0.7)
        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        scene_g = make_two_dishes(left_n=6, right_n=6, dish_r=1.42, y=0.35, dx=2.75, amber_dots=True, show_bars=True, start_n=6, bar_unit=0.105)
        self.add(badge, tag, scene_g)

        self.at("then again later")
        clk = make_clock(radius=0.48, center=UP * 0.35)
        self.play(FadeIn(clk), run_time=0.4)
        self.play(
            Rotate(clk.hand_m, angle=-TAU * 0.75, about_point=clk.face.get_center()),
            Rotate(clk.hand_h, angle=-TAU * 0.12, about_point=clk.face.get_center()),
            run_time=1.3,
        )

        self.at("both start")
        self.play(
            scene_g.tick_l.animate.set_stroke(GOLD, width=3.5, opacity=1.0),
            scene_g.tick_r.animate.set_stroke(GOLD, width=3.5, opacity=1.0),
            run_time=0.6,
        )

        self.at("treated dish gains")
        # Snapshot transition: 6/6 -> 8/12 (no division or death animation!)
        late = make_two_dishes(left_n=8, right_n=12, dish_r=1.42, y=0.35, dx=2.75, amber_dots=True, show_bars=True, start_n=6, bar_unit=0.105)
        self.remove(scene_g)
        self.add(late)
        self.play(Indicate(late.bar_r, color=SUBST_COLOR, scale_factor=1.05), run_time=0.7)

        self.at("can you tell")
        q = question_card("Did the substance make cells divide faster?", y=-3.15, color=GOLD, size=29, max_w=9.8)
        self.play(FadeIn(q), run_time=0.6)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Did the substance make cells divide faster?"
    SECONDS = 4.5
    CARD = {"y": -3.15, "color": GOLD, "size": 29, "max_w": 9.8}
    RING_AT = (5.95, -2.15, 0)

    def backdrop(self):
        return VGroup(
            scope_tag("schematic"),
            make_two_dishes(left_n=8, right_n=12, dish_r=1.42, y=0.35, dx=2.75, amber_dots=True, show_bars=True, start_n=6, bar_unit=0.105),
        )


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        dishes = make_two_dishes(left_n=8, right_n=12, dish_r=0.98, y=1.82, dx=2.55, amber_dots=True, show_bars=True, start_n=6, bar_unit=0.062, bar_gap=1.02)
        self.add(badge, tag, dishes)

        self.at("counts leave that open")
        self.play(Indicate(dishes.bar_r, color=SUBST_COLOR, scale_factor=1.08), run_time=0.8)

        self.at("each division")
        # Schematic explanation box cleanly below count bars & left of scope_tag
        panel = RoundedRectangle(width=9.8, height=2.45, corner_radius=0.16, stroke_color=GREY, stroke_width=2.0,
                                 fill_color=BG, fill_opacity=0.94).move_to(LEFT * 0.4 + DOWN * 2.15)
        self.play(FadeIn(panel), run_time=0.4)

        div_c = make_cell(radius=0.20).move_to(LEFT * 4.2 + DOWN * 2.25)
        div_d1 = make_cell(radius=0.20).move_to(LEFT * 2.8 + DOWN * 1.98)
        div_d2 = make_cell(radius=0.20).move_to(LEFT * 2.8 + DOWN * 2.54)
        div_arr = Arrow(LEFT * 3.88 + DOWN * 2.25, LEFT * 3.16 + DOWN * 2.25, color=CELL_COLOR, stroke_width=3.0, buff=0)
        div_tag = T("+1 division", size=24, color=PASS_COLOR).move_to(LEFT * 3.45 + DOWN * 3.04)
        self.play(FadeIn(div_c), Create(div_arr), FadeIn(div_d1), FadeIn(div_d2), FadeIn(div_tag), run_time=0.8)

        self.at("each death")
        dth_c = make_cell(radius=0.20).move_to(RIGHT * 2.35 + DOWN * 2.25)
        dth_dead = make_cell(radius=0.18, fill_opacity=0.22, stroke_color=GREY)
        dth_dead.nuc.set_fill(opacity=0.2)
        dth_dead.move_to(RIGHT * 3.75 + DOWN * 2.25)
        dth_arr = Arrow(RIGHT * 2.7 + DOWN * 2.25, RIGHT * 3.4 + DOWN * 2.25, color=GREY, stroke_width=3.0, buff=0)
        dth_tag = T("−1 death", size=24, color=HAZARD_COLOR).move_to(RIGHT * 3.05 + DOWN * 3.04)
        self.play(FadeIn(dth_c), Create(dth_arr), FadeIn(dth_dead), FadeIn(dth_tag), run_time=0.8)

        self.at("no cells added")
        lid_l = Arc(radius=dishes.d_left.radius + 0.06, start_angle=PI * 0.15, angle=PI * 0.7, arc_center=dishes.d_left.get_center(), color=TEXT, stroke_width=3.0)
        lid_r = Arc(radius=dishes.d_right.radius + 0.06, start_angle=PI * 0.15, angle=PI * 0.7, arc_center=dishes.d_right.get_center(), color=TEXT, stroke_width=3.0)
        self.play(Create(lid_l), Create(lid_r), run_time=0.55)

        self.at("gain equals")
        eq = M("gain = divisions − deaths", size=28, color=GOLD).move_to(DOWN * 1.28)
        self.play(FadeIn(eq), run_time=0.6)

        self.at("could speed division")
        q1 = T("?", size=38, color=GOLD, weight=BOLD).move_to(LEFT * 1.65 + DOWN * 2.25)
        q2 = T("?", size=38, color=GOLD, weight=BOLD).move_to(RIGHT * 1.25 + DOWN * 2.25)
        self.play(FadeIn(q1), FadeIn(q2), run_time=0.5)

        self.at("track single cells")
        self.play(
            FadeOut(div_c), FadeOut(div_arr), FadeOut(div_d1), FadeOut(div_d2), FadeOut(div_tag),
            FadeOut(dth_c), FadeOut(dth_arr), FadeOut(dth_dead), FadeOut(dth_tag),
            FadeOut(eq), FadeOut(q1), FadeOut(q2),
            run_time=0.4,
        )
        t_clk = make_clock(radius=0.38, center=LEFT * 4.2 + DOWN * 2.15)
        tc1 = make_cell(radius=0.20).move_to(LEFT * 2.0 + DOWN * 2.15)
        tc2 = make_cell(radius=0.20).move_to(ORIGIN + DOWN * 2.15)
        tc3 = make_cell(radius=0.20).move_to(RIGHT * 2.0 + DOWN * 2.15)
        r1 = Circle(radius=0.27, color=GOLD, stroke_width=2.5).move_to(tc1)
        r2 = Circle(radius=0.27, color=GOLD, stroke_width=2.5).move_to(tc2)
        r3 = Circle(radius=0.27, color=GOLD, stroke_width=2.5).move_to(tc3)
        self.play(FadeIn(t_clk), FadeIn(tc1), FadeIn(tc2), FadeIn(tc3), Create(r1), Create(r2), Create(r3), run_time=0.45)

        tc1_b = make_cell(radius=0.18).move_to(LEFT * 2.28 + DOWN * 2.15)
        tc1_c = make_cell(radius=0.18).move_to(LEFT * 1.72 + DOWN * 2.15)
        div_lbl = T("division", size=22, color=PASS_COLOR).next_to(tc1, DOWN, buff=0.28)
        dth_lbl = T("death", size=22, color=HAZARD_COLOR).next_to(tc3, DOWN, buff=0.28)
        self.play(
            Rotate(t_clk.hand_m, angle=-TAU * 0.65, about_point=t_clk.face.get_center()),
            Transform(tc1, VGroup(tc1_b, tc1_c)),
            tc3.body.animate.set_fill(opacity=0.22).set_stroke(GREY),
            tc3.nuc.animate.set_fill(opacity=0.2),
            FadeIn(div_lbl),
            FadeIn(dth_lbl),
            run_time=1.3,
        )
        self.finish()


class S10GradContamination(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        dishes = make_two_dishes(left_n=8, right_n=12, dish_r=1.18, y=1.12, dx=2.75, amber_dots=True, show_bars=True, start_n=6, bar_unit=0.072, bar_gap=1.12)
        self.add(badge, tag, dishes)

        self.at("even a clear")
        badge_hop(self, badge, 3, run_time=0.6)

        self.at("hide bacteria")
        box = RoundedRectangle(width=6.4, height=1.7, corner_radius=0.14, stroke_color=HAZARD_COLOR, stroke_width=2.4,
                               fill_color=BG, fill_opacity=0.95).move_to(DOWN * 2.45)
        ins_title = T("schematic · mycoplasma", size=22, color=HAZARD_COLOR).next_to(box.get_top(), DOWN, buff=0.10)
        m_cells = VGroup(*[make_cell(radius=0.18).move_to(box.get_center() + p) for p in [[-1.9, -0.18, 0], [-1.0, -0.24, 0], [-0.2, -0.1, 0]]])
        specks = VGroup(*[
            Dot(box.get_center() + p, radius=0.048, color=HAZARD_COLOR)
            for p in [[-1.5, 0.08, 0], [-1.35, -0.35, 0], [-0.6, 0.12, 0], [-0.55, -0.3, 0], [0.15, 0.05, 0], [-2.15, 0.05, 0]]
        ])
        g_bar = Rectangle(width=0.45, height=0.68, fill_color=CELL_COLOR, fill_opacity=0.85, stroke_color=TEXT, stroke_width=1.8).move_to(box.get_center() + RIGHT * 1.9 + DOWN * 0.18)
        g_arr = Arrow(box.get_center() + RIGHT * 1.15 + DOWN * 0.18, box.get_center() + RIGHT * 1.62 + DOWN * 0.18, color=HAZARD_COLOR, stroke_width=3.0, buff=0)
        inset = VGroup(box, ins_title, m_cells, specks, g_bar, g_arr)
        self.play(FadeIn(inset), run_time=0.6)

        self.at("alter cell growth")
        self.play(g_bar.animate.stretch_to_fit_height(0.40, about_edge=DOWN), run_time=0.8)

        self.at("test for mycoplasma")
        self.play(FadeOut(inset), run_time=0.45)
        card_l = boxed_label("test...", color=GREY, size=24, box=(2.5, 0.6)).move_to(LEFT * 2.75 + DOWN * 2.65)
        card_r = boxed_label("test...", color=GREY, size=24, box=(2.5, 0.6)).move_to(RIGHT * 2.75 + DOWN * 2.65)
        self.play(FadeIn(card_l), FadeIn(card_r), run_time=0.5)

        self.at("none in either")
        pass_l = boxed_label("none detected", color=PASS_COLOR, size=24, box=(2.5, 0.6)).move_to(LEFT * 2.75 + DOWN * 2.65)
        pass_r = boxed_label("none detected", color=PASS_COLOR, size=24, box=(2.5, 0.6)).move_to(RIGHT * 2.75 + DOWN * 2.65)
        self.play(swap(card_l, pass_l, run_time=0.5), swap(card_r, pass_r, run_time=0.5))

        self.at("either dish tests positive")
        fail_r = boxed_label("detected", color=HAZARD_COLOR, size=24, box=(2.5, 0.6)).move_to(RIGHT * 2.75 + DOWN * 2.65)
        self.play(swap(pass_r, fail_r, run_time=0.55))

        self.at("unreliable")
        l_x = dishes.d_left.get_center()[0]
        r_x = dishes.d_right.get_center()[0]
        br_y_top = dishes.bars[0].get_center()[1] - 0.12
        br_y_bot = br_y_top - 0.16
        br = VGroup(
            Line([l_x, br_y_top, 0], [l_x, br_y_bot, 0], color=HAZARD_COLOR, stroke_width=3.2),
            Line([l_x, br_y_bot, 0], [r_x, br_y_bot, 0], color=HAZARD_COLOR, stroke_width=3.2),
            Line([r_x, br_y_bot, 0], [r_x, br_y_top, 0], color=HAZARD_COLOR, stroke_width=3.2),
        )
        unrel = T("unreliable", size=28, color=HAZARD_COLOR, weight=BOLD).move_to([0, br_y_bot - 0.36, 0])
        self.play(Create(br), FadeIn(unrel), run_time=0.6)
        self.finish()


class S11GradIdentity(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        dishes = make_two_dishes(left_n=8, right_n=12, dish_r=1.18, y=1.35, dx=2.7, amber_dots=True, show_bars=False)
        self.add(badge, tag, dishes)

        self.at("another donor")
        box = RoundedRectangle(width=6.6, height=2.2, corner_radius=0.14, stroke_color=OTHER_DONOR, stroke_width=2.4,
                               fill_color=BG, fill_opacity=0.95).move_to(DOWN * 1.55)
        ins_lab = T("schematic · different donor", size=22, color=OTHER_DONOR).next_to(box.get_top(), DOWN, buff=0.12)
        teal_c = VGroup(*[make_cell(radius=0.19).move_to(box.get_center() + p) for p in [[-1.6, -0.2, 0], [-0.4, -0.35, 0], [0.8, -0.15, 0], [1.9, -0.3, 0]]])
        purp_1 = make_cell(radius=0.20, color=OTHER_DONOR, nucleus_color="#533378").move_to(box.get_center() + LEFT * 2.3 + DOWN * 0.15)
        inset = VGroup(box, ins_lab, teal_c, purp_1)
        self.play(FadeIn(inset), run_time=0.5)
        purp_more = VGroup(*[
            make_cell(radius=0.20, color=OTHER_DONOR, nucleus_color="#533378").move_to(box.get_center() + p)
            for p in [[-1.1, 0.05, 0], [-0.1, 0.0, 0], [0.6, -0.4, 0], [1.4, -0.05, 0]]
        ])
        self.play(FadeIn(purp_more, lag_ratio=0.15), teal_c.animate.set_opacity(0.35), run_time=1.3)

        self.at("dna pattern")
        self.play(FadeOut(inset), FadeOut(purp_more), run_time=0.4)

        def dna_strip(x, bands, title_txt, col=TEXT, y=-1.55, w=1.05, h=1.78):
            frame = Rectangle(width=w, height=h, stroke_color=col, stroke_width=2.4, fill_color=BG, fill_opacity=0.9).move_to([x, y, 0])
            bs = VGroup(*[
                Rectangle(width=w * 0.69, height=0.095, fill_color=col, fill_opacity=0.95, stroke_width=0).move_to([x, frame.get_bottom()[1] + f * frame.height, 0])
                for f in bands
            ])
            if title_txt:
                lbl = T(title_txt, size=22, color=col).next_to(frame, UP, buff=0.12)
                return VGroup(frame, bs, lbl)
            return VGroup(frame, bs)

        s_cult = dna_strip(-2.45, [0.22, 0.45, 0.68, 0.85], "culture")
        s_orig = dna_strip(-0.75, [0.22, 0.45, 0.68, 0.85], "original tissue")
        self.play(FadeIn(s_cult), FadeIn(s_orig), run_time=0.7)

        self.at("match confirms")
        match_lbl = T("✓ donor match", size=26, color=PASS_COLOR, weight=BOLD).move_to([-1.60, -2.88, 0])
        self.play(FadeIn(match_lbl), run_time=0.55)

        self.at("not the cell type")
        c_round = make_cell(radius=0.22).move_to([1.65, -0.68, 0])
        c_long = VGroup(
            Ellipse(width=0.78, height=0.28, fill_color=CELL_COLOR, fill_opacity=0.88, stroke_color=TEXT, stroke_width=2.0),
            Ellipse(width=0.24, height=0.14, fill_color=NUCLEUS_COLOR, fill_opacity=0.95, stroke_width=0),
        ).move_to([3.35, -0.68, 0])
        qm = T("?", size=32, color=GREY, weight=BOLD).move_to([2.50, -0.68, 0])
        s_type_a = dna_strip(1.65, [0.22, 0.45, 0.68, 0.85], "", col=CELL_COLOR, y=-1.82, w=0.88, h=1.32)
        s_type_b = dna_strip(3.35, [0.22, 0.45, 0.68, 0.85], "", col=CELL_COLOR, y=-1.82, w=0.88, h=1.32)
        same_dna = T("same DNA", size=22, color=PASS_COLOR).move_to([2.50, -2.88, 0])
        self.play(
            FadeIn(c_round), FadeIn(c_long), FadeIn(qm),
            FadeIn(s_type_a), FadeIn(s_type_b), FadeIn(same_dna),
            run_time=0.65,
        )

        self.at("mismatch")
        self.play(
            FadeOut(c_round), FadeOut(c_long), FadeOut(qm),
            FadeOut(s_type_a), FadeOut(s_type_b), FadeOut(same_dna),
            FadeOut(s_cult), FadeOut(s_orig), FadeOut(match_lbl),
            run_time=0.35,
        )
        m_cult = dna_strip(-1.2, [0.18, 0.36, 0.62, 0.82], "culture", col=HAZARD_COLOR)
        m_orig = dna_strip(0.8, [0.25, 0.50, 0.72, 0.90], "original tissue", col=TEXT)
        mix_lbl = T("possible mix-up", size=28, color=HAZARD_COLOR, weight=BOLD).move_to([-0.2, -2.88, 0])
        self.play(FadeIn(m_cult), FadeIn(m_orig), FadeIn(mix_lbl), run_time=0.65)
        self.finish()


class S12GradLimit(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        # Left: inside body tissue patch with adjacent cells & signal sources
        body_box = RoundedRectangle(width=4.3, height=3.6, corner_radius=0.18, stroke_color=TEXT, stroke_width=2.5,
                                    fill_color=CELL_COLOR, fill_opacity=0.10).move_to(LEFT * 2.8 + DOWN * 0.25)
        body_lab = T("inside body", size=26, color=TEXT, weight=BOLD).next_to(body_box, UP, buff=0.14)
        body_patch = make_tissue_patch(center=body_box.get_center(), scale=1.08)
        sig_sources = VGroup(*[
            Dot(body_box.get_center() + p, radius=0.11, color=COND_COLOR)
            for p in [[-1.55, 1.05, 0], [1.55, 1.05, 0], [-1.55, -1.05, 0], [1.55, -1.05, 0]]
        ])
        # Right: matched dishes as one comparison group (with amber dots and count bars)
        lc = RIGHT * 2.15 + UP * 0.65
        rc = RIGHT * 4.55 + UP * 0.65
        d_left = make_dish(radius=1.02, center=lc, liquid_opacity=0.35)
        d_right = make_dish(radius=1.02, center=rc, liquid_opacity=0.35)
        amber = VGroup()
        rng = np.random.default_rng(303)
        for _ in range(18):
            ang = rng.uniform(0, TAU)
            rr = 1.02 * 0.78 * np.sqrt(rng.uniform(0.05, 1.0))
            amber.add(Dot(rc + np.array([rr * np.cos(ang), rr * np.sin(ang), 0.0]), radius=0.036, color=SUBST_COLOR))
        l_cells = VGroup(*[make_cell(radius=0.12).move_to(lc + p) for p in scattered_positions(8, 0.72, seed=101, min_dist=0.28)])
        r_cells = VGroup(*[make_cell(radius=0.12).move_to(rc + p) for p in scattered_positions(12, 0.72, seed=202, min_dist=0.25)])
        l_lab = T("control", size=22, color=COND_COLOR).next_to(d_left, UP, buff=0.12)
        r_lab = T("with substance", size=22, color=SUBST_COLOR).next_to(d_right, UP, buff=0.12)

        # Count bars beneath the matched dishes
        bar_base_y = -1.78
        bar_unit = 0.068
        bar_w = 0.62
        lh = 8 * bar_unit
        rh = 12 * bar_unit
        sh = 6 * bar_unit
        base_l = Line([lc[0] - 0.55, bar_base_y, 0], [lc[0] + 0.55, bar_base_y, 0], color=TEXT, stroke_width=2.0)
        base_r = Line([rc[0] - 0.55, bar_base_y, 0], [rc[0] + 0.55, bar_base_y, 0], color=TEXT, stroke_width=2.0)
        bar_l = Rectangle(width=bar_w, height=lh, fill_color=CELL_COLOR, fill_opacity=0.88, stroke_color=TEXT, stroke_width=1.6).move_to([lc[0], bar_base_y + lh / 2, 0])
        bar_r = Rectangle(width=bar_w, height=rh, fill_color=CELL_COLOR, fill_opacity=0.88, stroke_color=TEXT, stroke_width=1.6).move_to([rc[0], bar_base_y + rh / 2, 0])
        tick_l = DashedLine([lc[0] - 0.48, bar_base_y + sh, 0], [lc[0] + 0.48, bar_base_y + sh, 0], color=TEXT, stroke_width=1.8, dash_length=0.07).set_opacity(0.65)
        tick_r = DashedLine([rc[0] - 0.48, bar_base_y + sh, 0], [rc[0] + 0.48, bar_base_y + sh, 0], color=TEXT, stroke_width=1.8, dash_length=0.07).set_opacity(0.65)
        bar_lab = T("living cells", size=22, color=TEXT).move_to([(lc[0] + rc[0]) / 2, bar_base_y - 0.36, 0])
        bars = VGroup(base_l, base_r, bar_l, bar_r, tick_l, tick_r, bar_lab)

        dishes_grp = VGroup(d_left, d_right, amber, l_cells, r_cells, l_lab, r_lab, bars)
        self.add(badge, tag, body_box, body_lab, body_patch, sig_sources, dishes_grp)

        self.at("lack some signals")
        src_edge = np.array([body_box.get_right()[0], lc[1], 0.0])
        mid_pt = np.array([0.45, lc[1], 0.0])
        d_left_edge = d_left.get_left() + RIGHT * 0.04
        lane_y = -0.62
        d_right_entry = d_right.get_bottom() + DOWN * 0.04
        weak_paths = VGroup(
            DashedLine(src_edge, d_left_edge, color=COND_COLOR, stroke_width=2.6, dash_length=0.10).set_opacity(0.55),
            DashedLine(mid_pt, [mid_pt[0], lane_y, 0], color=COND_COLOR, stroke_width=2.2, dash_length=0.10).set_opacity(0.45),
            DashedLine([mid_pt[0], lane_y, 0], [rc[0], lane_y, 0], color=COND_COLOR, stroke_width=2.2, dash_length=0.10).set_opacity(0.45),
            DashedLine([rc[0], lane_y, 0], d_right_entry, color=COND_COLOR, stroke_width=2.2, dash_length=0.10).set_opacity(0.45),
        )
        self.play(Create(weak_paths), run_time=0.4)
        for wave in range(3):
            rays = VGroup(*[
                Arrow(s.get_center(), body_patch.get_center() + (s.get_center() - body_patch.get_center()) * 0.35,
                      color=COND_COLOR, stroke_width=4.5, buff=0.06)
                for s in sig_sources
            ])
            pulses_in = VGroup(*[Dot(s.get_center(), radius=0.09, color=COND_COLOR) for s in sig_sources])
            anims = [p.animate.move_to(body_patch.get_center()) for p in pulses_in]
            if wave in (0, 2):
                p_l = Dot(src_edge, radius=0.075, color=COND_COLOR)
                p_r = Dot(src_edge, radius=0.065, color=COND_COLOR).set_opacity(0.75)
                self.play(
                    Create(rays),
                    *anims,
                    p_l.animate.move_to(lc),
                    MoveAlongPath(p_r, VMobject().set_points_as_corners([src_edge, mid_pt, [mid_pt[0], lane_y, 0], [rc[0], lane_y, 0], rc])),
                    run_time=0.95,
                )
                self.play(FadeOut(rays), FadeOut(pulses_in), FadeOut(p_l), FadeOut(p_r), run_time=0.22)
            else:
                self.play(Create(rays), *anims, run_time=0.95)
                self.play(FadeOut(rays), FadeOut(pulses_in), run_time=0.22)

        self.at("different effect")
        subst = Dot(body_box.get_top() + UP * 0.45 + RIGHT * 0.85, radius=0.14, color=SUBST_COLOR)
        qm = T("?", size=56, color=GOLD, weight=BOLD).move_to(body_box.get_right() + RIGHT * 0.55 + DOWN * 1.15)
        self.play(subst.animate.move_to(body_patch.get_center() + UP * 0.25), FadeIn(qm), run_time=0.95)
        self.finish()


class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        dish = make_dish(radius=1.45, center=UP * 0.25, liquid_opacity=0.38)
        cells = VGroup(*[make_cell(radius=0.155).move_to(dish.get_center() + p) for p in scattered_positions(8, 1.02, seed=91, min_dist=0.38)])
        self.add(badge, tag, dish, cells)

        self.at("cell fate")
        f_dish = make_dish(radius=0.68, center=LEFT * 3.85 + DOWN * 0.25, liquid_opacity=0.35)
        f_c1 = make_cell(radius=0.16).move_to(f_dish.get_center() + LEFT * 0.25)
        f_c2 = Ellipse(width=0.46, height=0.18, fill_color=CELL_COLOR, fill_opacity=0.88, stroke_color=TEXT, stroke_width=1.8).move_to(f_dish.get_center() + RIGHT * 0.22)
        f_lab = T("cell fate", size=26, color=TEXT).next_to(f_dish, DOWN, buff=0.16)
        g_fate = VGroup(f_dish, f_c1, f_c2, f_lab)
        self.play(FadeIn(g_fate, shift=UP * 0.15), run_time=0.5)

        self.at("nerve growth factor")
        self.play(FadeOut(g_fate), run_time=0.3)
        vial = VGroup(
            RoundedRectangle(width=0.62, height=1.02, corner_radius=0.1, stroke_color=TEXT, stroke_width=2.2, fill_color=COND_COLOR, fill_opacity=0.5),
            Rectangle(width=0.42, height=0.22, fill_color=GREY, fill_opacity=0.9, stroke_color=TEXT, stroke_width=1.8).shift(UP * 0.6),
        ).move_to(RIGHT * 3.85 + DOWN * 0.15)
        v_lab = T("nerve growth factor", size=24, color=TEXT).next_to(vial, DOWN, buff=0.18)
        g_ngf = VGroup(vial, v_lab)
        self.play(FadeIn(g_ngf, shift=UP * 0.15), run_time=0.5)

        self.at("tissue engineering")
        self.play(FadeOut(g_ngf), run_time=0.3)
        # Porous scaffold grid holding TEAL cells
        grid = VGroup(*[
            Square(side_length=0.42, stroke_color=TEXT, stroke_width=2.0, fill_color=BG, fill_opacity=0.4)
            for _ in range(9)
        ]).arrange_in_grid(3, 3, buff=0.06).move_to(DOWN * 2.1)
        sc_cells = VGroup(*[
            Dot(grid[i].get_center(), radius=0.11, color=CELL_COLOR)
            for i in (0, 2, 4, 6, 8)
        ])
        s_lab = T("tissue engineering", size=24, color=TEXT).next_to(grid, RIGHT, buff=0.24)
        g_eng = VGroup(grid, sc_cells, s_lab)
        self.play(FadeIn(g_eng, shift=UP * 0.15), run_time=0.55)
        self.finish()


class S14Close(SpokenScene):
    def construct(self):
        tag = scope_tag("schematic")
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.7,
            y_bottom=-2.45,
            spacing=1.35,
            text_w=5.8,
            hex_h=0.72,
            level_size=22,
            title_size=24,
        )
        dish = make_dish(radius=1.82, center=RIGHT * 3.55 + DOWN * 0.1, liquid_opacity=0.40)
        patch = make_tissue_patch(center=dish.get_center(), scale=1.08)
        self.add(tag, lad, dish, patch)

        self.at("cell")
        f0 = lad.fill(0, "Keep cells alive outside the body")
        self.play(FadeIn(f0), run_time=0.45)

        self.at("lets")
        f1 = lad.fill(1, "Choose cells and their surroundings")
        self.play(FadeIn(f1), run_time=0.45)

        self.at("study")
        f2 = lad.fill(2, "Compare changes in living cells")
        self.play(FadeIn(f2), run_time=0.45)

        self.at("cells")
        f3 = lad.fill(3, "Check what the dish reveals")
        self.play(FadeIn(f3), dish.animate.scale(1.06), patch.animate.scale(1.06), run_time=0.65)
        self.finish()


class S15End(EndCard):
    LINE = "Cell culture lets scientists study living cells\nby keeping their surroundings under control."
