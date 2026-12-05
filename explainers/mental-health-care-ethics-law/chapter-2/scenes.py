"""Mental Health Rights and Access, staged at a clinic door and its reception desk.

Colour map: GOLD for people and choice, BLUE for folders and information, PURPLE
for legal documents and safeguards, TEAL for care and support, GREY for the clinic
and its fixtures, and TEXT for neutral lettering. Colours match the series palette.
"""

from bp_parts import *


PURPLE = "#A888E0"
DESK = "#354150"
DESK_EDGE = "#202833"
DOOR = "#3D4B5E"
DOORWAY = "#171D27"
PAPER = {PURPLE: "#23182E", BLUE: "#11252F", TEAL: "#102A2B"}
INSET = {PURPLE: "#453458", BLUE: "#204856", TEAL: "#205353"}
QUESTION = "Would both get care?"


def point(x, y):
    return np.array([x, y, 0.0])


def ink_line(a, b, color, width=3):
    return Line(point(*a), point(*b), color=color, stroke_width=width)


def polygon(vertices, fill, edge=None, width=2):
    return Polygon(*(point(*v) for v in vertices), fill_color=fill, fill_opacity=1,
                   stroke_color=edge or fill, stroke_width=width if edge else 0)


def label(text, x, y, size=34, color=TEXT, weight=NORMAL):
    return T(text, size, color, weight=weight).move_to(point(x, y))


def paper(x, y, width, height, color, inset=False):
    """Slightly clipped page corner marks the same orientation in every framing."""
    l, r, b, t = x - width / 2, x + width / 2, y - height / 2, y + height / 2
    fold = min(0.34, height * 0.22)
    fill = INSET[color] if inset else PAPER[color]
    cover = polygon([(l, b), (r, b), (r, t - fold), (r - fold, t), (l, t)], fill, color, 2.4)
    corner = polygon([(r - fold, t), (r - fold, t - fold), (r, t - fold)], color)
    return VGroup(cover, corner)


def folder(x, y, width=2.3, height=1.48):
    l, r, b, t = x - width / 2, x + width / 2, y - height / 2, y + height / 2
    return VGroup(
        polygon([(l, b), (r, b), (r, t - height * .22), (x, t - height * .22),
                 (x - width * .12, t), (l, t)], PAPER[BLUE], BLUE),
        polygon([(l, b), (r, b), (r, t - height * .36), (l, t - height * .36)], "#254859", BLUE),
    )


def desk():
    """Reception desktop in its close framing. The wider shot scales this same desk."""
    top = polygon([(-6.48, -2.75), (6.48, -2.75), (5.71, 2.83), (-5.71, 2.83)], DESK)
    nose = polygon([(-6.48, -2.75), (6.48, -2.75), (6.37, -3.38), (-6.37, -3.38)], DESK_EDGE)
    seam = ink_line((-6.44, -2.75), (6.44, -2.75), "#4B5767", 2)
    return VGroup(top, nose, seam)


def doorway(x=-1.95, openness=1.0, height=5.38):
    """Front elevation, with a foreshortened hinged leaf and a visible gap."""
    scale = height / 5.38
    opening = polygon([(-1.62, -2.97), (1.61, -2.97), (1.61, 2.31), (-1.62, 2.31)], DOORWAY)
    jamb = VMobject(stroke_color=GREY, stroke_width=5)
    jamb.set_points_as_corners([point(-1.64, -2.97), point(-1.64, 2.38),
                                point(1.64, 2.38), point(1.64, -2.97)])
    sill = ink_line((-1.86, -2.97), (1.86, -2.97), "#637083", 4)
    far = 1.58 - 1.84 * openness
    lift = 0.29 * openness
    leaf = polygon([(-1.59, -2.92), (far, -2.92 + lift), (far, 2.27 - lift), (-1.59, 2.27)], DOOR, GREY, 2.6)
    inset = polygon([(-1.32, -2.53), (far - .27, -2.53 + lift),
                     (far - .27, 1.88 - lift), (-1.32, 1.88)], "#47566A")
    handle = ink_line((far - .13, -.79), (far - .45, -.79), TEXT, 4)
    moving = VGroup(leaf, inset, handle).flip(UP, about_point=ORIGIN)
    fixed = VGroup(opening, jamb, sill)
    for part in (fixed, moving):
        part.scale(scale, about_point=ORIGIN).shift(RIGHT * x)
    return fixed, moving


def person(x, y, height=2.55, color=GOLD, facing=1, reach=0.26, lawyer=False):
    """A standing person anchored by their feet, with a separately posed forearm."""
    def posed(p):
        return facing * p[0], p[1]

    torso = polygon([posed(p) for p in [(-.53, .76), (.49, .76), (.43, 1.78),
                    (.22, 2.03), (-.30, 2.03), (-.46, 1.81)]],
                    "#594623" if color == GOLD else "#303946", color, 3)
    head = Circle(radius=.32, color=color, stroke_width=3,
                  fill_color=color, fill_opacity=1).move_to(point(facing * .04, 2.36))
    eye = Dot(point(facing * .165, 2.42), radius=.042, color=BG)
    legs = VGroup(ink_line(posed((-.24, .75)), posed((-.30, .06)), color, 6),
                  ink_line(posed((.20, .75)), posed((.30, .06)), color, 6),
                  ink_line(posed((-.30, .06)), posed((-.07, .06)), color, 5),
                  ink_line(posed((.30, .06)), posed((.55, .06)), color, 5))
    elbow, hand = posed((.60, 1.31)), posed((.75 + reach, 1.40 + reach * .48))
    arm = VGroup(ink_line(posed((.39, 1.81)), elbow, color, 5), ink_line(elbow, hand, color, 5),
                 Dot(point(*hand), radius=.086, color=color))
    details = VGroup(ink_line(posed((-.25, 1.94)), posed((-.12, .80)), color, 2))
    if lawyer:
        details = VGroup(ink_line(posed((-.21, 1.96)), posed((.02, 1.62)), TEXT, 2),
                         ink_line(posed((.24, 1.96)), posed((.02, 1.62)), TEXT, 2),
                         ink_line(posed((.02, 1.61)), posed((.02, 1.26)), PURPLE, 4))
    result = VGroup(legs, torso, head, eye, details, arm)
    result.scale(height / 2.68, about_point=ORIGIN).shift(point(x, y))
    return result


def clinic(openness=1.0, reach=.26, holding=True, student_x=-5.16):
    frame, door = doorway(openness=openness)
    reception = desk().scale(.40, about_point=ORIGIN).shift(point(3.40, -1.34))
    student = person(student_x, -2.94, height=3.37, reach=reach)
    carried_folder = folder(student_x + .01, -1.40, .98, .79)
    people = VGroup(student, carried_folder) if holding else student
    return frame, door, reception, people


def clinic_sign():
    return label("Mental health clinic", -1.95, 2.75, 32)


def court_order(opened=True):
    x, y = (-1.58, 1.21) if opened else (-1.58, 1.32)
    sheet = paper(x, y, 6.64 if opened else 4.0, 1.58 if opened else .96, PURPLE)
    title = label("Involuntary commitment", x, y, 37, PURPLE, BOLD)
    return sheet, title


def safe_doorway():
    frame, door = doorway(x=2.9, openness=1.0, height=2.95)
    outline = VGroup(frame, door).shift(DOWN * .37)
    free_person = person(1.22, -1.97, height=2.19, reach=-.22)
    return VGroup(outline, free_person)


def court_page():
    return paper(0, .10, 8.65, 4.86, PURPLE)


def defendant():
    return person(-2.68, -1.95, height=3.04, reach=-.20)


def proceedings():
    sheet = paper(0, -.52, 1.78, 2.02, PURPLE)
    rules = VGroup(*(ink_line((-.56, y), (end, y), PURPLE, 2.6)
                     for y, end in [(-.13, .46), (-.47, .46), (-.81, .20)]))
    return VGroup(sheet, rules)


def survey_sheet():
    return paper(0, .02, 9.05, 4.8, BLUE)


def survey_title(text="National survey"):
    return label(text, 0, 1.73, 40, BLUE, BOLD)


def checkbox(x, y, color=BLUE):
    return Square(side_length=.34, stroke_color=color, stroke_width=2.6).move_to(point(x, y))


def checkmark(x, y, color=GOLD):
    mark = VMobject(stroke_color=color, stroke_width=4)
    mark.set_points_as_corners([point(x - .10, y), point(x - .02, y - .08), point(x + .11, y + .10)])
    return mark


def response_sheets():
    sheets = VGroup(*(paper(x, -.84, 4.28, 2.18, BLUE) for x in (-2.70, 2.70)))
    respondents = VGroup(person(-2.70, .13, height=2.22, reach=-.25),
                         person(2.58, .13, height=2.22, facing=-1, reach=-.25))
    doubt_panel = paper(2.70, -1.27, 3.79, 1.10, BLUE, inset=True)
    doubt_text = label("Would treatment\nhelp?", 2.64, -1.27, 30)
    return sheets, respondents, doubt_panel, doubt_text


def predict_question():
    return question_card(QUESTION, y=3.19, size=53, color=TEXT).move_to(point(0, 3.19))


def information_card(x=-3.43, y=-.95):
    return paper(x, y, 3.26, 1.52, TEAL, inset=True)


def wide_information_card(x=2.20):
    return information_card(x, -1.1).scale(.70)


class S00ChoiceAndQuestion(SpokenScene):
    def construct(self):
        frame, door, reception, student = clinic(.19, .60, student_x=-4.70)
        sign = clinic_sign()
        self.add(frame, door, reception, student, sign)
        self.at("care protects choice")
        self.play(Transform(door, doorway(openness=.61)[1]), run_time=1.79)
        self.at("why do people")
        question = label("?", -2.98, .26, 97, WHITE, BOLD)
        self.play(Transform(door, doorway(openness=.95)[1]), FadeIn(question), run_time=1.78)
        self.at("at a mental health clinic")
        self.play(Transform(student, clinic(reach=-.22, student_x=-5.68)[3]), run_time=1.55)
        self.at("there are rules")
        order = paper(0, -.38, 7.60, 3.30, PURPLE)
        self.play(FadeOut(question), run_time=.29)
        self.play(FadeOut(student), FadeOut(sign), FadeOut(frame), FadeOut(door),
                  Transform(reception, desk()), FadeIn(order, shift=LEFT * 1.17), run_time=.94)
        self.at("can be required")
        rules = label("Rules for required care", 0, -.38, 41, PURPLE, BOLD)
        self.play(FadeIn(rules), run_time=.44)
        self.at("there are also hurdles")
        close_reception = clinic()[2]
        student.become(clinic()[3])
        door.become(doorway()[1])
        self.play(FadeOut(rules), run_time=.24)
        self.play(FadeIn(frame), FadeIn(door), FadeIn(student), FadeIn(sign),
                  FadeOut(order, shift=RIGHT * 1.17), Transform(reception, close_reception), run_time=1.68)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Mental Health Care, Ethics and Legal Contexts"
    TITLE = "Mental Health Rights and Access"

    def construct(self):
        frame, door, reception, student = clinic()
        sign = clinic_sign()
        title = T(self.TITLE, 50, TEXT, font=TITLE_FONT).move_to(point(0, 3.17))
        self.add(frame, door, reception, student, sign)
        self.play(swap(sign, title, run_time=.50), run_time=.50)
        self.play(Transform(door, doorway(openness=1.07)[1]), run_time=.83)
        self.finish()


class S02Commitment(SpokenScene):
    def construct(self):
        self.add(desk())
        client_folder = folder(3.54, 1.27)
        order, order_title = court_order()
        closed, _ = court_order(False)
        self.at("start with the freedom")
        self.play(FadeIn(client_folder, shift=RIGHT * .8), run_time=.8)
        self.play(FadeIn(closed, shift=LEFT * 1.05), run_time=.96)
        self.play(Transform(closed, order), run_time=.92)
        self.at("involuntary commitment is")
        self.play(FadeIn(order_title), run_time=.65)
        self.at("legally ordered")
        rule = paper(-1.58, -.69, 5.35, 1.68, PURPLE)
        self.play(FadeIn(rule, shift=UP * .62), run_time=1.32)
        self.at("without a person's consent")
        consent = label("Without consent", -1.58, -.93, 36, TEXT)
        self.play(Transform(rule, paper(-1.58, -.93, 6.62, 2.20, PURPLE)),
                  FadeIn(consent), run_time=1.26)
        self.at("it can mean")
        care = paper(-1.58, -.69, 5.35, 1.68, TEAL, inset=True)
        hospital = label("Hospital care", -1.58, -.69, 38, TEAL, BOLD)
        self.play(FadeOut(consent), run_time=.25)
        self.play(Transform(rule, care), FadeIn(hospital), run_time=.64)
        self.at("or treatment outside")
        outpatient = label("Outpatient care", -1.58, -.91, 38, TEAL, BOLD)
        self.play(FadeOut(hospital), run_time=.30)
        self.play(Transform(rule, paper(-1.58, -.91, 6.71, 2.10, TEAL)), FadeIn(outpatient), run_time=1.15)
        self.at("in the united states")
        free = safe_doorway()
        self.play(FadeOut(outpatient), FadeOut(rule), FadeOut(client_folder), run_time=.53)
        self.play(FadeIn(free, shift=UP * .27), run_time=1.12)
        self.at("states cannot confine")
        order_group = VGroup(closed, order_title)
        self.play(order_group.animate.shift(LEFT * .62), run_time=1.79)
        self.at("can live safely")
        self.play(FadeIn(label("Safe in freedom", 3.15, 1.58, 35, GOLD)), run_time=.80)
        self.finish()


class S03Proof(SpokenScene):
    def construct(self):
        order, title = court_order()
        order.shift(LEFT * .62)
        title.shift(LEFT * .62)
        self.add(desk(), order, title)
        flap = paper(-2.20, -.57, 5.80, 1.67, PURPLE)
        self.at("indefinite confinement")
        self.play(FadeIn(flap, shift=UP * .92), run_time=1.45)
        end_date = label("No set end date", -2.20, -.57, 38)
        self.at("no set end date")
        self.play(FadeIn(end_date), run_time=.70)
        self.at("the state must show")
        evidence = paper(2.55, -1.61, 5.42, 1.42, PURPLE, inset=True)
        self.play(FadeOut(end_date), FadeOut(flap, shift=LEFT * .32), run_time=.44)
        self.play(FadeIn(evidence, shift=LEFT * .76), run_time=1.20)
        self.at("clear and convincing evidence")
        evidence_title = label("Clear and convincing\nevidence", 2.55, -1.61, 33, PURPLE, BOLD)
        self.play(FadeIn(evidence_title), run_time=.75)
        self.at("that's a higher proof standard", lead=1.12)
        steps = VMobject(stroke_color=PURPLE, stroke_width=5).set_points_as_corners([
            point(-5.43, -1.68), point(-.38, -1.68), point(-.38, .37), point(5.43, .37),
        ])
        rise = Arrow(point(-1.66, .01), point(-1.66, 1.88), buff=0, color=PURPLE, stroke_width=5)
        lower = paper(-2.91, -.79, 4.61, 1.38, PURPLE, inset=True)
        lower_title = label("Ordinary civil\nlawsuit", -2.91, -.79, 32)
        schematic = label("schematic", 4.05, -2.08, 28)
        self.play(FadeOut(order), FadeOut(title), run_time=.26)
        self.play(VGroup(evidence, evidence_title).animate.shift(UP * 2.92), run_time=.55)
        self.play(FadeIn(steps), FadeIn(lower), FadeIn(lower_title), Create(rise),
                  FadeIn(schematic), run_time=.42)
        self.at("ordinary civil lawsuits")
        self.play(lower[0].animate.set_fill(PURPLE, opacity=.38), run_time=.48)
        self.at("states use separate laws")
        self.play(FadeOut(evidence_title), FadeOut(evidence), FadeOut(lower_title), FadeOut(lower),
                  FadeOut(steps), FadeOut(rise), FadeOut(schematic), run_time=.55)
        separate = paper(0, -.26, 8.55, 2.72, PURPLE)
        self.play(FadeIn(separate, shift=LEFT * 1.35), run_time=.63)
        self.at("short emergency holds")
        self.play(FadeIn(label("Separate state laws", 0, 1.80, 32)),
                  FadeIn(label("Short emergency hold", 0, -.26, 42, PURPLE, BOLD)), run_time=.82)
        self.finish()


class S04CourtToday(SpokenScene):
    def construct(self):
        prior = paper(0, -.26, 8.55, 2.72, PURPLE)
        self.add(desk(), prior)
        self.at("in criminal court")
        self.play(Transform(prior, court_page()), run_time=1.21)
        heading = label("In court today", 0, 1.72, 38, PURPLE, BOLD)
        self.play(FadeIn(heading), run_time=.47)
        self.at("a defendant can do today")
        accused = defendant()
        self.play(FadeIn(accused, shift=UP * .20), run_time=1.44)
        case = proceedings().shift(LEFT * 1.04)
        self.at("can they understand")
        self.play(FadeIn(case, shift=LEFT * .77), run_time=1.47)
        self.at("reason things through")
        lawyer = person(2.75, -1.95, height=3.00, color=GREY, facing=-1, reach=-.15, lawyer=True)
        self.play(case.animate.shift(RIGHT * 1.04), FadeIn(lawyer, shift=LEFT * .5), run_time=1.57)
        self.at("ability is called competency")
        name = label("Competency to stand trial", 0, 3.18, 42, TEXT, BOLD)
        self.play(FadeIn(name, shift=UP * .23), run_time=.82)
        self.at("a clinician can evaluate it")
        self.play(FadeOut(name), FadeOut(accused), FadeOut(lawyer), FadeOut(case), FadeOut(heading), run_time=.55)
        evaluation = paper(-2.42, -.12, 3.33, 2.82, BLUE)
        self.play(FadeIn(evaluation, shift=RIGHT * .63), run_time=.83)
        self.at("the court makes the decision")
        decision = paper(2.18, -.12, 3.76, 2.82, PURPLE)
        self.play(evaluation.animate.shift(RIGHT * .28), FadeIn(decision), run_time=.70)
        self.play(FadeIn(label("Evaluation", -2.14, -.12, 33, BLUE)),
                  FadeIn(label("Court decision", 2.18, .66, 30, PURPLE)), run_time=.58)
        self.finish()


class S05CourtThen(SpokenScene):
    def construct(self):
        page = court_page()
        today = label("In court today", 0, 1.72, 38, PURPLE, BOLD)
        past = label("During the alleged offense", 0, 1.72, 38, PURPLE, BOLD)
        accused = defendant()
        self.add(desk(), page, today)
        self.at("an insanity defense")
        self.play(FadeOut(today), FadeIn(accused, shift=UP * .17), run_time=.57)
        self.play(FadeIn(past), run_time=.62)
        name = label("Insanity defense", 0, 3.18, 42, TEXT, BOLD)
        self.play(FadeIn(name, shift=UP * .18), run_time=.74)
        self.at("defendant's mental state")
        pose = person(-2.68, -1.95, height=3.04, reach=-.49)
        self.play(Transform(accused, pose), run_time=.55)
        self.at("during the alleged offense")
        self.play(Transform(page, paper(0, .10, 10.62, 4.90, PURPLE)), run_time=.96)
        self.at("1991 study")
        self.play(FadeOut(name), FadeOut(past), FadeOut(accused), run_time=.55)
        records = paper(0, .10, 9.20, 4.67, PURPLE)
        self.play(Transform(page, records), run_time=1.42)
        self.play(FadeIn(label("1991 felony records study", 0, 1.58, 42, PURPLE, BOLD)), run_time=.77)
        self.at("49 counties")
        details = paper(0, .31, 7.32, 1.25, PURPLE, inset=True)
        self.play(FadeIn(details, shift=DOWN * .38), run_time=.95)
        self.play(FadeIn(label("49 counties, 8 states", 0, .31, 35)), run_time=.59)
        self.at("defendants raised that defense")
        field = paper(0, -1.35, 7.32, 1.43, PURPLE, inset=True)
        self.play(FadeIn(field, shift=DOWN * .45), run_time=1.25)
        self.at("about one percent")
        self.play(FadeIn(label("About 1%", 0, -1.35, 53, TEXT, BOLD)), run_time=.75)
        self.finish()


class S06Access(SpokenScene):
    def construct(self):
        close_desk = desk()
        order = paper(0, .16, 7.45, 3.28, PURPLE)
        self.add(close_desk, order)
        self.at("legal safeguards protect choice")
        self.play(Transform(order, paper(0, .10, 5.3, 1.60, PURPLE)), run_time=1.40)
        self.at("people can still face barriers")
        frame, door, reception, student = clinic()
        order_wide = paper(3.40, -1.34, 2.12, .64, PURPLE)
        self.play(Transform(close_desk, reception), Transform(order, order_wide),
                  FadeIn(frame), FadeIn(door), FadeIn(student), run_time=1.65)
        self.at("to learn about those barriers")
        survey = paper(3.40, -1.34, 2.78, 1.40, BLUE)
        self.play(FadeOut(order, shift=RIGHT * .8), run_time=.69)
        self.play(FadeIn(survey, shift=LEFT * .67), run_time=.69)
        self.at("national survey asked people")
        self.play(Transform(close_desk, desk()), Transform(survey, survey_sheet()),
                  FadeOut(student), FadeOut(door), FadeOut(frame), run_time=1.66)
        title = survey_title()
        self.play(FadeIn(title), run_time=.57)
        self.at("about their own experiences")
        box = checkbox(-2.41, -.38)
        respondent = person(-3.64, -1.91, height=2.57, reach=.20)
        self.play(FadeIn(respondent, shift=RIGHT * .57), FadeIn(box), run_time=1.06)
        mark = checkmark(-2.41, -.38)
        writing = person(-3.64, -1.91, height=2.57, reach=.49)
        self.play(Transform(respondent, writing), Create(mark), run_time=.61)
        self.at("it asked why some adolescents")
        self.play(FadeOut(respondent, shift=LEFT * .30), FadeOut(mark), FadeOut(box), run_time=.67)
        field = paper(0, -.60, 8.15, 1.95, BLUE, inset=True)
        self.play(FadeIn(field, shift=DOWN * .46), run_time=1.02)
        self.at("who felt they needed")
        self.play(FadeIn(label("Why did they go without care?", 0, -.60, 35)), run_time=.68)
        self.finish()


class S07SurveyGroup(SpokenScene):
    def construct(self):
        sheet, title = survey_sheet(), survey_title()
        self.add(desk(), sheet, title)
        self.at("focus on adolescents")
        band = paper(0, .88, 7.65, .82, BLUE, inset=True)
        self.play(Transform(sheet, paper(0, -.12, 9.05, 5.02, BLUE)),
                  FadeIn(band, shift=UP * .23), run_time=1.23)
        self.at("aged 12 to 17")
        ages = label("Ages 12 to 17", 0, .88, 34)
        self.play(FadeIn(ages), run_time=.76)
        self.at("who had a major depressive episode")
        diagnosis = paper(0, -.10, 7.65, .83, BLUE, inset=True)
        self.play(FadeIn(diagnosis, shift=LEFT * .53), run_time=.73)
        self.play(FadeIn(label("Past-year major depressive episode", 0, -.10, 31)), run_time=.71)
        self.at("they felt they needed")
        unmet = paper(0, -1.06, 7.65, .82, BLUE, inset=True)
        self.play(FadeIn(unmet, shift=LEFT * .62), run_time=1.05)
        self.at("and went without it")
        self.play(FadeIn(label("Needed care, received none", 0, -1.06, 34)), run_time=.79)
        self.at("2023 survey estimated")
        self.play(swap(title, survey_title("2023 U.S. survey"), run_time=.92), run_time=.92)
        self.at("estimated this group")
        estimate = paper(0, -2.02, 8.25, .78, BLUE, inset=True)
        self.play(FadeIn(estimate, shift=RIGHT * .31), run_time=1.22)
        self.at("749")
        self.play(FadeIn(label("Estimated 749,000 adolescents", 0, -2.02, 33, TEXT, BOLD)), run_time=.93)
        self.finish()


class S08Predict(SpokenScene):
    def construct(self):
        old_sheet = survey_sheet()
        self.add(desk(), old_sheet)
        sheets, respondents, doubt_panel, doubt = response_sheets()
        self.at("imagine two people")
        self.play(FadeOut(old_sheet, shift=UP * .4), run_time=.55)
        self.play(FadeIn(sheets[0], shift=RIGHT * .46), FadeIn(sheets[1], shift=LEFT * .46),
                  FadeIn(respondents), run_time=1.32)
        self.at("don't know where to find")
        where_panels = VGroup(*(paper(x, -.25, 3.63, .66, BLUE, inset=True) for x in (-2.70, 2.70)))
        where = VGroup(*(label("Where to go?", x, -.25, 32) for x in (-2.70, 2.70)))
        self.play(FadeIn(where_panels, shift=UP * .15), run_time=.55)
        self.play(FadeIn(where), run_time=.58)
        self.at("one also doubts")
        self.play(FadeIn(doubt_panel, shift=UP * .13), run_time=.74)
        self.play(FadeIn(doubt), run_time=.80)
        self.at("both learn where to go")
        self.play(FadeOut(where), FadeOut(where_panels, shift=UP * .17), run_time=1.20)
        self.at("can their survey answers")
        self.play(Write(predict_question().question), run_time=3.67)
        self.finish()


class S09PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(desk(), *response_sheets(), predict_question())
        self.wait(4.5)


class S10Interpret(SpokenScene):
    def construct(self):
        backdrop = desk()
        sheets, respondents, doubt_panel, doubt = response_sheets()
        self.add(backdrop, sheets, respondents, doubt_panel, doubt)
        self.at("their answers tell us")
        self.play(VGroup(sheets, doubt_panel, doubt).animate.shift(DOWN * .34), run_time=1.14)
        self.at("in the survey")
        self.play(FadeOut(respondents), FadeOut(doubt), FadeOut(doubt_panel), run_time=.36)
        survey = survey_sheet()
        self.play(FadeOut(sheets, shift=UP * .65), FadeIn(survey), run_time=.63)
        self.at("51")
        group = label("Adolescents with unmet need", 0, 1.58, 38, BLUE, BOLD)
        rate = label("51.0%", 0, .42, 68, TEXT, BOLD)
        self.play(FadeIn(group), FadeIn(rate, shift=UP * .15), run_time=.82)
        self.at("reported being unsure")
        reason_panel = paper(0, -1.11, 5.20, 1.27, BLUE, inset=True)
        reason = label("Unsure how or where", 0, -1.11, 34, BLUE)
        self.play(FadeIn(reason_panel, shift=DOWN * .35), run_time=.77)
        self.play(FadeIn(reason), run_time=.74)
        self.at("learning where to go")
        self.play(VGroup(reason_panel, reason).animate.shift(LEFT * 1.65), run_time=.68)
        card = paper(2.52, -1.11, 2.83, 1.27, TEAL, inset=True)
        card_title = label("Where to\nfind help", 2.52, -1.11, 28)
        self.at("go could address")
        self.play(FadeIn(card, shift=LEFT * .27), FadeIn(card_title, shift=LEFT * .27), run_time=.66)
        self.at("concern", lead=-.46)
        frame, door, reception, student = clinic()
        self.play(FadeOut(group), FadeOut(rate), FadeOut(reason_panel), FadeOut(reason),
                  FadeOut(card_title), run_time=.30)
        self.play(FadeOut(survey), Transform(backdrop, reception), FadeIn(frame), FadeIn(door),
                  FadeIn(student), Transform(card, wide_information_card()), run_time=.95)
        unknown = caption("Who would get care?", size=37, y=1.36).move_to(point(3.52, 1.36))
        self.at("who would then get care")
        self.play(FadeIn(unknown), run_time=.83)
        self.finish()


class S11Help(SpokenScene):
    def construct(self):
        frame, door, reception, carried = clinic()
        student, client_folder = carried
        card = wide_information_card()
        self.add(frame, door, reception, student, client_folder, card)
        self.at("that gives a school wellness guide")
        self.play(FadeOut(frame), FadeOut(door), FadeOut(student), FadeOut(client_folder),
                  Transform(reception, desk()), Transform(card, paper(0, .06, 9.02, 4.79, TEAL)), run_time=1.26)
        heading = label("School wellness guide", 0, 1.69, 43, TEAL, BOLD)
        self.play(FadeIn(heading), run_time=.72)
        self.at("it can explain what stays private")
        privacy = paper(0, .43, 7.60, 1.02, TEAL, inset=True)
        self.play(FadeIn(privacy, shift=DOWN * .42), run_time=.71)
        privacy_label = label("Privacy rules", 0, .43, 36)
        self.play(FadeIn(privacy_label), run_time=.78)
        self.at("point to a school counselor")
        support = paper(0, -1.14, 7.60, 1.63, TEAL, inset=True)
        self.play(FadeIn(support, shift=DOWN * .35), run_time=.57)
        counselor = label("School counselor", 0, -.78, 35)
        self.play(FadeIn(counselor), run_time=.55)
        self.at("or trusted adult")
        adult = label("Trusted adult", 0, -1.48, 35)
        self.play(FadeIn(adult), run_time=.68)
        self.at("knowing how to find support")
        self.play(FadeOut(heading), FadeOut(privacy), FadeOut(privacy_label), FadeOut(support),
                  FadeOut(counselor), FadeOut(adult), run_time=.53)
        self.play(Transform(card, wide_information_card()), Transform(reception, clinic()[2]),
                  FadeIn(frame), FadeIn(door), FadeIn(student), FadeIn(client_folder), run_time=1.05)
        self.at("the choice to seek care")
        near_desk = person(1.02, -2.92, height=3.37, reach=.31)
        self.play(Transform(student, near_desk, path_arc=-.09),
                  client_folder.animate.shift(RIGHT * 6.18), run_time=1.18)
        self.at("easier to act on")
        picked_up = VGroup(paper(1.72, -.86, 1.45, .96, TEAL),
                          paper(2.55, -.86, .91, .96, TEAL)).rotate(.16, about_point=point(1.28, -.86))
        self.play(Transform(card, picked_up), run_time=.89)
        self.finish()


class S12End(EndCard):
    LINE = "Protecting rights is only part of making care accessible."

    def play(self, *animations, **kwargs):
        # Brighten the standard card's URL, including during its entrance.
        if len(animations) == 1 and isinstance(animations[0], FadeIn):
            text = animations[0].mobject
            if isinstance(text, Text) and text.text == SITE_HOST:
                text.set_color(TEXT)
                kwargs["run_time"] = .22
        super().play(*animations, **kwargs)
