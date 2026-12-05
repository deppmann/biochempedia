"""Diagnostic Agreement and Stigma, viewed from above on one interview desk.

Colour map: teal identifies the person, violet marks experiences and ratings,
blue identifies biological explanations, green identifies social and cultural
context, and amber marks daily activities. Records are cream with navy ink.
"""

from bp_parts import *
from bp_style import EndCard

DESK = "#121C2D"
NAVY = "#18263C"
FOLDER = "#E5CCA3"
PAPER = "#F8EEDC"
RECORD = "#FFF7EA"
EDGE = "#B9A184"
RULE = "#C9B99D"
VIOLET = "#C1A8E8"
AMBER = "#F2C47A"
TEAL_PAPER = "#B9E3E0"

LEFT_VISIT = -3.82
RIGHT_VISIT = 3.82
VISIT_Y = -0.45
PERSON_AT = (0, -0.05)
QUESTION = "Independent judgments?"


def pt(x, y):
    return np.array([x, y, 0.0])


def sheet(w, h, x=0, y=0, color=PAPER, radius=0.11):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_width=0,
        fill_color=color, fill_opacity=1,
    ).move_to(pt(x, y))


def paper_label(text, x, y, size=32, width=5.0):
    return fit_text(text, max_w=width, size=size, min_size=28, color=NAVY, weight=SEMIBOLD).move_to(pt(x, y))


def slip(text, w, h, x, y, color=PAPER, size=32):
    return VGroup(sheet(w, h, x, y, color), paper_label(text, x, y, size, w - 0.44))


def folder(scene):
    """Lay out the same open folder for every view of the desk."""
    scene.camera.background_color = ManimColor(DESK)
    tab = sheet(4.03, 0.66, -3.67, 2.92, FOLDER, radius=0.13)
    edge = sheet(12.55, 6.27, 0.03, -0.10, FOLDER, radius=0.22)
    body = sheet(12.06, 5.87, 0, -0.06, PAPER, radius=0.16)
    scene.add(VGroup(tab, edge, body))


def portrait(x=PERSON_AT[0], y=PERSON_AT[1]):
    card = sheet(2.18, 2.42, color=TEAL_PAPER, radius=0.13)
    head = Circle(radius=0.33, stroke_width=0, fill_color=NAVY, fill_opacity=1).shift(UP * 0.40)
    shoulders = RoundedRectangle(
        width=1.21, height=0.71, corner_radius=0.33, stroke_width=0,
        fill_color=NAVY, fill_opacity=1,
    ).shift(DOWN * 0.39)
    field = Circle(radius=0.91, stroke_width=0, fill_color=TEAL, fill_opacity=1)
    return VGroup(card, field, head, shoulders).move_to(pt(x, y))


def community(x=0, y=-1.97):
    return slip("Community\ncontext", 3.34, 1.08, x, y, GREEN, 29)


def manual_tab():
    return slip("Diagnostic manual", 4.46, 0.73, 0, 2.19, FOLDER, 34)


def writing(x, y, color=NAVY):
    return VMobject(stroke_width=3.5, stroke_color=color).set_points_as_corners([
        pt(x - 0.62, y), pt(x - 0.44, y + 0.16), pt(x - 0.28, y - 0.08),
        pt(x - 0.04, y + 0.13), pt(x + 0.13, y - 0.04), pt(x + 0.43, y + 0.08),
    ])


def rating_mark(x, y):
    return RoundedRectangle(
        width=0.66, height=0.28, corner_radius=0.09, stroke_width=0,
        fill_color=VIOLET, fill_opacity=1,
    ).move_to(pt(x, y))


def visit(x, state="blank"):
    page = sheet(3.72, 4.10, x, VISIT_Y, RECORD)
    backing = sheet(3.80, 4.19, x + 0.035, VISIT_Y - 0.06, EDGE)
    if state == "back":
        return VGroup(backing, sheet(3.72, 4.10, x, VISIT_Y, "#EBDABB"))
    lines = VGroup(*[
        Line(pt(x - 1.38, y), pt(x + 1.38 if i < 2 else x + 0.65, y), color=RULE, stroke_width=2.4)
        for i, y in enumerate((0.81, 0.42, 0.03))
    ])
    well = RoundedRectangle(
        width=2.75, height=1.15, corner_radius=0.11, stroke_color=EDGE, stroke_width=2,
        fill_color="#F1E4CF", fill_opacity=1,
    ).move_to(pt(x, -1.31))
    contents = {
        "blank": VGroup(),
        "sealed": sheet(2.43, 0.71, x, -1.31, "#DDCAA9"),
        "match": VGroup(sheet(2.43, 0.71, x, -1.31, "#E5D6F5"), rating_mark(x, -1.31)),
        "recorded": writing(x + 0.07, -1.31, VIOLET),
    }[state]
    return VGroup(backing, page, lines, well, contents)


def angled(page):
    return page.rotate(-9 * DEGREES).shift(UP * 0.07)


def prediction_question():
    question = question_card(QUESTION, y=2.20, color=NAVY, size=43).move_to(pt(0, 2.20))
    return VGroup(sheet(7.42, 0.89, 0, 2.20, "#C3AA84"), question)


def prediction_visits():
    return angled(visit(LEFT_VISIT, "match")), visit(RIGHT_VISIT, "match")


def hand_at(x, ink_y, skin, sleeve):
    """A top-down writing hand, anchored at the pen's tip."""
    cuff = sheet(0.69, 0.57, 0.71, -0.93, sleeve)
    palm = Ellipse(width=0.85, height=0.58, stroke_width=0, fill_color=skin, fill_opacity=1)
    palm.rotate(-30 * DEGREES).move_to(pt(0.62, -0.57))
    finger = sheet(0.56, 0.22, 0.37, -0.34, skin).rotate(-35 * DEGREES)
    pen = Line(pt(0.04, -0.05), pt(0.58, -0.73), color=NAVY, stroke_width=7)
    tip = Line(ORIGIN, pt(0.09, -0.11), color=NAVY, stroke_width=3)
    return VGroup(cuff, palm, finger, pen, tip).shift(pt(x, ink_y))


def record(scene, x, skin, sleeve):
    ink = writing(x, -1.31, VIOLET)
    trace = ink.copy()
    start = ink.get_start()
    hand = hand_at(*start[:2], skin, sleeve)
    grip = hand.get_center() - start
    scene.play(FadeIn(hand, shift=UP * 0.38), run_time=0.43)
    scene.play(
        Create(ink), UpdateFromAlphaFunc(hand, lambda m, t: m.move_to(trace.point_from_proportion(t) + grip)),
        run_time=1.07, rate_func=linear,
    )
    cover = sheet(2.43, 0.71, x, -1.31, "#DDCAA9")
    scene.play(FadeOut(hand, shift=DOWN * 0.30), GrowFromEdge(cover, UP), run_time=0.47)
    scene.remove(ink)
    return cover


def report_tab(text, w=4.82, x=0, y=-1.98):
    return slip(text, w, 0.85, x, y, RECORD, 34)


def reliability_tab():
    return slip("Diagnostic reliability", 5.50, 0.88, 0, 2.19, "#C3AA84", 36)


def criteria_page():
    return sheet(10.06, 4.12, 0, -0.62, RECORD)


def manual_cover(name, x):
    return slip(name, 3.16, 0.82, x, 2.02, FOLDER, 33)


def manual_leaf(x):
    return sheet(3.16, 1.34, x, 0.94, "#F1E4CF")


def symptom(x, y):
    return slip("Symptoms", 2.60, 0.83, x, y, VIOLET, 32)


def culture_page():
    return sheet(6.58, 4.70, 2.46, -0.11, GREEN, radius=0.18)


def culture_prompts():
    return (
        paper_label("Cultural Formulation\nInterview", 2.46, 1.28, 36, 5.9),
        report_tab("Meaning of the problem", 5.34, 2.46, -0.37),
        report_tab("Help that fits", 5.34, 2.46, -1.58),
    )


def hospital_icon(x, y):
    doorway = Rectangle(width=1.30, height=1.27, color=NAVY, stroke_width=3).move_to(pt(x, y - 0.24))
    door_seam = Line(pt(x, y + 0.39), pt(x, y - 0.87), color=NAVY, stroke_width=2.5)
    lintel = sheet(1.82, 0.17, x, y + 0.53, EDGE, radius=0.08)
    cross = VGroup(
        Line(pt(x - 0.16, y + 0.87), pt(x + 0.16, y + 0.87), color=NAVY, stroke_width=3.4),
        Line(pt(x, y + 0.71), pt(x, y + 1.03), color=NAVY, stroke_width=3.4),
    )
    return VGroup(doorway, door_seam, lintel, cross)


def hospital_report():
    page = sheet(5.55, 5.29, -2.43, -0.13, RECORD)
    name = paper_label("Rosenhan report", -2.43, 1.89, 38)
    date = paper_label("1973", -2.43, 1.20, 31)
    door = hospital_icon(-2.43, -0.28)
    stamp = slip("Discredited", 3.18, 0.76, -2.43, -1.99, "#EAC0B4", 34)
    return page, name, date, door, stamp


def positive_account():
    page = sheet(4.30, 4.32, 2.95, -0.18, RECORD)
    title = paper_label("Positive stay", 2.95, 1.12, 38, 3.6)
    lines = VGroup(*[Line(pt(1.59, y), pt(end, y), color=RULE, stroke_width=2.9)
                     for y, end in ((0.23, 4.27), (-0.24, 4.27), (-0.71, 3.51))])
    return VGroup(page, title, lines)


def kappa_report():
    page = sheet(10.98, 5.45, 0, -0.09, RECORD)
    # The left extension indicates the region below zero. It carries no data points.
    scale = Plot(box=(-2.65, 4.48, 0.11, 0.27), xr=(0, 1), yr=(0, 1), color=NAVY, stroke=4)
    p0, p1 = scale.pt(0, 0), scale.pt(1, 0)
    title = paper_label("Intraclass kappa", 0, 2.12, 42)
    zero = VGroup(
        Line(p0 + DOWN * 0.14, p0 + UP * 0.16, color=NAVY, stroke_width=4),
        paper_label("0 · Chance", p0[0], -0.49, 31),
    )
    one = VGroup(
        Line(p1 + DOWN * 0.14, p1 + UP * 0.16, color=NAVY, stroke_width=4),
        paper_label("1 · Perfect", p1[0] - 0.28, -0.49, 31),
    )
    score = scale.pt(0.56, 0)
    marker = Dot(score, radius=0.16, color=NAVY, stroke_width=2, stroke_color=VIOLET)
    card = sheet(4.78, 1.27, score[0], 1.03, VIOLET)
    condition = paper_label("Bipolar I disorder", score[0], 1.33, 34, 4.34)
    value = paper_label("0.56 · Good", score[0], 0.83, 34, 4.34)
    stem = Line(score + UP * 0.16, card.get_bottom() + DOWN * 0.03, color=NAVY, stroke_width=2.7)
    start = pt(-4.82, p0[1])
    extension = Line(start, p0, color=NAVY, stroke_width=4)
    bracket_end = p0 + LEFT * 0.19
    negative_center = (start[0] + bracket_end[0]) / 2
    bracket = VGroup(
        VMobject(stroke_width=4, stroke_color=NAVY).set_points_as_corners([
            start + DOWN * 0.15, start + DOWN * 0.36,
            bracket_end + DOWN * 0.36, bracket_end + DOWN * 0.15,
        ]),
        paper_label("Below 0", negative_center, -0.95, 28),
    )
    category = paper_label("Some other\ncategories", negative_center, -1.89, 31)
    return page, scale, title, zero, one, marker, card, condition, value, stem, extension, bracket, category


def validity_page():
    return sheet(5.43, 4.88, 2.59, -0.09, "#EBD6B4")


def validity_heading():
    return slip("Validity", 3.54, 1.01, 2.59, 1.57, "#C3AA84", 42)


def schematic_course():
    start, end = pt(1.45, -0.54), pt(3.73, -0.54)
    path = DashedLine(start + DOWN * 0.62, end + DOWN * 0.62, color=NAVY, stroke_width=3.2)
    scope = scope_tag("schematic", size=28, color=NAVY).move_to(pt(2.59, -1.75))
    return start, end, path, scope


def agreement_tab():
    return slip("Agreement", 3.55, 0.85, -3.13, 1.62, FOLDER, 34)


def agreement_page():
    return sheet(4.81, 3.79, -3.13, -0.75, RECORD)


def agreement_records():
    return VGroup(*[
        VGroup(sheet(3.42, 0.62, -3.13, y, "#F1E4CF"), writing(-3.13 + dx, y, "#8B6DB7"))
        for y, dx in ((-0.28, -0.30), (-1.22, 0.30))
    ])


def survey_page():
    return sheet(10.48, 5.32, 0, -0.11, RECORD)


def survey_comparison():
    earlier = slip("2006", 3.04, 1.04, -2.65, -2.02, FOLDER, 44)
    later = slip("2018", 3.04, 1.04, 2.65, -1.57, FOLDER, 44)
    rise = Arrow(earlier.get_right(), later.get_left(), buff=0.18, color=NAVY, stroke_width=6)
    return earlier, later, rise


def survey_description():
    return (
        slip("Symptoms only", 5.03, 0.84, 0, 1.82, VIOLET, 37),
        paper_label("Major depression symptoms", 0, 0.96, 30, 7.00),
        report_tab("Work closely together?", 6.10, 0, 0.14),
        paper_label("Willingness rose", 0, -0.68, 36),
    )


def messages():
    biological = slip("Biological or genetic", 4.58, 1.18, -3.53, 1.05, BLUE, 34)
    comparison = slip("Psychosocial or no\nexplanation", 4.58, 1.18, 3.53, 1.05, RECORD, 33)
    return biological, comparison


def less_blame():
    return report_tab("Less blame", 4.58, -3.53, -0.45)


def recovery_result(uncertain=False):
    text = "Similar tendency,\nuncertain" if uncertain else "More recovery\npessimism"
    return slip(text, 4.58, 1.22, -3.53, -1.76, RECORD, 33)


def closing_report(text, x):
    tab = sheet(1.35, 0.40, x - 0.91, 0.93, FOLDER)
    body = sheet(3.84, 2.35, x, -0.29, RECORD)
    return VGroup(VGroup(tab, body), paper_label(text, x, -0.29, 38))


class S00Hook(SpokenScene):
    def construct(self):
        folder(self)
        left, right = visit(LEFT_VISIT), visit(RIGHT_VISIT)
        person, context, manual = portrait(), community(), manual_tab()
        self.add(left, right, person, context)
        self.at("Context shapes diagnosis")
        self.play(context.animate.shift(UP * 0.10), run_time=1.12)
        self.at("Does a shared manual")
        self.play(FadeOut(context, shift=UP * 0.52), run_time=0.63)
        self.play(FadeIn(manual, shift=RIGHT * 0.67), run_time=0.91)
        self.at("Two clinicians interview")
        self.play(person.animate.shift(LEFT * 1.05), run_time=1.30)
        record(self, LEFT_VISIT, "#BC896E", "#17636B")
        self.at("the same criteria")
        self.play(manual.animate.shift(DOWN * 0.12), person.animate.shift(RIGHT * 2.10), run_time=1.32)
        self.at("each writes down")
        record(self, RIGHT_VISIT, "#95624C", "#695379")
        self.play(person.animate.move_to(pt(*PERSON_AT)), run_time=0.50)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Models of Psychopathology, Diagnosis and Stigma"
    TITLE = "Diagnostic Agreement and Stigma"

    def construct(self):
        folder(self)
        left, right = visit(LEFT_VISIT, "sealed"), visit(RIGHT_VISIT, "sealed")
        person = portrait()
        manual = manual_tab().shift(DOWN * 0.12)
        title = fit_text(self.TITLE, max_w=10.2, size=47, min_size=35, color=NAVY, font=TITLE_FONT)
        title.move_to(pt(0, 1.55))
        lesson = paper_label(self.LESSON, 0, 2.32, 34, 11.0)
        self.add(left, right, person, manual)
        self.play(FadeOut(manual, shift=UP * 0.2),
                  left.animate.scale(0.95).shift(DOWN * 0.37),
                  right.animate.scale(0.95).shift(DOWN * 0.37),
                  person.animate.shift(DOWN * 0.22), run_time=0.35)
        self.play(FadeIn(title), FadeIn(lesson), run_time=0.72)
        self.finish()


class S02SharedCriteria(SpokenScene):
    def construct(self):
        folder(self)
        left, right = visit(LEFT_VISIT, "sealed"), visit(RIGHT_VISIT, "sealed")
        manual = manual_tab()
        person = portrait()
        self.add(left, right, manual, person)
        self.at("Two shared manuals")
        self.play(FadeOut(left, shift=LEFT * 0.33), FadeOut(right, shift=RIGHT * 0.33),
                  FadeOut(person), FadeOut(manual, shift=UP * 0.15), run_time=0.58)
        page = criteria_page()
        self.play(GrowFromEdge(page, UP), run_time=0.65)
        dsm, icd = manual_cover("DSM-5-TR", -2.06), manual_cover("ICD-11", 2.06)
        self.at("DSM -5 -TR", lead=0.52)
        self.play(FadeIn(dsm, shift=DOWN * 0.36), run_time=0.78)
        self.play(GrowFromEdge(manual_leaf(-2.06), UP), run_time=0.81)
        self.at("ICD -11", lead=0.60)
        self.play(FadeIn(icd, shift=DOWN * 0.36), run_time=0.76)
        self.play(GrowFromEdge(manual_leaf(2.06), UP), run_time=0.78)
        self.at("the criteria describe")
        self.play(FadeIn(symptom(-3.19, -0.51), shift=DOWN * 0.75), run_time=0.77)
        self.at("how long they last")
        self.play(FadeIn(slip("Duration", 2.60, 0.83, 0, -0.51, "#EBDABB"),
                         shift=DOWN * 0.75), run_time=0.83)
        self.at("affect daily life", lead=0.60)
        self.play(FadeIn(slip("Daily life", 2.60, 0.83, 3.19, -0.51, AMBER),
                         shift=DOWN * 0.75), run_time=0.86)
        self.finish()


class S03CulturalContext(SpokenScene):
    def construct(self):
        folder(self)
        page = criteria_page()
        dsm, icd = manual_cover("DSM-5-TR", -2.06), manual_cover("ICD-11", 2.06)
        leaves = VGroup(manual_leaf(-2.06), manual_leaf(2.06))
        experiences = symptom(-3.19, -0.51)
        duration = slip("Duration", 2.60, 0.83, 0, -0.51, "#EBDABB")
        daily = slip("Daily life", 2.60, 0.83, 3.19, -0.51, AMBER)
        self.add(page, dsm, icd, leaves, experiences, duration, daily)
        self.at("Using those criteria")
        self.play(FadeOut(dsm, shift=UP * 0.38), FadeOut(icd, shift=UP * 0.38),
                  FadeOut(leaves, shift=UP * 0.40), FadeOut(duration), FadeOut(daily),
                  FadeOut(page, shift=UP * 0.26), run_time=1.13)
        person = portrait(-3.53, 0.38)
        self.play(FadeIn(person, shift=LEFT * 0.38), experiences.animate.move_to(pt(-3.53, -1.52)),
                  run_time=1.32)
        self.at("Communities may express")
        context = culture_page()
        self.play(GrowFromEdge(context, LEFT), run_time=2.07)
        self.at("cultural formulation interview")
        heading, meaning, help_note = culture_prompts()
        self.play(Write(heading), run_time=1.33)
        self.at("what the problem means")
        self.play(FadeIn(meaning, shift=RIGHT * 0.62), run_time=1.58)
        self.at("what kind of help fits", lead=0.65)
        self.play(FadeIn(help_note, shift=RIGHT * 0.62), run_time=1.91)
        self.finish()


class S04HospitalReport(SpokenScene):
    def construct(self):
        folder(self)
        context = culture_page()
        old = VGroup(portrait(-3.53, 0.38), symptom(-3.53, -1.52), *culture_prompts())
        self.add(context, old)
        self.at("An influential report")
        self.play(FadeOut(old), run_time=0.48)
        self.play(context.animate.stretch(0.15, 0).move_to(pt(0.13, -0.10)), run_time=1.02)
        page, name, date, doorway, stamp = hospital_report()
        self.play(FadeIn(page, shift=LEFT * 0.60), run_time=1.10)
        self.at("In 1973")
        self.play(Write(date), run_time=0.78)
        self.at("David Rosenhan")
        self.play(FadeIn(name, shift=DOWN * 0.17), run_time=1.02)
        self.at("admitted to psychiatric hospitals", lead=0.75)
        self.play(Create(doorway), run_time=2.25)
        self.at("Archives later discredited")
        self.play(GrowFromCenter(stamp[0]), run_time=0.62)
        self.play(FadeIn(stamp[1]), run_time=0.57)
        self.at("It omitted a volunteer")
        account = positive_account()
        self.play(FadeIn(account[0], shift=RIGHT * 1.12), run_time=1.35)
        self.at("positive stay")
        self.play(FadeIn(account[1], shift=RIGHT * 0.20), run_time=0.61)
        self.play(Create(account[2]), run_time=1.37)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        folder(self)
        page, name, date, doorway, stamp = hospital_report()
        divider = culture_page().stretch(0.15, 0).move_to(pt(0.13, -0.10))
        historical = VGroup(divider, page, name, date, doorway, stamp, positive_account())
        self.add(historical)
        self.at("We can test")
        self.play(FadeOut(historical, shift=DOWN * 0.25), run_time=1.27)
        first, second = visit(LEFT_VISIT), visit(RIGHT_VISIT)
        person = portrait()
        self.play(FadeIn(person, shift=UP * 0.37), run_time=1.04)
        self.at("how explanations about disorders")
        explanation = slip("Explanation", 3.07, 0.74, 3.82, 0.38)
        attitudes = slip("Attitudes", 3.07, 0.74, 3.82, -0.72)
        self.play(FadeIn(explanation, shift=LEFT * 0.49), run_time=1.02)
        self.at("shape people's attitudes")
        self.play(FadeIn(attitudes, shift=DOWN * 0.38), run_time=1.17)
        self.at("Start with the interviews")
        self.play(FadeOut(explanation), FadeOut(attitudes), run_time=0.42)
        self.play(FadeIn(first, shift=RIGHT * 0.36), FadeIn(second, shift=LEFT * 0.36), run_time=1.04)
        self.at("Imagine one clinician")
        self.play(Transform(first, angled(visit(LEFT_VISIT, "sealed"))), run_time=1.22)
        self.at("read the other's diagnosis")
        left, right = prediction_visits()
        self.play(FadeOut(first[-1], shift=UP * 0.45), FadeIn(left[-1], shift=UP * 0.68), run_time=1.17)
        self.at("If their ratings match")
        self.play(FadeIn(right[-1], shift=UP * 0.33), run_time=0.72)
        self.at("did they judge independently", lead=0)
        self.play(FadeIn(prediction_question(), shift=DOWN * 0.62), run_time=2.06, rate_func=linear)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        folder(self)
        self.add(*prediction_visits(), portrait(), prediction_question())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S07FieldTrials(SpokenScene):
    def construct(self):
        folder(self)
        left, right = prediction_visits()
        person, question = portrait(), prediction_question()
        self.add(left, right, person, question)
        self.at("Seeing the other rating")
        back = visit(LEFT_VISIT, "back")
        left_back = back.copy().stretch(0.035, 0)
        self.play(FadeOut(question, shift=UP * 0.18),
                  left.animate.rotate(9 * DEGREES).stretch(0.035, 0).move_to(left_back),
                  run_time=0.67)
        self.remove(left)
        self.add(left_back)
        self.play(Transform(left_back, back), run_time=0.91)
        self.play(FadeOut(right[-1]), run_time=0.42)
        self.at("In the DSM -5", lead=0.40)
        trials = slip("DSM-5 Field Trials", 5.50, 0.88, 0, 2.19, FOLDER, 36)
        self.play(FadeIn(trials, shift=DOWN * 0.49), run_time=1.53)
        self.at("two independent clinicians")
        self.play(person.animate.move_to(pt(LEFT_VISIT, -0.09)), run_time=1.61)
        self.at("on separate visits")
        self.play(person.animate.move_to(pt(RIGHT_VISIT, -0.09)), run_time=1.70)
        self.at("Neither clinician saw")
        self.play(person.animate.move_to(pt(*PERSON_AT)), run_time=0.78)
        cover = record(self, RIGHT_VISIT, "#95624C", "#695379")
        self.at("Diagnostic reliability", lead=0.86)
        self.play(FadeOut(trials), run_time=0.52)
        self.play(FadeIn(reliability_tab(), shift=DOWN * 0.34), run_time=1.29)
        self.at("how consistently clinicians")
        self.play(left_back.animate.stretch(0.035, 0), run_time=0.49)
        self.remove(left_back)
        left_rating = visit(LEFT_VISIT, "recorded")
        left_fold = left_rating.copy().stretch(0.035, 0)
        self.add(left_fold)
        self.play(Transform(left_fold, left_rating), run_time=1.22)
        self.at("the same diagnosis to the same person", lead=0.36)
        right_rating = visit(RIGHT_VISIT, "recorded")
        self.play(swap(cover, right_rating[-1], run_time=1.25))
        self.finish()


class S08Kappa(SpokenScene):
    def construct(self):
        folder(self)
        previous = VGroup(*[visit(x, "recorded") for x in (LEFT_VISIT, RIGHT_VISIT)],
                          portrait(), reliability_tab())
        self.add(previous)
        page, scale, title, zero, one, marker, card, condition, value, stem, extension, bracket, category = kappa_report()
        self.at("A score called")
        self.play(FadeOut(previous, shift=DOWN * 0.30), run_time=0.55)
        self.play(GrowFromEdge(page, DOWN), run_time=0.67)
        self.play(FadeIn(title), run_time=0.60)
        self.at("Measures Agreement Beyond Chance")
        self.play(Create(scale.axes[0]), run_time=1.32)
        self.at("Zero means chance")
        self.play(Create(zero[0]), FadeIn(zero[1]), run_time=0.74)
        self.at("one means perfect")
        self.play(Create(one[0]), FadeIn(one[1]), run_time=0.78)
        self.at("Bipolar I disorder")
        self.play(GrowFromEdge(card, DOWN), FadeIn(condition), run_time=0.85)
        self.at("0 .56")
        self.play(GrowFromCenter(marker), Create(stem), FadeIn(value), run_time=0.92)
        self.at("indicating good agreement")
        self.play(card.animate.set_fill("#AC8BD7"), run_time=1.03)
        self.at("Some other categories")
        self.play(Create(extension.copy().reverse_direction()), run_time=1.18)
        self.at("below zero")
        self.play(Create(bracket[0]), FadeIn(bracket[1]), FadeIn(category), run_time=0.77)
        self.finish()


class S09Validity(SpokenScene):
    def construct(self):
        folder(self)
        page, scale, title, zero, one, marker, card, *rest = kappa_report()
        card.set_fill("#AC8BD7")
        kappa = VGroup(scale.axes[0], title, zero, one, marker, card, *rest)
        self.add(page, kappa)
        self.at("Agreement shows")
        self.play(FadeOut(kappa, shift=UP * 0.24), run_time=0.52)
        agreement = agreement_tab()
        self.play(Transform(page, agreement[0]), run_time=0.96)
        self.play(FadeIn(agreement[1]), run_time=0.44)
        self.at("clinicians use a category")
        review = agreement_page()
        self.play(GrowFromEdge(review, UP), run_time=0.79)
        self.play(FadeIn(agreement_records(), shift=UP * 0.23), run_time=0.64)
        self.at("Validity asks", lead=0.40)
        evidence = validity_page()
        self.play(GrowFromEdge(evidence, LEFT), run_time=0.87)
        self.at("asks whether evidence")
        self.play(FadeIn(validity_heading(), shift=DOWN * 0.79), run_time=1.72)
        self.at("To investigate that")
        start, end, path, scale_note = schematic_course()
        self.play(Create(path), FadeIn(scale_note), run_time=1.12)
        note = symptom(*start[:2])
        self.at("researchers can study")
        self.play(FadeIn(note, shift=RIGHT * 0.30), run_time=0.84)
        self.at("changes over time", lead=0.62)
        self.play(note.animate.move_to(end), run_time=1.56)
        self.finish()


class S10Stigma(SpokenScene):
    def construct(self):
        folder(self)
        _, end, path, scale_note = schematic_course()
        evidence = VGroup(
            agreement_page(), agreement_tab(), agreement_records(), validity_page(),
            validity_heading(), symptom(*end[:2]), path, scale_note,
        )
        self.add(evidence)
        self.at("A diagnosis can also carry")
        self.play(FadeOut(evidence, shift=LEFT * 0.28), run_time=0.75)
        context = slip("Community context", 4.95, 4.71, -2.99, -0.08, GREEN, 33)
        context[1].set_y(1.63)
        person = portrait(3.65, 0.31)
        self.play(GrowFromEdge(context[0], RIGHT), FadeIn(person, shift=UP * 0.32), run_time=1.51)
        self.at("social consequences")
        self.play(FadeIn(context[1]), run_time=0.73)
        self.at("Public stigma")
        public = slip("Public stigma", 3.11, 0.75, -2.99, 0.19, PAPER, 34)
        self.play(FadeIn(public, shift=RIGHT * 0.47), run_time=0.94)
        self.at("stereotypes and discrimination")
        self.play(public.animate.move_to(pt(0.94, 0.19)), run_time=2.69)
        self.at("Self stigma")
        folded = sheet(2.14, 0.72, 0.94, 0.19, FOLDER)
        internal = paper_label("Self-stigma", 0.94, 0.19, 28, 2.04)
        self.play(FadeOut(public[1]), public[0].animate.stretch(0.10, 1), run_time=0.40)
        self.play(Transform(public[0], folded), run_time=0.34)
        self.play(FadeIn(internal), run_time=0.31)
        self.at("applies those stereotypes")
        note = VGroup(public[0], internal)
        self.play(note.animate.move_to(pt(1.27, -0.58)), run_time=2.07)
        self.at("discourage seeking care", lead=0.45)
        care = report_tab("Care", 2.51, 3.65, -2.02)
        self.play(FadeIn(care, shift=UP * 0.22), run_time=0.51)
        self.play(person.animate.shift(UP * 0.43), note.animate.shift(UP * 0.43), run_time=1.04)
        self.play(FadeOut(note), run_time=0.48)
        self.finish()


class S11Survey(SpokenScene):
    def construct(self):
        folder(self)
        person = portrait(3.65, 0.74)
        self.add(person)
        self.at("In repeated U .S. surveys")
        page = survey_page()
        self.play(GrowFromEdge(page, LEFT), person.animate.move_to(pt(0, 0.75)),
                  run_time=1.53)
        self.bring_to_front(person)
        self.at("heard a description")
        self.play(FadeOut(person, shift=LEFT * 0.23), run_time=0.70)
        description, symptoms, q, result = survey_description()
        self.play(FadeIn(description, shift=DOWN * 0.43), run_time=1.39)
        self.at("symptoms of major depression")
        self.play(FadeIn(symptoms, shift=DOWN * 0.17), run_time=1.01)
        self.at("willingness to work closely")
        self.play(FadeIn(q, shift=RIGHT * 0.66), run_time=1.49)
        earlier, later, rise = survey_comparison()
        self.at("rose from")
        self.play(FadeIn(result, shift=UP * 0.20), run_time=0.48)
        self.at("2006")
        self.play(FadeIn(earlier, shift=RIGHT * 0.55), run_time=0.79)
        self.at("2018")
        self.play(FadeIn(later, shift=UP * 0.45), GrowArrow(rise), run_time=1.10)
        self.finish()


class S12Experiments(SpokenScene):
    def construct(self):
        folder(self)
        survey = VGroup(survey_page(), *survey_description(), *survey_comparison())
        self.add(survey)
        person = portrait(0, -0.29)
        biological, comparison = messages()
        self.at("Experiments can test")
        self.play(FadeOut(survey, shift=DOWN * 0.26), run_time=0.91)
        self.play(FadeIn(person, shift=UP * 0.44), run_time=1.08)
        self.at("changing an explanation")
        self.play(GrowFromEdge(biological[0], LEFT), run_time=0.86)
        self.play(GrowFromEdge(comparison[0], RIGHT), run_time=0.87)
        self.at("One pooled analysis")
        self.play(FadeIn(comparison[1], shift=DOWN * 0.16), run_time=0.88)
        self.at("biological or genetic")
        self.play(FadeIn(biological[1], shift=DOWN * 0.16), run_time=1.00)
        self.at("lowered blame")
        self.play(FadeIn(less_blame(), shift=RIGHT * 0.67), run_time=1.15)
        self.at("increased pessimism")
        recovery = recovery_result()
        self.play(FadeIn(recovery, shift=RIGHT * 0.67), run_time=0.73)
        self.at("later analysis", lead=0)
        updated = recovery_result(uncertain=True)
        # Turn the printed card edge-on, then open its reverse face in the same slot.
        self.play(recovery.animate.stretch(0.06, 0), run_time=0.30)
        reverse = updated.copy().stretch(0.06, 0)
        self.remove(recovery)
        self.add(reverse)
        self.play(Transform(reverse, updated), run_time=0.37)
        self.finish()


class S13Return(SpokenScene):
    def construct(self):
        folder(self)
        person = portrait(0, -0.29)
        cards = VGroup(*messages(), less_blame(), recovery_result(uncertain=True))
        manual = manual_tab()
        self.add(person, cards)
        self.at("The manual gives clinicians")
        self.play(FadeOut(cards, shift=RIGHT * 0.22), FadeIn(manual, shift=DOWN * 0.36),
                  run_time=1.33)
        visits = VGroup(visit(LEFT_VISIT, "recorded"), visit(RIGHT_VISIT, "recorded"))
        self.at("shared criteria")
        self.play(FadeIn(visits, shift=UP * 0.38), run_time=1.17)
        self.at("Comparing independent ratings")
        self.play(visits[0].animate.shift(RIGHT * 0.43), visits[1].animate.shift(LEFT * 0.43),
                  run_time=1.29)
        self.at("how closely clinicians agree")
        self.play(FadeOut(visits, shift=DOWN * 0.37), run_time=0.75)
        agreement = closing_report("Agreement", -3.38)
        self.play(GrowFromEdge(agreement[0], LEFT), FadeIn(agreement[1]), run_time=1.13)
        self.at("how people react")
        attitudes = closing_report("Attitudes", 3.38)
        self.play(GrowFromEdge(attitudes[0], RIGHT), run_time=1.43)
        self.at("measure their responses", lead=0.64)
        self.play(FadeIn(attitudes[1], shift=UP * 0.17), FadeOut(manual, shift=UP * 0.31),
                  run_time=0.78)
        self.finish()


class S99End(EndCard):
    LINE = "Measure diagnostic agreement and test claims about stigma."
