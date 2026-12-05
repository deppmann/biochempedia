"""Beyond One Average: Spread and Effect Size.

Gold: old-age words / Group A. Teal: other words / Group B.
Red: outliers and chance tails. Blue: infrared timing and shared spread.
Slate: hallway, plotting surface and axes. White: centers, quantities and labels.
"""
from statistics import NormalDist

from bp_parts import *
from bp_style import EndCard


SLATE = "#293846"
FLOOR = "#394957"
RAIL = "#627889"
DEN = (2 * PI) ** 0.5
ORIGINAL = (8.28, 7.30)
INFRARED = (6.27, 6.39)
WALK_SD = (2.15, 1.11)
SCORES = (10, 12, 13, 14, 15, 16, 17, 18, 20)
LANES = (0.05, -1.23)
GROUP_COLORS = (GOLD, TEAL)
SCATTER_X = (0.9, 1.8, 2.6, 3.5, 4.2, 5.0, 5.8, 6.65, 7.5, 8.3, 9.15)
TIGHT_OFFSETS = (0.23, -0.24, 0.14, -0.17, 0.29, -0.22, 0.12, -0.19, 0.19, -0.12, 0.16)
WIDE_OFFSETS = (0.75, -1.51, 1.88, -1.68, 1.30, -1.0, 1.9, -1.6, 0.98, -1.12, 0.69)
QUEST = "Weak or\nstrong link?"
CHOICES_AT = (4.05, -0.45, 0)
CUE_OPTIONS = dict(y=1.35, left=2.58, max_w=3.7, size=36, chip_size=32)


def pos(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, size=32, color=TEXT):
    return T(text, size, color).move_to(pos(x, y))


def panel(left, right, bottom, top, color=SLATE):
    return Rectangle(width=right - left, height=top - bottom,
                     stroke_width=0, fill_color=color, fill_opacity=1).move_to(
        pos((left + right) / 2, (bottom + top) / 2)
    )


def hallway():
    """The same plan and beam positions in the hook, title and return."""
    floor = panel(-6.15, 6.15, 0.92, 3.32, FLOOR)
    edges = VGroup(*[
        Line(pos(-6.15, y), pos(6.15, y), color=RAIL, stroke_width=3)
        for y in (0.92, 3.32)
    ])
    seams = VGroup(*[
        Line(pos(x, 1.0), pos(x, 1.29), color=RAIL, stroke_width=1.8)
        for x in (-4.7, -3.15, -1.58, 0, 1.58, 3.15, 4.7)
    ])
    length = label("9.75 m hallway", -3.62, 2.91, 30)
    # The label occupies a fascia above the walkthrough.
    fascia = panel(-6.15, 6.15, 2.60, 3.32, SLATE)
    return VGroup(floor, seams, fascia, edges, length)


def stopwatch():
    center = pos(3.96, 1.89)
    face = Circle(radius=0.49, color=GOLD, stroke_width=4,
                  fill_color=BG, fill_opacity=1).move_to(center)
    crown = RoundedRectangle(width=0.25, height=0.14, corner_radius=0.035,
                             stroke_width=0, fill_color=GOLD, fill_opacity=1)
    crown.move_to(center + UP * 0.56)
    ticks = VGroup(*[
        Line(center + 0.37 * np.array([np.cos(a), np.sin(a), 0]),
             center + 0.42 * np.array([np.cos(a), np.sin(a), 0]), color=GOLD, stroke_width=2)
        for a in np.linspace(0, TAU, 8, endpoint=False)
    ])
    hand = Line(center, center + UP * 0.32, color=GOLD, stroke_width=4)
    return VGroup(face, crown, ticks, hand), hand


def beams():
    pairs = VGroup()
    for x in (-5.35, 5.35):
        beam = panel(x - 0.21, x + 0.21, 1.10, 2.41, BLUE).set_fill(opacity=0.44)
        ray = DashedLine(pos(x, 1.10), pos(x, 2.41), color=BLUE, stroke_width=6, dash_length=0.13)
        ends = VGroup(*[
            RoundedRectangle(width=0.31, height=0.17, corner_radius=0.045, stroke_width=0,
                             fill_color=BLUE, fill_opacity=1).move_to(pos(x, y))
            for y in (1.08, 2.43)
        ])
        pairs.add(VGroup(beam, ray, ends))
    return pairs


def walk_axis(percent=False):
    axis = Plot((-5.8, 5.8, -2.45, -1.98), (0, 10), (0, 1),
                xticks=[(i, f"{10 * i}%" if percent else str(i)) for i in range(0, 11, 2)],
                xlabel="" if percent else "Walking time (s)", size=28, label_size=29)
    axis.axes.remove(axis.axes[1])
    return axis


def walk_rows():
    return VGroup(
        label("Old-age words", -4.61, 0.60, 29, GOLD),
        label("Other words", -4.75, -0.68, 29, TEAL),
    )


def timing_bar(plot, value, y, color):
    left, right = plot.pt(0, 0)[0], plot.pt(value, 0)[0]
    return panel(left, right, y - 0.29, y + 0.29, color)


def timing_label(plot, value, y, color, size=32, format_string="{:.2f} s"):
    return M(format_string.format(value), size, color).next_to(
        pos(plot.pt(value, 0)[0], y), RIGHT, buff=0.22
    )


def timing_chart(values):
    axis = walk_axis()
    rows = walk_rows()
    bars = VGroup(*[timing_bar(axis, v, y, c) for v, y, c in zip(values, LANES, GROUP_COLORS)])
    numbers = VGroup(*[timing_label(axis, v, y, c) for v, y, c in zip(values, LANES, GROUP_COLORS)])
    return axis, rows, bars, numbers


def data_plot(last=20):
    plot = Plot((-5.8, 5.8, -2.18, -1.40), (8, 50), (0, 1),
                xticks=(10, 15, 20, 30, 40, 50), xlabel="Score", size=28, label_size=30)
    plot.axes.remove(plot.axes[1])
    board = panel(-5.8, 5.8, -2.18, 2.72)
    marks = VGroup(*[
        Dot(pos(plot.pt(score, 0)[0], -1.26), radius=0.106,
            color=RED if score > 20 else GOLD)
        for score in (*SCORES[:-1], last)
    ])
    return plot, board, marks


def schematic():
    return scope_tag(size=28, color=TEXT)


def normal(x, mean=0):
    return np.exp(-0.5 * (x - mean) ** 2) / DEN


def density_plot(null=False):
    ticks = (0,) if null else (-3, -2, -1, 0, 1, 2, 3)
    plot = Plot((-5.75, 5.75, -2.02, 2.63), (-3.65, 3.65), (0, 0.42),
                xticks=ticks, xlabel="Mean difference" if null else "Score (SD units)",
                size=28, label_size=30)
    board = panel(plot.x0, plot.x1, plot.y0, plot.y1)
    return plot, board


def area(plot, fn, color, opacity, low=None, high=None):
    left = plot.xr[0] if low is None else low
    right = plot.xr[1] if high is None else high
    xs = np.linspace(left, right, 130)
    vertices = [plot.pt(left, 0), *[plot.pt(x, fn(x)) for x in xs], plot.pt(right, 0)]
    return Polygon(*vertices, stroke_width=0, fill_color=color, fill_opacity=opacity)


def growing_area(plot, fn, color, opacity, start, end, progress):
    def portion():
        tip = start + (end - start) * max(0.0001, progress.get_value())
        return area(plot, fn, color, opacity, low=min(start, tip), high=max(start, tip))

    return always_redraw(portion)


def density_body(plot, mean, color, opacity=0.30):
    def fn(x):
        return normal(x, mean)

    return VGroup(area(plot, fn, color, opacity), plot.curve(fn, color=color, width=5))


def bracket(a, b, color=TEXT, tick=0.13):
    return VGroup(Line(a, b, color=color, stroke_width=3),
                  Line(a - UP * tick, a + UP * tick, color=color, stroke_width=3),
                  Line(b - UP * tick, b + UP * tick, color=color, stroke_width=3))


def mean_stem(plot, mean, color=TEXT, y=0, end=None):
    top = plot.pt(mean, normal(mean, mean)) if end is None else pos(plot.pt(mean, 0)[0], end)
    return DashedLine(plot.pt(mean, y), top, color=color, stroke_width=5, dash_length=0.16)


def paired_curves():
    plot, board = density_plot()
    teal, gold = density_body(plot, -0.4, TEAL), density_body(plot, 0.4, GOLD)
    means = VGroup(mean_stem(plot, -0.4, TEAL), mean_stem(plot, 0.4, GOLD))
    shared = area(plot, lambda x: min(normal(x, -0.4), normal(x, 0.4)), TEXT, 0.34)
    return plot, board, teal, gold, means, shared


def gap_bracket(plot):
    a, b = (pos(plot.pt(x, 0)[0], 2.78) for x in (-0.4, 0.4))
    return VGroup(panel(a[0], b[0], 2.70, 2.86, TEXT), bracket(a, b))


def gap_title(text):
    return label(text, 0, 3.40, 33)


def sd_ruler(plot, start, y, color=BLUE):
    a, b = (pos(plot.pt(x, 0)[0], y) for x in (start, start + 1))
    return bracket(a, b, color)


def scatter_points(plot, offsets):
    return VGroup(*[
        Dot(plot.pt(x, downhill(x) + offset), radius=0.22, color=BLUE,
            stroke_color=BG, stroke_width=2.0)
        for x, offset in zip(SCATTER_X, offsets)
    ])


def downhill(x):
    return 9.2 - 0.82 * x


def scatter():
    plot = Plot((-5.12, 1.84, -2.46, 2.50), (0, 10), (0, 10), color=RAIL, stroke=4)
    board = panel(plot.x0, plot.x1, plot.y0, plot.y1)
    grid = VGroup(*[
        Line(plot.pt(x, 0), plot.pt(x, 10), color=RAIL, stroke_width=1.4, stroke_opacity=0.42)
        for x in (2, 4, 6, 8)
    ], *[
        Line(plot.pt(0, y), plot.pt(10, y), color=RAIL, stroke_width=1.4, stroke_opacity=0.42)
        for y in (2, 4, 6, 8)
    ])
    names = VGroup(label("Score 1", -1.64, -3.04, 30),
                   label("Score 2", -5.68, 0.02, 30).rotate(PI / 2))
    return plot, VGroup(board, grid), names, scatter_points(plot, TIGHT_OFFSETS)


def predict_card():
    card = question_card(QUEST, ("Weak", "Strong"), chips_at=CHOICES_AT, **CUE_OPTIONS)
    for choice in card.chips:
        choice[0].stretch_to_fit_width(2.72)
        choice[0].stretch_to_fit_height(0.76)
        choice[0].set_fill("#647789", opacity=1)
        choice[0].set_stroke(width=3.5)
    card.chips.arrange(DOWN, buff=0.26).move_to(CHOICES_AT)
    return card


def coin_mark(x, y):
    face = Circle(radius=0.82, color=GOLD, stroke_width=4,
                  fill_color=GOLD, fill_opacity=0.84).move_to(pos(x, y))
    rim = Circle(radius=0.69, color=BG, stroke_width=2, stroke_opacity=0.75).move_to(face)
    profile = Polygon(*[
        pos(x + a * 1.55, y + b * 1.55) for a, b in (
            (-0.29, -0.31), (-0.08, -0.17), (-0.12, -0.04), (-0.17, 0.08),
            (-0.13, 0.23), (-0.02, 0.31), (0.13, 0.27), (0.17, 0.12),
            (0.28, 0.02), (0.19, -0.03), (0.18, -0.14), (0.05, -0.16),
            (0.04, -0.21), (0.28, -0.31)
        )
    ], stroke_width=0, fill_color=BG, fill_opacity=1)
    return VGroup(face, rim, profile)


def title_scores(y, in_margins=False):
    columns = (-6.58, -6.26, 6.26, 6.58) if in_margins else (-5.80, -5.40, 5.40, 5.80)
    return VGroup(*[
        Dot(pos(x, y), radius=0.12, color=GROUP_COLORS[i % 2])
        for i, x in enumerate(columns)
    ])


class S00Hook(SpokenScene):
    def construct(self):
        hall = hallway()
        axis, rows, bars, numbers = timing_chart(ORIGINAL)
        watch, hand = stopwatch()
        question = label("The whole story?", -1.85, 1.79, 45)
        self.add(hall, axis, watch, question)
        self.at("Can a stopwatch")
        self.play(Rotate(hand, PI * 1.35, about_point=hand.get_start()), run_time=2.40)
        self.at("Students shown words")
        self.play(FadeOut(question), FadeIn(rows[0]), run_time=0.58)
        self.play(GrowFromEdge(bars[0], LEFT), run_time=1.48)

        terms = VGroup(M("8.28 s", 40, GOLD), M("−", 40), M("7.30 s", 40, TEAL),
                       M("≈ 1 s", 40)).arrange(RIGHT, buff=0.30).move_to(pos(-1.25, 1.82))
        self.at("8 .28 seconds")
        self.play(FadeIn(numbers[0]), FadeIn(terms[0]), run_time=0.77)
        self.at("Subtract the other")
        self.play(FadeIn(rows[1]), FadeIn(terms[1]), run_time=0.43)
        self.play(GrowFromEdge(bars[1], LEFT), run_time=0.57)
        self.at("7 .30 seconds", lead=0.10)
        self.play(FadeIn(numbers[1]), FadeIn(terms[2]), run_time=0.92)
        self.at("That's nearly")
        y = LANES[0]
        excess = panel(axis.pt(ORIGINAL[1], 0)[0], axis.pt(ORIGINAL[0], 0)[0],
                       y - 0.29, y + 0.29, GOLD)
        self.play(bars.animate.set_fill(opacity=0.38), GrowFromEdge(excess, LEFT),
                  FadeIn(terms[3]), run_time=1.15)
        self.at("A later study")
        self.play(FadeOut(VGroup(watch, terms, bars, numbers, excess)), run_time=0.72)
        sensor = beams()
        self.play(LaggedStart(*[FadeIn(pair) for pair in sensor], lag_ratio=0.3), run_time=0.58)
        _, _, new_bars, new_numbers = timing_chart(INFRARED)
        infrared = label("Blind infrared timing", -0.35, 1.80, 37, BLUE)
        self.at("hidden infrared sensors", lead=0.06)
        self.play(FadeIn(infrared), *[GrowFromEdge(b, LEFT) for b in new_bars], run_time=0.96)
        self.play(FadeIn(new_numbers), run_time=0.37)
        self.at("no clear slowdown")
        conclusion = label("No clear slowdown", -0.35, 1.80, 40)
        self.play(swap(infrared, conclusion), run_time=0.79)
        self.wait(0.86)
        individual_scores = title_scores(1.45)
        self.play(FadeOut(conclusion), FadeOut(sensor), FadeOut(rows), FadeOut(new_numbers),
                  ReplacementTransform(new_bars[0], individual_scores[0]),
                  ReplacementTransform(new_bars[1], individual_scores[3]), run_time=1.63)
        self.play(FadeIn(individual_scores[1:3]), run_time=0.55)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Beyond One Average: Spread and Effect Size"
    LESSON = "Making Sense of Data: Distributions, Significance and Replication"

    def construct(self):
        lesson = label(self.LESSON, 0, 0.30, 29)
        title = T(self.TITLE, 44, TEXT, font=TITLE_FONT).move_to(pos(0, -0.77))
        dots = title_scores(1.45)
        self.add(hallway(), walk_axis(), dots, lesson, title)
        margins = title_scores(0.83, in_margins=True)
        self.play(*[dot.animate.move_to(target) for dot, target in zip(dots, margins)], run_time=0.53)
        self.play(*[dot.animate.set_y(-1.36) for dot in dots], run_time=1.20)
        self.wait(0.20)


class S02CenterAndSkew(SpokenScene):
    def construct(self):
        plot, board, marks = data_plot()
        hall, old_axis, incoming = hallway(), walk_axis(), title_scores(-1.36, in_margins=True)
        marks.set_z_index(2)
        incoming.set_z_index(2)
        self.add(hall, old_axis, incoming)
        self.at("A distribution shows")
        self.play(FadeOut(hall), FadeIn(board), FadeOut(old_axis.tick_labels), FadeOut(old_axis.ticks),
                  FadeOut(old_axis.xlabel), ReplacementTransform(old_axis.axes, plot.axes),
                  run_time=0.80)
        self.add(plot, schematic())
        self.play(
            *[ReplacementTransform(source, target) for source, target in zip(incoming, marks[:4])],
            LaggedStart(*[FadeIn(d, shift=DOWN * 0.8) for d in marks[4:]], lag_ratio=0.42),
            run_time=2.30,
        )
        count = len(SCORES)
        initial_sum, final_sum = sum(SCORES), sum(SCORES) + 47 - SCORES[-1]
        total, center = ValueTracker(initial_sum), ValueTracker(initial_sum / count)
        sum_box = Readout([("Sum", total.get_value, "{:.0f}", GOLD)],
                          at=pos(-3.68, 0.63), widest=[final_sum], size=31)
        count_box = Readout([("Count", lambda: count, "{:.0f}", TEXT)],
                            at=pos(-0.33, 0.63), size=31)
        mean_formula = label("Mean = sum ÷ count", 0, 2.13, 40)
        mean_number = counter("Mean = {:.0f}", center, pos(3.46, 0.63), size=35)
        marker = plot.dot(center.get_value, lambda: 0.32, color=TEXT, ring=BG, radius=0.13)
        self.at("The mean is")
        self.play(FadeIn(mean_formula), FadeIn(marker), run_time=0.82)
        self.at("sum of scores")
        self.play(FadeIn(sum_box), run_time=0.62)
        self.at("divided by the count")
        self.play(FadeIn(count_box), run_time=0.55)
        self.play(FadeIn(mean_number), run_time=0.52)

        self.at("An outlier is")
        outlier = marks[-1]
        far_x = plot.pt(47, 0)[0]
        span = panel(outlier.get_x(), far_x, -1.66, -0.86, RED).set_fill(opacity=0.52)
        movement = Arrow(outlier.get_center() + RIGHT * 0.11, pos(far_x - 0.14, outlier.get_y()),
                         buff=0, color=RED, stroke_width=11, tip_length=0.23)
        self.play(GrowFromEdge(span, LEFT), GrowArrow(movement),
                  outlier.animate.set_x(far_x).set_color(RED), run_time=1.83)
        outlier_label = place_label(T("Outlier", 32, RED), outlier, dirs=(UP,), buff=0.40)
        self.play(FadeIn(outlier_label), run_time=0.60)
        self.at("A high outlier can")
        sum_track = (-4.88, 4.88)
        y0, y1 = 1.37, 1.61
        edge = sum_track[0] + (sum_track[1] - sum_track[0]) * initial_sum / final_sum
        base = panel(sum_track[0], edge, y0, y1, GOLD)
        addition = panel(edge, sum_track[1], y0, y1, RED)
        self.play(GrowFromEdge(base, LEFT), FadeOut(VGroup(movement, span)), run_time=1.16)
        self.at("because it adds")
        self.play(total.animate.set_value(final_sum), GrowFromEdge(addition, LEFT), run_time=1.24)
        self.play(center.animate.set_value(final_sum / count), run_time=1.35)
        self.wait(0.60)
        self.play(FadeOut(VGroup(sum_box, count_box, mean_formula, mean_number, marker, base, addition, outlier_label)),
                  run_time=1.62)
        self.finish()


class S03SpreadAndNormal(SpokenScene):
    def construct(self):
        score, board, dots = data_plot(47)
        scope = schematic()
        self.add(board, score, dots, scope)
        positions = [d.get_center().copy() for d in dots]
        outlier_scores = (*SCORES[:-1], 47)
        self.at("The median is")
        row = [pos(x, 0.72) for x in np.linspace(-4.65, 4.65, len(dots))]
        shelf = panel(-5.24, 5.24, -0.28, 1.22, FLOOR)
        row_values = VGroup(*[
            M(str(value), 29, RED if value == 47 else TEXT).move_to(pos(point[0], 0.06))
            for value, point in zip(outlier_scores, row)
        ])
        dots.set_z_index(2)
        self.play(GrowFromEdge(shelf, LEFT),
                  LaggedStart(*[d.animate.move_to(p) for d, p in zip(dots, row)], lag_ratio=0.10),
                  run_time=1.08)
        median_cell = panel(-0.47, 0.47, -0.28, 1.22, TEXT).set_fill(opacity=0.25)
        median = place_label(T("Median", 35), median_cell, dirs=(UP,), buff=0.25)
        self.at("the middle", lead=0.10)
        self.play(GrowFromCenter(median_cell), FadeIn(row_values), run_time=0.67)
        row_values.set_z_index(2)
        self.play(FadeIn(median), run_time=0.65)
        self.at("Center alone")
        self.play(FadeOut(VGroup(median_cell, median, row_values, shelf)),
                  *[d.animate.move_to(p) for d, p in zip(dots, positions)], run_time=1.72)


        center_score = np.mean(outlier_scores)
        mean_x, mean_y, _ = score.pt(center_score, 0.32)
        center = Dot(pos(mean_x, mean_y), color=TEXT, radius=0.13)
        name = label("Mean", mean_x, 0.93, 31)
        guide = DashedLine(pos(mean_x, mean_y + 0.14), pos(mean_x, 0.60), color=TEXT,
                           stroke_width=3, dash_length=0.12)
        self.at("Standard deviation")
        self.play(FadeIn(center), Create(guide), FadeIn(name), run_time=0.63)
        distances = VGroup()
        for i, y in ((0, -0.82), (3, -0.29), (8, 0.28)):
            x = dots[i].get_x()
            projection = DashedLine(pos(x, dots[i].get_top()[1] + 0.04), pos(x, y),
                                    color=BLUE, stroke_width=2.4, dash_length=0.10)
            measure = bracket(pos(mean_x, y), pos(x, y), BLUE, tick=0.08)
            distances.add(VGroup(projection, measure))
        self.at("spread around the mean", lead=0.53)
        self.play(Create(distances[0]), run_time=0.66)
        self.play(Create(distances[1]), Create(distances[2]), run_time=0.73)

        self.at("squaring the distances", lead=0.60)
        squared = label("Square each distance", 0, 2.22, 36)
        examples = VGroup(*[
            M(f"{d:g}² = {d*d:g}", 30, BLUE).move_to(pos(x, 1.59))
            for d, x in zip((center_score - outlier_scores[0], outlier_scores[-1] - center_score), (-2.1, 2.1))
        ])
        self.play(FadeIn(squared), FadeIn(examples), run_time=0.55)
        averaged = label("Average all the squares", 0, 2.22, 36)
        self.at("averaging them")
        self.play(swap(squared, averaged), FadeOut(examples), run_time=0.76)
        formula = label("SD = √(average squared distance)", 0, 2.22, 39)
        self.at("taking the square root")
        self.play(swap(averaged, formula), run_time=0.86)

        plot, surface = density_plot()
        body = density_body(plot, 0, BLUE, 0.40)
        self.at("Many traits in")
        self.play(FadeOut(score.tick_labels), FadeOut(score.ticks), FadeOut(score.xlabel),
                  FadeOut(formula), FadeOut(center), FadeOut(name), FadeOut(guide), FadeOut(distances),
                  ReplacementTransform(score.axes, plot.axes), ReplacementTransform(board, surface), run_time=0.77)
        self.play(FadeOut(dots), Create(body[1]), FadeIn(body[0]), run_time=1.52)
        self.add(plot)
        normal_name = label("Normal distribution", 0, 3.29, 38)
        self.at("a bell shape")
        self.play(FadeIn(normal_name), run_time=0.67)
        ruler = sd_ruler(plot, 0, -0.80)
        spread_name = place_label(T("1 standard deviation", 30), ruler, dirs=(DOWN,), buff=0.24)
        self.play(Create(ruler), run_time=0.64)
        self.play(FadeIn(spread_name), run_time=0.61)
        self.at("Its sides mirror")
        sides = [plot.curve(normal, x0=0, color=TEXT, width=8),
                 plot.curve(normal, x1=0, color=TEXT, width=8).reverse_points()]
        self.play(*[Create(side) for side in sides], rate_func=linear, run_time=2.18)
        self.wait(0.47)
        self.play(FadeOut(VGroup(*sides, normal_name, ruler, spread_name)), run_time=2.02)
        self.finish()


class S04Overlap(SpokenScene):
    def construct(self):
        plot, board, teal, gold, stems, overlap = paired_curves()
        original = density_body(plot, 0, BLUE, 0.40)
        self.add(board, plot, original, schematic())
        self.at("Now compare two")
        self.play(TransformFromCopy(original, teal), ReplacementTransform(original, gold), run_time=2.55)
        self.play(Create(stems), run_time=1.09)
        gap = gap_bracket(plot)
        gap_text = gap_title("0.8 standard deviations apart")
        self.at("with means")
        self.play(Create(gap), run_time=0.58)
        self.play(FadeIn(gap_text), run_time=0.74)
        self.at("the curves share")
        self.play(FadeIn(overlap), run_time=1.52)
        self.wait(0.79)
        self.at("Some scores from")
        self.play(overlap.animate.set_fill(opacity=0.12), FadeOut(gap_text), FadeOut(gap), run_time=1.30)
        self.at("reach past the")
        reveal = ValueTracker(0)
        teal_tail = growing_area(plot, lambda x: normal(x, -0.4), TEAL, 0.93, 0.4, plot.xr[1], reveal)
        self.add(teal_tail)
        self.play(reveal.animate.set_value(1), rate_func=linear, run_time=1.95)
        teal_tail.clear_updaters()
        self.wait(0.88)
        self.play(FadeOut(teal_tail), FadeOut(overlap), FadeOut(stems), run_time=2.11)
        self.finish()


class S05NullAndPvalue(SpokenScene):
    def construct(self):
        old, board, teal, gold, _, _ = paired_curves()
        self.add(board, old, teal, gold, schematic())
        plot, _ = density_plot(null=True)
        body = density_body(plot, 0, TEXT, 0.15).set_z_index(1)
        self.at("To test a gap")
        self.play(FadeOut(old.tick_labels), FadeOut(old.ticks), FadeOut(old.xlabel), run_time=0.48)
        self.play(FadeOut(teal), ReplacementTransform(gold, body), run_time=2.31)
        self.remove(old)
        self.add(plot)
        zero = mean_stem(plot, 0)
        self.play(Create(zero), run_time=0.72)
        self.at("the null hypothesis")
        title = label("Null: chance alone", 0, 3.28, 39)
        null_fill = area(plot, normal, TEXT, 0.46)
        self.play(FadeIn(title), FadeIn(null_fill), run_time=1.00)

        observed = 2.32
        marks = VGroup(*[
            Line(plot.pt(x, 0), plot.pt(x, 0.205), color=RED, stroke_width=6)
            for x in (-observed, observed)
        ])
        gap_labels = VGroup(label("Mirror gap", -3.68, 0.69, 30, RED),
                            label("Observed gap", 3.68, 0.69, 30, RED))
        self.at("If that model")
        self.play(Create(marks[1]), run_time=0.74)
        self.play(FadeIn(gap_labels[1]), run_time=0.53)
        self.play(Create(marks[0]), run_time=0.75)
        self.play(FadeIn(gap_labels[0]), run_time=0.60)
        self.at("how often would")
        reveal = ValueTracker(0)
        tails = VGroup(growing_area(plot, normal, RED, 0.98, -observed, plot.xr[0], reveal),
                       growing_area(plot, normal, RED, 0.98, observed, plot.xr[1], reveal))
        tails.set_z_index(2)
        self.add(tails)
        self.play(reveal.animate.set_value(1), FadeOut(null_fill), rate_func=linear, run_time=2.22)
        for tail in tails:
            tail.clear_updaters()
        self.at("the p -value")
        p_value = caption("p-value = both red tails", size=34, color=RED, y=-3.46)
        self.play(FadeIn(p_value), run_time=0.97)

        cutoff = NormalDist().inv_cdf(0.975)
        limits = VGroup(*[
            DashedLine(plot.pt(x, 0), pos(plot.pt(x, 0)[0], plot.y1), color=BLUE,
                       stroke_width=5, dash_length=0.13)
            for x in (-cutoff, cutoff)
        ])
        self.at("By convention")
        self.play(FadeOut(gap_labels), FadeOut(zero), run_time=0.35)
        self.play(Create(limits), run_time=0.47)
        cut_label = label("5% cutoffs", 0, 0.57, 32, BLUE)
        self.play(FadeIn(cut_label), run_time=0.51)
        self.at("p below")
        rule = caption("Significant: p < 0.05", size=35, y=-3.46)
        self.play(swap(p_value, rule, run_time=1.01))
        self.at("statistical significance")
        cutoff_regions = VGroup(*[
            panel(left, right, plot.y0, plot.y1, BLUE).set_fill(opacity=0.28)
            for left, right in ((plot.x0, plot.pt(-cutoff, 0)[0]), (plot.pt(cutoff, 0)[0], plot.x1))
        ])
        limits.set_z_index(2)
        marks.set_z_index(2)
        self.play(FadeIn(cutoff_regions), limits.animate.set_stroke(width=8), run_time=1.04)
        self.wait(0.98)
        self.play(FadeOut(VGroup(title, marks, tails, limits, cut_label, rule, cutoff_regions)), run_time=2.00)
        self.finish()


class S06GuidingIdeaAndD(SpokenScene):
    def construct(self):
        plot, board, teal, gold, stems, shared = paired_curves()
        null, _ = density_plot(null=True)
        null_body = density_body(null, 0, TEXT, 0.15)
        self.add(board, null, null_body, schematic())
        self.at("An effect size")
        self.play(FadeOut(null.tick_labels), FadeOut(null.ticks), FadeOut(null.xlabel), run_time=0.37)
        self.play(TransformFromCopy(null_body, teal), ReplacementTransform(null_body, gold), run_time=1.32)
        self.remove(null)
        self.add(plot)
        gap = gap_bracket(plot)
        gap_text = gap_title("Mean gap = 0.8")
        self.play(Create(stems), Create(gap), run_time=0.69)
        self.play(FadeIn(gap_text), run_time=0.64)
        self.at("Check spread")
        ruler_a = sd_ruler(plot, 0.4, 0.92, GOLD)
        ruler_b = sd_ruler(plot, -0.4, 0.92, TEAL)
        combined = label("Combined SD = 1", 3.93, 1.65, 31, BLUE)
        reveal = ValueTracker(0)
        spread_b = growing_area(plot, lambda x: normal(x, -0.4), TEAL, 0.65, -0.4, 0.6, reveal)
        spread_a = area(plot, lambda x: normal(x, 0.4), GOLD, 0.65, low=0.4, high=1.4)
        self.add(spread_b)
        self.play(Create(ruler_b), reveal.animate.set_value(1), run_time=0.90)
        spread_b.clear_updaters()
        stems.set_z_index(2)
        ruler_a.set_z_index(2)
        self.at("overlap and effect")
        self.play(FadeIn(shared), spread_b.animate.set_fill(opacity=0.34), run_time=1.37)
        self.at("alongside averages")
        self.play(FadeOut(shared), ReplacementTransform(ruler_b, ruler_a),
                  ReplacementTransform(spread_b, spread_a), run_time=1.36)
        self.play(FadeIn(combined), run_time=0.75)

        self.at("To find Cohen's")
        formula = caption("d = gap ÷ combined SD", size=34, y=-3.45)
        self.play(FadeIn(formula), run_time=1.10)
        mean_band = panel(plot.pt(-0.4, 0)[0], plot.pt(0.4, 0)[0], plot.y0, 2.42, TEXT)
        mean_band.set_fill(opacity=0.42)
        self.at("the mean gap")
        self.play(GrowFromEdge(mean_band, DOWN), spread_a.animate.set_fill(opacity=0.16), run_time=0.70)
        self.at("the combined standard")
        self.play(mean_band.animate.set_fill(opacity=0.18),
                  spread_a.animate.set_fill(color=BLUE, opacity=0.72), ruler_a.animate.set_color(BLUE),
                  run_time=1.22)
        terms = VGroup(M("0.8", 40), M("÷ 1", 40, BLUE), M("= 0.8", 40)).arrange(
            RIGHT, buff=0.28).move_to(pos(-0.9, -3.45))
        self.at("0 .8 divided")
        self.play(swap(formula, terms[0]), mean_band.animate.set_fill(opacity=0.54),
                  spread_a.animate.set_fill(opacity=0.20), run_time=0.64)
        self.at("divided by 1")
        self.play(FadeIn(terms[1]), spread_a.animate.set_fill(opacity=0.72), run_time=0.55)
        self.at("gives 0 .8")
        self.play(FadeIn(terms[2]), run_time=0.98)
        self.wait(1.07)
        self.play(FadeOut(VGroup(stems, gap, gap_text, ruler_a, combined, terms, mean_band, spread_a)),
                  run_time=2.62)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        previous, board, teal, gold, _, _ = paired_curves()
        plot, surface, names, points = scatter()
        points.set_z_index(2)
        self.add(board, previous, teal, gold, schematic())
        self.at("Effect size can")
        self.play(FadeOut(previous.tick_labels), FadeOut(previous.ticks), FadeOut(previous.xlabel), run_time=0.41)
        self.play(ReplacementTransform(previous.axes, plot.axes), ReplacementTransform(board, surface[0]),
                  FadeOut(teal), FadeOut(gold), run_time=1.80)
        self.add(plot)
        self.play(FadeIn(surface[1]), FadeIn(names), run_time=0.80)
        heading = label("Correlation r", 4.22, 1.50, 35)
        self.at("Correlation r measures")
        self.play(FadeIn(heading), run_time=0.58)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in points[::2]], lag_ratio=0.57), run_time=2.01)
        x, y, _ = points[6].get_center()
        x_measure = panel(plot.x0, x, y - 0.10, y + 0.10, TEXT).set_fill(opacity=0.72)
        y_measure = panel(x - 0.10, x + 0.10, plot.y0, y, TEXT).set_fill(opacity=0.72)
        self.at("a straight -line link", lead=0.50)
        self.play(GrowFromEdge(x_measure, LEFT), run_time=1.02)
        self.play(GrowFromEdge(y_measure, DOWN), run_time=1.02)
        self.at("Say points line")
        start = 0.65
        tip = ValueTracker(start + 0.001)

        def cluster_band():
            end = tip.get_value()
            return Polygon(plot.pt(start, downhill(start) + 0.43), plot.pt(end, downhill(end) + 0.43),
                           plot.pt(end, downhill(end) - 0.43), plot.pt(start, downhill(start) - 0.43),
                           stroke_width=0, fill_color=BLUE, fill_opacity=0.54).set_z_index(1)

        band = always_redraw(cluster_band)
        self.add(band)
        self.play(FadeOut(VGroup(x_measure, y_measure)), tip.animate.set_value(9.40),
                  LaggedStart(*[GrowFromCenter(d) for d in points[1::2]], lag_ratio=0.57), run_time=1.72)
        band.clear_updaters()
        self.wait(0.38)
        self.play(FadeOut(band), run_time=0.52)
        card = predict_card()
        self.at("Does that show")
        self.play(swap(heading, card.question, run_time=0.74))
        self.play(FadeIn(card.chips[0]), run_time=0.50)
        self.at("or a strong", lead=0.10)
        self.play(FadeIn(card.chips[1], shift=RIGHT * 0.66),
                  rate_func=rate_functions.ease_in_cubic, run_time=2.05)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        plot, surface, names, points = scatter()
        self.add(surface, plot, names, points, schematic(), predict_card())
        self.wait(4.5)


class S09Reveal(SpokenScene):
    def construct(self):
        plot, surface, names, points = scatter()
        card = predict_card()
        selected = card.chips[1].copy()
        selected[0].set_fill(BLUE, opacity=1).set_stroke(BLUE)
        selected[1].set_color(BG)
        self.add(surface, plot, names, points, schematic(), card.question, card.chips[0], selected)
        self.at("It's strong because")
        line = plot.curve(downhill, x0=0.65, x1=9.4, color=TEXT, width=7)
        points.set_z_index(2)
        self.play(Create(line), rate_func=linear, run_time=2.59)
        direction = label("Negative direction", 4.26, 1.12, 33, BLUE)
        self.at("the link negative", lead=0.55)
        self.play(FadeOut(VGroup(card.question, card.chips[0], selected)), run_time=0.47)
        self.play(FadeIn(direction), run_time=0.54)
        self.at("as one score")
        travel = ValueTracker(0.72)
        dot = plot.dot(travel.get_value, lambda: downhill(travel.get_value()),
                       color=BLUE, ring=TEXT, radius=0.20).set_z_index(3)
        trace = plot.live_curve(downhill, travel, color=BLUE, width=9, x0=0.65)
        start_x, start_y, _ = plot.pt(0.72, downhill(0.72))

        def coordinate_legs():
            x, y, _ = plot.pt(travel.get_value(), downhill(travel.get_value()))
            across = panel(start_x, max(x, start_x + 0.001), start_y - 0.08, start_y + 0.08, BLUE)
            down = panel(x - 0.08, x + 0.08, min(y, start_y - 0.001), start_y, BLUE)
            return VGroup(across, down).set_fill(opacity=0.82)

        legs = always_redraw(coordinate_legs)
        self.add(legs, trace, dot)
        self.play(travel.animate.set_value(9.31), rate_func=linear, run_time=3.45)
        legs.clear_updaters()
        self.at("Points spread farther")
        loose = scatter_points(plot, WIDE_OFFSETS)
        self.play(FadeOut(dot), FadeOut(trace), FadeOut(legs), FadeOut(direction),
                  *[d.animate.move_to(dest) for d, dest in zip(points, loose)], run_time=2.17)
        residuals = VGroup(*[
            DashedLine(plot.pt(x, downhill(x)), d.get_center(), color=BLUE, stroke_width=2.5, dash_length=0.09)
            for x, d in zip(SCATTER_X, loose)
        ])
        self.play(LaggedStart(*[Create(r) for r in residuals], lag_ratio=0.21), run_time=1.74)
        self.wait(0.62)
        self.play(FadeOut(residuals), FadeOut(line), run_time=1.45)
        self.finish()


class S10RAndCoin(SpokenScene):
    def construct(self):
        scatterplot, surface, names, _ = scatter()
        dots = scatter_points(scatterplot, WIDE_OFFSETS)
        scope = schematic()
        self.add(surface, scatterplot, names, dots, scope)
        chart = walk_axis(percent=True)
        board = panel(-5.8, 5.8, -2.45, 2.63)
        lanes = (0.38, -1.12)
        tracks = VGroup(*[panel(-5.8, 5.8, y - 0.29, y + 0.29, FLOOR) for y in lanes])
        self.at("A p -value leaves")
        self.play(ReplacementTransform(surface[0], board), ReplacementTransform(scatterplot.axes[0], chart.axes[0]),
                  FadeOut(surface[1]), FadeOut(scatterplot.axes[1]), FadeOut(names), FadeOut(dots), run_time=2.32)
        self.play(FadeIn(chart.ticks), FadeIn(chart.tick_labels), FadeIn(tracks), run_time=1.11)
        self.at("Think of evidence")
        coin = coin_mark(-4.62, 1.75)
        self.play(DrawBorderThenFill(coin), run_time=1.52)
        self.at("How strongly")
        halfway = DashedLine(pos(0, -1.70), pos(0, 0.97), color=TEXT, stroke_width=3.5, dash_length=0.14)
        neutral = VGroup(*[
            panel(chart.x0, 0, y - 0.29, y + 0.29, TEXT).set_fill(opacity=0.41)
            for y in lanes
        ])
        self.play(Create(halfway), *[GrowFromEdge(b, LEFT) for b in neutral], run_time=1.24)
        first, second = [timing_bar(chart, v, y, GOLD) for v, y in zip((5.01, 9), lanes)]
        first_name = label("50.1% heads", -2.15, 0.95, 33, GOLD)
        second_name = label("90% heads", 3.28, -0.48, 33, GOLD)
        self.at("heads 50 .1", lead=0.52)
        self.play(GrowFromEdge(first, LEFT), FadeOut(neutral[0]), run_time=0.81)
        self.play(FadeIn(first_name), run_time=0.62)
        self.at("or 90", lead=0.41)
        self.play(GrowFromEdge(second, LEFT), FadeOut(neutral[1]), run_time=0.78)
        self.play(FadeIn(second_name), run_time=0.64)
        self.wait(1.46)
        walk = walk_axis()
        self.play(FadeOut(VGroup(tracks, coin, first, second, halfway, first_name, second_name, scope)),
                  FadeOut(chart.tick_labels), FadeOut(chart.ticks), ReplacementTransform(board, hallway()[0]),
                  run_time=1.52)
        self.play(FadeIn(hallway()[1:]), FadeIn(walk.ticks), FadeIn(walk.tick_labels), FadeIn(walk.xlabel),
                  run_time=0.75)
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        hall, axis, rows, sensor = hallway(), walk_axis(), walk_rows(), beams()
        self.add(hall, axis)
        self.at("In the infrared study")
        self.play(LaggedStart(*[FadeIn(pair) for pair in sensor], lag_ratio=0.4), run_time=1.26)
        self.at("the researchers didn't")
        walker = Dot(pos(-5.35, 1.80), radius=0.18, color=TEXT, stroke_color=BG, stroke_width=3)
        path = always_redraw(lambda: panel(
            -5.35, max(-5.349, walker.get_x()), 1.60, 2.00, BLUE
        ).set_fill(opacity=0.54))
        self.add(path)
        walker.set_z_index(2)
        self.play(FadeIn(walker), run_time=0.28)
        self.play(walker.animate.move_to(pos(5.35, 1.80)), rate_func=linear, run_time=2.78)
        path.clear_updaters()
        self.play(FadeOut(walker), FadeOut(path), run_time=0.35)
        blind = label("Group hidden from researchers", -0.32, 1.80, 34)
        self.at("what blind means")
        self.play(FadeIn(blind), run_time=0.73)
        means, whiskers, bands, values = VGroup(), VGroup(), VGroup(), VGroup()
        for value, spread, y, color in zip(INFRARED, WALK_SD, LANES, GROUP_COLORS):
            left, middle, right = [axis.pt(v, 0)[0] for v in (value - spread, value, value + spread)]
            means.add(Dot(pos(middle, y), radius=0.14, color=color, stroke_color=BG, stroke_width=3))
            whiskers.add(bracket(pos(left, y), pos(right, y), color, tick=0.25))
            bands.add(panel(left, right, y - 0.20, y + 0.20, color).set_fill(opacity=0.31))
            values.add(M(f"{value:.2f} s", 31, color).move_to(pos(5.04, y)))
        means.set_z_index(2)
        self.play(FadeIn(rows), FadeIn(means), FadeIn(values), run_time=0.96)
        spread_label = label("One standard deviation", -0.35, 1.80, 37)
        self.at("scores varied widely")
        self.play(FadeOut(blind), Create(whiskers), *[GrowFromCenter(b) for b in bands], run_time=1.18)
        self.play(FadeIn(spread_label), run_time=0.65)
        comparison = VGroup(*[
            DashedLine(pos(axis.pt(v, 0)[0], y - 0.14), pos(axis.pt(v, 0)[0], axis.y0),
                       color=c, stroke_width=4, dash_length=0.13)
            for v, y, c in zip(INFRARED, LANES, GROUP_COLORS)
        ])
        self.at("found no clear slowdown")
        self.play(Create(comparison), bands.animate.set_fill(opacity=0.18), run_time=1.36)
        self.at("Look past the averages")
        self.play(FadeOut(comparison), bands.animate.set_fill(opacity=0.56), run_time=1.45)
        self.at("how much people vary")
        self.play(whiskers.animate.set_stroke(width=6), run_time=1.15)
        self.at("how big the gap")
        self.play(Create(comparison), bands.animate.set_fill(opacity=0.24), run_time=1.55)
        self.wait(1.96)
        self.play(FadeOut(VGroup(comparison, bands, whiskers, spread_label, values, rows, means)),
                  run_time=1.72)
        self.finish()


class S12End(EndCard):
    LINE = "Read spread, overlap, and effect size beyond averages and p-values."
