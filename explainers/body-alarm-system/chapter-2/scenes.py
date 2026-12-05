"""Chapter 2 of The Body's Alarm System.

Chapter 1 colours: WHITE brain and cues, ORANGE fast signals and pulse,
BLUE calming branch and breathing, GOLD cortisol, GREY anatomy and reference lines.
The study panels plot discrete measurements on a shared recovery scale.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from bp_parts import *
from bp_style import EndCard


# Use the actual Chapter 1 artwork, including its anatomical landmarks and palette.
chapter_one_path = Path(__file__).resolve().parent.parent / "scenes.py"
chapter_one_spec = spec_from_file_location("body_alarm_chapter_one", chapter_one_path)
chapter_one = module_from_spec(chapter_one_spec)
chapter_one_spec.loader.exec_module(chapter_one)

ANATOMY = chapter_one.ANATOMY
VESSEL = chapter_one.VESSEL
BOARD = chapter_one.BOARD
point = chapter_one.point

BODY_SHIFT = LEFT * 1.94
BOARD_LEFT = -2.10
BOARD_RIGHT = 6.58
BOARD_X = (BOARD_LEFT + BOARD_RIGHT) / 2
BODY_CORTISOL = (0.16, 0.55, 0.92)
QUESTION = "Did everyone’s cortisol rise?"
OPTIONS = ("Yes", "No")

# Rounded published group means in the lesson. Negative x slots name stages
# before the end of the test. Only the 0–60 recovery section encodes minutes.
REST = -23
SPEECH = -10
PULSE = ((REST, 68), (SPEECH, 93), (35, 67))
CORTISOL = ((REST, 1.4), (40, 2.0), (60, 1.5))
PULSE_LABELS = ("baseline: 68", "speaking: 93", "35 min: 67")
CORTISOL_LABELS = ("baseline: 1.4", "40 min: 2.0", "60 min: 1.5")


def body_picture(left=True):
    """Same outline, brain, heart, blood path, and blue branch as Chapter 1."""
    body = chapter_one.body_world(wide=True, alarm=True, blood=True)
    _, calm = chapter_one.nerves()
    calm.set_stroke(width=12)
    gold = chapter_one.messenger_dots(GOLD, BODY_CORTISOL)
    body.add(body.airways, body.heart, calm, gold)
    body.calm, body.gold = calm, gold
    if left:
        body.shift(BODY_SHIFT)
    return body


def tools_on_body(left=True):
    cuff, swab = chapter_one.measurement_icons()
    cuff[0].set_stroke(ORANGE)
    cuff[1].set_stroke(ORANGE)
    swab[0].set_stroke(GOLD, width=4)
    if left:
        VGroup(cuff, swab).shift(BODY_SHIFT)
    return cuff, swab


def body_beats(body, count=3):
    return chapter_one.beat_heart(body.heart, count, expansion=1.20)


def microphone():
    head = RoundedRectangle(width=0.37, height=0.65, corner_radius=0.17,
                            stroke_color=WHITE, stroke_width=3,
                            fill_color=VESSEL, fill_opacity=1).shift(UP * 0.18)
    support = ArcBetweenPoints(point(-0.29, 0.14), point(0.29, 0.14),
                               angle=PI, color=WHITE, stroke_width=3)
    stand = VGroup(Line(point(0, -0.15), point(0, -0.48)),
                   Line(point(-0.24, -0.48), point(0.24, -0.48))).set_stroke(WHITE, width=3)
    return VGroup(head, support, stand).scale(1.32).move_to(point(-4.07, 2.60))


def crossed_needle():
    syringe = VGroup(
        RoundedRectangle(width=0.38, height=1.04, corner_radius=0.06,
                         stroke_color=VESSEL, stroke_width=3, fill_color=BOARD, fill_opacity=1),
        Line(point(0, 0.52), point(0, 0.86)),
        Line(point(-0.20, 0.86), point(0.20, 0.86)),
        Line(point(0, -0.52), point(0, -1.0)),
    ).set_stroke(VESSEL, width=3).rotate(-PI / 3).move_to(point(3.45, -2.13))
    strike = Line(point(3.03, -1.40), point(3.87, -2.86), color=TEXT, stroke_width=5)
    return syringe, strike


def tag():
    return scope_tag(size=28, color=TEXT)


def board(top, bottom, left=BOARD_LEFT, right=BOARD_RIGHT):
    return RoundedRectangle(
        width=right - left, height=top - bottom, corner_radius=0.20,
        stroke_color=VESSEL, stroke_width=1.8, fill_color=BOARD, fill_opacity=1,
    ).move_to(point((left + right) / 2, (top + bottom) / 2))


def left_text(text, x, y, color=TEXT, size=28):
    return T(text, size, color).move_to(point(0, y)).align_to(point(x, y), LEFT)


def data_panel(kind, *, focus=False):
    """One board per measurement, using the same recovery x transform in every view."""
    is_pulse = kind == "pulse"
    if focus:
        top, bottom, y0, y1, yr = 1.77, -3.40, -2.76, 0.94, (1.0, 2.3)
    elif is_pulse:
        top, bottom, y0, y1, yr = 3.17, 0.51, 0.90, 2.51, (60, 100)
    else:
        top, bottom, y0, y1, yr = 0.31, -2.77, -2.15, -0.46, (1.0, 3.4)

    color = ORANGE if is_pulse else GOLD
    readings, labels = (PULSE, PULSE_LABELS) if is_pulse else (CORTISOL, CORTISOL_LABELS)
    heading = "Heart rate (bpm)" if is_pulse else "Salivary cortisol (ng/mL)"
    count = "248 adults" if is_pulse else "246 adults"
    frame = board(top, bottom).set_z_index(-2)
    title = left_text(heading, -1.73, top - 0.36, color, 31)
    sample = T(count, 28, TEXT).move_to(point(5.40, top - 0.36))
    plot = Plot(box=(-1.46, 6.19, y0, y1), xr=(-28, 63), yr=yr, color=VESSEL, stroke=2)
    baseline_y = readings[0][1]
    baseline = DashedLine(plot.pt(-26, baseline_y), plot.pt(62, baseline_y), dash_length=0.115,
                          dashed_ratio=0.55, color=GREY, stroke_width=2.7)

    marks = VGroup(*[Dot(plot.pt(x, y), radius=0.107, color=color, stroke_color=BG,
                        stroke_width=2) for x, y in readings])
    if is_pulse:
        annotations = VGroup(left_text(labels[0], -1.31, 1.62, TEXT),
                             left_text(labels[1], 0.38, 2.26, TEXT),
                             T(labels[2], 28, TEXT).move_to(point(3.91, 1.64)))
    elif focus:
        annotations = VGroup(left_text(labels[0], -1.25, plot.pt(REST, 1.4)[1] + 0.47, color),
                             T(labels[1], 33, color).move_to(marks[1].get_center() + UP * 0.48),
                             T(labels[2], 28, color).move_to(marks[2].get_center() + UP * 0.50))
    else:
        final_label = VGroup(T("60 min", 28, TEXT), T("1.5", 28, TEXT)).arrange(DOWN, buff=0.08)
        final_label.next_to(marks[2], UP, buff=0.33).shift(LEFT * 0.12)
        annotations = VGroup(left_text(labels[0], -1.33, -1.34, TEXT),
                             T(labels[1], 28, TEXT).move_to(point(4.07, -0.99)),
                             final_label)

    early = Polygon(plot.pt(0, yr[0]) + UP * 0.035, plot.pt(20, yr[0]) + UP * 0.035,
                    plot.pt(20, yr[1]), plot.pt(0, yr[1]),
                    stroke_width=0, fill_color=GOLD, fill_opacity=0.22).set_z_index(-1)
    early_label = T("early checks", 28, TEXT).move_to(point(early.get_x(), -0.77))
    ticks = VGroup(*[Line(plot.pt(t, yr[0]), plot.pt(t, yr[0]) + UP * 0.12,
                           color=VESSEL, stroke_width=2.2) for t in (0, 20, 35, 40, 60)])
    after = T("Minutes after test", 28, TEXT).move_to(point(4.68, -2.44))
    # The tick labels for the named measurements are their point annotations.
    axis_labels = VGroup(T("0", 28, TEXT).move_to(point(plot.pt(0, yr[0])[0], -2.44)),
                         T("20", 28, TEXT).move_to(point(plot.pt(20, yr[0])[0], -2.44)), after)
    chart = VGroup(frame, plot, title, sample, ticks)
    chart.frame, chart.plot, chart.title, chart.sample, chart.ticks = frame, plot, title, sample, ticks
    chart.baseline, chart.marks, chart.annotations = baseline, marks, annotations
    chart.early, chart.early_label, chart.axis_labels = early, early_label, axis_labels
    return chart


def show_chart(scene, chart, *, early=False, axis_labels=False, points=(0, 1, 2)):
    scene.add(chart.frame)
    if early:
        scene.add(chart.early)
    scene.add(chart.plot, chart.title, chart.sample, chart.ticks, chart.baseline)
    if axis_labels:
        scene.add(chart.axis_labels)
    if early:
        scene.add(chart.early_label)
    for index in points:
        scene.add(chart.marks[index], chart.annotations[index])


def study_display(scene):
    upper, lower = data_panel("pulse"), data_panel("cortisol")
    show_chart(scene, upper)
    show_chart(scene, lower, early=True, axis_labels=True)
    return upper, lower


def ring_at(mark, color, radius=0.20):
    return Circle(radius=radius, color=color, stroke_width=3).move_to(mark)


def prediction_card():
    card = question_card(QUESTION, OPTIONS, y=2.95, color=TEXT, size=39, chip_size=31,
                         max_w=7.8, left=-1.44)
    for option, label, x in zip(card.chips, OPTIONS, (0.87, 3.66)):
        button = boxed_label(label, TEXT, size=31, box=(2.27, 0.64), min_size=28,
                             fill_opacity=0.47)
        option.become(button.move_to(point(x, 2.30)))
    return card


def prediction_picture(scene):
    body = body_picture()
    chart = data_panel("cortisol", focus=True)
    card = prediction_card()
    highlight = ring_at(chart.marks[1], GOLD, 0.21)
    scene.add(body)
    show_chart(scene, chart, points=(0, 1))
    scene.add(highlight, card.question, card.chips)
    return body, chart, highlight, card


def math_strip():
    return boxed_label("Change = reading − baseline", size=32, min_size=28, color=TEXT,
                       pad=0.27, fill_opacity=0.15).move_to(point(BOARD_X, -3.30))


def equation_terms(words):
    row = VGroup(*[T(word, 34, TEXT) for word in words]).arrange(RIGHT, buff=0.22)
    return row.move_to(point(BOARD_X, -3.27))


def observation_band(chart, index, color, opacity=0.58):
    """A momentary backlight under the one observation being introduced."""
    x = chart.marks[index].get_x()
    left = max(chart.plot.x0, x - 0.72)
    right = min(chart.plot.x1, x + 0.72)
    bottom = chart.plot.y0 + 0.045
    top = chart.plot.y1
    return Rectangle(width=right - left, height=top - bottom, stroke_width=0,
                     fill_color=color, fill_opacity=opacity).move_to(
                         point((left + right) / 2, (top + bottom) / 2)).set_z_index(-0.5)


def baseline_band(chart):
    return Rectangle(width=chart.baseline.width, height=0.24, stroke_width=0,
                     fill_color=VESSEL, fill_opacity=0.68).move_to(
                         chart.baseline).set_z_index(-0.4)


def compare_baselines(scene, upper, lower, seconds=1.55):
    bands = (baseline_band(upper), baseline_band(lower))
    scene.play(*[GrowFromEdge(band, LEFT) for band in bands], run_time=seconds * 0.62)
    scene.play(*[FadeOut(band) for band in bands], run_time=seconds * 0.38)


def add_measurement(scene, chart, index, color):
    band = observation_band(chart, index, color)
    scene.play(GrowFromEdge(band, DOWN), run_time=0.51)
    scene.play(FadeOut(band), GrowFromCenter(chart.marks[index]), run_time=0.40)
    scene.play(FadeIn(chart.annotations[index]), run_time=0.27)


def expand_comparison(chart):
    bottom = chart.plot.pt(40, CORTISOL[0][1])
    top = chart.marks[1].get_center()
    difference = Rectangle(width=1.55, height=top[1] - bottom[1], stroke_width=0,
                           fill_color=GOLD, fill_opacity=0.55)
    return difference.move_to((bottom + top) / 2).set_z_index(-0.5)


class S00LinkAndHook(SpokenScene):
    def construct(self):
        body = body_picture(left=False)
        fast, slow, _ = chapter_one.clocks(0.12, 0.12)
        self.add(body, fast, fast.bar, slow, slow.bar, tag())
        self.at("fast signals")
        self.play(body_beats(body, 4), fast.level.animate.set_value(0.85), run_time=2.37)
        self.at("while the slower")
        self.play(fast.level.animate.set_value(0.29), run_time=0.63)
        self.at("hormone cortisol takes")
        self.play(chapter_one.blood_motion(body.gold, BODY_CORTISOL, 0.26, body.loop),
                  slow.level.animate.set_value(0.36), run_time=2.27)
        self.at("scientists want to watch")
        self.play(fast.track.animate.set_fill(ORANGE, opacity=0.45),
                  slow.track.animate.set_fill(GOLD, opacity=0.45), run_time=0.70)
        self.play(fast.track.animate.set_fill("#101820", opacity=1),
                  slow.track.animate.set_fill("#101820", opacity=1), run_time=0.70)
        self.at("a real speaking test")
        mic = microphone()
        self.play(DrawBorderThenFill(mic), run_time=1.32)
        self.at("how can they measure")
        question = fit_text("Measure both without a needle?", max_w=5.95, size=36, min_size=28,
                            max_lines=1).move_to(point(3.44, 2.91))
        self.play(FadeIn(question), run_time=0.43)
        syringe, strike = crossed_needle()
        self.play(FadeIn(syringe), run_time=0.55)
        self.at("without a needle")
        self.play(Create(strike), run_time=0.59)
        self.at("of its own", lead=0)
        self.play(FadeOut(syringe), FadeOut(strike), FadeOut(mic), FadeOut(fast),
                  FadeOut(fast.bar), FadeOut(slow), FadeOut(slow.bar), run_time=0.79)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Reading Fast Wires and Slow Hormones"
    LESSON = "The Body's Alarm System"

    def construct(self):
        body = body_picture(left=False)
        # Cortisol carried from the closing position of the preceding scene.
        for dot, fraction in zip(body.gold, BODY_CORTISOL):
            dot.move_to(body.loop.point_from_proportion((fraction + 0.26) % 1))
        title = fit_text("Reading Fast Wires\nand Slow Hormones", max_w=5.65, size=43,
                         min_size=35, font=TITLE_FONT).move_to(point(3.44, 1.62))
        rule = Line(point(2.28, 0.65), point(4.60, 0.65), color=GOLD, stroke_width=3)
        self.add(body, title, rule, tag())
        self.play(body_beats(body),
                  chapter_one.blood_motion(body.gold, [f + 0.26 for f in BODY_CORTISOL], 0.14, body.loop),
                  run_time=self.narration_s)


class S02Baseline(SpokenScene):
    def construct(self):
        body = body_picture(left=False)
        for dot, fraction in zip(body.gold, BODY_CORTISOL):
            dot.move_to(body.loop.point_from_proportion((fraction + 0.40) % 1))
        schematic = tag()
        self.add(body, schematic)
        self.at("first")
        self.remove(schematic)
        schematic.move_to(point(5.13, -2.39))
        scen_board = board(3.17, -2.77)
        axes = Plot(box=(-1.48, 6.13, -1.94, 2.49), xr=(0, 3), yr=(0, 1))
        self.play(body.animate.shift(BODY_SHIFT), run_time=0.75)
        self.play(FadeIn(scen_board), Create(axes), FadeIn(schematic), run_time=0.59)
        self.at("resting pulse varies")
        marks, references, labels = VGroup(), VGroup(), VGroup()
        for x, height in zip((0.59, 1.52, 2.45), (0.38, 0.59, 0.48)):
            top = axes.pt(x, height)
            bottom = axes.pt(x, 0) + UP * 0.035
            bar = RoundedRectangle(width=1.10, height=top[1] - bottom[1], corner_radius=0.12,
                                   color=ORANGE, stroke_width=2.2, fill_opacity=0.65)
            bar.move_to((top + bottom) / 2)
            marks.add(bar)
            references.add(DashedLine(top + LEFT * 0.92, top + RIGHT * 0.92, color=VESSEL,
                                       dash_length=0.10, stroke_width=2.3))
            labels.add(T("baseline", 28, TEXT).move_to(top + UP * 0.38))
        self.play(LaggedStart(*[GrowFromEdge(mark, DOWN) for mark in marks], lag_ratio=0.48),
                  run_time=2.33)
        self.at("to compare shifts")
        self.play(LaggedStart(*[Create(ref) for ref in references], lag_ratio=0.4),
                  *[mark.animate.set_fill(opacity=0.36) for mark in marks], run_time=1.56)
        self.at("record each person's")
        self.play(LaggedStart(*[mark.animate.set_fill(opacity=0.88) for mark in marks],
                              lag_ratio=0.52), run_time=2.27)
        self.at("called a baseline")
        self.play(LaggedStart(*[FadeIn(label) for label in labels], lag_ratio=0.26), run_time=1.05)
        self.at("to compare levels")
        self.play(FadeOut(VGroup(marks[0], marks[2], references[0], references[2], labels[0], labels[2])),
                  run_time=0.51)
        reading = marks[1].copy().stretch(1.36, 1, about_edge=DOWN).set_fill(opacity=0.22)
        reading.shift(RIGHT * 1.33)
        reading_label = T("reading", 28, ORANGE).next_to(reading, UP, buff=0.18)
        self.play(GrowFromEdge(reading, DOWN), run_time=0.79)
        self.play(FadeIn(reading_label), run_time=0.42)
        self.at("change equals reading")
        baseline_y = marks[1].get_top()[1]
        extent = Rectangle(width=1.08, height=reading.get_top()[1] - baseline_y,
                           stroke_width=0, fill_color=ORANGE, fill_opacity=0.73)
        extent.move_to(point(reading.get_x(), baseline_y + extent.height / 2))
        self.play(GrowFromEdge(extent, DOWN), FadeIn(math_strip()), run_time=1.17)
        self.finish()


def cuff_closeup():
    cuff, _ = tools_on_body()
    return chapter_one.closeup(cuff, BOARD_X, 0.50, 2.22).set_z_index(3)


def pulse_waves(cuff, seconds, number):
    start = cuff.get_center() + LEFT * 2.35
    waves = []
    for _ in range(number):
        front = AnnularSector(inner_radius=0.64, outer_radius=1.05, angle=1.87, start_angle=-0.935,
                              color=ORANGE, stroke_width=0, fill_opacity=0.95)
        front.shift(start).set_z_index(2)
        waves.append(Succession(FadeIn(front, run_time=0.18),
                                front.animate(run_time=0.62).shift(RIGHT * 3.46),
                                FadeOut(front, run_time=0.23)))
    return LaggedStart(*waves, lag_ratio=0.67, run_time=seconds)


def transfer_picture():
    vessel = RoundedRectangle(width=1.62, height=2.84, corner_radius=0.30,
                              stroke_color=VESSEL, stroke_width=3.5, fill_color=ANATOMY,
                              fill_opacity=1).move_to(point(0.18, 0.34))
    saliva = chapter_one.outline((0, 0.85), [
        ((-0.15, 0.49), (-0.67, 0.03), (-0.67, -0.33)),
        ((-0.68, -1.10), (0.68, -1.10), (0.67, -0.33)),
        ((0.67, 0.03), (0.15, 0.49), (0, 0.85)),
    ], GOLD, BOARD, 3.2).move_to(point(3.36, 0.34))
    dots = VGroup(*[Dot(point(x, y), radius=0.12, color=GOLD).set_z_index(4)
                    for x, y in ((0.0, 0.97), (0.34, 0.53), (0.21, 0.08), (-0.02, -0.47))])
    names = VGroup(T("Blood", 30, TEXT).next_to(vessel, DOWN, buff=0.22),
                   T("Saliva", 30, GOLD).move_to(point(3.36, -1.64)))
    return vessel, saliva, dots, names


class S03Tools(SpokenScene):
    def construct(self):
        body = body_picture()
        cuff, swab = tools_on_body()
        panel = board(3.17, -2.77)
        detail = cuff_closeup()
        self.add(body, tag())
        self.at("researchers track both clocks")
        self.play(FadeIn(panel), FadeIn(cuff), run_time=0.70)
        self.play(FadeIn(detail), run_time=1.67)
        self.at("an arm cuff")
        self.play(body_beats(body, 2), pulse_waves(detail, 1.75, 3),
                  Indicate(cuff, color=ORANGE, scale_factor=1.075), run_time=1.75)
        self.at("reports beats per minute")
        cuff_label = T("Upper-arm cuff (bpm)", 34, ORANGE).move_to(point(BOARD_X, 2.36))
        self.play(FadeIn(cuff_label), run_time=0.56)
        self.play(pulse_waves(detail, 1.63, 2), run_time=1.63)
        self.at("cortisol enters saliva", lead=0.60)
        vessel, saliva, dots, names = transfer_picture()
        self.play(FadeOut(VGroup(detail, cuff_label)), run_time=0.36)
        self.play(FadeIn(vessel), FadeIn(saliva), FadeIn(dots), run_time=0.68)
        self.play(LaggedStart(*[
            MoveAlongPath(dot, Line(dot.get_center(), point(x, y)), rate_func=smooth)
            for dot, x, y in zip(dots, (3.32, 3.13, 3.53, 3.40), (0.39, 0.20, 0.17, -0.14))
        ], lag_ratio=0.21), FadeIn(names), run_time=1.92)
        self.at("swab avoids a needle", lead=0.1)
        detail_swab = chapter_one.closeup(swab, 4.53, 0.44, 1.13).set_z_index(5)
        self.play(FadeIn(swab), FadeIn(detail_swab, shift=LEFT * 0.58), run_time=1.15)
        self.play(detail_swab.animate.shift(LEFT * 0.30), run_time=0.93)
        self.at("salivary cortisol is cortisol")
        saliva_label = T("Saliva swab", 34, GOLD).move_to(point(BOARD_X, 2.34))
        self.play(FadeIn(saliva_label), saliva.animate.set_fill(GOLD, opacity=0.37), run_time=0.79)
        self.play(LaggedStart(*[
            dot.animate.move_to(detail_swab[1].get_center() + point(dx, dy))
            for dot, dx, dy in zip(dots, (-0.08, 0.07, 0.05, -0.10), (-0.08, 0.02, -0.12, 0.08))
        ], lag_ratio=0.30), run_time=1.77)
        self.play(saliva.animate.set_fill(GOLD, opacity=0.12),
                  detail_swab[1].animate.set_fill(GOLD), run_time=0.80)
        self.at("nanograms per milliliter")
        unit_label = T("Saliva swab (ng/mL)", 34, GOLD).move_to(saliva_label)
        self.play(swap(saliva_label, unit_label, run_time=0.72))
        self.play(detail_swab.animate.shift(RIGHT * 0.45), dots.animate.shift(RIGHT * 0.45), run_time=1.12)
        units = boxed_label("Mass per milliliter", GOLD, size=30, fill_opacity=0.38, pad=0.15)
        units.move_to(point(BOARD_X, -2.31))
        self.play(FadeIn(units), run_time=0.78)
        self.finish()


class S04HeartRateData(SpokenScene):
    def construct(self):
        body = body_picture()
        cuff, _ = tools_on_body()
        chart = data_panel("pulse")
        study = left_text("Liang et al. (2026)", -1.66, -0.02, TEXT, 32)
        place = left_text("Speaking and math test · Hong Kong", -1.66, -0.60, TEXT, 28)
        context = board(0.32, -2.77).set_z_index(-2)
        mic = chapter_one.closeup(microphone(), 4.85, -1.68, 1.54)
        self.add(body, cuff, chart.frame, chart.plot, chart.ticks)
        self.at("in 2026")
        self.play(FadeIn(context), FadeIn(study), run_time=0.63)
        self.at("248 adults")
        self.play(FadeIn(chart.sample), run_time=0.50)
        self.at("a speaking and math test")
        self.play(DrawBorderThenFill(mic), FadeIn(place), run_time=1.10)
        self.at("in hong kong", lead=-0.95)
        self.play(FadeOut(mic), FadeOut(context), FadeOut(place), run_time=0.82)
        self.at("average pulse climbed")
        self.play(FadeIn(chart.title), Create(chart.baseline), run_time=0.60)
        self.at("68 beats per minute")
        add_measurement(self, chart, 0, ORANGE)
        self.at("93 while speaking")
        add_measurement(self, chart, 1, ORANGE)
        self.at("35 minutes after")
        recovery_tick = Line(chart.plot.pt(35, 60), chart.plot.pt(35, 65),
                             color=ORANGE, stroke_width=4)
        focus_band = observation_band(chart, 2, ORANGE)
        self.play(GrowFromEdge(focus_band, DOWN), Create(recovery_tick), run_time=0.75)
        self.play(FadeOut(focus_band), run_time=0.49)
        self.at("pulse was 67")
        add_measurement(self, chart, 2, ORANGE)
        self.play(FadeOut(recovery_tick), run_time=0.38)
        self.at("67 minus 68")
        terms = equation_terms(("67", "− 68", "= −1 bpm"))
        strip = board(-2.80, -3.63, left=-0.99, right=5.45).set_fill(ORANGE, opacity=0.33)
        self.play(FadeIn(strip), FadeIn(terms[0]), run_time=0.46)
        self.at("minus 68 is")
        self.play(FadeIn(terms[1]), run_time=0.42)
        self.at("one beat per minute below")
        halo = ring_at(chart.marks[2], ORANGE)
        self.play(FadeIn(terms[2]), Create(halo), run_time=0.67)
        self.play(FadeOut(halo), FadeOut(study), run_time=0.57)
        self.finish()


class S05CortisolData(SpokenScene):
    def construct(self):
        body = body_picture()
        cuff, _ = tools_on_body()
        upper, lower = data_panel("pulse"), data_panel("cortisol")
        self.add(body, cuff)
        show_chart(self, upper)
        self.at("salivary cortisol in")
        self.play(FadeIn(lower.frame), Create(lower.plot), run_time=0.74)
        self.play(FadeIn(lower.title), run_time=0.49)
        self.at("246 adults")
        self.play(FadeIn(lower.sample), run_time=0.67)
        self.at("averaged 1 .4", lead=0.15)
        self.play(Create(lower.baseline), run_time=0.45)
        add_measurement(self, lower, 0, GOLD)
        self.at("at 40 minutes after")
        self.play(GrowFromEdge(lower.early, LEFT), FadeIn(lower.ticks), FadeIn(lower.axis_labels), run_time=0.88)
        self.play(FadeIn(lower.early_label), run_time=0.48)
        self.at("still 2 .0")
        add_measurement(self, lower, 1, GOLD)
        self.at("2 .0 minus")
        terms = equation_terms(("2.0", "− 1.4", "= +0.6 ng/mL"))
        strip = board(-2.80, -3.63, left=-1.34, right=5.82).set_fill(GOLD, opacity=0.35)
        self.play(FadeIn(strip), FadeIn(terms[0]), run_time=0.58)
        self.at("minus 1 .4")
        subtraction_line = baseline_band(lower)
        self.play(FadeIn(terms[1]), GrowFromEdge(subtraction_line, LEFT), run_time=0.76)
        self.at("0 .6 above baseline")
        halo = ring_at(lower.marks[1], GOLD)
        self.play(FadeIn(terms[2]), Create(halo), FadeOut(subtraction_line), run_time=0.70)
        self.play(FadeOut(halo), run_time=0.49)
        self.at("at 60 minutes")
        future = observation_band(lower, 2, GOLD)
        self.play(FadeOut(terms), FadeOut(strip), GrowFromEdge(future, DOWN), run_time=0.74)
        self.play(FadeOut(future), run_time=0.52)
        self.at("baseline at 1 .5")
        add_measurement(self, lower, 2, GOLD)
        self.finish()


class S06GuidingIdea(SpokenScene):
    def construct(self):
        body = body_picture()
        cuff, _ = tools_on_body()
        self.add(body, cuff)
        upper, lower = study_display(self)
        self.at("the averages shifted")
        during = ring_at(upper.marks[1], ORANGE)
        test_window = observation_band(upper, 1, ORANGE, 0.47)
        self.play(Create(during), GrowFromEdge(test_window, DOWN), body_beats(body), run_time=2.13)
        self.at("no physical danger")
        self.play(FadeOut(during), FadeOut(test_window), run_time=0.73)
        self.at("settled on different schedules")
        x = ValueTracker(upper.marks[2].get_x() - 0.45)

        def time_cursor():
            x_now = x.get_value()
            windows = VGroup(
                *[Rectangle(width=0.63, height=chart.plot.y1 - chart.plot.y0 - 0.10,
                            stroke_width=0, fill_color=VESSEL, fill_opacity=0.28)
                  .move_to(point(x_now, (chart.plot.y1 + chart.plot.y0) / 2))
                  for chart in (upper, lower)]
            )
            return VGroup(
                windows,
                Line(point(x_now, 2.16), point(x_now, 2.46), color=WHITE, stroke_width=3.1),
                Line(point(x_now, -0.76), point(x_now, -0.49), color=WHITE, stroke_width=3.1),
                Triangle(color=WHITE, stroke_width=0, fill_opacity=1).scale(0.08)
                .rotate(PI).move_to(point(x_now, 0.412)),
            ).set_z_index(-0.5)

        cursor = always_redraw(time_cursor)
        self.add(cursor)
        self.play(x.animate.set_value(upper.marks[2].get_x()), run_time=0.77)
        upper_ring = ring_at(upper.marks[2], ORANGE)
        self.play(Create(upper_ring), run_time=0.59)
        self.play(x.animate.set_value(lower.marks[1].get_x()), run_time=1.23)
        lower_ring = ring_at(lower.marks[1], GOLD)
        self.play(Create(lower_ring), run_time=0.62)
        self.at("quiet baseline tracks")
        self.play(FadeOut(cursor), run_time=0.36)
        compare = boxed_label("Compare to a quiet baseline", TEXT, size=32, fill_opacity=0.30,
                              pad=0.18).move_to(point(BOARD_X, -3.36))
        self.play(FadeIn(compare), run_time=0.58)
        compare_baselines(self, upper, lower, seconds=1.55)
        self.at("fair tests and limits")
        self.play(FadeOut(upper_ring), FadeOut(lower_ring), FadeOut(compare), run_time=0.53)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        body = body_picture()
        cuff, _ = tools_on_body()
        self.add(body, cuff)
        upper, lower = study_display(self)
        focus = data_panel("cortisol", focus=True)
        focus_title = VGroup(focus.title, focus.sample)
        self.at("look closely")
        self.play(FadeOut(VGroup(*upper, upper.baseline, *upper.marks, *upper.annotations,
                                 lower.early, lower.early_label, lower.axis_labels,
                                 lower.marks[2], *lower.annotations, lower.title, lower.sample, cuff)), run_time=0.67)
        self.play(Transform(lower.frame, focus.frame), Transform(lower.plot, focus.plot),
                  Transform(lower.ticks, focus.ticks), Transform(lower.baseline, focus.baseline),
                  Transform(lower.marks[0], focus.marks[0]), Transform(lower.marks[1], focus.marks[1]),
                  run_time=1.55)
        self.play(FadeIn(focus_title), FadeIn(focus.annotations[0]), run_time=0.58)
        self.at("its group average")
        highlight = ring_at(focus.marks[1], GOLD, 0.21)
        gap = expand_comparison(focus)
        self.play(GrowFromEdge(gap, DOWN), run_time=1.12)
        self.play(FadeIn(focus.annotations[1]), Create(highlight), run_time=0.83)
        self.at("does a raised group average")
        card = prediction_card()
        self.play(FadeIn(card.question), run_time=0.57)
        self.at("every single volunteer")
        self.play(FadeOut(gap), run_time=0.64)
        self.at("showed a cortisol rise", lead=-1.74)
        self.play(FadeIn(card.chips, rate_func=linear), run_time=0.68)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        prediction_picture(self)
        self.wait(4.5)


EXAMPLE_RISES = (3.11, 3.58, 2.49, 0.39, 0.26)


def individual_examples():
    panel = board(2.87, -2.77)
    title = left_text("Schematic examples", -1.71, 2.40, TEXT, 33)
    y = -1.63 + sum(EXAMPLE_RISES[:3]) / len(EXAMPLE_RISES)
    average = DashedLine(point(-1.52, y), point(6.01, y), color=GOLD,
                         dash_length=0.13, stroke_width=2.9)
    avg_label = T("group average", 28, GOLD).move_to(point(4.79, 0.77))
    origins = VGroup(*[Circle(radius=0.14, color=VESSEL, stroke_width=3.3).move_to(point(x, -1.63))
                       for x in (-0.76, 0.71, 2.17, 3.64, 5.11)])
    marks = VGroup(*[Dot(origin.get_center(), radius=0.116, color=GOLD) for origin in origins])
    return panel, title, origins, marks, average, avg_label


class S09Reveal(SpokenScene):
    def construct(self):
        body, chart, highlight, card = prediction_picture(self)
        self.at("now those numbers", lead=0.1)
        # The recording starts with “Now”; the picture answers the prior question.
        no = boxed_label("No", GOLD, size=31, box=(card.chips[1].width, card.chips[1].height),
                         pad=0.21, min_size=28, fill_opacity=0.20).move_to(card.chips[1])
        no.label.set_color(WHITE)
        yes_box, yes_label = card.chips[0]
        gap = expand_comparison(chart)
        self.play(swap(card.chips[1], no, run_time=0.68),
                  yes_box.animate.set_fill(opacity=0.12).set_stroke(opacity=0.55),
                  yes_label.animate.set_color(GREY),
                  GrowFromEdge(gap, DOWN, rate_func=linear), run_time=0.68)
        self.at("group averages from")
        self.play(FadeOut(gap), run_time=0.73)
        self.at("individuals varied widely")
        self.play(FadeOut(VGroup(*chart, chart.baseline, chart.marks[0], chart.marks[1],
                                 chart.annotations[0], chart.annotations[1], highlight,
                                 card.question, card.chips[0], no)), run_time=0.42)
        panel, title, origins, marks, average, avg_label = individual_examples()
        self.play(FadeIn(panel), FadeIn(title), run_time=0.59)
        self.play(LaggedStart(*[FadeIn(VGroup(origin, mark)) for origin, mark in zip(origins, marks)],
                              lag_ratio=0.22), run_time=1.24)
        self.at("some large rises")
        self.play(*[mark.animate.shift(UP * rise) for mark, rise in zip(marks[:3], EXAMPLE_RISES[:3])],
                  run_time=1.39)
        self.play(Create(average), FadeIn(avg_label), run_time=0.67)
        self.at("others barely change")
        average_shift = sum(EXAMPLE_RISES[3:]) / len(EXAMPLE_RISES)
        self.play(*[mark.animate.shift(UP * rise) for mark, rise in zip(marks[3:], EXAMPLE_RISES[3:])],
                  average.animate.shift(UP * average_shift), run_time=1.20)
        self.at("the cuff gives pulse")
        cuff, _ = tools_on_body()
        detail = cuff_closeup()
        self.play(FadeOut(VGroup(title, origins, marks, average, avg_label)), FadeIn(cuff), run_time=0.41)
        self.play(FadeIn(detail), pulse_waves(detail, 0.86, 1), run_time=0.86)
        self.at("the cause open")
        result = T("Pulse rate   ?", 38, ORANGE).move_to(point(BOARD_X, -1.02))
        self.play(FadeIn(result), run_time=0.60)
        self.finish()


def breath_panels():
    panels = TwoPanel("Normal breathing", "Slow breathing", colors=(GREY, BLUE),
                      top=2.04, bottom=-1.74,
                      width=BOARD_RIGHT - BOARD_LEFT, gap=0.30, size=32).shift(RIGHT * BOARD_X)
    panels.left_frame.set_fill(BOARD, opacity=1).set_stroke(VESSEL, width=2)
    panels.right_frame.set_fill(BOARD, opacity=1).set_stroke(BLUE, width=2)
    lungs = VGroup(*[chapter_one.closeup(chapter_one.airways_icon(), frame.get_x(), 0.23, 1.57)
                     for frame in (panels.left_frame, panels.right_frame)])
    for lung in lungs:
        lung[1].set_stroke(BLUE)
    return panels, lungs


def breathe_in_test(lung, cycles, seconds):
    waves = []
    center = lung.get_center() + DOWN * 0.20
    for _ in range(cycles):
        front = AnnularSector(inner_radius=0.48, outer_radius=0.77, angle=2.18, start_angle=PI + 0.48,
                              color=BLUE, stroke_width=0, fill_opacity=0.94)
        front.shift(center)
        waves.append(Succession(FadeIn(front, run_time=0.30),
                                front.animate(run_time=0.44).shift(DOWN * 0.36),
                                FadeOut(front, run_time=0.28)))

    def inhale(alpha):
        return 0.5 - 0.5 * np.cos(TAU * cycles * alpha)

    return AnimationGroup(
        lung.animate(rate_func=inhale).stretch(1.19, 0).set_fill(BLUE, opacity=0.93),
        Succession(*waves), run_time=seconds,
    )


def march_person():
    head = Dot(point(0, 0.42), radius=0.10, color=TEXT)
    joints = [(0, 0.27), (0, -0.07), (-0.21, -0.33), (0.22, -0.18), (0.34, -0.33),
              (-0.20, 0.07), (0.19, 0.18)]
    segment = lambda a, b: Line(point(*joints[a]), point(*joints[b]))
    return VGroup(head, *[segment(a, b) for a, b in ((0, 1), (1, 2), (1, 3), (3, 4), (0, 5), (0, 6))]) \
        .set_stroke(TEXT, width=4).move_to(point(0.84, 2.67))


def chair_icon():
    return VGroup(Line(point(-0.25, 0.38), point(-0.25, -0.38)),
                  Line(point(-0.25, -0.08), point(0.25, -0.08)),
                  Line(point(0.19, -0.08), point(0.19, -0.38))).set_stroke(TEXT, width=4.3) \
        .move_to(point(3.76, 2.67))


def blank_readout(label):
    # No trial result is assigned. A dash is the displayed reading at the planned check.
    return boxed_label(label, color=ORANGE, size=31, min_size=28, pad=0.25, fill_opacity=0.21) \
        .move_to(point(BOARD_X, -2.84))


class S10FairTest(SpokenScene):
    def construct(self):
        body = body_picture()
        cuff, _ = tools_on_body()
        detail = cuff_closeup()
        old_panel = board(2.87, -2.77)
        previous = T("Pulse rate   ?", 38, ORANGE).move_to(point(BOARD_X, -1.02))
        self.add(body, cuff, old_panel, detail, previous)
        self.at("could slow breathing")
        self.play(FadeOut(detail), FadeOut(previous), FadeOut(old_panel), run_time=0.39)
        panels, lungs = breath_panels()
        self.play(FadeIn(panels.left_frame), FadeIn(panels.right_frame), FadeIn(lungs), run_time=0.65)
        self.at("after marching")
        march, chair = march_person(), chair_icon()
        conditions = board(3.22, 2.20, left=-0.46, right=5.10).set_fill(ANATOMY, opacity=1)
        self.play(FadeIn(conditions), FadeIn(march, shift=RIGHT * 0.41), run_time=0.74)
        self.at("at one minute")
        timer = T("1 minute", 28, TEXT).move_to(point(BOARD_X, -2.12))
        self.play(FadeIn(timer), run_time=0.47)
        self.play(breathe_in_test(lungs[1], 1, 1.56), run_time=1.56)
        self.at("plan a fair test")
        self.play(FadeIn(chair, shift=LEFT * 0.46), conditions.animate.set_fill(BOARD, opacity=1),
                  run_time=0.64)
        self.play(Indicate(march, color=TEXT, scale_factor=1.10),
                  Indicate(chair, color=TEXT, scale_factor=1.10), run_time=1.05)
        self.at("change one factor")
        self.play(FadeIn(panels.right_head), breathe_in_test(lungs[1], 1, 1.69), run_time=1.69)
        self.at("independent variable")
        independent = T("Independent variable", 28, BLUE).move_to(point(panels.right_frame.get_x(), -1.43))
        self.play(FadeIn(independent), run_time=0.61)
        self.at("breathing pace")
        self.play(breathe_in_test(lungs[0], 3, 2.03), breathe_in_test(lungs[1], 1, 2.03), run_time=2.03)
        self.at("keep the rest the same")
        same = Line(point(1.46, 2.67), point(3.15, 2.67), color=VESSEL, stroke_width=3)
        self.play(Create(same), conditions.animate.set_fill(ANATOMY, opacity=1), run_time=0.68)
        self.play(Indicate(march, color=WHITE, scale_factor=1.07),
                  Indicate(chair, color=WHITE, scale_factor=1.07), run_time=1.02)
        self.at("normal breathing your control")
        control = T("Control", 28, TEXT).move_to(point(panels.left_frame.get_x(), -1.43))
        self.play(FadeIn(panels.left_head), FadeIn(control), run_time=0.52)
        self.play(breathe_in_test(lungs[0], 3, 2.02), breathe_in_test(lungs[1], 1, 2.02), run_time=2.02)
        self.at("the measured pulse")
        self.play(Indicate(cuff, color=ORANGE, scale_factor=1.08), run_time=0.56)
        self.at("dependent variable")
        reading = blank_readout("Pulse (dependent variable)   —")
        self.play(FadeIn(reading), run_time=0.72)
        self.finish()


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        body = body_picture()
        cuff, _ = tools_on_body()
        self.add(body, cuff)
        detail = cuff_closeup()
        question = T("Which nerve pathway?", 35, TEXT).move_to(point(BOARD_X, -0.97))
        plate = board(2.87, -2.77)
        self.add(plate, detail)
        self.at("pulse counts alone")
        self.play(pulse_waves(detail, 1.57, 2), run_time=1.57)
        self.at("which nerve pathway")
        self.play(FadeIn(question), run_time=0.61)
        self.play(Indicate(cuff, color=ORANGE, scale_factor=1.09), run_time=1.00)
        self.at("measuring against a baseline")
        self.play(FadeOut(VGroup(plate, detail, question)), run_time=0.43)
        upper, lower = study_display(self)
        compare_baselines(self, upper, lower, seconds=1.17)
        self.at("two recovery clocks")
        rings = VGroup(ring_at(upper.marks[2], ORANGE), ring_at(lower.marks[1], GOLD))
        bands = (observation_band(upper, 2, ORANGE, 0.50), observation_band(lower, 1, GOLD, 0.50))
        self.play(LaggedStart(*[Create(ring) for ring in rings], lag_ratio=0.25),
                  *[GrowFromEdge(band, DOWN) for band in bands], run_time=1.12)
        self.at("fair tests and limits")
        caveat = caption("Group averages from one study", 31, y=-3.28).set_x(BOARD_X)
        self.play(FadeOut(rings), FadeIn(caveat), *[FadeOut(band) for band in bands], run_time=0.72)
        self.play(Indicate(upper.sample, color=WHITE, scale_factor=1.045),
                  Indicate(lower.sample, color=WHITE, scale_factor=1.045), run_time=1.45)
        self.at("next predict when")
        handoff = caption("When was average cortisol highest?", 32, GOLD, y=-3.28).set_x(BOARD_X)
        self.play(swap(caveat, handoff, run_time=0.67))
        self.play(lower.early.animate.set_fill(opacity=0.47), run_time=1.28)
        self.play(lower.early.animate.set_fill(opacity=0.30), run_time=0.78)
        self.finish()


class S12End(EndCard):
    LINE = "Compare with resting levels to see which stress signals settle sooner."
