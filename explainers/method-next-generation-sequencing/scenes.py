# =============================================================================
# Short-Read Next-Generation Sequencing — Ladder Film
# =============================================================================
# COLOUR MAP (one colour per concept, kept across every scene):
#   DNA_BLUE        #4B85E6   Original DNA template backbones & fragments
#   READ_GOLD       #D4A843   Newly recorded letter strips / reads
#   REF_IVORY       #EFE7D6   Comparison / reference / expected sequences
#   UNCERTAIN_AMBER #F29E38   Uncertain evidence outlines, mismatches, errors,
#                             contamination, unknown gaps, repeat ambiguity
#   TAG_GRAY        #7D8794   Fixed gray docking tags & glass anchors
#   GLASS_COL       #64748B   Schematic glass flow-cell outline
#   ENZYME_COL      #9AA5B4   Plain rounded enzyme blob
#   Sequencing dyes ONLY:
#     DYE_A         #22E0D6   A = cyan
#     DYE_T         #EF4444   T = red
#     DYE_G         #4ADE80   G = green
#     DYE_C         #C084FC   C = violet
#
# ONE PICTURE OF THE WORLD:
#   A sample tube feeding schematic DNA letter strips onto a glass surface
#   for cluster reading, then gold read strips emerging to align against an
#   ivory reference sequence. Same sample, work area, and colour map across
#   all four ladder rungs (Grade 7, High school, College, Graduate).
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what drives it):
#   s00_hook          Tube opens and zooms into schematic blue DNA strands;
#                     one stretch enlarges to reveal legible letters.
#   s02_g7_pieces     Blue strands split at staggered cuts, gold read strips
#                     grow beside them, strips morph into overlapping book
#                     scraps (shared phrase highlighted), then back as many
#                     gold reads emerge up to "Hundreds of millions".
#   s03_hs_clusters   Hex hops to High school; short blue DNA pieces slide
#                     onto distinct spots on a wide flat glass plate anchored
#                     by plain gray ends, two spots ring, left-center zooms
#                     into an unlit cluster labeled 'cluster'.
#   s04_hs_add        Two clusters show enzymes adding one dye-and-block base
#                     per copy; next tile bounces off the perpendicular block,
#                     keeping each cluster's copies in step.
#   s05_hs_image      Excitation light washes both clusters so matching dyes
#                     glow together, camera exposes and records gold letters,
#                     dye+block lift off, and 2 more cycles extend the reads.
#   s07_col_place     Hex hops to College; two overlapping gold reads slide and
#                     merge then fade, crisp 12-letter ivory reference + 3
#                     directional gold reads align with one amber mismatch.
#   s08_col_predict   Two aligned 5-read stacks under reference A (Site 1: 4A/1G,
#                     Site 2: 1A/4G); fragments step in and spoken counts
#                     highlight corresponding rows.
#   s10_col_answer    Site 2 stack outlined, single G in Site 1 gets amber ?,
#                     four Gs in Site 2 pulse one by one and get "variant?".
#   s11_grad_controls Hex hops to Graduate; side-by-side Known DNA (expected vs
#                     Error?) and Blank (empty vs Contamination?) control panels.
#   s12_grad_limits   One 14-letter ivory reference with two identical 4-letter
#                     repeats; short gold read slides between both, then extra
#                     reads hover ambiguously above both amber-outlined sites.
#   s13_grad_enabled  Zoomed-out ivory whole-genome ribbon with dense gold read
#                     texture zooms on one column into 4 staggered gold bars
#                     sharing an amber-outlined variant letter.
#   s14_close         Sample tube -> glass -> reference continuous route builds
#                     in parallel as corner badge expands into full HopLadder
#                     and each rung title fills on its cue word.
# =============================================================================

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# Concept palette
DNA_BLUE = "#4B85E6"
READ_GOLD = "#D4A843"
REF_IVORY = "#EFE7D6"
UNCERTAIN_AMBER = "#F29E38"
TAG_GRAY = "#7D8794"
GLASS_COL = "#64748B"
ENZYME_COL = "#9AA5B4"

# Sequencing dyes ONLY
DYE_A = "#22E0D6"
DYE_T = "#EF4444"
DYE_G = "#4ADE80"
DYE_C = "#C084FC"
DYE_COLOR = {"A": DYE_A, "T": DYE_T, "G": DYE_G, "C": DYE_C}
COMP = {"A": "T", "T": "A", "G": "C", "C": "G"}

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ level badge
def level_badge(level_index):
    """Mini HopLadder badge inside x [-6.3, -3.6], y [1.7, 3.5]."""
    x = -5.92
    y_bot = 1.98
    spacing = 0.40
    half = 0.21
    top = y_bot + 3 * spacing

    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, top + 0.22, 0],
             color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=3.8)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line([x - half * 0.85, y_bot + level_index * spacing, 0],
                     [x + half * 0.85, y_bot + level_index * spacing, 0],
                     color=GOLD, stroke_width=5.2)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.36)
    hx.move_to([x, y_bot + level_index * spacing + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    name = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    name.move_to([x + half + 0.18, 2.58, 0], aligned_edge=LEFT)
    if name.get_right()[0] > -3.55:
        name.scale((-3.55 - name.get_left()[0]) / max(name.width, 1e-6))

    badge = VGroup(rails, rungs, gold_rung, hx, name)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold_rung = gold_rung
    badge.hex = hx
    badge.level_name = name
    badge.y_bot = y_bot
    badge.spacing = spacing
    badge.x_pos = x
    badge.half = half
    return badge


def hop_badge(scene, badge, new_level):
    """Animate Hex hopping up one rung, gold moving, label cleanly swapped, 1.25x pop."""
    old_name = badge.level_name
    target_y = badge.y_bot + new_level * badge.spacing
    new_stand = np.array([badge.x_pos, target_y + badge.hex.height / 2 + 0.03, 0])
    new_gold_pos = np.array([badge.x_pos, target_y, 0])

    new_name = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_name.move_to(old_name.get_left(), aligned_edge=LEFT)
    if new_name.get_right()[0] > -3.55:
        new_name.scale((-3.55 - new_name.get_left()[0]) / max(new_name.width, 1e-6))

    # Remove old_name cleanly first while Hex hops up
    badge.remove(old_name)
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(new_stand),
        badge.gold_rung.animate.move_to(new_gold_pos),
        FadeOut(old_name, run_time=0.28),
        run_time=0.58,
        rate_func=smooth,
    )
    scene.remove(old_name)
    scene.play(FadeIn(new_name, shift=UP * 0.08), run_time=0.28)
    badge.add(new_name)
    badge.level_name = new_name

    center_pt = badge.get_center().copy()
    scene.play(
        badge.animate.scale(1.22, about_point=center_pt),
        rate_func=there_and_back,
        run_time=0.26,
    )


# ------------------------------------------------------------------ shared art
def dna_strip(seq, center=ORIGIN, tile_w=0.46, tile_h=0.44, color=DNA_BLUE,
              fill_opacity=0.26, stroke_width=2.6, font_size=24,
              show_letters=True, highlight_idx=None, highlight_color=UNCERTAIN_AMBER,
              letter_color=TEXT, gap=0.04):
    """Schematic letter strip (never a molecular structure)."""
    tiles = VGroup()
    letters = VGroup()
    n = len(seq)
    total_w = n * tile_w + max(0, n - 1) * gap
    x0 = -total_w / 2 + tile_w / 2
    for i, ch in enumerate(seq):
        is_hi = (highlight_idx is not None and i in (
            highlight_idx if isinstance(highlight_idx, (list, tuple, set)) else [highlight_idx]
        ))
        sc = highlight_color if is_hi else color
        sw = 4.4 if is_hi else stroke_width
        fo = 0.36 if is_hi else fill_opacity
        rect = RoundedRectangle(
            corner_radius=0.06, width=tile_w, height=tile_h,
            stroke_color=sc, stroke_width=sw,
            fill_color=sc, fill_opacity=fo,
        ).move_to([x0 + i * (tile_w + gap), 0, 0])
        tiles.add(rect)
        if show_letters:
            tc = highlight_color if is_hi else letter_color
            lbl = M(ch, size=font_size, color=tc).move_to(rect)
            letters.add(lbl)
    g = VGroup(tiles, letters) if show_letters else VGroup(tiles)
    g.tiles = tiles
    g.letters = letters
    g.seq = seq
    g.move_to(center)
    return g


def sample_tube(center=(-4.2, -0.35, 0), height=3.2, width=1.25,
                liquid_color=DNA_BLUE, label=None, empty=False):
    """Clean schematic microtube silhouette."""
    hw = width / 2
    hh = height / 2
    pts = [
        [-hw, hh - 0.15, 0],
        [hw, hh - 0.15, 0],
        [hw, -hh * 0.35, 0],
        [0, -hh, 0],
        [-hw, -hh * 0.35, 0],
    ]
    body = Polygon(*pts, stroke_color=TEXT, stroke_width=3.2,
                   fill_color=BG, fill_opacity=0.65)
    rim = RoundedRectangle(corner_radius=0.06, width=width + 0.24, height=0.22,
                           stroke_color=TEXT, stroke_width=3.0,
                           fill_color=GREY, fill_opacity=0.40).move_to([0, hh, 0])
    parts = VGroup(body, rim)
    if not empty:
        lpts = [
            [-hw + 0.08, hh * 0.30, 0],
            [hw - 0.08, hh * 0.30, 0],
            [hw - 0.08, -hh * 0.34, 0],
            [0, -hh + 0.10, 0],
            [-hw + 0.08, -hh * 0.34, 0],
        ]
        liq = Polygon(*lpts, stroke_width=0, fill_color=liquid_color, fill_opacity=0.38)
        meniscus = Line([-hw + 0.08, hh * 0.30, 0], [hw - 0.08, hh * 0.30, 0],
                        color=liquid_color, stroke_width=3.2)
        parts.add(liq, meniscus)
    if label:
        lbl = T(label, size=24, color=TEXT, weight=BOLD).next_to(parts, DOWN, buff=0.18)
        parts.add(lbl)
    parts.move_to(center)
    return parts


def glass_plate(center=(0.6, -0.3, 0), width=8.6, height=4.1, label="glass"):
    rect = RoundedRectangle(corner_radius=0.14, width=width, height=height,
                            stroke_color=GLASS_COL, stroke_width=3.2,
                            fill_color=GLASS_COL, fill_opacity=0.12).move_to(center)
    g = VGroup(rect)
    g.rect = rect
    if label:
        lbl = T(label, size=22, color=GLASS_COL).move_to(
            [rect.get_right()[0] - 0.58, rect.get_bottom()[1] + 0.28, 0]
        )
        g.add(lbl)
        g.label = lbl
    return g


def dock_tag(pos, w=0.20, h=0.36):
    r = Rectangle(width=w, height=h, stroke_color=TAG_GRAY, stroke_width=2.0,
                  fill_color=TAG_GRAY, fill_opacity=0.90).move_to(pos)
    r.layout_ok = True
    return r


def anchor_pad(pos, w=0.28, h=0.10):
    r = Rectangle(width=w, height=h, stroke_color=TAG_GRAY, stroke_width=2.0,
                  fill_color=TAG_GRAY, fill_opacity=0.50).move_to(pos)
    r.layout_ok = True
    return r


def enzyme_blob(pos, scale=0.72, show_label=False):
    b = RoundedRectangle(corner_radius=0.18 * scale, width=0.54 * scale, height=0.36 * scale,
                         stroke_color=TEXT, stroke_width=2.0,
                         fill_color=ENZYME_COL, fill_opacity=0.58).move_to(pos)
    return VGroup(b)


def dye_base_tile(letter, pos, tile_w=0.56, tile_h=0.40, with_dye=True, with_block=True):
    col = DYE_COLOR[letter]
    rect = RoundedRectangle(corner_radius=0.06, width=tile_w, height=tile_h,
                            stroke_color=col if with_dye else READ_GOLD,
                            stroke_width=3.0,
                            fill_color=col if with_dye else READ_GOLD,
                            fill_opacity=0.34 if with_dye else 0.26)
    lbl = M(letter, size=24, color=TEXT).move_to(rect)
    g = VGroup(rect, lbl)
    g.rect = rect
    g.lbl = lbl
    g.dye = None
    g.block = None
    if with_dye:
        dye = Dot(rect.get_right() + np.array([-0.06, tile_h / 2 + 0.08, 0]), radius=0.075,
                  color=col, stroke_color=TEXT, stroke_width=1.4)
        g.add(dye)
        g.dye = dye
    if with_block:
        x_end = rect.get_right()[0] + 0.09
        blk = VGroup(
            Line([x_end - 0.07, rect.get_center()[1], 0], [x_end, rect.get_center()[1], 0],
                 color=UNCERTAIN_AMBER, stroke_width=4.0),
            Line([x_end, rect.get_center()[1] - 0.17, 0], [x_end, rect.get_center()[1] + 0.17, 0],
                 color=UNCERTAIN_AMBER, stroke_width=4.8),
        )
        g.add(blk)
        g.block = blk
    # Shift whole group so the tile rect itself is centered precisely at pos
    g.shift(np.array(pos) - rect.get_center())
    return g


# ------------------------------------------------------------------ s08/s09/s10 shared stacks
def build_predict_stacks(include_question=False):
    """Exact aligned stacks for s08_col_predict, s09_pause, and s10_col_answer.
    Both reference strips have 'A' at index 3; every read aligns tile-for-tile!"""
    ref_left = "CTGATC"   # index 3 is A
    ref_right = "GCTACG"  # index 3 is A
    s1_letters = ["A", "G", "A", "A", "A"]
    s2_letters = ["G", "G", "A", "G", "G"]
    s1_offsets = [0, -1, 0, -1, 0]
    s2_offsets = [-1, 0, 0, -1, 0]

    tw, th, gap = 0.56, 0.50, 0.04
    pitch = tw + gap

    ref_s1 = dna_strip(ref_left, center=[-2.85, 1.55, 0], tile_w=tw, tile_h=0.54,
                       color=REF_IVORY, fill_opacity=0.28, font_size=28, gap=gap)
    ref_s2 = dna_strip(ref_right, center=[2.85, 1.55, 0], tile_w=tw, tile_h=0.54,
                       color=REF_IVORY, fill_opacity=0.28, font_size=28, gap=gap)
    ref_s1.tiles[3].set_stroke(color=TEXT, width=4.0).set_fill(REF_IVORY, opacity=0.42)
    ref_s2.tiles[3].set_stroke(color=TEXT, width=4.0).set_fill(REF_IVORY, opacity=0.42)

    ref_tag = T("reference", size=24, color=REF_IVORY, weight=BOLD).move_to([0.0, 1.55, 0])

    s1_rows = VGroup()
    s1_site_tiles = VGroup()
    s2_rows = VGroup()
    s2_site_tiles = VGroup()

    y_top = 0.72
    row_dy = 0.62

    for i in range(5):
        y = y_top - i * row_dy
        # Site 1 row: exact tile-for-tile alignment with ref_left[3] == 'A'
        base_seq1 = list(ref_left)
        base_seq1[3] = s1_letters[i]
        if s1_offsets[i] == -1:
            seq1 = "A" + "".join(base_seq1[:-1])   # shift left by 1 full tile; index 4 aligns to ref[3]!
            cx1 = ref_s1.get_center()[0] - pitch
            site_idx1 = 4
        else:
            seq1 = "".join(base_seq1)
            cx1 = ref_s1.get_center()[0]
            site_idx1 = 3
        r1 = dna_strip(seq1, center=[cx1, y, 0], tile_w=tw, tile_h=th,
                       color=READ_GOLD, fill_opacity=0.22, font_size=26, gap=gap)
        r1.tiles[site_idx1].set_fill(
            UNCERTAIN_AMBER if s1_letters[i] == "G" else READ_GOLD, opacity=0.38
        ).set_stroke(
            UNCERTAIN_AMBER if s1_letters[i] == "G" else READ_GOLD, width=3.4
        )
        s1_rows.add(r1)
        s1_site_tiles.add(VGroup(r1.tiles[site_idx1], r1.letters[site_idx1]))

        # Site 2 row: exact tile-for-tile alignment with ref_right[3] == 'A'
        base_seq2 = list(ref_right)
        base_seq2[3] = s2_letters[i]
        if s2_offsets[i] == -1:
            seq2 = "T" + "".join(base_seq2[:-1])   # shift left by 1 full tile; index 4 aligns to ref[3]!
            cx2 = ref_s2.get_center()[0] - pitch
            site_idx2 = 4
        else:
            seq2 = "".join(base_seq2)
            cx2 = ref_s2.get_center()[0]
            site_idx2 = 3
        r2 = dna_strip(seq2, center=[cx2, y, 0], tile_w=tw, tile_h=th,
                       color=READ_GOLD, fill_opacity=0.22, font_size=26, gap=gap)
        r2.tiles[site_idx2].set_fill(
            UNCERTAIN_AMBER if s2_letters[i] == "G" else READ_GOLD, opacity=0.38
        ).set_stroke(
            UNCERTAIN_AMBER if s2_letters[i] == "G" else READ_GOLD, width=3.4
        )
        s2_rows.add(r2)
        s2_site_tiles.add(VGroup(r2.tiles[site_idx2], r2.letters[site_idx2]))

    lbl1 = T("Site 1", size=28, color=TEXT, weight=BOLD).next_to(s1_rows, DOWN, buff=0.22)
    lbl2 = T("Site 2", size=28, color=TEXT, weight=BOLD).next_to(s2_rows, DOWN, buff=0.22)
    lbl1.set_x(ref_s1.tiles[3].get_center()[0])
    lbl2.set_x(ref_s2.tiles[3].get_center()[0])

    g = VGroup(ref_s1, ref_s2, ref_tag, s1_rows, s2_rows, lbl1, lbl2)
    g.ref_s1 = ref_s1
    g.ref_s2 = ref_s2
    g.ref_tag = ref_tag
    g.s1_rows = s1_rows
    g.s2_rows = s2_rows
    g.s1_site_tiles = s1_site_tiles
    g.s2_site_tiles = s2_site_tiles
    g.lbl1 = lbl1
    g.lbl2 = lbl2
    if include_question:
        q = question_card("Which site more likely holds a real DNA change?", y=-3.12, size=28)
        g.add(q)
        g.question = q
    return g


# =============================================================================
# S00: HOOK (no level badge)
# =============================================================================
class S00Hook(SpokenScene):
    def construct(self):
        tag = scope_tag("schematic")
        tube = sample_tube(center=(-3.8, 0.1, 0), height=4.0, width=1.6, liquid_color=DNA_BLUE)
        dna_lbl = T("DNA", size=30, color=DNA_BLUE, weight=BOLD).next_to(tube, DOWN, buff=0.22)

        inner_strands = VGroup()
        rng = np.random.default_rng(7)
        for i in range(4):
            y = -0.55 + i * 0.38
            ln = Line([-4.32, y, 0], [-3.28, y + rng.uniform(-0.08, 0.08), 0],
                      color=DNA_BLUE, stroke_width=4.5)
            inner_strands.add(ln)

        self.play(FadeIn(tube), FadeIn(inner_strands), FadeIn(dna_lbl), FadeIn(tag), run_time=0.8)

        # Cue: long molecules -> zoom strands across right side
        self.at("long molecules")
        strands = VGroup()
        seqs = [
            "ATGCTAGCTAGCATGCGA",
            "GCTAGCATGCGTACGATC",
            "TAGCATGCTAGCGATCTA",
            "CGTACGATGCTAGCATGC",
        ]
        for i, s in enumerate(seqs):
            y = 1.45 - i * 0.72
            st = dna_strip(s, center=(2.0, y, 0), tile_w=0.38, tile_h=0.38,
                           color=DNA_BLUE, show_letters=False, gap=0.025)
            marks = VGroup(*[
                Line(t.get_center() + LEFT * 0.09, t.get_center() + RIGHT * 0.09,
                     color=TEXT, stroke_width=2.0).set_opacity(0.45)
                for t in st.tiles
            ])
            st.add(marks)
            strands.add(st)

        lead = Arrow(tube.get_right() + RIGHT * 0.12, strands.get_left() + LEFT * 0.18,
                     color=DNA_BLUE, stroke_width=3.8, buff=0)
        self.play(GrowArrow(lead),
                  LaggedStart(*[FadeIn(s, shift=RIGHT * 0.28) for s in strands], lag_ratio=0.14),
                  run_time=1.4)

        # Cue: sequence of letters -> enlarge one stretch
        self.at("sequence of letters")
        focus_box = SurroundingRectangle(strands[1].tiles[5:13], color=READ_GOLD,
                                         stroke_width=3.5, buff=0.07)
        zoom_strip = dna_strip("CATGCGTA", center=(2.0, -1.85, 0), tile_w=0.72, tile_h=0.68,
                               color=DNA_BLUE, font_size=34, fill_opacity=0.32, gap=0.05)
        z_lines = VGroup(
            Line(focus_box.get_corner(DL), zoom_strip.get_corner(UL), color=READ_GOLD, stroke_width=2.2),
            Line(focus_box.get_corner(DR), zoom_strip.get_corner(UR), color=READ_GOLD, stroke_width=2.2),
        )
        self.play(Create(focus_box), run_time=0.45)
        self.play(Create(z_lines), FadeIn(zoom_strip, shift=DOWN * 0.2), run_time=0.9)

        # Cue: How can scientists -> question line
        self.at("how can scientists")
        q = caption("How can scientists read all those letters?", size=30, color=GOLD, y=-3.05)
        self.play(FadeIn(q, shift=UP * 0.12), run_time=0.6)
        self.play(zoom_strip.animate.shift(LEFT * 0.18), rate_func=there_and_back, run_time=1.6)
        self.finish()


# =============================================================================
# S01: TITLE CARD (no level badge)
# =============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Short-Read Next-Generation Sequencing"


# =============================================================================
# S02: GRADE 7 — READ MANY PIECES AT ONCE
# =============================================================================
class S02G7Pieces(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        seqs = [
            "ATGCTAGCATGCGTAC",
            "GCTAGCATGCGTACGA",
            "TAGCATGCGTACGATC",
            "CGTACGATGCTAGCAT",
        ]
        long_strands = VGroup(*[
            dna_strip(s, center=(0.85, 1.4 - i * 0.88, 0), tile_w=0.46, tile_h=0.44,
                      color=DNA_BLUE, font_size=24, gap=0.04)
            for i, s in enumerate(seqs)
        ])
        self.play(FadeIn(long_strands, shift=UP * 0.15), run_time=0.7)

        # Cue: short read sequencing -> staggered cuts placed strictly BETWEEN tiles
        self.at("short read sequencing")
        cut_indices = [6, 8, 7, 9]
        cut_lines = VGroup()
        for i, ci in enumerate(cut_indices):
            x_cut = (long_strands[i].tiles[ci].get_right()[0] + long_strands[i].tiles[ci + 1].get_left()[0]) / 2
            cl = DashedLine(
                [x_cut, long_strands[i].get_top()[1] + 0.14, 0],
                [x_cut, long_strands[i].get_bottom()[1] - 0.14, 0],
                color=UNCERTAIN_AMBER, stroke_width=3.8,
            )
            cut_lines.add(cl)
        self.play(LaggedStart(*[Create(cl) for cl in cut_lines], lag_ratio=0.14), run_time=0.8)

        # each piece = exactly the letters between its own cuts (cut after tile ci)
        short_pieces = VGroup()
        for i, ci in enumerate(cut_indices):
            st = long_strands[i]
            left_seq, right_seq = seqs[i][:ci + 1], seqs[i][ci + 1:]
            for side, ss in enumerate((left_seq, right_seq)):
                p = dna_strip(ss, center=(0, st.get_center()[1], 0), tile_w=0.46, tile_h=0.42,
                              color=DNA_BLUE, font_size=24, gap=0.04)
                if side == 0:
                    p.shift(RIGHT * (st.get_left()[0] - p.get_left()[0]))
                else:
                    p.shift(RIGHT * (st.get_right()[0] - p.get_right()[0]))
                p.dx = -0.25 if side == 0 else 0.25
                short_pieces.add(p)

        # same letters, same places: swap the strands for their pieces, then pull the pieces apart
        self.remove(long_strands)
        self.add(short_pieces)
        self.play(FadeOut(cut_lines, run_time=0.3),
                  *[p.animate.shift(RIGHT * p.dx) for p in short_pieces], run_time=1.3)

        # Cue: reads many short -> tiny gold strips grow simultaneously beside pieces
        self.at("reads many short")
        gold_strips = VGroup()
        for p in short_pieces:
            gs = dna_strip(p.seq, center=p.get_center() + DOWN * 0.31,
                           tile_w=0.46, tile_h=0.18, color=READ_GOLD,
                           fill_opacity=0.72, show_letters=False, gap=0.04)
            gold_strips.add(gs)
        self.play(LaggedStart(*[GrowFromEdge(gs, LEFT) for gs in gold_strips], lag_ratio=0.07),
                  run_time=1.6)

        # Cue: imagine reading scraps -> overlapping paper scraps (underline overlap, no crossing box!)
        self.at("imagine reading scraps")
        scrap_texts = [
            ("the red ", "fox jumped", " over"),
            ("red ", "fox jumped", " over the"),
            ("over the ", "garden wall", ""),
        ]
        scraps = VGroup()
        underlines = VGroup()
        for i, (pre, ov, post) in enumerate(scrap_texts):
            parts = VGroup()
            if pre:
                parts.add(T(pre, size=28, color=BG))
            ov_t = T(ov, size=28, color=BG, weight=BOLD)
            parts.add(ov_t)
            if post:
                parts.add(T(post, size=28, color=BG))
            parts.arrange(RIGHT, buff=0.14)
            paper = RoundedRectangle(corner_radius=0.08,
                                     width=parts.width + 0.65,
                                     height=0.86,
                                     stroke_color=REF_IVORY, stroke_width=2.5,
                                     fill_color=REF_IVORY, fill_opacity=0.95)
            parts.move_to(paper)
            sc = VGroup(paper, parts)
            if i < 2:
                ul = Line(ov_t.get_corner(DL) + DOWN * 0.11, ov_t.get_corner(DR) + DOWN * 0.11,
                          color=READ_GOLD, stroke_width=5.5)
                sc.add(ul)
                underlines.add(ul)
            sc.move_to([0.35 + (i - 1) * 0.65, 0.90 - i * 1.18, 0])
            scraps.add(sc)

        book_lbl = T("scraps from copies of one book", size=26, color=REF_IVORY).move_to([0.55, 2.38, 0])
        self.play(
            ReplacementTransform(VGroup(short_pieces, gold_strips), scraps),
            FadeIn(book_lbl, shift=DOWN * 0.1),
            run_time=1.3,
        )
        self.play(
            underlines.animate.set_color(UNCERTAIN_AMBER),
            run_time=0.9,
        )

        # Cue: a run can -> back to DNA + pull back showing many gold reads + "Hundreds of millions"
        self.at("a run can")
        rng = np.random.default_rng(19)
        many_reads = VGroup()
        for r in range(7):
            for c in range(5):
                rx = -3.6 + c * 2.2 + rng.uniform(-0.16, 0.16)
                ry = 2.05 - r * 0.60 + rng.uniform(-0.07, 0.07)
                w = rng.uniform(1.3, 1.75)
                bar = RoundedRectangle(corner_radius=0.05, width=w, height=0.28,
                                       stroke_color=READ_GOLD, stroke_width=2.0,
                                       fill_color=READ_GOLD, fill_opacity=0.58).move_to([rx, ry, 0])
                many_reads.add(bar)

        scale_lbl = T("Hundreds of millions", size=40, color=READ_GOLD, weight=BOLD).move_to([0.4, -2.55, 0])
        self.play(
            FadeOut(book_lbl, run_time=0.3),
            ReplacementTransform(scraps, many_reads[:12]),
            run_time=0.9,
        )
        self.play(
            LaggedStart(*[FadeIn(b, scale=0.8) for b in many_reads[12:]], lag_ratio=0.03),
            FadeIn(scale_lbl, shift=UP * 0.15),
            run_time=1.4,
        )
        self.finish()


# =============================================================================
# S03: HIGH SCHOOL — CLUSTERS ON GLASS
# =============================================================================
class S03HsClusters(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # starts on Grade 7, hops to High school
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Short blue DNA pieces left over as Grade 7 overview clears away
        pieces_init = VGroup(
            dna_strip("ATGCTA", center=(-3.20, 0.45, 0), tile_w=0.40, tile_h=0.36,
                      color=DNA_BLUE, font_size=22, gap=0.03),
            dna_strip("GCTACG", center=(3.20, 0.15, 0), tile_w=0.40, tile_h=0.36,
                      color=DNA_BLUE, font_size=22, gap=0.03),
            dna_strip("CGATGC", center=(-0.20, -0.75, 0), tile_w=0.40, tile_h=0.36,
                      color=DNA_BLUE, font_size=22, gap=0.03),
            dna_strip("TACGTG", center=(0.10, 0.85, 0), tile_w=0.40, tile_h=0.36,
                      color=DNA_BLUE, font_size=22, gap=0.03),
        )
        self.add(pieces_init)

        # Cue: in illumina sequencing -> Hex hops immediately to High school
        self.at("in illumina sequencing")
        hop_badge(self, badge, 1)

        # Wide flat schematic glass rectangle centered across middle third
        glass = glass_plate(center=(0.0, -0.35, 0), width=11.2, height=3.1, label=None)
        glass.rect.set_stroke(GLASS_COL, width=3.2).set_fill(GLASS_COL, opacity=0.12)
        self.play(FadeIn(glass), run_time=0.55)

        # Before 'spot': slide well-separated short blue pieces onto distinct spots
        # each anchored by a small plain gray rectangular end (NO jargon label)
        # Non-crossing paths: each piece stays in its own lane on the glass.
        spot_positions = [
            np.array([-3.10, 0.05, 0]),
            np.array([3.10, -0.25, 0]),
            np.array([-0.15, -1.20, 0]),
            np.array([0.10, 0.68, 0]),
        ]
        anchored = VGroup()
        for i, p in enumerate(pieces_init):
            dt = dock_tag(p.get_left() + LEFT * 0.13, w=0.18, h=0.34)
            anchored.add(VGroup(dt, p))
        self.play(*[FadeIn(a[0]) for a in anchored], run_time=0.25)
        self.play(*[a.animate.move_to(spot_positions[i]) for i, a in enumerate(anchored)],
                  run_time=1.05)

        # Cue: held at its own spot -> gently ring two separated spots with pale outlines
        self.at("held at its own spot")
        ring1 = RoundedRectangle(corner_radius=0.20, width=3.35, height=0.88,
                                 stroke_color=REF_IVORY, stroke_width=3.2,
                                 fill_opacity=0.0).move_to(anchored[0].get_center())
        ring2 = RoundedRectangle(corner_radius=0.20, width=3.35, height=0.88,
                                 stroke_color=REF_IVORY, stroke_width=3.2,
                                 fill_opacity=0.0).move_to(anchored[1].get_center())
        ring1.layout_ok = True
        ring2.layout_ok = True
        self.play(Create(ring1), Create(ring2), run_time=0.65)
        self.play(ring1.animate.scale(1.06), ring2.animate.scale(1.06),
                  rate_func=there_and_back, run_time=0.85)

        # Cue: copied into a cluster -> zoom into left-center spot, keep smaller neighbor on right-center
        self.at("copied into a cluster")
        glass_zoom = glass_plate(center=(0.0, -0.35, 0), width=11.6, height=4.1, label=None)

        cl_copies = VGroup()
        for i in range(4):
            y = 0.65 - i * 0.64
            row = dna_strip("ATGCTA", center=(-2.35, y, 0), tile_w=0.52, tile_h=0.46,
                            color=DNA_BLUE, font_size=24, gap=0.04)
            dt = dock_tag(row.get_left() + LEFT * 0.16, w=0.20, h=0.40)
            cl_copies.add(VGroup(dt, row))

        nb_copies = VGroup()
        for i in range(3):
            y = 0.20 - i * 0.48
            row = dna_strip("GCTACG", center=(3.35, y, 0), tile_w=0.38, tile_h=0.34,
                            color=DNA_BLUE, font_size=22, gap=0.03)
            dt = dock_tag(row.get_left() + LEFT * 0.12, w=0.16, h=0.30)
            nb_copies.add(VGroup(dt, row))

        brace = Brace(cl_copies, RIGHT, buff=0.18, color=TEXT)
        cl_lbl = T("cluster", size=30, color=TEXT, weight=BOLD).next_to(brace, RIGHT, buff=0.16)

        self.play(
            FadeOut(ring1), FadeOut(ring2),
            FadeOut(anchored[2]), FadeOut(anchored[3]),
            Transform(glass, glass_zoom),
            ReplacementTransform(anchored[0], cl_copies[0]),
            ReplacementTransform(anchored[1], nb_copies[0]),
            run_time=0.80,
        )
        self.play(
            LaggedStart(*[FadeIn(cl_copies[i], shift=DOWN * 0.14) for i in range(1, 4)], lag_ratio=0.13),
            LaggedStart(*[FadeIn(nb_copies[i], shift=DOWN * 0.10) for i in range(1, 3)], lag_ratio=0.13),
            run_time=0.95,
        )
        self.play(Create(brace), FadeIn(cl_lbl), run_time=0.45)
        self.finish()


# =============================================================================
# S04: HIGH SCHOOL — ADD ONE BLOCKED BASE
# =============================================================================
class S04HsAdd(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Two well-separated clusters (2 copies each for crisp spacing & zero collisions!)
        def make_cluster(tmpl_seq, start_seq, y_top, label_text, show_enz_lbl=False):
            grp = VGroup()
            rows = []
            for i in range(2):
                y = y_top - i * 1.15
                t_strip = dna_strip(tmpl_seq, center=(0.15, y, 0), tile_w=0.56, tile_h=0.40,
                                    color=DNA_BLUE, font_size=24, gap=0.05)
                dt = dock_tag(t_strip.get_left() + LEFT * 0.15, w=0.20, h=0.38)
                s_strip = dna_strip(start_seq,
                                    center=[t_strip.tiles[0].get_center()[0], y - 0.52, 0],
                                    tile_w=0.56, tile_h=0.38, color=READ_GOLD, font_size=22, gap=0.05)
                # enzyme rides just under the growing end (between the last base and the next slot)
                enz = enzyme_blob([(t_strip.tiles[0].get_center()[0] + t_strip.tiles[1].get_center()[0]) / 2,
                                   y - 0.80, 0], scale=0.55)
                row = VGroup(dt, t_strip, s_strip, enz)
                row.t_strip = t_strip
                row.s_strip = s_strip
                row.enz = enz
                grp.add(row)
                rows.append(row)
            lbl = T(label_text, size=26, color=TEXT, weight=BOLD).next_to(grp, LEFT, buff=0.55)
            grp.add(lbl)
            grp.rows = rows
            return grp

        c1 = make_cluster("ATGCTA", "T", 1.75, "cluster 1", show_enz_lbl=False)
        c2 = make_cluster("GCTACG", "C", -0.85, "cluster 2", show_enz_lbl=False)
        enz_lbl = T("enzyme", size=24, color=TEXT).next_to(c1.rows[0].enz, RIGHT, buff=0.18).shift(UP * 0.1)
        self.add(c1, c2, enz_lbl)

        # Cue: a with t -> clean, spacious base-pair legend with dye dots
        self.at("a with t")
        a_item = VGroup(Dot(radius=0.10, color=DYE_A), T("A", size=26, color=DYE_A, weight=BOLD)).arrange(RIGHT, buff=0.10)
        t_item = VGroup(T("T", size=26, color=DYE_T, weight=BOLD), Dot(radius=0.10, color=DYE_T)).arrange(RIGHT, buff=0.10)
        pair_at = VGroup(a_item, T("—", size=26, color=GREY), t_item).arrange(RIGHT, buff=0.16)

        g_item = VGroup(Dot(radius=0.10, color=DYE_G), T("G", size=26, color=DYE_G, weight=BOLD)).arrange(RIGHT, buff=0.10)
        c_item = VGroup(T("C", size=26, color=DYE_C, weight=BOLD), Dot(radius=0.10, color=DYE_C)).arrange(RIGHT, buff=0.10)
        pair_gc = VGroup(g_item, T("—", size=26, color=GREY), c_item).arrange(RIGHT, buff=0.16)

        legend = VGroup(pair_at, pair_gc).arrange(RIGHT, buff=0.85).move_to([0.35, 3.05, 0])
        self.play(FadeIn(legend, shift=DOWN * 0.1), run_time=0.9)

        # Cue: incoming bases carry -> incoming dye+block tiles glide in from right
        self.at("incoming bases carry")
        in1 = VGroup(*[
            dye_base_tile("A", [r.t_strip.tiles[4].get_center()[0] + 1.45,
                                r.s_strip.get_center()[1], 0],
                          tile_w=0.56, tile_h=0.38, with_dye=True, with_block=True)
            for r in c1.rows
        ])
        in2 = VGroup(*[
            dye_base_tile("G", [r.t_strip.tiles[4].get_center()[0] + 1.45,
                                r.s_strip.get_center()[1], 0],
                          tile_w=0.56, tile_h=0.38, with_dye=True, with_block=True)
            for r in c2.rows
        ])
        blk_lbl = T("block", size=22, color=UNCERTAIN_AMBER, weight=BOLD).next_to(in1[0].block, RIGHT, buff=0.16)
        self.play(FadeIn(in1, shift=LEFT * 0.35), FadeIn(in2, shift=LEFT * 0.35), FadeIn(blk_lbl),
                  run_time=1.3)

        # Cue: stops growth -> base docks at the growing end, enzyme stays; it moves on only after
        self.at("stops growth")
        anims = []
        for i, r in enumerate(c1.rows):
            dest = [r.t_strip.tiles[1].get_center()[0], r.s_strip.get_center()[1], 0]
            anims.append(in1[i].animate.shift(np.array(dest) - in1[i].rect.get_center()))
        for i, r in enumerate(c2.rows):
            dest = [r.t_strip.tiles[1].get_center()[0], r.s_strip.get_center()[1], 0]
            anims.append(in2[i].animate.shift(np.array(dest) - in2[i].rect.get_center()))
        self.play(*anims, FadeOut(blk_lbl, run_time=0.25), FadeOut(enz_lbl, run_time=0.25), run_time=0.95)

        enz_move = []
        for r in (*c1.rows, *c2.rows):
            dx = r.t_strip.tiles[1].get_center()[0] - r.t_strip.tiles[0].get_center()[0]
            enz_move.append(r.enz.animate.shift(np.array([dx, 0, 0])))
        self.play(*enz_move, run_time=0.55)

        # Second tile bounces off crossbar cleanly
        extra_t = dye_base_tile("G", [c1.rows[0].t_strip.tiles[4].get_center()[0] + 1.55,
                                      c1.rows[0].s_strip.get_center()[1], 0],
                                tile_w=0.56, tile_h=0.38, with_dye=True, with_block=True)
        self.play(FadeIn(extra_t), run_time=0.25)
        self.play(extra_t.animate.shift(LEFT * 1.45), run_time=0.5)
        self.play(extra_t.animate.shift(RIGHT * 1.55), FadeOut(extra_t), run_time=0.6)

        # Cue: in step -> clean caption & highlight boxes sized clear of neighboring labels
        self.at("in step")
        hi1 = SurroundingRectangle(VGroup(in1[0].rect, in1[1].rect), color=READ_GOLD,
                                   stroke_width=3.2, buff=0.06)
        hi2 = SurroundingRectangle(VGroup(in2[0].rect, in2[1].rect), color=READ_GOLD,
                                   stroke_width=3.2, buff=0.06)
        step_lbl = caption("All copies stop at the same letter", size=28, color=READ_GOLD, y=-3.2)
        self.play(Create(hi1), Create(hi2), FadeIn(step_lbl), run_time=0.9)
        self.finish()


# =============================================================================
# S05: HIGH SCHOOL — LIGHT, CAMERA, CYCLES
# =============================================================================
class S05HsImage(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        tmpl1 = "TACGT"
        tmpl2 = "GCTAC"
        new1 = [COMP[b] for b in tmpl1[1:]]  # T, G, C, A
        new2 = [COMP[b] for b in tmpl2[1:]]  # G, A, T, G

        def cluster_block(tmpl, start_base, y_center, name_txt):
            rows = VGroup()
            for i in range(2):
                y = y_center + 0.55 - i * 1.05
                t_strip = dna_strip(tmpl, center=(-1.1, y, 0), tile_w=0.48, tile_h=0.38,
                                    color=DNA_BLUE, font_size=22, gap=0.04)
                dt = dock_tag(t_strip.get_left() + LEFT * 0.14, w=0.18, h=0.34)
                primer = dna_strip(start_base,
                                   center=[t_strip.tiles[0].get_center()[0],
                                           t_strip.tiles[0].get_bottom()[1] - 0.36, 0],
                                   tile_w=0.48, tile_h=0.40, color=READ_GOLD,
                                   fill_opacity=0.26, font_size=22, gap=0.04)
                rows.add(VGroup(dt, t_strip, primer))
            lbl = T(name_txt, size=24, color=TEXT, weight=BOLD).next_to(rows, LEFT, buff=0.36)
            g = VGroup(rows, lbl)
            g.rows = rows
            return g

        cl1 = cluster_block(tmpl1, "A", 1.15, "spot 1")
        cl2 = cluster_block(tmpl2, "C", -1.35, "spot 2")

        # Place new dye+block base tiles cleanly BELOW each template row (zero overlap!)
        c1_tiles = VGroup(*[
            dye_base_tile(new1[0], [cl1.rows[i][1].tiles[1].get_center()[0],
                                    cl1.rows[i][1].tiles[1].get_bottom()[1] - 0.36, 0],
                          tile_w=0.48, tile_h=0.40, with_dye=True, with_block=True)
            for i in range(2)
        ])
        c2_tiles = VGroup(*[
            dye_base_tile(new2[0], [cl2.rows[i][1].tiles[1].get_center()[0],
                                    cl2.rows[i][1].tiles[1].get_bottom()[1] - 0.36, 0],
                          tile_w=0.48, tile_h=0.40, with_dye=True, with_block=True)
            for i in range(2)
        ])

        cam_body = RoundedRectangle(corner_radius=0.10, width=0.86, height=0.64,
                                    stroke_color=TEXT, stroke_width=2.8,
                                    fill_color=GREY, fill_opacity=0.28)
        cam_lens = Circle(radius=0.19, stroke_color=TEXT, stroke_width=2.6,
                          fill_color=BG, fill_opacity=0.8).move_to(cam_body)
        cam = VGroup(cam_body, cam_lens).move_to([5.45, -0.1, 0])
        cam_lbl = T("camera", size=22, color=GREY).next_to(cam, DOWN, buff=0.14)

        read1_frame = RoundedRectangle(corner_radius=0.08, width=2.4, height=0.62,
                                       stroke_color=READ_GOLD, stroke_width=2.6,
                                       fill_color=READ_GOLD, fill_opacity=0.12).move_to([2.65, 1.0, 0])
        read2_frame = RoundedRectangle(corner_radius=0.08, width=2.4, height=0.62,
                                       stroke_color=READ_GOLD, stroke_width=2.6,
                                       fill_color=READ_GOLD, fill_opacity=0.12).move_to([2.65, -1.5, 0])

        self.add(cl1, cl2, c1_tiles, c2_tiles, read1_frame, read2_frame, cam, cam_lbl)

        # Cue: under light -> excitation wash & glow
        self.at("under light")
        beam = Rectangle(width=3.6, height=5.0, stroke_width=0,
                         fill_color=TEXT, fill_opacity=0.14).move_to([-1.05, -0.15, 0])
        glow1 = RoundedRectangle(corner_radius=0.25, width=3.3, height=2.0,
                                 stroke_color=DYE_COLOR[new1[0]], stroke_width=4.0,
                                 fill_color=DYE_COLOR[new1[0]], fill_opacity=0.28).move_to(
            VGroup(cl1.rows, c1_tiles).get_center()
        )
        glow2 = RoundedRectangle(corner_radius=0.25, width=3.3, height=2.0,
                                 stroke_color=DYE_COLOR[new2[0]], stroke_width=4.0,
                                 fill_color=DYE_COLOR[new2[0]], fill_opacity=0.28).move_to(
            VGroup(cl2.rows, c2_tiles).get_center()
        )
        self.play(FadeIn(beam, run_time=0.35), FadeIn(glow1), FadeIn(glow2), run_time=0.9)

        # Cue: camera to see -> flash and record letter 1
        self.at("camera to see")
        flash = Circle(radius=0.38, stroke_color=GOLD, stroke_width=4.5).move_to(cam_lens.get_center())
        r1_letters = VGroup()
        r2_letters = VGroup()

        def letter_at(frame, ch, idx):
            x = frame.get_left()[0] + 0.42 + idx * 0.62
            return M(ch, size=30, color=READ_GOLD, weight=BOLD).move_to([x, frame.get_center()[1], 0])

        l1_0 = letter_at(read1_frame, new1[0], 0)
        l2_0 = letter_at(read2_frame, new2[0], 0)
        r1_letters.add(l1_0)
        r2_letters.add(l2_0)
        self.play(Create(flash), FadeIn(l1_0, shift=RIGHT * 0.2), FadeIn(l2_0, shift=RIGHT * 0.2),
                  run_time=0.75)
        self.play(FadeOut(flash), FadeOut(glow1), FadeOut(glow2), FadeOut(beam), run_time=0.55)

        # Cue: removing die -> lift off dye & block (docking tags stay!)
        self.at("removing die")
        lift = []
        for tg in (c1_tiles, c2_tiles):
            for tile in tg:
                if tile.dye is not None:
                    lift.append(tile.dye.animate.shift(UP * 0.26).set_opacity(0))
                if tile.block is not None:
                    lift.append(tile.block.animate.shift(RIGHT * 0.28).set_opacity(0))
                lift.append(tile.rect.animate.set_stroke(READ_GOLD, width=2.4).set_fill(READ_GOLD, opacity=0.22))
        self.play(*lift, run_time=1.0)

        # Cue: each cycle adds -> 2 more full cycles (new tile + dye/block + sweep + flash + lift)
        self.at("each cycle adds")
        for cyc in range(1, 3):
            nxt1 = new1[cyc]
            nxt2 = new2[cyc]
            col_idx = cyc + 1
            new_c1 = VGroup(*[
                dye_base_tile(nxt1, [cl1.rows[i][1].tiles[col_idx].get_center()[0],
                                     cl1.rows[i][1].tiles[col_idx].get_bottom()[1] - 0.36, 0],
                              tile_w=0.48, tile_h=0.40, with_dye=True, with_block=True)
                for i in range(2)
            ])
            new_c2 = VGroup(*[
                dye_base_tile(nxt2, [cl2.rows[i][1].tiles[col_idx].get_center()[0],
                                     cl2.rows[i][1].tiles[col_idx].get_bottom()[1] - 0.36, 0],
                              tile_w=0.48, tile_h=0.40, with_dye=True, with_block=True)
                for i in range(2)
            ])
            c1_tiles.add(*new_c1)
            c2_tiles.add(*new_c2)
            self.play(FadeIn(new_c1, shift=LEFT * 0.2), FadeIn(new_c2, shift=LEFT * 0.2), run_time=0.35)

            g1_glow = RoundedRectangle(corner_radius=0.25, width=3.3, height=2.0,
                                       stroke_color=DYE_COLOR[nxt1], stroke_width=3.8,
                                       fill_color=DYE_COLOR[nxt1], fill_opacity=0.25).move_to(
                VGroup(cl1.rows, c1_tiles).get_center()
            )
            g2_glow = RoundedRectangle(corner_radius=0.25, width=3.3, height=2.0,
                                       stroke_color=DYE_COLOR[nxt2], stroke_width=3.8,
                                       fill_color=DYE_COLOR[nxt2], fill_opacity=0.25).move_to(
                VGroup(cl2.rows, c2_tiles).get_center()
            )
            cyc_beam = Rectangle(width=3.6, height=5.0, stroke_width=0,
                                 fill_color=TEXT, fill_opacity=0.14).move_to([-1.05, -0.15, 0])
            cyc_flash = Circle(radius=0.38, stroke_color=GOLD, stroke_width=4.5).move_to(cam_lens.get_center())
            new_l1 = letter_at(read1_frame, nxt1, cyc)
            new_l2 = letter_at(read2_frame, nxt2, cyc)
            r1_letters.add(new_l1)
            r2_letters.add(new_l2)
            self.play(FadeIn(cyc_beam, run_time=0.25), FadeIn(g1_glow), FadeIn(g2_glow), run_time=0.40)
            self.play(Create(cyc_flash), FadeIn(new_l1, scale=1.15), FadeIn(new_l2, scale=1.15), run_time=0.45)
            self.play(FadeOut(cyc_flash), FadeOut(g1_glow), FadeOut(g2_glow), FadeOut(cyc_beam), run_time=0.35)

            cyc_lift = []
            for tg in (new_c1, new_c2):
                for tile in tg:
                    if tile.dye is not None:
                        cyc_lift.append(tile.dye.animate.shift(UP * 0.26).set_opacity(0))
                    if tile.block is not None:
                        cyc_lift.append(tile.block.animate.shift(RIGHT * 0.28).set_opacity(0))
                    cyc_lift.append(
                        tile.rect.animate.set_stroke(READ_GOLD, width=2.4).set_fill(READ_GOLD, opacity=0.22)
                    )
            self.play(*cyc_lift, run_time=0.50)

        read_lbl = T("read", size=28, color=READ_GOLD, weight=BOLD).next_to(read1_frame, UP, buff=0.18)
        self.play(FadeIn(read_lbl), run_time=0.55)
        self.finish()


# =============================================================================
# S07: COLLEGE — PLACE & COMPARE READS
# =============================================================================
class S07ColPlace(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # starts High school, hops to College
        tag = scope_tag("schematic")
        self.add(badge, tag)

        r_a = dna_strip("ATGCTAG", center=(-1.55, 0.35, 0), tile_w=0.50, tile_h=0.46,
                        color=READ_GOLD, font_size=24)
        r_b = dna_strip("CTAGCAT", center=(2.25, -0.35, 0), tile_w=0.50, tile_h=0.46,
                        color=READ_GOLD, font_size=24)
        self.add(r_a, r_b)

        # Cue: where do the -> Hex hops to College as reads slide to center
        self.at("where do the")
        hop_badge(self, badge, 2)
        self.play(r_a.animate.move_to([-1.25, 0.40, 0]),
                  r_b.animate.move_to([1.95, -0.45, 0]),
                  run_time=0.70)

        # Cue: overlapping reads can join -> slide horizontally so CTAG snaps into register, merge, fade out
        self.at("overlapping reads can join")
        self.play(
            r_a.animate.move_to([-0.36, 0.42, 0]),
            r_b.animate.move_to([1.26, -0.42, 0]),
            run_time=0.60,
        )
        ov_hi1 = SurroundingRectangle(r_a.tiles[3:], color=REF_IVORY, stroke_width=3.0, buff=0.05)
        ov_hi2 = SurroundingRectangle(r_b.tiles[:4], color=REF_IVORY, stroke_width=3.0, buff=0.05)
        self.play(Create(ov_hi1), Create(ov_hi2), run_time=0.30)

        merged = dna_strip("ATGCTAGCAT", center=(0.45, 0.0, 0), tile_w=0.52, tile_h=0.48,
                           color=READ_GOLD, font_size=26)
        self.play(FadeOut(ov_hi1), FadeOut(ov_hi2), run_time=0.18)
        self.play(
            r_a.animate.move_to([-0.36, 0.0, 0]),
            r_b.animate.move_to([1.26, 0.0, 0]),
            FadeOut(r_a), FadeOut(r_b),
            FadeIn(merged),
            run_time=0.42,
        )
        self.remove(r_a, r_b)

        # Cue: or line up against -> fade merged strip, build clean 12-letter pileup readout
        self.at("or line up against")
        self.play(FadeOut(merged), run_time=0.30)

        tw, th, gap = 0.64, 0.56, 0.05
        pitch = tw + gap
        ref_seq = "ATGCTAGCATGC"
        ref_strip = dna_strip(ref_seq, center=(0.95, 0.92, 0), tile_w=tw, tile_h=th,
                              color=REF_IVORY, fill_opacity=0.28, font_size=28, gap=gap)
        ref_lbl = T("reference", size=28, color=REF_IVORY, weight=BOLD).next_to(
            ref_strip, LEFT, buff=0.32
        )

        # Helper to add subtle pointed right directional end showing independent molecules
        def add_direction_tip(strip, col=READ_GOLD):
            last = strip.tiles[-1]
            rx = last.get_right()[0] + 0.02
            cy = last.get_center()[1]
            tip = Polygon(
                [rx, cy + th * 0.44, 0],
                [rx + 0.16, cy, 0],
                [rx, cy - th * 0.44, 0],
                stroke_color=col, stroke_width=2.2,
                fill_color=col, fill_opacity=0.26,
            )
            tip.layout_ok = True
            return VGroup(strip, tip)

        def read_cx(start_idx, n_len):
            return (ref_strip.tiles[start_idx].get_center()[0]
                    + ref_strip.tiles[start_idx + n_len - 1].get_center()[0]) / 2

        # 3 staggered 7-letter reads aligned tile-for-tile under ref_seq:
        # Read 1 (0..6): ATGCTAG
        r1_strip = dna_strip("ATGCTAG", center=[read_cx(0, 7), -0.05, 0],
                             tile_w=tw, tile_h=th * 0.92, color=READ_GOLD, font_size=27, gap=gap)
        # Read 2 (2..8): GCTGGCA -> G at local idx 3 sits under ref[5] == 'A' (amber outline)
        r2_strip = dna_strip("GCTGGCA", center=[read_cx(2, 7), -0.92, 0],
                             tile_w=tw, tile_h=th * 0.92, color=READ_GOLD, font_size=27, gap=gap,
                             highlight_idx=3, highlight_color=UNCERTAIN_AMBER)
        # Read 3 (5..11): AGCATGC
        r3_strip = dna_strip("AGCATGC", center=[read_cx(5, 7), -1.79, 0],
                             tile_w=tw, tile_h=th * 0.92, color=READ_GOLD, font_size=27, gap=gap)

        r1 = add_direction_tip(r1_strip)
        r2 = add_direction_tip(r2_strip)
        r3 = add_direction_tip(r3_strip)

        # Slide each read in from left/right until letters match the column above
        r1_dest, r2_dest, r3_dest = r1.get_center().copy(), r2.get_center().copy(), r3.get_center().copy()
        r1.shift(LEFT * 1.4)
        r2.shift(RIGHT * 1.4)
        r3.shift(RIGHT * 1.1)

        self.play(FadeIn(ref_strip), FadeIn(ref_lbl), run_time=0.55)
        self.play(
            FadeIn(r1), r1.animate.move_to(r1_dest),
            run_time=0.55,
        )
        self.play(
            FadeIn(r2), r2.animate.move_to(r2_dest),
            FadeIn(r3), r3.animate.move_to(r3_dest),
            run_time=0.65,
        )

        # Cue: where surrounding letters match -> highlight matching flanking letters around mismatch
        self.at("where surrounding letters match")
        flank_left = SurroundingRectangle(r2_strip.tiles[:3], color=REF_IVORY,
                                          stroke_width=3.2, buff=0.05)
        flank_right = SurroundingRectangle(r2_strip.tiles[4:], color=REF_IVORY,
                                           stroke_width=3.2, buff=0.05)
        self.play(Create(flank_left), Create(flank_right), run_time=0.55)

        # Cue: when one differs -> pulse amber outline once; keep G unchanged, no production note!
        self.at("when one differs")
        mis_group = VGroup(r2_strip.tiles[3], r2_strip.letters[3])
        self.play(
            mis_group.animate.scale(1.22),
            r2_strip.tiles[3].animate.set_fill(UNCERTAIN_AMBER, opacity=0.48).set_stroke(
                UNCERTAIN_AMBER, width=5.2
            ),
            rate_func=there_and_back,
            run_time=0.95,
        )
        self.finish()


# =============================================================================
# S08: COLLEGE — PREDICT
# =============================================================================
class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        stacks = build_predict_stacks(include_question=False)
        self.add(badge, tag, stacks.ref_s1, stacks.ref_s2, stacks.ref_tag, stacks.lbl1, stacks.lbl2)

        # Reveal the 5 independent fragments progressively across the opening sentence
        self.play(
            LaggedStart(*[
                AnimationGroup(FadeIn(stacks.s1_rows[i], shift=RIGHT * 0.12),
                               FadeIn(stacks.s2_rows[i], shift=RIGHT * 0.12))
                for i in range(5)
            ], lag_ratio=0.18),
            run_time=2.6,
        )

        # Cue: at the first -> comparison-column guide + pulse the single G row & tile in Site 1
        self.at("at the first")
        col1_guide = SurroundingRectangle(
            VGroup(stacks.ref_s1.tiles[3], stacks.s1_site_tiles),
            color=REF_IVORY, stroke_width=2.8, buff=0.07,
        )
        col1_guide.layout_ok = True
        self.play(Create(col1_guide), run_time=0.45)
        self.play(
            stacks.s1_rows[1].animate.scale(1.05),
            stacks.s1_site_tiles[1].animate.scale(1.14),
            rate_func=there_and_back,
            run_time=1.05,
        )

        # Cue: at the second -> comparison-column guide + pulse the 4 G rows & tiles in Site 2
        self.at("at the second")
        col2_guide = SurroundingRectangle(
            VGroup(stacks.ref_s2.tiles[3], stacks.s2_site_tiles),
            color=REF_IVORY, stroke_width=2.8, buff=0.07,
        )
        col2_guide.layout_ok = True
        self.play(Create(col2_guide), run_time=0.45)
        for i in (0, 1, 3, 4):
            self.play(
                stacks.s2_rows[i].animate.scale(1.04),
                stacks.s2_site_tiles[i].animate.scale(1.10),
                rate_func=there_and_back,
                run_time=0.40,
            )
        self.play(
            *[stacks.s2_site_tiles[i].animate.scale(1.12) for i in (0, 1, 3, 4)],
            rate_func=there_and_back,
            run_time=0.55,
        )

        # Cue: which site -> show question card
        self.at("which site")
        q = question_card("Which site more likely holds a real DNA change?", y=-3.12, size=28)
        self.play(FadeIn(q, shift=UP * 0.12), run_time=0.7)
        self.finish()


# =============================================================================
# S09: SILENT PREDICT PAUSE
# =============================================================================
class S09Pause(PredictPause):
    QUESTION = "Which site more likely holds a real DNA change?"
    CARD = {"y": -3.12, "size": 28, "max_w": 9.6, "left": -5.8}
    RING_AT = (5.9, -2.0, 0)
    SECONDS = 4.5

    def backdrop(self):
        return VGroup(level_badge(2), scope_tag("schematic"), build_predict_stacks(include_question=False))


# =============================================================================
# S10: COLLEGE — ANSWER
# =============================================================================
class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        stacks = build_predict_stacks(include_question=False)
        self.add(badge, tag, stacks)

        # Cue: the second site -> outline Site 2's stack
        self.at("the second site")
        s2_box = SurroundingRectangle(stacks.s2_rows, color=TEAL, stroke_width=3.8, buff=0.16)
        self.play(Create(s2_box), run_time=0.75)

        # Cue: one read -> highlight only the single G in Site 1 with amber ?
        self.at("one read")
        g_tile = stacks.s1_site_tiles[1]
        q_mark = T("?", size=38, color=UNCERTAIN_AMBER, weight=BOLD).next_to(stacks.s1_rows[1], RIGHT, buff=0.22)
        self.play(g_tile.animate.scale(1.12), FadeIn(q_mark, scale=0.8),
                  rate_func=there_and_back, run_time=0.9)
        q_mark.set_opacity(1.0)
        self.add(q_mark)

        # Cue: four independent reads -> pulse the four G tiles individually
        self.at("four independent reads")
        for i in (0, 1, 3, 4):
            self.play(stacks.s2_site_tiles[i].animate.scale(1.14),
                      rate_func=there_and_back, run_time=0.45)

        # Cue: called a variant -> label 'variant?' next to the reference A in Site 2
        self.at("called a variant")
        ref_a_box = SurroundingRectangle(stacks.ref_s2.tiles[3], color=READ_GOLD,
                                         stroke_width=3.6, buff=0.05)
        ref_a_box.layout_ok = True
        var_lbl = T("variant?", size=28, color=READ_GOLD, weight=BOLD).next_to(
            stacks.ref_s2, RIGHT, buff=0.22
        )
        if var_lbl.get_right()[0] > 6.22:
            var_lbl.shift(LEFT * (var_lbl.get_right()[0] - 6.22))
        self.play(Create(ref_a_box), FadeIn(var_lbl, shift=LEFT * 0.10), run_time=0.7)
        self.finish()


# =============================================================================
# S11: GRADUATE — CONTROLS
# =============================================================================
class S11GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # starts College, hops to Graduate
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Subtle vertical divider separating the two spacious control panels
        divider = Line([0.0, 2.25, 0], [0.0, -2.95, 0], color=GLASS_COL, stroke_width=2.2)

        # Cue: two controls check -> Hex hops to Graduate, clear screen into two side-by-side panels
        self.at("two controls check")
        hop_badge(self, badge, 3)

        # Left half header + tube
        left_hdr = T("Known DNA", size=30, color=TEXT, weight=BOLD).move_to([-2.95, 1.32, 0])
        known_tube = sample_tube(center=(-2.95, 0.22, 0), height=1.55, width=0.72,
                                 liquid_color=DNA_BLUE, label=None)

        # Right half header + empty tube (starts dimmed with overlay, preserving tile opacities)
        right_hdr = T("Blank", size=30, color=TEXT, weight=BOLD).move_to([2.95, 1.32, 0])
        blank_tube = sample_tube(center=(2.95, 0.22, 0), height=1.55, width=0.72,
                                 empty=True, label=None)
        right_top = VGroup(right_hdr, blank_tube)
        dim_right = Rectangle(width=5.6, height=4.4, stroke_width=0,
                              fill_color=BG, fill_opacity=0.64).move_to([2.95, -0.55, 0])
        dim_left = Rectangle(width=5.8, height=5.0, stroke_width=0,
                             fill_color=BG, fill_opacity=0.58).move_to([-3.0, -0.80, 0])
        dim_right.layout_ok = True
        dim_left.layout_ok = True

        self.play(Create(divider), FadeIn(left_hdr), FadeIn(known_tube),
                  FadeIn(right_top), FadeIn(dim_right),
                  run_time=0.75)

        # Cue: a known dna sample -> neat mini read-pileup panel in left half
        self.at("a known dna sample")
        tw, th, gap = 0.62, 0.46, 0.05
        exp_lbl = T("expected", size=24, color=REF_IVORY, weight=BOLD).move_to([-2.95, -0.78, 0])
        exp_strip = dna_strip("CTAGC", center=(-2.95, -1.26, 0), tile_w=tw, tile_h=th,
                              color=REF_IVORY, fill_opacity=0.28, font_size=26, gap=gap)
        exp_strip.tiles[2].set_stroke(TEXT, width=3.8).set_fill(REF_IVORY, opacity=0.40)

        r1 = dna_strip("CTAGC", center=(-2.95, -1.84, 0), tile_w=tw, tile_h=th * 0.90,
                       color=READ_GOLD, font_size=25, gap=gap)
        r2 = dna_strip("CTAGC", center=(-2.95, -2.36, 0), tile_w=tw, tile_h=th * 0.90,
                       color=READ_GOLD, font_size=25, gap=gap)
        r3 = dna_strip("CTAGC", center=(-2.95, -2.88, 0), tile_w=tw, tile_h=th * 0.90,
                       color=READ_GOLD, font_size=25, gap=gap)

        self.play(FadeIn(exp_lbl), FadeIn(exp_strip), run_time=0.55)
        self.play(
            LaggedStart(FadeIn(r1, shift=UP * 0.10), FadeIn(r2, shift=UP * 0.10),
                        FadeIn(r3, shift=UP * 0.10), lag_ratio=0.16),
            run_time=0.95,
        )

        # Cue: unexpected letters flag errors -> switch A->G in r3, amber outline + "Error?" tag
        self.at("unexpected letters flag errors")
        err_r3 = dna_strip("CTGGC", center=(-2.95, -2.88, 0), tile_w=tw, tile_h=th * 0.90,
                           color=READ_GOLD, font_size=25, gap=gap,
                           highlight_idx=2, highlight_color=UNCERTAIN_AMBER)
        err_lbl = T("Error?", size=25, color=UNCERTAIN_AMBER, weight=BOLD).next_to(
            err_r3, RIGHT, buff=0.18
        )
        self.play(ReplacementTransform(r3, err_r3), FadeIn(err_lbl), run_time=0.70)

        # Dim left panel slightly (via overlay so tile opacities stay exact), bring right half full bright
        self.at("a blank with no dna")
        panel = RoundedRectangle(corner_radius=0.14, width=4.35, height=1.65,
                                 stroke_color=GREY, stroke_width=2.6,
                                 fill_color=BG, fill_opacity=0.65).move_to([2.95, -1.78, 0])
        panel_lbl = T("no sample reads", size=26, color=GREY).move_to(panel)
        self.play(
            FadeIn(dim_left),
            FadeOut(dim_right),
            FadeIn(panel), FadeIn(panel_lbl),
            run_time=0.75,
        )

        # Cue: any reads there suggest contamination -> stray blue piece drifts into empty tube,
        # transforms into lone gold read strip outlined brightly in amber labeled "Contamination?"
        self.at("any reads there suggest contamination")
        tube_x = blank_tube[0].get_center()[0]
        tube_top_y = blank_tube[1].get_top()[1]
        tube_mid_y = blank_tube[0].get_center()[1]
        stray = dna_strip("CTGAT", center=(tube_x + 1.35, tube_top_y + 0.15, 0),
                          tile_w=0.14, tile_h=0.14, color=DNA_BLUE, show_letters=False, gap=0.015)
        self.play(FadeIn(stray), run_time=0.20)
        self.play(stray.animate(path_arc=-0.6).move_to([tube_x, tube_mid_y, 0]), run_time=0.60)
        self.play(FadeOut(stray), FadeOut(panel_lbl), run_time=0.22)
        self.remove(panel_lbl)

        contam_read = dna_strip("CTGAT", center=panel.get_center(), tile_w=0.62, tile_h=0.50,
                                color=READ_GOLD, font_size=26, gap=0.05)
        contam_box = SurroundingRectangle(contam_read, color=UNCERTAIN_AMBER,
                                          stroke_width=3.8, buff=0.07)
        contam_lbl = T("Contamination?", size=26, color=UNCERTAIN_AMBER, weight=BOLD).next_to(
            panel, DOWN, buff=0.22
        )
        self.play(
            FadeIn(contam_read),
            Create(contam_box),
            FadeIn(contam_lbl),
            run_time=0.55,
        )

        # End with both completed control panels clearly visible side by side
        self.play(FadeOut(dim_left), run_time=0.55)
        self.finish()


# =============================================================================
# S12: GRADUATE — LIMITS
# =============================================================================
class S12GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Single continuous 14-letter IVORY reference bar:
        # 2 flank (CG) + 4 repeat (ATGC) + 2 middle (TA) + 4 repeat (ATGC) + 2 flank (GT)
        tw, th, gap = 0.72, 0.62, 0.06
        ref_seq = "CGATGCTAATGCGT"
        ref = dna_strip(ref_seq, center=(0.0, -0.35, 0), tile_w=tw, tile_h=th,
                        color=REF_IVORY, fill_opacity=0.22, font_size=30, gap=gap)

        # Tint both 4-letter repeat blocks slightly warmer ivory
        for idx in (2, 3, 4, 5, 8, 9, 10, 11):
            ref.tiles[idx].set_fill("#F5E2B8", opacity=0.36).set_stroke("#F5E2B8", width=3.2)

        rep1_tiles = ref.tiles[2:6]
        rep2_tiles = ref.tiles[8:12]
        br1 = Brace(rep1_tiles, UP, buff=0.14, color=REF_IVORY)
        br2 = Brace(rep2_tiles, UP, buff=0.14, color=REF_IVORY)
        lbl1 = T("repeat", size=26, color=REF_IVORY, weight=BOLD).next_to(br1, UP, buff=0.10)
        lbl2 = T("repeat", size=26, color=REF_IVORY, weight=BOLD).next_to(br2, UP, buff=0.10)

        self.play(FadeIn(ref), run_time=0.65)
        self.play(Create(br1), Create(br2), FadeIn(lbl1), FadeIn(lbl2), run_time=0.55)

        rep1_cx = rep1_tiles.get_center()[0]
        rep2_cx = rep2_tiles.get_center()[0]
        dock_y = -1.18

        # Cue: a short read wholly inside -> bring one 4-letter GOLD read down from above
        self.at("a short read wholly inside")
        short_r = dna_strip("ATGC", center=(rep1_cx, 1.85, 0), tile_w=tw, tile_h=th * 0.90,
                            color=READ_GOLD, font_size=28, gap=gap)
        self.play(FadeIn(short_r, shift=DOWN * 0.25), run_time=0.45)
        self.play(short_r.animate.move_to([rep1_cx, dock_y, 0]), run_time=0.75)

        # Cue: fits every copy equally -> slide back and forth between both repeat blocks,
        # outlining BOTH repeat sites in AMBER with small amber '?' above each
        self.at("fits every copy equally")
        amb1 = SurroundingRectangle(rep1_tiles, color=UNCERTAIN_AMBER, stroke_width=4.0, buff=0.06)
        amb2 = SurroundingRectangle(rep2_tiles, color=UNCERTAIN_AMBER, stroke_width=4.0, buff=0.06)
        q1 = T("?", size=30, color=UNCERTAIN_AMBER, weight=BOLD).next_to(lbl1, RIGHT, buff=0.12)
        q2 = T("?", size=30, color=UNCERTAIN_AMBER, weight=BOLD).next_to(lbl2, RIGHT, buff=0.12)
        self.play(Create(amb1), Create(amb2), FadeIn(q1), FadeIn(q2), run_time=0.40)
        self.play(short_r.animate.move_to([rep2_cx, dock_y, 0]), run_time=0.68)
        self.play(short_r.animate.move_to([rep1_cx, dock_y, 0]), run_time=0.62)

        # Cue: so more such reads -> drop 3 identical short GOLD reads hovering uncertainly
        self.at("so more such reads")
        hover_reads = VGroup(
            dna_strip("ATGC", center=(-0.4, 2.55, 0), tile_w=tw * 0.88, tile_h=th * 0.72,
                      color=READ_GOLD, font_size=24, gap=gap * 0.88),
            dna_strip("ATGC", center=(0.45, 1.98, 0), tile_w=tw * 0.88, tile_h=th * 0.72,
                      color=READ_GOLD, font_size=24, gap=gap * 0.88),
            dna_strip("ATGC", center=(-0.1, 1.40, 0), tile_w=tw * 0.88, tile_h=th * 0.72,
                      color=READ_GOLD, font_size=24, gap=gap * 0.88),
        )
        hover_start = [h.get_center() + UP * 0.75 for h in hover_reads]
        for h, st in zip(hover_reads, hover_start):
            h.move_to(st)
        self.play(
            LaggedStart(*[
                AnimationGroup(FadeIn(h), h.animate.shift(DOWN * 0.75))
                for h in hover_reads
            ], lag_ratio=0.16),
            run_time=0.85,
        )
        self.play(
            hover_reads[0].animate.shift(LEFT * 0.75),
            hover_reads[1].animate.shift(RIGHT * 0.75),
            hover_reads[2].animate.shift(LEFT * 0.35),
            rate_func=there_and_back,
            run_time=0.95,
        )
        self.finish()


# =============================================================================
# S13: GRADUATE — WHAT IT ENABLED
# =============================================================================
class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Zoomed-out horizontal IVORY whole-genome reference ribbon spanning left to right
        ref_ribbon = RoundedRectangle(corner_radius=0.06, width=11.4, height=0.28,
                                      stroke_color=REF_IVORY, stroke_width=2.0,
                                      fill_color=REF_IVORY, fill_opacity=0.72).move_to([0.0, 1.15, 0])
        rng = np.random.default_rng(7)
        pileup = VGroup()
        for row in range(6):
            y = 0.78 - row * 0.14
            x = -5.65 + rng.uniform(0.0, 0.25)
            while x < 5.35:
                w = float(rng.uniform(0.45, 0.95))
                if x + w > 5.65:
                    w = 5.65 - x
                if w > 0.22:
                    bar = Rectangle(width=w, height=0.09, stroke_width=0,
                                    fill_color=READ_GOLD, fill_opacity=float(rng.uniform(0.50, 0.80)))
                    bar.move_to([x + w / 2, y, 0])
                    pileup.add(bar)
                x += w + float(rng.uniform(0.08, 0.22))

        genome_grp = VGroup(ref_ribbon, pileup)
        self.play(FadeIn(genome_grp), run_time=0.70)

        # Cue: find DNA variants -> highlight narrow column near center with zoom lines
        # opening into clean mini stack of plain GOLD bars with 4 staggered reads sharing amber G
        self.at("find dna variants")
        col_hi = Rectangle(width=0.34, height=1.22, stroke_color=UNCERTAIN_AMBER,
                           stroke_width=3.2, fill_color=UNCERTAIN_AMBER,
                           fill_opacity=0.18).move_to([0.0, 0.65, 0])
        z_left = Line(col_hi.get_corner(DL), [-2.55, -0.58, 0],
                      color=UNCERTAIN_AMBER, stroke_width=2.4)
        z_right = Line(col_hi.get_corner(DR), [2.55, -0.58, 0],
                       color=UNCERTAIN_AMBER, stroke_width=2.4)

        # Clean zoomed mini stack: plain gold bars + 1 large amber-outlined G on 4 staggered reads
        stack_box = RoundedRectangle(corner_radius=0.14, width=5.1, height=2.55,
                                     stroke_color=GLASS_COL, stroke_width=2.4,
                                     fill_color=BG, fill_opacity=0.92).move_to([0.0, -1.85, 0])
        offsets = [-0.55, 0.35, -0.20, 0.50]
        mini_rows = VGroup()
        for i, dx in enumerate(offsets):
            ry = -0.98 - i * 0.56
            bar = RoundedRectangle(corner_radius=0.06, width=3.2, height=0.36,
                                   stroke_color=READ_GOLD, stroke_width=2.2,
                                   fill_color=READ_GOLD, fill_opacity=0.28).move_to([dx, ry, 0])
            bar.layout_ok = True
            g_bg = RoundedRectangle(corner_radius=0.05, width=0.46, height=0.40,
                                    stroke_width=0, fill_color=BG, fill_opacity=1.0).move_to([0.0, ry, 0])
            g_tile = RoundedRectangle(corner_radius=0.05, width=0.46, height=0.40,
                                      stroke_color=UNCERTAIN_AMBER, stroke_width=3.6,
                                      fill_color=UNCERTAIN_AMBER, fill_opacity=0.38).move_to([0.0, ry, 0])
            g_lbl = M("G", size=26, color=UNCERTAIN_AMBER).move_to(g_tile)
            mini_rows.add(VGroup(bar, g_bg, g_tile, g_lbl))

        zoom_grp = VGroup(col_hi, z_left, z_right, stack_box, mini_rows)
        self.play(Create(col_hi), Create(z_left), Create(z_right), FadeIn(stack_box), run_time=0.55)
        self.play(
            LaggedStart(*[FadeIn(r, shift=DOWN * 0.08) for r in mini_rows], lag_ratio=0.12),
            run_time=0.90,
        )

        # Gentle clear at end of sentence into closing route
        self.wait(max(0.15, self.narration_s - 0.55 - self.elapsed()))
        self.play(FadeOut(zoom_grp), FadeOut(genome_grp), run_time=0.45)
        self.finish()


# =============================================================================
# S14: CLOSE — EXPAND CORNER BADGE INTO FULL HopLadder
# =============================================================================
class S14Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.75,
            y_bottom=-2.45,
            spacing=1.35,
            text_w=5.9,
            hex_h=0.60,
            level_size=22,
            title_size=23,
            note_size=22,
        )

        tube = sample_tube(center=(3.95, 1.95, 0), height=1.35, width=0.65,
                           liquid_color=DNA_BLUE, label=None)
        glass = glass_plate(center=(3.95, 0.35, 0), width=3.6, height=0.85, label="glass")
        ref = dna_strip("ATGCTAGCA", center=(3.95, -1.25, 0), tile_w=0.44, tile_h=0.42,
                        color=REF_IVORY, fill_opacity=0.26, font_size=22)
        arr1 = Arrow(tube.get_bottom() + DOWN * 0.06, glass.get_top() + UP * 0.06,
                     color=DNA_BLUE, stroke_width=3.2, buff=0)
        arr2 = Arrow(glass.get_bottom() + DOWN * 0.06, ref.get_top() + UP * 0.06,
                     color=READ_GOLD, stroke_width=3.2, buff=0)
        reads = VGroup(
            dna_strip("ATGCT", center=[ref.tiles[2].get_center()[0], -1.90, 0],
                      tile_w=0.44, tile_h=0.38, color=READ_GOLD, font_size=22),
            dna_strip("AGCA", center=[(ref.tiles[5].get_center()[0] + ref.tiles[8].get_center()[0]) / 2, -2.42, 0],
                      tile_w=0.44, tile_h=0.38, color=READ_GOLD, font_size=22),
        )

        self.at("short")
        f0 = lad.fill(0, "Read many pieces at once")
        self.play(ReplacementTransform(badge, lad), FadeIn(tube), FadeIn(arr1), FadeIn(glass),
                  run_time=0.75)
        self.play(FadeIn(f0, shift=RIGHT * 0.15), run_time=0.45)

        self.at("sequencing")
        f1 = lad.fill(1, "Read one letter per cycle")
        self.play(FadeIn(f1, shift=RIGHT * 0.15), GrowArrow(arr2), FadeIn(ref), run_time=0.6)

        self.at("sequences")
        f2 = lad.fill(2, "Match and compare the reads")
        self.play(FadeIn(f2, shift=RIGHT * 0.15), FadeIn(reads[0], shift=DOWN * 0.15), run_time=0.6)

        self.at("reading")
        f3 = lad.fill(3, "Check errors and ambiguous matches")
        self.play(FadeIn(f3, shift=RIGHT * 0.15), FadeIn(reads[1], shift=DOWN * 0.15), run_time=0.6)
        self.finish()


# =============================================================================
# S15: END CARD (no level badge, no construct override)
# =============================================================================
class S15End(EndCard):
    LINE = "Short-read sequencing reveals DNA sequences\nby reading many pieces and finding where they fit."
