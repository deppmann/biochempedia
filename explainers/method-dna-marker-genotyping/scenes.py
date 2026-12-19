# ==============================================================================
# COLOUR MAP (one colour per concept, kept identical across every scene)
#   Sample A label / accent:        TEAL      (#3FB8C0)
#   Sample B label / accent:        AMBER     (#E89F3C)
#   Unknown label / accent:         PURPLE    (#A678E2)
#   DNA, fragments, chromosomes,
#     gel bands, barcode stripes:   DNA_GRAY / DNA_WHITE / DNA_DIM (neutral)
#   Supported match / pass control: GREEN     (bp_style.GREEN)
#   Mismatch / failed control:      RED       (bp_style.RED)
#   Level badge active rung / name,
#     predict question / ring:      GOLD      (bp_style.GOLD)
#   Standard labels & text:         TEXT      (bp_style.TEXT)
#
# SHARED WORLD
#   Three samples (Sample A, Sample B, Unknown) whose aligned schematic DNA
#   stretches, variable-marker barcodes, and vertical gel lanes carry across
#   the film as the viewer climbs the four-rung ladder (Grade 7 -> High school
#   -> College -> Graduate). Top-right corner stays empty for the Hex mark.
#   No decorative or ambient motion; every movement is driven by the narration.
#
# SCENE-BY-SCENE MOTION PLAN (what changes and what computes it)
#   s00_g7_hook       Three blood-drop tubes pulse identically; camera zooms
#                     into three aligned DNA letter rows; a fixed-window
#                     sequence scrolls past (index computed from ValueTracker).
#   s01_title         Standard TitleCard ("Methods Library").
#   s02_g7_barcode    Matching DNA tiles dim (high contrast); four variable
#                     columns brighten and magnify; computed barcode strips
#                     build beneath each sample from those four columns.
#   s03_hs_markers    Badge hops G7->HS; paired chromosomes zoom into a locus
#                     showing two microsatellite alleles (3 vs 6 CA repeats,
#                     length computed from repeat count); clears to two equal
#                     length SNP rows (A vs G) with an equal-length ruler.
#   s04_hs_readout    3- and 6-repeat alleles multiply into stacks, enter a
#                     vertical gel lane, and migrate downward under E-field
#                     at length-dependent speed into two WHITE bands.
#   s05_hs_uses       Gel shrinks left; three schematic job objects pop in
#                     one per spoken clause (pedigree, habitat map, 3 bars).
#   s06_col_gel       Badge hops HS->College; nucleus inset runs 2 alleles
#                     (different->2 bands, equal->merge to 1); clears to 3-lane
#                     gel comparing Sample A, Unknown, Sample B with match/
#                     mismatch guides computed from allele heights.
#   s07_col_predict   Gel converts to 3 side-by-side locus panels revealed in
#                     sync with narration; 1/4 rates and × signs slide in;
#                     question card appears below.
#   s08_pause         PredictPause holds exact s07 layout with 4.5 s countdown.
#   s09_col_math      Factors highlight sequentially computing (1/4)^3 = 1/64;
#                     rebuilt compact panels shift left as two blank locus
#                     panels slide in with downward arrow; Sample B lane slides
#                     in below Locus 1 with red X.
#   s10_grad_controls Badge hops College->Graduate; no-DNA control lane stays
#                     blank then contamination example shows band; reference
#                     lane hits dashed guides then failed-run shows missing/
#                     shifted bands.
#   s11_grad_limits   Left: low-DNA dropout leaves long allele uncopied in tube
#                     while short band runs (dashed missing band vs Sample A).
#                     Right: linked markers pass intact, then crossover swaps
#                     one marker; 1/4 x 1/4 dims; clears to matching A/Unknown.
#   s12_grad_enabled  Compact gel feeds three small schematic objects: pedigree
#                     with redrawn dashed link, chromosome with dense ticks,
#                     two monitoring tubes (earlier / later).
#   s13_close         Corner badge expands into full HopLadder (here=Graduate)
#                     while each rung fills on its spoken cue; aligned A/B/U
#                     barcode profiles sit at right.
#   s14_end           Standard EndCard with the take-home line.
# ==============================================================================

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------------------
# Film Palette (brighter neutral fills for crisp legibility on dark ground)
# ------------------------------------------------------------------------------
COL_A = TEAL          # Sample A
COL_B = "#E89F3C"     # Sample B (AMBER)
COL_U = "#A678E2"     # Unknown (PURPLE)
DNA_WHITE = "#F4F7FA"
DNA_GRAY = "#B8C4D4"
DNA_DIM = "#808FA3"   # High-contrast dimmed neutral for matching DNA letters
TILE_FILL = "#2E3B4E"
TILE_DIM_FILL = "#1C2532"
GEL_BG = "#28374C"
GEL_MESH = "#3B4F6B"
PANEL_BG = "#1F2B3C"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]

# Shared DNA sequences (deterministic, schematic, 16 bases, 4 variable columns)
VAR_COLS = [3, 7, 10, 13]
BASE_SEQ = list("ACGTTGCAATGCTAGC")
SEQ_A = BASE_SEQ.copy()
SEQ_U = BASE_SEQ.copy()
SEQ_B = BASE_SEQ.copy()
# Sample A and Unknown match at all 4 variable sites; Sample B differs at all 4
for idx, a_base, b_base in [(3, "T", "G"), (7, "A", "C"), (10, "G", "T"), (13, "A", "G")]:
    SEQ_A[idx] = a_base
    SEQ_U[idx] = a_base
    SEQ_B[idx] = b_base

# Shared band heights (normalized 0 = top/longer, 1 = bottom/shorter)
BANDS_A = [0.28, 0.74]
BANDS_U = [0.28, 0.74]
BANDS_B = [0.28, 0.51]


# ------------------------------------------------------------------------------
# Level Badge Helper (identical size and position on every spoken scene)
# ------------------------------------------------------------------------------
def level_badge(level_index):
    """Mini 4-rung HopLadder inside top-left safe area with level name in GOLD."""
    x_lad = -5.95
    y_bot = 1.92
    spacing = 0.36
    half = 0.22
    top_y = y_bot + 3 * spacing
    rails = VGroup(*[
        Line([x_lad + s * half, y_bot - 0.14, 0], [x_lad + s * half, top_y + 0.30, 0],
             color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x_lad - half, y_bot + i * spacing, 0], [x_lad + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=4.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line(
        [x_lad - half * 0.85, y_bot + level_index * spacing, 0],
        [x_lad + half * 0.85, y_bot + level_index * spacing, 0],
        color=GOLD, stroke_width=4.8,
    )
    gold_rung.layout_ok = True

    hx = hex_mascot(0.36)
    hx.move_to([x_lad, y_bot + level_index * spacing + hx.height / 2 + 0.02, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    label.move_to([x_lad + half + 0.20, y_bot + 1.5 * spacing, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.55:
        label.scale_to_fit_width(-3.55 - (x_lad + half + 0.20))

    g = VGroup(rails, rungs, gold_rung, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_rung
    g.hex = hx
    g.label = label
    g.x_lad = x_lad
    g.y_bot = y_bot
    g.spacing = spacing
    g.half = half
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_index, run_time=0.6):
    """Hop Hex up one rung, shift gold rung, cleanly remove old label before adding new."""
    y_new = badge.y_bot + new_index * badge.spacing
    new_hx_pos = np.array([badge.x_lad, y_new + badge.hex.height / 2 + 0.02, 0])
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_index], size=30, color=GOLD, weight=BOLD)
    new_label.move_to(old_label.get_left(), aligned_edge=LEFT)
    if new_label.get_right()[0] > -3.55:
        new_label.scale_to_fit_width(-3.55 - old_label.get_left()[0])

    # Remove old label cleanly during hop so two labels NEVER coexist
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(new_hx_pos),
        badge.gold.animate.move_to([badge.x_lad, y_new, 0]),
        FadeOut(old_label, run_time=run_time * 0.45),
        run_time=run_time * 0.75,
        rate_func=smooth,
    )
    badge.remove(old_label)
    scene.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = new_index
    scene.play(
        FadeIn(new_label, run_time=run_time * 0.35),
        badge.animate.scale(1.10),
        rate_func=there_and_back,
        run_time=0.28,
    )
    new_label.set_opacity(1.0)


# ------------------------------------------------------------------------------
# Reusable Domain Helpers
# ------------------------------------------------------------------------------
def make_tube(label_text=None, label_color=TEXT, height=2.2, width=0.82, liquid_frac=0.45,
              liquid_color="#A8323E", label_size=26):
    """Schematic sample tube with cap, glass outline, and liquid drop."""
    body = RoundedRectangle(
        corner_radius=width * 0.42, width=width, height=height,
        stroke_color=DNA_WHITE, stroke_width=3.2, fill_color="#2A3647", fill_opacity=0.92,
    )
    cap = RoundedRectangle(
        corner_radius=0.06, width=width * 1.12, height=0.26,
        stroke_color=DNA_WHITE, stroke_width=2.6, fill_color="#3E4E64", fill_opacity=1.0,
    ).next_to(body, UP, buff=-0.04)
    liq_h = (height - 0.28) * liquid_frac
    liquid = RoundedRectangle(
        corner_radius=width * 0.36, width=width - 0.14, height=liq_h,
        stroke_width=0, fill_color=liquid_color, fill_opacity=0.96,
    ).align_to(body, DOWN).shift(UP * 0.08)
    tube = VGroup(body, liquid, cap)
    if label_text:
        lab = T(label_text, size=label_size, color=label_color, weight=BOLD).next_to(cap, UP, buff=0.16)
        g = VGroup(tube, lab)
        g.tube, g.body, g.liquid, g.cap, g.label = tube, body, liquid, cap, lab
        return g
    tube.tube, tube.body, tube.liquid, tube.cap = tube, body, liquid, cap
    return tube


def make_dna_row(seq, center_y, start_x=-3.2, tile_w=0.48, tile_h=0.56, gap=0.08,
                 label_text=None, label_color=TEXT):
    """One schematic row of DNA letter tiles with optional colored sample label."""
    tiles = VGroup()
    for i, base in enumerate(seq):
        x = start_x + i * (tile_w + gap)
        rect = RoundedRectangle(
            corner_radius=0.08, width=tile_w, height=tile_h,
            stroke_color=DNA_GRAY, stroke_width=2.2, fill_color=TILE_FILL, fill_opacity=0.98,
        ).move_to([x, center_y, 0])
        letter = M(base, size=24, color=DNA_WHITE).move_to(rect)
        t = VGroup(rect, letter)
        t.rect, t.letter, t.base = rect, letter, base
        tiles.add(t)
    g = VGroup(tiles)
    g.tiles = tiles
    if label_text:
        lab = T(label_text, size=28, color=label_color, weight=BOLD)
        lab.next_to(tiles, LEFT, buff=0.32)
        g.add(lab)
        g.label = lab
    return g


def make_barcode_strip(seq, var_cols=VAR_COLS, width=2.4, height=0.48):
    """Neutral stripe barcode derived deterministically from the letters at var_cols."""
    style_map = {
        "A": (0.16, DNA_WHITE, 1.0),
        "T": (0.30, DNA_WHITE, 0.96),
        "G": (0.20, DNA_GRAY, 0.92),
        "C": (0.36, DNA_GRAY, 0.88),
    }
    frame = RoundedRectangle(
        corner_radius=0.06, width=width, height=height,
        stroke_color=DNA_WHITE, stroke_width=2.4, fill_color=PANEL_BG, fill_opacity=0.98,
    )
    bars = VGroup()
    n = len(var_cols)
    for k, col_idx in enumerate(var_cols):
        base = seq[col_idx]
        bw, col, op = style_map[base]
        bx = -width * 0.36 + k * (width * 0.72 / max(n - 1, 1))
        bar = Rectangle(width=bw, height=height * 0.74, stroke_width=0, fill_color=col, fill_opacity=op)
        bar.move_to([bx, 0, 0])
        bars.add(bar)
    g = VGroup(frame, bars)
    g.frame, g.bars = frame, bars
    return g


def make_ca_allele(n_repeats, unit_w=0.56, unit_h=0.44, center=ORIGIN, font_size=22):
    """Schematic microsatellite allele composed of n_repeats 'CA' blocks."""
    flank_l = Rectangle(width=0.28, height=unit_h * 0.56, stroke_color=DNA_GRAY,
                        stroke_width=2.2, fill_color="#3B4B61", fill_opacity=1.0)
    flank_r = flank_l.copy()
    blocks = VGroup()
    for _ in range(n_repeats):
        b = RoundedRectangle(corner_radius=0.06, width=unit_w, height=unit_h,
                             stroke_color=DNA_WHITE, stroke_width=2.2,
                             fill_color="#3D4E66", fill_opacity=0.98)
        txt = M("CA", size=font_size, color=DNA_WHITE).move_to(b)
        blocks.add(VGroup(b, txt))
    blocks.arrange(RIGHT, buff=0.08)
    g = VGroup(flank_l, blocks, flank_r).arrange(RIGHT, buff=0.08).move_to(center)
    g.blocks = blocks
    return g


def make_gel_lane(center_x, y_top, y_bot, width=1.15, bands=(), label_text=None,
                  label_color=TEXT, label_size=26, mesh_rows=10, band_h=0.16):
    """One vertical schematic gel lane with well, faint mesh, and neutral WHITE bands."""
    h = y_top - y_bot
    yc = (y_top + y_bot) / 2
    box = RoundedRectangle(
        corner_radius=0.10, width=width, height=h,
        stroke_color=DNA_WHITE, stroke_width=2.8, fill_color=GEL_BG, fill_opacity=0.98,
    ).move_to([center_x, yc, 0])
    mesh = VGroup()
    for i in range(1, mesh_rows):
        ym = y_top - i * h / mesh_rows
        ln = Line([center_x - width / 2 + 0.06, ym, 0], [center_x + width / 2 - 0.06, ym, 0],
                  color=GEL_MESH, stroke_width=1.4)
        ln.layout_ok = True
        mesh.add(ln)
    well = Rectangle(width=width * 0.62, height=0.16, stroke_color=DNA_GRAY, stroke_width=2.2,
                     fill_color="#111822", fill_opacity=1.0).move_to([center_x, y_top - 0.16, 0])
    band_mobs = VGroup()
    inner_top = y_top - 0.40
    inner_bot = y_bot + 0.25
    for frac in bands:
        yb = inner_top - frac * (inner_top - inner_bot)
        b = RoundedRectangle(
            corner_radius=0.04, width=width * 0.74, height=band_h,
            stroke_width=0, fill_color=DNA_WHITE, fill_opacity=1.0,
        ).move_to([center_x, yb, 0])
        band_mobs.add(b)
    g = VGroup(box, mesh, well, band_mobs)
    g.box, g.mesh, g.well, g.bands = box, mesh, well, band_mobs
    g.inner_top, g.inner_bot = inner_top, inner_bot
    if label_text:
        lab = T(label_text, size=label_size, color=label_color, weight=BOLD)
        lab.next_to(box, UP, buff=0.16)
        g.add(lab)
        g.label = lab
    return g


def band_y(lane, frac):
    return lane.inner_top - frac * (lane.inner_top - lane.inner_bot)


def make_check(color=GREEN, size=0.34):
    p1 = np.array([-0.5, 0.0, 0]) * size
    p2 = np.array([-0.1, -0.42, 0]) * size
    p3 = np.array([0.55, 0.42, 0]) * size
    m = VMobject(stroke_color=color, stroke_width=6.5)
    m.set_points_as_corners([p1, p2, p3])
    m.set_cap_style(CapStyleType.ROUND)
    m.joint_type = LineJointType.ROUND
    return m


def make_cross(color=RED, size=0.28):
    a = Line([-size, -size, 0], [size, size, 0], color=color, stroke_width=6.5)
    b = Line([-size, size, 0], [size, -size, 0], color=color, stroke_width=6.5)
    return VGroup(a, b)


def make_chrom_rod(center=ORIGIN, width=0.62, height=2.75, color=DNA_GRAY):
    """Schematic paired chromosome rod (no molecular structure)."""
    rod = RoundedRectangle(
        corner_radius=width * 0.48, width=width, height=height,
        stroke_color=DNA_WHITE, stroke_width=3.0, fill_color=color, fill_opacity=0.34,
    ).move_to(center)
    pinch = Line(rod.get_left() + RIGHT * 0.04, rod.get_right() + LEFT * 0.04,
                 color=DNA_WHITE, stroke_width=2.5)
    return VGroup(rod, pinch)


def make_pedigree(scale=1.0, dashed_fix=False):
    """Small schematic pedigree tree (squares/circles/lines, no people)."""
    p1 = Square(side_length=0.46, stroke_color=DNA_WHITE, stroke_width=2.8, fill_color=DNA_GRAY, fill_opacity=0.35)
    p2 = Circle(radius=0.23, stroke_color=DNA_WHITE, stroke_width=2.8, fill_color=DNA_GRAY, fill_opacity=0.35)
    top = VGroup(p1, p2).arrange(RIGHT, buff=0.95)
    mid_top = Line(p1.get_right(), p2.get_left(), color=DNA_WHITE, stroke_width=2.8)
    c1 = Square(side_length=0.44, stroke_color=DNA_WHITE, stroke_width=2.8, fill_color=DNA_GRAY, fill_opacity=0.35)
    c2 = Circle(radius=0.22, stroke_color=DNA_WHITE, stroke_width=2.8, fill_color=DNA_GRAY, fill_opacity=0.35)
    bot = VGroup(c1, c2).arrange(RIGHT, buff=0.85).next_to(top, DOWN, buff=0.72)
    drop_y = (top.get_bottom()[1] + bot.get_top()[1]) / 2
    stem = Line(mid_top.get_center(), [mid_top.get_center()[0], drop_y, 0], color=DNA_WHITE, stroke_width=2.8)
    bar = Line([c1.get_center()[0], drop_y, 0], [c2.get_center()[0], drop_y, 0], color=DNA_WHITE, stroke_width=2.8)
    l1 = Line([c1.get_center()[0], drop_y, 0], c1.get_top(), color=DNA_WHITE, stroke_width=2.8)
    if dashed_fix:
        l2 = DashedLine([c2.get_center()[0], drop_y, 0], c2.get_top(), color=DNA_WHITE, stroke_width=3.0, dash_length=0.1)
    else:
        l2 = Line([c2.get_center()[0], drop_y, 0], c2.get_top(), color=DNA_WHITE, stroke_width=2.8)
    g = VGroup(top, mid_top, bot, stem, bar, l1, l2).scale(scale)
    g.l2 = l2
    return g


# ------------------------------------------------------------------------------
# S00: Hook (Grade 7, no level badge per TASK.md override)
# ------------------------------------------------------------------------------
class S00G7Hook(SpokenScene):
    def construct(self):
        rack_base = RoundedRectangle(
            corner_radius=0.12, width=9.4, height=0.44,
            stroke_color=DNA_WHITE, stroke_width=3.0, fill_color="#344358", fill_opacity=1.0,
        ).move_to([0, -1.75, 0])
        t_a = make_tube("Sample A", COL_A, height=2.9, width=1.18, liquid_frac=0.44)
        t_b = make_tube("Sample B", COL_B, height=2.9, width=1.18, liquid_frac=0.44)
        t_u = make_tube("Unknown", COL_U, height=2.9, width=1.18, liquid_frac=0.44)
        tubes = VGroup(t_a, t_b, t_u).arrange(RIGHT, buff=1.65).move_to([0, 0.05, 0])
        rack = VGroup(rack_base, tubes)
        self.play(FadeIn(rack), run_time=0.55)

        # On 'look alike': all three drops pulse identically
        self.at("look alike")
        self.play(
            *[t.liquid.animate.scale(1.12) for t in (t_a, t_b, t_u)],
            rate_func=there_and_back, run_time=0.65,
        )
        self.play(
            *[t.liquid.animate.scale(1.10) for t in (t_a, t_b, t_u)],
            rate_func=there_and_back, run_time=0.55,
        )

        # On 'compare the DNA inside them': zoom smoothly into aligned schematic DNA rows
        self.at("compare the DNA inside them")
        tag = scope_tag("schematic")
        row_a = make_dna_row(SEQ_A, 1.35, start_x=-3.2, label_text="Sample A", label_color=COL_A)
        row_b = make_dna_row(SEQ_B, 0.05, start_x=-3.2, label_text="Sample B", label_color=COL_B)
        row_u = make_dna_row(SEQ_U, -1.25, start_x=-3.2, label_text="Unknown", label_color=COL_U)
        rows = VGroup(row_a, row_b, row_u)
        self.play(
            rack.animate.scale(1.7).set_opacity(0.0),
            FadeIn(rows, scale=0.84),
            FadeIn(tag),
            run_time=1.0,
        )
        self.remove(rack)

        # On 'without reading every letter': fixed-width sliding window computed from ValueTracker
        self.at("without reading every letter")
        rng = np.random.default_rng(7)
        stream_chars = list(rng.choice(["A", "C", "G", "T"], size=120))
        window_n = 22
        stream_bg = RoundedRectangle(
            corner_radius=0.10, width=11.8, height=0.80,
            stroke_color=DNA_WHITE, stroke_width=2.6, fill_color=PANEL_BG, fill_opacity=0.98,
        ).move_to([0, -2.55, 0])
        idx_tracker = ValueTracker(0.0)

        def render_window():
            k = int(idx_tracker.get_value()) % (len(stream_chars) - window_n)
            s = " ".join(stream_chars[k:k + window_n])
            return M(s, size=26, color=DNA_WHITE).move_to([0, -2.55, 0])

        window_text = always_redraw(render_window)
        self.add(stream_bg, window_text)
        self.play(
            idx_tracker.animate.set_value(72.0),
            run_time=max(1.2, self.duration - self.elapsed() - 0.15),
            rate_func=linear,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S01: Title Card (standard)
# ------------------------------------------------------------------------------
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Genotyping with DNA Markers, From Barcodes to Controls"


# ------------------------------------------------------------------------------
# S02: Grade 7 — Barcode
# ------------------------------------------------------------------------------
class S02G7Barcode(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        row_a = make_dna_row(SEQ_A, 1.05, start_x=-2.75, tile_w=0.45, tile_h=0.56, gap=0.07,
                             label_text="Sample A", label_color=COL_A)
        row_b = make_dna_row(SEQ_B, 0.05, start_x=-2.75, tile_w=0.45, tile_h=0.56, gap=0.07,
                             label_text="Sample B", label_color=COL_B)
        row_u = make_dna_row(SEQ_U, -0.95, start_x=-2.75, tile_w=0.45, tile_h=0.56, gap=0.07,
                             label_text="Unknown", label_color=COL_U)
        rows = VGroup(row_a, row_b, row_u)
        self.add(badge, rows, tag)

        # Heading on spoken words
        self.at("genotyping with DNA markers")
        head = T("Genotyping with DNA markers", size=36, color=TEXT, weight=BOLD)
        head.move_to([1.05, 2.75, 0])
        self.play(FadeIn(head, shift=DOWN * 0.12), run_time=0.65)

        # On 'Most DNA letters match': matching tiles dim slightly (keeping high contrast)
        self.at("Most DNA letters match")
        dim_anims = []
        for row in (row_a, row_b, row_u):
            for i, tile in enumerate(row.tiles):
                if i not in VAR_COLS:
                    dim_anims.append(tile.rect.animate.set_fill(color=TILE_DIM_FILL, opacity=0.90).set_stroke(color="#4C5A6E", width=1.6))
                    dim_anims.append(tile.letter.animate.set_color(DNA_DIM))
        self.play(*dim_anims, run_time=0.95)

        # On 'a few places where DNA varies': 4 columns brighten in WHITE outline and magnify
        self.at("a few places where DNA varies")
        col_boxes = VGroup()
        hl_anims = []
        for idx in VAR_COLS:
            tiles_col = VGroup(row_a.tiles[idx], row_b.tiles[idx], row_u.tiles[idx])
            rect = SurroundingRectangle(tiles_col, color=DNA_WHITE, stroke_width=3.5, buff=0.07, corner_radius=0.08)
            col_boxes.add(rect)
            for t in tiles_col:
                hl_anims.append(t.rect.animate.set_stroke(DNA_WHITE, width=3.2).set_fill("#3B4E68", opacity=1.0))
                hl_anims.append(t.animate.scale(1.12))
        self.play(Create(col_boxes), *hl_anims, run_time=1.05)

        # On 'like a barcode': compact neutral barcode strip forms beneath each sample
        self.at("like a barcode")
        bc_a = make_barcode_strip(SEQ_A, width=2.45, height=0.52)
        bc_b = make_barcode_strip(SEQ_B, width=2.45, height=0.52)
        bc_u = make_barcode_strip(SEQ_U, width=2.45, height=0.52)
        la = T("Sample A", size=26, color=COL_A, weight=BOLD)
        lb = T("Sample B", size=26, color=COL_B, weight=BOLD)
        lu = T("Unknown", size=26, color=COL_U, weight=BOLD)
        g_a = VGroup(la, bc_a).arrange(DOWN, buff=0.10)
        g_b = VGroup(lb, bc_b).arrange(DOWN, buff=0.10)
        g_u = VGroup(lu, bc_u).arrange(DOWN, buff=0.10)
        barcodes = VGroup(g_a, g_b, g_u).arrange(RIGHT, buff=0.95).move_to([0.0, -2.35, 0])
        self.play(
            FadeIn(g_a, shift=UP * 0.15),
            FadeIn(g_b, shift=UP * 0.15),
            FadeIn(g_u, shift=UP * 0.15),
            run_time=1.1,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S03: High school — Locus, Alleles, Microsatellites & SNPs
# ------------------------------------------------------------------------------
class S03HsMarkers(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        c1 = make_chrom_rod(center=[-0.85, 1.45, 0], width=0.62, height=2.65)
        c2 = make_chrom_rod(center=[0.85, 1.45, 0], width=0.62, height=2.65)
        chroms = VGroup(c1, c2).move_to([0.65, 1.45, 0])
        self.add(badge, chroms, tag)

        # Cue: hop Grade 7 -> High school on "a spot on"
        self.at("a spot on")
        hop_badge(self, badge, 1, run_time=0.6)

        # On 'locus': same band outlined WHITE on both chromosomes
        self.at("locus")
        b1 = Rectangle(width=0.66, height=0.30, stroke_color=DNA_WHITE, stroke_width=3.8,
                       fill_color=DNA_WHITE, fill_opacity=0.38).move_to(c1.get_center() + UP * 0.45)
        b2 = b1.copy().move_to(c2.get_center() + UP * 0.45)
        locus_lab = T("locus", size=30, color=TEXT, weight=BOLD).next_to(b2, RIGHT, buff=0.38)
        self.play(Create(b1), Create(b2), FadeIn(locus_lab), run_time=0.65)

        # On 'alleles': zoom connectors into two allele versions below
        self.at("alleles")
        box_a1 = RoundedRectangle(corner_radius=0.10, width=2.4, height=0.60, stroke_color=DNA_WHITE,
                                  stroke_width=2.8, fill_color=TILE_FILL, fill_opacity=0.98)
        box_a2 = box_a1.copy()
        al_preview = VGroup(box_a1, box_a2).arrange(DOWN, buff=0.28).move_to([0.65, -1.05, 0])
        al_lab = T("alleles", size=30, color=TEXT, weight=BOLD).next_to(al_preview, RIGHT, buff=0.38)
        z1 = DashedLine(b1.get_bottom(), box_a1.get_left(), color=DNA_WHITE, stroke_width=2.4)
        z2 = DashedLine(b2.get_bottom(), box_a2.get_right(), color=DNA_WHITE, stroke_width=2.4)
        self.play(Create(z1), Create(z2), FadeIn(al_preview), FadeIn(al_lab), run_time=0.75)

        # On 'Microsatellites': 3 vs 6 'CA' repeat blocks
        self.at("Microsatellites")
        self.play(FadeOut(z1), FadeOut(z2), FadeOut(al_preview), FadeOut(al_lab), run_time=0.35)
        ms_head = T("microsatellite", size=32, color=TEXT, weight=BOLD).move_to([0.65, -0.25, 0])
        ms_short = make_ca_allele(3, unit_w=0.62, unit_h=0.48, center=[0.0, -1.15, 0])
        ms_short.align_to([-2.4, 0, 0], LEFT)
        ms_long_3 = make_ca_allele(3, unit_w=0.62, unit_h=0.48, center=[0.0, -2.05, 0])
        ms_long_3.align_to([-2.4, 0, 0], LEFT)
        self.play(FadeIn(ms_head), FadeIn(ms_short), FadeIn(ms_long_3), run_time=0.65)

        # On 'changing their length': second allele grows from 3 to 6 repeats
        self.at("changing their length")
        ms_long_6 = make_ca_allele(6, unit_w=0.62, unit_h=0.48, center=[0.0, -2.05, 0])
        ms_long_6.align_to([-2.4, 0, 0], LEFT)
        self.play(Transform(ms_long_3, ms_long_6), run_time=0.95)

        # On 'Single nucleotide polymorphisms': clear microsatellite, show equal-length SNP pair
        self.at("Single nucleotide polymorphisms")
        self.play(FadeOut(ms_head), FadeOut(ms_short), FadeOut(ms_long_3),
                  FadeOut(chroms), FadeOut(b1), FadeOut(b2), FadeOut(locus_lab), run_time=0.45)

        snp_head = T("SNP (single-nucleotide polymorphism)", size=32, color=TEXT, weight=BOLD).move_to([0.5, 1.50, 0])
        s1_seq = list("CTAGCATGGTA")
        s2_seq = list("CTAGCGTGGTA")
        snp_row1 = make_dna_row(s1_seq, 0.35, start_x=-2.9, tile_w=0.54, tile_h=0.64, gap=0.07)
        snp_row2 = make_dna_row(s2_seq, -0.78, start_x=-2.9, tile_w=0.54, tile_h=0.64, gap=0.07)
        diff_col = VGroup(snp_row1.tiles[5], snp_row2.tiles[5])
        snp_box = SurroundingRectangle(diff_col, color=DNA_WHITE, stroke_width=3.8, buff=0.08, corner_radius=0.08)
        self.play(FadeIn(snp_head), FadeIn(snp_row1), FadeIn(snp_row2), Create(snp_box), run_time=0.8)

        # On 'read by letter': equal-length ruler below + highlight differing tile
        self.at("read by letter")
        x_l = snp_row2.tiles[0].get_left()[0]
        x_r = snp_row2.tiles[-1].get_right()[0]
        ruler = VGroup(
            Line([x_l, -1.72, 0], [x_r, -1.72, 0], color=DNA_WHITE, stroke_width=3.4),
            Line([x_l, -1.56, 0], [x_l, -1.88, 0], color=DNA_WHITE, stroke_width=3.4),
            Line([x_r, -1.56, 0], [x_r, -1.88, 0], color=DNA_WHITE, stroke_width=3.4),
        )
        ruler_lab = T("equal length — differs at 1 letter", size=28, color=TEXT).next_to(ruler, DOWN, buff=0.18)
        self.play(Create(ruler), FadeIn(ruler_lab), run_time=0.6)
        self.play(
            snp_row1.tiles[5].animate.scale(1.16),
            snp_row2.tiles[5].animate.scale(1.16),
            rate_func=there_and_back, run_time=0.65,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S04: High school — Copying & Gel Electrophoresis
# ------------------------------------------------------------------------------
class S04HsReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Left: schematic locus with 3 and 6 repeat blocks (no CA text inside tiny boxes so zero overflow!)
        def make_repeat_bar(n_rep, center):
            blocks = VGroup(*[
                RoundedRectangle(corner_radius=0.05, width=0.38, height=0.28,
                                 stroke_color=DNA_WHITE, stroke_width=2.0,
                                 fill_color="#4A5E78", fill_opacity=1.0)
                for _ in range(n_rep)
            ]).arrange(RIGHT, buff=0.07)
            fl = Rectangle(width=0.22, height=0.14, stroke_width=0, fill_color=DNA_GRAY)
            fr = fl.copy()
            return VGroup(fl, blocks, fr).arrange(RIGHT, buff=0.06).move_to(center)

        short_seed = make_repeat_bar(3, [-3.3, 0.72, 0])
        long_seed = make_repeat_bar(6, [-3.3, -0.82, 0])
        copy_box = RoundedRectangle(corner_radius=0.14, width=4.6, height=3.4,
                                    stroke_color=DNA_WHITE, stroke_width=2.4, fill_color=PANEL_BG, fill_opacity=0.90)
        copy_box.move_to([-3.3, -0.05, 0])
        copy_lab = T("copying CA repeats", size=26, color=TEXT, weight=BOLD).next_to(copy_box, UP, buff=0.16)

        # Right: large vertical gel lane (> 60% of frame height)
        gel = make_gel_lane(center_x=2.3, y_top=2.55, y_bot=-2.65, width=2.45, bands=(), mesh_rows=12)
        e_minus = M("−", size=40, color=TEXT).next_to(gel.box, UP, buff=0.16)
        e_plus = M("+", size=40, color=TEXT).next_to(gel.box, DOWN, buff=0.16)
        self.add(badge, tag, copy_box, copy_lab, short_seed, long_seed, gel, e_minus, e_plus)

        # On 'copy a locus many times': multiply into clean, non-overlapping stacks
        self.at("copy a locus many times")
        short_copies = VGroup(*[make_repeat_bar(3, [-3.3, 0.72 + k * 0.36, 0]) for k in range(1, 3)])
        long_copies = VGroup(*[make_repeat_bar(6, [-3.3, -0.82 - k * 0.36, 0]) for k in range(1, 3)])
        self.play(
            LaggedStart(*[FadeIn(c, shift=UP * 0.10) for c in short_copies], lag_ratio=0.22),
            LaggedStart(*[FadeIn(c, shift=DOWN * 0.10) for c in long_copies], lag_ratio=0.22),
            run_time=1.35,
        )

        # On 'electric field pulls': copies enter top well, inset clears, move down toward '+'
        self.at("electric field pulls")
        short_bars = VGroup()
        long_bars = VGroup()
        rng = np.random.default_rng(7)
        y_well = gel.well.get_center()[1] - 0.18
        for i in range(5):
            sx = 2.3 + rng.uniform(-0.46, 0.46)
            lx = 2.3 + rng.uniform(-0.26, 0.26)
            sb = RoundedRectangle(corner_radius=0.04, width=0.64, height=0.13,
                                  stroke_width=0, fill_color=DNA_GRAY, fill_opacity=0.98)
            sb.move_to([sx, y_well - i * 0.09, 0])
            lb = RoundedRectangle(corner_radius=0.04, width=1.28, height=0.13,
                                  stroke_width=0, fill_color=DNA_WHITE, fill_opacity=0.95)
            lb.move_to([lx, y_well - i * 0.09, 0])
            short_bars.add(sb)
            long_bars.add(lb)

        neg_tag = M("DNA (−)", size=24, color=TEXT).next_to(gel.box, LEFT, buff=0.35).align_to([0, y_well, 0], UP)
        self.play(
            FadeOut(copy_box), FadeOut(copy_lab), FadeOut(short_seed), FadeOut(long_seed),
            FadeOut(short_copies), FadeOut(long_copies),
            FadeIn(short_bars), FadeIn(long_bars), FadeIn(neg_tag),
            run_time=0.75,
        )

        y_short_mid = band_y(gel, 0.44)
        y_long_mid = band_y(gel, 0.20)
        self.play(
            *[b.animate.set_y(y_short_mid + rng.uniform(-0.14, 0.14)) for b in short_bars],
            *[b.animate.set_y(y_long_mid + rng.uniform(-0.12, 0.12)) for b in long_bars],
            neg_tag.animate.set_y((y_short_mid + y_long_mid) / 2),
            run_time=1.8, rate_func=linear,
        )

        # On 'shorter ones slip through faster': short copies pull well ahead
        self.at("shorter ones slip through faster")
        y_short_end = band_y(gel, 0.78)
        y_long_end = band_y(gel, 0.28)
        short_lab = T("shorter — faster", size=26, color=TEXT, weight=BOLD).next_to(
            [gel.box.get_right()[0], y_short_end, 0], RIGHT, buff=0.35)
        long_lab = T("longer — slower", size=26, color=TEXT, weight=BOLD).next_to(
            [gel.box.get_right()[0], y_long_end, 0], RIGHT, buff=0.35)
        self.play(
            *[b.animate.set_y(y_short_end + rng.uniform(-0.10, 0.10)) for b in short_bars],
            *[b.animate.set_y(y_long_end + rng.uniform(-0.10, 0.10)) for b in long_bars],
            FadeOut(neg_tag),
            FadeIn(short_lab), FadeIn(long_lab),
            run_time=2.2, rate_func=smooth,
        )

        # On 'collect into one band': each length merges into one horizontal WHITE band
        self.at("collect into one band")
        band_short = RoundedRectangle(corner_radius=0.05, width=gel.box.width * 0.76, height=0.20,
                                      stroke_width=0, fill_color=DNA_WHITE, fill_opacity=1.0).move_to([2.3, y_short_end, 0])
        band_long = RoundedRectangle(corner_radius=0.05, width=gel.box.width * 0.76, height=0.20,
                                     stroke_width=0, fill_color=DNA_WHITE, fill_opacity=1.0).move_to([2.3, y_long_end, 0])
        self.play(
            ReplacementTransform(short_bars, band_short),
            ReplacementTransform(long_bars, band_long),
            run_time=1.0,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S05: High school — Common Uses (quick labeled objects, no people/animals)
# ------------------------------------------------------------------------------
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        gel = make_gel_lane(center_x=2.3, y_top=2.55, y_bot=-2.65, width=2.45, bands=BANDS_A, mesh_rows=12)
        self.add(badge, tag, gel)

        small_gel = make_gel_lane(center_x=-5.25, y_top=1.05, y_bot=-2.25, width=1.10, bands=BANDS_A, mesh_rows=8)
        self.play(ReplacementTransform(gel, small_gel), run_time=0.8)

        label_y = -1.65

        # Clause 1: wildlife biologists -> schematic pedigree tree
        self.at("wildlife biologists")
        ped = make_pedigree(scale=1.02)
        ped_lab = T("wildlife biologist", size=22, color=TEXT, weight=BOLD).move_to([-2.35, label_y, 0])
        ped.next_to(ped_lab, UP, buff=0.32)
        g1 = VGroup(ped, ped_lab)
        self.play(FadeIn(g1, shift=UP * 0.15), run_time=0.5)

        # Clause 2: conservation biologists -> habitat patches + dashed link to 'possible source'
        self.at("conservation biologists")
        p_src = RoundedRectangle(corner_radius=0.26, width=1.28, height=0.86, stroke_color=DNA_WHITE,
                                 stroke_width=2.8, fill_color=DNA_GRAY, fill_opacity=0.35)
        p_smp = RoundedRectangle(corner_radius=0.22, width=0.98, height=0.66, stroke_color=DNA_WHITE,
                                 stroke_width=2.8, fill_color=DNA_GRAY, fill_opacity=0.35)
        p_src.move_to([0.60, 0.32, 0])
        p_smp.move_to([1.82, -0.62, 0])
        src_lab = T("possible source", size=22, color=TEXT).next_to(p_src, UP, buff=0.12)
        dlink = DashedLine(p_smp.get_left(), p_src.get_bottom(), color=DNA_WHITE, stroke_width=2.8, dash_length=0.10)
        map_pic = VGroup(p_src, p_smp, dlink, src_lab)
        map_lab = T("conservation biologist", size=22, color=TEXT, weight=BOLD).move_to([1.15, label_y, 0])
        map_pic.next_to(map_lab, UP, buff=0.32)
        g2 = VGroup(map_pic, map_lab)
        self.play(FadeIn(g2, shift=UP * 0.15), run_time=0.5)

        # Clause 3: clinical geneticists -> 3 short chromosome bars beside a lab slide
        self.at("clinical geneticists")
        slide = RoundedRectangle(corner_radius=0.08, width=2.05, height=0.92, stroke_color=DNA_WHITE,
                                 stroke_width=2.8, fill_color=PANEL_BG, fill_opacity=0.98)
        bars3 = VGroup(*[
            RoundedRectangle(corner_radius=0.08, width=0.24, height=0.64, stroke_color=DNA_WHITE,
                             stroke_width=2.4, fill_color=DNA_GRAY, fill_opacity=0.50)
            for _ in range(3)
        ]).arrange(RIGHT, buff=0.18).move_to(slide)
        clin_pic = VGroup(slide, bars3)
        clin_lab = T("clinical geneticist", size=22, color=TEXT, weight=BOLD).move_to([4.65, label_y, 0])
        clin_pic.next_to(clin_lab, UP, buff=0.40)
        g3 = VGroup(clin_pic, clin_lab)
        self.play(FadeIn(g3, shift=UP * 0.15), run_time=0.40)

        self.wait(max(0.2, self.duration - self.elapsed() - 0.30))
        self.play(FadeOut(g1), FadeOut(g2), FadeOut(g3), run_time=0.25)
        self.finish()


# ------------------------------------------------------------------------------
# S06: College — Two Copies, Homozygote vs Heterozygote, 3-Lane Gel
# ------------------------------------------------------------------------------
class S06ColGel(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Larger nucleus so 'from parent 1' / 'from parent 2' sit well inside with zero edge contact
        nuc = Circle(radius=1.62, stroke_color=DNA_WHITE, stroke_width=3.2, fill_color=PANEL_BG, fill_opacity=0.98)
        nuc.move_to([-2.4, -0.15, 0])
        c_p1 = RoundedRectangle(corner_radius=0.05, width=0.82, height=0.18,
                                stroke_width=0, fill_color=DNA_WHITE, fill_opacity=1.0)
        c_p2 = RoundedRectangle(corner_radius=0.05, width=1.42, height=0.18,
                                stroke_width=0, fill_color=DNA_WHITE, fill_opacity=1.0)
        c_p1.move_to(nuc.get_center() + UP * 0.34).set_z_index(10)
        c_p2.move_to(nuc.get_center() + DOWN * 0.34).set_z_index(10)
        t_p1 = T("from parent 1", size=24, color=TEXT).next_to(c_p1, UP, buff=0.14).set_z_index(10)
        t_p2 = T("from parent 2", size=24, color=TEXT).next_to(c_p2, DOWN, buff=0.14).set_z_index(10)
        inset_lane = make_gel_lane(center_x=1.85, y_top=2.05, y_bot=-2.35, width=1.80, bands=(), mesh_rows=9)
        inset = VGroup(nuc, c_p1, c_p2, t_p1, t_p2, inset_lane)
        self.add(badge, tag, inset)

        # Hop High school -> College on "a nucleus usually"
        self.at("a nucleus usually")
        hop_badge(self, badge, 2, run_time=0.6)

        # Highlight each parental copy when named
        self.at("one from each parent")
        self.play(
            c_p1.animate.scale(1.14),
            c_p2.animate.scale(1.14),
            rate_func=there_and_back,
            run_time=0.9,
        )

        # On 'Different repeat lengths': two fragments run to two heights
        self.at("Different repeat lengths")
        f1 = c_p1.copy().move_to([1.85, inset_lane.well.get_center()[1] - 0.15, 0]).set_z_index(10)
        f2 = c_p2.copy().move_to([1.85, inset_lane.well.get_center()[1] - 0.15, 0]).set_z_index(10)
        self.add(f1, f2)
        two_lab = T("2 bands", size=28, color=TEXT, weight=BOLD).next_to(inset_lane.box, RIGHT, buff=0.35)
        self.play(
            f1.animate.move_to([1.85, band_y(inset_lane, 0.72), 0]),
            f2.animate.move_to([1.85, band_y(inset_lane, 0.28), 0]),
            FadeIn(two_lab),
            run_time=1.05,
        )

        # On 'equal lengths stack': two equal-length fragments run to same height & merge
        self.at("equal lengths stack")
        self.play(FadeOut(f1), FadeOut(f2), FadeOut(two_lab), run_time=0.25)
        e1 = RoundedRectangle(corner_radius=0.05, width=1.05, height=0.18,
                              stroke_width=0, fill_color=DNA_WHITE, fill_opacity=1.0).set_z_index(10)
        e2 = e1.copy().set_z_index(10)
        e1.move_to([1.85, inset_lane.well.get_center()[1] - 0.15, 0])
        e2.move_to([1.85, inset_lane.well.get_center()[1] - 0.15, 0])
        one_lab = T("1 band", size=28, color=TEXT, weight=BOLD).next_to(inset_lane.box, RIGHT, buff=0.35)
        self.add(e1, e2)
        self.play(
            e1.animate.move_to([1.85, band_y(inset_lane, 0.50), 0]),
            e2.animate.move_to([1.85, band_y(inset_lane, 0.50), 0]),
            FadeIn(one_lab),
            run_time=1.0,
        )

        # On 'The unknown shares both bands': clear inset, show 3-lane main gel
        self.at("The unknown shares both bands")
        self.play(FadeOut(inset), FadeOut(e1), FadeOut(e2), FadeOut(one_lab), run_time=0.4)

        y_top, y_bot = 2.05, -2.45
        lane_a = make_gel_lane(-1.25, y_top, y_bot, width=1.55, bands=BANDS_A, label_text="Sample A", label_color=COL_A)
        lane_u = make_gel_lane(1.05, y_top, y_bot, width=1.55, bands=BANDS_U, label_text="Unknown", label_color=COL_U)
        lane_b = make_gel_lane(3.35, y_top, y_bot, width=1.55, bands=BANDS_B, label_text="Sample B", label_color=COL_B)
        longer_t = T("longer", size=24, color=TEXT).next_to([lane_a.box.get_left()[0], y_top - 0.35, 0], LEFT, buff=0.25)
        shorter_t = T("shorter", size=24, color=TEXT).next_to([lane_a.box.get_left()[0], y_bot + 0.35, 0], LEFT, buff=0.25)
        g_top = DashedLine(lane_a.bands[0].get_left(), lane_u.bands[0].get_right(), color=DNA_WHITE, stroke_width=2.4)
        g_bot = DashedLine(lane_a.bands[1].get_left(), lane_u.bands[1].get_right(), color=DNA_WHITE, stroke_width=2.4)
        chk = make_check(GREEN, 0.34).move_to([-1.25, -2.95, 0])
        match_tag = T("match at this locus", size=24, color=GREEN, weight=BOLD).next_to(chk, RIGHT, buff=0.18)
        self.play(
            FadeIn(lane_a), FadeIn(lane_u), FadeIn(lane_b),
            FadeIn(longer_t), FadeIn(shorter_t),
            Create(g_top), Create(g_bot),
            Create(chk), FadeIn(match_tag),
            run_time=0.95,
        )

        # On 'while sample B shares only one': red outline on Sample B's middle band
        self.at("while sample B shares only one")
        b_ring = SurroundingRectangle(lane_b.bands[1], color=RED, stroke_width=4.0, buff=0.07, corner_radius=0.06)
        self.play(Create(b_ring), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------------------
# S07: College — Predict Independence Product
# ------------------------------------------------------------------------------
def build_predict_world():
    """Shared builder for S07 and S08 Pause so frames match seamlessly."""
    badge = level_badge(2)
    panels = VGroup()
    fracs = VGroup()
    xs = [-3.65, 0.0, 3.65]
    for i, x in enumerate(xs):
        la = make_gel_lane(x - 0.62, 1.05, -0.78, width=0.94, bands=BANDS_A,
                           label_text="A", label_color=COL_A, label_size=22, mesh_rows=5, band_h=0.12)
        lu = make_gel_lane(x + 0.62, 1.05, -0.78, width=0.94, bands=BANDS_U,
                           label_text="U", label_color=COL_U, label_size=22, mesh_rows=5, band_h=0.12)
        box = SurroundingRectangle(VGroup(la, lu), color=DNA_WHITE, stroke_width=2.2, buff=0.16, corner_radius=0.12)
        ttl = T(f"Locus {i + 1}", size=26, color=TEXT, weight=BOLD).next_to(box, UP, buff=0.12)
        p = VGroup(box, la, lu, ttl)
        p.la, p.lu, p.box, p.ttl = la, lu, box, ttl
        panels.add(p)
        f = M("1/4", size=34, color=TEXT).move_to([x, -1.45, 0])
        fracs.add(f)
    return badge, panels, fracs


class S07ColPredict(SpokenScene):
    def construct(self):
        badge, panels, fracs = build_predict_world()
        self.add(badge, panels[0])
        self.play(FadeIn(panels[1], shift=UP * 0.15), run_time=0.7)
        self.play(FadeIn(panels[2], shift=UP * 0.15), run_time=0.7)

        # Draw match guides sequentially during first sentence to show matching evidence
        self.at("unrelated individuals")
        guides = VGroup()
        for p in panels:
            gt = DashedLine(p.la.bands[0].get_left(), p.lu.bands[0].get_right(), color=DNA_GRAY, stroke_width=2.0)
            gb = DashedLine(p.la.bands[1].get_left(), p.lu.bands[1].get_right(), color=DNA_GRAY, stroke_width=2.0)
            guides.add(VGroup(gt, gb))
        self.play(LaggedStart(*[Create(g) for g in guides], lag_ratio=0.35), run_time=1.8)

        # Cue: rate assumption
        self.at("one in four unrelated individuals")
        rate_note = T("assumed match rate, unrelated", size=24, color=TEXT).move_to([0.0, -2.05, 0])
        self.play(
            LaggedStart(*[FadeIn(f, shift=UP * 0.12) for f in fracs], lag_ratio=0.32),
            FadeIn(rate_note),
            run_time=1.6,
        )

        # Cue: chances multiply
        self.at("chances multiply")
        x1 = M("×", size=36, color=TEXT).move_to([-1.82, -1.45, 0])
        x2 = M("×", size=36, color=TEXT).move_to([1.82, -1.45, 0])
        eq_q = M("= ?", size=36, color=TEXT).move_to([5.22, -1.45, 0])
        self.play(FadeIn(x1), FadeIn(x2), FadeIn(eq_q), run_time=0.8)

        # Highlight independence sequentially while narrator explains
        self.at("one match says nothing")
        for p in panels:
            self.play(p.box.animate.set_stroke(GOLD, width=3.6), rate_func=there_and_back, run_time=0.55)

        # Cue: final question card
        self.at("What is the chance")
        qcard = question_card("Chance an unrelated individual matches all 3?", y=-3.05, max_w=10.0, size=30)
        self.play(FadeIn(qcard, shift=UP * 0.12), run_time=0.75)
        self.finish()


# ------------------------------------------------------------------------------
# S08: Predict Pause (silent 4.5 s)
# ------------------------------------------------------------------------------
class S08Pause(PredictPause):
    QUESTION = "Chance an unrelated individual matches all 3?"
    SECONDS = 4.5
    CARD = {"y": -3.05, "max_w": 10.0, "size": 30}
    RING_AT = (5.95, -3.05, 0)

    def backdrop(self):
        badge, panels, fracs = build_predict_world()
        guides = VGroup()
        for p in panels:
            gt = DashedLine(p.la.bands[0].get_left(), p.lu.bands[0].get_right(), color=DNA_GRAY, stroke_width=2.0)
            gb = DashedLine(p.la.bands[1].get_left(), p.lu.bands[1].get_right(), color=DNA_GRAY, stroke_width=2.0)
            guides.add(VGroup(gt, gb))
        rate_note = T("assumed match rate, unrelated", size=24, color=TEXT).move_to([0.0, -2.05, 0])
        x1 = M("×", size=36, color=TEXT).move_to([-1.82, -1.45, 0])
        x2 = M("×", size=36, color=TEXT).move_to([1.82, -1.45, 0])
        eq_q = M("= ?", size=36, color=TEXT).move_to([5.22, -1.45, 0])
        return VGroup(badge, panels, guides, fracs, rate_note, x1, x2, eq_q)


# ------------------------------------------------------------------------------
# S09: College — Math & Mismatch
# ------------------------------------------------------------------------------
class S09ColMath(SpokenScene):
    def construct(self):
        badge, panels, fracs = build_predict_world()
        guides = VGroup()
        for p in panels:
            gt = DashedLine(p.la.bands[0].get_left(), p.lu.bands[0].get_right(), color=DNA_GRAY, stroke_width=2.0)
            gb = DashedLine(p.la.bands[1].get_left(), p.lu.bands[1].get_right(), color=DNA_GRAY, stroke_width=2.0)
            guides.add(VGroup(gt, gb))
        rate_note = T("assumed match rate, unrelated", size=24, color=TEXT).move_to([0.0, -2.05, 0])
        x1 = M("×", size=36, color=TEXT).move_to([-1.82, -1.45, 0])
        x2 = M("×", size=36, color=TEXT).move_to([1.82, -1.45, 0])
        eq_q = M("= ?", size=36, color=TEXT).move_to([5.22, -1.45, 0])
        self.add(badge, panels, guides, fracs, rate_note, x1, x2, eq_q)

        # Sequential highlight on spoken 'times' and reveal 1/64
        self.at("times", nth=0)
        self.play(fracs[0].animate.set_color(GOLD).scale(1.18), run_time=0.45)
        self.at("times", nth=1)
        self.play(fracs[1].animate.set_color(GOLD).scale(1.18), run_time=0.45)
        self.at("is")
        eq_ans = M("= 1/64", size=36, color=DNA_WHITE).move_to([5.22, -1.45, 0])
        ans_note = T("chance match, assumed rates", size=24, color=TEXT).move_to([0.0, -2.05, 0])
        self.play(
            fracs[2].animate.set_color(GOLD).scale(1.18),
            swap(eq_q, eq_ans, run_time=0.55),
            swap(rate_note, ans_note, run_time=0.55),
            run_time=0.65,
        )

        # On 'More independent markers': rebuild crisp upper panels (>= 22pt!) + 2 blank panels + arrow
        self.at("More independent markers")
        compact_panels = VGroup()
        for i, cx in enumerate([-4.15, -1.65, 0.85]):
            la = make_gel_lane(cx - 0.42, 1.15, -0.15, width=0.64, bands=BANDS_A,
                               label_text="A", label_color=COL_A, label_size=22, mesh_rows=4, band_h=0.10)
            lu = make_gel_lane(cx + 0.42, 1.15, -0.15, width=0.64, bands=BANDS_U,
                               label_text="U", label_color=COL_U, label_size=22, mesh_rows=4, band_h=0.10)
            box = SurroundingRectangle(VGroup(la, lu), color=DNA_WHITE, stroke_width=2.0, buff=0.12, corner_radius=0.10)
            ttl = T(f"L{i + 1}", size=24, color=TEXT, weight=BOLD).next_to(box, UP, buff=0.08)
            compact_panels.add(VGroup(box, la, lu, ttl))

        extra_group = VGroup()
        for j, bx in enumerate([3.25, 4.75]):
            eb = RoundedRectangle(corner_radius=0.10, width=1.18, height=1.80,
                                  stroke_color=DNA_WHITE, stroke_width=2.2, fill_color=GEL_BG, fill_opacity=0.95)
            eb.move_to([bx, 0.58, 0])
            el = T(f"L{j + 4}", size=24, color=TEXT, weight=BOLD).next_to(eb, UP, buff=0.08)
            extra_group.add(VGroup(eb, el))

        down_arrow = Arrow([4.0, -0.45, 0], [4.0, -2.05, 0], color=DNA_WHITE, stroke_width=6, buff=0)
        rarer_lab = T("rarer chance matches", size=24, color=TEXT, weight=BOLD).next_to(down_arrow, DOWN, buff=0.14)
        self.play(
            ReplacementTransform(panels, compact_panels),
            FadeOut(guides), FadeOut(eq_ans), FadeOut(ans_note),
            FadeOut(fracs), FadeOut(x1), FadeOut(x2),
            FadeIn(extra_group, shift=LEFT * 0.30),
            GrowArrow(down_arrow), FadeIn(rarer_lab),
            run_time=0.9,
        )

        # On 'one clear mismatch': Sample B lane slides in cleanly BELOW compact panels (no overlap!)
        self.at("one clear mismatch")
        lane_u = make_gel_lane(-3.55, -1.15, -2.95, width=1.15, bands=BANDS_U,
                               label_text="Unknown", label_color=COL_U, label_size=22, mesh_rows=5, band_h=0.13)
        lane_b = make_gel_lane(-1.85, -1.15, -2.95, width=1.15, bands=BANDS_B,
                               label_text="Sample B", label_color=COL_B, label_size=22, mesh_rows=5, band_h=0.13)
        x_mark = make_cross(RED, 0.24).next_to(lane_b.bands[1], RIGHT, buff=0.22)
        mm_lab = T("mismatch", size=26, color=RED, weight=BOLD).next_to(x_mark, RIGHT, buff=0.18)
        shared_guide = DashedLine(
            lane_u.bands[0].get_left(), lane_b.bands[0].get_right(),
            color=DNA_GRAY, stroke_width=2.0,
        )
        self.play(
            FadeIn(lane_u, shift=RIGHT * 0.15),
            FadeIn(lane_b, shift=LEFT * 0.15),
            Create(shared_guide),
            Create(x_mark), FadeIn(mm_lab),
            run_time=0.85,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S10: Graduate — Negative & Positive Controls
# ------------------------------------------------------------------------------
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        top_a = T("Sample A", size=22, color=COL_A, weight=BOLD).move_to([2.95, 3.05, 0])
        top_u = T("Unknown", size=22, color=COL_U, weight=BOLD).move_to([4.55, 3.05, 0])
        self.add(badge, tag, top_a, top_u)

        # Hop College -> Graduate on "what could fool"
        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # 4 well-spaced lanes across the frame with labels stacked cleanly underneath
        y_t, y_b = 1.35, -1.55

        # 1) Negative control: no added DNA -> blank lane + GREEN check 'expected'
        self.at("A control with no added DNA")
        neg_tube = make_tube("no DNA", TEXT, height=1.35, width=0.62, liquid_frac=0.38,
                             liquid_color="#4B6F8F", label_size=22).move_to([-4.95, -0.05, 0])
        neg_lane = make_gel_lane(-3.05, y_t, y_b, width=1.22, bands=(), label_text="blank",
                                 label_color=TEXT, label_size=22, mesh_rows=7)
        neg_chk = make_check(GREEN, 0.28).next_to(neg_lane.box, DOWN, buff=0.16)
        neg_txt = T("expected", size=22, color=GREEN, weight=BOLD).next_to(neg_chk, DOWN, buff=0.08)
        self.play(FadeIn(neg_tube), FadeIn(neg_lane), Create(neg_chk), FadeIn(neg_txt), run_time=0.9)

        # 2) Contamination example: separate lane with target band -> RED tag
        self.at("A target band there")
        contam_lane = make_gel_lane(-0.65, y_t, y_b, width=1.22, bands=[0.50], label_text="example",
                                    label_color=TEXT, label_size=22, mesh_rows=7)
        contam_tag = T("possible\ncontamination", size=22, color=RED, weight=BOLD).next_to(contam_lane.box, DOWN, buff=0.16)
        self.play(FadeIn(contam_lane), FadeIn(contam_tag), run_time=0.8)

        # 3) Positive control: known reference hits dashed size guides -> GREEN check
        self.at("A known sample")
        pos_lane = make_gel_lane(1.95, y_t, y_b, width=1.22, bands=BANDS_A, label_text="known ref",
                                 label_color=TEXT, label_size=22, mesh_rows=7)
        g1 = DashedLine([pos_lane.box.get_left()[0] - 0.14, band_y(pos_lane, BANDS_A[0]), 0],
                        [pos_lane.box.get_right()[0] + 0.14, band_y(pos_lane, BANDS_A[0]), 0],
                        color=DNA_WHITE, stroke_width=2.2)
        g2 = DashedLine([pos_lane.box.get_left()[0] - 0.14, band_y(pos_lane, BANDS_A[1]), 0],
                        [pos_lane.box.get_right()[0] + 0.14, band_y(pos_lane, BANDS_A[1]), 0],
                        color=DNA_WHITE, stroke_width=2.2)
        pos_chk = make_check(GREEN, 0.28).next_to(pos_lane.box, DOWN, buff=0.16)
        pos_txt = T("expected", size=22, color=GREEN, weight=BOLD).next_to(pos_chk, DOWN, buff=0.08)
        self.play(FadeIn(pos_lane), Create(g1), Create(g2), Create(pos_chk), FadeIn(pos_txt), run_time=0.9)

        # 4) Failed run example: missing lower band + shifted upper band -> RED 'failed run'
        self.at("Missing or unexpected bands")
        fail_lane = make_gel_lane(4.35, y_t, y_b, width=1.22, bands=[0.42], label_text="example",
                                  label_color=TEXT, label_size=22, mesh_rows=7)
        miss_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.04, width=fail_lane.box.width * 0.74, height=0.16,
                             stroke_color=DNA_WHITE, stroke_width=2.2).move_to([4.35, band_y(fail_lane, BANDS_A[1]), 0]),
            num_dashes=10,
        )
        fail_tag = T("failed run", size=22, color=RED, weight=BOLD).next_to(fail_lane.box, DOWN, buff=0.18)
        self.play(FadeIn(fail_lane), Create(miss_box), FadeIn(fail_tag), run_time=0.85)
        self.finish()


# ------------------------------------------------------------------------------
# S11: Graduate — Limits (Allelic Dropout & Linked Markers)
# ------------------------------------------------------------------------------
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Left panel: allelic dropout
        lp_box = RoundedRectangle(corner_radius=0.16, width=5.6, height=4.45,
                                  stroke_color=DNA_WHITE, stroke_width=2.4, fill_color=PANEL_BG, fill_opacity=0.92)
        lp_box.move_to([-3.1, -0.45, 0])
        lp_head = T("allelic dropout", size=28, color=TEXT, weight=BOLD).move_to([-3.1, 1.40, 0])
        u_tube = make_tube("Unknown", COL_U, height=1.55, width=0.72, liquid_frac=0.48,
                           liquid_color="#5B3F7C", label_size=22).move_to([-4.95, -0.65, 0])
        frag_s = Rectangle(width=0.34, height=0.12, stroke_width=0,
                           fill_color=DNA_WHITE, fill_opacity=1.0).move_to([-4.95, -1.08, 0]).set_z_index(10)
        frag_l = Rectangle(width=0.52, height=0.12, stroke_width=0,
                           fill_color=DNA_GRAY, fill_opacity=1.0).move_to([-4.95, -0.82, 0]).set_z_index(10)
        lane_u = make_gel_lane(-2.85, 0.72, -1.92, width=1.20, bands=(), label_text="U", label_color=COL_U, label_size=22, mesh_rows=7)
        lane_a = make_gel_lane(-1.25, 0.72, -1.92, width=1.20, bands=BANDS_A, label_text="A", label_color=COL_A, label_size=22, mesh_rows=7)
        left_panel = VGroup(lp_box, lp_head, u_tube, frag_s, frag_l, lane_u, lane_a)
        self.add(badge, tag, left_panel)

        # On 'copying may miss one allele': only short fragment enters gel; long stays in tube
        self.at("copying may miss one allele")
        short_band = RoundedRectangle(corner_radius=0.04, width=lane_u.box.width * 0.74, height=0.16,
                                      stroke_width=0, fill_color=DNA_WHITE, fill_opacity=1.0).move_to(
                                      [-2.85, band_y(lane_u, BANDS_U[1]), 0]).set_z_index(10)
        miss_band = DashedVMobject(
            RoundedRectangle(corner_radius=0.04, width=lane_u.box.width * 0.74, height=0.16,
                             stroke_color=DNA_WHITE, stroke_width=2.2).move_to([-2.85, band_y(lane_u, BANDS_U[0]), 0]),
            num_dashes=10,
        ).set_z_index(10)
        uncopied_lab = T("uncopied", size=22, color=DNA_GRAY).next_to(u_tube.body, DOWN, buff=0.12)
        self.play(
            frag_s.animate.move_to(short_band.get_center()),
            Create(miss_band),
            FadeIn(uncopied_lab),
            run_time=1.05,
        )
        self.play(ReplacementTransform(frag_s, short_band), run_time=0.45)

        # On 'true match can look like': RED tag 'possible false mismatch'
        self.at("true match can look like")
        fm_tag = T("possible false mismatch", size=22, color=RED, weight=BOLD).move_to([-2.20, -2.35, 0])
        self.play(FadeIn(fm_tag), run_time=0.6)

        # Right panel: linked markers
        self.at("Nearby markers")
        rp_box = RoundedRectangle(corner_radius=0.16, width=5.6, height=4.45,
                                  stroke_color=DNA_WHITE, stroke_width=2.4, fill_color=PANEL_BG, fill_opacity=0.92)
        rp_box.move_to([3.1, -0.45, 0])
        rp_head = T("linked markers", size=28, color=TEXT, weight=BOLD).move_to([3.1, 1.40, 0])
        bar_p = RoundedRectangle(corner_radius=0.12, width=3.9, height=0.34, stroke_color=DNA_WHITE,
                                 stroke_width=2.4, fill_color=DNA_GRAY, fill_opacity=0.42).move_to([3.1, 0.45, 0])
        m1 = Dot([2.35, 0.45, 0], radius=0.11, color=DNA_WHITE)
        m2 = Dot([2.95, 0.45, 0], radius=0.11, color=DNA_WHITE)
        brk_lab = T("often inherited together", size=22, color=TEXT).next_to(VGroup(m1, m2), UP, buff=0.16)
        bar_o1 = bar_p.copy().move_to([3.1, -0.35, 0])
        o1_m1 = m1.copy().move_to([2.35, -0.35, 0])
        o1_m2 = m2.copy().move_to([2.95, -0.35, 0])
        bar_o2 = bar_p.copy().move_to([3.1, -1.10, 0])
        o2_m1 = Dot([2.35, -1.10, 0], radius=0.11, color=DNA_WHITE)
        o2_m2 = Dot([2.95, -1.10, 0], radius=0.11, color=DNA_GRAY)
        xo_lab = T("crossover swaps one", size=22, color=DNA_GRAY).next_to(bar_o2, DOWN, buff=0.10)
        right_panel = VGroup(rp_box, rp_head, bar_p, m1, m2, brk_lab)
        self.play(FadeIn(right_panel), run_time=0.6)
        self.play(FadeIn(VGroup(bar_o1, o1_m1, o1_m2), shift=DOWN * 0.25), run_time=0.55)
        self.play(FadeIn(VGroup(bar_o2, o2_m1, o2_m2, xo_lab), shift=DOWN * 0.25), run_time=0.55)

        # On 'multiplying their chances': '1/4 × 1/4' returns and dims with 'check independence'
        self.at("multiplying their chances")
        prod = M("1/4 × 1/4", size=28, color=TEXT).move_to([3.1, -1.98, 0])
        ind_tag = T("check independence", size=22, color=GOLD, weight=BOLD).move_to([3.1, -2.38, 0])
        self.play(FadeIn(prod), FadeIn(ind_tag), run_time=0.5)
        self.play(prod.animate.set_opacity(0.48), run_time=0.6)

        # On 'A match therefore supports': clear both panels, return matching Sample A & Unknown
        self.at("A match therefore supports")
        self.play(
            FadeOut(left_panel), FadeOut(short_band), FadeOut(miss_band), FadeOut(uncopied_lab), FadeOut(fm_tag),
            FadeOut(right_panel), FadeOut(bar_o1), FadeOut(o1_m1), FadeOut(o1_m2),
            FadeOut(bar_o2), FadeOut(o2_m1), FadeOut(o2_m2), FadeOut(xo_lab),
            FadeOut(prod), FadeOut(ind_tag),
            run_time=0.45,
        )
        final_a = make_gel_lane(-1.25, 1.65, -1.85, width=1.65, bands=BANDS_A, label_text="Sample A", label_color=COL_A)
        final_u = make_gel_lane(1.25, 1.65, -1.85, width=1.65, bands=BANDS_U, label_text="Unknown", label_color=COL_U)
        sup_lab = T("supports shared source", size=32, color=GREEN, weight=BOLD).move_to([0.0, -2.55, 0])
        self.play(FadeIn(final_a), FadeIn(final_u), FadeIn(sup_lab), run_time=0.75)
        self.finish()


# ------------------------------------------------------------------------------
# S12: Graduate — What the Method Enabled
# ------------------------------------------------------------------------------
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        gel = make_gel_lane(-4.95, 1.05, -2.25, width=1.25, bands=BANDS_A, mesh_rows=8)
        self.add(badge, tag, gel)

        # Clause 1: corrected wild pedigrees (visibly redrawn dashed link)
        self.at("corrected wild pedigrees")
        ped = make_pedigree(scale=1.08, dashed_fix=False)
        ped.remove(ped.l2)
        ped_lab = T("wild pedigrees", size=26, color=TEXT, weight=BOLD)
        g1 = VGroup(ped, ped_lab).arrange(DOWN, buff=0.28).move_to([-1.65, -0.35, 0])
        p_c2_top = ped[2][1].get_top()
        p_bar_r = ped[4].get_end()
        old_bar_link = Line(p_bar_r, p_c2_top, color=DNA_DIM, stroke_width=2.4)
        new_link = DashedLine(
            p_bar_r, p_c2_top,
            color=DNA_WHITE, stroke_width=3.6, dash_length=0.055, dashed_ratio=0.55,
        )
        self.play(FadeIn(g1, shift=UP * 0.15), FadeIn(old_bar_link), run_time=0.40)
        self.play(ReplacementTransform(old_bar_link, new_link), run_time=0.45)

        # Clause 2: high-resolution genetic maps
        self.at("genetic maps")
        cbar = RoundedRectangle(corner_radius=0.14, width=2.65, height=0.46, stroke_color=DNA_WHITE,
                                stroke_width=2.6, fill_color=DNA_GRAY, fill_opacity=0.35)
        ticks = VGroup(*[
            Line([tx, -0.21, 0], [tx, 0.21, 0], color=DNA_WHITE, stroke_width=2.8)
            for tx in np.linspace(-1.10, 1.10, 13)
        ])
        map_pic = VGroup(cbar, ticks)
        map_lab = T("genetic maps", size=26, color=TEXT, weight=BOLD)
        g2 = VGroup(map_pic, map_lab).arrange(DOWN, buff=0.42).move_to([1.65, -0.35, 0])
        self.play(FadeIn(g2, shift=UP * 0.15), run_time=0.55)

        # Clause 3: genetic monitoring of small populations (2 tubes: earlier / later)
        self.at("and genetic monitoring")
        t_early = make_tube("earlier", TEXT, height=1.50, width=0.66, liquid_frac=0.46,
                            liquid_color=DNA_GRAY, label_size=22)
        t_late = make_tube("later", TEXT, height=1.50, width=0.66, liquid_frac=0.46,
                           liquid_color=DNA_GRAY, label_size=22)
        m_early = VGroup(
            Line([-0.20, 0, 0], [0.20, 0, 0], color=DNA_WHITE, stroke_width=3.5).move_to(t_early.body.get_center() + DOWN * 0.15),
            Line([-0.20, 0, 0], [0.20, 0, 0], color=DNA_WHITE, stroke_width=3.5).move_to(t_early.body.get_center() + DOWN * 0.42),
        )
        m_late = VGroup(
            Line([-0.20, 0, 0], [0.20, 0, 0], color=DNA_WHITE, stroke_width=3.5).move_to(t_late.body.get_center() + DOWN * 0.15),
        )
        pair = VGroup(VGroup(t_early, m_early), VGroup(t_late, m_late)).arrange(RIGHT, buff=0.46)
        mon_lab = T("genetic monitoring", size=26, color=TEXT, weight=BOLD)
        g3 = VGroup(pair, mon_lab).arrange(DOWN, buff=0.30).move_to([4.90, -0.35, 0])
        self.play(FadeIn(g3, shift=UP * 0.15), run_time=0.35)

        self.wait(max(0.2, self.duration - self.elapsed() - 0.30))
        self.play(FadeOut(g1), FadeOut(new_link), FadeOut(g2), FadeOut(g3), run_time=0.25)
        self.finish()


# ------------------------------------------------------------------------------
# S13: Close — Full HopLadder + Aligned Profiles
# ------------------------------------------------------------------------------
class S13Close(SpokenScene):
    def construct(self):
        rungs = [
            {"level": "Grade 7"},
            {"level": "High school"},
            {"level": "College"},
            {"level": "Graduate"},
        ]
        # text_w=6.8 ensures ALL four rung titles stay strictly >= 22 pt without shrinking
        lad = HopLadder(rungs, here=3, x=-5.65, y_bottom=-2.65, spacing=1.50,
                        text_w=6.8, hex_h=0.80, level_size=22, title_size=22)

        # Right side: aligned Sample A, Sample B, and Unknown barcode profiles
        bc_a = make_barcode_strip(SEQ_A, width=2.65, height=0.48)
        bc_u = make_barcode_strip(SEQ_U, width=2.65, height=0.48)
        bc_b = make_barcode_strip(SEQ_B, width=2.65, height=0.48)
        row_a = VGroup(T("Sample A", size=24, color=COL_A, weight=BOLD), bc_a).arrange(DOWN, buff=0.10)
        row_u = VGroup(T("Unknown", size=24, color=COL_U, weight=BOLD), bc_u).arrange(DOWN, buff=0.10)
        row_b = VGroup(T("Sample B", size=24, color=COL_B, weight=BOLD), bc_b).arrange(DOWN, buff=0.10)
        sup_lab = T("match supports shared source", size=22, color=GREEN, weight=BOLD)
        profiles = VGroup(row_a, row_u, row_b, sup_lab).arrange(DOWN, buff=0.38).move_to([4.15, -0.15, 0])

        start_badge = level_badge(3)
        self.add(start_badge, profiles)
        self.play(ReplacementTransform(start_badge, lad), run_time=0.55)

        self.at("dna")
        r0 = lad.fill(0, "Scan variable spots like a barcode")
        self.play(FadeIn(r0, shift=RIGHT * 0.12), run_time=0.45)

        self.at("compare")
        r1 = lad.fill(1, "Read alleles at variable loci")
        self.play(FadeIn(r1, shift=RIGHT * 0.12), run_time=0.45)

        self.at("few")
        r2 = lad.fill(2, "Estimate chance matches across loci")
        self.play(FadeIn(r2, shift=RIGHT * 0.12), run_time=0.45)

        self.at("spots")
        r3 = lad.fill(3, "Check controls, dropout, and independence")
        self.play(FadeIn(r3, shift=RIGHT * 0.12), run_time=0.45)

        self.finish()


# ------------------------------------------------------------------------------
# S14: Standard End Card
# ------------------------------------------------------------------------------
class S14End(EndCard):
    LINE = "DNA markers compare a few variable spots to tell samples apart and trace inheritance."
