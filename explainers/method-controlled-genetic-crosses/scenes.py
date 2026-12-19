"""Controlled Genetic Crosses, From Coin Toss to Controls — STEMhop Ladder Film.

COLOUR MAP (one colour per concept for the whole film):
  PURPLE = "#A86EE8"  -> flower colour on purple blossoms and matching P allele chips
  CREAM  = "#F5EFE0"  -> flower colour on white-flowered blossoms and matching p allele chips
  GOLD   = "#D4A843"  -> pollen and pollen sacs ONLY (plus HopLadder active rung, per bp_ladder)
  TEAL   = "#3FB8C0"  -> predictions and reference values (expected ticks, 1 in 4, 3:1, avg)
  CORAL  = "#E86C5D"  -> conditional mismatches or losses (unexpected seeds, unequal survival)
  TEXT   = "#E8EAF0"  -> statistical conclusions, neutral outlines for coins & grid lines

ONE WORLD CARRIED:
  A dark-slate genetics workbench (schematic). First half: PURPLE and CREAM flower blossoms
  and their allele chips (P / p) passing through crosses, coins, pollination, and a 2x2
  Punnett square. Second half: a computed bar plot of offspring counts (n = 100, expected
  75 PURPLE / 25 CREAM) paired with the chi-square formula and schematic score line.

PER-SCENE MOTION (what changes on screen and what it is computed from):
  s00_g7_hook       : representative offspring blossoms pop open one by one, all PURPLE; '?' rises
  s01_title         : standard TitleCard (2.0 s)
  s02_g7_coin       : tally marks count up; P/p chips slide into offspring; 2 coins flip (rng seed 7); 4 pairing boxes reveal 1 CREAM
  s03_hs_alleles    : badge hops 0->1; GOLD sacs lift off; GOLD pollen arcs across; P/p chips slide into bud opening PURPLE
  s04_hs_punnett    : gametes separate to headers; 2x2 grid draws; boxes fill with 1/4 & genotype; 3 tint PURPLE, 1 CREAM
  s05_hs_uses       : Punnett shrinks left; wheat stalk, seed rack, and flower×pod icons pop in per clause
  s06_col_chisquare : badge hops 1->2; 3 binomial(100, 0.75) batches scatter bars (seed 7); formula builds; score line & arrow draw
  s07_col_predict   : TEAL ticks draw at 75 and 25; computed bars rise to 70 and 30 via ValueTrackers; question card appears
  s08_pause         : PredictPause (4.5 s) holding bars, ticks, formula, score line, question card, and countdown ring
  s09_col_answer    : 5-unit gap brackets draw; bars highlight as 25/75≈0.33 and +25/25=1 build; marker drops at 1.33; swaps to 'Fits chance'
  s10_grad_controls : badge hops 2->3; empty pod gains dashed CORAL seeds; reciprocal rows animate reversed GOLD pollen & dashed CORAL row
  s11_grad_limits   : count plot bars rise to 70/30; assumption labels appear; schematic copy drops offspring chips & bar below tick
  s12_grad_enabled  : chromosome bar, complementation cards, and allele+crossed-seed icon pop in per clause
  s13_close         : badge morphs into full HopLadder at left; 4 rung titles fill upward on spoken cues beside parents & plot
  s14_end           : standard EndCard with verbatim take-home line
"""

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ film palette
PURPLE = "#A86EE8"
CREAM = "#F5EFE0"
CORAL = "#E86C5D"
LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Chance picks which copy passes",
    "Punnett squares predict offspring ratios",
    "Chi-square tests counts against chance",
    "Controls check what could fool you",
]


# ------------------------------------------------------------------ level badge
def level_badge(level_index):
    """Mini HopLadder badge fixed in top-left safe zone: x in [-6.3, -3.6], y in [1.7, 3.5]."""
    x0 = -5.95
    half = 0.22
    ys = [2.00 + i * 0.34 for i in range(4)]
    rails = VGroup(
        Line([x0 - half, ys[0] - 0.14, 0], [x0 - half, ys[3] + 0.30, 0], color=TEXT, stroke_width=2.8),
        Line([x0 + half, ys[0] - 0.14, 0], [x0 + half, ys[3] + 0.30, 0], color=TEXT, stroke_width=2.8),
    )
    rungs = VGroup(*[
        Line([x0 - half, y, 0], [x0 + half, y, 0], color=TEXT, stroke_width=3.2)
        for y in ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line([x0 - half * 0.85, ys[level_index], 0], [x0 + half * 0.85, ys[level_index], 0],
                color=GOLD, stroke_width=4.0)
    gold.layout_ok = True

    hx = hex_mascot(0.42)
    hx.move_to([x0, ys[level_index] + hx.height / 2 + 0.02, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x0 + half + 0.22, (ys[0] + ys[3]) / 2 + 0.04, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.55:
        label.scale((-3.55 - (x0 + half + 0.22)) / label.width)

    badge = VGroup(rails, rungs, gold, hx, label)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold = gold
    badge.hex = hx
    badge.label = label
    badge.ys = ys
    badge.x0 = x0
    badge.level_index = level_index
    return badge


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hop Hex up one rung, move the gold bar, cleanly replace the level name, and pulse once."""
    x0, ys = badge.x0, badge.ys
    target_y = ys[new_level]
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([x0 + 0.22 + 0.22, (ys[0] + ys[3]) / 2 + 0.04, 0], aligned_edge=LEFT)
    if new_label.get_right()[0] > -3.55:
        new_label.scale((-3.55 - (x0 + 0.22 + 0.22)) / new_label.width)

    target_hex = np.array([x0, target_y + badge.hex.height / 2 + 0.02, 0])
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(target_hex),
        badge.gold.animate.move_to([x0, target_y, 0]),
        FadeOut(old_label, run_time=run_time * 0.4),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.remove(old_label)
    badge.remove(old_label)
    scene.play(FadeIn(new_label, run_time=0.22))
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = new_level
    scene.play(
        badge.animate.scale(1.16),
        rate_func=there_and_back,
        run_time=0.20,
    )


# ------------------------------------------------------------------ shared drawings
def blossom(color=PURPLE, radius=0.62, with_stem=False, with_sacs=False, open_sacs=False):
    """Simple stylized flower blossom (5 petals + center). Never a molecule."""
    petals = VGroup()
    for k in range(5):
        ang = PI / 2 + k * TAU / 5
        p = Ellipse(
            width=radius * 0.72,
            height=radius * 1.15,
            stroke_color=TEXT if color == CREAM else color,
            stroke_width=2.0,
            fill_color=color,
            fill_opacity=0.92,
        )
        p.rotate(ang - PI / 2)
        p.move_to([radius * 0.56 * np.cos(ang), radius * 0.56 * np.sin(ang), 0])
        petals.add(p)
    center = Circle(
        radius=radius * 0.30,
        stroke_color=TEXT,
        stroke_width=1.8,
        fill_color=BG,
        fill_opacity=0.88,
    )
    g = VGroup()
    if with_stem:
        stem = Line([0, -radius * 0.4, 0], [0, -radius * 1.65, 0], color=TEXT, stroke_width=4.0)
        leaf = Ellipse(width=radius * 0.62, height=radius * 0.26, color=TEXT, stroke_width=2.0,
                       fill_color=TEXT, fill_opacity=0.20).rotate(0.45).move_to([radius * 0.32, -radius * 1.12, 0])
        g.add(stem, leaf)
    g.add(petals, center)
    g.petals = petals
    g.center = center

    sacs = VGroup()
    if with_sacs:
        for k in range(4):
            ang = PI / 4 + k * TAU / 4
            sx, sy = radius * 0.48 * np.cos(ang), radius * 0.48 * np.sin(ang)
            stalk = Line([0, 0, 0], [sx, sy, 0], color=GOLD, stroke_width=2.2)
            anther = Circle(
                radius=radius * 0.13 if open_sacs else radius * 0.11,
                stroke_color=GOLD,
                stroke_width=2.0,
                fill_color=GOLD,
                fill_opacity=0.35 if open_sacs else 0.95,
            ).move_to([sx, sy, 0])
            sacs.add(VGroup(stalk, anther))
        g.add(sacs)
    g.sacs = sacs
    return g


def allele_chip(text, color=PURPLE, radius=0.26, size=24):
    """Circular allele chip ('P' in PURPLE or 'p' in CREAM) with readable dark text."""
    c = Circle(
        radius=radius,
        stroke_color=TEXT if color == CREAM else color,
        stroke_width=2.5,
        fill_color=color,
        fill_opacity=0.96,
    )
    if text:
        lab = T(text, size=max(22, size), color=BG, font=TITLE_FONT, weight=BOLD).move_to(c)
        return VGroup(c, lab)
    return VGroup(c)


def cross_mark(size=38, color=TEXT):
    return T("×", size=size, color=color, weight=BOLD)


def coin_disc(radius=0.50):
    """Two-sided coin (PURPLE face / CREAM face, neutral white outline, NO gold)."""
    left_semi = AnnularSector(
        inner_radius=0, outer_radius=radius, start_angle=PI / 2, angle=PI,
        color=PURPLE, fill_opacity=0.92, stroke_width=0,
    )
    right_semi = AnnularSector(
        inner_radius=0, outer_radius=radius, start_angle=-PI / 2, angle=PI,
        color=CREAM, fill_opacity=0.92, stroke_width=0,
    )
    ring = Circle(radius=radius, stroke_color=TEXT, stroke_width=3.0, fill_opacity=0)
    divider = Line([0, -radius, 0], [0, radius, 0], color=TEXT, stroke_width=2.0)
    return VGroup(left_semi, right_semi, divider, ring)


def chi_formula(size=30):
    """Piece-by-piece chi-square formula: χ² = add up (observed − expected)² ÷ expected."""
    p_lhs = T("χ² =", size=size, color=TEXT, weight=BOLD)
    p_sum = T("add up", size=size, color=TEXT)
    p_num = T("(observed − expected)²", size=size, color=TEXT)
    p_div = T("÷ expected", size=size, color=TEXT)
    g = VGroup(p_lhs, p_sum, p_num, p_div).arrange(RIGHT, buff=0.22)
    g.parts_map = (p_lhs, p_sum, p_num, p_div)
    return g


def build_count_plot(origin=(-4.8, -1.7, 0), width=4.8, height=3.45, max_val=95.0, show_yticks=True):
    """Shared bar-plot frame for observed PURPLE / CREAM counts vs TEAL expected ticks (75 / 25)."""
    ox, oy, _ = origin
    base = Line([ox, oy, 0], [ox + width, oy, 0], color=TEXT, stroke_width=3.2)
    yaxis = Line([ox, oy, 0], [ox, oy + height, 0], color=TEXT, stroke_width=3.2)
    yticks = VGroup()
    if show_yticks:
        for val in (0, 25, 50, 75):
            yy = oy + (val / max_val) * height
            yticks.add(Line([ox - 0.1, yy, 0], [ox, yy, 0], color=TEXT, stroke_width=2.2))
            yticks.add(T(str(val), size=22, color=TEXT).next_to([ox - 0.12, yy, 0], LEFT, buff=0.06))

    px = ox + width * 0.30
    cx = ox + width * 0.72
    bw = width * 0.24
    plab = T("purple", size=26, color=PURPLE, weight=BOLD).move_to([px, oy - 0.34, 0])
    clab = T("white", size=26, color=CREAM, weight=BOLD).move_to([cx, oy - 0.34, 0])

    def y_of(v):
        return oy + (v / max_val) * height

    def make_tick(x, val, label_text, side=RIGHT):
        yy = y_of(val)
        ln = Line([x - bw * 0.65, yy, 0], [x + bw * 0.65, yy, 0], color=TEAL, stroke_width=4.5)
        if label_text:
            lab = T(label_text, size=22, color=TEAL, weight=BOLD)
            if side is RIGHT:
                lab.next_to(ln, RIGHT, buff=0.10)
            else:
                lab.next_to(ln, UP, buff=0.10)
            return VGroup(ln, lab)
        return VGroup(ln)

    def make_bar(x, val, color):
        h = max(0.02, (val / max_val) * height)
        r = Rectangle(
            width=bw, height=h,
            stroke_color=TEXT if color == CREAM else color,
            stroke_width=2.2,
            fill_color=color, fill_opacity=0.90,
        )
        r.move_to([x, oy + h / 2, 0])
        return r

    def live_bar(x, tracker, color):
        return always_redraw(lambda: make_bar(x, tracker.get_value(), color))

    def live_inside_val(x, tracker, color=TEXT):
        """Live numeric readout sitting cleanly below the bar's x-axis label — never crosses top ticks."""
        return always_redraw(
            lambda: M(f"{tracker.get_value():.0f}", size=24, color=color).move_to(
                [x, oy - 0.72, 0]
            )
        )

    return {
        "group": VGroup(base, yaxis, yticks, plab, clab),
        "ox": ox, "oy": oy, "w": width, "h": height,
        "px": px, "cx": cx, "bw": bw, "max_val": max_val,
        "plab": plab, "clab": clab,
        "y_of": y_of,
        "make_tick": make_tick,
        "make_bar": make_bar,
        "live_bar": live_bar,
        "live_inside_val": live_inside_val,
    }


def build_score_line(left_x=1.2, right_x=6.0, y=-1.85, avg_label="average: classes − 1"):
    """Plain schematic chi-square score line: no numbered endpoints, no shaded zone."""
    ln = Line([left_x, y, 0], [right_x, y, 0], color=TEXT, stroke_width=3.2)
    avg_x = left_x + (right_x - left_x) * 0.34
    tick = Line([avg_x, y - 0.16, 0], [avg_x, y + 0.16, 0], color=TEAL, stroke_width=5.0)
    lab = T(avg_label, size=24, color=TEAL, weight=BOLD).next_to(tick, DOWN, buff=0.10)
    g = VGroup(ln, tick, lab)
    g.line = ln
    g.tick = tick
    g.avg_label = lab
    g.avg_x = avg_x
    g.y = y
    g.left_x = left_x
    g.right_x = right_x
    return g


# ================================================================== S00 HOOK
class S00G7Hook(SpokenScene):
    def construct(self):
        # No level badge on hook (per TASK.md ladder override).
        tag = scope_tag("schematic")
        p_flower = blossom(PURPLE, radius=0.80, with_stem=False).move_to([-4.6, 1.55, 0])
        p_tag = T("all-purple line", size=28, color=PURPLE, weight=BOLD).next_to(p_flower, DOWN, buff=0.16)
        xm = cross_mark(size=46, color=TEXT).move_to([-4.6, -0.05, 0])
        c_flower = blossom(CREAM, radius=0.80, with_stem=False).move_to([-4.6, -1.65, 0])
        c_tag = T("white-flowered", size=28, color=CREAM, weight=BOLD).next_to(c_flower, DOWN, buff=0.16)

        arrow = Arrow([-3.1, -0.05, 0], [-1.25, -0.05, 0], color=TEXT, stroke_width=5.0, buff=0)
        off_centers = [
            [0.35, 1.35, 0], [2.25, 1.35, 0],
            [-0.45, -0.65, 0], [1.3, -0.65, 0], [3.05, -0.65, 0],
        ]
        offspring = VGroup(*[blossom(PURPLE, radius=0.68).move_to(pt) for pt in off_centers])
        off_lab = T("offspring (schematic)", size=26, color=TEXT).move_to([1.3, -2.0, 0])

        self.add(tag)
        self.play(
            FadeIn(p_flower, scale=0.85),
            FadeIn(p_tag),
            FadeIn(c_flower, scale=0.85),
            FadeIn(c_tag),
            FadeIn(xm),
            run_time=1.0,
        )
        self.at("white flowered")
        self.play(GrowArrow(arrow), run_time=0.6)

        self.at("every offspring")
        for b in offspring:
            self.play(GrowFromCenter(b), run_time=0.30)
        self.play(FadeIn(off_lab), run_time=0.4)

        self.at("how are traits")
        q_ring = Circle(radius=0.70, stroke_color=TEAL, stroke_width=5.0, fill_color=BG, fill_opacity=0.92).move_to([4.95, 0.35, 0])
        q_txt = T("?", size=72, color=TEAL, weight=BOLD).move_to(q_ring)
        q_badge = VGroup(q_ring, q_txt)
        self.play(FadeIn(q_badge, shift=UP * 0.4), run_time=0.6)

        self.finish()


# ================================================================== S01 TITLE
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Controlled Genetic Crosses, From Coin Toss to Controls"


# ================================================================== S02 G7 COIN
class S02G7Coin(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Parents carried from hook
        p_flower = blossom(PURPLE, radius=0.68).move_to([-4.6, 0.65, 0])
        p_tag = T("purple parent", size=24, color=PURPLE, weight=BOLD).next_to(p_flower, UP, buff=0.14)
        c_flower = blossom(CREAM, radius=0.68).move_to([-4.6, -1.75, 0])
        c_tag = T("white parent", size=24, color=CREAM, weight=BOLD).next_to(c_flower, DOWN, buff=0.14)
        xm = cross_mark(size=40, color=TEXT).move_to([-4.6, -0.55, 0])

        arrow = Arrow([-3.3, -0.55, 0], [-1.6, -0.55, 0], color=TEXT, stroke_width=4.5, buff=0)
        off_pts = [[-0.4, 0.25, 0], [1.1, 0.25, 0], [2.6, 0.25, 0], [0.35, -1.15, 0], [1.85, -1.15, 0]]
        offspring = VGroup(*[blossom(PURPLE, radius=0.52).move_to(pt) for pt in off_pts])
        self.add(p_flower, p_tag, c_flower, c_tag, xm, arrow, offspring)

        # Tally marks (no invented numeric total)
        self.at("choose the parents")
        tally_box = RoundedRectangle(corner_radius=0.12, width=3.8, height=0.92, stroke_color=TEXT, stroke_width=2.4,
                                     fill_color=BG, fill_opacity=0.88).move_to([1.1, -2.5, 0])
        tally_lbl = T("count:", size=26, color=TEXT).move_to([tally_box.get_left()[0] + 0.80, -2.5, 0])
        self.play(FadeIn(tally_box), FadeIn(tally_lbl), run_time=0.45)

        self.at("count the offspring")
        marks = VGroup()
        for i in range(5):
            lx = tally_box.get_left()[0] + 1.75 + i * 0.34
            m = Line([lx, -2.72, 0], [lx, -2.28, 0], color=PURPLE, stroke_width=5.0)
            marks.add(m)
            self.play(Create(m), offspring[i].animate.scale(1.14), run_time=0.18)
            self.play(offspring[i].animate.scale(1 / 1.14), run_time=0.10)

        # Show two gene copies per parent
        self.at("two gene copies")
        self.play(FadeOut(offspring), FadeOut(arrow), FadeOut(tally_box), FadeOut(tally_lbl), FadeOut(marks), run_time=0.35)
        p_chips = VGroup(allele_chip("", PURPLE, 0.28), allele_chip("", PURPLE, 0.28)).arrange(RIGHT, buff=0.16).move_to([-2.75, 0.65, 0])
        c_chips = VGroup(allele_chip("", CREAM, 0.28), allele_chip("", CREAM, 0.28)).arrange(RIGHT, buff=0.16).move_to([-2.75, -1.75, 0])
        copies_lbl = T("2 copies each", size=28, color=TEXT).move_to([-2.75, -0.55, 0])
        self.play(FadeIn(p_chips), FadeIn(c_chips), FadeIn(copies_lbl), run_time=0.55)

        mid_off = blossom(PURPLE, radius=0.80).move_to([1.6, -0.55, 0])
        self.play(GrowFromCenter(mid_off), run_time=0.4)

        self.at("one purple")
        fly_p = allele_chip("", PURPLE, 0.26).move_to(p_chips[1].get_center())
        self.play(fly_p.animate.move_to([1.28, -0.55, 0]), run_time=0.55)

        self.at("one white")
        fly_c = allele_chip("", CREAM, 0.26).move_to(c_chips[0].get_center())
        self.play(fly_c.animate.move_to([1.92, -0.55, 0]), run_time=0.55)

        # Two purple offspring move to top center, each gets one two-sided coin
        self.at("passes one at random")
        self.play(
            FadeOut(p_flower), FadeOut(p_tag), FadeOut(c_flower), FadeOut(c_tag),
            FadeOut(xm), FadeOut(p_chips), FadeOut(c_chips), FadeOut(copies_lbl),
            FadeOut(mid_off), FadeOut(fly_p), FadeOut(fly_c),
            run_time=0.35,
        )

        def off_with_chips(x, y):
            b = blossom(PURPLE, radius=0.56).move_to([x, y, 0])
            ch = VGroup(allele_chip("", PURPLE, 0.21), allele_chip("", CREAM, 0.21)).arrange(RIGHT, buff=0.10).next_to(b, RIGHT, buff=0.18)
            return VGroup(b, ch)

        par_l = off_with_chips(-1.75, 2.35)
        par_r = off_with_chips(2.35, 2.35)
        px_mark = cross_mark(size=40, color=TEXT).move_to([0.65, 2.35, 0])
        self.play(FadeIn(par_l), FadeIn(par_r), FadeIn(px_mark), run_time=0.5)

        self.at("like a coin toss")
        rng = np.random.default_rng(7)
        coin_l = coin_disc(0.52).move_to([-1.45, 0.95, 0])
        coin_r = coin_disc(0.52).move_to([2.65, 0.95, 0])
        coin_lbl = T("random coin toss", size=26, color=TEXT).move_to([0.60, 0.95, 0])
        self.play(FadeIn(coin_l), FadeIn(coin_r), FadeIn(coin_lbl), run_time=0.3)

        land_l = int(rng.integers(0, 2))
        land_r = int(rng.integers(0, 2))
        cl_face = PURPLE if land_l == 0 else CREAM
        cr_face = PURPLE if land_r == 0 else CREAM

        for _ in range(2):
            self.play(coin_l.animate.stretch(0.08, 0), coin_r.animate.stretch(0.08, 0), run_time=0.14)
            self.play(coin_l.animate.stretch(1 / 0.08, 0), coin_r.animate.stretch(1 / 0.08, 0), run_time=0.14)
        res_l = Circle(radius=0.52, stroke_color=TEXT, stroke_width=3.0, fill_color=cl_face, fill_opacity=0.95).move_to(coin_l)
        res_r = Circle(radius=0.52, stroke_color=TEXT, stroke_width=3.0, fill_color=cr_face, fill_opacity=0.95).move_to(coin_r)
        self.play(FadeOut(coin_l), FadeIn(res_l), FadeOut(coin_r), FadeIn(res_r), run_time=0.22)

        # Coins fade; 4 possible pairings appear
        self.at("cross two")
        self.play(FadeOut(res_l), FadeOut(res_r), FadeOut(coin_lbl), run_time=0.3)

        pair_head = T("possible pairings", size=28, color=TEXT, weight=BOLD).move_to([0.4, 1.35, 0])
        combos = [
            (PURPLE, PURPLE, PURPLE),
            (PURPLE, CREAM, PURPLE),
            (CREAM, PURPLE, PURPLE),
            (CREAM, CREAM, CREAM),
        ]
        boxes = VGroup()
        for idx, (c1, c2, out_col) in enumerate(combos):
            bx = -3.95 + idx * 2.90
            frame = RoundedRectangle(corner_radius=0.16, width=2.62, height=2.95, stroke_color=TEXT,
                                     stroke_width=2.6, fill_color=BG, fill_opacity=0.9).move_to([bx, -0.45, 0])
            top_pair = VGroup(allele_chip("", c1, 0.23), T("+", size=26, color=TEXT), allele_chip("", c2, 0.23)).arrange(RIGHT, buff=0.12).move_to([bx, 0.45, 0])
            out_b = blossom(out_col, radius=0.56).move_to([bx, -0.78, 0])
            boxes.add(VGroup(frame, top_pair, out_b))

        self.at("white meets white")
        self.play(FadeIn(pair_head), run_time=0.25)
        for box in boxes:
            self.play(FadeIn(box, shift=UP * 0.12), run_time=0.20)

        self.at("one in four")
        boxes[3][0].generate_target()
        boxes[3][0].target.set_stroke(TEAL, width=4.8)
        one_four = T("1 in 4 chance", size=28, color=TEAL, weight=BOLD).next_to(boxes[3], DOWN, buff=0.22)
        self.play(MoveToTarget(boxes[3][0]), FadeIn(one_four, shift=UP * 0.1), run_time=0.45)

        self.finish()


# ================================================================== S03 HS ALLELES
class S03HsAlleles(SpokenScene):
    def construct(self):
        # Start on Grade 7 so hop to High school is visible on first words
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        p_flower = blossom(PURPLE, radius=0.92, with_stem=True, with_sacs=True, open_sacs=False).move_to([-3.65, -0.35, 0])
        p_tag = T("purple parent", size=26, color=PURPLE, weight=BOLD).move_to([-3.65, -2.55, 0])
        c_flower = blossom(CREAM, radius=0.92, with_stem=True, with_sacs=True, open_sacs=True).move_to([3.65, -0.35, 0])
        c_tag = T("white parent", size=26, color=CREAM, weight=BOLD).move_to([3.65, -2.55, 0])
        self.add(p_flower, p_tag, c_flower, c_tag)

        self.at("remove unripe pollen")
        hop_badge(self, badge, 1, run_time=0.6)
        block_lbl = T("blocks self-fertilizing", size=26, color=GOLD, weight=BOLD).move_to([-3.65, 1.45, 0])
        self.play(
            p_flower.sacs.animate.shift(UP * 1.15).set_opacity(0.0),
            FadeIn(block_lbl),
            run_time=0.95,
        )

        self.at("add chosen pollen")
        dots = VGroup(*[Dot(radius=0.10, color=GOLD).move_to([3.45 + 0.12 * i, 0.10, 0]) for i in range(5)])
        self.add(dots)
        anims = []
        for i, d in enumerate(dots):
            path = ArcBetweenPoints(d.get_center(), [-3.65 + (i - 2) * 0.08, -0.35, 0], angle=0.55)
            anims.append(MoveAlongPath(d, path, run_time=0.95))
        pollen_lbl = T("chosen pollen", size=26, color=GOLD, weight=BOLD).move_to([0.0, 1.45, 0])
        self.play(FadeIn(pollen_lbl), LaggedStart(*anims, lag_ratio=0.14))

        self.at("alleles are gene versions")
        self.play(FadeOut(dots), FadeOut(block_lbl), FadeOut(pollen_lbl), run_time=0.35)
        all_lbl = T("alleles", size=28, color=TEXT, weight=BOLD).move_to([0.0, 1.65, 0])
        chip_P = allele_chip("P", PURPLE, radius=0.44, size=32).move_to([-0.90, 0.45, 0])
        chip_p = allele_chip("p", CREAM, radius=0.44, size=32).move_to([0.90, 0.45, 0])
        self.play(FadeIn(all_lbl), FadeIn(chip_P), FadeIn(chip_p), run_time=0.55)

        self.at("each parent carries")
        # Place paired chips clearly ABOVE each blossom (no petal overlap)
        p_pair = VGroup(allele_chip("P", PURPLE, 0.28, 24), allele_chip("P", PURPLE, 0.28, 24)).arrange(RIGHT, buff=0.16).move_to([-3.65, 1.45, 0])
        c_pair = VGroup(allele_chip("p", CREAM, 0.28, 24), allele_chip("p", CREAM, 0.28, 24)).arrange(RIGHT, buff=0.16).move_to([3.65, 1.45, 0])
        self.play(FadeOut(all_lbl), FadeOut(chip_P), FadeOut(chip_p), FadeIn(p_pair), FadeIn(c_pair), run_time=0.5)

        self.at("offspring get one")
        bud = Circle(radius=0.80, stroke_color=TEXT, stroke_width=3.2, fill_color=BG, fill_opacity=0.92).move_to([0.0, -0.35, 0])
        bud_lbl = T("Pp", size=30, color=TEXT, weight=BOLD).move_to([0.0, -1.95, 0])
        self.play(FadeIn(bud), FadeIn(bud_lbl), run_time=0.3)
        fly_P = allele_chip("P", PURPLE, 0.28, 24).move_to(p_pair[1].get_center())
        fly_p = allele_chip("p", CREAM, 0.28, 24).move_to(c_pair[0].get_center())
        self.play(
            fly_P.animate.move_to([-0.38, -0.35, 0]),
            fly_p.animate.move_to([0.38, -0.35, 0]),
            run_time=0.75,
        )

        self.at("dominant")
        # Open PURPLE petals behind a dark inner badge so both P & p chips stay crisp and visible inside
        opened = blossom(PURPLE, radius=1.08).move_to([0.0, -0.35, 0])
        opened.petals.layout_ok = True
        inner_badge = Circle(radius=0.78, stroke_color=TEXT, stroke_width=2.0, fill_color=BG, fill_opacity=0.92).move_to([0.0, -0.35, 0])
        inner_badge.layout_ok = True
        dom_tag = T("dominant", size=24, color=PURPLE, weight=BOLD).move_to([-0.98, 1.25, 0])
        rec_tag = T("recessive", size=24, color=CREAM, weight=BOLD).move_to([0.98, 1.25, 0])
        self.play(
            FadeOut(bud),
            GrowFromCenter(opened.petals),
            FadeIn(inner_badge),
            FadeIn(dom_tag),
            FadeIn(rec_tag),
            run_time=0.75,
        )
        self.bring_to_front(fly_P, fly_p)

        self.finish()


# ================================================================== S04 HS PUNNETT
class S04HsPunnett(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        def parent_pp(x, y):
            b = blossom(PURPLE, radius=0.68).move_to([x, y, 0])
            ch = VGroup(allele_chip("P", PURPLE, 0.25, 22), allele_chip("p", CREAM, 0.25, 22)).arrange(RIGHT, buff=0.14).next_to(b, DOWN, buff=0.22)
            return VGroup(b, ch)

        par1 = parent_pp(-1.65, 1.15)
        par2 = parent_pp(2.05, 1.15)
        xm = cross_mark(size=42, color=TEXT).move_to([0.20, 1.15, 0])
        self.play(FadeIn(par1), FadeIn(par2), FadeIn(xm), run_time=0.6)

        # Gametes replace parents as headers (each gamete holds EXACTLY ONE allele)
        self.at("half their eggs")
        self.play(FadeOut(par1), FadeOut(par2), FadeOut(xm), run_time=0.35)

        cs = 1.72  # cell size (bigger for higher ink % & readability)
        gx, gy = 0.35, -0.45  # grid center

        pollen_head = T("Pollen", size=28, color=GOLD, weight=BOLD).move_to([gx, gy + cs + 1.48, 0])
        eggs_head = T("Eggs", size=28, color=TEXT, weight=BOLD).move_to([gx - cs - 1.72, gy, 0]).rotate(PI / 2)

        def pollen_gamete(ch_text, ch_col, x, y):
            outer = Circle(radius=0.42, stroke_color=GOLD, stroke_width=3.5, fill_color=GOLD, fill_opacity=0.18).move_to([x, y, 0])
            ch = allele_chip(ch_text, ch_col, 0.25, 22).move_to(outer)
            frac = M("1/2", size=22, color=TEXT).next_to(outer, UP, buff=0.10)
            return VGroup(outer, ch, frac)

        def egg_gamete(ch_text, ch_col, x, y):
            outer = Circle(radius=0.42, stroke_color=TEXT, stroke_width=3.0, fill_color=BG, fill_opacity=0.9).move_to([x, y, 0])
            ch = allele_chip(ch_text, ch_col, 0.25, 22).move_to(outer)
            frac = M("1/2", size=22, color=TEXT).next_to(outer, LEFT, buff=0.10)
            return VGroup(outer, ch, frac)

        p_gam1 = pollen_gamete("P", PURPLE, gx - cs / 2, gy + cs + 0.50)
        p_gam2 = pollen_gamete("p", CREAM, gx + cs / 2, gy + cs + 0.50)
        e_gam1 = egg_gamete("P", PURPLE, gx - cs - 0.62, gy + cs / 2)
        e_gam2 = egg_gamete("p", CREAM, gx - cs - 0.62, gy - cs / 2)

        self.play(
            FadeIn(pollen_head), FadeIn(eggs_head),
            FadeIn(p_gam1), FadeIn(e_gam1),
            run_time=0.55,
        )
        self.at("half little")
        self.play(FadeIn(p_gam2), FadeIn(e_gam2), run_time=0.45)

        self.at("punnett square")
        grid = VGroup(
            Rectangle(width=2 * cs, height=2 * cs, stroke_color=TEXT, stroke_width=3.4).move_to([gx, gy, 0]),
            Line([gx, gy - cs, 0], [gx, gy + cs, 0], color=TEXT, stroke_width=3.0),
            Line([gx - cs, gy, 0], [gx + cs, gy, 0], color=TEXT, stroke_width=3.0),
        )
        self.play(Create(grid), run_time=0.65)

        cells = [
            (gx - cs / 2, gy + cs / 2, "PP", PURPLE),
            (gx + cs / 2, gy + cs / 2, "Pp", PURPLE),
            (gx - cs / 2, gy - cs / 2, "Pp", PURPLE),
            (gx + cs / 2, gy - cs / 2, "pp", CREAM),
        ]
        fills = VGroup()
        texts = VGroup()
        for cx, cy, gt, col in cells:
            fl = Rectangle(width=cs - 0.06, height=cs - 0.06, stroke_width=0, fill_color=col, fill_opacity=0.0).move_to([cx, cy, 0])
            t1 = T(gt, size=36, color=TEXT, weight=BOLD).move_to([cx, cy + 0.18, 0])
            t2 = M("1/4", size=26, color=TEXT, weight=BOLD).move_to([cx, cy - 0.30, 0])
            fills.add(fl)
            texts.add(VGroup(t1, t2))
        self.add(fills)

        self.at("half times half")
        for i in range(4):
            self.play(FadeIn(texts[i], shift=UP * 0.08), run_time=0.35)

        self.at("three boxes hold")
        self.play(
            fills[0].animate.set_fill(PURPLE, opacity=0.52),
            fills[1].animate.set_fill(PURPLE, opacity=0.52),
            fills[2].animate.set_fill(PURPLE, opacity=0.52),
            run_time=0.65,
        )

        self.at("grows white")
        self.play(
            fills[3].animate.set_fill(CREAM, opacity=0.94),
            texts[3][0].animate.set_color(BG),
            texts[3][1].animate.set_color(BG),
            run_time=0.55,
        )

        self.at("predicts three")
        pred_lbl = T("Predicted 3:1", size=34, color=TEAL, weight=BOLD).move_to([gx, gy - cs - 0.52, 0])
        self.play(FadeIn(pred_lbl, shift=UP * 0.1), run_time=0.5)

        self.finish()


# ================================================================== S05 HS USES
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Mini Punnett square carried on left
        cs = 1.05
        gx, gy = -4.25, -0.35
        mini_grid = VGroup(
            Rectangle(width=2 * cs, height=2 * cs, stroke_color=TEXT, stroke_width=2.8).move_to([gx, gy, 0]),
            Line([gx, gy - cs, 0], [gx, gy + cs, 0], color=TEXT, stroke_width=2.4),
            Line([gx - cs, gy, 0], [gx + cs, gy, 0], color=TEXT, stroke_width=2.4),
        )
        fills = VGroup(
            Rectangle(width=cs - 0.04, height=cs - 0.04, stroke_width=0, fill_color=PURPLE, fill_opacity=0.55).move_to([gx - cs / 2, gy + cs / 2, 0]),
            Rectangle(width=cs - 0.04, height=cs - 0.04, stroke_width=0, fill_color=PURPLE, fill_opacity=0.55).move_to([gx + cs / 2, gy + cs / 2, 0]),
            Rectangle(width=cs - 0.04, height=cs - 0.04, stroke_width=0, fill_color=PURPLE, fill_opacity=0.55).move_to([gx - cs / 2, gy - cs / 2, 0]),
            Rectangle(width=cs - 0.04, height=cs - 0.04, stroke_width=0, fill_color=CREAM, fill_opacity=0.88).move_to([gx + cs / 2, gy - cs / 2, 0]),
        )
        mini_lbl = T("3:1", size=28, color=TEAL, weight=BOLD).next_to(mini_grid, DOWN, buff=0.22)
        self.add(fills, mini_grid, mini_lbl)

        # Three small labeled objects popping in one per spoken clause
        stalk = Line([0, -0.85, 0], [0, 0.95, 0], color=TEXT, stroke_width=4.0)
        grains = VGroup(*[
            Ellipse(width=0.28, height=0.46, color=TEXT, stroke_width=2.2,
                    fill_color=PURPLE if k % 2 == 0 else CREAM, fill_opacity=0.88)
            .rotate(0.55 if s > 0 else -0.55)
            .move_to([s * 0.28, -0.22 + k * 0.34, 0])
            for k in range(3) for s in (-1, 1)
        ])
        wheat_icon = VGroup(stalk, grains).move_to([-0.85, 0.2, 0])
        wheat_lbl = T("plant breeder", size=26, color=TEXT, weight=BOLD).move_to([-0.85, -1.35, 0])

        packets = VGroup(*[
            RoundedRectangle(corner_radius=0.06, width=0.50, height=0.78, stroke_color=TEXT, stroke_width=2.4,
                             fill_color=BG, fill_opacity=0.92)
            for _ in range(3)
        ]).arrange(RIGHT, buff=0.16)
        shelf = Line([packets.get_left()[0] - 0.16, packets.get_bottom()[1] - 0.08, 0],
                     [packets.get_right()[0] + 0.16, packets.get_bottom()[1] - 0.08, 0],
                     color=TEXT, stroke_width=3.2)
        rack_tag = T("mutant strains", size=24, color=TEXT).next_to(packets, UP, buff=0.18)
        gen_icon = VGroup(packets, shelf, rack_tag).move_to([2.0, 0.28, 0])
        gen_lbl = T("geneticist", size=26, color=TEXT, weight=BOLD).move_to([2.0, -1.35, 0])

        tag_a = RoundedRectangle(corner_radius=0.08, width=0.48, height=0.48, stroke_color=PURPLE, fill_color=PURPLE, fill_opacity=0.92)
        tag_b = RoundedRectangle(corner_radius=0.08, width=0.48, height=0.48, stroke_color=TEXT, fill_color=CREAM, fill_opacity=0.92)
        tx = T("×", size=28, color=TEXT, weight=BOLD)
        pair_row = VGroup(tag_a, tx, tag_b).arrange(RIGHT, buff=0.12)
        pod = Ellipse(width=1.15, height=0.56, stroke_color=TEXT, stroke_width=2.6, fill_color=BG, fill_opacity=0.92)
        pq = T("?", size=30, color=TEAL, weight=BOLD).move_to(pod)
        field_icon = VGroup(pair_row, VGroup(pod, pq)).arrange(DOWN, buff=0.25).move_to([4.8, 0.25, 0])
        field_lbl = T("field biologist", size=26, color=TEXT, weight=BOLD).move_to([4.8, -1.35, 0])

        self.at("plant breeders")
        self.play(FadeIn(wheat_icon, scale=0.85), FadeIn(wheat_lbl), run_time=0.55)

        self.at("geneticists")
        self.play(FadeIn(gen_icon, scale=0.85), FadeIn(gen_lbl), run_time=0.55)

        self.at("field biologists")
        self.play(FadeIn(field_icon, scale=0.85), FadeIn(field_lbl), run_time=0.55)

        self.finish()


# ================================================================== S06 COL CHI-SQUARE
class S06ColChisquare(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        plot = build_count_plot(origin=(-5.0, -1.45, 0), width=4.9, height=3.25, max_val=95.0)
        tick_p = plot["make_tick"](plot["px"], 75, "expected (3:1)", side=UP)
        tick_c = plot["make_tick"](plot["cx"], 25, None)
        self.add(plot["group"], tick_p, tick_c)

        rng = np.random.default_rng(7)
        batches = [(int(p), 100 - int(p)) for p in rng.binomial(100, 0.75, size=3)]
        pv = ValueTracker(0.0)
        cv = ValueTracker(0.0)
        bar_p = plot["live_bar"](plot["px"], pv, PURPLE)
        bar_c = plot["live_bar"](plot["cx"], cv, CREAM)
        obs_lbl = T("observed", size=26, color=TEXT).move_to([(plot["px"] + plot["cx"]) / 2, -2.2, 0])
        self.add(bar_p, bar_c, obs_lbl)

        self.at("chance scatters counts")
        hop_badge(self, badge, 2, run_time=0.6)
        batch_tag = T("new batch", size=26, color=GOLD, weight=BOLD).move_to([plot["ox"] + plot["w"] + 1.0, 0.85, 0])
        for i, (bp, bc) in enumerate(batches):
            if i == 0:
                self.play(FadeIn(batch_tag), pv.animate.set_value(bp), cv.animate.set_value(bc), run_time=0.55)
            else:
                self.play(pv.animate.set_value(bp), cv.animate.set_value(bc), run_time=0.55)

        self.at("chi")
        self.play(FadeOut(batch_tag), run_time=0.25)
        form = chi_formula(size=28).move_to([1.3, 2.72, 0])
        p_lhs, p_sum, p_num, p_div = form.parts_map
        self.play(FadeIn(p_lhs), run_time=0.35)

        self.at("for each color class")
        classes_lbl = T("classes", size=26, color=TEXT, weight=BOLD).move_to([(plot["px"] + plot["cx"]) / 2, -2.2, 0])
        self.play(swap(obs_lbl, classes_lbl, run_time=0.45))

        self.at("square observed")
        self.play(FadeIn(p_num), run_time=0.5)

        self.at("divide by expected")
        self.play(FadeIn(p_div), run_time=0.45)

        self.at("then add")
        self.play(FadeIn(p_sum), run_time=0.35)

        self.at("averages classes minus")
        score = build_score_line(left_x=0.85, right_x=5.85, y=-0.95, avg_label="average: classes − 1")
        self.play(Create(score.line), Create(score.tick), FadeIn(score.avg_label), run_time=0.75)

        self.at("far above")
        doubt_arrow = Arrow([score.avg_x + 0.35, score.y + 0.45, 0], [score.right_x - 0.1, score.y + 0.45, 0],
                            color=TEXT, stroke_width=4.2, buff=0)
        doubt_lbl = T("more doubt", size=26, color=TEXT, weight=BOLD).next_to(doubt_arrow, UP, buff=0.10)
        self.play(GrowArrow(doubt_arrow), FadeIn(doubt_lbl), run_time=0.65)

        self.finish()


# ================================================================== S07 COL PREDICT
def _predict_base():
    """Shared static layout builder for S07, S08 (PredictPause), and S09."""
    badge = level_badge(2)
    tag = scope_tag("schematic")
    form = chi_formula(size=28).move_to([1.3, 2.75, 0])
    plot = build_count_plot(origin=(-5.0, -1.75, 0), width=4.8, height=3.60, max_val=88.0)
    sample_lbl = T("n = 100 offspring", size=24, color=TEXT).move_to([plot["ox"] + 2.4, plot["oy"] + plot["h"] + 0.30, 0])
    tick_p = plot["make_tick"](plot["px"], 75, "3/4 × 100 = 75", side=RIGHT)
    tick_c = plot["make_tick"](plot["cx"], 25, "1/4 × 100 = 25", side=RIGHT)
    bar_p = plot["make_bar"](plot["px"], 70, PURPLE)
    bar_c = plot["make_bar"](plot["cx"], 30, CREAM)
    num_p = M("70", size=24, color=PURPLE).move_to([plot["px"], plot["oy"] - 0.72, 0])
    num_c = M("30", size=24, color=CREAM).move_to([plot["cx"], plot["oy"] - 0.72, 0])
    score = build_score_line(left_x=1.25, right_x=6.05, y=-1.72, avg_label="average: 2 − 1 = 1")
    q_box = RoundedRectangle(corner_radius=0.14, width=5.0, height=1.02, stroke_color=TEXT, stroke_width=2.8,
                             fill_color=BG, fill_opacity=0.92).move_to([3.65, 1.10, 0])
    q_txt = T("Break 3:1, or fit chance?", size=28, color=TEXT, weight=BOLD).move_to(q_box)
    q_card = VGroup(q_box, q_txt)
    return badge, tag, form, plot, sample_lbl, tick_p, tick_c, bar_p, bar_c, num_p, num_c, score, q_card


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        form = chi_formula(size=28).move_to([1.3, 2.75, 0])
        plot = build_count_plot(origin=(-5.0, -1.75, 0), width=4.8, height=3.60, max_val=88.0)
        sample_lbl = T("n = 100 offspring", size=24, color=TEXT).move_to([plot["ox"] + 2.4, plot["oy"] + plot["h"] + 0.30, 0])
        self.add(badge, tag, form, plot["group"])
        self.play(FadeIn(sample_lbl), run_time=0.4)

        self.at("quarters predicts")
        tick_p = plot["make_tick"](plot["px"], 75, "3/4 × 100 = 75", side=RIGHT)
        self.play(Create(tick_p[0]), FadeIn(tick_p[1]), run_time=0.55)

        self.at("quarter")
        tick_c = plot["make_tick"](plot["cx"], 25, "1/4 × 100 = 25", side=RIGHT)
        self.play(Create(tick_c[0]), FadeIn(tick_c[1]), run_time=0.55)

        pv = ValueTracker(0.0)
        cv = ValueTracker(0.0)
        bar_p = plot["live_bar"](plot["px"], pv, PURPLE)
        bar_c = plot["live_bar"](plot["cx"], cv, CREAM)
        num_p = plot["live_inside_val"](plot["px"], pv, PURPLE)
        num_c = plot["live_inside_val"](plot["cx"], cv, CREAM)
        self.add(bar_p, bar_c, num_p, num_c)

        self.at("count 70 purple")
        self.play(pv.animate.set_value(70), run_time=0.8)

        self.at("30 white")
        self.play(cv.animate.set_value(30), run_time=0.8)

        score = build_score_line(left_x=1.25, right_x=6.05, y=-1.72, avg_label="average: 2 − 1 = 1")
        self.play(Create(score.line), Create(score.tick), FadeIn(score.avg_label), run_time=0.55)

        self.at("do those misses")
        q_box = RoundedRectangle(corner_radius=0.14, width=5.0, height=1.02, stroke_color=TEXT, stroke_width=2.8,
                                 fill_color=BG, fill_opacity=0.92).move_to([3.65, 1.10, 0])
        q_txt = T("Break 3:1, or fit chance?", size=28, color=TEXT, weight=BOLD).move_to(q_box)
        self.play(FadeIn(q_box), FadeIn(q_txt), run_time=0.5)

        self.finish()


# ================================================================== S08 PAUSE
class S08Pause(PredictPause):
    QUESTION = ""
    OPTIONS = ()
    SECONDS = 4.5
    RING_AT = (5.85, -2.55, 0)

    def backdrop(self):
        badge, tag, form, plot, sample_lbl, tick_p, tick_c, bar_p, bar_c, num_p, num_c, score, q_card = _predict_base()
        return VGroup(tag, form, plot["group"], sample_lbl, bar_p, bar_c, num_p, num_c, tick_p, tick_c, score, q_card)


# ================================================================== S09 COL ANSWER
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge, tag, form, plot, sample_lbl, tick_p, tick_c, bar_p, bar_c, num_p, num_c, score, q_card = _predict_base()
        self.add(badge, tag, form, plot["group"], sample_lbl, bar_p, bar_c, num_p, num_c, tick_p, tick_c, score, q_card)

        # Highlight 5-unit gaps on both bars
        self.at("misses by 5")
        gap_p = Line([plot["px"] - plot["bw"] * 0.65, plot["y_of"](70), 0],
                     [plot["px"] - plot["bw"] * 0.65, plot["y_of"](75), 0], color=GOLD, stroke_width=5.5)
        gap_c = Line([plot["cx"] - plot["bw"] * 0.65, plot["y_of"](25), 0],
                     [plot["cx"] - plot["bw"] * 0.65, plot["y_of"](30), 0], color=GOLD, stroke_width=5.5)
        self.play(Create(gap_p), Create(gap_c), run_time=0.55)

        self.at("squared is 25")
        sq_lbl = M("5² = 25", size=28, color=TEXT).move_to([3.65, 1.98, 0])
        self.play(FadeIn(sq_lbl), Indicate(gap_p, color=GOLD), Indicate(gap_c, color=GOLD), run_time=0.65)

        # Computed chi-square terms cleanly stacked with live accumulating score marker
        unit = (score.right_x - score.left_x) * 0.34
        chi_t = ValueTracker(0.0)
        # Align avg_x with 1.0 on this same scale
        score_origin_x = score.avg_x - unit
        chi_dot = always_redraw(lambda: Dot([score_origin_x + chi_t.get_value() * unit, score.y, 0], radius=0.11, color=TEXT))

        self.at("25 over 75")
        t1 = M("25 / 75 ≈ 0.33", size=26, color=PURPLE).move_to([3.65, 0.22, 0])
        self.add(chi_dot)
        self.play(
            FadeIn(t1, shift=UP * 0.08),
            Indicate(bar_p, color=PURPLE, scale_factor=1.04),
            chi_t.animate.set_value(25.0 / 75.0),
            run_time=1.4,
        )

        self.at("25 over 25")
        t2 = M("+ 25 / 25 = 1", size=26, color=CREAM).move_to([3.65, -0.26, 0])
        self.play(
            FadeIn(t2, shift=UP * 0.08),
            Indicate(bar_c, color=CREAM, scale_factor=1.04),
            chi_t.animate.set_value(25.0 / 75.0 + 1.0),
            run_time=1.4,
        )

        self.at("they add to")
        t_sum = M("= 1.33", size=30, color=TEXT).move_to([3.65, -0.78, 0])
        self.play(FadeIn(t_sum, shift=UP * 0.08), run_time=0.6)

        self.at("near 2")
        dot_lbl = M("1.33", size=22, color=TEXT).next_to([score_origin_x + (4.0 / 3.0) * unit, score.y, 0], UP, buff=0.14)
        self.play(FadeIn(dot_lbl), run_time=0.45)

        self.at("that fits chance")
        ans_box = RoundedRectangle(corner_radius=0.14, width=5.0, height=1.02, stroke_color=TEXT, stroke_width=2.8,
                                   fill_color=BG, fill_opacity=0.92).move_to([3.65, 1.10, 0])
        ans_txt = T("Fits chance", size=30, color=TEXT, weight=BOLD).move_to(ans_box)
        self.play(swap(q_card, VGroup(ans_box, ans_txt), run_time=0.6))

        self.at("never proves")
        note = T("not proof of 3:1", size=24, color=TEXT).move_to([3.65, -2.85, 0])
        self.play(FadeIn(note), run_time=0.5)

        self.finish()


# ================================================================== S10 GRAD CONTROLS
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # Panel 1: no-pollen control
        p1_head = T("no-pollen control", size=32, color=TEXT, weight=BOLD).move_to([0.2, 2.15, 0])
        stripped = blossom(PURPLE, radius=0.90, with_stem=True).move_to([-2.55, -0.1, 0])
        bag = RoundedRectangle(corner_radius=0.58, width=2.55, height=2.75, stroke_color=TEXT, stroke_width=2.6,
                               fill_color=TEXT, fill_opacity=0.06).move_to([-2.55, 0.0, 0])
        bag_lbl = T("isolated, no pollen", size=24, color=TEXT).move_to([-2.55, -2.25, 0])
        arr = Arrow([-1.05, 0.0, 0], [0.95, 0.0, 0], color=TEXT, stroke_width=4.4, buff=0)
        pod = Ellipse(width=2.35, height=1.20, stroke_color=TEXT, stroke_width=3.2, fill_color=BG, fill_opacity=0.9).move_to([2.45, 0.0, 0])
        exp_lbl = T("0 seeds", size=28, color=TEAL, weight=BOLD).next_to(pod, DOWN, buff=0.28)

        self.at("stripped flower")
        self.play(FadeIn(p1_head), FadeIn(stripped), FadeIn(bag), FadeIn(bag_lbl), run_time=0.65)
        self.at("set no seeds")
        self.play(GrowArrow(arr), FadeIn(pod), FadeIn(exp_lbl), run_time=0.6)

        self.at("seeds point to stray")
        seeds = VGroup(*[
            DashedVMobject(Ellipse(width=0.38, height=0.24, stroke_color=CORAL, stroke_width=3.0)).move_to(pt)
            for pt in ([1.95, 0.16, 0], [2.48, -0.18, 0], [2.98, 0.14, 0])
        ])
        unexp_lbl = T("unexpected seeds", size=26, color=CORAL, weight=BOLD).next_to(pod, UP, buff=0.28)
        self.play(FadeOut(exp_lbl), FadeIn(seeds), FadeIn(unexp_lbl), run_time=0.6)

        # Panel 2: reciprocal cross
        self.at("reciprocal cross")
        self.play(
            FadeOut(p1_head), FadeOut(stripped), FadeOut(bag), FadeOut(bag_lbl),
            FadeOut(arr), FadeOut(pod), FadeOut(seeds), FadeOut(unexp_lbl),
            run_time=0.35,
        )
        p2_head = T("reciprocal cross", size=32, color=TEXT, weight=BOLD).move_to([0.2, 2.25, 0])

        def rec_parent(x, y, col, sym, lbl_txt):
            b = blossom(col, 0.50).move_to([x, y, 0])
            ch = VGroup(allele_chip(sym, col, 0.22, 22), allele_chip(sym, col, 0.22, 22)).arrange(RIGHT, buff=0.08).next_to(b, UP, buff=0.14)
            lbl = T(lbl_txt, size=22, color=TEXT).next_to(b, DOWN, buff=0.14)
            return VGroup(b, ch, lbl)

        r1_y = 0.72
        r1_l = rec_parent(-3.8, r1_y, PURPLE, "P", "egg parent")
        r1_r = rec_parent(-0.7, r1_y, CREAM, "p", "pollen parent")
        r1_pollen = Arrow([-1.55, r1_y + 0.18, 0], [-2.95, r1_y + 0.18, 0], color=GOLD, stroke_width=4.0, buff=0)
        r1_arr = Arrow([0.35, r1_y, 0], [1.65, r1_y, 0], color=TEXT, stroke_width=3.8, buff=0)
        r1_out = blossom(PURPLE, 0.54).move_to([2.45, r1_y, 0])
        r1_out_lbl = T("Pp, all purple", size=24, color=TEAL, weight=BOLD).next_to(r1_out, RIGHT, buff=0.22)

        r2_y = -1.45
        r2_l = rec_parent(-3.8, r2_y, CREAM, "p", "egg parent")
        r2_r = rec_parent(-0.7, r2_y, PURPLE, "P", "pollen parent")
        r2_pollen = Arrow([-1.55, r2_y + 0.18, 0], [-2.95, r2_y + 0.18, 0], color=GOLD, stroke_width=4.0, buff=0)
        r2_arr = Arrow([0.35, r2_y, 0], [1.65, r2_y, 0], color=TEXT, stroke_width=3.8, buff=0)
        r2_out = blossom(PURPLE, 0.54).move_to([2.45, r2_y, 0])
        r2_out_lbl = T("Pp, all purple", size=24, color=TEAL, weight=BOLD).next_to(r2_out, RIGHT, buff=0.22)

        self.play(
            FadeIn(p2_head),
            FadeIn(r1_l), FadeIn(r1_r), GrowArrow(r1_pollen),
            FadeIn(r1_arr), FadeIn(r1_out), FadeIn(r1_out_lbl),
            run_time=0.75,
        )
        self.at("swaps mother")
        self.play(
            FadeIn(r2_l), FadeIn(r2_r), GrowArrow(r2_pollen),
            FadeIn(r2_arr), FadeIn(r2_out), FadeIn(r2_out_lbl),
            run_time=0.75,
        )

        self.at("results should match")
        eq_sign = T("=", size=48, color=TEAL, weight=BOLD).move_to([2.45, -0.35, 0])
        self.play(FadeIn(eq_sign), Indicate(r1_out, color=TEAL), Indicate(r2_out, color=TEAL), run_time=0.65)

        self.at("if not")
        diff_ring = DashedVMobject(Circle(radius=0.72, stroke_color=CORAL, stroke_width=3.8)).move_to(r2_out)
        diff_lbl = T("if results differ", size=24, color=CORAL, weight=BOLD).next_to(diff_ring, DOWN, buff=0.14)
        self.play(
            FadeOut(eq_sign),
            FadeOut(r2_out_lbl),
            Create(diff_ring),
            FadeIn(diff_lbl),
            run_time=0.65,
        )

        self.finish()


# ================================================================== S11 GRAD LIMITS
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        plot = build_count_plot(origin=(-5.0, -1.65, 0), width=4.4, height=3.2, max_val=95.0)
        tick_p = plot["make_tick"](plot["px"], 75, "75", side=RIGHT)
        tick_c = plot["make_tick"](plot["cx"], 25, "25", side=RIGHT)
        pv = ValueTracker(0.0)
        cv = ValueTracker(0.0)
        bar_p = plot["live_bar"](plot["px"], pv, PURPLE)
        bar_c = plot["live_bar"](plot["cx"], cv, CREAM)
        self.add(plot["group"], bar_p, bar_c, tick_p, tick_c)
        self.play(pv.animate.set_value(70.0), cv.animate.set_value(30.0), run_time=0.85)

        self.at("ratio set")
        lim1 = T("Ratio set first", size=28, color=TEXT, weight=BOLD).move_to([2.85, 2.35, 0])
        self.play(FadeIn(lim1, shift=UP * 0.1), run_time=0.5)

        self.at("five or more")
        lim2 = T("About 5+ expected/class", size=26, color=TEXT).move_to([2.85, 1.72, 0])
        self.play(FadeIn(lim2, shift=UP * 0.1), run_time=0.5)

        self.at("broken ratio can be biology")
        bio = T("biology, not error", size=28, color=TEXT, weight=BOLD).move_to([2.85, 1.08, 0])
        self.play(FadeIn(bio, shift=UP * 0.1), run_time=0.5)

        self.at("dies early")
        copy_ox = 0.90
        c_plot = build_count_plot(origin=(copy_ox, -1.65, 0), width=3.95, height=2.15, max_val=95.0)
        ct_p = c_plot["make_tick"](c_plot["px"], 75, None)
        ct_c = c_plot["make_tick"](c_plot["cx"], 25, None)
        copy_v = ValueTracker(70.0)
        cb_p = c_plot["live_bar"](c_plot["px"], copy_v, PURPLE)
        cb_c = c_plot["make_bar"](c_plot["cx"], 30, CREAM)
        unseq_lbl = T("unequal survival", size=24, color=CORAL, weight=BOLD).move_to([copy_ox + 1.98, -2.55, 0])
        self.play(
            FadeIn(c_plot["group"]), FadeIn(ct_p), FadeIn(ct_c),
            FadeIn(cb_p), FadeIn(cb_c), FadeIn(unseq_lbl),
            run_time=0.5,
        )
        loss_chips = VGroup(*[
            Dot(radius=0.10, color=CORAL).move_to([c_plot["px"] + dx, c_plot["y_of"](64) + dy, 0])
            for dx, dy in [(-0.24, 0.12), (0.0, 0.0), (0.24, 0.16), (-0.10, -0.15)]
        ])
        self.play(FadeIn(loss_chips), run_time=0.25)
        self.play(loss_chips.animate.shift(DOWN * 0.25).set_opacity(0.0), run_time=0.6)

        self.at("counts shift")
        self.play(copy_v.animate.set_value(42.0), run_time=0.75)

        self.finish()


# ================================================================== S12 GRAD ENABLED
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # 1. Chromosome bar with spaced gene bands -> 'gene mapping'
        chrom = RoundedRectangle(corner_radius=0.30, width=0.76, height=3.0, stroke_color=TEXT, stroke_width=3.0,
                                 fill_color=BG, fill_opacity=0.92)
        bands = VGroup(*[
            Rectangle(width=0.70, height=0.22, stroke_width=0, fill_color=col, fill_opacity=0.92).move_to([0, y, 0])
            for y, col in [(0.88, PURPLE), (0.12, TEAL), (-0.75, CREAM)]
        ])
        g1 = VGroup(chrom, bands).move_to([-3.95, 0.1, 0])
        l1 = T("gene mapping", size=28, color=TEXT, weight=BOLD).move_to([-3.95, -1.95, 0])

        # 2. Two mutation cards beside a paired-test card -> 'complementation testing'
        m_a = RoundedRectangle(corner_radius=0.1, width=0.86, height=1.22, stroke_color=TEXT, stroke_width=2.6, fill_color=BG, fill_opacity=0.92)
        m_b = RoundedRectangle(corner_radius=0.1, width=0.86, height=1.22, stroke_color=TEXT, stroke_width=2.6, fill_color=BG, fill_opacity=0.92)
        pair_card = RoundedRectangle(corner_radius=0.1, width=1.15, height=1.45, stroke_color=TEAL, stroke_width=3.0, fill_color=BG, fill_opacity=0.92)
        g2 = VGroup(VGroup(m_a, m_b).arrange(DOWN, buff=0.20), pair_card).arrange(RIGHT, buff=0.32).move_to([0.0, 0.1, 0])
        l2 = T("complementation testing", size=26, color=TEXT, weight=BOLD).move_to([0.0, -1.95, 0])

        # 3. Allele-pair chip beside a crossed-out seed -> 'lethal alleles'
        pair_chip = VGroup(
            allele_chip("p", CREAM, 0.28, 24),
            allele_chip("p", CREAM, 0.28, 24),
        ).arrange(RIGHT, buff=0.14)
        seed = Ellipse(width=1.15, height=0.68, stroke_color=CORAL, stroke_width=3.0, fill_color=BG, fill_opacity=0.92)
        x_over = VGroup(
            Line(seed.get_corner(DL) + UR * 0.06, seed.get_corner(UR) + DL * 0.06, color=CORAL, stroke_width=4.0),
            Line(seed.get_corner(UL) + DR * 0.06, seed.get_corner(DR) + UL * 0.06, color=CORAL, stroke_width=4.0),
        )
        g3 = VGroup(pair_chip, VGroup(seed, x_over)).arrange(RIGHT, buff=0.38).move_to([4.15, 0.1, 0])
        l3 = T("lethal alleles", size=28, color=TEXT, weight=BOLD).move_to([4.15, -1.95, 0])

        self.at("mapping genes")
        self.play(FadeIn(g1, scale=0.85), FadeIn(l1), run_time=0.6)

        self.at("complementation")
        self.play(FadeIn(g2, scale=0.85), FadeIn(l2), run_time=0.6)

        self.at("lethal alleles")
        self.play(FadeIn(g3, scale=0.85), FadeIn(l3), run_time=0.6)

        self.finish()


# ================================================================== S13 CLOSE
class S13Close(SpokenScene):
    def construct(self):
        tag = scope_tag("schematic")
        self.add(tag)

        lad = HopLadder(
            [{"level": name} for name in LEVEL_NAMES],
            here=3,
            x=-5.65,
            y_bottom=-2.65,
            spacing=1.55,
            text_w=5.8,
            hex_h=0.78,
            level_size=22,
            title_size=23,
            note_size=22,
        )
        badge = level_badge(3)
        self.add(badge)

        def pp_par(x, y):
            b = blossom(PURPLE, radius=0.50).move_to([x, y, 0])
            ch = VGroup(allele_chip("P", PURPLE, 0.22, 22), allele_chip("p", CREAM, 0.22, 22)).arrange(RIGHT, buff=0.08).next_to(b, UP, buff=0.14)
            return VGroup(b, ch)

        r_par = VGroup(
            pp_par(2.75, 1.85),
            cross_mark(size=32, color=TEXT).move_to([3.80, 1.85, 0]),
            pp_par(4.85, 1.85),
        )
        cplot = build_count_plot(origin=(1.80, -2.05, 0), width=4.05, height=2.75, max_val=95.0)
        tp = cplot["make_tick"](cplot["px"], 75, "75", side=RIGHT)
        tc = cplot["make_tick"](cplot["cx"], 25, "25", side=RIGHT)
        bp = cplot["make_bar"](cplot["px"], 70, PURPLE)
        bc = cplot["make_bar"](cplot["cx"], 30, CREAM)
        right_fig = VGroup(r_par, cplot["group"], bp, bc, tp, tc)

        self.at("controlled")
        row0 = lad.fill(0, RUNG_TITLES[0])
        self.play(ReplacementTransform(badge, lad), FadeIn(right_fig), FadeIn(row0, shift=RIGHT * 0.12), run_time=0.65)

        cues = ["reveal", "traits", "inherited"]
        for i, cue in enumerate(cues, start=1):
            self.at(cue)
            row = lad.fill(i, RUNG_TITLES[i])
            self.play(FadeIn(row, shift=RIGHT * 0.12), run_time=0.35)

        self.finish()


# ================================================================== S14 END
class S14End(EndCard):
    LINE = "Controlled crosses reveal how traits are inherited\nby testing offspring counts against predictions."
