"""The study board carries two examples of what a group label can leave out.

Color map: AMBER (house GOLD) marks groups and their mean gaps, TEAL marks
people and individual scores, VIOLET marks settings, and TEXT labels the board.
The puzzle distributions are schematic Gaussians with common sigma = 1.
"""

from bp_parts import *
from bp_style import EndCard

AMBER = GOLD
VIOLET = "#A888E0"
PERSON_X = -2.45
CLUB_CENTER = (-1.28, 0.20, 0)
STUDENT_START = -4.18
STUDENT_BENCH = -0.95
QUESTION = "Would the gap\nchange?"
QUESTION_STYLE = {"y": 1.19, "size": 36, "left": 2.62, "max_w": 3.6, "color": TEXT}

SCORE_AXES = (-5.89, 1.72, -1.56, 2.44)
SCORE_RANGE = (-2.75, 2.75)
MEAN_A, MEAN_B = 0.10, -0.10
GAP_Y = -3.11
COVER_AXIS_LIFT = 2.75
STUDY_X = 4.38


def board_panel(width, height, center, color, fill=0.19, stroke=2.6):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.22,
        stroke_color=color, stroke_width=stroke,
        fill_color=color, fill_opacity=fill,
    ).move_to(center)


def tab(text, x, y, color=TEAL, width=None, height=0.71, size=28):
    box = None if width is None else (width, height)
    card = boxed_label(text, color=color, size=size, min_size=28, box=box, fill_opacity=0.22)
    card.label.set_color(TEXT)
    return card.move_to([x, y, 0])


def person_counter(x=PERSON_X, y=0.31, scale=1):
    """The same neutral counter is used for the dimensions and the club student."""
    shell = board_panel(3.55, 4.2, ORIGIN, TEAL, fill=0.27)
    head = Circle(radius=0.43, stroke_width=0, fill_color=TEAL, fill_opacity=0.94).move_to(UP * 0.60)
    shoulders = RoundedRectangle(
        width=1.73, height=0.88, corner_radius=0.42, stroke_width=0,
        fill_color=TEAL, fill_opacity=0.94,
    ).move_to(DOWN * 0.50)
    return VGroup(shell, head, shoulders).scale(scale).move_to([x, y, 0])


def group_outline():
    return board_panel(5.76, 5.42, [PERSON_X, 0.31, 0], AMBER, fill=0.13)


def setting_tile():
    return board_panel(2.82, 2.58, [3.10, 0.31, 0], VIOLET, fill=0.29)


def study_outline(tight=False):
    if tight:
        return board_panel(2.02, 2.44, [STUDENT_BENCH, -0.58, 0], AMBER, fill=0)
    return board_panel(8.72, 6.43, [-1.24, -0.32, 0], AMBER, fill=0)


def gaussian(x, mean):
    return np.exp(-0.5 * (x - mean) ** 2) / np.sqrt(2 * np.pi)


def scores():
    """One data-to-screen mapping for every puzzle beat, including the opening."""
    plot = Plot(SCORE_AXES, SCORE_RANGE, (0, 0.43), color=GREY, xlabel="Puzzle score", label_size=28)
    plot.xlabel.set_color(TEXT).set_x(0.60)
    return plot


def puzzle_card():
    return board_panel(8.26, 6.52, [-2.08, -0.20, 0], TEAL, fill=0.22).set_z_index(-2)


def axis_badge(plot):
    return board_panel(plot.xlabel.width + 0.40, 0.56, plot.xlabel.get_center(),
                       TEAL, fill=0.39, stroke=1.6).set_z_index(-1)


def score_cover(opened=False):
    """A closed sleeve with a hinged teal face, before the scores are shown."""
    back = board_panel(8.26, 2.86, [-2.08, -0.61, 0], TEAL, fill=0.28)
    face = board_panel(7.83, 2.48, [-2.08, -0.61, 0], TEAL, fill=0.44)
    if opened:
        face.stretch(0.89, 1, about_point=face.get_bottom()).shift(UP * 0.11)
    return VGroup(back, face)


def opening_board(narrow=False):
    frame = board_panel(10.06, 5.88, [-1.55, -0.12, 0], AMBER, fill=0.10)
    if narrow:
        frame.stretch(0.90, 0, about_point=frame.get_left()).set_fill(AMBER, opacity=0.25)
    return frame


def average_axis(plot):
    return plot.axes[0].copy().shift(UP * COVER_AXIS_LIFT)


def average_note():
    label = tab("Group averages", -2.08, 2.10, AMBER, width=4.63, height=0.79, size=32)
    label.box.set_fill(AMBER, opacity=0.53)
    return label


def mean_markers(plot):
    return VGroup(*[
        Dot([plot.pt(mu, 0)[0], SCORE_AXES[2], 0], radius=0.095,
            color=AMBER, stroke_width=1.5, stroke_color=BG)
        for mu in (MEAN_B, MEAN_A)
    ])


def curves(plot):
    solid = plot.curve(lambda x: gaussian(x, MEAN_A), color=TEAL, width=6)
    dashed = DashedVMobject(
        plot.curve(lambda x: gaussian(x, MEAN_B), color=TEAL, width=5),
        num_dashes=29, dashed_ratio=0.57,
    )
    return solid, dashed


def shared_scores(plot, opacity=0.44):
    """Shade the area under the smaller density, with no change to either curve."""
    left, right = plot.xr
    x_values = np.linspace(left, right, 161)
    top = [plot.pt(x, min(gaussian(x, MEAN_A), gaussian(x, MEAN_B))) for x in x_values]
    return Polygon(
        plot.pt(left, 0), *top, plot.pt(right, 0),
        stroke_width=0, fill_color=TEAL, fill_opacity=opacity,
    )


def spread_area(plot):
    """A single standard-deviation interval under the solid curve."""
    left, right = MEAN_A, MEAN_A + 1
    top = [plot.pt(x, gaussian(x, MEAN_A)) for x in np.linspace(left, right, 49)]
    return Polygon(plot.pt(left, 0), *top, plot.pt(right, 0),
                   stroke_width=0, fill_color=TEAL, fill_opacity=0.64)


def bracket(x1, x2, y, color):
    upright = UP * 0.105
    start, end = np.array([x1, y, 0]), np.array([x2, y, 0])
    return VGroup(
        Line(start, end, color=color, stroke_width=4),
        Line(start - upright, start + upright, color=color, stroke_width=4),
        Line(end - upright, end + upright, color=color, stroke_width=4),
    )


def gap_bracket(plot):
    return bracket(plot.pt(MEAN_B, 0)[0], plot.pt(MEAN_A, 0)[0], GAP_Y, AMBER)


def spread_bracket(plot):
    return bracket(plot.pt(MEAN_A, 0)[0], plot.pt(MEAN_A + 1, 0)[0], -2.36, TEAL)


def names(plot, y=-2.61):
    middle = plot.pt(0, 0)[0]
    labels = VGroup(tab("B", middle - 0.76, y, AMBER, 1.38, 0.55),
                    tab("A", middle + 0.76, y, AMBER, 1.38, 0.55))
    for label in labels:
        label.box.set_fill(AMBER, opacity=0.68)
    return labels


def puzzle_picture():
    plate = puzzle_card()
    plot = scores()
    solid, dashed = curves(plot)
    shade = shared_scores(plot)
    markers = mean_markers(plot)
    schematic = scope_tag("Schematic", size=28, color=TEXT).move_to([-4.82, 2.67, 0])
    # The shade is below the axes; the plots and markers stay at the same coordinates.
    return plate, plot, shade, solid, dashed, markers, schematic


def prediction_question(settled=True):
    panel = board_panel(3.84, 2.73, [4.38, 1.16, 0], AMBER, fill=0.44 if settled else 0.24)
    return VGroup(panel, question_card(QUESTION, **QUESTION_STYLE))


def prediction_board():
    plate, plot, shade, solid, dashed, markers, schematic = puzzle_picture()
    shade.set_fill(opacity=0.66)
    return VGroup(plate, shade, plot, solid, dashed, markers, schematic,
                  gap_bracket(plot), names(plot, y=-2.23))


def trait_comparison():
    """Two schematic effect sizes drawn with a common horizontal scale."""
    card = board_panel(3.89, 3.22, [STUDY_X, 0.34, 0], VIOLET, fill=0.26)
    title = T("Example gaps", 32).move_to([STUDY_X, 1.46, 0])
    units = T("Standard deviations", 28).move_to([STUDY_X, 0.94, 0])
    left = card.get_left()[0] + 0.38
    rows = []
    for number, gap, y in ((1, 0.20, 0.04), (2, 0.50, -0.87)):
        label = T(f"Trait {number}     {gap:.2f}", 28).move_to([left, y + 0.33, 0], aligned_edge=LEFT)
        rows.append(VGroup(label, bracket(left, left + 5 * gap, y - 0.12, AMBER)))
    return VGroup(VGroup(card, title, units), *rows)


def study_card():
    """The review card and its labelled mean effect size."""
    card = board_panel(4.12, 6.22, [STUDY_X, -0.23, 0], VIOLET, fill=0.26)
    heading = T("Zell et al., 2015", 34).move_to([STUDY_X, 2.39, 0])
    count_band = board_panel(3.67, 0.91, [STUDY_X, 1.49, 0], AMBER, fill=0.36)
    number = VGroup(count_band, T("386 comparisons", 32).move_to(count_band))
    group_band = board_panel(3.67, 0.71, [STUDY_X, 0.56, 0], VIOLET, fill=0.58)
    groups = VGroup(group_band, T("Males and females", 28).move_to(group_band))
    result_band = board_panel(3.67, 1.84, [STUDY_X, -0.92, 0], AMBER, fill=0.58)
    mean = T("Mean gap", 30).move_to([STUDY_X, -0.32, 0])
    value = T("0.21 standard\ndeviations", 28).move_to([STUDY_X, -0.98, 0])
    causes = board_panel(3.67, 1.00, [STUDY_X, -2.49, 0], VIOLET, fill=0.54)
    return VGroup(card, heading, number, groups, result_band, mean, value,
                  causes, T("Causes?", 30).move_to(causes))


def robot():
    """A single, non-gendered robot icon sits on the club's workbench."""
    face = board_panel(0.87, 0.57, [1.53, 0.48, 0], VIOLET, fill=0.54)
    eyes = VGroup(*[Dot([x, 0.49, 0], radius=0.051, color=TEXT) for x in (1.37, 1.69)])
    body = board_panel(1.12, 0.49, [1.53, -0.13, 0], VIOLET, fill=0.36)
    aerial = Line([1.53, 0.77, 0], [1.53, 0.96, 0], color=VIOLET, stroke_width=3.5)
    tip = Dot([1.53, 1.01, 0], radius=0.063, color=VIOLET)
    return VGroup(body, face, eyes, aerial, tip)


def robotics_club(student_x=STUDENT_BENCH):
    room = board_panel(8.18, 4.89, CLUB_CENTER, VIOLET, fill=0.28)
    doorway = board_panel(
        2.15, 3.18, [-4.10, -0.44, 0], VIOLET, fill=0.14,
    )
    bench = VGroup(
        board_panel(2.48, 0.24, [1.44, -0.53, 0], VIOLET, fill=0.66),
        *[Rectangle(width=0.22, height=0.92, fill_color=VIOLET, fill_opacity=0.60,
                    stroke_width=0).move_to([x, -1.11, 0]) for x in (0.49, 2.41)],
    )
    heading = T("Robotics club", 36).move_to([-1.20, 2.03, 0])
    student = person_counter(student_x, -0.56, 0.48)
    return room, doorway, bench, robot(), heading, student


def possible_barriers(close=False):
    left, right = (-3.43, 0.33) if close else (-4.02, 1.12)
    return VGroup(
        tab("Possible language\nbarrier", left, -2.85, VIOLET, 3.1, 0.91),
        tab("Possible gender\nstereotypes", right, -2.85, VIOLET, 3.1, 0.91),
    )


class S00Hook(SpokenScene):
    def construct(self):
        plot = scores()
        cover = score_cover()
        markers = mean_markers(plot).shift(UP * COVER_AXIS_LIFT)
        axis = average_axis(plot)
        frame = opening_board()
        question = question_card("What can two averages hide?", y=2.13, size=37, left=-5.83, color=TEXT)
        self.add(frame, cover, axis, markers)
        self.at("what can two")
        self.play(FadeIn(question, shift=UP * 0.14), run_time=1.50)
        self.at("a pattern in")
        self.play(Transform(frame, opening_board(narrow=True)), run_time=2.37)
        self.at("each marker shows")
        averages = average_note()
        self.play(swap(question, averages, run_time=1.84),
                  LaggedStart(*[marker.animate.scale(1.20) for marker in markers], lag_ratio=0.75),
                  run_time=1.84)
        self.at("to see what")
        self.play(cover[1].animate.stretch(0.96, 1, about_point=cover[1].get_bottom()), run_time=1.08)
        self.at("individual scores")
        self.play(Transform(cover, score_cover(opened=True)), run_time=1.15)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Separate Dimensions, Overlapping Curves"
    LESSON = "Culture, Diversity and Gender in Psychology"

    def construct(self):
        cover = score_cover(opened=True)
        axis = average_axis(scores())
        markers = mean_markers(scores()).shift(UP * COVER_AXIS_LIFT)
        for marker in markers:
            marker.scale(1.20)
        frame = opening_board(narrow=True)
        averages = average_note()
        title = fit(T(self.TITLE, size=48, font=TITLE_FONT), max_w=11.72).move_to([0, 2.92, 0])
        title_frame = board_panel(5.76, 4.86, [PERSON_X, 0.03, 0], AMBER, fill=0.13)
        title_counter = person_counter(y=0.02, scale=0.94)
        self.add(frame, cover, axis, markers, averages)
        self.play(
            Transform(frame, title_frame), ReplacementTransform(cover, title_counter),
            FadeOut(axis, shift=UP * 0.21), FadeOut(markers), FadeOut(averages),
            FadeIn(title), FadeIn(setting_tile(), shift=LEFT * 0.72), run_time=0.81,
        )
        self.wait(1.19)


class S02Dimensions(SpokenScene):
    def construct(self):
        frame, person = group_outline(), person_counter()
        tile = setting_tile()
        title_frame = board_panel(5.76, 4.86, [PERSON_X, 0.03, 0], AMBER, fill=0.13)
        title_counter = person_counter(y=0.02, scale=0.94)
        self.add(title_frame, title_counter, tile)
        self.at("consider what")
        self.play(ReplacementTransform(title_frame, frame), ReplacementTransform(title_counter, person),
                  FadeOut(tile, shift=RIGHT * 0.34), run_time=1.40)

        bio = tab("Biological sex", 2.78, 1.58, width=4.06, size=33)
        traits = [tab(word, 2.78, y, width=3.76) for word, y in
                  zip(("Chromosomes", "Hormones", "Anatomy"), (0.56, -0.43, -1.42))]
        self.at("biological sex")
        self.play(FadeIn(bio, shift=LEFT * 0.48), run_time=1.38)
        for phrase, icon in zip(("chromosomes", "hormones", "reproductive anatomy"), traits):
            self.at(phrase, lead=0.32)
            self.play(FadeIn(icon, shift=LEFT * 0.25), run_time=0.56)

        self.at("gender identity", lead=0.53)
        identity = tab("Gender identity", 2.78, 1.58, width=4.06, size=33)
        self.play(FadeOut(VGroup(*traits), shift=UP * 0.36), swap(bio, identity, run_time=0.83))
        self.at("internal sense")
        internal = tab("Gender identity", PERSON_X, -1.20, width=3.02, size=28)
        self.play(swap(identity, internal, run_time=1.20), person[0].animate.set_fill(TEAL, opacity=0.51))
        self.at("another gender")
        self.play(internal.box.animate.set_stroke(width=4.2),
                  person[0].animate.set_fill(TEAL, opacity=0.37), run_time=0.82)
        assigned = tab("Sex assigned at birth", 2.65, -1.28, AMBER, width=3.82)
        self.at("may or may not match")
        self.play(FadeIn(assigned, shift=LEFT * 0.49), run_time=1.04)
        self.at("assigned at birth", lead=-0.58)
        self.play(FadeOut(assigned, shift=RIGHT * 0.40), FadeOut(internal, shift=UP * 0.10),
                  person[0].animate.set_fill(TEAL, opacity=0.27), run_time=0.80)
        self.finish()


class S03Orientation(SpokenScene):
    def construct(self):
        frame, person = group_outline(), person_counter()
        self.add(frame, person)
        orientation = tab("Sexual orientation", 3.27, 1.61, width=5.43, size=34)
        fields = board_panel(5.43, 3.10, [3.27, -0.49, 0], TEAL, fill=0.21)
        romantic = tab("Romantic attraction", 3.27, 0.30, width=4.90)
        sexual = tab("Sexual attraction", 3.27, -1.23, width=4.90)
        self.at("sexual orientation")
        self.play(FadeIn(orientation, shift=LEFT * 0.63), run_time=1.48)
        self.at("lasting patterns")
        self.play(GrowFromEdge(fields, UP), run_time=1.05)
        self.at("romantic or", lead=0.25)
        self.play(FadeIn(romantic), run_time=0.66)
        self.at("sexual attraction")
        self.play(FadeIn(sexual), run_time=0.78)
        self.at("behavior and identity")
        self.play(orientation.box.animate.set_stroke(width=4.6), run_time=1.14)

        self.at("an asexual person")
        self.play(romantic.animate.set_y(0.56), sexual.animate.set_y(-0.96), run_time=0.92)
        self.at("little or no")
        little = T("Little or none", 30).move_to([3.27, -1.64, 0])
        self.play(FadeIn(little, shift=DOWN * 0.18), run_time=0.83)
        self.at("may still want")
        want = T("May want a relationship", 30).move_to([3.27, -0.14, 0])
        self.play(FadeIn(want, shift=DOWN * 0.18), run_time=1.42)

        self.at("knowing one dimension")
        self.play(FadeOut(VGroup(romantic, sexual, fields, little, want), shift=UP * 0.28),
                  frame.animate.stretch(0.91, 1, about_point=frame.get_top()), run_time=0.55)
        separate = VGroup(*[
            tab(label, x, -2.65, width=3.62)
            for label, x in (("Biological sex", -4.13), ("Gender identity", 0.0), ("Sexual orientation", 4.13))
        ])
        self.play(ReplacementTransform(orientation, separate[2]),
                  FadeIn(separate[0], shift=RIGHT * 0.53), FadeIn(separate[1], shift=DOWN * 0.31),
                  run_time=0.83)
        self.at("the others open")
        values = VGroup(*[
            Line([x - 0.94, -3.36, 0], [x + 0.94, -3.36, 0], color=TEAL, stroke_width=3.4)
            for x in (-4.13, 0)
        ])
        asexual = T("Asexual", 36).move_to([4.13, -3.36, 0])
        self.play(*[GrowFromCenter(line) for line in values], FadeIn(asexual), run_time=0.50)
        self.finish()


class S04Context(SpokenScene):
    def construct(self):
        room, doorway, bench, machine, heading, student = robotics_club(STUDENT_START)
        outline = group_outline()
        outline.stretch(0.91, 1, about_point=outline.get_top())
        tile = setting_tile()
        counter = person_counter()
        self.add(outline, counter, tile)
        self.at("wider social context", lead=0.8)
        self.play(ReplacementTransform(tile, room), FadeOut(outline),
                  ReplacementTransform(counter, student), run_time=2.34)

        girl = tab("Girl", 4.66, -1.06, width=3.44)
        learning = tab("Learning English", 4.66, -2.04, width=3.44)
        self.at("a girl")
        self.play(FadeIn(girl, shift=LEFT * 0.35), run_time=0.58)
        self.at("learning english")
        self.play(FadeIn(learning, shift=LEFT * 0.35), run_time=0.66)

        self.at("she joins")
        self.play(Create(doorway), FadeIn(bench, shift=UP * 0.20), FadeIn(machine, shift=UP * 0.20),
                  run_time=0.96)
        self.at("robotics club")
        self.play(FadeIn(heading), student.animate.shift(RIGHT * 1.11), run_time=1.04)

        self.at("language barriers", lead=0.42)
        barriers = possible_barriers()
        self.play(swap(learning, barriers[0], run_time=1.26), student.animate.shift(RIGHT * 1.00))
        self.at("gender stereotypes", lead=0.35)
        self.play(swap(girl, barriers[1], run_time=1.43),
                  student.animate.set_x(STUDENT_BENCH))
        self.finish()


class S05Idea(SpokenScene):
    def construct(self):
        club = robotics_club()
        barriers = possible_barriers()
        self.add(*club, barriers)
        self.at("a group label")
        partial = study_outline(tight=True)
        self.play(Create(partial), run_time=2.42)
        self.at("settings can favor")
        people = VGroup(*[person_counter(x, 0.53, 0.37) for x in (3.84, 5.37)])
        setting = board_panel(3.17, 2.04, [4.60, 0.53, 0], VIOLET, fill=0.28)
        self.play(FadeOut(partial), GrowFromEdge(setting, LEFT), run_time=0.92)
        self.play(FadeIn(people, shift=LEFT * 0.32), run_time=0.72)
        self.at("unearned advantages")
        advantage = tab("Unearned\nadvantage", 4.60, -1.18, VIOLET, width=3.31, height=0.96)
        self.play(FadeIn(advantage, shift=UP * 0.27), run_time=0.92)
        self.at("called privilege")
        privilege = tab("Privilege", 4.60, -1.18, VIOLET, width=3.31, height=0.96)
        self.play(swap(advantage, privilege, run_time=0.87))
        self.at("studying how", lead=0.38)
        self.play(FadeOut(VGroup(setting, people, privilege), shift=RIGHT * 0.18), run_time=0.61)
        self.at("overlapping identities")
        closed = possible_barriers(close=True)
        self.play(Transform(barriers[0], closed[0]), Transform(barriers[1], closed[1]),
                  run_time=1.72)
        self.at("shape experiences")
        scope = study_outline()
        self.play(Create(scope), club[0].animate.set_fill(VIOLET, opacity=0.42), run_time=2.35)
        self.at("intersectionality", lead=0.36)
        self.play(FadeIn(T("Intersectionality", 35).move_to([-1.24, 3.37, 0]), shift=UP * 0.12),
                  run_time=0.94)
        self.finish()


class S06Scores(SpokenScene):
    def construct(self):
        room, doorway, bench, machine, heading, student = robotics_club()
        room.set_fill(VIOLET, opacity=0.42)
        club_scope = study_outline()
        closing = T("Intersectionality", 35).move_to([-1.24, 3.37, 0])
        old = VGroup(doorway, machine, heading, student, possible_barriers(close=True), club_scope, closing)
        self.add(room, bench, old)
        self.at("group labels")
        cover = score_cover()
        self.play(FadeOut(old), run_time=0.62)
        self.play(ReplacementTransform(VGroup(room, bench), cover), run_time=1.74)

        plate, plot, shade, solid, dashed, markers, schematic = puzzle_picture()
        puzzle = tab("Timed logic puzzle", STUDY_X, 0.20, TEAL, width=3.58, size=31)
        self.at("two teams")
        teams = names(plot, y=1.78)
        opening_axis = average_axis(plot)
        markers.shift(UP * COVER_AXIS_LIFT)
        self.play(Create(opening_axis), FadeIn(teams, shift=UP * 0.24), run_time=1.03)
        self.at("timed logic puzzle")
        self.play(FadeIn(puzzle, shift=LEFT * 0.4), run_time=0.98)
        self.at("averages slightly higher", lead=0.46)
        self.play(GrowFromPoint(markers[0], markers[0].get_center()), run_time=0.48)
        self.play(GrowFromPoint(markers[1], markers[1].get_center()), run_time=0.66)
        self.at("the curves", lead=0.77)
        self.add(plate)
        plate.set_z_index(-1)
        self.play(FadeOut(teams), run_time=0.27)
        self.play(FadeOut(cover), FadeOut(puzzle), FadeIn(schematic),
                  ReplacementTransform(opening_axis, plot.axes[0]),
                  markers.animate.shift(DOWN * COVER_AXIS_LIFT), run_time=0.68)
        self.add(plot.axes[1], plot.xlabel)
        self.play(Create(solid), FadeIn(names(plot)), run_time=1.37)
        self.at("similar shapes", lead=0.1)
        self.play(LaggedStart(*[Create(dash) for dash in dashed], lag_ratio=0.16),
                  run_time=2.05)
        self.at("curves overlap", lead=0.66)
        shade.set_z_index(-0.5)
        self.play(FadeIn(shade), run_time=0.98)
        self.finish()


class S07EffectSize(SpokenScene):
    def construct(self):
        plate, plot, shade, solid, dashed, markers, schematic = puzzle_picture()
        teams = names(plot)
        self.add(plate, shade, plot, solid, dashed, markers, schematic, teams)
        self.at("a standard deviation")
        self.play(FadeOut(teams, shift=DOWN * 0.14), run_time=0.66)
        self.at("typical spread", lead=0.42)
        spread = spread_bracket(plot)
        interval = spread_area(plot)
        self.play(Create(spread), FadeIn(interval), run_time=1.30)

        self.at("divide the gap")
        base = board_panel(3.89, 3.22, [STUDY_X, 0.34, 0], VIOLET, fill=0.22)
        top = T("Gap between\naverages", 28).move_to([STUDY_X, 0.64, 0])
        rule = Line([2.80, 0.13, 0], [5.96, 0.13, 0], color=TEXT, stroke_width=2.5)
        bottom = T("Standard deviation", 28).move_to([STUDY_X, -0.27, 0])
        result = tab("Effect size", STUDY_X, 1.45, TEAL, width=3.56, size=34)
        result.box.set_fill(TEAL, opacity=0.51)
        self.play(FadeIn(base), FadeIn(top, shift=UP * 0.12), run_time=1.05)
        self.at("by that spread")
        self.play(GrowFromCenter(rule), FadeIn(bottom), run_time=0.97)
        self.at("effect size")
        self.play(FadeIn(result), FadeOut(interval), run_time=0.96)

        self.at("10 points")
        ten = T("10 points (schematic)", 28).move_to([0.03, -2.77, 0])
        self.play(FadeIn(ten), spread.animate.set_stroke(width=5), run_time=0.93)
        self.at("the gap is 2")
        gap = gap_bracket(plot)
        two = T("2 points", 28).move_to([-3.44, GAP_Y, 0])
        self.play(Create(gap), FadeIn(two, shift=LEFT * 0.15), run_time=0.93)

        self.at("2 divided by", lead=0.45)
        self.play(FadeOut(VGroup(top, rule, bottom)), run_time=0.28)
        numerator = M("2", 31, TEXT).move_to([3.05, 0.16, 0])
        denominator = M("÷ 10", 31).move_to([3.83, 0.16, 0])
        value = M("= 0.20", 31).move_to([5.27, 0.16, 0])
        self.play(FadeIn(numerator), run_time=0.43)
        self.at("by 10 gives", lead=0.18)
        self.play(FadeIn(denominator), run_time=0.25)
        self.at("gives 0", lead=0.34)
        self.play(FadeIn(value), run_time=0.17)
        self.finish()


class S08Predict(SpokenScene):
    def construct(self):
        plate, plot, shade, solid, dashed, markers, schematic = puzzle_picture()
        gap = gap_bracket(plot)
        heading = tab("Effect size", STUDY_X, 1.45, TEAL, width=3.56, size=34)
        heading.box.set_fill(TEAL, opacity=0.51)
        old = VGroup(
            board_panel(3.89, 3.22, [STUDY_X, 0.34, 0], VIOLET, fill=0.22),
            heading,
            M("2", 31, TEXT).move_to([3.05, 0.16, 0]),
            M("÷ 10", 31).move_to([3.83, 0.16, 0]),
            M("= 0.20", 31).move_to([5.27, 0.16, 0]),
            spread_bracket(plot).set_stroke(width=5),
            T("10 points (schematic)", 28).move_to([0.03, -2.77, 0]),
            T("2 points", 28).move_to([-3.44, GAP_Y, 0]),
        )
        self.add(plate, shade, plot, solid, dashed, markers, schematic, gap, old)
        self.at("keep that gap")
        self.play(FadeOut(old, shift=RIGHT * 0.16), run_time=1.20)
        labels = names(plot)
        self.play(FadeIn(labels, shift=UP * 0.18), run_time=0.92)
        self.at("simply trade names", lead=0.35)
        self.play(labels.animate.set_y(-2.39), run_time=1.35)
        self.at("each player keeps")
        self.play(labels.animate.set_y(-2.23), shade.animate.set_fill(opacity=0.66), run_time=1.58)
        self.at("would swapping")
        panel, q = prediction_question(settled=False)
        self.play(FadeIn(panel, shift=UP * 0.20), FadeIn(q, shift=UP * 0.18), run_time=1.45)
        self.at("size of the gap", lead=0.05)
        self.play(*[end.animate.set_stroke(width=6.0) for end in gap[1:]], run_time=0.98)
        self.at("of the gap", lead=-1.29)
        self.play(panel.animate.set_fill(AMBER, opacity=0.44),
                  *[end.animate.set_stroke(width=4) for end in gap[1:]],
                  run_time=0.18, rate_func=linear)
        self.finish()


class S09PredictPause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_STYLE

    def construct(self):
        self.add(prediction_board(), prediction_question())
        self.wait(self.narration_s)


class S10PredictAnswer(SpokenScene):
    def construct(self):
        board = prediction_board()
        plot = board[2]
        labels = board[-1]
        q = prediction_question()
        self.add(board, q)
        self.at("stays the same", lead=0.62)
        self.play(FadeOut(q), labels[0].animate.set_y(-2.58), labels[1].animate.set_y(-1.92), run_time=0.53)
        self.play(labels[0].animate.set_x(labels[1].get_x()),
                  labels[1].animate.set_x(names(plot)[0].get_x()), run_time=1.03)
        self.play(*[label.animate.set_y(-2.23) for label in labels], run_time=0.62)

        self.at("set the averages", lead=0.4)
        self.play(*[marker.animate.scale(1.16) for marker in board[5]],
                  board[1].animate.set_fill(opacity=0.44), run_time=1.04)
        self.at("whichever team")
        self.play(FadeOut(labels, shift=UP * 0.11), run_time=1.13)
        self.at("gap in standard deviations", lead=0.44)
        spread = spread_bracket(plot)
        interval = spread_area(plot)
        self.play(Create(spread), FadeIn(interval), run_time=1.69)
        self.at("absolute effect size")
        measure = T("Absolute effect size", 28).next_to(board[-2], RIGHT, buff=0.28)
        self.play(FadeIn(measure), FadeOut(interval), run_time=0.58)
        self.at("compare gaps", lead=0.43)
        comparison = trait_comparison()
        puzzle_value = T("0.20", 31).move_to([-0.95, GAP_Y, 0])
        self.play(swap(measure, puzzle_value, run_time=0.27), FadeOut(spread), FadeIn(comparison[0]),
                  run_time=0.27)
        self.play(LaggedStart(*[
            AnimationGroup(FadeIn(label), GrowFromEdge(bar, LEFT))
            for label, bar in comparison[1:]
        ], lag_ratio=0.24), run_time=0.34)
        self.at("different traits")
        self.play(FadeIn(axis_badge(plot)), run_time=0.44)
        self.finish()


class S11Evidence(SpokenScene):
    def construct(self):
        plate, plot, shade, solid, dashed, markers, schematic = puzzle_picture()
        for marker in markers:
            marker.scale(1.16)
        axis_label = axis_badge(plot)
        puzzle_gap = gap_bracket(plot)
        puzzle_value = T("0.20", 31).move_to([-0.95, GAP_Y, 0])
        comparison = trait_comparison()
        self.add(plate, shade, axis_label, plot, solid, dashed, markers, schematic,
                 puzzle_gap, puzzle_value, comparison)

        card, heading, number, groups, result_band, mean, value, causes, prompt = study_card()
        self.at("a large review")
        self.play(FadeOut(comparison), FadeOut(puzzle_gap), FadeOut(puzzle_value), run_time=0.34)
        self.play(GrowFromEdge(card, LEFT), run_time=1.59)
        self.play(FadeIn(heading, shift=UP * 0.12), run_time=0.80)

        self.at("386 psychological comparisons")
        self.play(FadeIn(number, shift=UP * 0.12), run_time=1.58)
        self.at("males and females")
        self.play(FadeIn(groups, shift=UP * 0.12), run_time=1.68)

        self.at("average absolute effect size", lead=0.29)
        result_band.set_fill(AMBER, opacity=0.32)
        self.play(FadeIn(result_band), FadeIn(mean), FadeIn(value), run_time=0.34)
        self.at("was 0", lead=-0.43)
        self.play(result_band.animate.set_fill(AMBER, opacity=0.58), run_time=0.70)

        self.at("that's close")
        unit = plot.pt(1, 0)[0] - plot.pt(0, 0)[0]
        study_gap = bracket(STUDY_X - 0.105 * unit, STUDY_X + 0.105 * unit, -1.58, AMBER)
        self.play(GrowFromCenter(study_gap), FadeIn(puzzle_gap), FadeIn(puzzle_value), run_time=0.39)
        tips = VGroup(*[
            Dot(end.get_center(), radius=0.11, color=AMBER)
            for b in (puzzle_gap, study_gap) for end in b[1:]
        ])
        self.play(FadeIn(tips), run_time=0.22)
        self.at("though a few", lead=0.38)
        self.play(FadeOut(tips), FadeOut(study_gap), FadeOut(puzzle_gap), FadeOut(puzzle_value),
                  run_time=0.34)

        self.at("a few gaps")
        sample_band = board_panel(3.67, 1.00, [STUDY_X, -2.49, 0], AMBER, fill=0.30)
        examples = VGroup(*[
            bracket(STUDY_X + center - width * unit / 2, STUDY_X + center + width * unit / 2,
                    sample_band.get_y(), AMBER).set_opacity(0.86)
            for center, width in ((-1.40, 0.10), (-0.49, 0.50), (0.90, 0.82))
        ])
        self.play(FadeIn(sample_band), LaggedStart(*[GrowFromCenter(b) for b in examples], lag_ratio=0.26),
                  run_time=1.39)
        self.at("review measured gaps")
        self.play(FadeOut(VGroup(sample_band, examples)), run_time=0.64)
        self.at("their causes open", lead=0.64)
        self.play(GrowFromEdge(causes, UP), run_time=0.68)
        self.play(FadeIn(prompt), run_time=0.53)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        plate, plot, shade, solid, dashed, markers, schematic = puzzle_picture()
        axis_label = axis_badge(plot)
        study = study_card()
        for marker in markers:
            marker.scale(1.16)
        self.add(plate, shade, axis_label, plot, solid, dashed, markers, schematic, study)
        self.at("averages can hide")
        brighter = shared_scores(plot, opacity=0.68)
        self.play(Transform(shade, brighter), FadeOut(study, shift=RIGHT * 0.12),
                  run_time=1.48)
        self.at("individual scores overlap", lead=0.3)
        trace = plot.curve(lambda x: min(gaussian(x, MEAN_A), gaussian(x, MEAN_B)),
                           color=TEAL, width=9)
        self.play(Create(trace), run_time=1.09)
        self.play(FadeOut(trace), run_time=0.43)

        room, doorway, bench, machine, heading, student = robotics_club()
        barriers = possible_barriers(close=True)
        self.at("at the robotics club", lead=0.78)
        self.play(FadeOut(VGroup(shade, axis_label, plot, solid, dashed, markers, schematic)), run_time=0.48)
        self.play(ReplacementTransform(plate, room), run_time=0.77)
        self.play(FadeIn(VGroup(doorway, bench, machine, heading, student)), run_time=0.78)
        self.at("a single label misses")
        partial = study_outline(tight=True)
        self.play(Create(partial), run_time=0.99)
        self.at("student might face")
        self.play(FadeIn(barriers, shift=UP * 0.24), run_time=1.23)

        self.at("look at the individual scores")
        self.play(barriers[0].box.animate.set_stroke(width=4),
                  barriers[1].box.animate.set_stroke(width=4), run_time=1.42)
        self.at("the circumstances")
        self.play(FadeOut(partial), Create(study_outline()), run_time=2.23)
        self.finish()


class S13End(EndCard):
    LINE = "Group labels can hide individual differences and barriers."
