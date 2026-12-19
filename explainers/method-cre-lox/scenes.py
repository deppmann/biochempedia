# =============================================================================
# Cre-lox, From DNA Tags to Controls  (method-cre-lox-ladder)
# =============================================================================
# COLOUR MAP (fixed for the entire film, one concept per colour):
#   DNA_COL      = WHITE     chromosome DNA (incl. Cre gene segment, ref lines, control gene)
#   GENE_COL     = BLUE      target gene present on chromosome (presence only) & intact-DNA test signal
#   LOX_COL      = YELLOW    loxP directional tags (right-pointing chevrons)
#   CRE_COL      = GREEN     Cre recombinase enzyme (and scissors icon in Grade 7 analogy)
#   CHOSEN_COL   = TEAL      chosen cell type
#   OTHER_COL    = GREY      other tissue cell types
#   GROWTH_COL   = #A678F0   cell-growth readout (Graduate s10 only)
#   REPORTER_COL = #F078B6   inherited reporter mark (s12 only)
#   FLP_COL      = #F2994A   Flp activity history (s12 only)
#   WARN_COL     = RED       failure or unintended effect (extra/missed deletion, changed growth)
#   GOLD         = #D4A843   HopLadder / level badge active rung & level name, question card
#
# CARRIED WORLD:
#   A schematic cross-section of a tissue slice (cluster of rounded TEAL chosen cells nested
#   among polygonal GREY other cells, deterministic layout with seed 7) and a schematic
#   horizontal WHITE chromosome strip carrying a BLUE target gene block (flanked by two
#   right-pointing YELLOW loxP chevrons when floxed, or rejoined with ONE YELLOW chevron
#   after deletion).
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
#   s00_g7_hook       BLUE gene bars illuminate across all TEAL & GREY cells; highlight ring & '?' select TEAL cluster.
#   s02_g7_analogy    Tissue shifts left; center strip is snipped by GREEN scissors, BLUE+loxP curls into a loop and exits, WHITE strip rejoins with 1 YELLOW mark; then TEAL cells alone lose their BLUE bars.
#   s03_hs_floxed     Hex hops 0->1; zoom into intact GREY cell's chromosome; two right-pointing YELLOW chevrons slide in; dashed bracket marks excised stretch; solid bracket names 'floxed'.
#   s04_hs_cre        TEAL switch toggles ON Cre driver to produce GREEN Cre; Cre brings loxP chevrons together, loops out BLUE+1 loxP circle, rejoins WHITE strip with 1 YELLOW chevron.
#   s05_hs_uses       Rejoined chromosome shrinks to top emblem; three sample containers (neurons, tissue slice, immune tube) animate in one per clause and clear.
#   s06_col_readout   Hex hops 1->2; 3 intact chromosomes drop into 'DNA test', each adding +1/3 step to a ValueTracker-driven BLUE bar; 2 deleted chromosomes add 0; dashed 100% ref line appears.
#   s07_col_predict   Tissue morphs to 10x10 schematic grid (80 GREY + 20 TEAL cells, all with BLUE dots); GREEN Cre sweeps the 2 TEAL rows deleting 20 dots; bar hides behind '?'; question card enters.
#   s09_col_answer    Question card clears; bar resolves to computed 80% (80/100); equations '100 - 20 = 80' and '80 / 100 = 80%' build; 2 empty TEAL rows glow briefly.
#   s09b_col_sort     20 empty TEAL cells detach and funnel into sorted tube; fresh BLUE bar stays near 0%; WHITE control-gene bar rises to 100% with checkmark.
#   s10_grad_controls Hex hops 2->3; PURPLE growth bar introduced with dashed ref; floxed-only & Cre-only cells appear side by side; both PURPLE bars rise to ref; RED dashed changed-growth bars appear.
#   s11_grad_limit    Early ancestor gains Cre, loses BLUE gene, Cre fades, cell divides into RED-outlined GREY 'extra deletion' family; missed TEAL cells ringed in dashed RED; two tubes yield partial BLUE DNA bars.
#   s12_grad_methods  Cre+loxP emblem feeds branching PINK lineage tree, CreER capsule+clock dial (sweeping hand), and overlapping GREEN/ORANGE Flp Venn diagram with highlighted overlap.
#   s13_close         Corner badge grows into full HopLadder at left (here=Graduate) beside mapped tissue slice; 4 rung titles fill sequentially on spoken cues.
# =============================================================================

from bp_parts import *
from bp_ladder import HopLadder

# Concept colour aliases
DNA_COL = WHITE
GENE_COL = BLUE
LOX_COL = YELLOW
CRE_COL = GREEN
CHOSEN_COL = TEAL
OTHER_COL = GREY
GROWTH_COL = "#A678F0"
REPORTER_COL = "#F078B6"
FLP_COL = "#F2994A"
WARN_COL = RED

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# -----------------------------------------------------------------------------
# Level badge (identical size and position in every scene after TitleCard)
# -----------------------------------------------------------------------------
def level_badge(level_index):
    """Mini HopLadder inside x -6.3..-3.6, y 1.7..3.5 with level name to its right in GOLD."""
    x = -5.92
    y_bot = 1.98
    spacing = 0.38
    half = 0.21
    top = y_bot + 3 * spacing

    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, top + 0.28, 0],
             color=TEXT, stroke_width=3)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=4)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line([x - half * 0.85, y_bot + level_index * spacing, 0],
                     [x + half * 0.85, y_bot + level_index * spacing, 0],
                     color=GOLD, stroke_width=5)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.38)
    hx.move_to([x, y_bot + level_index * spacing + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.22, (y_bot + top) / 2, 0], aligned_edge=LEFT)

    badge = VGroup(rails, rungs, gold_rung, hx, label)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold_rung = gold_rung
    badge.hex = hx
    badge.label = label
    badge.x = x
    badge.y_bot = y_bot
    badge.spacing = spacing
    badge.level_index = level_index
    return badge


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hex hops up one rung in a short arc, gold moves up, label swaps, gentle scale pulse once."""
    new_y = badge.y_bot + new_level * badge.spacing
    new_hex_pos = np.array([badge.x, new_y + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([badge.x + 0.21 + 0.22, badge.y_bot + 1.5 * badge.spacing, 0], aligned_edge=LEFT)

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(new_hex_pos),
        badge.gold_rung.animate.move_to([badge.x, new_y, 0]),
        swap(badge.label, new_label, run_time=run_time),
        run_time=run_time,
    )
    badge.label = new_label
    badge.level_index = new_level
    scene.play(
        badge.hex.animate.scale(1.25),
        rate_func=there_and_back,
        run_time=0.22,
    )


# -----------------------------------------------------------------------------
# Shared schematic builders (deterministic, fixed seed)
# -----------------------------------------------------------------------------
def make_chevron(height=0.42, color=LOX_COL, stroke_width=4):
    """A crisp right-pointing loxP chevron."""
    h = height / 2
    w = height * 0.45
    chev = Polygon(
        [-w * 0.6, h, 0],
        [w * 0.6, 0, 0],
        [-w * 0.6, -h, 0],
        [-w * 0.12, 0, 0],
        color=color,
        stroke_width=stroke_width * 0.4,
        fill_color=color,
        fill_opacity=1.0,
    )
    return chev


def make_scissors(scale=0.55, color=CRE_COL):
    """Simple geometric scissors icon (no molecular structure)."""
    r1 = Circle(radius=0.18 * scale, color=color, stroke_width=4).move_to([-0.32 * scale, 0.22 * scale, 0])
    r2 = Circle(radius=0.18 * scale, color=color, stroke_width=4).move_to([-0.32 * scale, -0.22 * scale, 0])
    b1 = Line([-0.16 * scale, 0.14 * scale, 0], [0.58 * scale, -0.22 * scale, 0], color=color, stroke_width=4.5)
    b2 = Line([-0.16 * scale, -0.14 * scale, 0], [0.58 * scale, 0.22 * scale, 0], color=color, stroke_width=4.5)
    pivot = Dot([0.08 * scale, 0, 0], radius=0.045 * scale, color=TEXT)
    return VGroup(r1, r2, b1, b2, pivot)


def make_cre_enzyme(scale=0.55, color=CRE_COL):
    """Simple geometric Cre enzyme shape (pac-man wedge clamp) distinct from a molecule."""
    body = AnnularSector(
        inner_radius=0,
        outer_radius=0.42 * scale,
        angle=TAU * 0.80,
        start_angle=TAU * 0.10,
        fill_color=color,
        fill_opacity=0.88,
        stroke_color=TEXT,
        stroke_width=2,
    )
    return body


def make_chromosome(width=5.4, gene_w=1.7, height=0.22, floxed=False, deleted=False,
                    gene_label=None, show_lox_left=True, show_lox_right=True):
    """Horizontal WHITE chromosome strip with optional BLUE gene and YELLOW loxP chevrons."""
    g = VGroup()
    if deleted:
        strip = RoundedRectangle(corner_radius=0.06, width=width * 0.72, height=height,
                                 fill_color=DNA_COL, fill_opacity=0.92, stroke_width=0)
        chev = make_chevron(height=height * 2.1, color=LOX_COL).move_to(strip.get_center())
        g.add(strip, chev)
        g.strip = strip
        g.chev_single = chev
        return g

    strip = RoundedRectangle(corner_radius=0.06, width=width, height=height,
                             fill_color=DNA_COL, fill_opacity=0.92, stroke_width=0)
    gene = Rectangle(width=gene_w, height=height * 1.45,
                     fill_color=GENE_COL, fill_opacity=1.0,
                     stroke_color=WHITE, stroke_width=1.5).move_to(strip.get_center())
    g.add(strip, gene)
    g.strip = strip
    g.gene = gene
    if gene_label:
        lbl = T(gene_label, size=24, color=TEXT, weight=BOLD).move_to(gene.get_center())
        g.add(lbl)
        g.gene_label = lbl
    if floxed:
        cl = make_chevron(height=height * 2.1, color=LOX_COL).move_to(
            gene.get_left() + LEFT * 0.34
        )
        cr = make_chevron(height=height * 2.1, color=LOX_COL).move_to(
            gene.get_right() + RIGHT * 0.34
        )
        if show_lox_left:
            g.add(cl)
        if show_lox_right:
            g.add(cr)
        g.chev_l = cl
        g.chev_r = cr
    return g


def make_tissue_slice(center=ORIGIN, scale=1.0, show_gene=True,
                      teal_deleted_indices=(), gray_deleted_indices=(),
                      extra_del_indices=(), missed_teal_indices=(),
                      with_labels=False):
    """Deterministic schematic cross-section of tissue: TEAL chosen cluster inside GREY cells."""
    rng = np.random.default_rng(7)
    outer = RoundedRectangle(corner_radius=0.75 * scale, width=6.2 * scale, height=4.5 * scale,
                             stroke_color=GREY, stroke_width=2.5,
                             fill_color="#1B222C", fill_opacity=0.95).move_to(center)

    # Polygonal GREY cells around the outer ring (10 cells)
    gray_angles = np.linspace(0, TAU, 10, endpoint=False)
    gray_cells = VGroup()
    gray_genes = VGroup()
    for i, ang in enumerate(gray_angles):
        rx = 2.05 * scale
        ry = 1.48 * scale
        px = center[0] + rx * np.cos(ang) + rng.uniform(-0.10, 0.10) * scale
        py = center[1] + ry * np.sin(ang) + rng.uniform(-0.08, 0.08) * scale
        n_sides = 6
        r_cell = (0.58 + rng.uniform(-0.04, 0.06)) * scale
        verts = [
            np.array([px + r_cell * np.cos(a + rng.uniform(-0.12, 0.12)),
                      py + r_cell * np.sin(a + rng.uniform(-0.12, 0.12)), 0])
            for a in np.linspace(0, TAU, n_sides, endpoint=False)
        ]
        stroke_col = WARN_COL if i in extra_del_indices else "#9BA6B2"
        stroke_w = 3.5 if i in extra_del_indices else 2.0
        cell = Polygon(*verts, fill_color=OTHER_COL, fill_opacity=0.45,
                       stroke_color=stroke_col, stroke_width=stroke_w)
        gray_cells.add(cell)

        is_del = (i in gray_deleted_indices) or (i in extra_del_indices)
        gene = RoundedRectangle(corner_radius=0.05 * scale, width=0.36 * scale, height=0.14 * scale,
                                fill_color=GENE_COL, fill_opacity=1.0 if (show_gene and not is_del) else 0.0,
                                stroke_width=0).move_to(cell.get_center())
        gray_genes.add(gene)

    # Cluster of rounded TEAL chosen cells nested at center (5 cells)
    teal_offsets = [
        (0.0, 0.0),
        (-0.72, 0.42),
        (0.72, 0.40),
        (-0.66, -0.46),
        (0.68, -0.44),
    ]
    teal_cells = VGroup()
    teal_genes = VGroup()
    for i, (ox, oy) in enumerate(teal_offsets):
        pos = np.array([center[0] + ox * scale, center[1] + oy * scale, 0])
        cell = Circle(radius=0.40 * scale, fill_color=CHOSEN_COL, fill_opacity=0.52,
                      stroke_color=CHOSEN_COL, stroke_width=2.8).move_to(pos)
        teal_cells.add(cell)
        is_del = i in teal_deleted_indices
        gene = RoundedRectangle(corner_radius=0.05 * scale, width=0.34 * scale, height=0.14 * scale,
                                fill_color=GENE_COL, fill_opacity=1.0 if (show_gene and not is_del) else 0.0,
                                stroke_width=0).move_to(pos)
        teal_genes.add(gene)

    g = VGroup(outer, gray_cells, gray_genes, teal_cells, teal_genes)
    g.outer = outer
    g.gray_cells = gray_cells
    g.gray_genes = gray_genes
    g.teal_cells = teal_cells
    g.teal_genes = teal_genes

    if with_labels:
        l_teal = T("chosen cells", size=28, color=CHOSEN_COL, weight=BOLD).next_to(outer, RIGHT, buff=0.35).shift(UP * 0.8)
        l_gray = T("other cells", size=28, color=OTHER_COL, weight=BOLD).next_to(outer, RIGHT, buff=0.35).shift(DOWN * 0.8)
        g.add(l_teal, l_gray)
        g.l_teal = l_teal
        g.l_gray = l_gray

    return g


def make_grid_10x10(center=(-2.1, -0.35, 0), cell_size=0.40, buff=0.08, deleted_teal=False):
    """10x10 schematic grid: top 8 rows GREY (80), bottom 2 rows TEAL (20 chosen cells)."""
    grid = VGroup()
    cells = []
    dots = []
    gray_cells = VGroup()
    teal_cells = VGroup()
    gray_dots = VGroup()
    teal_dots = VGroup()

    step = cell_size + buff
    w = 10 * step - buff
    x0 = center[0] - w / 2 + cell_size / 2
    y_top = center[1] + w / 2 - cell_size / 2

    for r in range(10):
        is_teal = (r >= 8)
        for c in range(10):
            pos = np.array([x0 + c * step, y_top - r * step, 0])
            col = CHOSEN_COL if is_teal else OTHER_COL
            sq = RoundedRectangle(corner_radius=0.06, width=cell_size, height=cell_size,
                                  fill_color=col, fill_opacity=0.48 if is_teal else 0.38,
                                  stroke_color=col, stroke_width=1.8).move_to(pos)
            dot = Dot(pos, radius=cell_size * 0.22, color=GENE_COL)
            if is_teal and deleted_teal:
                dot.set_opacity(0.0)
            grid.add(sq, dot)
            cells.append(sq)
            dots.append(dot)
            if is_teal:
                teal_cells.add(sq)
                teal_dots.add(dot)
            else:
                gray_cells.add(sq)
                gray_dots.add(dot)

    grid.gray_cells = gray_cells
    grid.teal_cells = teal_cells
    grid.gray_dots = gray_dots
    grid.teal_dots = teal_dots
    return grid


def make_readout_bar(tracker, x=3.6, y_bot=-1.75, width=1.15, height=3.5,
                     label="intact DNA", show_ref=True, ref_text="untouched tissue = 100%",
                     color=GENE_COL, show_value=True):
    """Vertical bar tied to a ValueTracker in [0, 1]."""
    frame = Rectangle(width=width, height=height, stroke_color=GREY, stroke_width=2.5,
                      fill_color="#1A2029", fill_opacity=0.8)
    frame.move_to([x, y_bot + height / 2, 0])

    def _bar():
        v = float(np.clip(tracker.get_value(), 0.0, 1.0))
        h = max(0.02, v * height)
        b = Rectangle(width=width - 0.08, height=h, fill_color=color,
                      fill_opacity=0.92 if v > 0.005 else 0.0, stroke_width=0)
        b.move_to([x, y_bot + h / 2, 0])
        return b

    fill_bar = always_redraw(_bar)
    g = VGroup(frame, fill_bar)
    g.frame = frame
    g.fill_bar = fill_bar

    if show_ref:
        ref_y = y_bot + height
        ref_line = DashedLine([x - width * 0.95, ref_y, 0], [x + width * 0.95, ref_y, 0],
                              color=DNA_COL, stroke_width=3, dash_length=0.14)
        ref_lbl = T(ref_text, size=22, color=DNA_COL).next_to(ref_line, UP, buff=0.14)
        g.add(ref_line, ref_lbl)
        g.ref_line = ref_line
        g.ref_lbl = ref_lbl

    if show_value:
        val_txt = always_redraw(lambda: M(f"{tracker.get_value() * 100:.0f}%", 28, TEXT)
                                .next_to(frame, DOWN, buff=0.16))
        g.add(val_txt)
        g.val_txt = val_txt

    if label:
        top_lbl = T(label, size=24, color=color, weight=BOLD).next_to(
            g.ref_lbl if show_ref else frame, UP, buff=0.14
        )
        g.add(top_lbl)
        g.top_lbl = top_lbl

    return g


# =============================================================================
# Scene 0: Grade 7 Hook (no level badge, per TASK.md)
# =============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        slice_g = make_tissue_slice(center=[-0.8, 0.0, 0], scale=1.08, show_gene=False, with_labels=True)
        stag = scope_tag("schematic")
        self.add(slice_g, stag)
        self.play(FadeIn(slice_g.outer, run_time=0.45),
                  FadeIn(slice_g.gray_cells, run_time=0.6),
                  FadeIn(slice_g.teal_cells, run_time=0.6))
        self.play(FadeIn(slice_g.l_teal), FadeIn(slice_g.l_gray), run_time=0.45)

        self.at("sharing one gene")
        # Illuminate identical bright BLUE gene bar inside every TEAL and GREY cell
        all_genes = [*slice_g.gray_genes, *slice_g.teal_genes]
        gene_key = VGroup(
            RoundedRectangle(corner_radius=0.05, width=0.52, height=0.20,
                             fill_color=GENE_COL, fill_opacity=1.0, stroke_width=0),
            T("one gene", size=28, color=GENE_COL, weight=BOLD),
        ).arrange(RIGHT, buff=0.18).move_to([4.1, -2.0, 0])

        self.play(
            *[g.animate.set_fill(GENE_COL, opacity=1.0) for g in all_genes],
            FadeIn(gene_key),
            run_time=0.7,
        )
        self.play(
            *[g.animate.scale(1.3) for g in all_genes],
            rate_func=there_and_back,
            run_time=0.55,
        )

        self.at("delete it in just one type")
        # Crisp highlight ring around ONLY the TEAL cluster + '?' chip clear of all cells
        ring = Circle(radius=1.42, color=GOLD, stroke_width=5).move_to(slice_g.teal_cells.get_center())
        q_chip = chip("?", color=GOLD, size=38, pad=0.22, fill_opacity=0.22)
        q_chip.move_to([3.35, 1.95, 0])
        self.play(Create(ring), FadeIn(q_chip, scale=0.8), run_time=0.65)
        self.finish()


# =============================================================================
# Scene 1: Standard Title Card
# =============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Cre-lox, From DNA Tags to Controls"


# =============================================================================
# Scene 2: Grade 7 Analogy
# =============================================================================
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = scope_tag("schematic")
        slice_g = make_tissue_slice(center=[-0.8, 0.0, 0], scale=1.08, show_gene=True)
        self.add(slice_g, badge, stag)

        # Tissue shifts left & shrinks; schematic WHITE strip with BLUE gene moves to center
        chrom = make_chromosome(width=5.4, gene_w=1.8, height=0.26, floxed=False)
        chrom.move_to([2.25, -0.35, 0])
        self.play(
            slice_g.animate.scale(0.46).move_to([-4.25, -0.35, 0]),
            FadeIn(chrom, shift=LEFT * 0.5),
            run_time=0.95,
        )
        t_chosen = T("chosen", size=24, color=CHOSEN_COL, weight=BOLD).next_to(slice_g, DOWN, buff=0.18).shift(LEFT * 0.9)
        t_other = T("other", size=24, color=OTHER_COL, weight=BOLD).next_to(slice_g, DOWN, buff=0.18).shift(RIGHT * 0.9)
        self.play(FadeIn(t_chosen), FadeIn(t_other), run_time=0.35)

        self.at("an enzyme called cre recombinase")
        scis_l = make_scissors(scale=0.68, color=CRE_COL).move_to([1.35, 1.45, 0])
        cre_lbl = T("Cre recombinase", size=28, color=CRE_COL, weight=BOLD).next_to(scis_l, RIGHT, buff=0.22)
        self.play(FadeIn(scis_l), FadeIn(cre_lbl), run_time=0.55)

        self.at("dna marks called lox")
        lox_l = make_chevron(height=0.50, color=LOX_COL).move_to([0.35, -1.55, 0])
        lox_r = make_chevron(height=0.50, color=LOX_COL).move_to([4.15, -1.55, 0])
        lox_lbl = T("loxP", size=28, color=LOX_COL, weight=BOLD).move_to([2.25, -1.55, 0])
        self.play(FadeIn(lox_l), FadeIn(lox_r), FadeIn(lox_lbl), run_time=0.55)

        self.at("picture scissors")
        target_l = chrom.gene.get_left() + LEFT * 0.34
        target_r = chrom.gene.get_right() + RIGHT * 0.34
        self.play(
            lox_l.animate.move_to(target_l),
            lox_r.animate.move_to(target_r),
            FadeOut(lox_lbl),
            run_time=0.55,
        )

        self.at("snip out the piece")
        # Move scissors to the left & right marks and snip
        scis_r = make_scissors(scale=0.52, color=CRE_COL).move_to(target_r + UP * 0.72)
        self.play(
            scis_l.animate.scale(0.76).move_to(target_l + UP * 0.72),
            FadeIn(scis_r),
            FadeOut(cre_lbl),
            run_time=0.45,
        )
        # Excised BLUE piece with one YELLOW mark drifts up and curls into a closed loop
        loop_ring = Circle(radius=0.52, stroke_color=GENE_COL, stroke_width=10, fill_opacity=0)
        loop_mark = make_chevron(height=0.36, color=LOX_COL).move_to(loop_ring.get_top())
        loop_g = VGroup(loop_ring, loop_mark).move_to(chrom.gene.get_center())

        left_seg = RoundedRectangle(corner_radius=0.05, width=1.45, height=0.26,
                                    fill_color=DNA_COL, fill_opacity=0.92, stroke_width=0)
        left_seg.move_to(chrom.strip.get_left() + RIGHT * 0.725)
        right_seg = RoundedRectangle(corner_radius=0.05, width=1.45, height=0.26,
                                     fill_color=DNA_COL, fill_opacity=0.92, stroke_width=0)
        right_seg.move_to(chrom.strip.get_right() + LEFT * 0.725)
        single_lox = make_chevron(height=0.50, color=LOX_COL).move_to(target_l)

        self.play(
            FadeOut(chrom.gene),
            FadeOut(chrom.strip),
            FadeOut(lox_r),
            FadeIn(left_seg),
            FadeIn(right_seg),
            Transform(lox_l, single_lox),
            FadeIn(loop_g),
            run_time=0.55,
        )
        self.play(
            loop_g.animate.shift(UP * 1.45 + RIGHT * 1.1).rotate(0.8).set_opacity(0.0),
            run_time=0.85,
        )

        self.at("tape the ends together")
        # Close WHITE strip seamlessly carrying ONE YELLOW mark
        rejoined = make_chromosome(width=5.4, height=0.26, deleted=True).move_to([2.25, -0.35, 0])
        self.play(
            FadeOut(scis_l), FadeOut(scis_r),
            left_seg.animate.move_to(rejoined.strip.get_center() + LEFT * 1.15),
            right_seg.animate.move_to(rejoined.strip.get_center() + RIGHT * 1.15),
            lox_l.animate.move_to(rejoined.strip.get_center()),
            run_time=0.65,
        )
        self.play(
            ReplacementTransform(VGroup(left_seg, right_seg, lox_l), rejoined),
            run_time=0.35,
        )

        self.at("every cell has the marked gene")
        # Reset center strip to intact marked form; tiny white+blue+yellow marks appear on cells at left
        intact_marked = make_chromosome(width=5.4, gene_w=1.8, height=0.26, floxed=True).move_to([2.25, -0.35, 0])
        cell_lox_marks = VGroup()
        teal_strips = VGroup()
        teal_lox_l = []
        teal_lox_r = []
        for g in slice_g.gray_genes:
            ws = RoundedRectangle(corner_radius=0.02, width=0.28, height=0.04,
                                  fill_color=DNA_COL, fill_opacity=0.88, stroke_width=0).move_to(g.get_center())
            ws.z_index = -1
            m1 = make_chevron(height=0.11, color=LOX_COL).next_to(g, LEFT, buff=0.02)
            m2 = make_chevron(height=0.11, color=LOX_COL).next_to(g, RIGHT, buff=0.02)
            cell_lox_marks.add(ws, m1, m2)
        for g in slice_g.teal_genes:
            ws = RoundedRectangle(corner_radius=0.02, width=0.26, height=0.04,
                                  fill_color=DNA_COL, fill_opacity=0.92, stroke_width=0).move_to(g.get_center())
            m1 = make_chevron(height=0.11, color=LOX_COL).next_to(g, LEFT, buff=0.02)
            m2 = make_chevron(height=0.11, color=LOX_COL).next_to(g, RIGHT, buff=0.02)
            teal_strips.add(ws)
            teal_lox_l.append(m1)
            teal_lox_r.append(m2)
            cell_lox_marks.add(ws, m1, m2)
        self.play(
            ReplacementTransform(rejoined, intact_marked),
            FadeIn(cell_lox_marks),
            run_time=0.55,
        )

        self.at("only chosen cells make cre")
        # GREEN scissors appear only inside TEAL cells; TEAL BLUE bars disappear leaving 1 YELLOW mark on each rejoined WHITE strip
        mini_scis = VGroup(*[
            make_scissors(scale=0.19, color=CRE_COL).move_to(c.get_center() + UP * 0.14)
            for c in slice_g.teal_cells
        ])
        self.play(FadeIn(mini_scis), run_time=0.35)
        self.play(
            *[g.animate.set_fill(GENE_COL, opacity=0.0) for g in slice_g.teal_genes],
            *[m2.animate.set_opacity(0.0) for m2 in teal_lox_r],
            *[m1.animate.move_to(g.get_center()) for m1, g in zip(teal_lox_l, slice_g.teal_genes)],
            FadeOut(mini_scis),
            run_time=0.65,
        )
        self.finish()


# =============================================================================
# Scene 3: High school — Floxed tags
# =============================================================================
class S03HsFloxed(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # Starts on Grade 7 so hop to High school is visible!
        stag = scope_tag("schematic")
        # Carried intact GREY cell & chromosome strip
        chrom = make_chromosome(width=9.6, gene_w=3.0, height=0.44, floxed=False)
        chrom.move_to([0.0, -0.22, 0])
        gene_lbl = T("target gene", size=28, color=BG, weight=BOLD).move_to(chrom.gene.get_center())
        cell_bg = RoundedRectangle(corner_radius=0.55, width=11.0, height=4.55,
                                   stroke_color=OTHER_COL, stroke_width=2.5,
                                   fill_color=OTHER_COL, fill_opacity=0.14).move_to([0.0, -0.45, 0])
        cell_tag = T("intact other cell", size=26, color=OTHER_COL, weight=BOLD).next_to(cell_bg, UP, buff=0.14).align_to(cell_bg, RIGHT)

        self.add(badge, stag, cell_bg, cell_tag, chrom, gene_lbl)

        self.at("how do the")
        hop_badge(self, badge, 1, run_time=0.6)

        self.at("one lox p tag")
        chev_l = make_chevron(height=0.88, color=LOX_COL).move_to([-5.0, -0.22, 0])
        chev_r = make_chevron(height=0.88, color=LOX_COL).move_to([5.0, -0.22, 0])
        target_l = chrom.gene.get_left() + LEFT * 0.68
        target_r = chrom.gene.get_right() + RIGHT * 0.68
        self.add(chev_l, chev_r)
        self.play(
            chev_l.animate.move_to(target_l),
            chev_r.animate.move_to(target_r),
            run_time=1.0,
        )
        lox_lbl_l = T("loxP", size=28, color=LOX_COL, weight=BOLD).next_to(chev_l, UP, buff=0.22)
        lox_lbl_r = T("loxP", size=28, color=LOX_COL, weight=BOLD).next_to(chev_r, UP, buff=0.22)
        self.play(FadeIn(lox_lbl_l), FadeIn(lox_lbl_r), run_time=0.55)

        self.at("both facing the same way")
        # Show two small right arrows directly below the chevrons
        dir_l = Arrow(target_l + DOWN * 0.72 + LEFT * 0.42, target_l + DOWN * 0.72 + RIGHT * 0.42,
                      color=LOX_COL, stroke_width=5, buff=0)
        dir_r = Arrow(target_r + DOWN * 0.72 + LEFT * 0.42, target_r + DOWN * 0.72 + RIGHT * 0.42,
                      color=LOX_COL, stroke_width=5, buff=0)
        self.play(GrowArrow(dir_l), GrowArrow(dir_r), run_time=0.85)
        self.play(
            dir_l.animate.shift(RIGHT * 0.16),
            dir_r.animate.shift(RIGHT * 0.16),
            rate_func=there_and_back,
            run_time=0.75,
        )

        self.at("matching directions")
        # Highlight the stretch between both same-direction chevrons (clear of loxP labels)
        mid_box = DashedVMobject(
            Rectangle(width=(target_r[0] - target_l[0]) + 0.55, height=1.10,
                      stroke_color=LOX_COL, stroke_width=4),
            num_dashes=28,
        ).move_to(chrom.gene.get_center())
        self.play(Create(mid_box), run_time=1.35)
        self.play(
            chev_l.animate.scale(1.22),
            chev_r.animate.scale(1.22),
            rate_func=there_and_back,
            run_time=1.0,
        )

        self.at("called fluxed")
        # Solid bracket spanning BOTH yellow chevrons and BLUE gene -> "floxed" (cleanly inside box)
        span_line = Line(target_l + LEFT * 0.28 + DOWN * 1.25,
                         target_r + RIGHT * 0.28 + DOWN * 1.25,
                         color=GOLD, stroke_width=4.5)
        tick_l = Line(span_line.get_start(), span_line.get_start() + UP * 0.24, color=GOLD, stroke_width=4.5)
        tick_r = Line(span_line.get_end(), span_line.get_end() + UP * 0.24, color=GOLD, stroke_width=4.5)
        flox_lbl = T("floxed", size=34, color=GOLD, weight=BOLD).next_to(span_line, DOWN, buff=0.18)
        self.play(
            FadeOut(mid_box), FadeOut(dir_l), FadeOut(dir_r),
            Create(span_line), Create(tick_l), Create(tick_r),
            FadeIn(flox_lbl),
            run_time=0.85,
        )
        self.finish()


# =============================================================================
# Scene 4: High school — Cre driver & conditional knockout
# =============================================================================
class S04HsCre(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")

        # Lower half: floxed chromosome in TEAL cell (left) & dimmed intact GREY cell (right)
        teal_box = RoundedRectangle(corner_radius=0.35, width=7.5, height=4.4,
                                    stroke_color=CHOSEN_COL, stroke_width=3,
                                    fill_color=CHOSEN_COL, fill_opacity=0.09).move_to([-1.6, -0.55, 0])
        gray_box = RoundedRectangle(corner_radius=0.35, width=3.8, height=4.4,
                                    stroke_color=OTHER_COL, stroke_width=2,
                                    fill_color=OTHER_COL, fill_opacity=0.07).move_to([4.5, -0.55, 0])
        teal_head = T("chosen cell", size=26, color=CHOSEN_COL, weight=BOLD).next_to(teal_box, UP, buff=0.12)
        gray_head = T("other cell", size=26, color=OTHER_COL, weight=BOLD).next_to(gray_box, UP, buff=0.12)

        chrom_t = make_chromosome(width=6.0, gene_w=1.8, height=0.28, floxed=True).move_to([-1.6, -1.35, 0])
        chrom_g = make_chromosome(width=3.1, gene_w=1.0, height=0.20, floxed=True).move_to([4.5, -1.35, 0])

        # Upper driver strip inside TEAL cell
        drv_strip = RoundedRectangle(corner_radius=0.06, width=5.8, height=0.26,
                                     fill_color=DNA_COL, fill_opacity=0.92, stroke_width=0).move_to([-1.6, 0.55, 0])
        cre_seg = Rectangle(width=2.1, height=0.58, fill_color=DNA_COL, fill_opacity=0.96,
                            stroke_color=DNA_COL, stroke_width=2.5).move_to([-0.55, 0.55, 0])
        cre_seg_lbl = T("Cre gene", size=24, color=BG, weight=BOLD).move_to(cre_seg.get_center())
        sw_box = RoundedRectangle(corner_radius=0.10, width=1.5, height=0.58,
                                  stroke_color=CHOSEN_COL, stroke_width=2.5,
                                  fill_color="#1D2B30", fill_opacity=0.95).move_to([-3.0, 0.55, 0])
        sw_lbl = T("switch", size=22, color=CHOSEN_COL, weight=BOLD).move_to(sw_box.get_center())
        drv_g = VGroup(drv_strip, cre_seg, cre_seg_lbl, sw_box, sw_lbl)

        # Dimmed OFF switch in GREY cell
        g_sw = RoundedRectangle(corner_radius=0.08, width=1.1, height=0.44,
                                stroke_color=OTHER_COL, stroke_width=2,
                                fill_color=OTHER_COL, fill_opacity=0.12).move_to([4.5, 0.55, 0])
        g_sw_lbl = T("OFF", size=22, color=OTHER_COL, weight=BOLD).move_to(g_sw.get_center())

        self.add(badge, stag, teal_box, gray_box, teal_head, gray_head, chrom_t, chrom_g)

        self.at("a cree driver")
        drv_lbl = T("Cre driver", size=26, color=DNA_COL, weight=BOLD).next_to(drv_strip, UP, buff=0.25)
        self.play(FadeIn(drv_g), FadeIn(drv_lbl), run_time=0.6)

        self.at("behind a dna switch")
        self.play(FadeIn(g_sw), FadeIn(g_sw_lbl), run_time=0.45)

        self.at("meant for one cell type")
        # Toggle switch ON in TEAL cell, produce GREEN Cre enzyme (no overlapping text)
        on_lbl = T("ON", size=22, color=BG, weight=BOLD).move_to(sw_box.get_center())
        cre_enz = make_cre_enzyme(scale=0.65, color=CRE_COL).move_to([-0.55, -0.35, 0])
        cre_enz_lbl = T("Cre", size=26, color=CRE_COL, weight=BOLD).next_to(cre_enz, RIGHT, buff=0.18)
        self.play(FadeOut(sw_lbl), sw_box.animate.set_fill(CHOSEN_COL, opacity=0.95), run_time=0.25)
        self.play(
            FadeIn(on_lbl),
            FadeIn(cre_enz, shift=DOWN * 0.4),
            FadeIn(cre_enz_lbl),
            run_time=0.55,
        )

        self.at("cree cuts out")
        # Clear switch panel cleanly before the cut
        self.remove(on_lbl)
        self.play(FadeOut(drv_g), FadeOut(drv_lbl), FadeOut(cre_enz_lbl), run_time=0.4)
        # Move Cre down to bring the two YELLOW loxP chevrons together
        mid = chrom_t.gene.get_center()
        self.play(
            cre_enz.animate.move_to(mid + UP * 0.15),
            chrom_t.chev_l.animate.move_to(mid + LEFT * 0.25),
            chrom_t.chev_r.animate.move_to(mid + RIGHT * 0.25),
            run_time=0.6,
        )
        # Loop out BLUE gene + 1 YELLOW chevron as a closed circle
        exc_ring = Circle(radius=0.56, stroke_color=GENE_COL, stroke_width=10, fill_opacity=0)
        exc_lox = make_chevron(height=0.34, color=LOX_COL).move_to(exc_ring.get_top())
        exc_loop = VGroup(exc_ring, exc_lox).move_to(mid + UP * 0.65)
        self.play(
            FadeOut(chrom_t.gene),
            FadeOut(chrom_t.chev_r),
            FadeIn(exc_loop),
            run_time=0.45,
        )
        self.play(
            exc_loop.animate.shift(UP * 1.45 + RIGHT * 0.9).rotate(0.7).set_opacity(0.0),
            FadeOut(cre_enz),
            run_time=0.7,
        )

        self.at("rejoins the dna")
        rejoined = make_chromosome(width=6.0, height=0.28, deleted=True).move_to(mid)
        self.play(
            ReplacementTransform(VGroup(chrom_t.strip, chrom_t.chev_l), rejoined),
            run_time=0.6,
        )

        self.at("leaving one lox")
        one_lbl = T("1 loxP left", size=26, color=LOX_COL, weight=BOLD).next_to(rejoined.chev_single, UP, buff=0.25)
        self.play(FadeIn(one_lbl), run_time=0.45)

        self.at("conditional knockout")
        ko_lbl = T("conditional knockout", size=30, color=CHOSEN_COL, weight=BOLD).next_to(rejoined, DOWN, buff=0.45)
        self.play(FadeIn(ko_lbl), run_time=0.5)
        self.finish()


# =============================================================================
# Scene 5: High school — Uses (three small labeled containers)
# =============================================================================
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        # Rejoined chromosome shrinks to a small emblem at top center
        emblem = make_chromosome(width=3.6, height=0.18, deleted=True).move_to([0.3, 2.35, 0])
        self.add(badge, stag, emblem)

        # 1. Neuroscientist: culture dish holding simple neurons
        dish1 = Circle(radius=1.05, stroke_color=CHOSEN_COL, stroke_width=3,
                       fill_color="#1A222D", fill_opacity=0.9).move_to([-3.8, -0.35, 0])
        n_group = VGroup()
        for ox, oy in [(-0.35, 0.25), (0.35, -0.2), (-0.1, -0.38)]:
            soma = Dot(dish1.get_center() + np.array([ox, oy, 0]), radius=0.13, color=CHOSEN_COL)
            ax1 = Line(soma.get_center(), soma.get_center() + np.array([0.38, 0.22, 0]), color=CHOSEN_COL, stroke_width=2.5)
            ax2 = Line(soma.get_center(), soma.get_center() + np.array([-0.32, 0.26, 0]), color=CHOSEN_COL, stroke_width=2.5)
            n_group.add(ax1, ax2, soma)
        lbl1 = T("neuroscientist", size=26, color=TEXT, weight=BOLD).next_to(dish1, DOWN, buff=0.3)
        c1 = VGroup(dish1, n_group, lbl1)

        # 2. Cancer biologist: dish holding small tissue slice with marked cells
        dish2 = Circle(radius=1.05, stroke_color=WARN_COL, stroke_width=3,
                       fill_color="#1A222D", fill_opacity=0.9).move_to([0.0, -0.35, 0])
        mini_slice = make_tissue_slice(center=dish2.get_center(), scale=0.25, show_gene=False)
        lbl2 = T("cancer biologist", size=26, color=TEXT, weight=BOLD).next_to(dish2, DOWN, buff=0.3)
        c2 = VGroup(dish2, mini_slice, lbl2)

        # 3. Immunologist: test tube holding round immune cells
        tube_body = RoundedRectangle(corner_radius=0.35, width=1.1, height=2.2,
                                     stroke_color=GENE_COL, stroke_width=3,
                                     fill_color="#1A222D", fill_opacity=0.9).move_to([3.8, -0.35, 0])
        imm_cells = VGroup(*[
            Circle(radius=0.14, fill_color=CHOSEN_COL, fill_opacity=0.8,
                   stroke_color=GENE_COL, stroke_width=2).move_to(tube_body.get_center() + np.array([ox, oy, 0]))
            for ox, oy in [(-0.2, -0.55), (0.2, -0.35), (-0.15, -0.05), (0.18, 0.25), (-0.05, 0.55)]
        ])
        lbl3 = T("immunologist", size=26, color=TEXT, weight=BOLD).next_to(tube_body, DOWN, buff=0.3)
        c3 = VGroup(tube_body, imm_cells, lbl3)

        self.at("neuroscientists")
        self.play(FadeIn(c1, scale=0.85), run_time=0.55)
        self.play(dish1.animate.scale(1.08), rate_func=there_and_back, run_time=0.45)

        self.at("cancer biologists")
        self.play(FadeIn(c2, scale=0.85), run_time=0.55)
        self.play(dish2.animate.scale(1.08), rate_func=there_and_back, run_time=0.45)

        self.at("immunologists")
        self.play(FadeIn(c3, scale=0.85), run_time=0.55)
        self.play(tube_body.animate.scale(1.08), rate_func=there_and_back, run_time=0.45)
        self.finish()


# =============================================================================
# Scene 6: College — DNA test readout
# =============================================================================
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Starts on High school for hop to College!
        stag = scope_tag("schematic")

        # Carried tissue slice at left
        slice_g = make_tissue_slice(center=[-4.0, -0.65, 0], scale=0.58, show_gene=True)
        # Empty vertical BLUE readout bar at right (ValueTracker driven)
        sig = ValueTracker(0.0)
        bar = make_readout_bar(sig, x=4.0, y_bot=-1.95, width=1.2, height=3.4,
                               label="intact DNA", show_ref=False, color=GENE_COL)

        self.add(badge, stag, slice_g, bar)

        self.at("how do you")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("dna test")
        test_box = RoundedRectangle(corner_radius=0.18, width=2.55, height=1.22,
                                    stroke_color=GENE_COL, stroke_width=3,
                                    fill_color="#1D2633", fill_opacity=0.95).move_to([0.2, -0.65, 0])
        test_lbl = T("DNA test", size=28, color=TEXT, weight=BOLD).move_to(test_box.get_center())
        arr = Arrow(test_box.get_right() + RIGHT * 0.1, [3.25, -0.65, 0], color=GENE_COL, stroke_width=4, buff=0)
        self.play(FadeIn(test_box), FadeIn(test_lbl), GrowArrow(arr), run_time=0.55)

        self.at("every intact cell")
        # Three intact chromosomes drop onto the top slot of the DNA test box; each raises bar by 1/3
        for k in range(3):
            c = make_chromosome(width=1.9, gene_w=0.65, height=0.16, floxed=True).move_to([0.2, 1.55, 0])
            self.add(c)
            self.play(c.animate.move_to(test_box.get_top() + UP * 0.16), run_time=0.42)
            self.play(FadeOut(c, scale=0.6), sig.animate.set_value((k + 1) / 3.0), run_time=0.45)

        self.at("deleted cells add none")
        # Two rejoined chromosomes with NO blue gene drop onto the top slot; bar does NOT move
        for _ in range(2):
            d = make_chromosome(width=1.9, height=0.16, deleted=True).move_to([0.2, 1.55, 0])
            self.add(d)
            self.play(d.animate.move_to(test_box.get_top() + UP * 0.16), run_time=0.42)
            self.play(FadeOut(d, scale=0.6), run_time=0.28)

        self.at("percent of untouched tissue")
        ref_y = -1.95 + 3.4
        ref_line = DashedLine([4.0 - 1.15, ref_y, 0], [4.0 + 1.15, ref_y, 0],
                              color=DNA_COL, stroke_width=3, dash_length=0.14)
        ref_lbl = T("untouched tissue = 100%", size=22, color=DNA_COL).next_to(ref_line, UP, buff=0.12).shift(LEFT * 0.15)
        self.play(
            bar.top_lbl.animate.next_to(ref_lbl, UP, buff=0.16),
            Create(ref_line),
            FadeIn(ref_lbl),
            run_time=0.55,
        )
        self.finish()


# =============================================================================
# Scene 7: College — Predict (10x10 grid)
# =============================================================================
def _build_predict_world():
    badge = level_badge(2)
    stag = scope_tag("schematic")
    grid = make_grid_10x10(center=(-3.25, -0.52, 0), cell_size=0.36, buff=0.06, deleted_teal=True)
    g_lbl = T("100 cells (schematic)", size=26, color=TEXT, weight=BOLD).next_to(grid, UP, buff=0.18)
    t_lbl = T("20 chosen cells", size=24, color=CHOSEN_COL, weight=BOLD).next_to(grid.teal_cells, RIGHT, buff=0.26)
    # Readout bar hidden behind '?'
    bar_frame = Rectangle(width=1.25, height=3.4, stroke_color=GREY, stroke_width=2.5,
                          fill_color="#1A2029", fill_opacity=0.95).move_to([4.15, -0.25, 0])
    ref_line = DashedLine([4.15 - 1.05, 1.45, 0], [4.15 + 1.05, 1.45, 0],
                          color=DNA_COL, stroke_width=3, dash_length=0.14)
    ref_lbl = T("untouched tissue = 100%", size=22, color=DNA_COL).next_to(ref_line, UP, buff=0.12)
    q_mark = T("?", size=64, color=GOLD, weight=BOLD).move_to(bar_frame.get_center())
    return VGroup(badge, stag, grid, g_lbl, t_lbl, bar_frame, ref_line, ref_lbl, q_mark)


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        grid = make_grid_10x10(center=(-3.25, -0.52, 0), cell_size=0.36, buff=0.06, deleted_teal=False)
        g_lbl = T("100 cells (schematic)", size=26, color=TEXT, weight=BOLD).next_to(grid, UP, buff=0.18)
        t_lbl = T("20 chosen cells", size=24, color=CHOSEN_COL, weight=BOLD).next_to(grid.teal_cells, RIGHT, buff=0.26)

        sig = ValueTracker(1.0)
        bar = make_readout_bar(sig, x=4.15, y_bot=-1.95, width=1.25, height=3.4,
                               label="intact DNA", show_ref=True, color=GENE_COL, show_value=True)

        self.add(badge, stag, grid, g_lbl, bar)
        self.at("20 are the chosen")
        self.play(FadeIn(t_lbl), grid.teal_cells.animate.set_stroke(GOLD, width=2.8), run_time=0.55)
        self.play(grid.teal_cells.animate.set_stroke(CHOSEN_COL, width=1.8), run_time=0.3)

        self.at("deletes it in all 20")
        # GREEN Cre sweeps across the 2 TEAL rows removing all 20 BLUE dots; hide bar behind '?'
        cre_sweep = make_cre_enzyme(scale=0.52, color=CRE_COL).move_to(grid.teal_cells.get_left() + LEFT * 0.42)
        q_cover = Rectangle(width=1.25, height=3.4, stroke_color=GREY, stroke_width=2.5,
                            fill_color="#1A2029", fill_opacity=0.98).move_to([4.15, -0.25, 0])
        q_mark = T("?", size=64, color=GOLD, weight=BOLD).move_to(q_cover.get_center())
        self.play(
            FadeIn(cre_sweep),
            FadeIn(q_cover),
            FadeIn(q_mark),
            FadeOut(bar.val_txt),
            FadeOut(bar.top_lbl),
            run_time=0.35,
        )
        self.play(
            cre_sweep.animate.move_to(grid.teal_cells.get_right() + LEFT * 0.15),
            *[d.animate.set_opacity(0.0) for d in grid.teal_dots],
            run_time=1.0,
        )
        self.play(FadeOut(cre_sweep), run_time=0.25)

        self.at("what percent of signal")
        q_card = question_card("What percent of signal remains overall?", y=-3.12, size=28, max_w=9.8)
        self.play(FadeIn(q_card), run_time=0.45)
        self.finish()


# =============================================================================
# Scene 8: Silent Predict Pause (4.5 s)
# =============================================================================
class S08Pause(PredictPause):
    QUESTION = "What percent of signal remains overall?"
    CARD = {"y": -3.12, "size": 28, "max_w": 9.8}
    RING_AT = (5.8, -2.35, 0)
    SECONDS = 4.5

    def backdrop(self):
        return _build_predict_world()


# =============================================================================
# Scene 9: College — Answer (80%)
# =============================================================================
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        grid = make_grid_10x10(center=(-3.25, -0.52, 0), cell_size=0.36, buff=0.06, deleted_teal=True)
        g_lbl = T("100 cells (schematic)", size=26, color=TEXT, weight=BOLD).next_to(grid, UP, buff=0.18)
        t_lbl = T("20 chosen cells", size=24, color=CHOSEN_COL, weight=BOLD).next_to(grid.teal_cells, RIGHT, buff=0.26)

        sig = ValueTracker(0.8)
        bar = make_readout_bar(sig, x=4.15, y_bot=-1.95, width=1.25, height=3.4,
                               label="whole tissue", show_ref=True, color=GENE_COL, show_value=True)
        self.add(badge, stag, grid, g_lbl, t_lbl)

        self.at("80 percent")
        sig.set_value(0.0)
        self.add(bar)
        self.play(sig.animate.set_value(0.8), run_time=0.75)

        self.at("100 minus 20")
        eq1 = M("100 − 20 = 80", size=30, color=TEXT).move_to([1.15, 0.28, 0])
        g_box = SurroundingRectangle(grid.gray_cells, color=OTHER_COL, stroke_width=3, buff=0.06)
        self.play(FadeIn(eq1), Create(g_box), run_time=0.65)

        self.at("80 out of 100")
        eq2 = M("80 / 100 = 80%", size=30, color=GENE_COL).next_to(eq1, DOWN, buff=0.36)
        self.play(FadeIn(eq2), run_time=0.55)

        self.at("whole tissue can hide")
        self.play(
            grid.teal_cells.animate.set_stroke(GOLD, width=3.5),
            rate_func=there_and_back,
            run_time=0.85,
        )
        self.finish()


# =============================================================================
# Scene 9b: College — Sort chosen cells & control gene
# =============================================================================
class S09bColSort(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        grid = make_grid_10x10(center=(-3.25, -0.52, 0), cell_size=0.36, buff=0.06, deleted_teal=True)
        self.add(badge, stag, grid)

        tube = RoundedRectangle(corner_radius=0.35, width=1.6, height=2.4,
                                stroke_color=CHOSEN_COL, stroke_width=3,
                                fill_color="#1A222D", fill_opacity=0.92).move_to([-0.25, -0.25, 0])
        tube_lbl = T("sorted chosen cells", size=24, color=CHOSEN_COL, weight=BOLD).next_to(tube, DOWN, buff=0.22)

        sig_sort = ValueTracker(0.0)
        bar_sort = make_readout_bar(sig_sort, x=2.35, y_bot=-1.75, width=1.05, height=3.1,
                                    label="target gene", show_ref=True, ref_text="untouched = 100%",
                                    color=GENE_COL, show_value=True)

        sig_ctrl = ValueTracker(0.0)
        bar_ctrl = make_readout_bar(sig_ctrl, x=4.85, y_bot=-1.75, width=1.05, height=3.1,
                                    label="control gene", show_ref=False, color=DNA_COL, show_value=False)

        self.at("sort out the chosen")
        self.play(
            grid.gray_cells.animate.set_opacity(0.15),
            grid.gray_dots.animate.set_opacity(0.0),
            FadeIn(tube),
            run_time=0.55,
        )
        # Funnel the 20 empty TEAL cells into the sorted tube
        targets = []
        for idx, c in enumerate(grid.teal_cells):
            col = idx % 4
            row = idx // 4
            pos = tube.get_center() + np.array([(col - 1.5) * 0.28, -0.75 + row * 0.30, 0])
            targets.append(c.animate.scale(0.55).move_to(pos))
        self.play(*targets, run_time=0.9)
        self.play(FadeIn(tube_lbl), run_time=0.35)

        self.at("fall near zero")
        self.play(FadeIn(bar_sort), run_time=0.45)
        self.play(sig_sort.animate.set_value(0.03), run_time=0.55)

        self.at("second gene")
        self.play(FadeIn(bar_ctrl), run_time=0.4)

        self.at("dna is present")
        chk = T("✓ DNA present", size=24, color=DNA_COL, weight=BOLD).next_to(bar_ctrl.frame, DOWN, buff=0.18)
        self.play(sig_ctrl.animate.set_value(1.0), FadeIn(chk), run_time=0.7)
        self.finish()


# =============================================================================
# Scene 10: Graduate — Controls (floxed-only & Cre-only)
# =============================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Starts on College for hop to Graduate!
        stag = scope_tag("schematic")
        tp = TwoPanel("floxed-only", "Cre-only", colors=(LOX_COL, CRE_COL), top=1.6, bottom=-2.9, width=12.4, size=30)
        q_l = T("?", size=72, color=GOLD, weight=BOLD).move_to([-3.1, -0.9, 0])
        q_r = T("?", size=72, color=GOLD, weight=BOLD).move_to([3.1, -0.9, 0])
        self.add(badge, stag, tp, q_l, q_r)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # Bar trackers
        gl = ValueTracker(0.0)
        gr = ValueTracker(0.0)
        bar_l = make_readout_bar(gl, x=-1.75, y_bot=-2.25, width=0.85, height=2.3,
                                 label="growth", show_ref=True, ref_text="untouched",
                                 color=GROWTH_COL, show_value=False)
        bar_r = make_readout_bar(gr, x=4.55, y_bot=-2.25, width=0.85, height=2.3,
                                 label="growth", show_ref=True, ref_text="untouched",
                                 color=GROWTH_COL, show_value=False)

        # Cell cartoons inside each panel
        cell_l = Circle(radius=0.88, fill_color=CHOSEN_COL, fill_opacity=0.28,
                        stroke_color=CHOSEN_COL, stroke_width=3).move_to([-4.35, -1.05, 0])
        chr_l = make_chromosome(width=1.45, gene_w=0.52, height=0.15, floxed=True).move_to(cell_l.get_center())
        no_cre = T("no Cre", size=24, color=GREY, weight=BOLD).next_to(cell_l, UP, buff=0.18)

        cell_r = Circle(radius=0.88, fill_color=CHOSEN_COL, fill_opacity=0.28,
                        stroke_color=CHOSEN_COL, stroke_width=3).move_to([1.90, -1.05, 0])
        chr_r = make_chromosome(width=1.45, gene_w=0.52, height=0.15, floxed=False).move_to(cell_r.get_center())
        cre_r = make_cre_enzyme(scale=0.35, color=CRE_COL).move_to(cell_r.get_center() + UP * 0.48)
        cre_r_lbl = T("no tags", size=24, color=GREY, weight=BOLD).next_to(cell_r, UP, buff=0.18)

        self.at("measure cell growth")
        self.play(FadeOut(q_l), FadeOut(q_r), FadeIn(bar_l), FadeIn(bar_r), run_time=0.55)

        self.at("floxed only cells")
        self.play(FadeIn(cell_l), FadeIn(chr_l), FadeIn(no_cre), run_time=0.55)

        self.at("cre only cells")
        self.play(FadeIn(cell_r), FadeIn(chr_r), FadeIn(cre_r), FadeIn(cre_r_lbl), run_time=0.55)

        self.at("both should grow")
        self.play(gl.animate.set_value(0.75), gr.animate.set_value(0.75), run_time=0.8)

        self.at("if either differs")
        # Dashed RED bars showing changed growth (one shorter, one taller)
        chg_l = DashedVMobject(Rectangle(width=0.78, height=1.05, stroke_color=WARN_COL, stroke_width=3.5), num_dashes=16)
        chg_l.move_to([-1.75, -2.25 + 1.05 / 2, 0])
        chg_r = DashedVMobject(Rectangle(width=0.78, height=2.25, stroke_color=WARN_COL, stroke_width=3.5), num_dashes=22)
        chg_r.move_to([4.55, -2.25 + 2.25 / 2, 0])
        lbl_cl = T("changed growth", size=22, color=WARN_COL, weight=BOLD).next_to(bar_l.frame, DOWN, buff=0.12)
        lbl_cr = T("changed growth", size=22, color=WARN_COL, weight=BOLD).next_to(bar_r.frame, DOWN, buff=0.12)
        self.play(Create(chg_l), Create(chg_r), FadeIn(lbl_cl), FadeIn(lbl_cr), run_time=0.75)
        self.finish()


# =============================================================================
# Scene 11: Graduate — Extra & missed deletion limits
# =============================================================================
class S11GradLimit(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        slice_g = make_tissue_slice(center=[0.45, -0.25, 0], scale=0.82, show_gene=True,
                                    teal_deleted_indices=(0, 1, 2))
        self.add(badge, stag, slice_g)

        self.at("extra cells")
        # Highlight two grey cells at top-right and delete their BLUE gene bars to match extra deletion
        self.play(
            slice_g.gray_cells[0].animate.set_stroke(WARN_COL, width=4.0),
            slice_g.gray_genes[0].animate.set_fill(GENE_COL, opacity=0.0),
            run_time=0.6,
        )
        self.play(
            slice_g.gray_cells[1].animate.set_stroke(WARN_COL, width=4.0),
            slice_g.gray_genes[1].animate.set_fill(GENE_COL, opacity=0.0),
            run_time=0.6,
        )

        self.at("a deletion is permanent")
        # Single early ancestor at left briefly holds GREEN Cre and loses BLUE gene
        anc = Circle(radius=0.38, fill_color=OTHER_COL, fill_opacity=0.5,
                     stroke_color=DNA_COL, stroke_width=2.5).move_to([-5.35, -0.25, 0])
        anc_gene = RoundedRectangle(corner_radius=0.04, width=0.30, height=0.12,
                                    fill_color=GENE_COL, fill_opacity=1.0, stroke_width=0).move_to(anc.get_center())
        anc_cre = make_cre_enzyme(scale=0.38, color=CRE_COL).move_to([-5.35, 1.05, 0])
        self.play(FadeIn(anc), FadeIn(anc_gene), FadeIn(anc_cre), run_time=0.55)
        self.play(anc_cre.animate.move_to(anc.get_center() + UP * 0.42), run_time=0.85)

        self.at("early ancestor")
        self.play(FadeOut(anc_gene, scale=0.5), run_time=0.55)
        self.play(FadeOut(anc_cre), anc.animate.set_stroke(WARN_COL, width=3.5), run_time=0.65)

        self.at("descendants of other types")
        # Divide into a small branching family of RED-outlined GREY cells (well left of tissue slice)
        desc = VGroup()
        lines = VGroup()
        for oy in (-0.82, 0.0, 0.82):
            pos = np.array([-3.75, -0.25 + oy, 0])
            ln = Line(anc.get_right(), pos + LEFT * 0.28, color=WARN_COL, stroke_width=2.5)
            d = Circle(radius=0.28, fill_color=OTHER_COL, fill_opacity=0.45,
                       stroke_color=WARN_COL, stroke_width=3).move_to(pos)
            lines.add(ln)
            desc.add(d)
        extra_lbl = T("extra deletion", size=24, color=WARN_COL, weight=BOLD).next_to(desc, DOWN, buff=0.22)
        self.play(Create(lines), FadeIn(desc), FadeIn(extra_lbl), run_time=0.85)

        self.at("miscells")
        # Ring the missed TEAL cells (indices 3, 4) that still keep intact BLUE dots
        missed_rings = VGroup(*[
            DashedVMobject(Circle(radius=0.40, stroke_color=WARN_COL, stroke_width=3.5).move_to(slice_g.teal_cells[i].get_center()), num_dashes=14)
            for i in (3, 4)
        ])
        missed_lbl = T("missed deletion", size=24, color=WARN_COL, weight=BOLD).next_to(slice_g.outer, DOWN, buff=0.22)
        self.play(Create(missed_rings), FadeIn(missed_lbl), run_time=0.65)

        self.at("testing each cell")
        # Clear extra-deletion tree & missed rings; bring in two tubes + DNA test box + schematic partial bars
        # Bar fractions match the tissue slice directly: chosen = 2/5 (40%), other = 8/10 (80%), no invented numbers shown
        tube_ch = RoundedRectangle(corner_radius=0.18, width=0.65, height=1.05,
                                   stroke_color=CHOSEN_COL, stroke_width=2.5,
                                   fill_color=CHOSEN_COL, fill_opacity=0.22).move_to([-0.85, 0.55, 0])
        tube_ch_lbl = T("chosen", size=22, color=CHOSEN_COL, weight=BOLD).next_to(tube_ch, UP, buff=0.12)
        tube_ot = RoundedRectangle(corner_radius=0.18, width=0.65, height=1.05,
                                   stroke_color=OTHER_COL, stroke_width=2.5,
                                   fill_color=OTHER_COL, fill_opacity=0.22).move_to([-0.85, -1.05, 0])
        tube_ot_lbl = T("other", size=22, color=OTHER_COL, weight=BOLD).next_to(tube_ot, DOWN, buff=0.12)
        tubes_g = VGroup(tube_ch, tube_ch_lbl, tube_ot, tube_ot_lbl)

        test_box = RoundedRectangle(corner_radius=0.16, width=1.9, height=1.05,
                                    stroke_color=GENE_COL, stroke_width=3,
                                    fill_color="#1D2633", fill_opacity=0.95).move_to([1.3, -0.25, 0])
        test_lbl = T("DNA test", size=24, color=TEXT, weight=BOLD).move_to(test_box.get_center())
        arr_ch = Arrow(tube_ch.get_right() + RIGHT * 0.06, test_box.get_left() + UP * 0.22 + LEFT * 0.06,
                       color=CHOSEN_COL, stroke_width=3, buff=0)
        arr_ot = Arrow(tube_ot.get_right() + RIGHT * 0.06, test_box.get_left() + DOWN * 0.22 + LEFT * 0.06,
                       color=OTHER_COL, stroke_width=3, buff=0)
        arr_out = Arrow(test_box.get_right() + RIGHT * 0.06, [3.15, -0.25, 0],
                        color=GENE_COL, stroke_width=3, buff=0)

        c_val = ValueTracker(0.0)
        o_val = ValueTracker(0.0)
        b_ch = make_readout_bar(c_val, x=3.85, y_bot=-1.75, width=0.80, height=2.5,
                                label="chosen", show_ref=True, ref_text="100%", color=GENE_COL, show_value=False)
        b_ot = make_readout_bar(o_val, x=5.35, y_bot=-1.75, width=0.80, height=2.5,
                                label="other", show_ref=True, ref_text="100%", color=GENE_COL, show_value=False)
        self.play(
            FadeOut(anc), FadeOut(lines), FadeOut(desc), FadeOut(extra_lbl),
            FadeOut(missed_rings), FadeOut(missed_lbl),
            slice_g.animate.scale(0.68).move_to([-4.05, -0.25, 0]),
            FadeIn(tubes_g),
            FadeIn(test_box), FadeIn(test_lbl),
            GrowArrow(arr_ch), GrowArrow(arr_ot), GrowArrow(arr_out),
            FadeIn(b_ch), FadeIn(b_ot),
            run_time=0.65,
        )
        self.play(c_val.animate.set_value(2.0 / 5.0), o_val.animate.set_value(8.0 / 10.0), run_time=0.85)
        self.finish()


# =============================================================================
# Scene 12: Graduate — Other methods powered by Cre-lox
# =============================================================================
class S12GradMethods(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        # Small Cre + loxP emblem at left
        emblem = VGroup(
            make_cre_enzyme(scale=0.55, color=CRE_COL),
            make_chevron(height=0.45, color=LOX_COL),
        ).arrange(RIGHT, buff=0.14).move_to([-5.0, -0.35, 0])
        self.add(badge, stag, emblem)

        # 1. Lineage tracing: branching tree of cells with persistent PINK reporter mark
        t_root = Circle(radius=0.22, fill_color=REPORTER_COL, fill_opacity=0.9, stroke_color=TEXT, stroke_width=2).move_to([-2.4, 0.85, 0])
        t_l1 = Circle(radius=0.20, fill_color=REPORTER_COL, fill_opacity=0.9, stroke_color=TEXT, stroke_width=2).move_to([-3.0, 0.0, 0])
        t_r1 = Circle(radius=0.20, fill_color=REPORTER_COL, fill_opacity=0.9, stroke_color=TEXT, stroke_width=2).move_to([-1.8, 0.0, 0])
        t_ll = Circle(radius=0.18, fill_color=REPORTER_COL, fill_opacity=0.9, stroke_color=TEXT, stroke_width=2).move_to([-3.3, -0.78, 0])
        t_lr = Circle(radius=0.18, fill_color=REPORTER_COL, fill_opacity=0.9, stroke_color=TEXT, stroke_width=2).move_to([-2.7, -0.78, 0])
        t_rl = Circle(radius=0.18, fill_color=REPORTER_COL, fill_opacity=0.9, stroke_color=TEXT, stroke_width=2).move_to([-2.1, -0.78, 0])
        t_rr = Circle(radius=0.18, fill_color=REPORTER_COL, fill_opacity=0.9, stroke_color=TEXT, stroke_width=2).move_to([-1.5, -0.78, 0])
        tree_lines = VGroup(
            Line(t_root.get_bottom(), t_l1.get_top(), color=REPORTER_COL, stroke_width=2.5),
            Line(t_root.get_bottom(), t_r1.get_top(), color=REPORTER_COL, stroke_width=2.5),
            Line(t_l1.get_bottom(), t_ll.get_top(), color=REPORTER_COL, stroke_width=2.5),
            Line(t_l1.get_bottom(), t_lr.get_top(), color=REPORTER_COL, stroke_width=2.5),
            Line(t_r1.get_bottom(), t_rl.get_top(), color=REPORTER_COL, stroke_width=2.5),
            Line(t_r1.get_bottom(), t_rr.get_top(), color=REPORTER_COL, stroke_width=2.5),
        )
        m1_lbl = T("lineage\ntracing", size=24, color=REPORTER_COL, weight=BOLD).move_to([-2.4, -1.65, 0])
        m1 = VGroup(tree_lines, t_root, t_l1, t_r1, t_ll, t_lr, t_rl, t_rr, m1_lbl)

        # 2. Timed deletion (CreER): capsule + clock dial
        cap = RoundedRectangle(corner_radius=0.22, width=0.95, height=0.42,
                               fill_color=GOLD, fill_opacity=0.85, stroke_color=TEXT, stroke_width=2).move_to([0.9, 0.55, 0])
        cre_er = make_cre_enzyme(scale=0.40, color=CRE_COL).move_to([0.9, 0.55, 0]).shift(LEFT * 0.72)
        clk = Circle(radius=0.55, stroke_color=TEXT, stroke_width=3, fill_color="#1A222D", fill_opacity=0.9).move_to([0.9, -0.45, 0])
        hand = Line(clk.get_center(), clk.get_center() + UP * 0.42, color=GOLD, stroke_width=4)
        m2_lbl = T("timed deletion\n(CreER)", size=24, color=GOLD, weight=BOLD).move_to([0.9, -1.65, 0])
        m2 = VGroup(cre_er, cap, clk, hand, m2_lbl)

        # 3. Intersectional targeting (Flp): overlapping GREEN & ORANGE circles
        v_cre = Circle(radius=0.72, fill_color=CRE_COL, fill_opacity=0.32,
                       stroke_color=CRE_COL, stroke_width=3).move_to([3.85, -0.05, 0])
        v_flp = Circle(radius=0.72, fill_color=FLP_COL, fill_opacity=0.32,
                       stroke_color=FLP_COL, stroke_width=3).move_to([4.75, -0.05, 0])
        v_both = Intersection(v_cre, v_flp, fill_color=GOLD, fill_opacity=0.72, stroke_color=TEXT, stroke_width=2)
        v_l_cre = T("Cre", size=22, color=CRE_COL, weight=BOLD).next_to(v_cre, UP, buff=0.14).shift(LEFT * 0.25)
        v_l_flp = T("Flp", size=22, color=FLP_COL, weight=BOLD).next_to(v_flp, UP, buff=0.14).shift(RIGHT * 0.25)
        m3_lbl = T("intersectional\n(Flp)", size=24, color=FLP_COL, weight=BOLD).move_to([4.3, -1.65, 0])
        m3 = VGroup(v_cre, v_flp, v_both, v_l_cre, v_l_flp, m3_lbl)

        self.at("lineage tracing")
        self.play(FadeIn(m1, scale=0.88), run_time=0.6)

        self.at("time deletion")
        self.play(FadeIn(m2, scale=0.88), run_time=0.5)
        self.play(Rotate(hand, angle=-TAU * 0.5, about_point=clk.get_center()), run_time=0.65)

        self.at("intersectional targeting")
        self.play(FadeIn(m3, scale=0.88), run_time=0.65)
        self.finish()


# =============================================================================
# Scene 13: Close — Full HopLadder fills in sequence beside mapped tissue
# =============================================================================
class S13Close(SpokenScene):
    def construct(self):
        stag = scope_tag("schematic")
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.72,
            y_bottom=-2.45,
            spacing=1.35,
            text_w=4.4,
            hex_h=0.72,
            level_size=24,
            title_size=25,
            note_size=22,
        )
        # Mapped tissue slice at right: most TEAL deleted + 2 RED-outlined GREY 'extra deletion'
        # at top-right (indices 0, 1, matching s11_grad_limit) + 2 missed TEAL cells keeping BLUE gene bars
        slice_g = make_tissue_slice(
            center=[3.6, -0.15, 0],
            scale=0.76,
            show_gene=True,
            teal_deleted_indices=(0, 1, 2),
            extra_del_indices=(0, 1),
        )
        self.add(lad, slice_g, stag)

        r0 = lad.fill(0, "Marked DNA can be removed")
        r1 = lad.fill(1, "Cre driver directs\nCre production")
        r2 = lad.fill(2, "Separate cells to test deletion")
        r3 = lad.fill(3, "Check controls and\nactual targeting")

        self.at("cre")
        self.play(FadeIn(r0, shift=RIGHT * 0.15), run_time=0.45)

        self.at("deletes")
        self.play(FadeIn(r1, shift=RIGHT * 0.15), run_time=0.45)

        self.at("gene")
        self.play(FadeIn(r2, shift=RIGHT * 0.15), run_time=0.45)

        self.at("cre", nth=1)
        self.play(FadeIn(r3, shift=RIGHT * 0.15), run_time=0.45)
        self.finish()


# =============================================================================
# Scene 14: Standard End Card
# =============================================================================
class S14End(EndCard):
    LINE = "Cre-lox deletes a tagged gene wherever Cre acts, so check where that really was."
