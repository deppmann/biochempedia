# =============================================================================
# COLOUR MAP (one colour per concept for the whole film)
#   TEAL   (#3FB8C0) — unknown protein / query sequence
#   BLUE   (#5B8DEF) — related / homologous protein sequence (distinct from TEAL)
#   GREEN  (#83C167) — matching columns / strong evidence
#   CORAL  (#F45B69) — sequence differences / substitutions / shifts / mutations
#   ORANGE (#FF7A1A) — gaps ('-') inserted in alignments
#   AMBER  (#FACC15) — caution / warnings / chance hit / repetitive / clue-not-proof
#   PURPLE (#B07CFF) — random short-stretch match / convergence
#   GREY   (#8A94A6) — unrelated / database background tracks / schematic tags
#   GOLD   (#D4A843) — level ladder current rung and level name
#   TEXT             — rails, rungs, outlines, primary high-contrast labels
#
# ONE WORLD CARRIED ACROSS SCENES:
#   An unknown protein string of single-letter tiles pulled from a cell dish,
#   compared side-by-side against other sequence tracks, scored, weighed by
#   E-value, stress-tested with controls, and framed as clues for experiments.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what computes it):
#   s00_g7_hook      : Cell dish emits TEAL 12-letter ribbon that slides to centre;
#                      letters step into focus; bold '?' chip appears.
#   s02_g7_analogy   : Recipe pages highlight shared words then morph into two 20-letter
#                      tracks; alphabet strip ticks 20 letters; unrelated GRAY matches
#                      literally 1/20 (computed); related BLUE matches literally 12/20.
#   s03_hs_gaps      : 12-letter TEAL vs BLUE: pos 3 mutates to CORAL, pos 5 drops so
#                      pos 6–12 slide left and mismatch (computed), then ORANGE '-' gap
#                      inserts and pos 6–12 slide right restoring GREEN matches.
#   s04_hs_search    : Live ValueTracker score counts +1 per GREEN match and -3 per
#                      ORANGE gap (computed); over-gapped GRAY drops below zero; TEAL
#                      scans 5 GRAY DB tracks and locks the top-scoring BLUE hit.
#   s05_hs_uses      : TEAL+BLUE pair shrinks left and feeds three small icons popping
#                      in per clause (tree, DNA strip w/ CORAL mutation, Petri dish).
#   s06_col_readout  : 100-letter TEAL vs BLUE bar builds percent-identity formula;
#                      DB rows flash two 10-letter PURPLE luck patches; log-scale E-value
#                      gauge pointer slides from 10 down to 10^-6.
#   s07_col_predict  : 100-letter TEAL bar with Hit A (10% width, 8 GREEN ticks) and
#                      Hit B (100% width, 35 GREEN ticks); question card enters.
#   s09_col_answer   : Hit B fills BLUE; Hit A computes 8/10=80% + AMBER E=2 badge and
#                      dims; Hit B computes 35/100=35% + 5-tick GRAY chance row + GREEN
#                      E<10^-6 badge.
#   s10_grad_controls: Three panels: TEAL shuffles (fixed seed) + Q-run triggers AMBER
#                      spike; BLUE relative bar drops to dashed AMBER; Gene 1 vs Gene 2
#                      trees highlight one swapped AMBER branch.
#   s11_grad_limits  : Dish + TEAL stamped AMBER 'clue, not proof'; convergence PURPLE
#                      branches, BLUE relatives splitting into Job 1/Job 2, test-tube assay.
#   s12_grad_enabled : TEAL strip shrinks left and feeds three icons per clause (genome
#                      bars, 7-bar receptor across membrane, 3-branch domain tree).
#   s13_close        : Corner badge morphs into full HopLadder (here=3) and fills each
#                      rung title in order on the spoken cues.
# =============================================================================

import numpy as np
from bp_parts import *
from bp_ladder import HopLadder

# Concept palette
UNKNOWN_COL = TEAL
REL_COL = "#5B8DEF"
MATCH_COL = GREEN
CORAL = "#F45B69"
ORANGE = "#FF7A1A"
AMBER = "#FACC15"
PURPLE = "#B07CFF"
DB_GREY = "#7A8496"
NEUTRAL = "#C8D0DC"

LEVELS = ["Grade 7", "High school", "College", "Graduate"]

# Fixed schematic sequences (no letter repeats its neighbor in SEQ_12)
SEQ_12 = list("MKTLVAGPRSDF")
# 20-letter sequences for s02
SEQ_20 = list("MKTLVAGPRSDFWYHNEQIC")
# Unrelated 20-letter chain matching literally 1 of 20 spots (index 6 == 'G')
UNREL_20 = list("ACDEFHGTQWIKLMNRSTVY")
# Verify exactly 1 match
assert sum(a == b for a, b in zip(SEQ_20, UNREL_20)) == 1
# Related 20-letter chain matching literally 12 of 20 spots
REL_20 = list("MKTLIAGPYSDNRYCKEQVR")
assert sum(a == b for a, b in zip(SEQ_20, REL_20)) == 12
AA_20 = list("ACDEFGHIKLMNPQRSTVWY")


# ------------------------------------------------------------------
# Shared helpers
# ------------------------------------------------------------------
def level_badge(level_index=0):
    """Mini HopLadder in the top-left corner inside x -6.3..-3.6, y 1.7..3.5.
    Four rungs (Grade 7 at bottom, Graduate at top). Current rung in GOLD with Hex on top.
    """
    x_lad = -5.92
    y_bot = 2.02
    spacing = 0.42
    half = 0.22
    top = y_bot + 3 * spacing
    rails = VGroup(
        Line([x_lad - half, y_bot - 0.14, 0], [x_lad - half, top + 0.14, 0], color=TEXT, stroke_width=2.6),
        Line([x_lad + half, y_bot - 0.14, 0], [x_lad + half, top + 0.14, 0], color=TEXT, stroke_width=2.6),
    )
    rungs = VGroup(*[
        Line([x_lad - half, y_bot + i * spacing, 0], [x_lad + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=3.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold_rung = Line(
        [x_lad - half * 0.85, y_bot + level_index * spacing, 0],
        [x_lad + half * 0.85, y_bot + level_index * spacing, 0],
        color=GOLD, stroke_width=5.0,
    )
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True
    hex_m = hex_mascot(0.40)
    hex_m.move_to([x_lad, y_bot + level_index * spacing + hex_m.height / 2 + 0.03, 0])
    hex_m.layout_ok = True
    label = T(LEVELS[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x_lad + half + 0.18, y_bot + 1.5 * spacing, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold_rung, hex_m, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_rung
    g.hex = hex_m
    g.label = label
    g.x_lad = x_lad
    g.y_bot = y_bot
    g.spacing = spacing
    g.half = half
    return g


def hop_badge(scene, badge, new_index, run_time=0.6):
    """Hex hops up one rung on the level badge; gold moves; label cleanly swaps (no stacking); brief pop."""
    target_y = badge.y_bot + new_index * badge.spacing
    old_label = badge.label
    new_label = T(LEVELS[new_index], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([badge.x_lad + badge.half + 0.18, badge.y_bot + 1.5 * badge.spacing, 0], aligned_edge=LEFT)
    target_hex = np.array([badge.x_lad, target_y + badge.hex.height / 2 + 0.03, 0])
    target_gold = np.array([badge.x_lad, target_y, 0])
    # First move Hex & gold while fading out old label completely
    scene.play(
        badge.hex.animate(path_arc=-1.1).move_to(target_hex),
        badge.gold.animate.move_to(target_gold),
        FadeOut(old_label, run_time=run_time * 0.45),
        run_time=run_time * 0.65,
        rate_func=smooth,
    )
    badge.remove(old_label)
    scene.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    scene.play(FadeIn(new_label, run_time=run_time * 0.35))
    badge.hex.layout_ok = True
    badge.gold.layout_ok = True
    # Single subtle scale pop back to 1.0
    anchor = badge.get_center().copy()
    scene.play(
        badge.animate.scale(1.16, about_point=anchor),
        run_time=0.14,
        rate_func=there_and_back,
    )


def seq_tiles(letters, color=UNKNOWN_COL, tile_w=0.56, tile_h=0.56, gap=0.06, font_size=26, fill_opacity=0.18):
    """Horizontal ribbon of single-letter tiles with exact slot spacing."""
    row = VGroup()
    for ch in letters:
        box = RoundedRectangle(
            corner_radius=0.08, width=tile_w, height=tile_h,
            stroke_color=color, stroke_width=2.2,
            fill_color=color, fill_opacity=fill_opacity,
        )
        txt = M(ch, size=font_size, color=TEXT if ch != "-" else color)
        txt.move_to(box)
        tile = VGroup(box, txt)
        tile.box = box
        tile.txt = txt
        tile.letter = ch
        row.add(tile)
    row.arrange(RIGHT, buff=gap)
    return row


def make_cell_dish(radius=1.05):
    """Schematic flat round cell-culture dish with glowing cell ovals (no hands or people)."""
    outer = Circle(radius=radius, color=TEXT, stroke_width=3.2, fill_color="#102028", fill_opacity=0.85)
    inner = Circle(radius=radius * 0.88, color=UNKNOWN_COL, stroke_width=1.8, fill_color=UNKNOWN_COL, fill_opacity=0.08)
    rng = np.random.default_rng(7)
    cells = VGroup()
    coords = [(-0.36, 0.25), (0.30, 0.34), (-0.12, -0.35), (0.42, -0.18), (-0.48, -0.12), (0.04, 0.06)]
    for cx, cy in coords:
        c = Ellipse(
            width=rng.uniform(0.28, 0.42), height=rng.uniform(0.18, 0.26),
            color=UNKNOWN_COL, stroke_width=2.0,
            fill_color=UNKNOWN_COL, fill_opacity=0.35,
        ).rotate(rng.uniform(-0.8, 0.8)).move_to([cx * radius, cy * radius, 0])
        nuc = Dot(c.get_center(), radius=0.035, color=TEXT)
        cells.add(VGroup(c, nuc))
    dish = VGroup(outer, inner, cells)
    dish.cells = cells
    return dish


def make_match_bars(top_row, bot_row, color=MATCH_COL, stroke_width=4.0):
    """Vertical match indicator bars placed between two aligned tile rows."""
    bars = VGroup()
    for t_tile, b_tile in zip(top_row, bot_row):
        x = (t_tile.get_x() + b_tile.get_x()) / 2
        y_top = t_tile.get_bottom()[1] - 0.03
        y_bot = b_tile.get_top()[1] + 0.03
        if t_tile.letter == b_tile.letter and t_tile.letter != "-":
            ln = Line([x, y_top, 0], [x, y_bot, 0], color=color, stroke_width=stroke_width)
            ln.layout_ok = True
        else:
            ln = Line([x, y_top, 0], [x, y_bot, 0], color=BG, stroke_width=0.01, stroke_opacity=0.0)
            ln.layout_ok = True
        bars.add(ln)
    return bars


def make_predict_world(with_badge=True, fill_hit_b=False, show_dims=False):
    """Shared builder for s07_col_predict, s08_pause, and s09_col_answer."""
    g = VGroup()
    if with_badge:
        badge = level_badge(2)
        g.add(badge)
    else:
        badge = None

    bar_w = 10.6
    bar_h = 0.68
    bar_x = 0.0
    teal_y = 0.22

    # Full 100-letter TEAL unknown protein bar
    teal_rect = RoundedRectangle(
        corner_radius=0.08, width=bar_w, height=bar_h,
        stroke_color=UNKNOWN_COL, stroke_width=3.0,
        fill_color=UNKNOWN_COL, fill_opacity=0.22,
    ).move_to([bar_x, teal_y, 0])
    teal_lab = T("Unknown protein: 100 letters", size=28, color=UNKNOWN_COL, weight=BOLD)
    teal_lab.next_to(teal_rect, UP, buff=0.14).align_to(teal_rect, RIGHT)

    left_x = teal_rect.get_left()[0]
    unit = bar_w / 100.0

    # Subtle 10-letter ruler ticks along bottom edge of TEAL
    ruler = VGroup()
    for k in range(0, 101, 10):
        tx = left_x + k * unit
        tk = Line([tx, teal_rect.get_bottom()[1], 0], [tx, teal_rect.get_bottom()[1] - 0.08, 0],
                  color=TEXT, stroke_width=1.8)
        tk.layout_ok = True
        ruler.add(tk)

    # Hit A: literally 10% width (10 letters), 8 distinct GREEN match ticks
    a_start = 18
    a_w = 10 * unit
    a_y = 1.48
    a_rect = RoundedRectangle(
        corner_radius=0.06, width=a_w, height=bar_h,
        stroke_color=NEUTRAL, stroke_width=2.8,
        fill_color=NEUTRAL, fill_opacity=0.14,
    ).move_to([left_x + (a_start + 5) * unit, a_y, 0])
    a_tick_idx = [0, 1, 2, 4, 5, 6, 8, 9]  # exactly 8 of 10
    a_ticks = VGroup(*[
        Line(
            [left_x + (a_start + i + 0.5) * unit, a_rect.get_bottom()[1] - 0.02, 0],
            [left_x + (a_start + i + 0.5) * unit, teal_rect.get_top()[1] + 0.02, 0],
            color=MATCH_COL, stroke_width=3.2,
        )
        for i in a_tick_idx
    ])
    for ln in a_ticks:
        ln.layout_ok = True
    a_lab = VGroup(
        T("Hit A: 8 / 10", size=26, color=TEXT, weight=BOLD),
        M("E-value = 2", size=24, color=TEXT),
    ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(a_rect, RIGHT, buff=0.28)

    # Hit B: literally 100% width (100 letters), 35 distinct GREEN match ticks
    b_y = -1.08
    b_rect = RoundedRectangle(
        corner_radius=0.08, width=bar_w, height=bar_h,
        stroke_color=(REL_COL if fill_hit_b else NEUTRAL),
        stroke_width=2.8,
        fill_color=(REL_COL if fill_hit_b else NEUTRAL),
        fill_opacity=(0.30 if fill_hit_b else 0.14),
    ).move_to([bar_x, b_y, 0])
    rng = np.random.default_rng(42)
    b_tick_idx = sorted(rng.choice(100, size=35, replace=False).tolist())
    b_ticks = VGroup(*[
        Line(
            [left_x + (i + 0.5) * unit, b_rect.get_top()[1] + 0.02, 0],
            [left_x + (i + 0.5) * unit, teal_rect.get_bottom()[1] - 0.10, 0],
            color=MATCH_COL, stroke_width=2.8,
        )
        for i in b_tick_idx
    ])
    for ln in b_ticks:
        ln.layout_ok = True
    b_lab = VGroup(
        T("Hit B: 35 / 100", size=26, color=TEXT, weight=BOLD),
        M("E-value < 10⁻⁶", size=24, color=TEXT),
    ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(b_rect, DOWN, buff=0.16).align_to(b_rect, LEFT)

    tag = scope_tag("schematic example", size=24, color=DB_GREY)

    g.add(teal_rect, teal_lab, ruler, a_rect, a_ticks, a_lab, b_rect, b_ticks, b_lab, tag)
    g.badge = badge
    g.teal_rect = teal_rect
    g.teal_lab = teal_lab
    g.a_rect = a_rect
    g.a_ticks = a_ticks
    g.a_lab = a_lab
    g.b_rect = b_rect
    g.b_ticks = b_ticks
    g.b_lab = b_lab
    g.tag = tag
    g.left_x = left_x
    g.unit = unit
    g.b_y = b_y
    return g


# =============================================================================
# s00_g7_hook (8.925 s) — NO level badge
# =============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        dish = make_cell_dish(1.15).move_to([-4.6, 0.0, 0])
        dish_lab = T("cell sample", size=28, color=UNKNOWN_COL).next_to(dish, DOWN, buff=0.25)
        self.play(FadeIn(dish, scale=0.92), FadeIn(dish_lab), run_time=0.8)

        # Pull-out lifts one long TEAL horizontal ribbon of 12 single-letter tiles to center
        self.at("unknown protein")
        ribbon = seq_tiles(SEQ_12, color=UNKNOWN_COL, tile_w=0.68, tile_h=0.68, gap=0.08, font_size=30)
        ribbon.move_to([0.45, 0.3, 0])
        # Horizontal connector from the shrunk dish's right rim to the ribbon's left edge
        dish_end_right = np.array([-5.3 + 1.15 * 0.68, 0.3, 0])
        connector = Line(dish_end_right, ribbon.get_left(), color=UNKNOWN_COL, stroke_width=3.0)
        connector.layout_ok = True
        self.play(
            dish.animate.scale(0.68).move_to([-5.3, 0.3, 0]),
            dish_lab.animate.scale(0.85).move_to([-5.3, -0.78, 0]),
            Create(connector),
            LaggedStart(*[FadeIn(t, shift=RIGHT * 0.3) for t in ribbon], lag_ratio=0.07),
            run_time=1.3,
        )

        # Letters step into focus on "string of letters"
        self.at("string of letters")
        unknown_lab = T("unknown protein (schematic)", size=28, color=UNKNOWN_COL).next_to(ribbon, UP, buff=0.28)
        self.play(
            FadeIn(unknown_lab),
            LaggedStart(*[t.box.animate.set_fill(opacity=0.35) for t in ribbon], lag_ratio=0.05),
            run_time=1.0,
        )

        # Bold '?' chip appears beside the TEAL ribbon on the question
        self.at("how can scientists")
        q_chip = RoundedRectangle(
            corner_radius=0.18, width=1.1, height=1.1,
            stroke_color=AMBER, stroke_width=4.0,
            fill_color=AMBER, fill_opacity=0.20,
        ).next_to(ribbon, DOWN, buff=0.55).shift(LEFT * 1.6)
        q_mark = T("?", size=56, color=AMBER, weight=BOLD).move_to(q_chip)
        q_group = VGroup(q_chip, q_mark)
        q_text = T("relatives?  job?", size=34, color=TEXT, weight=BOLD).next_to(q_chip, RIGHT, buff=0.38)
        self.play(FadeIn(q_group, scale=0.8), FadeIn(q_text, shift=RIGHT * 0.15), run_time=0.7)
        # Keep gentle tile focus highlight sweeping across once during question
        self.play(
            LaggedStart(*[t.animate.shift(UP * 0.08) for t in ribbon], lag_ratio=0.05),
            run_time=0.7,
        )
        self.play(
            LaggedStart(*[t.animate.shift(DOWN * 0.08) for t in ribbon], lag_ratio=0.05),
            run_time=0.7,
        )
        self.finish()


# =============================================================================
# s01_title (2.0 s) — Standard TitleCard
# =============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Sequence Alignment and Homology Search"


# =============================================================================
# s02_g7_analogy (20.425 s) — Level badge: Grade 7
# =============================================================================
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge)

        ribbon = seq_tiles(SEQ_12, color=UNKNOWN_COL, tile_w=0.62, tile_h=0.62, gap=0.07, font_size=28)
        ribbon.move_to([1.0, 2.35, 0])
        title = T("sequence alignment & homology search", size=30, color=TEXT, weight=BOLD)
        title.move_to([0.9, 1.55, 0])
        self.play(FadeIn(ribbon), FadeIn(title), run_time=0.6)

        self.at("hunt for shared ancestry")
        sub = T("shared ancestry", size=26, color=REL_COL, weight=BOLD).next_to(title, DOWN, buff=0.14)
        self.play(FadeIn(sub, shift=UP * 0.08), run_time=0.5)

        # Two flat text pages (TEAL and BLUE) slide side by side and highlight shared words GREEN
        self.at("hand")
        p1_box = RoundedRectangle(corner_radius=0.10, width=3.9, height=2.2,
                                  stroke_color=UNKNOWN_COL, stroke_width=2.8, fill_color=UNKNOWN_COL, fill_opacity=0.12)
        p1_lines = VGroup(
            T("2 cups flour", size=26, color=MATCH_COL, weight=BOLD),
            T("1 tsp salt", size=26, color=TEXT),
            T("bake 30 min", size=26, color=MATCH_COL, weight=BOLD),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to(p1_box)
        p1 = VGroup(p1_box, p1_lines).move_to([-2.4, -0.55, 0])

        p2_box = RoundedRectangle(corner_radius=0.10, width=3.9, height=2.2,
                                  stroke_color=REL_COL, stroke_width=2.8, fill_color=REL_COL, fill_opacity=0.12)
        p2_lines = VGroup(
            T("2 cups flour", size=26, color=MATCH_COL, weight=BOLD),
            T("1 tsp sea salt", size=26, color=TEXT),
            T("bake 30 min", size=26, color=MATCH_COL, weight=BOLD),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to(p2_box)
        p2 = VGroup(p2_box, p2_lines).move_to([2.4, -0.55, 0])

        p_tag = T("hand-copied recipes (analogy)", size=24, color=DB_GREY).move_to([0.0, -2.05, 0])
        self.play(FadeIn(p1, shift=RIGHT * 0.25), FadeIn(p2, shift=LEFT * 0.25), FadeIn(p_tag), run_time=0.9)

        # Morph into two 20-letter schematic protein tracks + compact 20-letter alphabet strip
        self.at("20 amino")
        teal_20 = seq_tiles(SEQ_20, color=UNKNOWN_COL, tile_w=0.47, tile_h=0.52, gap=0.04, font_size=22)
        teal_20.move_to([0.0, 0.35, 0])
        aa_strip = seq_tiles(AA_20, color=TEXT, tile_w=0.44, tile_h=0.42, gap=0.04, font_size=22, fill_opacity=0.08)
        aa_strip.move_to([0.0, -1.65, 0])
        aa_lab = T("20 amino-acid letters", size=24, color=TEXT).next_to(aa_strip, DOWN, buff=0.14)
        self.play(
            FadeOut(p1), FadeOut(p2), FadeOut(p_tag), FadeOut(ribbon), FadeOut(sub),
            FadeIn(teal_20),
            LaggedStart(*[FadeIn(t, shift=UP * 0.08) for t in aa_strip], lag_ratio=0.04),
            FadeIn(aa_lab),
            run_time=1.3,
        )

        # Random unrelated GRAY track aligns under TEAL: literally 1 of 20 GREEN
        self.at("random chains match")
        unrel_20 = seq_tiles(UNREL_20, color=DB_GREY, tile_w=0.47, tile_h=0.52, gap=0.04, font_size=22)
        unrel_20.move_to([0.0, -0.58, 0])
        unrel_bars = make_match_bars(teal_20, unrel_20, color=MATCH_COL, stroke_width=4.5)
        unrel_tag = T("1 in 20, schematic", size=26, color=MATCH_COL, weight=BOLD).next_to(unrel_20, DOWN, buff=0.22)
        self.play(
            FadeOut(aa_strip), FadeOut(aa_lab),
            FadeIn(unrel_20, shift=UP * 0.15),
            run_time=0.6,
        )
        # Highlight the single matching column (index 6, letter 'G')
        self.play(
            Create(unrel_bars),
            teal_20[6].box.animate.set_stroke(MATCH_COL, 3.2),
            unrel_20[6].box.animate.set_stroke(MATCH_COL, 3.2).set_fill(MATCH_COL, 0.30),
            FadeIn(unrel_tag),
            run_time=0.7,
        )

        # Swap GRAY for BLUE related track: literally 12 of 20 GREEN + shared ancestor branch
        self.at("far more matches")
        rel_20 = seq_tiles(REL_20, color=REL_COL, tile_w=0.47, tile_h=0.52, gap=0.04, font_size=22)
        rel_20.move_to([0.0, -0.58, 0])
        rel_bars = make_match_bars(teal_20, rel_20, color=MATCH_COL, stroke_width=4.5)
        rel_tag = T("many matches, schematic (12 / 20)", size=26, color=MATCH_COL, weight=BOLD).move_to([0.0, -1.42, 0])
        # Branching link connecting TEAL and BLUE on the right side
        rx = teal_20.get_right()[0] + 0.18
        yt = teal_20.get_y()
        yb = rel_20.get_y()
        ym = (yt + yb) / 2
        branch = VGroup(
            Line([rx, yt, 0], [rx + 0.35, yt, 0], color=MATCH_COL, stroke_width=3.0),
            Line([rx, yb, 0], [rx + 0.35, yb, 0], color=MATCH_COL, stroke_width=3.0),
            Line([rx + 0.35, yt, 0], [rx + 0.35, yb, 0], color=MATCH_COL, stroke_width=3.0),
            Line([rx + 0.35, ym, 0], [rx + 0.58, ym, 0], color=MATCH_COL, stroke_width=3.0),
        )
        anc_lab = T("shared\nancestor", size=24, color=MATCH_COL, weight=BOLD).next_to(branch, RIGHT, buff=0.14)
        # Keep right side inside frame
        if anc_lab.get_right()[0] > 6.35:
            shift_x = anc_lab.get_right()[0] - 6.25
            for mob in (teal_20, rel_20, rel_bars, branch, anc_lab, unrel_20, unrel_bars):
                mob.shift(LEFT * shift_x)

        match_anims = []
        for i, (a, b) in enumerate(zip(SEQ_20, REL_20)):
            if a == b:
                match_anims.append(teal_20[i].box.animate.set_stroke(MATCH_COL, 3.0).set_fill(MATCH_COL, 0.25))
                match_anims.append(rel_20[i].box.animate.set_stroke(MATCH_COL, 3.0).set_fill(MATCH_COL, 0.28))
            else:
                match_anims.append(teal_20[i].box.animate.set_stroke(UNKNOWN_COL, 2.2).set_fill(UNKNOWN_COL, 0.18))
        self.play(
            FadeOut(unrel_20), FadeOut(unrel_bars), FadeOut(unrel_tag),
            FadeIn(rel_20), Create(rel_bars),
            *match_anims,
            FadeIn(rel_tag), Create(branch), FadeIn(anc_lab),
            run_time=1.0,
        )
        self.finish()


# =============================================================================
# s03_hs_gaps (16.1 s) — Badge hops Grade 7 -> High school
# =============================================================================
class S03HsGaps(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge)

        tile_w, tile_h, gap = 0.72, 0.72, 0.10
        step = tile_w + gap
        top_row = seq_tiles(SEQ_12, color=UNKNOWN_COL, tile_w=tile_w, tile_h=tile_h, gap=gap, font_size=30)
        top_row.move_to([0.0, 0.70, 0])
        bot_row = seq_tiles(SEQ_12, color=REL_COL, tile_w=tile_w, tile_h=tile_h, gap=gap, font_size=30)
        bot_row.move_to([0.0, -0.58, 0])
        bars = make_match_bars(top_row, bot_row, color=MATCH_COL, stroke_width=5.0)
        top_lab = T("original", size=24, color=UNKNOWN_COL, weight=BOLD).next_to(top_row, LEFT, buff=0.22)
        bot_lab = T("copy", size=24, color=REL_COL, weight=BOLD).next_to(bot_row, LEFT, buff=0.22)
        # Shift group slightly right so left labels stay well inside frame
        grp = VGroup(top_row, bot_row, bars, top_lab, bot_lab).shift(RIGHT * 0.45)
        self.add(grp)

        self.at("copying errors in")
        hop_badge(self, badge, 1, run_time=0.6)

        # Swap position 3 (index 2: T -> W) in BLUE, turns CORAL
        self.at("swap letters")
        old_tile = bot_row[2]
        new_tile_box = RoundedRectangle(
            corner_radius=0.08, width=tile_w, height=tile_h,
            stroke_color=CORAL, stroke_width=3.2, fill_color=CORAL, fill_opacity=0.26,
        ).move_to(old_tile)
        new_tile_txt = M("W", size=30, color=TEXT).move_to(new_tile_box)
        new_tile = VGroup(new_tile_box, new_tile_txt)
        new_tile.box = new_tile_box
        new_tile.txt = new_tile_txt
        new_tile.letter = "W"
        status_lab = T("substitution", size=26, color=CORAL, weight=BOLD).move_to([0.45, -1.65, 0])
        self.play(
            bars[2].animate.set_color(CORAL),
            FadeOut(old_tile), FadeIn(new_tile),
            FadeIn(status_lab),
            run_time=0.6,
        )

        def shift_and_style(tile, dx, stroke_col, stroke_w, fill_col, fill_op):
            tgt = tile.copy().shift(RIGHT * dx)
            tgt.box.set_stroke(stroke_col, stroke_w).set_fill(fill_col, fill_op)
            return Transform(tile, tgt)

        # Drop position 5 (index 4: V); positions 6..12 (indices 5..11) slide one slot left
        self.at("add and drop them")
        dropped = bot_row[4]
        shifted_tiles = [bot_row[i] for i in range(5, 12)]
        bar_updates = []
        for i in range(4, 11):
            bar_updates.append(bars[i].animate.set_color(CORAL))
        bar_updates.append(bars[11].animate.set_opacity(0.0))
        shift_lab = T("1 missing letter shifts columns 5–11", size=26, color=CORAL, weight=BOLD).move_to([0.45, -1.65, 0])
        self.play(
            FadeOut(dropped, shift=DOWN * 0.45),
            *[shift_and_style(t, -step, CORAL, 2.8, CORAL, 0.20) for t in shifted_tiles],
            *bar_updates,
            swap(status_lab, shift_lab, run_time=0.5),
            run_time=1.0,
        )
        # Highlight overhanging TEAL tile 12 and step mismatch highlights along columns 5..11
        overhang_lab = T("overhang", size=22, color=CORAL).next_to(top_row[11], UP, buff=0.14)
        self.play(
            top_row[11].box.animate.set_stroke(CORAL, 3.0),
            FadeIn(overhang_lab),
            run_time=0.5,
        )
        self.play(
            LaggedStart(*[bars[i].animate.set_stroke(width=8.0) for i in range(4, 11)], lag_ratio=0.18),
            run_time=1.8,
        )
        self.play(
            LaggedStart(*[bars[i].animate.set_stroke(width=5.0) for i in range(4, 11)], lag_ratio=0.12),
            run_time=1.0,
        )

        # Insert ORANGE '-' gap at position 5; positions 6..12 slide one slot right, restoring GREEN
        self.at("insert gaps")
        gap_pos = np.array([top_row[4].get_x(), bot_row.get_y(), 0])
        gap_box = RoundedRectangle(
            corner_radius=0.08, width=tile_w, height=tile_h,
            stroke_color=ORANGE, stroke_width=3.6, fill_color=ORANGE, fill_opacity=0.25,
        ).move_to(gap_pos)
        gap_txt = M("-", size=36, color=ORANGE).move_to(gap_box)
        gap_tile = VGroup(gap_box, gap_txt)
        gap_lab = T("gap", size=26, color=ORANGE, weight=BOLD).next_to(gap_tile, DOWN, buff=0.22)
        restore_lab = T("gap restores matching columns 6–12", size=26, color=MATCH_COL, weight=BOLD).move_to([0.45, -2.28, 0])
        self.play(
            *[shift_and_style(t, step, REL_COL, 2.4, REL_COL, 0.20) for t in shifted_tiles],
            top_row[11].box.animate.set_stroke(UNKNOWN_COL, 2.2),
            FadeOut(overhang_lab),
            FadeIn(gap_tile, shift=DOWN * 0.35),
            FadeIn(gap_lab),
            bars[4].animate.set_color(ORANGE),
            LaggedStart(*[bars[i].animate.set_color(MATCH_COL).set_opacity(1.0) for i in range(5, 12)], lag_ratio=0.10),
            swap(shift_lab, restore_lab, run_time=0.5),
            run_time=1.4,
        )
        self.finish()


# =============================================================================
# s04_hs_search (16.125 s) — Level badge: High school
# =============================================================================
class S04HsSearch(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # Build aligned TEAL and BLUE (with substitution W at pos 3 and ORANGE gap at pos 5)
        tile_w, tile_h, gap = 0.56, 0.56, 0.07
        top_letters = SEQ_12
        bot_letters = list("MKWLVAGPRSDF")
        bot_letters[4] = "-"  # gap at index 4 (pos 5)
        top_row = seq_tiles(top_letters, color=UNKNOWN_COL, tile_w=tile_w, tile_h=tile_h, gap=gap, font_size=26)
        bot_row = seq_tiles(bot_letters, color=REL_COL, tile_w=tile_w, tile_h=tile_h, gap=gap, font_size=26)
        # Style mismatch and gap
        bot_row[2].box.set_stroke(CORAL, 3.0).set_fill(CORAL, 0.26)
        bot_row[4].box.set_stroke(ORANGE, 3.2).set_fill(ORANGE, 0.25)
        bot_row[4].txt.set_color(ORANGE)

        top_row.move_to([-1.2, 0.85, 0])
        bot_row.move_to([-1.2, -0.25, 0])
        bars = make_match_bars(top_row, bot_row, color=MATCH_COL, stroke_width=4.0)
        bars[2].set_color(CORAL)
        bars[4].set_color(ORANGE)
        self.add(top_row, bot_row, bars)

        # Live score readout at right driven by ValueTracker
        score = ValueTracker(0)
        score_box = RoundedRectangle(corner_radius=0.14, width=2.8, height=1.8,
                                     stroke_color=TEXT, stroke_width=2.6, fill_color="#121A24", fill_opacity=0.8)
        score_box.move_to([4.6, 0.30, 0])
        score_title = T("score (schematic)", size=24, color=DB_GREY).move_to([4.6, 0.85, 0])
        score_num = always_redraw(lambda: M(
            f"{score.get_value():+.0f}", size=48,
            color=(MATCH_COL if score.get_value() >= 0 else CORAL),
        ).move_to([4.6, 0.15, 0]))
        self.add(score_box, score_title, score_num)

        # Matches earn points (+1 each schematic -> 10 matches)
        self.at("matches earn points")
        m_note = T("match: + points", size=24, color=MATCH_COL, weight=BOLD).move_to([4.6, -0.95, 0])
        self.play(FadeIn(m_note), run_time=0.25)
        self.play(
            score.animate.set_value(10),
            LaggedStart(*[bars[i].animate.set_stroke(width=7.5) for i in [0, 1, 3, 5, 6, 7, 8, 9, 10, 11]], lag_ratio=0.06),
            run_time=1.0,
        )

        # Gap costs points (-3 schematic -> 10 - 3 = +7)
        self.at("each gap costs points")
        g_note = T("gap penalty", size=24, color=ORANGE, weight=BOLD).move_to([4.6, -0.95, 0])
        self.play(
            swap(m_note, g_note, run_time=0.35),
            bars[4].animate.set_stroke(width=7.5),
            score.animate.set_value(7),
            run_time=0.8,
        )

        # Free gaps demo: unrelated GRAY string with 4 ORANGE dashes -> score drops below zero (2 - 12 = -10)
        self.at("free gaps")
        unrel_letters = list("A-T-C-G-QNHY")
        unrel_row = seq_tiles(unrel_letters, color=DB_GREY, tile_w=tile_w, tile_h=tile_h, gap=gap, font_size=26)
        for idx in (1, 3, 5, 7):
            unrel_row[idx].box.set_stroke(ORANGE, 3.2).set_fill(ORANGE, 0.25)
            unrel_row[idx].txt.set_color(ORANGE)
        for idx in (2, 6):
            unrel_row[idx].box.set_stroke(MATCH_COL, 3.0).set_fill(MATCH_COL, 0.22)
        unrel_row.move_to([-1.2, -0.25, 0])
        unrel_bars = make_match_bars(top_row, unrel_row, color=MATCH_COL, stroke_width=5.0)
        unrel_tag = T("4 gaps outweigh 2 matches", size=24, color=ORANGE, weight=BOLD).move_to([-1.2, -1.10, 0])
        self.play(
            FadeOut(bot_row), FadeOut(bars),
            FadeIn(unrel_row), Create(unrel_bars), FadeIn(unrel_tag),
            score.animate.set_value(-10),
            run_time=1.1,
        )

        # Database scan: TEAL query sweeps down past stack of 5 GRAY database tracks; only best hit turns BLUE
        self.at("scans protein databases")
        db_tracks = VGroup()
        db_y = [1.05, 0.35, -0.35, -1.05, -1.75]
        db_labels = ["DB 1", "DB 2", "DB 3", "DB 4", "DB 5"]
        hit_idx = 2
        for i, y in enumerate(db_y):
            bar = RoundedRectangle(
                corner_radius=0.06, width=5.6, height=0.44,
                stroke_color=DB_GREY, stroke_width=2.2,
                fill_color=DB_GREY, fill_opacity=0.14,
            ).move_to([-0.8, y, 0])
            lab = M(db_labels[i], size=22, color=DB_GREY).next_to(bar, LEFT, buff=0.16)
            db_tracks.add(VGroup(bar, lab))
        db_title = T("protein database, schematic", size=24, color=DB_GREY).move_to([-0.8, -2.35, 0])

        query_bar = RoundedRectangle(
            corner_radius=0.06, width=5.6, height=0.44,
            stroke_color=UNKNOWN_COL, stroke_width=3.2,
            fill_color=UNKNOWN_COL, fill_opacity=0.30,
        ).move_to([-0.8, 1.80, 0])
        query_lab = T("query", size=24, color=TEXT, weight=BOLD).move_to(query_bar)

        self.play(
            FadeOut(top_row), FadeOut(unrel_row), FadeOut(unrel_bars), FadeOut(unrel_tag), FadeOut(g_note),
            FadeOut(score_box), FadeOut(score_title), FadeOut(score_num),
            FadeIn(db_tracks), FadeIn(db_title),
            FadeIn(query_bar), FadeIn(query_lab),
            run_time=0.7,
        )

        # Live score bar on right during scan
        sb_bg = RoundedRectangle(corner_radius=0.06, width=0.65, height=3.0,
                                 stroke_color=TEXT, stroke_width=2.0, fill_color="#121A24", fill_opacity=0.7).move_to([3.5, -0.35, 0])
        sb_lab = T("score", size=24, color=TEXT).next_to(sb_bg, UP, buff=0.14)
        sb_val = ValueTracker(0.15)
        sb_fill = always_redraw(lambda: Rectangle(
            width=0.53, height=max(0.08, 2.86 * sb_val.get_value()),
            stroke_width=0, fill_color=(MATCH_COL if sb_val.get_value() > 0.6 else DB_GREY), fill_opacity=0.85,
        ).move_to([3.5, -1.80 + max(0.08, 2.86 * sb_val.get_value()) / 2, 0]))
        self.add(sb_bg, sb_lab, sb_fill)

        # Sweep scan highlight across DB tracks; lock best hit (DB 3) cleanly beneath query with zero overlap
        scan_box = RoundedRectangle(
            corner_radius=0.07, width=5.76, height=0.56,
            stroke_color=UNKNOWN_COL, stroke_width=3.2, fill_opacity=0.0,
        ).move_to([-0.8, 1.05, 0])
        self.play(FadeIn(scan_box), sb_val.animate.set_value(0.22), run_time=0.45)
        self.play(scan_box.animate.move_to([-0.8, 0.35, 0]), sb_val.animate.set_value(0.30), run_time=0.50)
        self.play(
            scan_box.animate.move_to([-0.8, -0.35, 0]).set_stroke(MATCH_COL, 3.6),
            db_tracks[hit_idx][0].animate.set_stroke(REL_COL, 3.4).set_fill(REL_COL, 0.32),
            db_tracks[hit_idx][1].animate.set_color(REL_COL),
            sb_val.animate.set_value(0.92),
            run_time=0.65,
        )
        other_tracks = VGroup(*[db_tracks[i] for i in range(len(db_tracks)) if i != hit_idx])
        win_ticks = VGroup(*[
            Line([x, 1.80 - 0.24, 0], [x, 0.85 + 0.24, 0], color=MATCH_COL, stroke_width=3.0)
            for x in np.linspace(-3.3, 1.7, 14)
        ])
        for wt in win_ticks:
            wt.layout_ok = True
        self.play(
            FadeOut(other_tracks), FadeOut(scan_box),
            db_tracks[hit_idx].animate.shift(UP * 1.20),
            run_time=0.65,
        )
        self.play(Create(win_ticks), run_time=0.5)

        # Homology label
        self.at("homology")
        hom_lab = T("homology (shared ancestor)", size=28, color=MATCH_COL, weight=BOLD).move_to([0.2, 2.60, 0])
        self.play(FadeIn(hom_lab, shift=UP * 0.1), run_time=0.5)

        # Dashed job badge with '?' beside TEAL track
        self.at("suggesting a similar job")
        job_rect = DashedVMobject(
            RoundedRectangle(corner_radius=0.12, width=2.2, height=0.80, stroke_color=AMBER, stroke_width=3.0),
            num_dashes=16,
        ).move_to([5.0, 0.21, 0])
        job_txt = T("similar job?", size=24, color=AMBER, weight=BOLD).move_to(job_rect)
        job_badge = VGroup(job_rect, job_txt)
        self.play(FadeIn(job_badge, shift=LEFT * 0.15), run_time=0.6)
        self.finish()


# =============================================================================
# s05_hs_uses (12.225 s) — Level badge: High school
# =============================================================================
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # Aligned TEAL and BLUE pair shrinks neatly to left center
        pair = VGroup(
            RoundedRectangle(corner_radius=0.07, width=3.4, height=0.42,
                             stroke_color=UNKNOWN_COL, stroke_width=2.6, fill_color=UNKNOWN_COL, fill_opacity=0.22),
            RoundedRectangle(corner_radius=0.07, width=3.4, height=0.42,
                             stroke_color=REL_COL, stroke_width=2.6, fill_color=REL_COL, fill_opacity=0.22),
        ).arrange(DOWN, buff=0.28).move_to([-3.8, -0.35, 0])
        ticks = VGroup(*[
            Line([x, pair[0].get_bottom()[1] - 0.02, 0], [x, pair[1].get_top()[1] + 0.02, 0],
                 color=MATCH_COL, stroke_width=3.0)
            for x in np.linspace(-5.1, -2.5, 8)
        ])
        for t in ticks:
            t.layout_ok = True
        self.add(pair, ticks)

        # Three small labeled objects popping in one per spoken clause (no people, no big cards)
        # 1. Evolutionary biologist — branching species tree icon
        self.at("evolutionary biologists")
        tree_icon = VGroup(
            Line([-0.9, 1.55, 0], [-0.3, 1.55, 0], color=TEXT, stroke_width=3.0),
            Line([-0.3, 1.55, 0], [-0.3, 2.05, 0], color=TEXT, stroke_width=3.0),
            Line([-0.3, 1.55, 0], [-0.3, 1.05, 0], color=TEXT, stroke_width=3.0),
            Line([-0.3, 2.05, 0], [0.35, 2.05, 0], color=MATCH_COL, stroke_width=3.0),
            Line([-0.3, 1.05, 0], [0.15, 1.05, 0], color=TEXT, stroke_width=3.0),
            Line([0.15, 1.32, 0], [0.15, 0.78, 0], color=TEXT, stroke_width=3.0),
            Line([0.15, 1.32, 0], [0.55, 1.32, 0], color=REL_COL, stroke_width=3.0),
            Line([0.15, 0.78, 0], [0.55, 0.78, 0], color=UNKNOWN_COL, stroke_width=3.0),
        )
        lab1 = T("evolutionary biologist", size=28, color=TEXT, weight=BOLD).move_to([1.35, 1.55, 0], aligned_edge=LEFT)
        arr1 = Arrow(pair.get_right() + RIGHT * 0.1, [-1.10, 1.55, 0], color=TEAL, stroke_width=2.6, buff=0.08)
        self.play(Create(arr1), FadeIn(tree_icon, scale=0.85), FadeIn(lab1, shift=RIGHT * 0.1), run_time=0.7)

        # 2. Clinical geneticist — short DNA strip with one CORAL-flagged letter
        self.at("clinical geneticists")
        dna_strip = seq_tiles(list("ATGCCG"), color=TEXT, tile_w=0.38, tile_h=0.46, gap=0.04, font_size=22, fill_opacity=0.10)
        dna_strip[3].box.set_stroke(CORAL, 3.4).set_fill(CORAL, 0.35)
        dna_strip.move_to([-0.25, -0.35, 0])
        lab2 = T("clinical geneticist", size=28, color=TEXT, weight=BOLD).move_to([1.35, -0.35, 0], aligned_edge=LEFT)
        arr2 = Arrow(pair.get_right() + RIGHT * 0.1, [-1.62, -0.35, 0], color=TEAL, stroke_width=2.6, buff=0.08)
        self.play(Create(arr2), FadeIn(dna_strip, scale=0.85), FadeIn(lab2, shift=RIGHT * 0.1), run_time=0.7)

        # 3. Microbiologist — Petri dish icon with microbe dot and sequence tag
        self.at("microbiologists")
        petri = VGroup(
            Circle(radius=0.52, color=TEXT, stroke_width=2.8, fill_color=UNKNOWN_COL, fill_opacity=0.12),
            Dot([0.12, 0.10, 0], radius=0.14, color=MATCH_COL),
            M("ATG", size=22, color=TEXT).move_to([-0.06, -0.18, 0]),
        ).move_to([-0.25, -2.15, 0])
        lab3 = T("microbiologist", size=28, color=TEXT, weight=BOLD).move_to([1.35, -2.15, 0], aligned_edge=LEFT)
        arr3 = Arrow(pair.get_right() + RIGHT * 0.1, [-0.95, -2.15, 0], color=TEAL, stroke_width=2.6, buff=0.08)
        self.play(Create(arr3), FadeIn(petri, scale=0.85), FadeIn(lab3, shift=RIGHT * 0.1), run_time=0.7)
        self.finish()


# =============================================================================
# s06_col_readout (19.825 s) — Badge hops High school -> College
# =============================================================================
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        bar_w = 8.4
        teal_bar = RoundedRectangle(
            corner_radius=0.08, width=bar_w, height=0.52,
            stroke_color=UNKNOWN_COL, stroke_width=2.8, fill_color=UNKNOWN_COL, fill_opacity=0.22,
        ).move_to([0.2, 0.90, 0])
        blue_bar = RoundedRectangle(
            corner_radius=0.08, width=bar_w, height=0.52,
            stroke_color=REL_COL, stroke_width=2.8, fill_color=REL_COL, fill_opacity=0.22,
        ).move_to([0.2, -0.15, 0])
        ticks = VGroup(*[
            Line([x, teal_bar.get_bottom()[1] - 0.02, 0], [x, blue_bar.get_top()[1] + 0.02, 0],
                 color=MATCH_COL, stroke_width=3.2)
            for x in np.linspace(-3.7, 4.1, 20)
        ])
        for t in ticks:
            t.layout_ok = True
        self.add(teal_bar, blue_bar, ticks)

        self.at("percent identity divides")
        hop_badge(self, badge, 2, run_time=0.6)
        formula = T("percent identity = (matches / aligned span) × 100%", size=28, color=TEXT, weight=BOLD)
        formula.move_to([0.0, -1.25, 0])
        self.play(FadeIn(formula, shift=UP * 0.12), run_time=0.8)

        # Short stretches match easily by luck in huge databases
        self.at("short stretches match")
        db_rows = VGroup()
        for k, y in enumerate([1.00, 0.45, -0.10, -0.65]):
            r = RoundedRectangle(
                corner_radius=0.06, width=9.6, height=0.36,
                stroke_color=DB_GREY, stroke_width=2.0, fill_color=DB_GREY, fill_opacity=0.14,
            ).move_to([0.2, y, 0])
            db_rows.add(r)
        patch1 = RoundedRectangle(
            corner_radius=0.05, width=0.96, height=0.36,
            stroke_color=PURPLE, stroke_width=3.0, fill_color=PURPLE, fill_opacity=0.45,
        ).move_to([-2.0, 0.45, 0])
        patch2 = RoundedRectangle(
            corner_radius=0.05, width=0.96, height=0.36,
            stroke_color=PURPLE, stroke_width=3.0, fill_color=PURPLE, fill_opacity=0.45,
        ).move_to([2.4, -0.10, 0])
        p_ticks1 = VGroup(*[
            Line([x, 0.45 + 0.16, 0], [x, 0.45 - 0.16, 0], color=TEXT, stroke_width=2.0)
            for x in np.linspace(-2.35, -1.65, 5)
        ])
        p_ticks2 = VGroup(*[
            Line([x, -0.10 + 0.16, 0], [x, -0.10 - 0.16, 0], color=TEXT, stroke_width=2.0)
            for x in np.linspace(2.05, 2.75, 5)
        ])
        for ln in (*p_ticks1, *p_ticks2):
            ln.layout_ok = True
        luck_lab = T("random 10-letter matches", size=26, color=PURPLE, weight=BOLD).move_to([0.2, -1.28, 0])
        self.play(
            FadeOut(formula), FadeOut(blue_bar), FadeOut(ticks),
            teal_bar.animate.move_to([0.2, 1.65, 0]),
            FadeIn(db_rows),
            run_time=0.7,
        )
        self.play(
            FadeIn(patch1, scale=1.12), FadeIn(patch2, scale=1.12),
            Create(p_ticks1), Create(p_ticks2),
            FadeIn(luck_lab),
            run_time=0.7,
        )

        # Check the E-value: horizontal log-scale gauge from 10^-6 (left) to 10 (right)
        self.at("check the e")
        gx0, gx1, gy = -4.6, 4.6, -2.18
        axis_ln = Line([gx0, gy, 0], [gx1, gy, 0], color=TEXT, stroke_width=3.5)
        e_ticks_data = [("10⁻⁶", 0), ("10⁻⁵", 1), ("10⁻⁴", 2), ("10⁻³", 3), ("10⁻²", 4), ("10⁻¹", 5), ("1", 6), ("10", 7)]
        e_ticks = VGroup()
        e_labs = VGroup()
        for txt, idx in e_ticks_data:
            px = gx0 + (gx1 - gx0) * idx / 7.0
            tk = Line([px, gy - 0.10, 0], [px, gy + 0.10, 0], color=TEXT, stroke_width=2.6)
            tk.layout_ok = True
            e_ticks.add(tk)
            if idx in (0, 2, 4, 6, 7):
                lb = M(txt, size=24, color=TEXT).move_to([px, gy - 0.42, 0])
                e_labs.add(lb)
        g_title = T("E-value (expected chance hits)", size=26, color=TEXT, weight=BOLD).move_to([0.0, gy + 0.65, 0])
        sc_tag = scope_tag("schematic", size=24, color=DB_GREY)
        self.play(
            db_rows.animate.set_opacity(0.35),
            patch1.animate.set_opacity(0.35),
            patch2.animate.set_opacity(0.35),
            p_ticks1.animate.set_opacity(0.35),
            p_ticks2.animate.set_opacity(0.35),
            FadeOut(luck_lab),
            Create(axis_ln), FadeIn(e_ticks), FadeIn(e_labs), FadeIn(g_title), FadeIn(sc_tag),
            run_time=0.9,
        )

        # Pointer slides left from 10 toward 10^-6 as GREEN 'stronger evidence' lights up
        self.at("lower e")
        ptr_x = ValueTracker(gx1)
        pointer = always_redraw(lambda: Triangle(color=MATCH_COL, fill_color=MATCH_COL, fill_opacity=0.95)
                                .scale(0.20).rotate(PI).move_to([ptr_x.get_value(), gy + 0.25, 0]))
        strong_lab = T("stronger evidence", size=26, color=MATCH_COL, weight=BOLD).move_to([gx0 + 1.35, gy - 0.92, 0])
        self.add(pointer)
        self.play(
            ptr_x.animate.set_value(gx0 + 0.15),
            FadeIn(strong_lab, shift=LEFT * 0.2),
            run_time=1.3,
            rate_func=smooth,
        )
        self.finish()


# =============================================================================
# s07_col_predict (15.775 s) — Level badge: College
# =============================================================================
class S07ColPredict(SpokenScene):
    def construct(self):
        w = make_predict_world(with_badge=True, fill_hit_b=False)
        self.add(w.badge, w.teal_rect, w.teal_lab, w.tag)

        self.at("hit a")
        self.play(FadeIn(w.a_rect), Create(w.a_ticks), FadeIn(w.a_lab), run_time=0.8)

        self.at("hit b")
        self.play(FadeIn(w.b_rect), Create(w.b_ticks), FadeIn(w.b_lab), run_time=0.9)

        self.at("which better supports")
        q = question_card("Which better supports homology?", y=-3.05, size=30, max_w=9.2)
        self.play(FadeIn(q, shift=UP * 0.1), run_time=0.6)
        self.finish()


# =============================================================================
# s08_pause (4.5 s) — Silent PredictPause, NO level badge per TASK.md
# =============================================================================
class S08Pause(PredictPause):
    QUESTION = "Which better supports homology?"
    CARD = {"y": -3.05, "size": 30, "max_w": 9.2}
    RING_AT = (5.70, -2.35, 0)
    SECONDS = 4.5

    def backdrop(self):
        return make_predict_world(with_badge=False, fill_hit_b=False)


# =============================================================================
# s09_col_answer (18.6 s) — Level badge: College
# =============================================================================
class S09ColAnswer(SpokenScene):
    def construct(self):
        w = make_predict_world(with_badge=True, fill_hit_b=False)
        q = question_card("Which better supports homology?", y=-3.05, size=30, max_w=9.2)
        self.add(w, q)

        # On "hit b", Hit B fills BLUE with crisp highlight, question card fades out
        self.at("hit b")
        self.play(
            FadeOut(q),
            w.b_rect.animate.set_stroke(MATCH_COL, 3.6).set_fill(REL_COL, 0.34),
            run_time=0.7,
        )

        # Hit A arithmetic: 8 / 10 = 80%
        self.at("8 over 10")
        a_pct = M("8 / 10 = 80%", size=26, color=TEXT).move_to([2.6, 1.48, 0], aligned_edge=LEFT)
        self.play(FadeIn(a_pct, shift=RIGHT * 0.1), run_time=0.5)

        # AMBER caution badge on E-value = 2 as Hit A dims
        self.at("e value of 2")
        a_warn = chip("E-value = 2 (chance hit)", AMBER, size=24, pad=0.14).move_to([0.2, 2.28, 0])
        self.play(
            FadeIn(a_warn),
            w.a_rect.animate.set_opacity(0.40),
            w.a_ticks.animate.set_opacity(0.40),
            w.a_lab.animate.set_opacity(0.55),
            a_pct.animate.set_opacity(0.55),
            run_time=0.7,
        )

        # Hit B arithmetic: 35 / 100 = 35%
        self.at("35 over 100")
        b_pct = M("35 / 100 = 35%", size=26, color=TEXT).move_to([-0.85, -1.90, 0])
        self.play(
            FadeIn(b_pct, shift=RIGHT * 0.1),
            LaggedStart(*[t.animate.set_stroke(width=4.6) for t in w.b_ticks], lag_ratio=0.03),
            run_time=1.4,
        )

        # Faint GRAY row of 5 scattered ticks under 100-letter span
        self.at("random chains would match")
        chance_idx = [9, 28, 52, 71, 88]
        chance_ticks = VGroup(*[
            Line(
                [w.left_x + (i + 0.5) * w.unit, w.b_rect.get_bottom()[1] - 0.04, 0],
                [w.left_x + (i + 0.5) * w.unit, w.b_rect.get_bottom()[1] - 0.22, 0],
                color=DB_GREY, stroke_width=3.6,
            )
            for i in chance_idx
        ])
        for ln in chance_ticks:
            ln.layout_ok = True
        chance_lab = T("chance: about 5 / 100", size=24, color=DB_GREY).move_to([0.0, -2.62, 0])
        self.play(
            LaggedStart(*[Create(ln) for ln in chance_ticks], lag_ratio=0.14),
            FadeIn(chance_lab),
            run_time=1.1,
        )

        # GREEN badge E-value < 10^-6 (unlikely)
        self.at("tiny e value")
        b_good = chip("E-value < 10⁻⁶ (unlikely)", MATCH_COL, size=24, pad=0.14).move_to([3.55, -1.90, 0])
        self.play(FadeIn(b_good, scale=1.06), run_time=0.6)
        self.finish()


# =============================================================================
# s10_grad_controls (18.675 s) — Badge hops College -> Graduate
# =============================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        # Initial placeholder bar carried in so frame isn't empty on entry
        q_row = seq_tiles(list("MKTLVA"), color=UNKNOWN_COL, tile_w=0.44, tile_h=0.44, gap=0.05, font_size=22)
        q_row.move_to([-4.2, 0.58, 0])
        self.add(q_row)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # Panel 1: Shuffled query control + repetitive letters warning
        self.at("shuffled")
        p1_lab = T("shuffled query", size=24, color=TEXT, weight=BOLD).move_to([-4.2, 1.25, 0])
        rng = np.random.default_rng(11)
        shuf = list("MKTLVA")
        rng.shuffle(shuf)
        shuf_row = seq_tiles(shuf, color=UNKNOWN_COL, tile_w=0.44, tile_h=0.44, gap=0.05, font_size=22)
        shuf_row.move_to([-4.2, 0.58, 0])
        base_y = -1.95
        baseline = Line([-5.1, base_y, 0], [-3.3, base_y, 0], color=DB_GREY, stroke_width=2.2)
        low_bar = RoundedRectangle(corner_radius=0.04, width=0.70, height=0.30,
                                   stroke_color=DB_GREY, stroke_width=2.0, fill_color=DB_GREY, fill_opacity=0.45)
        low_bar.move_to([-4.2, base_y + 0.15, 0])
        low_lab = T("expected: weak", size=22, color=DB_GREY).move_to([-4.2, -2.35, 0])
        self.play(
            FadeIn(p1_lab),
            Transform(q_row, shuf_row),
            Create(baseline), FadeIn(low_bar), FadeIn(low_lab),
            run_time=0.8,
        )

        self.at("repetitive letters")
        p1_rep_lab = T("repetitive letters", size=24, color=AMBER, weight=BOLD).move_to([-4.2, 1.25, 0])
        q_run = seq_tiles(list("QQQQQQ"), color=AMBER, tile_w=0.44, tile_h=0.44, gap=0.05, font_size=22)
        q_run.move_to([-4.2, 0.58, 0])
        q_db = seq_tiles(list("QQQQQQ"), color=DB_GREY, tile_w=0.44, tile_h=0.44, gap=0.05, font_size=22)
        q_db.move_to([-4.2, -0.02, 0])
        q_db_lab = T("Q-rich DB", size=22, color=DB_GREY).move_to([-4.2, -0.52, 0])
        spike_h = 1.10
        spike = DashedVMobject(
            RoundedRectangle(corner_radius=0.05, width=0.70, height=spike_h, stroke_color=AMBER, stroke_width=3.2),
            num_dashes=16,
        ).move_to([-4.2, base_y + spike_h / 2, 0])
        rep_score_lab = T("fake high score", size=22, color=AMBER, weight=BOLD).move_to([-4.2, -2.35, 0])
        self.play(
            swap(p1_lab, p1_rep_lab, run_time=0.4),
            Transform(q_row, q_run),
            FadeIn(q_db, shift=UP * 0.08), FadeIn(q_db_lab),
            FadeOut(low_bar),
            swap(low_lab, rep_score_lab, run_time=0.4),
            Create(spike),
            run_time=0.8,
        )
        p1_group = VGroup(p1_rep_lab, q_row, q_db, q_db_lab, baseline, spike, rep_score_lab)

        # Panel 2: Known relative control
        self.at("a known relative")
        p2_lab = T("known relative", size=24, color=TEXT, weight=BOLD).move_to([0.0, 1.05, 0])
        rel_pair = VGroup(
            RoundedRectangle(corner_radius=0.06, width=2.8, height=0.38, stroke_color=UNKNOWN_COL, stroke_width=2.4,
                             fill_color=UNKNOWN_COL, fill_opacity=0.22),
            RoundedRectangle(corner_radius=0.06, width=2.8, height=0.38, stroke_color=REL_COL, stroke_width=2.4,
                             fill_color=REL_COL, fill_opacity=0.22),
        ).arrange(DOWN, buff=0.14).move_to([0.0, 0.25, 0])
        tall_bar = RoundedRectangle(corner_radius=0.06, width=0.80, height=1.45,
                                    stroke_color=MATCH_COL, stroke_width=2.6, fill_color=MATCH_COL, fill_opacity=0.55)
        tall_bar.move_to([0.0, -0.85, 0])
        p2_note = T("should score high", size=22, color=MATCH_COL, weight=BOLD).move_to([0.0, -1.85, 0])
        self.play(
            p1_group.animate.set_opacity(0.45),
            FadeIn(p2_lab), FadeIn(rel_pair), FadeIn(tall_bar), FadeIn(p2_note),
            run_time=0.8,
        )

        self.at("missing it")
        empty_bar = DashedVMobject(
            RoundedRectangle(corner_radius=0.06, width=0.80, height=1.45, stroke_color=AMBER, stroke_width=3.2),
            num_dashes=16,
        ).move_to([0.0, -0.85, 0])
        strict_lab = T("too strict?", size=24, color=AMBER, weight=BOLD).move_to([0.0, -1.85, 0])
        self.play(
            FadeOut(tall_bar), Create(empty_bar),
            swap(p2_note, strict_lab, run_time=0.4),
            run_time=0.7,
        )
        p2_group = VGroup(p2_lab, rel_pair, empty_bar, strict_lab)

        # Panel 3: Second gene tree check
        self.at("a second gene")
        def mini_tree_3(cx, cy, leaves, highlight_mid=False):
            stem = Line([cx - 0.85, cy, 0], [cx - 0.45, cy, 0], color=TEXT, stroke_width=2.6)
            v_out = Line([cx - 0.45, cy - 0.42, 0], [cx - 0.45, cy + 0.30, 0], color=TEXT, stroke_width=2.6)
            b_bot = Line([cx - 0.45, cy - 0.42, 0], [cx + 0.45, cy - 0.42, 0], color=TEXT, stroke_width=2.6)
            stem_in = Line([cx - 0.45, cy + 0.30, 0], [cx - 0.05, cy + 0.30, 0], color=TEXT, stroke_width=2.6)
            v_in = Line([cx - 0.05, cy + 0.06, 0], [cx - 0.05, cy + 0.54, 0], color=TEXT, stroke_width=2.6)
            b_top = Line([cx - 0.05, cy + 0.54, 0], [cx + 0.45, cy + 0.54, 0], color=TEXT, stroke_width=2.6)
            b_mid = Line(
                [cx - 0.05, cy + 0.06, 0], [cx + 0.45, cy + 0.06, 0],
                color=(AMBER if highlight_mid else TEXT),
                stroke_width=(3.8 if highlight_mid else 2.6),
            )
            l_top = M(leaves[0], size=22, color=TEXT).move_to([cx + 0.68, cy + 0.54, 0])
            l_mid = M(leaves[1], size=22, color=(AMBER if highlight_mid else TEXT)).move_to([cx + 0.68, cy + 0.06, 0])
            l_bot = M(leaves[2], size=22, color=TEXT).move_to([cx + 0.68, cy - 0.42, 0])
            return VGroup(stem, v_out, b_bot, stem_in, v_in, b_top, b_mid, l_top, l_mid, l_bot)

        t1 = mini_tree_3(3.9, 0.72, leaves=("A", "C", "B"), highlight_mid=False)
        t1_lab = T("Gene 1 tree", size=22, color=TEXT, weight=BOLD).move_to([3.9, 1.55, 0])
        t2 = mini_tree_3(3.9, -1.62, leaves=("A", "B", "C"), highlight_mid=False)
        t2_lab = T("Gene 2 tree", size=22, color=TEXT, weight=BOLD).move_to([3.9, -0.78, 0])
        self.play(
            p2_group.animate.set_opacity(0.45),
            FadeIn(t1), FadeIn(t1_lab), FadeIn(t2), FadeIn(t2_lab),
            run_time=0.8,
        )

        self.at("misleads")
        t1_warn = mini_tree_3(3.9, 0.72, leaves=("A", "C", "B"), highlight_mid=True)
        mis_lab = T("swapped branch!", size=22, color=AMBER, weight=BOLD).move_to([3.9, -0.10, 0])
        self.play(Transform(t1, t1_warn), FadeIn(mis_lab), run_time=0.6)
        self.finish()


# =============================================================================
# s11_grad_limits (18.825 s) — Level badge: Graduate
# =============================================================================
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        dish = make_cell_dish(0.62).move_to([-1.6, 2.25, 0])
        teal_bar = RoundedRectangle(
            corner_radius=0.07, width=4.6, height=0.46,
            stroke_color=UNKNOWN_COL, stroke_width=2.8, fill_color=UNKNOWN_COL, fill_opacity=0.22,
        ).move_to([1.6, 2.25, 0])
        conn = Line(dish.get_right(), teal_bar.get_left(), color=UNKNOWN_COL, stroke_width=2.6)
        conn.layout_ok = True
        clue_badge = chip("clue, not proof", AMBER, size=26, pad=0.16).move_to([1.6, 1.35, 0])
        self.add(dish, conn, teal_bar)
        self.play(FadeIn(clue_badge, scale=1.08), run_time=0.55)

        # (1) Convergence: two distant PURPLE tree branches independently gain same short stretch
        self.at("convergence")
        c_left = VGroup(
            Line([-5.3, -1.35, 0], [-4.5, -0.35, 0], color=PURPLE, stroke_width=3.0),
            RoundedRectangle(corner_radius=0.04, width=0.55, height=0.24, stroke_color=PURPLE, stroke_width=2.2,
                             fill_color=PURPLE, fill_opacity=0.55).move_to([-4.5, -0.10, 0]),
        )
        c_right = VGroup(
            Line([-2.9, -1.35, 0], [-3.7, -0.35, 0], color=PURPLE, stroke_width=3.0),
            RoundedRectangle(corner_radius=0.04, width=0.55, height=0.24, stroke_color=PURPLE, stroke_width=2.2,
                             fill_color=PURPLE, fill_opacity=0.55).move_to([-3.7, -0.10, 0]),
        )
        c_lab = T("convergence", size=24, color=PURPLE, weight=BOLD).move_to([-4.1, -1.85, 0])
        p1 = VGroup(c_left, c_right, c_lab)
        self.play(Create(c_left[0]), Create(c_right[0]), FadeIn(c_left[1]), FadeIn(c_right[1]), FadeIn(c_lab), run_time=0.9)

        # (2) Switch jobs over time: two BLUE relatives split from one ancestor carrying different shapes
        self.at("switch jobs")
        stem = Line([0.0, -1.35, 0], [0.0, -0.75, 0], color=REL_COL, stroke_width=3.0)
        b_l = Line([0.0, -0.75, 0], [-0.85, -0.15, 0], color=REL_COL, stroke_width=3.0)
        b_r = Line([0.0, -0.75, 0], [0.85, -0.15, 0], color=REL_COL, stroke_width=3.0)
        j1 = Square(side_length=0.38, color=REL_COL, stroke_width=2.6, fill_color=REL_COL, fill_opacity=0.35).move_to([-0.85, 0.14, 0])
        j2 = Circle(radius=0.20, color=REL_COL, stroke_width=2.6, fill_color=REL_COL, fill_opacity=0.35).move_to([0.85, 0.14, 0])
        j1_lab = T("Job 1", size=22, color=TEXT).move_to([-0.85, -1.60, 0])
        j2_lab = T("Job 2", size=22, color=TEXT).move_to([0.85, -1.60, 0])
        p2 = VGroup(stem, b_l, b_r, j1, j2, j1_lab, j2_lab)
        self.play(
            p1.animate.set_opacity(0.45),
            Create(stem), Create(b_l), Create(b_r),
            FadeIn(j1, scale=0.85), FadeIn(j2, scale=0.85),
            FadeIn(j1_lab), FadeIn(j2_lab),
            run_time=1.3,
        )

        # (3) Experiments confirm: dashed arrow to clean test-tube assay icon (no checkmark on unknown protein)
        self.at("experiments confirm")
        liquid = RoundedRectangle(corner_radius=0.12, width=0.40, height=0.20, stroke_width=0,
                                  fill_color=MATCH_COL, fill_opacity=0.55).move_to([4.1, -1.00, 0])
        tube_outline = RoundedRectangle(corner_radius=0.18, width=0.52, height=1.35, stroke_color=TEXT, stroke_width=3.0,
                                        fill_color=UNKNOWN_COL, fill_opacity=0.12).move_to([4.1, -0.55, 0])
        dash_arr = DashedVMobject(
            Line([3.4, 2.00, 0], [4.1, 0.25, 0], color=TEXT, stroke_width=3.0),
            num_dashes=10,
        )
        lab_exp = T("test function\nin lab", size=24, color=TEXT, weight=BOLD).move_to([4.1, -1.85, 0])
        self.play(
            p2.animate.set_opacity(0.45),
            Create(dash_arr), FadeIn(tube_outline), FadeIn(liquid), FadeIn(lab_exp),
            run_time=0.8,
        )
        self.play(
            liquid.animate.stretch_to_fit_height(0.68, about_edge=DOWN),
            run_time=0.9,
        )
        self.finish()


# =============================================================================
# s12_grad_enabled (9.625 s) — Level badge: Graduate
# =============================================================================
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        strip = RoundedRectangle(
            corner_radius=0.07, width=3.2, height=0.48,
            stroke_color=UNKNOWN_COL, stroke_width=2.8, fill_color=UNKNOWN_COL, fill_opacity=0.22,
        ).move_to([-4.0, -0.35, 0])
        strip_lab = T("aligned sequence", size=24, color=UNKNOWN_COL, weight=BOLD).next_to(strip, DOWN, buff=0.18)
        self.add(strip, strip_lab)

        # 1. Comparative genomics — stacked multi-species genome bars
        self.at("comparative genomics")
        g_bars = VGroup(
            RoundedRectangle(corner_radius=0.04, width=1.6, height=0.20, stroke_color=UNKNOWN_COL, fill_color=UNKNOWN_COL, fill_opacity=0.55),
            RoundedRectangle(corner_radius=0.04, width=1.45, height=0.20, stroke_color=REL_COL, fill_color=REL_COL, fill_opacity=0.55),
            RoundedRectangle(corner_radius=0.04, width=1.25, height=0.20, stroke_color=MATCH_COL, fill_color=MATCH_COL, fill_opacity=0.55),
        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([0.0, 1.45, 0])
        l1 = T("comparative genomics", size=28, color=TEXT, weight=BOLD).move_to([1.6, 1.45, 0], aligned_edge=LEFT)
        a1 = Arrow(strip.get_right() + RIGHT * 0.1, [-0.95, 1.45, 0], color=TEAL, stroke_width=2.6, buff=0.08)
        self.play(Create(a1), FadeIn(g_bars, scale=0.9), FadeIn(l1), run_time=0.65)

        # 2. Protein receptor families — flat 7-bar block crossing a horizontal membrane line
        self.at("protein receptor families")
        mem = Line([-0.8, -0.35, 0], [0.85, -0.35, 0], color=DB_GREY, stroke_width=3.0)
        bars7 = VGroup(*[
            RoundedRectangle(corner_radius=0.03, width=0.13, height=0.72,
                             stroke_color=REL_COL, stroke_width=1.8, fill_color=REL_COL, fill_opacity=0.55)
            for _ in range(7)
        ]).arrange(RIGHT, buff=0.08).move_to([0.02, -0.35, 0])
        rec = VGroup(mem, bars7)
        l2 = T("protein receptor families", size=28, color=TEXT, weight=BOLD).move_to([1.6, -0.35, 0], aligned_edge=LEFT)
        a2 = Arrow(strip.get_right() + RIGHT * 0.1, [-0.95, -0.35, 0], color=TEAL, stroke_width=2.6, buff=0.08)
        self.play(Create(a2), FadeIn(rec, scale=0.9), FadeIn(l2), run_time=0.65)

        # 3. Third domain of life — 3-branch domain tree with one branch highlighted GREEN
        self.at("third domain of life")
        dt = VGroup(
            Line([-0.6, -2.10, 0], [-0.15, -2.10, 0], color=TEXT, stroke_width=3.0),
            Line([-0.15, -2.10, 0], [0.55, -1.60, 0], color=TEXT, stroke_width=3.0),
            Line([-0.15, -2.10, 0], [0.55, -2.10, 0], color=MATCH_COL, stroke_width=4.0),
            Line([-0.15, -2.10, 0], [0.55, -2.60, 0], color=TEXT, stroke_width=3.0),
        )
        l3 = T("third domain of life", size=28, color=MATCH_COL, weight=BOLD).move_to([1.6, -2.10, 0], aligned_edge=LEFT)
        a3 = Arrow(strip.get_right() + RIGHT * 0.1, [-0.75, -2.10, 0], color=TEAL, stroke_width=2.6, buff=0.08)
        self.play(Create(a3), Create(dt), FadeIn(l3), run_time=0.65)
        self.finish()


# =============================================================================
# s13_close (6.525 s) — Corner badge grows into full HopLadder (here=3)
# =============================================================================
class S13Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.1, y_bottom=-2.4, spacing=1.35, text_w=8.4, hex_h=0.62,
                        level_size=24, title_size=28, note_size=22)

        self.at("sequence")
        self.play(ReplacementTransform(badge, lad), run_time=0.45)
        r0 = lad.fill(0, "Line up letters to spot relatives")
        self.play(FadeIn(r0, shift=RIGHT * 0.12), run_time=0.35)

        self.at("finds")
        r1 = lad.fill(1, "Gaps and scores find homology")
        self.play(FadeIn(r1, shift=RIGHT * 0.12), run_time=0.35)

        self.at("protein's")
        r2 = lad.fill(2, "Trust low E-values, not just percent")
        self.play(FadeIn(r2, shift=RIGHT * 0.12), run_time=0.35)

        self.at("and")
        r3 = lad.fill(3, "Controls catch fakes; experiments test clues")
        self.play(FadeIn(r3, shift=RIGHT * 0.12), run_time=0.40)
        self.finish()


# =============================================================================
# s14_end (3.5 s) — Standard EndCard, no construct override
# =============================================================================
class S14End(EndCard):
    LINE = "Sequence alignment finds a protein's relatives,\nand their jobs are clues experiments must test."
