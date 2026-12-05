"""Self-Beliefs and Identity Formation, staged at a shared campus table."""

import os

from bp_parts import *
from bp_style import EndCard

# BLUE: personal beliefs. GOLD: commitments. TEAL: group membership.
# VIOLET: social input. WHITE: documents and text. Neutrals: the campus table.
VIOLET = "#A888E0"
TABLE = "#394350"
RIM = "#1E2733"
PAPER = "#293747"
PAPER_EDGE = "#A4B4CB"
BLUE_CARD = "#203B4F"
GOLD_CARD = "#443924"
VIOLET_CARD = "#372E4B"
SKIN_LEFT = "#C68B70"
SKIN_RIGHT = "#ECC0A2"
CLOTH_LEFT = "#8492A4"
CLOTH_RIGHT = "#ABB6C5"
HAIR = "#222632"


def tile(x, y, width, height, fill, edge=None, radius=0.19):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        fill_color=fill, fill_opacity=1,
        stroke_color=edge or fill, stroke_width=2.2 if edge else 0,
    ).move_to([x, y, 0])


def label(text, x, y, size=34, color=WHITE, **kwargs):
    return T(text, size=size, color=color, **kwargs).move_to([x, y, 0])


def tab(text, x, y, color=BLUE, size=34, box=None):
    chip = boxed_label(
        text, color=color, size=size, box=box, min_size=28,
        pad=0.24, fill_opacity=0.20,
    )
    chip.label.set_color(WHITE)
    return chip.move_to([x, y, 0])


def segment(start, end, color=PAPER_EDGE, width=3):
    return Line([*start, 0], [*end, 0], color=color, stroke_width=width)


def student(x, y, skin, clothing, bun=False):
    """A reader seen across the table, with the hands animated separately."""
    torso = tile(x, y - 0.95, 2.95, 2.05, clothing, radius=0.55)
    neck = tile(x, y - 0.14, 0.40, 0.76, skin)
    hair = Ellipse(width=1.45, height=1.55, fill_color=HAIR, fill_opacity=1, stroke_width=0)
    hair.move_to([x, y + 0.53, 0])
    face = Ellipse(width=1.00, height=1.18, fill_color=skin, fill_opacity=1, stroke_width=0)
    face.move_to([x, y + 0.46, 0])
    fringe = ArcBetweenPoints(
        [x - 0.43, y + 0.68, 0], [x + 0.48, y + 0.79, 0], angle=-1.3,
        color=HAIR, stroke_width=9,
    )
    eyes = VGroup(*(Dot([x + o, y + 0.45, 0], radius=0.047, color=HAIR) for o in (-0.19, 0.19)))
    mouth = segment((x - 0.09, y + 0.18), (x + 0.09, y + 0.18), HAIR, 2.4)
    crest = Dot([x + 0.54, y + 1.13, 0], radius=0.27, color=HAIR) if bun else VGroup()
    return VGroup(torso, neck, crest, hair, face, fringe, eyes, mouth)


def tabletop(wide=False):
    """Two framings of the same rounded tabletop, with a visible front rim."""
    w, h, y, radius = (12.85, 4.30, -1.44, 0.65) if wide else (12.76, 6.68, -0.12, 0.52)
    return VGroup(
        tile(0, y - 0.17, w, h, RIM, radius=radius),
        tile(0, y, w, h, TABLE, radius=radius),
    )


def sleeve(left, x, y):
    skin, cloth = (SKIN_LEFT, CLOTH_LEFT) if left else (SKIN_RIGHT, CLOTH_RIGHT)
    start = (-2.16, 0.96) if left else (4.53, 0.96)
    elbow = (-1.47, -0.04) if left else (5.48, -0.04)
    outer = VMobject(color=cloth, stroke_width=28).set_points_as_corners(
        [[*start, 0], [*elbow, 0], [x, y, 0]]
    )
    return VGroup(outer, Dot([x, y, 0], radius=0.19, color=skin))


def printout(x, y, width=3.0, height=2.4, heading=None):
    page = tile(x, y, width, height, PAPER, PAPER_EDGE)
    # The printout has ruled writing space and contains no equation or score.
    marks = VGroup(
        segment((x - width * 0.33, y - height * 0.17),
                (x + width * 0.33, y - height * 0.17)),
        segment((x - width * 0.33, y - height * 0.32),
                (x + width * 0.14, y - height * 0.32), width=2),
    )
    title = label(heading, x, y + height * 0.22, size=36) if heading else VGroup()
    return VGroup(page, marks, title)


def worth_card(x, y, wide=False):
    w, h = (2.95, 2.18) if wide else (4.04, 2.36)
    return VGroup(
        tile(x, y, w, h, BLUE_CARD, BLUE),
        label("I feel worthy", x, y, size=32 if wide else 40, color=BLUE, weight=BOLD),
    )


def opening_table(with_worth=False):
    left, right = -3.32, 3.32
    table = VGroup(
        student(left, 1.90, SKIN_LEFT, CLOTH_LEFT),
        student(right, 1.90, SKIN_RIGHT, CLOTH_RIGHT, bun=True),
        tabletop(wide=True),
    )
    exams = VGroup(*(printout(x, -0.98, heading="Failed") for x in (left, right)))
    cards = VGroup(*(worth_card(x, -0.98, wide=True) for x in (left, right)))
    hands = VGroup(sleeve(True, -1.15, -0.85), sleeve(False, 4.91, -0.85))
    practice_x = left if with_worth else -0.93
    practice = printout(practice_x, -2.74, width=2.98, height=1.13)
    chemistry = tile(right, -2.77, 3.56, 1.36, "#8292A7", WHITE)
    return table, hands, cards if with_worth else exams, practice, chemistry


def self_view_folder(center=(0, 0.10)):
    x, y = center
    left = tile(x - 2.28, y, 4.44, 4.94, "#294454", BLUE)
    right = tile(x + 2.28, y, 4.44, 4.94, "#233645", BLUE)
    spine = tile(x, y, 0.13, 4.73, "#162D3A", radius=0.06)
    return VGroup(left, right, spine)


def identities():
    return (
        tab("Patient", -2.25, 0.19, BLUE, size=38, box=(3.45, 1.47)),
        tab("Rower", 2.25, 0.19, TEAL, size=38, box=(3.45, 1.47)),
    )


def pencil(x, y, direction=0):
    """Points left before rotation. Position is the tip, so it can trace writing."""
    body = Polygon(
        [0.19, -0.088, 0], [1.11, -0.088, 0], [1.11, 0.088, 0], [0.19, 0.088, 0],
        fill_color="#C4AE8C", fill_opacity=1, stroke_width=0,
    )
    tip = Polygon(
        ORIGIN, [0.19, -0.088, 0], [0.19, 0.088, 0],
        fill_color=WHITE, fill_opacity=1, stroke_width=0,
    )
    cap = tile(1.17, 0, 0.14, 0.18, "#E2B8A4", radius=0.038)
    return VGroup(body, tip, cap).rotate(direction, about_point=ORIGIN).shift([x, y, 0])


def practice_sheet():
    page = tile(-2.48, 0.75, 5.25, 3.60, PAPER, PAPER_EDGE)
    line = segment((-4.48, -0.48), (-1.04, -0.48), WHITE, 3)
    clock = VGroup(
        Circle(radius=0.49, color=WHITE, stroke_width=3),
        segment((0, 0.02), (0, 0.29), WHITE, 3),
        segment((0, 0.02), (0.22, -0.13), WHITE, 3),
    ).move_to([-1.15, 1.68, 0])
    return page, line, clock


def study_strip():
    return tab("Study habits matter", 3.03, 0.97, BLUE, size=34, box=(4.72, 0.99))


def choice_question():
    question = question_card("Which belief is low?", y=-1.62, size=38, color=WHITE)
    question.question.set_x(0)
    option_y = -2.60
    options = VGroup(
        tab("Self-efficacy", -2.38, option_y, box=(4.10, 0.86)),
        tab("Locus of control", 2.38, option_y, box=(4.10, 0.86)),
    )
    for option in options:
        option.box.set_fill("#193044", opacity=1)
    return question, options


def paused_pencil():
    return pencil(-3.60, -0.14, 0.30)


def confidence_documents():
    left = printout(-3.63, 0.97, width=4.58, height=3.24, heading="Coursework\nconfidence")
    left[0].set_fill(BLUE_CARD).set_stroke(BLUE)
    left[2].set_color(BLUE)
    right = printout(3.63, 0.97, width=4.58, height=3.24, heading="College grades")
    return left, right


GRID_X = 0.42
GRID_Y = 0.33
CELL_W = 4.82
CELL_H = 2.05
CAREER_ROW_DROP = 0.48


def identity_grid():
    centers = {
        "Diffusion": (GRID_X - CELL_W / 2, GRID_Y - CELL_H / 2),
        "Foreclosure": (GRID_X - CELL_W / 2, GRID_Y + CELL_H / 2),
        "Moratorium": (GRID_X + CELL_W / 2, GRID_Y - CELL_H / 2),
        "Achievement": (GRID_X + CELL_W / 2, GRID_Y + CELL_H / 2),
    }
    cells = {
        name: tile(x, y, CELL_W - 0.08, CELL_H - 0.08, GOLD_CARD, "#9B824E", radius=0.15)
        for name, (x, y) in centers.items()
    }
    explore = label("Exploration: low to high", GRID_X, -2.42, size=33)
    commit = label("Commitment: low to high", -5.12, GRID_Y, size=32).rotate(PI / 2)
    tag = scope_tag("Schematic", size=28, color=WHITE).move_to([4.24, -3.04, 0])
    return cells, centers, explore, commit, tag


def status_label(name, centers):
    x, y = centers[name]
    return label(name, x, y, size=39, color=GOLD, weight=BOLD)


def same_career():
    return tab("Same career choice", GRID_X, 2.57, GOLD, size=35, box=(9.45, 0.80))


class S00Hook(SpokenScene):
    def construct(self):
        table, hands, exams, practice, chemistry = opening_table()
        self.add(table, practice, chemistry, exams, hands)
        self.at("why does only", lead=0.54)
        self.play(
            Transform(hands[0], sleeve(True, -0.98, -2.47)),
            Transform(hands[1], sleeve(False, 4.70, -2.67)),
            chemistry.animate.stretch(0.78, 1, about_edge=DOWN),
            run_time=1.30,
        )
        _, _, cards, _, _ = opening_table(with_worth=True)
        self.at("feel good", lead=0.69)
        self.play(swap(exams, cards, run_time=1.28))
        self.at("one pulls", lead=0.23)
        self.play(
            practice.animate.shift(LEFT * 2.39 + UP * 0.10),
            Transform(hands[0], sleeve(True, -1.54, -2.42)),
            run_time=0.77,
        )
        self.at("the other drops", lead=0.14)
        self.play(
            chemistry.animate.stretch(0.32, 1, about_edge=DOWN).set_fill("#4C5B6E"),
            Transform(hands[1], sleeve(False, 4.84, -2.78)),
            run_time=0.29,
        )
        self.at("their different reactions", lead=0.50)
        self.play(
            practice.animate.shift(UP * 0.25),
            chemistry.animate.shift(RIGHT * 1.05),
            Transform(hands[1], sleeve(False, 5.76, -2.77)),
            run_time=0.64,
        )
        self.finish()


class S01Title(TitleCard):
    TITLE = "Self-Beliefs and Identity Formation"
    LESSON = "Self-Concept, Identity Formation and Social Identity"

    def construct(self):
        table = tabletop()
        page = printout(0, -0.42, width=7.8, height=4.45)
        cover = tile(0, -0.42, 7.8, 4.45, BLUE_CARD, BLUE)
        title = label(self.TITLE, 0, 2.49, size=44, font=TITLE_FONT)
        self.add(table, page, cover)
        self.play(
            cover.animate.stretch(0.024, 1, about_edge=DOWN),
            FadeIn(title, shift=UP * 0.12),
            run_time=0.82,
        )
        self.wait(0.85)
        self.play(FadeOut(title), run_time=0.27)


class S02WhoAndWorth(SpokenScene):
    def construct(self):
        self.add(tabletop())
        folder = self_view_folder()
        closed = folder[0].copy().move_to(folder[1])
        self.add(folder[1], folder[2], closed)
        self.at("your self", lead=0)
        self.play(
            Transform(closed, folder[0], path_arc=-0.65),
            run_time=2.3,
        )
        name = label("Self-concept", 0, 2.96, size=38, weight=BOLD)
        self.play(FadeIn(name), run_time=0.6)
        patient, rower = identities()
        self.at("patient or", lead=1.05)
        self.play(FadeIn(patient, shift=UP * 0.76), run_time=0.82)
        self.at("a rower", lead=0.63)
        self.play(FadeIn(rower, shift=UP * 0.76), run_time=0.66)
        self.at("one part", lead=0.33)
        self.play(FadeOut(VGroup(patient, rower)), run_time=0.38)
        worth = worth_card(-2.24, 0.25)
        esteem = label("Self-esteem", -2.24, -1.66, size=33)
        self.play(FadeIn(worth, shift=UP * 0.50), run_time=1.05)
        self.at("overall judgment", lead=0.42)
        self.play(FadeIn(esteem), run_time=0.52)
        self.at("of your worth", lead=0.22)
        self.play(worth[0].animate.set_fill("#285572"), run_time=0.49)
        self.at("a failed exam", lead=0.21)
        exam = printout(2.52, 0.26, width=3.12, height=2.52, heading="Failed")
        self.add(exam.shift(RIGHT * 1.9))
        self.play(exam.animate.shift(LEFT * 1.9), run_time=0.72)
        self.finish()


class S03CapabilityAndControl(SpokenScene):
    def construct(self):
        self.add(tabletop())
        folder = self_view_folder()
        worth = worth_card(-2.24, 0.25)
        worth[0].set_fill("#285572")
        exam = printout(2.52, 0.26, width=3.12, height=2.52, heading="Failed")
        self.add(folder, worth, exam)
        page, blank, clock = practice_sheet()
        pen = pencil(-3.60, -0.14, 0.30)
        self.at("confidence that", lead=0)
        self.play(
            FadeOut(VGroup(folder, worth, exam), shift=LEFT * 0.74),
            run_time=0.83,
        )
        self.play(FadeIn(VGroup(page, blank, pen), shift=UP * 0.72), run_time=1.11)
        flap = tile(3.02, 0.47, 4.82, 3.70, BLUE_CARD, BLUE)
        self.at("like solving", lead=0.72)
        self.play(GrowFromEdge(flap, DOWN), run_time=1.15)
        task = label("Can I solve it?", 3.02, 0.59, 38, BLUE)
        self.at("under time", lead=0.23)
        self.play(Create(clock), FadeIn(task), run_time=1.02)
        self.at("is self", lead=0.16)
        efficacy = label("Self-efficacy", 3.02, -0.78)
        self.play(FadeIn(efficacy, shift=UP * 0.32), run_time=0.58)
        self.at("a broader expectation", lead=0.36)
        outcome = label("What drives\noutcomes?", 3.02, 1.16, 37, BLUE)
        self.play(FadeOut(VGroup(task, efficacy)), run_time=0.37)
        self.play(
            flap.animate.stretch(0.14, 0, about_edge=LEFT),
            run_time=0.75,
        )
        self.play(
            flap.animate.stretch(1 / 0.14, 0, about_edge=LEFT),
            run_time=1.10,
        )
        self.at("drives outcomes", lead=0.40)
        self.play(FadeIn(outcome), run_time=0.72)
        actions = tab("My actions", 2.00, -0.25, size=29)
        luck = tab("Luck", 4.16, -0.25, size=29)
        self.at("your actions", lead=0.38)
        self.play(FadeIn(actions, shift=UP * 0.45), flap.animate.set_fill("#2A4D65"), run_time=0.74)
        self.at("like luck", lead=0.53)
        self.play(FadeIn(luck, shift=UP * 0.45), flap.animate.set_fill(BLUE_CARD), run_time=0.76)
        self.at("your locus", lead=0.64)
        control = label("Locus of control", 3.02, -0.95, size=32)
        self.play(FadeIn(control, shift=UP * 0.16), run_time=1.06)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        page, blank, clock = practice_sheet()
        sheet = VGroup(page, blank)
        study = study_strip()
        pen = pencil(-4.45, 0.10, 0.54)
        question, options = choice_question()
        self.add(tabletop(), sheet.shift(UP * 0.58), pen)
        self.at("study habits", lead=0.73)
        self.play(FadeIn(study, shift=LEFT * 0.67), run_time=1.26)
        self.at("she believes practice", lead=0.68)
        self.play(sheet.animate.shift(DOWN * 0.58), run_time=1.10)
        self.at("yet she doubts", lead=0.59)
        self.play(Transform(pen, paused_pencil()), run_time=0.80)
        self.at("a timed equation", lead=0.58)
        self.play(Create(clock), page.animate.set_fill("#30465D"), run_time=0.68)
        self.at("which belief", lead=0.32)
        self.play(FadeIn(question.question), page.animate.set_fill(PAPER), run_time=0.71)
        self.at("reveal self", lead=0.36)
        self.play(FadeIn(options[0], shift=RIGHT * 1.20), run_time=0.92)
        self.at("locus of control", lead=-0.19)
        self.add(options[1].shift(RIGHT * 1.88))
        self.play(options[1].animate.shift(LEFT * 1.88), run_time=1.73, rate_func=linear)
        self.finish()


class S05PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        question, options = choice_question()
        self.add(tabletop(), *practice_sheet(), study_strip(), paused_pencil(), question, options)
        from layout_check import Checker

        checker = Checker(self)
        checker.sample()
        self.wait(float(os.environ.get("KX_DURATION", 4.5)))
        checker.flush()


class S06Mastery(SpokenScene):
    def construct(self):
        page, blank, clock = practice_sheet()
        pen = paused_pencil()
        study = study_strip()
        question, options = choice_question()
        self.add(tabletop(), page, blank, clock, study, pen, question, options)
        self.at("her self", lead=0)
        self.play(FadeOut(question), page.animate.set_fill("#355166"), run_time=0.38)
        self.at("for timed equations", lead=0.65)
        self.play(options[0].animate.next_to(page, DOWN, buff=0.22), run_time=0.86)
        self.at("is low", lead=0.35)
        self.play(
            page.animate.set_fill(PAPER),
            options[1].animate.next_to(study, DOWN, buff=0.20),
            run_time=0.69,
        )
        self.at("expect practice", lead=0.30)
        self.play(study.box.animate.set_fill("#31556A", opacity=1), run_time=0.70)
        doubt = tab("Can I solve it?", 0, 0, size=36, box=(4.64, 0.86)).move_to(options[0])
        self.at("doubt her own", lead=0.27)
        self.play(swap(options[0], doubt, run_time=1.0))
        self.at("completing a hard", lead=0.27)
        self.play(page.animate.set_fill("#314C61"), run_time=0.46)
        ink = VMobject(color=WHITE, stroke_width=5)
        ink.set_points_smoothly([
            [-3.60, -0.28, 0], [-3.23, -0.31, 0], [-2.90, -0.21, 0],
            [-2.50, -0.30, 0], [-2.12, -0.26, 0], [-1.74, -0.29, 0],
        ])
        trail = TracedPath(lambda: pen[1].get_left(), stroke_color=WHITE, stroke_width=4)
        self.add(trail)
        self.play(MoveAlongPath(pen, ink.copy().shift(RIGHT * 0.64)), run_time=2.65, rate_func=linear)
        trail.clear_updaters()
        check = VMobject(color=WHITE, stroke_width=5).set_points_as_corners(
            [[-1.51, -0.19, 0], [-1.34, -0.35, 0], [-1.07, -0.04, 0]]
        )
        self.at("theory proposes", lead=0.48)
        self.play(
            Create(check), Transform(pen, pencil(-1.34, 0.21, 0.67)),
            page.animate.set_fill(PAPER), run_time=0.84,
        )
        self.at("doing it yourself", lead=0.38)
        solved = tab("I solved this one", 0, 0, size=36, box=(4.64, 0.86)).move_to(doubt)
        self.play(swap(doubt, solved, run_time=1.57))
        self.at("evidence that", lead=0.24)
        self.play(FadeOut(pen, shift=UP * 0.45), run_time=0.79)
        self.finish()


class S07Correlation(SpokenScene):
    def construct(self):
        self.add(tabletop())
        left, right = confidence_documents()
        self.at("students who", lead=0)
        self.play(FadeIn(left, shift=RIGHT * 0.58), run_time=1.38)
        self.at("tended to have", lead=1.13)
        self.play(FadeIn(right, shift=LEFT * 0.58), run_time=1.15)
        self.play(left.animate.shift(RIGHT * 0.37), right.animate.shift(LEFT * 0.37), run_time=1.38)
        bracket = VMobject(color=WHITE, stroke_width=3.8).set_points_as_corners(
            [[-3.05, -0.94, 0], [-3.05, -1.22, 0], [3.05, -1.22, 0], [3.05, -0.94, 0]]
        )
        self.at("that link", lead=0.33)
        self.play(
            Create(bracket), left.animate.shift(RIGHT * 0.21), right.animate.shift(LEFT * 0.21),
            run_time=0.89,
        )
        self.at("the average correlation", lead=0.64)
        backing = tile(0, -2.31, 6.1, 2.04, "#202D3D")
        average = label("Average correlation", 0, -1.68, size=33)
        self.play(GrowFromEdge(backing, UP), run_time=0.63)
        self.play(FadeIn(average), run_time=0.38)
        self.at("was 0", lead=0.12)
        number = M("0.31", size=49, color=WHITE).move_to([0, -2.34, 0])
        self.play(FadeIn(number), run_time=0.54)
        self.at("on a scale", lead=0.05)
        scale = label("Scale: −1 to +1", 0, -2.99, size=29)
        self.play(FadeIn(scale), backing.animate.set_fill("#27384C"), run_time=0.78)
        self.at("testing whether", lead=0.39)
        self.play(
            Uncreate(bracket), FadeOut(VGroup(backing, average, number, scale)),
            left.animate.shift(LEFT * 0.27), right.animate.shift(RIGHT * 0.27),
            run_time=1.58,
        )
        cause = tab("Cause?", 0, -1.67, WHITE, size=40, box=(3.35, 1.06))
        self.play(FadeIn(cause, shift=DOWN * 0.40), run_time=0.88)
        self.at("takes an experiment", lead=0.28)
        experiment = label("Needs an experiment", 0, -2.71, size=32)
        self.play(FadeIn(experiment, shift=UP * 0.20), run_time=0.72)
        self.finish()


class S08Identity(SpokenScene):
    def construct(self):
        self.add(tabletop())
        folder = self_view_folder(center=(0, 0.60))
        folder[0].stretch(0.93, 0)
        folder[1].stretch(0.93, 0)
        patient, rower = identities()
        patient.set_y(folder[0].get_y())
        rower.set_y(folder[1].get_y())
        self.at("self concept", lead=0)
        self.play(FadeIn(folder, shift=UP * 0.65), run_time=1.26)
        self.at("distinct beliefs", lead=0.62)
        self.play(
            FadeIn(patient, shift=RIGHT * 1.37), folder[0].animate.set_fill("#315368"),
            run_time=0.86,
        )
        self.at("commitments that", lead=0.48)
        self.play(
            FadeIn(rower, shift=LEFT * 1.14), folder[1].animate.set_fill("#284F59"),
            run_time=0.83,
        )
        career = tab("Career choice", 0, -2.59, GOLD, size=38, box=(3.94, 0.94))
        self.at("a commitment means", lead=0.39)
        self.play(FadeIn(career, shift=UP * 0.14), run_time=1.12)
        self.at("to classify", lead=0.48)
        cells, _, explore, commit, tag = identity_grid()
        self.play(FadeOut(VGroup(folder, patient, rower)), run_time=0.47)
        self.play(career.animate.move_to([GRID_X, GRID_Y, 0]), run_time=0.58)
        self.play(FadeOut(career.label), run_time=0.23)
        self.play(ReplacementTransform(career.box, VGroup(*cells.values())), run_time=1.35)
        self.add(tag)
        self.at("how much you explored", lead=0.37)
        horizontal = pencil(-3.93, -2.86, PI)
        self.add(horizontal)
        left = VGroup(cells["Diffusion"], cells["Foreclosure"])
        right = VGroup(cells["Moratorium"], cells["Achievement"])
        dim, lit = GOLD_CARD, "#68522B"
        self.play(
            horizontal.animate.shift(RIGHT * 4.40), FadeIn(explore), left.animate.set_fill(lit),
            run_time=0.66, rate_func=linear,
        )
        self.play(
            horizontal.animate.shift(RIGHT * 4.40), left.animate.set_fill(dim), right.animate.set_fill(lit),
            run_time=0.80, rate_func=linear,
        )
        self.remove(horizontal)
        self.at("how firmly you committed", lead=0.25)
        vertical = pencil(-5.63, -1.49, -PI / 2)
        self.add(vertical)
        self.play(
            vertical.animate.shift(UP * 1.92), FadeIn(commit),
            cells["Diffusion"].animate.set_fill(lit), cells["Achievement"].animate.set_fill(dim),
            run_time=0.64, rate_func=linear,
        )
        bottom = VGroup(cells["Diffusion"], cells["Moratorium"])
        top = VGroup(cells["Foreclosure"], cells["Achievement"])
        self.play(
            vertical.animate.shift(UP * 1.92), bottom.animate.set_fill(dim), top.animate.set_fill(lit),
            run_time=0.76, rate_func=linear,
        )
        self.remove(vertical)
        self.play(top.animate.set_fill(dim), run_time=0.48)
        self.finish()


class S09FourStatuses(SpokenScene):
    def construct(self):
        cells, centers, explore, commit, tag = identity_grid()
        self.add(tabletop(), *cells.values(), explore, commit, tag)
        beats = (
            ("little commitment go", "go together", "Diffusion"),
            ("committing with little", "exploration is foreclosure", "Foreclosure"),
            ("actively exploring", "undecided is moratorium", "Moratorium"),
            ("committing after active", "exploration is achievement", "Achievement"),
        )
        previous = None
        for onset, reveal, name in beats:
            self.at(onset, lead=0)
            cell = cells[name]
            lit = "#614A21"
            if previous is None:
                self.play(cell.animate.set_fill(lit), run_time=0.73)
            else:
                old_cell, old_label = previous
                self.play(
                    old_cell.animate.set_fill(GOLD_CARD), cell.animate.set_fill(lit),
                    FadeOut(old_label), run_time=1.25,
                )
            self.at(reveal, lead=0.49)
            current = status_label(name, centers)
            self.play(GrowFromEdge(current, DOWN), run_time=0.83)
            previous = cell, current

        self.at("two people can", lead=0.19)
        self.play(
            *(cells[n].animate.stretch(0.055, 1, about_edge=UP) for n in ("Diffusion", "Moratorium")),
            run_time=0.61,
        )
        self.remove(cells["Diffusion"], cells["Moratorium"])
        top = VGroup(cells["Foreclosure"], cells["Achievement"], current)
        cells["Foreclosure"].set_fill("#614A21")
        foreclosure = status_label("Foreclosure", centers).shift(DOWN * CAREER_ROW_DROP)
        self.play(top.animate.shift(DOWN * CAREER_ROW_DROP), FadeIn(foreclosure), run_time=0.61)
        self.at("the same career", lead=0.49)
        self.play(FadeIn(same_career()), run_time=0.86)
        self.at("different paths", lead=0.81)
        short_path = VMobject(color=GOLD, stroke_width=9).set_points_as_corners([
            [-4.20, -1.35, 0], [-3.11, -1.35, 0], [-1.99, -0.93, 0], [-1.99, -0.36, 0],
        ])
        long_path = VMobject(color=GOLD, stroke_width=9).set_points_as_corners([
            [-3.15, -1.77, 0], [-0.57, -1.77, 0], [0.60, -1.27, 0],
            [2.83, -1.27, 0], [2.83, -0.36, 0],
        ])
        self.play(Create(short_path), run_time=0.50)
        self.play(Create(long_path), run_time=0.74)
        self.finish()


def social_card():
    return tile(1.34, 0.06, 7.65, 5.33, VIOLET_CARD, VIOLET)


def social_reader():
    return student(-4.03, 0.54, SKIN_LEFT, CLOTH_LEFT)


def model_figure():
    head = Dot([0.17, 0.86, 0], radius=0.48, color=VIOLET)
    body = tile(0.17, -0.41, 1.32, 1.52, "#5A4978", VIOLET, radius=0.35)
    arm = VMobject(color=VIOLET, stroke_width=12).set_points_as_corners(
        [[0.55, -0.08, 0], [0.95, -0.37, 0], [1.25, -0.45, 0]]
    )
    return VGroup(head, body, arm)


class S10Socialization(SpokenScene):
    def construct(self):
        cells, centers, explore, commit, tag = identity_grid()
        top = VGroup(cells["Foreclosure"], cells["Achievement"])
        top.set_fill("#614A21", opacity=1)
        names = VGroup(*(status_label(n, centers) for n in ("Foreclosure", "Achievement")))
        top.shift(DOWN * CAREER_ROW_DROP)
        names.shift(DOWN * CAREER_ROW_DROP)
        career = same_career()
        self.add(tabletop(), top, names, explore, commit, tag, career)
        self.at("learning a society's", lead=0)
        self.play(FadeOut(VGroup(top, names, explore, commit, tag)), run_time=0.40)
        self.play(FadeOut(career, shift=DOWN * 1.45), run_time=0.70)
        surface = social_card()
        reader = social_reader()
        self.play(FadeIn(reader, shift=UP * 0.65), GrowFromEdge(surface, LEFT), run_time=1.55)
        self.at("is socialization", lead=0.63)
        title = label("Socialization", 1.34, 1.86, 43, VIOLET, weight=BOLD)
        self.play(FadeIn(title), run_time=0.82)
        sources = VGroup(
            tab("Family", 0, 0, VIOLET, box=(1.86, 1.15)),
            tab("Peers", 0, 0, VIOLET, box=(1.64, 1.15)),
            tab("Workplaces", 0, 0, VIOLET, box=(3.02, 1.15)),
        ).arrange(RIGHT, buff=0.25).move_to([1.34, 0.02, 0])
        family, peers, work = sources
        self.at("family peers", lead=0.47)
        self.play(FadeIn(family, shift=DOWN * 0.31), run_time=0.55)
        self.at("peers and", lead=0.15)
        self.play(FadeIn(peers, shift=DOWN * 0.31), run_time=0.51)
        self.at("workplaces can", lead=0.30)
        self.play(FadeIn(work, shift=DOWN * 0.31), run_time=0.43)
        self.at("a theory of", lead=0.41)
        gender = label("Gender-role theory", 1.34, 1.86, 39, VIOLET, weight=BOLD)
        self.play(FadeOut(VGroup(family, peers, work, title)), run_time=0.42)
        figure = model_figure()
        self.play(FadeIn(gender), FadeIn(figure, shift=UP * 0.42), run_time=1.62)
        self.at("watch models", lead=0.51)
        gesture = VMobject(color=VIOLET, stroke_width=12).set_points_as_corners(
            [[0.55, -0.08, 0], [1.12, 0.02, 0], [1.66, 0.52, 0]]
        )
        self.play(Transform(figure[2], gesture), run_time=1.21)
        bubble = VGroup(
            tile(0.58, 0.25, 4.67, 1.66, "#433656", VIOLET, radius=0.36),
            Polygon(
                [-1.47, -0.37, 0], [-2.05, -0.85, 0], [-0.94, -0.54, 0],
                fill_color=VIOLET, fill_opacity=1, stroke_width=0,
            ),
            segment((-0.80, 0.49), (1.82, 0.49), WHITE, 4),
            segment((-0.80, 0.03), (1.36, 0.03), VIOLET, 4),
        )
        self.at("receive feedback", lead=0.51)
        self.play(ReplacementTransform(figure, bubble), run_time=1.40)
        self.at("their own standards", lead=0.76)
        standards = VGroup(
            tile(0.58, -1.64, 4.67, 1.32, BLUE_CARD, BLUE),
            label("My standards", 0.58, -1.47, size=35, color=BLUE),
        )
        self.play(FadeIn(standards, shift=UP * 0.36), run_time=0.81)
        self.play(
            TransformFromCopy(bubble[2], segment((-0.68, -1.98), (1.86, -1.98), WHITE, 4)),
            run_time=1.22,
        )
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        table, hands, cards, practice, chemistry = opening_table(with_worth=True)
        self.add(table, hands, cards, practice, chemistry)
        self.at("both students", lead=0.45)
        self.play(
            Transform(hands[0], sleeve(True, -1.55, -2.51)), run_time=1.53,
        )
        self.at("practice may", lead=0.51)
        wide = VGroup(table, hands, cards, practice, chemistry)
        folder = self_view_folder().stretch(0.78, 1, about_edge=UP)
        self.play(FadeOut(wide), run_time=0.38)
        self.add(tabletop())
        self.play(FadeIn(folder, shift=UP * 0.45), run_time=0.93)
        may = label("Possible beliefs", 0, 2.88, size=35, weight=BOLD)
        able = tab("I can do this", -2.28, 0.65, size=31, box=(3.94, 1.20))
        study = tab("Studying can help", 2.28, 0.65, size=31, box=(3.94, 1.20))
        sheet = printout(0, -1.51, width=6.82, height=1.95)
        self.at("trusts her ability", lead=0.59)
        self.play(FadeIn(may), FadeIn(able, shift=UP * 0.40), run_time=0.94)
        self.at("expects studying", lead=0.30)
        self.play(FadeIn(study, shift=UP * 0.40), run_time=0.79)
        self.play(GrowFromEdge(sheet, UP), run_time=1.09)
        self.at("may guide today's", lead=0.46)
        self.play(sheet.animate.shift(DOWN * 0.58), run_time=1.47)
        self.at("over time exploring", lead=0.44)
        self.play(FadeOut(sheet, shift=DOWN * 0.25), run_time=0.48)
        commit = VGroup(
            tile(0, 0, 4.62, 1.47, GOLD_CARD, GOLD),
            label("Later commitment", 0, 0.36, size=28, color=GOLD),
            label("Career choice", 0, -0.27, size=36),
        ).next_to(folder, DOWN, buff=0.24)
        self.play(FadeIn(commit, shift=UP * 0.20), run_time=0.60)
        self.at("commit to", lead=-0.45)
        self.play(FadeOut(VGroup(able, study, commit, may)), run_time=0.36)
        self.play(
            Transform(folder[0], folder[0].copy().move_to(folder[1]), path_arc=0.48),
            run_time=0.72,
        )
        self.finish()


class S12End(EndCard):
    LINE = "Specific beliefs about your ability and control,\nnot just worth, guide choices."
