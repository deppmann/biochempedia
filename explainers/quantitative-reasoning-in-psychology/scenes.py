"""Score Spread and Effect Size, on a single score board.

TEAL and GOLD identify the two score tracks. WHITE marks means, distances and
equations. VIOLET (#A888E0) marks the statistical test. GREY frames the rulers.
All score distributions and paired observations are schematic.
"""

from statistics import NormalDist

from bp_parts import *
from bp_style import EndCard

TITLE = "Score Spread and Effect Size"
LESSON = "Quantitative Reasoning in Psychology: Distributions, Effect Sizes and Replication"
VIOLET = "#A888E0"
BOARD_FILL = "#181E2A"
INITIAL_GOLD = 0.57
FINAL_GOLD = 1.18
TEAL_MEAN = -0.65
SPREAD = 1.22
PEAK = 4.25
BASE = -1.88
SCORE_BOUNDS = (-5.78, 5.78)
INSET_SCORE_BOUNDS = (-6.12, 1.63)
QUESTION = "More or less overlap?"
SPATIAL = ("Spatial test", TEAL, 70, 85, 10)
VERBAL = ("Verbal test", GOLD, 100, 115, 15)
RANKED = np.array([-3.74, -3.54, -3.34, -3.14, -2.94, -2.74, -2.54,
                   -2.34, -2.14, -1.94, -1.74, -1.53, -1.31, -1.05,
                   -0.62, -0.05, 0.64, 1.64, 2.98, 4.02, 4.32])
RANKED_X = np.linspace(-3.85, 4.28, len(RANKED))


def board():
    return RoundedRectangle(
        width=13.05, height=7.10, corner_radius=0.18,
        stroke_color="#333F51", stroke_width=2, fill_color=BOARD_FILL,
        fill_opacity=1,
    ).set_z_index(-10)


def schematic():
    return scope_tag(size=28, color=TEXT).shift(LEFT * 0.30 + UP * 0.24)


def label(text, x, y, color=TEXT, size=30, weight=NORMAL):
    return T(text, size, color, weight=weight).move_to([x, y, 0])


def score_plot(bounds=SCORE_BOUNDS):
    plot = Plot((*bounds, BASE, BASE + 4.62), (-4.6, 4.6), (0, 4.62))
    plot.axes[1].set_opacity(0)
    return plot


def score_ruler(plot):
    marks = VGroup(*[
        Line(plot.pt(x, 0), plot.pt(x, -0.11), stroke_width=2, color=GREY)
        for x in range(-4, 5)
    ])
    name = label("Score", plot.pt(0, 0)[0], BASE - 0.39, size=28)
    ruler = VGroup(plot, marks, name)
    ruler.name_label = name
    return ruler


def tick(x, y, height=0.30, color=WHITE):
    return Line([x, y, 0], [x, y + height, 0], color=color, stroke_width=4)


def interval(a, b, y, color=WHITE):
    return VGroup(
        Line([a, y, 0], [b, y, 0], color=color, stroke_width=3.5),
        tick(a, y - 0.09, 0.18, color),
        tick(b, y - 0.09, 0.18, color),
    )


def interval_label(text, bracket, dy=0.22):
    return place_label(T(text, 28, WHITE), bracket,
                       dirs=(UP if dy > 0 else DOWN,), buff=abs(dy))


def normal_height(x, mean, sd=SPREAD):
    return PEAK * np.exp(-0.5 * ((x - mean) / sd) ** 2)


def filled_area(plot, fn, a, b, color, opacity):
    samples = np.linspace(a, b, 120)
    area = VMobject(stroke_width=0, fill_color=color, fill_opacity=opacity)
    area.set_points_as_corners([plot.pt(a, 0), *[plot.pt(x, fn(x)) for x in samples],
                                plot.pt(b, 0), plot.pt(a, 0)])
    return area


def normal_trace(plot, mean, color):
    def height(x):
        return normal_height(x, mean)

    return VGroup(
        filled_area(plot, height, *plot.xr, color, 0.32),
        plot.curve(height, color=color, width=5),
    )


def common_area(plot, mean, opacity=0.22):
    return filled_area(plot, lambda x: min(normal_height(x, TEAL_MEAN), normal_height(x, mean)),
                       *plot.xr, WHITE, opacity)


def mean_mark(plot, mean, color=WHITE):
    return tick(plot.pt(mean, 0)[0], BASE - 0.07, 0.38, color)


def group_plot(gold_mean=INITIAL_GOLD, bounds=SCORE_BOUNDS):
    plot = score_plot(bounds)
    return (plot, score_ruler(plot), normal_trace(plot, TEAL_MEAN, TEAL),
            normal_trace(plot, gold_mean, GOLD),
            mean_mark(plot, TEAL_MEAN), mean_mark(plot, gold_mean))


def score_values(mean):
    distribution = NormalDist(mu=mean, sigma=SPREAD)
    return [distribution.inv_cdf((i + 0.5) / 21) for i in range(21)]


def score_strip(plot, mean, color, bottom):
    heights = {}
    dots = VGroup()
    for score in score_values(mean):
        bin_number = round(score / 0.30)
        level = heights.get(bin_number, 0)
        heights[bin_number] = level + 1
        dots.add(Dot(plot.pt(score, bottom + 0.32 * level), radius=0.117, color=color))
    return dots


def strip_lane(y, color):
    return RoundedRectangle(
        width=11.54, height=1.69, corner_radius=0.15,
        fill_color=color, fill_opacity=0.29, stroke_color=color,
        stroke_width=1.5, stroke_opacity=0.45,
    ).move_to([0, y, 0]).set_z_index(-3)


def hook_board():
    plot = score_plot()
    lane_gold = strip_lane(1.65, GOLD)
    lane_teal = strip_lane(-0.45, TEAL)
    teal = score_strip(plot, TEAL_MEAN, TEAL, 0.96)
    gold = score_strip(plot, INITIAL_GOLD, GOLD, 3.03)
    return plot, score_ruler(plot), lane_teal, lane_gold, teal, gold


def overlap_limits(plot):
    a = max(min(score_values(TEAL_MEAN)), min(score_values(INITIAL_GOLD)))
    b = min(max(score_values(TEAL_MEAN)), max(score_values(INITIAL_GOLD)))

    return plot.pt(a, 0)[0], plot.pt(b, 0)[0]


def highlight_range(a, b, y, height, color, opacity=0.30):
    return Rectangle(width=b - a, height=height, stroke_width=0,
                     fill_color=color, fill_opacity=opacity).move_to(
        [(a + b) / 2, y, 0]
    ).set_z_index(-1)


def strip_overlap(plot):
    a, b = overlap_limits(plot)
    return VGroup(highlight_range(a, b, -0.45, 1.53, TEAL, 0.45),
                  highlight_range(a, b, 1.65, 1.53, GOLD, 0.45))


def study_unit(track, bracket, color):
    y = track[1].y0
    a, b = bracket[0][0].get_start()[0], bracket[0][0].get_end()[0]
    return highlight_range(a, b, y - 0.30, 0.56, color, 0.79).set_z_index(0)



class S00Hook(SpokenScene, TitleCard):
    TITLE = TITLE
    LESSON = LESSON

    def construct(self):
        plot, ruler, lane_teal, lane_gold, teal, gold = hook_board()
        dot = teal[4]
        origin = dot.get_center().copy()
        self.add(board(), ruler, lane_teal, lane_gold, teal, gold, schematic())

        self.at("scores higher")
        left = mean_mark(plot, TEAL_MEAN)
        right = mean_mark(plot, INITIAL_GOLD)
        self.play(lane_gold.animate.set_fill(GOLD, 0.36),
                  LaggedStart(GrowFromPoint(left, left.get_start()),
                              GrowFromPoint(right, right.get_start()),
                              lag_ratio=0.4),
                  run_time=1.1)

        self.at("p below")
        p_tag = boxed_label("p < 0.05", VIOLET, size=28, fill_opacity=0.28).move_to([4.40, 2.98, 0])
        self.play(FadeIn(p_tag), run_time=0.6)

        self.at("how big is that difference")
        diff_span = DashedLine(
            [left.get_x(), BASE + 0.42, 0],
            [right.get_x(), BASE + 0.42, 0],
            color=WHITE, stroke_width=3.2, dash_length=0.14,
        )
        self.play(Create(diff_span), run_time=1.0)

        self.at("each dot")
        drop_pos = np.array([origin[0], BASE + 0.14, 0.0])
        self.play(FadeOut(p_tag), FadeOut(diff_span),
                  dot.animate.move_to(drop_pos),
                  lane_gold.animate.set_fill(GOLD, 0.14),
                  run_time=1.05)
        landing = tick(origin[0], BASE, 0.26, TEAL)
        self.play(GrowFromPoint(landing, [origin[0], BASE, 0]), run_time=0.60)

        self.at("many people from both groups")
        overlap = strip_overlap(plot)
        self.play(FadeOut(landing), lane_gold.animate.set_fill(GOLD, 0.29),
                  LaggedStart(*[FadeIn(band) for band in overlap], lag_ratio=0.4),
                  run_time=1.8)

        self.at("same stretch")
        reach = interval(*overlap_limits(plot), -2.72)
        self.play(Create(reach), run_time=1.6, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    TITLE = TITLE
    LESSON = LESSON

    def construct(self):
        _, ruler, lane_teal, lane_gold, teal, gold = hook_board()
        self.add(board(), ruler, lane_teal, lane_gold, gold, teal)
        plate = RoundedRectangle(width=10.76, height=2.17, corner_radius=0.17,
                                 fill_color=BG, fill_opacity=1, stroke_width=2,
                                 stroke_color=TEAL).move_to([0, 0.66, 0])
        title = label(self.TITLE, 0, 0.98, size=50)
        lesson = T(self.LESSON.replace(": Distributions", "\nDistributions"), 24, TEXT)
        lesson.move_to([0, 0.16, 0])
        self.add(plate, title)
        self.play(FadeOut(gold), FadeOut(lane_gold), FadeIn(lesson), run_time=0.9)
        self.wait(1.1)


def rank_lane():
    return strip_lane(0.44, TEAL).stretch_to_fit_height(3.10)


class S02Distribution(SpokenScene):
    def construct(self):
        plot, ruler, old_lane, _, dots, _ = hook_board()
        lane = rank_lane()
        positions = [plot.pt(x, 2.27) for x in RANKED]
        self.add(board(), ruler, old_lane, dots, schematic())
        self.at("a distribution shows")
        self.play(
            Transform(old_lane, lane),
            LaggedStart(*[dot.animate.move_to(p) for dot, p in zip(dots, positions)],
                        lag_ratio=0.075),
            run_time=2.95,
        )

        self.at("one long tail")
        tail = interval(positions[14][0], positions[-1][0], 1.23, TEAL)
        skew = interval_label("Long tail", tail, -0.15)
        tail_focus = highlight_range(positions[14][0], positions[-1][0] + 0.19, 0.44, 2.91,
                                     TEAL, 0.37)
        self.play(Create(tail), FadeIn(tail_focus), run_time=1.38)
        self.play(FadeIn(skew), run_time=0.35)

        self.at("the mean is the average")
        mean = float(np.mean(RANKED))
        mean_tick = mean_mark(plot, mean)
        mean_label = label("Mean", plot.pt(mean, 0)[0], -0.79, WHITE, 28)
        self.play(FadeOut(VGroup(tail, skew, tail_focus)), GrowFromPoint(mean_tick, mean_tick.get_start()),
                  run_time=1.1)
        self.play(FadeIn(mean_label), run_time=0.35)

        self.at("sort the scores")
        middle = len(dots) // 2
        ranked = [plot.pt(x, 2.27) for x in RANKED_X]
        focus = [Dot(ranked[j], radius=0.16, color=WHITE) for j in (0, -1)]
        rank_focus = highlight_range(ranked[0][0] - 0.15, ranked[-1][0] + 0.15, 0.44, 2.91,
                                     TEAL, 0.31)
        rank_label = label("Rank", 0, BASE - 0.39, size=28)
        self.play(FadeOut(VGroup(mean_tick, mean_label)), FadeIn(rank_focus),
                  swap(ruler.name_label, rank_label, run_time=0.57), *[
            dot.animate.move_to(p) for dot, p in zip(dots, ranked)
        ], run_time=0.57)
        self.add(*focus)
        self.play(MoveAlongPath(focus[0], Line(ranked[0], ranked[middle])),
                  MoveAlongPath(focus[1], Line(ranked[-1], ranked[middle])),
                  rank_focus.animate.stretch_to_fit_width(0.33).move_to(
                      [ranked[middle][0], 0.44, 0]), run_time=0.86)
        median = label("Median", ranked[middle][0], 1.06, WHITE, 28)
        self.play(FadeIn(median), FadeOut(focus[1]), run_time=0.32)

        self.at("standard deviation describes", lead=0.70)
        start = plot.pt(mean, 0)[0]
        end = plot.pt(mean + np.std(RANKED), 0)[0]
        spread = interval(start, end, -0.79)
        sd = interval_label("Standard deviation", spread, 0.20)
        self.play(FadeOut(VGroup(median, focus[0], rank_focus)), FadeIn(mean_tick),
                  swap(rank_label, ruler.name_label, run_time=0.63), *[dot.animate.move_to(p) for dot, p in zip(dots, positions)],
                  run_time=0.63)
        band = highlight_range(start, end, 0.50, 2.42, TEAL, 0.40)
        self.play(Create(spread), GrowFromEdge(band, LEFT), run_time=1.85, rate_func=linear)
        self.play(FadeIn(sd), run_time=0.45)
        self.finish()


def test_track(test, y, mean_x=-2.65, scale=0.244, numerical=False, panel_height=1.83):
    name, color, mean, score, sd = test
    plane = Plot((-5.62, 5.62, y, y + 0.5), (-5.62, 5.62), (0, 0.5))
    plane.axes[1].set_opacity(0)
    face = RoundedRectangle(width=11.95, height=panel_height, corner_radius=0.18,
                            fill_color=color, fill_opacity=0.29, stroke_width=1.7,
                            stroke_color=color, stroke_opacity=0.55).move_to([0, y + 0.03, 0])
    face.set_z_index(-2)
    notches = VGroup(*[tick(x, y - 0.11, 0.22, color) for x in np.linspace(-5.48, 5.48, 17)])
    heading = T(name, 29, color, weight=BOLD).move_to([-5.55, y + 0.56, 0], aligned_edge=LEFT)
    score_x = mean_x + (score - mean) * scale
    mean_tick = tick(mean_x, y - 0.18, 0.44)
    dot = Dot([score_x, y, 0], radius=0.17, color=color, stroke_width=3, stroke_color=WHITE)
    gap = interval(mean_x, score_x, y + 0.38)
    unit = interval(mean_x, mean_x + sd * scale, y - 0.40)
    unit_name = place_label(T("1 SD", 28, WHITE), unit, dirs=(RIGHT,), buff=0.17)
    marks = VGroup(mean_tick, dot)
    if numerical:
        marks.add(label(str(mean), mean_x, y - 0.91, WHITE, 30),
                  label(str(score), score_x, y - 0.91, color, 30))
    return VGroup(face, plane, notches, heading), marks, gap, VGroup(unit, unit_name)


def formula(parts, y=2.84, size=42):
    return VGroup(*[M(part, size, WHITE) for part in parts]).arrange(RIGHT, buff=0.31).move_to([0, y, 0])


def formula_tile(term, color, opacity=0.35, padding=0.24):
    return RoundedRectangle(width=term.width + padding, height=0.72, corner_radius=0.10,
                            fill_color=color, fill_opacity=opacity, stroke_width=0
                            ).move_to(term).set_z_index(-0.5)


class S03Standardize(SpokenScene):
    def construct(self):
        plot, ruler, _, _, dots, _ = hook_board()
        for dot, x in zip(dots, RANKED):
            dot.move_to(plot.pt(x, 2.27))
        old_lane = rank_lane()
        mean = float(np.mean(RANKED))
        mark = mean_mark(plot, mean)
        spread = interval(plot.pt(mean, 0)[0], plot.pt(mean + np.std(RANKED), 0)[0], -0.79)
        sd = interval_label("Standard deviation", spread, 0.20)
        tag = schematic()
        band = highlight_range(spread[0].get_start()[0], spread[0].get_end()[0], 0.50,
                               2.42, TEAL, 0.40)
        self.add(board(), ruler, old_lane, dots, band, mark, spread, sd, tag)

        self.at("that spread gives")
        t, tm, _, _ = test_track(SPATIAL, 0.91, -3.43)
        g, gm, _, _ = test_track(VERBAL, -1.34, -1.34)
        self.play(FadeOut(VGroup(mark, spread, sd, tag)), run_time=0.30)
        self.play(FadeOut(VGroup(ruler, dots, band)),
                  ReplacementTransform(old_lane, t[0]), run_time=1.04)
        self.play(LaggedStart(FadeIn(VGroup(*t[1:])), FadeIn(g, shift=DOWN * 0.18),
                              lag_ratio=0.36), run_time=0.94)
        self.add(t)

        self.at("a z score puts")
        self.play(LaggedStart(FadeIn(tm), FadeIn(gm), lag_ratio=0.58), run_time=1.48)
        eq = formula(["z = ", "(score − mean)", "÷ SD"], size=41)
        eq_panel = RoundedRectangle(width=10.0, height=0.94, corner_radius=0.16,
                                    fill_color="#354155", fill_opacity=1, stroke_width=0
                                    ).move_to([0, 2.84, 0]).set_z_index(-1)
        self.play(FadeIn(eq_panel), FadeIn(eq[0]), run_time=0.58)

        self.at("subtract the test mean")
        _, aligned_t, gap_t, unit_t = test_track(SPATIAL, 0.91)
        _, aligned_g, gap_g, unit_g = test_track(VERBAL, -1.34)
        self.play(Transform(tm, aligned_t), Transform(gm, aligned_g), run_time=0.86)
        self.play(Create(gap_t), Create(gap_g), FadeIn(eq[1]), run_time=1.30)

        self.at("then divide")
        self.play(FadeOut(VGroup(gap_t, gap_g)), Create(unit_t[0]), Create(unit_g[0]),
                  GrowFromEdge(study_unit(t, unit_t, TEAL), LEFT),
                  GrowFromEdge(study_unit(g, unit_g, GOLD), LEFT),
                  FadeIn(eq[2]), run_time=1.35)
        self.play(FadeIn(unit_t[1]), FadeIn(unit_g[1]), run_time=0.46)
        self.finish()


class S04CompareTests(SpokenScene):
    def construct(self):
        self.add(board())
        t, tm, gap_t, unit_t = test_track(SPATIAL, -0.04, numerical=True, panel_height=3.40)
        g, gm, gap_g, unit_g = test_track(VERBAL, -0.04, numerical=True, panel_height=3.40)
        eq_t = formula(["(85 − 70)", "÷ 10", "= +1.50"], size=43)
        eq_g = formula(["(115 − 100)", "÷ 15", "= +1.00"], size=43)

        self.at("Spatial", lead=0.0)
        self.add(t)
        self.play(LaggedStart(Create(tm[0]), FadeIn(tm[1]), FadeIn(VGroup(*tm[2:])),
                              lag_ratio=0.3), run_time=0.28)
        self.play(Create(gap_t), FadeIn(eq_t[0]), run_time=0.30)
        spatial_sd = study_unit(t, unit_t, TEAL)
        self.play(FadeIn(eq_t[1]), GrowFromEdge(spatial_sd, LEFT), run_time=0.30)
        self.at("plus 1", lead=0.0)
        spatial_result = formula_tile(eq_t[2], TEAL)
        self.play(FadeIn(eq_t[2]), FadeIn(spatial_result), run_time=0.35)

        self.at("Verbal", lead=0.20)
        self.play(FadeOut(VGroup(t, tm, gap_t, eq_t, spatial_sd, spatial_result)), run_time=0.20)
        self.play(FadeIn(g), Create(gm[0]), FadeIn(VGroup(*gm[1:])), run_time=0.20)
        self.play(Create(gap_g), FadeIn(eq_g[0]), run_time=0.20)
        verbal_sd = study_unit(g, unit_g, GOLD)
        self.play(FadeIn(eq_g[1]), GrowFromEdge(verbal_sd, LEFT), run_time=0.20)
        self.at("plus", nth=1, lead=0.0)
        verbal_result = formula_tile(eq_g[2], GOLD)
        self.play(FadeIn(eq_g[2]), FadeIn(verbal_result), run_time=0.28)

        self.at("15 points above", lead=0.12)
        t2, tm2, gap_t2, _ = test_track(SPATIAL, 0.91, scale=0.244)
        g2, gm2, gap_g2, _ = test_track(VERBAL, -1.34, scale=0.244)
        gap_lab_t = T("15 pts", 24, WHITE).next_to(gap_t2, UP, buff=0.04)
        gap_lab_g = T("15 pts", 24, WHITE).next_to(gap_g2, UP, buff=0.04)
        _, tm_z, _, unit_t = test_track(SPATIAL, 0.91, scale=0.26)
        _, gm_z, _, unit_g = test_track(VERBAL, -1.34, scale=2.60 / 15)
        self.play(FadeOut(VGroup(gap_g, eq_g, verbal_sd, verbal_result, *gm[2:])), run_time=0.25)
        gold_marks = VGroup(*gm[:2])
        self.play(Transform(g, g2), Transform(gold_marks, gm2), FadeIn(t2), FadeIn(tm2),
                  run_time=0.65)
        self.play(Create(gap_t2), Create(gap_g2), FadeIn(gap_lab_t), FadeIn(gap_lab_g),
                  run_time=0.55)

        self.at("narrower spread")
        self.play(FadeOut(VGroup(gap_t2, gap_g2, gap_lab_t, gap_lab_g)), run_time=0.28)
        self.play(Transform(tm2, tm_z), Transform(gold_marks, gm_z),
                  Create(unit_t[0]), Create(unit_g[0]),
                  GrowFromEdge(study_unit(t2, unit_t, TEAL), LEFT),
                  GrowFromEdge(study_unit(g2, unit_g, GOLD), LEFT), run_time=1.80)
        self.play(FadeIn(unit_t[1]), FadeIn(unit_g[1]), run_time=0.45)
        self.finish()


PAIR_X = np.linspace(-2.65, 2.65, 17)
PAIR_RESIDUAL = np.array([0.17, -0.70, 0.91, -0.32, 0.34, -0.83, 0.45, 0.73, -0.14,
                          -0.66, 0.05, 0.92, -0.78, -0.36, 0.61, -0.50, 0.37])
PAIR_RESIDUAL -= np.mean(PAIR_RESIDUAL)
PAIR_RESIDUAL -= PAIR_X * np.dot(PAIR_X, PAIR_RESIDUAL) / np.dot(PAIR_X, PAIR_X)
PAIR_POSITIVE = 0.58
PAIR_NEGATIVE = -0.58
PAIR_TIGHT = 0.25
PAIR_WORKED_R = 0.20
# The residual is orthogonal to x, so this slope gives exactly the worked r.
PAIR_WORKED_SLOPE = (np.std(PAIR_RESIDUAL) / np.std(PAIR_X)
                     * PAIR_WORKED_R / np.sqrt(1 - PAIR_WORKED_R**2))


def paired_plot(compact=False):
    box = (-5.67, 0.28, -1.98, 2.31) if compact else (-5.38, 5.31, -2.09, 2.62)
    plot = Plot(box, (-3.45, 3.45), (-2.55, 2.55))
    plot.axes[0].set_color(TEAL)
    plot.axes[1].set_color(GOLD)
    x_label = label("Spatial score", (box[0] + box[1]) / 2, box[2] - 0.40, TEAL, 28)
    y_label = T("Verbal score", 28, GOLD).move_to([box[0], box[3] + 0.31, 0], aligned_edge=LEFT)
    return plot, VGroup(x_label, y_label)


def paired_surface(plot):
    return Rectangle(width=plot.x1 - plot.x0, height=plot.y1 - plot.y0,
                     fill_color="#303B4D", fill_opacity=1, stroke_width=0).move_to(
        [(plot.x0 + plot.x1) / 2, (plot.y0 + plot.y1) / 2, 0]
    ).set_z_index(-1)


def pair_y(i, slope, noise):
    return slope * PAIR_X[i] + noise * PAIR_RESIDUAL[i]


def points_for(plot, slope, noise):
    return VGroup(*[
        Dot(plot.pt(x, pair_y(i, slope, noise)), radius=0.113, color=TEXT)
        for i, x in enumerate(PAIR_X)
    ])


def trend(plot, slope):
    return plot.curve(lambda x: x * slope, -3.05, 3.05, color=WHITE, width=4.2)


class S05Correlation(SpokenScene):
    def construct(self):
        plot, labels = paired_plot()
        t, tm, _, u_t = test_track(SPATIAL, 0.91, scale=0.26)
        g, gm, _, u_g = test_track(VERBAL, -1.34, scale=2.60 / 15)
        h_axis, v_axis = plot.axes
        t_unit = study_unit(t, u_t, TEAL)
        g_unit = study_unit(g, u_g, GOLD)
        self.add(board(), t, t_unit, tm, u_t, g, g_unit, gm, u_g)

        self.at("pair two scores")
        teal_source = t[1].axes[0]
        gold_source = g[1].axes[0]
        surface = paired_surface(plot)
        other = VGroup(t[2], t[3], g[0], g[2], g[3], tm, gm, u_t, u_g, t_unit, g_unit)
        self.play(FadeOut(other), run_time=0.28)
        self.play(ReplacementTransform(t[0], surface),
                  ReplacementTransform(teal_source, h_axis),
                  ReplacementTransform(gold_source, v_axis), run_time=0.89)
        self.play(FadeIn(labels), FadeIn(schematic()), run_time=0.40)
        dots = points_for(plot, PAIR_POSITIVE, 1)
        i = 12
        x, y = PAIR_X[i], pair_y(i, PAIR_POSITIVE, 1)
        from_x = Line(plot.pt(x, plot.yr[0]), plot.pt(x, y), color=TEAL, stroke_width=3)
        from_y = Line(plot.pt(plot.xr[0], y), plot.pt(x, y), color=GOLD, stroke_width=3)
        self.play(Create(from_x), Create(from_y), run_time=0.84)
        self.play(FadeIn(dots[i]), run_time=0.29)
        self.play(FadeOut(VGroup(from_x, from_y)),
                  LaggedStart(*[FadeIn(dot, scale=0.6) for j, dot in enumerate(dots) if j != i],
                              lag_ratio=0.07), run_time=1.52)

        self.at("pearson's r describes")
        line = trend(plot, PAIR_POSITIVE)
        tag = label("Pearson’s r", 0, 3.10, WHITE, 32)
        self.play(Create(line), surface.animate.set_fill("#253247"), run_time=1.45)
        self.play(FadeIn(tag), run_time=0.40)

        self.at("the sign of r")
        up = label("+", 4.73, 2.55, WHITE, 45)
        down = label("−", 4.73, 2.55, WHITE, 45)
        self.play(FadeIn(up), run_time=0.42)
        self.play(Transform(line, trend(plot, PAIR_NEGATIVE)),
                  Transform(dots, points_for(plot, PAIR_NEGATIVE, 1)),
                  swap(up, down, run_time=2.1), run_time=2.16)

        self.at("ignoring the sign")
        self.play(FadeOut(down), run_time=0.34)
        self.at("how tightly", lead=0.60)
        self.play(Transform(dots, points_for(plot, PAIR_NEGATIVE, PAIR_TIGHT)),
                  surface.animate.set_fill("#303B4D"), run_time=2.29)
        self.finish()


class S06SharedVariation(SpokenScene):
    def construct(self):
        plot, labels = paired_plot()
        dots = points_for(plot, PAIR_NEGATIVE, PAIR_TIGHT)
        line = trend(plot, PAIR_NEGATIVE)
        tag = label("Pearson’s r", 0, 3.10, WHITE, 32)
        surface = paired_surface(plot)
        self.add(board(), surface, plot, labels, dots, line, tag, schematic())

        self.at("square r to find")
        small, small_labels = paired_plot(compact=True)
        small_surface = paired_surface(small)
        self.play(Transform(plot, small), Transform(surface, small_surface), Transform(labels, small_labels),
                  Transform(dots, points_for(small, PAIR_NEGATIVE, PAIR_TIGHT)),
                  Transform(line, trend(small, PAIR_NEGATIVE)), FadeOut(tag), run_time=1.10)
        panel = RoundedRectangle(width=5.60, height=4.02, corner_radius=0.17,
                                 fill_color="#2A3344", fill_opacity=1, stroke_color="#536074",
                                 stroke_width=1.8).move_to([3.35, 0.34, 0]).set_z_index(-0.8)
        self.play(FadeIn(panel), run_time=0.42)
        heading = label("Shared fraction = r²", 3.35, 1.66, WHITE, 33)
        heading_tile = formula_tile(heading, WHITE, 0.24)
        self.play(Write(heading), FadeIn(heading_tile), run_time=1.28)

        self.at("for r of 0 2", lead=0.72)
        self.play(Transform(dots, points_for(small, PAIR_WORKED_SLOPE, 1)),
                  Transform(line, trend(small, PAIR_WORKED_SLOPE)), run_time=0.48)
        example = label("Worked example", 3.35, 0.82, WHITE, 28)
        r = M(f"r = {PAIR_WORKED_R:.2f}", 34, WHITE).move_to([3.35, 0.15, 0])
        input_tile = formula_tile(r, WHITE, 0.33)
        self.play(FadeIn(example), FadeIn(r), FadeIn(input_tile), run_time=0.42)
        terms = VGroup(*[M(part, 29, WHITE) for part in ("0.20²", "= 0.04", "= 4%")])
        terms.arrange(RIGHT, buff=0.25).move_to([3.35, -0.91, 0])
        tiles = VGroup(*[formula_tile(term, WHITE, 0.34, padding=0.12) for term in terms])
        self.at("0 2 squared", lead=0.03)
        self.play(FadeIn(terms[0]), FadeIn(tiles[0]), run_time=0.50)
        self.at("gives 0 04")
        self.play(FadeIn(terms[1]), FadeIn(tiles[1]), run_time=0.60)
        self.at("or 4", lead=0.95)
        self.play(FadeIn(terms[2]), FadeIn(tiles[2]), run_time=0.50)

        self.at("the link leaves cause open", lead=0)
        self.play(FadeOut(VGroup(panel, heading, heading_tile, example, r, input_tile, *terms, *tiles)), run_time=0.48)
        x_test = boxed_label("Spatial score", TEAL, size=28).move_to([3.32, 1.06, 0])
        y_test = boxed_label("Verbal score", GOLD, size=28).move_to([3.32, -1.50, 0])
        self.play(LaggedStart(FadeIn(x_test), FadeIn(y_test), lag_ratio=0.66), run_time=1.27)

        self.at("either measure could influence", lead=0.32)
        a, b = x_test.get_bottom() + DOWN * 0.11, y_test.get_top() + UP * 0.11
        outgoing = Arrow(a, b, buff=0, color=WHITE, stroke_width=4, tip_length=0.21)
        incoming = Arrow(b, a, buff=0, color=WHITE, stroke_width=4, tip_length=0.21)
        self.play(GrowArrow(outgoing), run_time=0.40)
        self.at("could influence the other", lead=0.12)
        self.play(FadeOut(outgoing), run_time=0.20)
        self.play(GrowArrow(incoming), run_time=0.32)
        self.at("or a third factor")
        third = boxed_label("Third factor", WHITE, size=28).move_to([3.32, -0.22, 0])
        self.play(FadeOut(incoming), run_time=0.24)
        self.play(FadeIn(third), run_time=0.39)
        arms = VGroup(*[
            Arrow(there, target, buff=0.10, color=WHITE, stroke_width=4, tip_length=0.20)
            for there, target in ((third.get_top(), x_test.get_bottom()),
                                  (third.get_bottom(), y_test.get_top()))
        ])
        self.play(LaggedStart(*[GrowArrow(arrow) for arrow in arms], lag_ratio=0.48), run_time=1.22)
        self.finish()


def gap_bracket(plot, gold_mean, y=2.78):
    return interval(plot.pt(TEAL_MEAN, 0)[0], plot.pt(gold_mean, 0)[0], y)


def spread_bracket(plot):
    return interval(plot.pt(TEAL_MEAN, 0)[0],
                    plot.pt(TEAL_MEAN + SPREAD, 0)[0], -2.70)


class S07EffectSize(SpokenScene):
    def construct(self):
        small, labels = paired_plot(compact=True)
        dots = points_for(small, PAIR_WORKED_SLOPE, 1)
        line = trend(small, PAIR_WORKED_SLOPE)
        x_test = boxed_label("Spatial score", TEAL, size=28).move_to([3.32, 1.06, 0])
        y_test = boxed_label("Verbal score", GOLD, size=28).move_to([3.32, -1.50, 0])
        third = boxed_label("Third factor", WHITE, size=28).move_to([3.32, -0.22, 0])
        arms = VGroup(*[
            Arrow(a, b, buff=0.10, color=WHITE, stroke_width=4, tip_length=0.20)
            for a, b in ((third.get_top(), x_test.get_bottom()),
                         (third.get_bottom(), y_test.get_top()))
        ])
        surface = paired_surface(small)
        self.add(board(), surface, small, labels, dots, line, x_test, y_test, third, arms, schematic())

        self.at("to compare groups")
        plot, ruler, teal, gold, tm, gm = group_plot()
        base = plot.axes[0]
        self.play(FadeOut(VGroup(surface, labels, line, x_test, y_test, third, arms)),
                  Transform(small.axes[1], base.copy().set_color(GOLD)),
                  Transform(small.axes[0], base.copy().set_color(TEAL)),
                  FadeOut(dots), run_time=0.85)
        self.remove(small)
        self.add(ruler)
        self.play(LaggedStart(Create(teal[1]), Create(gold[1]), lag_ratio=0.27),
                  FadeIn(teal[0]), FadeIn(gold[0]), run_time=1.54)
        self.add(teal, gold)

        self.at("average gap against")
        gap = gap_bracket(plot, INITIAL_GOLD)
        measured_gap = highlight_range(tm.get_x(), gm.get_x(), 0.26, 4.28, WHITE, 0.37)
        self.play(GrowFromPoint(tm, tm.get_start()), GrowFromPoint(gm, gm.get_start()),
                  Create(gap), GrowFromEdge(measured_gap, LEFT), run_time=0.93)
        gap_name = interval_label("Mean gap", gap, 0.13)
        self.play(FadeIn(gap_name), run_time=0.38)

        self.at("spread of individual scores")
        self.play(FadeOut(measured_gap), run_time=0.70)

        self.at("standardized mean difference", lead=0.31)
        term = label("Standardized mean difference", 0, -2.88, WHITE, 30)
        term_tile = formula_tile(term, WHITE, 0.23)
        self.play(FadeIn(term), FadeIn(term_tile), run_time=0.42)
        self.at("expresses that gap")
        self.play(FadeOut(VGroup(term_tile, term)), run_time=0.57)

        self.at("spread units", lead=0.08)
        spread = spread_bracket(plot)
        spread_name = interval_label("Pooled SD", spread, -0.10)
        self.play(Create(spread), run_time=0.66)
        self.play(FadeIn(spread_name), run_time=0.30)

        self.at("divide the difference")
        eq = formula(["d =", "mean gap", "÷", "pooled SD"], y=3.18, size=34)
        num_tile = formula_tile(eq[1], WHITE, 0.29)
        sd_tile = formula_tile(eq[3], WHITE, 0.29)
        self.play(FadeOut(VGroup(gap, gap_name)), run_time=0.30)
        self.play(FadeIn(eq[0]), run_time=0.30)
        self.play(FadeIn(eq[1], shift=UP * 0.14), FadeIn(num_tile), run_time=1.24)
        self.at("by the combined spread")
        self.play(FadeOut(VGroup(spread, spread_name)), FadeIn(VGroup(eq[2], eq[3], sd_tile), shift=UP * 0.13),
                  run_time=1.32)
        self.finish()


def meeting_marker(plot):
    x = (TEAL_MEAN + INITIAL_GOLD) / 2
    p = plot.pt(x, normal_height(x, TEAL_MEAN))
    return Circle(radius=0.15, color=WHITE, stroke_width=3.5).move_to(p)


def prediction():
    return question_card(QUESTION, y=-3.05, size=36, color=WHITE)


class S08Predict(SpokenScene):
    def construct(self):
        plot, ruler, teal, gold, tm, gm = group_plot()
        eq = formula(["d =", "mean gap", "÷", "pooled SD"], y=3.18, size=34)
        eq_all = VGroup(eq, formula_tile(eq[1], WHITE, 0.29), formula_tile(eq[3], WHITE, 0.29))
        self.add(board(), ruler, teal, gold, tm, gm, schematic(), eq_all)

        self.at("imagine sliding")
        a = np.array([gm.get_x() + 0.12, BASE + 0.63, 0])
        arrow = Arrow(a, a + RIGHT * 1.67, buff=0, color=WHITE, stroke_width=8,
                      tip_length=0.32)
        self.play(FadeOut(eq_all), GrowArrow(arrow),
                  gold[0].animate.set_fill(GOLD, 0.49), run_time=1.52)

        self.at("keeping both spreads fixed")
        spread = spread_bracket(plot)
        self.play(Create(spread), teal[0].animate.set_fill(TEAL, 0.49), run_time=1.37)

        self.at("its average moves")
        focus = Circle(radius=0.14, color=GOLD, stroke_width=3.2).move_to(gm.get_end())
        self.play(Create(focus), gold[0].animate.set_fill(GOLD, 0.58), run_time=0.94)
        self.play(FadeOut(VGroup(focus, spread)), run_time=0.58)

        self.at("what happens to the area")
        self.play(FadeOut(arrow), FadeIn(prediction()), run_time=0.65)
        marker = meeting_marker(plot)
        self.play(Create(marker), gold[0].animate.set_fill(GOLD, 0.32),
                  teal[0].animate.set_fill(TEAL, 0.32), run_time=2.58, rate_func=linear)
        self.finish()


class S09Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        plot, ruler, teal, gold, tm, gm = group_plot()
        self.add(board(), ruler, teal, gold, tm, gm, schematic(),
                 prediction(), meeting_marker(plot))
        self.wait(4.5)


class S10Overlap(SpokenScene):
    def construct(self):
        plot, ruler, teal, gold, tm, gm = group_plot()
        question, marker = prediction(), meeting_marker(plot)
        self.add(board(), ruler, teal, gold, tm, gm, schematic(), question, marker)
        center = ValueTracker(INITIAL_GOLD)

        self.at("the shared area shrinks")
        shade = always_redraw(lambda: common_area(plot, center.get_value()).set_z_index(1))
        self.play(FadeOut(VGroup(question, marker)), FadeIn(shade), run_time=0.46)
        gold.add_updater(lambda m: m.become(normal_trace(plot, center.get_value(), GOLD)))
        gm.add_updater(lambda m: m.become(mean_mark(plot, center.get_value()).set_z_index(2)))
        self.play(center.animate.set_value(0.77), run_time=1.77, rate_func=linear)

        self.at("the gold mean moves away")
        self.play(center.animate.set_value(0.93), run_time=2.28, rate_func=linear)
        self.at("while spread stays fixed")
        spread = spread_bracket(plot)
        spread_text = interval_label("Pooled SD", spread, -0.10)
        self.play(center.animate.set_value(1.01), Create(spread), run_time=1.65, rate_func=linear)
        self.play(FadeIn(spread_text), run_time=0.38)

        self.at("that makes the gap larger")
        gap = always_redraw(lambda: gap_bracket(plot, center.get_value()))
        self.play(FadeIn(gap), run_time=0.31)
        self.play(center.animate.set_value(FINAL_GOLD), run_time=2.08, rate_func=linear)
        gold.clear_updaters()
        gm.clear_updaters()
        gap.clear_updaters()
        shade.clear_updaters()

        self.at("people in both groups")
        x = (TEAL_MEAN + FINAL_GOLD) / 2
        similar = mean_mark(plot, x).set_z_index(3)
        score_ray = Line(plot.pt(x, 0.35), plot.pt(x, normal_height(x, TEAL_MEAN)),
                         color=WHITE, stroke_width=3.2, stroke_opacity=0.72).set_z_index(2)
        self.play(GrowFromPoint(similar, similar.get_start()), Create(score_ray),
                  shade.animate.set_fill(WHITE, 0.37), run_time=1.62)
        self.play(FadeOut(score_ray), run_time=0.62)
        self.finish()


INSET_X = 4.19
P_READOUT_Y = -0.55
P_THRESHOLD = 2.02
LARGER_SAMPLE_FACTOR = 1.7
SAMPLE_SIZE_LABEL = "Sample size n ↑"


def sampling_inset():
    card = RoundedRectangle(width=4.35, height=3.30, corner_radius=0.16,
                            stroke_color="#61708A", stroke_width=2,
                            fill_color="#202837", fill_opacity=1).move_to([INSET_X, 1.85, 0])
    plot = Plot((INSET_X - 1.93, INSET_X + 1.93, 1.11, 2.79), (-3.45, 3.45), (0, 1.14),
                xticks=[(0, "0")], size=28, color=TEXT, stroke=2.1)
    plot.axes[1].set_opacity(0)
    title = label("Sampling distribution", INSET_X, 2.98, TEXT, 28)
    null = label("Assume zero true gap", INSET_X, 0.44, TEXT, 28)
    return card, plot, title, null


def null_height(x):
    return np.exp(-x * x / 2)


def extreme_tails(plot, threshold):
    return VGroup(
        filled_area(plot, null_height, plot.xr[0], -threshold, VIOLET, 0.88),
        filled_area(plot, null_height, threshold, plot.xr[1], VIOLET, 0.88),
    )


def extreme_markers(plot, threshold):
    return VGroup(*[
        Line(plot.pt(x, 0), plot.pt(x, null_height(x) + 0.22),
             color=VIOLET, stroke_width=3.7)
        for x in (-threshold, threshold)
    ])


def same_score(plot, mean=FINAL_GOLD):
    return mean_mark(plot, (TEAL_MEAN + mean) / 2).set_z_index(3)


def test_readout(text, x, y, width=4.65):
    chip = boxed_label(text, VIOLET, size=28, box=(width, 0.78), fill_opacity=0.34)
    chip.label.set_color(WHITE)
    return chip.move_to([x, y, 0]).set_z_index(6)


def null_inset():
    card = RoundedRectangle(width=4.35, height=3.30, corner_radius=0.16,
                            stroke_color="#61708A", stroke_width=2,
                            fill_color="#202837", fill_opacity=1).move_to([INSET_X, 1.85, 0])
    plot = Plot((INSET_X - 1.93, INSET_X + 1.93, 1.24, 3.04), (-3.45, 3.45), (0, 1.14),
                xticks=[(0, "0")], size=28, color=TEXT, stroke=2.1)
    plot.axes[1].set_opacity(0)
    null = label("If true gap were zero", INSET_X, 0.48, TEXT, 28)
    return card, plot, null


class S11Significance(SpokenScene):
    def construct(self):
        plot, ruler, teal, gold, tm, gm = group_plot(FINAL_GOLD)
        shade = common_area(plot, FINAL_GOLD, opacity=0.37).set_z_index(1)
        spread = spread_bracket(plot)
        spread_text = interval_label("Pooled SD", spread, -0.10)
        gap = gap_bracket(plot, FINAL_GOLD)
        same = same_score(plot)
        self.add(board(), ruler, teal, gold, tm, gm, shade, spread, spread_text, gap,
                 same, schematic())

        self.at("under the statistical model")
        compact, compact_ruler, compact_teal, compact_gold, compact_tm, compact_gm = group_plot(
            FINAL_GOLD, INSET_SCORE_BOUNDS)
        self.play(FadeOut(VGroup(spread, spread_text, gap, same)),
                  Transform(ruler, compact_ruler), Transform(teal, compact_teal),
                  Transform(gold, compact_gold), Transform(tm, compact_tm), Transform(gm, compact_gm),
                  Transform(shade, common_area(compact, FINAL_GOLD, opacity=0.37).set_z_index(1)),
                  run_time=0.60)
        card, test, null = null_inset()
        card.set_z_index(4)
        test.set_z_index(5)
        null.set_z_index(6)
        shape = test.curve(null_height, color=WHITE, width=3.5).set_z_index(6)
        null_fill = filled_area(test, null_height, *test.xr, WHITE, 0.32).set_z_index(5)
        self.play(FadeIn(card), Create(test), Create(shape), FadeIn(null_fill),
                  run_time=1.10)

        self.at("a p value gives")
        markers = extreme_markers(test, P_THRESHOLD).set_z_index(7)
        tails = extreme_tails(test, P_THRESHOLD).set_z_index(5)
        tails_text = test_readout("p-value", INSET_X, P_READOUT_Y, width=2.85)
        self.play(LaggedStart(*[Create(mark) for mark in markers], lag_ratio=0.25),
                  run_time=0.80)
        self.add(markers)
        self.play(FadeIn(tails), null_fill.animate.set_fill(WHITE, 0.05),
                  FadeIn(tails_text), run_time=0.90)

        self.at("here the model assumes")
        center = Line(test.pt(0, 0.05), test.pt(0, 0.99),
                      stroke_width=2.5, color=TEXT, stroke_opacity=0.85).set_z_index(5)
        self.play(Create(center), null_fill.animate.set_fill(WHITE, 0.22),
                  FadeIn(null), run_time=1.10)

        self.at("below a chosen cutoff")
        self.play(Indicate(markers, color=VIOLET, scale_factor=1.16),
                  tails.animate.set_fill(VIOLET, 0.95), run_time=0.85)

        self.at("statistically significant")
        cutoff = test_readout("p < cutoff", INSET_X, P_READOUT_Y, width=2.85)
        sig = test_readout("Statistically significant", -2.75, -2.99)
        self.play(FadeIn(sig, shift=LEFT * 0.36),
                  swap(tails_text, cutoff, run_time=0.65), run_time=0.65)

        self.at("significant is not large")
        meaning = test_readout("Significant is not large", -2.75, -2.99)
        self.play(swap(sig, meaning, run_time=0.70))
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        compact, ruler, teal, gold, tm, gm = group_plot(FINAL_GOLD, INSET_SCORE_BOUNDS)
        shade = common_area(compact, FINAL_GOLD, opacity=0.37).set_z_index(1)
        card, test, null = null_inset()
        card.set_z_index(4)
        test.set_z_index(5)
        null.set_z_index(6)
        shape = test.curve(null_height, color=WHITE, width=3.5).set_z_index(6)
        center = Line(test.pt(0, 0.05), test.pt(0, 0.99),
                      stroke_width=2.5, color=TEXT, stroke_opacity=0.85).set_z_index(5)
        inset = VGroup(card, test, null, shape, center,
                       extreme_tails(test, P_THRESHOLD).set_z_index(5),
                       extreme_markers(test, P_THRESHOLD).set_z_index(7),
                       filled_area(test, null_height, *test.xr, WHITE, 0.22).set_z_index(5),
                       test_readout("p < cutoff", INSET_X, P_READOUT_Y, width=2.85),
                       test_readout("Significant is not large", -2.75, -2.99))
        self.add(board(), ruler, teal, gold, tm, gm, shade, inset, schematic())

        self.at("a small")
        self.play(FadeOut(VGroup(*inset[1:])), run_time=0.36)
        self.play(FadeOut(inset[0], shift=RIGHT * 0.12), FadeOut(shade), run_time=0.44)
        plot, full_ruler, full_teal, full_gold, full_tm, full_gm = group_plot()
        self.play(Transform(ruler, full_ruler), Transform(teal, full_teal), Transform(gold, full_gold),
                  Transform(tm, full_tm), Transform(gm, full_gm),
                  run_time=1.15)
        t_dots = score_strip(plot, TEAL_MEAN, TEAL, 0.96)
        g_dots = score_strip(plot, INITIAL_GOLD, GOLD, 3.03)
        self.play(LaggedStart(FadeIn(t_dots), FadeIn(g_dots), lag_ratio=0.42), run_time=1.30)

        self.at("check each group's shape")
        for strip, mean in ((t_dots, TEAL_MEAN), (g_dots, INITIAL_GOLD)):
            points = [plot.pt(x, normal_height(x, mean)) for x in score_values(mean)]
            self.play(LaggedStart(*[dot.animate.move_to(p) for dot, p in zip(strip, points)],
                                  lag_ratio=0.036), run_time=1.05)
        self.play(FadeOut(VGroup(t_dots, g_dots)), run_time=0.32)

        self.at("gap in spread units")
        gap = gap_bracket(plot, INITIAL_GOLD)
        spread = spread_bracket(plot)
        sd = interval_label("Pooled SD", spread, -0.10)
        self.play(Create(gap), run_time=0.85)
        self.play(Create(spread), run_time=0.80)
        self.play(FadeIn(sd), run_time=0.35)

        self.at("still mix")
        self.play(FadeIn(common_area(plot, INITIAL_GOLD).set_z_index(1)), run_time=1.35)
        self.finish()


class S13End(EndCard):
    LINE = "Judge the gap against the spread of the scores."
