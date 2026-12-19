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
#   s03_hs_clusters   Hex hops to High school; blue DNA cuts, tags dock on
#                     glass anchors, one spot pulses, and a spot zooms into
#                     an unlit cluster of identical tagged copies.
#   s04_hs_add        Two clusters show enzymes adding one dye-and-block base
#                     per copy; next tile bounces off the perpendicular block,
#                     keeping each cluster's copies in step.
#   s05_hs_image      Excitation light washes both clusters so matching dyes
#                     glow together, camera exposes and records gold letters,
#                     dye+block lift off, and 2 more cycles extend the reads.
#   s06_hs_uses       Gold reads hold center while three small labeled objects
#                     (changed DNA strip, culture vial, tissue slide) pop in
#                     one per clause and clear together.
#   s07_col_place     Hex hops to College; two overlapping gold reads slide and
#                     merge, ivory reference enters, staggered reads align with
#                     one central mismatch outlined in amber.
#   s08_col_predict   Two aligned 5-read stacks under reference A (Site 1: 4A/1G,
#                     Site 2: 1A/4G); fragments step in and spoken counts
#                     highlight corresponding rows.
#   s10_col_answer    Site 2 stack outlined, single G in Site 1 gets amber ?,
#                     four Gs in Site 2 pulse one by one and get "variant?".
#   s11_grad_controls Hex hops to Graduate; Known DNA control aligns to ivory
#                     "expected" with an amber error flash, then Blank tube
#                     stays empty before a stray blue piece yields "Contamination?".
#   s12_grad_limits   Three sequential beats: early copy error spreads into
#                     separate clusters (braced as 1 fragment), uncovered gap
#                     labeled "Unknown", short read sliding between 2 repeats.
#   s13_grad_enabled  Gold reads + reference hold center while three small
#                     labeled objects pop in one per clause and clear together.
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

        short_seqs = [
            "ATGCTAG", "CATGCGT",
            "GCTAGCA", "TGCGTAC",
            "TAGCATG", "CGTACGA",
            "CGTACGA", "TGCTAGC",
        ]
        short_pieces = VGroup()
        for idx, ss in enumerate(short_seqs):
            col = idx % 2
            row = idx // 2
            px = -1.05 + col * 4.05
            py = 1.40 - row * 0.88
            p = dna_strip(ss, center=(px, py, 0), tile_w=0.46, tile_h=0.42,
                          color=DNA_BLUE, font_size=24, gap=0.04)
            short_pieces.add(p)

        self.play(FadeOut(cut_lines, run_time=0.3),
                  ReplacementTransform(long_strands, short_pieces), run_time=1.3)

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

        strands = VGroup(
            dna_strip("ATGCTAGCATGC", center=(0.9, 1.15, 0), tile_w=0.44, tile_h=0.42,
                      color=DNA_BLUE, font_size=22, gap=0.03),
            dna_strip("GCTACGTAGCAT", center=(0.9, 0.25, 0), tile_w=0.44, tile_h=0.42,
                      color=DNA_BLUE, font_size=22, gap=0.03),
        )
        self.add(strands)

        # Cue: in illumina sequencing -> Hex hops to High school!
        self.at("in illumina sequencing")
        hop_badge(self, badge, 1)

        # Cue: cut into pieces -> staggered cut lines between tiles
        self.at("cut into pieces")
        x1 = (strands[0].tiles[5].get_right()[0] + strands[0].tiles[6].get_left()[0]) / 2
        x2 = (strands[1].tiles[5].get_right()[0] + strands[1].tiles[6].get_left()[0]) / 2
        c1 = DashedLine([x1, 1.55, 0], [x1, 0.75, 0], color=UNCERTAIN_AMBER, stroke_width=3.5)
        c2 = DashedLine([x2, 0.65, 0], [x2, -0.15, 0], color=UNCERTAIN_AMBER, stroke_width=3.5)
        self.play(Create(c1), Create(c2), run_time=0.6)

        p1 = dna_strip("ATGCTA", center=(-0.7, 0.95, 0), tile_w=0.44, tile_h=0.40, color=DNA_BLUE, font_size=22)
        p2 = dna_strip("GCTACG", center=(2.4, 0.45, 0), tile_w=0.44, tile_h=0.40, color=DNA_BLUE, font_size=22)
        self.play(FadeOut(c1), FadeOut(c2), ReplacementTransform(strands, VGroup(p1, p2)), run_time=1.0)

        # Cue: tags hold each -> glass enters large enough to hold BOTH final clusters cleanly
        self.at("tags hold each")
        glass = glass_plate(center=(0.85, -0.35, 0), width=9.6, height=4.4, label="glass")
        self.play(FadeIn(glass), run_time=0.6)

        t1 = dock_tag(p1.get_left() + LEFT * 0.14)
        t2 = dock_tag(p2.get_left() + LEFT * 0.14)
        a1 = anchor_pad([-1.95, 0.35, 0])
        a2 = anchor_pad([1.55, -1.05, 0])
        tag_lbl = T("tag", size=24, color=TAG_GRAY, weight=BOLD).next_to(t1, UP, buff=0.14)

        self.play(FadeIn(t1), FadeIn(t2), FadeIn(a1), FadeIn(a2), FadeIn(tag_lbl), run_time=0.6)
        g1 = VGroup(p1, t1)
        g2 = VGroup(p2, t2)
        self.play(
            FadeOut(tag_lbl, run_time=0.25),
            g1.animate.move_to([a1.get_center()[0] + g1.width / 2 - 0.10, a1.get_center()[1] + 0.24, 0]),
            g2.animate.move_to([a2.get_center()[0] + g2.width / 2 - 0.10, a2.get_center()[1] + 0.24, 0]),
            run_time=1.1,
        )

        # Cue: imaged each cycle -> pulse one spot's outline
        self.at("imaged each cycle")
        spot_ring = Circle(radius=0.80, stroke_color=TEXT, stroke_width=3.5).move_to(g1.get_center())
        spot_ring.layout_ok = True
        self.play(Create(spot_ring), run_time=0.45)
        self.play(spot_ring.animate.scale(1.18), rate_func=there_and_back, run_time=0.85)

        # Cue: copied into a cluster -> BOTH clusters cleanly INSIDE the glass plate!
        self.at("copied into a cluster")
        cl_copies = VGroup()
        for i in range(4):
            y = 1.25 - i * 0.56
            row = dna_strip("ATGCTA", center=(-1.55, y, 0), tile_w=0.44, tile_h=0.40,
                            color=DNA_BLUE, font_size=22, gap=0.03)
            dt = dock_tag(row.get_left() + LEFT * 0.14)
            cl_copies.add(VGroup(dt, row))

        brace = Brace(cl_copies, RIGHT, buff=0.16, color=TEXT)
        cl_lbl = T("cluster", size=26, color=TEXT, weight=BOLD).next_to(brace, RIGHT, buff=0.14)

        nb_copies = VGroup()
        for i in range(3):
            y = -0.65 - i * 0.52
            row = dna_strip("GCTACG", center=(2.35, y, 0), tile_w=0.42, tile_h=0.38,
                            color=DNA_BLUE, font_size=22, gap=0.03)
            dt = dock_tag(row.get_left() + LEFT * 0.13, w=0.18, h=0.32)
            nb_copies.add(VGroup(dt, row))
        nb_lbl = T("neighbor", size=22, color=GREY).next_to(nb_copies, UP, buff=0.16)

        self.play(
            FadeOut(spot_ring),
            FadeOut(a1), FadeOut(a2),
            ReplacementTransform(g1, cl_copies[0]),
            ReplacementTransform(g2, nb_copies[0]),
            run_time=0.9,
        )
        self.play(
            LaggedStart(*[FadeIn(cl_copies[i], shift=DOWN * 0.15) for i in range(1, 4)], lag_ratio=0.14),
            LaggedStart(*[FadeIn(nb_copies[i], shift=DOWN * 0.12) for i in range(1, 3)], lag_ratio=0.14),
            Create(brace), FadeIn(cl_lbl), FadeIn(nb_lbl),
            run_time=1.3,
        )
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
                enz = enzyme_blob([t_strip.tiles[2].get_center()[0], y - 0.52, 0], scale=0.68)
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

        c1 = make_cluster("TACGT", "A", 1.75, "cluster 1", show_enz_lbl=False)
        c2 = make_cluster("GCTAC", "C", -0.85, "cluster 2", show_enz_lbl=False)
        enz_lbl = T("enzyme", size=24, color=TEXT).next_to(c1.rows[0].enz, RIGHT, buff=0.18)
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
            dye_base_tile("T", [r.t_strip.tiles[4].get_center()[0] + 1.45,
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

        # Cue: stops growth -> slide enzyme out of docking path FIRST, then dock tiles cleanly
        self.at("stops growth")
        enz_move = []
        for r in (*c1.rows, *c2.rows):
            dest_enz = [r.t_strip.tiles[3].get_center()[0], r.s_strip.get_center()[1], 0]
            enz_move.append(r.enz.animate.shift(np.array([dest_enz[0] - r.enz[0].get_center()[0], 0, 0])))
        self.play(*enz_move, FadeOut(blk_lbl, run_time=0.25), FadeOut(enz_lbl, run_time=0.25), run_time=0.55)

        anims = []
        for i, r in enumerate(c1.rows):
            dest = [r.t_strip.tiles[1].get_center()[0], r.s_strip.get_center()[1], 0]
            anims.append(in1[i].animate.shift(np.array(dest) - in1[i].rect.get_center()))
        for i, r in enumerate(c2.rows):
            dest = [r.t_strip.tiles[1].get_center()[0], r.s_strip.get_center()[1], 0]
            anims.append(in2[i].animate.shift(np.array(dest) - in2[i].rect.get_center()))
        self.play(*anims, run_time=0.95)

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
        step_lbl = caption("All copies stop at the same letter", size=28, color=READ_GOLD, y=-3.08)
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

        def cluster_block(tmpl, y_center, name_txt):
            rows = VGroup()
            for i in range(2):
                y = y_center + 0.55 - i * 1.05
                t_strip = dna_strip(tmpl, center=(-1.1, y, 0), tile_w=0.48, tile_h=0.38,
                                    color=DNA_BLUE, font_size=22, gap=0.04)
                dt = dock_tag(t_strip.get_left() + LEFT * 0.14, w=0.18, h=0.34)
                rows.add(VGroup(dt, t_strip))
            lbl = T(name_txt, size=24, color=TEXT, weight=BOLD).next_to(rows, LEFT, buff=0.36)
            g = VGroup(rows, lbl)
            g.rows = rows
            return g

        cl1 = cluster_block(tmpl1, 1.15, "spot 1")
        cl2 = cluster_block(tmpl2, -1.35, "spot 2")

        # Place new dye+block base tiles cleanly BELOW each template row (zero overlap!)
        c1_tiles = VGroup(*[
            dye_base_tile(new1[0], [cl1.rows[i][1].tiles[1].get_center()[0],
                                    cl1.rows[i][1].tiles[1].get_bottom()[1] - 0.30, 0],
                          tile_w=0.52, tile_h=0.40, with_dye=True, with_block=True)
            for i in range(2)
        ])
        c2_tiles = VGroup(*[
            dye_base_tile(new2[0], [cl2.rows[i][1].tiles[1].get_center()[0],
                                    cl2.rows[i][1].tiles[1].get_bottom()[1] - 0.30, 0],
                          tile_w=0.52, tile_h=0.40, with_dye=True, with_block=True)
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
                                     cl1.rows[i][1].tiles[col_idx].get_bottom()[1] - 0.30, 0],
                              tile_w=0.52, tile_h=0.40, with_dye=True, with_block=True)
                for i in range(2)
            ])
            new_c2 = VGroup(*[
                dye_base_tile(nxt2, [cl2.rows[i][1].tiles[col_idx].get_center()[0],
                                     cl2.rows[i][1].tiles[col_idx].get_bottom()[1] - 0.30, 0],
                              tile_w=0.52, tile_h=0.40, with_dye=True, with_block=True)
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
# S06: HIGH SCHOOL — COMMON USES
# =============================================================================
class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        reads = VGroup(
            dna_strip("TGCATG", center=(0.0, 1.0, 0), tile_w=0.54, tile_h=0.46,
                      color=READ_GOLD, font_size=26),
            dna_strip("GATCGA", center=(0.45, 0.30, 0), tile_w=0.54, tile_h=0.46,
                      color=READ_GOLD, font_size=26),
            dna_strip("CGATGC", center=(-0.25, -0.40, 0), tile_w=0.54, tile_h=0.46,
                      color=READ_GOLD, font_size=26),
        )
        self.add(reads)

        self.at("medical geneticists")
        med_strip = dna_strip("ATGCT", center=(0, 0, 0), tile_w=0.40, tile_h=0.36,
                              color=DNA_BLUE, font_size=22, highlight_idx=2,
                              highlight_color=UNCERTAIN_AMBER)
        med_lbl = T("Medical geneticist", size=26, color=TEXT, weight=BOLD).next_to(med_strip, DOWN, buff=0.18)
        obj1 = VGroup(med_strip, med_lbl).move_to([-4.0, -2.05, 0])
        self.play(FadeIn(obj1, shift=UP * 0.18), run_time=0.8)

        self.at("microbiologists")
        vial_body = RoundedRectangle(corner_radius=0.12, width=0.88, height=1.12,
                                     stroke_color=TEXT, stroke_width=2.6,
                                     fill_color=GREEN, fill_opacity=0.22)
        vial_cap = Rectangle(width=0.58, height=0.20, stroke_color=TEXT, stroke_width=2.4,
                             fill_color=GREY, fill_opacity=0.55).next_to(vial_body, UP, buff=0)
        bac_dots = VGroup(*[
            Dot(vial_body.get_center() + np.array([dx, dy, 0]), radius=0.065, color=GREEN)
            for dx, dy in [(-0.18, -0.2), (0.14, -0.1), (0.0, 0.18), (-0.15, 0.22), (0.2, 0.2)]
        ])
        vial = VGroup(vial_body, vial_cap, bac_dots)
        mic_lbl = T("Microbiologist", size=26, color=TEXT, weight=BOLD).next_to(vial, DOWN, buff=0.16)
        obj2 = VGroup(vial, mic_lbl).move_to([0.0, -2.0, 0])
        self.play(FadeIn(obj2, shift=UP * 0.18), run_time=0.8)

        self.at("cancer researchers")
        slide_rect = Rectangle(width=1.70, height=0.74, stroke_color=TEXT, stroke_width=2.6,
                               fill_color=REF_IVORY, fill_opacity=0.18)
        sample_spot = Circle(radius=0.20, stroke_color=DYE_T, stroke_width=2.5,
                             fill_color=DYE_T, fill_opacity=0.45).move_to(slide_rect)
        slide = VGroup(slide_rect, sample_spot)
        can_lbl = T("Cancer researcher", size=26, color=TEXT, weight=BOLD).next_to(slide, DOWN, buff=0.18)
        obj3 = VGroup(slide, can_lbl).move_to([4.0, -2.05, 0])
        self.play(FadeIn(obj3, shift=UP * 0.18), run_time=0.8)

        self.wait(max(0.2, self.narration_s - 0.55 - self.elapsed()))
        self.play(FadeOut(obj1), FadeOut(obj2), FadeOut(obj3), run_time=0.45)
        self.finish()


# =============================================================================
# S07: COLLEGE — PLACE & COMPARE READS
# =============================================================================
class S07ColPlace(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # starts High school, hops to College
        tag = scope_tag("schematic")
        self.add(badge, tag)

        glass = glass_plate(center=(0.6, -1.25, 0), width=7.2, height=1.8, label="glass")
        r_a = dna_strip("ATGCTAG", center=(-1.55, 0.55, 0), tile_w=0.50, tile_h=0.46,
                        color=READ_GOLD, font_size=24)
        r_b = dna_strip("CTAGCAT", center=(2.45, 0.55, 0), tile_w=0.50, tile_h=0.46,
                        color=READ_GOLD, font_size=24)
        self.add(glass, r_a, r_b)

        # Cue: where do the -> Hex hops to College!
        self.at("where do the")
        hop_badge(self, badge, 2)

        # Cue: overlapping reads -> align matching CTAG columns cleanly and merge without smearing
        self.at("overlapping reads")
        self.play(FadeOut(glass, run_time=0.4),
                  r_a.animate.move_to([-0.36, 0.72, 0]),
                  r_b.animate.move_to([1.26, -0.12, 0]),
                  run_time=1.0)
        ov_hi = SurroundingRectangle(r_a.tiles[3:], color=TEXT, stroke_width=3.0, buff=0.05)
        ov_hi2 = SurroundingRectangle(r_b.tiles[:4], color=TEXT, stroke_width=3.0, buff=0.05)
        self.play(Create(ov_hi), Create(ov_hi2), run_time=0.45)

        merged = dna_strip("ATGCTAGCAT", center=(0.45, 0.30, 0), tile_w=0.50, tile_h=0.48,
                           color=READ_GOLD, font_size=25)
        self.play(FadeOut(ov_hi), FadeOut(ov_hi2), run_time=0.25)
        self.play(r_a.animate.move_to([-0.36, 0.30, 0]).set_opacity(0),
                  r_b.animate.move_to([1.26, 0.30, 0]).set_opacity(0),
                  run_time=0.45)
        self.remove(r_a, r_b)
        self.play(FadeIn(merged), run_time=0.40)

        # Cue: reference -> slide ivory reference strip in
        self.at("reference")
        ref_strip = dna_strip("ATGCTAGCATGC", center=(0.75, 1.35, 0), tile_w=0.52, tile_h=0.50,
                              color=REF_IVORY, fill_opacity=0.26, font_size=25)
        ref_lbl = T("reference", size=26, color=REF_IVORY, weight=BOLD).next_to(ref_strip, LEFT, buff=0.30)
        self.play(FadeIn(ref_strip, shift=LEFT * 0.3), FadeIn(ref_lbl),
                  merged.animate.move_to([ref_strip.tiles[4].get_center()[0] + 0.28, 0.45, 0]),
                  run_time=1.1)

        # Cue: reads line up -> staggered gold reads slide under matching portions
        self.at("reads line up")
        st_read1 = dna_strip("GCTAGCAT", center=[ref_strip.tiles[6].get_center()[0] - 0.28, -0.35, 0],
                             tile_w=0.52, tile_h=0.46, color=READ_GOLD, font_size=24)
        st_read2 = dna_strip("AGCATGC", center=[ref_strip.tiles[8].get_center()[0], -1.10, 0],
                             tile_w=0.52, tile_h=0.46, color=READ_GOLD, font_size=24)
        self.play(FadeIn(st_read1, shift=UP * 0.25), FadeIn(st_read2, shift=UP * 0.25), run_time=1.0)

        # Cue: one letter differs -> amber outline on mismatch, DO NOT replace letter
        self.at("one letter differs")
        mis_strip = dna_strip("ATGCTTG", center=[ref_strip.tiles[3].get_center()[0], 0.45, 0],
                              tile_w=0.52, tile_h=0.46, color=READ_GOLD, font_size=24,
                              highlight_idx=5, highlight_color=UNCERTAIN_AMBER)
        note = caption("Mismatch kept visible (not replaced with reference)", size=26,
                       color=UNCERTAIN_AMBER, y=-2.95)
        self.play(ReplacementTransform(merged, mis_strip), FadeIn(note), run_time=0.9)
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

        # Cue: at the first -> highlight the single G in Site 1
        self.at("at the first")
        self.play(stacks.s1_site_tiles[1].animate.scale(1.16),
                  rate_func=there_and_back, run_time=1.2)

        # Cue: at the second -> highlight the 4 G tiles in Site 2
        self.at("at the second")
        for i in (0, 1, 3, 4):
            self.play(stacks.s2_site_tiles[i].animate.scale(1.14),
                      rate_func=there_and_back, run_time=0.42)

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

        # Cue: called a variant -> bracket agreement labeled "variant?"
        self.at("called a variant")
        var_lbl = T("variant?", size=28, color=READ_GOLD, weight=BOLD).move_to([5.65, -0.3, 0])
        var_arr = Arrow(var_lbl.get_left() + LEFT * 0.08, s2_box.get_right() + RIGHT * 0.08,
                        color=READ_GOLD, stroke_width=3.2, buff=0)
        self.play(FadeIn(var_lbl), GrowArrow(var_arr), run_time=0.7)
        self.finish()


# =============================================================================
# S11: GRADUATE — CONTROLS
# =============================================================================
class S11GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # starts College, hops to Graduate
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Brief schematic miniature stacks (colored bars only, no tiny text below 22 pt!)
        mini_s = VGroup()
        for sx in (3.3, 4.9):
            mini_s.add(Rectangle(width=1.2, height=0.14, stroke_width=0, fill_color=REF_IVORY,
                                 fill_opacity=0.65).move_to([sx, 2.55, 0]))
            for r in range(5):
                col = UNCERTAIN_AMBER if (sx == 3.3 and r == 1) or (sx == 4.9 and r != 2) else READ_GOLD
                mini_s.add(Rectangle(width=1.05, height=0.10, stroke_width=0, fill_color=col,
                                     fill_opacity=0.65).move_to([sx + (r % 2) * 0.08, 2.30 - r * 0.16, 0]))
        self.add(mini_s)

        # Cue: what could fool -> Hex hops to Graduate!
        self.at("what could fool")
        hop_badge(self, badge, 3)

        # Cue: a known dna -> Known DNA tube + expected ivory strip + matching gold reads
        self.at("a known dna")
        self.play(FadeOut(mini_s, run_time=0.35))
        known_tube = sample_tube(center=(-4.2, -0.2, 0), height=2.8, width=1.1,
                                 liquid_color=DNA_BLUE, label="Known DNA")
        exp_strip = dna_strip("ATGCTA", center=(0.45, 0.95, 0), tile_w=0.56, tile_h=0.48,
                              color=REF_IVORY, fill_opacity=0.28, font_size=26)
        exp_lbl = T("expected", size=24, color=REF_IVORY, weight=BOLD).next_to(exp_strip, LEFT, buff=0.26)
        ok_read1 = dna_strip("ATGCTA", center=(0.45, 0.18, 0), tile_w=0.56, tile_h=0.44,
                             color=READ_GOLD, font_size=24)
        ok_read2 = dna_strip("ATGCTA", center=(0.45, -0.48, 0), tile_w=0.56, tile_h=0.44,
                             color=READ_GOLD, font_size=24)
        arr1 = Arrow(known_tube.get_right() + RIGHT * 0.14,
                     [ok_read1.get_left()[0] - 0.18, known_tube.get_center()[1], 0],
                     color=DNA_BLUE, stroke_width=3.2, buff=0)
        self.play(FadeIn(known_tube), GrowArrow(arr1), FadeIn(exp_strip), FadeIn(exp_lbl), run_time=0.9)
        self.play(FadeIn(ok_read1, shift=RIGHT * 0.35), FadeIn(ok_read2, shift=RIGHT * 0.35), run_time=1.3)

        # Cue: unexpected letters -> amber unexpected G flags error
        self.at("unexpected letters")
        err_read = dna_strip("GTGCTA", center=(0.45, -1.16, 0), tile_w=0.56, tile_h=0.44,
                             color=READ_GOLD, font_size=24, highlight_idx=0,
                             highlight_color=UNCERTAIN_AMBER)
        err_lbl = T("error?", size=26, color=UNCERTAIN_AMBER, weight=BOLD).next_to(err_read, RIGHT, buff=0.26)
        self.play(FadeIn(err_read, shift=RIGHT * 0.25), FadeIn(err_lbl), run_time=1.0)

        # Cue: a blank -> clear Known DNA first, then bring in Blank tube + mini glass + empty panel
        self.at("a blank")
        known_grp = VGroup(known_tube, arr1, exp_strip, exp_lbl, ok_read1, ok_read2, err_read, err_lbl)
        blank_tube = sample_tube(center=(-4.2, -0.2, 0), height=2.8, width=1.1,
                                 empty=True, label="Blank")
        mini_glass = glass_plate(center=(-1.75, -0.1, 0), width=1.45, height=1.1, label="glass")
        mini_glass.label.next_to(mini_glass.rect, DOWN, buff=0.14)
        panel = RoundedRectangle(corner_radius=0.14, width=4.4, height=2.3,
                                 stroke_color=GREY, stroke_width=2.8,
                                 fill_color=BG, fill_opacity=0.6).move_to([2.05, -0.1, 0])
        panel_lbl = T("no sample reads", size=26, color=GREY).move_to(panel)
        arr2a = Arrow(blank_tube.get_right() + RIGHT * 0.12, mini_glass.rect.get_left() + LEFT * 0.10,
                      color=GREY, stroke_width=3.2, buff=0)
        arr2b = Arrow(mini_glass.rect.get_right() + RIGHT * 0.10, panel.get_left() + LEFT * 0.10,
                      color=GREY, stroke_width=3.2, buff=0)
        self.play(FadeOut(known_grp), run_time=0.45)
        self.play(FadeIn(blank_tube), GrowArrow(arr2a), FadeIn(mini_glass), GrowArrow(arr2b),
                  FadeIn(panel), FadeIn(panel_lbl), run_time=0.65)

        # Cue: sample reads their -> stray blue piece enters open top, passes through glass, reads amber
        self.at("sample reads their")
        tube_x = blank_tube[0].get_center()[0]
        tube_top_y = blank_tube[1].get_top()[1]
        tube_mid_y = blank_tube[0].get_center()[1] + 0.05
        stray = dna_strip("CTGAT", center=(tube_x, tube_top_y + 0.55, 0), tile_w=0.15, tile_h=0.16,
                          color=DNA_BLUE, show_letters=False, gap=0.015)
        self.play(FadeIn(stray), run_time=0.20)
        self.play(stray.animate.move_to([tube_x, tube_mid_y, 0]), run_time=0.50)
        self.play(FadeOut(stray), run_time=0.22)

        stray_g = dna_strip("CTGAT", center=mini_glass.rect.get_center(), tile_w=0.15, tile_h=0.16,
                            color=DNA_BLUE, show_letters=False, gap=0.015)
        glass_flash = mini_glass.rect.copy().set_stroke(UNCERTAIN_AMBER, width=4.0).set_fill(
            UNCERTAIN_AMBER, opacity=0.25
        )
        self.play(FadeIn(stray_g), run_time=0.20)
        self.play(FadeIn(glass_flash), run_time=0.25)
        self.play(FadeOut(glass_flash), FadeOut(stray_g), FadeOut(panel_lbl), run_time=0.30)

        contam_read = dna_strip("CTGAT", center=panel.get_center(), tile_w=0.54, tile_h=0.48,
                                color=UNCERTAIN_AMBER, font_size=26)
        contam_lbl = T("Contamination?", size=26, color=UNCERTAIN_AMBER, weight=BOLD).next_to(
            panel, DOWN, buff=0.22
        )
        self.play(FadeIn(contam_read, shift=RIGHT * 0.15), FadeIn(contam_lbl), run_time=0.50)
        self.finish()


# =============================================================================
# S12: GRADUATE — LIMITS
# =============================================================================
class S12GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Beat 1: One early copying error spreads to separate clusters
        self.at("one early copying")
        src = dna_strip("ATGCA", center=(-2.4, 0.3, 0), tile_w=0.46, tile_h=0.42,
                        color=DNA_BLUE, font_size=22)
        src_lbl = T("1 piece", size=24, color=DNA_BLUE, weight=BOLD).next_to(src, UP, buff=0.14)
        self.play(FadeIn(src), FadeIn(src_lbl), run_time=0.6)

        copies = VGroup(
            dna_strip("ATGGA", center=(1.1, 1.35, 0), tile_w=0.48, tile_h=0.42,
                      color=READ_GOLD, font_size=22, highlight_idx=3, highlight_color=UNCERTAIN_AMBER),
            dna_strip("ATGGA", center=(1.1, 0.60, 0), tile_w=0.48, tile_h=0.42,
                      color=READ_GOLD, font_size=22, highlight_idx=3, highlight_color=UNCERTAIN_AMBER),
            dna_strip("ATGGA", center=(1.1, -0.15, 0), tile_w=0.48, tile_h=0.42,
                      color=READ_GOLD, font_size=22, highlight_idx=3, highlight_color=UNCERTAIN_AMBER),
        )
        arrows = VGroup(*[
            Arrow(src.get_right() + RIGHT * 0.1, c.get_left() + LEFT * 0.1,
                  color=UNCERTAIN_AMBER, stroke_width=2.8, buff=0)
            for c in copies
        ])
        br = Brace(copies, RIGHT, buff=0.16, color=UNCERTAIN_AMBER)
        br_lbl = T("1 fragment", size=24, color=UNCERTAIN_AMBER, weight=BOLD).next_to(br, RIGHT, buff=0.14)

        other = dna_strip("ATGCA", center=(1.1, -1.55, 0), tile_w=0.48, tile_h=0.42,
                          color=READ_GOLD, font_size=22)
        other_lbl = T("distinct fragment", size=22, color=READ_GOLD).next_to(other, RIGHT, buff=0.22)

        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.14),
                  LaggedStart(*[FadeIn(c, shift=RIGHT * 0.25) for c in copies], lag_ratio=0.14),
                  run_time=1.3)
        self.play(Create(br), FadeIn(br_lbl), FadeIn(other), FadeIn(other_lbl), run_time=1.0)

        # Beat 2: Uncovered stretch stays Unknown
        self.at("no read cover")
        beat1 = VGroup(src, src_lbl, copies, arrows, br, br_lbl, other, other_lbl)
        ref = dna_strip("ATGCTAGCATGC", center=(0.5, 0.9, 0), tile_w=0.54, tile_h=0.52,
                        color=REF_IVORY, fill_opacity=0.28, font_size=26)
        r_left = dna_strip("ATGC", center=[ref.tiles[1].get_center()[0] + 0.29, -0.05, 0],
                           tile_w=0.54, tile_h=0.46, color=READ_GOLD, font_size=24)
        r_right = dna_strip("ATGC", center=[ref.tiles[9].get_center()[0] + 0.29, -0.05, 0],
                            tile_w=0.54, tile_h=0.46, color=READ_GOLD, font_size=24)
        gap_box = SurroundingRectangle(ref.tiles[4:8], color=UNCERTAIN_AMBER, stroke_width=3.5, buff=0.07)
        unk_lbl = T("Unknown", size=28, color=UNCERTAIN_AMBER, weight=BOLD).move_to(
            [ref.tiles[5].get_center()[0] + 0.29, -0.80, 0]
        )
        self.play(FadeOut(beat1, run_time=0.30))
        self.play(FadeIn(ref), FadeIn(r_left), FadeIn(r_right), run_time=0.75)
        self.play(Create(gap_box), FadeIn(unk_lbl), run_time=0.75)

        # Beat 3: Repeat ambiguity — short read fits both identical stretches equally
        self.at("wholly inside a repeated")
        beat2 = VGroup(ref, r_left, r_right, gap_box, unk_lbl)
        rep1 = dna_strip("CCATGCAAT", center=(0.5, 1.35, 0), tile_w=0.52, tile_h=0.48,
                         color=REF_IVORY, fill_opacity=0.24, font_size=24,
                         highlight_idx=(2, 3, 4, 5, 6), highlight_color=UNCERTAIN_AMBER)
        rep2 = dna_strip("GGATGCATT", center=(0.5, -0.85, 0), tile_w=0.52, tile_h=0.48,
                         color=REF_IVORY, fill_opacity=0.24, font_size=24,
                         highlight_idx=(2, 3, 4, 5, 6), highlight_color=UNCERTAIN_AMBER)
        short_r = dna_strip("ATGCA", center=[rep1.tiles[4].get_center()[0], 0.25, 0],
                            tile_w=0.52, tile_h=0.46, color=READ_GOLD, font_size=24)
        self.play(FadeOut(beat2, run_time=0.30))
        self.play(FadeIn(rep1), FadeIn(rep2), FadeIn(short_r), run_time=0.75)
        self.play(short_r.animate.move_to([rep1.tiles[4].get_center()[0], 0.72, 0]), run_time=0.8)
        self.play(short_r.animate.move_to([rep2.tiles[4].get_center()[0], -0.22, 0]), run_time=0.9)
        rep_note = T("Fits both copies equally", size=26, color=UNCERTAIN_AMBER).move_to([0.5, -2.55, 0])
        self.play(short_r.animate.move_to([rep1.tiles[4].get_center()[0], 0.25, 0]),
                  FadeIn(rep_note), run_time=0.7)
        self.finish()


# =============================================================================
# S13: GRADUATE — WHAT IT ENABLED
# =============================================================================
class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        ref = dna_strip("ATGCTAGCAT", center=(0.0, 1.05, 0), tile_w=0.52, tile_h=0.48,
                        color=REF_IVORY, fill_opacity=0.28, font_size=26)
        r1 = dna_strip("ATGCTA", center=[ref.tiles[2].get_center()[0] + 0.28, 0.30, 0],
                       tile_w=0.52, tile_h=0.44, color=READ_GOLD, font_size=24)
        r2 = dna_strip("TAGCAT", center=[ref.tiles[6].get_center()[0] + 0.28, -0.30, 0],
                       tile_w=0.52, tile_h=0.44, color=READ_GOLD, font_size=24)
        self.add(ref, r1, r2)

        self.at("genome surveys")
        bars = VGroup(*[
            Line([-0.80, 0.30 - i * 0.20, 0], [0.80, 0.30 - i * 0.20, 0],
                 color=DNA_BLUE if i % 2 == 0 else READ_GOLD, stroke_width=6.5)
            for i in range(4)
        ])
        lbl1 = T("Genome surveys", size=26, color=TEXT, weight=BOLD).next_to(bars, DOWN, buff=0.22)
        obj1 = VGroup(bars, lbl1).move_to([-4.0, -2.05, 0])
        self.play(FadeIn(obj1, shift=UP * 0.18), run_time=0.75)

        self.at("ancient dna")
        vbody = RoundedRectangle(corner_radius=0.10, width=0.84, height=1.02,
                                 stroke_color=TEXT, stroke_width=2.6,
                                 fill_color=UNCERTAIN_AMBER, fill_opacity=0.32)
        vcap = Rectangle(width=0.54, height=0.18, stroke_color=TEXT, stroke_width=2.4,
                         fill_color=GREY, fill_opacity=0.55).next_to(vbody, UP, buff=0)
        lbl2 = T("Ancient DNA", size=26, color=TEXT, weight=BOLD).next_to(vbody, DOWN, buff=0.18)
        obj2 = VGroup(vbody, vcap, lbl2).move_to([0.0, -2.0, 0])
        self.play(FadeIn(obj2, shift=UP * 0.18), run_time=0.75)

        self.at("rare dna variants")
        stk = VGroup(
            dna_strip("ATG", center=(0, 0.44, 0), tile_w=0.46, tile_h=0.38, color=READ_GOLD, font_size=22),
            dna_strip("ATG", center=(0, 0.0, 0), tile_w=0.46, tile_h=0.38, color=READ_GOLD, font_size=22),
            dna_strip("ACG", center=(0, -0.44, 0), tile_w=0.46, tile_h=0.38, color=READ_GOLD, font_size=22,
                      highlight_idx=1, highlight_color=UNCERTAIN_AMBER),
        )
        lbl3 = T("Rare variants", size=26, color=TEXT, weight=BOLD).next_to(stk, DOWN, buff=0.18)
        obj3 = VGroup(stk, lbl3).move_to([4.0, -2.0, 0])
        self.play(FadeIn(obj3, shift=UP * 0.18), run_time=0.75)

        self.wait(max(0.2, self.narration_s - 0.55 - self.elapsed()))
        self.play(FadeOut(obj1), FadeOut(obj2), FadeOut(obj3), run_time=0.45)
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
            dna_strip("AGCA", center=[ref.tiles[6].get_center()[0] + 0.24, -2.42, 0],
                      tile_w=0.44, tile_h=0.38, color=READ_GOLD, font_size=22,
                      highlight_idx=2, highlight_color=UNCERTAIN_AMBER),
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
