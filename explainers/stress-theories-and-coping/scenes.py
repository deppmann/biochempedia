"""Appraisal and the Stress Response, staged on one study desk."""

from bp_parts import *
from bp_style import EndCard

# Concept colours follow the reference palette: TEAL for demands and stakes,
# GREEN for resources, BLUE for SAM, GOLD for HPA, and warm white for reading.
WARM = "#FFF1DF"
DESK = "#263C52"
PAPER = "#354E67"
EDGE = "#688298"
RULE = "#7896AC"
DARK = "#192C40"
SKIN = "#CCA18A"
SKIN_SHADE = "#A87366"
CUFF = "#4E627A"
QUESTION = "Can slow shutdown add wear?"
FAST_BLOOD = "#426C83"


def point(x, y):
    return np.array([x, y, 0.0])


def panel(width, height, center, fill=PAPER, edge=EDGE, radius=0.21):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        fill_color=fill, fill_opacity=1, stroke_color=edge, stroke_width=2,
    ).move_to(center)


def desk():
    top = panel(13.2, 7.12, point(0, 0), fill=DESK, edge="#425A70", radius=0.34)
    lip = Line(point(-6.13, -3.25), point(6.13, -3.25), color="#354D65", stroke_width=3)
    return VGroup(top, lip)


def sheet(width, height, center, fill=PAPER, edge=EDGE):
    shadow = panel(width, height, center + point(0.07, -0.09), DARK, DARK)
    face = panel(width, height, center, fill, edge)
    return VGroup(shadow, face)


def quiz_sheet(x=0):
    center = point(x, 0.05)
    base = sheet(4.48, 5.42, center)
    heading = VGroup(
        Line(point(-1.51, 1.83), point(-0.07, 1.83), color=TEAL, stroke_width=7),
        Line(point(-1.51, 1.52), point(1.51, 1.52), color=RULE, stroke_width=2),
    )
    questions = VGroup()
    for y, width in [(1.06, 2.54), (0.26, 2.17), (-0.54, 2.48), (-1.34, 1.95)]:
        questions.add(VGroup(
            Circle(radius=0.087, color=TEAL, stroke_width=2).move_to(point(-1.40, y)),
            Line(point(-1.14, y), point(-1.14 + width, y), color=RULE, stroke_width=3),
            Line(point(-1.13, y - 0.30), point(0.97, y - 0.30), color=RULE, stroke_width=1.6),
        ))
    return VGroup(base, VGroup(heading, questions).shift(center))


def pencil(tip, angle=0.62):
    shaft = RoundedRectangle(
        width=1.33, height=0.115, corner_radius=0.036,
        fill_color="#E7B88F", fill_opacity=1, stroke_width=0,
    ).move_to(point(0.85, 0))
    wood = Polygon(point(0, 0), point(0.21, 0.057), point(0.21, -0.057),
                   color=WARM, stroke_width=0, fill_opacity=1)
    lead = Polygon(point(0, 0), point(0.064, 0.018), point(0.064, -0.018),
                   color=DARK, stroke_width=0, fill_opacity=1)
    eraser = RoundedRectangle(
        width=0.17, height=0.115, corner_radius=0.035,
        color="#C88483", fill_opacity=1, stroke_width=0,
    ).move_to(point(1.49, 0))
    return VGroup(shaft, wood, lead, eraser).rotate(angle, about_point=ORIGIN).shift(tip)


def hand(at, writing=False, tight=False, mirrored=False):
    """Top-down hand silhouette, with three fingers visible around the pencil grip."""
    wrist = panel(0.70, 1.13, point(0.33, -0.66), CUFF, "#7B8DA2", radius=0.16)
    palm = Ellipse(width=0.77, height=0.92, fill_color=SKIN, fill_opacity=1,
                   stroke_color=SKIN_SHADE, stroke_width=2).move_to(point(0.21, -0.13))
    fingers = VGroup()
    for x, y, length in [(-0.05, 0.27, 0.56), (0.13, 0.34, 0.58), (0.31, 0.29, 0.49)]:
        finger = RoundedRectangle(
            width=0.19, height=length if not tight else length * 0.65, corner_radius=0.09,
            fill_color=SKIN, fill_opacity=1, stroke_color=SKIN_SHADE, stroke_width=1.8,
        ).move_to(point(x, y - (0.06 if tight else 0)))
        fingers.add(finger)
    grip = VGroup(wrist, palm, fingers)
    if writing:
        grip.add(pencil(point(-0.66, -0.10), 0.54 if tight else 0.83))
    thumb = Ellipse(width=0.25, height=0.49, fill_color=SKIN, fill_opacity=1,
                    stroke_color=SKIN_SHADE, stroke_width=1.8).rotate(-0.64).move_to(point(-0.17, 0.06))
    grip.add(thumb)
    if mirrored:
        grip.flip(UP, about_point=ORIGIN)
    return grip.shift(at)


def student_hands(x, tight=False, written=False):
    rest = hand(point(x - 1.10, -1.46), mirrored=True).rotate(-0.16)
    pose = point(x + 0.71, -1.43) if written else point(x + 0.62, -1.43)
    return rest, hand(pose, writing=True, tight=tight)


def written_answer():
    return VMobject(color=WARM, stroke_width=2.8).set_points_as_corners([
        point(3.16, -1.76), point(3.29, -1.69), point(3.40, -1.78),
        point(3.50, -1.70), point(3.63, -1.70),
    ])


def paper_tab(text, color=TEAL, size=32):
    tag = boxed_label(text, color=color, size=size, pad=0.23, fill_opacity=1, stroke=2)
    tag[0].set_fill(DARK, opacity=1)
    return tag


def resource_sheet(x, y, message=False):
    width, height = (3.05, 1.74) if message else (3.42, 3.85)
    base = sheet(width, height, point(x, y), fill="#294C4B", edge=GREEN)
    marks = VGroup()
    if message:
        marks.add(
            RoundedRectangle(width=0.71, height=0.42, corner_radius=0.11,
                             stroke_color=GREEN, stroke_width=2).move_to(point(x - 0.79, y + 0.28)),
            Line(point(x - 1.13, y - 0.22), point(x + 1.14, y - 0.22), color=GREEN, stroke_width=3),
            Line(point(x - 1.13, y - 0.48), point(x + 0.72, y - 0.48), color=GREEN, stroke_width=2),
        )
    else:
        for dy, length in [(1.13, 1.90), (0.43, 2.10), (-0.27, 1.68), (-0.97, 1.92)]:
            marks.add(
                Dot(point(x - 1.13, y + dy), color=GREEN, radius=0.058),
                Line(point(x - 0.90, y + dy), point(x - 0.90 + length, y + dy), color=GREEN, stroke_width=3),
            )
    return VGroup(base, marks)


def deadline_page(x=-0.45):
    page = sheet(4.48, 5.42, point(x, 0.05))
    tab = paper_tab("Deadline").move_to(point(x, 1.99))
    return page, tab


def score_sheet(x, h=4.85, angle=0):
    shape = sheet(3.12, h, point(0, 0))
    clasp = panel(0.94, 0.29, point(0, h / 2 - 0.24), "#435C74", RULE, radius=0.095)
    marks = VGroup()
    for y in [0.95, 0.39, -0.17, -0.73]:
        marks.add(
            Square(0.16, color=TEAL, stroke_width=2).move_to(point(-0.97, y)),
            Line(point(-0.68, y), point(0.98, y), color=RULE, stroke_width=3),
        )
    return VGroup(shape, clasp, marks).rotate(angle).shift(point(x, 0.15))


def judgment_plot():
    plot = Plot(box=(0.43, 5.87, -2.10, 2.20), xr=(0, 1), yr=(0, 0.5),
                yticks=[(0, "0")], ylabel="Cortisol effect size", color=WARM,
                size=28, label_size=34)
    category = T("Judgment only", 32, WARM).move_to(point(3.20, -2.64))
    baseline = plot.pt(0.51, 0)
    estimate = plot.pt(0.51, 0.35)  # lesson's pooled judgment-only estimate
    bar = Rectangle(width=2.54, height=estimate[1] - baseline[1],
                    stroke_width=0, fill_color=GOLD, fill_opacity=1)
    bar.move_to((baseline + estimate) / 2)
    value = M("0.35", size=36, color=GOLD).next_to(bar, UP, buff=0.21)
    return plot, category, bar, value


def body_page():
    """The same anatomy, gland cross-section and blood lane at every desk cut."""
    paper = sheet(11.54, 6.10, point(0, 0.02))
    head = Ellipse(width=1.27, height=1.48, color=RULE, stroke_width=2.6,
                   fill_color="#415B73", fill_opacity=1).move_to(point(-2.52, 1.71))
    torso = VMobject(stroke_color=RULE, stroke_width=3, fill_color="#415B73", fill_opacity=1)
    torso.set_points_smoothly([
        point(-2.09, 1.23), point(-1.85, 1.03), point(-1.12, 0.80),
        point(-0.48, 0.36), point(-0.78, -0.17), point(-1.14, -0.53),
        point(-1.17, -1.51), point(-0.98, -2.36), point(-4.07, -2.36),
        point(-3.83, -1.56), point(-3.85, -0.53), point(-4.25, -0.17),
        point(-4.57, 0.35), point(-3.96, 0.80), point(-3.10, 1.07),
        point(-2.94, 1.23),
    ])
    torso.close_path()
    body = VGroup(torso, head)
    lane = panel(5.91, 0.70, point(2.27, -1.62), "#263C55", "#6F89A1", radius=0.35)
    gland = Ellipse(width=1.04, height=0.57, color=GOLD, stroke_width=2.8,
                    fill_color="#675A46", fill_opacity=1).rotate(0.20).move_to(point(-1.12, -0.50))
    medulla = Ellipse(width=0.54, height=0.24, color=BLUE, stroke_width=2.6,
                      fill_color="#3D6880", fill_opacity=1).rotate(0.20).move_to(gland)
    return paper, body, lane, VGroup(gland, medulla)


def schematic():
    return scope_tag("Schematic", size=28, color=WARM).move_to(point(4.42, -2.62))


def route(points, color, width=5):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [point(x, y) for x, y in points]
    )


def fast_route():
    return route([(-2.47, 1.50), (-2.47, -0.46), (-1.13, -0.50)], BLUE, width=12)


def fast_release_path(end):
    return route([(-1.11, -0.50), (-0.53, -1.62), (end, -1.62)], BLUE)


def slow_nodes():
    return (
        Dot(point(-2.55, 1.86), radius=0.14, color=GOLD),
        Dot(point(-2.09, 1.42), radius=0.13, color=GOLD),
    )


def pituitary_route():
    return route([(-2.09, 1.42), (-1.60, 1.08), (0.36, 1.08), (0.36, -1.62),
                  (-0.49, -1.62), (-0.93, -0.35)], GOLD, width=10)


def blood_tokens(xs=(0.31, 0.95, 1.59), color=GOLD):
    return VGroup(*(Dot(point(x, -1.62), radius=0.27, color=color) for x in xs))


def heart_symbol():
    outline = VMobject(stroke_color=BLUE, stroke_width=3.8, fill_color="#38687E", fill_opacity=1)
    outline.set_points_smoothly([
        point(0, -0.74), point(-0.77, -0.04), point(-0.65, 0.54),
        point(-0.24, 0.56), point(0, 0.27), point(0.24, 0.56),
        point(0.65, 0.54), point(0.77, -0.04), point(0, -0.74),
    ])
    return outline.shift(point(2.54, 0.02))


def clock_face():
    face = Circle(radius=0.91, color=GOLD, stroke_width=3.5,
                  fill_color="#4F473B", fill_opacity=1).move_to(point(2.73, 0.25))
    pivot = Dot(face.get_center(), color=GOLD, radius=0.075)
    minute = Line(pivot.get_center(), pivot.get_center() + UP * 0.73, color=GOLD, stroke_width=5)
    hour = Line(pivot.get_center(), pivot.get_center() + UL * 0.34, color=WARM, stroke_width=4)
    return face, pivot, minute, hour


def calendar_strip():
    strip = panel(8.00, 2.40, point(0, -0.20), DARK, EDGE)
    divisions = VGroup(*(
        Line(point(x, -1.14), point(x, 0.74), color=EDGE, stroke_width=2)
        for x in [-1.33, 1.33]
    ))
    days = VGroup(*(
        RoundedRectangle(width=0.76, height=0.59, corner_radius=0.09, color=WARM,
                         stroke_width=3).move_to(point(x, -0.20))
        for x in [-2.67, 0, 2.67]
    )).set_z_index(1)
    return VGroup(strip, divisions, days)


def stage_tab(x):
    return panel(2.04, 1.50, point(x, -0.20), TEAL, TEAL, radius=0.18).set_fill(opacity=0.90)


def stage_label(text, x):
    return T(text, 34, TEAL).move_to(point(x, 1.42))


def predict_world():
    return VGroup(desk(), *body_page(), schematic(), blood_tokens((1.62, 2.83, 4.04)))


def predict_question():
    center = point(2.42, 2.17)
    card = question_card(QUESTION, color=WARM, size=35, max_w=5.50).move_to(center)
    return VGroup(panel(5.96, 1.12, center, DARK, EDGE), card)


class S00Hook(SpokenScene):
    def construct(self):
        left, right = quiz_sheet(-3.15), quiz_sheet(3.15)
        left.shift(LEFT * 0.43)
        right.shift(RIGHT * 0.43)
        l_rest, l_pencil = student_hands(-3.15)
        r_rest, r_pencil = student_hands(3.15)
        answer = written_answer()
        left_hands = VGroup(l_rest, l_pencil).shift(LEFT * 0.43)
        right_hands = VGroup(r_rest, r_pencil).shift(RIGHT * 0.43)
        self.add(desk(), left, right, left_hands, right_hands)
        self.at("same quiz")
        self.play(left.animate.shift(RIGHT * 0.43), right.animate.shift(LEFT * 0.43),
                  left_hands.animate.shift(RIGHT * 0.43), right_hands.animate.shift(LEFT * 0.43),
                  run_time=1.38)
        self.at("why does it")
        self.play(
            Transform(l_pencil, student_hands(-3.15, tight=True)[1]),
            Transform(r_pencil, student_hands(3.15, written=True)[1]),
            Create(answer), run_time=1.65,
        )
        self.at("one student sees")
        threat = T("Threat", 34, TEAL).move_to(point(-3.15, 3.16))
        self.play(FadeIn(threat), l_pencil.animate.shift(UP * 0.13 + LEFT * 0.12),
                  left[0][1].animate.set_fill("#46768A"), run_time=0.95)
        self.at("the other sees")
        challenge = T("Challenge", 34, TEAL).move_to(point(3.15, 3.16))
        self.play(FadeIn(challenge), r_pencil.animate.shift(RIGHT * 0.35 + UP * 0.08),
                  right[0][1].animate.set_fill("#46768A"), run_time=1.62)
        self.at("the questions on")
        guides = VGroup(*(
            Line(point(x - 1.52, 1.56), point(x + 1.52, 1.56), color=TEAL, stroke_width=5)
            for x in [-3.15, 3.15]
        ))
        self.play(Create(guides), left[0][1].animate.set_fill("#486781"),
                  right[0][1].animate.set_fill("#486781"), run_time=1.42)
        self.at("the students are making")
        self.play(FadeOut(guides), threat.animate.set_color(WARM), challenge.animate.set_color(WARM),
                  left[0][1].animate.set_fill(PAPER), right[0][1].animate.set_fill(PAPER), run_time=1.1)
        self.at("what the quiz means")
        self.play(FadeOut(threat), FadeOut(challenge), run_time=0.64)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Stress and Coping"
    TITLE = "Appraisal and the Stress Response"

    def construct(self):
        left, right = quiz_sheet(-3.15), quiz_sheet(3.15)
        title = fit_text(self.TITLE, max_w=10.1, min_size=32, size=42, color=WARM,
                         max_lines=1, font=TITLE_FONT).move_to(point(0, 3.16))
        rolling = pencil(point(3.34, -2.06), -0.22)
        self.add(desk(), left, right)
        self.play(left.animate.shift(RIGHT * 3.15), right.animate.shift(LEFT * 3.15),
                  FadeIn(title), FadeIn(rolling), run_time=0.48)
        self.remove(left)
        self.play(rolling.animate.shift(DOWN * 0.25 + RIGHT * 0.27).rotate(-0.14), run_time=0.62)
        self.wait(0.54)
        self.play(FadeOut(title), FadeOut(rolling), run_time=0.32)


class S02Stakes(SpokenScene):
    def construct(self):
        quiz = quiz_sheet()
        self.add(desk(), quiz)
        self.at("judging what")
        bracket = route([(-2.57, 1.75), (-2.79, 1.75), (-2.79, -1.58), (-2.57, -1.58)], TEAL)
        self.play(Create(bracket), quiz[0][1].animate.set_fill("#3C5C72"), run_time=1.70)
        self.at("is called primary")
        name = T("Primary appraisal", 35, TEAL).move_to(point(0, 3.16))
        self.play(FadeIn(name), run_time=0.67)
        self.at("the same quiz")
        annotation = paper_tab("Threat to grade", size=34).move_to(point(0, -2.11))
        self.play(FadeOut(bracket), FadeIn(annotation),
                  quiz[0][1].animate.set_fill("#2B5363"), run_time=1.20)
        self.at("grade or a challenge")
        challenge = paper_tab("Challenge", size=34).move_to(annotation)
        self.play(swap(annotation, challenge, run_time=0.83),
                  quiz[0][1].animate.set_fill("#40677B"), run_time=0.83)
        self.at("you can also")
        self.play(FadeOut(name), run_time=0.58)
        self.at("situation irrelevant", lead=0.53)
        irrelevant = paper_tab("Irrelevant", size=34).move_to(challenge)
        self.play(swap(challenge, irrelevant, run_time=0.60),
                  quiz[0][1].animate.set_fill(PAPER), run_time=0.60)
        self.at("or positive")
        positive = paper_tab("Positive", size=34).move_to(irrelevant)
        self.play(swap(irrelevant, positive, run_time=0.66))
        self.finish()


class S03Resources(SpokenScene):
    def construct(self):
        quiz = quiz_sheet()
        page, deadline = deadline_page()
        previous = paper_tab("Positive", size=34).move_to(point(0, -2.11))
        tabletop = desk()
        self.add(tabletop, quiz, previous)
        self.at("once you see")
        self.play(FadeOut(previous), run_time=0.28)
        self.play(quiz.animate.shift(LEFT * 0.45), run_time=0.49)
        self.play(ReplacementTransform(quiz[0], page), FadeOut(quiz[1]), run_time=0.67)
        self.play(FadeIn(deadline), run_time=0.28)
        self.at("what you have")
        self.play(page.animate.shift(LEFT * 1.69), deadline.animate.shift(LEFT * 1.69), run_time=1.75)
        self.at("judging your skills")
        outline = resource_sheet(2.04, -0.32)
        self.play(FadeIn(outline, shift=UP * 0.40), run_time=1.36)
        self.at("and support")
        partner = resource_sheet(3.35, 1.64, message=True)
        self.play(FadeIn(partner, shift=LEFT * 0.55), run_time=0.78)
        self.at("called secondary appraisal")
        heading = T("Secondary appraisal", 35, GREEN).move_to(point(0, 3.16))
        self.play(FadeIn(heading), run_time=0.67)
        self.at("a study outline")
        self.bring_to_back(outline)
        self.bring_to_back(tabletop)
        self.play(outline.animate.shift(LEFT * 0.31 + DOWN * 0.31), run_time=1.36)
        self.at("make a tight deadline")
        self.play(outline.animate.shift(LEFT * 0.10 + DOWN * 0.13),
                  partner.animate.shift(LEFT * 0.44), run_time=1.36)
        self.finish()


class S04JudgmentEvidence(SpokenScene):
    def construct(self):
        page, deadline = deadline_page(-2.14)
        outline = resource_sheet(1.63, -0.76)
        partner = resource_sheet(2.91, 1.64, message=True)
        previous = T("Secondary appraisal", 35, GREEN).move_to(point(0, 3.16))
        left_hand, right_hand = hand(point(-3.38, -2.17), mirrored=True), hand(point(-0.21, -2.17))
        self.add(desk(), outline, page, deadline, partner, previous)
        self.at("being judged")
        upright = score_sheet(-1.75, angle=-0.09)
        self.play(FadeOut(deadline), FadeOut(outline), FadeOut(partner), FadeOut(previous), run_time=0.36)
        self.play(ReplacementTransform(page, upright[0]), FadeIn(upright[1]), FadeIn(upright[2]), run_time=0.79)
        self.remove(*upright)
        self.add(upright)
        self.play(FadeIn(left_hand), FadeIn(right_hand), run_time=0.65)
        self.at("think poorly")
        self.play(upright.animate.rotate(0.09).shift(UP * 0.22), run_time=1.45)
        self.at("that's social evaluative")
        name = T("Social-evaluative threat", 35, TEAL).move_to(point(-2.15, 3.18))
        self.play(FadeIn(name), upright[0][1].animate.set_fill("#56758D"), run_time=0.78)
        self.at("in short adult lab tasks")
        self.play(FadeOut(left_hand), FadeOut(right_hand), FadeOut(name),
                  upright.animate.move_to(point(-3.65, 0.22)), run_time=1.15)
        self.play(upright[0][1].animate.set_fill(PAPER), run_time=0.27)
        plot, category, bar, value = judgment_plot()
        self.play(Create(plot.axes), FadeIn(plot.tick_labels), Create(plot.ticks),
                  FadeIn(plot.ylabel), run_time=1.00)
        self.at("that feature alone")
        self.play(FadeIn(category), run_time=0.62)
        self.at("a modest rise")
        rising_bar = bar.copy().stretch(0.001, 1, about_point=bar.get_bottom())
        self.play(ReplacementTransform(rising_bar, bar), run_time=3.25)
        self.at("rose by", lead=0.08)
        self.play(FadeIn(value), run_time=0.55)
        self.at("standard deviations")
        self.play(bar.animate.set_fill("#E8BE62"), run_time=0.95)
        self.finish()


class S05FastRoute(SpokenScene):
    def construct(self):
        upright = score_sheet(0).move_to(point(-3.65, 0.22))
        plot, category, bar, value = judgment_plot()
        bar.set_fill("#E8BE62")
        paper, body, lane, gland = body_page()
        tag = schematic()
        self.add(desk(), upright, plot, category, bar, value)
        self.at("how you read")
        self.play(FadeOut(plot), FadeOut(category), FadeOut(bar), FadeOut(value), run_time=0.48)
        self.play(upright.animate.move_to(point(0, 0.02)), run_time=0.67)
        self.play(
            AnimationGroup(ReplacementTransform(upright[0], paper), FadeOut(upright[1]),
                           FadeOut(upright[2]), FadeIn(body, scale=0.89), lag_ratio=0.15),
            run_time=1.95,
        )
        self.at("can run on")
        self.play(FadeIn(tag), run_time=0.65)
        self.at("on the faster clock")
        self.play(FadeIn(gland), body[0].animate.set_fill("#4A6882"), run_time=0.95)
        self.at("nerves carry impulses")
        nerve = fast_route()
        impulse = Dot(nerve.get_start(), color=BLUE, radius=0.27)
        self.play(Create(nerve), MoveAlongPath(impulse, nerve),
                  body[0].animate.set_fill("#558CA6"), rate_func=linear, run_time=4.22)
        self.at("the adrenal gland")
        medulla_label = T("Adrenal medulla", 32, BLUE).move_to(point(2.55, -0.34))
        self.play(gland[1].animate.set_fill(BLUE, 0.76), FadeIn(medulla_label), FadeOut(impulse), run_time=0.90)
        self.at("within seconds")
        self.play(FadeIn(lane), body[0].animate.set_fill("#415B73"), run_time=0.75)
        self.at("it releases")
        first = Dot(fast_release_path(2.05).get_start(), color=BLUE, radius=0.23)
        second = first.copy()
        adrenaline = T("Adrenaline", 30, BLUE).move_to(point(1.06, 0.38))
        noradrenaline = T("Noradrenaline", 30, BLUE).move_to(point(4.01, 0.38))
        self.play(
            AnimationGroup(
                MoveAlongPath(first, fast_release_path(2.05), run_time=2.00, rate_func=linear),
                MoveAlongPath(second, fast_release_path(4.48), run_time=2.25, rate_func=linear),
                FadeIn(adrenaline, run_time=0.80),
                FadeIn(noradrenaline, run_time=0.80),
                lag_ratio=0.20,
            )
        )
        self.at("into the blood")
        self.play(lane.animate.set_fill(FAST_BLOOD), run_time=0.70)
        self.finish()


class S06SlowRoute(SpokenScene):
    def construct(self):
        paper, body, lane, gland = body_page()
        lane.set_fill(FAST_BLOOD)
        gland[1].set_fill(BLUE, 0.76)
        medulla_label = T("Adrenal medulla", 32, BLUE).move_to(point(2.55, -0.34))
        adrenaline = T("Adrenaline", 30, BLUE).move_to(point(1.06, 0.38))
        noradrenaline = T("Noradrenaline", 30, BLUE).move_to(point(4.01, 0.38))
        release = blood_tokens((2.05, 4.48), BLUE)
        nerve = fast_route()
        self.add(desk(), paper, body, lane, gland, schematic(), nerve,
                 release, adrenaline, noradrenaline, medulla_label)
        self.at("the fast nerve pathway")
        self.play(FadeOut(adrenaline), FadeOut(noradrenaline), FadeOut(medulla_label), run_time=0.55)
        sam = T("SAM pathway", 33, BLUE).move_to(point(2.54, 1.58))
        heart = heart_symbol().scale(1.40)
        self.play(FadeIn(sam), FadeIn(heart), run_time=1.00)
        self.at("raises heart rate", lead=0.42)
        self.play(Succession(*[
            heart.animate(rate_func=there_and_back, run_time=0.46).scale(1.23).set_fill("#74C9DA")
            for _ in range(3)
        ]))
        self.at("and delivers fuel", lead=0.0)
        fuel = blood_tokens((0.15, 0.62, 1.09), BLUE)
        self.play(release.animate.shift(RIGHT * 0.28),
                  FadeIn(fuel, shift=LEFT * 0.70), run_time=0.66)
        self.play(fuel.animate.shift(RIGHT * 1.26), run_time=0.73)
        self.at("a slower route")
        self.play(FadeOut(sam), FadeOut(heart), FadeOut(fuel), FadeOut(release),
                  FadeOut(nerve), gland[1].animate.set_fill("#3D6880"),
                  lane.animate.set_fill("#263C55"), run_time=1.10)
        hypo, pituitary = slow_nodes()
        hypo_label = T("Hypothalamus", 30, GOLD).move_to(point(-1.29, 2.08), aligned_edge=LEFT)
        pit_label = T("Anterior pituitary", 30, GOLD).move_to(point(-1.29, 1.44), aligned_edge=LEFT)
        self.play(FadeIn(hypo), FadeIn(pituitary), body[1].animate.set_fill("#776E54"), run_time=0.74)
        self.at("the hypothalamus", lead=0.55)
        self.play(FadeIn(hypo_label), run_time=0.50)
        self.at("releases a hormone")
        first_path = Line(hypo.get_center(), pituitary.get_center(), color=GOLD, stroke_width=7)
        first = Dot(first_path.get_start(), radius=0.18, color=WARM)
        self.play(Create(first_path), MoveAlongPath(first, first_path),
                  FadeIn(pit_label), body[1].animate.set_fill("#D1A75D"), rate_func=linear, run_time=2.10)
        self.at("front of the pituitary", lead=0.12)
        self.play(pituitary.animate.scale(1.48), body[1].animate.set_fill("#415B73"),
                  FadeOut(first), run_time=1.12)
        self.at("the pituitary sends")
        second_path = pituitary_route()
        second = Dot(second_path.get_start(), radius=0.23, color=GOLD)
        self.play(FadeOut(hypo_label), FadeOut(pit_label), run_time=0.52)
        self.play(Create(second_path), MoveAlongPath(second, second_path),
                  lane.animate.set_fill("#535047"), rate_func=linear, run_time=3.60)
        self.play(gland[0].animate.set_fill(GOLD, 0.63), FadeOut(second),
                  pituitary.animate.scale(1 / 1.48), first_path.animate.set_stroke(width=3),
                  body[1].animate.set_fill("#415B73"), lane.animate.set_fill("#263C55"), run_time=0.77)
        self.finish()


class S07Cortisol(SpokenScene):
    def construct(self):
        paper, body, lane, gland = body_page()
        gland[0].set_fill(GOLD, 0.63)
        hypo, pituitary = slow_nodes()
        first_path = Line(hypo.get_center(), pituitary.get_center(), color=GOLD, stroke_width=3)
        outgoing = pituitary_route()
        self.add(desk(), paper, body, lane, gland, schematic(), hypo, pituitary, first_path, outgoing)
        self.at("that signal prompts")
        cortex = T("Adrenal cortex", 32, GOLD).move_to(point(2.57, -0.47))
        self.play(FadeOut(outgoing), FadeIn(cortex), run_time=0.79)
        self.at("to make cortisol", lead=0.60)
        stream = blood_tokens((2.03, 1.36, 0.69))
        for token in stream:
            token.move_to(point(-0.90, -0.50))
        paths = [route([(-0.90, -0.50), (-0.52, -1.62), (x, -1.62)], GOLD)
                 for x in [2.03, 1.36, 0.69]]
        self.play(LaggedStart(*(MoveAlongPath(token, path, rate_func=linear, run_time=1.18)
                               for token, path in zip(stream, paths)), lag_ratio=0.30),
                  lane.animate.set_fill("#655342"), run_time=2.30)
        self.at("the slower route")
        hpa = T("HPA axis", 34, GOLD).move_to(point(2.73, 1.86))
        self.play(FadeIn(hpa), first_path.animate.set_stroke(width=8), Create(outgoing),
                  body[1].animate.set_fill("#9F8251"), run_time=1.58)
        self.at("cortisol helps sustain")
        hormone = T("Cortisol", 30, GOLD).move_to(point(2.64, 0.19))
        self.play(FadeOut(outgoing), first_path.animate.set_stroke(width=3), FadeIn(hormone),
                  stream.animate.shift(RIGHT * 1.30), lane.animate.set_fill("#755B3F"),
                  rate_func=linear, run_time=2.36)
        self.at("its level peaks", lead=0.58)
        face, pivot, minute, hour = clock_face()
        later = T("Tens of minutes", 32, GOLD).move_to(point(2.73, 1.81))
        self.play(FadeOut(cortex), FadeOut(hpa), FadeOut(hormone), run_time=0.44)
        self.play(FadeIn(face), FadeIn(pivot), Create(minute), Create(hour), FadeIn(later), run_time=0.64)
        peak = T("Cortisol peak", 30, WARM).move_to(point(2.73, -1.00))
        self.play(Rotate(minute, angle=-2.30, about_point=pivot.get_center()), run_time=1.48)
        self.play(FadeIn(peak), run_time=0.40)
        feedback = route([(1.14, -1.62), (0.43, -1.15), (0.43, 1.65), (-1.73, 1.65)], GOLD, width=6)
        stop = Line(point(-1.73, 1.43), point(-1.73, 1.87), color=GOLD, stroke_width=6)
        self.at("it also signals", lead=0.55)
        self.play(FadeOut(face), FadeOut(pivot), FadeOut(minute), FadeOut(hour),
                  FadeOut(later), FadeOut(peak),
                  Succession(Create(feedback, run_time=0.46), Create(stop, run_time=0.14)),
                  run_time=0.60)
        self.at("signals the pathway", lead=0.49)
        self.play(hypo.animate.set_opacity(0.28), pituitary.animate.set_opacity(0.28),
                  first_path.animate.set_stroke(opacity=0.24), gland[0].animate.set_fill("#675A46", 1),
                  body[1].animate.set_fill("#415B73"), lane.animate.set_fill("#263C55"),
                  rate_func=linear, run_time=0.73)
        self.at("quiet down")
        self.play(FadeOut(feedback), FadeOut(stop), FadeOut(first_path), FadeOut(hypo),
                  FadeOut(pituitary), run_time=0.70)
        self.finish()


class S08SustainedStrain(SpokenScene):
    def construct(self):
        paper, body, lane, gland = body_page()
        flow = blood_tokens((1.99, 2.66, 3.33))
        scope = schematic()
        self.add(desk(), paper, body, lane, gland, scope, flow)
        self.at("when stress persists")
        self.play(FadeOut(flow), FadeOut(body), FadeOut(gland), FadeOut(lane), FadeOut(scope),
                  run_time=0.76)
        strip = calendar_strip()
        self.at("an early model", lead=0.84)
        self.play(FadeIn(strip[0], shift=UP * 0.32), run_time=0.53)
        model = T("Early model", 30, TEAL).move_to(point(0, 2.67))
        self.play(FadeIn(model), run_time=0.48)
        self.at("general adaptation syndrome", lead=0.55)
        name = T("General Adaptation Syndrome", 40, WARM).move_to(point(0, 2.09))
        self.play(FadeIn(name), run_time=0.54)
        self.at("described sustained strain")
        self.play(Create(strip[1]), FadeIn(strip[2]), strip[0].animate.set_fill("#2C4B63"), run_time=1.26)
        self.at("it started with", lead=0.10)
        tab = stage_tab(-2.67)
        alarm = stage_label("Alarm", -2.67)
        self.play(FadeIn(tab), FadeIn(alarm), run_time=0.64)
        self.at("continued through")
        resistance = stage_label("Resistance", 0)
        self.play(tab.animate.shift(RIGHT * 2.67), swap(alarm, resistance, run_time=0.90), run_time=0.90)
        self.at("and ended with")
        exhaustion = stage_label("Exhaustion", 2.67)
        self.play(tab.animate.shift(RIGHT * 2.67), swap(resistance, exhaustion, run_time=0.90), run_time=0.90)
        self.at("the model helped link")
        self.play(FadeOut(name), FadeOut(model), strip[0].animate.set_fill(DARK), run_time=0.62)
        self.at("prolonged strain")
        self.play(strip[2].animate.set_stroke(TEAL, width=3), run_time=1.40)
        self.finish()


class S09Predict(SpokenScene):
    def construct(self):
        tabletop, paper, body, lane, gland, scope, final_tokens = predict_world()
        strip = calendar_strip()
        strip[2].set_stroke(TEAL, width=3)
        stage = VGroup(strip, stage_tab(2.67), stage_label("Exhaustion", 2.67))
        tokens = blood_tokens((-0.21, 1.10, 2.41))
        quiz = quiz_sheet(2.91)
        quiz[0][1].set_stroke(TEAL)
        question = predict_question()
        self.add(tabletop, paper, stage)
        self.at("now picture the quiz")
        self.play(FadeOut(stage), run_time=0.45)
        self.play(FadeIn(quiz, shift=LEFT * 0.31), run_time=0.88)
        self.at("while the student's")
        self.play(FadeOut(quiz, shift=UP * 0.78 + RIGHT * 0.46), FadeIn(body), run_time=1.55)
        self.play(FadeIn(lane), FadeIn(gland), run_time=0.46)
        self.play(FadeIn(tokens), FadeIn(scope), run_time=0.64)
        self.at("the demand has passed")
        self.play(tokens.animate.shift(RIGHT * 0.65), lane.animate.set_fill("#6A5540"),
                  rate_func=linear, run_time=1.86)
        self.at("has been slow to settle")
        self.play(tokens.animate.shift(RIGHT * 0.20), lane.animate.set_fill("#534943"),
                  rate_func=linear, run_time=2.04)
        self.at("could a slow shutdown", lead=0.55)
        self.play(FadeIn(question), run_time=0.50)
        self.play(Transform(tokens, final_tokens), lane.animate.set_fill("#263C55"),
                  rate_func=linear, run_time=4.29)
        self.finish()


class S10Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(predict_world(), predict_question())
        self.wait(4.5)


class S11Return(SpokenScene):
    def construct(self):
        tabletop, paper, body, lane, gland, scope, tokens = predict_world()
        question = predict_question()
        self.add(tabletop, paper, body, lane, gland, scope, tokens, question)
        self.at("yes")
        self.remove(question)
        self.at("a response that stays")
        wear = "#D5B19B"
        self.play(tokens.animate.shift(RIGHT * 0.08), lane.animate.set_fill("#585244"),
                  body.animate.set_fill("#806356").set_stroke(wear),
                  rate_func=linear, run_time=3.55)
        self.at("the wear from", lead=0.56)
        crease = route([(4.93, -1.44), (4.64, -1.53), (4.85, -1.67), (4.60, -1.80)], wear, width=5)
        load = T("Allostatic load", 35, WARM).move_to(point(3.41, -0.57))
        self.play(Create(crease), FadeIn(load), run_time=0.52)
        self.play(body.animate.set_fill("#B68066"), rate_func=linear, run_time=3.65)
        self.at("back at the desk")
        quiz = quiz_sheet()
        self.play(FadeOut(load), FadeOut(crease), FadeOut(body), FadeOut(lane), FadeOut(gland),
                  FadeOut(scope), FadeOut(tokens), run_time=0.50)
        self.play(ReplacementTransform(paper, quiz[0]), run_time=0.65)
        self.play(FadeIn(quiz[1]), run_time=0.27)
        self.remove(*quiz)
        self.add(quiz)
        self.at("the same quiz can")
        left, right = quiz_sheet(-3.15), quiz_sheet(3.15)
        second = quiz_sheet()
        self.add(second)
        self.play(Transform(quiz, left), Transform(second, right), run_time=1.10)
        self.at("because each student")
        hands = VGroup(*student_hands(-3.15, tight=True), *student_hands(3.15, written=True))
        self.play(FadeIn(hands, shift=UP * 0.20), run_time=0.72)
        self.at("reads the stakes")
        self.play(Create(written_answer()), hands[-1].animate.shift(RIGHT * 0.35 + UP * 0.08), run_time=0.99)
        self.finish()


class S12End(EndCard):
    LINE = "Appraisal shapes stress, and the body responds on two clocks."
