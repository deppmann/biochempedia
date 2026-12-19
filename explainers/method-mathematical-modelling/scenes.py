# ==============================================================================
# COLOUR MAP (one color per concept, kept across the entire film):
#   WHITE  (#FFFFFF) - illustrative/observed counts and observed plot dots
#   GRAY   (#9AA5B1) - schematic cells inside dishes
#   TEAL   (#3FB8C0) - doubling model (Next count = 2 x current count)
#   ORANGE (#E68A2E) - constant-gain model (Next count = current count + 4)
#   GOLD   (#D4A843) - level badge active rung, Hex accents, questions, timer
#   TEXT   (#ECEFF4) - rails, rungs, equations, neutral headings & labels
#
# ONE WORLD CARRIED:
#   A schematic top-down culture dish of GRAY cells evolves from a single
#   growing dish into a what-if calculator, then into competing TEAL (x2) and
#   ORANGE (+4) equation strips and a day-vs-cells Plot, and finally returns
#   beside the expanded four-rung HopLadder.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
#   s00_g7_hook        - One GRAY cell pinches and splits into two daughters;
#                        a dashed arrow leads to a future dish outline with "?".
#   s02_g7_model       - Cells flow into a calculator's Input slot, an
#                        unspecified rule tile slides into Rule, a progress bar
#                        runs, and a "?" output tile moves beside "Later count".
#   s03_hs_assumptions - Hex hops 0->1; Start (4) & Day 1 (8) snapshots appear;
#                        4 cells divide into 8 inside the TEAL strip, then
#                        simplify to identical dots.
#   s04_hs_equation    - A dividing pair becomes "x 2"; WHITE 4 passes through
#                        giving 4 x 2 = 8 (computed) with an 8-cell snapshot,
#                        then 8 loops back to Input for repetition.
#   s05_hs_careers     - Three live schematic sketches build one per clause:
#                        connected infection nodes spreading, a voltage spike
#                        trace, and a rising population curve.
#   s06_col_alternate  - Hex hops 1->2; ORANGE (+4) strip enters with schematic
#                        food icon; 4 + 4 = 8 builds; snapshots morph into the
#                        count-vs-time Plot with coincident (0,4) & (1,8) dots.
#   s07_col_predict    - Shared (1,8) ring pulses; vertical time cursor advances
#                        from day 1 to day 2; question card asks which predicts
#                        more with no day-2 mark shown.
#   s09_col_answer     - TEAL strip computes 8 x 2 = 16 as 8 cells divide to 16
#                        and dot travels to (2,16); ORANGE computes 8 + 4 = 12
#                        with static 12-dot dish and dot traveling to (2,12).
#   s10_grad_test      - Hex hops 2->3; 3 replicate 4-cell dishes appear; both
#                        rules lock; seeded cluster of 5 WHITE day-2 dots
#                        appears near 12 and gap to TEAL 16 is bracketed.
#   s11_grad_limit     - Counter tracks live cell count from 8: 5 divisions (+5)
#                        and 1 death (-1) reach 12; reset to 8 and 4 divisions
#                        (+4) reach 12; GOLD ring tracks one dividing cell.
#   s12_grad_enabled   - Three live schematic traces build one per clause:
#                        nerve impulse spike, steep sigmoid response curve, and
#                        two competing population traces.
#   s13_close          - Corner badge expands into full 4-rung HopLadder filling
#                        each rung on cue; compact model panel morphs into the
#                        final comparison plot beside the opening dish.
# ==============================================================================
from bp_parts import *
from bp_ladder import HopLadder

WHITE = "#FFFFFF"
GRAY = "#9AA5B1"
ORANGE = "#E68A2E"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ shared helpers
def level_badge(level_index, x=-5.88, y_bottom=2.08, spacing=0.38, hex_h=0.48):
    """Mini hop ladder in the top-left safe zone (x -6.3..-3.6, y 1.9..3.5).
    Exact same size and place in every spoken scene after the title card."""
    half = 0.24
    rung_y = lambda i: y_bottom + i * spacing
    top = rung_y(3)
    rails = VGroup(
        Line([x - half, y_bottom - 0.14, 0], [x - half, top + 0.32, 0], color=TEXT, stroke_width=3),
        Line([x + half, y_bottom - 0.14, 0], [x + half, top + 0.32, 0], color=TEXT, stroke_width=3),
    )
    rungs = VGroup(*[
        Line([x - half, rung_y(i), 0], [x + half, rung_y(i), 0], color=TEXT, stroke_width=4)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([x - half * 0.85, rung_y(level_index), 0],
                [x + half * 0.85, rung_y(level_index), 0], color=GOLD, stroke_width=4)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True
    hx = hex_mascot(hex_h)
    hx.move_to([x, rung_y(level_index) + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True
    name = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    name.move_to([x + half + 0.26, rung_y(level_index) + 0.02, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold, hx, name)
    g.rails, g.rungs, g.gold, g.hex, g.name = rails, rungs, gold, hx, name
    g.rung_y = rung_y
    g.x = x
    g.half = half
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hop Hex up one rung on the badge, move gold, swap level name, single 1.3x pop."""
    ry = badge.rung_y(new_level)
    new_name = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_name.move_to([badge.x + badge.half + 0.26, ry + 0.02, 0], aligned_edge=LEFT)
    target_hex = np.array([badge.x, ry + badge.hex.height / 2 + 0.03, 0])
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to([badge.x, ry, 0]),
        swap(badge.name, new_name, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.name = new_name
    scene.play(badge.hex.animate.scale(1.3), run_time=0.14, rate_func=smooth)
    scene.play(badge.hex.animate.scale(1 / 1.3), run_time=0.16, rate_func=smooth)


def cell_positions(n, radius=0.95, seed=7):
    """Deterministic positions of n cells neatly packed inside a circular dish."""
    if n == 4:
        return [np.array([dx, dy, 0]) * radius * 0.45 for dx, dy in [(-1, 0.7), (1, 0.8), (-0.8, -0.9), (1.0, -0.7)]]
    if n == 8:
        pts = [np.array([np.cos(a), np.sin(a), 0]) * radius * 0.62 for a in np.linspace(0.2, TAU + 0.2, 7, endpoint=False)]
        pts.append(np.array([0.0, 0.0, 0.0]))
        return pts
    if n == 12:
        pts = [np.array([np.cos(a), np.sin(a), 0]) * radius * 0.68 for a in np.linspace(0.1, TAU + 0.1, 9, endpoint=False)]
        pts += [np.array([np.cos(a), np.sin(a), 0]) * radius * 0.28 for a in np.linspace(0.5, TAU + 0.5, 3, endpoint=False)]
        return pts
    if n == 16:
        pts = [np.array([np.cos(a), np.sin(a), 0]) * radius * 0.72 for a in np.linspace(0.0, TAU, 11, endpoint=False)]
        pts += [np.array([np.cos(a), np.sin(a), 0]) * radius * 0.34 for a in np.linspace(0.3, TAU + 0.3, 5, endpoint=False)]
        return pts
    rng = np.random.default_rng(seed)
    pts = []
    for _ in range(n):
        r = radius * 0.68 * np.sqrt(rng.uniform(0.05, 1.0))
        a = rng.uniform(0, TAU)
        pts.append(np.array([r * np.cos(a), r * np.sin(a), 0]))
    return pts


def make_dish(n=4, radius=1.0, center=ORIGIN, rim_color=TEXT, cell_color=GRAY, cell_r=0.14,
              varied=False, fill_opacity=0.06, dashed=False):
    """Top-down schematic culture dish containing n GRAY cell dots."""
    c = np.array(center, dtype=float)
    outer = Circle(radius=radius, stroke_color=rim_color, stroke_width=3.5,
                   fill_color=rim_color, fill_opacity=fill_opacity).move_to(c)
    if dashed:
        outer = DashedVMobject(outer, num_dashes=28, dashed_ratio=0.55)
    cells = VGroup()
    if n > 0:
        rng = np.random.default_rng(11)
        for p in cell_positions(n, radius=radius):
            r = cell_r * (rng.uniform(0.82, 1.18) if varied else 1.0)
            op = rng.uniform(0.75, 1.0) if varied else 0.92
            d = Dot(c + p, radius=r, color=cell_color, fill_opacity=op)
            cells.add(d)
    g = VGroup(outer, cells)
    g.rim = outer
    g.cells = cells
    return g


def dish_tag(dish, text="schematic", size=22):
    t = T(text, size=size, color=TEXT)
    t.next_to(dish.rim, DOWN, buff=0.14)
    return t


def eq_strip(text, color, center, width=4.6, height=0.72, size=24):
    """Compact colored equation strip."""
    box = RoundedRectangle(corner_radius=0.12, width=width, height=height,
                           stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.12).move_to(center)
    lab = fit_text(text, max_w=width - 0.35, size=size, color=TEXT, min_size=22, max_lines=1, font=MONO)
    lab.move_to(box)
    g = VGroup(box, lab)
    g.box = box
    g.label = lab
    return g


def make_model_plot(box=(-5.9, 0.85, -2.0, 1.15), size=22, label_size=24):
    """Standard discrete day-vs-cells plot used in s06..s13."""
    P = Plot(
        box=box,
        xr=(-0.15, 2.25),
        yr=(0, 18.5),
        xticks=[(0, "0"), (1, "1"), (2, "2")],
        yticks=[(0, "0"), (4, "4"), (8, "8"), (12, "12"), (16, "16")],
        xlabel="day",
        ylabel="cells",
        color=TEXT,
        size=size,
        label_size=label_size,
    )
    return P


def coincident_dots(P, show_day2=False):
    """WHITE observed (schematic), TEAL doubling, and ORANGE +4 dots at exact coords."""
    g = VGroup()
    for d, y in [(0, 4), (1, 8)]:
        pt = P.pt(d, y)
        g.add(Circle(radius=0.22, color=TEAL, stroke_width=3.5).move_to(pt))
        g.add(Circle(radius=0.15, color=ORANGE, stroke_width=3.5).move_to(pt))
        g.add(Dot(pt, radius=0.075, color=WHITE))
    if show_day2:
        g.add(Dot(P.pt(2, 16), radius=0.11, color=TEAL, stroke_color=WHITE, stroke_width=2))
        g.add(Dot(P.pt(2, 12), radius=0.11, color=ORANGE, stroke_color=WHITE, stroke_width=2))
    return g


def padlock(center, color=GOLD, scale=1.0):
    shackle = Arc(radius=0.11 * scale, start_angle=0, angle=PI, stroke_color=color, stroke_width=3.5)
    body = RoundedRectangle(corner_radius=0.04 * scale, width=0.30 * scale, height=0.24 * scale,
                            fill_color=color, fill_opacity=0.95, stroke_color=color, stroke_width=1)
    shackle.next_to(body, UP, buff=-0.03 * scale)
    return VGroup(shackle, body).move_to(center)


# ------------------------------------------------------------------ s00 hook
class S00G7Hook(SpokenScene):
    def construct(self):
        dish = make_dish(n=4, radius=1.95, center=ORIGIN, rim_color=TEXT, cell_color=GRAY, cell_r=0.24, varied=True)
        stag = T("schematic", size=24, color=TEXT).next_to(dish.rim, DOWN, buff=0.22)
        self.play(FadeIn(dish), FadeIn(stag), run_time=self.beat(0.16))

        # One cell pinches and separates into two daughters on "cells is growing"
        self.at("cells is growing")
        parent = dish.cells[0]
        p_pos = parent.get_center().copy()
        d_left = Dot(p_pos, radius=0.22, color=GRAY, fill_opacity=0.95)
        d_right = Dot(p_pos, radius=0.22, color=GRAY, fill_opacity=0.95)
        self.play(parent.animate.stretch(1.45, 0).stretch(0.82, 1), run_time=0.9, rate_func=smooth)
        self.remove(parent)
        self.add(d_left, d_right)
        self.play(
            d_left.animate.move_to(p_pos + LEFT * 0.27),
            d_right.animate.move_to(p_pos + RIGHT * 0.27),
            run_time=0.9,
            rate_func=smooth,
        )

        # Slide dish left and reveal empty future dish outline with WHITE "?"
        self.at("how can scientists")
        now_group = VGroup(dish, d_left, d_right, stag)
        fut_center = np.array([2.95, 0.0, 0])
        fut_rim = DashedVMobject(
            Circle(radius=1.85, stroke_color=WHITE, stroke_width=3.5).move_to(fut_center),
            num_dashes=32, dashed_ratio=0.55,
        )
        qmark = T("?", size=96, color=WHITE, weight=BOLD).move_to(fut_center)
        later_lbl = T("later", size=28, color=WHITE).next_to(fut_rim, DOWN, buff=0.22)
        arrow = Arrow([-0.9, 0.0, 0], [0.95, 0.0, 0], color=WHITE, stroke_width=4, buff=0.08)

        self.play(
            now_group.animate.shift(LEFT * 2.95),
            run_time=0.75,
            rate_func=smooth,
        )
        self.play(Create(arrow), Create(fut_rim), FadeIn(qmark, scale=0.85), FadeIn(later_lbl), run_time=1.0)
        self.play(qmark.animate.scale(1.08), run_time=0.6, rate_func=there_and_back)
        self.finish()


# ------------------------------------------------------------------ s01 title
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Mathematical and Computational Models"


# ------------------------------------------------------------------ s02 model
class S02G7Model(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        dish = make_dish(n=4, radius=1.25, center=[-4.4, -0.35, 0], rim_color=TEXT, cell_color=GRAY, cell_r=0.16, varied=True)
        stag = dish_tag(dish, "schematic", size=22)
        self.add(badge, dish, stag)

        # Calculator silhouette grows at center on "what if calculators"
        self.at("what if calculators")
        calc_body = RoundedRectangle(corner_radius=0.22, width=3.5, height=3.8,
                                     stroke_color=TEXT, stroke_width=3.5,
                                     fill_color=TEXT, fill_opacity=0.06).move_to([0.0, -0.35, 0])
        in_slot = RoundedRectangle(corner_radius=0.10, width=2.85, height=0.82,
                                   stroke_color=WHITE, stroke_width=2.5,
                                   fill_color=BG, fill_opacity=0.95).move_to([0.0, 0.72, 0])
        in_lbl = T("input", size=22, color=WHITE).move_to(in_slot)
        rule_slot = DashedVMobject(
            RoundedRectangle(corner_radius=0.10, width=2.85, height=0.82,
                             stroke_color=GOLD, stroke_width=2.5).move_to([0.0, -0.35, 0]),
            num_dashes=26,
        )
        rule_lbl = T("rule", size=22, color=GOLD).move_to([0.0, -0.35, 0])
        out_slot = RoundedRectangle(corner_radius=0.10, width=2.85, height=0.82,
                                    stroke_color=TEXT, stroke_width=2.5,
                                    fill_color=BG, fill_opacity=0.95).move_to([0.0, -1.42, 0])
        out_lbl = T("output", size=22, color=TEXT).move_to(out_slot)
        calc_title = T("what-if calculator", size=26, color=GOLD, weight=BOLD).next_to(calc_body, UP, buff=0.18)
        self.play(Create(calc_body), FadeIn(calc_title), FadeIn(in_slot), FadeIn(in_lbl),
                  FadeIn(rule_slot), FadeIn(rule_lbl), FadeIn(out_slot), FadeIn(out_lbl), run_time=1.3)

        # Starting count flows from dish into Input slot (no numeric digit 4 yet!)
        self.at("enter a starting count")
        flow_dots = dish.cells.copy()
        flow_arrow = Arrow(dish.rim.get_right() + RIGHT * 0.08, in_slot.get_left() + LEFT * 0.08,
                           color=WHITE, stroke_width=3.5, buff=0.05)
        self.play(Create(flow_arrow), run_time=0.4)
        self.play(
            FadeOut(in_lbl),
            flow_dots.animate.scale(0.55).move_to(in_slot.get_center() + LEFT * 0.45),
            run_time=1.1,
            rate_func=smooth,
        )
        start_txt = T("start", size=22, color=WHITE).next_to(flow_dots, RIGHT, buff=0.22)
        self.play(FadeIn(start_txt), run_time=0.4)

        # Selectable rule tile slides into Rule slot (unspecified)
        self.at("choose rules")
        rule_tile = RoundedRectangle(corner_radius=0.10, width=2.72, height=0.72,
                                     stroke_color=GOLD, stroke_width=3,
                                     fill_color=GOLD, fill_opacity=0.18).move_to([0.0, -3.1, 0])
        tile_txt = T("rule: ?", size=24, color=GOLD, weight=BOLD).move_to(rule_tile)
        tile_grp = VGroup(rule_tile, tile_txt)
        self.play(FadeIn(tile_grp), FadeOut(rule_lbl), run_time=0.4)
        self.play(tile_grp.animate.move_to([0.0, -0.35, 0]), run_time=1.0, rate_func=smooth)

        # Model calculates: progress bar fills inside calculator, output "?" tile moves right
        self.at("calculates")
        bar_bg = Rectangle(width=2.4, height=0.16, stroke_color=TEXT, stroke_width=1.5,
                           fill_opacity=0.15).move_to([0.0, -0.90, 0])
        p = ValueTracker(0.01)
        bar_fill = always_redraw(lambda: Rectangle(
            width=max(0.02, 2.4 * p.get_value()), height=0.16,
            fill_color=GOLD, fill_opacity=0.9, stroke_width=0,
        ).align_to(bar_bg, LEFT).move_to([bar_bg.get_left()[0] + 1.2 * p.get_value(), -0.90, 0]))
        self.add(bar_bg, bar_fill)
        self.play(p.animate.set_value(1.0), run_time=1.3, rate_func=smooth)
        self.play(FadeOut(bar_bg), FadeOut(bar_fill), FadeOut(out_lbl), run_time=0.25)

        pred_tile = RoundedRectangle(corner_radius=0.12, width=1.1, height=0.72,
                                     stroke_color=WHITE, stroke_width=3,
                                     fill_color=WHITE, fill_opacity=0.14).move_to(out_slot)
        pred_q = T("?", size=38, color=WHITE, weight=BOLD).move_to(pred_tile)
        pred_grp = VGroup(pred_tile, pred_q)
        self.play(FadeIn(pred_grp, scale=0.8), run_time=0.4)
        self.play(pred_grp.animate.move_to([4.3, 0.95, 0]), run_time=0.9, rate_func=smooth)

        # Empty outline becomes clearly labeled "later count" comparison target
        self.at("check its answer")
        fut_dish = make_dish(n=0, radius=1.22, center=[4.3, -1.0, 0], rim_color=WHITE, dashed=True)
        fut_lbl = T("later count", size=26, color=WHITE).next_to(fut_dish.rim, DOWN, buff=0.16)
        cmp_arrow = DoubleArrow(pred_grp.get_bottom() + DOWN * 0.08, fut_dish.rim.get_top() + UP * 0.08,
                                color=GOLD, stroke_width=3.5, buff=0.04)
        self.play(Create(fut_dish.rim), FadeIn(fut_lbl), Create(cmp_arrow), run_time=1.1)
        self.finish()


# ------------------------------------------------------------------ s03 assumptions
class S03HsAssumptions(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge)

        # Hex hops Grade 7 -> High school right on "imagine counting four"
        self.at("imagine counting four")
        hop_badge(self, badge, 1, run_time=0.6)

        # Time track with two observed snapshots: Start (4) and After 1 day (8)
        track = Line([-3.4, 0.55, 0], [5.2, 0.55, 0], color=TEXT, stroke_width=3)
        t0_mark = Line([-1.65, 0.43, 0], [-1.65, 0.67, 0], color=WHITE, stroke_width=3.5)
        t1_mark = Line([3.15, 0.43, 0], [3.15, 0.67, 0], color=WHITE, stroke_width=3.5)
        self.play(Create(track), run_time=0.6)

        self.at("start")
        s_dish = make_dish(n=4, radius=0.86, center=[-1.65, 1.78, 0], rim_color=WHITE, cell_color=GRAY, cell_r=0.125, varied=True)
        s_lbl = T("Start", size=26, color=WHITE).next_to(t0_mark, DOWN, buff=0.10)
        s_num = M("4", size=34, color=WHITE, weight=BOLD).next_to(s_dish.rim, RIGHT, buff=0.22)
        obs_tag = T("schematic", size=22, color=TEXT).move_to([5.55, 2.35, 0])
        self.play(Create(t0_mark), FadeIn(s_dish), FadeIn(s_lbl), FadeIn(s_num), FadeIn(obs_tag), run_time=0.9)

        self.at("after a day")
        d1_dish = make_dish(n=8, radius=0.86, center=[3.15, 1.78, 0], rim_color=WHITE, cell_color=GRAY, cell_r=0.115, varied=True)
        d1_lbl = T("After 1 day", size=26, color=WHITE).next_to(t1_mark, DOWN, buff=0.10)
        d1_num = M("8", size=34, color=WHITE, weight=BOLD).next_to(d1_dish.rim, RIGHT, buff=0.22)
        self.play(Create(t1_mark), FadeIn(d1_dish), FadeIn(d1_lbl), FadeIn(d1_num), run_time=1.0)

        # TEAL model strip: 4 cells each divide into 2 in an imagined day
        self.at("suppose")
        strip = RoundedRectangle(corner_radius=0.16, width=10.8, height=2.25,
                                 stroke_color=TEAL, stroke_width=3.5,
                                 fill_color=TEAL, fill_opacity=0.08).move_to([0.0, -1.92, 0])
        self.play(Create(strip), run_time=0.7)

        xs = [-3.6, -1.2, 1.2, 3.6]
        rng = np.random.default_rng(19)
        parents = VGroup(*[
            Dot([x, -1.78, 0], radius=0.22 * rng.uniform(0.85, 1.15), color=GRAY,
                fill_opacity=rng.uniform(0.75, 1.0))
            for x in xs
        ])
        rule1 = T("Each divides daily", size=26, color=TEAL).move_to([-2.7, -2.65, 0])
        self.play(FadeIn(parents), FadeIn(rule1), run_time=0.7)

        # Animate all 4 cells pinching and dividing into 8 daughters
        daughters = VGroup()
        self.play(*[p.animate.stretch(1.4, 0).stretch(0.82, 1) for p in parents], run_time=0.9)
        for i, x in enumerate(xs):
            p = parents[i]
            r_base = p.height * 0.5
            a = Dot([x, -1.78, 0], radius=r_base * 0.92, color=GRAY, fill_opacity=p.fill_opacity)
            b = Dot([x, -1.78, 0], radius=r_base * 0.92, color=GRAY, fill_opacity=p.fill_opacity)
            daughters.add(a, b)
        self.remove(parents)
        self.add(daughters)
        anims = []
        for i, x in enumerate(xs):
            anims.append(daughters[2 * i].animate.move_to([x - 0.34, -1.78, 0]))
            anims.append(daughters[2 * i + 1].animate.move_to([x + 0.34, -1.78, 0]))
        self.play(*anims, run_time=1.0, rate_func=smooth)

        # All cells survive
        self.at("all cells survive")
        rule2 = T("All survive", size=26, color=TEAL).move_to([2.9, -2.65, 0])
        rings = VGroup(*[Circle(radius=0.28, stroke_color=TEAL, stroke_width=2.5).move_to(d) for d in daughters])
        self.play(Create(rings), FadeIn(rule2), run_time=1.3)

        # Label "Assumptions" ONLY on that word
        self.at("assumptions")
        assump_lbl = T("Assumptions", size=30, color=TEAL, weight=BOLD).next_to(strip, UP, buff=0.14)
        self.play(FadeIn(assump_lbl, shift=UP * 0.1), run_time=0.9)

        # Simplify cell outlines in TEAL strip to identical dots (snapshots stay unchanged)
        self.at("ignore differences")
        uniform = VGroup(*[
            Dot(d.get_center(), radius=0.19, color=GRAY, fill_opacity=0.95)
            for d in daughters
        ])
        self.play(Transform(daughters, uniform), FadeOut(rings), run_time=1.8, rate_func=smooth)
        self.finish()


# ------------------------------------------------------------------ s04 equation
class S04HsEquation(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = T("schematic", size=22, color=TEXT).move_to([5.4, 2.35, 0])
        self.add(badge, stag)

        # TEAL model strip carried at center
        strip = RoundedRectangle(corner_radius=0.18, width=11.0, height=3.2,
                                 stroke_color=TEAL, stroke_width=3.5,
                                 fill_color=TEAL, fill_opacity=0.07).move_to([0.0, 0.35, 0])
        pair = VGroup(Dot([-0.8, 0.65, 0], radius=0.24, color=GRAY),
                      Arrow([-0.42, 0.65, 0], [0.22, 0.65, 0], color=TEAL, stroke_width=3.5, buff=0.04),
                      Dot([0.62, 0.92, 0], radius=0.20, color=GRAY),
                      Dot([0.62, 0.38, 0], radius=0.20, color=GRAY))
        self.add(strip, pair)

        # Morph the single division pair into a TEAL "× 2" operator
        self.at("equation")
        op_box = RoundedRectangle(corner_radius=0.14, width=1.65, height=0.95,
                                  stroke_color=TEAL, stroke_width=4,
                                  fill_color=TEAL, fill_opacity=0.22).move_to([0.0, 0.55, 0])
        op_txt = M("× 2", size=38, color=TEAL, weight=BOLD).move_to(op_box)
        op_grp = VGroup(op_box, op_txt)
        self.play(ReplacementTransform(pair, op_grp), run_time=0.9)

        # Full equation rule builds on "doubles"
        self.at("doubles")
        eq_rule = VGroup(
            T("Next count  =", size=28, color=TEXT),
            M("2 ×", size=30, color=TEAL, weight=BOLD),
            T("current count", size=28, color=TEXT),
        ).arrange(RIGHT, buff=0.18).move_to([0.0, 1.42, 0])
        self.play(Write(eq_rule), run_time=1.2)

        # 4 × 2 = 8 part by part on spoken numbers
        self.at("four times two")
        n4 = M("4", size=46, color=WHITE, weight=BOLD).move_to([-2.4, 0.55, 0])
        arr1 = Arrow(n4.get_right() + RIGHT * 0.12, op_box.get_left() + LEFT * 0.12,
                     color=WHITE, stroke_width=3.5, buff=0.04)
        self.play(FadeIn(n4, scale=1.15), Create(arr1), run_time=0.45)
        self.play(op_box.animate.scale(1.12), run_time=0.25, rate_func=there_and_back)

        self.at("gives eight")
        arr2 = Arrow(op_box.get_right() + RIGHT * 0.12, [1.85, 0.55, 0],
                     color=TEAL, stroke_width=3.5, buff=0.04)
        n8 = M("8", size=46, color=WHITE, weight=BOLD).move_to([2.4, 0.55, 0])
        snap8 = make_dish(n=8, radius=0.68, center=[4.1, 0.55, 0], rim_color=TEAL, cell_color=GRAY, cell_r=0.10)
        self.play(Create(arr2), FadeIn(n8, scale=1.15), FadeIn(snap8), run_time=0.9)

        # Feedback loop arrow carries output 8 back toward input slot ("simulation")
        self.at("simulation")
        loop_arc = CurvedArrow([2.4, -0.22, 0], [-2.4, -0.22, 0], angle=-0.65, color=TEAL, stroke_width=4)
        token_path = ArcBetweenPoints([2.4, 0.08, 0], [-2.4, 0.08, 0], angle=-0.52)
        repeat_lbl = T("repeat rule", size=24, color=TEAL).move_to([0.0, -0.92, 0])
        token8 = M("8", size=32, color=TEAL, weight=BOLD).move_to([2.4, 0.08, 0])
        self.play(Create(loop_arc), FadeIn(repeat_lbl), run_time=0.75)
        self.play(MoveAlongPath(token8, token_path), run_time=1.45, rate_func=smooth)
        self.play(FadeOut(token8), run_time=0.2)

        # Small day 0 -> day 1 time cursor below
        track = Line([-3.4, -2.25, 0], [3.4, -2.25, 0], color=TEXT, stroke_width=3)
        t0 = T("day 0", size=24, color=TEXT).move_to([-2.4, -2.65, 0])
        t1 = T("day 1", size=24, color=TEXT).move_to([0.8, -2.65, 0])
        t2 = T("day 2", size=24, color=TEXT).move_to([3.0, -2.65, 0])
        cursor = Dot([-2.4, -2.25, 0], radius=0.14, color=TEAL)
        self.play(Create(track), FadeIn(t0), FadeIn(t1), FadeIn(t2), FadeIn(cursor), run_time=0.45)
        self.play(cursor.animate.move_to([0.8, -2.25, 0]), run_time=0.9, rate_func=smooth)
        self.finish()


# ------------------------------------------------------------------ s05 careers
class S05HsCareers(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        dish = make_dish(n=4, radius=0.82, center=[-4.9, -0.25, 0], rim_color=TEXT, cell_color=GRAY, cell_r=0.11)
        rule = eq_strip("2 × current", TEAL, center=[-4.9, -1.75, 0], width=2.45, height=0.62, size=22)
        stag = T("schematic", size=22, color=TEXT).move_to([5.4, -2.85, 0])
        self.add(badge, dish, rule, stag)

        # 1) Epidemiologist: connected dots with infection spreading
        self.at("epidemiologists")
        ec = np.array([-1.6, 0.0, 0])
        pts = [ec + np.array([dx, dy, 0]) for dx, dy in [(-0.7, 0.45), (0.0, 0.7), (0.7, 0.35), (-0.45, -0.45), (0.45, -0.4), (0.0, 0.05)]]
        edges = [(0, 5), (1, 5), (2, 5), (3, 5), (4, 5), (0, 1), (1, 2), (3, 4)]
        lines = VGroup(*[Line(pts[a], pts[b], color=TEXT, stroke_width=2.5) for a, b in edges])
        nodes = VGroup(*[Dot(p, radius=0.15, color=TEXT, fill_opacity=0.25, stroke_color=WHITE, stroke_width=2.5) for p in pts])
        e_lbl = T("Epidemiologist", size=26, color=WHITE).move_to([ec[0], -1.35, 0])
        self.play(Create(lines), FadeIn(nodes), FadeIn(e_lbl), run_time=0.5)
        self.play(nodes[5].animate.set_fill(WHITE, opacity=1.0), run_time=0.35)
        self.play(nodes[0].animate.set_fill(WHITE, opacity=1.0),
                  nodes[1].animate.set_fill(WHITE, opacity=1.0),
                  nodes[4].animate.set_fill(WHITE, opacity=1.0), run_time=0.55)
        epi = VGroup(lines, nodes, e_lbl)

        # 2) Neuroscientist: schematic voltage spike trace drawn live
        self.at("neuroscientists")
        nc = np.array([1.7, 0.0, 0])
        n_xs = np.linspace(-1.05, 1.05, 120)
        n_ys = 0.95 * np.exp(-((n_xs + 0.05) / 0.14) ** 2) - 0.30 * np.exp(-((n_xs - 0.18) / 0.22) ** 2) - 0.15
        spike_pts = [nc + np.array([x, y, 0]) for x, y in zip(n_xs, n_ys)]
        spike = VMobject(stroke_color=WHITE, stroke_width=4).set_points_as_corners(spike_pts)
        n_axis = Line(nc + [-1.1, -0.55, 0], nc + [1.1, -0.55, 0], color=TEXT, stroke_width=2.5)
        n_lbl = T("Neuroscientist", size=26, color=WHITE).move_to([nc[0], -1.35, 0])
        self.play(Create(n_axis), Create(spike), FadeIn(n_lbl), run_time=1.2)
        neuro = VGroup(n_axis, spike, n_lbl)

        # 3) Ecologist: schematic rising population curve drawn live
        self.at("ecologists")
        oc = np.array([4.9, 0.0, 0])
        o_xs = np.linspace(-1.0, 1.0, 80)
        o_ys = 1.15 / (1 + np.exp(-3.2 * (o_xs + 0.1))) - 0.52
        pop_pts = [oc + np.array([x, y, 0]) for x, y in zip(o_xs, o_ys)]
        pop = VMobject(stroke_color=WHITE, stroke_width=4).set_points_as_corners(pop_pts)
        o_axes = VGroup(
            Line(oc + [-1.05, -0.55, 0], oc + [1.05, -0.55, 0], color=TEXT, stroke_width=2.5),
            Line(oc + [-1.05, -0.55, 0], oc + [-1.05, 0.72, 0], color=TEXT, stroke_width=2.5),
        )
        o_lbl = T("Ecologist", size=26, color=WHITE).move_to([oc[0], -1.35, 0])
        self.play(Create(o_axes), Create(pop), FadeIn(o_lbl), run_time=1.2)
        eco = VGroup(o_axes, pop, o_lbl)

        # Clear three objects together as dish grows back toward center
        self.wait(0.35)
        self.play(FadeOut(epi), FadeOut(neuro), FadeOut(eco), FadeOut(rule),
                  dish.animate.scale(1.4).move_to([-2.0, -0.1, 0]), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ s06 alternate
class S06ColAlternate(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # Hex hops High school -> College on "a different model"
        self.at("a different model")
        hop_badge(self, badge, 2, run_time=0.6)

        # Show TEAL strip above and bring in ORANGE strip underneath
        teal_strip = eq_strip("Next = 2 × current", TEAL, center=[-0.2, 0.75, 0], width=5.6, height=0.82, size=26)
        orange_strip = eq_strip("Next = current + 4", ORANGE, center=[-0.2, -0.75, 0], width=5.6, height=0.82, size=26)
        s_dish = make_dish(n=4, radius=0.72, center=[4.2, 1.15, 0], rim_color=WHITE, cell_color=GRAY, cell_r=0.095)
        s_num = M("4", size=28, color=WHITE, weight=BOLD).next_to(s_dish.rim, DOWN, buff=0.08)
        d1_dish = make_dish(n=8, radius=0.72, center=[4.2, -0.75, 0], rim_color=WHITE, cell_color=GRAY, cell_r=0.09)
        d1_num = M("8", size=28, color=WHITE, weight=BOLD).next_to(d1_dish.rim, DOWN, buff=0.08)
        stag = T("schematic", size=22, color=TEXT).move_to([5.4, -2.55, 0])
        self.play(FadeIn(teal_strip), FadeIn(s_dish), FadeIn(s_num), FadeIn(d1_dish), FadeIn(d1_num), FadeIn(stag), run_time=0.6)
        self.play(FadeIn(orange_strip.box, shift=UP * 0.15), run_time=0.6)

        # Schematic food-supply icon only while the assumption is stated
        self.at("available food")
        bowl = Arc(radius=0.38, start_angle=PI, angle=PI, stroke_color=ORANGE, stroke_width=3.5)
        rim = Line([-0.38, 0, 0], [0.38, 0, 0], color=ORANGE, stroke_width=3)
        pellets = VGroup(*[Dot([dx, dy, 0], radius=0.06, color=ORANGE) for dx, dy in [(-0.16, 0.08), (0.0, 0.12), (0.16, 0.08)]])
        food_lbl = T("food", size=22, color=ORANGE).move_to([0, -0.58, 0])
        food_icon = VGroup(bowl, rim, pellets, food_lbl).move_to([-4.3, -0.75, 0])
        self.play(FadeIn(food_icon), run_time=0.6)

        # Build equation label on "adds four"
        self.at("adds four")
        self.play(Write(orange_strip.label), run_time=0.9)

        # Build 4 + 4 = 8 part by part
        self.at("four plus four")
        c4a = M("4", size=38, color=WHITE, weight=BOLD)
        cplus = M("+", size=38, color=ORANGE, weight=BOLD)
        c4b = M("4", size=38, color=ORANGE, weight=BOLD)
        ceq = M("=", size=38, color=TEXT)
        c8 = M("8", size=38, color=WHITE, weight=BOLD)
        calc = VGroup(c4a, cplus, c4b, ceq, c8).arrange(RIGHT, buff=0.20).move_to([-0.2, -1.95, 0])
        self.play(FadeIn(c4a), FadeIn(cplus), FadeIn(c4b), run_time=0.7)

        self.at("gives eight")
        self.play(FadeIn(ceq), FadeIn(c8, scale=1.15), run_time=0.55)

        # Clear food icon & snapshots; morph into large count-vs-time Plot
        self.at("both models match")
        P = make_model_plot()
        dots = coincident_dots(P, show_day2=False)
        t_eq_side = eq_strip("2 × current", TEAL, center=[4.0, 0.45, 0], width=4.1, height=0.72, size=24)
        o_eq_side = eq_strip("current + 4", ORANGE, center=[4.0, -0.55, 0], width=4.1, height=0.72, size=24)
        self.play(
            FadeOut(food_icon), FadeOut(s_dish), FadeOut(s_num), FadeOut(d1_dish), FadeOut(d1_num), FadeOut(calc),
            ReplacementTransform(teal_strip, t_eq_side),
            ReplacementTransform(orange_strip, o_eq_side),
            Create(P),
            FadeIn(dots),
            run_time=1.35,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------ s07 predict
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        P = make_model_plot()
        dots = coincident_dots(P, show_day2=False)
        t_eq = eq_strip("2 × current", TEAL, center=[4.0, 0.45, 0], width=4.1, height=0.72, size=24)
        o_eq = eq_strip("current + 4", ORANGE, center=[4.0, -0.55, 0], width=4.1, height=0.72, size=24)
        # Question card in bottom band
        n8_lbl = M("8", size=28, color=WHITE, weight=BOLD).next_to(P.pt(1, 8), UL, buff=0.24)
        stag = T("schematic", size=22, color=TEXT).move_to([5.4, -1.55, 0])
        self.add(badge, P, dots, t_eq, o_eq, n8_lbl, stag)

        # Pulse shared day-1 ring on "agree so far"
        self.at("agree so far")
        pulse_ring = Circle(radius=0.30, stroke_color=WHITE, stroke_width=4).move_to(P.pt(1, 8))
        self.play(Create(pulse_ring), pulse_ring.animate.scale(1.55).set_stroke(opacity=0), run_time=1.2)
        self.remove(pulse_ring)

        # Advance vertical cursor from day 1 to day 2 (no day-2 mark!)
        self.at("second day")
        cx = ValueTracker(1.0)
        cursor = always_redraw(lambda: DashedLine(
            P.pt(cx.get_value(), 0), P.pt(cx.get_value(), 18.0),
            color=GOLD, stroke_width=3, dash_length=0.14,
        ))
        self.add(cursor)
        self.play(cx.animate.set_value(2.0), run_time=1.4, rate_func=smooth)

        # Question card in bottom band
        q = question_card("Which predicts more after day 2?",
                          options=[], y=-3.28, color=GOLD, size=30, left=-5.8, max_w=10.5)
        self.play(FadeIn(q.question), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ s08 pause
class S08Pause(PredictPause):
    QUESTION = "Which predicts more after day 2?"
    OPTIONS = ()
    CARD = {"y": -3.28, "color": GOLD, "size": 30, "left": -5.8, "max_w": 10.5}
    RING_AT = (5.8, -3.05, 0)
    SECONDS = 4.5

    def backdrop(self):
        badge = level_badge(2)
        P = make_model_plot()
        dots = coincident_dots(P, show_day2=False)
        t_eq = eq_strip("2 × current", TEAL, center=[4.0, 0.45, 0], width=4.1, height=0.72, size=24)
        o_eq = eq_strip("current + 4", ORANGE, center=[4.0, -0.55, 0], width=4.1, height=0.72, size=24)
        n8_lbl = M("8", size=28, color=WHITE, weight=BOLD).next_to(P.pt(1, 8), UL, buff=0.24)
        stag = T("schematic", size=22, color=TEXT).move_to([5.4, -1.55, 0])
        cursor = DashedLine(P.pt(2.0, 0), P.pt(2.0, 18.0), color=GOLD, stroke_width=3, dash_length=0.14)
        return VGroup(badge, P, dots, t_eq, o_eq, n8_lbl, stag, cursor)


# ------------------------------------------------------------------ s09 answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        P = make_model_plot()
        dots = coincident_dots(P, show_day2=False)
        t_eq = eq_strip("2 × current", TEAL, center=[4.05, 1.95, 0], width=4.1, height=0.66, size=24)
        o_eq = eq_strip("current + 4", ORANGE, center=[4.05, -0.82, 0], width=4.1, height=0.66, size=24)
        stag = T("schematic", size=22, color=TEXT).move_to([-2.8, 1.48, 0])
        cursor = DashedLine(P.pt(2.0, 0), P.pt(2.0, 18.0), color=GOLD, stroke_width=2.5, dash_length=0.14)
        self.add(badge, P, dots, t_eq, o_eq, stag, cursor)

        # Highlight TEAL doubling model
        self.at("doubling")
        self.play(t_eq.box.animate.set_fill(TEAL, opacity=0.32), run_time=0.55)

        # Reveal 8 × 2 = 16 and animate 8 dividing into 16 inside TEAL dish
        self.at("eight times two")
        t_dish = make_dish(n=8, radius=0.58, center=[2.65, 0.72, 0], rim_color=TEAL, cell_color=GRAY, cell_r=0.072)
        t_pred_lbl = T("Predicted", size=22, color=TEAL).next_to(t_dish.rim, DOWN, buff=0.09)
        t_calc = M("8 × 2 = 16", size=26, color=TEAL, weight=BOLD).move_to([4.72, 0.72, 0])
        self.play(FadeIn(t_dish), FadeIn(t_pred_lbl), Write(t_calc), run_time=0.85)
        t_dish16 = make_dish(n=16, radius=0.58, center=[2.65, 0.72, 0], rim_color=TEAL, cell_color=GRAY, cell_r=0.064)
        self.play(Transform(t_dish.cells, t_dish16.cells), run_time=1.0)

        # Dot travels from calculated 16 to exact coordinate (2, 16)
        self.at("16")
        d16 = Dot([5.0, 0.72, 0], radius=0.12, color=TEAL, stroke_color=WHITE, stroke_width=2)
        self.add(d16)
        self.play(d16.animate.move_to(P.pt(2, 16)), run_time=0.95, rate_func=smooth)
        l16 = M("16", size=24, color=TEAL, weight=BOLD).next_to(P.pt(2, 16), RIGHT, buff=0.26)
        self.play(FadeIn(l16), run_time=0.35)

        # Highlight ORANGE model strip
        self.at("other model")
        self.play(t_eq.box.animate.set_fill(TEAL, opacity=0.12),
                  o_eq.box.animate.set_fill(ORANGE, opacity=0.32), run_time=0.55)

        # Build 8 + 4 = 12 with STILL 12-dot dish (no arrival/division animation!)
        self.at("eight plus four")
        o_dish = make_dish(n=12, radius=0.58, center=[2.65, -2.02, 0], rim_color=ORANGE, cell_color=GRAY, cell_r=0.068)
        o_pred_lbl = T("Predicted", size=22, color=ORANGE).next_to(o_dish.rim, DOWN, buff=0.09)
        o_calc = M("8 + 4 = 12", size=26, color=ORANGE, weight=BOLD).move_to([4.72, -2.02, 0])
        self.play(Write(o_calc), FadeIn(o_dish), FadeIn(o_pred_lbl), run_time=1.0)

        # Dot travels from calculated 12 to exact coordinate (2, 12)
        self.at("12")
        d12 = Dot([5.0, -2.02, 0], radius=0.12, color=ORANGE, stroke_color=WHITE, stroke_width=2)
        self.add(d12)
        self.play(d12.animate.move_to(P.pt(2, 12)), run_time=0.9, rate_func=smooth)
        l12 = M("12", size=24, color=ORANGE, weight=BOLD).next_to(P.pt(2, 12), RIGHT, buff=0.26)
        self.play(FadeIn(l12), run_time=0.35)

        # Pulse both separated day-2 dots, then earlier coincident dots
        self.at("changed the prediction")
        gap = Brace(Line(P.pt(2, 12), P.pt(2, 16)), direction=RIGHT, color=GOLD).shift(RIGHT * 0.72)
        self.play(d16.animate.scale(1.4), d12.animate.scale(1.4), Create(gap), run_time=0.85, rate_func=there_and_back)

        self.at("earlier counts")
        r0 = Circle(radius=0.28, stroke_color=WHITE, stroke_width=3.5).move_to(P.pt(0, 4))
        r1 = Circle(radius=0.28, stroke_color=WHITE, stroke_width=3.5).move_to(P.pt(1, 8))
        self.play(Create(r0), Create(r1), run_time=0.55)
        self.play(r0.animate.scale(1.3).set_stroke(opacity=0), r1.animate.scale(1.3).set_stroke(opacity=0), run_time=0.75)
        self.finish()


# ------------------------------------------------------------------ s10 test
class S10GradTest(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        P = make_model_plot()
        dots = coincident_dots(P, show_day2=True)
        l16 = M("16", size=24, color=TEAL, weight=BOLD).next_to(P.pt(2, 16), RIGHT, buff=0.28)
        l12 = M("12", size=24, color=ORANGE, weight=BOLD).next_to(P.pt(2, 12), RIGHT, buff=0.28)
        t_eq = eq_strip("2 × current", TEAL, center=[4.1, 1.35, 0], width=3.9, height=0.64, size=23)
        o_eq = eq_strip("current + 4", ORANGE, center=[4.1, 0.50, 0], width=3.9, height=0.64, size=23)
        self.add(badge, P, dots, l16, l12, t_eq, o_eq)

        # Hex hops College -> Graduate on "how can we"
        self.at("how can we")
        hop_badge(self, badge, 3, run_time=0.6)

        # Three replicate fresh dishes starting with 4 cells under matching conditions
        self.at("fresh dishes")
        reps = VGroup(*[
            make_dish(n=4, radius=0.52, center=[2.85 + i * 1.28, -1.05, 0], rim_color=WHITE, cell_color=GRAY, cell_r=0.07)
            for i in range(3)
        ])
        cond = T("same food, same time", size=22, color=TEXT).move_to([4.13, -1.85, 0])
        self.play(FadeIn(reps, lag_ratio=0.35), FadeIn(cond), run_time=2.0)

        # Lock both equation strips before any new counts are shown
        self.at("rules fixed")
        lock1 = padlock(t_eq.box.get_right() + LEFT * 0.30, color=GOLD, scale=0.85)
        lock2 = padlock(o_eq.box.get_right() + LEFT * 0.30, color=GOLD, scale=0.85)
        self.play(
            t_eq.box.animate.set_stroke(width=4),
            o_eq.box.animate.set_stroke(width=4),
            FadeIn(lock1, scale=0.6), FadeIn(lock2, scale=0.6),
            run_time=1.4,
        )

        # Hypothetical schematic test: seeded cluster of WHITE day-2 dots near 12 (kept clear of "12" label)
        self.at("if")
        test_lbl = T("schematic test", size=24, color=GOLD, weight=BOLD).move_to([-2.4, 1.55, 0])
        rng = np.random.default_rng(7)
        obs_pts = [P.pt(2.0 + rng.uniform(-0.18, -0.02), 12.0 + rng.uniform(-0.85, 0.85)) for _ in range(5)]
        obs_dots = VGroup(*[Dot(p, radius=0.08, color=WHITE) for p in obs_pts])
        self.play(FadeIn(test_lbl), FadeIn(obs_dots, lag_ratio=0.22), run_time=1.8)

        # Highlight gap between the 12 cluster/orange point and TEAL 16 prediction
        self.at("predicts too many")
        bx = 1.68
        gap_v = Line(P.pt(bx, 12.0), P.pt(bx, 16.0), color=GOLD, stroke_width=4)
        gap_top = Line(P.pt(bx, 16.0), P.pt(1.94, 16.0), color=GOLD, stroke_width=3.5)
        gap_bot = Line(P.pt(bx, 12.0), P.pt(1.80, 12.0), color=GOLD, stroke_width=3.5)
        gap_line = VGroup(gap_v, gap_top, gap_bot)
        gap_lbl = T("too high", size=24, color=GOLD).next_to(gap_v, LEFT, buff=0.14)
        self.play(FadeIn(gap_line), FadeIn(gap_lbl), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ s11 limit
class S11GradLimit(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        P = make_model_plot(box=(-6.0, -0.7, -2.0, 1.15), size=22, label_size=22)
        dots = coincident_dots(P, show_day2=True)
        d1_lbl = M("8", size=22, color=WHITE, weight=BOLD).next_to(P.pt(1, 8), UL, buff=0.28)
        d2_lbl = M("12", size=22, color=ORANGE, weight=BOLD).next_to(P.pt(2, 12), RIGHT, buff=0.26)
        self.add(badge, P, dots, d1_lbl, d2_lbl)

        # ORANGE-rimmed day-1 dish at right with 8 GRAY cells
        dish_c = np.array([3.3, 0.35, 0])
        dish = make_dish(n=8, radius=1.55, center=dish_c, rim_color=ORANGE, cell_color=GRAY, cell_r=0.12)
        count_val = ValueTracker(8)
        cnt_lbl = counter("cells: {:.0f}", count_val, at=[3.3, 2.75, 0], size=32, color=WHITE)
        sched_lbl = T("schematic possibility", size=22, color=TEXT).move_to([3.3, -1.55, 0])
        self.play(FadeIn(dish), FadeIn(cnt_lbl), FadeIn(sched_lbl), run_time=0.8)

        # Path A: 5 divisions then 1 death -> 8 + 5 - 1 = 12
        self.at("five divisions")
        new_cells = VGroup()
        for i in range(5):
            ang = 0.3 + i * 1.15
            pos = dish_c + np.array([np.cos(ang), np.sin(ang), 0]) * 1.12
            nd = Dot(pos, radius=0.11, color=GRAY)
            new_cells.add(nd)
            self.play(FadeIn(nd, scale=1.4), count_val.animate.set_value(9 + i), run_time=0.22)

        self.at("one death")
        dying = new_cells[-1]
        self.play(dying.animate.set_color(RED).scale(0.3).set_opacity(0),
                  count_val.animate.set_value(12), run_time=0.65)
        self.remove(dying)

        self.at("five minus one")
        eq_a = M("5 − 1 = 4  (+4 gain)", size=28, color=WHITE, weight=BOLD).move_to([3.3, -2.35, 0])
        self.play(Write(eq_a), run_time=1.0)

        # Path B: reset to 8 cells, animate 4 divisions with no deaths -> 8 + 4 = 12
        self.at("four divisions")
        self.play(FadeOut(new_cells[:-1]), FadeOut(eq_a), run_time=0.45)
        count_val.set_value(8)
        new_cells2 = VGroup()
        for i in range(4):
            ang = 0.6 + i * 1.5
            pos = dish_c + np.array([np.cos(ang), np.sin(ang), 0]) * 1.08
            nd = Dot(pos, radius=0.11, color=GRAY)
            new_cells2.add(nd)
            self.play(FadeIn(nd, scale=1.4), count_val.animate.set_value(9 + i), run_time=0.38)

        self.at("same gain")
        eq_b = M("4 − 0 = 4  (+4 gain)", size=28, color=ORANGE, weight=BOLD).move_to([3.3, -2.35, 0])
        self.play(Write(eq_b), run_time=0.9)

        # Watch individual cells: GOLD ring outlines one cell and its daughter
        self.at("watch individual cells")
        target = dish.cells[0]
        d_pair = Dot(target.get_center() + RIGHT * 0.24, radius=0.12, color=GRAY)
        ring = Circle(radius=0.38, stroke_color=GOLD, stroke_width=4).move_to(target.get_center() + RIGHT * 0.12)
        watch_lbl = T("watch each cell", size=24, color=GOLD).move_to([3.3, 2.18, 0])
        self.play(Create(ring), FadeIn(d_pair, shift=RIGHT * 0.16), FadeIn(watch_lbl), run_time=1.0)
        self.play(ring.animate.scale(1.12), run_time=0.6, rate_func=there_and_back)
        self.finish()


# ------------------------------------------------------------------ s12 enabled
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        P = make_model_plot(box=(-6.0, -1.6, -2.0, 1.15), size=22, label_size=22)
        dots = coincident_dots(P, show_day2=True)
        stag = T("schematic", size=22, color=TEXT).move_to([5.4, -2.85, 0])
        self.add(badge, P, dots, stag)

        # 1) Nerve impulses
        self.at("nerve impulses")
        c1 = np.array([0.35, 0.0, 0])
        xs1 = np.linspace(-0.9, 0.9, 100)
        ys1 = 1.0 * np.exp(-((xs1 + 0.05) / 0.12) ** 2) - 0.30 * np.exp(-((xs1 - 0.18) / 0.18) ** 2) - 0.2
        s1 = VMobject(stroke_color=WHITE, stroke_width=4).set_points_as_corners([c1 + [x, y, 0] for x, y in zip(xs1, ys1)])
        a1 = Line(c1 + [-0.95, -0.5, 0], c1 + [0.95, -0.5, 0], color=TEXT, stroke_width=2.5)
        l1 = fit_text("Nerve impulses", max_w=2.0, size=24, color=WHITE).move_to([c1[0], -1.15, 0])
        self.play(Create(a1), Create(s1), FadeIn(l1), run_time=0.9)

        # 2) Sharp signal responses (steep Hill/sigmoid curve)
        self.at("sharp responses")
        c2 = np.array([2.75, 0.0, 0])
        xs2 = np.linspace(-0.85, 0.85, 80)
        ys2 = 1.1 / (1 + np.exp(-8.5 * xs2)) - 0.5
        s2 = VMobject(stroke_color=WHITE, stroke_width=4).set_points_as_corners([c2 + [x, y, 0] for x, y in zip(xs2, ys2)])
        a2 = VGroup(Line(c2 + [-0.9, -0.52, 0], c2 + [0.9, -0.52, 0], color=TEXT, stroke_width=2.5),
                    Line(c2 + [-0.9, -0.52, 0], c2 + [-0.9, 0.7, 0], color=TEXT, stroke_width=2.5))
        l2 = fit_text("Sharp signal responses", max_w=2.1, size=24, color=WHITE, max_lines=2).move_to([c2[0], -1.25, 0])
        self.play(Create(a2), Create(s2), FadeIn(l2), run_time=0.95)

        # 3) Species competition (two opposing population traces)
        self.at("competition")
        c3 = np.array([5.15, 0.0, 0])
        xs3 = np.linspace(-0.85, 0.85, 80)
        y_up = 0.9 / (1 + np.exp(-4.0 * (xs3 + 0.1))) - 0.4
        y_dn = 0.9 / (1 + np.exp(4.0 * (xs3 + 0.1))) - 0.4
        s3a = VMobject(stroke_color=TEAL, stroke_width=3.5).set_points_as_corners([c3 + [x, y, 0] for x, y in zip(xs3, y_up)])
        s3b = VMobject(stroke_color=ORANGE, stroke_width=3.5).set_points_as_corners([c3 + [x, y, 0] for x, y in zip(xs3, y_dn)])
        a3 = VGroup(Line(c3 + [-0.9, -0.52, 0], c3 + [0.9, -0.52, 0], color=TEXT, stroke_width=2.5),
                    Line(c3 + [-0.9, -0.52, 0], c3 + [-0.9, 0.7, 0], color=TEXT, stroke_width=2.5))
        l3 = fit_text("Species competition", max_w=2.1, size=24, color=WHITE, max_lines=2).move_to([c3[0], -1.25, 0])
        self.play(Create(a3), Create(s3a), Create(s3b), FadeIn(l3), run_time=1.0)

        self.wait(0.25)
        self.play(FadeOut(VGroup(a1, s1, l1, a2, s2, l2, a3, s3a, s3b, l3)), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ s13 close
class S13Close(SpokenScene):
    def construct(self):
        # Corner badge expands into full 4-rung HopLadder at left (here=3)
        badge = level_badge(3)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.65,
            y_bottom=-2.45,
            spacing=1.35,
            text_w=5.35,
            hex_h=0.68,
            level_size=22,
            title_size=24,
        )
        self.add(badge)

        # Rung 0 on "models"
        self.at("models")
        dish = make_dish(n=4, radius=0.92, center=[3.6, 1.55, 0], rim_color=TEXT, cell_color=GRAY, cell_r=0.12)
        stag = T("schematic", size=22, color=TEXT).next_to(dish.rim, DOWN, buff=0.12)
        r0 = lad.fill(0, "Calculate what might happen")
        self.play(ReplacementTransform(badge, lad), FadeIn(r0), FadeIn(dish), FadeIn(stag), run_time=0.75)

        # Rung 1 on "ideas" + compact model panel (assumptions + equations)
        self.at("ideas")
        r1 = lad.fill(1, "Turn assumptions into math")
        model_panel = VGroup(
            eq_strip("Next = 2 × current", TEAL, center=[3.6, -0.55, 0], width=4.3, height=0.64, size=22),
            eq_strip("Next = current + 4", ORANGE, center=[3.6, -1.45, 0], width=4.3, height=0.64, size=22),
        )
        self.play(FadeIn(r1), FadeIn(model_panel), run_time=0.6)

        # Rung 2 on "how"
        self.at("how")
        r2 = lad.fill(2, "Compare the predictions")
        self.play(FadeIn(r2), run_time=0.4)

        # Rung 3 on "work"
        self.at("work")
        r3 = lad.fill(3, "Test against new measurements")
        self.play(FadeIn(r3), run_time=0.4)

        # Replace model panel cleanly with final comparison plot on "predictions"
        self.at("predictions")
        P = make_model_plot(box=(1.2, 5.9, -2.55, -0.15), size=22, label_size=22)
        dots = coincident_dots(P, show_day2=True)
        self.play(FadeOut(model_panel, shift=DOWN * 0.15), run_time=0.35)
        self.play(Create(P), FadeIn(dots), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ s14 end
class S14End(EndCard):
    LINE = "Models turn ideas about how things work into predictions we can test."
