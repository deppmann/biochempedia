"""Chapter 2 of Correlation Is Not Cause, on Chapter 1's Data Board.

GOLD: positive pattern. TEAL: negative pattern. SLATE: overlap or no trend.
RED: third variable or survey limit. PURPLE: reverse direction.
BLUE: fair experiment. Plots without source data are explicitly schematic.
"""

from importlib.util import module_from_spec, spec_from_file_location

from bp_parts import *
from bp_style import EndCard, TitleCard


_chapter_one_spec = spec_from_file_location(
    "correlation_chapter_one", Path(__file__).resolve().parents[1] / "scenes.py"
)
_chapter_one = module_from_spec(_chapter_one_spec)
_chapter_one_spec.loader.exec_module(_chapter_one)

DataBoard = _chapter_one.DataBoard
FACTORS = _chapter_one.FACTORS
PURPLE, SLATE = _chapter_one.PURPLE, _chapter_one.SLATE
PANEL, PLOT_FIELD = _chapter_one.PANEL, _chapter_one.PLOT_FIELD
TILE, EDGE, MUTED = _chapter_one.TILE, _chapter_one.EDGE, _chapter_one.MUTED
LEFT_X, PLOT_BOX = _chapter_one.LEFT_X, _chapter_one.PLOT_BOX
card, icon, pt, path = _chapter_one.card, _chapter_one.icon, _chapter_one.pt, _chapter_one.path

RIGHT_X = 2.64
BREAKFAST = 45.4
NO_BREAKFAST = 100 - BREAKFAST
GAMING = 36.0
SURVEY_COUNT = 15_624
PREDICT = "Would family factors weaken it?"


def label(text, x, y, size=32, color=TEXT):
    return T(text, size, color, weight=SEMIBOLD).move_to(pt(x, y))


def board_shell(board, schematic=True):
    return [board.panels, *([board.schematic] if schematic else [])]


def graph(board):
    return [board.grid, board.plot, board.labels]


def survey_cloud(board):
    """Rebuild the exact scatter at the end of Chapter 1."""
    return _chapter_one.dense_survey(board)


def expanded_sample(crowd):
    return [cohort.copy().shift(pt(.04 * (-1)**i, .055 * (-1)**(i // 2)))
            for i, cohort in enumerate(crowd)]


def survey_zoom_targets(board, crowd):
    """Keep x-coordinates fixed while the opening survey fills the board vertically."""
    bottom, top = -3.07, 2.53
    _, _, old_bottom, old_top = PLOT_BOX
    factor = (top - bottom) / (old_top - old_bottom)
    marks = VGroup(board.grid, board.plot, board.dots, *crowd)
    expanded = marks.copy().stretch(factor, 1, about_point=pt(0, old_bottom))
    expanded.shift(UP * (bottom - old_bottom))
    panel, field = board.panels[1], board.panels[2]
    return ((marks, expanded),
            (panel, panel.copy().stretch_to_fit_height(6.61).set_y(-.27)),
            (field, field.copy().stretch_to_fit_height(5.72).set_y(-.27)),
            (board.labels[0], board.labels[0].copy().set_y(-3.33)),
            (board.labels[1], board.labels[1].copy().set_y(2.76)),
            (board.schematic, board.schematic.copy().set_y(-3.33)))


def expand_survey_view(board, crowd):
    for original, target in survey_zoom_targets(board, crowd):
        original.become(target)


def hook_question():
    return question_card("Do huge surveys prove cause?", y=3.44, size=40, color=TEXT)


def chapter_title():
    return T(S01Title.TITLE, 47, TEXT, font=TITLE_FONT).move_to(pt(-.36, 3.41))


def survey_tally(value):
    frame = card(4.24, 2.16, pt(LEFT_X, .17), fill="#352d21", stroke=GOLD, stroke_width=3)
    digits = counter("{:,.0f}+\nstudents", value, pt(LEFT_X, .17), 45, GOLD).clear_updaters()
    return frame, digits


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        board = DataBoard(FACTORS)
        crowd = survey_cloud(board)
        gate = _chapter_one.experiment_gate()
        self.add(*board_shell(board), *graph(board), board.dots, *crowd, *gate, hook_question())

        self.at("linked measurements help")
        trend = board.trend("up")
        prediction_band = board.spread("up").set_stroke(width=0).set_fill(GOLD, opacity=.36)
        self.play(FadeIn(prediction_band), *(FadeOut(part) for part in gate), run_time=1.20)
        self.play(GrowArrow(trend), run_time=.92)
        self.at("for several reasons")
        self.play(FadeOut(trend), FadeOut(prediction_band), run_time=1.48)

        self.at("what if a survey")
        frame, digits = survey_tally(ValueTracker(15_000))
        samples = VGroup(*[Dot(board.plot.pt(x, y), radius=.052, color=GOLD)
                           for x, y in zip(_chapter_one.X[2::2], _chapter_one.UP_Y[2::2])])
        centers = [pt(LEFT_X + .18 * (i % 5 - 2), .48 + .14 * (i // 5 - 1))
                   for i in range(len(samples))]
        self.add(samples)
        self.play(DrawBorderThenFill(frame), run_time=.66)
        self.play(LaggedStart(*(dot.animate.move_to(center) for dot, center in zip(samples, centers)),
                              lag_ratio=.035), run_time=1.24)
        self.play(*(FadeOut(dot) for dot in samples), run_time=.28)
        self.play(FadeIn(digits), run_time=.48)

        self.at("can a huge survey")
        self.play(*(Transform(original, target) for original, target in survey_zoom_targets(board, crowd)),
                  frame.animate.set_fill("#6a4c27"), run_time=1.46)
        self.at("which everyday habit")
        self.play(frame.animate.set_fill("#352d21"), run_time=1.35)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Correlation Is Not Cause"
    TITLE = "Testing What Lies Behind a Link"

    def construct(self):
        board = DataBoard(FACTORS)
        crowd = survey_cloud(board)
        expand_survey_view(board, crowd)
        question = hook_question()
        self.add(*board_shell(board), *graph(board), board.dots, *crowd,
                 *survey_tally(ValueTracker(15_000)), question)
        self.play(swap(question, chapter_title(), run_time=.64),
                  FadeIn(expanded_sample(crowd)[0]), run_time=.82)
        self.wait(self.narration_s - self.elapsed())


def person(color=TEXT):
    head = Circle(radius=.22, color=color, stroke_width=4, fill_color=color, fill_opacity=.24)
    head.move_to(pt(0, .53))
    shoulders = path([(-.45, -.34), (-.38, -.04), (-.19, .14), (.19, .14),
                      (.38, -.04), (.45, -.34)], color, 5)
    return VGroup(head, shoulders)


def survey_form():
    """The left-hand clipboard, shared by the sample and limitations scenes."""
    center = pt(LEFT_X, -.56)
    paper = card(1.83, 2.34, center, fill=TILE, stroke=MUTED, stroke_width=3.5)
    clasp = card(.73, .29, center + UP * 1.04, fill=EDGE, stroke=MUTED)
    lines, checks = VGroup(), VGroup()
    for y in (.42, -.04, -.51):
        point = center + pt(0, y)
        lines.add(Square(side_length=.24, color=MUTED, stroke_width=2.5).move_to(point + LEFT * .52),
                  Line(point + LEFT * .20, point + RIGHT * .57, color=MUTED, stroke_width=3))
        checks.add(path([(-.60, y + .01), (-.54, y - .06), (-.43, y + .09)], GOLD, 4).shift(center))
    return VGroup(paper, clasp, lines), checks


def pencil(color=GOLD):
    shaft = Line(pt(-.36, -.32), pt(.31, .35), color=color, stroke_width=11)
    tip = Polygon(pt(-.42, -.39), pt(-.39, -.24), pt(-.27, -.35),
                  stroke_width=0, fill_color=TEXT, fill_opacity=1)
    return VGroup(shaft, tip)


def survey_header(grades_y=1.10):
    return VGroup(label("CDC 2015:", LEFT_X, 2.29, 29, GOLD),
                  label(f"{SURVEY_COUNT:,} students", LEFT_X, 1.75, 36),
                  label("grades 9 to 12", LEFT_X, grades_y, 29, MUTED))


def survey_count_card():
    return card(4.22, .65, pt(LEFT_X, 1.75), fill="#74592e", stroke=GOLD)


class S02HugeSurvey(SpokenScene):
    def construct(self):
        board = DataBoard(FACTORS)
        crowd = survey_cloud(board)
        expand_survey_view(board, crowd)
        additional = expanded_sample(crowd)
        tally = survey_tally(ValueTracker(15_000))
        header = survey_header()
        form, checks = survey_form()
        student = person().scale(.74).move_to(pt(-5.68, -.82))
        pen = pencil().scale(.57).move_to(pt(-4.36, .06))
        form_label = label("self-reported answers", LEFT_X, -2.39, 28)
        title = chapter_title()
        self.add(*board_shell(board), *graph(board), board.dots, *crowd, additional[0], *tally, title)

        self.at("in 2015")
        self.play(FadeOut(title), *(FadeOut(part) for part in tally), run_time=.58)
        self.play(FadeIn(header[0]), run_time=.65)

        self.at("ran a u")
        self.play(FadeIn(form, shift=UP * .18), run_time=1.45)
        self.at("15 624 students")
        self.play(FadeIn(survey_count_card()), FadeIn(header[1]),
                  LaggedStart(*(FadeIn(group) for group in additional[1:4]), lag_ratio=.23),
                  run_time=1.32)
        self.at("grades 9 to")
        self.play(FadeIn(header[2]), run_time=.70)

        self.at("that giant sample")
        self.play(LaggedStart(*(FadeIn(group) for group in additional[4:]), lag_ratio=.22),
                  run_time=1.44)

        self.at("students reported habits")
        self.play(FadeIn(student), FadeIn(pen), run_time=.55)
        self.at("habits and grades", lead=.65)
        self.play(LaggedStart(*(Create(check) for check in checks), lag_ratio=.45),
                  pen.animate.shift(DOWN * .85), FadeIn(form_label), run_time=1.65)
        self.play(FadeOut(pen), run_time=.29)
        self.finish()


def survey_slot_ring():
    center = pt(LEFT_X, -.55)
    ring = Circle(radius=1.70, stroke_color=EDGE, stroke_width=2.7).move_to(center)
    angles = np.array([131, 49, -49, -131]) * DEGREES
    slots = VGroup(*[Dot(center + 1.70 * rotate_vector(RIGHT, a), radius=.14, color=EDGE)
                     for a in angles])
    slots.set_z_index(3)
    return ring, slots


def limit_title(text, color=RED):
    return label(text, RIGHT_X, 2.36, 32, color)


def mark_slot(slots, active, color):
    return AnimationGroup(*(dot.animate.set_color(color if i == active else EDGE)
                            for i, dot in enumerate(slots)))


def limit_subject(kind, text, x, y, color):
    picture = icon(kind, color).set_height(.79).move_to(pt(x, y + .31))
    name = label(text, x, y - .42, 28)
    return VGroup(picture, name)


def single_snapshot():
    clock = Circle(radius=.61, stroke_color=PURPLE, stroke_width=4, fill_color=TILE, fill_opacity=1)
    clock.move_to(pt(RIGHT_X, -.94))
    tick = Line(pt(RIGHT_X, -.49), pt(RIGHT_X, -.68), color=TEXT, stroke_width=4)
    hand = Line(pt(RIGHT_X, -.94), pt(RIGHT_X, -.68), color=PURPLE, stroke_width=5)
    return VGroup(clock, tick, hand)


def school():
    house = card(2.14, 1.42, pt(RIGHT_X, -.40), fill=TILE, stroke=RED, stroke_width=4)
    roof = path([(1.45, .34), (RIGHT_X, 1.30), (3.83, .34)], RED, 5)
    windows = VGroup(*[Square(side_length=.29, color=MUTED, stroke_width=3).move_to(pt(x, -.10))
                       for x in (1.97, 3.31)])
    return VGroup(house, roof, windows)


class S03FourLimits(SpokenScene):
    def construct(self):
        board = DataBoard(FACTORS)
        form, checks = survey_form()
        crowd = survey_cloud(board)
        reset = [(item, item.copy()) for item in (board.panels[1], board.panels[2], board.schematic)]
        expand_survey_view(board, crowd)
        prior = crowd + expanded_sample(crowd)
        header = survey_header(grades_y=1.19)
        form_label = label("self-reported answers", LEFT_X, -2.39, 28)
        student = person().scale(.74).move_to(pt(-5.68, -.82))
        ring, slots = survey_slot_ring()
        # The ring belongs behind the clipboard rather than through it.
        ring.set_z_index(1)
        for layer in (form, checks):
            layer.set_z_index(2)
        self.add(*board_shell(board), *graph(board), board.dots, *prior, form, checks,
                 student, header, form_label)

        self.at("the report noted")
        self.play(*(FadeOut(part) for part in (*graph(board), board.dots, *prior,
                                               student, form_label, header)), run_time=.45)
        self.play(*(Transform(item, normal) for item, normal in reset), run_time=.59)
        self.play(Create(ring), LaggedStart(*(GrowFromCenter(slot) for slot in slots), lag_ratio=.18),
                  run_time=1.18)

        self.at("class frustration might", lead=.42)
        game = limit_subject("phone", "more gaming", .37, .37, PURPLE)
        frustration = limit_subject("book", "class frustration", 4.55, .37, PURPLE)
        backward = Arrow(pt(3.84, .68), pt(1.10, .68), buff=0, color=PURPLE,
                         stroke_width=7, tip_length=.25)
        self.play(FadeIn(frustration), FadeIn(game), mark_slot(slots, 0, PURPLE), run_time=.66)
        self.play(GrowArrow(backward), run_time=1.38)

        self.at("one snapshot")
        clock, title = single_snapshot(), limit_title("one point in time", PURPLE)
        self.play(Create(clock), run_time=.83)
        self.play(FadeIn(title), run_time=.62)

        self.at("family and neighborhood", lead=.55)
        home = icon("house", RED).set_height(.87).move_to(pt(RIGHT_X, 1.00))
        factors = limit_title("family and neighborhood")
        habits = limit_subject("factor", "habits", .61, -.91, RED)
        grades = limit_subject("quiz", "grades", 4.67, -.91, RED)
        self.play(*(FadeOut(part) for part in (game, frustration, backward, clock, title)), run_time=.43)
        self.play(FadeIn(home), mark_slot(slots, 1, RED), run_time=.66)
        self.play(FadeIn(factors), run_time=.44)
        self.at("could shape both")
        links = [Arrow(pt(RIGHT_X + sign * .41, .61), pt(RIGHT_X + sign * 1.55, -.41),
                       buff=0, color=RED, stroke_width=5, tip_length=.20) for sign in (-1, 1)]
        self.play(GrowArrow(links[0]), FadeIn(habits), run_time=.87)
        self.play(GrowArrow(links[1]), FadeIn(grades), run_time=.87)
        self.at("third variables")
        self.play(home.animate.set_color(RED).scale(1.09), run_time=.80)

        self.at("only students attending", lead=.85)
        building = school()
        outside = [person(SLATE).move_to(pt(x, -.53)) for x in (.22, 5.05)]
        inside = person(RED).scale(.62).move_to(pt(RIGHT_X, -.40))
        title = limit_title("school-attending only")
        self.play(*(FadeOut(part) for part in (home, factors, habits, grades, *links)), run_time=.40)
        self.play(Create(building), mark_slot(slots, 2, RED), run_time=.65)
        self.play(FadeIn(title), FadeIn(inside), *(FadeIn(figure) for figure in outside), run_time=.60)

        self.at("students' own reports", lead=.35)
        report_title = limit_title("self-reported answers")
        bar = card(4.50, .79, pt(RIGHT_X, -.52), fill=TILE, stroke=MUTED)
        bias = ValueTracker(.52)
        reading = share_fill(bias, .39, 4.50, -.52, .65, RED, inset=.08)
        pen = pencil(RED).move_to(pt(3.29, .48))
        self.play(*(FadeOut(part) for part in (building, inside, *outside, title)), run_time=.45)
        self.play(FadeIn(bar), FadeIn(reading), FadeIn(pen), mark_slot(slots, 3, RED), run_time=.72)
        self.play(FadeIn(report_title), run_time=.55)
        self.at("could run high")
        self.play(bias.animate.set_value(.79), pen.animate.shift(RIGHT * .96), run_time=.87)
        self.at("or low")
        self.play(bias.animate.set_value(.35), pen.animate.shift(LEFT * 1.75), run_time=.84)
        self.finish()


def share_fill(tracker, x, width, y, height, color, inset=0):
    """A left-anchored fill that tracks its value entirely inside the frame."""
    def rectangle():
        span = max(.001, (width - 2 * inset) * tracker.get_value())
        return Rectangle(width=span, height=height, stroke_width=0, fill_color=color,
                         fill_opacity=.92).move_to(pt(x + inset + span / 2, y))
    return always_redraw(rectangle)


BAR_LEFT, BAR_RIGHT, BAR_Y, BAR_HEIGHT = -.63, 5.91, -.06, 1.96
BAR_WIDTH = BAR_RIGHT - BAR_LEFT


def grade_bar():
    track = card(BAR_WIDTH + .10, BAR_HEIGHT + .10, pt(RIGHT_X, BAR_Y),
                 fill=TILE, stroke=MUTED, stroke_width=3)
    group = label("Mostly A's", LEFT_X, .40, 43)
    source = scope_tag("CDC 2015 survey", 28, MUTED).move_to(pt(4.79, -2.87))
    return track, group, source


def breakfast_parts(daily=1, remainder=1):
    daily_width = BAR_WIDTH * BREAKFAST / 100
    remainder_width = BAR_WIDTH * NO_BREAKFAST / 100
    first_x = BAR_LEFT + daily_width / 2
    second_x = BAR_LEFT + daily_width + remainder_width / 2
    first = share_fill(ValueTracker(daily), BAR_LEFT, daily_width, BAR_Y, BAR_HEIGHT, GOLD)
    second = share_fill(ValueTracker(remainder), BAR_LEFT + daily_width, remainder_width,
                        BAR_Y, BAR_HEIGHT, SLATE)
    first_text = label("45.4% daily\nbreakfast", first_x, -1.81, 29, GOLD)
    second_text = label("54.6% did not", second_x, -1.81, 29)
    return first, second, first_text, second_text


def subtraction():
    parts = VGroup(*[M(word, 37, color) for word, color in
                    [("100%", TEXT), ("−", TEXT), ("45.4%", GOLD), ("=", TEXT), ("54.6%", TEXT)]])
    return parts.arrange(RIGHT, buff=.18).move_to(pt(RIGHT_X, 1.83))


def breakfast_week():
    return VGroup(*[card(.44, .46, pt(LEFT_X + .56 * i, -.65),
                         fill="#755d30", stroke=GOLD) for i in range(-3, 4)])


def overlap_chip():
    chip = boxed_label("wide overlap", SLATE, size=32, min_size=28, fill_opacity=.27)
    chip.label.set_color(TEXT)
    return chip.move_to(pt(LEFT_X, -.48))


def use_duration():
    center = pt(LEFT_X, -1.91)
    clock = Circle(radius=.64, color=SLATE, stroke_width=4, fill_color=TILE, fill_opacity=1)
    clock.move_to(center)
    sector = Sector(radius=.62, start_angle=0, angle=PI / 2,
                    arc_center=center, fill_color=SLATE, fill_opacity=.84, stroke_width=0)
    return VGroup(clock, sector)


class S04OverlapMath(SpokenScene):
    def construct(self):
        board = DataBoard(FACTORS)
        track, group, source = grade_bar()
        daily_width = BAR_WIDTH * BREAKFAST / 100
        daily = ValueTracker(.001)
        rest = ValueTracker(.001)
        first = share_fill(daily, BAR_LEFT, daily_width, BAR_Y, BAR_HEIGHT, GOLD)
        second = share_fill(rest, BAR_LEFT + daily_width, BAR_WIDTH * NO_BREAKFAST / 100,
                            BAR_Y, BAR_HEIGHT, SLATE)
        _, _, first_text, second_text = breakfast_parts()
        expression = subtraction()
        form, checks = survey_form()
        ring, slots = survey_slot_ring()
        slots[3].set_color(RED)
        form.set_z_index(2)
        checks.set_z_index(2)
        ring.set_z_index(1)
        report = card(4.50, .79, pt(RIGHT_X, -.52), fill=TILE, stroke=MUTED)
        reading = share_fill(ValueTracker(.35), .39, 4.50, -.52, .65, RED, inset=.08)
        pen = pencil(RED).move_to(pt(2.50, .48))
        report_title = limit_title("self-reported answers")
        self.add(*board_shell(board), form, checks, ring, slots, report, reading, pen, report_title)

        self.at("among mostly a's")
        self.play(*(FadeOut(part) for part in (form, checks, ring, slots, reading, pen, report_title)),
                  swap(board.schematic, source), Transform(report, track), run_time=1.08)
        self.play(FadeIn(group), run_time=.60)
        self.add(first, second)

        self.at("45 .4 % reported")
        self.play(daily.animate.set_value(1), run_time=1.78)
        self.at("eating breakfast daily")
        self.play(FadeIn(first_text), run_time=.79)
        week = breakfast_week()
        self.at("the week before")
        self.play(LaggedStart(*(DrawBorderThenFill(day) for day in week), lag_ratio=.24),
                  run_time=1.48)

        self.at("100 % minus")
        self.play(FadeIn(expression[0]), report.animate.set_stroke(TEXT, width=5), run_time=.56)
        self.at("minus 45")
        self.play(FadeIn(expression[1]), run_time=.56)
        self.at("45 .4 % leaves")
        first.clear_updaters()
        self.play(FadeIn(expression[2]), first.animate.set_fill(opacity=.39), run_time=.64)
        self.at("leaves 54")
        self.play(FadeIn(expression[3]), run_time=.50)
        self.at("54 .6 % who")
        self.play(FadeIn(expression[4]), rest.animate.set_value(1),
                  first.animate.set_fill(opacity=.92), run_time=1.20)
        self.at("who did not")
        self.play(FadeIn(second_text), run_time=.66)
        self.finish()


class S04bOverlapExample(SpokenScene):
    def construct(self):
        board = DataBoard(FACTORS)
        track, group, source = grade_bar()
        track.set_stroke(TEXT, width=5)
        first, second, first_text, second_text = breakfast_parts()
        expression = subtraction()
        week = breakfast_week()
        overlap = overlap_chip()
        overlap.box.set_stroke(TEXT, width=4)
        self.add(*board_shell(board, schematic=False), track, group, source, first, second,
                 first_text, second_text, expression, week)

        self.at("wide overlap means")
        self.play(FadeOut(week), run_time=.40)
        self.play(FadeIn(overlap), run_time=.52)
        self.at("don't fit the group")
        self.play(overlap.box.animate.set_stroke(SLATE, width=2.5), run_time=.69)

        self.at("among mostly as students")
        self.play(*(FadeOut(part) for part in (expression, first_text, second_text, first, second)),
                  track.animate.set_stroke(MUTED, width=3), run_time=.97)
        gaming = ValueTracker(.001)
        fill = share_fill(gaming, BAR_LEFT, BAR_WIDTH, BAR_Y, BAR_HEIGHT, SLATE)
        percent = label("36.0%", BAR_LEFT + BAR_WIDTH * GAMING / 200, BAR_Y, 42, BG)
        self.add(fill)

        self.at("36 .0 % reported")
        self.play(gaming.animate.set_value(GAMING / 100), run_time=1.56)
        self.play(FadeIn(percent), run_time=.50)
        self.at("non -school computer")
        measure = label("non-school computer or gaming", RIGHT_X, 1.76, 29)
        self.play(FadeIn(measure), run_time=.75)
        clock, quarter = use_duration()
        self.at("that's three or")
        self.play(FadeIn(clock), run_time=.51)
        self.at("three or more hours")
        self.play(GrowFromPoint(quarter, clock.get_center()), run_time=.79)
        self.play(FadeIn(label("3+ hours per school day", RIGHT_X, -1.76, 29)), run_time=.63)
        self.finish()


def treat_picture():
    plate = Ellipse(width=2.80, height=.49, color=GOLD, stroke_width=4,
                    fill_color=GOLD, fill_opacity=.12).move_to(pt(LEFT_X, -.50))
    treat = card(1.05, .85, pt(LEFT_X, .03), fill="#dbbe82", stroke=GOLD, stroke_width=4)
    serve = path([(-4.60, .30), (-4.37, .42), (-3.87, .41), (-3.68, .30)], TEXT, 3)
    return VGroup(plate, treat, serve)


def later_study_subjects():
    children = VGroup(*[person(MUTED).scale(.73).move_to(pt(x, y))
                        for x, y in [(-5.12, .26), (-4.14, .56), (-3.16, .26),
                                     (-4.64, -.65), (-3.64, -.65)]])
    children_label = label("different children", LEFT_X, -1.46, 29)
    book = icon("book", MUTED).set_height(1.15).move_to(pt(RIGHT_X, .61))
    outcome = label("school achievement at 15", RIGHT_X, -.68, 29)
    return VGroup(children, children_label), VGroup(book, outcome)


def family_node(text="family factors"):
    return boxed_label(text, RED, size=29, min_size=28, fill_opacity=.21).move_to(pt(LEFT_X, 1.93))


def waiting_question():
    return question_card(PREDICT, y=3.36, color=TEXT, size=40)


def waiting_question_frame():
    board = DataBoard(FACTORS)
    board.panels[0].set_fill("#402c35", opacity=1)
    children, outcome = later_study_subjects()
    return [*board_shell(board), children, outcome, family_node(), waiting_question()]


class S05PredictWaiting(SpokenScene):
    def construct(self):
        board = DataBoard(FACTORS)
        old_track, old_group, old_source = grade_bar()
        raw_plot = VGroup(board.grid, board.plot)
        old_fill = share_fill(ValueTracker(GAMING / 100), BAR_LEFT, BAR_WIDTH, BAR_Y, BAR_HEIGHT, SLATE)
        old = [old_track, old_group, old_source, old_fill,
               label("36.0%", BAR_LEFT + BAR_WIDTH * GAMING / 200, BAR_Y, 42, BG),
               label("non-school computer or gaming", RIGHT_X, 1.76, 29),
               label("3+ hours per school day", RIGHT_X, -1.76, 29),
               overlap_chip(), use_duration()]
        self.add(*board_shell(board, schematic=False), *old)
        self.at("here's another link")
        self.play(*(FadeOut(part) for part in old if part is not old_source),
                  swap(old_source, board.schematic), run_time=.65)
        self.play(FadeIn(raw_plot), run_time=.76)
        report = label("1990 report", LEFT_X, 1.92, 35, GOLD)
        treat = treat_picture()
        child = person(MUTED).scale(.72).move_to(pt(LEFT_X, 1.06))
        self.at("1990 report", lead=.35)
        self.play(FadeIn(report), FadeIn(child), run_time=1.02)
        self.at("waited with treats", lead=.37)
        self.play(FadeIn(treat), run_time=.75)
        timer = Arc(radius=.62, start_angle=PI / 2, angle=-TAU * .76,
                    arc_center=pt(LEFT_X, -1.55), stroke_color=GOLD, stroke_width=9)
        timer_base = Circle(radius=.62, stroke_color=EDGE, stroke_width=6).move_to(timer.arc_center)
        treat_name = label("visible, no tips", LEFT_X, -2.57, 29)
        self.add(timer_base)
        self.play(Create(timer), run_time=1.66, rate_func=linear)
        self.at("no waiting tips")
        self.play(FadeIn(treat_name), run_time=.68)

        wait_axis = label("waiting time", RIGHT_X, -2.61, 28)
        score_icon = icon("quiz", GOLD).set_height(.58).move_to(pt(-.33, 2.28))
        scores = label("SAT scores parents reported", 2.83, 2.28, 28)
        band = board.spread("up").set_fill(GOLD, opacity=.29)
        self.at("in that small group")
        self.play(FadeIn(score_icon), run_time=1.00)
        self.at("longer waits went")
        self.play(Create(band), FadeIn(wait_axis), run_time=.94)
        self.at("higher parent -reported")
        self.play(FadeIn(scores), LaggedStart(*(GrowFromCenter(dot) for dot in board.dots), lag_ratio=.045),
                  run_time=1.56)

        self.at("a later study")
        children, outcome = later_study_subjects()
        self.play(*(FadeOut(part) for part in (report, child, treat, treat_name, timer, timer_base, raw_plot, wait_axis,
                                               score_icon, scores, band, board.dots)), run_time=.55)
        self.play(FadeIn(children, shift=RIGHT * .31), run_time=.82)
        self.at("school achievement at")
        self.play(FadeIn(outcome[0]), run_time=.70)
        self.play(FadeIn(outcome[1]), run_time=.59)
        self.at("would family factors")
        self.play(FadeIn(family_node(), shift=DOWN * .14), run_time=.50)
        self.play(FadeIn(waiting_question()), run_time=.54)
        self.at("weaken the link", lead=.10)
        self.play(board.panels[0].animate.set_fill("#402c35", opacity=1), run_time=1.71, rate_func=linear)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*waiting_question_frame())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


def fair_frame():
    return RoundedRectangle(width=13.38, height=6.38, corner_radius=.23,
                            color=BLUE, stroke_width=4.5).move_to(pt(.04, -.27))


def fair_heading():
    return label("fair experiment", -.50, 3.36, 40, BLUE)


class S07RevealWaiting(SpokenScene):
    def construct(self):
        panels, schematic, children, outcome, family, question = waiting_question_frame()
        self.add(panels, schematic, children, outcome, family, question)

        self.at("the 2018 link")
        study = label("2018 study", LEFT_X, -.51, 36)
        outcome_book, outcome_label = outcome
        self.play(FadeOut(question), FadeOut(children), outcome_book.animate.move_to(pt(RIGHT_X, 1.78)),
                  outcome_label.animate.move_to(pt(RIGHT_X, .82)),
                  panels[0].animate.set_fill(PANEL, opacity=1), run_time=.77, rate_func=linear)
        strength_label = label("link with waiting time", RIGHT_X, -.43, 29)
        track = card(6.06, 1.00, pt(RIGHT_X, -1.45), fill=TILE, stroke=MUTED, stroke_width=3)
        strength = ValueTracker(.01)
        bar = share_fill(strength, -.39, 6.06, -1.45, .84, GOLD, inset=.08)
        self.play(FadeIn(track), FadeIn(study), run_time=.48)
        self.add(bar)
        self.play(strength.animate.set_value(.40), FadeIn(strength_label), run_time=.88)

        self.at("it shrank sharply")
        self.play(strength.animate.set_value(.24), run_time=1.65)
        inputs = [family_node(name) for name in
                  ("family background", "home environment", "early thinking skills")]
        for cue, new_node, fraction, seconds in zip(
                ("family background", "home environment", "early thinking skills"),
                inputs, (.20, .16, .12), (1.48, 1.18, 1.78)):
            self.at(cue)
            self.play(swap(family, new_node), strength.animate.set_value(fraction),
                      run_time=seconds, rate_func=linear)
            family = new_node

        self.at("whether waiting predicts")
        uncertain = label("?", 3.24, -1.45, 44, TEXT)
        self.play(FadeIn(uncertain, shift=UP * .12),
                  track.animate.set_fill("#435269").set_stroke(SLATE, width=4),
                  run_time=1.56)
        self.at("neither study showed")
        self.play(swap(family, family_node("cause unproven")), run_time=1.18)

        self.at("large surveys sharpen")
        self.play(track.animate.set_fill(TILE).set_stroke(GOLD, width=4.5), run_time=1.18)
        self.at("testing cause takes")
        self.play(Create(fair_frame()), run_time=1.18)
        self.play(FadeIn(fair_heading()), run_time=.59)
        self.finish()


def comparison_boxes():
    panels = TwoPanel("Group A", "Group B", colors=(BLUE, BLUE), top=2.49, bottom=-2.56,
                      width=12.51, gap=2.17, size=36)
    panels.left_frame.set_fill(PANEL, opacity=1)
    panels.right_frame.set_fill(PANEL, opacity=1)
    return panels


def experiment_dial(tracker, center):
    gauge = dial(tracker, center, radius=.78, color=BLUE)
    gauge.remove(gauge[3])  # The intervention is schematic, with no numerical scale.
    return gauge


def condition_sliders(x, y, width=2.44):
    sliders = VGroup()
    for offset, value in ((0, .36), (-.48, .69)):
        bar = card(width, .11, pt(x, y + offset), fill=EDGE, stroke=EDGE)
        thumb = Dot(pt(x + width * (value - .5), y + offset), radius=.112, color=MUTED)
        sliders.add(VGroup(bar, thumb))
    return sliders


def coin_at(x, y, radius=.64):
    rim = Circle(radius=radius, color=BLUE, stroke_width=5,
                 fill_color="#233f52", fill_opacity=1).move_to(pt(x, y))
    bezel = Circle(radius=radius * .74, color=BLUE, stroke_width=2).move_to(rim)
    mark = Square(side_length=radius * .54, color=BLUE, stroke_width=3,
                  fill_color=BLUE, fill_opacity=.34).rotate(PI / 4).move_to(rim)
    return VGroup(rim, bezel, mark)


def assigned_dots(x, mode):
    if mode == "small_left":
        offsets, colors = ((-.53, 0), (.53, 0)), (BLUE, BLUE)
    elif mode == "small_right":
        offsets, colors = ((-.53, 0), (.53, 0)), (BLUE, TEXT)
    else:
        offsets = ((-.61, .33), (0, .33), (.61, .33), (-.61, -.31), (0, -.31), (.61, -.31))
        colors = (BLUE, TEXT, BLUE, TEXT, BLUE, TEXT) if x < 0 else (TEXT, BLUE, TEXT, BLUE, TEXT, BLUE)
    return VGroup(*[Dot(pt(x + dx, dy - .43), radius=.15, color=color)
                    for (dx, dy), color in zip(offsets, colors)])


def small_test_note():
    return label("small test: chance tilt", -.50, -3.01, 30, BLUE)


class S08FairExperiment(SpokenScene):
    def construct(self):
        board = DataBoard(FACTORS)
        frame, heading = fair_frame(), fair_heading()
        _, outcome = later_study_subjects()
        outcome[0].move_to(pt(RIGHT_X, 1.78))
        outcome[1].move_to(pt(RIGHT_X, .82))
        track = card(6.06, 1.00, pt(RIGHT_X, -1.45), fill=TILE, stroke=GOLD, stroke_width=4.5)
        prior = [outcome, track, label("2018 study", LEFT_X, -.51, 36), family_node("cause unproven"),
                 label("link with waiting time", RIGHT_X, -.43, 29), label("?", 3.24, -1.45, 44),
                 share_fill(ValueTracker(.12), -.39, 6.06, -1.45, .84, GOLD, inset=.08)]
        self.add(*board_shell(board), frame, heading, *prior)

        panels = comparison_boxes()
        left, right = panels.left_frame.get_x(), panels.right_frame.get_x()
        settings = [ValueTracker(.25), ValueTracker(.25)]
        dials = [experiment_dial(tracker, pt(x, .19)) for tracker, x in zip(settings, (left, right))]
        sliders = [condition_sliders(x, -1.37) for x in (left, right)]
        self.at("in a fair experiment")
        self.play(*(FadeOut(part) for part in prior), FadeOut(board.panels), run_time=.52)
        self.play(FadeIn(panels), run_time=.61)
        self.play(*(FadeIn(gauge) for gauge in dials), run_time=.63)
        self.at("scientists change one")
        change = label("one changed factor", left, -.65, 28, BLUE)
        self.play(settings[0].animate.set_value(.82), run_time=1.26)
        self.play(FadeIn(change), run_time=.53)
        self.at("match other conditions")
        matched = label("matched conditions", -.50, -3.02, 29)
        self.play(LaggedStart(*(FadeIn(row) for slider in sliders for row in slider), lag_ratio=.20),
                  run_time=1.33)
        self.play(FadeIn(matched), run_time=.58)

        self.at("they use random", lead=.23)
        coin = coin_at(0, -.14)
        assignment = label("random assignment", -.50, -3.02, 32, BLUE)
        self.play(*(FadeOut(obj) for obj in (*dials, change, *sliders, matched)),
                  run_time=.48)
        self.play(FadeIn(coin), run_time=.55)
        self.play(FadeIn(assignment), run_time=.48)
        final_groups = [assigned_dots(left, "large"), assigned_dots(right, "large")]
        waiting = VGroup(*[Dot(pt((i % 4 - 1.5) * .27, 1.90 - (i // 4) * .31), radius=.093,
                               color=target.get_color())
                           for i, target in enumerate(dot for pair in zip(*final_groups) for dot in pair)])
        self.at("sorting people by")
        self.play(LaggedStart(*(GrowFromCenter(dot) for dot in waiting), lag_ratio=.065), run_time=1.02)
        self.at("like flipping a")
        edge_on = coin.copy().stretch(.09, 0)
        self.play(Transform(coin, edge_on), run_time=.45)
        self.play(Transform(coin, coin_at(0, -.14)), run_time=.48)

        self.at("chance sounds messy")
        destinations = [dot for pair in zip(*final_groups) for dot in pair]
        # The dots first approach the coin, then travel out to the assigned groups.
        self.play(LaggedStart(*(MoveAlongPath(dot, VMobject().set_points_as_corners(
            [dot.get_center(), pt(dot.get_x(), .61), pt(np.sign(target.get_x()) * .83, .53),
             target.get_center()]))
            for dot, target in zip(waiting, destinations)), lag_ratio=.08), run_time=2.73)
        self.remove(*waiting)
        self.add(*final_groups)

        self.at("small tests can still")
        small = [assigned_dots(left, "small_left"), assigned_dots(right, "small_right")]
        self.play(*(FadeOut(group) for group in final_groups), run_time=.42)
        self.play(*(FadeIn(group) for group in small), swap(assignment, small_test_note()), run_time=.92)
        self.finish()


def dc_map():
    # A schematic perimeter, including the Potomac-side edge.
    perimeter = [(-4.22, 1.61), (-2.43, -.10), (-4.14, -1.83), (-4.56, -1.41),
                 (-4.87, -1.40), (-4.83, -.98), (-5.46, -.51), (-5.75, .10)]
    outline = Polygon(*(pt(x, y) for x, y in perimeter), color=BLUE, stroke_width=5,
                      fill_color="#294251", fill_opacity=1)
    dividing = DashedLine(pt(-4.17, 1.35), pt(-4.17, -1.56), color=MUTED,
                          stroke_width=3, dash_length=.14)
    return VGroup(outline, dividing)


def hypothetical_half():
    return Polygon(pt(-4.19, 1.54), pt(-2.49, -.10), pt(-4.14, -1.74),
                   stroke_width=0, fill_color="#d28a4b", fill_opacity=.81)


def blocked_coin():
    coin = coin_at(LEFT_X, -.08, .54)
    slash = Line(pt(LEFT_X - .64, -.70), pt(LEFT_X + .64, .54), color=RED, stroke_width=4)
    return VGroup(coin, slash)


def bloom_records():
    """Construct qualitative bloom observations with an overlapping, earlier post-1960s band."""
    plot = Plot(box=PLOT_BOX, xr=(0, 100), yr=(0, 1), color=MUTED, stroke=3.5,
                xticks=((0, "Earlier years"), (100, "Later years")), size=28)
    plot.tick_labels[0].shift(RIGHT * 1.14)
    plot.tick_labels[1].shift(LEFT * .92)
    threshold = 53
    marker = DashedLine(plot.pt(threshold, .025), plot.pt(threshold, .97), color=MUTED,
                        stroke_width=3, dash_length=.14)
    decade = label("1960s", plot.pt(threshold, 0)[0], -2.53, 28, TEXT)
    rng = np.random.default_rng(842)
    observation_years = np.linspace(3, 97, 45)
    scores = np.where(observation_years < threshold, .35, .66) + rng.normal(0, .14, len(observation_years))
    blooms = VGroup(*[Dot(plot.pt(year, float(np.clip(score, .09, .93))), radius=.061,
                          color=GOLD, fill_opacity=.92).set_z_index(2)
                      for year, score in zip(observation_years, scores)])
    split = int(np.count_nonzero(observation_years < threshold))
    start = plot.pt(threshold, 0)
    end = plot.pt(100, 1)
    shade = Rectangle(width=end[0] - start[0], height=end[1] - start[1],
                      stroke_width=0, fill_color="#415370", fill_opacity=.80)
    shade.move_to((start + end) / 2).set_z_index(1)
    marker.set_z_index(2)
    name = label("Yoshino cherry blooms", RIGHT_X, 3.36, 35, TEXT)
    vertical = label("Earlier in spring", 1.00, 2.29, 28, MUTED)
    return plot, marker, decade, blooms, name, vertical, shade, split


def controlled_tests():
    tile = card(3.74, 1.47, pt(-3.66, -.05), fill="#233f52", stroke=BLUE, stroke_width=3)
    title = label("controlled tests", -3.66, -.05, 32, BLUE)
    return VGroup(tile, title)


def records_name():
    return label("long-term records", RIGHT_X, -3.02, 29)


class S09WhenNoExperiment(SpokenScene):
    def construct(self):
        board = DataBoard(FACTORS)
        panels = comparison_boxes()
        groups = (assigned_dots(panels.left_frame.get_x(), "small_left"),
                  assigned_dots(panels.right_frame.get_x(), "small_right"))
        frame, heading, coin, note = fair_frame(), fair_heading(), coin_at(0, -.14), small_test_note()
        self.add(board.schematic, frame, heading, panels, coin, note, *groups)

        self.at("sometimes an experiment")
        self.play(FadeOut(heading), FadeOut(note), FadeOut(panels.left_head), FadeOut(panels.right_head),
                  FadeOut(frame), FadeOut(board.schematic), *(FadeOut(group) for group in groups), run_time=.68)
        map_shape = dc_map()
        self.play(ReplacementTransform(panels.left_frame, map_shape[0]),
                  ReplacementTransform(panels.right_frame, VGroup(board.panels[1], board.panels[2])),
                  FadeIn(board.panels[0]), run_time=1.68)
        self.bring_to_back(board.panels[0])
        self.play(FadeIn(board.schematic), run_time=.40)
        self.at("nobody can assign")
        unavailable = blocked_coin()
        self.play(Create(map_shape[1]), Transform(coin, unavailable[0]), run_time=1.07)
        dc = label("Washington, D.C.", LEFT_X, 2.16, 31)
        cannot = label("cannot assign springs", LEFT_X, -2.42, 29, RED)
        half = hypothetical_half()
        self.at("washington d c")
        coin.set_z_index(3)
        map_shape[1].set_z_index(2)
        self.play(FadeIn(dc), FadeIn(half), run_time=1.10)
        self.at("warmer springs for")
        unavailable[1].set_z_index(4)
        self.play(FadeIn(cannot), Create(unavailable[1]), FadeOut(half), run_time=1.23)

        plot, marker, decade, blooms, name, vertical, shade, split = bloom_records()
        self.at("nearly 100 years")
        self.play(Create(plot.axes), LaggedStart(*(GrowFromCenter(dot) for dot in blooms[:split]),
                                                lag_ratio=.05), run_time=1.37)
        self.play(FadeIn(plot.ticks), FadeIn(plot.tick_labels), run_time=.40)
        self.at("show yoshino cherries")
        self.play(FadeIn(name), FadeIn(vertical), run_time=.67)
        self.at("blooming earlier after")
        self.play(LaggedStart(*(GrowFromCenter(dot) for dot in blooms[split:]), lag_ratio=.10),
                  run_time=1.37)
        self.at("the 1960s")
        plot.axes.set_z_index(3)
        self.play(Create(marker), FadeIn(decade), FadeIn(shade), run_time=1.05)

        no_proof = label("dates alone: no proof", LEFT_X, 2.16, 31, RED)
        self.at("dates alone cannot")
        self.play(swap(dc, no_proof), run_time=.86)
        self.at("scientists pair long")
        self.play(*(FadeOut(item) for item in (map_shape[0], map_shape[1], coin, unavailable[1], cannot)),
                  FadeIn(records_name()), run_time=.76)
        self.at("controlled tests", lead=.65)
        self.play(FadeIn(controlled_tests(), shift=RIGHT * .72), run_time=.55)
        self.finish()


def cdc_preview():
    rows = [("Mostly A's", f"{BREAKFAST:.1f}%", TEXT)]
    breakfast_x, heavy_use_x = -4.07, -2.48
    row_left, row_y = -6.38, .61
    ledger = Ledger(rows, top_left=(row_left, row_y), row_h=.65, key_w=1.90, width=4.38, size=28)
    row_key = ledger.rows[0][0]
    row_key.font_size = 26
    row_key.align_to(pt(row_left, row_y), LEFT)
    ledger.rows[0][1].set_x(breakfast_x)
    ledger.rows[0].add(T(f"{GAMING:.1f}%", 28).move_to(pt(heavy_use_x, row_y)))
    header = label("CDC 2015 survey", LEFT_X, 2.20, 34, GOLD)
    headings = VGroup(label("Breakfast", breakfast_x, 1.42, 23),
                      label("Heavy use", heavy_use_x, 1.42, 23))
    # Align the capitals so the descender in “Heavy” can sit below the baseline.
    for heading in headings:
        heading.shift(UP * (1.35 - heading[0].get_bottom()[1]))
    row_back = card(4.66, .82, pt(LEFT_X, .60), fill="#374359", stroke=EDGE)
    hidden = VGroup(*[card(4.57, .53, pt(LEFT_X, y), fill=TILE, stroke=EDGE)
                      for y in (-.21, -.88, -1.55)])
    instruction = label("read full table below", LEFT_X, -2.41, 30, GOLD)
    return header, headings, row_back, ledger, hidden, instruction


def blank_test():
    pad = card(3.63, 2.69, pt(RIGHT_X, .13), fill="#233f52", stroke=BLUE, stroke_width=3.5)
    lines = VGroup(*[Line(pt(1.32, y), pt(3.96, y), color=MUTED, stroke_width=2.7)
                     for y in (.65, .14, -.37)])
    return VGroup(pad, lines)


class S10ReturnAndHandoff(SpokenScene):
    def construct(self):
        board = DataBoard(FACTORS)
        plot, marker, decade, blooms, name, vertical, shade, _ = bloom_records()
        no_proof = label("dates alone: no proof", LEFT_X, 2.16, 31, RED)
        prior = (plot, marker, decade, blooms, name, vertical, shade,
                 records_name(), no_proof, controlled_tests())
        self.add(*board_shell(board), *prior)

        header, headings, row_back, ledger, hidden, instruction = cdc_preview()
        self.at("this survey shows")
        self.play(*(FadeOut(item) for item in prior), run_time=.62)
        self.play(FadeIn(header), FadeIn(headings), run_time=.52)
        self.play(FadeIn(row_back), ledger.reveal(0), run_time=.62)
        self.at("with wide overlap")
        highlight = ledger.mark(0)
        self.play(highlight, LaggedStart(*(FadeIn(row) for row in hidden), lag_ratio=.20), run_time=.92)

        self.at("to test cause")
        fairness = label("fair experiment", RIGHT_X, 3.36, 38, BLUE)
        self.play(FadeIn(fairness), run_time=.69)
        control_tiles = [card(2.03, 2.64, pt(x, -.25), fill="#264559", stroke=BLUE)
                         for x in (.31, RIGHT_X, 4.97)]
        self.at("sort people by")
        coin = coin_at(.31, -.22, .54)
        self.play(FadeIn(control_tiles[0]), DrawBorderThenFill(coin), run_time=.56)
        self.play(coin.animate.stretch(.09, 0), run_time=.28)
        self.play(coin.animate.stretch(1 / .09, 0), run_time=.33)
        self.at("change one factor")
        setting = ValueTracker(.25)
        dial_picture = experiment_dial(setting, pt(RIGHT_X, -.55))
        self.play(FadeIn(control_tiles[1]), FadeIn(dial_picture), run_time=.39)
        self.play(setting.animate.set_value(.81), run_time=.70)
        self.at("match conditions")
        sliders = VGroup(condition_sliders(4.98, .68, width=1.28),
                         condition_sliders(4.98, -.42, width=1.28))
        self.play(FadeIn(control_tiles[2]),
                  LaggedStart(*(FadeIn(slider) for slider in sliders), lag_ratio=.35), run_time=1.40)

        self.at("read the full")
        self.play(FadeIn(instruction), row_back.animate.set_stroke(GOLD, width=2.7), run_time=.81)
        self.at("plan a fair test", lead=1.10)
        self.play(FadeOut(coin), FadeOut(dial_picture), FadeOut(sliders),
                  *(FadeOut(tile) for tile in control_tiles), run_time=.30)
        plan = blank_test()
        prompt = label("plan a fair test", RIGHT_X, -1.94, 34, BLUE)
        self.play(Create(plan), FadeIn(prompt), run_time=.55)
        self.finish()


class S11End(EndCard):
    LINE = "Big surveys clarify patterns. Fair tests check cause."
