"""Pavlovian threat conditioning, with word-aligned Kokoro narration.

Blue marks the tone, amber the shock, yellow freezing, and teal pressure.
Red marks impairment and green a spared response. Gold guides comparisons.
The schematic levels encode only the direction described in the narration.
"""

from base64 import b85decode
from io import BytesIO

from PIL import Image

from bp_parts import *


SLATE = "#344257"
DISPLAY = "#222E40"
FOCUSED_PANEL = "#304154"
CHAMBER = "#344257"
EDGE = "#526985"
TONE_WINDOW = "#2D5870"
TONE_FOCUS = "#142F44"
BASE_FOCUS = "#172431"
IMPAIRED = "#FFACA4"
SHOCK = "#F29E4C"
STUDY = "LeDoux, Iwata, Cicchetti, and Reis, 1988"
LH = "Lesion: Lateral hypothalamus"
QUESTION = "Which response did the lesion impair?"
OPTION_A = "A: Learning failed\ncompletely"
OPTION_B = "B: Weakened the conditioned rise in blood\npressure, with conditioned freezing intact"
LEFT_X, RIGHT_X = -3.38, 3.38
QUESTION_Y = -2.08
CHOICES_Y = -3.04


def point(x, y):
    return np.array([x, y, 0.0])


def label(words, x, y, size=32, color=TEXT, font=FONT):
    return T(words, size=size, color=color, font=font, line_spacing=.63).move_to(point(x, y))


def panel(x, top, bottom, width, fill=DISPLAY):
    return RoundedRectangle(
        width=width, height=top - bottom, corner_radius=.19,
        stroke_width=2, stroke_color=EDGE, fill_color=fill, fill_opacity=1,
    ).move_to(point(x, (top + bottom) / 2))


def fill_rect(x, top, bottom, width, color):
    return Rectangle(
        width=width, height=top - bottom, stroke_width=0,
        fill_color=color, fill_opacity=1,
    ).move_to(point(x, (top + bottom) / 2))


def rat_picture():
    """A still, generated side-profile illustration, embedded in this source."""
    pixels = Image.open(BytesIO(b85decode(RAT_IMAGE))).convert("RGBA")
    return ImageMobject(np.asarray(pixels)).scale_to_fit_width(5.78).move_to(point(-3.6, -.77))


def sound_rings():
    return VGroup(*[
        Arc(radius=radius, start_angle=-.69, angle=1.38, arc_center=point(-2.55, .96),
            stroke_width=width, color=BLUE)
        for radius, width in ((.81, 13), (1.29, 11))
    ])


def sound_label():
    return label("Tone", -2.78, 1.18, color=BLUE)


def shock_flash():
    return Polygon(
        point(-2.22, -1.92), point(-2.78, -2.45), point(-2.44, -2.45),
        point(-2.61, -2.82), point(-1.98, -2.24), point(-2.31, -2.24),
        fill_color=SHOCK, fill_opacity=1, stroke_width=0,
    )


def chambers():
    return Group(panel(LEFT_X, 2.62, -3.11, 6.46, CHAMBER), rat_picture())


def center_rat_detail(mob):
    return mob.scale(1.24, about_point=point(LEFT_X, -.65)).shift(RIGHT * -LEFT_X)


def center_rat_stage(world):
    world[0].stretch(1.40, 0).shift(RIGHT * -LEFT_X)
    center_rat_detail(world[1])
    return world


def day_label(day):
    return label(f"Day {day}", LEFT_X, 2.16, size=36)


def paired_cues():
    return T("Tone + Shock", size=34, t2c={"Tone": BLUE, "Shock": SHOCK}).move_to(point(-.66, 1.15))


class ResponseCard(VGroup):
    """Schematic grouped bar charts of the levels before and during the tone."""

    def __init__(self, x, width, top, bottom, title, *, rows=2,
                 baseline="Before the tone", compact=False):
        super().__init__()
        self.shell = panel(x, top, bottom, width)
        self.title = label(title, x, top - (.64 if compact else .43),
                           size=30 if compact else 33)
        self.add(self.shell, self.title)
        self.rows = []
        self.baseline = VGroup()
        self.tone = VGroup()
        self.column_labels = VGroup()

        left = x - width / 2 + .19
        right = x + width / 2 - .19
        label_width = 3.14 if width > 7 else 1.99
        chart_left = left + label_width
        split = (chart_left + right) / 2
        ticks_y = top - (1.52 if compact else 1.08)
        row_top = ticks_y - .43
        row_floor = bottom + (.16 if compact else .24)
        row_h = (row_top - row_floor) / rows
        pre = label(baseline, (chart_left + split) / 2, ticks_y, size=28)
        tone = label("Tone", (split + right) / 2, ticks_y, size=30, color=BLUE)
        self.column_labels.add(tone, pre)
        self.pre_label, self.tone_label = pre, tone
        self.add(self.column_labels)

        for index, color in enumerate((YELLOW, TEAL)[:rows]):
            upper = row_top - index * row_h
            lower = upper - row_h + .11
            y = (upper + lower) / 2
            backing = fill_rect((left + right) / 2, upper, lower, right - left, SLATE)
            baseline_window = fill_rect(pre.get_x(), upper, lower, split - chart_left, SLATE)
            tone_window = fill_rect(tone.get_x(), upper, lower, right - split, TONE_WINDOW)
            name = ("Freezing", "Blood\npressure" if width < 7 else "Blood pressure")[index]
            name_x = left + label_width / 2
            row_label = label(name, name_x, y, size=28, color=color)
            bottom_y = lower + .20
            top_y = upper - .15
            axis_x = chart_left + .15
            axis_right = right - .15
            axes = VGroup(
                Line(point(axis_x, top_y), point(axis_x, bottom_y), stroke_width=2, color=GREY),
                Line(point(axis_x, bottom_y), point(axis_right, bottom_y), stroke_width=2, color=GREY),
            )
            tone_grid = VGroup()
            for fraction in (.33, .67):
                grid_y = interpolate(bottom_y, top_y, fraction)
                axes.add(Line(point(axis_x, grid_y), point(split, grid_y),
                              stroke_width=1, color=EDGE))
                tone_grid.add(Line(point(split, grid_y), point(axis_right, grid_y),
                                   stroke_width=1, color=EDGE))
            row = VGroup(backing, baseline_window, tone_window, axes, tone_grid)
            row.name = row_label
            row.pre, row.tone = baseline_window, tone_window
            row.tone_grid = tone_grid
            row.bar_base, row.bar_range = bottom_y, top_y - bottom_y
            self.rows.append(row)
            self.baseline.add(baseline_window)
            self.tone.add(tone_window)
            self.add(row, row_label)

    def bar(self, index, window, high):
        row = self.rows[index]
        region = row.pre if window == "pre" else row.tone
        height = row.bar_range * (.87 if high else .25)
        return fill_rect(region.get_x(), row.bar_base + height, row.bar_base,
                         region.width * .44, (YELLOW, TEAL)[index])


def opening_graph(rows=2):
    return ResponseCard(RIGHT_X, 6.46, 2.62, -3.11, "Sketch", rows=rows)


def response_bars(card, tone_rises=(True, True)):
    return VGroup(*(card.bar(i, period, period == "tone" and rises)
                    for i, rises in enumerate(tone_rises) for period in ("pre", "tone")))


class GrowBar(GrowFromEdge):
    def __init__(self, bar):
        super().__init__(bar, DOWN)

    def create_starting_mobject(self):
        return self.mobject.copy().stretch(0, 1, about_point=self.point)


def full_graph(title="Sketch", baseline="Before the tone"):
    return ResponseCard(0, 12.68, 2.84, -2.96, title, baseline=baseline)


def highlight(window, color=GOLD, inset=.08):
    return RoundedRectangle(
        width=window.width - 2 * inset, height=window.height - 2 * inset,
        corner_radius=.12, stroke_color=color, stroke_width=5,
    ).move_to(window)


def study_card(x, title):
    return ResponseCard(x, 6.46, 2.83, -1.65, title, baseline="Baseline", compact=True)


def study_world(*, lesion_tone_grid=True):
    control = study_card(LEFT_X, "Intact control")
    lesion = study_card(RIGHT_X, LH)
    if not lesion_tone_grid:
        for row in lesion.rows:
            row.tone_grid.set_stroke(opacity=0)
    comparison = VGroup(label(STUDY, 0, 3.23, size=32), control, response_bars(control), lesion)
    comparison.control, comparison.lesion = control, lesion
    comparison.results = response_bars(lesion, (True, False))
    return comparison


def choice_cards():
    left = boxed_label(OPTION_A, TEXT, size=28, pad=.18, stroke=2, min_size=28,
                       fill_opacity=.08, box=(4.25, 1.10)).move_to(point(-4.43, CHOICES_Y))
    right = boxed_label(OPTION_B, TEXT, size=28, pad=.18, stroke=2, min_size=28,
                        fill_opacity=.08, box=(8.48, 1.10)).move_to(point(2.32, CHOICES_Y))
    left.label.shift(LEFT * .30)
    right.label.shift(LEFT * .17)
    return VGroup(left, right)


def prediction_question():
    return question_card(QUESTION, y=QUESTION_Y, size=33).set_x(0)


def mark_reveal(choices):
    cross = VGroup(
        Line(UL * .14, DR * .14, color=TEXT, stroke_width=5),
        Line(DL * .14, UR * .14, color=TEXT, stroke_width=5),
    ).move_to(choices[0].box.get_right() + LEFT * .42)
    check = VMobject(color=GREEN, stroke_width=6).set_points_as_corners(
        [point(-.17, -.02), point(-.06, -.13), point(.17, .15)]
    ).move_to(choices[1].box.get_right() + LEFT * .42)
    return cross, check


def tone_underline(card):
    word = card.tone_label
    return Line(word.get_corner(DL) + DOWN * .10, word.get_corner(DR) + DOWN * .10,
                color=GOLD, stroke_width=4)


def tone_focus(card, color=TONE_FOCUS):
    return [row.tone.animate.set_fill(color) for row in card.rows]


class S01NameAndQuestion(SpokenScene, TitleCard):
    LESSON = "Rodent Behavioral Assays"
    TITLE = "Pavlovian Threat Conditioning"

    def construct(self):
        world = center_rat_stage(chambers())
        cue = center_rat_detail(sound_rings())
        question = boxed_label("?", GOLD, size=75, pad=.29,
                               fill_opacity=.32).move_to(point(-.45, 1.29))
        question.box.set_fill("#705A35", opacity=1)
        self.add(world)
        self.at("a sound means", lead=.55)
        self.play(Create(cue), world[0].animate.set_fill("#273C50"), run_time=1.65)
        self.at("what shows", lead=.40)
        self.play(FadeIn(question, shift=UP * .24), run_time=1.2)
        self.at("tone predicts shock")
        self.play(world[0].animate.set_fill(CHAMBER), run_time=1.18)
        self.at("scientists pair")
        flash = center_rat_detail(shock_flash()).shift(UP * .30)
        self.play(Indicate(cue, color=BLUE, scale_factor=1.21), FadeIn(flash, scale=.55),
                  world[0].animate.set_fill("#263748"), run_time=1.17)
        self.at("then measure")
        self.play(FadeOut(flash), run_time=1.24)
        self.at("that is pavlovian", lead=.64)
        title = label(self.TITLE, 0, 3.22, size=54, font=TITLE_FONT)
        self.play(FadeIn(title, shift=UP * .14), run_time=1.0)
        self.finish()


class S01bTitle(TitleCard):
    LESSON = "Rodent Behavioral Assays"
    TITLE = "Pavlovian Threat Conditioning"


class S02PairingDay1(SpokenScene):
    def construct(self):
        world = center_rat_stage(chambers())
        day = day_label(1).set_x(0)
        rings, tone = center_rat_detail(sound_rings()), center_rat_detail(sound_label())
        self.add(world, rings)
        flash = center_rat_detail(shock_flash()).shift(UP * .30)
        shock = label("Shock", -1.34, -2.56, color=SHOCK)
        center_rat_detail(shock).shift(UP * .22)
        badge = paired_cues()
        self.at("on day one")
        self.play(FadeIn(day, shift=UP * .12), run_time=.87)
        self.at("the rat hears", lead=.24)
        self.play(Indicate(rings, color=BLUE, scale_factor=1.09),
                  world[0].animate.set_fill("#263748"), run_time=1.12)
        self.at("harmless tone")
        self.play(FadeIn(tone), run_time=.55)
        self.at("brief foot shock", lead=.4)
        self.play(FadeIn(flash, scale=.35), world[0].animate.set_fill(CHAMBER), run_time=.55)
        self.play(FadeIn(shock), run_time=.43)
        self.at("unlearned reaction", lead=.45)
        recoil = VGroup(
            Line(point(1.82, -1.82), point(2.03, -1.70), color=SHOCK, stroke_width=5),
            Line(point(1.90, -2.04), point(2.15, -2.02), color=SHOCK, stroke_width=5),
        )
        self.play(Create(recoil), Indicate(flash, color=SHOCK, scale_factor=1.18), run_time=.64)
        self.play(FadeOut(recoil), FadeOut(flash), FadeOut(shock),
                  world[0].animate.set_fill("#263748"), run_time=.43)
        self.at("pairing links", lead=.24)
        self.play(swap(tone, badge, .70))
        self.finish()


class S03ToneOnlyFreezing(SpokenScene):
    def construct(self):
        world = center_rat_stage(chambers())
        world[0].set_fill(CHAMBER)
        self.add(world)
        day = day_label(2).set_x(0)
        cue, tone = center_rat_detail(sound_rings()), center_rat_detail(sound_label())
        self.add(cue, tone)
        self.at("on day two")
        self.play(FadeIn(day), run_time=.58)
        self.at("hears the tone")
        self.play(Indicate(cue, color=BLUE, scale_factor=1.22),
                  world[0].animate.set_fill("#263748"), run_time=.72)
        self.at("removing shock tests")
        self.play(cue.animate.set_stroke(opacity=.68), world[0].animate.set_fill(CHAMBER), run_time=.83)
        self.at("the sound alone")
        self.play(cue.animate.set_stroke(opacity=1),
                  world[0].animate.set_fill("#354F66"), run_time=1.28)
        self.at("holds still except")
        self.play(world[0].animate.set_fill("#263748"), run_time=1.16)
        self.at("reaction is freezing")
        freezing = label("Freezing", 0, -2.65, color=YELLOW)
        self.play(FadeIn(freezing), run_time=.49)
        self.at("in this sketch", lead=.45)
        self.play(FadeOut(freezing), run_time=.28)
        left = chambers()
        left[0].set_fill("#263748")
        self.play(Transform(world, left), Transform(day, day_label(2)),
                  Transform(cue, sound_rings()), Transform(tone, sound_label()), run_time=.77)
        graph = opening_graph(rows=1)
        self.play(FadeIn(graph), GrowBar(graph.bar(0, "pre", False)), run_time=1.04)
        self.at("freezes more during")
        self.play(GrowBar(graph.bar(0, "tone", True)), run_time=1.29)
        self.finish()


class S04BloodPressure(SpokenScene):
    def construct(self):
        world = chambers()
        previous = opening_graph(rows=1)
        graph = opening_graph()
        world[0].set_fill("#263748")
        prior_row = VGroup(previous.rows[0], previous.rows[0].name, response_bars(previous, (True,)))
        self.add(world, day_label(2), sound_rings(), sound_label(),
                 previous.shell, previous.title, previous.column_labels, prior_row)
        new_bars = response_bars(graph, (True,))
        row = graph.rows[1]
        self.at("scientists also track")
        self.play(ReplacementTransform(prior_row, VGroup(graph.rows[0], graph.rows[0].name, new_bars)),
                  run_time=.81)
        self.play(FadeIn(row), run_time=.38)
        self.at("blood pressure")
        self.play(FadeIn(row.name), run_time=.69)
        self.at("look at the lower row")
        self.play(GrowBar(graph.bar(1, "pre", False)),
                  row.pre.animate.set_fill(BASE_FOCUS), run_time=1.23)
        self.at("pressure is higher")
        self.play(GrowBar(graph.bar(1, "tone", True)), row.pre.animate.set_fill(SLATE),
                  run_time=1.44)
        self.at("measured both responses")
        self.play(*tone_focus(graph), run_time=1.38)
        self.play(*tone_focus(graph, TONE_WINDOW), run_time=1.35)
        self.finish()


class S05BaselineAndControl(SpokenScene):
    def construct(self):
        world = chambers()
        world[0].set_fill("#263748")
        scene_left = Group(world, day_label(2), sound_rings(), sound_label())
        previous = opening_graph()
        old_bars = response_bars(previous)
        former = VGroup(previous.shell, *previous.rows)
        former_labels = VGroup(previous.title, previous.column_labels,
                               *(row.name for row in previous.rows))
        self.add(scene_left, former, former_labels, old_bars)
        graph = full_graph()
        graph_bars = response_bars(graph)
        self.at("first check")
        self.play(FadeOut(scene_left), FadeOut(former_labels), run_time=.40)
        self.play(Transform(former, VGroup(graph.shell, *graph.rows)),
                  Transform(old_bars, graph_bars), run_time=.62)
        self.remove(former, old_bars)
        self.add(graph.shell, *graph.rows, graph_bars)
        self.play(FadeIn(graph.title), FadeIn(graph.column_labels),
                  *(FadeIn(row.name) for row in graph.rows), run_time=.32)
        pre = highlight(graph.baseline)
        self.at("before the tone starts", lead=.16)
        self.play(Create(pre), run_time=.90)
        self.at("called the baseline")
        baseline = label("Baseline", graph.pre_label.get_x(), graph.pre_label.get_y(), size=28)
        self.play(swap(graph.pre_label, baseline, .76))
        self.at("this sketch shows")
        self.play(graph.baseline[0].animate.set_fill(BASE_FOCUS), run_time=1.5)
        self.at("with no brain damage")
        self.play(graph.baseline[1].animate.set_fill(BASE_FOCUS), run_time=1.12)
        self.at("intact control")
        head = label("Intact control", 0, graph.title.get_y(), size=33)
        self.play(swap(graph.title, head, .84))
        self.at("both levels are lower")
        self.play(graph.baseline[0].animate.set_fill("#202C37"), run_time=.81)
        self.at("and higher during")
        self.play(FadeOut(pre), run_time=.34)
        self.play(Create(highlight(graph.tone)), *tone_focus(graph), run_time=.91)
        self.finish()


class S06FailedRun(SpokenScene):
    def construct(self):
        initial = full_graph("Intact control", "Baseline")
        initial.baseline.set_fill(BASE_FOCUS)
        initial.baseline[0].set_fill("#202C37")
        initial.tone.set_fill(TONE_FOCUS)
        first_bars = response_bars(initial)
        outline = highlight(initial.tone)
        self.add(initial, first_bars, outline)

        top = ResponseCard(0, 12.68, 2.94, -.25, "Intact control", rows=1, baseline="Baseline")
        low = ResponseCard(0, 12.68, -.50, -3.69, "High baseline", rows=1, baseline="Baseline")
        self.at("why check the baseline")
        self.play(FadeOut(outline), run_time=.30)
        outline = highlight(initial.baseline)
        self.play(Create(outline), *tone_focus(initial, TONE_WINDOW), run_time=.96)
        self.at("compare that control")
        self.play(FadeOut(initial.rows[1]), FadeOut(initial.rows[1].name),
                  FadeOut(first_bars[2:]), FadeOut(outline), run_time=.40)
        self.play(Transform(initial.shell, top.shell), Transform(initial.rows[0], top.rows[0]),
                  initial.title.animate.move_to(top.title),
                  initial.column_labels.animate.move_to(top.column_labels),
                  initial.rows[0].name.animate.move_to(top.rows[0].name),
                  Transform(first_bars[:2], response_bars(top, (True,))), run_time=.77)
        self.at("sketch of a high baseline")
        self.play(FadeIn(low, shift=DOWN * .19), run_time=1.18)
        row = low.rows[0]
        self.at("freezing is already high")
        before = highlight(row.pre)
        self.play(GrowBar(low.bar(0, "pre", True)), Create(before),
                  row.pre.animate.set_fill(BASE_FOCUS), run_time=1.59)
        self.at("with no clear rise")
        after = highlight(row.tone)
        self.play(FadeOut(before), run_time=.35)
        self.play(GrowBar(low.bar(0, "tone", True)), Create(after),
                  row.tone.animate.set_fill(TONE_FOCUS), run_time=1.54)
        self.at("with freezing already high")
        both = highlight(VGroup(row.pre, row.tone))
        self.play(FadeOut(after), run_time=.35)
        self.play(Create(both), row.pre.animate.set_fill(SLATE),
                  row.tone.animate.set_fill(TONE_WINDOW), run_time=1.29)
        self.at("whether the tone increased")
        self.play(row.pre.animate.set_fill(BASE_FOCUS), row.tone.animate.set_fill(TONE_FOCUS),
                  run_time=1.62)
        self.finish()


def study_routes():
    shell = panel(RIGHT_X, 2.83, -1.65, 6.46)
    source = boxed_label("Central amygdala", TEXT, size=33, pad=.24).move_to(point(RIGHT_X, 1.93))
    readouts = VGroup(
        label("Freezing", RIGHT_X - 1.42, -.76, size=28, color=YELLOW),
        label("Blood pressure", RIGHT_X + 1.42, -.76, size=28, color=TEAL),
    )
    source_y = source.get_bottom()[1] - .17
    both = RoundedRectangle(width=5.95, height=.83, corner_radius=.14, color=GREY,
                            stroke_width=2).move_to(point(RIGHT_X, -.76))
    shared = Line(point(RIGHT_X, source_y), both.get_top() + UP * .08, color=GREY, stroke_width=5)
    separate = VGroup()
    for direction, color in ((-1, YELLOW), (1, TEAL)):
        x = RIGHT_X + direction * 1.42
        separate.add(VMobject(color=color, stroke_width=5).set_points_as_corners(
            [point(RIGHT_X + direction * .39, source_y), point(x, .44), point(x, -.40)]))
    return shell, source, readouts, shared, both, separate


class S07StudySetup1988(SpokenScene):
    def construct(self):
        comparison = study_world()
        control, lesion = comparison.control, comparison.lesion
        header, reading = comparison[0], comparison[2]
        opening = full_graph("Intact control", "Baseline")
        opening_view = VGroup(opening.shell, *opening.rows, response_bars(opening))
        opening_labels = VGroup(opening.title, opening.column_labels, *(row.name for row in opening.rows))
        control_view = VGroup(control.shell, *control.rows, reading)
        control_labels = VGroup(control.title, control.column_labels, *(row.name for row in control.rows))
        shell, source, readouts, shared, both, separate = study_routes()
        self.at("in 1988")
        self.add(opening_view, opening_labels)
        self.play(FadeIn(header), opening.shell.animate.set_fill(FOCUSED_PANEL), run_time=1.78)
        self.at("asked whether one root", lead=.48)
        self.play(FadeOut(opening_labels), run_time=.23)
        self.play(ReplacementTransform(opening_view, control_view), run_time=.54)
        self.play(FadeIn(control_labels), FadeIn(shell), run_time=.35)
        self.at("central amygdala")
        self.play(FadeIn(source), Create(shared), run_time=.70)
        self.at("carried both responses")
        self.play(Create(both), FadeIn(readouts), shell.animate.set_fill(FOCUSED_PANEL), run_time=.83)
        self.at("whether each had")
        self.play(FadeOut(shared), FadeOut(both), run_time=.34)
        self.play(Create(separate), shell.animate.set_fill(DISPLAY), run_time=.95)
        self.at("before training")
        step = boxed_label("Before training", TEXT, size=37, pad=.25, box=(5.75, .84)).move_to(point(RIGHT_X, -2.53))
        spot = Circle(radius=.25, color=GREY, stroke_width=3).move_to(point(RIGHT_X, -.03))
        stem = Line(source.get_bottom() + DOWN * .17, spot.get_top() + UP * .12,
                    color=GREY, stroke_width=5)
        self.play(FadeOut(separate), FadeOut(readouts), FadeIn(step), run_time=.50)
        self.play(Create(stem), Create(spot), run_time=.43)
        self.at("damaged one spot")
        damage = VGroup(Line(UL * .12, DR * .12, color=RED, stroke_width=5),
                        Line(DL * .12, UR * .12, color=RED, stroke_width=5)).move_to(spot)
        self.play(Create(damage), spot.animate.set_stroke(RED, width=4),
                  shell.animate.set_fill(FOCUSED_PANEL), run_time=.60)
        self.at("a lesion")
        lesion_step = boxed_label("Lesion", IMPAIRED, size=37, pad=.25, box=(5.75, .84), fill_opacity=.24).move_to(step)
        self.play(swap(step, lesion_step, 1.05), shell.animate.set_fill(DISPLAY), run_time=1.05)
        self.at("after training")
        test = boxed_label("Tone alone", BLUE, size=37, pad=.25, box=(5.75, .84), fill_opacity=.24).move_to(step)
        self.play(swap(lesion_step, test, 1.15))
        self.at("the tone alone the next")
        self.play(*tone_focus(control), test.box.animate.set_fill(BLUE, opacity=.35), run_time=1.74)
        self.at("the researchers checked")
        self.play(FadeOut(test), *tone_focus(control, TONE_WINDOW), run_time=1.42)
        self.at("lateral hypothalamus", lead=.35)
        self.play(FadeOut(VGroup(source, stem, spot, damage)), run_time=.48)
        self.remove(shell)
        self.add(lesion.shell)
        self.play(FadeIn(lesion.title), run_time=.64)
        self.at("weakened both responses")
        self.play(control.shell.animate.set_stroke(BLUE, width=4),
                  lesion.shell.animate.set_stroke(BLUE, width=4).set_fill("#304A60"), run_time=1.02)
        self.play(control.shell.animate.set_stroke(EDGE, width=2),
                  lesion.shell.animate.set_stroke(EDGE, width=2).set_fill(DISPLAY), run_time=.85)
        self.finish()


class S08PredictPrompt(SpokenScene):
    def construct(self):
        comparison = study_world(lesion_tone_grid=False)
        choices = choice_cards()
        lesion = comparison.lesion
        self.add(*comparison[:3], lesion.shell, lesion.title)
        self.at("appear beside the sketch", lead=0)
        self.add(lesion, comparison.results)
        self.at("look at both responses")
        underlines = prediction_focus(comparison)
        self.play(*(Create(line) for line in underlines),
                  *(card.shell.animate.set_fill(FOCUSED_PANEL) for card in (comparison.control, lesion)),
                  run_time=.70)
        self.at("which response did")
        self.play(FadeIn(prediction_question(), shift=UP * .11),
                  *(card.shell.animate.set_fill(DISPLAY) for card in (comparison.control, lesion)),
                  run_time=1.08)
        self.at("option a says")
        choices[0].box.set_fill(TEXT, opacity=.16)
        self.play(FadeIn(choices[0], shift=UP * .15), run_time=1.58)
        self.at("option b says")
        choices[1].box.set_fill(TEXT, opacity=.16)
        self.play(FadeIn(choices[1], shift=UP * .15), choices[0].box.animate.set_fill(TEXT, opacity=.08),
                  run_time=1.50)
        self.at("and spared conditioned", lead=.48)
        self.play(choices[1].box.animate.set_fill(TEXT, opacity=.08), run_time=.72)
        self.at("which option fits", lead=-.24)
        self.play(*(line.animate.set_stroke(width=6) for line in underlines),
                  *(card.shell.animate.set_fill(FOCUSED_PANEL) for card in (comparison.control, lesion)),
                  run_time=1.22)
        self.finish()


def prediction_focus(comparison):
    return VGroup(tone_underline(comparison.control), tone_underline(comparison.lesion))


class S09PredictPause(Scene):
    def construct(self):
        config.background_color = BG
        self.camera.background_color = BG
        comparison = study_world(lesion_tone_grid=False)
        for card in (comparison.control, comparison.lesion):
            card.shell.set_fill(FOCUSED_PANEL)
        underlines = prediction_focus(comparison).set_stroke(width=6)
        self.add(comparison, comparison.results, underlines, choice_cards(), prediction_question())
        progress = Line(point(-6.55, -3.76), point(6.55, -3.76), color=GOLD, stroke_width=7)
        self.play(Create(progress), rate_func=linear, run_time=4.5)


class S10PredictReveal(SpokenScene):
    def construct(self):
        comparison = study_world(lesion_tone_grid=False)
        results, choices, question = comparison.results, choice_cards(), prediction_question()
        control, lesion = comparison.control, comparison.lesion
        for card in (control, lesion):
            card.shell.set_fill(FOCUSED_PANEL)
        underlines = prediction_focus(comparison).set_stroke(width=6)
        self.add(comparison, results, underlines, choices, question)
        cross, check = mark_reveal(choices)
        first = highlight(VGroup(lesion.rows[0].pre, lesion.rows[0].tone), GREEN)
        second = highlight(VGroup(lesion.rows[1].pre, lesion.rows[1].tone), RED)
        left = highlight(control.rows[0].tone, YELLOW)
        spared = label("Freezing was spared", 0, QUESTION_Y, color=GREEN)
        weakened = label("The damage weakened the blood pressure response", 0, QUESTION_Y, color=IMPAIRED)
        self.at("freezing was spared")
        self.play(Create(first), FadeOut(underlines),
                  swap(question, spared, 1.34),
                  lesion.rows[0].tone_grid.animate.set_stroke(opacity=1),
                  *(card.shell.animate.set_fill(DISPLAY) for card in (control, lesion)), run_time=1.34)
        self.at("the damage weakened")
        self.play(FadeOut(first), Create(second),
                  lesion.rows[1].tone_grid.animate.set_stroke(opacity=1),
                  swap(spared, weakened, 1.54), run_time=1.54)
        self.at("if you chose a")
        self.play(FadeOut(second), FadeOut(weakened), Create(left), run_time=1.08)
        self.at("check the freezing response")
        self.play(Create(first), lesion.shell.animate.set_fill(FOCUSED_PANEL), run_time=1.58)
        self.at("if learning failed completely")
        self.play(FadeOut(left), FadeOut(first), lesion.shell.animate.set_fill(DISPLAY), run_time=.70)
        self.at("freezing would be weakened")
        self.play(Create(left), Create(first),
                  *(card.shell.animate.set_fill(FOCUSED_PANEL) for card in (control, lesion)), run_time=1.14)
        self.at("rules out a", lead=0)
        self.play(choices[0].box.animate.set_fill(GREY, opacity=.07).set_stroke(GREY),
                  choices[0].label.animate.set_color(GREY), Create(cross), run_time=.59)
        self.at("option b fits", lead=0)
        self.play(choices[1].box.animate.set_fill(GREEN, opacity=.19).set_stroke(GREEN),
                  FadeOut(first), FadeOut(left), Create(check),
                  *(card.shell.animate.set_fill(DISPLAY) for card in (control, lesion)), run_time=1.20)
        self.at("weakened the conditioned rise")
        self.play(Create(second), run_time=1.57)
        self.at("and spared conditioned")
        self.play(Create(first), run_time=1.02)
        self.finish()


class S11ComplementarySite2(SpokenScene):
    def construct(self):
        comparison = study_world()
        old_results, choices = comparison.results, choice_cards()
        right = study_card(RIGHT_X, "Lesion: Caudal\nperiaqueductal gray")
        results = response_bars(right, (False, True))
        choices[0].box.set_fill(GREY, opacity=.07).set_stroke(GREY)
        choices[0].label.set_color(GREY)
        choices[1].box.set_fill(GREEN, opacity=.19).set_stroke(GREEN)
        marks = VGroup(*mark_reveal(choices))
        first = highlight(VGroup(comparison.lesion.rows[0].pre, comparison.lesion.rows[0].tone), GREEN)
        second = highlight(VGroup(comparison.lesion.rows[1].pre, comparison.lesion.rows[1].tone), RED)
        self.add(comparison, old_results, choices, marks, first, second)
        self.at("in the same study")
        sketch_heading = label(f"{STUDY} · Sketch", 0, 3.23, size=32)
        self.play(FadeOut(comparison.control), FadeOut(comparison[2]),
                  FadeOut(choices), FadeOut(marks), FadeOut(first), FadeOut(second),
                  swap(comparison[0], sketch_heading, 1.10), run_time=1.1)
        right_lesion = Group(comparison.lesion, old_results)
        self.play(right_lesion.animate.shift(LEFT * (RIGHT_X - LEFT_X)), run_time=1.45)
        self.at("gray gave the opposite", lead=.72)
        self.play(FadeIn(right), FadeIn(results[::2]), run_time=1.76)
        self.at("freezing was disrupted")
        self.play(GrowBar(results[1]),
                  right.rows[0].tone.animate.set_fill(TONE_FOCUS), run_time=1.53)
        self.at("while the blood pressure")
        self.play(GrowBar(results[3]),
                  right.rows[1].tone.animate.set_fill(TONE_FOCUS), run_time=1.62)

        self.at("together these results")
        connector = VMobject(color=GOLD, stroke_width=5)
        connector.set_points_as_corners([point(LEFT_X, -1.94), point(LEFT_X, -2.40),
                                         point(RIGHT_X, -2.40), point(RIGHT_X, -1.94)])
        self.play(Create(connector), *tone_focus(comparison.lesion, TONE_WINDOW),
                  *tone_focus(right, TONE_WINDOW), run_time=2.48)
        self.at("depend differently")
        self.play(comparison.lesion.shell.animate.set_stroke(GOLD, width=4), right.shell.animate.set_stroke(GOLD, width=4),
                  run_time=2.11)
        self.finish()


class S12HonestLimit(SpokenScene):
    def construct(self):
        opening = full_graph(baseline="Baseline")
        graph = ResponseCard(LEFT_X, 6.46, 2.48, -2.76, "Actions and body changes", baseline="Baseline")
        data = response_bars(opening)
        right = panel(RIGHT_X, 2.48, -2.76, 6.46)
        head = label("Conscious feelings", RIGHT_X, 1.98, size=34)
        self.at("keep one clear limit")
        opening_content = VGroup(opening.shell, *opening.rows)
        opening_labels = VGroup(opening.title, opening.column_labels, *(row.name for row in opening.rows))
        self.add(opening_content, opening_labels, data)
        self.play(*tone_focus(opening), run_time=1.60)
        self.at("for these graphs")
        self.play(*tone_focus(opening, TONE_WINDOW), run_time=1.38)
        self.at("measures observable actions")
        self.play(FadeOut(opening_labels), run_time=.24)
        self.play(ReplacementTransform(opening_content, VGroup(graph.shell, *graph.rows)),
                  ReplacementTransform(data, response_bars(graph)), run_time=.78)
        self.play(FadeIn(VGroup(graph.title, graph.column_labels, *(row.name for row in graph.rows))),
                  run_time=.40)
        divider = Line(point(0, 2.50), point(0, -2.78), color=EDGE, stroke_width=4)
        self.at("what the rat consciously", lead=.50)
        cloud = Ellipse(width=3.88, height=2.28, color=GREY, stroke_width=5).move_to(point(3.49, .08))
        trail = VGroup(Circle(radius=.22, color=GREY, stroke_width=4).move_to(point(2.14, -1.39)),
                       Circle(radius=.11, color=GREY, stroke_width=3).move_to(point(1.81, -1.83)))
        self.play(FadeIn(right), Create(divider), Create(cloud), Create(trail), FadeIn(head),
                  run_time=1.65)
        self.finish()


class S13End(EndCard):
    LINE = "After pairing with shock, the tone alone reveals learned responses."


# Generated rat illustration (WebP with alpha).
RAT_IMAGE = (
    "Qb|Teq+9?1S4BclR!}%t3IG5A5C8xGu>k<V002QuP)L$00003D25lQjO8CQ`+4=4OM8pK}r#>tO_dt}oam(rrRj`}*o=M$rs"
    "EHSY)nFBvlD=2JLfe}Rt}*R4A0c(XWyW1*)_pc-2%rPLfC|OHR;p4DIAWF5+PHM3>(q~W8E@kc|9?eJ`~Q2Mb7pswY&?*V1P"
    "j_gZ~_$Sg?e$Qw@`O?Zz=D0jT-fqdS5M8cgG!GxCSc$O3}#foO5R8d0m+^lHJU{;J=7)0{}?SU@m7`ZYm-mwVi%zYjY&owk>"
    "KZHieloOlr1CLUwXfgQ>+50OKVA#wa8Fv&hym%syl`F%uDzAW4$jrnulC0^}@q&IJhj4M&@f0+gS1X3r=9BXDfwC>;0gVMEr"
    "ff4U6-Jx1~a|3O1Y6LJ4N+A+~aNX{m#m(nnVZsAXDfF1h)gF7)MjRt2LGL9RM1A6SU*H&0u@uq1Qaa>nIj!iZ~DJ72M?P@Kl"
    "gdE$9W05GzoVlp|{tOfi-U(92D~>rf1=lt&@7gZcE(FuyR^)FBX~Njk_823I0#r=+tGf2c{;EGG^as%B|G9#FIUV0Vw%9Q!e"
    "ya`<4Jj=|@yBoquQUKC(m2=_=&^+Fvjq)Z*pBOQj`(x=3&`1`?j8f}s9@N#33#H=hQtvM4e^xOWgvtE#`oQeajCWnDW%Xk?%"
    "!q_;)NlswGkjmL-zE41xHkA82%cMqcoaEC=0@uOlhkvsJqM{?0~^7Y)CDThB*jWa{59zP5U2_mZ^hLI4du|^tis|&ARk#Ur^"
    "G$Q)zkkP93`UXjfPo0kvWXYwDex!soX4z`drFuHO0fiR8S^D2S&1VV77m%`ED3@q`yYTeE#@)!$W1=lyrhUw^Gy_Q!W~=Ke5"
    "m)%;oCO}cF8C1;(|-qA$}Id?h7<hFMKHJ=aQ_*>%N5C|0)hEjc>cGP!ztAWEWc<=o$e)Ri4{OO<Euq+F`9H#9KZQHqf%P-ef"
    "c20*7ZK{U|$^6B$<g;(9*1WyCu(}zLMEmr1IsXe{NLrgyhTZeh57meNdp*tOx(hCZkV0|SMgD%{+^`H`B5s^{*U+-g5eNa*2"
    "qjG}&#CLIO8D0FvHgH0*cZ2DKvMWIC0|bE*t;kFvg3emlNGamJSA{<W31arwNzY3tl2mF(aU>Pw05>Q(xl+g#|x76*(bfdF&"
    "?zU`nKH}p{bnrL?VS}KKRMP{c)Q_R~yL1wZpX!Eg{Us32vBZ9Qpg#?>@S`U%NCXo*+$SUh~JZM$f^--4G&){6HN#0ZG+Yr46"
    "B+)?KcjvSjCBY0tD=y0gPz48yGi4cVnS#BQ27>EeD}qY9^(G!5T;@9Tx|<+2yvcoQ^|FhoY6WrKHKDh0E4b32TAX2#kY(~v?"
    "MhTUtuI<QA?vM>z?a^@WQzke@#^V*&rqM*+1lb^en7&cHVTsnRaj3$auAW+g9sLSAyYKP5Gud|=}ZL2`Er1VoKdXab+QF3WY"
    "vwqKtskiq7ra|(Rbwc!fyu*Zbf2rs>Ztg-8LnqrUIAdrAQGjYGHI@AhW%s)1{k650$#pxu$9xN(Hqe{zGTGFuiCDXG+7+XEH"
    "Oovc>&Y(gD4*bkacRUKJt;3i$dy9>d{EeXT9^PyrIU!XHbb9Vw*Bt|xBC(@EuG+>p_);TvA3=}Ua@ZBk{Nebs?*D)jOtV)nS"
    "DFmufQ0dzDh9!?ws=6@K)gj5HbW>RRFaw5RQ`6nj&||{R?X>Yuqo-R9%H|7JCq%j@hb<?f&M0UTpyEj+AKT96(n00hfLB=Pp"
    "y}ghD3EX8ho$m(I@)L1PC}5*`v(8dEeIND8HMwD#A0RgGvl^UpIDotq+ZlMTtalyck5b3-;uBXI$>c&*R6e)3;iYNR2Z5HW^"
    "}GBJ&Bo_hDWAqOQx{KoaD07eL8=B3Ot*h78W5zntREg@WDnzvX`HGonI3-?Wb=azzWuxlqF#7IN_)@NS*=I`t4EHt=sJc!=j"
    "6GXZ1#|Qf>Iw^icQOck>z^0!evj~Xd>=Kexmn;2@msi&rT)Ow^`je&)umiCJzddk4xM8Ct0dt&AXOFn}jcTb*N&U45V{bv+q"
    "%bVR-LIZn20$32#1j~_E3>h6xIJ@t770_5!Zu1E`^2e-ER=4PM19#HuH-`Cp$(IJ0)a+wJc$yMUexxAPdDxUx0Va(-HA~_#n"
    "qDQ2JZUx|I70f+KG4y8%O03%1Dm_P)<uSqH2>#VT8_!FRtg(K2Kr*WB1KXVlDOh-FKXr=lJ+uW1FLvNVASTuKj6kb)9hIp1O"
    "L4Yw|875e)&{`QF&dOl8DWnu23rd>&{F$~uE0QH&HuiOPOSRTl~OesGm(34iPh8I+bX(6;Hsj{~NV_94VgU*CE{pQr{D)OU8"
    "*QcyI_$S>;HZN#1bSzf~pw_&|ei4@K>kS*0fH1_}b*tiy;0i#rD4n%|FyMRVADu_~&+}sePu+tL)g(Kdm!u<{;032oK4zMw&"
    "Xe37qH~#d@xhEBMEu=YN`<n<;U^JRt(s%s0+vl%b^tZxK6_5S`&}3CWL#aeWWBEe^OYD9^0qk?1o(UAX=PPk7n*pS-b5P1!U"
    ";FJomFmmV&+Q*coT!)l@VIHjRxkVZ!CS7q{G1be4nD5cxx-H%dc&j7eZFny4&6dac;OwT2SX?aV1F;y8Ogao-1g<g1sOmT7H"
    "j56LLslhrX*PV97t^^O&dIUlVzy>1hVRVk;-{cC9r6q*tTKUf4^O@V9D1%@7lEKNIYgr69reqfB}noPHG^5@2nM+qFZPzdSo"
    "C0U<}%v4;u8%YXH_M2dEDph|XR*vcYJFJN_#STPV;d%1eK>F(cm+(p0C2(-BQXMKZ(@g)qECww4D0>#sk*>OOVIe9^3atA93"
    "7+UG=|`IYubdp2bDDf9whT8K4qrI5;P;FQ(%!eu70{Q;xQV7PR0<vS3zT*;+0{ysVD+BTd{*A3kI^63%i*A<|=7(&pgxFPH-"
    "eYCi!d3JhwDA+HA<ee~amp%0}n~+0-ewR087<8{lA7gPC-G_mAQ%6}3>W9Y+W6$(agF4X63vxryvV$Tv@T@`7y7JV{nOfilt"
    "OP=Rubby<s*b%aV<?C`(!B#GgOpmNW`Fe%UGrkXa9v{T&oR*H0vgV*^yfRASXtl@uLjyvt>}c?H~LeB!mhR&O)MH<mzmzPxP"
    "<WzfI_5BG9Z;;wbd$c@9?4hsdjR{0v@6K!CfPukg|d2hh>fZCgw}823Er<cw(uF&GzcCGUrV*9DBbw#+HwS?kD^3q<g<SJ4q"
    "^Fh-KWm9SxbNWN0<5WIbUCo>EQYss+t<P2oU1as0BjvHrdOnoO@QOd<EY3Q!Pq3eeo|c-IayCKH#V#wHi;yH#TH8l;Dj`Vd*"
    "TiF3=D(kxtjtD!|espBGnK06Jynz&gAPwxgVbWL_&EBMxm+B!G_a&*V-NZdNH8Mp)~l%ARfjJUW!FVZ{hwcVED6O!I<%0=#M"
    "wPWhNo^dKE?GRB`Aimp2Bh*nnt%gvd#8OIv&T{Vaoo;fE?;rk`<PpnARvwR|yf)8GwgI@X-O2?PLTs>4poE)Wnnjr%QnXLfq"
    "Zwf>m<b55z8?t5y;O?*1)<SfJQ|oIkMz;gwwk2Q+phG^X(4XEr;8#vh+NhT7_~1H%I{R(E<ZaO2{97L^G64LaM19OaYdigs?"
    "neFHF1sg7-CmItiy{aE~!56oCzA7*#$IeD=@U^P?VzuI2j{-KdLdLfd-?3adQ@Ln9<t^m|a1As}bXdR<f40`m``~I|nqv06J"
    "6@C~s*%6B7z;zjRR|S<|({(#uE9MYPk-UfgUw2BIxOajd$(!{gbMF=%mGJLXXPYQjJox$pPUVJ{YDe-Q=L-a~a7ASvz|9g~w"
    "bk=?UBk*vV+(CUjI%AoAbd`EsY95k>8@vf8pQMFcgPcf5rK4@p9BWTt!!Ng7)QW^N}pcZgyPnFR^Y12L_X;h9bPwujk7cvd{"
    "2tqHjXId^P0Y}YysLZmzP91Z;k}=S_S{b)jtMk7kO{E{Z7zdM82TjEntWqeK{r7gzY}!=IX;IcXH?66Ny{j&Qv6h!Dm5Pucx"
    "p8~iwpo~7&ctTCn!5&=U+J%LWl6_z`9-ZDr)7EXemy$2ZP7eGGeXH%3PN+n{AC)_W!Ts@e7j@@4uqsR#@WcNlvcPY2mxHw0p"
    "l;-aA}(?=UWzugpT}3;$IEB;MPT!Q&nr(Zd*|N$}m#&$&p-uZW@qPgc4r_P*N*`10akB2q<))YwCspddEe;=|hjrEiBvgX{@"
    "ycVJ<}4p-UXgv7J{4PEJOeeQa>)i`Z@gL=mk?Dix8@j};BZnw=@_g7T`VtoYR>?b2xgr92eUpNL6eGy+DOakTfQ&b8+iwjiu"
    "y-3HcE13&57GK0~e0fEAMH%RHZ=ccp4qn^&v&0T(f+izG+Y3zgiYKVk17Aznna@B-2=vU!5N)a5@|H|B{L?4HhF#c9>aIW7L"
    "qd}uIX#0VuPtb+o@4ZYc0t`p>Rmf*K5NeA3u4hS*XvXB=QX*;cvA}}HWa-)U?0qr;kWaRMWf=~^l+F&YCP4`X$2A#*1PdbJf"
    "qUjFeq|Jn(0%nty0#t2NbMmMNXI9ELZFU^&)bbJZ`=55&rAHM{lHhC(#H;pNs-h^4^V`)GapEhAbR2kZx6XcY{Rflz_#T(^u"
    "vYAJZjbyNak%!42dTP=`aabd~L=Xu`n$<U<^pc=>Q5bf|Zk3+Q90vIc=lL56%h@P)M7G4ZcC>-=<xt$CFESkoH8U6h9PHZO)"
    "0bCN|r?zM{z<Ab!r6@l1WpmUb6P*_<__(=PfX5MUoDJad8+aQ3Q>Ur`DH0m8`ml}8L|Bp3jh!<ne*dZR01*!R5doRf7<dpsg"
    "{W(Zl^8)$IiN?zWo$aeApQX}in1)ECdN_5EDhdtBUyb1!2W#^LPMZq~vNcJsn#|<Otprtkv+<l<K-ib^eb)kuS@9ZQEaT6g#"
    "0;9$XeJ}pg=iX8aX|XHmu=|p&ovHc6$$jr-4I0be&AbSfE{1zlJ$oGAVHynzP|~*d<LYfy5(zMlgT!LPbKlf|H=IM_bywH1H"
    "IaFQ?gNOC0zU~5^O=yeqEUyqXgnBu+cK)!ER378CP}>dT+;}9D`=(8ceVLo{a_>Z5Ti6mYIfzn$GG$XhB3PVwK<Qabs`O?xl"
    "F{flw<KMYApsB`xkcOcpYdoNT#k%|DeiE;0@EJV~@0<7|0CI?MZM){6zI6hfq)@nDOg2IQ`IZ3JH<{cS1Tm{lk7k8a``;&k}"
    "BCz}6ZoAZ=h?jsi<ecFzBzNx+KKab2rmJ^Tc#czKbOZXeupcy?GLVx3fi1v5I%i=B5UOnpt=aW4=vR>);L@z)NSlm-ZhcHzv"
    "J^Ltq13k`avkseSlV=sWEIy(?9#xH?{ln^LAUFsJ8axR2|bQTId9@}oJ#}{SxLmjBIv{Qin<#X`6cfexvr1hnAQX0s#PqqGX"
    "9EI28*8ZE)n@0l`CK+eEUZY+DgwzQ-XQTng1CMb4OLic8W`#(OYluq}E5-v2X9fu<l$`m2YRI5j+D$@|6~ZFTJ|Dxc&j_-Q+"
    "IOCHT*%woDl+p}<;=?kmxyxOW##9x5RGa<I!k)tnTH%Uhuf(`3K)j!IdUdFsQmmp6R8ETQoG8TFtNdjtt-X>&>?ArghLP@$c"
    "ub~dZTK?bGe?=vhSQdO+|swIja-F{@{ZbAUiDfAOJ&cVy)s%c;{yy|9soPg1)6BLb_)FWh_W%fs47634zRhM;92l-XHnl+dM"
    "a2WTt@Xd<FZO;W94yg;01c0Q7DJ8Z^%U5~PKp4Ek?z3JU_($6Zq_a=_|`J)0s1^U}l@IKQj0;X=v_?Fu0fW497gc@|3}mBkI"
    "vEIUB9_6eb+c%~a)EFrk7v}|~4GVe}qq{1==+?!OIhT!T`Gc-6|*BjDt<rw0=w@(KRhLu4GDw_d=tgPSwu?2FYtGIM09rhR*"
    "dJiNwFMUfS74-b09YP$`K6Xsl?z}uM48ai<OXFx6(&cvN=8m~fygER!XD}oJ40>b(CE+j-2++Rcl#OmTYL4w_la-ljQK9R!?"
    "QA6q<Erb*O_-(Hjkz#{#Q5GLwW}A;`gQe!FFu|8%>Ui<=)^ZxPJZHsdq#K8Z8i=<j6z;_pcKl}hyoB8u=D)BQhEU*lWk)gGa"
    "t9;ug!)qxEFAsUgeH7Xo=Xi9aU3rf9lR*<sDj_-Lp+jG&fHJfJ+8~>c;i~X3NDo+AQZzAwsC81<L$H%j;h|EPOTpENRojl)D"
    "4@D@&?4?Ff)No**u0Z!%U9Nfj=*iTv>4|4#e-?T1f2c}#zZwzTnUUbamWhA0g~|5G6x3Tq*nd%0ra1#FYj5bB|tOAXXAwL!y"
    "Xnp`0sU3Y1t<4~trW3~prlA|q@?}77Sou%I)E>R$G$E=B0jIGGd%m$#!T}G(JA|arZGQt=X^tC%QB@{Yz1Ofy?m5dO`C|Awt"
    "2MG$g-Fuh|-_+w`2k~9-Nc4a!gS0Y|Fm<X=Sx}}&B+SNyr%Ee0u9*Mo<pZ-IqToB$5V9!?^)^{VagpAdqYKk+Ap#9h&=Dwst"
    "QLU-C_Hn4;aHQQ<C{GbSzL!ZV5x4kiJcmr^g;<C%wC6Zf%yHnGs0N_n$k9i!%~5>1nQub2UIBr6tx0sL;DitK8v|P0|x0mUa"
    "x*xt3ZXj!E6(y41_9McKF#7n9D}vx!(zYzHU`f)k%mZ8)EM)Zl<;g;-RWd+zOCe=u)Qknp%|3>2^t@X#fEO?UJ8&jSEQf^F|"
    "$!McB1P!a13VxI;!ZWkyvVR$CW=GtUY&=04YIX|&daI4Hz|R%%&7?Ul}-!60bw+dn>?Uj{-B>nK6_(ho_SA03!UTE26P7A#2"
    "e2VG4FVSU~vqtP@bfzoVnLRkbrInq*TU1>CMaN^xn)*W(W$q-qw3D^b9JHSaMsh9S?V;|hxuX{rZBlb<ZM35|z97ov*WVCkR"
    "=aL-7jH4E~XF4lAW2*3D<VAVYO_yWgLC_y+JJpT7K>nJl7}<iWohsO4AN5RxC)vb}Ld<m(pqX-B60|&olwS6y^s_!*+?CHea"
    "Q~sVVSk-X=mmi8ESZ6vW{$tnJt3NM;fPyZwP32(GJ|PvlR??t>rKJUK{aA7J?{(X!Qx9^uxa%a5;Hfw2XoQ!gO-Uwfgx~#^l"
    "ZmI6b|UUd&1{`;Pt!#3UlvwigY*<xlHSrA4I=EgDt?D!ZcU*0+s;qPzjG}PChUTs7c$Blb4|IX!)hx|9Aw&wsr6;d^e~#0B-"
    "a`0k<sHG`NuQk1EqhV(N#=5Ft(=!F*}a{b?y({lM7H;CLShz$Ynera|5VlAGlCOH0ZUzU(=~T<{_U^QF~=3v|y42y>3g&(D4"
    "5FjnP}1hd@Sq$jcW{2a|P>7^@D#OIEJBw*AC2{?pKd~v@ejYjL$QMO)AhX=t{Sx=#BY@7BmZbD2yvyhNv3}8+O=uIATF8vX?"
    "(P*HF;qJ5gz0Y0^FFdQH+}!L*zah-Mzg5yCn^6xYq?Hffq1<XeUgLy|>R6xcWFb8GabfJI4gD1d+V!`7d!?q4R0{;i33KdyB"
    "R3p?y`_$5UcI)y@EWKp$2g0?%{O*Sz0c=LAZ_3rjLSw2U%h2_vOhSE4>ucD&|%0W_RTffjHF!8GR~j%dXonWER(J*tz_SJ)6"
    "@%lzy%yHSW8j)j+AlyYES{BUavv7X|<PH9MGX;{m3NJo+K;ev?6N?|MZd}jLk!HNb2<fy=J32XID0ol;2;8%R<-6ZUs$82{2"
    "$X2wZ-7ehN-Tb4RSgxDOo#Zf%jx;=BuJx`rD51%~J|!b`|yvImY^#%4mQ1q#ses#R88N*DG8Ni5u+wvt>020V(B|74l<@dhj"
    "jB5vDSh4bohT8j0GM#R}4?uc_Cy$Fa9SarhoN?x<RDY%l)W&r#JU;wsQtDh}St)AFZpX1&=f+(cno(HDM`q-;CE>+r^7h@u1"
    "kS0}HKFTlT51*lt6nac+2t`kPbgm(F;pol#!rnR-XZ!}*pMxB=Z(F5w6wp~>zjaHIo>1i&K<>Di>tiVI*S^9W0$_V{CHF`AG"
    "MS#xA~r(cj6o^!8LKr1Qz5JSMX#?#L{oZpp0u)4Y2z^;VT_~o;6IIpH!@S|ob}B^(<n`C9oosT%j-G%i7z+D5K(a9-a`Us7)"
    "aqo)brL_J%^r<EL8SfYDd4Mwe_hEKvUf@(yaGoPku1#Z-MrC8)6#6Gcxd0NeOfY=1b$x!`{X~YKTxaj^FpsNL9yF1(uBN<0j"
    "ABspLgN=-$sH=r&`f*D$-IfdV!F6e2ZB5UZ|ANjxz}pUxg|%Li+9JFnE^c3RiQ?;D1oToG)Yqh3be$ywAcu;5l6v_Y|sOsGg"
    "baYTs;_quK7X1hxpx}8@hz^q9_1zh86^6W}1k-!Ryfny#iV@2ZTJ|UW7UKDktHsju2E$uGNy|J%bV^54e#_$p$EkqgA1TsUS"
    "r3}MtriWT;z?U;q%3i(aab)nM-FBbmw@bwi4C@E99Uwibeb@5cfj|Mm{56hK%JfF!+A>B`4b!XVgk=_@Tc4iC)7;H8@I-zy6"
    "RG=t5(+FEbc~*Ui?I8MVT4|3?S3~CNJ<HXMt&Pd<hpFkAYzydvsdZHBA0p=Mp9!!)iY)BMlKweT%4U!Ld~yQY!f)Hiu+j`8f"
    ">C|{LO4>A>ccN@IZvI|I|e0(h8O;fB|GYunSReX&4CtHNCYu!48vkanDeP4=C%i)?x+~rFbd?=yQfJ4!&0mBxOAE?6{SPTzF"
    "&Oq%Ah0bf$zDl=cgz6PA%Ob5;glVCv4|by$S8))wZ0;W?=RD8SkC5&f7bs8Fd3aoWG2uY(~&>Rk$qtXVj3b2>>_Te=gH8j|I"
    "{qo!!|h@@U-X-GE@-CqT&US+5qYi6aEm{cf<3-Sp~3CVh_Kp{Nqq0!(yU}d4`E6|pYbDQ^N7;HD%_-pirRsUQO&{UA@<{H#}"
    "e`P)l6>^7j=a)6MDfrItlq1|v|E$M6*m;&c=jaWGM<@xt550~KL+d_4O3rPDreUF{lblQGza}go-SsXKVPu4GLF~ajy>tg09"
    "|esB-Z%RRx%8b(3SAeD7NQ@lu3G%#7t^QC_;UJxKK$zEd0Xlcg`0?uT7gs<+ve&<E^W@Q`-aT1{ihMqbhl0^-*|%t{e?izUl"
    "{iq-QCRftA<(kt^M}Z$L=_%vQufk`)d5$A-BA@s*WQX(!GkfWl5XnK}p+a^OO{XzlN@elm9$T8Zpa~rgxTEi1-66;6P~fcZ^"
    "9t7*29Ua{AArcW*wvG~KnFlr=a_(-@^d3(tM({gvBe>T|{q??@Kczf2)|uDJ^fC$%>3Eg^UO=eHV^YAGcGp9=UJ!r%k+dLC2"
    "dn^hi!e((49pH@s%l&z_4!)fe^I2?uC?q^*7SuH-;`3vkhe~Va3WVZ#!%)3O1|8mXO-WEbN!+pVx=cGFv-|Ert|F@VzdW_98"
    "96tjVXkhRZ#(gluI7h7e>7rt_XsmHJbfQ3_ElzlP){p;s;dW{0=ptr}A^dhqq8Iu?!FSwV-flugR`Pm%<_cGU+D~o<t@z>};"
    "zIbL+a)dywos12yW@73S)LGxOCIa4^ymcq><eO#CDG=6u6^yhZD^TNsVnIRuwvw|vjkiuA+ouOvsL(=_t<orl2=G>;enWp*T"
    "rjAuGqJ0(I3lJE?I3j68LY55_k3{A(DH_j|Y8i0@oD=83@h&_2b6lgtDF(S6>mfV`w55>yyHEr#$jkRgIzkm@erPSV{pMH@Q"
    "f#3lC2#)X~v7LzT*{jkpvhS|%bFwe@>`UAN-HUuRFb^T9_Ry5iii=M3(2@k8Io>lAB-zCqwGxr8yo`cGPqTzYQOJls9Vz~If"
    "LU?%~I8@O<ILr9|uXV$R7l9TRT9E<7p%wGELlW9Kxd@mBpL8y)ku5%vOk?SbxO(SORU$uJW*Y7=j`;FIiA2O_S+jfPKyrO7U"
    "ghT+e2y}n>&2{Kh@^m`K@nxzJ8)+4ftwLRT7LVhT0bXuRNkwe=am9*``jcTu%8+gsG`H8qPyf1gZ#@@WdW@B;=OhJSIK7NuQ"
    "9q3loa-^pW5U#R^T<I_H-Ah0+*y0(eem6LSKo4Jc|}DbWPla|pe}2G6g<SB^`JX8)H*S(fv_g2R466v`fXD9fZ2ouc+NfrZz"
    "4sH<D$NHC}}FN1WHdGHF5F&gWQ#x<cYmN_+4HekkvHA>k7e@M#ZtV4iBxbjs5oN;YDK}`hHBWN5}U(zC2PK1;|wFZxf<1LY+"
    "_Ure>uiQhMQg`y56Y<Q}jG-@AYj6=OBOY7Gj{ghp%#(7^gmhm4D(<Mdq6NRqXd!(B$-_|TuVhM`auzCfr@!fNQ;IV`iOrim8"
    "nSW~_3&}W~l{r0ZcKD_0myRR)N9+U&cnfCWa0qjYt`uN7+5_Y$uq4k?kZ~4>EH5;NIaDMrOgs$4^wyhsJ8EAkn!Lg#8e+o<b"
    "(4fda%7$F`_)?CN3+WP&Kh0#;%cao?><XX!HY6Tc_t#f1-g(>EJx2}9J-K%{yEIGvseZ0M{)8yafi%wYN%r->8Pe^PoQGYy3"
    "xVvR)hIkbn)}+2fNq2>wZw|zr$JNr29$~l^|<-9KM&Z``HN?i-r*vH=>sh8_v`U^so(kP<nbfh7eOwuTLpD#AxxoB5;?LF$m"
    ";t=jkr5-_aBl+fZn^;5?)Qo-f6*nU;MA-iZQvhA*YEnS>=J-BW;I2HD!^7s1W-~-}DT4Pwa%Bwyt!E7+<>Rje7=m&Q_kZlY~"
    "N=rcuV!kugb6;M47iZ76)b{GRSs0hAOz@{c7<uabSFurwS$Etituyg$<t?j*W79JD62G+S$a>Xq+&xn3fgPPT{l=E?r#Utmz"
    "T;g^Yb_iddW3WXzSkw_%W2(WO7CG%O{DS^Ug_bDU0=>@Bc-GDI2dt{&GWfk^%{qZ#SVM_~0ga!}0-x`(UZ%u4^L%`<2lwJAp"
    "{N+0j)N_YuPY938`0MKP8`AQnvFNUzMR^{knR5#wZoF2Kr1lJD7cRA_PA`6@Ft2d$GYm4v?zFf&;EuT9g^PN1Y+G2`>*N#j?"
    "b4Azyu7B;)nj33lbev*)2>ivZl7@zr!Lx6XG#+d-86LF<^|h0+Kazs9ds5(FAi^7G3(<=Pd)MAJ@-ES+MDlxJ%8QCg)g1isx"
    "ZU3Mj=V5vc`NLm&&Y_^<3cc2&3-m^l8`cHo3?36!}-(!GCw`uH$meU6oM)MgtH%Re>d=u>NTdq)FPXfKYbXfDu={xn%Xabyf"
    "A%`w&eFO)gCvJDY}-N~`fe&BlbYQY!T6_U~Nz!{oa!JgEqhQ&ohrjFWzr%0cip34k>?s*q8XX}Pz>Oyy*(<l%8{S{9=6`&Q%"
    "Y9&Z6np9MqUM^_NIfHqZ@sWJzSWVUKwdCv7W-0|7GU)Jua-Xr+oBf_%k6xpAJ=mGXwMN)7*9*^s~&h1wlMYxFN<=-D&UTUMn"
    "q<k%Be~aG3gTU8IU9n&|MA9eJN$EnAsRKxY#|7f9H`)QEO&xx9P6Mac-$PUVnC`zoAY7W4Q`V#3u<<uteb0pFKYa6*cc%UM>"
    "EwA|&9N@;bz@G`kaqjw!p4oeU+)b-lk&CnoEKA{6_Iua_kMKUxo37OYum9^2mm5l);-9b-D+69*Ae%e+tec|%yj$g5V(*5Y2"
    "qdlfH2~?)gDR9$t@@??9jP&SxZ{fn%rsK#uy4za3hk0u3K39VlimR2!#60!2e$=Y1VC|VIJA{&%f1+e!05<SX$OHj63E$rpk"
    "(##lP$fTGP(<9O`bo5VN+OI|JclGp7`sy`4B_-7p-5j~Am6l2lJx$b}6Vm$<E8G9rlv12-7L@Y<wJQ5&XZ+D&HLT^Rsp9!6U"
    "l;tC$*wv@V#n>zz-(%CL?f$8PLfqLLSO5L8Tm@tyN-V|;#!Nx3{XrxBFlroO{pC|*C4DQgNFHm=Dd0uiPuE!Bq-IfN&FHlyY"
    ">s&g4$8`q_P#qU)jcq43<&8p@m?2rTvJR9`8eI9{MHp8ELyZ8#Xau-pM`7Zj@ku!a6wgQQ7#)4IOsU-Wd)9f7arw8^CZcm0i"
    "{yxC>2aZcWFh1AajT|X6W$16i`)&Z3w#Vh0saw7Gf;BF^~Ljg5z>pgjG6k~gpwpEM)h2cx-W3+#fWzSK#LQve`D5eM4@wC7|"
    "TANy%iCao9!d&hzkb1HxgJ=KJYBYXHPQE3W?#t-3Vm9#t{vtO1j4s!!u?tFg@-*X5byks4NCOs!%%g;oV1Nmw__I51+5nGqm"
    "{j^>+4pzJRe7Ltm^y+x=aQ?_baYNOsf4fu|VCs5QT`vkVUM2EAU{fvPjrJKO83`~O_~>0EKTu5j2qD0<G_2oJ$=`~01SK$1}"
    "l?LJox+vqNe*&?nB>74NCHHKM9G}VAx+DZ4kF?rBQKX$i^TrlE^&%b=Mxaii?n*QXSuwRrx1M57VRdW^uHiJzc=MTQ=>1p#f"
    "@2)YhQO=g5+7deHq~-;p8RtU5nLKuA%V4-`Fwo?zQ#tkh?X}q8;#?}q5cWuEmq9jU(GhQc_eHfO5NCS`MG0Z9jYCu9flYfi*"
    "t&R_5LVqa_Qwsf@e%-*TT*`f;Iqy<f8@AZZoU2S58wablg~c+{L7g${+Ks=?uPXXR_^&{+df69T~Stzn|N@_oO*?JROW6IqC"
    "g;$qz~Q@$m=@f=1GguZi|Tc@%=v-HmXq`HR9`sBG8w(TDD}AxfFs@MrlBp(4VL~mks!Z&14F$V)Q#%-AxJ0%3>KMZ3@~97;("
    "*qdr@(RcjGwdHEDy559(fcW5W+rOBQ-!6Qa>O7Vbw}`|7rjfu1sHS&dOU=kX`ko&cJU`XE76;wq|kPQb|j!)w<qX^mum2V!>"
    "5?4F}J98;X1+HY~;8$Ztdb8>l$$ERxm>6JG;d2?rgtnmdvl5J?zrfOOaIyDQ5ZdHCveOYB^0BD|XOV?AvBHm%hr4!cLX5pCt"
    "G(}l*Ro57(t3=#NQxbCO4lve4KAq;M6d=w|!n9QKFLX>q-E@QbKShb3_f>FHs<RlcX;jgvV``_gbr)=6q{+;YnNwNCW(p}qN"
    "g>8wUPtaJ$>aj#-;PWJpeZQA=Kx0j_x`yw@1gF(FlXnG<GRPoU494uvBw`4^NM2LfXyYU9CO5)uditBTnBZ`u{~_~uy9~=@J"
    "z)0zuwy|<glbl$T7us-VWr#Q;w-<2Uv*p%O+n?k>;S(jvabAgW^vRb>WL4&$)?+`nsvNo!%zwWQu6YdeNi)4K7@T=*O0$qKK"
    "m_hw#AiPwpGpt$?|)vzRimRwbfdPALmhoZIwUX<y`MGF9~6y@>vny(@^>VW0wIJC^<Y@~y*;FO4Lx%9RF0jus<ZPS}p9$T+0"
    "Gg%paml!Kjb?OVO*%Xgo9{O<9iPaDvyysS;j!u-6PXl7P4nv<Jd(6U{puD$x5aLPHO$6kER_19f}<)vdrjy!Adpo)@Q7p^U%"
    "M}d(HAn)ciiivh1{R=Xs5Vma0L^o%N`ojnJ@BVw|_RX8NY}~YUd)3Z=kJQD5L?2H7cgNzXZ$3DFaEU|7mmCcSqN8WjBbwYb!"
    "Z5t`15Fh_+fq)&0Kbp_UB*&M=6HrZ-F~My>C(V<&zdw`nPX~4eTbQ80MPaJ9}d{H&2=vQ*m3c*xK_F?UFY1*z>4=m47+ers1"
    "j{qAKLTFgFWrfd9)WGsx69ELnkjfWFuNdcJGIBHC(`OFM^|SNEhd(cEFwXm!!0DLae?nCK2lvOgNDp-38oNr_gqzCjGJ3M2F"
    "6WrxnM>Y3xYp?82P8>m7)?y84)|yA(ynYGa6e&Q&b{jtZ$CRV>%)wCg9&*;(iOPk;=`Rn;7!pj#naj&fx<RU4EmHDv6sS~=^"
    ">w;s9mx=YSHv9epYE)~6d4><3lYwvw)#^S0Yhz-8p!0JbHfF2#r3>}9^QTL&@K0kHg*2B`m#JKu@c5R#Y#gv!sxMA!m9SYLH"
    "uM6dOJLl#XzpvtUQCIZ=`{2>yA(z$uS#5gsJL94o?|p8{)bIXSuyDz`s!dh9wr{E0vSH(@d4K#lbIQA~Pq_1%i_SZ-yf`n@1"
    "5Yq_wF9LTAs1DRyg?6q|Br>TuOoQ$nAOKLo3c=5UQTXdL2hotd_B!KM}_%cO|CqTAa(LwS`WSVHGlA}&)yXtrQI=o@}CJ%rP"
    "n5bY1xpK9v#bt2%)ZykmQqBA?>I*sq61`|H0x0R!}$~>@ffUkiGz&0V=Wq!T>%=B928Oq9GEQU1TT(gtE7KMyKvg33D{&sNq"
    ")d)<7r<->3M3{FD2RB>W!>_22qj+++ujpYQaSo4@&9sy|ly0Dh$O=l;+CYt(1*kL<s$Uhg0Dy;Of;`+)fc{&)TZ)_?v-uz&a"
    "O`F_A3v!0sYxSs?6)&Jvu*8Bp0F8<H|hx7mB1JDEhpQs06m-9cxuh_4T9vl8=@#D?^Mq10{ITfB{dJ*6s0Kdw=o^ROi|GU1V"
    "9^rk1{#W?VQ=aJhh4$0f6ZtRozxZCo|Gn{!@_%4I<bTya<9~VlxB6@UTmI+zPt8wypQ3-M|G)lw;1l^r^so3|+<(yi)_l@?6"
    "8*IHB>heQdHM3oMM#FeCJW;@a+3CPDo2Itnsac#dPRZqq1<16{$(Mg9k|C$dYY-uUx_t6pt`WsPZb6U0zZsHVpKwo+iH3$0r"
    "e^ETirNAY^Wr8fm(XZUf4#hyQXpuvmcnY9$8b;Ja2}JW&B@JbfDT~CUl!`{QZVe{Yg1H6md#bULp+_-hQi^4{eH^P|OD3(f3"
    "gxJAo|jkCxcprh<2&Bgp8X%8O;Pn1k5luwoGHQyi;S|9bqKxgYPWN=Kobm8PwMDBVfG=aF7@4YbV&!=Kua0<`}W*M*Fe>u|G"
    "TdoeXV@A$%d@b0__2N1ZYA(JWrQBvwVSssj-eQ^OG{KB*Ot`F^{mCjbtL=95J6R;UZ#M-o@I#t@UYL;~Mpw*M+i3h?m?X)Ks"
    "Q*+tHYQ%h7YrJPKv=|B^e@N7)R|c!OOy~ZQRL-G5e!$<*)63I7YGcD2Uimw}r$JEF1s2z6q;8a+Hm=`9M`#L#!%fr;;2Ix^C"
    "f|31rW@U)Q3d+voH9|IfQx4<f%b`?N=KSUXX&+x>iD}Bto+Q{X9w~8k#k@E9%*BsPN#EQxL?3xU*mtW$wq=oO=ri9<x4+<%#"
    "}@zduEPqQwA|h0@r@sF{KMW-XAq5rl<vx<au*x@*vC8h$W(13-xIkw}d-?BU|UMxCz+Csv2r5?!wi-{AmZw^b37~B|0=h-5J"
    "R0k-nAe7_-6VXT#%tgn`~DNCZdT5~BTeva!@e7@L>V^Tbw-auQ?6<XNOEe_k76my&zE72L{3Tvpgta`OVELyq<;%E9YAk6gy"
    "06iY0>95y<M>We?l3xNV6adK~crvs3nEytLtq@_^|6bawg^Bn|_bDLNXeQ+{==DhZsz~oE%k2)mR{mPl|VS~tRKcM>lsk%k0"
    "USWPw#GslrPp^p;Tk^t@uHT{<riB#~D|t50Jvj4(P#;m9j)7?J3cS({NSU+k;!yJOQx_ON6!&V1&Jt8bgX*RyXKE@f6$cDfx"
    "+0{HG=6M?Gw!v((nv>MvSuKU4!%t(OXTr;v@i{Vb#1*>^rk1MML78zz~5;r`@RJWW!YBsrp}%}*V|NYEAY3Q?zi_N#C4em8*"
    "S^Z>*X_l*AcwDgTA~+0)d!QZ4Fq9vCU{sO1-oqPfL(tFsb8Yr|bh+%atNw8!T-?l;fjy;<@k!8R_X1N0eA(iL#P!T{EZ`w7t"
    "NW;ewtP`ku@}IFxG8(9dLIwu&^_y#pg1zVS;+>}n@#_mF<<s(QklG)idZ#h^85BK22*HySWJj}20v(zsghk0Rkn+}wlGe^Ck"
    "z5dnErh)6*}@1lwyjs9(JXe~`)$ar3a!T0}$Hd^UI!Oz2Y>02+f=WCj;7KQj)p_OWMWHbJhHBRwv5sMrNt>n_PufNlY$C0ze"
    "X0QS4<A;*z+|VhkpV7zv;75&MA#B@)=3@B_y*Q4<i##U2CIEDBrFe<42bnVyWzlqHF`|K1lEX=gb|3b;ru>N1?v2x@ja%Iq4"
    "U7yRJM3@R>HU0PP~yu`Z@VlXNqk{;EcQ>CX+DIHjWl5?J}eZYZ6PnA=aR@Kmaq5ZD%^fBDiWgp8*<ILik!*{Y?xQ|qb&6S?P"
    "@VEyZKvV6w?^z#wVN!Y)XxMi{?S!BL!Cm#HfWHM@2}3zySXFuSftJ63Sbiop(EyLIe4GX&djjJo&Xt6R6<UV!8}Bp8d&D0ia"
    "h59PDY23WIre{QrVU!|Wn?n$8QaVA@?*Zeq0PT|ngMPHg06earW6MR<ZPh_pw~-%dIv6>p2*3Iqo!da&bGh~B-7s8n~TH3G!"
    "alJUG+jttOrZr1T6@!NVjr~S%}<kxazDp8$&r5`SaynfbVwuOVC=Gq~XZ(S%qhUzw2Cbc7cdDxRMz4(lDU0Cet*mI>ag<d~;"
    "#OcSX(-L)A40pQ%AXy&w*foKM;d>-P-_Q`hrlw)!2N7fsb8a5#Vu7I7z<=%TK&NsTaXgL$Cx|DZ1R9X>|0%{u<_@K$g~_BKE"
    "|y{jUaG@u)-wjd_+7B2Gc<83;pvMWdEdWrCFYO+igK)>?9yc{gOtc!MJM`O?5Opv1&yWJ$b)DHy}Vc*r+0nG*4vcPk_oLr%u"
    "NlYepLv?h25tlz9%5=HM$lbkM>9xAxZ|_)74snjeI&h7ktV8iynO`nnhnNp$`#ghd<*2c&kO{4`;GsAX8K#y0sxN1(cdVAf<"
    "wRCXglog*f{A4Etd!$s?BF;yNE3SXy{A95A?Zs}`eU;D^p0Ts~rKI0yRfeCY5X6Lu)uJImxyJ33A+h(64;c7Ff>UmD<WL@uz"
    "*yS-7&Qk+%3V41A6vc~tiRh~-yNQUm^mS*5?MkdRxAV>6f3d)Rgc+=d>p0S{3Y|WOGiVl=BpmO+5%d8NCNuC*y9#8-wz`PO0"
    "B)#7cN*JPYj>S?ibzQZmPAZn#Nh-Ax@Fz8jpmEy#`Y~b!)CPoblls8_!E#1bPHl<p`scoqANx=m>g7M-<2y0ZgH9sa!tfXI?"
    "eI!2nfG|TxG=!u0tO?ezpg_s+L~)xUTam;3s#}J6m9)p;DdH`syI%A&Kqc$03$Pw4Fq_ccy~7!6Vk~8aC8wz!islpx4suJx6"
    "(XoS(Ioj*E7L`7jg+-?J*g+c48e<e}fz0wZ(y=y(Ay<%Vu>x3)^ch7IrtnKm1(P$&*>5C;U{_Nxl7rX)5`rwU=rO5dZ*+i-="
    "r0*AEB=$ZRj<O>|?YJIw{qAC5k|;u2;~(D>)bT@k94p>x8!BOo%m2N3i^CW5Lb`HoGMnU=(LJp1L!428@=3(CirieAQr@v^I"
    "`MAyTN91I&nfGzK@CV~2|-BUF+Q3psc%`Z`Ldix~$L&5bTAJG&1Qt~OSxd?L_K>cdSH)+Q{D9o<@7kDp!yn&->vHck0AL+K7"
    "t(OYW=Xz@4BoFthoO1)RrHrBx8i6+-$Vw-RQY|jDus7Oeq~agz2{5&bxQG5m=Tg+(M`k7$sHI@Nu@meaJQJs11jb-w=w*DFx"
    "eKaxp2>K&$u4s`oXz4h6hwv3{Eyk!=(hp-AX(1jIQERh#u6Vsx=|2`$_q<Ur4KM;j9NZd(G^7D@Zm1fI;qIVOj?T+Ot*QS7P"
    "(OjOB>w`^zuPSV4(0i%+1O7TD-r`i>>kna#<>(IEFNPqFy&N6bEOgq&}TVIWNwe(hJ{S%gZ@!jJGQ65Cp7k`&vgk#T)Qb(B?"
    "RD?YHt%HgQV{OG}jlI?giUdJU^b_-pnA88_)k-;38mQt2kN9YXZAt=w<s?`|C`CcY3}4`$uFdpxTu=pV^ZJ;z(bBOCQlgF!t"
    "=ejkko)HC^V?0g)fa(I}D4@=TPPyX6llC-}40ryKW^%b3b#`lUu>x<*&M2~&1vWrGUc`c3|VJrOuI{keiI^Rh6gul&`OTc<1"
    "!vQP$e57LkgV`y2fwQj3MRIW-iucql07jg;m_!?Ss1_^Voh-)}fFM;8{n_k!%GSE?o6b8!>r5MoOU%Y;J$Op9ym7YyO3(2~m"
    "nSeEf>7r_WDaPzvjgV$k5hT>w$Cl(8wym^ym9X}2&vVDWz*VnU3G(8Stz?=m%42VrSCmgw*bWpq+kn?Q%_dPN)1NN)uYvT_`"
    "NpZGddFp3~<|;FyTg8E>(pw_eyHTBugFrG{6elm^Jf*Ghp><#+wMgUx&%~j`=ou5P0i#o?cdv1SQpFpK34OnUPdQlwWE>G<T"
    "1vpVgiP8OEnR$z1`G>S|ph<A8nwN&FHHMR179YPZ`EKK&VR8!>I|A~{?L>y++wbH6bdSW<b5C`Yr;`rBrEWS&h?_|Wa__XDr"
    ">3KNP13&?zRic~G+WOh3|>dIRNC(15u;=i1d*XFH={9SjCueQDEGGc@MMN$<=NpwM1(+7n?8EAAt+MtmlCWnBd)+k@9+C1^O"
    "CXkq@O(_=GGF*dL>|*;cBO+sk(3LoU>Lj|&SiOTih17||dZ#)vOEKSA(Ry66iAsavr(>#mviY_`gbx<{MGqVx1ZX{e5aeF<+"
    "dEf|n7N|$F%Bz?m~M;HbGx)Rs#ue0YLAo4x`Qx3Yyhuw=aA;S!Dy!ObEjkgSU3X>tIg*LU;8vtv4H!5%l4zUtpd}Ci}C5V5%"
    "b<?QqUJs)>>4r3u-Q^9a|RE_gUsR7({l0h{9NFiHQ4y_HV|64V!8&0@OuP6XQ5(Q~|ar3%`ic$1IZWo&>kFcSP|<b(F9O@3N"
    "R{4ZWasZ=XRhQVnxL(4|z(SeJWH_(nb>7GL7G*?A8FEiZ2E%$P|H{E8ma1C?UT1v{saXY}EdGUd1F1pdcjWdb{wa;d$)95)s"
    "EuX#pme;Mv`Ho@8AHwj^g(UTXZKp`%Cs8%i)NmzU%>0fYA2oX(fbavBIC9~Jy>F;inyR>jD1o!NI@$=!<zfbiH+l*COV86v1"
    "|3js_il-waA4{*)f@TT5omq<Z0>OuNe(W0s4=<Qj<%dmOv%*AmLWn3IQyII7I{-K{pcqq_jHgPTf0<s$p5|7^LY@r0fkAJFL"
    "yo)qqkxEwpg3}ALA6D}&AgIcMyLSr?(I+dY`Ded=(5<mus2~<n^)M^)dy~^6t-(V>3J&*wiEet3&RRWD9rOZy(~kvqx-lTmS"
    "JUP{$={WjpyJ|ixk86@2(opXB#tCOB!nigT7RqBqQLs0j5|{h7qXDGA^Z>jLek>m}2FeP$Zn>yMMX6wW^j8Pm23J<LRn5g=P"
    "CC3lMhRau<$s#gMWH(c^$%H+QrV9S?=Msmzt4f}-~&P~NH43euTtjkVxPdMNaj!>!}9g@WCnxikmb=%^PwGCtp42wTE3@DC8"
    "141!%o4!~$<oxpH@AZj1&>V6VUP&E4lhKSF@t)Kt_ut3S{y@=jmmCA4kO!hSZlfU?A)CUGDC;!NF6J9uf{etMCfwjY>zpiJ7"
    "<c9Ra%M&b>N}BRBl~kAA`?fEqi$iSMWa_k;QD)zOsZU8|IX~$OZt2kCJkTO}l{e_hf$ZVw$W#^se|qObPWcVfJ%BKUF$vA4+"
    "84>}LH<X?5K?GDOYC4MCaq7w!HyLu^E1WfasxU+2_}KGLT7&}!Io;icEIsy#0P8U#h2h1m2K1LN3eczEOix=$9af&NPDbZOT"
    "jXfyeEzd!#OTk#z`1xhloUU!I(11#%G4bz2Myqy&|+7ClPcpj)Z<gYsER}FHwtt$&%`|sD4QSj_lhk^|&U175Fe4N4=zhc{U"
    "%wGL95+(;9ft93*J&htZwxZWZP5(VZV2XUSfC_a+L~gOFJsF7xkwy`l);nV>XNdZ!zf#F)A9R$+8Np$(dRWU)N69xN52&ycE"
    "SAg@ib*^z1yYW$HQHCUz;i_XGMngz_~Fg}*|#niDWO^%NhNcn{)B=}Iz2E|{`ba-}#XXJtan`Hc_)^s)I&$BjA2j7qji-^cR"
    "KV!IuIeXAw4>p=$0YEgM)K=puG&9T60I|)&mm0!Tcvhp!);sLr;P`L;qy6^~wx)BEApO|CwdecwvgX-q8j_16$3}&rZ}q!Gi"
    "i4?KxYNM!Jokh_>y|u4R<d$lXe?UHU0NZ+6j~j;m;%*m+6q>C=JFBZdT7R8@`~S?P{)ODBgAP4fiPK+C8+CXu^v%)fA>!3pm"
    "@`V2{))usPfvtE{|Ks{-#dlwIIx#u5{+&jU2um?{G3tB6><JZ3IgYO@w$`yTWjk{YAe4U!gkNlxKH=Dk}!M8BKFj<7S8sJ8E"
    "*X0^X@D=x?`qB*L3-`@E+mwGI_<k?90A05||Bk?#L4+=ztG=c$qT#9n#n-7|-J1wtkVU!neu%%S~Qc>s3H*HEf^dSb7Zp5D5"
    "qOD5CwQ0sG1kAX8Msr+@~_#Jkl`-@`+Q7WbDeu>E3`?2VaoU~qH7&V?(nXIu;tp4qv@K&bm;5YAI+^2Wi|NndrkJ#&9x2EV>"
    "Vf5Gl9V8qO4HM&=LkoYX@vy(jc8|BdA)TLCtdu309_tnNrw!XPkKD|@@r~HsHu`HT-&_q-u7m+#Ag&t@TT2X#Dm=cQaL0~a`"
    "}2lwh9m2gjTXW{g8|asx6jwy_y2xJHabF0l<%n#Q2*o6uXj6zZTUv?Y##}njbc8(qP?sU3*<95v^Skdzm*wj%IeUKX7C<)&#"
    "rej{7=Ozt2_v;&J=TV+Z0xNez4%$RCCr6@K1;YufcpA3d9Lf!lpK7ln`h0c(kjwmCI7}W>JGFwkk#dA?g+e)aNSCOeY9H*WC"
    "JqY<DiBx_>=<pw1{2BEFeNs=1YuN?vDNHpx{!E=SIIiU`Ladi($s6mTwHZ<;GP6{NN`Q*L86MS$?I7(3k{{W2Y=JdpM$wAO&"
    "OmfLIBcIMkOM1Xc@tBpmRWQFxs5*0%kGQi)A8(k*2ASLd}Syc4;Bc$X<aR4-jrqEBV>zO-Ed1N#Sf$XJ%zI7%iKT+?S&$|Ym"
    "Hab^=2X~&Ny+VG}=lvGC`5)I*R$3M*u1gw=y5Aer#%rQoVoKwG_s7<Uf{3FQAT|e5<HA3Ca5GnD>d9?aL<!=4z$y=Q`n!7yX"
    "#?om@J^?yn=IfNgPb;f<v;6SUe8nI7y7rwI5VuNs|kGMT$)L`ZyqJkz+b+^KoKgMRM2#(fOYHCRa5R%W8p&sKVm^rSIyM<t!"
    "Waw)cB`?r^qRdI^}f_sgru=8?Y0*`Jc0vp^)MCiis~ElPTPc&z$O0>&ky3NtG?*20_am*B$oQ(CpSTc|R?b##s~IM;YRQSRC"
    "~DwiaIapV9NiDw4bJE<Jlj6GxUGYp3-(|5xz9bz01Uz}$1&{SlqwRR&>fkiJG2pmlYjoEj<Fw4-BXwwr>-fsYy1U8Mwp)_3t"
    "P{-*K;#B8J>nh#=!^qY`33cPX${1oq$QI}p6ZEhH|&FcLFxgqG}CG+lXCh?*7BPK6$x+S(U89%zxExPL<sJv+~b!s9!C=jOe"
    "h=aoZm!{<tEOeI~mZcp^(DOB~_jAoQW1XFXA+_Gb^eU`M!<{5dKC2|1RMSf>ex6~fW;9<6rgg&&e$%%_!|VU2ssq6!8s>LCq"
    "p;K8cKY$I?JMR}b$$&9ehOHOz_PP}hxGn?3AE<fz1VRL!ZS8UG;90LS&a4f*+M~v|Clqc^wu}H<!g>KcY^&AWkoRp0CBQL6Q"
    "x`J?I$OSFpiZ{H<u7<5)*b)MHZ9OMi<c~K843RJhamFt#|$FyZ@LWUa^70xIMcI2L0f5QL`KjCFUO<cJQ7GxI7+k5X5PghBx"
    "718F4hn{gc5c8XdQJOtCf)?b}JCo`7kBFDyb#=g6b9a%9uG-xb_=mhdCx_cA+Mv%m3x@$U@o;Vi^84D{}!?%mVqLsp;&j1AM"
    "~WH$gXBzq(A>nWX<;On}EK#719kA!EG)hxcw8Uc8gdQ9444`!4AXkpmMyyjE|*Dh_H{pTLQ>@i5S6?a-RFYmw8T4<^y14d@J"
    ")xrqT>aw8OfL!Dg27NS=i!|#vRh$EbA!+6?l^M6s)$Y_`a>f^Zx{7%}XZ`IG3KaL5E<w8|k$Kc`kE%hP)_`VSY%nN>yq+i+I"
    "X;k~(j(v=!SX5I-upjm?WZn)%d!It`utp69yth~!4i}=&61`y=|onl;(8lB-x?25tBV_l>2*9A@3L0yR0w>WuCEC(dzhLBHI"
    ";+6yw+aLL>Hrfu&n-}>~2N9LK^x2f6qCKURn_N)`_(eG}*xY>~-u`Riy_d@ZHA{Mfq^=c68WsKp^Yte7DWDp1;|yg4=?&^WE"
    "+^=L##BZ`f$)yqV0Vb7O=n-><Wb{0Wz40}X9Jz-_1<Vl~gin;rrowMPw~LIGpOpP{c~IHPxT^Md9WxiEGPCGq+4Kf|Hg=^a9"
    "V6HMK4bsRj)%UFkt5L+(&*g+$@O|uOtFw&5c>HaMbL`pIrM?VS&B1*!iVc#}9TNQQA|N7mGp5mniNiwFEsMw85>XuBtU`}#K"
    "&E;$P-NHyM-^2o?j*YfC+L82$?w(mpM6L@$2XQKMV&K7ccwX)4tab?9oIg|hvB&F)$ATiA;0LBF2bQqBC151j<qC<;`%(d#%"
    "<Ny~Q4-&nygD6bf3+EQ5{}@0&w{Pjzj?NNM}~_-fiE3I<V33yJk7gj4+n@7M9myidL|TAW49mCe7A3zScHMPW-Gbk1XNLb27"
    "kg@<!+8{sbaRPY;b*Sdx-SJd``zzGx+u&iB?z8g^ed?p&(PtS<Y9&c6fsJCx#Cp6h^IG``)}u%zCbPaH~&it$Ouxq*l;dUJd"
    "#?tqurd*^j_k>FI{3T~qe{WJJ&<eN~Q&fJ~Swhf*a3FEOWUn4zxFyclaX<gfs-+YA7FqGK8SW20^B(Xf^fNrFgu>7g7@Fw0z"
    "R*4Yn(ugU#=Ky=t3C|mQhygEL}f;B$}Y(Yg#%$;^b&jUo@m050F5y(>l^f&bEv+i3O#HYxUakkYZL*-5O=tS$C@>M9-sUI9D"
    "!8J2z{<l(XDlJ0h4M%no>7S_Wc#GbaA*t$Yc@`vM)jd|gLHu_+1p<)dQ$M@U#Bp4ISUntOV=`ZS*w8WU*Oyu`L3R<3$n=xAi"
    "LTnxrl}q#z>Jx_J)%A{wz2XONU6Go|9!sh!$289?IGr`1Z3j-e+qwm*#>=QMH)i!62U_4?L!c=zSxwDB(l^-c;7zk+8$WCJv"
    "BM=fyIy5O&sN%7WCZuC29uI5e1N<NoL(<XVV?pB*cWvHXeAAvfehGa3{lUHZQ^8qiMHtS+iSrPC?U^-}i^6cj>~8f!NVHKd`"
    ";aM@*W~vuw-ABiS~j+>+3=fU9L_Dv~F>oaR7NCIxynl_ni~Wi)sh%61PV&;YwOsb>F}tgNUWV_3@VjBDsS0$+x2<&9;}h3!Z"
    "yK~Ds~ynb?e1Alw3@QO?{j*>Fs4`C={EyeIXV!}`n#a@SY7}H#!CpmkP>F&b<7+wzn6hi1{GgmRvb!dwSI4{Q6tQuH3{jilP"
    "Pu<TpWrlo(1wra*i|$AUXrESudk5;U@9>Z(I%p}ii$p^y<BHhL_{e}2xaW#Hy+-tw782fDms+@Hm_v{C+10f=S|9v=3J_ru;"
    "|mE9++_4e6cL647pDgNu`n3Zucg*q7IZKy0L<vWxkm0;_T6v0^A$6vh``l~^s(*4alBh-V(!+av8ft#;&}{Vn+kln`%m3QF@"
    "@L<@mhaWZ(k2{@t1H{eu6!+Yn~q(2~7fj%{TrE&)5D|1OsPJ>AL^3hkuzIoy{Kr<Kczwf^DI_Me8@PlxD~3R?%S%E1m=5JVb"
    "nf)mYph^RKSB7cH)u_Wd(c%R0pk#a^Jqv)b=8#h?<dEbRhSRAlWwtL-pY<9;t5N(<r{3}qQEP;+e3J*8bN2qhxz*4f_O(E7?"
    "YqdVz`D-CAd{jm2P-XSlhO0}pYqt>LnGr6T@9?!Z`mawH||6IOr@6y&)Ez@Bf-J)<$nSBCclo3u3fcJf`+l!j>eUFPl7}c2{"
    "Rnw~+{?xK>1CxsYZ^W^}?NBUwTXMkA^Dv7Er4m(@_wg5E^s_jFiOqXf)bZi<2Kr|2|2nOUI=wkYrM~3Q4ApUE));q$a~_-Ui"
    "wxs#0jGHJJE8!4IQESh4E)CEyv2Ep6QOB<&lp|yY!oyN3SPg|L_WxF``Ko!lm!~DNPB3pf`tPk)UK-GKog7XQ8#8sZ(63%z#"
    "m}$ID3;?N2wpNhGo!dqG@l{ha&br7<Z<AHYfUCFHzqkz!P7@vqI5LZ2SFvqi+$8NK7TQ?<+3lipT!?4y8!`TC@j5=9HT~w4l"
    "d-vi>sUT|11As@3iUw6C-`@0*D@A#nYWL;~`a6<~Z9u*YvidznaY-2WGBmbnnN9T9PMx}isX?xW}4DYQ`wGbk~eSul+xIzn1"
    "E2oTe8hn?dB$Z7uH#bSp4nSD<@_3&`R6#`(%Pmpc-P~?YmX*_&YN$4D=VKu!w=*tHy%x)Ci4MN7E$t!3Zx^dr*gh;`br@O!k"
    "X^n%I#4i@$g-|vqCE{(7qyCatLhx~nW2gLSAGLB)2g9YlS8`Y8mEUO~;Nj*IUZsX}2z#!Ct@vyclW}Q_O@us_Y3>m|h6iAt2"
    "HyBaJTmXGlCXzYK)U*BatQ+n6E+O0rVKff2(=_25RWcRuNMy^qzEBFe~2}Fb?!?83bJuf!MaXB2`)JIio)}B4=m7c%O0K-1C"
    "2ahWS0nyj(%-!>>QE)n;G=F&e?{v_M)E5cKOeta6SL~V_V8M%EgytcO4O(b~*w_)70a@IL2Jrx{X!_=ozn8*;vsZS%V&5#;!"
    "|E%5#FWwSNbqW@2w0Il9ft=<ZTjC@9x)mS<p;UUfLbdidkFF!nK_*$rd%8f7d}J218j4rfnXg!VT`6Yc4QcS3crC8gKTGGF("
    "|ec|8e%pNn-d%wm=(6c{us9Xf8`h|^-cZIiUQoDi-py2KeZKP^2k|8uCup;`9&sqY?Gbd|0uXFhpIzAVd>6i1UUk9Sy%t+R="
    ">WlD#-b5!o*Q*$NP_whb<8~n~1OGdBQSz1A4qvR|ProvZN`#zL?0@zp1>8Pis9Y5p=)AaURR^5y^?zcH_d_=io+e#R003qDC"
    "k(s^Edp{dP4v|`b10>_HIuJeWjq)W3y_CXB3jmMYjUJ5X54}|P0Gj?1fHvRo4AKz;=P4^?TEng5mMpAoq9PsA^7u@=o1=N-{"
    "w)ea4=jb@F^bqH588j*t<N$qr0wXbsFXBFGhL#F>fQ&2s1z03s}Yfu8<VKJRJSziSMo`Qd5VMg0H!v)FI!{fn4znkMSlB|L9"
    ";t;J&I8m8hN?ftk2RZbJVb+kh>px=>VO<Fu=%YX`tN&|ezdXaS!8u~x!LRz;d&klk(4_kMqT2xqUIct1QT;%AMng(w*2Y<1P"
    "&?KBybPbIie!K0Xd<t}a&VYG`G+9fb1*3U}w7qn&bRO$%KX7#;6y11tIOVs%VKjBqb<d|SKmy+Iukk<%3eXAK+>ea#4X>Juy"
    "gqZR&qU|?b+2u(d-r9RSH}A$$!@o1UWw4wAEvbiI@>m2CZ3y~jP-plx)7Y{-H9Bg(E4Eg;&Ee7Uor<ZpC;5W9R87*#G5Nn`L"
    ")uNnJZFE?pZ{NtIDhxoNYb8S@hr^h;^dDPH=}Ik5yNrb^yp67J#G@U_2J1RgvZO+g26%L#NZRoi6AV1`8X~uss`y{SGTA@lT"
    "SYPZCG(g3krR|zjge8)>B<&>Wh=E<R3KH3|tgOn=B_3zMCl>z@K0u_X>OkcmK(ah)16lUqV`)Zi|;A8jxUrG}qA1X-Bq)HK}"
    "h1VjFP?;a@ATQz03AA7MMrwDny2gj!c!4x2H!;MP<I(IpTjJ1HDQ5{O*nKO{Dy0OSw`il`r5f#LL3^N(vQ_850#4vbsawEU<"
    "7RuvScXTNj$h)a1~?q6_6fpy|q>1eJX!A$r`q-Qz?-=)i7;3_ip1Wm>1ZMc4;jA_-~`e&9*)YHWj7^IN)7;1neEIF~SmUG-J"
    "%6TvNA0|dLe3T?IS^m5l)vN^cFjg-CYVBssi_>DhnV!&oim>uKo8*;8S}Q~Umx}X&H7>t=b(EKW8^r?{Bo!E^$ui1_=9-yW$"
    "ocNEXKE?xTYSv>N4X#&8qK~79U55S9v+8Kp2O6_gv|GCO7tCS>qs~y+}l$ybyvX^jieDnF!Z;Bog!Y95NgLt6(Iy#DpPkNNy"
    "CP*#P{>Q!VH2uSJH1+oys6AulRmh8AHo?tofAp4h_9dVTofJOBln-A1$MxE_~0VhNbdHy9(aL<v_bVA63r<Js;h|d_x+YI3n"
    "3GwA2i1Z-kV&H@E7n|Nlno|D!$s{TE;W0462XrHQf8iBsF+512ug%9crkZHVuHfSC;<f?1+IFMivB5sxJ=z*&MD296h_k{9C"
    "Nl5Jqh&ndOEu!&-F5UTRSreB*<ctE&^8JN@XGxToXJ+sRcg%*vK>%iFiY?JwM(Ux4<m<y+#G$C08rU1VR)q(BDsuNj6W11$^"
    "^=tlUH~qurQRCR|s$CL(-%Ne?Py&PTxTXE~-TWHP<qT=vB<c~_*}*S+hP`VGo5g<*u#bs2X-o18E15{lx6(Wqi`rb{_KMXi`"
    "j-G8-QGrBxfeC#*Yue7w$f+&!Y3>{0-G-fe#Y24cD+`zIe;2%&19JSd;!u!Y(&_amFx2tiJ05bM|A`DZnRyTrxY?T5}X@(y$"
    "S!%9$9d?)K{p@nGOxej|stRF<Y2!b`^d9k0@WF;uJ1I@S;(nZlbus&C5Z(0M$eNP9>q@Nq=1zR*hrvk>%d_Y2jhD*e?^A(Ny"
    "O?eH2N1{<Mwtt@QjiSOxEh;$Rv_FaxubbTo@7i5ZmQMtTr;-W<DATne=>iuI?*ueMLw?=6hMRK!=<uwP%)K=>%)53Eo>-DIx"
    "Ty(Fst5+r<VC^x#?J^@6uK_}WZk$(-EzVB#5)CQ(rSkR0z*;<GZJ0kgYeiTwrDcI2IlArnY$utFnmsvt9qM}|>NzfpjwnJhl"
    "Z2Dl+33o);aWc9Q8!XKV{3LH4=w@H^vltx0TXh6+x&@E=gI{laYLY$rU=e83WKHH_#eU@7&+<bU-==z=kg<gJ%H-FN-10|L_"
    "@SWAcy4`(qa6bX;3C-^IMd*qMm3e&9ZIth>?T`nAQFT?ofQm^Olxi&L;h~K;Jcz!P2Cp3YtYKND&5a@fK`LJ#Ci_4GO<~@rO"
    "WNZwwAgh;k4_KvKyE#Oi>*7z7BCCdon6hy#)j5=p&h(g1WeG4x^c0#-l1JM^-Vq;J$|w|6H?`r8hsZk2Q7A|9uOl%&tx{F@?"
    "G``Y`GFPu@<))8NMpnvbS-z+~e`k1c&s;-Pn1Xtggyojy>9W4d-43;7H`jFTj3h3++;QsJJF*)i!yzV4wCb(I8nwO8J|Y2>i"
    "XCN@72sRBlrVq^?wg<rb<+xe5ZdK_tpe1r!VBda4MMMa9H&FD;b7OznKYy|m9s`b$RH+tH?yX#&5%`jtpR;eDoKa58=yVi)E"
    "Uw`Os0e0O<_c%-J&bMI;E(V{aOS+cCLH&K3^Sw;wpgd;a#pg4hM%_+UOkhe{XSmAaApyDRvcdk7Jud>cH<kiC{%tBzzoeuN$"
    "doK3dD}bts%L@hgt~|T^DF=r(IwLCpw{qr`b=PRUm^6aarBeg15T+X_w}~;ST<q#w4Ajo7%x)docic75XM5D{#za@sdR)SiB"
    "VQJ&be=41A)u~e=)Zp(0q(<AT*QwJEB=?JBkOuTWuCMdS5+20e__X(2L}aD%J=-@S8-Kk%eDgL?TjBKEPAHEQNHXnhfIy(Js"
    "gz40&m1COELjc+N=gk$D>)pcgd!a`3<1%m&;k(Y`)=gq=%@YcrYND2m&K;@nHt44n8W#EP@DehQ{VkTqj2a_h_BRvWvpr+H3"
    "Vwre1-aXPU)-G&(bo?G~XsLS}otx~fEy?*X<DiT9=q5`gfL10iL%t7!r=v||jR9x|txqTC}Qg&XO<FsF8%~zhkClWusV)E@P"
    "fkml0mp1|ix?cjT_>pWR49k)R5HZ%jGwd^}F@6+eKgnOmN+0Pm>OBSSjut1anOyc~(^i?!DN0vjEioevE#j()2l58xrOS`UZ"
    "-iU5i0-34nY3N4H?sVNj&+WBEY?0rXL;#mCTNQXDXCd(-7Gj-O>=|n%0LZcsltN~T~8p|$6eUsZjQeAg(pF$qpt{ha{IHCfh"
    "FuYlwyP$AAzl$Kf+G1Ie-3Sx{FCVEyPT0$tmMNp50s%>{dqot#j?p^7RZ1U!A>ViG>tuUgk`)#HEMG#saHPrswNylDKKm^9E"
    "E(2Vu#drMxXCDj-S2aaeh@bql6skv336F5pRXxzGmX2OhLV=+xZqDV?+5|6#?a6x24AnH;pzX7ZY#VLAwTM~|E#_bKK>G>kY"
    "F?XM{xB+gL8%>!uW{Td;gdfgY7I<2{t5!Y&-%Ow-H<uU6Th?*3hh#@cJUjjtygxDaWexRa5IiNs0UdMlc57QtV)<&we2kMH}"
    "9q;SGv5P-?N4Vv}Kh934Z+#GMto!tGDV2=Y8?KrHY5BP12awP7GEZXb*BK%Zvq%HFzqkV>dxuKeL7ypJ#kkKpUwv!;;iy^(8"
    "B+SPi76?#*Fs>Y5%666kHR^)&91vY)6aj{en0MEugIdN$ojyfpQ&?74ulH=o?cY`L~~S^M~~z2D%JF9nH1PIxl;OMQMF?aaR"
    "tQtaS%*~3J6WA(I8GT=l(b%-lwu19y4rC;zWGqJtx;P%EaoebVMpLbLAYh;mo`1O!#+5L5~1E=E`|2Io_f`S?)1-A{lDiX(h"
    "nGWf&TStFw;YfO$yMG$>Xd8wztx-zyp;{1SR3S%3LHn_ucXdfmkT6*YE-lg?BetJfdJo>dN7P}-|40vcbOF>t+aqQfykrol`"
    "}uAJm@6-}wPI+%SgiF>Wx0JVTG*@hw`@%2g)ja?fsL>Wl1jMI(?8BA7vxu5aGAb1le95C=|%u<Z5t`P_eh4|JRz>Yyf{_F7X"
    "L!OO0ux`jQHh2^{$cGd9eK_>cAYuC_nyM{{B(Y=Benr(_O+PL4{3R;>asaem#2mC+FjwvwXfHGNJ6%>Uw&K*8)yLcr5zod37"
    "Ur3Ej5-OZe60?+{JxCOn;-%5&rLzH9g%YW^1$PlEqdZ#{|qVOBNL$vNREBI{hOlQ7qigSu7iF4u-iIl-d-(%`~-FJ25{+>O<"
    "T>??(mYMS&&ROY4|VY_Pqs2mmE^2IywkyF;$paI1ZJf1~nBpFZ&MujziNMAn5!l|M!OXMM@OhB+EG*^E|CzE`i8LrAUFExE;"
    ";1yXKgTjXHM|>!fYPS_>0;DwS7+Gj#?CgcM6#YeY+_gx`7^%xSrJ9w4*X2|RQnv5H~e%&8qVJ)EV7ZCJc#2_>L;z(&*5lV*x"
    "FsIgcG8AVL!jfN7Rmha(c2ieed^}(cCDJ;3pCjXX#1J>&LU@`v>S_mx)<hlKoM()C4dsqIdUYW-Bc4Q9+89lmxr~g~F?zm;F"
    "3Zg!QcX$IVF6`pYhM!{B!eSg_fIof+B$d3W8bYF7yl+$8r$sZqP)xl-SGDLUW?U4#eK(N4PIvmpYUjmKfHj-&${q%6H_wZoS"
    "nkp<{vgBk@%N732I+6RU{mrjMwF!77AFb5N|wfCz;n$j!NzLLxa>vC(+jc4+pSm-^rI~gcwuKK9pH83SUq498XGp(mer1|fJ"
    "R$z&gcm=tyvH7r{e~r1;U(4XyhEWEA>1g9$y+V(fC;Zdx%PDkt~w|ro*GLif|c2Z{9nxa(B2mil)Iw?OO;0FA%+wL^kcs4`k"
    "yV#s2W|^y!tFxUV61*j+3x{I+5YvBVy;Uw?jdmI-mGx+d(u;B{fS%EHoS{CDW(f*}6fuhul(%Hf1jj8ui9-J~ub9H0gKfl?3"
    "T7XY`>ta(NB2%f+LH0N9i`b=N6ACF<$+wbH16MhLnVW75-jf|1}i%NPr-Mh&Fu}co0KU@9&>md-@wK)sEq!d;TYmDofH7*q-"
    "$V#MlhU(~^vZbwDIwNkzKlLmhq<51&(q+B(Q8GvQM;RGrA(ZJShoI0W;LeyNd4=FGS<j9Fh9Td>$qL3k71d?W%*oE6M$-GD$"
    "308=4lIstrdfi{7M0^sT9E-!n0&*H0|uknkX%O*cph(_&vt+Z!a3U6lsjXTt#0eqtJkuSos;0HD}OQvM{O8}h3*o@ljUAq2P"
    "q$2^Tycnc-;+Z_zS-Q1&Lg)${{RZ$E>mcfDhKeTFx`K!fzzA!fOlDTPN&i|6xC;eZ{8w4!VMffoK?!`@pk1-TqXnF}wMhAcA"
    "!gh?D(OUEw~!4kg2}vWt#yJQUEeDsCf`SyAv8qFC*xzUq?XzgzKH+fWnadk5w0j^t$Kz9tTbmR6#X!I|RrXv=Q#lT6i8OB>S"
    "&Ve?`2oc^&pJ`)0rmm5uho1*H@1cw#46IHv<wU<=fkf#lcC8DiR2SNp$z%ngJoXV3A0aqOCzqThAr@y9rjH^RyG<$91*Zdt^"
    "nvS()m39nZKa(b^BwL)PXwr}j{K!|9p;o$^DFr!TCi|O;Nz!V`P$SXcIT*vx^-aiuulfYXRxY22k@OLc1hOkHdioyP=Z7doI"
    "2R3<zW-P~48ud^*IpzY;A(8q2t_wr0Qf3q^Yz16j$a8AwaDNR*r8GOHq1u<j4vR*y>Nj*6Q}|_+EOBfSdztx+#IENGT7mlh<"
    "Ek9fG;l!U-`)p6{h~mA2#LW{KKGBcl-RO8kSGF*q9;B&AXo$SO{r$-*C>D<Y$NL@oO=dD1&gUQr2)bqXF5qzI0R&9LPm%)wO"
    "qw8`VfTT7Uom00000f3s?U1CI>BefiJ!`^ne+a9{QJldu2q7W;p+EVm{9{sP}`_Jx+@zx||lS4;!o0000000000"
)
