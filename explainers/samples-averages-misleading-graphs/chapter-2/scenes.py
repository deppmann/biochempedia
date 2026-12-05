"""Chapter 2: how a graph's scale and a survey's zeros change the picture."""

import os

from bp_parts import *
from bp_style import EndCard, SpokenScene

# COLOR MAP: white = survey population and neutral axes; teal = quiet room,
# honest baselines and all-people means; gold = playlist and participants;
# coral red = distorted axes and people who logged zero.
CORAL = RED
SCORES = (81, 84)
SCORE_COLORS = (TEAL, GOLD)
SCORE_X = (0.94, 2.08)
SCORE_BOX = (-4.92, 3.72, -2.45, 2.30)
SCORE_WIDTH = 1.82
QUIZ_SCORES = (
    (64, 69, 73, 78, 81, 85, 87, 90, 91, 92),
    (66, 70, 78, 82, 85, 88, 90, 92, 94, 95),
)
SLATE = "#2C3745"
CUT = 80
SOCIAL_SHARE, SOCIAL_HOURS = 0.299, 2.0
TV_SHARE, TV_HOURS = 0.728, 3.6
PREDICT = "Above or below 2 hours?"


def p(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, color=TEXT, size=30):
    return T(text, size, color).move_to(p(x, y))


def surface(width, height, x, y, color=SLATE, opacity=1):
    return RoundedRectangle(width=width, height=height, corner_radius=0.18,
                            stroke_width=0, fill_color=color, fill_opacity=opacity
                            ).move_to(p(x, y)).set_z_index(-2)


def score_surface():
    return surface(12.48, 5.24, 0, -0.13)


def score_axis(cut=False):
    ticks = [] if cut else [(n, f"{n}%") for n in (0, 50, 100)]
    axis = Plot(SCORE_BOX, (0, 3), (CUT, 85) if cut else (0, 100), yticks=ticks,
                color=TEXT, size=30, stroke=3)
    axis.axes[0].set_color(CORAL if cut else TEAL).set_stroke(width=5)
    if not cut:
        axis.tick_labels[0].set_color(TEAL)
    return axis


def bar(plot, x, value, color, width, start=None, opacity=1.0):
    base = plot.pt(x, plot.yr[0] if start is None else start)
    top = plot.pt(x, value)
    return Rectangle(width=width, height=max(0.001, top[1] - base[1]), stroke_width=0,
                     fill_color=color, fill_opacity=opacity).move_to((base + top) / 2)


def scores_world(cut=False):
    axis = score_axis(cut)
    bars = VGroup(*[bar(axis, x, value, color, SCORE_WIDTH) for x, value, color in
                    zip(SCORE_X, SCORES, SCORE_COLORS)])
    values = VGroup(*[label(f"{value}%", block.get_x(), block.get_top()[1] + 0.37, color, 37)
                      for value, color, block in zip(SCORES, SCORE_COLORS, bars)])
    names = VGroup(*[label(name, axis.pt(x, 0)[0], -3.08, color) for x, name, color in
                     zip(SCORE_X, ("Quiet room", "Playlist"), SCORE_COLORS)])
    return axis, bars, values, names


def cut_tag():
    return scope_tag("truncated axis · schematic", size=28, color=CORAL).set_y(-3.53)


def score_change(bars, values, target_bars, target_values):
    return AnimationGroup(
        *[Transform(old, new) for old, new in zip(bars, target_bars)],
        *[old.animate.move_to(new) for old, new in zip(values, target_values)],
    )


def top_edge(block, color=TEXT, width=5):
    return Line(block.get_corner(UL), block.get_corner(UR), color=color, stroke_width=width)


def underline(mob, color, pad=0.12):
    start = mob.get_corner(DL) + DOWN * pad
    end = mob.get_corner(DR) + DOWN * pad
    return Line(start, end, color=color, stroke_width=4)


def bracket(x0, x1, y, color=TEAL, up=True):
    end = 0.15 if up else -0.15
    return VMobject(color=color, stroke_width=4).set_points_as_corners(
        [p(x0, y + end), p(x0, y), p(x1, y), p(x1, y + end)]
    )


class S00LinkAndHook(SpokenScene):
    def construct(self):
        axis, bars, values, names = scores_world()
        question = question_card("Why does one tower?", y=3.22, color=TEXT, size=40)
        slate = score_surface()
        self.add(slate, axis, bars, values, names, question)

        self.at("samples and spread", lead=0.05)
        # The previous chapter's score rows expand out of their group means.
        origins = VGroup()
        spread = VGroup()
        for x, scores in zip(SCORE_X, QUIZ_SCORES):
            center = axis.pt(x, 0)[0]
            for i, score in enumerate(scores):
                origins.add(Dot(p(center, axis.pt(x, np.mean(scores))[1]), radius=0.115, color=TEXT))
                spread.add(Dot(p(center + 0.38 * (i % 3 - 1), axis.pt(x, score)[1]),
                               radius=0.115, color=TEXT))
        spread_label = scope_tag("schematic spread", size=28, color=TEXT)
        self.play(FadeOut(values), *(block.animate.set_fill(opacity=0.36) for block in bars),
                  run_time=0.48)
        self.play(Transform(origins, spread), FadeIn(spread_label), run_time=1.18)
        self.at("inside an average", lead=-0.75)
        self.play(Transform(origins, VGroup(*(
            Dot(p(axis.pt(x, 0)[0], axis.pt(x, mean)[1]), radius=0.115, color=TEXT)
            for x, mean in zip(SCORE_X, SCORES) for _ in range(10)
        ))), run_time=0.95)

        self.at("now revisit the")
        self.play(FadeOut(origins), FadeOut(spread_label), FadeIn(values),
                  *(block.animate.set_fill(opacity=1) for block in bars), run_time=1.15)
        self.at("quiet room averaged")
        self.play(bars[1].animate.set_fill(opacity=0.38), run_time=0.75)
        self.at("playlist averaged")
        self.play(bars[0].animate.set_fill(opacity=0.38), bars[1].animate.set_fill(opacity=1), run_time=0.8)
        self.at("three points apart")
        self.play(bars[0].animate.set_fill(opacity=1), run_time=0.85)

        self.at("one bar tower", lead=0.65)
        clipped, target_bars, target_values, _ = scores_world(cut=True)
        self.play(FadeOut(axis.ticks), FadeOut(axis.tick_labels),
                  Transform(axis.axes[0], clipped.axes[0]),
                  score_change(bars, values, target_bars, target_values), run_time=1.51)
        self.play(FadeIn(cut_tag()), run_time=0.35)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Samples, Averages and Misleading Graphs"
    TITLE = "How Axes and Zeros Change the Picture"

    def construct(self):
        self.add(score_surface(), *scores_world(cut=True), cut_tag())
        title = fit_text(self.TITLE, max_w=11.3, size=46, min_size=38, font=TITLE_FONT)
        title.move_to(p(0, 3.25))
        lesson = T(self.LESSON, 28, TEXT).move_to(p(-6.22, -3.59), aligned_edge=LEFT)
        self.play(FadeIn(title), run_time=0.35)
        self.play(FadeIn(lesson), run_time=0.3)
        self.wait(1.35)


class S02TruncatedAxis(SpokenScene):
    def construct(self):
        axis, bars, values, names = scores_world(cut=True)
        tag = cut_tag()
        self.add(score_surface(), axis, bars, values, names, tag)

        self.at("bar graphs compare", lead=0)
        honest, target_bars, target_values, _ = scores_world()
        self.play(FadeOut(tag), Transform(axis.axes[0], honest.axes[0]),
                  score_change(bars, values, target_bars, target_values), run_time=0.85)
        self.play(FadeIn(honest.ticks), FadeIn(honest.tick_labels), run_time=0.38)
        start = boxed_label("starts at 0%", TEAL, size=28, pad=0.15)
        start.move_to(p(-6.48, -3.22), aligned_edge=LEFT)
        self.at("height from zero")
        self.play(FadeIn(start), *(block.animate.set_fill(opacity=0.44) for block in bars), run_time=0.6)
        self.play(*(block.animate.set_fill(opacity=1) for block in bars), run_time=0.88)

        self.at("a truncated axis")
        price_back = surface(2.85, 2.77, 4.78, -0.54, color=BG)
        self.play(FadeIn(price_back), run_time=0.58)
        self.at("starting above zero", lead=0.5)
        price = Plot((4.25, 5.99, -1.08, 0.46), (0, 1), (9, 12), yticks=[(9, "$9")],
                     size=30, color=CORAL)
        price_name = label("Price", 4.99, 0.63, TEXT)
        cutaway = interval(price, 7.36, 9, 4.25, 5.99, CORAL, 0.68)
        self.play(Create(price.axes[1]), FadeIn(cutaway), run_time=1.05)
        self.at("a price chart", lead=0)
        self.play(FadeIn(price_name), run_time=0.4)
        self.at("starting at $9", lead=0)
        self.play(Create(price.axes[0]), Create(price.ticks), FadeIn(price.tick_labels),
                  FadeOut(cutaway), run_time=0.65)

        self.at("from zero percent")
        self.play(FadeOut(price), FadeOut(price_name), FadeOut(price_back),
                  FadeOut(start), run_time=0.55)
        self.at("81 and 84")
        self.play(bars[1].animate.set_fill(opacity=0.52), run_time=0.36)
        self.play(bars[1].animate.set_fill(opacity=1), run_time=0.4)
        x0, x1 = bars[0].get_right()[0], bars[1].get_left()[0]
        y0, y1 = (block.get_top()[1] for block in bars)
        mid = (x0 + x1) / 2
        gap = VGroup(
            Line(p(x0, y0), p(mid + 0.22, y0), color=TEXT, stroke_width=3),
            Line(p(mid - 0.22, y1), p(x1, y1), color=TEXT, stroke_width=3),
            Line(p(mid, y0), p(mid, y1), color=TEXT, stroke_width=4),
        )
        self.at("look nearly level", lead=0)
        self.play(Create(gap), run_time=1.15)
        gap_label = label("3 percentage points", mid, 2.68, TEXT, 30)
        eq = VGroup(M("84", 40, GOLD), M("− 81", 40, TEAL), M("= 3", 40, TEXT))
        eq.arrange(RIGHT, buff=0.18).move_to(p(mid, 3.32))
        self.at("84 minus 81")
        eq_back = surface(5.0, 1.45, mid, 3.05)
        self.play(FadeIn(eq_back), FadeIn(eq[0]), run_time=0.34)
        self.at("minus 81")
        self.play(FadeIn(eq[1]), run_time=0.6)
        self.at("just three points")
        self.play(FadeIn(eq[2]), FadeIn(gap_label), run_time=0.6)
        self.finish()


class S03AxisCutMechanism(SpokenScene):
    def construct(self):
        axis, bars, values, names = scores_world()
        self.add(score_surface(), axis, bars, values, names)
        lower = VGroup(*[bar(axis, x, CUT, CORAL, SCORE_WIDTH) for x in SCORE_X])
        remnant = VGroup(*[bar(axis, x, value, color, SCORE_WIDTH, start=CUT)
                           for x, value, color in zip(SCORE_X, SCORES, SCORE_COLORS)])
        y = axis.pt(0, CUT)[1]
        cut_line = Line(p(axis.x0, y), p(axis.x1, y), color=CORAL, stroke_width=4)
        bottom_axis = Line(axis.pt(0, 0), axis.pt(0, CUT), color=CORAL, stroke_width=7)

        self.at("slice away")
        self.play(Create(bottom_axis), run_time=1.65)
        self.play(Create(cut_line), run_time=0.85)
        self.at("same bottom piece", lead=1.2)
        self.play(FadeIn(lower), run_time=1.45)
        self.remove(bars)
        self.add(remnant)
        self.play(FadeOut(lower, shift=DOWN * 0.26), FadeOut(bottom_axis, shift=DOWN * 0.26),
                  FadeOut(axis.axes[0]), FadeOut(axis.ticks), FadeOut(axis.tick_labels),
                  axis.axes[1].animate.put_start_and_end_on(p(axis.x0, y), p(axis.x0, axis.y1)),
                  run_time=1.35)

        self.at("erases almost all")
        cropped, target_bars, target_values, _ = scores_world(cut=True)
        self.play(Transform(cut_line, cropped.axes[0]),
                  Transform(axis.axes[1], cropped.axes[1]),
                  score_change(remnant, values, target_bars, target_values), run_time=2.75)
        self.at("more of the taller")
        high = top_edge(target_bars[1], GOLD, width=8)
        self.play(Create(high), FadeIn(cut_tag()), remnant[0].animate.set_fill(opacity=0.28), run_time=1.1)
        self.at("small gap looks huge")
        self.play(FadeOut(high), remnant[0].animate.set_fill(opacity=1),
                  remnant[1].animate.set_fill(opacity=0.58), run_time=0.72)
        self.at("without changing one score", lead=0.35)
        marks = [underline(mark, color) for mark, color in zip(values, SCORE_COLORS)]
        self.play(LaggedStart(*(Create(mark) for mark in marks), lag_ratio=0.45), remnant[1].animate.set_fill(opacity=1), run_time=0.9)
        self.play(*(FadeOut(mark) for mark in marks), run_time=0.55)
        self.finish()


# The first two line points reuse the quiz scores. The other values make a
# schematic series with a drop and a jump across the lesson's uneven ticks.
LINE_VALUES = (81, 84, 80, 20, 40, 100)
LINE_X = (0.7, 1.23, 2.02, 4.18, 6.58, 9.45)
LINE_STEPS = (10, 20, 40, 100)


def line_world(mode="normal"):
    ranges = {
        "normal": (2.45, 145),
        "stretch": (2.55, 103),
        "squish": (1.78, 160),
        "uneven": (2.72, 3),
    }
    top, maximum = ranges[mode]
    uneven = mode == "uneven"
    ticks = list(enumerate(LINE_STEPS)) if uneven else [(n, n) for n in range(0, 101, 20)]
    axis = Plot((-5.45, 5.53, -2.52, top), (0, 10), (0, maximum),
                yticks=[(v, str(n)) for v, n in ticks], color=TEXT, size=28, stroke=3)
    for i, (tick, number) in enumerate(zip(axis.ticks, axis.tick_labels)):
        color = CORAL if uneven and i >= 2 else TEAL
        tick.set_color(color).set_stroke(width=4)
        number.set_color(color).shift(LEFT * 0.1)
    values = np.interp(LINE_VALUES, LINE_STEPS, range(len(LINE_STEPS))) if uneven else LINE_VALUES
    points = [axis.pt(x, y) for x, y in zip(LINE_X, values)]
    curve = VMobject(color=GOLD, stroke_width=8).set_points_as_corners(points)
    markers = VGroup(*(Dot(q, radius=0.093, color=GOLD) for q in points))
    return axis, curve, markers


def change_line(scene, current, updated, duration):
    old, trace, markers = current
    new, target_trace, target_markers = updated
    scene.play(Transform(old.axes, new.axes), Transform(old.ticks, new.ticks),
               Transform(trace, target_trace), Transform(markers, target_markers),
               FadeOut(old.tick_labels), run_time=duration)
    scene.play(FadeIn(new.tick_labels), run_time=0.35)
    return new.tick_labels


def line_surface():
    return surface(12.68, 5.74, -0.09, 0.02)


def interval(plot, y0, y1, x0, x1, color, opacity=0.38):
    low, high = plot.pt(0, y0)[1], plot.pt(0, y1)[1]
    return Rectangle(width=x1 - x0, height=high - low, stroke_width=0,
                     fill_color=color, fill_opacity=opacity).move_to(
                         p((x0 + x1) / 2, (low + high) / 2)).set_z_index(-1)


def stepped_intervals(plot):
    return VGroup(interval(plot, 1, 2, -5.43, -3.45, CORAL, 0.37),
                  interval(plot, 2, 3, -5.43, -3.45, CORAL, 0.63))


def line_scope():
    return scope_tag("schematic", size=28, color=TEXT)


def uneven_label():
    return label("Uneven steps", -3.55, 3.25, CORAL, 34)


class S04LineScales(SpokenScene):
    def construct(self):
        axis, bars, values, names = scores_world(cut=True)
        cropped = cut_tag()
        normal = line_world()
        plot, trace, marks = normal
        scope = line_scope()
        slate = score_surface()
        self.add(slate, axis, bars, values, names, cropped)

        self.at("choices reshape")
        tops = Line(*(block.get_top() for block in bars), color=GOLD, stroke_width=8)
        self.play(FadeOut(values), FadeOut(names), FadeOut(cropped), run_time=0.28)
        self.play(Create(tops), run_time=0.4)
        self.play(ReplacementTransform(tops, trace), FadeOut(bars),
                  Transform(axis.axes, plot.axes),
                  Transform(slate, line_surface()), run_time=1.55)
        self.play(FadeIn(plot.ticks), FadeIn(plot.tick_labels), FadeIn(marks), FadeIn(scope), run_time=0.45)
        self.remove(axis, plot.ticks, plot.tick_labels)
        self.add(plot)

        self.at("stretching the vertical")
        plot.tick_labels = change_line(self, normal, line_world("stretch"), 2.6)
        self.at("squishing it makes")
        squished = line_world("squish")
        plot.tick_labels = change_line(self, normal, squished, 2.35)

        self.at("tick marks are")
        ticks = VGroup(*[Line(tick.get_end(), tick.get_start() + RIGHT * 0.26,
                              color=TEAL, stroke_width=6) for tick in plot.ticks])
        first_step = interval(squished[0], 0, 20, -5.43, -1.13, TEAL, 0.49)
        second_step = interval(squished[0], 20, 40, -5.43, -1.13, TEAL, 0.49)
        self.play(LaggedStart(*(Create(tick) for tick in ticks), lag_ratio=0.19),
                  FadeIn(first_step), run_time=1.95)
        self.at("equal spaces must")
        a, b, c = [tick.get_y() for tick in plot.ticks[:3]]
        pairs = VGroup(*[bracket(a0, b0, 0).rotate(PI / 2, about_point=ORIGIN).shift(LEFT * 4.92)
                         for a0, b0 in ((a + 0.06, b - 0.06), (b + 0.06, c - 0.06))])
        self.play(Create(pairs), FadeIn(second_step), run_time=1.0)
        self.play(FadeOut(pairs), FadeOut(ticks), FadeOut(first_step), FadeOut(second_step), run_time=0.58)

        self.at("bigger steps in")
        uneven = line_world("uneven")
        change_line(self, normal, uneven, 2.2)
        self.play(FadeIn(uneven_label()), FadeIn(stepped_intervals(uneven[0])), run_time=0.65)
        self.finish()


DOT_COUNT = 100
DOT_RADIUS = 0.246
DOT_STEP = 0.53


def survey_dots(share=None):
    """A schematic 100-dot grid. A sector shows the fractional percent."""
    dots = VGroup()
    for i in range(DOT_COUNT):
        col, row = divmod(i, 10)
        pos = p(-5.98 + col * DOT_STEP, 2.29 - row * DOT_STEP)
        fraction = 0 if share is None else np.clip(share * DOT_COUNT - i, 0, 1)
        color = TEXT if share is None else GOLD if fraction == 1 else CORAL
        dot = Dot(pos, radius=DOT_RADIUS, color=color, stroke_width=0)
        if 0 < fraction < 1:
            wedge = Sector(radius=DOT_RADIUS, angle=TAU * fraction, start_angle=PI / 2,
                           stroke_width=0, fill_color=GOLD, fill_opacity=1, arc_center=pos)
            dots.add(VGroup(dot, wedge))
        else:
            dots.add(VGroup(dot))
    return dots


def recolor(grid, target, start=0, stop=DOT_COUNT):
    return LaggedStart(*(Transform(grid[i], target[i]) for i in range(start, stop)), lag_ratio=0.015)


def dot_opacity(grid, start, stop, alpha):
    return AnimationGroup(*(dot.animate.set_opacity(alpha) for dot in grid[start:stop]))


def survey_surface():
    return surface(5.89, 5.53, -3.59, -0.11)


def survey_heading(text="2024 U.S. time survey"):
    return label(text, -3.6, 3.18, TEXT, 36)


def survey_scope():
    return label("schematic grid", -3.6, -3.04, TEXT, 28)


class S05GuidingBridge(SpokenScene):
    def construct(self):
        axis, trace, markers = line_world("uneven")
        uneven = uneven_label()
        scope = line_scope()
        slate = line_surface()
        steps = stepped_intervals(axis)
        self.add(slate, axis, trace, markers, scope, uneven, steps)

        self.at("axis distorts scale")
        emphasis = VGroup(*[tick.copy().set_stroke(CORAL, 8) for tick in axis.ticks[2:]])
        self.play(LaggedStart(*(Create(tick) for tick in emphasis), lag_ratio=0.45),
                  steps[1].animate.stretch(3.8, dim=0, about_edge=LEFT), run_time=1.5)
        self.at("hidden zeros pull")
        self.play(FadeOut(emphasis), FadeOut(steps), run_time=0.75)

        badges = VGroup(*(boxed_label(text, TEAL, size=28, pad=0.16)
                          for text in ("✓  labels", "✓  start", "✓  equal steps")))
        badges.arrange(RIGHT, buff=0.31).move_to(p(-1.08, -3.27))
        self.at("axis labels")
        label_zone = surface(0.95, 5.4, -5.95, 0.14, color=BG)
        label_zone.set_z_index(-1)
        self.play(FadeIn(badges[0]), FadeIn(label_zone), run_time=0.48)
        self.at("starting value")
        base_zone = interval(axis, 0, 0.33, -5.43, -1.52, TEAL, 0.5)
        self.play(FadeIn(badges[1]), FadeOut(label_zone), FadeIn(base_zone), run_time=0.48)
        self.at("step size")
        steps = stepped_intervals(axis)
        self.play(FadeIn(badges[2]), FadeOut(base_zone), FadeIn(steps), run_time=0.55)

        self.at("next check how")
        grid = survey_dots().set_opacity(0.70)
        columns = [grid[i:i + 10] for i in range(0, DOT_COUNT, 10)]
        self.play(FadeOut(VGroup(axis, trace, markers, scope, uneven, badges, steps)),
                  Transform(slate, survey_surface()), FadeIn(columns[0], rate_func=linear), run_time=0.65)
        self.play(LaggedStart(*(FadeIn(column) for column in columns[1:]), lag_ratio=0.16), run_time=1.75)
        self.play(FadeIn(survey_heading()), FadeIn(survey_scope()), run_time=0.6)
        self.finish()


def all_people_brace(grid):
    return bracket(grid.get_left()[0], grid.get_right()[0], -2.89)


def participant_brace(grid):
    return bracket(grid.get_left()[0], grid[29].get_right()[0], 2.73, GOLD, up=False)


def survey_fact(text, y):
    return VGroup(surface(5.87, 0.83, 3.2, y), label(text, 3.2, y, TEXT, 35))


class S06TwoMeans(SpokenScene):
    def construct(self):
        grid, heading, schematic = survey_dots().set_opacity(0.70), survey_heading(), survey_scope()
        self.add(survey_surface(), grid, heading, schematic)

        self.at("bureau of labor")
        bureau = label("Bureau of Labor Statistics", 3.2, 1.8, TEXT, 31)
        survey_card = surface(5.63, 1.94, 3.2, 1.35)
        self.play(FadeIn(survey_card), FadeIn(bureau), run_time=0.8)
        self.at("surveyed about", lead=0.08)
        size = label("About 7,700 people", 3.2, 0.92, TEXT, 42)
        self.play(FadeIn(size), dot_opacity(grid, 0, DOT_COUNT, 1), run_time=1.1)

        self.at("united states civilians", lead=0.48)
        self.play(FadeOut(bureau), FadeOut(size), FadeOut(survey_card), run_time=0.45)
        civilians = survey_fact("U.S. civilians", 1.85)
        age = survey_fact("Ages 15 and up", 0.65)
        outside = survey_fact("Outside institutions", -0.55)
        self.play(FadeIn(civilians), run_time=0.65)
        self.at("15 and older", lead=0.03)
        self.play(FadeIn(age), run_time=0.65)
        self.at("outside institutions")
        self.play(FadeIn(outside), run_time=0.75)

        self.at("each person reported")
        day = survey_fact("One day’s main activities", 0.65)
        self.play(FadeOut(civilians), FadeOut(outside), swap(age, day, run_time=1.55))
        split = survey_dots(SOCIAL_SHARE)
        self.at("all people mean", lead=0.42)
        self.play(FadeOut(day), FadeOut(schematic), run_time=0.38)
        total = all_people_brace(grid)
        all_mean = label("All-people mean", -3.6, -3.34, TEAL, 34)
        self.play(Create(total), FadeIn(all_mean), run_time=1)
        self.at("including zeros", lead=0.38)
        self.play(recolor(grid, split, 29), run_time=1.1)
        zeros = label("0 hours", 3.15, -0.68, CORAL, 36)
        self.play(FadeIn(zeros), run_time=0.55)
        self.at("a participant mean")
        participant = label("Participant mean", 3.15, 0.6, GOLD, 36)
        self.play(recolor(grid, split, 0, 29), Create(participant_brace(grid)), run_time=1.3)
        self.play(FadeIn(participant), run_time=0.7)
        self.finish()


def hours_surface():
    return surface(6.97, 5.73, 3.17, 0.04)


def hours_axis():
    plot = Plot((0.36, 6.49, -2.55, 2.79), (0, 6), (0, 4.6), yticks=(0, 1, 2, 3, 4),
                color=TEXT, size=28, stroke=3)
    plot.axes[0].set_color(TEAL).set_stroke(width=5)
    return plot


def hours_bar(plot, x, value, color):
    block = bar(plot, x, value, color, 0.95)
    value_label = place_label(M(f"{value:.1f} hr", 28, color), block, dirs=(UP,), buff=0.16)
    return block, value_label


def activities_world(compared=False, predict=False, revealed=False):
    """Both activities use the same fixed zero-based plot."""
    axis = hours_axis()
    social_x = (1.05, 2.35) if compared else (2.26, 3.88)
    social = VGroup(*hours_bar(axis, social_x[0], SOCIAL_HOURS, GOLD),
                    *hours_bar(axis, social_x[1], SOCIAL_SHARE * SOCIAL_HOURS, TEAL))
    social.add(place_label(T("Participant", 28, GOLD), social[1], dirs=(UP,), buff=0.14))
    social_name = label("Socializing", axis.pt(np.mean(social_x), 0)[0], -3.11, TEXT, 30)
    tv_x = (4.02, 5.42)
    tv = VGroup(*hours_bar(axis, tv_x[0], TV_HOURS, GOLD))
    tv.add(place_label(T("TV participant", 28, GOLD), tv[1], dirs=(UP,), buff=0.14))
    if revealed:
        tv.add(*hours_bar(axis, tv_x[1], TV_SHARE * TV_HOURS, TEAL))
    tv_name = label("Watching TV", axis.pt(np.mean(tv_x), 0)[0], -3.11, TEXT, 30)
    y = axis.pt(0, 2)[1]
    threshold = DashedLine(p(3.10, y), p(axis.x1, y), color=TEXT, stroke_width=3, dash_length=0.115)
    question = question_card(PREDICT, y=3.28, color=TEXT, size=37, left=0.62, max_w=5.6)
    question.plate = surface(question.width + 0.38, 0.58, question.get_x(), 3.28,
                             color="#2B5A60")
    question.add(question.plate)
    unknown = label("?", axis.pt(tv_x[1], 0)[0], -1.83, TEAL, 65)
    parts = (axis, social, social_name, tv, tv_name, threshold)
    return (*parts, question, unknown) if predict else parts


def share_legend(share):
    active = T(f"Did it {share:.1%}", 30, GOLD)
    zero = T(f"0 hours {1 - share:.1%}", 30, CORAL)
    return VGroup(active, zero).arrange(RIGHT, buff=0.45).move_to(p(-3.59, -3.11))


def equation(share, hours, y=3.22):
    result = share * hours
    words = (f"{share:.1%}", f"× {hours:.1f}", f"≈ {result:.1f} hr")
    row = VGroup(M(words[0], 30, GOLD), M(words[1], 30, GOLD), M(words[2], 30, TEAL))
    return row.arrange(RIGHT, buff=0.15).move_to(p(3.43, y))


class S07SocializingMath(SpokenScene):
    def construct(self):
        grid = survey_dots(SOCIAL_SHARE)
        heading = survey_heading()
        total = VGroup(all_people_brace(grid), label("All-people mean", -3.6, -3.34, TEAL, 34))
        active = VGroup(participant_brace(grid), label("Participant mean", 3.15, 0.6, GOLD, 36))
        zeros = label("0 hours", 3.15, -0.68, CORAL, 36)
        self.add(survey_surface(), grid, heading, total, active, zeros)
        axis, social, social_name, *_ = activities_world()
        legend = share_legend(SOCIAL_SHARE)

        self.at("look at socializing", lead=0)
        socializing = fit_text("Socializing and communicating", max_w=6.2, size=34, min_size=30)
        socializing.move_to(p(-3.6, 3.18))
        self.play(swap(heading, socializing, run_time=0.8), FadeOut(total), FadeOut(active), FadeOut(zeros))
        self.play(FadeIn(hours_surface()), Create(axis.axes), run_time=1.1)
        self.play(FadeIn(axis.ticks), FadeIn(axis.tick_labels), FadeIn(social_name), run_time=0.55)

        self.at("did it as a main", lead=1.2)
        self.play(FadeIn(legend[0]), dot_opacity(grid, 30, DOT_COUNT, 0.48), run_time=0.95)
        self.at("averaging 2", lead=0.46)
        self.play(GrowFromEdge(social[0], DOWN), run_time=1.5)
        self.play(FadeIn(social[1]), FadeIn(social[4]), run_time=0.45)
        self.at("logged zero", lead=1.1)
        self.play(FadeIn(legend[1]), dot_opacity(grid, 30, DOT_COUNT, 1), run_time=0.9)
        self.at("others at zero")
        zeros_mark = underline(legend[1], CORAL)
        formula_back = surface(6.04, 1.18, 3.43, 2.02, color=BG)
        formula_back.set_z_index(-1)
        self.play(Create(zeros_mark), FadeIn(formula_back), run_time=1.05)

        self.at("multiply participant share", lead=0.35)
        title = label("All-people mean", 3.28, 3.24, TEAL, 34)
        formula = label("Share × participant mean", 3.42, 1.97, TEXT, 30)
        self.play(FadeIn(title), FadeOut(zeros_mark), run_time=0.55)
        self.play(FadeIn(formula), run_time=0.65)
        expr = equation(SOCIAL_SHARE, SOCIAL_HOURS)
        self.at("mean 29 9", lead=0.08)
        self.play(FadeOut(formula), FadeOut(title), FadeOut(formula_back), run_time=0.65)
        self.play(FadeIn(expr[0]), run_time=0.58)
        self.at("of 2 0 is", lead=0.12)
        self.play(FadeIn(expr[1]), run_time=0.65)
        self.at("about 0 6", lead=0.15)
        self.play(GrowFromEdge(social[2], DOWN), FadeIn(expr[2]), run_time=1.1)
        self.play(FadeIn(social[3]), run_time=0.38)
        self.finish()


class S08PredictTv(SpokenScene):
    def construct(self):
        grid = survey_dots(SOCIAL_SHARE)
        heading = fit_text("Socializing and communicating", max_w=6.2, size=34, min_size=30)
        heading.move_to(p(-3.6, 3.18))
        legend = share_legend(SOCIAL_SHARE)
        axis, social, social_name, *_ = activities_world()
        expr = equation(SOCIAL_SHARE, SOCIAL_HOURS)
        self.add(survey_surface(), hours_surface(), grid, heading, legend, axis, social, social_name, expr)
        _, left, left_name, tv, tv_name, threshold, question, unknown = activities_world(
            compared=True, predict=True
        )
        tv_legend = share_legend(TV_SHARE)

        self.at("now check watching", lead=0)
        self.play(Transform(social, left), Transform(social_name, left_name), FadeOut(expr),
                  FadeOut(legend), recolor(grid, survey_dots()),
                  swap(heading, survey_heading("Watching TV"), run_time=1.55), run_time=1.55)
        self.play(FadeIn(tv_name), run_time=0.55)

        self.at("72 8 watch", lead=0.4)
        tv_grid = survey_dots(TV_SHARE)
        self.play(recolor(grid, tv_grid), run_time=1.35)
        # LaggedStart regroups the transformed dots, so remove them individually.
        self.remove(*grid)
        grid = tv_grid
        self.add(grid)
        self.play(FadeIn(tv_legend[0]), run_time=0.48)
        self.at("averaging 3")
        self.play(GrowFromEdge(tv[0], DOWN), run_time=1.28)
        self.play(FadeIn(tv[1]), FadeIn(tv[2]), run_time=0.42)
        self.at("leaving far fewer", lead=0.02)
        self.play(FadeIn(tv_legend[1]), dot_opacity(grid, 0, 73, 0.56), run_time=0.92)

        self.at("will the all people")
        self.play(Create(threshold), dot_opacity(grid, 0, 73, 1), run_time=0.92)
        self.at("above or below")
        self.play(FadeIn(question.question), run_time=0.55)
        self.at("below two hours", lead=0)
        self.play(FadeIn(question.plate, rate_func=linear), GrowFromCenter(unknown), run_time=1.72)
        self.finish()


def predict_world():
    return (
        survey_dots(TV_SHARE), survey_heading("Watching TV"), share_legend(TV_SHARE),
        *activities_world(compared=True, predict=True),
    )


class S09PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(survey_surface(), hours_surface(), *predict_world())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S10RevealTv(SpokenScene):
    def construct(self):
        grid, heading, legend, axis, social, social_name, tv, tv_name, threshold, question, unknown = predict_world()
        self.add(survey_surface(), hours_surface(), grid, heading, legend, axis, social, social_name,
                 tv, tv_name, threshold, question, unknown)

        self.at("above two hours", lead=0)
        answer = label("Above 2 hours", 3.49, 3.28, TEAL, 36)
        above = interval(axis, 2, axis.yr[1], threshold.get_start()[0], axis.x1, TEAL, 0.39)
        self.play(swap(question, answer, run_time=0.78), FadeOut(unknown),
                  FadeIn(above), run_time=0.78)
        _, _, _, completed, _, _ = activities_world(compared=True, revealed=True)
        expr = equation(TV_SHARE, TV_HOURS)
        self.at("72 8 of", lead=0.25)
        self.play(swap(answer, expr[0], run_time=0.9), FadeOut(above),
                  dot_opacity(grid, 73, DOT_COUNT, 0.37), run_time=0.9)
        self.at("of 3 6")
        hours_focus = interval(axis, 0, TV_HOURS, 3.83, 5.12, GOLD, 0.43)
        self.play(FadeIn(expr[1]), FadeIn(hours_focus), run_time=0.72)
        self.at("is about 2")
        self.play(GrowFromEdge(completed[3], DOWN), FadeOut(hours_focus), run_time=1.4)
        self.play(FadeIn(completed[4]), FadeIn(expr[2]), run_time=0.5)

        self.at("most people watch")
        did_it = underline(legend[0], GOLD)
        self.play(Create(did_it), run_time=1.3)
        self.at("fewer zeros pulled")
        zero = underline(legend[1], CORAL)
        pull = interval(axis, TV_SHARE * TV_HOURS, TV_HOURS, 4.98, 5.10, CORAL, 0.67)
        self.play(Create(zero), FadeOut(did_it), FadeIn(pull),
                  dot_opacity(grid, 73, DOT_COUNT, 1), run_time=1.02)
        self.play(FadeOut(zero), FadeOut(pull), run_time=0.5)
        self.finish()


def recap_axes():
    y0, y1 = -1.65, 1.67
    honest = Plot((-6.15, -4.85, y0, y1), (0, 1), (0, 100), color=TEAL)
    clipped = Plot((-4.45, -3.15, y0, y1), (0, 1), (CUT, 85), color=CORAL)
    bars = VGroup(*(bar(scale, x, score, color, 0.43)
                    for scale in (honest, clipped)
                    for x, score, color in zip((0.34, 0.76), SCORES, SCORE_COLORS)))
    baseline = label("0%", -6.13, -2.05, TEAL, 29)
    tag = label("Cut", -4.44, -2.05, CORAL, 29)
    return VGroup(honest, clipped), bars, VGroup(baseline, tag)


def recap_ticks():
    tick_axis = Plot((-1.65, 1.15, -1.65, 1.67), (0, 1), (0, 30), color=TEAL,
                     yticks=(0, 10, 20, 30), size=28)
    tick_axis.ticks.set_stroke(width=5)
    return tick_axis


class S11Handoff(SpokenScene):
    def construct(self):
        grid, heading, legend = survey_dots(TV_SHARE), survey_heading("Watching TV"), share_legend(TV_SHARE)
        axis, social, social_name, tv, tv_name, threshold = activities_world(compared=True, revealed=True)
        expr = equation(TV_SHARE, TV_HOURS)
        dots_back, hours_back = survey_surface(), hours_surface()
        self.add(dots_back, hours_back, grid, heading, legend, axis, social, social_name,
                 tv, tv_name, threshold, expr)

        self.at("one towering bar", lead=0)
        axes, bars, start_labels = recap_axes()
        ticks = recap_ticks()
        recap_back = surface(12.82, 4.99, 0.0, 0)
        self.play(FadeOut(VGroup(axis, social, social_name, tv, tv_name, threshold, expr, heading, legend)),
                  FadeOut(hours_back), run_time=0.54)
        self.play(FadeIn(axes), run_time=0.38)
        self.play(LaggedStart(*(GrowFromEdge(block, DOWN) for block in bars), lag_ratio=0.17),
                  run_time=0.75)
        self.at("single average never", lead=0)
        self.play(FadeOut(dots_back), FadeIn(recap_back),
                  grid.animate.scale(0.65).move_to(p(4.2, 0)), run_time=1.2)

        self.at("check where the axis")
        starts = label("Axis start", -4.6, 2.92, TEAL, 36)
        start_back = surface(1.44, 3.63, -5.5, 0.02, color=TEAL, opacity=0.34)
        start_back.set_z_index(-1)
        self.play(FadeIn(starts), FadeIn(start_back), FadeIn(start_labels), run_time=0.64)
        self.at("what each tick")
        tick_head = label("Tick steps", -0.57, 2.92, TEAL, 36)
        self.play(Create(ticks.axes), FadeIn(tick_head), run_time=0.62)
        equal_steps = VGroup(*(interval(ticks, v, v + 10, -1.6, 1.05, TEAL, alpha)
                               for v, alpha in ((0, 0.28), (10, 0.4), (20, 0.28))))
        self.play(FadeIn(ticks.ticks), FadeIn(ticks.tick_labels), FadeIn(equal_steps), run_time=0.52)
        self.at("who logged zero")
        logged = label("Who logged zero?", 4.2, 2.92, CORAL, 36)
        self.play(FadeIn(logged), dot_opacity(grid, 0, 73, 0.55), run_time=0.65)

        self.at("next apply these")
        self.play(FadeOut(VGroup(axes, bars, ticks, grid, starts, tick_head, logged, start_back, equal_steps, start_labels)),
                  run_time=0.5)
        cols = ("Activity", "All-people mean", "Share who did it", "Participant mean")
        # The preview follows the lesson's table order and leaves its values blank.
        header = VGroup(*(label(text, x, 0.46, TEXT, 28)
                          for text, x in zip(cols, (-4.93, -1.73, 1.53, 4.86))))
        rule = Line(p(-6.09, 0.08), p(6.36, 0.08), color=TEAL, stroke_width=4)
        entry = VGroup(label("Reading", -4.93, -0.65, TEXT, 35),
                       *(label("?", x, -0.65, color, 42)
                         for x, color in zip((-1.73, 1.53, 4.86), (TEAL, GOLD, GOLD))))
        survey = label("2024 U.S. time survey", 0, 1.54, TEXT, 38)
        self.play(FadeIn(survey), FadeIn(header), Create(rule), run_time=0.9)
        self.at("survey's reading data", lead=0.38)
        self.play(LaggedStart(*(FadeIn(field) for field in entry), lag_ratio=0.22), run_time=1.25)
        self.finish()


class S12End(EndCard):
    LINE = "Check the axis start, tick steps, and who sits at zero."
