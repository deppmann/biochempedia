"""Forward Genetic Screens, From Trait to Gene (ladder film).

COLOUR MAP (one colour per concept, kept identical across every scene):
    SLATE      (#7A8FA6)  DNA strips, chromosomes, structural cell/panel/switch outlines
    TEAL       (#3FB8C0)  Working copy of a gene under discussion (also backup working gene)
    AMBER      (#F2A63B)  Mutation mark on DNA (never used for colony size)
    CORAL      (#F27D68)  Outline identifying the gene A position (working or broken)
    PURPLE     (#B085F5)  Outline identifying the gene B position (working or broken)
    GREEN      (#83C167)  Restored growth in a rescue test
    RED        (#FC6255)  No rescue in a rescue test
    COLONY     (#EFECE3)  Neutral off-white fill for all colonies; phenotype = size only
    CUTOFF     (#8B93A1)  Neutral dashed grey scoring cutoff line
    WARM_LIGHT (#FFF2CC)  Lit bulbs in the switch-panel analogy
    GOLD       (#D4A843)  Active level rung and level name in the hop ladder / badge only

WORLD CARRIED THROUGH THE FILM:
    A SLATE chromosome strip inside a cell (or paired homologs when diploid genetics matters)
    linked to a dish of neutral COLONY circles whose relative size after the same growth time
    (shown with an hourglass) reveals the trait. A dashed arrow traces backward from colony
    trait to candidate DNA region.

SCENE-BY-SCENE: WHAT CHANGES (and what computes it):
    s00_g7_hook            A moving highlight sweeps across unlabeled gene blocks on a SLATE
                           chromosome strip while neutral colonies grow steadily in the dish
                           beside it; a dashed trace-back arrow and '?' chip link trait to DNA.
    s01_title              Standard TitleCard.
    s02_g7_analogy         Switch panel flips switch #2 off (no light changes) then back on;
                           switches switch #3 off and ONLY light #3 dims, gets a highlight ring,
                           then resets. Panel dissolves into 6 cells catching AMBER marks at
                           seeded random positions, branching into lineage trees, then growing
                           into colonies over equal time; two small colonies are ringed and lifted.
    s03_hs_steps           Hex hops Grade 7 -> High school. Two equal cells grow over equal time
                           (tracked by an hourglass sand level) into normal vs small colony; a
                           dashed cutoff drops between them. Then a mutagen droplet falls onto a
                           dish; three diploid cells catch AMBER marks at seeded positions on one
                           homolog opposite TEAL working copies, and still grow normal colonies.
    s04_hs_recessive       One diploid cell shows TEAL opposite AMBER (normal colony). A two-
                           generation branching cross tracks the AMBER chromosome until one
                           offspring carries AMBER on both homologs; hourglass runs as it grows
                           a small colony beside a normal reference. Three separate lines yield
                           three small mutant colonies lifted into dishes 1, 2, 3.
    s05_hs_uses            Three mutant dishes shrink left while three small icon+label objects
                           pop in one per clause (potted sprout under sun, plate with antibiotic
                           disk, microscope with striped slide).
    s06_col_complementation Hex hops High school -> College. Case 1: parents with AMBER at CORAL
                           gene A / TEAL at PURPLE gene B (and reverse) each donate one homolog;
                           offspring gets TEAL at both and grows cell-by-cell to normal size over
                           the hourglass interval. Cleared, then Case 2: both parents AMBER at
                           CORAL gene A; offspring gets two AMBER at gene A and grows small.
    s07_col_predict        Three-row complementation table builds in spoken order (1x2 stunted,
                           1x3 normal, 2x3 normal) with same-time colony symbols; question card
                           appears below.
    s08_pause              PredictPause holding the identical table and question card for 4.5 s.
    s09_col_answer         Question clears; CORAL outline groups 1 & 2 (gene A), PURPLE outline
                           wraps 3 (gene B); table collapses into two outlined groups:
                           '3 mutants -> 2 genes' and 'complementation'.
    s10_grad_controls      Hex hops College -> Graduate. Mutant SLATE strip carries seeded AMBER
                           marks; pairs with clean healthy strip. Five recombinant patchwork
                           descendant strips form below from seeded crossover points, all keeping
                           the shared candidate interval's marks while losing most extras. A
                           vertical band highlights the shared 'candidate region'.
    s10b_grad_rescue       Matched small mutant colonies sit under an hourglass. Trial 1: a TEAL
                           working copy enters the right cell, which grows cell-by-cell to normal
                           size with a GREEN 'rescue' outline. Trial 2 replaces it: added copy
                           leaves colony small with a RED 'no rescue' outline and two chips
                           ('another gene?', 'copy failed?').
    s11_grad_limits        Opening dish returns with cutoff line and 'gene missed' chip. Three
                           limit close-ups cycle in place: (1) essential gene cell crumples dead
                           leaving an empty spot; (2) backup TEAL gene masks AMBER loss so colony
                           grows normal; (3) mild colony sits just above the cutoff ('missed').
    s12_grad_enabled       Dish shrinks left while three small icons pop in one per phrase:
                           cell-cycle ring with arrow and checkpoint tick, cell fragmenting into
                           tidy membrane-wrapped pieces, unnumbered clock with sun and moon.
    s13_close              Corner badge expands into full HopLadder at frame left (Hex on
                           Graduate); small dish + dashed arrow + highlighted candidate region at
                           right. All four rung titles fill smoothly on their single-word cues.
    s14_end                Standard EndCard.
"""

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder, fit_width

# ------------------------------------------------------------------ Film colour map
SLATE = "#7A8FA6"
AMBER = "#F2A63B"
CORAL = "#F27D68"
PURPLE = "#B085F5"
COLONY = "#EFECE3"
CUTOFF = "#8B93A1"
WARM_LIGHT = "#FFF2CC"
DIM_LIGHT = "#252B36"

HEALTHY_SLATE = "#4C5E72"
LEVELS = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Shared level badge
def level_badge(level_index):
    """Mini hop ladder in top-left safe box: x -6.3..-3.6, y 1.7..3.5.
    Four rungs (simplest at bottom), active rung in GOLD, Hex standing on it,
    level name to its right in GOLD bold size 32.
    """
    x_lad = -6.00
    half = 0.20
    y_bot = 1.88
    spacing = 0.37
    rungs_y = [y_bot + i * spacing for i in range(4)]

    rails = VGroup(*[
        Line([x_lad + s * half, y_bot - 0.14, 0],
             [x_lad + s * half, rungs_y[-1] + 0.22, 0],
             color=TEXT, stroke_width=2.6).set_cap_style(CapStyleType.ROUND)
        for s in (-1, 1)
    ])
    rung_lines = VGroup(*[
        Line([x_lad - half, ry, 0], [x_lad + half, ry, 0],
             color=TEXT, stroke_width=3.2).set_cap_style(CapStyleType.ROUND)
        for ry in rungs_y
    ])
    gold_rung = Line(
        [x_lad - half * 0.85, rungs_y[level_index], 0],
        [x_lad + half * 0.85, rungs_y[level_index], 0],
        color=GOLD, stroke_width=4.0,
    ).set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hexm = hex_mascot(0.40)
    hexm.layout_ok = True
    hexm.move_to([x_lad, rungs_y[level_index] + hexm.height / 2 + 0.02, 0])

    label = T(LEVELS[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x_lad + half + 0.18, 2.52, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.55:
        label.scale((-3.55 - label.get_left()[0]) / label.width)

    badge = VGroup(rails, rung_lines, gold_rung, hexm, label)
    badge.rails = rails
    badge.rung_lines = rung_lines
    badge.gold_rung = gold_rung
    badge.hexm = hexm
    badge.label = label
    badge.rungs_y = rungs_y
    badge.x_lad = x_lad
    badge.level_index = level_index
    return badge


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung, gold bar sliding up, name swapping,
    and one gentle 1.25x scale-pulse on the badge."""
    old_label = badge.label
    new_label = T(LEVELS[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to(old_label.get_left(), aligned_edge=LEFT)
    if new_label.get_right()[0] > -3.55:
        new_label.scale((-3.55 - new_label.get_left()[0]) / new_label.width)

    target_y = badge.rungs_y[new_level]
    target_hex = np.array([badge.x_lad, target_y + badge.hexm.height / 2 + 0.02, 0])
    badge.level_index = new_level

    scene.play(
        badge.hexm.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold_rung.animate.move_to([badge.x_lad, target_y, 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.submobjects[badge.submobjects.index(old_label)] = new_label
    badge.label = new_label
    badge.hexm.shift(DOWN * 0.03)
    scene.play(badge.hexm.animate.shift(UP * 0.03), run_time=0.12)
    scene.play(
        badge.animate.scale(1.12, about_point=badge.get_corner(UL)),
        rate_func=there_and_back,
        run_time=0.28,
    )


# ------------------------------------------------------------------ Shared biological drawings
def make_heading(text, y=3.12, x=0.55, size=28, color=TEXT):
    """Heading positioned safely right of the level badge and left of top-right Hex mark."""
    t = fit_width(T(text, size=size, color=color, weight=BOLD), 7.8)
    t.move_to([x, y, 0])
    return t


def make_dish(radius=1.8, center=ORIGIN, stroke_width=3.5):
    """Circular Petri dish rim."""
    outer = Circle(radius=radius, stroke_color=SLATE, stroke_width=stroke_width,
                   fill_color="#181D27", fill_opacity=0.85).move_to(center)
    rim = Circle(radius=radius - 0.08, stroke_color=SLATE, stroke_width=1.2,
                 stroke_opacity=0.45).move_to(center)
    rim.layout_ok = True
    return VGroup(outer, rim)


def make_colony_dot(radius=0.22, center=ORIGIN, fill_opacity=0.95):
    """Neutral off-white colony circle; phenotype is shown only by size."""
    c = Circle(radius=radius, stroke_color="#C8C4B8", stroke_width=1.5,
               fill_color=COLONY, fill_opacity=fill_opacity).move_to(center)
    return c


def grow_colony_cells(center, final_radius, n_cells=19, seed=7, color=COLONY):
    """Deterministic cell-packed cluster representing a growing colony."""
    rng = np.random.default_rng(seed)
    pts = [np.array([0.0, 0.0, 0.0])]
    if n_cells > 1:
        golden = np.pi * (3.0 - np.sqrt(5.0))
        for i in range(1, n_cells):
            r = final_radius * 0.80 * np.sqrt(i / (n_cells - 0.5))
            theta = i * golden + rng.uniform(-0.1, 0.1)
            pts.append(np.array([r * np.cos(theta), r * np.sin(theta), 0.0]))
    cell_r = max(0.055, final_radius / np.sqrt(max(n_cells, 1)) * 0.72)
    cells = VGroup(*[
        Circle(radius=cell_r, stroke_color="#B8B3A6", stroke_width=0.9,
               fill_color=color, fill_opacity=0.95).move_to(center + p)
        for p in pts
    ])
    return cells


def make_hourglass(height=0.72, center=ORIGIN, label_text="same growth time", label_dir=DOWN):
    """Animated hourglass with top and bottom sand polygons driven by ValueTracker progress."""
    w = height * 0.58
    h = height / 2
    top_tri = Polygon([-w, h, 0], [w, h, 0], [0, 0.03, 0],
                      stroke_color=TEXT, stroke_width=2.4, fill_color="#1A202B", fill_opacity=0.9)
    bot_tri = Polygon([-w, -h, 0], [w, -h, 0], [0, -0.03, 0],
                      stroke_color=TEXT, stroke_width=2.4, fill_color="#1A202B", fill_opacity=0.9)
    cap_t = Line([-w * 1.12, h, 0], [w * 1.12, h, 0], color=TEXT, stroke_width=3.5)
    cap_b = Line([-w * 1.12, -h, 0], [w * 1.12, -h, 0], color=TEXT, stroke_width=3.5)

    sand_top = Polygon([-w * 0.78, h * 0.82, 0], [w * 0.78, h * 0.82, 0], [0, 0.05, 0],
                       stroke_width=0, fill_color=COLONY, fill_opacity=0.9)
    sand_bot = Polygon([-w * 0.1, -h + 0.03, 0], [w * 0.1, -h + 0.03, 0], [0, -h + 0.06, 0],
                       stroke_width=0, fill_color=COLONY, fill_opacity=0.9)

    glass = VGroup(top_tri, bot_tri, cap_t, cap_b, sand_top, sand_bot).move_to(center)
    grp = VGroup(glass)
    if label_text:
        lbl = T(label_text, size=22, color=TEXT)
        lbl.next_to(glass, label_dir, buff=0.14)
        grp.add(lbl)
        grp.label = lbl
    grp.glass = glass
    grp.sand_top = sand_top
    grp.sand_bot = sand_bot
    grp.w, grp.h = w, h
    grp.center_pt = np.array(center, dtype=float)
    return grp


def attach_hourglass_updater(hg, progress_tracker):
    """Updates hourglass sand levels as progress_tracker goes 0 -> 1."""
    def _upd(mob):
        p = float(np.clip(progress_tracker.get_value(), 0.0, 1.0))
        c = mob.glass.get_center()
        w, h = mob.w, mob.h
        rem = 1.0 - p
        if rem > 0.02:
            sh = max(0.05, h * 0.80 * rem)
            sw = w * 0.78 * np.sqrt(rem)
            mob.sand_top.set_points_as_corners([
                c + [-sw, 0.05 + sh, 0],
                c + [sw, 0.05 + sh, 0],
                c + [0, 0.05, 0],
                c + [-sw, 0.05 + sh, 0],
            ]).set_opacity(0.92)
        else:
            mob.sand_top.set_opacity(0.0)
        if p > 0.02:
            bh = max(0.05, h * 0.72 * p)
            bw = w * 0.82 * (0.45 + 0.55 * p)
            mob.sand_bot.set_points_as_corners([
                c + [-bw, -h + 0.04, 0],
                c + [bw, -h + 0.04, 0],
                c + [0, -h + 0.04 + bh, 0],
                c + [-bw, -h + 0.04, 0],
            ]).set_opacity(0.92)
        else:
            mob.sand_bot.set_opacity(0.0)
    hg.add_updater(_upd)
    _upd(hg)
    return hg


def make_chrom_strip(length=4.6, height=0.34, n_blocks=9, center=ORIGIN, color=SLATE,
                     marks=(), working=(), corner=0.14):
    """Horizontal SLATE chromosome strip with optional gene-block dividers,
    AMBER mutation marks (indices), and TEAL working copy marks (indices)."""
    body = RoundedRectangle(width=length, height=height, corner_radius=corner,
                            stroke_color=color, stroke_width=2.8,
                            fill_color=color, fill_opacity=0.22).move_to(center)
    g = VGroup(body)
    block_w = length / n_blocks
    x0 = body.get_left()[0]
    y0 = body.get_center()[1]
    dividers = VGroup()
    for i in range(1, n_blocks):
        lx = x0 + i * block_w
        dividers.add(Line([lx, y0 - height / 2 + 0.03, 0],
                          [lx, y0 + height / 2 - 0.03, 0],
                          color=color, stroke_width=1.4, stroke_opacity=0.65))
    g.add(dividers)

    mark_mobs = VGroup()
    for idx in marks:
        mx = x0 + (idx + 0.5) * block_w
        dot = RoundedRectangle(width=block_w * 0.62, height=height * 0.62, corner_radius=0.05,
                               stroke_color=AMBER, stroke_width=1.5,
                               fill_color=AMBER, fill_opacity=0.95).move_to([mx, y0, 0])
        mark_mobs.add(dot)
    g.add(mark_mobs)

    work_mobs = VGroup()
    for idx in working:
        wx = x0 + (idx + 0.5) * block_w
        dot = RoundedRectangle(width=block_w * 0.62, height=height * 0.62, corner_radius=0.05,
                               stroke_color=TEAL, stroke_width=1.5,
                               fill_color=TEAL, fill_opacity=0.95).move_to([wx, y0, 0])
        work_mobs.add(dot)
    g.add(work_mobs)

    g.body = body
    g.block_w = block_w
    g.x0 = x0
    g.y0 = y0
    g.marks = mark_mobs
    g.working = work_mobs
    return g


def make_chrom_pair(length=2.8, height=0.28, gap=0.24, center=ORIGIN,
                    top_marks=(), top_work=(), bot_marks=(), bot_work=(), n_blocks=7):
    """Pair of aligned homologous SLATE chromosomes."""
    top = make_chrom_strip(length=length, height=height, n_blocks=n_blocks,
                           center=np.array(center) + UP * (height / 2 + gap / 2),
                           marks=top_marks, working=top_work, corner=0.11)
    bot = make_chrom_strip(length=length, height=height, n_blocks=n_blocks,
                           center=np.array(center) + DOWN * (height / 2 + gap / 2),
                           marks=bot_marks, working=bot_work, corner=0.11)
    pair = VGroup(top, bot)
    pair.top, pair.bot = top, bot
    return pair


def locus_outline(pair, block_idx, color, pad=0.07):
    """Outline spanning a gene position across BOTH homologs (CORAL=gene A, PURPLE=gene B).
    Drawn separately from the TEAL/AMBER allele inside it."""
    bw = pair.top.block_w
    cx = pair.top.x0 + (block_idx + 0.5) * bw
    y_top = pair.top.body.get_top()[1] + pad
    y_bot = pair.bot.body.get_bottom()[1] - pad
    r = RoundedRectangle(width=bw * 0.84 + pad * 2, height=y_top - y_bot,
                         corner_radius=0.10, stroke_color=color, stroke_width=3.2,
                         fill_opacity=0.0).move_to([cx, (y_top + y_bot) / 2, 0])
    r.layout_ok = True
    return r


def make_colony_dish_positions(center, dish_r=1.65, seed=11):
    """Deterministic positions and sizes for 9 neutral colonies in a dish:
    7 normal, 2 small."""
    rng = np.random.default_rng(seed)
    angles = np.linspace(0, 2 * np.pi, 8, endpoint=False) + rng.uniform(-0.12, 0.12, 8)
    radii = [dish_r * 0.56 if i % 2 == 0 else dish_r * 0.60 for i in range(8)]
    pts = [np.array(center, dtype=float)]
    for a, r in zip(angles, radii):
        pts.append(np.array(center) + np.array([r * np.cos(a), r * np.sin(a), 0.0]))
    sizes = [0.23, 0.22, 0.10, 0.24, 0.22, 0.23, 0.095, 0.22, 0.24]
    return pts, sizes


# ------------------------------------------------------------------ S00: HOOK
class S00G7Hook(SpokenScene):
    def construct(self):
        # No level badge on hook (per TASK.md).
        head = T("From unknown genes to trait (schematic)", size=28, color=TEXT, weight=BOLD)
        head.move_to([0, 3.15, 0])

        # Large cell on left holding a long SLATE chromosome strip with unlabeled gene blocks.
        cell = Circle(radius=2.30, stroke_color=SLATE, stroke_width=4.0,
                      fill_color="#141923", fill_opacity=0.92).move_to([-2.9, -0.15, 0])
        cell_lbl = T("cell", size=26, color=TEXT).next_to(cell, UP, buff=0.14)
        n_blocks = 10
        strip = make_chrom_strip(length=3.9, height=0.50, n_blocks=n_blocks,
                                 center=cell.get_center(), color=SLATE, corner=0.18)
        dna_lbl = T("chromosome (many genes)", size=24, color=SLATE).next_to(strip, DOWN, buff=0.22)

        # Dish of neutral growing colonies on the right.
        dish_c = np.array([3.2, -0.15, 0.0])
        dish = make_dish(radius=2.05, center=dish_c)
        dish_lbl = T("growing colonies", size=26, color=TEXT).next_to(dish, UP, buff=0.14)
        pts, final_sizes = make_colony_dish_positions(dish_c, dish_r=1.80, seed=17)

        growth = ValueTracker(0.28)
        colonies = VGroup()
        for pt, fs in zip(pts, final_sizes):
            c = Circle(radius=0.05, stroke_color="#C8C4B8", stroke_width=1.4,
                       fill_color=COLONY, fill_opacity=0.95).move_to(pt)

            def _grow(mob, p=pt, r_max=fs):
                r = max(0.03, r_max * growth.get_value())
                mob.become(Circle(radius=r, stroke_color="#C8C4B8", stroke_width=1.4,
                                  fill_color=COLONY, fill_opacity=0.95).move_to(p))
            c.add_updater(_grow)
            colonies.add(c)

        self.add(head, cell, cell_lbl, strip, dna_lbl, dish, dish_lbl, colonies)
        self.play(growth.animate.set_value(0.55), run_time=1.0, rate_func=linear)

        # On "unknown jobs", a soft highlight travels across the unlabeled blocks.
        self.at("unknown jobs")
        hl = RoundedRectangle(width=strip.block_w * 0.92, height=0.58, corner_radius=0.08,
                              stroke_color=AMBER, stroke_width=3.0,
                              fill_color=AMBER, fill_opacity=0.28)
        hl.move_to([strip.x0 + 0.5 * strip.block_w, strip.y0, 0])
        self.play(FadeIn(hl), growth.animate.set_value(0.75), run_time=0.4)
        self.play(
            hl.animate.move_to([strip.x0 + (n_blocks - 0.5) * strip.block_w, strip.y0, 0]),
            growth.animate.set_value(0.95),
            run_time=2.3,
            rate_func=linear,
        )

        # On "what they do", '?' chip and dashed arrow running from colonies back to DNA.
        self.at("what they do")
        q_chip = chip("?", color=TEAL, size=34, pad=0.22, fill_opacity=0.20).move_to([0.35, -0.15, 0])
        back_arr = DashedLine(
            dish.get_left() + LEFT * 0.10,
            q_chip.get_right() + RIGHT * 0.08,
            color=TEAL, stroke_width=3.5, dash_length=0.14,
        )
        back_arr2 = DashedLine(
            q_chip.get_left() + LEFT * 0.08,
            cell.get_right() + RIGHT * 0.16,
            color=TEAL, stroke_width=3.5, dash_length=0.14,
        )
        head_tip = Triangle(color=TEAL, fill_color=TEAL, fill_opacity=1.0, stroke_width=0)
        head_tip.scale(0.11).rotate(PI / 2).move_to(cell.get_right() + RIGHT * 0.14)
        self.play(
            FadeOut(hl),
            FadeIn(q_chip, scale=0.85),
            Create(back_arr),
            Create(back_arr2),
            FadeIn(head_tip),
            growth.animate.set_value(1.0),
            run_time=0.8,
        )
        self.finish()


# ------------------------------------------------------------------ S01: TITLE
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Forward Genetic Screens, From Trait to Gene"


# ------------------------------------------------------------------ S02: G7 ANALOGY
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        cell = Circle(radius=1.55, stroke_color=SLATE, stroke_width=3.5,
                      fill_color="#141923", fill_opacity=0.90).move_to([-4.2, -0.25, 0])
        strip = make_chrom_strip(length=2.6, height=0.38, n_blocks=7,
                                 center=cell.get_center(), color=SLATE, corner=0.12)
        cell_g = VGroup(cell, strip)

        self.add(badge, cell_g)

        # On "forward genetic screen"
        self.at("forward genetic screen")
        head = make_heading("forward genetic screen", y=3.12, x=0.55, size=32, color=TEXT)
        self.play(FadeIn(head), cell_g.animate.scale(0.82).move_to([-4.6, -0.45, 0]), run_time=0.7)

        # Build panel of 4 unlabeled SLATE switches wired to 4 warm-white lights.
        self.at("unlabeled switches")
        panel_box = RoundedRectangle(width=6.0, height=3.6, corner_radius=0.22,
                                     stroke_color=SLATE, stroke_width=3.0,
                                     fill_color="#161B24", fill_opacity=0.92).move_to([1.3, -0.15, 0])
        xs = np.linspace(-0.85, 3.45, 4)
        sw_y, lt_y = -1.05, 0.90
        wires = VGroup()
        switches = VGroup()
        knobs = VGroup()
        lights = VGroup()
        # Crossed wiring order: switch i connects to light perm[i]
        perm = [1, 3, 0, 2]
        for i, x in enumerate(xs):
            sw_bg = RoundedRectangle(width=0.62, height=1.08, corner_radius=0.12,
                                     stroke_color=SLATE, stroke_width=2.6,
                                     fill_color="#232936", fill_opacity=1.0).move_to([x, sw_y, 0])
            knob = RoundedRectangle(width=0.44, height=0.34, corner_radius=0.07,
                                    stroke_color=TEXT, stroke_width=1.5,
                                    fill_color=SLATE, fill_opacity=1.0).move_to([x, sw_y + 0.24, 0])
            switches.add(VGroup(sw_bg, knob))
            knobs.add(knob)

            bulb = Circle(radius=0.34, stroke_color=SLATE, stroke_width=2.4,
                          fill_color=WARM_LIGHT, fill_opacity=1.0).move_to([x, lt_y, 0])
            lights.add(bulb)

        for i in range(4):
            sx, lx = xs[i], xs[perm[i]]
            mid_y = -0.12 + (i - 1.5) * 0.14
            path = VMobject(stroke_color=SLATE, stroke_width=2.2, stroke_opacity=0.80)
            path.set_points_as_corners([
                [sx, sw_y + 0.54, 0],
                [sx, mid_y, 0],
                [lx, mid_y, 0],
                [lx, lt_y - 0.34, 0],
            ])
            wires.add(path)

        sw_lbl = T("unlabeled switches", size=24, color=SLATE).next_to(panel_box, DOWN, buff=0.18)
        panel_all = VGroup(panel_box, wires, switches, lights, sw_lbl)
        self.play(FadeIn(panel_box), Create(wires), FadeIn(switches), FadeIn(lights), FadeIn(sw_lbl), run_time=1.0)

        # On "flip one at random", switch 1 flips off; no light changes; then flips back on.
        self.at("flip one at random")
        self.play(knobs[1].animate.shift(DOWN * 0.48), run_time=0.45)
        self.at("reset it")
        self.play(knobs[1].animate.shift(UP * 0.48), run_time=0.40)

        # On "when a light goes out", switch 2 flips off and ONLY its connected light (perm[2]=0) goes dark.
        self.at("when a light goes out")
        target_light = perm[2]
        self.play(
            knobs[2].animate.shift(DOWN * 0.48),
            lights[target_light].animate.set_fill(DIM_LIGHT, opacity=1.0).set_stroke(SLATE, width=2.2),
            wires[2].animate.set_stroke(AMBER, width=3.2),
            run_time=0.55,
        )
        self.at("that switch is needed")
        ring = SurroundingRectangle(switches[2], color=AMBER, stroke_width=3.5, buff=0.09, corner_radius=0.14)
        self.play(Create(ring), run_time=0.45)
        self.wait(0.6)
        self.play(
            knobs[2].animate.shift(UP * 0.48),
            lights[target_light].animate.set_fill(WARM_LIGHT, opacity=1.0),
            wires[2].animate.set_stroke(SLATE, width=2.2),
            FadeOut(ring),
            run_time=0.45,
        )

        # On "change genes at random", panel dissolves into 6 starting cells with seeded AMBER marks.
        self.at("change genes at random")
        rng = np.random.default_rng(42)
        cell_xs = np.linspace(-4.8, -0.5, 4)
        cell_ys = [0.7, -0.95]
        start_cells = VGroup()
        amber_marks = VGroup()
        for idx, cx in enumerate(cell_xs):
            cy = cell_ys[0] if idx % 2 == 0 else cell_ys[1]
            c = Circle(radius=0.62, stroke_color=SLATE, stroke_width=2.6,
                       fill_color="#141923", fill_opacity=0.92).move_to([cx, cy, 0])
            st = make_chrom_strip(length=0.95, height=0.18, n_blocks=5,
                                  center=[cx, cy, 0], color=SLATE, corner=0.06)
            m_idx = int(rng.integers(0, 5))
            mk = RoundedRectangle(width=st.block_w * 0.68, height=0.12, corner_radius=0.03,
                                  stroke_color=AMBER, stroke_width=1.2,
                                  fill_color=AMBER, fill_opacity=0.95)
            mk.move_to([st.x0 + (m_idx + 0.5) * st.block_w, st.y0, 0])
            start_cells.add(VGroup(c, st))
            amber_marks.add(mk)

        self.play(FadeOut(panel_all), FadeOut(cell_g), FadeIn(start_cells), run_time=0.65)
        self.play(LaggedStart(*[FadeIn(mk, scale=1.5) for mk in amber_marks], lag_ratio=0.15), run_time=0.75)

        # On "descendants", brief branching lines + dish with hourglass (schematic).
        self.at("descendants")
        dish_c = np.array([3.3, -0.35, 0.0])
        dish = make_dish(radius=1.78, center=dish_c)
        schem_lbl = T("schematic", size=24, color=GREY).next_to(dish, DOWN, buff=0.14)
        hg = make_hourglass(height=0.68, center=[0.45, 1.55, 0], label_text="same growth time", label_dir=UP)
        prog = ValueTracker(0.0)
        attach_hourglass_updater(hg, prog)

        # Small branching arrows from cells toward dish
        branches = VGroup(*[
            Line(sc.get_right() + RIGHT * 0.05, dish.get_left() + LEFT * 0.14 + UP * (0.35 - 0.23 * i),
                 color=SLATE, stroke_width=1.8, stroke_opacity=0.7)
            for i, sc in enumerate(start_cells)
        ])
        pts, final_sizes = make_colony_dish_positions(dish_c, dish_r=1.55, seed=21)
        colonies = VGroup()
        for pt, fs in zip(pts, final_sizes):
            c = Circle(radius=0.04, stroke_color="#C8C4B8", stroke_width=1.3,
                       fill_color=COLONY, fill_opacity=0.95).move_to(pt)

            def _g(mob, p=pt, r_max=fs):
                r = max(0.03, r_max * (0.2 + 0.8 * prog.get_value()))
                mob.become(Circle(radius=r, stroke_color="#C8C4B8", stroke_width=1.3,
                                  fill_color=COLONY, fill_opacity=0.95).move_to(p))
            c.add_updater(_g)
            colonies.add(c)

        self.play(Create(branches), FadeIn(dish), FadeIn(schem_lbl), FadeIn(hg), FadeIn(colonies), run_time=0.45)
        self.play(prog.animate.set_value(1.0), run_time=1.35, rate_func=linear)

        # On "grow poorly", ring the two small colonies (indices 2 and 6) and nudge slightly aside.
        self.at("grow poorly")
        rings = VGroup(
            Circle(radius=0.22, stroke_color=AMBER, stroke_width=3.2).move_to(pts[2]),
            Circle(radius=0.22, stroke_color=AMBER, stroke_width=3.2).move_to(pts[6]),
        )
        poor_lbl = T("grow poorly", size=24, color=TEXT).next_to(dish, UP, buff=0.14)
        self.play(Create(rings), FadeIn(poor_lbl), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S03: HS STEPS
class S03HsSteps(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        head = make_heading("Picking a phenotype (schematic)", y=3.12, x=0.55, size=28)

        # Show starting cells and hourglass immediately so no empty frame while Hex hops
        prog = ValueTracker(0.0)
        hg = make_hourglass(height=0.80, center=[0.0, 0.35, 0], label_text="same growth time")
        attach_hourglass_updater(hg, prog)
        norm_c = np.array([-2.9, -0.35, 0.0])
        small_c = np.array([2.9, -0.35, 0.0])
        norm_col = Circle(radius=0.18, stroke_color="#C8C4B8", stroke_width=2.0,
                          fill_color=COLONY, fill_opacity=0.95).move_to(norm_c)
        small_col = Circle(radius=0.18, stroke_color="#C8C4B8", stroke_width=2.0,
                           fill_color=COLONY, fill_opacity=0.95).move_to(small_c)

        def _g_norm(mob):
            r = 0.18 + 0.80 * prog.get_value()
            mob.become(Circle(radius=r, stroke_color="#C8C4B8", stroke_width=2.0,
                              fill_color=COLONY, fill_opacity=0.95).move_to(norm_c))

        def _g_small(mob):
            r = 0.18 + 0.24 * prog.get_value()
            mob.become(Circle(radius=r, stroke_color="#C8C4B8", stroke_width=2.0,
                              fill_color=COLONY, fill_opacity=0.95).move_to(small_c))

        norm_col.add_updater(_g_norm)
        small_col.add_updater(_g_small)
        self.add(badge, head, hg, norm_col, small_col)

        # Hex hops Grade 7 -> High school on "first pick a"
        self.at("first pick a")
        hop_badge(self, badge, 1, run_time=0.6)

        # Label phenotype on "a phenotype"
        self.at("a phenotype")
        norm_lbl = T("normal colony", size=26, color=TEXT).move_to([-2.9, -1.75, 0])
        small_lbl = T("slow grower", size=26, color=TEXT).move_to([2.9, -1.75, 0])
        pheno_lbl = T("phenotype", size=28, color=TEAL, weight=BOLD).move_to([0.0, 2.05, 0])
        guide_g = VGroup(hg, norm_col, small_col, pheno_lbl)
        self.play(FadeIn(pheno_lbl), run_time=0.4)

        self.at("colony size")
        self.play(prog.animate.set_value(1.0), run_time=2.0, rate_func=linear)
        self.play(FadeIn(norm_lbl), FadeIn(small_lbl), run_time=0.4)
        guide_g.add(norm_lbl, small_lbl)

        # On "a cutoff", neutral dashed gray line drops across the size guide
        self.at("a cutoff")
        cut_line = DashedLine([-5.2, 0.15, 0], [5.2, 0.15, 0],
                              color=CUTOFF, stroke_width=3.2, dash_length=0.18)
        cut_lbl = T("keep smaller colonies", size=24, color=TEXT).move_to([3.55, 0.48, 0])
        self.play(Create(cut_line), FadeIn(cut_lbl), run_time=0.6)
        guide_g.add(cut_line, cut_lbl)

        self.at("slow growers")
        s_ring = Circle(radius=0.56, stroke_color=AMBER, stroke_width=3.2).move_to(small_c)
        self.play(Create(s_ring), run_time=0.5)
        guide_g.add(s_ring)

        # Clear size guide; on "a mutagen" droplet drops onto dish of cells
        self.at("a mutagen")
        new_head = make_heading("Random DNA changes (schematic)", y=3.12, x=0.55, size=28)
        dish = make_dish(radius=1.55, center=[-3.6, -0.55, 0])
        drop = VGroup(
            Triangle(color=AMBER, fill_color=AMBER, fill_opacity=0.95, stroke_width=0).scale(0.20).move_to([0, 0.14, 0]),
            Circle(radius=0.18, color=AMBER, fill_color=AMBER, fill_opacity=0.95, stroke_width=0).move_to([0, -0.02, 0]),
        ).move_to([-3.6, 1.85, 0])
        drop_lbl = T("mutagen", size=24, color=AMBER).next_to(dish, UP, buff=0.45).shift(RIGHT * 1.1)
        self.play(FadeOut(guide_g), swap(head, new_head, run_time=0.5),
                  FadeIn(dish), FadeIn(drop), FadeIn(drop_lbl), run_time=0.6)
        self.play(drop.animate.shift(DOWN * 2.15), run_time=0.65)

        # Three diploid cells showing paired SLATE chromosomes with one AMBER mark opposite TEAL working copy
        self.at("changes dna at random")
        rng = np.random.default_rng(7)
        cells = VGroup()
        amber_list = VGroup()
        col_list = VGroup()
        for i, cy in enumerate([1.25, -0.35, -1.95]):
            m_pos = int(rng.integers(0, 6))
            box = RoundedRectangle(width=3.6, height=1.25, corner_radius=0.22,
                                   stroke_color=SLATE, stroke_width=2.6,
                                   fill_color="#141923", fill_opacity=0.92).move_to([1.2, cy, 0])
            pair = make_chrom_pair(length=2.8, height=0.24, gap=0.20, center=[1.2, cy, 0],
                                   top_work=[m_pos], n_blocks=6)
            am = RoundedRectangle(width=pair.bot.block_w * 0.62, height=0.15, corner_radius=0.04,
                                  stroke_color=AMBER, stroke_width=1.4,
                                  fill_color=AMBER, fill_opacity=0.95)
            am.move_to([pair.bot.x0 + (m_pos + 0.5) * pair.bot.block_w, pair.bot.y0, 0])
            cells.add(VGroup(box, pair))
            amber_list.add(am)
            col_list.add(make_colony_dot(radius=0.34, center=[4.05, cy, 0]))

        leg = VGroup(
            VGroup(RoundedRectangle(width=0.26, height=0.18, corner_radius=0.04, fill_color=TEAL, fill_opacity=0.95, stroke_width=0),
                   T("working copy", size=22, color=TEAL)).arrange(RIGHT, buff=0.10),
            VGroup(RoundedRectangle(width=0.26, height=0.18, corner_radius=0.04, fill_color=AMBER, fill_opacity=0.95, stroke_width=0),
                   T("mutation", size=22, color=AMBER)).arrange(RIGHT, buff=0.10),
        ).arrange(DOWN, buff=0.10, aligned_edge=LEFT).move_to([-3.6, -2.65, 0])

        self.play(FadeIn(cells), FadeIn(leg), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(a, scale=1.4) for a in amber_list], lag_ratio=0.18), run_time=0.8)

        self.at("unsuspected genes")
        norm_tag = T("still normal", size=24, color=TEXT).move_to([4.05, 2.05, 0])
        self.play(LaggedStart(*[GrowFromCenter(c) for c in col_list], lag_ratio=0.15),
                  FadeIn(norm_tag), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S04: HS RECESSIVE
class S04HsRecessive(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        head = make_heading("Two copies hide a defect (schematic)", y=3.12, x=0.55, size=28)
        self.add(badge, head)

        # Single mutagenized diploid cell: one TEAL working copy opposite one AMBER mark
        pair_top = make_chrom_pair(length=3.3, height=0.30, gap=0.24, center=[-1.5, 0.9, 0],
                                   top_work=[2], bot_marks=[2], n_blocks=5)
        cell_top = RoundedRectangle(width=4.1, height=1.55, corner_radius=0.26,
                                    stroke_color=SLATE, stroke_width=3.0,
                                    fill_color="#141923", fill_opacity=0.92).move_to([-1.5, 0.9, 0])
        lbl_w = T("working copy", size=22, color=TEAL).move_to([-1.5, 2.02, 0])
        lbl_b = T("broken copy", size=22, color=AMBER).move_to([-1.5, -0.22, 0])
        self.play(FadeIn(cell_top), FadeIn(pair_top), FadeIn(lbl_w), FadeIn(lbl_b), run_time=0.6)

        self.at("hide a broken one")
        ref_col = make_colony_dot(radius=0.62, center=[3.3, 0.9, 0])
        ref_lbl = T("normal colony", size=24, color=TEXT).next_to(ref_col, DOWN, buff=0.18)
        self.play(GrowFromCenter(ref_col), FadeIn(ref_lbl), run_time=0.7)

        # On "breeding", branching cross diagram through two generations to expose double-AMBER offspring
        self.at("breeding")
        p1 = VGroup(cell_top, pair_top)
        self.play(FadeOut(ref_lbl), FadeOut(lbl_w), FadeOut(lbl_b),
                  ref_col.animate.scale(0.85).move_to([4.9, -1.6, 0]),
                  p1.animate.scale(0.68).move_to([-1.8, 1.35, 0]), run_time=0.6)
        lbl_w2 = T("working copy", size=22, color=TEAL).move_to([-1.8, 2.15, 0])
        lbl_b2 = T("broken copy", size=22, color=AMBER).move_to([-1.8, 0.52, 0])
        self.play(FadeIn(lbl_w2), FadeIn(lbl_b2), run_time=0.35)

        # Two parents (heterozygous) in generation 1
        p2_box = RoundedRectangle(width=2.78, height=1.05, corner_radius=0.18,
                                  stroke_color=SLATE, stroke_width=2.4,
                                  fill_color="#141923", fill_opacity=0.92).move_to([1.8, 1.35, 0])
        p2_pair = make_chrom_pair(length=2.24, height=0.20, gap=0.16, center=[1.8, 1.35, 0],
                                  top_work=[2], bot_marks=[2], n_blocks=5)
        cross_x = T("×", size=34, color=TEXT).move_to([0.0, 1.35, 0])

        self.at("pair two broken copies")
        self.play(FadeIn(cross_x), FadeIn(p2_box), FadeIn(p2_pair), run_time=0.5)

        arr_down = Arrow([0.0, 0.72, 0], [0.0, -0.35, 0], color=SLATE, stroke_width=3.0, buff=0.0)
        off_box = RoundedRectangle(width=3.1, height=1.22, corner_radius=0.20,
                                   stroke_color=AMBER, stroke_width=3.0,
                                   fill_color="#141923", fill_opacity=0.92).move_to([0.0, -1.2, 0])
        off_pair = make_chrom_pair(length=2.45, height=0.22, gap=0.18, center=[0.0, -1.2, 0],
                                   top_marks=[2], bot_marks=[2], n_blocks=5)
        self.play(Create(arr_down), FadeIn(off_box), FadeIn(off_pair), run_time=0.7)

        # Hourglass + small colony beside normal reference
        hg = make_hourglass(height=0.68, center=[3.6, 0.0, 0], label_text="same growth time")
        prog = ValueTracker(0.0)
        attach_hourglass_updater(hg, prog)
        small_c = np.array([2.9, -1.6, 0.0])
        small_col = Circle(radius=0.12, stroke_color="#C8C4B8", stroke_width=1.6,
                           fill_color=COLONY, fill_opacity=0.95).move_to(small_c)

        def _g_sm(mob):
            r = 0.12 + 0.18 * prog.get_value()
            mob.become(Circle(radius=r, stroke_color="#C8C4B8", stroke_width=1.6,
                              fill_color=COLONY, fill_opacity=0.95).move_to(small_c))
        small_col.add_updater(_g_sm)
        self.play(FadeIn(hg), FadeIn(small_col), run_time=0.35)
        self.play(prog.animate.set_value(1.0), run_time=1.0, rate_func=linear)

        self.at("recessive defect")
        rec_lbl = T("recessive", size=28, color=AMBER, weight=BOLD).next_to(off_box, DOWN, buff=0.18)
        self.play(FadeIn(rec_lbl), run_time=0.45)

        # On "three", cut to three separate lines lifting small colonies into dishes 1, 2, 3
        self.at("three")
        cross_all = VGroup(p1, lbl_w2, lbl_b2, p2_box, p2_pair, cross_x, arr_down, off_box, off_pair,
                           hg, small_col, ref_col, rec_lbl)
        new_head = make_heading("Three separate mutant lines (schematic)", y=3.12, x=0.55, size=28)
        dishes = VGroup()
        for i, dx in enumerate([-3.6, 0.0, 3.6]):
            d = make_dish(radius=1.18, center=[dx, -0.45, 0])
            c = make_colony_dot(radius=0.22, center=[dx, -0.45, 0])
            tag = T(str(i + 1), size=36, color=TEXT, weight=BOLD).next_to(d, DOWN, buff=0.22)
            dishes.add(VGroup(d, c, tag))
        self.play(FadeOut(cross_all), swap(head, new_head, run_time=0.45), run_time=0.45)
        self.play(LaggedStart(*[FadeIn(dg, shift=UP * 0.2) for dg in dishes], lag_ratio=0.25), run_time=1.0)
        self.at("separate lines")
        line_lbl = T("3 independent mutants", size=26, color=TEAL).move_to([0.0, 1.35, 0])
        self.play(FadeIn(line_lbl), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S05: HS USES
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        dishes = VGroup()
        for i, dy in enumerate([0.65, -0.65, -1.95]):
            d = make_dish(radius=0.48, center=[-4.6, dy, 0], stroke_width=2.6)
            c = make_colony_dot(radius=0.11, center=[-4.6, dy, 0])
            tag = T(str(i + 1), size=22, color=TEXT).next_to(d, RIGHT, buff=0.14)
            dishes.add(VGroup(d, c, tag))
        self.add(badge, dishes)

        # 1. Plant scientist: potted sprout under a sun icon
        self.at("plant scientists")
        pot = Polygon([-0.55, -0.25, 0], [0.55, -0.25, 0], [0.38, -0.92, 0], [-0.38, -0.92, 0],
                      stroke_color=SLATE, stroke_width=2.5, fill_color=SLATE, fill_opacity=0.35)
        stem = Line([0, -0.25, 0], [0, 0.35, 0], color=GREEN, stroke_width=4.0)
        leaf_l = Ellipse(width=0.52, height=0.22, stroke_color=GREEN, stroke_width=2.0,
                         fill_color=GREEN, fill_opacity=0.75).rotate(0.5).move_to([-0.26, 0.22, 0])
        leaf_r = Ellipse(width=0.52, height=0.22, stroke_color=GREEN, stroke_width=2.0,
                         fill_color=GREEN, fill_opacity=0.75).rotate(-0.5).move_to([0.26, 0.30, 0])
        sun = Circle(radius=0.24, stroke_color=AMBER, stroke_width=2.0,
                     fill_color=AMBER, fill_opacity=0.85).move_to([0.48, 0.90, 0])
        plant_icon = VGroup(pot, stem, leaf_l, leaf_r, sun).move_to([-1.6, -0.20, 0])
        plant_lbl = T("plant scientist", size=24, color=TEXT).next_to(plant_icon, DOWN, buff=0.24)
        self.play(FadeIn(plant_icon, scale=0.85), FadeIn(plant_lbl), run_time=0.55)

        # 2. Microbiologist: culture plate with paper antibiotic disk
        self.at("microbiologists")
        plate = Circle(radius=0.78, stroke_color=SLATE, stroke_width=2.8,
                       fill_color="#1B2230", fill_opacity=0.92)
        zone = Circle(radius=0.40, stroke_color=TEAL, stroke_width=2.0, stroke_opacity=0.65,
                      fill_color="#0F1117", fill_opacity=0.85)
        disk = Circle(radius=0.14, stroke_color=TEXT, stroke_width=1.5,
                      fill_color=COLONY, fill_opacity=1.0)
        micro_icon = VGroup(plate, zone, disk).move_to([1.5, -0.20, 0])
        micro_lbl = T("microbiologist", size=24, color=TEXT).next_to(micro_icon, DOWN, buff=0.24)
        self.play(FadeIn(micro_icon, scale=0.85), FadeIn(micro_lbl), run_time=0.55)

        # 3. Developmental biologist: microscope beside a striped schematic slide
        self.at("developmental biologists")
        base = RoundedRectangle(width=0.92, height=0.18, corner_radius=0.05,
                                stroke_color=SLATE, stroke_width=2.2, fill_color=SLATE, fill_opacity=0.4)
        arm = Line([0.28, 0.08, 0], [0.28, 0.82, 0], color=SLATE, stroke_width=5.0)
        tube = Line([0.28, 0.82, 0], [-0.14, 1.05, 0], color=TEXT, stroke_width=5.0)
        stage = Line([-0.32, 0.36, 0], [0.28, 0.36, 0], color=TEXT, stroke_width=3.2)
        slide = RoundedRectangle(width=0.82, height=0.34, corner_radius=0.05,
                                 stroke_color=TEXT, stroke_width=1.8, fill_color="#1B2230", fill_opacity=0.9).move_to([0.92, 0.42, 0])
        stripes = VGroup(*[
            Rectangle(width=0.10, height=0.28, stroke_width=0, fill_color=TEAL, fill_opacity=0.85).move_to([0.67 + k * 0.16, 0.42, 0])
            for k in range(4)
        ])
        dev_icon = VGroup(base, arm, tube, stage, slide, stripes).move_to([4.55, -0.20, 0])
        dev_lbl = T("developmental\nbiologist", size=24, color=TEXT, line_spacing=0.85).next_to(dev_icon, DOWN, buff=0.22)
        self.play(FadeIn(dev_icon, scale=0.85), FadeIn(dev_lbl), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S06: COLLEGE COMPLEMENTATION
class S06ColComplementation(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        head = make_heading("Crossing two mutants (schematic)", y=3.12, x=0.55, size=28)
        key = VGroup(
            VGroup(RoundedRectangle(width=0.28, height=0.22, corner_radius=0.05, stroke_color=CORAL, stroke_width=2.8, fill_opacity=0),
                   T("gene A", size=22, color=CORAL)).arrange(RIGHT, buff=0.10),
            VGroup(RoundedRectangle(width=0.28, height=0.22, corner_radius=0.05, stroke_color=PURPLE, stroke_width=2.8, fill_opacity=0),
                   T("gene B", size=22, color=PURPLE)).arrange(RIGHT, buff=0.10),
        ).arrange(RIGHT, buff=0.45).move_to([0.55, 2.50, 0])

        def build_case(p1_top, p1_bot, p2_top, p2_bot, off_top, off_bot, title_txt, res_txt, res_col, final_r):
            p1 = make_chrom_pair(length=2.45, height=0.24, gap=0.18, center=[-3.4, 0.95, 0], n_blocks=4,
                                 top_marks=p1_top[0], top_work=p1_top[1], bot_marks=p1_bot[0], bot_work=p1_bot[1])
            p2 = make_chrom_pair(length=2.45, height=0.24, gap=0.18, center=[1.4, 0.95, 0], n_blocks=4,
                                 top_marks=p2_top[0], top_work=p2_top[1], bot_marks=p2_bot[0], bot_work=p2_bot[1])
            outlines = VGroup(
                locus_outline(p1, 1, CORAL), locus_outline(p1, 2, PURPLE),
                locus_outline(p2, 1, CORAL), locus_outline(p2, 2, PURPLE),
            )
            cross = T("×", size=38, color=TEXT).move_to([-1.0, 0.95, 0])
            c_lbl = T(title_txt, size=24, color=TEXT).move_to([-1.0, 1.80, 0])
            off = make_chrom_pair(length=2.45, height=0.24, gap=0.18, center=[-1.0, -1.25, 0], n_blocks=4,
                                  top_marks=off_top[0], top_work=off_top[1], bot_marks=off_bot[0], bot_work=off_bot[1])
            off_out = VGroup(locus_outline(off, 1, CORAL), locus_outline(off, 2, PURPLE))
            arr = Arrow([-1.0, 0.25, 0], [-1.0, -0.58, 0], color=SLATE, stroke_width=3.0, buff=0)
            hg = make_hourglass(height=0.72, center=[3.85, 0.20, 0], label_text="same growth time")
            prog = ValueTracker(0.0)
            attach_hourglass_updater(hg, prog)
            col_c = np.array([3.85, -1.45, 0.0])
            col = grow_colony_cells(col_c, final_r, n_cells=(19 if final_r > 0.4 else 5), seed=9)
            col.set_opacity(0.0)
            res = T(res_txt, size=26, color=res_col, weight=BOLD).move_to([3.85, -2.55, 0])
            return VGroup(p1, p2, outlines, cross, c_lbl), VGroup(arr, off, off_out, hg, col, res), prog, col

        top1, bot1, prog1, col1 = build_case(
            ([1], [2]), ([1], [2]),
            ([2], [1]), ([2], [1]),
            ([1], [2]), ([2], [1]),
            "different broken genes", "restored growth", GREEN, 0.68,
        )
        # Show parent chromosome pairs immediately so no empty frame during hop
        self.add(badge, head, key, top1)

        self.at("for recessive mutants")
        hop_badge(self, badge, 2, run_time=0.6)

        # CASE 1: Different broken genes (A broken vs B broken) -> restored growth
        self.at("cross them")
        self.play(Create(bot1[0]), FadeIn(bot1[1]), FadeIn(bot1[2]), run_time=0.7)

        self.at("different broken genes")
        self.play(FadeIn(bot1[3]), run_time=0.45)

        self.at("restore growth")
        self.play(
            prog1.animate.set_value(1.0),
            LaggedStart(*[c.animate.set_opacity(0.95) for c in col1], lag_ratio=0.05),
            run_time=1.3,
        )
        self.play(FadeIn(bot1[5]), run_time=0.45)

        # CASE 2: Same-gene defects (both broken at A) -> stunted
        # Transition right after "a working copy" so Case 2 is on screen ~4 s before scene ends
        self.at("copy")
        top2, bot2, prog2, col2 = build_case(
            ([1], [2]), ([1], [2]),
            ([1], [2]), ([1], [2]),
            ([1], [2]), ([1], [2]),
            "same gene broken", "stunted", AMBER, 0.28,
        )
        self.play(FadeOut(top1), FadeOut(bot1), run_time=0.45)
        self.play(FadeIn(top2), Create(bot2[0]), FadeIn(bot2[1]), FadeIn(bot2[2]), FadeIn(bot2[3]), run_time=0.55)

        self.at("leave offspring")
        self.play(
            prog2.animate.set_value(1.0),
            LaggedStart(*[c.animate.set_opacity(0.95) for c in col2], lag_ratio=0.10),
            run_time=0.70,
        )

        self.at("stunted")
        self.play(FadeIn(bot2[5]), run_time=0.28)
        self.finish()


# ------------------------------------------------------------------ Shared table builder for S07/S08/S09
def build_complementation_table(revealed=3):
    """Three-row results table with same-time colony-size symbols (schematic)."""
    rows_data = [
        ("1 × 2", 0.16, "stunted", AMBER),
        ("1 × 3", 0.36, "normal", TEXT),
        ("2 × 3", 0.36, "normal", TEXT),
    ]
    row_mobs = VGroup()
    ys = [0.95, -0.15, -1.25]
    for i, (pair_txt, rad, out_txt, col) in enumerate(rows_data):
        bg = RoundedRectangle(width=6.6, height=0.90, corner_radius=0.14,
                              stroke_color=SLATE, stroke_width=2.2,
                              fill_color="#161B24", fill_opacity=0.92).move_to([0.2, ys[i], 0])
        pair_lbl = T(pair_txt, size=32, color=TEXT, weight=BOLD).move_to([-1.8, ys[i], 0])
        arr = T("→", size=30, color=SLATE).move_to([-0.55, ys[i], 0])
        dot = make_colony_dot(radius=rad, center=[0.45, ys[i], 0])
        out_lbl = T(out_txt, size=28, color=col).move_to([2.05, ys[i], 0])
        r = VGroup(bg, pair_lbl, arr, dot, out_lbl)
        if i >= revealed:
            r.set_opacity(0)
        row_mobs.add(r)
    return row_mobs


# ------------------------------------------------------------------ S07: COLLEGE PREDICT
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        head = make_heading("Crosses (schematic)", y=3.12, x=0.55, size=30)
        rows = build_complementation_table(revealed=0)
        # Brief mutant-dish trio shown during setup sentence, then cleared as table builds
        mini_muts = VGroup(*[
            VGroup(make_dish(radius=0.52, center=[x, 0.15, 0], stroke_width=2.6),
                   make_colony_dot(radius=0.12, center=[x, 0.15, 0]),
                   T(f"mutant {i+1}", size=24, color=TEXT).move_to([x, -0.72, 0]))
            for i, x in enumerate([-2.6, 0.2, 3.0])
        ])
        self.add(badge, head, mini_muts)

        self.at("crossing mutant 1 with 2")
        self.play(FadeOut(mini_muts, run_time=0.3), rows[0].animate.set_opacity(1.0), run_time=0.55)
        self.at("stunted offspring")
        self.play(rows[0][3].animate.scale(1.18), rate_func=there_and_back, run_time=0.4)

        self.at("crossing mutant 3 with either")
        self.play(rows[1].animate.set_opacity(1.0), run_time=0.55)
        self.at("normal growth")
        self.play(rows[2].animate.set_opacity(1.0), run_time=0.55)

        self.at("how many genes")
        q = question_card("How many genes explain these results?", y=-2.85, color=GOLD, size=30)
        self.play(FadeIn(q, shift=UP * 0.15), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S08: PAUSE
class S08Pause(PredictPause):
    QUESTION = "How many genes explain these results?"
    CARD = {"y": -2.85, "size": 30}
    RING_AT = (5.8, -2.85, 0)
    SECONDS = 4.5

    def backdrop(self):
        return VGroup(
            level_badge(2),
            make_heading("Crosses (schematic)", y=3.12, x=0.55, size=30),
            build_complementation_table(revealed=3),
        )


# ------------------------------------------------------------------ S09: COLLEGE ANSWER
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        head = make_heading("Crosses (schematic)", y=3.12, x=0.55, size=30)
        rows = build_complementation_table(revealed=3)
        q = question_card("How many genes explain these results?", y=-2.85, color=GOLD, size=30)
        self.add(badge, head, rows, q)

        self.at("most likely two")
        ans = T("Most likely 2 genes", size=30, color=GOLD, weight=BOLD).move_to([0.2, -2.80, 0])
        self.play(swap(q, ans, run_time=0.55))

        # Mutants 1 & 2 share a gene (CORAL outline = gene A)
        self.at("mutants 1 and 2")
        grp_a = SurroundingRectangle(rows[0], color=CORAL, stroke_width=3.8, buff=0.09, corner_radius=0.16)
        lbl_a = T("gene A", size=26, color=CORAL, weight=BOLD).next_to(grp_a, RIGHT, buff=0.22)
        self.play(Create(grp_a), FadeIn(lbl_a), run_time=0.6)

        self.at("share a gene")
        self.play(grp_a.animate.set_stroke(width=5.2), rate_func=there_and_back, run_time=0.45)

        # Mutant 3 restores growth with both -> PURPLE outline around mutant 3 ONLY (gene B)
        self.at("mutant 3")
        three_top = rows[1][1][-1]
        three_bot = rows[2][1][-1]
        grp_b = SurroundingRectangle(VGroup(three_top, three_bot), color=PURPLE, stroke_width=3.6, buff=0.10, corner_radius=0.12)
        grp_b.layout_ok = True
        lbl_b = T("gene B", size=26, color=PURPLE, weight=BOLD).move_to([-4.35, -0.70, 0])
        b_link = Line(lbl_b.get_right() + RIGHT * 0.12, [grp_b.get_left()[0], lbl_b.get_y(), 0],
                      color=PURPLE, stroke_width=2.8)
        b_link.layout_ok = True
        self.play(Create(grp_b), Create(b_link), FadeIn(lbl_b), run_time=0.6)

        self.at("second gene")
        self.play(grp_b.animate.set_stroke(width=5.2), rate_func=there_and_back, run_time=0.45)

        # On "complementation", collapse table into two outlined groups: 3 mutants -> 2 genes
        self.at("complementation")
        circ_a = RoundedRectangle(width=3.0, height=1.55, corner_radius=0.24,
                                  stroke_color=CORAL, stroke_width=3.8, fill_color=CORAL, fill_opacity=0.12).move_to([-2.0, 0.0, 0])
        txt_a = VGroup(T("gene A", size=26, color=CORAL, weight=BOLD),
                       T("mutants 1, 2", size=26, color=TEXT)).arrange(DOWN, buff=0.16).move_to(circ_a)
        circ_b = RoundedRectangle(width=3.0, height=1.55, corner_radius=0.24,
                                  stroke_color=PURPLE, stroke_width=3.8, fill_color=PURPLE, fill_opacity=0.12).move_to([2.4, 0.0, 0])
        txt_b = VGroup(T("gene B", size=26, color=PURPLE, weight=BOLD),
                       T("mutant 3", size=26, color=TEXT)).arrange(DOWN, buff=0.16).move_to(circ_b)
        comp_lbl = T("complementation: 3 mutants → 2 genes", size=28, color=TEXT, weight=BOLD).move_to([0.2, -1.75, 0])

        self.play(
            FadeOut(rows), FadeOut(grp_a), FadeOut(lbl_a), FadeOut(grp_b), FadeOut(b_link), FadeOut(lbl_b), FadeOut(ans),
            FadeIn(circ_a), FadeIn(txt_a), FadeIn(circ_b), FadeIn(txt_b), FadeIn(comp_lbl),
            run_time=0.75,
        )
        self.finish()


# ------------------------------------------------------------------ S10: GRAD CONTROLS
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        head = make_heading("Narrowing the region (schematic)", y=3.12, x=0.55, size=28)

        # Parent mutant SLATE strip shown immediately so no empty frame during hop
        n_blocks = 12
        mut_marks = [1, 3, 5, 6, 8, 10]
        p_mut = make_chrom_strip(length=8.6, height=0.40, n_blocks=n_blocks,
                                 center=[0.4, 1.35, 0], color=SLATE, marks=mut_marks)
        p_mut_lbl = T("mutant", size=22, color=TEXT).next_to(p_mut, LEFT, buff=0.22)
        extra_lbl = T("extra mutations", size=24, color=AMBER).next_to(p_mut, UP, buff=0.16)
        self.add(badge, head, p_mut, p_mut_lbl)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("extra mutations")
        self.play(FadeIn(extra_lbl), run_time=0.45)

        # Pair with clean healthy SLATE strip (distinct slate tint, NOT TEAL)
        self.at("crossing with healthy lines")
        p_hlth = make_chrom_strip(length=8.6, height=0.40, n_blocks=n_blocks,
                                  center=[0.4, 0.55, 0], color=HEALTHY_SLATE, corner=0.12)
        p_hlth_lbl = T("healthy", size=22, color=TEXT).next_to(p_hlth, LEFT, buff=0.22)
        self.play(FadeIn(p_hlth), FadeIn(p_hlth_lbl), run_time=0.6)

        # Five patchwork descendant strips below, all sharing candidate interval [5..6]
        self.at("shuffles dna")
        desc_lbl = T("stunted descendants", size=22, color=TEXT).move_to([-2.0, -0.08, 0])
        desc_strips = VGroup()
        extra_mark_mobs = VGroup()
        ys = [-0.62, -1.14, -1.66, -2.18, -2.70]
        for i, y in enumerate(ys):
            if i == 0:
                m_set = {1, 3, 5, 6}
                mut_segs = [(0, 7)]
            elif i == 1:
                m_set = {5, 6, 8, 10}
                mut_segs = [(4, 12)]
            elif i == 2:
                m_set = {3, 5, 6}
                mut_segs = [(2, 8)]
            elif i == 3:
                m_set = {5, 6, 8}
                mut_segs = [(4, 9)]
            else:
                m_set = {1, 5, 6}
                mut_segs = [(0, 2), (4, 8)]

            row = make_chrom_strip(length=8.6, height=0.32, n_blocks=n_blocks,
                                   center=[0.4, y, 0], color=HEALTHY_SLATE, marks=sorted(m_set))
            bw = row.block_w
            for a, b in mut_segs:
                seg = RoundedRectangle(width=(b - a) * bw, height=0.32, corner_radius=0.05,
                                       stroke_color=SLATE, stroke_width=2.0,
                                       fill_color=SLATE, fill_opacity=0.45)
                seg.move_to([row.x0 + (a + b) / 2 * bw, y, 0])
                seg.set_z_index(-1)
                row.add(seg)
            # Track non-shared extra marks (not 5 or 6)
            for mk_idx, mk in zip(sorted(m_set), row.marks):
                if mk_idx not in (5, 6):
                    extra_mark_mobs.add(mk)
            desc_strips.add(row)

        self.play(FadeIn(desc_lbl),
                  LaggedStart(*[FadeIn(ds, shift=RIGHT * 0.15) for ds in desc_strips], lag_ratio=0.14),
                  run_time=1.0)

        # On "lose most extras", scan comparison across strips so extra marks visibly dim slightly
        self.at("lose most extras")
        bw = p_mut.block_w
        scan_box = Rectangle(width=2.0 * bw + 0.14, height=2.66,
                             stroke_color=SLATE, stroke_width=2.6,
                             fill_color=SLATE, fill_opacity=0.10).move_to([p_mut.x0 + 1.5 * bw, -1.66, 0])
        scan_box.layout_ok = True
        self.play(FadeIn(scan_box), run_time=0.35)
        self.play(
            scan_box.animate.move_to([p_mut.x0 + 9.5 * bw, -1.66, 0]),
            LaggedStart(*[m.animate.set_opacity(0.45) for m in extra_mark_mobs], lag_ratio=0.08),
            run_time=2.0,
            rate_func=linear,
        )

        self.at("narrows the candidates")
        band_x = p_mut.x0 + 6.0 * bw
        band = Rectangle(width=2.0 * bw + 0.14, height=2.66,
                         stroke_color=TEAL, stroke_width=3.2,
                         fill_color=TEAL, fill_opacity=0.13).move_to([band_x, -1.66, 0])
        band.layout_ok = True
        cand_lbl = T("candidate region", size=24, color=TEAL, weight=BOLD).move_to([band_x, -3.26, 0])
        self.play(ReplacementTransform(scan_box, band), FadeIn(cand_lbl), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ S10b: GRAD RESCUE
class S10bGradRescue(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        head = make_heading("Rescue test (schematic)", y=3.12, x=0.55, size=28)
        self.add(badge, head)

        # Matched mutant colonies side by side under hourglass
        left_c = np.array([-2.8, -0.35, 0.0])
        right_c = np.array([2.8, -0.35, 0.0])
        hg = make_hourglass(height=0.80, center=[0.0, 0.65, 0], label_text="same growth time")
        prog = ValueTracker(0.0)
        attach_hourglass_updater(hg, prog)

        left_col = grow_colony_cells(left_c, 0.34, n_cells=6, seed=3)
        left_lbl = T("untreated mutant", size=24, color=TEXT).move_to([-2.8, -1.65, 0])
        right_col_init = grow_colony_cells(right_c, 0.34, n_cells=6, seed=5)
        right_lbl = T("candidate added", size=24, color=TEAL).move_to([2.8, -1.65, 0])

        self.play(FadeIn(hg), FadeIn(left_col), FadeIn(right_col_init), FadeIn(left_lbl), run_time=0.55)

        # On "add a working candidate gene", TEAL chip enters right mutant cell
        self.at("add a working candidate gene")
        teal_copy = RoundedRectangle(width=0.62, height=0.28, corner_radius=0.07,
                                     stroke_color=TEAL, stroke_width=2.0,
                                     fill_color=TEAL, fill_opacity=0.95).move_to([2.8, 1.35, 0])
        self.play(FadeIn(teal_copy), run_time=0.35)
        self.play(teal_copy.animate.move_to(right_c), run_time=0.55)
        self.play(FadeOut(teal_copy), FadeIn(right_lbl), run_time=0.3)

        # On "a rescue", right colony grows cell-by-cell to normal size with GREEN outline
        self.at("a rescue")
        right_col_big = grow_colony_cells(right_c, 0.88, n_cells=21, seed=5)
        right_col_big.set_opacity(0.0)
        self.play(
            prog.animate.set_value(1.0),
            FadeOut(right_col_init, run_time=0.3),
            LaggedStart(*[c.animate.set_opacity(0.95) for c in right_col_big], lag_ratio=0.04),
            run_time=1.4,
        )
        green_ring = Circle(radius=1.08, stroke_color=GREEN, stroke_width=4.0).move_to(right_c)
        rescue_lbl = T("rescue", size=28, color=GREEN, weight=BOLD).next_to(green_ring, UP, buff=0.14)
        self.play(Create(green_ring), FadeIn(rescue_lbl), run_time=0.5)

        # On "no rescue", second trial replaces it: right stays small with RED outline
        self.at("no rescue")
        prog2 = ValueTracker(0.0)
        hg2 = make_hourglass(height=0.80, center=[0.0, 0.65, 0], label_text="same growth time")
        attach_hourglass_updater(hg2, prog2)
        right_col_sm = grow_colony_cells(right_c, 0.34, n_cells=6, seed=13)
        red_ring = Circle(radius=0.66, stroke_color=RED, stroke_width=4.0).move_to(right_c)
        no_rescue_lbl = T("no rescue", size=28, color=RED, weight=BOLD).next_to(red_ring, UP, buff=0.14)
        self.play(
            FadeOut(hg), FadeOut(right_col_big), FadeOut(green_ring), FadeOut(rescue_lbl),
            FadeIn(hg2), FadeIn(right_col_sm),
            run_time=0.45,
        )
        self.play(prog2.animate.set_value(1.0), Create(red_ring), FadeIn(no_rescue_lbl), run_time=0.75)

        self.at("another gene")
        c1 = chip("another gene?", color=RED, size=24, pad=0.16).move_to([1.65, -2.55, 0])
        self.play(FadeIn(c1, shift=UP * 0.1), run_time=0.45)

        self.at("copy that failed")
        c2 = chip("copy failed?", color=RED, size=24, pad=0.16).move_to([4.15, -2.55, 0])
        self.play(FadeIn(c2, shift=UP * 0.1), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S11: GRAD LIMITS
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        head = make_heading("What a screen can miss (schematic)", y=3.12, x=0.55, size=28)

        dish_c = np.array([-3.2, -0.35, 0.0])
        dish = make_dish(radius=1.78, center=dish_c)
        # Position 7 normal colonies above the cutoff line and 2 small colonies below it
        pts = [
            np.array([-3.95, 0.45, 0.0]),
            np.array([-3.20, 0.45, 0.0]),
            np.array([-2.45, 0.45, 0.0]),
            np.array([-4.25, -0.22, 0.0]),
            np.array([-3.55, -0.22, 0.0]),
            np.array([-2.85, -0.22, 0.0]),
            np.array([-2.15, -0.22, 0.0]),
            np.array([-3.65, -1.25, 0.0]),
            np.array([-2.75, -1.25, 0.0]),
        ]
        final_sizes = [0.22, 0.23, 0.22, 0.23, 0.22, 0.24, 0.22, 0.10, 0.095]
        prog = ValueTracker(0.25)
        colonies = VGroup()
        for pt, fs in zip(pts, final_sizes):
            c = Circle(radius=0.05, stroke_color="#C8C4B8", stroke_width=1.4,
                       fill_color=COLONY, fill_opacity=0.95).move_to(pt)

            def _grow(mob, p=pt, r_max=fs * 0.85):
                r = max(0.03, r_max * prog.get_value())
                mob.become(Circle(radius=r, stroke_color="#C8C4B8", stroke_width=1.4,
                                  fill_color=COLONY, fill_opacity=0.95).move_to(p))
            c.add_updater(_grow)
            colonies.add(c)

        cut_line = DashedLine([-5.25, -0.78, 0], [-1.15, -0.78, 0],
                              color=CUTOFF, stroke_width=2.8, dash_length=0.16)
        cut_lbl = T("keep smaller colonies", size=22, color=TEXT).move_to([-3.2, -2.55, 0])
        self.add(badge, head, dish, colonies, cut_line, cut_lbl)
        self.play(prog.animate.set_value(1.0), run_time=3.2, rate_func=linear)

        self.at("never proves")
        missed_chip = chip("gene missed", color=AMBER, size=28, pad=0.18).move_to([2.6, 1.95, 0])
        self.play(FadeIn(missed_chip, shift=DOWN * 0.12), run_time=0.55)
        self.play(Indicate(missed_chip, color=AMBER, scale_factor=1.08), run_time=0.55)

        # Panel on right hosts one limit close-up at a time (fades in with first cell, never empty)
        panel = RoundedRectangle(width=5.4, height=3.2, corner_radius=0.22,
                                 stroke_color=SLATE, stroke_width=2.6,
                                 fill_color="#141923", fill_opacity=0.92).move_to([2.6, -0.35, 0])

        # (1) Essential gene: single cell crumples dead -> empty spot
        self.at("kill cells before scoring")
        d_cell = Circle(radius=0.68, stroke_color=SLATE, stroke_width=3.0,
                        fill_color="#4B5563", fill_opacity=0.85).move_to([2.6, -0.15, 0])
        d_lbl = T("cell dies", size=26, color=AMBER, weight=BOLD).move_to([2.6, -1.45, 0])
        self.play(FadeIn(panel), FadeIn(d_cell), run_time=0.4)
        self.play(d_cell.animate.scale(0.32).set_opacity(0.25), FadeIn(d_lbl), run_time=0.85)
        x_mark = VGroup(
            Line([2.35, 0.10, 0], [2.85, -0.40, 0], color=RED, stroke_width=3.5),
            Line([2.85, 0.10, 0], [2.35, -0.40, 0], color=RED, stroke_width=3.5),
        )
        self.play(Create(x_mark), run_time=0.35)

        # (2) Backup gene at a DIFFERENT locus on a separate chromosome stretch masks AMBER loss
        self.at("backup genes")
        s1 = make_chrom_strip(length=2.2, height=0.26, n_blocks=4, center=[1.35, 0.45, 0], marks=[0])
        s1_lbl = T("broken gene", size=22, color=AMBER).next_to(s1, UP, buff=0.14).align_to(s1, LEFT)
        s2 = make_chrom_strip(length=2.6, height=0.26, n_blocks=5, center=[1.95, -0.35, 0], working=[3])
        b_lbl = T("backup gene", size=22, color=TEAL).next_to(s2, DOWN, buff=0.14).align_to(s2, RIGHT)
        b_col = make_colony_dot(radius=0.58, center=[4.35, 0.08, 0])
        b_cap = T("normal colony", size=22, color=TEXT).move_to([3.55, -1.45, 0])
        g2 = VGroup(s1, s1_lbl, s2, b_lbl, b_col, b_cap)
        self.play(FadeOut(d_cell), FadeOut(d_lbl), FadeOut(x_mark), FadeIn(g2), run_time=0.55)

        # (3) Mild defect sits just above cutoff -> missed
        self.at("slip past your cutoff")
        m_cut = DashedLine([0.4, -0.58, 0], [4.8, -0.58, 0],
                           color=CUTOFF, stroke_width=2.8, dash_length=0.14)
        ref_dot = make_colony_dot(radius=0.58, center=[1.6, 0.35, 0])
        mild_dot = make_colony_dot(radius=0.40, center=[3.6, -0.02, 0])
        m_lbl = T("missed", size=26, color=AMBER, weight=BOLD).move_to([3.6, -1.15, 0])
        g3 = VGroup(m_cut, ref_dot, mild_dot, m_lbl)
        self.play(FadeOut(g2), FadeIn(g3), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S12: GRAD ENABLED
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        dish = VGroup(make_dish(radius=0.95, center=[-4.5, -0.35, 0]),
                      make_colony_dot(radius=0.19, center=[-4.5, -0.35, 0]))
        self.add(badge, dish)

        # 1. Cell-cycle control: circular SLATE ring with arrow and checkpoint tick
        self.at("cell cycle control")
        ring = Arc(radius=0.72, start_angle=0.25, angle=5.55, color=SLATE, stroke_width=4.0)
        tip = Triangle(color=SLATE, fill_color=SLATE, fill_opacity=1.0, stroke_width=0).scale(0.11).rotate(0.45).move_to(ring.point_from_proportion(1.0))
        tick = Line([0.54, 0.0, 0], [0.90, 0.0, 0], color=TEAL, stroke_width=4.5)
        cyc_icon = VGroup(ring, tip, tick).move_to([-1.6, -0.20, 0])
        cyc_lbl = T("cell-cycle\ncontrol", size=24, color=TEXT, line_spacing=0.85).next_to(cyc_icon, DOWN, buff=0.24)
        self.play(FadeIn(cyc_icon, scale=0.85), FadeIn(cyc_lbl), run_time=0.55)

        # 2. Programmed cell death: tidy membrane-wrapped pieces
        self.at("programmed cell death")
        pieces = VGroup(
            Circle(radius=0.26, stroke_color=SLATE, stroke_width=2.6, fill_color=SLATE, fill_opacity=0.25).move_to([-0.24, 0.22, 0]),
            Circle(radius=0.20, stroke_color=SLATE, stroke_width=2.6, fill_color=SLATE, fill_opacity=0.25).move_to([0.28, 0.16, 0]),
            Circle(radius=0.22, stroke_color=SLATE, stroke_width=2.6, fill_color=SLATE, fill_opacity=0.25).move_to([-0.08, -0.26, 0]),
            Circle(radius=0.14, stroke_color=SLATE, stroke_width=2.4, fill_color=SLATE, fill_opacity=0.25).move_to([0.32, -0.22, 0]),
        ).move_to([1.5, -0.20, 0])
        pcd_lbl = T("programmed\ncell death", size=24, color=TEXT, line_spacing=0.85).next_to(pieces, DOWN, buff=0.24)
        self.play(FadeIn(pieces, scale=0.85), FadeIn(pcd_lbl), run_time=0.55)

        # 3. Circadian clocks: unnumbered clock face with tiny sun and moon marks
        self.at("circadian clocks")
        face = Circle(radius=0.72, stroke_color=SLATE, stroke_width=3.6, fill_color="#141923", fill_opacity=0.92)
        h_hand = Line([0, 0, 0], [0.0, 0.42, 0], color=TEXT, stroke_width=3.4)
        m_hand = Line([0, 0, 0], [0.34, 0.0, 0], color=TEXT, stroke_width=2.8)
        sun = Circle(radius=0.12, color=AMBER, fill_color=AMBER, fill_opacity=0.95, stroke_width=0).move_to([0.0, 0.50, 0])
        moon = Arc(radius=0.11, start_angle=0.8, angle=4.2, color=TEAL, stroke_width=3.0).move_to([0.0, -0.50, 0])
        clk_icon = VGroup(face, h_hand, m_hand, sun, moon).move_to([4.5, -0.20, 0])
        clk_lbl = T("circadian\nclocks", size=24, color=TEXT, line_spacing=0.85).next_to(clk_icon, DOWN, buff=0.24)
        self.play(FadeIn(clk_icon, scale=0.85), FadeIn(clk_lbl), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S13: CLOSE
class S13Close(SpokenScene):
    def construct(self):
        rungs = [dict(level=lv) for lv in LEVELS]
        lad = HopLadder(rungs, here=3, x=-5.6, y_bottom=-2.45, spacing=1.42,
                        text_w=5.0, hex_h=0.66, level_size=22, title_size=24)

        # Small dish + dashed arrow + highlighted candidate region on SLATE chromosome strip at right
        dish = make_dish(radius=1.08, center=[3.8, 0.95, 0], stroke_width=3.0)
        pts, fs = make_colony_dish_positions([3.8, 0.95, 0], dish_r=0.90, seed=17)
        cols = VGroup(*[make_colony_dot(radius=r * 0.52, center=p) for p, r in zip(pts, fs)])
        strip = make_chrom_strip(length=4.0, height=0.38, n_blocks=9, center=[3.8, -1.65, 0], marks=[4, 5])
        band = Rectangle(width=2 * strip.block_w + 0.12, height=0.62, stroke_color=TEAL, stroke_width=3.0,
                         fill_color=TEAL, fill_opacity=0.18).move_to([strip.x0 + 5.0 * strip.block_w, -1.65, 0])
        cand_lbl = T("candidate region", size=24, color=TEAL, weight=BOLD).next_to(strip, DOWN, buff=0.18)
        arr = DashedLine([3.8, -0.22, 0], [3.8, -1.24, 0], color=TEAL, stroke_width=3.2, dash_length=0.14)
        tip = Triangle(color=TEAL, fill_color=TEAL, fill_opacity=1.0, stroke_width=0).scale(0.10).rotate(PI).move_to([3.8, -1.25, 0])
        right_g = VGroup(dish, cols, strip, band, cand_lbl, arr, tip)

        self.add(lad, right_g)

        self.at("forward")
        self.play(FadeIn(lad.fill(0, "Change genes, look for effects")), run_time=0.45)

        self.at("screens")
        self.play(FadeIn(lad.fill(1, "Mutate, breed, pick mutants")), run_time=0.45)

        self.at("from")
        self.play(FadeIn(lad.fill(2, "Cross mutants to group genes")), run_time=0.45)

        self.at("changed")
        self.play(FadeIn(lad.fill(3, "Test candidates, know the limits")), run_time=0.45)

        self.at("trace it back")
        self.play(Indicate(band, color=TEAL, scale_factor=1.08), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S14: END CARD
class S14End(EndCard):
    LINE = "Forward genetic screens start from a changed trait and trace it back to genes."
