# ==============================================================================
# GWAS, From Genome Scan to Controls — scenes.py
#
# COLOUR MAP (one colour per concept for the entire film):
#   TEAL      (#2DD4BF) = the "with trait" sample group (tubes, books, tallies, bars)
#   BLUE_GRP  (#5B9BFF) = the "without trait" sample group (tubes, books, tallies, bars)
#   SLATE     (#94A3B8) = neutral DNA tiles, chromosome strips, unclassified score dots
#   GREEN_CUT (#63D471) = significance cutoff line (both 1 in 20 and 1 in 20,000,000)
#   CORAL     (#FF6B6B) = false alarms, used ONLY in the "Suppose no real links" scan
#   AMBER     (#FFB020) = the one currently selected spot / "?" marker
#   PURPLE    (#B78BFA) = shared surroundings (confounder subset)
#   TEXT      (#E8EAF0) = high-contrast labels, edited/control neutral comparison bars
#   GOLD      (#D4A843) = level badge active rung, Hex feet/bonds, level name only
#
# CARRIED WORLD:
#   Two sample groups (TEAL with-trait tubes, BLUE_GRP without-trait tubes) above
#   a DNA strip that becomes the genome books, zooms to paired chromosomes, and
#   unfolds into a computed Manhattan score plot (y = -log10 p, 6 chromosomes)
#   carried from s04 through s13.
#
# SCENE-BY-SCENE MOTION PLAN (what changes & what it is computed from):
#   s00_g7_hook       DNA tiles flip letters; AMBER '?' marker scans along the strip.
#   s01_title         Standard TitleCard (silent, 2.0 s).
#   s02_g7_analogy    Tubes morph into DNA book stacks; one pair opens; AMBER marker
#                     steps across while counter runs 0 -> 1,000,000; 6/10 vs 3/10 column.
#   s03_hs_alleles    Badge hops Grade 7->High school; A/A, A/G, G/G chromosome pairs
#                     send both tiles into TEAL/BLUE_GRP tallies, which grow to share bars.
#   s04_hs_score      Bars diverge from 0.45 expectation; live chi2 -log10(p) meter rises
#                     and drops a dot that unfolds into the computed 140-dot GWAS scan.
#   s05_hs_uses       Compact dot plot sits above; DNA vial, grain stalk, calipers pop in.
#   s06_col_readout   Badge hops High school->College; dot drops score readout lines;
#                     GREEN_CUT 1-in-20 line draws across; illustrative dot rings.
#   s07_col_predict   Dots re-scatter to computed Uniform(0,1) null -log10(p) field;
#                     question card asks 1,000,000 x 1/20 = ? false alarms.
#   s08_pause         PredictPause holds null plot & question while 4.5 s ring empties.
#   s09_col_threshold Dots above 1/20 turn CORAL (50,000); GREEN_CUT line rises 1.30->7.30
#                     (1/20,000,000); trait scan returns; tubes multiply & weak dot rises.
#   s10_grad_tags     Badge hops College->Graduate; peak expands to 2 linked allele blocks
#                     under 'region ?'; clears to edited vs control bars (3 lines, then 1).
#   s11_grad_confound Ancestry stripes split tubes & raise mimic dots; tubes regroup &
#                     scores update; PURPLE marks shared surroundings; 1 tube steps out.
#   s12_grad_enabled  Dots tick into live polygenic score dial; scissors; pathway graph.
#   s13_close         Corner badge grows into full HopLadder beside trait scan; 4 rungs
#                     fill on exact narration cues.
#   s14_end           Standard EndCard (silent, 3.5 s).
# ==============================================================================

from math import erfc, sqrt
import numpy as np
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------------------
# Film colour map (clearly distinct hues across all concepts)
# ------------------------------------------------------------------------------
TEAL = "#2DD4BF"      # with-trait group
BLUE_GRP = "#5B9BFF"  # without-trait group
SLATE = "#94A3B8"     # neutral DNA / unclassified dots
GREEN_CUT = "#63D471" # cutoff line
CORAL = "#FF6B6B"     # false alarms (null scan only)
AMBER = "#FFB020"     # selected spot / '?' marker
PURPLE = "#B78BFA"    # shared surroundings

# ------------------------------------------------------------------------------
# Level badge helper (exact zone: x -6.3..-3.6, y 1.7..3.5; never on hook/title/pause/end)
# ------------------------------------------------------------------------------
LEVELS = ["Grade 7", "High school", "College", "Graduate"]


def level_badge(level_index):
    """Mini hop ladder inside x [-6.3, -3.6], y [1.7, 3.5] with level name in GOLD 32 bold."""
    lx = -6.02
    half = 0.20
    y0 = 1.98
    sp = 0.36
    top_y = y0 + 3 * sp
    rails = VGroup(
        Line([lx - half, y0 - 0.14, 0], [lx - half, top_y + 0.34, 0], color=TEXT, stroke_width=3.5),
        Line([lx + half, y0 - 0.14, 0], [lx + half, top_y + 0.34, 0], color=TEXT, stroke_width=3.5),
    )
    rungs = VGroup(*[
        Line([lx - half, y0 + i * sp, 0], [lx + half, y0 + i * sp, 0], color=TEXT, stroke_width=4.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([lx - half * 0.85, y0 + level_index * sp, 0],
                [lx + half * 0.85, y0 + level_index * sp, 0], color=GOLD, stroke_width=4.8)
    gold.layout_ok = True
    hx = hex_mascot(0.32)
    hx.layout_ok = True
    hx.move_to([lx, y0 + level_index * sp + hx.height / 2 + 0.03, 0])
    lbl = T(LEVELS[level_index], size=32, color=GOLD, weight=BOLD)
    lbl.move_to([lx + half + 0.20, y0 + 1.5 * sp + 0.02, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold, hx, lbl)
    g.rails, g.rungs, g.gold, g.hex, g.lbl = rails, rungs, gold, hx, lbl
    g.lx, g.half, g.y0, g.sp = lx, half, y0, sp
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_index, run_time=0.6):
    """Hop Hex up one rung, move the gold bar, swap the level name."""
    target_y = badge.y0 + new_index * badge.sp
    hx_target = np.array([badge.lx, target_y + badge.hex.height / 2 + 0.03, 0])
    new_lbl = T(LEVELS[new_index], size=32, color=GOLD, weight=BOLD)
    new_lbl.move_to([badge.lx + badge.half + 0.20, badge.y0 + 1.5 * badge.sp + 0.02, 0], aligned_edge=LEFT)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(hx_target),
        badge.gold.animate.move_to([badge.lx, target_y, 0]),
        swap(badge.lbl, new_lbl, run_time=run_time),
        run_time=run_time,
    )
    badge.lbl = new_lbl
    badge.level_index = new_index
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)


# ------------------------------------------------------------------------------
# Shared visual & math helpers (fixed integer seeds)
# ------------------------------------------------------------------------------
def make_tube(color, h=0.72, w=0.26, fill_frac=0.70, pattern=None):
    """Schematic sample tube with colored liquid; optional colorless ancestry stripe pattern."""
    body = RoundedRectangle(corner_radius=0.09, width=w, height=h, stroke_color=TEXT, stroke_width=2.0,
                            fill_opacity=0.12, fill_color=BG)
    liq_h = max(0.08, (h - 0.14) * fill_frac)
    liq = RoundedRectangle(corner_radius=0.06, width=w - 0.05, height=liq_h, stroke_width=0,
                           fill_color=color, fill_opacity=0.95)
    liq.align_to(body.get_bottom() + UP * 0.04, DOWN).set_x(body.get_x())
    cap = Rectangle(width=w + 0.06, height=0.09, stroke_width=0, fill_color=TEXT, fill_opacity=0.90)
    cap.next_to(body, UP, buff=0.0)
    g = VGroup(body, liq, cap)
    g.body, g.liq, g.cap = body, liq, cap
    if pattern == "diag":
        marks = VGroup(*[
            Line(body.get_left() + RIGHT * 0.02 + UP * dy, body.get_right() + LEFT * 0.02 + UP * (dy + 0.11),
                 color=TEXT, stroke_width=1.8, stroke_opacity=0.90)
            for dy in np.linspace(-h * 0.30, h * 0.16, 4)
        ])
        marks.layout_ok = True
        g.add(marks)
        g.marks = marks
    elif pattern == "dots":
        marks = VGroup(*[
            Dot(body.get_center() + RIGHT * dx + UP * dy, radius=0.026, color=TEXT)
            for dy in np.linspace(-h * 0.28, h * 0.18, 4)
            for dx in (-0.05, 0.05)
        ])
        marks.layout_ok = True
        g.add(marks)
        g.marks = marks
    return g


def make_tube_row(n, color, h=0.68, w=0.25, buff=0.12, patterns=None):
    return VGroup(*[
        make_tube(color, h=h, w=w, pattern=(patterns[i] if patterns else None))
        for i in range(n)
    ]).arrange(RIGHT, buff=buff)


def make_dna_tile(letter, w=0.60, h=0.66, stroke=SLATE, fill=BG, text_color=TEXT, size=26):
    r = RoundedRectangle(corner_radius=0.08, width=w, height=h, stroke_color=stroke, stroke_width=2.6,
                         fill_color=fill, fill_opacity=0.92 if fill != BG else 0.85)
    t = M(letter, size=size, color=text_color)
    t.move_to(r)
    g = VGroup(r, t)
    g.box, g.letter = r, t
    return g


def chi2_neg_log10_p(a_case, n_case, a_ctrl, n_ctrl):
    """Exact 2x2 Pearson chi-square -log10(p) (1 df) for allele counts."""
    b_case = n_case - a_case
    b_ctrl = n_ctrl - a_ctrl
    n = n_case + n_ctrl
    a_tot = a_case + a_ctrl
    b_tot = b_case + b_ctrl
    if a_tot == 0 or b_tot == 0 or n_case == 0 or n_ctrl == 0:
        return 0.0
    ea1 = n_case * a_tot / n
    eb1 = n_case * b_tot / n
    ea2 = n_ctrl * a_tot / n
    eb2 = n_ctrl * b_tot / n
    chi2 = ((a_case - ea1) ** 2 / ea1 + (b_case - eb1) ** 2 / eb1 +
            (a_ctrl - ea2) ** 2 / ea2 + (b_ctrl - eb2) ** 2 / eb2)
    p = max(erfc(sqrt(chi2 / 2.0)), 1e-12)
    v = -float(np.log10(p))
    return 0.0 if abs(v) < 0.01 else v


def _trait_scan_data():
    """Fixed computed trait scan (140 spots across 6 chromosomes, y = -log10 p)."""
    rng = np.random.default_rng(7)
    n = 140
    xs = np.linspace(0.08, 5.92, n)
    u = rng.uniform(0.002, 0.99, size=n)
    ys = np.clip(-np.log10(u) * 1.15, 0.15, 3.8)
    peak_idx = int(np.argmin(np.abs(xs - 2.55)))
    for d, val in {0: 8.15, -1: 6.9, 1: 7.45, -2: 5.5, 2: 5.8, -3: 4.3, 3: 4.1}.items():
        if 0 <= peak_idx + d < n:
            ys[peak_idx + d] = val
    weak_idx = int(np.argmin(np.abs(xs - 4.65)))
    ys[weak_idx] = 6.10
    if weak_idx - 1 >= 0:
        ys[weak_idx - 1] = 4.35
    if weak_idx + 1 < n:
        ys[weak_idx + 1] = 4.05
    mimic_idxs = [int(np.argmin(np.abs(xs - 1.35))), int(np.argmin(np.abs(xs - 3.72))), int(np.argmin(np.abs(xs - 5.38)))]
    return xs, ys, peak_idx, weak_idx, mimic_idxs


def _null_scan_data():
    """Computed no-link scan: 180 draws from Uniform(0,1) p-values -> -log10(p).
    ~1 in 20 cross 1.30 (-log10 0.05); none cross 7.30 (-log10 5e-8)."""
    rng = np.random.default_rng(17)
    n = 180
    xs = np.linspace(0.06, 5.94, n)
    u = rng.uniform(2e-4, 0.99, size=n)
    ys = -np.log10(u)
    return xs, ys


CUT_LOW = float(-np.log10(0.05))        # 1.3010
CUT_STRICT = float(-np.log10(5e-8))     # 7.3010


def make_gwas_plot(box=(-5.4, 5.8, -2.25, 1.15), xlabel="Chromosome position", ylabel="Score (-log₁₀ p)",
                   tick_size=22, label_size=24):
    """Manhattan-style Plot axes with 6 alternating chromosome bands."""
    P = Plot(box=box, xr=(0, 6), yr=(0, 9.2),
             xticks=[(0.5, "1"), (1.5, "2"), (2.5, "3"), (3.5, "4"), (4.5, "5"), (5.5, "6")],
             yticks=[(0, "0"), (2, "2"), (4, "4"), (6, "6"), (8, "8")],
             xlabel=xlabel, ylabel=ylabel, color=SLATE, size=tick_size, label_size=label_size, stroke=2.8)
    bands = VGroup()
    for c in range(6):
        if c % 2 == 1:
            p0 = P.pt(c, 0)
            p1 = P.pt(c + 1, 9.2)
            r = Rectangle(width=p1[0] - p0[0], height=p1[1] - p0[1], stroke_width=0,
                          fill_color=SLATE, fill_opacity=0.11)
            r.move_to([(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, 0])
            r.layout_ok = True
            bands.add(r)
    P.bands = bands
    P.add_to_back(bands)
    return P


def plot_dots(P, xs, ys, color=SLATE, radius=0.070):
    dots = VGroup(*[
        Dot(P.pt(x, y), radius=radius, color=color, fill_opacity=0.95, stroke_width=0)
        for x, y in zip(xs, ys)
    ])
    dots.layout_ok = True
    return dots


def build_null_field_group(box=(-5.4, 5.8, -2.00, 1.25)):
    """Shared builder for s07_col_predict and s08_pause so pause starts on exact same frame."""
    xs, ys = _null_scan_data()
    P = make_gwas_plot(box=box, xlabel="1,000,000 spots", ylabel="Score (-log₁₀ p)")
    dots = plot_dots(P, xs, ys, color=SLATE, radius=0.066)
    line_y = P.pt(0, CUT_LOW)[1]
    cut = DashedLine([box[0], line_y, 0], [box[1], line_y, 0], color=GREEN_CUT, stroke_width=4.0, dash_length=0.14)
    cut_lbl = T("1 in 20 cutoff", size=24, color=GREEN_CUT, weight=BOLD)
    cut_lbl.move_to([box[1] - 0.12, line_y + 0.28, 0], aligned_edge=RIGHT)
    banner = T("Suppose no real links", size=30, color=TEXT, weight=BOLD).move_to([0.2, box[3] + 0.55, 0])
    g = VGroup(P, dots, cut, cut_lbl, banner)
    g.P, g.dots, g.cut, g.cut_lbl, g.banner = P, dots, cut, cut_lbl, banner
    return g


# ------------------------------------------------------------------------------
# SCENES
# ------------------------------------------------------------------------------
class S00G7Hook(SpokenScene):
    def construct(self):
        # Upper zone: two neat rows of large sample tubes (no level badge on hook)
        teal_tubes = make_tube_row(6, TEAL, h=1.45, w=0.46, buff=0.20).move_to([-3.15, 1.15, 0])
        blue_tubes = make_tube_row(6, BLUE_GRP, h=1.45, w=0.46, buff=0.20).move_to([3.15, 1.15, 0])
        t_lbl = T("with trait", size=32, color=TEAL, weight=BOLD).next_to(teal_tubes, UP, buff=0.24)
        b_lbl = T("without trait", size=32, color=BLUE_GRP, weight=BOLD).next_to(blue_tubes, UP, buff=0.24)
        divider = DashedLine([0, 0.25, 0], [0, 2.55, 0], color=SLATE, stroke_width=2.5, dash_length=0.14)

        # Lower zone: wide horizontal SLATE strip of DNA letter tiles
        seq = list("ATCGACGTATGCTAGCATCG")
        tiles = VGroup(*[make_dna_tile(ch, w=0.58, h=0.88, stroke=SLATE, size=28) for ch in seq])
        tiles.arrange(RIGHT, buff=0.05).move_to([0, -1.25, 0])
        strip_bg = RoundedRectangle(corner_radius=0.14, width=tiles.width + 0.28, height=tiles.height + 0.30,
                                    stroke_color=SLATE, stroke_width=2.5, fill_color=SLATE, fill_opacity=0.12)
        strip_bg.move_to(tiles)
        strip_bg.layout_ok = True
        stag = scope_tag("schematic")

        self.add(strip_bg, tiles, stag)
        self.play(
            LaggedStart(*[FadeIn(t, shift=DOWN * 0.18) for t in teal_tubes], lag_ratio=0.08),
            LaggedStart(*[FadeIn(t, shift=DOWN * 0.18) for t in blue_tubes], lag_ratio=0.08),
            FadeIn(t_lbl), FadeIn(b_lbl), Create(divider),
            run_time=1.4,
        )

        # On 'DNA differences': flip letters sequentially across the strip
        self.at("dna differences")
        flips = [(2, "G"), (7, "T"), (11, "A"), (16, "G")]
        for idx, new_ch in flips:
            old_t = tiles[idx]
            new_l = M(new_ch, size=28, color=AMBER).move_to(old_t.box)
            self.play(old_t.box.animate.set_stroke(AMBER, 3.5), Transform(old_t.letter, new_l), run_time=0.42)
        self.play(*[tiles[i].box.animate.set_stroke(SLATE, 2.6) for i, _ in flips],
                  *[tiles[i].letter.animate.set_color(TEXT) for i, _ in flips],
                  run_time=0.8)

        # On 'which dna spots': AMBER '?' marker glides smoothly along the strip
        self.at("which dna spots")
        q_ring = RoundedRectangle(corner_radius=0.10, width=0.70, height=1.02, stroke_color=AMBER, stroke_width=4.2, fill_opacity=0)
        q_mark = T("?", size=44, color=AMBER, weight=BOLD)
        q_grp = VGroup(q_ring, q_mark)
        q_ring.move_to(tiles[1])
        q_mark.next_to(q_ring, UP, buff=0.12)
        self.play(FadeIn(q_grp, shift=DOWN * 0.1), run_time=0.35)
        for target_idx in (6, 13, 18):
            dx = tiles[target_idx].get_x() - q_ring.get_x()
            self.play(q_grp.animate.shift(RIGHT * dx), run_time=0.68, rate_func=smooth)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "GWAS, From Genome Scan to Controls"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = scope_tag("schematic")

        teal_tubes = make_tube_row(5, TEAL, h=1.05, w=0.34, buff=0.16).move_to([-2.4, 0.35, 0])
        blue_tubes = make_tube_row(5, BLUE_GRP, h=1.05, w=0.34, buff=0.16).move_to([2.4, 0.35, 0])
        t_lbl = T("with trait", size=30, color=TEAL, weight=BOLD).move_to([-2.4, 2.15, 0])
        b_lbl = T("without trait", size=30, color=BLUE_GRP, weight=BOLD).move_to([2.4, 2.15, 0])
        self.add(badge, teal_tubes, blue_tubes, t_lbl, b_lbl, stag)

        def make_book_stack(color, n=10, x=0):
            return VGroup(*[
                RoundedRectangle(corner_radius=0.05, width=2.45, height=0.28, stroke_color=TEXT, stroke_width=1.4,
                                 fill_color=color, fill_opacity=0.92 - 0.03 * (i % 3))
                for i in range(n)
            ]).arrange(UP, buff=0.05).move_to([x, 0.25, 0])

        t_stack = make_book_stack(TEAL, n=10, x=-2.4)
        b_stack = make_book_stack(BLUE_GRP, n=10, x=2.4)

        self.at("genome wide")
        gwas_lbl = T("GWAS = genome-wide association study", size=30, color=TEXT, weight=BOLD).move_to([0.9, 2.85, 0])
        self.play(
            ReplacementTransform(teal_tubes, t_stack),
            ReplacementTransform(blue_tubes, b_stack),
            FadeIn(gwas_lbl, shift=DOWN * 0.12),
            run_time=1.8,
        )
        # Keep the stacks actively morphing/highlighting as 'thousands of DNA books' plays
        self.at("thousands of dna")
        self.play(
            LaggedStart(*[b.animate.shift(LEFT * 0.08) for b in t_stack], lag_ratio=0.05),
            LaggedStart(*[b.animate.shift(RIGHT * 0.08) for b in b_stack], lag_ratio=0.05),
            rate_func=there_and_back, run_time=1.6,
        )

        # On 'each book': open one book from each stack to lines of A, T, C, G
        self.at("each book")
        open_row_t = VGroup(*[make_dna_tile(ch, w=0.52, h=0.56, stroke=TEAL, size=24) for ch in "ATGCA"])
        open_row_t.arrange(RIGHT, buff=0.07).move_to([-2.4, -2.05, 0])
        open_row_b = VGroup(*[make_dna_tile(ch, w=0.52, h=0.56, stroke=BLUE_GRP, size=24) for ch in "ATACA"])
        open_row_b.arrange(RIGHT, buff=0.07).move_to([2.4, -2.05, 0])
        g_tag_t = T("genome", size=26, color=TEAL, weight=BOLD).next_to(open_row_t, DOWN, buff=0.14)
        g_tag_b = T("genome", size=26, color=BLUE_GRP, weight=BOLD).next_to(open_row_b, DOWN, buff=0.14)
        self.play(
            FadeIn(open_row_t, shift=DOWN * 0.25), FadeIn(open_row_b, shift=DOWN * 0.25),
            FadeIn(g_tag_t), FadeIn(g_tag_b),
            run_time=1.4,
        )

        # On 'imagine checking': align pages in center, step AMBER marker & tick counter to 1,000,000
        self.at("imagine checking")
        seq_t = "ATGCATGCA"
        seq_b = "ATACATACA"
        cols_t = VGroup(*[make_dna_tile(ch, w=0.66, h=0.76, stroke=TEAL, size=26) for ch in seq_t]).arrange(RIGHT, buff=0.09).move_to([0.75, 0.72, 0])
        cols_b = VGroup(*[make_dna_tile(ch, w=0.66, h=0.76, stroke=BLUE_GRP, size=26) for ch in seq_b]).arrange(RIGHT, buff=0.09).move_to([0.75, -0.32, 0])
        lbl_t2 = T("with trait", size=28, color=TEAL, weight=BOLD).next_to(cols_t, LEFT, buff=0.28)
        lbl_b2 = T("without trait", size=28, color=BLUE_GRP, weight=BOLD).next_to(cols_b, LEFT, buff=0.28)
        n_spots = ValueTracker(0)
        cnt = counter("{:,.0f} spots", n_spots, at=[0.75, -1.65, 0], size=38, color=AMBER)

        self.play(
            FadeOut(g_tag_t), FadeOut(g_tag_b), FadeOut(t_stack), FadeOut(b_stack),
            FadeOut(t_lbl), FadeOut(b_lbl),
            ReplacementTransform(open_row_t, cols_t),
            ReplacementTransform(open_row_b, cols_b),
            FadeIn(lbl_t2), FadeIn(lbl_b2), FadeIn(cnt),
            run_time=0.75,
        )
        scan_box = RoundedRectangle(corner_radius=0.10, width=0.80, height=2.04, stroke_color=AMBER, stroke_width=4.2, fill_opacity=0)
        scan_box.move_to([cols_t[0].get_x(), 0.20, 0])
        self.add(scan_box)
        self.play(
            scan_box.animate.move_to([cols_t[-1].get_x(), 0.20, 0]),
            n_spots.animate.set_value(1_000_000),
            run_time=2.2, rate_func=linear,
        )
        self.play(FadeOut(scan_box), run_time=0.25)

        # On 'letters more common': show 10-book mini column mix (6 A / 4 G vs 3 A / 7 G)
        self.at("letters more common")
        mix_t_letters = ["A"] * 6 + ["G"] * 4
        mix_b_letters = ["A"] * 3 + ["G"] * 7
        mix_t = VGroup(*[
            make_dna_tile(ch, w=0.46, h=0.62, stroke=AMBER if ch == "A" else SLATE,
                          text_color=AMBER if ch == "A" else TEXT, size=24)
            for ch in mix_t_letters
        ]).arrange(RIGHT, buff=0.06).move_to([0.95, 0.72, 0])
        mix_b = VGroup(*[
            make_dna_tile(ch, w=0.46, h=0.62, stroke=AMBER if ch == "A" else SLATE,
                          text_color=AMBER if ch == "A" else TEXT, size=24)
            for ch in mix_b_letters
        ]).arrange(RIGHT, buff=0.06).move_to([0.95, -0.32, 0])
        cnt_t = T("6 A in 10", size=26, color=TEAL, weight=BOLD).next_to(mix_t, RIGHT, buff=0.24)
        cnt_b = T("3 A in 10", size=26, color=BLUE_GRP, weight=BOLD).next_to(mix_b, RIGHT, buff=0.24)
        frame = RoundedRectangle(corner_radius=0.14, width=mix_t.width + 0.28, height=2.04,
                                 stroke_color=AMBER, stroke_width=3.8, fill_opacity=0).move_to([0.95, 0.20, 0])
        self.play(
            FadeOut(cols_t), FadeOut(cols_b),
            LaggedStart(*[FadeIn(t, scale=0.8) for t in mix_t], lag_ratio=0.06),
            LaggedStart(*[FadeIn(t, scale=0.8) for t in mix_b], lag_ratio=0.06),
            Create(frame), FadeIn(cnt_t), FadeIn(cnt_b),
            lbl_t2.animate.next_to(mix_t, LEFT, buff=0.28),
            lbl_b2.animate.next_to(mix_b, LEFT, buff=0.28),
            run_time=1.3,
        )
        self.finish()


class S03HsAlleles(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        # Two parallel SLATE chromosome strips marked at same AMBER spot
        chr_top = RoundedRectangle(corner_radius=0.12, width=8.6, height=0.46, stroke_color=SLATE,
                                   stroke_width=2.8, fill_color=SLATE, fill_opacity=0.28).move_to([0.7, 1.65, 0])
        chr_bot = RoundedRectangle(corner_radius=0.12, width=8.6, height=0.46, stroke_color=SLATE,
                                   stroke_width=2.8, fill_color=SLATE, fill_opacity=0.28).move_to([0.7, 0.85, 0])
        spot_band = RoundedRectangle(corner_radius=0.08, width=1.10, height=1.58, stroke_color=AMBER,
                                     stroke_width=3.8, fill_color=AMBER, fill_opacity=0.10).move_to([0.7, 1.25, 0])
        spot_lbl = T("same spot", size=26, color=AMBER, weight=BOLD).next_to(spot_band, UP, buff=0.12)
        self.add(chr_top, chr_bot, spot_band)

        self.at("high school level")
        hop_badge(self, badge, 1, run_time=0.6)

        self.at("paired chromosomes")
        self.play(FadeIn(spot_lbl), run_time=0.6)
        self.play(spot_band.animate.scale(1.06), rate_func=there_and_back, run_time=0.8)

        # Three sample pairs well below spot_band (top at ~ -0.05 < spot_band bottom 0.46!)
        pair_specs = [
            ("A", "A", -2.35, TEAL),
            ("A", "G", 0.70, TEAL),
            ("G", "G", 3.75, BLUE_GRP),
        ]
        pairs = VGroup()
        for a, b, x, grp_c in pair_specs:
            t1 = make_dna_tile(a, w=0.64, h=0.64, stroke=grp_c, size=28)
            t2 = make_dna_tile(b, w=0.64, h=0.64, stroke=grp_c, size=28)
            p = VGroup(t1, t2).arrange(DOWN, buff=0.14).move_to([x, -0.58, 0])
            pairs.add(p)

        self.at("copies may match")
        self.play(FadeIn(pairs[0], shift=DOWN * 0.16), run_time=0.5)
        self.play(FadeIn(pairs[1], shift=DOWN * 0.16), run_time=0.5)
        self.play(FadeIn(pairs[2], shift=DOWN * 0.16), run_time=0.5)

        self.at("are alleles")
        # Place cleanly ABOVE pairs[1] or BELOW it so it never touches pairs[2]
        alleles_lbl = T("alleles: A, G", size=30, color=AMBER, weight=BOLD).next_to(pairs[1], DOWN, buff=0.22)
        self.play(FadeIn(alleles_lbl, shift=UP * 0.08), run_time=0.55)

        # On 'count every copy': place tally labels BELOW boxes so pairs above stay clear
        self.at("count every copy")
        self.play(FadeOut(alleles_lbl), run_time=0.2)
        t_box = RoundedRectangle(corner_radius=0.14, width=3.8, height=1.35, stroke_color=TEAL, stroke_width=3.0, fill_color=TEAL, fill_opacity=0.14).move_to([-2.0, -2.18, 0])
        b_box = RoundedRectangle(corner_radius=0.14, width=3.8, height=1.35, stroke_color=BLUE_GRP, stroke_width=3.0, fill_color=BLUE_GRP, fill_opacity=0.14).move_to([2.6, -2.18, 0])
        t_tally_lbl = T("with trait: 6 A of 10", size=24, color=TEAL, weight=BOLD).next_to(t_box, DOWN, buff=0.12)
        b_tally_lbl = T("without trait: 3 A of 10", size=24, color=BLUE_GRP, weight=BOLD).next_to(b_box, DOWN, buff=0.12)
        self.play(FadeIn(t_box), FadeIn(b_box), FadeIn(t_tally_lbl), FadeIn(b_tally_lbl), run_time=0.5)

        t_mini = VGroup(*[
            T(ch, size=26, color=AMBER if ch == "A" else TEXT, font=MONO, weight=BOLD)
            for ch in (["A"] * 6 + ["G"] * 4)
        ]).arrange_in_grid(rows=2, cols=5, buff=(0.30, 0.14)).move_to(t_box)
        b_mini = VGroup(*[
            T(ch, size=26, color=AMBER if ch == "A" else TEXT, font=MONO, weight=BOLD)
            for ch in (["A"] * 3 + ["G"] * 7)
        ]).arrange_in_grid(rows=2, cols=5, buff=(0.30, 0.14)).move_to(b_box)

        # Fade pairs out while populating mini letters directly so no large tile boxes overlap
        self.play(
            FadeOut(pairs),
            LaggedStart(*[FadeIn(m, shift=DOWN * 0.2) for m in t_mini], lag_ratio=0.06),
            LaggedStart(*[FadeIn(m, shift=DOWN * 0.2) for m in b_mini], lag_ratio=0.06),
            run_time=1.2,
        )

        # On 'share of A': chromosome strips clear, tallies grow smoothly into share bars
        self.at("share of a")
        base_y = -2.25
        max_h = 3.85
        f_t = ValueTracker(0.05)
        f_b = ValueTracker(0.05)
        bar_t = always_redraw(lambda: Rectangle(
            width=1.85, height=max_h * f_t.get_value(), stroke_color=TEAL, stroke_width=3.2,
            fill_color=TEAL, fill_opacity=0.90).move_to([-2.0, base_y + max_h * f_t.get_value() / 2, 0]))
        bar_b = always_redraw(lambda: Rectangle(
            width=1.85, height=max_h * f_b.get_value(), stroke_color=BLUE_GRP, stroke_width=3.2,
            fill_color=BLUE_GRP, fill_opacity=0.90).move_to([2.6, base_y + max_h * f_b.get_value() / 2, 0]))
        axis_line = Line([-3.7, base_y, 0], [4.3, base_y, 0], color=SLATE, stroke_width=3.0)
        val_t = always_redraw(lambda: M(f"{f_t.get_value():.2f}", size=32, color=TEAL).move_to([-2.0, base_y + max_h * f_t.get_value() + 0.30, 0]))
        val_b = always_redraw(lambda: M(f"{f_b.get_value():.2f}", size=32, color=BLUE_GRP).move_to([2.6, base_y + max_h * f_b.get_value() + 0.30, 0]))
        lbl_t_fin = T("with trait", size=28, color=TEAL, weight=BOLD).next_to([-2.0, base_y, 0], DOWN, buff=0.16)
        lbl_b_fin = T("without trait", size=28, color=BLUE_GRP, weight=BOLD).next_to([2.6, base_y, 0], DOWN, buff=0.16)
        title_s = T("Share of allele A", size=32, color=TEXT, weight=BOLD).move_to([0.3, 2.35, 0])

        self.play(
            FadeOut(chr_top), FadeOut(chr_bot), FadeOut(spot_band), FadeOut(spot_lbl),
            FadeOut(t_tally_lbl), FadeOut(b_tally_lbl),
            FadeOut(t_box), FadeOut(b_box), FadeOut(t_mini), FadeOut(b_mini),
            run_time=0.30,
        )
        self.play(
            Create(axis_line), FadeIn(lbl_t_fin), FadeIn(lbl_b_fin), FadeIn(title_s),
            run_time=0.35,
        )
        self.add(bar_t, bar_b, val_t, val_b)
        self.play(f_t.animate.set_value(0.60), f_b.animate.set_value(0.30), run_time=1.4, rate_func=smooth)
        self.finish()


class S04HsScore(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        base_y = -1.65
        max_h = 3.85
        bar_x_t, bar_x_b, meter_x = -2.35, 0.70, 3.95

        gap = ValueTracker(0.0)   # 0.0 -> 0.15 (TEAL 0.45->0.60, BLUE_GRP 0.45->0.30)
        p_t = lambda: 0.45 + gap.get_value()
        p_b = lambda: 0.45 - gap.get_value()
        score_val = lambda: chi2_neg_log10_p(int(round(p_t() * 50)), 50, int(round(p_b() * 50)), 50)

        def mk_bar(x, frac_fn, color):
            h = max(0.08, max_h * frac_fn())
            return Rectangle(width=1.65, height=h, stroke_color=color, stroke_width=3.0,
                             fill_color=color, fill_opacity=0.92).move_to([x, base_y + h / 2, 0])

        bar_t = always_redraw(lambda: mk_bar(bar_x_t, p_t, TEAL))
        bar_b = always_redraw(lambda: mk_bar(bar_x_b, p_b, BLUE_GRP))
        val_t = always_redraw(lambda: M(f"{p_t():.2f}", size=28, color=TEAL).move_to([bar_x_t, base_y + max_h * max(p_t(), 0.45) + 0.30, 0]))
        val_b = always_redraw(lambda: M(f"{p_b():.2f}", size=28, color=BLUE_GRP).move_to([bar_x_b, base_y + max_h * max(p_b(), 0.45) + 0.30, 0]))

        exp_y = base_y + max_h * 0.45
        exp_t = DashedLine([bar_x_t - 0.98, exp_y, 0], [bar_x_t + 0.98, exp_y, 0], color=SLATE, stroke_width=3.2)
        exp_b = DashedLine([bar_x_b - 0.98, exp_y, 0], [bar_x_b + 0.98, exp_y, 0], color=SLATE, stroke_width=3.2)
        exp_lbl = T("expected (no link)", size=24, color=SLATE, weight=BOLD).next_to(exp_t, LEFT, buff=0.14)

        b_axis = Line([bar_x_t - 1.15, base_y, 0], [bar_x_b + 1.15, base_y, 0], color=SLATE, stroke_width=3.0)
        n_t_lbl = T("with trait\n(50 copies)", size=22, color=TEAL, weight=BOLD).next_to([bar_x_t, base_y, 0], DOWN, buff=0.16)
        n_b_lbl = T("without trait\n(50 copies)", size=22, color=BLUE_GRP, weight=BOLD).next_to([bar_x_b, base_y, 0], DOWN, buff=0.16)
        s04_hdr = T("No-link expectation (n = 25 per group)", size=26, color=TEXT, weight=BOLD).move_to([0.25, 3.05, 0])

        m_track = RoundedRectangle(corner_radius=0.12, width=0.72, height=max_h, stroke_color=SLATE,
                                   stroke_width=2.8, fill_color=SLATE, fill_opacity=0.14)
        m_track.move_to([meter_x, base_y + max_h / 2, 0])
        max_score = 4.0

        def mk_mfill():
            sv = min(max_score, score_val())
            h = max(0.08, max_h * (sv / max_score))
            return RoundedRectangle(corner_radius=0.08, width=0.58, height=h, stroke_width=0,
                                    fill_color=SLATE, fill_opacity=0.95).move_to([meter_x, base_y + h / 2, 0])

        m_fill = always_redraw(mk_mfill)
        m_num = always_redraw(lambda: M(f"{score_val():.1f}", size=32, color=TEXT).move_to([meter_x, base_y + max_h + 0.36, 0]))
        m_lbl = T("score", size=28, color=SLATE, weight=BOLD).next_to([meter_x, base_y, 0], DOWN, buff=0.18)

        self.add(b_axis, bar_t, bar_b, val_t, val_b, exp_t, exp_b, exp_lbl, n_t_lbl, n_b_lbl,
                 m_track, m_fill, m_num, m_lbl, s04_hdr)

        self.at("a score rises")
        self.play(gap.animate.set_value(0.15), run_time=3.2, rate_func=smooth)

        self.at("plotting the score")
        final_score = score_val()
        xs, ys, _, _, _ = _trait_scan_data()
        P = make_gwas_plot(box=(-5.4, 5.8, -2.25, 1.15))
        dots = plot_dots(P, xs, ys, color=SLATE, radius=0.070)
        ex_x = 1.05
        one_dot = Dot(P.pt(ex_x, final_score), radius=0.12, color=SLATE, stroke_color=TEXT, stroke_width=2.2)
        one_dot_lbl = M(f"{final_score:.1f}", size=24, color=TEXT).next_to(one_dot, UP, buff=0.12)

        bar_stage = VGroup(b_axis, bar_t, bar_b, val_t, val_b, exp_t, exp_b, exp_lbl, n_t_lbl, n_b_lbl,
                           m_track, m_fill, m_num, m_lbl, s04_hdr)
        self.play(FadeOut(bar_stage), run_time=0.30)
        self.play(Create(P), FadeIn(one_dot), FadeIn(one_dot_lbl), run_time=0.55)

        sweep_x = ValueTracker(0.0)
        sweep_line = always_redraw(lambda: Line(P.pt(sweep_x.get_value(), 0), P.pt(sweep_x.get_value(), 9.2),
                                                color=TEXT, stroke_width=2.5, stroke_opacity=0.70))
        self.add(sweep_line)
        self.play(
            LaggedStart(*[FadeIn(d, scale=0.6) for d in dots], lag_ratio=0.012),
            sweep_x.animate.set_value(6.0),
            FadeOut(one_dot), FadeOut(one_dot_lbl),
            run_time=3.0, rate_func=linear,
        )
        self.play(FadeOut(sweep_line), run_time=0.25)
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        xs, ys, _, _, _ = _trait_scan_data()
        # Native compact Plot (NOT scaled down) so every tick & label stays >= 22pt!
        P = make_gwas_plot(box=(-3.6, 4.0, -0.45, 1.75), xlabel="Chromosome position", ylabel="Score (-log₁₀ p)",
                           tick_size=22, label_size=22)
        dots = plot_dots(P, xs, ys, color=SLATE, radius=0.056)
        self.add(badge, stag, P, dots)

        # 1. DNA vial + medical chart ('geneticist')
        vial_body = RoundedRectangle(corner_radius=0.08, width=0.38, height=0.82, stroke_color=TEAL, stroke_width=2.8, fill_color=TEAL, fill_opacity=0.30)
        vial_cap = Rectangle(width=0.44, height=0.13, stroke_width=0, fill_color=TEXT).next_to(vial_body, UP, buff=0)
        chart_bg = RoundedRectangle(corner_radius=0.06, width=0.64, height=0.82, stroke_color=TEXT, stroke_width=2.4, fill_color=BG, fill_opacity=0.9)
        chart_lines = VGroup(*[Line(LEFT * 0.20, RIGHT * 0.20, color=SLATE, stroke_width=2.2) for _ in range(3)]).arrange(DOWN, buff=0.13).move_to(chart_bg)
        icon1_pic = VGroup(VGroup(vial_body, vial_cap), VGroup(chart_bg, chart_lines)).arrange(RIGHT, buff=0.16)
        icon1_lbl = T("geneticist", size=24, color=TEXT, weight=BOLD).next_to(icon1_pic, DOWN, buff=0.12)
        icon1 = VGroup(icon1_pic, icon1_lbl).move_to([-4.2, -2.25, 0])

        # 2. Grain stalk + tiny barcode tag ('plant breeder')
        stem = Line([0, -0.40, 0], [0, 0.46, 0], color=GREEN_CUT, stroke_width=3.8)
        grains = VGroup(*[
            Ellipse(width=0.18, height=0.28, stroke_width=0, fill_color=GREEN_CUT, fill_opacity=0.92).rotate(ang).move_to([dx, dy, 0])
            for dx, dy, ang in ((-0.13, 0.20, 0.5), (0.13, 0.20, -0.5), (-0.13, -0.02, 0.5), (0.13, -0.02, -0.5), (0, 0.40, 0))
        ])
        bcode = RoundedRectangle(corner_radius=0.03, width=0.44, height=0.28, stroke_color=TEXT, stroke_width=2.0, fill_color=BG, fill_opacity=0.9)
        b_bars = VGroup(*[Line([0, -0.09, 0], [0, 0.09, 0], color=TEXT, stroke_width=2.2) for _ in range(4)]).arrange(RIGHT, buff=0.05).move_to(bcode)
        icon2_pic = VGroup(VGroup(stem, grains), VGroup(bcode, b_bars)).arrange(RIGHT, buff=0.14)
        icon2_lbl = T("plant breeder", size=24, color=TEXT, weight=BOLD).next_to(icon2_pic, DOWN, buff=0.12)
        icon2 = VGroup(icon2_pic, icon2_lbl).move_to([0.1, -2.25, 0])

        # 3. Field calipers + notebook ('evolutionary biologist')
        cal_bar = Line([-0.32, 0.28, 0], [0.32, 0.28, 0], color=AMBER, stroke_width=3.8)
        jaw1 = Line([-0.22, 0.28, 0], [-0.22, -0.28, 0], color=AMBER, stroke_width=3.8)
        jaw2 = Line([0.16, 0.28, 0], [0.16, -0.28, 0], color=AMBER, stroke_width=3.8)
        nb = RoundedRectangle(corner_radius=0.05, width=0.56, height=0.72, stroke_color=TEXT, stroke_width=2.4, fill_color=BG, fill_opacity=0.9)
        nb_lines = VGroup(*[Line(LEFT * 0.18, RIGHT * 0.18, color=SLATE, stroke_width=2.2) for _ in range(3)]).arrange(DOWN, buff=0.12).move_to(nb)
        icon3_pic = VGroup(VGroup(cal_bar, jaw1, jaw2), VGroup(nb, nb_lines)).arrange(RIGHT, buff=0.16)
        icon3_lbl = T("evolutionary biologist", size=24, color=TEXT, weight=BOLD).next_to(icon3_pic, DOWN, buff=0.12)
        icon3 = VGroup(icon3_pic, icon3_lbl).move_to([4.35, -2.25, 0])

        self.at("geneticists")
        self.play(FadeIn(icon1, shift=UP * 0.18), run_time=0.8)
        self.at("plant breeders")
        self.play(FadeIn(icon2, shift=UP * 0.18), run_time=0.8)
        self.at("evolutionary biologists")
        self.play(FadeIn(icon3, shift=UP * 0.18), run_time=0.8)

        self.wait(0.5)
        self.play(FadeOut(icon1), FadeOut(icon2), FadeOut(icon3), run_time=0.45)
        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        xs, ys, peak_idx, _, _ = _trait_scan_data()
        P = make_gwas_plot(box=(-5.4, 5.8, -2.25, 1.15))
        dots = plot_dots(P, xs, ys, color=SLATE, radius=0.070)
        self.add(badge, stag, P, dots)

        self.at("college level how")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("each dot")
        px, py = xs[peak_idx], ys[peak_idx]
        p_pt = P.pt(px, py)
        p_x0 = P.pt(px, 0)
        p_y0 = P.pt(0, py)
        drop_v = DashedLine(p_pt, p_x0, color=AMBER, stroke_width=2.8, dash_length=0.10)
        drop_h = DashedLine(p_pt, p_y0, color=AMBER, stroke_width=2.8, dash_length=0.10)
        hi_ring = Circle(radius=0.17, stroke_color=AMBER, stroke_width=3.8).move_to(p_pt)
        score_tag = M(f"score = {py:.1f}", size=26, color=AMBER).next_to(hi_ring, RIGHT, buff=0.28)
        self.play(Create(hi_ring), run_time=0.5)
        self.play(Create(drop_v), Create(drop_h), FadeIn(score_tag), run_time=1.4)

        self.at("minus log 10")
        self.play(P.ylabel.animate.set_color(AMBER).scale(1.10, about_edge=DL), run_time=0.45)
        self.wait(0.8)
        self.play(P.ylabel.animate.set_color(SLATE).scale(1 / 1.10, about_edge=DL), run_time=0.55)

        self.at("cutoff")
        ly = P.pt(0, CUT_LOW)[1]
        cut = DashedLine([-5.4, ly, 0], [5.8, ly, 0], color=GREEN_CUT, stroke_width=4.2, dash_length=0.14)
        cut_lbl = T("1 in 20 cutoff", size=24, color=GREEN_CUT, weight=BOLD).move_to([5.65, ly + 0.28, 0], aligned_edge=RIGHT)
        self.play(Create(cut), FadeIn(cut_lbl), run_time=1.8)

        self.at("false alarms")
        fa_idx = int(np.argmin(np.abs(ys - (CUT_LOW + 0.48))))
        fa_ring = Circle(radius=0.18, stroke_color=TEXT, stroke_width=3.5).move_to(P.pt(xs[fa_idx], ys[fa_idx]))
        self.play(FadeOut(hi_ring), FadeOut(drop_v), FadeOut(drop_h), FadeOut(score_tag),
                  Create(fa_ring), run_time=0.6)
        self.play(fa_ring.animate.scale(1.30), rate_func=there_and_back, run_time=0.8)
        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        g = build_null_field_group()
        self.add(badge, stag, g.P, g.cut, g.cut_lbl)

        txs, tys, _, _, _ = _trait_scan_data()
        t_dots = plot_dots(g.P, txs, tys, color=SLATE, radius=0.066)
        self.add(t_dots)

        self.at("now suppose")
        self.play(
            FadeIn(g.banner, shift=DOWN * 0.12),
            ReplacementTransform(t_dots, g.dots),
            run_time=2.2,
        )

        self.at("how many false alarms")
        q = question_card("1,000,000 spots × 1/20 = ? false alarms", y=-3.28, color=GOLD, size=28, max_w=10.2)
        self.play(FadeIn(q.question, shift=UP * 0.10), run_time=0.8)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "1,000,000 spots × 1/20 = ? false alarms"
    CARD = {"y": -3.28, "size": 28, "max_w": 10.0}
    RING_AT = (5.85, -3.10, 0)
    SECONDS = 4.5

    def backdrop(self):
        g = build_null_field_group()
        stag = T("schematic", 24, GREY).move_to([5.95, -2.35, 0])
        return VGroup(g, stag)


class S09ColThreshold(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        xs_null, ys_null = _null_scan_data()
        P = make_gwas_plot(box=(-5.4, 5.8, -2.00, 1.25), xlabel="1,000,000 spots", ylabel="Score (-log₁₀ p)")
        dots = plot_dots(P, xs_null, ys_null, color=SLATE, radius=0.066)
        ly_low = P.pt(0, CUT_LOW)[1]
        cut = DashedLine([-5.4, ly_low, 0], [5.8, ly_low, 0], color=GREEN_CUT, stroke_width=4.2, dash_length=0.14)
        cut_lbl = T("1 in 20 cutoff", size=24, color=GREEN_CUT, weight=BOLD).move_to([5.65, ly_low + 0.28, 0], aligned_edge=RIGHT)
        banner = T("Suppose no real links", size=30, color=TEXT, weight=BOLD).move_to([0.2, 1.80, 0])
        eq_q = T("1,000,000 spots × 1/20 = ? false alarms", size=28, color=GOLD, weight=BOLD).move_to([-0.5, -3.28, 0])
        self.add(badge, stag, P, dots, cut, cut_lbl, banner, eq_q)

        self.at("about")
        eq_50k = T("1,000,000 ÷ 20 ≈ 50,000 false alarms", size=28, color=CORAL, weight=BOLD).move_to([-0.5, -3.28, 0])
        above_anims = [dots[i].animate.set_color(CORAL) for i, y in enumerate(ys_null) if y > CUT_LOW]
        self.play(swap(eq_q, eq_50k, run_time=0.7), *above_anims, run_time=1.4)

        self.at("divide the cutoff")
        eq_strict = T("(1/20) ÷ 1,000,000 = 1/20,000,000", size=28, color=GREEN_CUT, weight=BOLD).move_to([-0.5, -3.28, 0])
        ly_strict = P.pt(0, CUT_STRICT)[1]
        cut_lbl_new = T("1 in 20,000,000 cutoff", size=24, color=GREEN_CUT, weight=BOLD).move_to([-5.25, ly_strict + 0.28, 0], aligned_edge=LEFT)
        illus = T("illustrative", size=22, color=SLATE).move_to([5.65, ly_strict - 0.28, 0], aligned_edge=RIGHT)
        self.play(
            swap(eq_50k, eq_strict, run_time=0.7),
            cut.animate.set_y(ly_strict),
            swap(cut_lbl, cut_lbl_new, run_time=0.7),
            FadeIn(illus),
            run_time=2.6, rate_func=smooth,
        )

        self.at("at most")
        any_fa = T("any false alarm: at most 1 in 20", size=24, color=GREEN_CUT, weight=BOLD).move_to([0.2, ly_strict - 0.30, 0])
        self.play(swap(illus, any_fa, run_time=0.6), run_time=0.6)

        self.at("weak real links")
        txs, tys, _, weak_idx, _ = _trait_scan_data()
        t_dots = plot_dots(P, txs, tys, color=SLATE, radius=0.066)
        weak_dot = t_dots[weak_idx]
        weak_dot.set_color(AMBER).scale(1.45)
        new_xlabel = T("Chromosome position", 24, SLATE).move_to(P.xlabel)
        self.play(
            FadeOut(banner), FadeOut(eq_strict), FadeOut(any_fa),
            swap(P.xlabel, new_xlabel, run_time=0.6),
            ReplacementTransform(dots, t_dots),
            run_time=1.0,
        )
        P.xlabel = new_xlabel

        self.at("huge samples")
        t_row1 = make_tube_row(6, TEAL, h=0.60, w=0.22, buff=0.09).move_to([-1.2, 2.30, 0])
        b_row1 = make_tube_row(6, BLUE_GRP, h=0.60, w=0.22, buff=0.09).move_to([2.4, 2.30, 0])
        t_row2 = make_tube_row(10, TEAL, h=0.60, w=0.22, buff=0.07).move_to([-1.2, 2.30, 0])
        b_row2 = make_tube_row(10, BLUE_GRP, h=0.60, w=0.22, buff=0.07).move_to([2.4, 2.30, 0])
        self.play(FadeIn(t_row1), FadeIn(b_row1), run_time=0.35)
        self.play(
            ReplacementTransform(t_row1, t_row2),
            ReplacementTransform(b_row1, b_row2),
            weak_dot.animate.move_to(P.pt(txs[weak_idx], 8.15)),
            run_time=1.4, rate_func=smooth,
        )
        self.finish()


class S10GradTags(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        txs, tys, peak_idx, _, _ = _trait_scan_data()
        # Start full plot, then swap to native compact plot (no scaling labels < 22pt!)
        P_big = make_gwas_plot(box=(-5.4, 5.8, -2.15, 1.25))
        dots_big = plot_dots(P_big, txs, tys, color=SLATE, radius=0.068)
        dots_big[peak_idx].set_color(AMBER).scale(1.45)
        ly_big = P_big.pt(0, CUT_STRICT)[1]
        cut_big = DashedLine([-5.4, ly_big, 0], [5.8, ly_big, 0], color=GREEN_CUT, stroke_width=4.0, dash_length=0.14)
        cut_lbl_big = T("1 in 20,000,000 cutoff", size=24, color=GREEN_CUT, weight=BOLD).move_to([5.65, ly_big + 0.28, 0], aligned_edge=RIGHT)
        self.add(badge, stag, P_big, dots_big, cut_big, cut_lbl_big)

        self.at("graduate level what")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("nearby alleles")
        P_sm = make_gwas_plot(box=(-2.2, 5.2, 0.12, 2.15), xlabel="Chromosome position", ylabel="Score (-log₁₀ p)",
                              tick_size=22, label_size=22)
        dots_sm = plot_dots(P_sm, txs, tys, color=SLATE, radius=0.052)
        dots_sm[peak_idx].set_color(AMBER).scale(1.45)
        ly_sm = P_sm.pt(0, CUT_STRICT)[1]
        cut_sm = DashedLine([-2.2, ly_sm, 0], [5.2, ly_sm, 0], color=GREEN_CUT, stroke_width=3.6, dash_length=0.12)
        scan_big = VGroup(P_big, dots_big, cut_big, cut_lbl_big)
        scan_sm = VGroup(P_sm, dots_sm, cut_sm)
        self.play(FadeOut(scan_big), run_time=0.30)
        self.play(FadeIn(scan_sm), run_time=0.45)

        b1 = VGroup(*[make_dna_tile(ch, w=0.68, h=0.68, stroke=AMBER if i == 2 else SLATE, size=26) for i, ch in enumerate("ATCGA")]).arrange(RIGHT, buff=0.12)
        b2 = VGroup(*[make_dna_tile(ch, w=0.68, h=0.68, stroke=AMBER if i == 2 else SLATE, size=26) for i, ch in enumerate("GCTAG")]).arrange(RIGHT, buff=0.12)
        blocks = VGroup(b1, b2).arrange(DOWN, buff=0.20).move_to([0.4, -1.70, 0])
        brk = Brace(blocks, DOWN, buff=0.10, color=AMBER)
        reg_lbl = T("region", size=28, color=AMBER, weight=BOLD).next_to(brk, DOWN, buff=0.06)
        self.play(
            LaggedStart(*[FadeIn(t, shift=UP * 0.1) for t in b1], lag_ratio=0.08),
            LaggedStart(*[FadeIn(t, shift=UP * 0.1) for t in b2], lag_ratio=0.08),
            Create(brk), FadeIn(reg_lbl),
            run_time=1.3,
        )

        self.at("not a proven cause")
        q_reg = T("?", size=46, color=AMBER, weight=BOLD).next_to(blocks, RIGHT, buff=0.35)
        self.play(FadeIn(q_reg, scale=0.8), run_time=0.45)

        self.at("edit a candidate")
        self.play(FadeOut(scan_sm), FadeOut(blocks), FadeOut(brk), FadeOut(reg_lbl), FadeOut(q_reg), run_time=0.55)

        def make_bar_pair(x, h_edit, h_ctrl, base_y=-1.55, w=0.82):
            ctrl = Rectangle(width=w, height=h_ctrl, stroke_color=TEXT, stroke_width=3.2, fill_opacity=0.0)
            ctrl.move_to([x - w * 0.80, base_y + h_ctrl / 2, 0])
            edit = Rectangle(width=w, height=h_edit, stroke_color=TEXT, stroke_width=3.2, fill_color=TEXT, fill_opacity=0.92)
            edit.move_to([x + w * 0.80, base_y + h_edit / 2, 0])
            return VGroup(ctrl, edit)

        base_line = Line([-4.9, -1.55, 0], [4.9, -1.55, 0], color=SLATE, stroke_width=3.0)
        pair_one = make_bar_pair(0.0, 1.75, 1.75)
        lc_one = T("unedited\ncontrol", size=22, color=TEXT).next_to([pair_one[0].get_x(), -1.55, 0], DOWN, buff=0.18)
        le_one = T("edited", size=22, color=TEXT).next_to([pair_one[1].get_x(), -1.55, 0], DOWN, buff=0.18)
        pair_lbls = VGroup(lc_one, le_one)
        leg_c = VGroup(Square(side_length=0.24, fill_opacity=0, stroke_color=TEXT, stroke_width=2.8),
                       T("unedited control", size=26, color=TEXT)).arrange(RIGHT, buff=0.10)
        leg_e = VGroup(Square(side_length=0.24, fill_color=TEXT, fill_opacity=0.92, stroke_width=0),
                       T("edited", size=26, color=TEXT)).arrange(RIGHT, buff=0.10)
        legend = VGroup(leg_c, leg_e).arrange(RIGHT, buff=0.60).move_to([0.4, 2.35, 0])
        self.play(Create(base_line), FadeIn(pair_one), FadeIn(pair_lbls), FadeIn(legend), run_time=0.8)

        self.at("several lines")
        pair_left = make_bar_pair(-3.2, 1.75, 1.75)
        pair_right = make_bar_pair(3.2, 1.75, 1.75)
        self.play(
            FadeOut(pair_lbls),
            FadeIn(pair_left, shift=RIGHT * 0.25),
            FadeIn(pair_right, shift=LEFT * 0.25),
            run_time=0.85,
        )
        pairs3 = VGroup(pair_left, pair_one, pair_right)

        self.at("repeatable shift")
        pairs3_up = VGroup(
            make_bar_pair(-3.2, 3.05, 1.75),
            make_bar_pair(0.0, 2.95, 1.68),
            make_bar_pair(3.2, 3.12, 1.78),
        )
        sup_lbl = T("Supports a cause", size=34, color=TEXT, weight=BOLD).move_to([0.0, -2.35, 0])
        self.play(Transform(pairs3, pairs3_up), FadeIn(sup_lbl, shift=UP * 0.1), run_time=1.3)

        self.at("no shift")
        pair_eq = make_bar_pair(0.0, 1.75, 1.75)
        inc_lbl = T("Inconclusive", size=34, color=TEXT, weight=BOLD).move_to([0.0, -2.35, 0])
        self.play(
            FadeOut(pairs3[0]),
            FadeOut(pairs3[2]),
            Transform(pairs3[1], pair_eq),
            swap(sup_lbl, inc_lbl, run_time=0.6),
            run_time=0.8,
        )
        self.finish()


class S11GradConfound(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        txs, tys, peak_idx, _, mimic_idxs = _trait_scan_data()
        ys_bias = tys.copy()
        for idx, h in zip(mimic_idxs, (7.85, 7.65, 7.55)):
            ys_bias[idx] = h

        P = make_gwas_plot(box=(-5.4, 5.8, -2.35, 1.00))
        dots = plot_dots(P, txs, ys_bias, color=SLATE, radius=0.068)
        dots[peak_idx].set_color(AMBER).scale(1.45)
        ly_strict = P.pt(0, CUT_STRICT)[1]
        cut = DashedLine([-5.4, ly_strict, 0], [5.8, ly_strict, 0], color=GREEN_CUT, stroke_width=4.0, dash_length=0.14)
        # Put cutoff label UNDER left side of line, well clear of mimic dots above the line
        cut_lbl = T("1 in 20,000,000 cutoff", size=22, color=GREEN_CUT, weight=BOLD).move_to([-5.25, ly_strict - 0.32, 0], aligned_edge=LEFT)

        t_pats = ["diag", "diag", "diag", "diag", "diag", "dots"]
        b_pats = ["dots", "dots", "dots", "dots", "dots", "diag"]
        t_tubes = make_tube_row(6, TEAL, h=0.84, w=0.30, buff=0.14, patterns=None).move_to([-1.4, 2.25, 0])
        b_tubes = make_tube_row(6, BLUE_GRP, h=0.84, w=0.30, buff=0.14, patterns=None).move_to([2.4, 2.25, 0])
        t_lbl = T("with trait", size=24, color=TEAL, weight=BOLD).next_to(t_tubes, UP, buff=0.12)
        b_lbl = T("without trait", size=24, color=BLUE_GRP, weight=BOLD).next_to(b_tubes, UP, buff=0.12)
        self.add(badge, stag, P, dots, cut, cut_lbl, t_tubes, b_tubes, t_lbl, b_lbl)

        self.at("differ in ancestry")
        t_striped = make_tube_row(6, TEAL, h=0.84, w=0.30, buff=0.14, patterns=t_pats).move_to([-1.4, 2.25, 0])
        b_striped = make_tube_row(6, BLUE_GRP, h=0.84, w=0.30, buff=0.14, patterns=b_pats).move_to([2.4, 2.25, 0])
        self.play(ReplacementTransform(t_tubes, t_striped), ReplacementTransform(b_tubes, b_striped), run_time=1.0)

        self.at("mimic trait links")
        rings = VGroup(*[Circle(radius=0.15, stroke_color=TEXT, stroke_width=3.0).move_to(dots[i]) for i in mimic_idxs])
        self.play(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.18), run_time=1.0)

        self.at("comparing within")
        diag_grp = VGroup(*[t_striped[i] for i in range(5)], b_striped[5])
        dots_grp = VGroup(t_striped[5], *[b_striped[i] for i in range(5)])
        self.play(
            FadeOut(t_lbl), FadeOut(b_lbl),
            diag_grp.animate.arrange(RIGHT, buff=0.12).move_to([-1.4, 2.25, 0]),
            dots_grp.animate.arrange(RIGHT, buff=0.12).move_to([2.4, 2.25, 0]),
            run_time=1.6,
        )
        dot_anims = [dots[i].animate.move_to(P.pt(txs[i], tys[i])) for i in mimic_idxs]
        self.play(FadeOut(rings), *dot_anims, run_time=1.6)

        self.at("shared surroundings")
        surr_box = RoundedRectangle(corner_radius=0.12, width=1.95, height=1.10, stroke_color=PURPLE,
                                    stroke_width=3.5, fill_color=PURPLE, fill_opacity=0.28)
        surr_box.move_to(VGroup(diag_grp[0], diag_grp[1], diag_grp[2], diag_grp[3]).get_center())
        surr_lbl = T("shared surroundings", size=24, color=PURPLE, weight=BOLD).next_to(surr_box, UP, buff=0.10)
        self.play(FadeIn(surr_box), FadeIn(surr_lbl), run_time=1.0)

        self.at("never one")
        single = make_tube(TEAL, h=1.05, w=0.38, pattern="diag").move_to([4.65, 2.05, 0])
        q_ind = T("?", size=42, color=AMBER, weight=BOLD).next_to(single, RIGHT, buff=0.18)
        self.play(FadeIn(single, shift=DOWN * 0.16), FadeIn(q_ind), run_time=0.8)
        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        txs, tys, peak_idx, _, _ = _trait_scan_data()
        # Native compact Plot (shifted clear of 'Graduate' badge, labels >= 22pt!)
        P = make_gwas_plot(box=(-2.2, 5.2, -0.30, 1.90), xlabel="Chromosome position", ylabel="Score (-log₁₀ p)",
                           tick_size=22, label_size=22)
        dots = plot_dots(P, txs, tys, color=SLATE, radius=0.056)
        dots[peak_idx].set_color(AMBER).scale(1.45)
        ly_strict = P.pt(0, CUT_STRICT)[1]
        cut = DashedLine([-2.2, ly_strict, 0], [5.2, ly_strict, 0], color=GREEN_CUT, stroke_width=3.6, dash_length=0.12)
        self.add(badge, stag, P, dots, cut)

        self.at("polygenic scores")
        # Schematic polygenic score dial gauge (no percentage readout; neutral TEXT/SLATE)
        g_center = np.array([-3.0, -2.55, 0])
        g_r = 0.88
        arc_bg = Arc(radius=g_r, start_angle=PI, angle=-PI, color=SLATE, stroke_width=9, stroke_opacity=0.35).move_arc_center_to(g_center)
        arc_ticks = VGroup(*[
            Line(
                g_center + np.array([np.cos(a) * (g_r - 0.14), np.sin(a) * (g_r - 0.14), 0]),
                g_center + np.array([np.cos(a) * (g_r + 0.10), np.sin(a) * (g_r + 0.10), 0]),
                color=SLATE, stroke_width=2.6,
            )
            for a in np.linspace(PI, 0, 7)
        ])
        arc_ticks.layout_ok = True
        p_val = ValueTracker(0.18)
        needle = always_redraw(lambda: Line(
            g_center,
            g_center + np.array([
                np.cos(PI * (1 - p_val.get_value())) * (g_r - 0.12),
                np.sin(PI * (1 - p_val.get_value())) * (g_r - 0.12),
                0,
            ]),
            color=TEXT, stroke_width=4.5,
        ))
        hub = Dot(g_center, radius=0.09, color=TEXT)
        g_lbl = T("polygenic score", size=24, color=TEXT, weight=BOLD).next_to(g_center, DOWN, buff=0.22)
        d = VGroup(arc_bg, arc_ticks, needle, hub, g_lbl)

        # Animated SLATE tick-dots flowing from scan spots to the gauge (no static lines crossing x-axis text)
        src_idxs = (10, 35, 70, 105, 125)
        pulses = VGroup(*[Dot(dots[i].get_center(), radius=0.065, color=SLATE) for i in src_idxs])
        tgt_angles = np.linspace(PI * 0.85, PI * 0.15, len(src_idxs))
        targets = [g_center + np.array([np.cos(a) * g_r, np.sin(a) * g_r, 0]) for a in tgt_angles]
        self.play(FadeIn(d), run_time=0.45)
        self.add(pulses)
        self.play(
            *[pulses[k].animate(path_arc=0.35).move_to(targets[k]) for k in range(len(src_idxs))],
            p_val.animate.set_value(0.66),
            run_time=0.95,
        )
        self.play(FadeOut(pulses), run_time=0.2)

        self.at("gene editing")
        # Scissors right beside the AMBER candidate dot in neutral TEXT (never reusing AMBER)
        sc_b1 = Line([-0.24, -0.16, 0], [0.24, 0.16, 0], color=TEXT, stroke_width=3.2)
        sc_b2 = Line([-0.24, 0.16, 0], [0.24, -0.16, 0], color=TEXT, stroke_width=3.2)
        sc_h1 = Circle(radius=0.10, stroke_color=TEXT, stroke_width=2.6).move_to([-0.31, -0.19, 0])
        sc_h2 = Circle(radius=0.10, stroke_color=TEXT, stroke_width=2.6).move_to([-0.31, 0.19, 0])
        sc_pic = VGroup(sc_b1, sc_b2, sc_h1, sc_h2).next_to(dots[peak_idx], RIGHT, buff=0.20)
        sc_lbl = T("gene editing", size=24, color=TEXT, weight=BOLD).next_to(sc_pic, RIGHT, buff=0.14)
        sc_grp = VGroup(sc_pic, sc_lbl)
        self.play(FadeIn(sc_grp, shift=LEFT * 0.12), run_time=0.7)

        self.at("biological pathways")
        # Neutral TEXT/SLATE pathway network (never reusing reserved BLUE_GRP)
        n_pos = [[-0.60, 0.16, 0], [0.0, 0.38, 0], [0.60, 0.12, 0], [-0.28, -0.26, 0], [0.32, -0.26, 0]]
        nodes = VGroup(*[Dot(p, radius=0.11, color=TEXT) for p in n_pos])
        edges = VGroup(*[
            DashedLine(n_pos[a], n_pos[b], color=SLATE, stroke_width=2.2, dash_length=0.06)
            for a, b in ((0, 1), (1, 2), (0, 3), (3, 4), (4, 2), (1, 4))
        ])
        pw_pic = VGroup(edges, nodes)
        pw_lbl = T("candidate pathways", size=24, color=TEXT, weight=BOLD).next_to(pw_pic, DOWN, buff=0.14)
        pw_grp = VGroup(pw_pic, pw_lbl).move_to([2.4, -2.25, 0])
        self.play(FadeIn(pw_grp, shift=UP * 0.14), run_time=0.7)

        self.wait(0.6)
        self.play(FadeOut(d), FadeOut(sc_grp), FadeOut(pw_grp), run_time=0.4)
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        # Give text_w=6.2 so every rung title fits at >= 22pt with zero shrinking!
        lad = HopLadder(rungs, here=3, x=-5.85, y_bottom=-2.45, spacing=1.35, text_w=6.2, hex_h=0.68,
                        level_size=22, title_size=22, note_size=22)

        txs, tys, peak_idx, _, _ = _trait_scan_data()
        P = make_gwas_plot(box=(1.6, 6.4, -1.65, 1.55), xlabel="Chromosome position", ylabel="Score (-log₁₀ p)",
                           tick_size=22, label_size=22)
        dots = plot_dots(P, txs, tys, color=SLATE, radius=0.052)
        dots[peak_idx].set_color(AMBER).scale(1.45)
        ly_strict = P.pt(0, CUT_STRICT)[1]
        cut = DashedLine([1.6, ly_strict, 0], [6.4, ly_strict, 0], color=GREEN_CUT, stroke_width=3.5, dash_length=0.12)
        q_peak = T("?", size=34, color=AMBER, weight=BOLD).next_to(dots[peak_idx], UP, buff=0.10)
        scan = VGroup(P, dots, cut, q_peak)

        self.add(badge, stag, scan)
        self.play(ReplacementTransform(badge, lad), run_time=0.8)

        self.at("gwas")
        self.play(FadeIn(lad.fill(0, "Scan thousands of genomes for patterns")), run_time=0.55)
        self.at("many")
        self.play(FadeIn(lad.fill(1, "Count alleles across every chromosome")), run_time=0.55)
        self.at("flag")
        self.play(FadeIn(lad.fill(2, "Stricter cutoffs reduce false alarms")), run_time=0.55)
        self.at("regions")
        self.play(FadeIn(lad.fill(3, "Controls test candidate causes")), run_time=0.55)
        self.finish()


class S14End(EndCard):
    LINE = "GWAS compares many genomes to flag DNA regions linked to a trait, not proven causes."
