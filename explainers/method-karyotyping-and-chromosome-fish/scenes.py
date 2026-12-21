# ==============================================================================
# KARYOTYPING AND CHROMOSOME FISH — LADDER FILM
#
# COLOUR MAP (one colour per concept, strictly kept across all scenes):
#   CHR_GRAY (#9DA7B2) / CHR_LIGHT (#CFD6DE) / CHR_DARK (#4A525C):
#       ordinary chromosomes, chromatin threads, cell nuclei, G-banded spreads,
#       unlabelled DNA strands (all neutral silver-gray).
#   FISH_CYAN (#22D3EE):
#       the FISH target probe, its glowing bookmark, and its bound target spots.
#   PAINT_PURPLE (#A855F7): chromosome paint 1 only.
#   PAINT_BLUE   (#3B82F6): chromosome paint 2 only.
#   PAINT_MAGENTA (#EC4899): chromosome paint 3 only.
#   CTRL_AMBER (#F59E0B): control probe only (s10_grad_controls).
#   OK_GREEN   (#22C55E): valid check mark.
#   WARN_RED   (#EF4444): warning / inconclusive / unreliable count tag.
#   GOLD       (#D4A843): ladder current rung, level label, countdown ring, end card.
#   TEAL       (#3FB8C0): HopLadder "Deeper" / "Simpler" labels.
#   TEXT       (bp_style): primary readable labels.
#
# WORLD CARRIED ACROSS SCENES:
#   A culture dish of round cells, a dark nucleus containing schematic GRAY
#   chromosome threads, a prepared glass slide with G-banded spreads, and
#   separately prepared nondividing nuclei bearing FISH_CYAN probe spots.
#   Every spoken scene after the title card shows the mini HopLadder level badge
#   in the top-left corner (x in [-6.3, -3.6], y in [1.7, 3.5]).
#
# PER-SCENE CHANGE & COMPUTATION:
#   s00_g7_hook       : dish zooms into one cell nucleus; tangled GRAY threads
#                       (seeded RNG) drift and tighten into chromosome bundles;
#                       white '?' markers pop on count/misplaced cues.
#   s01_title         : standard TitleCard (silent 2.0 s).
#   s02_g7_analogy    : threads morph into 23 pairs of striped books (XX, 46 total)
#                       with a live ValueTracker counter ticking 0 -> 46; books
#                       align; one pair enlarges and a CYAN bookmark slides in.
#   s03_hs_karyotype  : Hex hops to High school; dividing cell threads condense
#                       into joined sister chromatids; slide spreads them apart;
#                       stain wash reveals G-bands; pairs glide into size order.
#   s04_hs_fish       : magnifier highlights one band; CYAN probes drift in;
#                       double strand opens, CYAN probe pairs (A-T, G-C); unbound
#                       probes wash out before bound tags glow; PURPLE/BLUE/MAGENTA
#                       paint probes dock along 3 chromosome pairs.
#   s05_hs_uses       : three schematic gray icons (microscope slide, blood tube,
#                       root-tip slide) animate in one per clause with settling bars.
#   s06_col_readout   : Hex hops to College; two different cells lift from Dish 1
#                       into TwoPanel; counter ticks to 46; 2 CYAN spots light in
#                       nondividing nucleus and highlight one per copy.
#   s07_col_predict   : Dish 2 slides in; TwoPanel fills (46 left, 3 CYAN spots
#                       right); Usual 2-copies swatch + question card appear.
#   s08_pause         : PredictPause holds Dish 2 panels, swatch and question for
#                       4.5 s while the countdown ring empties.
#   s09_col_answer    : arithmetic 3 / 2 = 1.5x computes beside the 3 spots;
#                       probe lights 2 paired sites on chr 21 + 1 on a larger chr;
#                       counter stays locked at 46.
#   s10_grad_controls : Hex hops to Graduate; left panel adds 2 AMBER control spots
#                       with GREEN check, then all fade dark -> RED inconclusive;
#                       right panel shows 2 normal spots -> missing, extra, merged.
#   s11_grad_limits   : spread zooms into identical gene tiles, then small tip swap
#                       (translocation), then CYAN probe tracking only one side,
#                       then painted nucleus zooming into fuzzy unresolved border.
#   s12_grad_enabled  : three schematic gray icons (3 matching chr, swapped tips,
#                       dividing cell with marker chr) animate in per clause.
#   s13_close         : corner badge expands into full HopLadder at left; two
#                       separate schematic panels at right; rungs fill on cues.
#   s14_end           : standard EndCard with endLine verbatim.
# ==============================================================================

from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder
import numpy as np

# Concept colour constants
CHR_GRAY = "#9DA7B2"
CHR_LIGHT = "#CFD6DE"
CHR_DARK = "#4A525C"
CHR_RIM = "#B8C2CC"
FISH_CYAN = "#22D3EE"
PAINT_PURPLE = "#A855F7"
PAINT_BLUE = "#3B82F6"
PAINT_MAGENTA = "#EC4899"
CTRL_AMBER = "#F59E0B"
OK_GREEN = "#22C55E"
WARN_RED = "#EF4444"
DISH_FILL = "#17202E"
DISH_RIM = "#6E7C8C"
SLIDE_FILL = "#1E2938"
SLIDE_RIM = "#7C8B9B"
NUC_FILL = "#111824"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------------------
# Level badge helper (mini HopLadder in top-left box x:-6.3..-3.6, y:1.7..3.5)
# ------------------------------------------------------------------------------
def level_badge(level_index=0):
    """Build the corner mini HopLadder badge at the exact same position in every scene."""
    x = -5.92
    half = 0.22
    ys = [2.04, 2.38, 2.72, 3.06]
    rails = VGroup(
        Line([x - half, ys[0] - 0.14, 0], [x - half, ys[-1] + 0.34, 0], color=TEXT, stroke_width=3.0),
        Line([x + half, ys[0] - 0.14, 0], [x + half, ys[-1] + 0.34, 0], color=TEXT, stroke_width=3.0),
    )
    rungs = VGroup(*[
        Line([x - half, y, 0], [x + half, y, 0], color=TEXT, stroke_width=4.0)
        for y in ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([x - half * 0.85, ys[level_index], 0], [x + half * 0.85, ys[level_index], 0],
                color=GOLD, stroke_width=5.5)
    gold.layout_ok = True
    hexm = hex_mascot(0.32)
    hexm.move_to([x, ys[level_index] + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=26, color=GOLD, weight=BOLD)
    # Keep level label inside x <= -3.65 so it never crowds the main stage
    if label.width > 1.85:
        label.scale(1.85 / label.width)
    label.move_to([-5.52, (ys[0] + ys[-1]) / 2 + 0.05, 0], aligned_edge=LEFT)

    badge = VGroup(rails, rungs, gold, hexm, label)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold = gold
    badge.hex = hexm
    badge.label = label
    badge.ys = ys
    badge.x_ladder = x
    badge.level_index = level_index
    badge.set_z_index(20)
    return badge


def hop_badge(scene, badge, to_index, run_time=0.6):
    """Animate Hex hopping up one rung, gold sliding up, and level name swapping."""
    ys = badge.ys
    x = badge.x_ladder
    target_pos = np.array([x, ys[to_index] + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[to_index], size=26, color=GOLD, weight=BOLD)
    if new_label.width > 1.85:
        new_label.scale(1.85 / new_label.width)
    new_label.move_to([-5.52, (ys[0] + ys[-1]) / 2 + 0.05, 0], aligned_edge=LEFT)
    new_label.set_z_index(20)

    old_label = badge.label
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(target_pos),
        badge.gold.animate.move_to([x, ys[to_index], 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = to_index


# ------------------------------------------------------------------------------
# Shared schematic drawing helpers
# ------------------------------------------------------------------------------
def make_banded_rod(height=1.2, width=0.22, bands=None, seed=1, color=None, angle=0.0,
                    centromere_frac=0.38):
    """Single schematic chromosome rod with light/dark G-bands (or solid paint color)."""
    if color is not None:
        rod = RoundedRectangle(corner_radius=width / 2, width=width, height=height,
                               stroke_color=color, stroke_width=2.0,
                               fill_color=color, fill_opacity=0.82)
        g = VGroup(rod)
    else:
        rng = np.random.default_rng(seed)
        if bands is None:
            n_b = max(4, int(round(height * 4.5)))
            bands = [bool(x) for x in rng.integers(0, 2, size=n_b)]
        n_b = len(bands)
        bh = height / n_b
        parts = VGroup()
        y_top = height / 2
        for i, dark in enumerate(bands):
            c = CHR_DARK if dark else CHR_LIGHT
            h_i = bh * 1.02
            rect = Rectangle(width=width, height=h_i, stroke_width=0,
                             fill_color=c, fill_opacity=1.0)
            rect.move_to([0, y_top - (i + 0.5) * bh, 0])
            parts.add(rect)
        # Soft outline around the banded rod
        outline = RoundedRectangle(corner_radius=width * 0.36, width=width, height=height,
                                   stroke_color=CHR_RIM, stroke_width=1.8, fill_opacity=0)
        # Subtle centromere constriction mark
        cy = height / 2 - centromere_frac * height
        pinch = VGroup(
            Line([-width * 0.55, cy, 0], [-width * 0.25, cy, 0], color=BG, stroke_width=4.0),
            Line([width * 0.25, cy, 0], [width * 0.55, cy, 0], color=BG, stroke_width=4.0),
        )
        g = VGroup(parts, outline, pinch)
    if angle != 0.0:
        g.rotate(angle)
    return g


def make_sister_chr(height=1.2, width=0.16, bands=None, seed=1, color=None, angle=0.0,
                    centromere_frac=0.38):
    """Schematic duplicated chromosome: two joined sister chromatids pinched at a centromere."""
    left = make_banded_rod(height=height, width=width, bands=bands, seed=seed, color=color,
                           centromere_frac=centromere_frac)
    right = make_banded_rod(height=height, width=width, bands=bands, seed=seed, color=color,
                            centromere_frac=centromere_frac)
    sep = width * 0.72
    left.shift(LEFT * sep)
    right.shift(RIGHT * sep)
    # Slight bow away from centromere for authentic schematic X silhouette
    left.rotate(0.08, about_point=[0, height / 2 - centromere_frac * height, 0])
    right.rotate(-0.08, about_point=[0, height / 2 - centromere_frac * height, 0])
    cy = height / 2 - centromere_frac * height
    pinch_c = CHR_LIGHT if color is None else color
    cent = Ellipse(width=width * 1.15, height=width * 0.65,
                   stroke_color=CHR_RIM if color is None else color,
                   stroke_width=1.6, fill_color=pinch_c, fill_opacity=0.95).move_to([0, cy, 0])
    g = VGroup(left, right, cent)
    if angle != 0.0:
        g.rotate(angle)
    return g


def make_fish_spot(pos=ORIGIN, radius=0.11, color=FISH_CYAN):
    """Glowing FISH spot: soft halo + bright core dot."""
    halo = Circle(radius=radius * 2.1, stroke_width=0, fill_color=color, fill_opacity=0.28).move_to(pos)
    core = Dot(point=pos, radius=radius, color=color, stroke_color=TEXT, stroke_width=1.2)
    halo.layout_ok = True
    return VGroup(halo, core)


def make_paired_fish_spot(pos=ORIGIN, sep=0.13, radius=0.075, color=FISH_CYAN, angle=0.0):
    """Close pair of FISH dots on a metaphase chromosome (one per joined sister chromatid)."""
    d1 = make_fish_spot(pos + LEFT * sep / 2, radius=radius, color=color)
    d2 = make_fish_spot(pos + RIGHT * sep / 2, radius=radius, color=color)
    g = VGroup(d1, d2)
    if angle != 0.0:
        g.rotate(angle, about_point=pos)
    return g


def make_tangled_threads(center=ORIGIN, radius=1.25, n=12, seed=7, color=CHR_GRAY, width=3.5):
    """Seeded tangled schematic chromatin threads inside a circular nucleus."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    threads = VGroup()
    for _ in range(n):
        ang0 = rng.uniform(0, TAU)
        r0 = rng.uniform(radius * 0.04, radius * 0.65)
        pts = [c + np.array([r0 * np.cos(ang0), r0 * np.sin(ang0), 0.0])]
        ang = ang0 + rng.uniform(-0.8, 0.8)
        for _k in range(7):
            step = rng.uniform(0.18, 0.34) * (radius / 1.25)
            ang += rng.uniform(-1.1, 1.1)
            nxt = pts[-1] + np.array([step * np.cos(ang), step * np.sin(ang), 0.0])
            # Gently pull back inside radius
            off = nxt - c
            dist = np.linalg.norm(off[:2])
            if dist > radius * 0.80:
                nxt = c + off * (radius * 0.78 / dist)
                ang += PI * 0.65
            pts.append(nxt)
        m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
        m.set_points_smoothly(pts)
        threads.add(m)
    return threads


def make_nucleus(center=ORIGIN, radius=1.35, n_threads=10, seed=7):
    """A dark schematic cell nucleus with tangled GRAY chromatin threads."""
    rim = Circle(radius=radius, stroke_color=CHR_RIM, stroke_width=3.2,
                 fill_color=NUC_FILL, fill_opacity=0.95).move_to(center)
    threads = make_tangled_threads(center=center, radius=radius * 0.90, n=n_threads, seed=seed)
    g = VGroup(rim, threads)
    g.rim = rim
    g.threads = threads
    return g


def make_dish(center=ORIGIN, radius=2.3, n_cells=10, seed=7):
    """Culture dish of pale round cells with dark nuclei (schematic, no people)."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    outer = Circle(radius=radius, stroke_color=DISH_RIM, stroke_width=4.0,
                   fill_color=DISH_FILL, fill_opacity=0.95).move_to(c)
    inner = Circle(radius=radius * 0.93, stroke_color=DISH_RIM, stroke_width=1.4,
                   stroke_opacity=0.45, fill_opacity=0).move_to(c)
    cells = VGroup()
    placed = []
    # Place center cell first so zooming in is clean
    centers = [c]
    placed.append(c)
    attempts = 0
    while len(centers) < n_cells and attempts < 200:
        attempts += 1
        ang = rng.uniform(0, TAU)
        dist = rng.uniform(radius * 0.36, radius * 0.72)
        p = c + np.array([dist * np.cos(ang), dist * np.sin(ang), 0.0])
        if all(np.linalg.norm(p[:2] - q[:2]) > radius * 0.33 for q in placed):
            centers.append(p)
            placed.append(p)
    for i, p in enumerate(centers):
        cr = radius * (0.175 if i == 0 else rng.uniform(0.135, 0.165))
        cell_body = Circle(radius=cr, stroke_color=CHR_LIGHT, stroke_width=2.0,
                           fill_color=CHR_GRAY, fill_opacity=0.22).move_to(p)
        nuc = Circle(radius=cr * 0.50, stroke_color=CHR_RIM, stroke_width=1.5,
                     fill_color=NUC_FILL, fill_opacity=0.92).move_to(p)
        # Tiny internal chromatin wisps inside each cell nucleus
        wisps = make_tangled_threads(center=p, radius=cr * 0.44, n=3, seed=seed + i + 1,
                                     color=CHR_GRAY, width=1.6)
        cells.add(VGroup(cell_body, nuc, wisps))
    g = VGroup(outer, inner, cells)
    g.outer = outer
    g.cells = cells
    return g


def make_glass_slide(center=ORIGIN, width=9.0, height=4.4, label=None):
    """Prepared glass microscope slide rectangle."""
    slide = RoundedRectangle(corner_radius=0.18, width=width, height=height,
                             stroke_color=SLIDE_RIM, stroke_width=3.0,
                             fill_color=SLIDE_FILL, fill_opacity=0.92).move_to(center)
    g = VGroup(slide)
    g.slide = slide
    if label:
        lab = T(label, size=24, color=CHR_LIGHT)
        lab.next_to(slide, UP, buff=0.14)
        g.add(lab)
        g.label = lab
    return g


def make_compact_spread(center=ORIGIN, box_w=4.4, box_h=3.2, seed=42, banded=True):
    """A compact schematic chromosome spread representing 46 chromosomes (23 pairs, XX).

    Returns (group, chr21_pair_indices, other_large_idx) so scenes can attach brackets
    or paired FISH spots directly to exact chromosomes.
    """
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    # Generate 23 pair heights from tallest (pair 1) to shortest (pair 22) + XX
    pair_heights = np.linspace(0.68, 0.24, 23)
    # Place 46 chromosomes in a tidy organic cloud using a jittered grid so none overlap badly
    cols, rows = 8, 6
    slots = []
    for r in range(rows):
        for col in range(cols):
            if len(slots) < 46:
                gx = -box_w * 0.44 + (col + 0.5) * (box_w * 0.88 / cols)
                gy = box_h * 0.42 - (r + 0.5) * (box_h * 0.84 / rows)
                jx = rng.uniform(-0.08, 0.08)
                jy = rng.uniform(-0.06, 0.06)
                slots.append(c + np.array([gx + jx, gy + jy, 0.0]))
    rng.shuffle(slots)

    chrs = VGroup()
    chr21_indices = []
    other_large_idx = 0
    idx = 0
    for pair_i in range(23):
        h = float(pair_heights[pair_i])
        n_b = max(3, int(round(h * 7)))
        bands = [bool(x) for x in rng.integers(0, 2, size=n_b)] if banded else None
        for member in range(2):
            pos = slots[idx]
            ang = float(rng.uniform(-0.7, 0.7))
            ch = make_sister_chr(height=h, width=0.068, bands=bands, seed=seed + pair_i,
                                 color=None if banded else CHR_GRAY, angle=ang)
            ch.move_to(pos)
            chrs.add(ch)
            if pair_i == 20:  # chromosome 21 (0-indexed 20)
                chr21_indices.append(idx)
            if pair_i == 1 and member == 0:  # a clearly larger chromosome (chr 2)
                other_large_idx = idx
            idx += 1
    return chrs, chr21_indices, other_large_idx


# ==============================================================================
# SCENE 00: HOOK (Grade 7)
# ==============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        dish = make_dish(center=[0.4, -0.15, 0], radius=2.35, n_cells=10, seed=7)

        self.play(FadeIn(badge), FadeIn(dish), FadeIn(tag), run_time=0.8)

        # Gentle drift of chromatin inside the center cell as we prepare to zoom
        self.at("pack dna")
        nuc_big = make_nucleus(center=[0.4, -0.15, 0], radius=1.95, n_threads=14, seed=7)
        self.play(
            FadeOut(dish, scale=2.2),
            FadeIn(nuc_big, scale=0.45),
            run_time=1.0,
        )

        # Build condensed GRAY chromosome bundles inside the same nucleus positions
        rng = np.random.default_rng(7)
        bundles = VGroup()
        for t in nuc_big.threads:
            p = t.get_center()
            ang = float(rng.uniform(-1.0, 1.0))
            rod = make_banded_rod(height=0.68, width=0.14, color=CHR_GRAY, angle=ang).move_to(p)
            bundles.add(rod)

        self.at("bundles called chromosomes")
        lbl_chr = T("chromosomes", size=30, color=TEXT, weight=BOLD)
        lbl_chr.move_to([0.4, -2.65, 0])
        self.play(
            ReplacementTransform(nuc_big.threads, bundles),
            FadeIn(lbl_chr, shift=UP * 0.15),
            run_time=1.1,
        )

        # Slow tightening/settling to keep the picture meaningfully alive
        self.play(
            *[b.animate.rotate(0.18 if i % 2 == 0 else -0.18).scale(1.06)
              for i, b in enumerate(bundles)],
            run_time=1.2,
        )

        self.at("count them")
        q_count = VGroup(
            RoundedRectangle(corner_radius=0.14, width=1.15, height=0.82,
                             stroke_color=TEXT, stroke_width=3.0,
                             fill_color=BG, fill_opacity=0.92),
            T("?", size=42, color=TEXT, weight=BOLD),
        )
        q_count[1].move_to(q_count[0])
        q_count.move_to([3.55, 0.55, 0])
        self.play(FadeIn(q_count, scale=0.85), run_time=0.55)

        self.at("find misplaced pieces")
        # White bracket outlining crowded chromosome bundles + second white '?'
        br_l = VGroup(
            Line([-1.30, 0.95, 0], [-1.58, 0.95, 0], color=TEXT, stroke_width=3.5),
            Line([-1.58, 0.95, 0], [-1.58, -1.25, 0], color=TEXT, stroke_width=3.5),
            Line([-1.58, -1.25, 0], [-1.30, -1.25, 0], color=TEXT, stroke_width=3.5),
        )
        br_l.shift(LEFT * 0.25)
        q_piece = T("?", size=44, color=TEXT, weight=BOLD).next_to(br_l, LEFT, buff=0.22)
        self.play(Create(br_l), FadeIn(q_piece, shift=LEFT * 0.12), run_time=0.7)

        self.finish()


# ==============================================================================
# SCENE 01: TITLE CARD
# ==============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Karyotyping and Chromosome FISH"


# ==============================================================================
# SCENE 02: GRADE 7 ANALOGY (23 pairs of striped books + glowing bookmark)
# ==============================================================================
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        nuc = make_nucleus(center=[0.4, -0.15, 0], radius=1.95, n_threads=14, seed=7)
        self.add(badge, tag, nuc)

        self.at("together")
        self.play(
            nuc.animate.scale(0.50).move_to([-4.65, -0.55, 0]),
            run_time=1.0,
        )

        self.at("fluorescence in situ")
        fish_def = T("FISH = fluorescence in situ hybridization", size=26, color=FISH_CYAN, weight=BOLD)
        fish_def.move_to([0.95, 2.85, 0])
        self.play(FadeIn(fish_def, shift=DOWN * 0.12), run_time=0.7)

        # Build 23 pairs of GRAY-striped books in 2 tidy rows (12 top, 11 bottom)
        rng = np.random.default_rng(23)
        pairs = VGroup()
        staggered_offsets = []
        pair_heights = np.linspace(1.38, 0.52, 23)
        top_xs = np.linspace(-2.55, 5.25, 12)
        bot_xs = np.linspace(-2.25, 4.95, 11)
        for i in range(23):
            h = float(pair_heights[i])
            n_b = max(3, int(round(h * 4.5)))
            bands = [bool(x) for x in rng.integers(0, 2, size=n_b)]
            b1 = make_banded_rod(height=h, width=0.20, bands=bands, seed=100 + i)
            b2 = make_banded_rod(height=h, width=0.20, bands=bands, seed=100 + i)
            pair = VGroup(b1, b2).arrange(RIGHT, buff=0.06)
            if i < 12:
                tx, ty = top_xs[i], 0.85
            else:
                tx, ty = bot_xs[i - 12], -1.05
            pair.move_to([tx, ty, 0], aligned_edge=DOWN)
            # Store small initial stagger so "lines them up" visibly aligns them
            dy = float(rng.uniform(-0.22, 0.22))
            pair.shift(UP * dy)
            staggered_offsets.append(DOWN * dy)
            pairs.add(pair)

        # Shelf lines
        shelf1 = Line([-2.95, 0.81, 0], [5.65, 0.81, 0], color=CHR_RIM, stroke_width=2.5)
        shelf2 = Line([-2.65, -1.09, 0], [5.35, -1.09, 0], color=CHR_RIM, stroke_width=2.5)

        count_t = ValueTracker(0)
        count_lbl = counter("23 pairs = {:2.0f}", count_t, at=[1.35, -2.55, 0], size=32, color=TEXT)

        self.at("23 pairs")
        self.add(count_lbl)
        self.play(
            Create(shelf1),
            Create(shelf2),
            LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in pairs], lag_ratio=0.04, run_time=1.8),
            count_t.animate(run_time=2.2, rate_func=linear).set_value(46),
        )

        self.at("lines them up")
        self.play(
            *[p.animate.shift(off) for p, off in zip(pairs, staggered_offsets)],
            run_time=1.2,
        )

        self.at("glowing bookmark")
        # Enlarge pair 4 (tall and clearly visible) and slide a CYAN bookmark into BOTH books
        target_pair = pairs[4]
        others = VGroup(*[p for i, p in enumerate(pairs) if i != 4], shelf1, shelf2)
        self.play(
            FadeOut(others),
            FadeOut(count_lbl),
            target_pair.animate.scale(2.15).move_to([1.25, -0.15, 0]),
            run_time=0.85,
        )
        # Slide bright CYAN bookmark stripes into the SAME position of both books
        left_book, right_book = target_pair[0], target_pair[1]
        bm_y = left_book.get_center()[1] + left_book.height * 0.12
        bm_l = RoundedRectangle(corner_radius=0.05, width=left_book.width + 0.12, height=0.22,
                                stroke_color=FISH_CYAN, stroke_width=2.5,
                                fill_color=FISH_CYAN, fill_opacity=0.92)
        bm_r = bm_l.copy()
        bm_l.move_to([left_book.get_center()[0] - 0.85, bm_y, 0])
        bm_r.move_to([right_book.get_center()[0] + 0.85, bm_y, 0])
        lbl_bm = T("glowing bookmark", size=28, color=FISH_CYAN, weight=BOLD)
        lbl_bm.move_to([1.25, -2.45, 0])
        self.play(
            bm_l.animate.move_to([left_book.get_center()[0], bm_y, 0]),
            bm_r.animate.move_to([right_book.get_center()[0], bm_y, 0]),
            FadeIn(lbl_bm, shift=UP * 0.1),
            run_time=0.9,
        )

        self.finish()


# ==============================================================================
# SCENE 03: HIGH SCHOOL — KARYOTYPE
# ==============================================================================
class S03HsKaryotype(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        dish = make_dish(center=[0.35, -0.15, 0], radius=2.3, n_cells=9, seed=11)
        self.add(badge, tag, dish)

        # Hex hops on first spoken words
        self.at("scientists catch dividing")
        hop_badge(self, badge, 1, run_time=0.6)

        # Highlight dividing cell and zoom into it
        focus_cell = dish.cells[0]
        ring_hi = Circle(radius=0.52, color=GOLD, stroke_width=4.0).move_to(focus_cell)
        self.play(Create(ring_hi), run_time=0.45)

        nuc_big = Circle(radius=1.95, stroke_color=CHR_RIM, stroke_width=3.2,
                         fill_color=NUC_FILL, fill_opacity=0.95).move_to([0.35, -0.15, 0])
        rng = np.random.default_rng(13)
        single_rods = VGroup()
        rod_positions = [
            [-0.75, 0.55], [0.15, 0.72], [1.05, 0.45],
            [-0.85, -0.55], [0.10, -0.45], [0.95, -0.70],
        ]
        rod_angles = [0.35, -0.22, 0.48, -0.40, 0.18, -0.30]
        rod_heights = [1.05, 1.05, 0.85, 0.85, 0.65, 0.65]
        for (rx, ry), ang, h in zip(rod_positions, rod_angles, rod_heights):
            r = make_banded_rod(height=h, width=0.14, color=CHR_GRAY, angle=ang)
            r.move_to([0.35 + rx, -0.15 + ry, 0])
            single_rods.add(r)

        self.play(
            FadeOut(dish, scale=1.8),
            FadeOut(ring_hi),
            FadeIn(nuc_big, scale=0.6),
            FadeIn(single_rods, scale=0.7),
            run_time=0.9,
        )

        # Each copies itself into joined sister chromatids
        self.at("copied itself")
        sister_chrs = VGroup()
        for (rx, ry), ang, h in zip(rod_positions, rod_angles, rod_heights):
            sc = make_sister_chr(height=h, width=0.12, color=CHR_GRAY, angle=ang)
            sc.move_to([0.35 + rx, -0.15 + ry, 0])
            sister_chrs.add(sc)
        self.play(ReplacementTransform(single_rods, sister_chrs), run_time=1.0)

        self.at("count as one")
        target_chr = sister_chrs[1]
        unit_box = SurroundingRectangle(target_chr, color=TEXT, stroke_width=3.0, buff=0.10, corner_radius=0.12)
        tag_1 = VGroup(
            RoundedRectangle(corner_radius=0.1, width=0.52, height=0.52,
                             stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.95),
            T("1", size=30, color=TEXT, weight=BOLD),
        )
        tag_1[1].move_to(tag_1[0])
        tag_1.move_to([2.95, 0.65, 0])
        tag_1_line = Line(unit_box.get_right(), tag_1.get_left(), color=TEXT, stroke_width=2.2)
        self.play(Create(unit_box), Create(tag_1_line), FadeIn(tag_1), run_time=0.6)

        # Cut to prepared glass slide (never a nuclear rim opening inside a cell)
        self.at("spreading them on a slide")
        slide = make_glass_slide(center=[0.35, -0.25, 0], width=9.4, height=4.5,
                                 label="slide preparation (schematic)")
        # 6 scattered sister chromosomes on the slide (3 matched pairs)
        pair_bands = [
            [True, False, True, True, False, True],
            [False, True, False, True, False],
            [True, False, False, True],
        ]
        scatter_pts = [
            [-2.8, 0.75], [2.4, -0.95],
            [-0.4, 0.95], [1.9, 0.85],
            [-2.2, -1.15], [0.2, -1.15],
        ]
        scatter_angs = [0.45, -0.35, -0.20, 0.55, 0.25, -0.50]
        slide_chrs_gray = VGroup()
        slide_chrs_banded = VGroup()
        for i in range(6):
            p_i = i // 2
            h = [1.55, 1.20, 0.85][p_i]
            pos = [0.35 + scatter_pts[i][0], -0.25 + scatter_pts[i][1], 0]
            g_c = make_sister_chr(height=h, width=0.14, color=CHR_GRAY, angle=scatter_angs[i]).move_to(pos)
            b_c = make_sister_chr(height=h, width=0.14, bands=pair_bands[p_i], angle=scatter_angs[i]).move_to(pos)
            slide_chrs_gray.add(g_c)
            slide_chrs_banded.add(b_c)

        self.play(
            FadeOut(nuc_big), FadeOut(sister_chrs), FadeOut(unit_box), FadeOut(tag_1_line), FadeOut(tag_1),
            FadeIn(slide), FadeIn(slide_chrs_gray),
            run_time=0.85,
        )

        # G-banding stain wash
        self.at("banding stains stripes")
        wash = Rectangle(width=1.4, height=4.4, stroke_width=0,
                         fill_color=CHR_LIGHT, fill_opacity=0.22).move_to([slide.slide.get_left()[0] + 0.7, -0.25, 0])
        self.add(wash)
        self.play(
            wash.animate.move_to([slide.slide.get_right()[0] - 0.7, -0.25, 0]),
            ReplacementTransform(slide_chrs_gray, slide_chrs_banded),
            run_time=1.2,
        )
        self.play(FadeOut(wash), run_time=0.35)

        # Glide into size-ordered pairs -> Karyotype (schematic)
        self.at("match by pattern and size")
        ordered_targets = [
            [-2.25, -0.15], [-1.55, -0.15],
            [0.05, -0.32], [0.75, -0.32],
            [2.20, -0.50], [2.90, -0.50],
        ]
        ordered_chrs = VGroup()
        for i in range(6):
            p_i = i // 2
            h = [1.55, 1.20, 0.85][p_i]
            oc = make_sister_chr(height=h, width=0.14, bands=pair_bands[p_i], angle=0.0)
            oc.move_to([0.35 + ordered_targets[i][0], -0.25 + ordered_targets[i][1], 0], aligned_edge=DOWN)
            oc.shift(UP * 0.55)
            ordered_chrs.add(oc)

        karyo_lbl = T("Karyotype (schematic)", size=28, color=TEXT, weight=BOLD)
        karyo_lbl.move_to(slide.label.get_center())
        self.play(
            *[Transform(c, t) for c, t in zip(slide_chrs_banded, ordered_chrs)],
            swap(slide.label, karyo_lbl, run_time=0.7),
            run_time=1.35,
        )

        self.finish()


# ==============================================================================
# SCENE 04: HIGH SCHOOL — FISH & CHROMOSOME PAINTING
# ==============================================================================
class S04HsFish(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        # Rebuild karyotype slide shrinking to the upper-left (clear of level badge & close-up box below)
        slide = make_glass_slide(center=[-2.75, 0.30, 0], width=4.6, height=2.45,
                                 label="Karyotype")
        slide.label.move_to([-2.15, 1.78, 0])
        pair_bands = [
            [True, False, True, True, False, True],
            [False, True, False, True, False],
            [True, False, False, True],
        ]
        pairs_left = VGroup()
        pair_heights = [1.32, 1.05, 0.78]
        for p_i in range(3):
            h = pair_heights[p_i]
            c1 = make_sister_chr(height=h, width=0.125, bands=pair_bands[p_i])
            c2 = make_sister_chr(height=h, width=0.125, bands=pair_bands[p_i])
            p = VGroup(c1, c2).arrange(RIGHT, buff=0.14)
            p.move_to([-4.15 + p_i * 1.40, -0.40, 0], aligned_edge=DOWN)
            pairs_left.add(p)

        # Separately prepared nondividing GRAY nucleus on upper-right
        nuc_right = make_nucleus(center=[3.25, 0.30, 0], radius=1.22, n_threads=10, seed=19)
        nuc_lbl = T("nondividing cell", size=24, color=CHR_LIGHT).move_to([3.25, 1.78, 0])

        self.add(badge, tag, slide, pairs_left, nuc_right, nuc_lbl)

        # Magnifier on one banded chromosome showing a tiny stretch
        self.at("tiny stretches")
        mag_target_l = pairs_left[0][0].get_center() + UP * 0.22
        mag_target_r = pairs_left[0][1].get_center() + UP * 0.22
        mag_ring = Circle(radius=0.30, color=GOLD, stroke_width=3.2).move_to(mag_target_l)
        self.play(Create(mag_ring), run_time=0.6)

        # Short CYAN probe pieces drift in between the two upper panels
        self.at("glowing dna probes")
        probes = VGroup()
        probe_starts = [
            [0.35, 1.18], [1.05, 0.85], [0.55, 0.35], [1.15, 0.00], [0.15, 0.72]
        ]
        for px, py in probe_starts:
            bar = Line([0, 0, 0], [0.55, 0, 0], color=FISH_CYAN, stroke_width=5.5)
            glow = Dot([0.55, 0, 0], radius=0.09, color=FISH_CYAN, stroke_color=TEXT, stroke_width=1.0)
            pr = VGroup(bar, glow).move_to([px, py, 0])
            probes.add(pr)
        lbl_probe = T("DNA probe", size=24, color=FISH_CYAN, weight=BOLD).move_to([0.72, 1.65, 0])
        self.play(
            LaggedStart(*[FadeIn(p, shift=DOWN * 0.2) for p in probes], lag_ratio=0.1),
            FadeIn(lbl_probe),
            run_time=0.9,
        )

        # Schematic close-up cleanly BELOW both upper panels (top at -1.195, gap > 0.27 from both)
        self.at("opening the dna")
        panel_bg = RoundedRectangle(corner_radius=0.18, width=6.4, height=2.05,
                                    stroke_color=CHR_RIM, stroke_width=2.5,
                                    fill_color=NUC_FILL, fill_opacity=0.97).move_to([0.25, -2.22, 0])
        s_top = Line([-2.45, -2.08, 0], [2.95, -2.08, 0], color=CHR_LIGHT, stroke_width=5.0)
        s_bot = Line([-2.45, -2.36, 0], [2.95, -2.36, 0], color=CHR_LIGHT, stroke_width=5.0)
        probe_line = Line([-1.25, -1.96, 0], [1.75, -1.96, 0], color=FISH_CYAN, stroke_width=5.5)
        probe_tag = Dot([1.75, -1.96, 0], radius=0.11, color=FISH_CYAN, stroke_color=TEXT, stroke_width=1.2)
        probe_pair = VGroup(probe_line, probe_tag)

        self.play(
            FadeIn(panel_bg),
            Create(s_top),
            Create(s_bot),
            run_time=0.6,
        )
        # Separate the two strands FIRST, then slide the probe directly opposite the bottom strand
        self.play(
            s_top.animate.move_to([0.25, -1.46, 0]),
            s_bot.animate.move_to([0.25, -2.98, 0]),
            run_time=0.75,
        )
        probe_start = probe_pair.copy().shift(RIGHT * 1.15 + UP * 0.18)
        self.add(probe_start)
        self.play(
            Transform(probe_start, probe_pair),
            run_time=0.8,
        )
        self.remove(probe_start)
        self.add(probe_pair)

        # Base pair tiles anchored directly to the cyan probe strand (y=-1.96) and bottom DNA strand (y=-2.98)
        def base_tile(ch, color, pos):
            box = RoundedRectangle(corner_radius=0.06, width=0.44, height=0.36,
                                   stroke_color=color, stroke_width=2.0,
                                   fill_color=BG, fill_opacity=0.95).move_to(pos)
            txt = T(ch, size=22, color=color, weight=BOLD).move_to(pos)
            return VGroup(box, txt)

        def base_pair_column(x, top_ch, bot_ch):
            top_stem = Line([x, -1.96, 0], [x, -2.06, 0], color=FISH_CYAN, stroke_width=2.8)
            top_tile = base_tile(top_ch, FISH_CYAN, [x, -2.24, 0])
            bond = Line([x, -2.42, 0], [x, -2.52, 0], color=CHR_RIM, stroke_width=2.4)
            bot_tile = base_tile(bot_ch, CHR_LIGHT, [x, -2.70, 0])
            bot_stem = Line([x, -2.88, 0], [x, -2.98, 0], color=CHR_LIGHT, stroke_width=2.8)
            return VGroup(top_stem, top_tile, bond, bot_stem, bot_tile)

        self.at("a with t")
        at_col = base_pair_column(-0.35, "A", "T")
        self.play(FadeIn(at_col), run_time=0.45)

        self.at("g with c")
        gc_col = base_pair_column(0.85, "G", "C")
        self.play(FadeIn(gc_col), run_time=0.45)

        # Unbound probes wash away FIRST; only then do BOTH copies of pair 1 and the nondividing cell light CYAN
        self.at("unbound probes wash away")
        self.play(
            *[p.animate.shift(RIGHT * 4.5 + UP * 1.2).set_opacity(0) for p in probes],
            FadeOut(lbl_probe),
            run_time=1.0,
        )
        spot_chr_l = make_fish_spot(mag_target_l, radius=0.10, color=FISH_CYAN)
        spot_chr_r = make_fish_spot(mag_target_r, radius=0.10, color=FISH_CYAN)
        spot_nuc = make_fish_spot(nuc_right.get_center() + np.array([0.30, 0.20, 0]), radius=0.11, color=FISH_CYAN)
        spot_nuc2 = make_fish_spot(nuc_right.get_center() + np.array([-0.34, -0.28, 0]), radius=0.11, color=FISH_CYAN)
        self.play(
            FadeIn(spot_chr_l, scale=1.4),
            FadeIn(spot_chr_r, scale=1.4),
            FadeIn(spot_nuc, scale=1.4),
            FadeIn(spot_nuc2, scale=1.4),
            run_time=0.75,
        )

        # Helper: small paint probes that fly in and dock along both chromosomes of a pair
        def make_dock_probes(pair_grp, color, n_per_chr=5):
            dock_starts = VGroup()
            dock_targets = VGroup()
            for ch in pair_grp:
                cx, cy = ch.get_center()[:2]
                h = ch.height
                ys = np.linspace(cy - h * 0.36, cy + h * 0.36, n_per_chr)
                for k, yy in enumerate(ys):
                    tgt = VGroup(
                        Line([-0.14, 0, 0], [0.14, 0, 0], color=color, stroke_width=4.5),
                        Dot([0.14, 0, 0], radius=0.055, color=color, stroke_color=TEXT, stroke_width=0.9),
                    ).move_to([cx, yy, 0])
                    st = tgt.copy().shift(RIGHT * 0.95 + UP * (0.20 if k % 2 == 0 else -0.15))
                    dock_starts.add(st)
                    dock_targets.add(tgt)
            return dock_starts, dock_targets

        # Clear close-up cleanly first, then dock PURPLE probes along pair 1 until it glows PURPLE
        self.at("paint it")
        closeup = VGroup(panel_bg, s_top, s_bot, probe_pair, at_col, gc_col)
        self.play(
            FadeOut(closeup),
            FadeOut(mag_ring),
            FadeOut(spot_chr_l),
            FadeOut(spot_chr_r),
            run_time=0.4,
        )
        p_starts0, p_tgts0 = make_dock_probes(pairs_left[0], PAINT_PURPLE, n_per_chr=5)
        self.play(
            LaggedStart(*[
                AnimationGroup(FadeIn(s), Transform(s, t))
                for s, t in zip(p_starts0, p_tgts0)
            ], lag_ratio=0.06),
            run_time=0.95,
        )
        p0_painted = VGroup(
            make_sister_chr(height=pair_heights[0], width=0.125, color=PAINT_PURPLE).move_to(pairs_left[0][0]),
            make_sister_chr(height=pair_heights[0], width=0.125, color=PAINT_PURPLE).move_to(pairs_left[0][1]),
        )
        self.play(
            FadeOut(p_starts0),
            ReplacementTransform(pairs_left[0], p0_painted),
            run_time=0.55,
        )

        # Dock BLUE probes along pair 2 and MAGENTA probes along pair 3
        self.at("chromosome painting")
        paint_lbl = T("Chromosome painting (schematic)", size=26, color=TEXT, weight=BOLD)
        paint_lbl.move_to([0.25, -1.95, 0])
        p_starts1, p_tgts1 = make_dock_probes(pairs_left[1], PAINT_BLUE, n_per_chr=4)
        p_starts2, p_tgts2 = make_dock_probes(pairs_left[2], PAINT_MAGENTA, n_per_chr=3)
        self.play(
            LaggedStart(*[
                AnimationGroup(FadeIn(s), Transform(s, t))
                for s, t in zip(p_starts1, p_tgts1)
            ], lag_ratio=0.06),
            LaggedStart(*[
                AnimationGroup(FadeIn(s), Transform(s, t))
                for s, t in zip(p_starts2, p_tgts2)
            ], lag_ratio=0.06),
            FadeIn(paint_lbl, shift=UP * 0.1),
            run_time=0.85,
        )
        p1_painted = VGroup(
            make_sister_chr(height=pair_heights[1], width=0.125, color=PAINT_BLUE).move_to(pairs_left[1][0]),
            make_sister_chr(height=pair_heights[1], width=0.125, color=PAINT_BLUE).move_to(pairs_left[1][1]),
        )
        p2_painted = VGroup(
            make_sister_chr(height=pair_heights[2], width=0.125, color=PAINT_MAGENTA).move_to(pairs_left[2][0]),
            make_sister_chr(height=pair_heights[2], width=0.125, color=PAINT_MAGENTA).move_to(pairs_left[2][1]),
        )
        self.play(
            FadeOut(p_starts1),
            FadeOut(p_starts2),
            ReplacementTransform(pairs_left[1], p1_painted),
            ReplacementTransform(pairs_left[2], p2_painted),
            run_time=0.55,
        )

        self.finish()


# ==============================================================================
# SCENE 05: HIGH SCHOOL — COMMON USES (objects only, gray, one per clause)
# ==============================================================================
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        # Small gray karyotype anchor in lower-left corner (clear of level badge)
        anchor = VGroup(
            make_sister_chr(height=0.65, width=0.07, seed=1),
            make_sister_chr(height=0.52, width=0.07, seed=2),
            make_sister_chr(height=0.40, width=0.07, seed=3),
        ).arrange(RIGHT, buff=0.14, aligned_edge=DOWN)
        anchor.move_to([-5.35, -2.55, 0])
        self.add(badge, tag, anchor)

        # Icon 1: Clinical geneticist — slide with 3 matching GRAY chromosomes
        self.at("clinical geneticists")
        s1 = RoundedRectangle(corner_radius=0.12, width=2.7, height=1.8,
                              stroke_color=SLIDE_RIM, stroke_width=2.5,
                              fill_color=SLIDE_FILL, fill_opacity=0.92).move_to([-3.65, -0.15, 0])
        tri = VGroup(*[
            make_sister_chr(height=1.05, width=0.11, bands=[True, False, True, False])
            for _ in range(3)
        ]).arrange(RIGHT, buff=0.22).move_to(s1)
        lbl1 = T("clinical geneticist", size=24, color=TEXT, weight=BOLD).next_to(s1, DOWN, buff=0.26)
        self.play(FadeIn(s1), LaggedStart(*[FadeIn(c, shift=UP * 0.18) for c in tri], lag_ratio=0.14),
                  FadeIn(lbl1), run_time=1.0)

        # Icon 2: Cancer pathologist — blood tube with marker of 2 GRAY chromosomes exchanging bands
        self.at("cancer pathologists")
        tube = VGroup(
            RoundedRectangle(corner_radius=0.28, width=0.82, height=1.95,
                             stroke_color=CHR_LIGHT, stroke_width=2.5,
                             fill_color=CHR_DARK, fill_opacity=0.75),
            RoundedRectangle(corner_radius=0.06, width=0.96, height=0.28,
                             stroke_color=CHR_RIM, stroke_width=2.0,
                             fill_color=CHR_GRAY, fill_opacity=0.95).shift(UP * 1.02),
        ).move_to([-0.55, -0.12, 0])
        sw1 = make_banded_rod(height=1.15, width=0.18, bands=[True, False, True, False, True]).move_to([0.55, -0.15, 0])
        sw2 = make_banded_rod(height=1.15, width=0.18, bands=[False, True, False, True, False]).move_to([1.05, -0.15, 0])
        swap_arr = DoubleArrow([0.45, 0.58, 0], [1.15, 0.58, 0], color=CHR_LIGHT, stroke_width=2.2,
                               buff=0, tip_length=0.12)
        lbl2 = T("cancer pathologist", size=24, color=TEXT, weight=BOLD).move_to([0.22, -1.33, 0])
        self.play(FadeIn(tube), FadeIn(sw1), FadeIn(sw2), Create(swap_arr), FadeIn(lbl2), run_time=0.9)

        # Icon 3: Plant breeder — crop root-tip slide with grouped GRAY chromosome bars
        self.at("plant breeders")
        s3 = RoundedRectangle(corner_radius=0.12, width=2.7, height=1.8,
                              stroke_color=SLIDE_RIM, stroke_width=2.5,
                              fill_color=SLIDE_FILL, fill_opacity=0.92).move_to([4.05, -0.15, 0])
        bars = VGroup(*[
            make_banded_rod(height=0.95, width=0.14, color=CHR_GRAY)
            for _ in range(6)
        ]).arrange(RIGHT, buff=0.14).move_to(s3)
        lbl3 = T("plant breeder", size=24, color=TEXT, weight=BOLD).next_to(s3, DOWN, buff=0.26)
        self.play(FadeIn(s3), LaggedStart(*[FadeIn(b, shift=UP * 0.15) for b in bars], lag_ratio=0.07),
                  FadeIn(lbl3), run_time=0.9)

        self.finish()


# ==============================================================================
# SCENE 06: COLLEGE — READOUT (Dish 1: 46 chr, 2 spots)
# ==============================================================================
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        dish = make_dish(center=[0.35, -0.25, 0], radius=1.95, n_cells=8, seed=21)
        dish_lbl = T("Dish 1: all cells alike", size=28, color=TEXT, weight=BOLD).move_to([0.55, 2.55, 0])
        self.add(badge, tag, dish, dish_lbl)

        self.at("suppose our")
        hop_badge(self, badge, 2, run_time=0.6)

        tp = TwoPanel("Chromosome spread", "Before DNA doubles",
                      colors=(CHR_LIGHT, FISH_CYAN), top=1.82, bottom=-2.38, gap=0.45, width=12.4, size=28)

        # Two different cells lift out into the two panels
        c_left = dish.cells[1].copy()
        c_right = dish.cells[2].copy()
        spread, idx21, _ = make_compact_spread(center=tp.area("left")[0] + UP * 0.24,
                                               box_w=4.9, box_h=2.70, seed=21)
        cnt_t = ValueTracker(0)
        cnt_lbl = counter("{:.0f} chromosomes", cnt_t, at=tp.area("left")[0] + DOWN * 1.38,
                          size=26, color=TEXT)
        # Bracket pair 21
        br21 = VGroup(*[SurroundingRectangle(spread[i], color=FISH_CYAN, stroke_width=2.2, buff=0.06)
                        for i in idx21])

        self.at("spreads show 46")
        self.play(
            FadeOut(dish),
            FadeIn(tp),
            c_left.animate.move_to(tp.area("left")[0]),
            c_right.animate.move_to(tp.area("right")[0]),
            run_time=0.65,
        )
        self.add(cnt_lbl)
        self.play(
            FadeOut(c_left),
            FadeIn(spread),
            cnt_t.animate(run_time=1.35, rate_func=linear).set_value(46),
            Create(br21),
        )

        # Nondividing nucleus in right panel
        self.at("before dna doubles")
        nuc_r = make_nucleus(center=tp.area("right")[0] + UP * 0.30, radius=1.15, n_threads=9, seed=29)
        t_lbl = T("Chromosome 21 target", size=24, color=FISH_CYAN, weight=BOLD)
        t_lbl.move_to(tp.area("right")[0] + DOWN * 1.08)
        self.play(
            ReplacementTransform(c_right, nuc_r),
            FadeIn(t_lbl),
            run_time=0.75,
        )

        self.at("lights two spots")
        nc = nuc_r.get_center()
        s1 = make_fish_spot(nc + np.array([-0.46, 0.20, 0]), radius=0.13, color=FISH_CYAN)
        s2 = make_fish_spot(nc + np.array([0.46, -0.20, 0]), radius=0.13, color=FISH_CYAN)
        self.play(FadeIn(s1, scale=1.5), FadeIn(s2, scale=1.5), run_time=0.6)

        self.at("one per copy")
        eq_lbl = T("2 spots = 2 copies", size=26, color=FISH_CYAN, weight=BOLD)
        eq_lbl.move_to(tp.area("right")[0] + DOWN * 1.48)
        self.play(s1.animate.scale(1.35), rate_func=there_and_back, run_time=0.32)
        self.play(s2.animate.scale(1.35), rate_func=there_and_back, run_time=0.32)
        self.play(FadeIn(eq_lbl, shift=UP * 0.1), run_time=0.4)

        self.finish()


# ==============================================================================
# SCENE 07: COLLEGE — PREDICT (Dish 2: 46 chr, 3 spots)
# ==============================================================================
def _build_dish2_panels():
    """Shared builder for Dish 2 panels used in s07, s08_pause, and s09."""
    tp = TwoPanel("Chromosome spread", "Before DNA doubles",
                  colors=(CHR_LIGHT, FISH_CYAN), top=1.82, bottom=-2.38, gap=0.45, width=12.4, size=28)
    spread, idx21, other_idx = make_compact_spread(center=tp.area("left")[0] + UP * 0.24,
                                                   box_w=4.9, box_h=2.70, seed=31)
    cnt_lbl = M("46 chromosomes", size=26, color=TEXT).move_to(tp.area("left")[0] + DOWN * 1.38)
    nuc_r = make_nucleus(center=tp.area("right")[0] + UP * 0.30, radius=1.15, n_threads=9, seed=37)
    nc = nuc_r.get_center()
    s1 = make_fish_spot(nc + np.array([-0.52, 0.26, 0]), radius=0.13, color=FISH_CYAN)
    s2 = make_fish_spot(nc + np.array([0.50, 0.18, 0]), radius=0.13, color=FISH_CYAN)
    s3 = make_fish_spot(nc + np.array([0.0, -0.48, 0]), radius=0.13, color=FISH_CYAN)
    spots = VGroup(s1, s2, s3)
    spots_lbl = M("3 spots", size=26, color=FISH_CYAN).move_to(tp.area("right")[0] + DOWN * 1.08)
    swatch = VGroup(
        make_fish_spot([0, 0, 0], radius=0.075, color=FISH_CYAN),
        make_fish_spot([0.34, 0, 0], radius=0.075, color=FISH_CYAN),
        T("Usual: 2 copies", size=22, color=CHR_LIGHT).move_to([1.65, 0, 0]),
    ).move_to(tp.area("right")[0] + DOWN * 1.48)
    return tp, spread, idx21, other_idx, cnt_lbl, nuc_r, spots, spots_lbl, swatch


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        dish_lbl = T("Dish 2: all cells alike", size=28, color=TEXT, weight=BOLD).move_to([0.55, 2.55, 0])
        dish2 = make_dish(center=[2.2, -0.25, 0], radius=1.65, n_cells=7, seed=31)
        dish1_small = make_dish(center=[-2.1, -0.25, 0], radius=1.15, n_cells=6, seed=21)
        # Dim only existing non-zero opacities so transparent inner rings stay transparent
        for m in dish1_small.get_family():
            if m.get_fill_opacity() > 0:
                m.set_fill(opacity=m.get_fill_opacity() * 0.65)
            if m.get_stroke_opacity() > 0:
                m.set_stroke(opacity=m.get_stroke_opacity() * 0.65)
        self.add(badge, tag, dish1_small, dish2, dish_lbl)

        tp, spread, _, _, cnt_lbl, nuc_r, spots, spots_lbl, swatch = _build_dish2_panels()
        cnt_t = ValueTracker(0)
        live_cnt = counter("{:.0f} chromosomes", cnt_t, at=tp.area("left")[0] + DOWN * 1.38,
                           size=26, color=TEXT)

        self.at("second dish")
        self.play(
            FadeOut(dish1_small),
            FadeOut(dish2),
            FadeIn(tp),
            FadeIn(spread),
            run_time=0.8,
        )

        self.at("46 chromosomes")
        self.add(live_cnt)
        self.play(cnt_t.animate(run_time=1.0, rate_func=linear).set_value(46), FadeIn(nuc_r))

        self.at("lights three separate spots")
        self.play(
            LaggedStart(*[FadeIn(s, scale=1.45) for s in spots], lag_ratio=0.18),
            FadeIn(spots_lbl),
            FadeIn(swatch),
            run_time=0.95,
        )

        self.at("does the marked stretch")
        q_card = question_card("Usual target copy count?", y=-3.05, color=GOLD, size=30)
        self.play(FadeIn(q_card, shift=UP * 0.12), run_time=0.55)

        self.finish()


# ==============================================================================
# SCENE 08: PREDICT PAUSE (silent 4.5 s)
# ==============================================================================
class S08Pause(PredictPause):
    QUESTION = "Usual target copy count?"
    SECONDS = 4.5
    CARD = {"y": -3.05, "size": 30}
    RING_AT = (3.45, -3.05, 0)

    def backdrop(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        dish_lbl = T("Dish 2: all cells alike", size=28, color=TEXT, weight=BOLD).move_to([0.55, 2.55, 0])
        tp, spread, _, _, cnt_lbl, nuc_r, spots, spots_lbl, swatch = _build_dish2_panels()
        return VGroup(badge, tag, dish_lbl, tp, spread, cnt_lbl, nuc_r, spots, spots_lbl, swatch)


# ==============================================================================
# SCENE 09: COLLEGE — ANSWER (3 / 2 = 1.5x; extra copy on larger chromosome)
# ==============================================================================
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        dish_lbl = T("Dish 2: all cells alike", size=28, color=TEXT, weight=BOLD).move_to([0.55, 2.55, 0])
        tp, spread, idx21, other_idx, cnt_lbl, nuc_r, spots, spots_lbl, swatch = _build_dish2_panels()
        self.add(badge, tag, dish_lbl, tp, spread, cnt_lbl, nuc_r, spots, spots_lbl, swatch)

        # Arithmetic computed from 3 and 2
        n_obs = 3
        n_usual = 2
        ratio = n_obs / n_usual

        self.at("3 divided by 2")
        eq1 = M(f"{n_obs} ÷ {n_usual}", size=32, color=FISH_CYAN).move_to([-1.25, -3.05, 0])
        self.play(FadeIn(eq1, shift=UP * 0.1), run_time=0.5)

        self.at("gives 1")
        eq2 = M(f"= {ratio:.1f}× copies", size=32, color=GOLD).next_to(eq1, RIGHT, buff=0.22)
        self.play(FadeIn(eq2, shift=RIGHT * 0.12), run_time=0.55)

        # Probe on the metaphase spread: paired dots (one per joined sister chromatid)
        self.at("same probe on a spread")
        p_site1 = make_paired_fish_spot(spread[idx21[0]].get_center(), sep=0.11, radius=0.068, color=FISH_CYAN)
        p_site2 = make_paired_fish_spot(spread[idx21[1]].get_center(), sep=0.11, radius=0.068, color=FISH_CYAN)
        self.play(
            LaggedStart(
                FadeIn(p_site1, scale=1.5),
                FadeIn(p_site2, scale=1.5),
                lag_ratio=0.35,
            ),
            run_time=1.0,
        )
        # Brief guide rings around the two chromosome 21 sites
        r21_a = SurroundingRectangle(spread[idx21[0]], color=FISH_CYAN, stroke_width=2.4, buff=0.06)
        r21_b = SurroundingRectangle(spread[idx21[1]], color=FISH_CYAN, stroke_width=2.4, buff=0.06)
        self.play(Create(r21_a), Create(r21_b), run_time=0.6)

        self.at("another chromosome")
        p_site3 = make_paired_fish_spot(spread[other_idx].get_center(), sep=0.11, radius=0.072, color=FISH_CYAN)
        hi_other = SurroundingRectangle(spread[other_idx], color=GOLD, stroke_width=3.2, buff=0.08)
        self.play(FadeIn(p_site3, scale=1.6), Create(hi_other), run_time=0.85)

        self.at("count stays 46")
        lock_box = SurroundingRectangle(cnt_lbl, color=GOLD, stroke_width=2.8, buff=0.10, corner_radius=0.08)
        self.play(Create(lock_box), cnt_lbl.animate.set_color(GOLD), run_time=0.55)

        self.finish()


# ==============================================================================
# SCENE 10: GRADUATE — CONTROLS
# ==============================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        tp = TwoPanel("Test cell + control probe", "Normal reference cell",
                      colors=(CTRL_AMBER, FISH_CYAN), top=1.82, bottom=-2.38, gap=0.45, width=12.4, size=27)
        self.add(badge, tag, tp)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # Evenly distributed tangled chromatin threads filling the full circular nucleus
        def _make_even_nucleus(center, radius=1.22, n_threads=10, seed=41):
            rim = Circle(radius=radius, stroke_color=CHR_RIM, stroke_width=3.2,
                         fill_color=NUC_FILL, fill_opacity=0.95).move_to(center)
            rng = np.random.default_rng(seed)
            c = np.array(center, dtype=float)
            threads = VGroup()
            for k in range(n_threads):
                ang0 = (k / n_threads) * TAU + rng.uniform(-0.22, 0.22)
                r0 = rng.uniform(radius * 0.12, radius * 0.62)
                pts = [c + np.array([r0 * np.cos(ang0), r0 * np.sin(ang0), 0.0])]
                ang = ang0 + rng.uniform(-1.0, 1.0)
                for _step_i in range(6):
                    step = rng.uniform(0.18, 0.30) * (radius / 1.22)
                    ang += rng.uniform(-1.05, 1.05)
                    nxt = pts[-1] + np.array([step * np.cos(ang), step * np.sin(ang), 0.0])
                    off = nxt - c
                    dist = np.linalg.norm(off[:2])
                    if dist > radius * 0.78:
                        nxt = c + off * (radius * 0.74 / dist)
                        ang += PI * 0.65
                    pts.append(nxt)
                m = VMobject(stroke_color=CHR_GRAY, stroke_width=3.3, fill_opacity=0)
                m.set_points_smoothly(pts)
                threads.add(m)
            g = VGroup(rim, threads)
            g.rim = rim
            g.threads = threads
            return g

        # Same nucleus outline in both panels
        nuc_l = _make_even_nucleus(center=tp.area("left")[0] + UP * 0.20, radius=1.22, n_threads=10, seed=41)
        nuc_r = _make_even_nucleus(center=tp.area("right")[0] + UP * 0.20, radius=1.22, n_threads=10, seed=41)
        nlc = nuc_l.get_center()
        nrc = nuc_r.get_center()

        # Left panel: Dish 2 test cell with 3 CYAN target spots + 2 AMBER control spots
        l_cyan = VGroup(
            make_fish_spot(nlc + np.array([-0.55, 0.28, 0]), radius=0.12, color=FISH_CYAN),
            make_fish_spot(nlc + np.array([0.52, 0.20, 0]), radius=0.12, color=FISH_CYAN),
            make_fish_spot(nlc + np.array([0.05, -0.52, 0]), radius=0.12, color=FISH_CYAN),
        )
        l_amber = VGroup(
            make_fish_spot(nlc + np.array([-0.38, -0.35, 0]), radius=0.12, color=CTRL_AMBER),
            make_fish_spot(nlc + np.array([0.05, 0.56, 0]), radius=0.12, color=CTRL_AMBER),
        )
        self.play(FadeIn(nuc_l), FadeIn(l_cyan), run_time=0.65)

        self.at("control probe")
        self.play(LaggedStart(*[FadeIn(a, scale=1.4) for a in l_amber], lag_ratio=0.18), run_time=0.7)

        self.at("should light two spots")
        check_l = VGroup(
            Line([-0.18, 0.0, 0], [-0.04, -0.16, 0], color=OK_GREEN, stroke_width=6.0),
            Line([-0.04, -0.16, 0], [0.24, 0.20, 0], color=OK_GREEN, stroke_width=6.0),
        ).move_to(tp.area("left")[0] + DOWN * 1.48)
        self.play(Create(check_l), run_time=0.45)

        self.at("if it stays dark")
        tag_inc = boxed_label("Result inconclusive", color=WARN_RED, size=24, pad=0.15)
        tag_inc.move_to(tp.area("left")[0] + DOWN * 1.48)
        self.play(
            FadeOut(l_amber),
            FadeOut(l_cyan),
            FadeOut(check_l),
            FadeIn(tag_inc),
            run_time=0.85,
        )

        # Right panel: Normal reference cell
        self.at("normal cells")
        r_s1 = make_fish_spot(nrc + np.array([-0.46, 0.22, 0]), radius=0.13, color=FISH_CYAN)
        r_s2 = make_fish_spot(nrc + np.array([0.46, -0.22, 0]), radius=0.13, color=FISH_CYAN)
        self.play(FadeIn(nuc_r), FadeIn(r_s1), FadeIn(r_s2), run_time=0.65)

        self.at("two target spots")
        check_r = VGroup(
            Line([-0.18, 0.0, 0], [-0.04, -0.16, 0], color=OK_GREEN, stroke_width=6.0),
            Line([-0.04, -0.16, 0], [0.24, 0.20, 0], color=OK_GREEN, stroke_width=6.0),
        ).move_to(tp.area("right")[0] + DOWN * 1.48)
        self.play(Create(check_r), run_time=0.4)

        # Fault modes: missing, extra, merged
        tag_unrel = boxed_label("Unreliable count", color=WARN_RED, size=24, pad=0.15)
        tag_unrel.move_to(tp.area("right")[0] + DOWN * 1.48)

        self.at("missing")
        self.play(FadeOut(check_r), FadeOut(r_s2), FadeIn(tag_unrel), run_time=0.45)

        self.at("extra")
        r_s3 = make_fish_spot(nrc + np.array([0.46, -0.22, 0]), radius=0.13, color=FISH_CYAN)
        r_stray = make_fish_spot(nrc + np.array([0.35, 0.50, 0]), radius=0.13, color=FISH_CYAN)
        self.play(FadeIn(r_s3, scale=1.3), FadeIn(r_stray, scale=1.3), run_time=0.45)

        self.at("merged")
        self.play(
            FadeOut(r_stray),
            r_s1.animate.move_to(nrc + np.array([-0.08, 0.0, 0])).scale(1.35),
            r_s3.animate.move_to(nrc + np.array([0.08, 0.0, 0])).scale(1.35),
            run_time=0.55,
        )

        self.finish()


# ==============================================================================
# SCENE 11: GRADUATE — LIMITATIONS
# ==============================================================================
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        spread, _, _ = make_compact_spread(center=[-2.35, -0.15, 0], box_w=4.8, box_h=3.2, seed=53)
        self.add(badge, tag, spread)

        # 1) Gene versions not visible at banding scale
        self.at("gene versions")
        zoom_ring = Circle(radius=0.35, color=GOLD, stroke_width=3.2).move_to(spread[4])
        gene_panel = RoundedRectangle(corner_radius=0.16, width=4.6, height=2.1,
                                      stroke_color=CHR_RIM, stroke_width=2.5,
                                      fill_color=SLIDE_FILL, fill_opacity=0.95).move_to([3.1, 0.1, 0])
        g_tile1 = RoundedRectangle(corner_radius=0.06, width=1.1, height=0.55,
                                   stroke_color=CHR_LIGHT, stroke_width=2.5,
                                   fill_color=CHR_GRAY, fill_opacity=0.85).move_to([2.25, 0.35, 0])
        g_tile2 = g_tile1.copy().move_to([3.95, 0.35, 0])
        g_lbl = T("gene versions: not visible", size=24, color=TEXT, weight=BOLD).move_to([3.1, -0.52, 0])
        self.play(Create(zoom_ring), FadeIn(gene_panel), FadeIn(g_tile1), FadeIn(g_tile2), FadeIn(g_lbl), run_time=0.75)

        # 2) Small swaps (translocations) missed by banding
        self.at("small swaps")
        swap_panel = RoundedRectangle(corner_radius=0.16, width=5.15, height=3.45,
                                      stroke_color=CHR_RIM, stroke_width=2.5,
                                      fill_color=SLIDE_FILL, fill_opacity=0.95).move_to([3.15, 0.05, 0])
        c_left = make_banded_rod(height=2.15, width=0.34, bands=[True, False, True, False, True]).move_to([2.65, 0.2, 0])
        c_right = make_banded_rod(height=2.15, width=0.34, bands=[False, True, False, True, False]).move_to([4.45, 0.2, 0])
        tip_l = Rectangle(width=0.34, height=0.22, stroke_color=CHR_LIGHT, stroke_width=1.5,
                          fill_color=CHR_DARK, fill_opacity=1.0).move_to([2.65, 1.18, 0])
        tip_r = Rectangle(width=0.34, height=0.22, stroke_color=CHR_LIGHT, stroke_width=1.5,
                          fill_color=CHR_LIGHT, fill_opacity=1.0).move_to([4.45, 1.18, 0])
        self.play(
            FadeOut(gene_panel), FadeOut(g_tile1), FadeOut(g_tile2), FadeOut(g_lbl),
            FadeIn(swap_panel), FadeIn(c_left), FadeIn(c_right), FadeIn(tip_l), FadeIn(tip_r),
            run_time=0.6,
        )
        # Swap the tiny tips
        self.play(
            tip_l.animate(path_arc=-0.6).move_to([4.45, 1.18, 0]),
            tip_r.animate(path_arc=-0.6).move_to([2.65, 1.18, 0]),
            run_time=0.85,
        )

        self.at("translocations")
        tr_lbl = T("translocation", size=26, color=TEXT, weight=BOLD).move_to([3.15, -1.25, 0])
        self.play(FadeIn(tr_lbl), run_time=0.4)

        # 3) FISH traces swap at target, sees nothing elsewhere
        self.at("traces a swap at its target")
        spot_tr = make_fish_spot([4.45, 1.18, 0], radius=0.14, color=FISH_CYAN)
        unseen_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.08, width=0.52, height=0.38, stroke_color=CHR_LIGHT, stroke_width=2.2),
            num_dashes=10,
        ).move_to([2.65, 1.18, 0])
        unseen_lbl = T("not seen", size=22, color=CHR_LIGHT).next_to(unseen_box, LEFT, buff=0.18)
        self.play(FadeIn(spot_tr, scale=1.4), Create(unseen_box), FadeIn(unseen_lbl), run_time=0.75)

        # 4) Chromosome painting nucleus — edges unresolved
        self.at("painting")
        nuc_p = Circle(radius=1.85, stroke_color=CHR_RIM, stroke_width=3.2,
                       fill_color=NUC_FILL, fill_opacity=0.95).move_to([-1.25, -0.15, 0])
        reg_p = Ellipse(width=1.45, height=1.25, stroke_width=0,
                        fill_color=PAINT_PURPLE, fill_opacity=0.78).move_to([-1.85, 0.25, 0])
        reg_b = Ellipse(width=1.45, height=1.25, stroke_width=0,
                        fill_color=PAINT_BLUE, fill_opacity=0.78).move_to([-0.68, 0.15, 0])
        reg_m = Ellipse(width=1.55, height=1.15, stroke_width=0,
                        fill_color=PAINT_MAGENTA, fill_opacity=0.78).move_to([-1.25, -0.82, 0])
        paint_grp = VGroup(nuc_p, reg_p, reg_b, reg_m)
        self.play(
            FadeOut(spread), FadeOut(zoom_ring),
            FadeOut(swap_panel), FadeOut(c_left), FadeOut(c_right), FadeOut(tip_l), FadeOut(tip_r),
            FadeOut(tr_lbl), FadeOut(spot_tr), FadeOut(unseen_box), FadeOut(unseen_lbl),
            FadeIn(paint_grp),
            run_time=0.75,
        )

        self.at("edges mix")
        # Zoom inset at the purple/blue border showing fuzzy unresolved overlap
        border_ring = Circle(radius=0.35, color=GOLD, stroke_width=3.2).move_to([-1.26, 0.20, 0])
        inset_bg = Circle(radius=1.15, stroke_color=GOLD, stroke_width=3.0,
                          fill_color=NUC_FILL, fill_opacity=0.98).move_to([3.15, -0.05, 0])
        fuzz_p = VGroup(*[
            Circle(radius=r, stroke_width=0, fill_color=PAINT_PURPLE, fill_opacity=op).move_to([2.80, -0.05, 0])
            for r, op in ((0.82, 0.22), (0.64, 0.34), (0.46, 0.50))
        ])
        fuzz_b = VGroup(*[
            Circle(radius=r, stroke_width=0, fill_color=PAINT_BLUE, fill_opacity=op).move_to([3.50, -0.05, 0])
            for r, op in ((0.82, 0.22), (0.64, 0.34), (0.46, 0.50))
        ])
        edge_lbl = T("Edges unresolved", size=26, color=TEXT, weight=BOLD).move_to([3.15, -1.58, 0])
        self.play(
            Create(border_ring),
            FadeIn(inset_bg), FadeIn(fuzz_p), FadeIn(fuzz_b),
            FadeIn(edge_lbl),
            run_time=0.8,
        )

        self.finish()


# ==============================================================================
# SCENE 12: GRADUATE — WHAT IT ENABLED (3 gray schematic icons)
# ==============================================================================
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Icon 1: Down syndrome — 3 matching GRAY chromosomes
        self.at("down syndrome")
        tri = VGroup(*[
            make_sister_chr(height=1.25, width=0.13, bands=[True, False, True, False])
            for _ in range(3)
        ]).arrange(RIGHT, buff=0.22).move_to([-3.85, -0.05, 0])
        lbl1 = T("Down syndrome", size=24, color=TEXT, weight=BOLD).next_to(tri, DOWN, buff=0.35)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in tri], lag_ratio=0.15),
                  FadeIn(lbl1), run_time=0.85)

        # Icon 2: Leukemia chromosome swap — two GRAY chromosomes exchanging tips visibly
        self.at("leukemia")
        l_ch = make_banded_rod(height=1.50, width=0.24, bands=[True, False, True, False, True]).move_to([-0.48, 0.14, 0])
        r_ch = make_banded_rod(height=1.50, width=0.24, bands=[False, True, False, True, False]).move_to([0.48, 0.14, 0])
        tip_h = 0.30
        tip_y = 0.14 - 1.50 / 2 + tip_h / 2
        t_l = Rectangle(width=0.24, height=tip_h, stroke_color=TEXT, stroke_width=2.0,
                        fill_color=CHR_DARK, fill_opacity=1.0).move_to([-0.48, tip_y, 0]).set_z_index(5)
        t_r = Rectangle(width=0.24, height=tip_h, stroke_color=TEXT, stroke_width=2.0,
                        fill_color=CHR_LIGHT, fill_opacity=1.0).move_to([0.48, tip_y, 0]).set_z_index(5)
        swap_arr = DoubleArrow([-0.30, tip_y, 0], [0.30, tip_y, 0], color=TEXT, stroke_width=2.2,
                               buff=0.04, tip_length=0.11).set_z_index(4)
        lbl2 = T("Leukemia\nchromosome swap", size=24, color=TEXT, weight=BOLD).move_to([0.0, -1.16, 0])
        self.play(FadeIn(l_ch), FadeIn(r_ch), FadeIn(t_l), FadeIn(t_r), FadeIn(lbl2), run_time=0.5)
        self.play(
            t_l.animate(path_arc=0.7).move_to([0.48, tip_y, 0]),
            t_r.animate(path_arc=0.7).move_to([-0.48, tip_y, 0]),
            Create(swap_arr),
            run_time=0.7,
        )

        # Icon 3: Stem-cell clone — one cell with marker chr dividing into 2 daughters keeping it
        self.at("stem cell clones")
        parent = VGroup(
            Circle(radius=0.45, stroke_color=CHR_LIGHT, stroke_width=2.2, fill_color=NUC_FILL, fill_opacity=0.9),
            Polygon([-0.14, 0.12, 0], [0.06, 0.22, 0], [0.16, -0.10, 0], [-0.04, -0.20, 0],
                    color=CHR_GRAY, fill_opacity=0.95, stroke_width=1.5),
        ).move_to([3.85, 0.65, 0])
        d1 = parent.copy().scale(0.85).move_to([3.20, -0.35, 0])
        d2 = parent.copy().scale(0.85).move_to([4.50, -0.35, 0])
        lbl3 = T("Stem-cell clone", size=24, color=TEXT, weight=BOLD).move_to([3.85, -1.03, 0])
        self.play(FadeIn(parent), run_time=0.35)
        self.play(
            TransformFromCopy(parent, d1),
            TransformFromCopy(parent, d2),
            FadeIn(lbl3),
            run_time=0.65,
        )

        self.finish()


# ==============================================================================
# SCENE 13: CLOSE (HopLadder at left + two separate schematic panels at right)
# ==============================================================================
class S13Close(SpokenScene):
    def construct(self):
        # Full HopLadder at frame left, sized so 4 rungs + titles fit cleanly at >= 22 pt
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.85, y_bottom=-2.45, spacing=1.32,
                        text_w=6.25, hex_h=0.68, level_size=22, title_size=24, note_size=22)

        # Two separate schematic panels at frame right (never one cell turning into both)
        box_top = RoundedRectangle(corner_radius=0.16, width=4.4, height=2.35,
                                   stroke_color=CHR_LIGHT, stroke_width=2.5,
                                   fill_color=SLIDE_FILL, fill_opacity=0.92).move_to([4.05, 1.15, 0])
        sp, _, _ = make_compact_spread(center=[4.05, 1.15, 0], box_w=3.8, box_h=1.85, seed=61)
        box_bot = RoundedRectangle(corner_radius=0.16, width=4.4, height=2.35,
                                   stroke_color=FISH_CYAN, stroke_width=2.5,
                                   fill_color=SLIDE_FILL, fill_opacity=0.92).move_to([4.05, -1.55, 0])
        nuc = make_nucleus(center=[4.05, -1.55, 0], radius=0.92, n_threads=8, seed=67)
        s1 = make_fish_spot([3.70, -1.38, 0], radius=0.10, color=FISH_CYAN)
        s2 = make_fish_spot([4.40, -1.72, 0], radius=0.10, color=FISH_CYAN)
        tag = scope_tag("schematic")

        # Start from mini badge morphing into full HopLadder
        mini = level_badge(3)
        self.add(mini, box_top, sp, box_bot, nuc, s1, s2, tag)
        self.play(ReplacementTransform(mini, lad), run_time=0.55)

        self.at("karaotyping")
        self.play(FadeIn(lad.fill(0, "Sort pairs and bookmark one stretch")), run_time=0.45)

        self.at("fish")
        self.play(FadeIn(lad.fill(1, "Stain bands; light matches with probes")), run_time=0.45)

        self.at("a")
        self.play(FadeIn(lad.fill(2, "Count copies of marked DNA")), run_time=0.45)

        self.at("nucleus")
        self.play(FadeIn(lad.fill(3, "Controls flag unreliable counts")), run_time=0.45)

        self.finish()


# ==============================================================================
# SCENE 14: END CARD
# ==============================================================================
class S14End(EndCard):
    LINE = "Karyotyping and FISH turn a crowded nucleus\ninto countable chromosomes and traceable pieces."
