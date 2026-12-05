"""Chapter 2 of How Groups Shape Individual Choices."""

from pathlib import Path
from runpy import run_path
from types import SimpleNamespace

from bp_parts import *
from bp_style import EndCard
from layout_check import Checker


# Chapter 1's map: GOLD student and direct senses, BLUE group and social
# context, GREEN evidence and ally, TEAL informational clues, RED normative
# pressure and errors, PAPER/GREY cards and equipment.
stage = SimpleNamespace(**run_path(str(Path(__file__).resolve().parents[1] / "scenes.py")))
p, plate, path = stage.p, stage.plate, stage.path
PAPER, INK, PANEL, SLATE = stage.PAPER, stage.INK, stage.PANEL, stage.SLATE
config.background_color = BG

PREDICTION = "Hard task: less or more?"
STEPS = (
    ("1. Pause", TEXT),
    ("2. Decide\nprivately", GREEN),
    ("3. Name\nthe pull", TEAL),
    ("4. Weigh\noutcomes", GOLD),
)
STEP_X = (-4.65, -1.55, 1.55, 4.65)
ROOM_X = (-3.3, 3.3)
NOTE_PAPER = "#ACD6A5"


def schematic():
    return scope_tag(size=28, color=TEXT)


def classroom():
    """The same left-hand seats and student, cropped to a sample of the room."""
    return stage.stage_floor(), stage.classroom_people(five=False), stage.student()


def centered_student():
    return stage.student().shift(p(2.56, 0.67))


def question_mark(x=-4.45, y=2.45, color=GOLD, size=80):
    return T("?", size, color, weight=BOLD).move_to(p(x, y))


def ally_label():
    label = boxed_label("one ally", GREEN, size=32, pad=0.27, fill_opacity=1)
    label.label.set_color(INK)
    return label.move_to(p(-3.18, 2.88))


def ally_backing():
    return plate(-3.145, 1.00, 1.08, 2.23, "#507D51", radius=0.20)


def ally_arc():
    return path([(-3.04, 1.78), (-1.94, 2.42), (-0.47, 2.53), (1.53, 2.40),
                 (3.44, 1.62), (4.00, 0.91)], GREEN, 7)


def other_speakers_arcs():
    # Leave each blue speaker's face and pass below the ally on the way to line A.
    return VGroup(
        path([(-5.28, 1.49), (-4.93, 1.27), (-4.92, 0.75), (-4.92, 0.30),
              (-4.75, -0.18), (-3.40, -0.44), (-1.55, 0.15), (0.08, 0.97),
              (1.04, 1.02), (1.91, 0.67),
              (2.92, 0.02)], BLUE, 3.7),
        path([(-4.11, 1.57), (-3.77, 1.32), (-3.77, 0.73), (-3.77, 0.27),
              (-3.70, -0.15), (-3.37, -0.28), (-1.52, 0.32), (0.08, 1.13),
              (1.04, 1.18), (1.91, 0.81),
              (2.92, 0.09)], BLUE, 3.7),
    )


def line_highlight(x, color, include_letter=False):
    if include_letter:
        return plate(x, -0.54, 0.86, 2.91, color, radius=0.14).set_z_index(1)
    return plate(x, -0.22, 0.65, 2.11, color, radius=0.14).set_z_index(1)


def comparison_card():
    card = stage.line_card()
    for detail in card[1:]:
        detail.set_z_index(2)
    return card


def college(x):
    roof = Polygon(p(x - 1.29, 0.78), p(x, 1.72), p(x + 1.29, 0.78),
                   stroke_width=0, fill_color=BLUE, fill_opacity=1)
    columns = VGroup(*(plate(x + dx, 0.03, 0.27, 1.15, BLUE, radius=0.06)
                       for dx in (-0.73, 0, 0.73)))
    base = plate(x, -0.68, 2.53, 0.24, BLUE, radius=0.06)
    return VGroup(roof, columns, base)


def review_points():
    return VGroup(*(Dot(p((col - 9) * 0.58 + 0.055 * np.sin(row * 3 + col),
                           (row - 3) * 0.49 - 0.06 + 0.067 * np.cos(col * 2 + row)),
                         radius=0.12, color=BLUE)
                    for row in range(7) for col in range(19)))


def task_card():
    board = plate(2.72, -0.50, 6.10, 3.66, PAPER, edge=GREY, radius=0.26)
    mark = question_mark(2.72, 0.02, INK, size=142)
    label = T("hard, unclear task", 32, INK, weight=BOLD).move_to(p(2.72, -1.63))
    return board, mark, label


def reward():
    coin = Circle(radius=0.49, color=GOLD, fill_color=GOLD, fill_opacity=0.92,
                  stroke_width=0).move_to(p(2.72, 2.31))
    rim = Circle(radius=0.39, color=INK, stroke_width=2.5).move_to(coin)
    label = T("accuracy matters more", 28, GOLD).move_to(p(2.72, 1.59))
    return VGroup(coin, rim), label


def shared_answer():
    return boxed_label("shared\nanswer", BLUE, size=28, pad=0.21).move_to(p(-1.49, 0.16))


def response_arrow(x, up, color=TEXT, filled=False):
    # The two outlines start as equally available predictions.
    shape = Polygon(p(-0.18, -0.47), p(0.18, -0.47), p(0.18, 0.07), p(0.40, 0.07),
                    p(0, 0.51), p(-0.40, 0.07), p(-0.18, 0.07),
                    color=color, stroke_width=3,
                    fill_color=color, fill_opacity=1 if filled else 0)
    if not up:
        shape.rotate(PI, about_point=ORIGIN)
    return shape.shift(p(x, 2.40))


def prediction():
    question = question_card(PREDICTION, y=3.42, size=36, max_w=10.4)
    question.shift(RIGHT * 0.25)
    left = response_arrow(-5.54, False)
    right = response_arrow(-2.92, True)
    less = place_label(T("less", 30), left, dirs=(RIGHT,), buff=0.20)
    more = place_label(T("more", 30), right, dirs=(RIGHT,), buff=0.20)
    left_tile = plate(-4.88, 2.41, 2.37, 1.16, "#35465B", radius=0.16)
    right_tile = plate(-2.26, 2.41, 2.37, 1.16, "#35465B", radius=0.16)
    return question, left_tile, left, less, right_tile, right, more


def predict_backdrop():
    return (*classroom(), *task_card(), *reward(), shared_answer(), schematic())


def checklist(active):
    """The four positions and the connecting path hold across both steps scenes."""
    boxes = VGroup()
    labels = VGroup()
    for i, (words, color) in enumerate(STEPS):
        edge = color if i < active else GREY
        fill = color if i < active else PANEL
        box = plate(STEP_X[i], 2.27, 2.78, 1.48, fill, edge=edge, radius=0.18)
        boxes.add(box)
        labels.add(T(words, 29, INK, weight=BOLD, line_spacing=0.82).move_to(box))
    links = VGroup(*(Line(p(x + 1.44, 2.27), p(x + 1.66, 2.27), color=GREY, stroke_width=4)
                     for x in STEP_X[:-1]))
    return VGroup(links, boxes), labels


def notepad(x, y, written=True):
    cover = plate(x, y, 1.63, 1.98, GREEN, radius=0.15)
    sheet = plate(x, y - 0.04, 1.37, 1.67, NOTE_PAPER if written else PAPER, radius=0.09)
    binding = Line(p(x - 0.44, y + 0.70), p(x + 0.44, y + 0.70), color=INK, stroke_width=5)
    check = VMobject(stroke_color="#3A7533", stroke_width=8)
    check.set_points_as_corners([p(x - 0.40, y - 0.06), p(x - 0.12, y - 0.34),
                                  p(x + 0.43, y + 0.31)])
    return VGroup(cover, sheet, binding), check


def arriving_cues():
    return VGroup(*(Arc(radius=0.69, start_angle=-0.73, angle=1.46,
                        arc_center=p(-5.88 + 0.60 * i, -0.06 - 0.15 * i),
                        color=color, stroke_width=9)
                    for i, color in enumerate((BLUE, RED, BLUE))))


def cue_route(x, y):
    side = np.sign(x)
    return path([(x, y), (x - side * 1.5, y - 0.03),
                 (side * 1.32, y * 0.38 + 0.37), (side * 0.78, 0.27)], BLUE, 7)


def cue_token(route, radius=0.19, color=BLUE):
    return Dot(route.get_start(), radius=radius, color=color)


def balance():
    pivot = p(0.0, 0.28)
    base = Polygon(p(-0.50, -1.12), p(0.50, -1.12), pivot,
                   color=GREY, fill_opacity=1, stroke_width=0)
    beam = Line(p(-2.04, 0.28), p(2.04, 0.28), color=GOLD, stroke_width=9)
    pans = VGroup()
    for x, color in ((-1.83, GOLD), (1.83, GREEN)):
        strings = VGroup(Line(p(x, 0.28), p(x - 0.48, -0.50)),
                         Line(p(x, 0.28), p(x + 0.48, -0.50))).set_stroke(color, 3.5)
        pan = plate(x, -0.53, 1.17, 0.19, color, radius=0.08)
        pans.add(VGroup(strings, pan))
    return base, VGroup(beam, pans), pivot


def study_rooms(left="group A", right="group B"):
    rooms = TwoPanel(left, right, colors=(BLUE, BLUE), top=2.68, bottom=-2.45, size=30)
    for frame in (rooms.left_frame, rooms.right_frame):
        frame.set_fill(PANEL, opacity=1)
    return rooms


def chance_die():
    body = plate(0, 3.18, 0.65, 0.65, PAPER, radius=0.10)
    pips = VGroup(*(Dot(p(dx, 3.18 + dy), color=INK, radius=0.054)
                    for dx, dy in ((-0.16, 0.16), (0, 0), (0.16, -0.16))))
    return VGroup(body, pips)


def small_task(x, y):
    card = plate(x, y, 1.98, 1.28, PAPER, radius=0.15)
    marks = VGroup(*(Line(p(x + dx, y - 0.38), p(x + dx, y - 0.38 + h),
                          color=INK, stroke_width=5.5)
                     for dx, h in ((-0.55, 0.69), (0.02, 0.44), (0.55, 0.69))))
    return VGroup(card, marks)


def preview_gauge(x):
    track = Arc(radius=1.16, start_angle=0, angle=PI, arc_center=p(x, -0.76),
                color=GREY, stroke_width=10)
    return track, question_mark(x, -0.39, TEXT, size=77)


class S00LinkAndHook(SpokenScene):
    def construct(self):
        floor, people, learner = classroom()
        card = comparison_card()
        scope = schematic()
        self.add(floor, people, learner, card, scope)
        self.at("line test")
        answers = stage.speech_bundle(2)
        group_selection = line_highlight(3.02, BLUE)
        self.play(LaggedStart(*(Create(arc) for arc in answers), FadeIn(group_selection),
                              lag_ratio=0.35), run_time=2.1)
        self.at("what changes it")
        question = VGroup(
            Circle(radius=0.65, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to(p(-4.45, 2.50)),
            question_mark(-4.45, 2.50, INK, 68),
        )
        self.play(GrowFromCenter(question), run_time=1.05)
        self.at("check your own choice")
        look = path([(-1.98, -1.04), (-0.82, -1.34), (0.73, -1.05)], GREEN, 5)
        target = line_highlight(0.97, GREEN)
        self.play(Create(look), FadeIn(target), run_time=1.26)
        self.at("going along with")
        aligned = Dot(p(-2.22, 0.19), color=BLUE, radius=0.31)
        route = path([(-2.22, 0.19), (-2.00, -0.18), (-2.12, -0.52)], BLUE, 6)
        self.play(Create(route), MoveAlongPath(aligned, route), FadeOut(target), run_time=1.45)
        name = stage.heading("conformity", BLUE)
        self.at("is called conformity")
        self.play(FadeIn(name), run_time=0.58)
        self.at("change who agrees")
        self.play(FadeOut(answers), FadeOut(route), FadeOut(aligned), FadeOut(look), FadeOut(group_selection),
                  FadeOut(name), run_time=1.45)
        self.at("the setting")
        self.play(Indicate(question, color=GOLD, scale_factor=1.16), run_time=1.22)
        self.finish()


class S01Title(TitleCard):
    LESSON = stage.LESSON_TITLE
    TITLE = "What Changes Group Pull, and How Can You Check It?"

    def construct(self):
        floor, people, learner = classroom()
        card = stage.line_card()
        card.remove(card[1])
        card[0].set_fill(PANEL).set_stroke(GREY, opacity=0.45)
        card[1].set_stroke(GREY)
        card.comparisons.set_color(GREY)
        card.scale(0.82).shift(DOWN * 0.57)
        self.add(floor, people, learner, card, schematic())
        left, right = self.TITLE.split(", ", 1)
        title = VGroup(T(left + ",", 42, font=TITLE_FONT), T(right, 42, font=TITLE_FONT))
        title.arrange(DOWN, buff=0.11).move_to(p(0, 3.05))
        lesson = T(self.LESSON, 28, TEXT).move_to(p(0, 2.16))
        panel = plate(0, 2.77, 12.7, 1.65, BG, radius=0.10)
        self.play(FadeIn(panel), run_time=0.27)
        self.play(FadeIn(title, shift=UP * 0.08), FadeIn(lesson), run_time=0.53)
        self.wait(1.2)


class S02OneAlly(SpokenScene):
    def construct(self):
        floor, people, learner = classroom()
        card = comparison_card()
        backing = ally_backing()
        self.add(floor, people, learner, card, schematic())
        self.at("change one voice")
        ally = stage.figure(-3.19, 0.82, GREEN, seated=True)
        backing.set_z_index(-1)
        self.play(ReplacementTransform(people[2], ally), FadeIn(backing, scale=0.63), run_time=1.35)
        self.at("partner test")
        label = ally_label()
        self.play(FadeIn(label, shift=UP * 0.13), run_time=1.1)
        self.at("one ally named")
        arc = ally_arc()
        matching = line_highlight(4.00, GREEN)
        arc.set_z_index(1)
        self.play(LaggedStart(Create(arc), FadeIn(matching), lag_ratio=0.72), run_time=1.92)
        self.at("the other speakers")
        wrong = other_speakers_arcs()
        self.play(LaggedStart(*(Create(trail) for trail in wrong), lag_ratio=0.36), run_time=1.80)
        self.at("same wrong answer")
        group_selection = line_highlight(3.02, BLUE)
        self.play(FadeIn(group_selection), run_time=0.85)
        self.at("the task stayed")
        target = line_highlight(0.97, GREEN)
        self.play(FadeIn(target), run_time=0.75)
        self.at("no longer spoke")
        self.play(Transform(matching, line_highlight(4.00, GREEN, include_letter=True)),
                  Transform(group_selection, line_highlight(3.02, BLUE, include_letter=True)),
                  ShowPassingFlash(arc.copy().set_stroke(width=11), time_width=0.45),
                  *(ShowPassingFlash(trail.copy().set_stroke(width=6), time_width=0.45)
                    for trail in wrong), run_time=1.50)
        self.finish()


class S03CultureAndTime(SpokenScene):
    def construct(self):
        floor, people, learner = classroom()
        people.remove(people[2])
        card = comparison_card()
        room = VGroup(people, stage.figure(-3.19, 0.82, GREEN, seated=True), learner,
                      card, ally_backing().set_z_index(-1), ally_label(), other_speakers_arcs(),
                      line_highlight(0.97, GREEN), line_highlight(3.02, BLUE, include_letter=True),
                      line_highlight(4.00, GREEN, include_letter=True), ally_arc().set_z_index(1))
        self.add(floor, room, schematic())
        self.at("and time")
        self.play(FadeOut(room), run_time=0.64)
        backdrop = plate(0, 0.47, 11.8, 5.42, PANEL, edge=SLATE)
        colleges = VGroup(*(college(x) for x in (-3.68, 0, 3.68)))
        self.play(FadeIn(backdrop), LaggedStart(*(GrowFromCenter(c) for c in colleges), lag_ratio=0.38),
                  run_time=2.8)
        college_label = T("3 U.S. colleges, 1950s", 37, BLUE).move_to(p(0, 2.58))
        self.at("colleges in the")
        self.play(FadeIn(college_label), run_time=0.65)

        self.at("a review combined")
        self.play(FadeOut(colleges), FadeOut(college_label), run_time=0.54)
        points = review_points()
        self.play(LaggedStart(*(FadeIn(points[i:i + 19]) for i in range(0, 133, 19)),
                              lag_ratio=0.21), run_time=2.51)
        review = T("133 studies, 17 countries", 37).move_to(p(0, 2.58))
        self.at("17 countries")
        self.play(FadeIn(review), run_time=0.68)
        self.at("four repeated")
        selected = set(np.linspace(0, len(points) - 1, 44, dtype=int))
        self.play(*(dot.animate.set_color(GREEN if i in selected else GREY)
                    .set_opacity(1 if i in selected else 0.43)
                    for i, dot in enumerate(points)), run_time=1.17)
        replication = T("44 followed Asch’s steps closely", 32, GREEN).move_to(p(0, -1.91))
        self.at("steps closely")
        self.play(FadeIn(replication), run_time=0.7)

        self.at("averaged higher")
        baseline = Line(p(-4.6, -1.00), p(4.6, -1.00), color=GREY, stroke_width=3)
        tall = plate(-2.65, 0.52, 2.25, 3.04, BLUE, radius=0.12)
        short = plate(2.65, -0.21, 2.25, 1.58, BLUE, radius=0.12)
        self.play(FadeOut(review), FadeOut(replication), run_time=0.40)
        left, right = VGroup(*points[::2]), VGroup(*points[1::2])
        self.remove(*points, points)
        self.add(left, right)
        self.play(ReplacementTransform(left, tall), FadeOut(right, shift=RIGHT * 0.17),
                  Create(baseline), run_time=1.42)
        group_first = T("group-first countries", 32, BLUE).move_to(p(-2.65, -1.62))
        individual_first = T("individual-first countries", 32, TEXT).move_to(p(2.65, -1.62))
        self.at("the group first")
        self.play(FadeIn(group_first), run_time=0.43)
        self.at("where they put")
        self.play(GrowFromEdge(short, DOWN), FadeIn(individual_first), run_time=0.64)

        self.at("U .S. rates")
        self.play(FadeOut(group_first), FadeOut(individual_first), run_time=0.40)
        trend = Arrow(p(-4.49, 1.35), p(4.37, -0.77), buff=0, stroke_width=12,
                      color=BLUE, max_tip_length_to_length_ratio=0.08)
        self.at("rates fell")
        trend_label = T("U.S. after 1950s", 37, BLUE).move_to(p(0, 1.89))
        self.play(LaggedStart(ReplacementTransform(VGroup(tall, short, baseline), trend, run_time=1.42),
                              FadeIn(trend_label, run_time=0.58), lag_ratio=0.2))
        self.finish()


class S04PredictStakes(SpokenScene):
    def construct(self):
        floor, people, learner = classroom()
        board, mark, label = task_card()
        coin, stakes = reward()
        answer = shared_answer()
        self.add(floor, people, learner, schematic())
        self.at("task difficulty")
        self.play(FadeIn(board, shift=LEFT * 0.31), run_time=0.9)
        self.play(GrowFromCenter(mark), run_time=1.35)
        self.play(FadeIn(label), run_time=0.8)
        self.at("chance to win money")
        self.play(FadeIn(coin, scale=0.35, shift=UP * 0.59), run_time=1.35)
        self.play(FadeIn(stakes), run_time=0.7)
        self.at("the group gives")
        self.play(FadeIn(answer, shift=UP * 0.23), run_time=1.30)
        self.at("still unsure")
        self.play(Indicate(learner.head, color=GOLD, scale_factor=1.24), run_time=1.5)
        question, left_tile, less_arrow, less, right_tile, more_arrow, more = prediction()
        self.at("on a hard")
        self.play(Write(question), run_time=1.68)
        self.at("higher stakes make")
        self.play(FadeIn(left_tile, shift=UP * 0.25), Create(less_arrow), run_time=1.12)
        self.at("conform less")
        self.play(FadeIn(less), run_time=0.43)
        self.at("more", lead=0.03)
        self.play(FadeIn(right_tile, shift=UP * 0.36), Create(more_arrow), FadeIn(more), run_time=1.14)
        self.finish()


class S05PredictPause(Scene):
    def construct(self):
        self.add(*predict_backdrop(), *prediction())
        check = Checker(self)
        check.sample()
        self.wait(4.5)
        check.flush()


class S06RevealAndGuiding(SpokenScene):
    def construct(self):
        floor, people, learner, board, mark, task, coin, stakes, answer, scope = predict_backdrop()
        question, left_tile, less_arrow, less, right_tile, more_arrow, more = prediction()
        self.add(floor, people, learner, board, mark, task, coin, stakes, answer, scope,
                 question, left_tile, less_arrow, less, right_tile, more_arrow, more)
        self.at("more")
        highlighted = response_arrow(-2.92, True, TEAL, filled=True)
        self.play(right_tile.animate.set_fill(TEAL), Transform(more_arrow, highlighted.set_color(INK)),
                  more.animate.set_color(INK), rate_func=rush_from, run_time=0.58)

        self.at("earlier study")
        context = question_card("Earlier study, different task", y=3.42, size=35, color=TEXT)
        context.shift(RIGHT * 0.25)
        self.play(swap(question, context), FadeOut(less_arrow), FadeOut(less), FadeOut(left_tile),
                  FadeOut(right_tile), more.animate.set_color(TEAL), more_arrow.animate.set_color(TEAL),
                  run_time=1.05)
        self.at("making accuracy more")
        self.play(Indicate(coin, color=GOLD, scale_factor=1.20), run_time=1.34)
        self.at("increased conformity")
        higher = T("more on\nharder tasks", 32, TEAL).move_to(p(-2.18, 2.39))
        self.play(swap(more, higher), more_arrow.animate.shift(LEFT * 1.03), run_time=1.42)

        self.at("on easier tasks")
        lower = T("less on\neasier tasks", 32, TEAL).move_to(higher)
        easier = T("easier task", 32, INK, weight=BOLD).move_to(task)
        self.play(swap(higher, lower), swap(task, easier),
                  Rotate(more_arrow, PI, about_point=p(-3.95, 2.4)), run_time=1.65)
        self.at("conformity fell")
        self.play(Indicate(more_arrow, color=TEAL, scale_factor=1.22), run_time=1.10)

        self.at("when a task")
        self.play(FadeOut(context), FadeOut(lower), FadeOut(more_arrow), FadeOut(answer),
                  swap(easier, task), run_time=0.64)
        clue_path = path([(-4.62, -0.03), (-4.10, -0.18), (-3.70, -0.37), (-3.25, -0.42)], TEAL, 14)
        self.at("wanting to be right")
        self.play(learner.animate.shift(LEFT * 0.27 + UP * 0.07), Create(clue_path), run_time=1.23)
        clues = T("clues from others", 30, TEAL).move_to(p(-4.40, 2.24))
        self.at("toward others for")
        self.play(FadeIn(clues), MoveAlongPath(cue_token(clue_path, color=TEAL), clue_path,
                                             remover=True), run_time=1.12)

        self.at("group pull shifts")
        self.play(FadeOut(VGroup(board, mark, task, coin, stakes, clue_path, clues, people)),
                  Transform(learner, centered_student()), run_time=0.68)
        tags = VGroup(*(boxed_label(word, color, size=30, pad=0.24).move_to(p(x, 1.84))
                        for word, color, x in (("allies", GREEN, -3.2), ("stakes", GOLD, 0),
                                               ("culture", BLUE, 3.2))))
        self.play(LaggedStart(*(FadeIn(tag, shift=UP * 0.15) for tag in tags), lag_ratio=0.28),
                  run_time=1.05)
        self.at("checking evidence")
        card = boxed_label("check evidence", GREEN, size=33, pad=0.29).move_to(p(2.88, -0.91))
        self.play(FadeOut(tags), run_time=0.38)
        self.play(FadeIn(card, shift=LEFT * 0.51), run_time=1.35)
        self.finish()


class S07EverydayCues(SpokenScene):
    def construct(self):
        learner = centered_student()
        evidence = boxed_label("check evidence", GREEN, size=33, pad=0.29).move_to(p(2.88, -0.91))
        self.add(stage.stage_floor(), learner, evidence, schematic())
        coords = ((-5.73, 1.75), (-5.75, 0.36), (5.73, 1.75), (5.75, 0.36))
        routes = [cue_route(x, y) for x, y in coords]
        labels = [T(word, 31, BLUE).move_to(p(x * 0.86, y + 0.46))
                  for (x, y), word in zip(coords, ("peers", "family", "culture", "media"))]
        self.at("social cues come")
        self.play(FadeOut(evidence), Create(routes[0]), run_time=1.18)
        self.play(MoveAlongPath(cue_token(routes[0]), routes[0], remover=True), run_time=1.57)
        self.at("peers family")
        self.play(FadeIn(labels[0]), Create(routes[1]), run_time=0.66)
        self.at("culture and media")
        self.play(LaggedStart(FadeIn(labels[1]), Create(routes[2]), FadeIn(labels[2]),
                              Create(routes[3]), FadeIn(labels[3]), lag_ratio=0.20), run_time=1.12)
        self.at("all send cues")
        self.play(LaggedStart(*(MoveAlongPath(cue_token(route), route, remover=True) for route in routes),
                              lag_ratio=0.16), run_time=1.37)
        goals = boxed_label("your goals", GOLD, size=31, pad=0.21).move_to(p(0, -2.38))
        self.at("your own goals")
        self.play(FadeIn(goals, shift=UP * 0.13), run_time=0.85)

        self.at("online likes")
        self.play(FadeOut(VGroup(*routes[:3], *labels)), run_time=0.33)
        heart = Polygon(p(-4.35, 0.47), p(-5.36, 1.46), p(-5.17, 1.99), p(-4.76, 2.13),
                        p(-4.35, 1.83), p(-3.94, 2.13), p(-3.53, 1.99), p(-3.34, 1.46),
                        stroke_width=0, fill_color=BLUE, fill_opacity=1)
        eye = VGroup(path([(0.97, 1.73), (1.6, 2.18), (2.0, 2.26), (2.4, 2.18), (3.03, 1.73)], BLUE, 7),
                     path([(0.97, 1.73), (1.6, 1.28), (2.0, 1.20), (2.4, 1.28), (3.03, 1.73)], BLUE, 7),
                     Dot(p(2.0, 1.73), radius=0.28, color=BLUE))
        trend = Arrow(p(3.88, 1.06), p(5.63, 2.21), buff=0, color=BLUE, stroke_width=11)
        self.play(ReplacementTransform(routes[3], heart), run_time=0.54)
        self.at("views and trends")
        self.play(Create(eye), run_time=0.55)
        self.play(GrowArrow(trend), run_time=0.55)
        self.at("a crowd speaking first")
        self.play(heart.animate.shift(p(0.73, -0.47)), eye.animate.shift(p(-0.54, -0.52)),
                  trend.animate.shift(p(-0.75, -0.59)), run_time=1.24)
        self.at("how can you tell")
        self.play(FadeOut(heart), FadeOut(eye), FadeOut(trend), FadeOut(goals), run_time=0.45)
        self.play(GrowFromCenter(question_mark(0, 1.22, GOLD, 103)), run_time=1.15)
        self.finish()


class S08PauseAndDecide(SpokenScene):
    def construct(self):
        learner = centered_student()
        question = question_mark(0, 1.22, GOLD, 103)
        self.add(stage.stage_floor(), learner, question, schematic())
        steps, labels = checklist(0)
        self.at("four step check")
        self.play(FadeOut(question), run_time=0.43)
        self.play(LaggedStart(Create(steps[0]), *(FadeIn(box, shift=RIGHT * 0.28)
                                                  for box in steps[1]), lag_ratio=0.22),
                  run_time=1.99)
        signals = arriving_cues()
        self.play(LaggedStart(*(Create(arc) for arc in signals), lag_ratio=0.2), run_time=1.15)
        self.at("pause for a few")
        self.play(steps[1][0].animate.set_stroke(TEXT).set_fill(TEXT),
                  signals.animate.shift(RIGHT * 0.25), run_time=0.44, rate_func=rush_from)
        self.play(FadeIn(labels[0]), run_time=0.42)
        self.at("before answering")
        self.play(FadeOut(signals), run_time=0.90)

        self.at("second form")
        note, check = notepad(2.63, -0.84, written=False)
        self.play(FadeIn(note, shift=LEFT * 0.72), steps[1][1].animate.set_stroke(GREEN).set_fill(GREEN),
                  run_time=1.26)
        self.at("answer privately")
        self.play(FadeIn(labels[1]), run_time=0.70)
        self.at("write it down")
        self.play(Create(check), note[1].animate.set_fill(NOTE_PAPER), run_time=1.25)
        self.at("now you have")
        baseline = T("your own answer", 31, GREEN).move_to(p(2.63, -2.24))
        self.play(FadeIn(baseline, shift=UP * 0.10), run_time=0.66)
        self.play(Indicate(note[0], color=GREEN, scale_factor=1.10), run_time=1.25)
        self.finish()


class S09NameAndWeigh(SpokenScene):
    def construct(self):
        steps, labels = checklist(2)
        learner = centered_student()
        note, check = notepad(2.63, -0.84)
        baseline = T("your own answer", 31, GREEN).move_to(p(2.63, -2.24))
        self.add(stage.stage_floor(), steps, labels[:2], learner, note, check, baseline, schematic())

        self.at("third")
        self.play(steps[1][2].animate.set_stroke(TEAL).set_fill(TEAL), FadeOut(baseline), run_time=0.48)
        self.play(FadeIn(labels[2]), run_time=0.42)
        clue = boxed_label("clues", TEAL, size=30).move_to(p(-4.65, 0.53))
        fit_in = boxed_label("fit in", RED, size=30).move_to(p(-4.65, -1.19))
        self.at("using others for")
        upper = path([(-2.01, 0.00), (-2.65, 0.36), (-3.30, 0.53)], TEAL, 7)
        self.play(Create(upper), run_time=0.67)
        self.play(FadeIn(clue), run_time=0.44)
        self.at("matching to fit")
        lower = path([(-2.01, -0.09), (-2.65, -0.85), (-3.30, -1.19)], RED, 7)
        self.play(Create(lower), FadeIn(fit_in), run_time=0.65)

        self.at("fourth weigh")
        self.play(FadeOut(VGroup(clue, fit_in, upper, lower, note, check, learner)),
                  steps[1][3].animate.set_stroke(GOLD).set_fill(GOLD), run_time=0.50)
        stand, moving, pivot = balance()
        self.play(GrowFromCenter(stand), FadeIn(moving), FadeIn(labels[3]), run_time=0.97)
        now = T("now", 33, GOLD).move_to(p(-3.17, -0.43))
        later = T("later", 33, GREEN).move_to(p(3.19, -0.43))
        self.at("outcomes for")
        self.play(FadeIn(now), FadeIn(later), Rotate(moving, 0.13, about_point=pivot), run_time=1.10)
        self.play(Rotate(moving, -0.23, about_point=pivot), run_time=1.26)

        self.at("checking first")
        self.play(FadeOut(VGroup(stand, moving, now, later)), run_time=0.54)
        self.play(FadeIn(learner), FadeIn(note), FadeIn(check), run_time=0.79)
        self.at("ignoring everyone")
        good_route = path([(-5.45, 0.52), (-2.31, 0.46), (1.03, 0.29), (2.73, -0.62)], GREEN, 6)
        pressure_route = path([(-5.45, -1.12), (-2.34, -1.62), (1.59, -2.19), (5.33, -2.22)], RED, 7)
        good = cue_token(good_route, radius=0.53, color=GREEN)
        pressure = VGroup(*(Arc(radius=radius, start_angle=-0.78, angle=1.56,
                                 arc_center=pressure_route.get_start(), color=RED, stroke_width=12)
                            for radius in (0.45, 0.71)))
        self.play(GrowFromCenter(good), Create(pressure), run_time=0.78)
        self.at("you can still adopt")
        self.play(MoveAlongPath(good, good_route), run_time=1.41)
        self.at("without copying blindly")
        self.play(MoveAlongPath(pressure, pressure_route), FadeOut(good, scale=0.4),
                  Indicate(note[0], color=GREEN, scale_factor=1.08), run_time=1.19)
        self.play(FadeOut(pressure), run_time=0.45)
        self.finish()


class S10FairTestAndHandoff(SpokenScene):
    def construct(self):
        floor, scope = stage.stage_floor(), schematic()
        steps, labels = checklist(4)
        learner, (note, check) = centered_student(), notepad(2.63, -0.84)
        self.add(floor, steps, labels, learner, note, check, scope)
        rooms = study_rooms()
        self.at("check peer cues")
        self.play(FadeOut(VGroup(steps, labels, learner, note, check)), run_time=0.53)
        self.play(Create(rooms.left_frame), Create(rooms.right_frame), run_time=0.79)
        self.at("fair tests")
        self.play(FadeIn(rooms.left_head), FadeIn(rooms.right_head), run_time=0.65)
        first = VGroup(*(stage.figure(0, -0.45, GOLD, scale=0.74).shift(p(dx, 0))
                         for dx in (-0.15, 0.15)))
        self.at("assign people by")
        die = chance_die()
        self.play(FadeIn(first), GrowFromCenter(die), run_time=0.31)
        self.play(Rotate(die, PI / 2),
                  *(person.animate.shift(p(x - dx - 1.68, -0.72))
                    for person, x, dx in zip(first, ROOM_X, (-0.15, 0.15))), run_time=1.09)
        self.at("keep the task")
        tasks = VGroup(*(small_task(x, 0.39) for x in ROOM_X))
        self.play(FadeOut(die), LaggedStart(*(GrowFromCenter(card) for card in tasks), lag_ratio=0.19),
                  run_time=1.10)
        self.at("repeat it across")
        second = VGroup(*(stage.figure(dx, -0.45, GOLD, scale=0.74) for dx in (-0.15, 0.15)))
        self.play(FadeIn(second), run_time=0.29)
        self.play(*(person.animate.shift(p(x - dx + 1.67, -0.72))
                    for person, x, dx in zip(second, ROOM_X, (-0.15, 0.15))), run_time=1.19)

        self.at("compare answers")
        self.play(FadeOut(tasks), FadeOut(first), FadeOut(second), run_time=0.43)
        answers = VGroup(*(plate(x, 0.03, 2.55, 2.02, PAPER, radius=0.15) for x in ROOM_X))
        self.play(LaggedStart(*(FadeIn(card, shift=UP * 0.41) for card in answers), lag_ratio=0.25),
                  run_time=1.35)
        self.at("next look at")
        crowd = study_rooms("crowd size: 1 to 15?", "cash bonus: ?")
        gauges = [preview_gauge(x) for x in ROOM_X]
        self.play(FadeOut(answers), run_time=0.39)
        self.play(swap(rooms.left_head, crowd.left_head), Create(gauges[0][0]),
                  FadeIn(gauges[0][1]), run_time=1.31)
        self.at("and cash bonuses")
        self.play(swap(rooms.right_head, crowd.right_head), Create(gauges[1][0]),
                  FadeIn(gauges[1][1]), run_time=1.39)

        self.at("checking evidence first")
        self.play(FadeOut(rooms.left_frame), FadeOut(rooms.right_frame),
                  FadeOut(crowd.left_head), FadeOut(crowd.right_head),
                  FadeOut(VGroup(*(part for gauge in gauges for part in gauge))), run_time=0.62)
        self.play(FadeIn(learner), FadeIn(VGroup(note, check), shift=LEFT * 0.45), run_time=0.87)
        self.at("social pull shifts")
        cues = arriving_cues()
        self.play(LaggedStart(*(Create(arc) for arc in cues), lag_ratio=0.25), run_time=1.22)
        self.finish()


class S11End(EndCard):
    LINE = "Group pull varies. Checking your evidence helps you decide independently."
