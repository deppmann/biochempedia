# =============================================================================
# Bulk RNA-seq, From Messages to Counts (method-rna-seq-ladder)
# =============================================================================
#
# COLOUR MAP (one colour per concept, kept identical from s00 through s13):
#   C_GRAY   = "#8C96A5"  neutral tissue outlines, cell polygons, genome track,
#                         gene bars, leftover cell DNA scraps
#   C_TEAL   = TEAL       RNA messages, mRNA strands, RNA order slips,
#                         synthetic RNAs, RNA pool
#   C_CDNA   = "#F4F6F9"  physical cDNA strands and their cut fragments (WHITE)
#   C_AMBER  = "#F2B138"  digital read records (A/C/G/T letter tiles, distinct
#                         from WHITE fragments) and read-count bars
#   C_GENE_A = "#5DA9E9"  name tag / accent for Gene A only (BLUE)
#   C_GENE_B = "#B388EB"  name tag / accent for Gene B only (PURPLE)
#   C_GREEN  = GREEN      expected control result / close match
#   C_RED    = RED        flagged contamination, bias, or cell loss
#   GOLD     = GOLD       ladder level badge current rung & level name ONLY
#                         (plus title/end card rule and predict countdown ring)
#   TEXT     = TEXT       all readable labels and titles (never grey/dim)
#
# WORLD CARRIED ACROSS SCENES:
#   A schematic slice of tissue (packed cell polygons, no body/animal) zooms
#   into one cell's horizontal GRAY genome track carrying neutral GRAY gene bars.
#   From there, the pipeline carries forward left-to-right: tissue -> sample tube
#   with pooled TEAL mRNA -> enzyme copying TEAL RNA to WHITE cDNA -> sequencer
#   slot cutting cDNA and outputting AMBER letter-tile reads -> genome track
#   accumulating AMBER count bars -> Gene A vs Gene B worked example -> controls
#   and limits -> full HopLadder beside the tissue and abundance bars.
#
# PER-SCENE CHANGE SUMMARY (what moves, and what it is computed from):
#   s00_g7_hook      Tissue slice zooms into one cell's genome track; TEAL slips
#                    populate 3 genes in unequal counts (1, 5, 14) with a '?' chip.
#   s01_title        Standard TitleCard ("Methods Library" / film title).
#   s02_g7_analogy   Tissue shrinks left; slips become order slips; two stacks
#                    grow via ValueTrackers to 10 and 1,000; fixed-seed RNG (seed 7)
#                    scoop draws 40 slips and live-tallies each gene's hits.
#   s03_hs_cdna      Hex hops to High school; tissue drops into tube, cells open,
#                    TEAL mRNA pools; enzyme glides along template laying WHITE
#                    cDNA driven by a ValueTracker; cDNA glides to sequencer slot.
#   s04_hs_reads     cDNA strands break into short WHITE pieces entering sequencer;
#                    AMBER A/C/G/T read tiles appear on screen; reads slide along
#                    the genome track, snap to matching genes, and grow AMBER bars.
#   s05_hs_uses      From the AMBER bars, 3 labeled objects appear one per clause
#                    (slide/tumor, branching bud, capsule/dish), then genome returns.
#   s06_col_length   Hex hops to College; Gene A vs Gene B TEAL messages (1:4 exact
#                    length); WHITE cDNA cuts into 1 vs 4 pieces yielding 1 vs 4
#                    AMBER read tiles; formula appears.
#   s07_col_predict  Worked example rows grow smoothly: Gene A (1,000 bases, 100
#                    reads) and Gene B (4,000 bases, 200 reads); question card.
#   s08_pause        PredictPause holding exact s07 rows, formula and question.
#   s09_col_answer   Raw bars fade; new "Reads per 1,000 bases" panel builds;
#                    computed AMBER bars rise to 100 and 50 (exact 2:1) with bracket.
#   s10_grad_controls Hex hops to Graduate; (1) No-enzyme tube + DNA carryover
#                    read bar flagged RED; (2) equal-length synthetic RNAs (2:1)
#                    with GREEN matched output bars that skew RED for possible bias.
#   s11_grad_limits  (1) RNA pool level driven by ValueTracker rises on wider inflow,
#                    resets, rises on narrower outflow; (2) mRNA + '?' + dimmed
#                    protein icon; (3) tissue loses message-rich cells (RED),
#                    surviving cells keep TEAL counts, second equal-depth library
#                    AMBER bar drops.
#   s12_grad_enabled 3 quick clause objects in sequence: tagged single cells + reads,
#                    alternative splicing two-arrangement TEAL RNA, noncoding RNA
#                    emerging from a GRAY gene with no protein symbol.
#   s13_close        Corner badge expands into full HopLadder (here=3); 4 rung titles
#                    fill on cue beside the carried tissue and AMBER abundance bars.
#   s14_end          Standard EndCard with the take-home line word for word.
# =============================================================================

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# -----------------------------------------------------------------------------
# Colour constants (see COLOUR MAP above)
# -----------------------------------------------------------------------------
C_GRAY = "#8C96A5"
C_TEAL = TEAL
C_CDNA = "#F4F6F9"
C_AMBER = "#F2B138"
C_GENE_A = "#5DA9E9"
C_GENE_B = "#B388EB"
C_GREEN = GREEN
C_RED = RED

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# -----------------------------------------------------------------------------
# Level badge (shared by every spoken scene except hook/title/pause/end)
# -----------------------------------------------------------------------------
def level_badge(level_index):
    """Mini hop ladder inside x -6.3..-3.6, y 1.7..3.5 with level name in GOLD bold 32."""
    x = -5.92
    half = 0.20
    y0 = 1.98
    dy = 0.36
    top = y0 + 3 * dy

    rails = VGroup(*[
        Line([x + s * half, y0 - 0.14, 0], [x + s * half, top + 0.36, 0],
             color=TEXT, stroke_width=3)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y0 + i * dy, 0], [x + half, y0 + i * dy, 0],
             color=TEXT, stroke_width=3.5)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold = Line(
        [x - half * 0.85, y0 + level_index * dy, 0],
        [x + half * 0.85, y0 + level_index * dy, 0],
        color=GOLD, stroke_width=4.5,
    )
    gold.layout_ok = True

    hexm = hex_mascot(0.32)
    hexm.move_to([x, y0 + level_index * dy + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=28, color=GOLD, weight=BOLD)
    # Keep strictly inside x <= -3.6 and clear of rails
    max_w = -3.55 - (x + half + 0.16)
    if label.width > max_w:
        label.scale(max_w / label.width)
    label.move_to([x + half + 0.16, y0 + 1.5 * dy, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold, hexm, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hexm
    g.label = label
    g._x = x
    g._y0 = y0
    g._dy = dy
    g._half = half
    g._idx = level_index
    return g


def hop_badge(scene, badge, target_index, run_time=0.6):
    """Hop Hex up one rung on the mini badge, move gold, swap level name, scale pulse once."""
    old_idx = badge._idx
    badge._idx = target_index
    y_new = badge._y0 + target_index * badge._dy
    new_pos = np.array([badge._x, y_new + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[target_index], size=28, color=GOLD, weight=BOLD)
    max_w = -3.55 - (badge._x + badge._half + 0.16)
    if new_label.width > max_w:
        new_label.scale(max_w / new_label.width)
    new_label.move_to([badge._x + badge._half + 0.16, badge._y0 + 1.5 * badge._dy, 0], aligned_edge=LEFT)

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(new_pos),
        badge.gold.animate.move_to([badge._x, y_new, 0]),
        swap(badge.label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_label
    scene.play(
        badge.hex.animate.shift(DOWN * 0.04),
        rate_func=there_and_back,
        run_time=0.14,
    )


def tag_schematic(text="schematic", size=22):
    """Readable schematic tag in bottom-right safe corner (full opacity TEXT)."""
    t = T(text, size=size, color=TEXT)
    return t.move_to([6.2 - t.width / 2, -3.28, 0])


# -----------------------------------------------------------------------------
# Shared visual builders (carried world objects)
# -----------------------------------------------------------------------------
def make_tissue_slice(scale=1.0, seed=7, highlight_cell=None):
    """Schematic tissue slice: rounded GRAY outline packed with small cell polygons."""
    rng = np.random.default_rng(seed)
    # Outer organic contour (7-sided smooth polygon)
    angles = np.linspace(0, TAU, 10, endpoint=False)
    radii = np.array([1.75, 1.85, 1.72, 1.90, 1.78, 1.82, 1.74, 1.88, 1.76, 1.80])
    outer_pts = [np.array([r * np.cos(a) * 1.18, r * np.sin(a) * 0.92, 0])
                 for a, r in zip(angles, radii)]
    outline = Polygon(*outer_pts, stroke_color=C_GRAY, stroke_width=4,
                      fill_color=C_GRAY, fill_opacity=0.10)

    # Packed cell polygons arranged on a jittered hex-like grid inside
    cells = VGroup()
    centers = [
        (-1.15, 0.72), (-0.38, 0.85), (0.42, 0.78), (1.15, 0.56),
        (-1.35, -0.05), (-0.52, 0.05), (0.28, -0.02), (1.08, -0.18),
        (-1.02, -0.82), (-0.22, -0.88), (0.60, -0.78), (1.28, -0.68),
        (-0.08, 0.42), (0.72, 0.32), (-0.75, -0.45),
    ]
    for i, (cx, cy) in enumerate(centers):
        n_sides = int(rng.integers(5, 7))
        ang = np.linspace(0, TAU, n_sides, endpoint=False) + rng.uniform(0, 0.4)
        rad = rng.uniform(0.32, 0.40)
        pts = [np.array([cx + rad * np.cos(a), cy + rad * np.sin(a), 0]) for a in ang]
        stroke_c = TEXT if (highlight_cell is not None and i == highlight_cell) else C_GRAY
        sw = 3.5 if (highlight_cell is not None and i == highlight_cell) else 2.2
        fo = 0.22 if (highlight_cell is not None and i == highlight_cell) else 0.12
        cell = Polygon(*pts, stroke_color=stroke_c, stroke_width=sw,
                       fill_color=C_GRAY, fill_opacity=fo)
        cells.add(cell)

    g = VGroup(outline, cells)
    g.outline = outline
    g.cells = cells
    g.scale(scale)
    return g


def make_genome_track(width=8.6, n_genes=7, gene_widths=None, center=ORIGIN):
    """Horizontal GRAY genome track with neutral GRAY gene bars."""
    cx, cy, cz = center
    line = Line([cx - width / 2, cy, 0], [cx + width / 2, cy, 0],
                color=C_GRAY, stroke_width=5)
    if gene_widths is None:
        gene_widths = [0.65, 0.55, 0.80, 0.60, 0.72, 0.50, 0.68][:n_genes]
    n = len(gene_widths)
    span = width - 0.8
    xs = np.linspace(cx - span / 2, cx + span / 2, n)
    genes = VGroup()
    for x, gw in zip(xs, gene_widths):
        bar = RoundedRectangle(corner_radius=0.06, width=gw, height=0.28,
                               stroke_color=C_GRAY, stroke_width=2.5,
                               fill_color=C_GRAY, fill_opacity=0.35).move_to([x, cy, 0])
        genes.add(bar)
    g = VGroup(line, genes)
    g.line = line
    g.genes = genes
    return g


def make_order_slip(width=0.34, height=0.22, color=C_TEAL):
    """Small notched paper-like order slip representing one RNA message."""
    hw, hh = width / 2, height / 2
    pts = [
        [-hw, -hh, 0], [hw, -hh, 0], [hw, hh * 0.55, 0],
        [hw * 0.62, hh, 0], [-hw, hh, 0],
    ]
    poly = Polygon(*pts, stroke_color=color, stroke_width=1.8,
                   fill_color=color, fill_opacity=0.55)
    return poly


def make_rna_strand(length=1.4, color=C_TEAL, stroke=5, amp=0.06, waves=3.5):
    """Clean wavy TEAL line representing one RNA/mRNA strand (not a molecular structure)."""
    xs = np.linspace(-length / 2, length / 2, 48)
    ys = amp * np.sin(waves * TAU * (xs + length / 2) / max(length, 1e-4))
    m = VMobject(stroke_color=color, stroke_width=stroke)
    m.set_points_as_corners([np.array([x, y, 0]) for x, y in zip(xs, ys)])
    return m


def make_read_tile(letters="ACGT", tile_w=0.42, tile_h=0.44, size=22):
    """Digital AMBER read record: distinct letter tiles (A, C, G, T)."""
    g = VGroup()
    for i, ch in enumerate(letters):
        sq = RoundedRectangle(corner_radius=0.06, width=tile_w, height=tile_h,
                              stroke_color=C_AMBER, stroke_width=2.2,
                              fill_color=C_AMBER, fill_opacity=0.26)
        lt = M(ch, size=size, color=TEXT)
        sq.move_to([i * (tile_w + 0.04), 0, 0])
        lt.move_to(sq)
        g.add(VGroup(sq, lt))
    g.center()
    return g


def make_sequencer(width=2.2, height=1.8):
    """Compact schematic sequencer box with a slot and screen."""
    body = RoundedRectangle(corner_radius=0.16, width=width, height=height,
                            stroke_color=C_GRAY, stroke_width=3.5,
                            fill_color="#1D222D", fill_opacity=0.95)
    slot = RoundedRectangle(corner_radius=0.05, width=0.16, height=0.88,
                            stroke_color=C_CDNA, stroke_width=2.5,
                            fill_color="#141820", fill_opacity=1.0).move_to(body.get_left() + RIGHT * 0.22)
    screen = RoundedRectangle(corner_radius=0.08, width=width - 0.68, height=height - 0.62,
                              stroke_color=C_AMBER, stroke_width=2.2,
                              fill_color="#151922", fill_opacity=1.0).move_to(body.get_right() + LEFT * (0.20 + (width - 0.68) / 2) + UP * 0.08)
    lbl = T("sequencer", size=22, color=TEXT).next_to(body, DOWN, buff=0.14)
    g = VGroup(body, slot, screen, lbl)
    g.body = body
    g.slot = slot
    g.screen = screen
    g.lbl = lbl
    return g


def worked_example_panel(show_bars=True, show_formula=True):
    """Shared builder for s07_col_predict and s08_pause so the pause matches frame-for-frame."""
    g = VGroup()

    heading = T("Schematic worked example", size=30, color=TEXT, weight=BOLD).move_to([0.0, 2.55, 0])
    g.add(heading)

    if show_formula:
        eq = T("reads ÷ thousands of bases", size=24, color=C_AMBER, weight=BOLD).move_to([0.0, 1.98, 0])
        note = T("Equal sampling assumed", size=22, color=TEXT).move_to([0.0, 1.50, 0])
        g.add(eq, note)

    # Row A: Gene A (1,000 bases, 100 reads)
    tag_a = boxed_label("Gene A", color=C_GENE_A, size=26, box=(1.8, 0.58), pad=0.14)
    tag_a.move_to([-4.6, 0.35, 0])
    strand_a = make_rna_strand(length=1.15, color=C_TEAL, stroke=6, amp=0.05, waves=2.5)
    strand_a.move_to([-3.25 + 1.15 / 2, 0.35, 0])
    len_a = T("1,000 bases", size=24, color=TEXT).next_to(strand_a, UP, buff=0.16)
    len_a.align_to(strand_a, LEFT)

    bar_a_base = np.array([3.3, -0.15, 0])
    bar_a = Rectangle(width=1.1, height=0.80, stroke_color=C_AMBER, stroke_width=2.5,
                      fill_color=C_AMBER, fill_opacity=0.65)
    bar_a.move_to(bar_a_base + UP * 0.40)
    lbl_a = T("100 reads", size=24, color=C_AMBER, weight=BOLD).next_to(bar_a, RIGHT, buff=0.22)

    # Row B: Gene B (4,000 bases = EXACT 4x length of A, 200 reads = EXACT 2x height of A)
    tag_b = boxed_label("Gene B", color=C_GENE_B, size=26, box=(1.8, 0.58), pad=0.14)
    tag_b.move_to([-4.6, -1.45, 0])
    strand_b = make_rna_strand(length=4.60, color=C_TEAL, stroke=6, amp=0.05, waves=10.0)
    strand_b.move_to([-3.25 + 4.60 / 2, -1.45, 0])
    len_b = T("4,000 bases", size=24, color=TEXT).next_to(strand_b, UP, buff=0.16)
    len_b.align_to(strand_b, LEFT)

    bar_b_base = np.array([3.3, -2.05, 0])
    bar_b = Rectangle(width=1.1, height=1.60, stroke_color=C_AMBER, stroke_width=2.5,
                      fill_color=C_AMBER, fill_opacity=0.65)
    bar_b.move_to(bar_b_base + UP * 0.80)
    lbl_b = T("200 reads", size=24, color=C_AMBER, weight=BOLD).next_to(bar_b, RIGHT, buff=0.22)

    # Subtle baseline under each bar
    base_a = Line([2.65, -0.15, 0], [3.95, -0.15, 0], color=C_GRAY, stroke_width=2.5)
    base_b = Line([2.65, -2.05, 0], [3.95, -2.05, 0], color=C_GRAY, stroke_width=2.5)

    g.add(tag_a, strand_a, len_a, tag_b, strand_b, len_b, base_a, base_b)
    if show_bars:
        g.add(bar_a, lbl_a, bar_b, lbl_b)

    g.tag_a, g.strand_a, g.len_a, g.bar_a, g.lbl_a = tag_a, strand_a, len_a, bar_a, lbl_a
    g.tag_b, g.strand_b, g.len_b, g.bar_b, g.lbl_b = tag_b, strand_b, len_b, bar_b, lbl_b
    g.bar_a_base, g.bar_b_base = bar_a_base, bar_b_base
    g.heading = heading
    return g


# -----------------------------------------------------------------------------
# S00: Hook (Grade 7, NO level badge)
# -----------------------------------------------------------------------------
class S00G7Hook(SpokenScene):
    def construct(self):
        tissue = make_tissue_slice(scale=1.35, seed=7, highlight_cell=5)
        tissue.move_to([-1.6, 0.0, 0])
        tissue_lbl = T("tissue slice", size=28, color=TEXT).next_to(tissue, UP, buff=0.22)
        stag = tag_schematic("schematic")

        self.add(tissue, tissue_lbl, stag)
        self.play(tissue.animate.scale(1.06), run_time=0.9, rate_func=smooth)

        # Zoom into one cell to reveal horizontal GRAY genome track
        self.at("holds thousands")
        track = make_genome_track(width=9.2, n_genes=7,
                                  gene_widths=[0.78, 0.62, 0.88, 0.56, 0.80, 0.66, 0.72],
                                  center=[0.0, -1.25, 0])
        zoom_frame = RoundedRectangle(corner_radius=0.25, width=11.4, height=3.8,
                                      stroke_color=C_GRAY, stroke_width=3,
                                      fill_color="#161B26", fill_opacity=0.88).move_to([0.0, -0.55, 0])
        track_lbl = T("genome", size=24, color=TEXT, weight=BOLD).move_to([-4.6, -1.82, 0])

        self.play(
            FadeOut(tissue_lbl, run_time=0.4),
            tissue.animate.scale(0.42).move_to([-5.05, 2.30, 0]),
            FadeIn(zoom_frame, run_time=0.6),
            Create(track.line, run_time=0.7),
            LaggedStart(*[FadeIn(gb, scale=0.8) for gb in track.genes], lag_ratio=0.08, run_time=0.7),
            FadeIn(track_lbl, run_time=0.5),
            run_time=1.3,
        )
        # Keep the cell outline slightly linked visually via subtle connector
        conn = DashedLine(tissue.get_bottom() + DOWN * 0.05, zoom_frame.get_corner(UL) + RIGHT * 0.6,
                          color=C_GRAY, stroke_width=2.2, dash_length=0.14)
        self.play(Create(conn), run_time=0.45)

        # Question chip appears clear of tissue and zoom_frame
        self.at("how can scientists")
        q_chip = boxed_label("?", color=GOLD, size=44, box=(0.88, 0.88), pad=0.10, fill_opacity=0.18)
        q_chip.move_to([4.55, 2.30, 0])
        q_text = T("Which genes have lots of messages?", size=26, color=TEXT, weight=BOLD)
        q_text.move_to([0.15, 2.30, 0])
        self.play(FadeIn(q_chip, scale=0.7), FadeIn(q_text, shift=RIGHT * 0.2), run_time=0.65)

        # TEAL slips appear beside 3 gene bars in clearly different counts: 1, 5, 14
        self.at("which genes have lots")
        piles = [(1, 1), (3, 5), (5, 14)]
        slip_anims = []
        for gi, count in piles:
            gx = track.genes[gi].get_center()[0]
            base_y = track.genes[gi].get_top()[1] + 0.20
            for k in range(count):
                col = k % 2
                row = k // 2
                s = make_order_slip(width=0.34, height=0.18, color=C_TEAL)
                dx = (col - 0.5) * 0.40 if count > 1 else 0.0
                s.move_to([gx + dx, base_y + row * 0.24, 0])
                slip_anims.append(FadeIn(s, shift=UP * 0.14, run_time=0.28))

        self.play(LaggedStart(*slip_anims, lag_ratio=0.055), run_time=1.45)
        self.finish()


# -----------------------------------------------------------------------------
# S01: Title card (NO level badge)
# -----------------------------------------------------------------------------
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Bulk RNA-seq, From Messages to Counts"


# -----------------------------------------------------------------------------
# S02: Grade 7 analogy (kitchen order slips + computed fixed-seed scoop sample)
# -----------------------------------------------------------------------------
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = tag_schematic("schematic")
        tissue = make_tissue_slice(scale=0.68, seed=7)
        tissue.move_to([-4.6, 0.25, 0])
        self.add(badge, stag, tissue)

        # Slide tissue left and shrink slightly
        self.play(tissue.animate.scale(0.82).move_to([-5.0, -0.3, 0]), run_time=0.7)

        self.at("rna sequencing")
        alias = T("RNA-seq = RNA sequencing", size=30, color=C_TEAL, weight=BOLD).move_to([0.9, 2.55, 0])
        self.play(FadeIn(alias, shift=DOWN * 0.15), run_time=0.6)

        self.at("order slips")
        # Genome track snippet with slips turning into notched paper order slips
        track = make_genome_track(width=6.2, n_genes=3, gene_widths=[0.95, 0.95, 0.95], center=[0.8, -0.2, 0])
        slip_row = VGroup(*[
            make_order_slip(width=0.52, height=0.34, color=C_TEAL).move_to(
                track.genes[i].get_top() + UP * 0.42
            )
            for i in range(3)
        ])
        slip_lbl = T("RNA message", size=28, color=C_TEAL).next_to(slip_row[1], UP, buff=0.22)
        self.play(Create(track.line), FadeIn(track.genes), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.18) for s in slip_row], lag_ratio=0.15),
                  FadeIn(slip_lbl), run_time=0.9)

        self.at("genes make")
        # More temporary slips pop out of the neutral GRAY gene bars
        extra_slips = VGroup()
        for i in (0, 2):
            for k in range(2):
                s = make_order_slip(width=0.40, height=0.25, color=C_TEAL)
                s.move_to(track.genes[i].get_top() + UP * (0.86 + k * 0.34))
                extra_slips.add(s)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in extra_slips], lag_ratio=0.12), run_time=1.1)

        # Clear intro slip row AND alias heading for the schematic 10 vs 1,000 example
        self.at("imagine")
        self.play(FadeOut(VGroup(track, slip_row, slip_lbl, extra_slips, tissue, alias)), run_time=0.55)

        ex_head = T("schematic example", size=30, color=TEXT, weight=BOLD).move_to([0.5, 2.30, 0])
        self.play(FadeIn(ex_head), run_time=0.35)

        # Two neutral GRAY gene tags with symbolic TEAL stacks driven by ValueTrackers
        tag1 = boxed_label("Gene 1", color=C_GRAY, size=26, box=(1.8, 0.56), pad=0.12).move_to([-3.6, -2.15, 0])
        tag2 = boxed_label("Gene 2", color=C_GRAY, size=26, box=(1.8, 0.56), pad=0.12).move_to([0.4, -2.15, 0])

        t1 = ValueTracker(0.0)
        t2 = ValueTracker(0.0)

        # Visual stacks (symbolic proportional bars of stacked slips)
        stack1_bg = Line([-4.35, -1.65, 0], [-2.85, -1.65, 0], color=C_GRAY, stroke_width=3)
        stack2_bg = Line([-0.35, -1.65, 0], [1.15, -1.65, 0], color=C_GRAY, stroke_width=3)

        def mk_stack1():
            h = max(0.04, 0.08 + 0.16 * (t1.get_value() / 10.0))
            return Rectangle(width=1.25, height=h, stroke_color=C_TEAL, stroke_width=2.5,
                             fill_color=C_TEAL, fill_opacity=0.72).move_to([-3.6, -1.65 + h / 2, 0])

        def mk_stack2():
            h = max(0.04, 2.75 * (t2.get_value() / 1000.0))
            return Rectangle(width=1.25, height=h, stroke_color=C_TEAL, stroke_width=2.5,
                             fill_color=C_TEAL, fill_opacity=0.72).move_to([0.4, -1.65 + h / 2, 0])

        s1_mob = always_redraw(mk_stack1)
        s2_mob = always_redraw(mk_stack2)

        c1 = always_redraw(lambda: T(
            f"{t1.get_value():.0f} messages", size=24, color=C_TEAL, weight=BOLD
        ).move_to([-3.6, -1.65 + max(0.04, 0.08 + 0.16 * (t1.get_value() / 10.0)) + 0.28, 0]))
        c2 = always_redraw(lambda: T(
            f"{t2.get_value():,.0f} messages", size=24, color=C_TEAL, weight=BOLD
        ).move_to([0.4, -1.65 + max(0.04, 2.75 * (t2.get_value() / 1000.0)) + 0.28, 0]))

        self.add(stack1_bg, stack2_bg, s1_mob, s2_mob, tag1, tag2, c1, c2)
        self.play(t1.animate.set_value(10), run_time=1.0, rate_func=smooth)
        self.play(t2.animate.set_value(1000), run_time=1.6, rate_func=smooth)

        # Fixed-seed random scoop sample (no sequencing machine yet)
        self.at("reads a sample")
        rng = np.random.default_rng(0)
        n_draws = 40
        draws = rng.choice([0, 1], size=n_draws, p=[10.0 / 1010.0, 1000.0 / 1010.0])
        hits_1 = int(np.sum(draws == 0))
        hits_2 = int(np.sum(draws == 1))

        # Scoop with bowl + short angled handle so it reads clearly as a scoop
        scoop_bowl = Arc(radius=0.46, start_angle=PI, angle=PI, color=GOLD, stroke_width=5)
        scoop_rim = Line([-0.46, 0, 0], [0.46, 0, 0], color=GOLD, stroke_width=2.5, stroke_opacity=0.65)
        scoop_handle = Line([0.46, 0, 0], [0.98, 0.34, 0], color=GOLD, stroke_width=5.5)
        scoop = VGroup(scoop_bowl, scoop_rim, scoop_handle).move_to([-4.2, 0.35, 0])

        # Small TEAL order slips carried inside the scoop
        slip_g1 = make_order_slip(width=0.20, height=0.14, color=C_TEAL)
        slips_g2 = VGroup(*[
            make_order_slip(width=0.18, height=0.12, color=C_TEAL)
            for _ in range(5)
        ])
        carried_slips = VGroup()

        sample_title = T(f"sample ({n_draws})", size=26, color=TEXT, weight=BOLD).move_to([4.15, 1.65, 0])

        tb1 = Line([2.9, -1.65, 0], [3.8, -1.65, 0], color=C_GRAY, stroke_width=2.5)
        tb2 = Line([4.5, -1.65, 0], [5.4, -1.65, 0], color=C_GRAY, stroke_width=2.5)
        tl1 = T("Gene 1", size=22, color=TEXT).move_to([3.35, -2.02, 0])
        tl2 = T("Gene 2", size=22, color=TEXT).move_to([4.95, -2.02, 0])

        d1 = ValueTracker(0.0)
        d2 = ValueTracker(0.0)
        bar_h_scale = 2.15 / n_draws

        bar_s1 = always_redraw(lambda: Rectangle(
            width=0.72, height=max(0.03, d1.get_value() * bar_h_scale),
            stroke_color=C_TEAL, stroke_width=2, fill_color=C_TEAL, fill_opacity=0.80,
        ).move_to([3.35, -1.65 + max(0.03, d1.get_value() * bar_h_scale) / 2, 0]))
        bar_s2 = always_redraw(lambda: Rectangle(
            width=0.72, height=max(0.03, d2.get_value() * bar_h_scale),
            stroke_color=C_TEAL, stroke_width=2, fill_color=C_TEAL, fill_opacity=0.80,
        ).move_to([4.95, -1.65 + max(0.03, d2.get_value() * bar_h_scale) / 2, 0]))

        num_s1 = always_redraw(lambda: M(f"{d1.get_value():.0f}", size=24, color=TEXT).next_to(bar_s1, UP, buff=0.12))
        num_s2 = always_redraw(lambda: M(f"{d2.get_value():.0f}", size=24, color=TEXT).next_to(bar_s2, UP, buff=0.12))

        self.play(FadeIn(scoop), FadeIn(sample_title), Create(tb1), Create(tb2), FadeIn(tl1), FadeIn(tl2), run_time=0.35)
        self.add(bar_s1, bar_s2, num_s1, num_s2)

        # Dip toward Gene 1 stack (clear above "10 messages" label) and pick up 1 slip (hits_1 = 1)
        self.play(
            scoop.animate.move_to([-3.35, -0.25, 0]),
            run_time=0.50,
        )
        slip_g1.move_to(scoop_bowl.get_center() + DOWN * 0.14 + LEFT * 0.22)
        carried_slips.add(slip_g1)
        self.play(FadeIn(slip_g1, scale=0.6), run_time=0.15)

        # Sweep to Gene 2 stack and scoop up many slips (matching hits_2 = 39)
        self.play(
            scoop.animate.move_to([0.65, 0.25, 0]),
            slip_g1.animate.move_to([0.65 - 0.22 - 0.26, 0.25 - 0.14 - 0.17, 0]),
            run_time=0.55,
        )
        offsets_g2 = [(-0.08, -0.18), (0.10, -0.16), (-0.18, -0.05), (0.02, -0.04), (0.20, -0.05)]
        bowl_c = scoop_bowl.get_center()
        for sl, (ox, oy) in zip(slips_g2, offsets_g2):
            sl.move_to(bowl_c + np.array([ox, oy, 0]))
            carried_slips.add(sl)
        self.play(FadeIn(slips_g2, scale=0.6), run_time=0.18)

        # Carry filled scoop to sample tallies, pouring slips out as counters climb
        shift_vec = np.array([4.35, 0.72, 0]) - scoop.get_center()
        self.play(
            scoop.animate(path_arc=-0.4).shift(shift_vec),
            carried_slips.animate(path_arc=-0.4).shift(shift_vec),
            run_time=0.60,
        )
        self.play(
            slip_g1.animate.move_to([3.35, -1.55, 0]).set_opacity(0),
            slips_g2.animate.move_to([4.95, -0.55, 0]).set_opacity(0),
            d1.animate.set_value(hits_1),
            d2.animate.set_value(hits_2),
            run_time=0.95,
        )
        self.play(FadeOut(scoop), run_time=0.28)
        self.finish()


# -----------------------------------------------------------------------------
# S03: High school — open cells, pool mRNA, copy to cDNA, head to sequencer
# -----------------------------------------------------------------------------
class S03HsCdna(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = tag_schematic("schematic")
        tissue = make_tissue_slice(scale=0.72, seed=7)
        tissue.move_to([-2.4, 0.35, 0])
        self.add(badge, stag, tissue)

        # Hop to High school on "in bulk rna"
        self.at("in bulk rna")
        hop_badge(self, badge, 1, run_time=0.6)

        # Sample tube below tissue
        tube_pts = [[-3.5, 1.0, 0], [-3.5, -1.65, 0], [-2.85, -2.15, 0],
                    [-1.95, -2.15, 0], [-1.3, -1.65, 0], [-1.3, 1.0, 0]]
        tube = VMobject(stroke_color=C_GRAY, stroke_width=4.5)
        tube.set_points_as_corners(tube_pts)
        tube_lbl = T("sample tube", size=24, color=TEXT).next_to(tube, DOWN, buff=0.18)

        self.play(Create(tube), FadeIn(tube_lbl),
                  tissue.animate.scale(0.62).move_to([-2.4, -0.55, 0]),
                  run_time=0.95)

        # Open cells and pour TEAL mRNA strands into shared pool
        self.at("open the tissue")
        mrna_pool = VGroup()
        rng = np.random.default_rng(11)
        for k in range(10):
            s = make_rna_strand(length=rng.uniform(0.75, 1.05), color=C_TEAL, stroke=4, amp=0.05, waves=2.5)
            s.move_to([-2.4 + rng.uniform(-0.52, 0.52), -1.78 + rng.uniform(-0.18, 0.65), 0])
            s.rotate(rng.uniform(-0.28, 0.28))
            mrna_pool.add(s)

        self.play(
            tissue.cells.animate.set_stroke(opacity=0.25).shift(UP * 0.12),
            FadeOut(tissue.outline, run_time=0.4),
            LaggedStart(*[FadeIn(s, shift=DOWN * 0.45) for s in mrna_pool], lag_ratio=0.07),
            run_time=1.35,
        )

        self.at("messenger rna")
        pool_lbl = T("mRNA, all cells pooled", size=28, color=C_TEAL, weight=BOLD).move_to([1.65, -0.75, 0])
        pool_arrow = Arrow(pool_lbl.get_left() + LEFT * 0.14, [-1.45, -1.20, 0], color=C_TEAL, stroke_width=4)
        self.play(FadeIn(pool_lbl, shift=RIGHT * 0.2), Create(pool_arrow), run_time=0.7)

        # Collection stage clears as template enters simultaneously (never a blank frame)
        self.at("an enzyme copies")
        template = make_rna_strand(length=6.4, color=C_TEAL, stroke=7, amp=0.08, waves=6.0)
        template.move_to([-0.6, 0.25, 0])
        tmpl_lbl = T("mRNA template", size=26, color=C_TEAL, weight=BOLD).next_to(template, UP, buff=0.28)
        tmpl_lbl.align_to(template, LEFT)

        self.play(
            FadeOut(VGroup(tissue, tube, tube_lbl, mrna_pool, pool_lbl, pool_arrow), run_time=0.45),
            Create(template, run_time=0.65),
            FadeIn(tmpl_lbl, run_time=0.55),
        )

        progress = ValueTracker(0.02)
        x_start = template.get_left()[0]
        x_end = template.get_right()[0]

        def mk_cdna():
            x_cur = x_start + (x_end - x_start) * progress.get_value()
            ln = max(0.05, x_cur - x_start)
            return Line([x_start, -0.35, 0], [x_start + ln, -0.35, 0], color=C_CDNA, stroke_width=7)

        cdna_growing = always_redraw(mk_cdna)
        enzyme = RoundedRectangle(corner_radius=0.14, width=0.82, height=1.08,
                                  stroke_color=GOLD, stroke_width=3.5,
                                  fill_color=BG, fill_opacity=0.92)
        enz_txt = T("enzyme", size=24, color=GOLD, weight=BOLD)
        enz_grp = VGroup(enzyme, enz_txt)

        def upd_enz(m):
            xc = x_start + (x_end - x_start) * progress.get_value()
            m[0].move_to([xc, -0.05, 0])
            m[1].next_to(m[0], DOWN, buff=0.22)

        enz_grp.add_updater(upd_enz)
        self.add(cdna_growing, enz_grp)
        self.play(progress.animate.set_value(1.0), run_time=2.6, rate_func=linear)
        enz_grp.remove_updater(upd_enz)

        self.at("complementary dna")
        cdna_lbl = T("cDNA", size=28, color=C_CDNA, weight=BOLD).next_to([x_start, -0.35, 0], LEFT, buff=0.28)
        self.play(FadeIn(cdna_lbl, shift=RIGHT * 0.12), FadeOut(enz_grp), run_time=0.55)

        # Glide WHITE cDNA strands cleanly in parallel toward sequencer slot at right (no clipping)
        self.at("most sequencers")
        strand_1 = Line([x_start, -0.35, 0], [x_end, -0.35, 0], color=C_CDNA, stroke_width=6)
        self.remove(cdna_growing)
        self.add(strand_1)

        seq = make_sequencer(width=2.3, height=1.9).move_to([4.6, -0.35, 0])
        strand_2 = Line([x_start, -0.95, 0], [x_end, -0.95, 0], color=C_CDNA, stroke_width=6)
        strand_3 = Line([x_start, -1.55, 0], [x_end, -1.55, 0], color=C_CDNA, stroke_width=6)

        self.play(
            FadeOut(VGroup(template, tmpl_lbl), run_time=0.35),
            FadeIn(seq, shift=LEFT * 0.3),
            FadeIn(strand_2),
            FadeIn(strand_3),
            run_time=0.6,
        )
        # Equal-length parallel strands aligned to the sequencer slot's vertical range (-0.79..0.09),
        # stopping cleanly at x = 2.65 (well left of the sequencer bezel at x = 3.45).
        target_l, target_r = -1.95, 2.65
        target_cx = (target_l + target_r) / 2
        target_scale = (target_r - target_l) / (x_end - x_start)
        self.play(
            strand_1.animate.scale(target_scale).move_to([target_cx, 0.00, 0]),
            strand_2.animate.scale(target_scale).move_to([target_cx, -0.35, 0]),
            strand_3.animate.scale(target_scale).move_to([target_cx, -0.70, 0]),
            cdna_lbl.animate.next_to([target_l, -0.35, 0], LEFT, buff=0.28),
            run_time=0.95,
        )
        self.finish()


# -----------------------------------------------------------------------------
# S04: High school — cut cDNA, sequencer records AMBER tiles, match to genome
# -----------------------------------------------------------------------------
class S04HsReads(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = tag_schematic("schematic")

        # Carried WHITE cDNA strands left, sequencer at right
        strands = VGroup(*[
            Line([-5.6, 0.75 - i * 0.55, 0], [0.2, 0.75 - i * 0.55, 0], color=C_CDNA, stroke_width=6)
            for i in range(3)
        ])
        cdna_lbl = T("cDNA", size=26, color=C_CDNA, weight=BOLD).move_to([-5.2, 1.22, 0])
        seq = make_sequencer(width=2.95, height=2.25).move_to([4.15, 0.45, 0])
        self.add(badge, stag, strands, cdna_lbl, seq)

        # Cut cDNA into short WHITE pieces that enter the sequencer slot and stay inside
        self.at("cut the cdna")
        pieces = VGroup()
        for i in range(3):
            y = 0.75 - i * 0.55
            for j in range(4):
                x0 = -5.6 + j * 1.48
                seg = Line([x0, y, 0], [x0 + 1.18, y, 0], color=C_CDNA, stroke_width=6)
                pieces.add(seg)

        # Brief cut marks, swap full strands to cut pieces, then glide into slot
        cut_marks = VGroup(*[
            DashedLine([-4.22 + j * 1.48, 1.05, 0], [-4.22 + j * 1.48, -0.65, 0],
                       color=GOLD, stroke_width=2.5, dash_length=0.12)
            for j in range(3)
        ])
        self.play(Create(cut_marks), run_time=0.45)
        self.remove(strands)
        self.add(pieces)
        self.play(FadeOut(cut_marks), pieces.animate.arrange_in_grid(rows=3, cols=4, buff=0.22).move_to([-2.7, 0.2, 0]),
                  run_time=0.6)

        # Move pieces INTO sequencer slot vertically (they stay inside!)
        slot_pt = seq.slot.get_center()
        self.play(
            LaggedStart(*[
                p.animate.rotate(PI / 2).scale(0.18).move_to(slot_pt)
                for p in pieces
            ], lag_ratio=0.05),
            FadeOut(cdna_lbl, run_time=0.35),
            run_time=1.35,
        )
        self.remove(pieces)

        # On sequencer screen, AMBER letter tiles appear as digital read records (no downscaling below 22 pt)
        self.at("records dna letters")
        seq_seqs = ["ACGT", "TGCA", "CTAG"]
        tiles = VGroup(*[
            make_read_tile(s, tile_w=0.38, tile_h=0.38, size=22)
            for s in seq_seqs
        ]).arrange(DOWN, buff=0.09).move_to(seq.screen.get_center())
        self.play(LaggedStart(*[FadeIn(t, scale=0.8) for t in tiles], lag_ratio=0.18), run_time=1.25)

        self.at("as a read")
        read_lbl = T("read", size=28, color=C_AMBER, weight=BOLD).next_to(seq.body, UP, buff=0.18)
        self.play(FadeIn(read_lbl, shift=DOWN * 0.1), run_time=0.45)

        # Genome track spans below; reads slide along and snap to genes, growing AMBER count bars
        self.at("software matches")
        track = make_genome_track(width=8.6, n_genes=3, gene_widths=[1.45, 1.45, 1.45], center=[0.95, -2.15, 0])
        track_lbl = T("genome", size=26, color=TEXT, weight=BOLD).next_to(track.genes[0], LEFT, buff=0.32)
        gene_names = ["gene 1", "gene 2", "gene 3"]
        gene_lbls = VGroup(*[
            T(nm, size=22, color=TEXT).next_to(track.genes[i], DOWN, buff=0.14)
            for i, nm in enumerate(gene_names)
        ])
        self.play(Create(track.line), FadeIn(track.genes), FadeIn(track_lbl), FadeIn(gene_lbls), run_time=0.75)

        # First read emerges below sequencer screen, slides along track and snaps to gene 1
        spawn_pt = np.array([seq.screen.get_center()[0], seq.lbl.get_bottom()[1] - 0.30, 0])
        first_tile = make_read_tile("ACGT", tile_w=0.40, tile_h=0.40, size=22).move_to(spawn_pt)
        self.play(first_tile.animate.move_to([track.genes[1].get_center()[0], -1.35, 0]), run_time=0.6)
        self.play(first_tile.animate.move_to([track.genes[0].get_center()[0], -1.62, 0]), run_time=0.55)

        # Count bars driven by ValueTrackers (final exact counts: 2, 5, 1)
        counts = [ValueTracker(1.0), ValueTracker(0.0), ValueTracker(0.0)]
        bar_unit = 0.34
        bars = VGroup()
        bar_nums = VGroup()
        for i in range(3):
            gx = track.genes[i].get_center()[0]
            base_y = track.genes[i].get_top()[1] + 0.08
            b = always_redraw(lambda i=i, gx=gx, by=base_y: Rectangle(
                width=0.92, height=max(0.02, counts[i].get_value() * bar_unit),
                stroke_color=C_AMBER, stroke_width=2.2,
                fill_color=C_AMBER, fill_opacity=0.78,
            ).move_to([gx, by + max(0.02, counts[i].get_value() * bar_unit) / 2, 0]))
            n = always_redraw(lambda i=i, gx=gx, by=base_y: M(
                f"{counts[i].get_value():.0f}", size=24, color=C_AMBER
            ).move_to([gx, by + max(0.02, counts[i].get_value() * bar_unit) + 0.24, 0]))
            bars.add(b)
            bar_nums.add(n)

        self.play(FadeOut(first_tile, run_time=0.25))
        self.add(bars, bar_nums)

        self.at("to count reads")
        # Rapidly snap remaining reads to gene 0 (+1 -> 2), gene 1 (+5 -> 5), gene 2 (+1 -> 1)
        targets = [0, 1, 1, 1, 2, 1, 1]
        cur_vals = [1.0, 0.0, 0.0]
        for gi in targets:
            cur_vals[gi] += 1.0
            rt = make_read_tile(seq_seqs[gi], tile_w=0.34, tile_h=0.34, size=22).move_to(spawn_pt)
            gx = track.genes[gi].get_center()[0]
            self.play(
                rt.animate.move_to([gx, -1.72, 0]).set_opacity(0.0),
                counts[gi].animate.set_value(cur_vals[gi]),
                run_time=0.18,
            )
            self.remove(rt)

        self.finish()


# -----------------------------------------------------------------------------
# S05: High school — quick uses (3 labeled objects, one per clause, no people)
# -----------------------------------------------------------------------------
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = tag_schematic("schematic")

        # Carried AMBER count bars at left
        vals = [2, 5, 1]
        bars_left = VGroup()
        for i, v in enumerate(vals):
            r = Rectangle(width=0.58, height=v * 0.42, stroke_color=C_AMBER, stroke_width=2.5,
                          fill_color=C_AMBER, fill_opacity=0.80)
            r.move_to([-4.8 + i * 0.82, -1.6 + v * 0.21, 0])
            bars_left.add(r)
        bl_line = Line([-5.3, -1.6, 0], [-2.6, -1.6, 0], color=C_GRAY, stroke_width=3)
        bl_lbl = T("read counts", size=24, color=C_AMBER, weight=BOLD).move_to([-3.95, -2.02, 0])

        self.add(badge, stag, bars_left, bl_line, bl_lbl)

        # Clause 1: glass slide with split tissue disk -> cancer researcher
        self.at("cancer researchers")
        slide_rect = RoundedRectangle(corner_radius=0.08, width=3.4, height=1.25,
                                      stroke_color=TEXT, stroke_width=3, fill_color=C_GRAY, fill_opacity=0.14)
        left_half = AnnularSector(inner_radius=0.0, outer_radius=0.45, start_angle=PI / 2, angle=PI,
                                  color=C_GRAY, fill_opacity=0.65, stroke_color=TEXT, stroke_width=2)
        right_half = AnnularSector(inner_radius=0.0, outer_radius=0.45, start_angle=-PI / 2, angle=PI,
                                   color=C_RED, fill_opacity=0.55, stroke_color=TEXT, stroke_width=2)
        disk = VGroup(left_half, right_half).move_to(slide_rect.get_center())
        lbl1 = T("cancer researcher", size=28, color=TEXT, weight=BOLD).next_to(slide_rect, DOWN, buff=0.28)
        obj1 = VGroup(slide_rect, disk, lbl1).move_to([2.0, 0.2, 0])
        arr1 = Arrow([-2.4, -0.5, 0], [0.1, 0.2, 0], color=C_AMBER, stroke_width=3.5)
        self.play(Create(arr1), FadeIn(obj1, scale=0.88), run_time=0.65)

        # Clause 2: schematic branching organ bud -> developmental biologist
        self.at("developmental biologists")
        stem = Line([0, -1.0, 0], [0, 0.1, 0], color=C_TEAL, stroke_width=9)
        br_l = Line([0, 0.0, 0], [-0.85, 0.78, 0], color=C_TEAL, stroke_width=8)
        br_r = Line([0, 0.0, 0], [0.85, 0.78, 0], color=C_TEAL, stroke_width=8)
        bud_l = Circle(radius=0.26, color=C_TEAL, fill_color=C_TEAL, fill_opacity=0.55).move_to([-0.92, 0.85, 0])
        bud_r = Circle(radius=0.26, color=C_TEAL, fill_color=C_TEAL, fill_opacity=0.55).move_to([0.92, 0.85, 0])
        bud_t = Circle(radius=0.22, color=C_TEAL, fill_color=C_TEAL, fill_opacity=0.55).move_to([0.0, 0.92, 0])
        br_t = Line([0, 0.05, 0], [0.0, 0.78, 0], color=C_TEAL, stroke_width=7)
        bud_pic = VGroup(stem, br_l, br_r, br_t, bud_l, bud_r, bud_t)
        lbl2 = T("developmental biologist", size=28, color=TEXT, weight=BOLD).next_to(bud_pic, DOWN, buff=0.30)
        obj2 = VGroup(bud_pic, lbl2).move_to([2.0, 0.15, 0])
        self.play(FadeOut(obj1), run_time=0.25)
        self.play(FadeIn(obj2, scale=0.88), run_time=0.45)

        # Clause 3: small capsule icon beside a dish -> pharmacologist
        self.at("pharmacologists")
        cap_l = RoundedRectangle(corner_radius=0.22, width=1.1, height=0.44,
                                 stroke_color=TEXT, stroke_width=2.5, fill_color=C_GENE_A, fill_opacity=0.75)
        cap_r = RoundedRectangle(corner_radius=0.22, width=0.55, height=0.44,
                                 stroke_color=TEXT, stroke_width=2.5, fill_color=C_CDNA, fill_opacity=0.85)
        cap_r.move_to(cap_l.get_right() + LEFT * 0.275)
        cap = VGroup(cap_l, cap_r).rotate(0.35).move_to([-0.95, 0.35, 0])
        dish = Ellipse(width=1.8, height=0.72, stroke_color=C_GRAY, stroke_width=3.5,
                       fill_color=C_TEAL, fill_opacity=0.20).move_to([0.75, -0.1, 0])
        dish_rim = Arc(radius=0.9, start_angle=PI, angle=PI, color=C_GRAY, stroke_width=2.5)
        dish_rim.stretch(0.4, dim=1).move_to(dish.get_center() + DOWN * 0.12)
        ph_pic = VGroup(cap, dish, dish_rim)
        lbl3 = T("pharmacologist", size=28, color=TEXT, weight=BOLD).next_to(ph_pic, DOWN, buff=0.38)
        obj3 = VGroup(ph_pic, lbl3).move_to([2.0, 0.15, 0])
        self.play(FadeOut(obj2), run_time=0.25)
        self.play(FadeIn(obj3, scale=0.88), run_time=0.45)

        self.at("drug responses")
        # Clear pharmacologist and arrow completely before drawing genome track (no dash artifact)
        track = make_genome_track(width=6.0, n_genes=3, gene_widths=[1.0, 1.0, 1.0], center=[2.0, -0.6, 0])
        self.play(FadeOut(VGroup(obj3, arr1)), run_time=0.30)
        self.play(Create(track.line), FadeIn(track.genes), run_time=0.60)
        self.finish()


# -----------------------------------------------------------------------------
# S06: College — longer messages offer more pieces to read
# -----------------------------------------------------------------------------
class S06ColLength(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = tag_schematic("schematic")
        self.add(badge, stag)

        # Hop to College on "in our tissue"
        self.at("in our tissue")
        hop_badge(self, badge, 2, run_time=0.6)

        tag_a = boxed_label("Gene A", color=C_GENE_A, size=26, box=(1.8, 0.56), pad=0.14).move_to([-4.6, 0.45, 0])
        tag_b = boxed_label("Gene B", color=C_GENE_B, size=26, box=(1.8, 0.56), pad=0.14).move_to([-4.6, -1.25, 0])

        # Exact 1:4 mature message length ratio
        rna_a = make_rna_strand(length=1.45, color=C_TEAL, stroke=6, amp=0.06, waves=2.5).move_to([-2.45 + 0.725, 0.45, 0])
        rna_b = make_rna_strand(length=5.80, color=C_TEAL, stroke=6, amp=0.06, waves=10.0).move_to([-2.45 + 2.90, -1.25, 0])
        one_lbl = T("1 message each", size=24, color=C_TEAL, weight=BOLD).move_to([-1.75, 1.15, 0])

        self.play(FadeIn(tag_a), FadeIn(tag_b), Create(rna_a), Create(rna_b), FadeIn(one_lbl), run_time=1.0)

        # WHITE cDNA copies break into 1 vs 4 example pieces
        self.at("longer messages")
        pcs_a = VGroup(Line([-2.45, -0.05, 0], [-1.00, -0.05, 0], color=C_CDNA, stroke_width=6))
        pcs_b = VGroup(*[
            Line([-2.45 + i * 1.48, -1.75, 0], [-2.45 + i * 1.48 + 1.32, -1.75, 0], color=C_CDNA, stroke_width=6)
            for i in range(4)
        ])
        self.play(Create(pcs_a), LaggedStart(*[Create(p) for p in pcs_b], lag_ratio=0.12), run_time=1.35)

        # Each piece yields 1 AMBER read record (1 vs 4) + "Equal sampling assumed"
        self.at("equally likely")
        r_a = make_read_tile("ACG", tile_w=0.40, tile_h=0.42, size=22).move_to([-1.72, -0.56, 0])
        r_b = VGroup(*[
            make_read_tile(s, tile_w=0.40, tile_h=0.42, size=22).move_to([-1.79 + i * 1.48, -2.26, 0])
            for i, s in enumerate(["ACG", "TGC", "CTA", "GAA"])
        ])
        eq_note = T("Equal sampling assumed", size=24, color=TEXT).move_to([0.0, -3.05, 0])
        self.play(FadeIn(r_a, shift=DOWN * 0.1), LaggedStart(*[FadeIn(r, shift=DOWN * 0.1) for r in r_b], lag_ratio=0.12),
                  FadeIn(eq_note), run_time=1.2)

        # Formula appears clear of top-right Hex zone and "1 message each"
        self.at("reads per thousand")
        formula = boxed_label("reads ÷ thousands of bases", color=C_AMBER, size=26, pad=0.18)
        formula.move_to([2.9, 1.35, 0])
        self.play(FadeIn(formula, scale=0.9), run_time=0.65)
        self.finish()


# -----------------------------------------------------------------------------
# S07: College — Predict worked example
# -----------------------------------------------------------------------------
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        panel = worked_example_panel(show_bars=False, show_formula=True)
        stag = tag_schematic("schematic").move_to([4.5, -3.28, 0])
        self.add(badge, stag, panel.heading)

        # Show formula & note carried from s06
        self.add(panel[1], panel[2])

        # Row A appears
        self.at("imagine gene")
        self.play(FadeIn(panel.tag_a), Create(panel.strand_a), FadeIn(panel.len_a), Create(panel[9]), run_time=0.95)

        self.at("with 100")
        ta = ValueTracker(0.0)
        ba = always_redraw(lambda: Rectangle(
            width=1.1, height=max(0.02, 0.80 * ta.get_value() / 100.0),
            stroke_color=C_AMBER, stroke_width=2.5, fill_color=C_AMBER, fill_opacity=0.65,
        ).move_to(panel.bar_a_base + UP * max(0.02, 0.80 * ta.get_value() / 100.0) / 2))
        la = always_redraw(lambda: T(f"{ta.get_value():.0f} reads", size=24, color=C_AMBER, weight=BOLD).move_to(
            [4.75, panel.bar_a_base[1] + 0.40, 0]
        ))
        self.add(ba, la)
        self.play(ta.animate.set_value(100), run_time=0.95)

        # Row B appears (exact 4x length)
        self.at("gene b's")
        self.play(FadeIn(panel.tag_b), Create(panel.strand_b), FadeIn(panel.len_b), Create(panel[10]), run_time=1.05)

        self.at("with 200")
        tb = ValueTracker(0.0)
        bb = always_redraw(lambda: Rectangle(
            width=1.1, height=max(0.02, 1.60 * tb.get_value() / 200.0),
            stroke_color=C_AMBER, stroke_width=2.5, fill_color=C_AMBER, fill_opacity=0.65,
        ).move_to(panel.bar_b_base + UP * max(0.02, 1.60 * tb.get_value() / 200.0) / 2))
        lb = always_redraw(lambda: T(f"{tb.get_value():.0f} reads", size=24, color=C_AMBER, weight=BOLD).move_to(
            [4.75, panel.bar_b_base[1] + 0.80, 0]
        ))
        self.add(bb, lb)
        self.play(tb.animate.set_value(200), run_time=1.05)

        # Question card fades in at bottom
        self.at("which gene")
        q = question_card("More messages?", y=-3.05, size=32)
        self.play(FadeIn(q, shift=UP * 0.15), run_time=0.6)
        self.finish()


# -----------------------------------------------------------------------------
# S08: Predict Pause (silent 4.5 s, NO level badge)
# -----------------------------------------------------------------------------
class S08Pause(PredictPause):
    QUESTION = "More messages?"
    SECONDS = 4.5
    CARD = {"y": -3.05, "size": 32}

    def backdrop(self):
        stag = tag_schematic("schematic").move_to([4.5, -3.28, 0])
        return VGroup(worked_example_panel(show_bars=True, show_formula=True), stag)


# -----------------------------------------------------------------------------
# S09: College — Answer (new panel "Reads per 1,000 bases", exact 2:1 bars)
# -----------------------------------------------------------------------------
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = tag_schematic("schematic")
        panel = worked_example_panel(show_bars=True, show_formula=True)
        q = question_card("More messages?", y=-3.05, size=32)
        self.add(badge, stag, panel, q)

        # Clear question card & highlight Gene A tag
        self.at("gene a")
        ring_a = SurroundingRectangle(panel.tag_a, color=C_GENE_A, stroke_width=4, buff=0.08, corner_radius=0.14)
        self.play(FadeOut(q, run_time=0.35), Create(ring_a, run_time=0.45))

        # Raw read bars fade out; clearly titled new panel builds in their place
        self.at("divide reads")
        self.play(FadeOut(panel, run_time=0.45), FadeOut(ring_a, run_time=0.35))

        new_title = T("Reads per 1,000 bases", size=32, color=TEXT, weight=BOLD).move_to([0.0, 2.35, 0])
        base_y = -1.75
        axis_x = Line([-2.0, base_y, 0], [3.7, base_y, 0], color=C_GRAY, stroke_width=3.5)
        axis_y = Line([-2.0, base_y, 0], [-2.0, 1.55, 0], color=C_GRAY, stroke_width=3.5)
        # Scale: 100 units = 2.8 scene units -> 50 units = 1.4 scene units
        scale_y = 2.8 / 100.0
        ticks = VGroup()
        for val in (0, 50, 100):
            ty = base_y + val * scale_y
            ticks.add(Line([-2.15, ty, 0], [-2.0, ty, 0], color=C_GRAY, stroke_width=3))
            ticks.add(M(str(val), size=24, color=TEXT).move_to([-2.62, ty, 0]))

        tag_a = boxed_label("Gene A", color=C_GENE_A, size=26, box=(1.8, 0.56), pad=0.14).move_to([-0.55, -2.35, 0])
        tag_b = boxed_label("Gene B", color=C_GENE_B, size=26, box=(1.8, 0.56), pad=0.14).move_to([2.25, -2.35, 0])

        self.play(FadeIn(new_title), Create(axis_x), Create(axis_y), FadeIn(ticks), FadeIn(tag_a), FadeIn(tag_b),
                  run_time=0.9)

        # Gene A: 100 ÷ 1 = 100
        self.at("gene a gives")
        eq_a = M("100 ÷ 1 = 100", size=26, color=C_GENE_A).move_to([-4.6, 0.25, 0])
        va = ValueTracker(0.0)
        bar_a = always_redraw(lambda: Rectangle(
            width=1.35, height=max(0.03, va.get_value() * scale_y),
            stroke_color=C_AMBER, stroke_width=2.8, fill_color=C_AMBER, fill_opacity=0.80,
        ).move_to([-0.55, base_y + max(0.03, va.get_value() * scale_y) / 2, 0]))
        num_a = always_redraw(lambda: M(f"{va.get_value():.0f}", size=28, color=C_AMBER).move_to(
            [-0.55, base_y + max(0.03, va.get_value() * scale_y) + 0.30, 0]
        ))
        self.add(bar_a, num_a)
        self.play(FadeIn(eq_a), va.animate.set_value(100), run_time=1.45, rate_func=smooth)

        # Gene B: 200 ÷ 4 = 50
        self.at("gene b gives")
        eq_b = M("200 ÷ 4 = 50", size=26, color=C_GENE_B).move_to([-4.6, -0.75, 0])
        vb = ValueTracker(0.0)
        bar_b = always_redraw(lambda: Rectangle(
            width=1.35, height=max(0.03, vb.get_value() * scale_y),
            stroke_color=C_AMBER, stroke_width=2.8, fill_color=C_AMBER, fill_opacity=0.80,
        ).move_to([2.25, base_y + max(0.03, vb.get_value() * scale_y) / 2, 0]))
        num_b = always_redraw(lambda: M(f"{vb.get_value():.0f}", size=28, color=C_AMBER).move_to(
            [2.25, base_y + max(0.03, vb.get_value() * scale_y) + 0.30, 0]
        ))
        self.add(bar_b, num_b)
        self.play(FadeIn(eq_b), vb.animate.set_value(50), run_time=1.45, rate_func=smooth)

        # Bracket between 100 and 50 labeled "Estimated ratio 2:1"
        self.at("twice as many")
        top_a = base_y + 100 * scale_y
        top_b = base_y + 50 * scale_y
        dash_b = DashedLine([2.92, top_b, 0], [3.65, top_b, 0], color=C_GRAY, stroke_width=2.2, dash_length=0.12)
        dash_a = DashedLine([0.12, top_a, 0], [3.65, top_a, 0], color=C_GRAY, stroke_width=2.2, dash_length=0.12)
        brace = BraceBetweenPoints([3.65, top_b, 0], [3.65, top_a, 0], direction=RIGHT, color=TEXT)
        ratio_lbl = T("Estimated ratio\n2:1", size=24, color=TEXT, weight=BOLD).next_to(brace, RIGHT, buff=0.18)
        self.play(Create(dash_a), Create(dash_b), GrowFromCenter(brace), FadeIn(ratio_lbl), run_time=0.85)
        self.finish()


# -----------------------------------------------------------------------------
# S10: Graduate — controls (no enzyme / synthetic RNAs)
# -----------------------------------------------------------------------------
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = tag_schematic("schematic")
        self.add(badge, stag)

        # Hop to Graduate on "what could fool"
        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # Control 1: No copying enzyme
        self.at("one control skips")
        c1_title = T("No copying enzyme", size=30, color=TEXT, weight=BOLD).move_to([0.6, 2.35, 0])
        tube_pts = [[-4.2, 0.9, 0], [-4.2, -1.35, 0], [-3.65, -1.75, 0],
                    [-2.85, -1.75, 0], [-2.3, -1.35, 0], [-2.3, 0.9, 0]]
        tube = VMobject(stroke_color=C_GRAY, stroke_width=4).set_points_as_corners(tube_pts)
        rna_in = VGroup(*[
            make_rna_strand(length=1.1, color=C_TEAL, stroke=4, amp=0.05, waves=2.5).move_to([-3.25, -1.1 + i * 0.36, 0])
            for i in range(3)
        ])
        no_enz = DashedVMobject(
            RoundedRectangle(corner_radius=0.14, width=2.2, height=1.15, stroke_color=C_GRAY, stroke_width=3)
        ).move_to([-0.2, -0.35, 0])
        no_enz_lbl = T("no enzyme", size=24, color=TEXT).move_to(no_enz.get_center())
        arr1 = Arrow([-2.2, -0.35, 0], [-1.35, -0.35, 0], color=C_GRAY, stroke_width=3)
        arr2 = Arrow([0.95, -0.35, 0], [1.9, -0.35, 0], color=C_GRAY, stroke_width=3)

        self.play(FadeIn(c1_title), Create(tube), FadeIn(rna_in), Create(arr1), Create(no_enz), FadeIn(no_enz_lbl),
                  Create(arr2), run_time=1.05)

        self.at("no cdna")
        exp_lbl = boxed_label("No gene reads expected", color=C_GREEN, size=24, pad=0.16).move_to([3.8, -0.35, 0])
        self.play(FadeIn(exp_lbl, scale=0.9), run_time=0.6)

        # Leftover DNA scrap feeds a short AMBER read bar flagged RED
        self.at("reads")
        dna_scrap = Line([-3.7, 0.25, 0], [-2.85, 0.12, 0], color=C_GRAY, stroke_width=7)
        dna_lbl = T("cell DNA scrap", size=22, color=TEXT).move_to([-3.25, 1.25, 0])
        self.play(FadeIn(dna_scrap, shift=DOWN * 0.3), FadeIn(dna_lbl), run_time=0.6)

        dna_base = Line([3.1, -1.75, 0], [4.5, -1.75, 0], color=C_GRAY, stroke_width=2.5)
        h_bar = ValueTracker(0.02)
        dna_bar = always_redraw(lambda: Rectangle(
            width=0.95, height=h_bar.get_value(),
            stroke_color=C_RED, stroke_width=3.5, fill_color=C_AMBER, fill_opacity=0.82,
        ).move_to([3.8, -1.75 + h_bar.get_value() / 2, 0]))
        flag_lbl = T("Possible DNA carryover", size=24, color=C_RED, weight=BOLD).move_to([3.8, -2.18, 0])
        self.play(FadeOut(exp_lbl, run_time=0.25), Create(dna_base, run_time=0.25))
        self.add(dna_bar)
        self.play(h_bar.animate.set_value(1.25), FadeIn(flag_lbl), run_time=0.85)

        # Clear Control 1 -> Control 2: Equal-length synthetic RNAs (2 : 1)
        self.at("equal length")
        self.play(FadeOut(VGroup(c1_title, tube, rna_in, no_enz, no_enz_lbl, arr1, arr2, dna_scrap, dna_lbl, dna_base, dna_bar, flag_lbl)),
                  run_time=0.55)

        c2_title = T("Synthetic RNAs (equal length)", size=30, color=TEXT, weight=BOLD).move_to([0.6, 2.35, 0])
        base_y = -1.65
        base_line = Line([-4.6, base_y, 0], [5.2, base_y, 0], color=C_GRAY, stroke_width=3)

        # Two equal-length TEAL strands above input bars
        srna1 = make_rna_strand(length=1.6, color=C_TEAL, stroke=6, amp=0.05, waves=3.5).move_to([-3.2, 1.35, 0])
        srna2 = make_rna_strand(length=1.6, color=C_TEAL, stroke=6, amp=0.05, waves=3.5).move_to([-1.1, 1.35, 0])
        in_bar1 = Rectangle(width=0.9, height=2.0, stroke_color=C_TEAL, stroke_width=2.5,
                            fill_color=C_TEAL, fill_opacity=0.70).move_to([-3.2, base_y + 1.0, 0])
        in_bar2 = Rectangle(width=0.9, height=1.0, stroke_color=C_TEAL, stroke_width=2.5,
                            fill_color=C_TEAL, fill_opacity=0.70).move_to([-1.1, base_y + 0.5, 0])
        in_lbl = T("input  2 : 1", size=26, color=C_TEAL, weight=BOLD).move_to([-2.15, -2.18, 0])

        self.play(FadeIn(c2_title), Create(base_line), Create(srna1), Create(srna2),
                  GrowFromEdge(in_bar1, DOWN), GrowFromEdge(in_bar2, DOWN), FadeIn(in_lbl), run_time=1.2)

        # Output bars rise to close match (outlined GREEN)
        self.at("should match")
        o1 = ValueTracker(0.02)
        o2 = ValueTracker(0.02)
        out_color = [C_GREEN]

        def mk_out(tracker, x):
            return Rectangle(width=0.9, height=tracker.get_value(),
                             stroke_color=out_color[0], stroke_width=3.8,
                             fill_color=C_AMBER, fill_opacity=0.78).move_to([x, base_y + tracker.get_value() / 2, 0])

        out_b1 = always_redraw(lambda: mk_out(o1, 1.9))
        out_b2 = always_redraw(lambda: mk_out(o2, 4.0))
        out_lbl = T("read ratio matches", size=26, color=C_GREEN, weight=BOLD).move_to([2.95, -2.18, 0])
        self.add(out_b1, out_b2)
        self.play(o1.animate.set_value(1.96), o2.animate.set_value(1.02), FadeIn(out_lbl), run_time=1.0)

        # Big mismatch -> RED outline, "Possible bias"
        self.at("a big mismatch")
        out_color[0] = C_RED
        bias_lbl = T("Possible bias", size=26, color=C_RED, weight=BOLD).move_to([2.95, -2.18, 0])
        self.play(
            o1.animate.set_value(2.45),
            o2.animate.set_value(0.45),
            swap(out_lbl, bias_lbl, run_time=0.55),
            run_time=0.9,
        )
        self.finish()


# -----------------------------------------------------------------------------
# S11: Graduate — limits (production vs breakdown, protein, cell loss)
# -----------------------------------------------------------------------------
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = tag_schematic("schematic")
        self.add(badge, stag)

        # Mechanism 1: TEAL RNA pool with inflow & outflow arrows
        self.at("clean counts")
        tank = Rectangle(width=2.6, height=2.6, stroke_color=C_GRAY, stroke_width=4).move_to([0.0, -0.3, 0])
        level = ValueTracker(0.42)

        def mk_fluid():
            h = 2.52 * level.get_value()
            return Rectangle(width=2.50, height=max(0.05, h),
                             stroke_width=0, fill_color=C_TEAL, fill_opacity=0.68).move_to(
                [0.0, -1.56 + max(0.05, h) / 2, 0]
            )

        fluid = always_redraw(mk_fluid)
        in_w = ValueTracker(6.0)
        out_w = ValueTracker(6.0)
        in_arr = always_redraw(lambda: Arrow([-3.5, 0.35, 0], [-1.38, 0.35, 0], color=TEXT, stroke_width=in_w.get_value()))
        out_arr = always_redraw(lambda: Arrow([1.38, -0.55, 0], [3.5, -0.55, 0], color=TEXT, stroke_width=out_w.get_value()))
        in_lbl = T("making RNA", size=26, color=TEXT, weight=BOLD).move_to([-2.55, 0.85, 0])
        out_lbl = T("breakdown", size=26, color=TEXT, weight=BOLD).move_to([2.55, -0.05, 0])
        pool_lbl = T("RNA pool", size=26, color=C_TEAL, weight=BOLD).move_to([0.0, -2.05, 0])
        mech1 = VGroup(tank, in_lbl, out_lbl, pool_lbl)
        self.add(fluid, in_arr, out_arr, mech1)
        self.play(FadeIn(mech1), run_time=0.5)

        self.at("faster production")
        self.play(in_w.animate.set_value(13.0), level.animate.set_value(0.84), run_time=0.85)

        self.at("or slower")
        self.play(in_w.animate.set_value(6.0), level.animate.set_value(0.42), run_time=0.35)
        self.play(out_w.animate.set_value(2.2), level.animate.set_value(0.84), run_time=0.85)

        # Mechanism 2: RNA alone cannot prove protein is made
        self.at("rna alone")
        self.remove(fluid, in_arr, out_arr)
        self.play(FadeOut(mech1, run_time=0.35))

        mrna = make_rna_strand(length=2.8, color=C_TEAL, stroke=7, amp=0.07, waves=4.0).move_to([-2.6, 0.1, 0])
        mrna_lbl = T("mRNA", size=28, color=C_TEAL, weight=BOLD).next_to(mrna, DOWN, buff=0.28)
        q_mark = T("?", size=56, color=GOLD, weight=BOLD).move_to([0.0, 0.1, 0])
        prot = RoundedRectangle(corner_radius=0.38, width=2.2, height=0.86,
                                stroke_color=C_GRAY, stroke_width=3,
                                fill_color=C_GRAY, fill_opacity=0.18).move_to([2.6, 0.1, 0])
        prot_lbl = T("protein (unconfirmed)", size=24, color=TEXT).next_to(prot, DOWN, buff=0.28)
        mech2 = VGroup(mrna, mrna_lbl, q_mark, prot, prot_lbl)
        self.play(Create(mrna), FadeIn(mrna_lbl), run_time=0.75)
        self.play(FadeIn(q_mark, scale=0.6), run_time=0.5)
        self.play(FadeIn(prot, scale=0.9), FadeIn(prot_lbl), run_time=0.7)

        # Mechanism 3: Bulk counts pool cells — losing message-rich cells lowers count
        self.at("bulk counts")
        self.play(FadeOut(mech2, run_time=0.35))

        rng = np.random.default_rng(19)
        cells = VGroup()
        rich_idx = [0, 3, 4]
        positions = [(-4.4, 0.72), (-3.05, 0.76), (-4.55, -0.52), (-3.2, -0.50),
                     (-4.35, -1.78), (-2.95, -1.74)]
        for i, (cx, cy) in enumerate(positions):
            ang = np.linspace(0, TAU, 5, endpoint=False) + rng.uniform(0, 0.35)
            rad = 0.50
            pts = [np.array([cx + rad * np.cos(a), cy + rad * np.sin(a), 0]) for a in ang]
            poly = Polygon(
                *pts,
                stroke_color=C_GRAY, stroke_width=2.8, fill_color=C_GRAY, fill_opacity=0.14,
            )
            n_dots = 9 if i in rich_idx else 2
            dots = VGroup(*[
                Dot([cx + rng.uniform(-0.22, 0.22), cy + rng.uniform(-0.20, 0.20), 0],
                    radius=0.062, color=C_TEAL)
                for _ in range(n_dots)
            ])
            cells.add(VGroup(poly, dots))

        lib_base = -1.65
        l1 = Rectangle(width=1.2, height=2.25, stroke_color=C_AMBER, stroke_width=2.5,
                       fill_color=C_AMBER, fill_opacity=0.80).move_to([1.2, lib_base + 1.125, 0])
        l2_h = ValueTracker(2.25)
        l2 = always_redraw(lambda: Rectangle(
            width=1.2, height=max(0.05, l2_h.get_value()),
            stroke_color=C_AMBER, stroke_width=2.5, fill_color=C_AMBER, fill_opacity=0.80,
        ).move_to([3.8, lib_base + max(0.05, l2_h.get_value()) / 2, 0]))
        lib_line = Line([0.2, lib_base, 0], [4.8, lib_base, 0], color=C_GRAY, stroke_width=3)
        ll1 = T("before", size=24, color=TEXT).move_to([1.2, lib_base - 0.35, 0])
        ll2 = T("after loss", size=24, color=TEXT).move_to([3.8, lib_base - 0.35, 0])
        depth_lbl = T("chosen message reads", size=26, color=C_AMBER, weight=BOLD).move_to([2.5, 1.42, 0])
        depth_sub = T("(same total reads)", size=22, color=TEXT).move_to([2.5, 0.98, 0])

        self.play(FadeIn(cells), Create(lib_line), FadeIn(l1), FadeIn(ll1), FadeIn(ll2),
                  FadeIn(depth_lbl), FadeIn(depth_sub), run_time=0.85)
        self.add(l2)

        self.at("losing cells rich")
        red_anims = [cells[i][0].animate.set_stroke(C_RED, width=4.0) for i in rich_idx]
        self.play(*red_anims, run_time=0.5)
        self.play(
            *[FadeOut(cells[i], run_time=0.65) for i in rich_idx],
            l2_h.animate.set_value(0.85),
            run_time=1.3,
        )
        self.finish()


# -----------------------------------------------------------------------------
# S12: Graduate — quick enabled uses (3 small objects, one per clause)
# -----------------------------------------------------------------------------
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = tag_schematic("schematic")
        self.add(badge, stag)

        # Clause 1: Single-cell profiling (each cell with its own colored tag matching read records)
        self.at("profiling cell")
        tag_cols = [C_GENE_A, C_TEAL, C_GENE_B]
        sc_grp = VGroup()
        for i, col in enumerate(tag_cols):
            y = 1.0 - i * 1.15
            c = Circle(radius=0.38, stroke_color=col, stroke_width=3.5, fill_color=col, fill_opacity=0.18).move_to([-2.4, y, 0])
            tag_dot = Dot([-1.95, y + 0.25, 0], radius=0.09, color=col)
            arr = Arrow([-1.8, y, 0], [-0.4, y, 0], color=C_GRAY, stroke_width=2.8)
            read = make_read_tile("ACGT" if i == 0 else ("TGCA" if i == 1 else "CTAG"), tile_w=0.34, tile_h=0.34, size=22)
            read.move_to([1.2, y, 0])
            read_tag = Dot(read.get_left() + LEFT * 0.22, radius=0.09, color=col)
            sc_grp.add(VGroup(c, tag_dot, arr, read, read_tag))
        sc_lbl = T("Single-cell profiling", size=30, color=TEXT, weight=BOLD).move_to([0.2, -2.25, 0])
        obj1 = VGroup(sc_grp, sc_lbl)
        self.play(FadeIn(obj1, scale=0.9), run_time=0.6)

        # Clause 2: Alternative splicing (one GRAY gene -> two differently joined TEAL RNA arrangements)
        self.at("alternative splicing")
        g_y = 0.85
        # Draw intron/flanking segments between exons (never running behind exon labels)
        g_line = VGroup(
            Line([-3.4, g_y, 0], [-2.53, g_y, 0], color=C_GRAY, stroke_width=5),
            Line([-1.67, g_y, 0], [-0.53, g_y, 0], color=C_GRAY, stroke_width=5),
            Line([0.53, g_y, 0], [1.67, g_y, 0], color=C_GRAY, stroke_width=5),
            Line([2.53, g_y, 0], [3.4, g_y, 0], color=C_GRAY, stroke_width=5),
        )
        exon_specs = [(-2.1, 0.86, "1"), (0.0, 1.06, "2"), (2.1, 0.86, "3")]
        segs = VGroup()
        for ex_x, ex_w, ex_num in exon_specs:
            box = RoundedRectangle(corner_radius=0.06, width=ex_w, height=0.44,
                                   stroke_color=C_GRAY, stroke_width=2.5,
                                   fill_color=C_GRAY, fill_opacity=0.45).move_to([ex_x, g_y, 0])
            lbl = M(ex_num, size=22, color=TEXT).move_to(box)
            segs.add(VGroup(box, lbl))

        # Spliced isoform 1 (exons 1-2-3 joined by TEAL splice-junction chevrons)
        y1 = -0.32
        i1_xs = [-1.18, 0.0, 1.18]
        i1_ws = [0.86, 1.06, 0.86]
        i1_j1 = VMobject(stroke_color=C_TEAL, stroke_width=3.5).set_points_as_corners(
            [[-0.75, y1, 0], [-0.64, y1 + 0.18, 0], [-0.53, y1, 0]]
        )
        i1_j2 = VMobject(stroke_color=C_TEAL, stroke_width=3.5).set_points_as_corners(
            [[0.53, y1, 0], [0.64, y1 + 0.18, 0], [0.75, y1, 0]]
        )
        i1_boxes = VGroup()
        for (ex_x, ex_w, num) in zip(i1_xs, i1_ws, ("1", "2", "3")):
            b = RoundedRectangle(corner_radius=0.06, width=ex_w, height=0.38,
                                 stroke_color=C_TEAL, stroke_width=2.5,
                                 fill_color=C_TEAL, fill_opacity=0.68).move_to([ex_x, y1, 0])
            t = M(num, size=22, color=TEXT).move_to(b)
            i1_boxes.add(VGroup(b, t))
        iso1 = VGroup(i1_j1, i1_j2, i1_boxes)

        # Spliced isoform 2 (exons 1-3 joined directly across a splice bridge; exon 2 skipped)
        y2 = -1.28
        i2_j = VMobject(stroke_color=C_TEAL, stroke_width=3.5).set_points_as_corners(
            [[-0.75, y2, 0], [0.0, y2 + 0.28, 0], [0.75, y2, 0]]
        )
        i2_boxes = VGroup()
        for ex_x, ex_w, num in ((-1.18, 0.86, "1"), (1.18, 0.86, "3")):
            b = RoundedRectangle(corner_radius=0.06, width=ex_w, height=0.38,
                                 stroke_color=C_TEAL, stroke_width=2.5,
                                 fill_color=C_TEAL, fill_opacity=0.68).move_to([ex_x, y2, 0])
            t = M(num, size=22, color=TEXT).move_to(b)
            i2_boxes.add(VGroup(b, t))
        iso2 = VGroup(i2_j, i2_boxes)

        # Subtle vertical connector from pre-mRNA gene down to isoforms
        down_arr = Arrow([0.0, g_y - 0.30, 0], [0.0, y1 + 0.30, 0], color=C_GRAY, stroke_width=2.5, buff=0)
        sp_lbl = T("Alternative splicing", size=30, color=TEXT, weight=BOLD).move_to([0.2, -2.25, 0])
        obj2 = VGroup(g_line, segs, down_arr, iso1, iso2, sp_lbl)
        self.play(FadeOut(obj1, run_time=0.25), FadeIn(obj2, scale=0.9, run_time=0.55))

        # Clause 3: Noncoding RNA (GRAY transcribed gene segment + TEAL RNA emerging, no protein)
        self.at("discovering")
        nc_gene_line = Line([-3.2, -0.2, 0], [3.2, -0.2, 0], color=C_GRAY, stroke_width=5)
        nc_gene = RoundedRectangle(corner_radius=0.06, width=2.4, height=0.42,
                                   stroke_color=C_GRAY, stroke_width=2.5, fill_color=C_GRAY, fill_opacity=0.45).move_to([-0.8, -0.2, 0])
        nc_rna = make_rna_strand(length=2.8, color=C_TEAL, stroke=7, amp=0.08, waves=4.0).move_to([0.4, 0.72, 0])
        nc_arr = CurvedArrow([-0.8, 0.05, 0], [-0.4, 0.62, 0], color=C_TEAL, stroke_width=3.2, angle=-0.45)
        nc_lbl = T("Noncoding RNA", size=30, color=TEXT, weight=BOLD).move_to([0.2, -2.25, 0])
        obj3 = VGroup(nc_gene_line, nc_gene, nc_rna, nc_arr, nc_lbl)
        self.play(FadeOut(obj2, run_time=0.25), FadeIn(obj3, scale=0.9, run_time=0.55))
        self.finish()


# -----------------------------------------------------------------------------
# S13: Close — full HopLadder beside carried tissue & AMBER abundance bars
# -----------------------------------------------------------------------------
class S13Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = tag_schematic("schematic")
        self.add(badge, stag)

        rungs = [
            {"level": "Grade 7"},
            {"level": "High school"},
            {"level": "College"},
            {"level": "Graduate"},
        ]
        lad = HopLadder(
            rungs, here=3, x=-5.65, y_bottom=-2.55, spacing=1.42,
            text_w=5.0, hex_h=0.68, level_size=22, title_size=24, note_size=22,
        )

        # Opening tissue slice beside AMBER read-density bars (neutral GRAY gene bars)
        tissue = make_tissue_slice(scale=0.56, seed=7).move_to([3.5, 1.72, 0])
        track = make_genome_track(width=4.6, n_genes=4, gene_widths=[0.65, 0.65, 0.65, 0.65], center=[3.5, -1.65, 0])
        heights = [0.65, 1.75, 1.05, 0.45]
        ab_bars = VGroup(*[
            Rectangle(width=0.56, height=h, stroke_color=C_AMBER, stroke_width=2.2,
                      fill_color=C_AMBER, fill_opacity=0.80).move_to(
                [track.genes[i].get_center()[0], track.genes[i].get_top()[1] + 0.08 + h / 2, 0]
            )
            for i, h in enumerate(heights)
        ])
        ab_lbl = T("Estimated RNA abundance", size=24, color=C_AMBER, weight=BOLD).move_to([3.5, -2.35, 0])

        # Grow corner badge into full HopLadder
        self.at("rna")
        self.play(ReplacementTransform(badge, lad), FadeIn(tissue), Create(track.line), FadeIn(track.genes),
                  LaggedStart(*[GrowFromEdge(b, DOWN) for b in ab_bars], lag_ratio=0.1), FadeIn(ab_lbl),
                  run_time=0.85)
        self.play(FadeIn(lad.fill(0, "Estimate RNA by counting slips")), run_time=0.45)

        self.at("reads")
        self.play(FadeIn(lad.fill(1, "Copy mRNA to cDNA, map reads")), run_time=0.45)

        self.at("a")
        self.play(FadeIn(lad.fill(2, "Divide reads by message length")), run_time=0.45)

        self.at("rna", nth=1)
        self.play(FadeIn(lad.fill(3, "Check controls and count limits")), run_time=0.55)
        self.finish()


# -----------------------------------------------------------------------------
# S14: Standard EndCard (word-for-word endLine, NO construct override)
# -----------------------------------------------------------------------------
class S14End(EndCard):
    LINE = "RNA-seq reads pieces of a tissue's RNA to estimate which genes have more messages."
