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
# 20-letter sequences for s02 (matches s00_g7_hook prefix MKTLVAGPRSDF)
SEQ_20 = list("MKTLVAGPRSDFHNQEYCIW")
# Unrelated 20-letter chain matching literally 1 of 20 spots (index 6 == 'G')
UNREL_20 = list("ACDEFHGTQWIKLMNRSTVY")
assert sum(a == b for a, b in zip(SEQ_20, UNREL_20)) == 1
# Related 20-letter chain matching literally 12 of 20 spots
REL_20 = list("MKTLIAGPYSDNHNQRWVAG")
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


def make_blast_table(
    title_text="Search Results - sorted by % identity",
    rows=None,
    skeleton=False,
    left_x=-6.05,
    table_w=9.45,
    top_y=1.35,
    header_h=0.44,
    row_h=0.48,
    row_gap=0.10,
):
    """Dark-mode BLAST-style 4-column table left-shifted (~75% width) with open right margin."""
    # Column widths summing to table_w (9.45)
    col_w = [1.45, 2.25, 1.85, 3.90]
    col_names = ["Hit", "Match / Span", "Identity", "E-value"]
    col_centers = []
    cx = left_x
    for cw in col_w:
        col_centers.append(cx + cw / 2.0)
        cx += cw

    title = T(title_text, size=24, color=TEXT, weight=BOLD)
    title.move_to([left_x + 0.02, top_y + 0.26, 0], aligned_edge=LEFT)

    # Outer table frame (excluding title)
    n_rows = 3 if skeleton else len(rows)
    header_y = top_y - header_h / 2.0
    header_bg = Rectangle(
        width=table_w, height=header_h,
        stroke_color=DB_GREY, stroke_width=2.0,
        fill_color="#1A2433", fill_opacity=0.95,
    ).move_to([left_x + table_w / 2.0, header_y, 0])

    header_labels = VGroup()
    for name, cc in zip(col_names, col_centers):
        hl = T(name, size=22, color=NEUTRAL, weight=BOLD, font=MONO).move_to([cc, header_y, 0])
        header_labels.add(hl)

    row_groups = VGroup()
    for r_idx in range(n_rows):
        ry = top_y - header_h - row_gap - r_idx * (row_h + row_gap) - row_h / 2.0
        r_box = RoundedRectangle(
            corner_radius=0.06, width=table_w, height=row_h,
            stroke_color=(DB_GREY if skeleton else NEUTRAL),
            stroke_width=(1.8 if skeleton else 2.4),
            fill_color=("#121A24" if skeleton else "#141D28"),
            fill_opacity=0.90,
        ).move_to([left_x + table_w / 2.0, ry, 0])
        cells = VGroup()
        if skeleton:
            for j, (cw, cc) in enumerate(zip(col_w, col_centers)):
                bw = cw * (0.55 if j < 3 else 0.65)
                sk = RoundedRectangle(
                    corner_radius=0.04, width=bw, height=0.16,
                    stroke_width=0, fill_color=DB_GREY, fill_opacity=0.32,
                ).move_to([cc, ry, 0])
                cells.add(sk)
        else:
            vals = rows[r_idx]
            for val, cc in zip(vals, col_centers):
                ct = T(val, size=23, color=TEXT, weight=BOLD, font=MONO).move_to([cc, ry, 0])
                cells.add(ct)
        rg = VGroup(r_box, cells)
        rg.box = r_box
        rg.cells = cells
        rg.base_y = ry
        row_groups.add(rg)

    tbl = VGroup(title, header_bg, header_labels, row_groups)
    tbl.title = title
    tbl.header_bg = header_bg
    tbl.header_labels = header_labels
    tbl.rows = row_groups
    tbl.col_centers = col_centers
    tbl.col_w = col_w
    tbl.left_x = left_x
    tbl.table_w = table_w
    tbl.top_y = top_y
    tbl.header_h = header_h
    tbl.row_h = row_h
    return tbl


def make_graphic_summary(with_hits=True, fill_hit_b=False, neutral_bars=True):
    """Lower-half NCBI BLAST-style Graphic Summary: 100-letter TEAL query bar,
    optional 10-letter Hit A (8 GREEN ticks), and 100-letter Hit B (35 GREEN ticks).
    """
    bar_w = 10.6
    bar_h = 0.40
    bar_x = 0.35
    left_x = bar_x - bar_w / 2.0
    unit = bar_w / 100.0
    teal_y = -0.96

    teal_rect = RoundedRectangle(
        corner_radius=0.07, width=bar_w, height=bar_h,
        stroke_color=UNKNOWN_COL, stroke_width=2.8,
        fill_color=UNKNOWN_COL, fill_opacity=0.22,
    ).move_to([bar_x, teal_y, 0])
    teal_lab = T("Unknown protein: 100 letters", size=22, color=UNKNOWN_COL, weight=BOLD)
    teal_lab.next_to(teal_rect, UP, buff=0.09).align_to(teal_rect, LEFT)

    # Subtle 10-letter ruler ticks along bottom edge of TEAL
    ruler = VGroup()
    for k in range(0, 101, 10):
        tx = left_x + k * unit
        tk = Line([tx, teal_rect.get_bottom()[1], 0], [tx, teal_rect.get_bottom()[1] - 0.06, 0],
                  color=TEXT, stroke_width=1.6)
        tk.layout_ok = True
        ruler.add(tk)

    g = VGroup(teal_rect, teal_lab, ruler)
    g.teal_rect = teal_rect
    g.teal_lab = teal_lab
    g.ruler = ruler
    g.left_x = left_x
    g.unit = unit
    g.bar_w = bar_w
    g.bar_x = bar_x
    g.bar_h = bar_h

    if not with_hits:
        return g

    # Hit A: literally 10% width (10 letters), 8 crisp GREEN match ticks
    a_start = 18
    a_w = 10 * unit
    a_y = -1.52
    a_rect = RoundedRectangle(
        corner_radius=0.05, width=a_w, height=0.38,
        stroke_color=NEUTRAL, stroke_width=2.4,
        fill_color=NEUTRAL, fill_opacity=0.16,
    ).move_to([left_x + (a_start + 5) * unit, a_y, 0])
    a_tick_idx = [0, 1, 2, 4, 5, 6, 8, 9]  # exactly 8 of 10
    a_ticks = VGroup(*[
        Line(
            [left_x + (a_start + i + 0.5) * unit, a_rect.get_top()[1] - 0.03, 0],
            [left_x + (a_start + i + 0.5) * unit, a_rect.get_bottom()[1] + 0.03, 0],
            color=MATCH_COL, stroke_width=2.8,
        )
        for i in a_tick_idx
    ])
    for ln in a_ticks:
        ln.layout_ok = True
    a_lab = T("Hit A", size=22, color=TEXT, weight=BOLD).next_to(a_rect, LEFT, buff=0.16)

    # Hit B: literally 100% width (100 letters), 35 crisp GREEN match ticks
    b_y = -2.06
    b_stroke = NEUTRAL if neutral_bars else (REL_COL if fill_hit_b else NEUTRAL)
    b_fill = NEUTRAL if neutral_bars else (REL_COL if fill_hit_b else NEUTRAL)
    b_fop = 0.16 if neutral_bars else (0.30 if fill_hit_b else 0.16)
    b_rect = RoundedRectangle(
        corner_radius=0.06, width=bar_w, height=0.38,
        stroke_color=b_stroke, stroke_width=2.6,
        fill_color=b_fill, fill_opacity=b_fop,
    ).move_to([bar_x, b_y, 0])
    rng = np.random.default_rng(42)
    b_tick_idx = sorted(rng.choice(100, size=35, replace=False).tolist())
    b_ticks = VGroup(*[
        Line(
            [left_x + (i + 0.5) * unit, b_rect.get_top()[1] - 0.03, 0],
            [left_x + (i + 0.5) * unit, b_rect.get_bottom()[1] + 0.03, 0],
            color=MATCH_COL, stroke_width=2.6,
        )
        for i in b_tick_idx
    ])
    for ln in b_ticks:
        ln.layout_ok = True
    b_lab = T("Hit B", size=22, color=TEXT, weight=BOLD).next_to(b_rect, LEFT, buff=0.16)

    g.add(a_rect, a_ticks, a_lab, b_rect, b_ticks, b_lab)
    g.a_rect = a_rect
    g.a_ticks = a_ticks
    g.a_lab = a_lab
    g.b_rect = b_rect
    g.b_ticks = b_ticks
    g.b_lab = b_lab
    g.b_y = b_y
    return g


def make_predict_world(with_badge=True, fill_hit_b=False, show_dims=False):
    """Shared builder for s07_col_predict, s08_pause, and s09_col_answer."""
    g = VGroup()
    if with_badge:
        badge = level_badge(2)
        g.add(badge)
    else:
        badge = None

    tbl = make_blast_table(
        title_text="Search Results - sorted by % identity",
        rows=[
            ["Hit A", "8 / 10", "80%", "2"],
            ["Hit B", "35 / 100", "35%", "< 1 in 1,000,000"],
        ],
        skeleton=False,
        left_x=-6.05,
        table_w=9.45,
        top_y=1.35,
        header_h=0.44,
        row_h=0.48,
        row_gap=0.10,
    )
    gs = make_graphic_summary(with_hits=True, fill_hit_b=fill_hit_b, neutral_bars=not fill_hit_b)
    tag = scope_tag("schematic example", size=22, color=DB_GREY)

    g.add(tbl, gs, tag)
    g.badge = badge
    g.tbl = tbl
    g.gs = gs
    g.tag = tag
    g.teal_rect = gs.teal_rect
    g.teal_lab = gs.teal_lab
    g.a_rect = gs.a_rect
    g.a_ticks = gs.a_ticks
    g.a_lab = gs.a_lab
    g.b_rect = gs.b_rect
    g.b_ticks = gs.b_ticks
    g.b_lab = gs.b_lab
    g.left_x = gs.left_x
    g.unit = gs.unit
    g.b_y = gs.b_y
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
# s02_g7_analogy (15.8 s) — Level badge: Grade 7
# =============================================================================
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge)

        # Carry in the 20-letter TEAL ribbon (prefix matches s00_g7_hook) sliding to upper centre
        teal_20 = seq_tiles(SEQ_20, color=UNKNOWN_COL, tile_w=0.49, tile_h=0.58, gap=0.05, font_size=24)
        teal_20.move_to([0.0, 0.72, 0])
        title = T("sequence alignment & homology search", size=30, color=TEXT, weight=BOLD)
        title.move_to([1.15, 2.52, 0])
        self.play(FadeIn(teal_20, shift=UP * 0.18), FadeIn(title), run_time=0.8)

        self.at("hunt for shared ancestry")
        sub = T("shared ancestry", size=26, color=REL_COL, weight=BOLD).move_to([1.15, 1.92, 0])
        self.play(FadeIn(sub, shift=UP * 0.08), run_time=0.5)

        # Compact single-row 20-letter alphabet strip ticks across beneath TEAL ribbon
        self.at("20 amino acid")
        aa_strip = seq_tiles(AA_20, color=TEXT, tile_w=0.45, tile_h=0.46, gap=0.04, font_size=22, fill_opacity=0.08)
        aa_strip.move_to([0.0, -0.70, 0])
        aa_lab = T("20 amino-acid letters", size=26, color=TEXT, weight=BOLD).next_to(aa_strip, DOWN, buff=0.22)
        self.play(
            LaggedStart(*[FadeIn(t, shift=UP * 0.08) for t in aa_strip], lag_ratio=0.04),
            FadeIn(aa_lab),
            run_time=1.4,
        )

        # Random unrelated GRAY 20-letter track aligns under TEAL: literally 1 of 20 GREEN
        self.at("random chains match")
        unrel_20 = seq_tiles(UNREL_20, color=DB_GREY, tile_w=0.49, tile_h=0.58, gap=0.05, font_size=24)
        unrel_20.move_to([0.0, -0.42, 0])
        unrel_bars = make_match_bars(teal_20, unrel_20, color=MATCH_COL, stroke_width=4.5)
        unrel_pill = chip("1 / 20, random", MATCH_COL, size=26, pad=0.16)
        unrel_pill.move_to([unrel_20.get_right()[0] - unrel_pill.width / 2, -1.55, 0])
        self.play(
            FadeOut(aa_strip), FadeOut(aa_lab),
            FadeIn(unrel_20, shift=UP * 0.16),
            run_time=0.65,
        )
        # Highlight literally column 7 (index 6, letter 'G')
        self.play(
            Create(unrel_bars),
            teal_20[6].box.animate.set_stroke(MATCH_COL, 3.2).set_fill(MATCH_COL, 0.28),
            unrel_20[6].box.animate.set_stroke(MATCH_COL, 3.2).set_fill(MATCH_COL, 0.30),
            FadeIn(unrel_pill),
            run_time=0.75,
        )

        # Swap GRAY for BLUE related 20-letter track: literally 12 of 20 GREEN + left branching connector
        self.at("twelve of 20")
        rel_20 = seq_tiles(REL_20, color=REL_COL, tile_w=0.49, tile_h=0.58, gap=0.05, font_size=24)
        rel_20.move_to([0.0, -0.42, 0])
        rel_bars = make_match_bars(teal_20, rel_20, color=MATCH_COL, stroke_width=4.5)
        rel_pill = chip("12 / 20, related", MATCH_COL, size=26, pad=0.16)
        rel_pill.move_to([rel_20.get_right()[0] - rel_pill.width / 2, -1.55, 0])

        # Clean branching connector linking the LEFT ends of the TEAL and BLUE tracks
        bx_right = teal_20.get_left()[0] - 0.06
        bx_trunk = bx_right - 0.34
        bx_stem = bx_trunk - 0.24
        y_top = teal_20.get_y()
        y_bot = rel_20.get_y()
        y_mid = (y_top + y_bot) / 2.0
        anc_lab = T("shared ancestor", size=26, color=MATCH_COL, weight=BOLD)
        anc_lab.move_to([bx_right + 0.14, -1.55, 0], aligned_edge=LEFT)
        branch = VGroup(
            Line([bx_right, y_top, 0], [bx_trunk, y_top, 0], color=UNKNOWN_COL, stroke_width=3.4),
            Line([bx_right, y_bot, 0], [bx_trunk, y_bot, 0], color=REL_COL, stroke_width=3.4),
            Line([bx_trunk, y_top, 0], [bx_trunk, y_bot, 0], color=MATCH_COL, stroke_width=3.4),
            Line([bx_trunk, y_mid, 0], [bx_stem, y_mid, 0], color=MATCH_COL, stroke_width=3.4),
            Line([bx_stem, y_mid, 0], [bx_stem, -1.55, 0], color=MATCH_COL, stroke_width=3.0),
            Line([bx_stem, -1.55, 0], [bx_right, -1.55, 0], color=MATCH_COL, stroke_width=3.0),
            Dot([bx_trunk, y_mid, 0], radius=0.075, color=MATCH_COL),
        )
        for ln in branch:
            ln.layout_ok = True

        match_anims = []
        for i, (a, b) in enumerate(zip(SEQ_20, REL_20)):
            if a == b:
                match_anims.append(teal_20[i].box.animate.set_stroke(MATCH_COL, 3.0).set_fill(MATCH_COL, 0.25))
                match_anims.append(rel_20[i].box.animate.set_stroke(MATCH_COL, 3.0).set_fill(MATCH_COL, 0.28))
            else:
                match_anims.append(teal_20[i].box.animate.set_stroke(UNKNOWN_COL, 2.2).set_fill(UNKNOWN_COL, 0.18))
        self.play(
            FadeOut(unrel_20), FadeOut(unrel_bars),
            FadeIn(rel_20), Create(rel_bars),
            *match_anims,
            swap(unrel_pill, rel_pill, run_time=0.45),
            Create(branch), FadeIn(anc_lab, shift=RIGHT * 0.12),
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

        tile_w, tile_h, gap = 0.78, 0.78, 0.10
        step = tile_w + gap
        top_row = seq_tiles(SEQ_12, color=UNKNOWN_COL, tile_w=tile_w, tile_h=tile_h, gap=gap, font_size=32)
        top_row.move_to([0.0, 0.62, 0])
        bot_row = seq_tiles(SEQ_12, color=REL_COL, tile_w=tile_w, tile_h=tile_h, gap=gap, font_size=32)
        bot_row.move_to([0.0, -0.72, 0])
        bars = make_match_bars(top_row, bot_row, color=MATCH_COL, stroke_width=5.5)
        top_lab = T("original", size=24, color=UNKNOWN_COL, weight=BOLD).next_to(top_row, UP, buff=0.14).align_to(top_row, LEFT)
        bot_lab = T("copy", size=24, color=REL_COL, weight=BOLD).next_to(bot_row, DOWN, buff=0.14).align_to(bot_row, LEFT)
        self.add(top_row, bot_row, bars, top_lab, bot_lab)

        self.at("copying errors in")
        hop_badge(self, badge, 1, run_time=0.6)

        # Swap column 3 (index 2: T -> W) in BLUE, turns CORAL
        self.at("swap letters")
        old_tile = bot_row[2]
        new_tile_box = RoundedRectangle(
            corner_radius=0.08, width=tile_w, height=tile_h,
            stroke_color=CORAL, stroke_width=3.2, fill_color=CORAL, fill_opacity=0.28,
        ).move_to(old_tile)
        new_tile_txt = M("W", size=32, color=TEXT).move_to(new_tile_box)
        new_tile = VGroup(new_tile_box, new_tile_txt)
        new_tile.box = new_tile_box
        new_tile.txt = new_tile_txt
        new_tile.letter = "W"
        status_lab = T("substitution (col 3: T / W)", size=26, color=CORAL, weight=BOLD).move_to([0.0, -1.95, 0])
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

        # Drop column 5 (index 4: V); letters A-G-P-R-S-D-F (indices 5..11) slide one slot left into cols 5..11
        self.at("add and drop them")
        dropped = bot_row[4]
        shifted_tiles = [bot_row[i] for i in range(5, 12)]
        bar_updates = [bars[i].animate.set_color(CORAL) for i in range(4, 11)]
        bar_updates.append(bars[11].animate.set_opacity(0.0))
        shift_lab = T("missing letter shifts columns 5–11", size=26, color=CORAL, weight=BOLD).move_to([0.0, -1.95, 0])
        self.play(
            FadeOut(dropped, shift=DOWN * 0.45),
            *[shift_and_style(t, -step, CORAL, 2.8, CORAL, 0.22) for t in shifted_tiles],
            *bar_updates,
            swap(status_lab, shift_lab, run_time=0.5),
            run_time=1.1,
        )

        # Sweep mismatch emphasis across cols 5..11 (NO 'overhang' label on col 12)
        self.at("one missing amino")
        self.play(
            LaggedStart(*[bars[i].animate.set_stroke(width=8.5) for i in range(4, 11)], lag_ratio=0.14),
            run_time=1.4,
        )
        self.play(
            LaggedStart(*[bars[i].animate.set_stroke(width=5.5) for i in range(4, 11)], lag_ratio=0.10),
            run_time=0.9,
        )

        # Insert ORANGE '-' gap at column 5; letters A-G-P-R-S-D-F slide right back to cols 6..12
        self.at("insert gaps")
        gap_pos = np.array([top_row[4].get_x(), bot_row.get_y(), 0])
        gap_box = RoundedRectangle(
            corner_radius=0.08, width=tile_w, height=tile_h,
            stroke_color=ORANGE, stroke_width=3.6, fill_color=ORANGE, fill_opacity=0.25,
        ).move_to(gap_pos)
        gap_txt = M("-", size=38, color=ORANGE).move_to(gap_box)
        gap_tile = VGroup(gap_box, gap_txt)
        gap_lab = T("gap", size=26, color=ORANGE, weight=BOLD).next_to(gap_tile, DOWN, buff=0.16)
        restore_lab = T("10 matches, 1 mismatch, 1 gap", size=26, color=MATCH_COL, weight=BOLD).move_to([0.0, -2.35, 0])
        self.play(
            *[shift_and_style(t, step, REL_COL, 2.4, REL_COL, 0.20) for t in shifted_tiles],
            FadeIn(gap_tile, shift=DOWN * 0.35),
            FadeIn(gap_lab),
            bars[4].animate.set_color(ORANGE),
            LaggedStart(*[bars[i].animate.set_color(MATCH_COL).set_opacity(1.0) for i in range(5, 12)], lag_ratio=0.08),
            swap(shift_lab, restore_lab, run_time=0.5),
            run_time=1.4,
        )
        self.finish()


# =============================================================================
# s04_hs_search (21.5 s) — Level badge: High school
# =============================================================================
class S04HsSearch(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        sc_tag = scope_tag("schematic example", size=22, color=DB_GREY)
        self.add(sc_tag)

        # Exact final 12-column TEAL and BLUE alignment from s03_hs_gaps, left two-thirds of frame
        tile_w, tile_h, gap = 0.56, 0.58, 0.06
        top_letters = SEQ_12
        bot_letters = list("MKWL-AGPRSDF")
        top_row = seq_tiles(top_letters, color=UNKNOWN_COL, tile_w=tile_w, tile_h=tile_h, gap=gap, font_size=26)
        bot_row = seq_tiles(bot_letters, color=REL_COL, tile_w=tile_w, tile_h=tile_h, gap=gap, font_size=26)
        bot_row[2].box.set_stroke(CORAL, 3.0).set_fill(CORAL, 0.26)
        bot_row[4].box.set_stroke(ORANGE, 3.2).set_fill(ORANGE, 0.25)
        bot_row[4].txt.set_color(ORANGE)

        top_row.move_to([-1.65, 0.58, 0])
        bot_row.move_to([-1.65, -0.52, 0])
        bars = make_match_bars(top_row, bot_row, color=MATCH_COL, stroke_width=4.2)
        bars[2].set_color(CORAL)
        bars[4].set_color(ORANGE)
        self.add(top_row, bot_row, bars)

        # Three-chip rule strip across top center (clear of level badge)
        c_match = chip("match: +1", MATCH_COL, size=24, pad=0.14)
        c_mis = chip("mismatch: 0", CORAL, size=24, pad=0.14)
        c_gap = chip("gap: -4", ORANGE, size=24, pad=0.14)
        rules = VGroup(c_match, c_mis, c_gap).arrange(RIGHT, buff=0.22).move_to([1.25, 2.38, 0])

        self.at("a match earns")
        self.play(FadeIn(c_match, shift=DOWN * 0.12), run_time=0.45)

        self.at("a mismatch none")
        self.play(FadeIn(c_mis, shift=DOWN * 0.12), run_time=0.45)

        self.at("a gap costs four")
        self.play(FadeIn(c_gap, shift=DOWN * 0.12), run_time=0.45)

        # Ten matches and one gap score six (no tiny per-column tags)
        self.at("ten matches")
        score_box = RoundedRectangle(
            corner_radius=0.14, width=3.15, height=1.75,
            stroke_color=MATCH_COL, stroke_width=2.8, fill_color="#121A24", fill_opacity=0.88,
        ).move_to([4.55, 0.03, 0])
        score_sub = T("10 matches, 1 gap", size=24, color=TEXT, weight=BOLD).move_to([4.55, 0.48, 0])
        score_big = T("+6", size=54, color=MATCH_COL, weight=BOLD).move_to([4.55, -0.22, 0])
        score_grp = VGroup(score_box, score_sub, score_big)
        match_cols = [0, 1, 3, 5, 6, 7, 8, 9, 10, 11]
        self.play(
            LaggedStart(*[bars[i].animate.set_stroke(width=7.5) for i in match_cols], lag_ratio=0.05),
            bars[2].animate.set_stroke(width=7.0),
            bars[4].animate.set_stroke(width=7.0),
            FadeIn(score_grp, scale=0.92),
            run_time=1.0,
        )

        # Gaps must cost points: BLUE track and score box slide away; GRAY unrelated row enters
        self.at("gaps must cost points")
        gray_letters = list("QTYNCHWF")
        gray_tiles = seq_tiles(gray_letters, color=DB_GREY, tile_w=tile_w, tile_h=tile_h, gap=gap, font_size=26)
        for i, gt in enumerate(gray_tiles):
            gt.move_to([top_row[i].get_x(), -0.52, 0])
        self.play(
            score_grp.animate.set_opacity(0.0).shift(RIGHT * 0.6),
            bot_row.animate.set_opacity(0.0).shift(DOWN * 0.5),
            bars.animate.set_opacity(0.0),
            FadeIn(gray_tiles, shift=UP * 0.2),
            run_time=0.85,
        )
        self.remove(score_grp, bot_row, bars)

        # On 'free gaps', slide the 8 standard amino-acid tiles into place and drop 4 ORANGE '-' gaps
        self.at("free gaps")
        gap_cols = (1, 4, 8, 10)
        letter_cols = (0, 2, 3, 5, 6, 7, 9, 11)
        gap_tiles = []
        for idx in gap_cols:
            gt = seq_tiles(["-"], color=ORANGE, tile_w=tile_w, tile_h=tile_h, gap=gap, font_size=26, fill_opacity=0.26)[0]
            gt.box.set_stroke(ORANGE, 3.2).set_fill(ORANGE, 0.26)
            gt.txt.set_color(ORANGE)
            gt.move_to([top_row[idx].get_x(), -0.52, 0])
            gap_tiles.append(gt)

        # Slide existing 8 tiles cleanly first, then drop 4 orange gaps into the open slots
        slide_anims = [
            gray_tiles[k].animate.move_to([top_row[col].get_x(), -0.52, 0])
            for k, col in enumerate(letter_cols)
        ]
        self.play(*slide_anims, run_time=0.45)
        c_gap_free = chip("gap: 0 (free)", ORANGE, size=24, pad=0.14)
        c_gap_free.align_to(c_gap, LEFT).align_to(c_gap, UP)
        self.play(
            *[FadeIn(gt, shift=DOWN * 0.28) for gt in gap_tiles],
            Transform(c_gap, c_gap_free),
            run_time=0.35,
        )

        # Assemble final 12-tile row in column order
        ordered = [None] * 12
        for k, col in enumerate(letter_cols):
            ordered[col] = gray_tiles[k]
        for k, col in enumerate(gap_cols):
            ordered[col] = gap_tiles[k]
        free_row = VGroup(*ordered)
        free_bars = make_match_bars(top_row, free_row, color=MATCH_COL, stroke_width=4.6)
        for idx in gap_cols:
            free_bars[idx].set_color(ORANGE).set_stroke(width=4.6, opacity=1.0)
        for idx in (0, 3, 5, 6, 7, 9):
            free_bars[idx].set_color(CORAL).set_stroke(width=4.2, opacity=1.0)
        for idx in (2, 11):
            free_bars[idx].set_color(MATCH_COL).set_stroke(width=6.0, opacity=1.0)
        free_note = T("free gaps force matches on unrelated strings", size=24, color=ORANGE, weight=BOLD)
        free_note.move_to([-1.1, -1.52, 0])
        self.play(
            free_row[2].box.animate.set_stroke(MATCH_COL, 3.0).set_fill(MATCH_COL, 0.24),
            free_row[11].box.animate.set_stroke(MATCH_COL, 3.0).set_fill(MATCH_COL, 0.24),
            Create(free_bars),
            FadeIn(free_note),
            run_time=0.55,
        )
        gray_row = free_row

        # Database search keeps the top scores
        self.at("a database search")
        db_y = [1.05, 0.35, -0.35, -1.05, -1.75]
        hit_idx = 2
        db_rows = VGroup()
        qual_lens = [0.65, 1.05, 2.55, 0.85, 0.50]
        score_bars = VGroup()
        for i, y in enumerate(db_y):
            bar = RoundedRectangle(
                corner_radius=0.06, width=5.6, height=0.44,
                stroke_color=DB_GREY, stroke_width=2.2, fill_color=DB_GREY, fill_opacity=0.14,
            ).move_to([-1.1, y, 0])
            db_rows.add(bar)
            sb = RoundedRectangle(
                corner_radius=0.04, width=qual_lens[i], height=0.28,
                stroke_width=0, fill_color=DB_GREY, fill_opacity=0.55,
            ).move_to([2.05 + qual_lens[i] / 2.0, y, 0])
            score_bars.add(sb)

        db_title = T("protein database, schematic", size=24, color=DB_GREY).move_to([-1.1, -2.38, 0])
        query_bar = RoundedRectangle(
            corner_radius=0.06, width=5.6, height=0.44,
            stroke_color=UNKNOWN_COL, stroke_width=3.2, fill_color=UNKNOWN_COL, fill_opacity=0.28,
        ).move_to([-1.1, 1.78, 0])
        query_lab = T("query", size=24, color=TEXT, weight=BOLD).move_to(query_bar)

        self.play(
            FadeOut(rules), FadeOut(top_row), FadeOut(gray_row), FadeOut(free_bars), FadeOut(free_note),
            FadeIn(db_rows), FadeIn(db_title),
            FadeIn(query_bar), FadeIn(query_lab),
            run_time=0.7,
        )

        # Qualitative horizontal score bars flicker beside each row; single longest turns BLUE and locks
        scan_box = RoundedRectangle(
            corner_radius=0.07, width=5.76, height=0.56,
            stroke_color=UNKNOWN_COL, stroke_width=3.0, fill_opacity=0.0,
        ).move_to([-1.1, db_y[0], 0])
        self.play(FadeIn(scan_box), FadeIn(score_bars[0]), run_time=0.28)
        for i in range(1, 5):
            self.play(scan_box.animate.move_to([-1.1, db_y[i], 0]), FadeIn(score_bars[i]), run_time=0.26)
        other_rows = VGroup(*[db_rows[i] for i in range(5) if i != hit_idx])
        other_sbars = VGroup(*[score_bars[i] for i in range(5) if i != hit_idx])
        self.play(
            db_rows[hit_idx].animate.set_stroke(REL_COL, 3.4).set_fill(REL_COL, 0.30),
            score_bars[hit_idx].animate.set_fill(MATCH_COL, 0.85),
            FadeOut(other_rows), FadeOut(other_sbars), FadeOut(scan_box),
            run_time=0.55,
        )
        win_ticks = VGroup(*[
            Line([x, 1.78 - 0.24, 0], [x, 0.85 + 0.24, 0], color=MATCH_COL, stroke_width=3.0)
            for x in np.linspace(-3.6, 1.4, 14)
        ])
        for wt in win_ticks:
            wt.layout_ok = True
        self.play(
            db_rows[hit_idx].animate.move_to([-1.1, 0.85, 0]),
            score_bars[hit_idx].animate.move_to([2.05 + qual_lens[hit_idx] / 2.0, 0.85, 0]),
            run_time=0.55,
        )
        self.play(Create(win_ticks), run_time=0.45)

        # Homology label + dashed 'similar job?' badge
        self.at("a strong one")
        hom_lab = T("homology (shared ancestor)", size=28, color=MATCH_COL, weight=BOLD).move_to([1.15, 2.52, 0])
        job_rect = DashedVMobject(
            RoundedRectangle(corner_radius=0.12, width=2.45, height=0.82, stroke_color=AMBER, stroke_width=3.0),
            num_dashes=16,
        ).move_to([3.35, -0.35, 0])
        job_txt = T("similar job?", size=24, color=AMBER, weight=BOLD).move_to(job_rect)
        job_badge = VGroup(job_rect, job_txt)
        self.play(FadeIn(hom_lab, shift=UP * 0.1), run_time=0.5)
        self.play(FadeIn(job_badge, shift=LEFT * 0.12), run_time=0.6)
        self.finish()


# =============================================================================
# s06_col_readout (21.0 s) — Badge hops High school -> College
# =============================================================================
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # Dark-mode BLAST-style table (skeleton placeholder rows, NO numbers yet)
        tbl = make_blast_table(
            title_text="Search Results (BLAST-style, schematic)",
            skeleton=True,
            left_x=-6.05,
            table_w=11.8,
            top_y=1.36,
            header_h=0.42,
            row_h=0.34,
            row_gap=0.06,
        )
        # Re-space header and skeleton bars cleanly for wider table
        col_w = [1.85, 2.85, 2.45, 4.65]
        col_centers = []
        cx = -6.05
        for cw in col_w:
            col_centers.append(cx + cw / 2.0)
            cx += cw
        for hl, cc in zip(tbl.header_labels, col_centers):
            hl.move_to([cc, hl.get_y(), 0])
        for rg in tbl.rows:
            for sk, cw, cc in zip(rg.cells, col_w, col_centers):
                sk.stretch_to_fit_width(cw * 0.56).move_to([cc, rg.base_y, 0])

        # Lower half Graphic Summary: TEAL query bar aligned above BLUE comparison bar with GREEN ticks
        bar_w = 10.6
        teal_bar = RoundedRectangle(
            corner_radius=0.07, width=bar_w, height=0.42,
            stroke_color=UNKNOWN_COL, stroke_width=2.8, fill_color=UNKNOWN_COL, fill_opacity=0.22,
        ).move_to([0.0, -1.35, 0])
        blue_bar = RoundedRectangle(
            corner_radius=0.07, width=bar_w, height=0.42,
            stroke_color=REL_COL, stroke_width=2.8, fill_color=REL_COL, fill_opacity=0.22,
        ).move_to([0.0, -2.15, 0])
        ticks = VGroup(*[
            Line([x, teal_bar.get_bottom()[1] - 0.02, 0], [x, blue_bar.get_top()[1] + 0.02, 0],
                 color=MATCH_COL, stroke_width=3.2)
            for x in np.linspace(-4.8, 4.8, 22)
        ])
        for t in ticks:
            t.layout_ok = True
        self.add(tbl, teal_bar, blue_bar, ticks)

        # Hop badge to College right as the College-level readout appears
        self.at("a search returns")
        hop_badge(self, badge, 2, run_time=0.6)

        # Brighten Match/Span & Identity + formula
        self.at("percent identity divides")
        formula = T("percent identity = (matches / aligned span) × 100%", size=26, color=TEXT, weight=BOLD)
        formula.move_to([0.0, -0.72, 0])
        self.play(
            tbl.header_labels[1].animate.set_color(GOLD),
            tbl.header_labels[2].animate.set_color(GOLD),
            FadeIn(formula, shift=UP * 0.1),
            run_time=0.7,
        )

        # Short stretches match easily by luck in huge databases
        self.at("short stretches match")
        db_rows = VGroup()
        for y in [-1.04, -1.40, -1.76]:
            r = RoundedRectangle(
                corner_radius=0.05, width=10.6, height=0.26,
                stroke_color=DB_GREY, stroke_width=1.8, fill_color=DB_GREY, fill_opacity=0.14,
            ).move_to([0.0, y, 0])
            db_rows.add(r)
        patch1 = RoundedRectangle(
            corner_radius=0.04, width=0.92, height=0.26,
            stroke_color=PURPLE, stroke_width=2.8, fill_color=PURPLE, fill_opacity=0.48,
        ).move_to([-2.4, -1.40, 0])
        patch2 = RoundedRectangle(
            corner_radius=0.04, width=0.92, height=0.26,
            stroke_color=PURPLE, stroke_width=2.8, fill_color=PURPLE, fill_opacity=0.48,
        ).move_to([2.6, -1.76, 0])
        p_ticks1 = VGroup(*[
            Line([x, -1.40 + 0.11, 0], [x, -1.40 - 0.11, 0], color=TEXT, stroke_width=2.0)
            for x in np.linspace(-2.72, -2.08, 5)
        ])
        p_ticks2 = VGroup(*[
            Line([x, -1.76 + 0.11, 0], [x, -1.76 - 0.11, 0], color=TEXT, stroke_width=2.0)
            for x in np.linspace(2.28, 2.92, 5)
        ])
        for ln in (*p_ticks1, *p_ticks2):
            ln.layout_ok = True
        self.play(
            tbl.header_labels[1].animate.set_color(NEUTRAL),
            tbl.header_labels[2].animate.set_color(NEUTRAL),
            FadeOut(formula), FadeOut(blue_bar), FadeOut(ticks),
            teal_bar.animate.move_to([0.0, -0.62, 0]),
            FadeIn(db_rows),
            run_time=0.65,
        )
        self.play(
            FadeIn(patch1, scale=1.12), FadeIn(patch2, scale=1.12),
            Create(p_ticks1), Create(p_ticks2),
            run_time=0.7,
        )

        # So check the E-value: brighten header + qualitative log-scale gauge (NO unvoiced power-of-ten numbers)
        self.at("check the e")
        gx0, gx1, gy = -3.85, 3.85, -2.75
        axis_ln = Line([gx0, gy, 0], [gx1, gy, 0], color=TEXT, stroke_width=3.5)
        tk_l = Line([gx0, gy - 0.10, 0], [gx0, gy + 0.10, 0], color=TEXT, stroke_width=2.6)
        tk_r = Line([gx1, gy - 0.10, 0], [gx1, gy + 0.10, 0], color=TEXT, stroke_width=2.6)
        tk_l.layout_ok = True
        tk_r.layout_ok = True
        lab_l = T("tiny (rare)", size=24, color=TEXT, weight=BOLD).next_to(tk_l, LEFT, buff=0.18)
        lab_r = T("large (common)", size=24, color=TEXT, weight=BOLD).next_to(tk_r, RIGHT, buff=0.18)
        g_title = T("E-value (expected chance hits)", size=24, color=GOLD, weight=BOLD).move_to([0.0, gy + 0.52, 0])
        self.play(
            tbl.header_labels[3].animate.set_color(GOLD),
            db_rows.animate.set_opacity(0.32),
            patch1.animate.set_opacity(0.32),
            patch2.animate.set_opacity(0.32),
            p_ticks1.animate.set_opacity(0.32),
            p_ticks2.animate.set_opacity(0.32),
            Create(axis_ln), FadeIn(tk_l), FadeIn(tk_r), FadeIn(lab_l), FadeIn(lab_r), FadeIn(g_title),
            run_time=0.85,
        )

        # Pointer slides left from 'large' toward 'tiny' as GREEN 'stronger evidence' lights up
        self.at("lower e")
        ptr_x = ValueTracker(gx1 - 0.15)
        pointer = always_redraw(lambda: Triangle(color=MATCH_COL, fill_color=MATCH_COL, fill_opacity=0.95)
                                .scale(0.18).rotate(PI).move_to([ptr_x.get_value(), gy + 0.22, 0]))
        strong_lab = T("stronger evidence", size=26, color=MATCH_COL, weight=BOLD).move_to([gx0 + 1.45, gy - 0.42, 0])
        self.add(pointer)
        self.play(
            ptr_x.animate.set_value(gx0 + 0.15),
            FadeIn(strong_lab, shift=LEFT * 0.2),
            run_time=1.3,
            rate_func=smooth,
        )
        self.finish()


# =============================================================================
# s07_col_predict (17.5 s) — Level badge: College
# =============================================================================
class S07ColPredict(SpokenScene):
    def construct(self):
        w = make_predict_world(with_badge=True, fill_hit_b=False)
        self.add(
            w.badge, w.tbl.title, w.tbl.header_bg, w.tbl.header_labels,
            w.teal_rect, w.teal_lab, w.gs.ruler, w.tag,
        )

        self.at("hit a")
        self.play(
            FadeIn(w.tbl.rows[0]),
            FadeIn(w.a_rect), Create(w.a_ticks), FadeIn(w.a_lab),
            run_time=0.8,
        )

        self.at("hit b")
        self.play(
            FadeIn(w.tbl.rows[1]),
            FadeIn(w.b_rect), Create(w.b_ticks), FadeIn(w.b_lab),
            run_time=0.9,
        )

        self.at("which better supports")
        q = question_card("Which better supports homology?", y=-3.05, size=28, max_w=8.8)
        self.play(FadeIn(q, shift=UP * 0.1), run_time=0.6)
        self.finish()


# =============================================================================
# s08_pause (4.5 s) — Silent PredictPause, NO level badge per TASK.md
# =============================================================================
class S08Pause(PredictPause):
    QUESTION = "Which better supports homology?"
    CARD = {"y": -3.05, "size": 28, "max_w": 8.8}
    RING_AT = (5.55, 0.40, 0)
    SECONDS = 4.5

    def backdrop(self):
        return make_predict_world(with_badge=False, fill_hit_b=False)


# =============================================================================
# s09_col_answer (15.2 s) — Level badge: College
# =============================================================================
class S09ColAnswer(SpokenScene):
    def construct(self):
        w = make_predict_world(with_badge=True, fill_hit_b=False)
        q = question_card("Which better supports homology?", y=-3.05, size=28, max_w=8.8)
        self.add(w, q)

        row_a = w.tbl.rows[0]
        row_b = w.tbl.rows[1]
        y_top = row_a.base_y
        y_bot = row_b.base_y

        # On 'Hit B': question fades out, header flips, Hit B smoothly animates ABOVE Hit A; BLUE + GREEN pulse
        self.at("hit b")
        new_title = T("Search Results - sorted by E-value (lowest first)", size=24, color=TEXT, weight=BOLD)
        new_title.move_to(w.tbl.title.get_left(), aligned_edge=LEFT)
        row_b_tgt = row_b.copy().move_to([row_b.get_x(), y_top, 0])
        row_b_tgt[0].set_stroke(MATCH_COL, 3.2).set_fill(REL_COL, 0.28)
        self.play(
            FadeOut(q),
            swap(w.tbl.title, new_title, run_time=0.45),
            Transform(row_b, row_b_tgt),
            row_a.animate.move_to([row_a.get_x(), y_bot, 0]),
            w.b_rect.animate.set_stroke(MATCH_COL, 3.4).set_fill(REL_COL, 0.34),
            run_time=0.85,
        )

        # On 'covers 10 letters': Hit A row + bar dim slightly; AMBER badge '~2 chance hits' in right margin
        self.at("covers 10 letters")
        a_warn = chip("~2 chance hits", AMBER, size=23, pad=0.14)
        a_warn.move_to([4.95, y_bot - 0.08, 0])
        self.play(
            row_a.animate.set_opacity(0.55),
            w.a_rect.animate.set_opacity(0.45),
            w.a_ticks.animate.set_opacity(0.45),
            w.a_lab.animate.set_opacity(0.55),
            FadeIn(a_warn, shift=LEFT * 0.12),
            run_time=0.7,
        )

        # On 'matches 35 of 100': highlight Hit B's 100-letter bar with all 35 GREEN ticks bright
        self.at("matches 35 of 100")
        self.play(
            LaggedStart(*[t.animate.set_stroke(width=4.6) for t in w.b_ticks], lag_ratio=0.025),
            run_time=1.3,
        )

        # On 'far above': faint GRAY reference track holding 5 scattered ticks beneath Hit B
        self.at("far above")
        chance_y = w.b_y - 0.56
        chance_bar = RoundedRectangle(
            corner_radius=0.05, width=w.gs.bar_w, height=0.24,
            stroke_color=DB_GREY, stroke_width=1.8, fill_color=DB_GREY, fill_opacity=0.14,
        ).move_to([w.gs.bar_x, chance_y, 0])
        chance_idx = [9, 28, 52, 71, 88]
        chance_ticks = VGroup(*[
            Line(
                [w.left_x + (i + 0.5) * w.unit, chance_bar.get_top()[1] - 0.02, 0],
                [w.left_x + (i + 0.5) * w.unit, chance_bar.get_bottom()[1] + 0.02, 0],
                color=DB_GREY, stroke_width=3.2,
            )
            for i in chance_idx
        ])
        for ln in chance_ticks:
            ln.layout_ok = True
        chance_lab = T("random: ~5 / 100", size=22, color=DB_GREY).move_to([w.gs.bar_x, chance_y - 0.34, 0])
        self.play(
            FadeIn(chance_bar, shift=UP * 0.08),
            LaggedStart(*[Create(ln) for ln in chance_ticks], lag_ratio=0.12),
            FadeIn(chance_lab),
            run_time=1.0,
        )

        # On 'making chance unlikely': crisp GREEN badge 'unlikely' in open right margin beside Hit B row
        self.at("making chance unlikely")
        b_good = chip("unlikely", MATCH_COL, size=24, pad=0.16)
        b_good.move_to([4.95, y_top + 0.06, 0])
        self.play(FadeIn(b_good, scale=1.06), run_time=0.6)
        self.finish()


# =============================================================================
# s10_grad_controls (15.2 s) — Badge hops College -> Graduate
# =============================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        # Left column heading + 6 bold TEAL letter tiles (M-K-T-L-V-A)
        lx = -3.15
        rx = 3.15
        p1_title = T("Normal query (shuffled)", size=26, color=TEXT, weight=BOLD).move_to([lx, 1.38, 0])
        q_row = seq_tiles(list("MKTLVA"), color=UNKNOWN_COL, tile_w=0.64, tile_h=0.64, gap=0.08, font_size=28)
        q_row.move_to([lx, 0.55, 0])
        self.add(p1_title, q_row)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # Scramble normal query above GRAY database bar; only 1 column ticks GREEN
        self.at("shuffle your")
        db_left = seq_tiles(list("AKRFLW"), color=DB_GREY, tile_w=0.64, tile_h=0.64, gap=0.08, font_size=28)
        db_left.move_to([lx, -0.35, 0])
        rng = np.random.default_rng(11)
        shuf = list("MKTLVA")
        rng.shuffle(shuf)
        shuf_row = seq_tiles(shuf, color=UNKNOWN_COL, tile_w=0.64, tile_h=0.64, gap=0.08, font_size=28)
        shuf_row.move_to([lx, 0.55, 0])
        self.play(
            Transform(q_row, shuf_row),
            FadeIn(db_left, shift=UP * 0.1),
            run_time=0.9,
        )

        # Literally 1 scattered column match tick (ensure index matches)
        match_idx = [i for i, (a, b) in enumerate(zip(shuf, list("AKRFLW"))) if a == b]
        if not match_idx:
            # Force single match at col 3 (index 2) if rng order didn't collide
            db_left[2].txt.become(M(shuf[2], size=28, color=TEXT).move_to(db_left[2].box))
            db_left[2].letter = shuf[2]
            match_idx = [2]
        left_tick_idx = match_idx[0]
        l_tick = Line(
            [q_row[left_tick_idx].get_x(), q_row.get_bottom()[1] - 0.02, 0],
            [db_left[left_tick_idx].get_x(), db_left.get_top()[1] + 0.02, 0],
            color=MATCH_COL, stroke_width=5.0,
        )
        l_tick.layout_ok = True

        self.at("strong hits should vanish")
        base_y = -1.92
        l_base = Line([lx - 1.5, base_y, 0], [lx + 1.5, base_y, 0], color=DB_GREY, stroke_width=2.2)
        l_bar = RoundedRectangle(
            corner_radius=0.05, width=1.1, height=0.38,
            stroke_color=DB_GREY, stroke_width=2.0, fill_color=DB_GREY, fill_opacity=0.50,
        ).move_to([lx, base_y + 0.19, 0])
        l_score_lab = T("weak score", size=24, color=TEXT, weight=BOLD).next_to(l_bar, RIGHT, buff=0.24).shift(UP * 0.08)
        l_pass = chip("control passes", MATCH_COL, size=26, pad=0.16).move_to([lx, -2.58, 0])
        self.play(
            Create(l_tick),
            q_row[left_tick_idx].box.animate.set_stroke(MATCH_COL, 3.0).set_fill(MATCH_COL, 0.25),
            db_left[left_tick_idx].box.animate.set_stroke(MATCH_COL, 3.0).set_fill(MATCH_COL, 0.25),
            Create(l_base), FadeIn(l_bar), FadeIn(l_score_lab),
            FadeIn(l_pass, scale=1.05),
            run_time=0.9,
        )

        # Right column builds on 'suspect repeated letters'
        self.at("suspect repeated letters")
        p2_title = T("Repetitive query (shuffled)", size=26, color=AMBER, weight=BOLD).move_to([rx, 1.38, 0])
        q_rep = seq_tiles(list("QQQQQQ"), color=UNKNOWN_COL, tile_w=0.64, tile_h=0.64, gap=0.08, font_size=28)
        q_rep.move_to([rx, 0.55, 0])
        db_right = seq_tiles(list("QQQQQQ"), color=DB_GREY, tile_w=0.64, tile_h=0.64, gap=0.08, font_size=28)
        db_right.move_to([rx, -0.35, 0])
        self.play(FadeIn(p2_title), FadeIn(q_rep), FadeIn(db_right, shift=UP * 0.1), run_time=0.75)

        # On 'shuffle a long run': tiles visibly hop/scramble and STILL read Q-Q-Q-Q-Q-Q; all cols light up; tall dashed AMBER spike
        self.at("shuffle a long run")
        self.play(
            LaggedStart(*[t.animate.shift(UP * 0.14) for t in q_rep], lag_ratio=0.06),
            run_time=0.35,
        )
        self.play(
            LaggedStart(*[t.animate.shift(DOWN * 0.14) for t in q_rep], lag_ratio=0.06),
            run_time=0.35,
        )
        r_ticks = VGroup(*[
            Line(
                [q_rep[i].get_x(), q_rep.get_bottom()[1] - 0.02, 0],
                [db_right[i].get_x(), db_right.get_top()[1] + 0.02, 0],
                color=AMBER, stroke_width=4.6,
            )
            for i in range(6)
        ])
        for ln in r_ticks:
            ln.layout_ok = True
        r_base = Line([rx - 1.5, base_y, 0], [rx + 1.5, base_y, 0], color=DB_GREY, stroke_width=2.2)
        spike_h = 1.05
        spike = RoundedRectangle(
            corner_radius=0.05, width=1.1, height=spike_h,
            stroke_color=AMBER, stroke_width=2.8, fill_color=AMBER, fill_opacity=0.80,
        ).move_to([rx, base_y + spike_h / 2, 0])
        r_score_lab = T("high score!", size=24, color=AMBER, weight=BOLD).next_to(spike, RIGHT, buff=0.22)
        r_fail = chip("control fails: repetitive letters", AMBER, size=24, pad=0.14).move_to([rx, -2.58, 0])
        self.play(
            Create(r_ticks),
            *[t.box.animate.set_stroke(AMBER, 3.0).set_fill(AMBER, 0.25) for t in q_rep],
            Create(r_base), GrowFromEdge(spike, DOWN), FadeIn(r_score_lab),
            FadeIn(r_fail, scale=1.05),
            run_time=0.95,
        )
        self.finish()


# =============================================================================
# s11_grad_limits (13.6 s) — Level badge: Graduate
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
        self.add(dish, conn, teal_bar)

        self.at("clue not proof")
        clue_badge = chip("clue, not proof", AMBER, size=26, pad=0.16).move_to([1.6, 1.32, 0])
        self.play(FadeIn(clue_badge, scale=1.08), run_time=0.55)

        # Left centre: two separate GRAY lines that briefly highlight the same short PURPLE patch
        self.at("unrelated proteins")
        g1 = Line([-5.1, -0.55, 0], [-1.3, -0.55, 0], color=DB_GREY, stroke_width=4.0)
        g2 = Line([-5.1, -1.25, 0], [-1.3, -1.25, 0], color=DB_GREY, stroke_width=4.0)
        p_patch1 = RoundedRectangle(
            corner_radius=0.04, width=0.95, height=0.26,
            stroke_color=PURPLE, stroke_width=2.6, fill_color=PURPLE, fill_opacity=0.55,
        ).move_to([-3.2, -0.55, 0])
        p_patch2 = RoundedRectangle(
            corner_radius=0.04, width=0.95, height=0.26,
            stroke_color=PURPLE, stroke_width=2.6, fill_color=PURPLE, fill_opacity=0.55,
        ).move_to([-3.2, -1.25, 0])
        l_lab = T("unrelated: short match", size=24, color=PURPLE, weight=BOLD).move_to([-3.2, -1.95, 0])
        p1 = VGroup(g1, g2, p_patch1, p_patch2, l_lab)
        self.play(Create(g1), Create(g2), FadeIn(p_patch1), FadeIn(p_patch2), FadeIn(l_lab), run_time=0.85)

        # Right centre: two BLUE lines splitting from one ancestor dot, ending in circle vs triangle
        self.at("true relatives")
        anc_dot = Dot([1.5, -1.35, 0], radius=0.09, color=REL_COL)
        b_l = Line([1.5, -1.35, 0], [0.65, -0.55, 0], color=REL_COL, stroke_width=3.6)
        b_r = Line([1.5, -1.35, 0], [2.35, -0.55, 0], color=REL_COL, stroke_width=3.6)
        sh_circ = Circle(radius=0.22, color=REL_COL, stroke_width=2.8, fill_color=REL_COL, fill_opacity=0.35).move_to([0.65, -0.22, 0])
        sh_tri = Triangle(color=REL_COL, stroke_width=2.8, fill_color=REL_COL, fill_opacity=0.35).scale(0.26).move_to([2.35, -0.22, 0])
        r_lab = T("relatives: different jobs", size=24, color=REL_COL, weight=BOLD).move_to([1.5, -1.95, 0])
        p2 = VGroup(anc_dot, b_l, b_r, sh_circ, sh_tri, r_lab)
        self.play(
            FadeIn(anc_dot), Create(b_l), Create(b_r),
            FadeIn(sh_circ, scale=0.85), FadeIn(sh_tri, scale=0.85),
            FadeIn(r_lab),
            run_time=1.0,
        )

        # Dim both small illustrations as dashed arrow extends right from TEAL bar to test-tube assay icon
        self.at("alignment narrows")
        self.play(p1.animate.set_opacity(0.38), p2.animate.set_opacity(0.38), run_time=0.6)

        self.at("experiments confirm")
        liquid = RoundedRectangle(
            corner_radius=0.12, width=0.40, height=0.20, stroke_width=0,
            fill_color=MATCH_COL, fill_opacity=0.60,
        ).move_to([4.75, -0.95, 0])
        tube_outline = RoundedRectangle(
            corner_radius=0.18, width=0.52, height=1.35, stroke_color=TEXT, stroke_width=3.0,
            fill_color=UNKNOWN_COL, fill_opacity=0.12,
        ).move_to([4.75, -0.45, 0])
        dash_arr = DashedVMobject(
            Line([3.9, 2.02, 0], [4.75, 0.35, 0], color=TEXT, stroke_width=3.0),
            num_dashes=10,
        )
        lab_exp = T("test function\nin lab", size=24, color=TEXT, weight=BOLD).move_to([4.75, -1.78, 0])
        self.play(Create(dash_arr), FadeIn(tube_outline), FadeIn(liquid), FadeIn(lab_exp), run_time=0.75)
        self.play(liquid.animate.stretch_to_fit_height(0.68, about_edge=DOWN), run_time=0.8)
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
