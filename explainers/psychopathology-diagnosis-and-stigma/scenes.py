"""Animate the interview folder for Distress, Disorder, and Interacting Causes."""

import os

from bp_parts import *
from bp_style import EndCard


# Color map: teal person, violet experience, blue biology, green context,
# amber daily activities, cream records, navy desk and ink.
DESK = "#121C2D"
INK = "#18263C"
CREAM = "#F8EEDC"
FOLDER = "#E5CCA3"
VIOLET = "#C1A8E8"
AMBER = "#F2C47A"
TEAL_PAPER = "#B9E3E0"

PERSON = (-4.42, 0.60, 0)
EXPERIENCE = (-0.98, 0.25, 0)
DAILY = (3.53, 0.05, 0)
SUPPORT = (-4.42, -1.67, 0)
BIOLOGY = (1.15, -0.14, 0)
LEFT_PAGE = -3.04
RIGHT_PAGE = 3.04


def paper(w, h, color, center=ORIGIN, radius=0.13):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius,
        fill_color=color, fill_opacity=1, stroke_width=0,
    ).move_to(center)


def print_at(words, x, y, size=32, width=10, serif=False):
    return fit_text(
        words, max_w=width, size=size, min_size=28, color=INK,
        font=TITLE_FONT if serif else FONT, weight=NORMAL if serif else SEMIBOLD,
    ).move_to([x, y, 0])


def line(a, b, color=INK, width=4):
    return Line([*a, 0], [*b, 0], stroke_color=color, stroke_width=width)


def folder():
    """The desk and folder remain registered across all of the interview scenes."""
    tab = paper(4.03, 0.66, FOLDER, (-3.67, 2.92, 0))
    back = paper(12.55, 6.27, FOLDER, (0.03, -0.10, 0), radius=0.22)
    interior = paper(12.06, 5.87, CREAM, (0, -0.06, 0), radius=0.16)
    return VGroup(tab, back, interior)


def closed_flap():
    return paper(12.06, 5.87, "#EBD6B4", (0, -0.06, 0), radius=0.16)


def split_pages():
    return VGroup(
        paper(5.83, 5.00, "#FFF7EA", (LEFT_PAGE, -0.38, 0)),
        paper(5.83, 5.00, "#FFF7EA", (RIGHT_PAGE, -0.38, 0)),
    )


def portrait(center=PERSON):
    head = Circle(radius=0.33, stroke_width=0, fill_color=INK, fill_opacity=1)
    head.shift(UP * 0.40)
    shoulders = RoundedRectangle(
        width=1.21, height=0.71, corner_radius=0.33,
        fill_color=INK, fill_opacity=1, stroke_width=0,
    ).shift(DOWN * 0.39)
    field = Circle(radius=0.91, stroke_width=0, fill_color=TEAL, fill_opacity=1)
    drawing = VGroup(field, head, shoulders)
    drawing.move_to(center)
    return VGroup(paper(2.18, 2.42, TEAL_PAPER, center), drawing)


def pictogram(kind):
    circle = lambda r, x=0, y=0: Circle(
        radius=r, color=INK, stroke_width=4, fill_opacity=0,
    ).move_to([x, y, 0])

    if kind == "Thinking":
        cloud = Ellipse(width=0.48, height=0.31, color=INK, stroke_width=4).shift(UP * 0.08)
        return VGroup(cloud, Dot([-0.15, -0.13, 0], radius=0.039, color=INK),
                      Dot([-0.23, -0.21, 0], radius=0.027, color=INK))
    if kind == "Emotions":
        return VGroup(
            circle(0.235), Dot([-0.08, 0.04, 0], radius=0.025, color=INK),
            Dot([0.08, 0.04, 0], radius=0.025, color=INK),
            ArcBetweenPoints([-0.105, -0.065, 0], [0.105, -0.065, 0], angle=0.75,
                             color=INK, stroke_width=4),
        )
    if kind == "Behavior":
        return VGroup(circle(0.072, 0.045, 0.20), line((0.015, 0.105), (-0.03, -0.061)),
                      line((-0.03, -0.061), (-0.15, -0.22)),
                      line((-0.03, -0.061), (0.09, -0.11)), line((0.09, -0.11), (0.16, -0.22)),
                      line((0.015, 0.09), (-0.11, 0.014)), line((0.015, 0.09), (0.15, 0.025)))
    if kind == "Work":
        case = RoundedRectangle(width=0.52, height=0.34, corner_radius=0.06,
                                color=INK, stroke_width=4).shift(DOWN * 0.045)
        return VGroup(case, line((-0.11, 0.12), (-0.11, 0.22)),
                      line((-0.11, 0.22), (0.11, 0.22)), line((0.11, 0.22), (0.11, 0.12)),
                      line((-0.25, -0.02), (0.25, -0.02)))
    if kind == "School":
        return VGroup(
            Polygon([-0.29, 0.10, 0], [0, 0.23, 0], [0.29, 0.10, 0], [0, -0.025, 0],
                    color=INK, stroke_width=4),
            VMobject(color=INK, stroke_width=4).set_points_as_corners(
                [[-0.18, 0.045, 0], [-0.18, -0.105, 0], [0, -0.18, 0],
                 [0.18, -0.105, 0], [0.18, 0.045, 0]]),
            line((0.28, 0.095), (0.28, -0.105)),
        )
    return VGroup(
        circle(0.082, -0.14, 0.10), circle(0.082, 0.14, 0.10),
        ArcBetweenPoints([-0.26, -0.15, 0], [-0.02, -0.15, 0], angle=-1.7,
                         color=INK, stroke_width=4),
        ArcBetweenPoints([0.02, -0.15, 0], [0.26, -0.15, 0], angle=-1.7,
                         color=INK, stroke_width=4),
    )


def printed_row(kind, x, y, size=30, row_paper=False):
    icon = pictogram(kind).move_to([x, y, 0])
    label = print_at(kind, x, y, size)
    label.next_to(icon, RIGHT, buff=0.20)
    row = VGroup(icon, label)
    if row_paper:
        row.add_to_back(paper(3.58, 0.62, "#D9C8F1", (-0.98, y, 0)))
    return row


def distress_note(folded=False, defined=False):
    x, y, _ = EXPERIENCE
    height = 1.58 if folded else 3.74
    sheet = paper(4.34, height, VIOLET, EXPERIENCE)
    if folded:
        fold = Polygon(
            [x + 1.47, y + 0.77, 0], [x + 2.14, y + 0.07, 0], [x + 1.47, y + 0.07, 0],
            fill_color="#A78AD3", fill_opacity=1, stroke_width=0,
        )
        sheet = VGroup(sheet, fold)
    label = print_at("Distress", x, y if folded else 1.51, 40, serif=True)
    rows = [printed_row(kind, -2.28, row_y, row_paper=True) for kind, row_y in
            zip(("Thinking", "Emotions", "Behavior"), (0.65, -0.14, -0.93))]
    return VGroup(sheet, label, *(rows if defined else ()))


def daily_page(difficult=False):
    x, y, _ = DAILY
    body = paper(3.76, 4.46, AMBER, DAILY)
    label = print_at("Daily life", x, 1.62, 38, serif=True)
    rows = [printed_row(kind, 2.20, row_y, size=28) for kind, row_y in
            zip(("Work", "School", "Relationships"), (0.68, -0.28, -1.23))]
    if difficult:
        for row, angle in zip(rows, (0.25, -0.31, 0.22)):
            row[0].rotate(angle)
    return VGroup(body, label, *rows)


def record(words, w, h, color, xy, size=32):
    x, y, _ = xy
    return VGroup(paper(w, h, color, xy), print_at(words, x, y, size, width=w - 0.34))


def dysfunction_tab():
    return record("Dysfunction", 2.44, 0.82, "#EDCFA3", (-4.42, -2.10, 0), 28)


def context_card():
    return VGroup(
        paper(4.73, 4.66, GREEN, (-0.98, 0.04, 0)),
        print_at("Community context", -0.98, 1.88, 32, width=4.35),
    )


def nested_distress():
    return distress_note(folded=True).move_to([-0.98, 0.10, 0])


def support_card():
    return record("Support", 2.23, 1.30, "#DAC09A", SUPPORT, 34)


def empty_diagnosis():
    return VGroup(
        paper(3.50, 1.02, "#F8F3E7", (-0.98, -1.52, 0)),
        print_at("Diagnosis", -0.98, -1.28, 29),
        line((-2.24, -1.78), (0.28, -1.78), width=2.5),
    )


def biomedical_page():
    return VGroup(
        paper(8.86, 4.90, BLUE, BIOLOGY),
        print_at("Biomedical model", 1.15, 1.82, 40, serif=True),
    )


def brain():
    outline = VMobject(color=INK, stroke_width=7)
    outline.start_new_path([-0.87, -0.44, 0])
    for handle_1, handle_2, anchor in (
        ((-1.56, -0.36), (-1.57, 0.44), (-1.03, 0.55)),
        ((-1.03, 1.06), (-0.39, 1.09), (-0.21, 0.91)),
        ((0.15, 1.14), (0.62, 1.05), (0.72, 0.76)),
        ((1.29, 0.78), (1.56, 0.31), (1.30, 0.02)),
        ((1.52, -0.35), (1.04, -0.59), (0.73, -0.48)),
        ((0.45, -0.41), (0.20, -0.52), (0.13, -0.74)),
        ((-0.15, -0.85), (-0.52, -0.68), (-0.55, -0.44)),
        ((-0.65, -0.44), (-0.77, -0.45), (-0.87, -0.44)),
    ):
        outline.add_cubic_bezier_curve_to([*handle_1, 0], [*handle_2, 0], [*anchor, 0])
    folds = VGroup(
        ArcBetweenPoints([-0.97, 0.26, 0], [-0.38, 0.51, 0], angle=1.65, color=INK, stroke_width=5),
        ArcBetweenPoints([-0.18, 0.65, 0], [0.25, 0.12, 0], angle=-1.50, color=INK, stroke_width=5),
        ArcBetweenPoints([0.49, 0.43, 0], [0.95, 0.18, 0], angle=1.40, color=INK, stroke_width=5),
        ArcBetweenPoints([-0.67, -0.16, 0], [-0.08, -0.25, 0], angle=-1.45, color=INK, stroke_width=5),
    )
    return VGroup(outline, folds).move_to([1.15, -0.04, 0])


def nerve_ends():
    left = VMobject(color=INK, stroke_width=6)
    left.start_new_path([-2.03, 0.26, 0])
    left.add_cubic_bezier_curve_to([-1.53, 0.26, 0], [-1.53, 0.26, 0], [-1.27, 0.53, 0])
    left.add_cubic_bezier_curve_to([-0.61, 1.13, 0], [0.00, 0.87, 0], [0.00, 0.10, 0])
    left.add_cubic_bezier_curve_to([0.00, -0.67, 0], [-0.61, -0.93, 0], [-1.27, -0.33, 0])
    left.add_cubic_bezier_curve_to([-1.53, -0.06, 0], [-1.53, -0.06, 0], [-2.03, -0.06, 0])
    right = left.copy().rotate(PI, axis=UP, about_point=ORIGIN).shift(RIGHT * 1.48)
    return VGroup(left, right).move_to([1.15, -0.08, 0])


def influence_cards(together=False):
    """Blank sheets and separate printed labels, so the picture can precede the words."""
    specs = (
        ("Inherited\nstress sensitivity", BLUE, -3.60, -3.26, -1.48, 3.64, 28),
        ("Self-criticism", "#CFB9EE" if together else VIOLET, 0.0, 0.0, -1.28, 3.32, 30),
        ("Isolation", GREEN, 3.60, 3.14, -1.48, 3.32, 30),
    )
    cards = []
    for words, color, open_x, joined_x, joined_y, width, size in specs:
        x, y, height = (joined_x, joined_y, 2.48) if together else (open_x, -0.80, 1.72)
        cards.append(VGroup(paper(width, height, color, (x, y, 0)),
                            print_at(words, x, y, size, width=width - 0.65)))
    return cards


def model_heading():
    return print_at("Biopsychosocial model", 0, 2.50, 39, serif=True)


def model_portrait():
    return portrait((0, 1.18, 0)).scale(0.87)


def sibling_pages():
    people = [portrait((x, 0.61, 0)) for x in (LEFT_PAGE, RIGHT_PAGE)]
    inherited = [record("Inherited vulnerability", 4.62, 0.67, BLUE, (x, -0.91, 0), 30)
                 for x in (LEFT_PAGE, RIGHT_PAGE)]
    contexts = [record(words, 4.62, 0.73, GREEN, (x, -1.87, 0), 32)
                for x, words in ((LEFT_PAGE, "Steady support"), (RIGHT_PAGE, "Chronic instability"))]
    question = question_card("Same vulnerability, same outcome?", y=2.49, size=38, color=CREAM)
    question.move_to([0, 2.49, 0])
    question.add_to_back(paper(10.0, 0.74, DESK, (0, 2.49, 0)))
    return split_pages(), people, inherited, contexts, question


def coping_insets():
    return [
        VGroup(paper(4.77, 1.42, VIOLET, (x, 0.53, 0)),
               print_at("Interpretation and coping", x, 0.53, 30, width=4.45))
        for x in (LEFT_PAGE, RIGHT_PAGE)
    ]


def hormone_inset(x):
    body = paper(4.32, 1.22, BLUE, (x, 0.06, 0))
    label = print_at("Stress hormones", x, 0.33, 30)
    marks = VGroup(*[
        Dot([x + offset, -0.20, 0], radius=0.082, color=INK)
        for offset in (-0.44, 0, 0.44)
    ])
    return VGroup(body, label, marks)


def possible_paths(contexts):
    """Fading tracks on the interview pages represent possible paths, without scales."""
    paths = []
    for context, direction in zip(contexts, (-1, 1)):
        entry = context[0].get_bottom()
        exit_point = np.array([entry[0] + direction * 1.62, -2.69, 0])
        guide = CubicBezier(
            entry, entry + DOWN * 0.74, exit_point - RIGHT * direction * 0.65, exit_point,
        )
        pieces = VGroup()
        for i in range(12):
            piece = guide.copy().pointwise_become_partial(guide, i / 12, (i + 1) / 12)
            piece.set_stroke(INK, width=6, opacity=1 - 0.073 * i)
            pieces.add(piece)
        paths.append(pieces)
    return paths


def study_page():
    return VGroup(
        paper(10.84, 4.78, "#DCC299", (0.19, -0.43, 0)),
        paper(10.88, 4.80, "#EFDCBA", (0.08, -0.29, 0)),
        paper(10.92, 4.82, "#FFF8EC", (0, -0.15, 0)),
    )


def survey_sheet(title, population, value, result, footer=(), complete=False):
    sheet = study_page()
    heading = print_at(title, 0, 1.62, 43, serif=True)
    population_label = print_at(population, 0, 0.60, 33)
    width = 9.82
    x = -width / 2
    track = paper(width, 0.69, "#E8DFF0", (0, -0.07, 0), radius=0.06)
    fraction = ValueTracker(value if complete else 0)
    fill = always_redraw(lambda: Rectangle(
        width=max(0.001, width * fraction.get_value()), height=0.69,
        fill_color="#9268BC", fill_opacity=1, stroke_width=0,
    ).move_to([x, -0.07, 0], aligned_edge=LEFT))
    data_label = print_at(result.format(value), 0, -0.96, 42)
    footer_labels = [
        record(words, 4.76, 0.94, "#EFE0C7", (x, -1.90, 0), 28)
        for words, x in footer
    ]
    return sheet, heading, population_label, track, fraction, fill, value, data_label, footer_labels


def prevalence_report(complete=False):
    return survey_sheet(
        "2022 U.S. survey", "U.S. adults", 0.231, "{:.1%} in past year",
        (("Excludes developmental\ndisorders", -2.46),
         ("Excludes substance use\ndisorders", 2.46)),
        complete=complete,
    )


def comorbidity_report(complete=False):
    return survey_sheet(
        "U.S. comorbidity survey", "Adults meeting disorder criteria",
        0.45, "{:.0%} met criteria for ≥2", (("Same 12-month period", 0),),
        complete=complete,
    )


def criteria_slips():
    return [
        record(words, 4.21, 1.09, shade, (x, y, 0), 31)
        for words, shade, x, y in (
            ("Disorder A criteria", VIOLET, -1.8, -1.62),
            ("Disorder B criteria", "#D9C7F1", 2.28, -1.62),
        )
    ]


class InterviewScene(SpokenScene):
    def setup(self):
        super().setup()
        self.camera.background_color = DESK


class S00Hook(InterviewScene):
    def construct(self):
        cover = closed_flap()
        person = portrait()
        note = distress_note(folded=True)
        open_note = distress_note()
        page = daily_page()
        question = print_at("When does distress become a disorder?", 0, 2.46, 42, serif=True)
        self.add(folder(), cover, person, note)
        self.at("when does")
        self.play(FadeIn(question), run_time=0.48)
        self.at("distress become", lead=0.05)
        self.play(ReplacementTransform(note[0], open_note[0]), note[1].animate.move_to(open_note[1]),
                  run_time=1.32)
        self.at("opens a folder", lead=0.34)
        self.play(cover.animate.stretch(0.05, 0, about_edge=LEFT).set_opacity(0),
                  FadeOut(question), run_time=1.38)
        self.remove(cover)
        self.at("describes their distress", lead=0.35)
        self.play(open_note[0].animate.set_fill("#BA9CE5"), run_time=1.12)
        self.at("asks how", lead=0.3)
        self.play(FadeIn(page[0], shift=UP * 0.57), run_time=1.25)
        self.at("person's daily life", lead=0.35)
        self.play(FadeIn(VGroup(*page[1:]), shift=UP * 0.17), run_time=1.2)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Distress, Disorder, and Interacting Causes"
    LESSON = "Models of Psychopathology, Diagnosis and Stigma"

    def construct(self):
        self.camera.background_color = DESK
        note = paper(2.25, 1.15, VIOLET, (-2.6, -1.83, 0))
        page = paper(2.50, 1.27, AMBER, (2.42, -1.83, 0))
        title = print_at("Distress, Disorder,\nand Interacting Causes", 0, 0.64, 57, serif=True)
        lesson = print_at(self.LESSON, 0, 2.26, 28, width=10.5)
        self.add(folder(), note, page)
        self.play(FadeIn(title), FadeIn(lesson), note.animate.shift(RIGHT * 1.12),
                  page.animate.shift(LEFT * 0.68), run_time=0.9)
        self.finish()


class S02Definition(InterviewScene):
    def construct(self):
        note = distress_note(defined=True)
        page = daily_page()
        tab = dysfunction_tab()
        note[0].set_fill("#BA9CE5")
        self.add(folder(), portrait(), *note[:2], page)
        self.at("significant disturbance", lead=0.36)
        self.play(FadeIn(note[2], shift=UP * 0.19), page.animate.shift(RIGHT * 0.51),
                  run_time=0.94)
        self.at("managing emotions", lead=0.45)
        self.play(FadeIn(note[3], shift=UP * 0.17), run_time=0.90)
        self.at("or behavior", lead=0.45)
        self.play(FadeIn(note[4], shift=UP * 0.17), run_time=0.92)
        self.at("it must reflect", lead=0.43)
        self.play(FadeIn(tab[0], shift=UP * 0.56), run_time=0.72)
        self.play(FadeIn(tab[1]), run_time=0.62)
        processes = [
            record(word, width, 0.62, color, (x, -2.61, 0), 28)
            for word, width, color, x in (("Psychological", 2.75, VIOLET, -1.62),
                                         ("Biological", 2.27, BLUE, 1.10),
                                         ("Developmental", 2.92, "#EDCFA3", 3.94))
        ]
        for phrase, chip in zip(("psychological", "biological", "developmental processes"), processes):
            self.at(phrase, lead=0.22)
            self.play(FadeIn(chip), run_time=0.36)
        self.at("disorders usually", lead=0.35)
        self.play(FadeOut(VGroup(*processes)), run_time=0.48)
        self.at("daily activities", lead=0.48)
        self.play(page.animate.shift(LEFT * 0.51), run_time=0.67)
        self.play(LaggedStart(*[Rotate(row[0], angle=angle) for row, angle in
                                zip(page[2:], (0.25, -0.31, 0.22))],
                              lag_ratio=0.52), run_time=1.09)
        self.finish()


class S03ContextAndSupport(InterviewScene):
    def construct(self):
        note = distress_note(defined=True)
        note[0].set_fill("#BA9CE5")
        page = daily_page(difficult=True)
        tab = dysfunction_tab()
        context = context_card()
        nested = nested_distress().shift(RIGHT * 0.52)
        support = support_card()
        diagnosis = empty_diagnosis()
        self.add(folder(), portrait(), tab, note, page)
        self.at("clinician also asks")
        self.play(FadeOut(tab, shift=UP * 0.42), run_time=0.82)
        self.at("person's community", lead=0.61)
        self.play(FadeOut(VGroup(*note[2:])), run_time=0.64)
        self.play(FadeOut(note[1]), ReplacementTransform(note[0], nested[0]), run_time=1.13)
        self.remove(nested[0])
        self.add(context[0], nested[0])
        self.play(FadeIn(context[1]), FadeIn(nested[1]), run_time=0.76)
        self.at("responses expected", lead=0.34)
        self.play(nested.animate.shift(LEFT * 0.52), context[0].animate.set_fill("#94CB7B"),
                  run_time=1.23)
        self.at("common stressor", lead=0.30)
        self.play(FadeIn(diagnosis, shift=UP * 0.29), run_time=1.21)
        self.at("still seek support", lead=0.63)
        self.play(FadeIn(support[0], shift=RIGHT * 0.83), run_time=1.27)
        self.play(FadeIn(support[1]), run_time=0.62)
        self.at("no diagnosis", lead=0.42)
        self.play(diagnosis.animate.shift(DOWN * 0.25),
                  run_time=0.84)
        self.finish()


class S04Biomedical(InterviewScene):
    def construct(self):
        context = context_card()
        context[0].set_fill("#94CB7B")
        diagnosis = empty_diagnosis().shift(DOWN * 0.25)
        daily = daily_page(difficult=True)
        note = nested_distress()
        person = portrait()
        support = support_card()
        blue = biomedical_page()
        distress = record("Distress", 2.18, 0.85, VIOLET, SUPPORT, 34)
        drawing = brain()
        neurons = nerve_ends()
        self.add(folder(), person, context, note, diagnosis, support, daily)
        self.at("once a clinician")
        self.play(FadeOut(diagnosis), FadeOut(support, shift=UP * 0.34), run_time=1.32)
        self.at("different question", lead=0.27)
        self.play(FadeOut(context, shift=UP * 0.20), FadeOut(daily, shift=RIGHT * 0.69),
                  FadeOut(note), run_time=1.46)
        self.at("what might cause", lead=0.64)
        self.play(FadeIn(blue[0], shift=UP * 0.66), FadeIn(distress, shift=DOWN * 0.27),
                  run_time=1.35)
        self.at("biomedical model", lead=0.30)
        self.play(FadeIn(blue[1]), run_time=0.91)
        self.at("physical causes", lead=0.43)
        self.play(Create(drawing), run_time=1.34)
        self.at("brain injury", lead=0.35)
        injury = print_at("Brain injury", 1.15, -1.48, 31)
        self.play(FadeIn(injury), run_time=0.69)
        self.at("change in chemical", lead=0.28)
        signaling = print_at("Chemical signaling", 1.15, -1.51, 31)
        self.play(ReplacementTransform(drawing, neurons), swap(injury, signaling, run_time=1.21),
                  run_time=1.40)
        self.at("between nerve cells", lead=0.31)
        signal = Dot([0.58, -0.08, 0], radius=0.13, color=INK)
        self.play(FadeIn(signal), run_time=0.32)
        self.play(signal.animate.move_to([1.72, -0.08, 0]), run_time=1.67)
        self.finish()


class S05InteractingCauses(InterviewScene):
    def construct(self):
        blue = biomedical_page()
        left_person, person = portrait(), model_portrait()
        distress = record("Distress", 2.18, 0.85, VIOLET, SUPPORT, 34)
        neurons = nerve_ends()
        signal = Dot([1.72, -0.08, 0], radius=0.13, color=INK)
        signaling = print_at("Chemical signaling", 1.15, -1.51, 31)
        biological, psychological, social = influence_cards()
        open_height = biological[0].height
        biological[0].stretch_to_fit_height(0.72, about_edge=DOWN)
        heading = model_heading()
        self.add(folder(), left_person, distress, blue, neurons, signal, signaling)
        self.at("the biosecosocial model")
        self.play(FadeOut(VGroup(blue[1], neurons, signal, signaling)),
                  FadeOut(distress), run_time=1.38)
        self.play(ReplacementTransform(blue[0], biological[0]),
                  ReplacementTransform(left_person, person), run_time=1.32)
        self.at("influences work together", lead=0.23)
        self.play(FadeIn(heading), run_time=0.86)
        self.at("for depression", lead=0.25)
        self.play(biological[0].animate.stretch_to_fit_height(open_height, about_edge=DOWN),
                  run_time=0.86)
        self.play(FadeIn(biological[1]), run_time=0.58)
        self.at("harsh self criticism", lead=0.87)
        self.play(FadeIn(psychological[0], shift=UP * 0.53), run_time=0.77)
        self.play(FadeIn(psychological[1]), run_time=0.54)
        self.at("isolation", lead=0.57)
        self.play(FadeIn(social[0], shift=UP * 0.53), run_time=0.70)
        self.play(FadeIn(social[1]), run_time=0.61)
        self.at("to understand", lead=0.42)
        joined = influence_cards(together=True)
        cards = (biological, psychological, social)
        self.play(
            *[card[1].animate.match_y(target[1]) for card, target in zip(cards, joined)],
            *[card[0].animate.stretch_to_fit_height(target[0].height).set_y(target.get_y())
              for card, target in zip(cards, joined)],
            run_time=1.23,
        )
        self.at("biology psychology", lead=0.30)
        self.play(biological.animate.match_x(joined[0]), run_time=0.88)
        self.play(psychological[0].animate.set_fill(joined[1][0].get_fill_color()), run_time=0.81)
        self.at("social conditions interact", lead=0.33)
        self.play(social.animate.match_x(joined[2]), run_time=1.28)
        self.finish()


class S06Predict(InterviewScene):
    def construct(self):
        pages, people, inherited, contexts, question = sibling_pages()
        person = model_portrait()
        heading = model_heading()
        influences = influence_cards(together=True)
        self.add(folder(), person, heading, *influences)
        self.at("consider two siblings")
        self.play(FadeOut(VGroup(heading, *influences)), run_time=0.50)
        person.set_z_index(1)
        people[0].set_z_index(1)
        people[1].set_z_index(1)
        self.play(FadeIn(pages), ReplacementTransform(person, people[0]),
                  FadeIn(people[1], shift=RIGHT * 0.72), run_time=1.15)
        self.at("similar inherited vulnerability", lead=0.37)
        self.play(LaggedStart(*[FadeIn(tab, shift=UP * 0.40) for tab in inherited],
                              lag_ratio=0.18), run_time=1.48)
        self.at("one has steady support", lead=0.31)
        self.play(FadeIn(contexts[0], shift=UP * 0.48), run_time=1.18)
        self.at("the other lives", lead=0.20)
        self.play(FadeIn(contexts[1], shift=UP * 0.48), run_time=1.26)
        self.at("if their inherited", lead=0.24)
        self.play(*[tab[0].animate.set_fill("#AFE9F0") for tab in inherited], run_time=1.18)
        self.at("do we have to expect", lead=0.10)
        self.play(FadeIn(question, shift=DOWN * 0.16), run_time=2.99, rate_func=linear)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = DESK
        pages, people, inherited, contexts, question = sibling_pages()
        for tab in inherited:
            tab[0].set_fill("#AFE9F0")
        self.add(folder(), pages, *people, *inherited, *contexts, question)
        self.wait(float(os.environ["KX_DURATION"]))


class S08DiathesisStress(InterviewScene):
    def construct(self):
        pages, people, inherited, contexts, question = sibling_pages()
        for tab in inherited:
            tab[0].set_fill("#AFE9F0")
        coping = coping_insets()
        hormones = [hormone_inset(x) for x in (LEFT_PAGE, RIGHT_PAGE)]
        self.add(folder(), pages, *people, *inherited, *contexts, question)
        self.at("their paths can diverge")
        answer = print_at("Their paths can diverge", 0, 2.55, 39, serif=True)
        self.play(FadeOut(question, shift=UP * 0.19, rate_func=linear), run_time=0.48)
        self.play(FadeIn(answer), run_time=0.84)
        self.at("interprets and copes", lead=0.65)
        self.play(*[FadeOut(obj) for obj in people],
                  *[FadeIn(obj, shift=UP * 0.35) for obj in coping], run_time=1.21)
        self.at("shape the body's response", lead=0.42)
        self.play(*[obj.animate.shift(UP * 0.74) for obj in coping], run_time=0.98)
        self.play(*[FadeIn(obj, shift=UP * 0.34) for obj in hormones], run_time=1.02)
        self.at("stress hormones", lead=0.02)
        self.play(*[m.animate.shift(UP * delta) for h, offsets in
                    zip(hormones, ((0.14, -0.10, 0.08), (-0.11, 0.11, -0.06)))
                    for m, delta in zip(h[2], offsets)], run_time=0.95)
        self.at("the diathesis stress model", lead=0.23)
        model = print_at("Diathesis-stress model", 0, 2.55, 39, serif=True)
        self.play(swap(answer, model, run_time=1.26),
                  *[FadeOut(obj, shift=UP * 0.32) for obj in coping + hormones], run_time=1.26)
        self.at("existing vulnerability", lead=0.31)
        self.play(*[obj.animate.shift(UP * 1.67) for obj in inherited], run_time=1.22)
        self.at("called a diathesis", lead=0.18)
        diathesis = [print_at("Diathesis", x, 1.36, 28) for x in (LEFT_PAGE, RIGHT_PAGE)]
        self.play(*[FadeIn(obj) for obj in diathesis], run_time=0.86)
        self.at("life stress", lead=0.60)
        stress = print_at("Life stress", 0, 1.94, 28)
        markers = [Dot([x, 1.59, 0], radius=0.095, color="#A45B26") for x in (-0.32, 0.32)]
        contact_points = (inherited[0][0].get_right() + RIGHT * 0.095,
                          inherited[1][0].get_left() + LEFT * 0.095)
        self.play(FadeIn(stress), *[FadeIn(marker) for marker in markers], run_time=0.19)
        self.play(*[marker.animate.move_to(point) for marker, point in zip(markers, contact_points)],
                  *[obj.animate.set_y(-0.40) for obj in contexts], run_time=0.39)
        paths = possible_paths(contexts)
        path_caption = print_at("Possible paths (schematic)", 0, -2.48, 28)
        self.play(*[LaggedStart(*[Create(seg) for seg in path], lag_ratio=0.40) for path in paths],
                  *[tab[0].animate.set_fill("#84D4E8") for tab in inherited],
                  FadeIn(path_caption), run_time=0.91)
        self.finish()


class S09PolygenicRisk(InterviewScene):
    def construct(self):
        pages, _, inherited, _, _ = sibling_pages()
        blue = paper(6.74, 3.87, BLUE, (-1.98, -0.15, 0))
        context = record("Environment", 3.25, 1.82, GREEN, (3.57, -0.14, 0), 32)
        heading = print_at("Inherited vulnerability", -1.98, 2.39, 40, serif=True)
        field_label = print_at("Genetic effects (schematic)", -1.98, -1.59, 28)
        field = paper(2.43, 1.90, "#347D95", (-0.34, -0.15, 0))
        marks = VGroup()
        rng = np.random.default_rng(27)
        for x in np.linspace(-4.52, -2.15, 8):
            for y in np.linspace(-0.97, 0.82, 6):
                dx, dy = rng.uniform(-0.09, 0.09, size=2)
                marks.add(Dot([x + dx, y + dy, 0], radius=0.044, color="#25556B"))
        self.add(folder(), pages, inherited[1].shift(UP * 1.67))
        self.at("that vulnerability")
        self.play(FadeOut(pages[1], shift=LEFT * 1.32),
                  ReplacementTransform(inherited[1][0], blue),
                  ReplacementTransform(inherited[1][1], heading), run_time=1.62)
        self.at("many genes", lead=0.37)
        self.play(LaggedStart(*[FadeIn(mark) for mark in marks], lag_ratio=0.032), run_time=1.64)
        self.at("inherited risk", lead=0.30)
        polygenic = print_at("Polygenic risk", -1.98, 2.39, 40, serif=True)
        self.play(swap(heading, polygenic, run_time=1.28), FadeIn(field), run_time=1.28)
        self.at("thousands of small", lead=0.42)
        rng = np.random.default_rng(4)
        destinations = np.array([[-0.34 + x, -0.15 + y, 0] for x, y in
                                 rng.uniform([-0.94, -0.69], [0.94, 0.69], size=(len(marks), 2))])
        self.play(LaggedStart(*[mark.animate.move_to(to).set_color("#B1E8F3")
                                for mark, to in zip(marks, destinations)], lag_ratio=0.032),
                  FadeIn(field_label), run_time=2.86)
        self.at("researchers are still testing", lead=0.18)
        first = paper(10.85, 4.42, "#FFF9EE", (0, -0.28, 0))
        second = paper(10.62, 4.36, "#EFDBB8", (-0.15, -0.13, 0))
        self.play(FadeIn(context, shift=LEFT * 0.59), run_time=1.37)
        self.at("genes and environments", lead=0.34)
        self.play(context.animate.shift(LEFT * 0.22), run_time=0.88)
        self.at("the evidence varies", lead=0.35)
        self.add(first, second)
        self.bring_to_front(blue, polygenic, field, marks, field_label, context)
        self.play(second.animate.shift(RIGHT * 0.37 + DOWN * 0.23), run_time=0.91)
        self.play(FadeOut(second, shift=LEFT * 0.64), run_time=1.25)
        self.finish()


class S10Prevalence(InterviewScene):
    def construct(self):
        sheet, heading, population, track, fraction, fill, value, result, footer = prevalence_report()
        person = portrait()
        self.add(folder(), person)
        self.at("surveys show")
        self.play(FadeOut(person, shift=LEFT * 0.42), run_time=0.72)
        self.play(FadeIn(sheet, shift=UP * 0.61), run_time=1.21)
        self.at("2022 u s survey", lead=0.20)
        self.play(FadeIn(heading), run_time=1.01)
        self.at("past year", lead=0.55)
        self.play(FadeIn(track, shift=UP * 0.18), run_time=0.76)
        self.play(FadeIn(population), run_time=0.54)
        self.at("estimated that", lead=0.14)
        self.add(fill)
        self.play(fraction.animate.set_value(value), run_time=1.48)
        self.at("of adults had", lead=0.26)
        self.play(FadeIn(result), run_time=0.79)
        self.at("excludes developmental", lead=0.39)
        self.play(FadeIn(footer[0], shift=UP * 0.31), run_time=1.02)
        self.at("substance use", lead=0.42)
        self.play(FadeIn(footer[1], shift=UP * 0.31), run_time=1.03)
        self.finish()


class S11Comorbidity(InterviewScene):
    def construct(self):
        page, year, adults, band, _, shade, _, label, exclusions = prevalence_report(complete=True)
        shade.clear_updaters()
        last_report = VGroup(page, year, adults, band, shade, label, *exclusions)
        person = portrait((0, 0.48, 0))
        a, b = criteria_slips()
        sheet, heading, population, track, fraction, fill, value, result, footer = comorbidity_report()
        period, = footer
        self.add(folder(), last_report)
        self.at("surveys also count")
        self.play(FadeOut(last_report, shift=LEFT * 0.66), run_time=0.92)
        self.play(FadeIn(person, shift=DOWN * 0.22), run_time=0.88)
        self.at("someone meets criteria", lead=0.37)
        self.play(FadeIn(a, shift=RIGHT * 0.59), run_time=1.24)
        self.at("two or more", lead=0.41)
        self.play(FadeIn(b, shift=LEFT * 0.57), run_time=1.26)
        self.at("same period", lead=0.13)
        portrait_period = period[1].copy().set_y(-2.55)
        self.play(FadeIn(portrait_period), run_time=0.76)
        self.at("in another u s survey", lead=0.30)
        self.play(FadeOut(VGroup(person, a, b, portrait_period), shift=UP * 0.44), run_time=0.72)
        self.play(FadeIn(sheet, shift=UP * 0.51), run_time=1.07)
        self.play(FadeIn(heading), run_time=0.70)
        self.at("adults who met criteria", lead=0.23)
        self.play(FadeIn(population), FadeIn(track, shift=UP * 0.15), run_time=1.34)
        self.at("that year", lead=0.22)
        self.play(FadeIn(period), run_time=0.81)
        self.at("forty five percent", lead=0.26)
        self.add(fill)
        self.play(fraction.animate.set_value(value), run_time=1.12)
        self.at("met criteria for at least", lead=0.25)
        self.play(FadeIn(result), run_time=1.13)
        self.finish()


class S12Return(InterviewScene):
    def construct(self):
        a, b = criteria_slips()
        person = portrait()
        vulnerability = record("Shared vulnerability", 4.70, 0.86, BLUE, (0.30, -1.66, 0), 32)
        overlap = print_at("Overlapping criteria?", 0, 2.15, 39, serif=True)
        shared = print_at("Shared vulnerabilities?", 0, 2.15, 39, serif=True)
        report, heading, population, band, _, shade, _, label, footer = comorbidity_report(complete=True)
        self.add(folder(), report, heading, population, band, shade, label, *footer)
        shade.clear_updaters()
        self.at("overlapping criteria")
        self.play(FadeOut(VGroup(heading, population, band, shade, label, *footer)), run_time=0.46)
        a[1].shift(LEFT * 0.27)
        b[1].shift(RIGHT * 0.27)
        self.play(FadeIn(a, shift=RIGHT * 0.38), FadeIn(b, shift=LEFT * 0.38),
                  run_time=0.55)
        self.play(a.animate.shift(RIGHT * 0.16), b.animate.shift(LEFT * 0.13),
                  FadeIn(overlap), run_time=0.67)
        self.at("shared vulnerabilities", lead=0.16)
        self.play(a.animate.shift(LEFT * 0.32 + UP * 1.24),
                  b.animate.shift(RIGHT * 0.10 + UP * 1.24), run_time=0.96)
        self.play(swap(overlap, shared, run_time=0.71), FadeIn(vulnerability, shift=UP * 0.37),
                  run_time=0.89)
        self.at("diagnoses can occur", lead=0.35)
        self.play(a[1].animate.move_to(a[0]), b[1].animate.move_to(b[0]), run_time=1.20)
        self.at("survey leaves those", lead=0.28)
        self.play(FadeOut(shared, shift=UP * 0.22), vulnerability[0].animate.set_fill("#84D4E8"),
                  run_time=1.25)
        self.at("back at the folder", lead=0.49)
        self.play(FadeOut(VGroup(report, a, b, vulnerability), shift=UP * 0.28), run_time=0.96)
        context = context_card()
        context[0].set_fill("#D3EAC8")
        note = nested_distress()
        page = daily_page()
        self.play(FadeIn(person), FadeIn(page, shift=UP * 0.43), run_time=0.93)
        self.at("context helps us interpret", lead=0.27)
        self.play(FadeIn(context, shift=RIGHT * 0.34), run_time=0.80)
        self.play(FadeIn(note, shift=UP * 0.40), run_time=1.03)
        self.at("understanding a disorder", lead=0.32)
        biology = record("Biology", 2.08, 0.64, BLUE, (-2.10, -1.85, 0), 28)
        psychology = record("Psychology", 2.63, 0.64, VIOLET, (-0.98, -1.11, 0), 28)
        social = record("Social", 2.02, 0.64, GREEN, (0.17, -1.85, 0), 28)
        self.play(LaggedStart(FadeIn(biology), FadeIn(psychology), FadeIn(social), lag_ratio=0.55),
                  run_time=1.10)
        self.at("influences fit together", lead=0.28)
        self.play(psychology.animate.shift(DOWN * 0.13),
                  biology.animate.shift(RIGHT * 0.07 + UP * 0.08),
                  social.animate.shift(LEFT * 0.07 + UP * 0.08), run_time=1.27)
        self.finish()


class S99End(EndCard):
    LINE = "Judge disorders in context and trace how causes interact."
