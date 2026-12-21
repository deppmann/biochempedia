# ==============================================================================
# Transgenic Animals, From Added Genes to Their Effects  (method-transgenic-animals-ladder)
#
# COLOUR MAP (one colour per concept for the whole film)
#   TEAL   (#3FB8C0)  added gene / transgene DNA sequence
#   ORANGE (#F08A3C)  control DNA region ("controls gene use", attached to TEAL from s03 on)
#   GREY   (#8B93A1)  inherited / host chromosome bars, native DNA, nontransgenic control
#   GREEN  (#83C167)  reporter output protein (s05 neuroscientist only — never DNA)
#   GOLD   (#D4A843)  level ladder highlight, level name, question card, comparison brackets
#   BLUE   (#58C4DD)  preexisting host gene disrupted by insertion (s10/s11), shared conditions
#   RED    (#FC6255)  disabled native gene X-marks (s11)
#   TEXT   (#E8EAF0)  cell outlines, nuclei, tissue fields, cell dots, primary labels, rails
#
# ONE WORLD Picture carried from scene to scene:
#   A schematic mouse egg (circle with nucleus and GRAY inherited chromosome bars) dividing
#   into early cells and tissue fields, with the TEAL (+ ORANGE) added gene moving through it.
#
# WHAT CHANGES in each spoken scene (and what it is computed from):
#   s00_hook          Egg pulls back and divides 1 -> 2 -> 4 cells carrying copied chromosomes;
#                     TEAL added gene approaches beside "?".
#   s02_g7_analogy    Egg transforms to cookbook with TEAL recipe page, duplicates to 2 books,
#                     returns as egg with embedded TEAL segment, divides into 4 daughter cells.
#   s03_hs_injection  Badge hops to High school; TEAL+ORANGE DNA shows time+cell inset; zoomed
#                     egg reveals 2 parental nuclei; capillary injects DNA which joins 1 chromosome.
#   s04_hs_inherit    Integrated chromosome copies, egg divides to 4 cells, germline branch leads
#                     to egg/sperm joining GRAY gamete -> offspring; 3 offspring eggs sorted by DNA test.
#   s05_hs_uses       Offspring egg at top; 3 schematic objects pop in (tumor cluster, GREEN
#                     reporter cell, bone matrix slice).
#   s06_col_measure   Badge hops to College; egg route splits into 2 matching tracks to tissue
#                     samples; tally marks appear per dot while paired bars grow from dot counts.
#   s07_col_predict   Two group panels build early (6 vs 6) and later (14 vs 9) snapshots with
#                     bars computed directly from dot counts; question card appears.
#   s08_pause         PredictPause holds exact s07 panels and question with countdown ring.
#   s09_col_answer    Marks equal early counts, highlights early->later gain bars, clears to
#                     later transgenic result, shows dividing cell then fading cell insets.
#   s10_grad_controls Badge hops to Graduate; sibling pair with shared conditions icon; zoomed
#                     chromosome shows TEAL+ORANGE splitting BLUE host gene; second pair added.
#   s11_grad_limits   Both pairs show consistent excess (14 vs 9, 13 vs 9), then pair 2 drops to
#                     match (9 vs 9); clears to fresh pair with RED-crossed disabled native gene and "?".
#   s12_grad_unlocked TEAL+ORANGE bar stays; 3 objects pop in (chromosome locus, growing sheet of
#                     cell dots, membrane with solid embedded fuel transporter).
#   s13_close         Corner badge expands to full HopLadder (fills 4 rungs on cues) while egg
#                     transforms into the two tissue fields and count comparison at right.
# ==============================================================================

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_style import hex_mascot
from bp_ladder import HopLadder

ORANGE = "#F08A3C"
LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Add genetic instructions",
    "Pass added DNA to offspring",
    "Compare the resulting traits",
    "Test what caused the change",
]

# Keep badge zone: x in [-6.3, -3.3], y in [1.65, 3.55]
# Keep top-right empty: x > 4.6, y > 2.2

def _rng(seed=7):
    return np.random.default_rng(seed)


# ------------------------------------------------------------------ shared helpers
def make_scope(text="schematic"):
    """High-contrast scope tag in the bottom-right safe zone."""
    t = T(text, size=22, color=TEXT)
    return t.move_to([FRAME_X - 0.22 - t.width / 2, -FRAME_Y + 0.26 + t.height / 2, 0])


def level_badge(level_index=0):
    """Mini hop ladder in top-left corner: TEXT rails/rungs, GOLD active rung, Hex standing on it."""
    x = -6.02
    half = 0.20
    y_bot = 1.90
    sp = 0.34
    ys = [y_bot + i * sp for i in range(4)]

    rails = VGroup(
        Line([x - half, y_bot - 0.14, 0], [x - half, ys[-1] + 0.44, 0], color=TEXT, stroke_width=3.2),
        Line([x + half, y_bot - 0.14, 0], [x + half, ys[-1] + 0.44, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x - half, y, 0], [x + half, y, 0], color=TEXT, stroke_width=3.5)
        for y in ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold = Line([x - half * 0.88, ys[level_index], 0], [x + half * 0.88, ys[level_index], 0],
                color=GOLD, stroke_width=4.5)
    gold.layout_ok = True

    hexm = hex_mascot(0.38)
    hexm.layout_ok = True
    hexm.move_to([x, ys[level_index] + hexm.height / 2 + 0.03, 0])

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.18, (y_bot + ys[-1]) / 2 + 0.12, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold, hexm, label)
    g.x = x
    g.ys = ys
    g.gold = gold
    g.hex = hexm
    g.label = label
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hex hops up one rung in a short arc, gold moves up, and level name swaps."""
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to(old_label.get_left(), aligned_edge=LEFT)
    target_y = badge.ys[new_level]
    target_hex = np.array([badge.x, target_y + badge.hex.height / 2 + 0.03, 0])

    scene.play(
        badge.hex.animate(path_arc=-0.95).move_to(target_hex),
        badge.gold.animate.move_to([badge.x, target_y, 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)
    badge.label = new_label
    badge.level_index = new_level


def dna_bar(width=1.05, height=0.20, with_control=True, control_frac=0.28):
    """TEAL added gene bar, optionally with ORANGE control region attached on the left."""
    if not with_control:
        b = RoundedRectangle(corner_radius=0.05, width=width, height=height,
                             stroke_color=TEAL, stroke_width=2.5,
                             fill_color=TEAL, fill_opacity=0.90)
        return VGroup(b)
    cw = width * control_frac
    tw = width - cw
    ctrl = RoundedRectangle(corner_radius=0.04, width=cw, height=height,
                            stroke_color=ORANGE, stroke_width=2.0,
                            fill_color=ORANGE, fill_opacity=0.95)
    gene = RoundedRectangle(corner_radius=0.04, width=tw, height=height,
                            stroke_color=TEAL, stroke_width=2.0,
                            fill_color=TEAL, fill_opacity=0.95)
    g = VGroup(ctrl, gene).arrange(RIGHT, buff=0.02)
    g.ctrl = ctrl
    g.gene = gene
    return g


def chrom_bar(length=1.1, height=0.18, has_insert=False, with_control=False, insert_pos=0.58,
              color=GREY, angle=0.0):
    """GRAY chromosome bar, optionally with TEAL (or TEAL+ORANGE) segment embedded inside."""
    bar = RoundedRectangle(corner_radius=0.06, width=length, height=height,
                           stroke_color=color, stroke_width=2.2,
                           fill_color=color, fill_opacity=0.72)
    g = VGroup(bar)
    if has_insert:
        seg_w = length * 0.30
        seg = dna_bar(width=seg_w, height=height * 0.94, with_control=with_control)
        # Position inside bar at insert_pos (0..1)
        x_off = (insert_pos - 0.5) * (length - seg_w - 0.14)
        seg.move_to(bar.get_center() + RIGHT * x_off)
        g.add(seg)
        g.insert_seg = seg
    if angle:
        g.rotate(angle)
    g.bar = bar
    return g


def make_egg(radius=1.3, center=ORIGIN, has_transgene=False, with_control=False,
             two_nuclei=False, insert_pos=0.60, chrom_scale=1.0):
    """Schematic fertilized mouse egg with nucleus (or two parental nuclei) and chromosome bars."""
    c = np.array(center, dtype=float)
    outer = Circle(radius=radius, stroke_color=TEXT, stroke_width=3.2,
                   fill_color=TEXT, fill_opacity=0.07).move_to(c)
    g = VGroup(outer)
    g.outer = outer

    if two_nuclei:
        nr = radius * 0.34
        n1 = Circle(radius=nr, stroke_color=TEXT, stroke_width=2.4,
                    fill_color=TEXT, fill_opacity=0.10).move_to(c + LEFT * radius * 0.36 + UP * radius * 0.08)
        n2 = Circle(radius=nr, stroke_color=TEXT, stroke_width=2.4,
                    fill_color=TEXT, fill_opacity=0.10).move_to(c + RIGHT * radius * 0.36 - UP * radius * 0.06)
        c1a = chrom_bar(nr * 1.15 * chrom_scale, nr * 0.24 * chrom_scale, angle=0.30).move_to(n1.get_center() + UP * nr * 0.20)
        c1b = chrom_bar(nr * 1.05 * chrom_scale, nr * 0.24 * chrom_scale, angle=-0.22).move_to(n1.get_center() + DOWN * nr * 0.22)
        c2a = chrom_bar(nr * 1.15 * chrom_scale, nr * 0.24 * chrom_scale,
                        has_insert=has_transgene, with_control=with_control,
                        insert_pos=insert_pos, angle=-0.18).move_to(n2.get_center() + UP * nr * 0.20)
        c2b = chrom_bar(nr * 1.05 * chrom_scale, nr * 0.24 * chrom_scale, angle=0.25).move_to(n2.get_center() + DOWN * nr * 0.22)
        g.add(n1, n2, c1a, c1b, c2a, c2b)
        g.nuclei = VGroup(n1, n2)
        g.target_nucleus = n2
        g.target_chrom = c2a
    else:
        nr = radius * 0.56
        nuc = Circle(radius=nr, stroke_color=TEXT, stroke_width=2.4,
                     fill_color=TEXT, fill_opacity=0.10).move_to(c)
        ca = chrom_bar(nr * 1.25 * chrom_scale, nr * 0.23 * chrom_scale,
                       has_insert=has_transgene, with_control=with_control,
                       insert_pos=insert_pos, angle=0.18).move_to(c + UP * nr * 0.31)
        cb = chrom_bar(nr * 1.18 * chrom_scale, nr * 0.23 * chrom_scale,
                       angle=-0.16).move_to(c + DOWN * nr * 0.31)
        g.add(nuc, ca, cb)
        g.nucleus = nuc
        g.chroms = VGroup(ca, cb)
        g.target_chrom = ca
    return g


def make_cell_cluster(center=ORIGIN, radius=0.66, has_transgene=False, with_control=False,
                      insert_pos=0.60, n_cells=4):
    """Cluster of 2 or 4 early cells, each with its nucleus and copied chromosome bars."""
    c = np.array(center, dtype=float)
    if n_cells == 2:
        offsets = [LEFT * radius * 0.88, RIGHT * radius * 0.88]
    else:
        d = radius * 0.84
        offsets = [np.array([-d, d, 0]), np.array([d, d, 0]),
                   np.array([-d, -d, 0]), np.array([d, -d, 0])]
    cells = VGroup()
    for off in offsets:
        cell = make_egg(radius=radius, center=c + off,
                        has_transgene=has_transgene, with_control=with_control,
                        insert_pos=insert_pos, chrom_scale=0.95)
        cells.add(cell)
    return cells


def sample_dots_in_box(box_center, box_w, box_h, n, seed=7, radius=0.095, color=TEXT):
    """Place n non-overlapping neutral cell dots deterministically inside a tissue field."""
    rng = _rng(seed)
    cx, cy = box_center[0], box_center[1]
    pad = radius * 1.9
    pts = []
    min_d = radius * 2.55
    attempts = 0
    while len(pts) < n and attempts < 4000:
        attempts += 1
        x = rng.uniform(cx - box_w / 2 + pad, cx + box_w / 2 - pad)
        y = rng.uniform(cy - box_h / 2 + pad, cy + box_h / 2 - pad)
        p = np.array([x, y, 0.0])
        if all(np.linalg.norm(p - q) >= min_d for q in pts):
            pts.append(p)
    # Fallback grid if tight
    if len(pts) < n:
        cols = int(np.ceil(np.sqrt(n * box_w / max(box_h, 0.1))))
        rows = int(np.ceil(n / cols))
        pts = []
        for i in range(n):
            r, k = divmod(i, cols)
            x = cx - box_w / 2 + pad + (k + 0.5) * (box_w - 2 * pad) / cols
            y = cy + box_h / 2 - pad - (r + 0.5) * (box_h - 2 * pad) / rows
            pts.append(np.array([x, y, 0.0]))
    dots = VGroup(*[Dot(p, radius=radius, color=color, fill_opacity=0.95) for p in pts])
    return dots


def count_bar(count, max_count=16, max_h=1.45, width=0.58, color=TEAL, base_pos=ORIGIN):
    """Vertical equal-scale bar whose height is strictly proportional to count / max_count."""
    h = max(0.06, max_h * (count / max_count))
    rect = Rectangle(width=width, height=h, stroke_color=color, stroke_width=2.4,
                     fill_color=color, fill_opacity=0.82)
    rect.move_to([base_pos[0], base_pos[1] + h / 2, 0])
    return rect


def tissue_box(center, width=2.2, height=1.55, color=TEXT, stroke_w=2.4):
    return RoundedRectangle(corner_radius=0.14, width=width, height=height,
                            stroke_color=color, stroke_width=stroke_w,
                            fill_color=color, fill_opacity=0.06).move_to(center)


# ------------------------------------------------------------------ S00 Hook
class S00Hook(SpokenScene):
    def construct(self):
        scope = make_scope("schematic")
        self.add(scope)

        # Big schematic mouse egg filling frame height
        egg = make_egg(radius=2.15, center=[0.0, -0.05, 0], has_transgene=False)
        egg_lbl = T("mouse egg", size=34, color=TEXT, weight=BOLD).next_to(egg, UP, buff=0.22)
        self.play(Create(egg), FadeIn(egg_lbl), run_time=0.9)

        # Highlight inherited chromosome bars on "dna instructions"
        self.at("dna instructions")
        self.play(
            egg.chroms.animate.scale(1.12),
            run_time=0.45,
            rate_func=there_and_back,
        )

        # Pull back as it divides into early cell cluster
        self.at("how can scientists")
        egg_small = make_egg(radius=1.18, center=[-3.6, -0.15, 0], has_transgene=False)
        egg_lbl_small = T("mouse egg", size=30, color=TEXT, weight=BOLD).next_to(egg_small, DOWN, buff=0.25)
        arrow = Arrow(
            [-2.22, -0.15, 0], [0.55, -0.15, 0],
            color=TEXT, stroke_width=4, buff=0.0, max_tip_length_to_length_ratio=0.12
        )
        two_cells = make_cell_cluster(center=[2.6, -0.15, 0], radius=0.72, n_cells=2)
        four_cells = make_cell_cluster(center=[2.6, -0.15, 0], radius=0.68, n_cells=4)

        self.play(
            Transform(egg, egg_small),
            Transform(egg_lbl, egg_lbl_small),
            run_time=0.75,
        )
        self.play(
            GrowArrow(arrow),
            ReplacementTransform(egg.copy(), two_cells),
            run_time=0.85,
        )
        self.play(ReplacementTransform(two_cells, four_cells), run_time=0.75)

        # TEAL added gene approaches egg beside ?
        self.at("add a new")
        gene = dna_bar(width=1.30, height=0.24, with_control=False).move_to([-4.6, 2.25, 0])
        gene_lbl = T("added gene", size=30, color=TEAL, weight=BOLD).next_to(gene, UP, buff=0.18)
        qmark = T("?", size=58, color=GOLD, weight=BOLD).move_to([-1.75, 1.35, 0])

        self.play(FadeIn(gene, shift=DOWN * 0.2), FadeIn(gene_lbl), run_time=0.45)
        self.play(
            gene.animate.move_to([-3.6, 1.50, 0]),
            gene_lbl.animate.move_to([-3.6, 1.98, 0]),
            FadeIn(qmark, scale=1.2),
            run_time=0.85,
        )
        self.finish()


# ------------------------------------------------------------------ S01 Title
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Transgenic Animals, From Added Genes to Their Effects"


# ------------------------------------------------------------------ S02 Grade 7 Analogy
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        scope = make_scope("schematic")
        self.add(badge, scope)

        # Carry egg + route + cluster from s00
        egg = make_egg(radius=1.22, center=[-3.6, -0.35, 0], has_transgene=False)
        egg_lbl = T("mouse egg", size=28, color=TEXT, weight=BOLD).next_to(egg, DOWN, buff=0.22)
        arrow = Arrow([-2.22, -0.35, 0], [0.55, -0.35, 0], color=TEXT, stroke_width=4, buff=0.0,
                      max_tip_length_to_length_ratio=0.12)
        cluster = make_cell_cluster(center=[2.6, -0.35, 0], radius=0.68, n_cells=4)
        gene = dna_bar(width=1.20, height=0.22, with_control=False).move_to([-3.6, 1.20, 0])
        added_lbl = T("added gene", size=28, color=TEAL, weight=BOLD).next_to(gene, UP, buff=0.16)
        self.add(egg, egg_lbl, arrow, cluster, gene, added_lbl)

        # Label transgene and place beside inherited DNA
        self.at("called a transgene")
        tg_lbl = T("transgene", size=30, color=TEAL, weight=BOLD).next_to(gene, UP, buff=0.16)
        self.play(
            swap(added_lbl, tg_lbl, run_time=0.6),
            gene.animate.scale(0.85).move_to(egg.get_center() + UP * 0.42),
            run_time=0.75,
        )

        # Transform into cookbook analogy on "recipe"
        self.at("imagine adding")
        self.play(
            FadeOut(arrow), FadeOut(cluster), FadeOut(egg_lbl), FadeOut(tg_lbl),
            FadeOut(gene),
            run_time=0.45,
        )

        def make_book(center, with_recipe=False, label_text=""):
            c = np.array(center, dtype=float)
            cover = RoundedRectangle(corner_radius=0.14, width=2.2, height=2.9,
                                     stroke_color=GREY, stroke_width=3.2,
                                     fill_color=GREY, fill_opacity=0.20).move_to(c)
            spine = Line(c + np.array([-0.82, -1.45, 0]), c + np.array([-0.82, 1.45, 0]),
                         color=GREY, stroke_width=3.0)
            pages = VGroup(*[
                Line(c + np.array([-0.55, y, 0]), c + np.array([0.82, y, 0]),
                     color=TEXT, stroke_width=2.0)
                for y in np.linspace(-0.95, 0.95, 6)
            ])
            g = VGroup(cover, spine, pages)
            if with_recipe:
                rec = Rectangle(width=1.42, height=0.28, stroke_color=TEAL, stroke_width=2.0,
                                fill_color=TEAL, fill_opacity=0.95).move_to(c + np.array([0.14, 0.16, 0]))
                g.add(rec)
                g.recipe = rec
            if label_text:
                lb = T(label_text, size=28, color=TEXT, weight=BOLD).next_to(cover, DOWN, buff=0.22)
                g.add(lb)
            return g

        book1 = make_book([-2.2, -0.25, 0], with_recipe=False, label_text="cookbook")
        book1_no_lbl = make_book([-2.2, -0.25, 0], with_recipe=False, label_text="")
        book1_lbl = T("cookbook", size=28, color=TEXT, weight=BOLD).next_to(book1_no_lbl, DOWN, buff=0.22)
        self.play(ReplacementTransform(egg, book1_no_lbl), FadeIn(book1_lbl), run_time=0.7)

        self.at("recipe")
        recipe_page = Rectangle(width=1.42, height=0.28, stroke_color=TEAL, stroke_width=2.0,
                                fill_color=TEAL, fill_opacity=0.95).move_to([-2.06, 2.05, 0])
        rec_lbl = T("new recipe", size=28, color=TEAL, weight=BOLD).next_to(recipe_page, UP, buff=0.14)
        self.play(FadeIn(recipe_page), FadeIn(rec_lbl), run_time=0.35)
        self.play(
            recipe_page.animate.move_to([-2.06, -0.09, 0]),
            FadeOut(rec_lbl),
            run_time=0.65,
        )
        book1_with = make_book([-2.2, -0.25, 0], with_recipe=True, label_text="")
        self.remove(recipe_page)
        self.play(ReplacementTransform(book1_no_lbl, book1_with), run_time=0.2)

        # Duplicate entire book, both retaining the TEAL recipe page
        self.at("making copies")
        copy_arrow = Arrow([-0.75, -0.25, 0], [0.85, -0.25, 0], color=TEXT, stroke_width=4, buff=0.0)
        book2 = make_book([2.35, -0.25, 0], with_recipe=True, label_text="copy")
        self.play(GrowArrow(copy_arrow), ReplacementTransform(book1_with.copy(), book2), run_time=0.9)

        # Transform back into egg with TEAL embedded in GRAY chromosome
        self.at("if added dna")
        self.play(FadeOut(copy_arrow), FadeOut(book2), FadeOut(book1_lbl), run_time=0.35)
        egg_tg = make_egg(radius=1.55, center=[-3.1, -0.35, 0], has_transgene=True, with_control=False)
        egg_tg_lbl = T("egg with transgene", size=28, color=TEAL, weight=BOLD).next_to(egg_tg, DOWN, buff=0.22)
        self.play(ReplacementTransform(book1_with, egg_tg), FadeIn(egg_tg_lbl), run_time=0.8)

        # Divide into daughter cells carrying copied TEAL segment
        self.at("developing cells")
        arr2 = Arrow([-1.32, -0.35, 0], [0.55, -0.35, 0], color=TEXT, stroke_width=4, buff=0.0,
                     max_tip_length_to_length_ratio=0.12)
        two_tg = make_cell_cluster(center=[2.65, -0.35, 0], radius=0.72, has_transgene=True, n_cells=2)
        four_tg = make_cell_cluster(center=[2.65, -0.35, 0], radius=0.70, has_transgene=True, n_cells=4)
        inh_lbl = T("inherited copy", size=28, color=TEAL, weight=BOLD).next_to(four_tg, DOWN, buff=0.22)
        self.play(GrowArrow(arr2), ReplacementTransform(egg_tg.copy(), two_tg), run_time=0.75)
        self.play(ReplacementTransform(two_tg, four_tg), FadeIn(inh_lbl), run_time=0.75)
        self.finish()


# ------------------------------------------------------------------ S03 High school Injection
class S03HsInjection(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # Starts on Grade 7 so hop is visible
        scope = make_scope("schematic")
        self.add(badge, scope)

        # Carry TEAL DNA bar now showing ORANGE control region
        dna = dna_bar(width=2.65, height=0.44, with_control=True).move_to([-1.2, 0.25, 0])
        ctrl_lbl = T("controls gene use", size=28, color=ORANGE, weight=BOLD).next_to(dna.ctrl, DOWN, buff=0.28)
        gene_lbl = T("added gene", size=28, color=TEAL, weight=BOLD).next_to(dna.gene, UP, buff=0.28)
        self.add(dna)

        # Required hop cue: "control dna helps"
        self.at("control dna helps")
        hop_badge(self, badge, 1, run_time=0.6)
        self.play(FadeIn(ctrl_lbl), FadeIn(gene_lbl), run_time=0.45)

        # Time marker & cell-cluster inset for "when" and "where"
        self.at("when")
        clock_c = np.array([2.95, 1.35, 0])
        clock_ring = Circle(radius=0.38, stroke_color=GOLD, stroke_width=3.2).move_to(clock_c)
        h_hand = Line(clock_c, clock_c + UP * 0.22, color=GOLD, stroke_width=3.0)
        m_hand = Line(clock_c, clock_c + RIGHT * 0.26, color=GOLD, stroke_width=2.5)
        when_lbl = T("when", size=28, color=GOLD, weight=BOLD).next_to(clock_ring, RIGHT, buff=0.22)
        self.play(Create(clock_ring), Create(h_hand), Create(m_hand), FadeIn(when_lbl), run_time=0.45)

        self.at("and where")
        inset_box = RoundedRectangle(corner_radius=0.14, width=2.8, height=1.75,
                                     stroke_color=TEXT, stroke_width=2.2,
                                     fill_color=TEXT, fill_opacity=0.05).move_to([3.3, -0.55, 0])
        dots = VGroup()
        rng = _rng(11)
        for i in range(10):
            ang = i * TAU / 10
            r = 0.26 if i % 2 == 0 else 0.56
            pos = inset_box.get_center() + np.array([r * np.cos(ang) * 1.4, r * np.sin(ang), 0])
            active = i in (1, 2, 6)
            d = Dot(pos, radius=0.14, color=(TEAL if active else GREY), fill_opacity=0.95)
            dots.add(d)
        where_lbl = T("where", size=28, color=TEAL, weight=BOLD).next_to(inset_box, DOWN, buff=0.18)
        self.play(FadeIn(inset_box), FadeIn(dots), FadeIn(where_lbl), run_time=0.55)

        # Remove inset, zoom egg with two separate parental nuclei
        self.at("a fertilized egg")
        self.play(
            FadeOut(clock_ring), FadeOut(h_hand), FadeOut(m_hand), FadeOut(when_lbl),
            FadeOut(inset_box), FadeOut(dots), FadeOut(where_lbl),
            FadeOut(ctrl_lbl), FadeOut(gene_lbl), FadeOut(dna),
            run_time=0.45,
        )
        egg = make_egg(radius=2.28, center=[0.1, -0.35, 0], two_nuclei=True, has_transgene=False)
        self.play(Create(egg), run_time=0.9)

        # Label "nucleus" on one parental nucleus
        self.at("a nucleus")
        n_target = egg.nuclei[0]
        nuc_lbl = T("nucleus", size=28, color=TEXT, weight=BOLD).move_to([-3.2, -0.2, 0])
        nuc_line = Line(nuc_lbl.get_right() + RIGHT * 0.1, n_target.get_left() + LEFT * 0.06,
                        color=TEXT, stroke_width=2.4)
        self.play(FadeIn(nuc_lbl), Create(nuc_line), run_time=0.5)

        # Pronuclear injection: glass capillary enters right nucleus
        self.at("injection")
        tip_in = egg.target_nucleus.get_center() + RIGHT * 0.15 + DOWN * 0.10
        cap_start = tip_in + RIGHT * 4.4 + UP * 1.1
        # Tapered capillary shape
        dir_v = (tip_in - cap_start)
        dir_v = dir_v / np.linalg.norm(dir_v)
        perp = np.array([-dir_v[1], dir_v[0], 0])
        cap = Polygon(
            tip_in + perp * 0.04,
            cap_start + perp * 0.22,
            cap_start - perp * 0.22,
            tip_in - perp * 0.04,
            stroke_color=TEXT, stroke_width=2.4, fill_color=TEXT, fill_opacity=0.22,
        )
        cap.layout_ok = True
        cap_out = cap.copy().shift(-dir_v * 3.2)
        inj_lbl = T("pronuclear injection", size=28, color=TEAL, weight=BOLD).move_to([3.3, -2.55, 0])
        self.play(FadeIn(inj_lbl), TransformFromCopy(cap_out, cap), run_time=1.05)

        # Release prepared TEAL+ORANGE DNA into the nucleus
        injected = dna_bar(width=0.62, height=0.14, with_control=True).move_to(tip_in + LEFT * 0.05)
        self.play(FadeIn(injected, scale=0.6), run_time=0.35)
        self.play(injected.animate.move_to(egg.target_nucleus.get_center() + LEFT * 0.10 + UP * 0.04), run_time=0.6)

        # Capillary withdraws; DNA joins chromosome at arbitrary spot
        self.at("may join")
        self.play(FadeOut(cap), FadeOut(inj_lbl), run_time=0.55)

        target_bar = egg.target_chrom.bar
        join_pos = target_bar.get_center() + RIGHT * 0.12
        join_lbl = T("may join", size=28, color=GOLD, weight=BOLD).move_to([4.35, 1.38, 0])
        join_arrow = Arrow(join_lbl.get_left() + LEFT * 0.12, target_bar.get_right() + RIGHT * 0.12,
                           color=GOLD, stroke_width=2.8, buff=0.0, max_tip_length_to_length_ratio=0.18)
        chrom_lbl = T("chromosome", size=28, color=TEXT, weight=BOLD).move_to([3.95, -0.75, 0])
        chrom_line = Line(chrom_lbl.get_left() + LEFT * 0.10, target_bar.get_right() + RIGHT * 0.10,
                          color=TEXT, stroke_width=2.2)

        self.play(
            injected.animate.rotate(-0.18).move_to(join_pos).scale(0.68),
            FadeIn(join_lbl), GrowArrow(join_arrow),
            FadeIn(chrom_lbl), Create(chrom_line),
            run_time=0.95,
        )

        # Highlight arbitrary spot (never a marked target beforehand)
        self.at("unpredictable spot")
        spot_lbl = T("unpredictable spot", size=26, color=ORANGE, weight=BOLD).move_to([4.35, 1.38, 0])
        new_arrow = Arrow(spot_lbl.get_bottom() + DOWN * 0.10, target_bar.get_right() + RIGHT * 0.12,
                          color=ORANGE, stroke_width=2.8, buff=0.0, max_tip_length_to_length_ratio=0.18)
        self.play(swap(join_lbl, spot_lbl, run_time=0.55), Transform(join_arrow, new_arrow), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S04 High school Inherit
class S04HsInherit(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        scope = make_scope("schematic")
        self.add(badge, scope)

        # Start from integrated chromosome in original egg
        egg = make_egg(radius=1.22, center=[-4.2, -0.25, 0], has_transgene=True, with_control=True)
        egg_lbl = T("egg", size=26, color=TEXT, weight=BOLD).next_to(egg, DOWN, buff=0.18)
        self.add(egg, egg_lbl)

        # Copy chromosome & divide into 2 then 4-cell cluster (smoothly paced)
        self.at("they copy")
        dup_chrom = egg.target_chrom.copy().shift(DOWN * 0.24)
        self.play(FadeIn(dup_chrom), run_time=0.5)
        self.play(dup_chrom.animate.shift(DOWN * 0.14), run_time=0.5)
        self.play(FadeOut(dup_chrom), run_time=0.3)

        arr1 = Arrow([-2.82, -0.25, 0], [-1.72, -0.25, 0], color=TEXT, stroke_width=3.6, buff=0.0,
                     max_tip_length_to_length_ratio=0.18)
        two_c = make_cell_cluster(center=[-0.4, -0.25, 0], radius=0.60, has_transgene=True, with_control=True, n_cells=2)
        cluster = make_cell_cluster(center=[-0.4, -0.25, 0], radius=0.58, has_transgene=True, with_control=True, n_cells=4)
        self.play(GrowArrow(arr1), ReplacementTransform(egg.copy(), two_c), run_time=1.4)
        self.play(ReplacementTransform(two_c, cluster), run_time=1.4)

        # Germline branch to egg or sperm
        self.at("germline")
        branch = Arrow([0.75, 0.22, 0], [2.45, 1.05, 0], color=TEAL, stroke_width=3.6, buff=0.0,
                       max_tip_length_to_length_ratio=0.18)
        gl_lbl = T("germ line", size=26, color=TEAL, weight=BOLD).next_to(branch, UP, buff=0.10)
        gamete_tg = make_egg(radius=0.62, center=[3.3, 1.15, 0], has_transgene=True, with_control=True)
        gamete_lbl = T("egg or sperm", size=26, color=TEXT, weight=BOLD).next_to(gamete_tg, RIGHT, buff=0.16)
        # Keep top-right empty by placing label below
        gamete_lbl.next_to(gamete_tg, UP, buff=0.12)
        self.play(GrowArrow(branch), FadeIn(gl_lbl), run_time=0.6)
        self.play(Create(gamete_tg), FadeIn(gamete_lbl), run_time=0.55)

        # Join with GRAY gamete from other parent -> offspring
        self.at("offspring")
        gamete_wt = make_egg(radius=0.62, center=[3.3, -1.55, 0], has_transgene=False)
        wt_lbl = T("other parent", size=24, color=TEXT).next_to(gamete_wt, DOWN, buff=0.12)
        self.play(Create(gamete_wt), FadeIn(wt_lbl), run_time=0.5)

        offspring = make_egg(radius=0.80, center=[4.95, -0.25, 0], has_transgene=True, with_control=True)
        off_lbl = T("offspring", size=28, color=GOLD, weight=BOLD).next_to(offspring, DOWN, buff=0.18)
        self.play(
            ReplacementTransform(VGroup(gamete_tg.copy(), gamete_wt.copy()), offspring),
            FadeIn(off_lbl),
            run_time=0.85,
        )

        # Sort 3 offspring eggs with flat DNA test results
        self.at("scientists test")
        xs = [-4.0, 0.0, 4.0]
        present_flags = [True, False, False]
        heading = T("DNA test of offspring", size=32, color=TEXT, weight=BOLD).move_to([0.3, 1.55, 0])

        eggs_row = VGroup()
        for x, has_tg in zip(xs, present_flags):
            e = make_egg(radius=0.86, center=[x, -0.05, 0], has_transgene=has_tg, with_control=has_tg)
            strip_box = RoundedRectangle(corner_radius=0.08, width=3.45, height=0.80,
                                         stroke_color=(TEAL if has_tg else GREY), stroke_width=2.6,
                                         fill_color=(TEAL if has_tg else GREY), fill_opacity=0.14).move_to([x, -1.70, 0])
            if has_tg:
                txt = T("transgene present", size=24, color=TEAL, weight=BOLD).move_to(strip_box)
            else:
                txt = T("absent", size=26, color=TEXT, weight=BOLD).move_to(strip_box)
            conn = Line([x, -0.95, 0], [x, -1.28, 0], color=TEXT, stroke_width=2.2)
            eggs_row.add(VGroup(e, conn, strip_box, txt))

        self.play(
            FadeOut(egg), FadeOut(egg_lbl), FadeOut(arr1), FadeOut(cluster),
            FadeOut(branch), FadeOut(gl_lbl), FadeOut(gamete_tg), FadeOut(gamete_lbl),
            FadeOut(gamete_wt), FadeOut(wt_lbl), FadeOut(offspring), FadeOut(off_lbl),
            run_time=0.35,
        )
        self.play(
            FadeIn(heading),
            LaggedStart(*[FadeIn(item[0]) for item in eggs_row], lag_ratio=0.12),
            run_time=0.6,
        )
        self.play(LaggedStart(*[FadeIn(VGroup(item[1], item[2], item[3])) for item in eggs_row], lag_ratio=0.2), run_time=0.95)
        self.finish()


# ------------------------------------------------------------------ S05 High school Uses
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        scope = make_scope("schematic")
        self.add(badge, scope)

        # Keep offspring egg + TEAL+ORANGE transgene centered above
        egg = make_egg(radius=1.02, center=[0.1, 1.35, 0], has_transgene=True, with_control=True)
        egg_lbl = T("transgene", size=28, color=TEAL, weight=BOLD).next_to(egg, RIGHT, buff=0.24)
        self.add(egg, egg_lbl)

        # 1. Cancer biologists: crowded tissue cells
        self.at("cancer biologists")
        c_pos = np.array([-3.9, -1.15, 0])
        tumor_cells = VGroup()
        rng = _rng(21)
        for dx, dy in [(-0.48, 0.25), (0.0, 0.35), (0.45, 0.22), (-0.52, -0.22),
                       (-0.08, -0.08), (0.38, -0.18), (-0.22, -0.48), (0.25, -0.46), (0.08, 0.08)]:
            dot = Circle(radius=0.26, stroke_color=TEXT, stroke_width=2.0,
                         fill_color=GREY, fill_opacity=0.65).move_to(c_pos + np.array([dx, dy, 0]))
            tumor_cells.add(dot)
        c_lbl = T("cancer biologist", size=26, color=TEXT, weight=BOLD).next_to(tumor_cells, DOWN, buff=0.24)
        self.play(FadeIn(tumor_cells, scale=0.8), FadeIn(c_lbl), run_time=0.55)

        # 2. Neuroscientists: cell with bright GREEN visible reporter tag
        self.at("neuroscientists")
        n_pos = np.array([0.1, -1.15, 0])
        ncell = Circle(radius=0.62, stroke_color=TEXT, stroke_width=2.6,
                       fill_color=TEXT, fill_opacity=0.10).move_to(n_pos)
        rep_tag = Circle(radius=0.22, stroke_color=GREEN, stroke_width=2.5,
                         fill_color=GREEN, fill_opacity=0.95).move_to(n_pos + RIGHT * 0.14 + UP * 0.10)
        rep_lbl = T("reporter", size=22, color=GREEN, weight=BOLD).next_to(ncell, UP, buff=0.14)
        n_lbl = T("neuroscientist", size=26, color=TEXT, weight=BOLD).next_to(ncell, DOWN, buff=0.24)
        self.play(FadeIn(ncell), FadeIn(rep_tag, scale=0.7), FadeIn(rep_lbl), FadeIn(n_lbl), run_time=0.55)

        # 3. Physiologists: slice of bone matrix with embedded cells
        self.at("physiologists")
        p_pos = np.array([4.0, -1.15, 0])
        matrix = RoundedRectangle(corner_radius=0.14, width=2.25, height=1.22,
                                  stroke_color=TEXT, stroke_width=2.6,
                                  fill_color=GREY, fill_opacity=0.30).move_to(p_pos)
        stripes = VGroup(*[
            Line(p_pos + np.array([-0.98, y, 0]), p_pos + np.array([0.98, y, 0]),
                 color=TEXT, stroke_width=1.4).set_opacity(0.45)
            for y in [-0.30, 0.0, 0.30]
        ])
        bone_cells = VGroup(*[
            Ellipse(width=0.34, height=0.18, stroke_color=TEXT, stroke_width=1.8,
                    fill_color=TEXT, fill_opacity=0.85).move_to(p_pos + np.array([bx, by, 0]))
            for bx, by in [(-0.55, 0.25), (0.35, 0.18), (-0.12, -0.24), (0.58, -0.28)]
        ])
        p_lbl = T("physiologist", size=26, color=TEXT, weight=BOLD).next_to(matrix, DOWN, buff=0.24)
        self.play(FadeIn(matrix), FadeIn(stripes), FadeIn(bone_cells), FadeIn(p_lbl), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S06 College Measure
class S06ColMeasure(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Starts on High school
        scope = make_scope("schematic")
        self.add(badge, scope)

        # Two matching tracks
        y_top = 0.55
        y_bot = -1.55

        egg_t = make_egg(radius=0.66, center=[-4.2, y_top, 0], has_transgene=True, with_control=True)
        egg_w = make_egg(radius=0.66, center=[-4.2, y_bot, 0], has_transgene=False)
        lbl_t = T("with transgene", size=26, color=TEAL, weight=BOLD).next_to(egg_t, UP, buff=0.14)
        lbl_w = T("without transgene", size=26, color=TEXT, weight=BOLD).next_to(egg_w, UP, buff=0.14)

        self.add(egg_t, egg_w)

        # Required hop cue: "to see what"
        self.at("to see what")
        hop_badge(self, badge, 2, run_time=0.6)
        self.play(FadeIn(lbl_t), FadeIn(lbl_w), run_time=0.4)

        # Route each egg through developing cells to tissue sample field (paced to narration)
        arr_t1 = Arrow([-3.42, y_top, 0], [-2.55, y_top, 0], color=TEAL, stroke_width=3.2, buff=0.0,
                       max_tip_length_to_length_ratio=0.22)
        arr_w1 = Arrow([-3.42, y_bot, 0], [-2.55, y_bot, 0], color=TEXT, stroke_width=3.2, buff=0.0,
                       max_tip_length_to_length_ratio=0.22)
        cells_t = make_cell_cluster(center=[-1.65, y_top, 0], radius=0.34, has_transgene=True, with_control=True)
        cells_w = make_cell_cluster(center=[-1.65, y_bot, 0], radius=0.34, has_transgene=False)
        arr_t2 = Arrow([-0.75, y_top, 0], [0.12, y_top, 0], color=TEAL, stroke_width=3.2, buff=0.0,
                       max_tip_length_to_length_ratio=0.22)
        arr_w2 = Arrow([-0.75, y_bot, 0], [0.12, y_bot, 0], color=TEXT, stroke_width=3.2, buff=0.0,
                       max_tip_length_to_length_ratio=0.22)

        box_t = tissue_box([1.35, y_top, 0], width=2.25, height=1.50, color=TEAL)
        box_w = tissue_box([1.35, y_bot, 0], width=2.25, height=1.50, color=TEXT)
        dots_t = sample_dots_in_box([1.35, y_top, 0], 2.05, 1.30, n=6, seed=12, radius=0.09, color=TEXT)
        dots_w = sample_dots_in_box([1.35, y_bot, 0], 2.05, 1.30, n=6, seed=19, radius=0.09, color=TEXT)
        ts_lbl_t = T("tissue sample", size=24, color=TEXT).next_to(box_t, UP, buff=0.10)
        ts_lbl_w = T("tissue sample", size=24, color=TEXT).next_to(box_w, UP, buff=0.10)

        self.at("compare animals")
        self.play(
            GrowArrow(arr_t1), GrowArrow(arr_w1),
            FadeIn(cells_t), FadeIn(cells_w),
            run_time=1.8,
        )

        self.at("suppose we're testing")
        self.play(
            GrowArrow(arr_t2), GrowArrow(arr_w2),
            Create(box_t), Create(box_w),
            FadeIn(ts_lbl_t), FadeIn(ts_lbl_w),
            run_time=1.3,
        )
        self.play(
            LaggedStart(*[FadeIn(d, scale=0.6) for d in dots_t], lag_ratio=0.30),
            LaggedStart(*[FadeIn(d, scale=0.6) for d in dots_w], lag_ratio=0.30),
            run_time=2.6,
        )

        # Tally marks + equal-scale cell count bars
        self.at("compare cell counts")
        base_x_bar = 3.25
        bar_max_w = 2.6
        max_n = 12
        bar_lbl = T("cell count", size=26, color=TEXT, weight=BOLD).move_to([base_x_bar + 1.25, 1.55, 0])
        self.play(FadeIn(bar_lbl), run_time=0.3)

        # ValueTrackers drive both tally marks and bars
        nt = ValueTracker(0.0)
        nw = ValueTracker(0.0)

        bar_t = always_redraw(lambda: Rectangle(
            width=max(0.05, bar_max_w * (nt.get_value() / max_n)),
            height=0.55, stroke_color=TEAL, stroke_width=2.4,
            fill_color=TEAL, fill_opacity=0.82
        ).move_to([base_x_bar + max(0.05, bar_max_w * (nt.get_value() / max_n)) / 2, y_top, 0]))

        bar_w = always_redraw(lambda: Rectangle(
            width=max(0.05, bar_max_w * (nw.get_value() / max_n)),
            height=0.55, stroke_color=GREY, stroke_width=2.4,
            fill_color=GREY, fill_opacity=0.82
        ).move_to([base_x_bar + max(0.05, bar_max_w * (nw.get_value() / max_n)) / 2, y_bot, 0]))

        self.add(bar_t, bar_w)

        # Tally marks appear beside each dot as counts run up to equal dot counts (6 and 6)
        tallies_t = VGroup(*[
            Line(d.get_center() + RIGHT * 0.13 + DOWN * 0.08,
                 d.get_center() + RIGHT * 0.13 + UP * 0.08,
                 color=TEAL, stroke_width=2.6)
            for d in dots_t
        ])
        tallies_w = VGroup(*[
            Line(d.get_center() + RIGHT * 0.13 + DOWN * 0.08,
                 d.get_center() + RIGHT * 0.13 + UP * 0.08,
                 color=GOLD, stroke_width=2.6)
            for d in dots_w
        ])
        self.play(
            nt.animate.set_value(len(dots_t)),
            nw.animate.set_value(len(dots_w)),
            LaggedStart(*[Create(tk) for tk in tallies_t], lag_ratio=0.11),
            LaggedStart(*[Create(tk) for tk in tallies_w], lag_ratio=0.11),
            run_time=2.0,
            rate_func=linear,
        )
        self.finish()


# ------------------------------------------------------------------ Shared S07/S08/S09 Predict Panels
def build_predict_panels():
    """Exact two-group comparison panels shared by s07, s08_pause, and s09."""
    # Fixed counts computed directly from dots drawn:
    # early: 6 vs 6; later: 14 vs 9
    N_EARLY = 6
    N_LATER_TG = 14
    N_LATER_WT = 9
    MAX_N = 16
    BAR_MAX_H = 0.96

    # Panel bounds: left x in [-5.8, -0.35], right x in [0.35, 5.8], y in [-1.98, 1.87]
    p_left = RoundedRectangle(corner_radius=0.16, width=5.45, height=3.85,
                              stroke_color=TEAL, stroke_width=2.6,
                              fill_color=TEAL, fill_opacity=0.04).move_to([-3.08, -0.05, 0])
    p_right = RoundedRectangle(corner_radius=0.16, width=5.45, height=3.85,
                               stroke_color=GREY, stroke_width=2.6,
                               fill_color=GREY, fill_opacity=0.04).move_to([3.08, -0.05, 0])

    head_l = T("with transgene", size=28, color=TEAL, weight=BOLD).move_to([-3.38, 1.46, 0])
    head_r = T("without transgene", size=28, color=TEXT, weight=BOLD).move_to([3.08, 1.46, 0])

    # Tiny DNA tag in left heading
    tag = dna_bar(width=0.68, height=0.14, with_control=True).next_to(head_l, RIGHT, buff=0.16)

    # Snapshot box centres
    x_le, x_ll = -4.35, -1.80
    x_re, x_rl = 1.80, 4.35
    y_box = -0.06
    y_bar_base = -1.80

    box_le = tissue_box([x_le, y_box, 0], width=2.05, height=1.24, color=TEAL)
    box_ll = tissue_box([x_ll, y_box, 0], width=2.05, height=1.24, color=TEAL)
    box_re = tissue_box([x_re, y_box, 0], width=2.05, height=1.24, color=TEXT)
    box_rl = tissue_box([x_rl, y_box, 0], width=2.05, height=1.24, color=TEXT)

    lbl_le = T("early age", size=22, color=TEXT).next_to(box_le, UP, buff=0.14)
    lbl_ll = T("later age", size=22, color=TEXT).next_to(box_ll, UP, buff=0.14)
    lbl_re = T("early age", size=22, color=TEXT).next_to(box_re, UP, buff=0.14)
    lbl_rl = T("later age", size=22, color=TEXT).next_to(box_rl, UP, buff=0.14)

    dots_le = sample_dots_in_box([x_le, y_box, 0], 1.85, 1.04, n=N_EARLY, seed=31, radius=0.080)
    dots_ll = sample_dots_in_box([x_ll, y_box, 0], 1.85, 1.04, n=N_LATER_TG, seed=37, radius=0.080)
    dots_re = sample_dots_in_box([x_re, y_box, 0], 1.85, 1.04, n=N_EARLY, seed=41, radius=0.080)
    dots_rl = sample_dots_in_box([x_rl, y_box, 0], 1.85, 1.04, n=N_LATER_WT, seed=43, radius=0.080)

    bar_le = count_bar(N_EARLY, MAX_N, BAR_MAX_H, width=0.56, color=TEAL, base_pos=[x_le, y_bar_base, 0])
    bar_ll = count_bar(N_LATER_TG, MAX_N, BAR_MAX_H, width=0.56, color=TEAL, base_pos=[x_ll, y_bar_base, 0])
    bar_re = count_bar(N_EARLY, MAX_N, BAR_MAX_H, width=0.56, color=GREY, base_pos=[x_re, y_bar_base, 0])
    bar_rl = count_bar(N_LATER_WT, MAX_N, BAR_MAX_H, width=0.56, color=GREY, base_pos=[x_rl, y_bar_base, 0])

    base_l = Line([x_le - 0.55, y_bar_base, 0], [x_ll + 0.55, y_bar_base, 0], color=TEXT, stroke_width=2.0)
    base_r = Line([x_re - 0.55, y_bar_base, 0], [x_rl + 0.55, y_bar_base, 0], color=TEXT, stroke_width=2.0)

    res = dict(
        frames=VGroup(p_left, p_right, head_l, head_r, tag),
        early=VGroup(box_le, box_re, lbl_le, lbl_re, dots_le, dots_re, bar_le, bar_re, base_l, base_r),
        later=VGroup(box_ll, box_rl, lbl_ll, lbl_rl, dots_ll, dots_rl, bar_ll, bar_rl),
        box_le=box_le, box_ll=box_ll, box_re=box_re, box_rl=box_rl,
        dots_le=dots_le, dots_ll=dots_ll, dots_re=dots_re, dots_rl=dots_rl,
        bar_le=bar_le, bar_ll=bar_ll, bar_re=bar_re, bar_rl=bar_rl,
        lbl_le=lbl_le, lbl_ll=lbl_ll, lbl_re=lbl_re, lbl_rl=lbl_rl,
        p_left=p_left, p_right=p_right, head_l=head_l, head_r=head_r, tag=tag,
        base_l=base_l, base_r=base_r,
    )
    return res


PREDICT_Q = "Which group gained more cells? What might the gene do?"


# ------------------------------------------------------------------ S07 College Predict
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        scope = make_scope("imagined result · schematic")
        self.add(badge, scope)

        P = build_predict_panels()
        self.play(
            FadeIn(P["frames"]),
            FadeIn(P["box_le"]), FadeIn(P["box_re"]),
            FadeIn(P["lbl_le"]), FadeIn(P["lbl_re"]),
            FadeIn(P["base_l"]), FadeIn(P["base_r"]),
            run_time=0.8,
        )

        # Equal early counts
        self.at("equal cell counts")
        self.play(
            FadeIn(P["dots_le"]), FadeIn(P["dots_re"]),
            FadeIn(P["bar_le"]), FadeIn(P["bar_re"]),
            run_time=1.0,
        )

        # Shared time marker during transition to later age, then removed
        self.at("same later age")
        clock_c = np.array([0.0, 2.48, 0])
        c_ring = Circle(radius=0.34, stroke_color=GOLD, stroke_width=3.0).move_to(clock_c)
        c_h = Line(clock_c, clock_c + UP * 0.20, color=GOLD, stroke_width=2.8)
        c_m = Line(clock_c, clock_c + RIGHT * 0.24, color=GOLD, stroke_width=2.4)
        c_lbl = T("later age", size=24, color=GOLD, weight=BOLD).next_to(c_ring, RIGHT, buff=0.16)
        self.play(Create(c_ring), Create(c_h), Create(c_m), FadeIn(c_lbl), run_time=0.45)
        self.play(
            FadeIn(P["later"]),
            run_time=1.1,
        )
        self.play(FadeOut(c_ring), FadeOut(c_h), FadeOut(c_m), FadeOut(c_lbl), run_time=0.4)

        # Show question card and hold through pause
        self.at("which group")
        qcard = question_card(PREDICT_Q, y=-2.85, color=GOLD, size=29, max_w=9.8)
        qcard.move_to([-0.85, -2.85, 0])
        self.play(FadeIn(qcard), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S08 Pause
class S08Pause(PredictPause):
    QUESTION = PREDICT_Q
    SECONDS = 4.5
    RING_AT = (5.85, -2.50, 0)
    CARD = {"y": -2.85, "size": 29, "max_w": 9.8, "left": -5.75}

    def backdrop(self):
        P = build_predict_panels()
        scope = make_scope("imagined result · schematic")
        return VGroup(P["frames"], P["early"], P["later"], scope)


# ------------------------------------------------------------------ S09 College Answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        scope = make_scope("schematic")
        self.add(badge, scope)

        P = build_predict_panels()
        self.add(P["frames"], P["early"], P["later"])

        # Mark equal early counts with "="
        self.at("equal cell counts")
        eq_lbl = T("=", size=44, color=GOLD, weight=BOLD).move_to([0.0, -1.56, 0])
        eq_line_l = Line(P["bar_le"].get_top() + UP * 0.08, [0.0, -1.56, 0] + LEFT * 0.32,
                         color=GOLD, stroke_width=2.2)
        eq_line_r = Line(P["bar_re"].get_top() + UP * 0.08, [0.0, -1.56, 0] + RIGHT * 0.32,
                         color=GOLD, stroke_width=2.2)
        self.play(FadeIn(eq_lbl), Create(eq_line_l), Create(eq_line_r), run_time=0.6)

        # Highlight early-to-later gain in each group in turn
        self.at("gained more cells")
        gain_l_h = P["bar_ll"].height - P["bar_le"].height
        gain_r_h = P["bar_rl"].height - P["bar_re"].height
        gain_l = Rectangle(width=0.62, height=gain_l_h, stroke_color=GOLD, stroke_width=3.2,
                           fill_color=GOLD, fill_opacity=0.32).move_to(
            [P["bar_ll"].get_x(), P["bar_le"].get_top()[1] + gain_l_h / 2, 0]
        )
        gain_r = Rectangle(width=0.62, height=gain_r_h, stroke_color=GOLD, stroke_width=3.2,
                           fill_color=GOLD, fill_opacity=0.32).move_to(
            [P["bar_rl"].get_x(), P["bar_re"].get_top()[1] + gain_r_h / 2, 0]
        )
        self.play(Create(gain_l), run_time=0.65)
        self.play(Create(gain_r), run_time=0.55)

        # Clear early snapshots & bars, keeping larger later transgenic count as observed result
        self.at("that suggests")
        self.play(
            FadeOut(eq_lbl), FadeOut(eq_line_l), FadeOut(eq_line_r),
            FadeOut(gain_l), FadeOut(gain_r),
            FadeOut(P["box_le"]), FadeOut(P["box_re"]), FadeOut(P["box_rl"]),
            FadeOut(P["lbl_le"]), FadeOut(P["lbl_re"]), FadeOut(P["lbl_rl"]),
            FadeOut(P["dots_le"]), FadeOut(P["dots_re"]), FadeOut(P["dots_rl"]),
            FadeOut(P["bar_le"]), FadeOut(P["bar_re"]), FadeOut(P["bar_rl"]),
            FadeOut(P["base_l"]), FadeOut(P["base_r"]),
            FadeOut(P["p_right"]), FadeOut(P["head_r"]),
            run_time=0.6,
        )
        kept = VGroup(P["p_left"], P["head_l"], P["tag"], P["box_ll"], P["lbl_ll"], P["dots_ll"], P["bar_ll"])
        self.play(kept.animate.shift(RIGHT * 0.25), run_time=0.8)

        # One small inset: first cell dividing, then cell fading
        inset = RoundedRectangle(corner_radius=0.16, width=4.2, height=2.9,
                               stroke_color=TEAL, stroke_width=2.6,
                               fill_color=TEXT, fill_opacity=0.05).move_to([3.3, -0.25, 0])
        self.at("can increase")
        self.play(FadeIn(inset), run_time=0.5)

        self.at("more cells might divide")
        c_one = Circle(radius=0.48, stroke_color=TEXT, stroke_width=3.0,
                       fill_color=TEXT, fill_opacity=0.22).move_to(inset.get_center() + UP * 0.2)
        c_two = VGroup(
            Circle(radius=0.42, stroke_color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.25).move_to(inset.get_center() + LEFT * 0.62 + UP * 0.2),
            Circle(radius=0.42, stroke_color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.25).move_to(inset.get_center() + RIGHT * 0.62 + UP * 0.2),
        )
        div_lbl = T("possible extra division", size=26, color=TEAL, weight=BOLD).next_to(inset, DOWN, buff=0.22)
        self.play(FadeIn(c_one), FadeIn(div_lbl), run_time=0.4)
        self.play(ReplacementTransform(c_one, c_two), run_time=0.7)

        self.at("or fewer might die")
        fade_cell = Circle(radius=0.48, stroke_color=TEXT, stroke_width=3.0,
                           fill_color=TEXT, fill_opacity=0.32).move_to(inset.get_center() + UP * 0.2)
        die_lbl = T("possible reduced cell death", size=26, color=GOLD, weight=BOLD).next_to(inset, DOWN, buff=0.22)
        self.play(
            FadeOut(c_two),
            FadeIn(fade_cell),
            swap(div_lbl, die_lbl, run_time=0.45),
            run_time=0.45,
        )
        self.play(fade_cell.animate.set_opacity(0.22).scale(0.84), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ Shared Helper for S10/S11 Pairs
def make_count_pair(center, title_text, tg_count=14, wt_count=9, max_count=16, bar_h=1.25, show_loc=False, loc_right=False):
    c = np.array(center, dtype=float)
    frame = RoundedRectangle(corner_radius=0.14, width=4.65, height=2.55,
                             stroke_color=TEXT, stroke_width=2.0,
                             fill_color=TEXT, fill_opacity=0.04).move_to(c)
    ttl = T(title_text, size=24, color=GOLD, weight=BOLD).move_to([c[0], c[1] + 0.94, 0])

    # Transgenic bar & label (left)
    xl = c[0] - 1.05
    xr = c[0] + 1.05
    y_base = c[1] - 0.78
    bt = count_bar(tg_count, max_count, bar_h, width=0.68, color=TEAL, base_pos=[xl, y_base, 0])
    bw = count_bar(wt_count, max_count, bar_h, width=0.68, color=GREY, base_pos=[xr, y_base, 0])
    lt = T("TG", size=24, color=TEAL, weight=BOLD).move_to([xl, y_base - 0.28, 0])
    lw = T("control", size=22, color=TEXT).move_to([xr, y_base - 0.28, 0])
    base = Line([xl - 0.65, y_base, 0], [xr + 0.65, y_base, 0], color=TEXT, stroke_width=2.0)

    g = VGroup(frame, ttl, base, bt, bw, lt, lw)
    if show_loc:
        mini = chrom_bar(1.30, 0.14, has_insert=True, with_control=True,
                         insert_pos=(0.78 if loc_right else 0.24))
        mini.move_to([c[0], c[1] - 1.56, 0])
        g.add(mini)
        g.mini = mini
    g.frame = frame
    g.ttl = ttl
    g.bar_tg = bt
    g.bar_wt = bw
    g.y_base = y_base
    g.xl = xl
    g.xr = xr
    return g


# ------------------------------------------------------------------ S10 Graduate Controls
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Starts on College
        scope = make_scope("schematic")
        self.add(badge, scope)

        pair1 = make_count_pair([0.0, 0.05, 0], "siblings", tg_count=14, wt_count=9, show_loc=False)
        self.add(pair1)

        # Required hop cue: "use siblings without"
        self.at("use siblings without")
        hop_badge(self, badge, 3, run_time=0.6)

        # Shared conditions icon (thermometer + clock)
        self.at("raise both groups alike")
        cond_box = RoundedRectangle(corner_radius=0.14, width=4.65, height=0.92,
                                    stroke_color=BLUE, stroke_width=2.4,
                                    fill_color=BLUE, fill_opacity=0.10).move_to([0.0, -2.05, 0])
        # Simple thermometer + clock
        therm = VGroup(
            Line([0, -0.18, 0], [0, 0.18, 0], color=BLUE, stroke_width=4.0),
            Dot([0, -0.22, 0], radius=0.09, color=BLUE),
        )
        clk = VGroup(
            Circle(radius=0.20, stroke_color=BLUE, stroke_width=2.5),
            Line([0, 0, 0], [0, 0.14, 0], color=BLUE, stroke_width=2.2),
            Line([0, 0, 0], [0.11, 0, 0], color=BLUE, stroke_width=2.0),
        )
        cond_lbl = T("same conditions", size=24, color=BLUE, weight=BOLD)
        cond_inner = VGroup(therm, clk, cond_lbl).arrange(RIGHT, buff=0.26).move_to(cond_box)
        cond = VGroup(cond_box, cond_inner)
        self.play(FadeIn(cond), run_time=0.55)

        # Zoom chromosome showing TEAL+ORANGE splitting preexisting host gene (distinct purple)
        self.at("disrupt another gene")
        self.play(FadeOut(cond), FadeOut(pair1), run_time=0.4)

        other_gene_color = "#B388EB"
        host_l = RoundedRectangle(corner_radius=0.06, width=2.3, height=0.38,
                                  stroke_color=GREY, stroke_width=2.4, fill_color=GREY, fill_opacity=0.7).move_to([-2.4, -0.35, 0])
        host_r = RoundedRectangle(corner_radius=0.06, width=2.3, height=0.38,
                                  stroke_color=GREY, stroke_width=2.4, fill_color=GREY, fill_opacity=0.7).move_to([2.4, -0.35, 0])
        other_l = RoundedRectangle(corner_radius=0.05, width=1.15, height=0.40,
                                   stroke_color=other_gene_color, stroke_width=2.4, fill_color=other_gene_color, fill_opacity=0.92).move_to([-0.68, -0.35, 0])
        other_r = RoundedRectangle(corner_radius=0.05, width=1.15, height=0.40,
                                   stroke_color=other_gene_color, stroke_width=2.4, fill_color=other_gene_color, fill_opacity=0.92).move_to([0.68, -0.35, 0])
        other_lbl = T("other gene", size=28, color=other_gene_color, weight=BOLD).move_to([0.0, -1.10, 0])
        ins = dna_bar(width=1.45, height=0.38, with_control=True).move_to([0.0, 1.35, 0])
        ins_lbl = T("added DNA", size=28, color=TEAL, weight=BOLD).next_to(ins, UP, buff=0.14)

        self.play(FadeIn(host_l), FadeIn(host_r), FadeIn(other_l), FadeIn(other_r), FadeIn(other_lbl), run_time=0.5)
        self.play(FadeIn(ins), FadeIn(ins_lbl), run_time=0.4)
        self.play(
            ins.animate.move_to([0.0, -0.35, 0]),
            ins_lbl.animate.move_to([0.0, 0.35, 0]),
            other_l.animate.shift(LEFT * 0.80),
            host_l.animate.shift(LEFT * 0.80),
            other_r.animate.shift(RIGHT * 0.80),
            host_r.animate.shift(RIGHT * 0.80),
            run_time=1.0,
        )

        # Return to pair 1 and add pair 2 ("landed elsewhere")
        self.at("repeat with animals")
        self.play(
            FadeOut(host_l), FadeOut(host_r), FadeOut(other_l), FadeOut(other_r),
            FadeOut(other_lbl), FadeOut(ins), FadeOut(ins_lbl),
            run_time=0.4,
        )
        p1 = make_count_pair([-2.85, -0.15, 0], "pair 1 · siblings", tg_count=14, wt_count=9, show_loc=True, loc_right=False)
        p2 = make_count_pair([2.85, -0.15, 0], "pair 2 · siblings", tg_count=13, wt_count=9, show_loc=True, loc_right=True)
        else_lbl = T("landed elsewhere", size=26, color=GOLD, weight=BOLD).next_to(p2.mini, DOWN, buff=0.16)
        self.play(FadeIn(p1), run_time=0.45)
        self.play(FadeIn(p2), FadeIn(else_lbl), run_time=0.75)
        self.finish()


# ------------------------------------------------------------------ S11 Graduate Limits
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        scope = make_scope("schematic")
        self.add(badge, scope)

        p1 = make_count_pair([-2.85, -0.05, 0], "pair 1 · siblings", tg_count=14, wt_count=9, show_loc=True, loc_right=False)
        p2 = make_count_pair([2.85, -0.05, 0], "pair 2 · siblings", tg_count=13, wt_count=9, show_loc=True, loc_right=True)
        self.add(p1, p2)

        # First outcome: both transgenic groups gain more -> "consistent effect"
        self.at("both transgenic groups")
        br = Brace(VGroup(p1, p2), direction=UP, buff=0.18, color=GOLD)
        cons_lbl = T("consistent effect", size=28, color=GOLD, weight=BOLD).next_to(br, UP, buff=0.12)
        poss_lbl = T("possible effect", size=24, color=TEAL, weight=BOLD).move_to([p1.xl, p1.bar_tg.get_top()[1] + 0.24, 0])
        self.play(GrowFromCenter(br), FadeIn(cons_lbl), FadeIn(poss_lbl), run_time=0.65)

        # Second outcome: only one exceeds control; suspect where it landed
        self.at("only one does")
        flat_bar = count_bar(9, 16, 1.25, width=0.68, color=TEAL, base_pos=[p2.xl, p2.y_base, 0])
        q_site = T("?", size=42, color=GOLD, weight=BOLD).next_to(p1.mini, RIGHT, buff=0.16)
        suspect_lbl = T("suspect landing site", size=26, color=GOLD, weight=BOLD).move_to([0.0, 1.65, 0])
        self.play(
            FadeOut(br), FadeOut(cons_lbl), FadeOut(poss_lbl),
            Transform(p2.bar_tg, flat_bar),
            FadeIn(q_site), FadeIn(suspect_lbl),
            run_time=0.85,
        )

        # Clear insertion comparisons on "can do" and fade directly into fresh eggs
        self.at("can do")
        egg_dis = make_egg(radius=1.18, center=[-2.8, 0.35, 0], has_transgene=False)
        egg_int = make_egg(radius=1.18, center=[2.8, 0.35, 0], has_transgene=False)
        lbl_dis = T("own gene disabled", size=26, color=RED, weight=BOLD).next_to(egg_dis, UP, buff=0.16)
        lbl_int = T("own gene intact", size=26, color=TEXT, weight=BOLD).next_to(egg_int, UP, buff=0.16)
        self.play(
            FadeOut(p1), FadeOut(p2), FadeOut(q_site), FadeOut(suspect_lbl),
            Create(egg_dis), Create(egg_int), FadeIn(lbl_int),
            run_time=0.75,
        )

        # Fresh matched pair of eggs with NO added DNA (no TEAL or ORANGE)
        self.at("to test whether")

        self.at("disable")
        # Cross through both native GRAY chromosome bars in left egg with RED Xs
        xs = VGroup()
        for ch in egg_dis.chroms:
            c = ch.get_center()
            x_mark = VGroup(
                Line(c + UL * 0.14, c + DR * 0.14, color=RED, stroke_width=4.2),
                Line(c + UR * 0.14, c + DL * 0.14, color=RED, stroke_width=4.2),
            )
            xs.add(x_mark)
        # Later tissue fields with "?" (not yet measured)
        arr_l = Arrow([-2.8, -0.92, 0], [-2.8, -1.52, 0], color=TEXT, stroke_width=3.2, buff=0.0,
                      max_tip_length_to_length_ratio=0.22)
        arr_r = Arrow([2.8, -0.92, 0], [2.8, -1.52, 0], color=TEXT, stroke_width=3.2, buff=0.0,
                      max_tip_length_to_length_ratio=0.22)
        qbox_l = tissue_box([-2.8, -2.28, 0], width=1.9, height=1.22, color=RED)
        qbox_r = tissue_box([2.8, -2.28, 0], width=1.9, height=1.22, color=TEXT)
        qt_l = T("?", size=50, color=GOLD, weight=BOLD).move_to(qbox_l)
        qt_r = T("?", size=50, color=GOLD, weight=BOLD).move_to(qbox_r)
        self.play(
            Create(xs), FadeIn(lbl_dis),
            GrowArrow(arr_l), GrowArrow(arr_r),
            Create(qbox_l), Create(qbox_r),
            FadeIn(qt_l), FadeIn(qt_r),
            run_time=0.85,
        )
        self.finish()


# ------------------------------------------------------------------ S12 Graduate Unlocked
class S12GradUnlocked(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        scope = make_scope("schematic")
        self.add(badge, scope)

        # Original TEAL+ORANGE gene bar stays at center-top
        dna = dna_bar(width=2.60, height=0.42, with_control=True).move_to([0.2, 1.35, 0])
        dna_lbl = T("transgene", size=28, color=TEAL, weight=BOLD).next_to(dna, RIGHT, buff=0.22)
        self.add(dna, dna_lbl)

        # 1. Sex determination: chromosome bars with marked locus
        self.at("sex determination")
        x1 = -4.1
        ch1 = chrom_bar(1.75, 0.24, has_insert=False).move_to([x1, -0.70, 0])
        locus = Rectangle(width=0.28, height=0.30, stroke_color=GOLD, stroke_width=2.0,
                          fill_color=GOLD, fill_opacity=0.95).move_to([x1 + 0.36, -0.70, 0])
        ch2 = chrom_bar(1.15, 0.24, has_insert=False).move_to([x1, -1.25, 0])
        lbl1 = T("sex determination", size=26, color=TEXT, weight=BOLD).move_to([x1, -2.10, 0])
        self.play(FadeIn(ch1), FadeIn(locus), FadeIn(ch2), FadeIn(lbl1), run_time=0.55)

        # 2. Cortical growth: growing sheet of cell dots (neutral TEXT, not TEAL DNA)
        self.at("cortical growth")
        x2 = 0.0
        row1 = VGroup(*[Dot([x2 + dx, -1.35, 0], radius=0.14, color=TEXT) for dx in np.linspace(-0.75, 0.75, 5)])
        row2 = VGroup(*[Dot([x2 + dx, -0.95, 0], radius=0.14, color=TEXT) for dx in np.linspace(-0.75, 0.75, 5)])
        row3 = VGroup(*[Dot([x2 + dx, -0.55, 0], radius=0.14, color=TEXT) for dx in np.linspace(-0.75, 0.75, 5)])
        lbl2 = T("cortical growth", size=26, color=TEXT, weight=BOLD).move_to([x2, -2.10, 0])
        self.play(FadeIn(row1), FadeIn(lbl2), run_time=0.35)
        self.play(FadeIn(row2), run_time=0.30)
        self.play(FadeIn(row3), run_time=0.30)

        # 3. Fuel transporter in brain cells: membrane segment + solid embedded carrier (no pore, no arrows)
        self.at("brain cells")
        x3 = 4.1
        mem_top = Line([x3 - 1.35, -0.72, 0], [x3 + 1.35, -0.72, 0], color=TEXT, stroke_width=4.0)
        mem_bot = Line([x3 - 1.35, -1.28, 0], [x3 + 1.35, -1.28, 0], color=TEXT, stroke_width=4.0)
        carrier = RoundedRectangle(corner_radius=0.18, width=0.72, height=0.96,
                                   stroke_color=BLUE, stroke_width=2.6,
                                   fill_color=BLUE, fill_opacity=0.90).move_to([x3, -1.00, 0])
        lbl3a = T("fuel transporter", size=24, color=BLUE, weight=BOLD).move_to([x3, -1.85, 0])
        lbl3b = T("brain cells", size=24, color=TEXT).move_to([x3, -2.28, 0])
        self.play(Create(mem_top), Create(mem_bot), FadeIn(carrier), FadeIn(lbl3a), FadeIn(lbl3b), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S13 Close
class S13Close(SpokenScene):
    def construct(self):
        scope = make_scope("schematic")
        self.add(scope)

        # Full HopLadder expanding on the left (here=3)
        lad = HopLadder(
            [{"level": lv} for lv in LEVEL_NAMES],
            here=3,
            x=-5.65,
            y_bottom=-2.65,
            spacing=1.50,
            text_w=5.0,
            hex_h=0.72,
            level_size=22,
            title_size=24,
        )
        self.add(lad)

        # Right side: opening egg + TEAL+ORANGE transforming into two tissue fields & bar comparison
        egg = make_egg(radius=1.12, center=[3.3, 0.35, 0], has_transgene=True, with_control=True)
        self.add(egg)

        # Required cues for the 4 rungs:
        self.at("adding")
        r0 = lad.fill(0, RUNG_TITLES[0])
        self.play(FadeIn(r0), run_time=0.35)

        self.at("gene")
        r1 = lad.fill(1, RUNG_TITLES[1])
        self.play(FadeIn(r1), run_time=0.35)

        # Transform egg into two tissue fields + comparison bars
        tbox_l = tissue_box([1.85, 0.65, 0], width=1.85, height=1.25, color=TEAL)
        tbox_r = tissue_box([4.55, 0.65, 0], width=1.85, height=1.25, color=TEXT)
        dots_l = sample_dots_in_box([1.85, 0.65, 0], 1.65, 1.05, n=14, seed=37, radius=0.075)
        dots_r = sample_dots_in_box([4.55, 0.65, 0], 1.65, 1.05, n=9, seed=43, radius=0.075)
        bar_l = count_bar(14, 16, 1.25, width=0.58, color=TEAL, base_pos=[1.85, -1.55, 0])
        bar_r = count_bar(9, 16, 1.25, width=0.58, color=GREY, base_pos=[4.55, -1.55, 0])
        base = Line([1.15, -1.55, 0], [5.25, -1.55, 0], color=TEXT, stroke_width=2.0)
        ll = T("with", size=24, color=TEAL, weight=BOLD).move_to([1.85, -1.90, 0])
        lr = T("without", size=24, color=TEXT).move_to([4.55, -1.90, 0])
        right_group = VGroup(tbox_l, tbox_r, dots_l, dots_r, base, bar_l, bar_r, ll, lr)

        self.at("scientists")
        r2 = lad.fill(2, RUNG_TITLES[2])
        self.play(
            FadeIn(r2),
            ReplacementTransform(egg, right_group),
            run_time=0.65,
        )

        self.at("what")
        r3 = lad.fill(3, RUNG_TITLES[3])
        self.play(FadeIn(r3), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S14 End Card
class S14End(EndCard):
    LINE = "Adding a gene lets scientists test what it can do in an animal."
