"""How Timing Shapes Early Development, a word-timed Manim teaching film.

Color map (from the reference film's palette):
WHITE = anatomy, age, and motion landmarks. TEAL = nervous tissue and motor control.
GOLD = experience or an outside input. BLUE = measured ages and historical observations.
Neutral fills give the white contours and age rail depth.
"""

from bp_parts import *
import os


INK = "#E8EAF0"
STAGE = "#1C2330"
SKIN = "#4B5C71"
SKIN_LIGHT = "#697D93"
SKIN_DARK = "#334359"
TEAL_FILL = "#266066"
RAIL_Y = -2.76
RAIL_START, EMBRYONIC, FETAL, BIRTH, INFANCY = -5.88, -3.50, -0.76, 2.60, 5.42
GERM_CENTER = -4.70
EMBRYO_CENTER = -2.24
FETUS_CENTER = 0.95
PRENATAL_LABELS = ("Weeks 1–2", "Weeks 3–8", "Week 9 to birth")
QUESTION = "What can free hands do?"
EARLY_WALK, LATE_WALK = 8.2, 17.6
WALK_WIDTH = round(LATE_WALK - EARLY_WALK, 1)


def p(x, y):
    return np.array([x, y, 0.0])


def contour(start, segments, fill=SKIN, color=INK, width=3.5):
    """Cubic outline for a schematic anatomical silhouette, in diagram coordinates."""
    path = VMobject(stroke_color=color, stroke_width=width)
    path.start_new_path(p(*start))
    for x1, y1, x2, y2, x3, y3 in segments:
        path.add_cubic_bezier_curve_to(p(x1, y1), p(x2, y2), p(x3, y3))
    if fill is not None:
        path.close_path()
        path.set_fill(fill, 1)
    path.set_cap_style(CapStyleType.ROUND)
    path.joint_type = LineJointType.ROUND
    return path


def oval(width, height, x, y, fill=SKIN, color=INK, stroke=3):
    return Ellipse(width=width, height=height, stroke_color=color, stroke_width=stroke,
                   fill_color=fill, fill_opacity=1).move_to(p(x, y))


def text_at(text, x, y, size=34, color=TEXT, weight=NORMAL):
    return T(text, size, color, weight=weight).move_to(p(x, y))


def stage():
    return RoundedRectangle(width=12.8, height=5.59, corner_radius=0.25,
                            stroke_width=0, fill_color=STAGE, fill_opacity=1).move_to(p(0, 0.54))


def tag():
    return scope_tag(size=28, color=TEXT).move_to(p(5.68, -3.40))


def rail(prenatal=True):
    """Same age landmarks throughout. Prenatal sections are ordered schematically."""
    if prenatal:
        marks = (RAIL_START, EMBRYONIC, FETAL, BIRTH, INFANCY)
    else:
        marks = (BIRTH, INFANCY)
    track = Line(p(marks[0], RAIL_Y), p(marks[-1], RAIL_Y), color=INK, stroke_width=4)
    ticks = VGroup(*(Line(p(x, RAIL_Y - 0.13), p(x, RAIL_Y + 0.13),
                         color=INK, stroke_width=3) for x in marks))
    labels = VGroup()
    if prenatal:
        labels.add(text_at("Birth", BIRTH + 0.35, -3.24, 28))
        for title, left, right in zip(PRENATAL_LABELS, marks, marks[1:]):
            labels.add(text_at(title, (left + right) / 2, -3.24, 28))
    else:
        labels.add(text_at("Birth", BIRTH, -3.24, 28), text_at("Infancy", 4.00, -3.24, 28))
    return VGroup(track, ticks, labels)


def cursor(x):
    return Triangle(stroke_width=0, fill_color=INK, fill_opacity=1).rotate(PI).scale(0.14).move_to(p(x, -2.49))


def exposure(x=4.62, y=0.57, radius=0.38):
    return Circle(radius=radius, color=GOLD, stroke_width=3, fill_color=GOLD,
                  fill_opacity=0.66).move_to(p(x, y))


def arm_shape(kind):
    if kind == "bud":
        return contour((-0.38, 0.60), [
            (0.05, 0.61, 0.43, 0.37, 0.61, 0.07), (0.84, -0.34, 0.54, -0.64, 0.15, -0.54),
            (-0.18, -0.44, -0.34, -0.20, -0.48, 0.04), (-0.57, 0.29, -0.57, 0.51, -0.38, 0.60),
        ], SKIN_LIGHT)
    if kind == "short":
        hand_x, hand_y = 0.58, -0.27
    else:
        hand_x, hand_y = 1.24, -0.06
    return contour((-0.43, 0.51), [
        (-0.10, 0.62, 0.07, 0.40, 0.21, 0.05), (0.34, -0.18, hand_x - 0.24, hand_y, hand_x, hand_y + 0.19),
        (hand_x + 0.26, hand_y + 0.34, hand_x + 0.41, hand_y + 0.03, hand_x + 0.24, hand_y - 0.16),
        (hand_x + 0.09, hand_y - 0.29, 0.42, -0.57, 0.13, -0.54),
        (-0.20, -0.51, -0.49, -0.18, -0.56, 0.14), (-0.61, 0.32, -0.58, 0.45, -0.43, 0.51),
    ], SKIN_LIGHT)


def limb_crop(kind, x):
    shoulder = contour((-1.65, 2.10), [
        (-0.97, 2.11, -0.27, 1.48, -0.27, 0.65), (-0.21, 0.22, -0.39, -0.12, -0.68, -0.55),
        (-1.00, -0.93, -0.84, -1.47, -0.98, -1.87), (-1.27, -2.09, -1.87, -1.92, -1.96, -1.67),
        (-2.28, -0.98, -2.25, 0.25, -2.12, 1.07), (-2.03, 1.56, -1.93, 2.04, -1.65, 2.10),
    ])
    limb = arm_shape(kind).scale(1.6 if kind == "bud" else 1.4).shift(p(-0.42, -0.12))
    return VGroup(shoulder, limb).shift(p(x, 0.21))


def embryo(kind="formed", center=(-0.72, 0.46), scale=1.0):
    """Carried prenatal drawing; the positions of the ear and limb follow the drawing."""
    body = contour((-1.54, 0.37), [
        (-1.82, 1.15, -1.55, 2.03, -0.80, 2.18), (-0.13, 2.42, 0.66, 2.10, 0.89, 1.51),
        (1.01, 1.24, 1.02, 1.05, 1.12, 0.90), (1.33, 0.70, 1.26, 0.52, 1.03, 0.45),
        (0.91, 0.28, 0.73, 0.15, 0.55, 0.15), (0.36, -0.05, 0.58, -0.38, 0.78, -0.44),
        (1.26, -0.42, 1.64, -0.62, 1.64, -1.02), (1.63, -1.44, 1.22, -1.66, 0.81, -1.64),
        (0.57, -1.83, 0.09, -1.96, -0.31, -1.90), (-1.09, -1.78, -1.61, -1.28, -1.72, -0.68),
        (-1.79, -0.34, -1.71, 0.08, -1.54, 0.37),
    ])
    ear = contour((0.32, 0.80), [
        (0.51, 1.00, 0.73, 0.82, 0.67, 0.62), (0.62, 0.48, 0.52, 0.42, 0.41, 0.43),
    ], None, SKIN_LIGHT, 4)
    fold = contour((-0.85, -0.75), [
        (-0.49, -1.20, 0.02, -1.36, 0.46, -1.26), (0.65, -1.26, 0.79, -1.17, 0.89, -1.03),
    ], None, SKIN_LIGHT, 4)
    limb = arm_shape(kind).scale(0.75).shift(p(0.18, -0.43))
    figure = VGroup(body, ear, fold, limb)
    figure.scale(scale, about_point=ORIGIN).shift(p(*center))
    return figure


def neural_tube():
    return contour((-1.43, 2.01), [
        (-1.10, 2.24, -0.62, 2.23, -0.33, 1.96), (-0.88, 1.81, -1.17, 1.50, -1.41, 1.07),
        (-1.69, 0.59, -1.69, 0.03, -1.55, -0.40), (-1.32, -0.99, -0.95, -1.25, -0.55, -1.35),
        (-0.79, -1.47, -1.26, -1.29, -1.52, -0.97), (-1.86, -0.57, -2.00, -0.09, -1.94, 0.47),
        (-1.89, 1.16, -1.77, 1.73, -1.43, 2.01),
    ], "#4C959B", TEAL, 5)


def nervous_system():
    brain = contour((-1.86, 1.51), [
        (-1.89, 1.90, -1.47, 2.23, -1.00, 2.25), (-0.46, 2.30, -0.09, 2.03, -0.12, 1.64),
        (-0.14, 1.30, -0.46, 1.25, -0.75, 1.32), (-1.00, 1.22, -1.22, 1.24, -1.36, 1.34),
        (-1.56, 1.31, -1.77, 1.35, -1.86, 1.51),
    ], TEAL_FILL, TEAL, 4)
    cord = contour((-1.42, 1.49), [
        (-1.79, 1.17, -1.92, 0.62, -1.89, 0.10), (-1.87, -0.53, -1.63, -1.05, -1.14, -1.33),
        (-0.96, -1.42, -0.77, -1.47, -0.58, -1.45), (-1.06, -1.70, -1.59, -1.38, -1.89, -0.99),
        (-2.21, -0.46, -2.21, 0.05, -2.12, 0.54), (-2.04, 1.00, -1.85, 1.37, -1.60, 1.57),
    ], TEAL_FILL, TEAL, 3)
    return VGroup(cord, brain).scale(0.93, about_point=p(-1.48, 0.57)).shift(p(0.13, 0.07))


def fetal_figure():
    return embryo(center=(-0.78, 0.45), scale=1.16)


def fetal_brain():
    return nervous_system().scale(1.04, about_point=p(-1.08, 1.75)).shift(p(-0.06, 0.26))


def cells(multiple=False):
    positions = [(-0.24, 0.14), (0.23, 0.10), (0.0, -0.23)] if multiple else [(0, 0)]
    shell = oval(1.26, 1.26, 0, 0, SKIN_DARK)
    inside = VGroup(*(oval(0.46 if multiple else 0.66, 0.46 if multiple else 0.66,
                           x, y, SKIN_LIGHT, INK, 2) for x, y in positions))
    return VGroup(shell, inside)


def implanted():
    return cells(True).scale(1.16).move_to(p(1.82, -0.24))


def womb_wall():
    wall = contour((3.70, 2.69), [
        (2.27, 2.65, 1.62, 1.72, 1.50, 0.91), (1.33, 0.43, 1.52, 0.38, 1.33, -0.12),
        (0.91, -0.98, 0.98, -1.53, 1.23, -1.92), (2.51, -2.02, 3.82, -1.97, 4.91, -1.72),
        (5.32, -0.77, 5.38, 1.23, 5.19, 2.13), (4.80, 2.56, 4.25, 2.67, 3.70, 2.69),
    ])
    layer = contour((4.21, 2.32), [
        (2.70, 2.30, 2.36, 1.59, 2.26, 0.83), (2.21, 0.30, 2.31, 0.06, 2.20, -0.30),
        (1.99, -0.99, 1.86, -1.38, 2.05, -1.77), (1.66, -1.79, 1.54, -1.83, 1.35, -1.80),
        (1.19, -1.21, 1.42, -0.67, 1.61, -0.14), (1.84, 0.40, 1.62, 0.59, 1.87, 1.24),
        (2.22, 2.19, 3.06, 2.58, 4.21, 2.32),
    ], SKIN_LIGHT, SKIN_LIGHT, 0)
    return VGroup(wall, layer)


def prenatal_heading(text):
    return text_at(text, 3.72, 2.14, 39)


def observation(text):
    return text_at(text, 3.77, -0.78, 32, BLUE)


def record_limit():
    return text_at("Records cannot\nestablish safety", 3.82, -0.97, 31, BLUE)


def history_figure(focus, limb="bud"):
    figure = embryo(limb)
    if focus == "ear":
        return figure.scale(1.12, about_point=p(-0.72, 0.46)).shift(p(-0.94, -0.13))
    return figure.scale(1.06, about_point=p(-0.72, 0.46)).shift(p(-1.25, 0.40))


def shortened_limb_detail():
    plate = oval(2.25, 2.18, 0.66, 0.23, "#304459", BLUE, 3)
    limb = arm_shape("short").scale(1.20).set_fill("#A6BDCD").move_to(plate)
    return VGroup(plate, limb)


class S00Hook(SpokenScene):
    def construct(self):
        left = limb_crop("bud", -2.20)
        right = limb_crop("formed", 3.27)
        question = question_card("Same drug. Different risk?", y=2.77, size=43, color=TEXT).shift(RIGHT * 0.5)
        marker = cursor(FETUS_CENTER)
        dose = exposure(-0.08, 1.47, 0.43)

        self.add(stage(), rail(), marker, tag(), left, right, question)
        self.at("same drug", lead=0)
        self.play(FadeIn(dose), run_time=0.36)
        self.play(dose.animate.move_to(p(-1.03, 0.47)), run_time=1.40)
        self.at("why can timing")
        self.play(FadeOut(dose), left[1].animate.set_fill("#B7C7D6"), run_time=0.38)
        dose.move_to(p(5.67, 1.55))
        self.play(FadeIn(dose), run_time=0.30)
        self.play(dose.animate.move_to(p(5.35, 0.47)), run_time=1.14)
        self.at("these outlines")
        self.play(FadeOut(dose), run_time=0.41)
        self.at("a limb at two")
        self.play(right[1].animate.set_fill("#B7C7D6"), run_time=0.36)
        self.at("follow it back")
        whole = embryo()
        self.play(FadeOut(question), FadeOut(right, shift=LEFT * 0.80),
                  ReplacementTransform(left, whole), marker.animate.move_to(cursor(EMBRYO_CENTER)),
                  run_time=1.74)
        self.play(marker.animate.move_to(cursor(EMBRYONIC - 0.48)), run_time=1.24)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Brain Development and Sensitive Periods Across Behavior"
    TITLE = "How Timing Shapes Early Development"

    def construct(self):
        marker = cursor(EMBRYONIC - 0.48)
        first, second = self.TITLE.split(" Early ", 1)
        title = VGroup(T(first, 48, font=TITLE_FONT),
                       T("Early " + second, 48, font=TITLE_FONT)).arrange(DOWN, buff=0.22)
        title.move_to(p(2.39, 1.02))
        whole = embryo()
        self.add(stage(), rail(), marker, tag(), whole)
        self.play(whole.animate.shift(LEFT * 2.27), FadeIn(title),
                  marker.animate.move_to(cursor(RAIL_START + 0.15)), run_time=0.80)
        self.wait(0.65)
        self.play(FadeOut(title), run_time=0.40)


class S02Germinal(SpokenScene):
    def construct(self):
        marker = cursor(RAIL_START + 0.15)
        previous = embryo().shift(LEFT * 2.27)
        wall = womb_wall()
        egg = cells().scale(1.58).move_to(p(-1.25, 0.78))
        divided = cells(True).scale(1.70).move_to(p(-1.03, 0.66))
        implant = implanted()
        label = text_at("Germinal stage", -2.72, 2.23, 40)

        self.add(stage(), rail(), marker, tag(), previous)
        self.at("during weeks", lead=0)
        self.play(ReplacementTransform(previous, wall), marker.animate.move_to(cursor(-5.26)),
                  run_time=1.00)
        self.play(FadeIn(egg), run_time=0.61)
        self.at("fertilized egg")
        self.play(ReplacementTransform(egg, divided), run_time=1.14)
        self.play(ReplacementTransform(divided, implant), marker.animate.move_to(cursor(GERM_CENTER)),
                  run_time=0.80)
        self.at("in the wall")
        self.play(implant.animate.shift(RIGHT * 0.20), wall[1].animate.set_fill("#96A9BC"),
                  run_time=1.34)
        self.at("this is the germinal", lead=-0.48)
        self.play(FadeIn(label), marker.animate.move_to(cursor(EMBRYONIC - 0.19)), run_time=0.37)
        self.at("soon the basic")
        self.play(FadeOut(wall), FadeOut(label),
                  ReplacementTransform(implant, embryo("bud")), run_time=2.05)
        self.finish()


class S03Embryonic(SpokenScene):
    def construct(self):
        body = embryo("bud")
        marker = cursor(EMBRYONIC - 0.19)
        heading = prenatal_heading("Embryonic stage")
        tube = neural_tube()
        system = nervous_system()

        self.add(stage(), rail(), marker, tag(), body)
        self.at("the embryonic stage")
        self.play(FadeIn(heading), marker.animate.move_to(cursor(EMBRYO_CENTER)), run_time=1.14)
        self.at("from week three")
        self.play(body[0].animate.set_fill(SKIN_DARK), run_time=1.28)
        self.at("a structure called")
        self.add(tube)
        self.at("neural tube")
        tube_text = text_at("Neural tube", 3.70, 0.63, 34, TEAL)
        self.play(FadeIn(tube_text), run_time=0.45)
        self.at("forms the early")
        self.play(ReplacementTransform(tube, system),
                  swap(tube_text, text_at("Brain and spinal cord", 3.70, 0.63, 32, TEAL)),
                  run_time=1.15)
        self.at("spinal cord")
        self.play(system[0].animate.set_fill("#4C959B"), run_time=0.38)
        self.at("limbs and other", lead=0.48)
        self.play(Transform(body[3], embryo()[3]), body[0].animate.set_fill(SKIN), run_time=2.22)
        self.finish()


class S04Fetal(SpokenScene):
    def construct(self):
        body, neural = embryo(), nervous_system()
        neural[0].set_fill("#4C959B")
        marker = cursor(EMBRYO_CENTER)
        previous = prenatal_heading("Embryonic stage")
        previous_neural = text_at("Brain and spinal cord", 3.70, 0.63, 32, TEAL)
        label = prenatal_heading("Fetal stage")
        brain = fetal_brain()
        larger = fetal_figure()
        dose = exposure()

        self.add(stage(), rail(), marker, tag(), body, neural, previous, previous_neural)
        self.at("from week nine", lead=0)
        self.play(FadeOut(previous_neural), FadeOut(previous),
                  marker.animate.move_to(cursor(FETAL + 0.21)), run_time=1.45)
        self.at("the fetal stage")
        self.play(FadeIn(label), body.animate.scale(1.05, about_point=p(-0.75, 0.49)),
                  marker.animate.move_to(cursor(FETUS_CENTER)), run_time=2.02)
        self.at("structures already in place")
        self.play(Transform(body, larger), Transform(neural, brain), run_time=2.62)
        self.at("brain circuits", lead=0.38)
        view = oval(3.55, 3.22, 3.77, -0.08, SKIN_DARK, TEAL, 3)
        self.play(TransformFromCopy(neural[1], view), run_time=0.68)
        positions = [p(2.86, -0.40), p(3.34, 0.65), p(4.17, 0.88),
                     p(4.70, 0.11), p(4.09, -0.82), p(3.58, -0.19)]
        nodes = VGroup(*(Dot(at, radius=0.084, color=TEAL) for at in positions))
        links = VGroup(*(Line(positions[a], positions[b], color=TEAL, stroke_width=4)
                         for a, b in [(0, 1), (1, 2), (2, 3), (0, 5), (5, 3), (5, 4), (3, 4)]))
        self.at("keep maturing", lead=0.10)
        self.play(LaggedStart(*(Create(link) for link in links), lag_ratio=0.25),
                  LaggedStart(*(FadeIn(node) for node in nodes), lag_ratio=0.20), run_time=2.76)
        self.at("an outside agent")
        self.play(FadeOut(view), FadeOut(nodes), FadeOut(links), run_time=0.65)
        self.add(dose.shift(RIGHT * 1.10))
        self.play(dose.animate.move_to(exposure()), run_time=2.16)
        self.at("called a teratogen")
        self.play(FadeIn(text_at("Teratogen", 4.62, -0.16, 34, GOLD)), run_time=0.75)
        self.finish()


class S05Thalidomide(SpokenScene):
    def construct(self):
        figure = fetal_figure()
        neural = fetal_brain()
        marker = cursor(FETUS_CENTER)
        dose = exposure()
        old = text_at("Teratogen", 4.62, -0.16, 34, GOLD)
        heading = text_at("Historical records", 3.49, 2.16, 37)
        drug = text_at("Thalidomide", 4.62, -0.16, 34, GOLD)
        bud = embryo("bud")
        ear_age = observation("Around days 20–24")
        limb_age = observation("From around day 24")

        old_stage = prenatal_heading("Fetal stage")
        self.add(stage(), rail(), marker, tag(), figure, neural, dose, old, old_stage)
        self.at("historical records", lead=0)
        self.play(swap(old_stage, heading, 0.93), FadeOut(neural),
                  marker.animate.move_to(cursor(EMBRYO_CENTER)), Transform(figure, bud), run_time=1.85)
        self.at("the drug thalidomide")
        self.play(swap(old, drug), run_time=1.0)
        self.at("around days", lead=-0.45)
        origin = text_at("After fertilization", 3.77, -1.49, 28)
        self.play(FadeIn(origin), Transform(figure, history_figure("ear")), run_time=2.17)
        ear_outline = Circle(0.57, color=BLUE, stroke_width=6).move_to(p(-1.08, 1.07))
        self.at("especially to ear", lead=0.23)
        self.play(Create(ear_outline), FadeIn(ear_age),
                  figure[1].animate.set_stroke(BLUE, 6), run_time=1.56)
        self.at("from around day")
        limb_outline = Ellipse(width=1.62, height=1.31, color=BLUE, stroke_width=5).move_to(p(-1.48, 0.38))
        self.play(FadeOut(ear_outline), swap(ear_age, limb_age),
                  Transform(figure, history_figure("limb")), run_time=1.82)
        self.at("also show shortened")
        shortened = history_figure("limb", "short")[3].set_fill("#A6BDCD")
        self.play(Transform(figure[3], shortened), Create(limb_outline), run_time=0.61)
        self.at("shortened upper limbs", lead=-0.08)
        detail = shortened_limb_detail()
        self.add(detail)
        self.at("when those limbs")
        self.play(FadeOut(limb_outline), FadeOut(detail), Transform(figure, bud), run_time=1.75)
        self.at("these records can't")
        self.play(FadeOut(origin), FadeOut(limb_age), run_time=0.42)
        self.play(FadeIn(record_limit()), FadeOut(dose), FadeOut(drug), run_time=1.22)
        self.finish()


class S06OngoingVulnerability(SpokenScene):
    def construct(self):
        marker = cursor(EMBRYO_CENTER)
        figure = embryo("bud")
        heading = text_at("Historical records", 3.49, 2.16, 37)
        safety = record_limit()
        cell_detail = cells(True).scale(1.17).move_to(p(-4.12, 0.44))
        embryo_detail = VGroup(embryo("bud"), neural_tube()).scale(0.60).move_to(p(-0.79, 0.60))
        fetus_detail = VGroup(fetal_figure(), fetal_brain()).scale(0.64).move_to(p(2.69, 0.57))
        dose = exposure(4.88, 1.86, 0.28)
        alcohol = place_label(T("Alcohol", 32, GOLD), dose, dirs=(DOWN,), buff=0.18)

        self.add(stage(), rail(), marker, tag(), figure, heading, safety)
        self.at("the effect of an experience", lead=0)
        self.play(FadeOut(heading), FadeOut(safety), ReplacementTransform(figure, cell_detail),
                  marker.animate.move_to(cursor(GERM_CENTER)), run_time=1.90)
        self.at("what is developing")
        self.play(marker.animate.move_to(cursor(EMBRYO_CENTER)), FadeIn(embryo_detail[0]), run_time=2.14)
        self.at("the brain keeps", lead=0.58)
        self.play(DrawBorderThenFill(embryo_detail[1]), run_time=1.14)
        self.play(marker.animate.move_to(cursor(FETUS_CENTER)), FadeIn(fetus_detail[0]), run_time=1.13)
        self.at("throughout pregnancy", lead=-0.72)
        self.play(FadeIn(fetus_detail[1]), marker.animate.move_to(cursor(BIRTH - 0.20)), run_time=0.85)
        self.at("so alcohol", lead=-0.25)
        self.play(FadeIn(dose), FadeIn(alcohol), run_time=0.71)
        self.at("any prenatal stage", lead=0.58)
        bracket = contour((RAIL_START, -1.98), [
            (RAIL_START, -1.91, RAIL_START, -1.84, RAIL_START, -1.76),
            (-3.0, -1.76, -0.3, -1.76, BIRTH, -1.76),
            (BIRTH, -1.84, BIRTH, -1.91, BIRTH, -1.98),
        ], None, GOLD, 5)
        risk = text_at("Brain vulnerability", -1.64, -1.34, 30, GOLD)
        self.play(Create(bracket), run_time=1.48)
        self.play(FadeIn(risk), run_time=0.43)
        self.at("the agent the dose")
        factors = text_at("Agent · Dose · Individual vulnerability", 0, 2.66, 32)
        self.play(FadeIn(factors), run_time=0.75)
        self.at("individual vulnerability")
        self.play(FadeOut(bracket), FadeOut(risk), FadeOut(dose), FadeOut(alcohol), run_time=1.55)
        self.finish()


def newborn_profile(mature=False):
    head = contour((-2.24, -1.60), [
        (-2.95, -1.56, -3.48, -1.02, -3.66, -0.32), (-4.07, 0.98, -3.60, 2.27, -2.61, 2.63),
        (-1.63, 3.02, -0.54, 2.77, -0.12, 2.10), (0.09, 1.80, 0.13, 1.43, 0.22, 1.15),
        (0.30, 1.03, 0.61, 0.87, 0.71, 0.68), (0.78, 0.56, 0.68, 0.43, 0.46, 0.39),
        (0.50, 0.23, 0.48, 0.12, 0.41, 0.06), (0.49, -0.08, 0.38, -0.31, 0.18, -0.41),
        (-0.04, -0.55, -0.27, -0.54, -0.48, -0.57), (-0.60, -0.90, -0.42, -1.32, -0.21, -1.66),
        (-0.86, -2.02, -1.59, -2.05, -2.24, -1.60),
    ])
    eye = contour((-0.56, 1.10), [
        (-0.44, 0.99, -0.21, 1.00, -0.10, 1.10),
    ], None, INK, 3)
    ear = contour((-1.02, 0.73), [
        (-1.20, 0.90, -1.44, 0.71, -1.38, 0.42), (-1.32, 0.26, -1.21, 0.20, -1.08, 0.25),
    ], None, INK, 3)
    stem = contour((-2.59, 1.34), [
        (-2.85, 0.98, -2.78, 0.52, -2.56, 0.34), (-2.37, 0.12, -2.28, -0.03, -2.25, -0.25),
        (-1.95, -0.35, -1.83, -0.14, -1.95, 0.06), (-1.99, 0.40, -2.20, 0.60, -2.29, 0.76),
        (-2.33, 1.03, -2.19, 1.20, -2.30, 1.36), (-2.39, 1.46, -2.50, 1.43, -2.59, 1.34),
    ], TEAL_FILL, TEAL, 3.5)
    brain = contour((-3.14, 1.51), [
        (-3.13, 1.92, -2.64, 2.29, -2.09, 2.31), (-1.69, 2.41, -1.23, 2.28, -1.08, 1.92),
        (-0.79, 1.64, -0.96, 1.28, -1.27, 1.25), (-1.42, 1.12, -1.72, 1.13, -1.91, 1.24),
        (-2.09, 1.09, -2.33, 1.08, -2.50, 1.21), (-2.85, 1.12, -3.12, 1.25, -3.14, 1.51),
    ], TEAL if mature else TEAL_FILL, TEAL, 3.5)
    return VGroup(head, eye, ear, stem, brain)


def fingertip():
    finger = contour((4.56, 0.32), [
        (3.93, 0.41, 2.01, 0.52, 0.58, 0.36), (0.34, 0.34, 0.25, 0.20, 0.34, 0.07),
        (0.44, -0.11, 0.70, -0.09, 0.93, -0.08), (2.01, -0.06, 3.25, -0.10, 4.58, -0.24),
        (4.84, -0.19, 4.88, 0.23, 4.56, 0.32),
    ], "#73592B", GOLD)
    nail = contour((0.48, 0.23), [
        (0.57, 0.30, 0.77, 0.27, 0.89, 0.25), (0.92, 0.22, 0.94, 0.15, 0.93, 0.11),
    ], None, GOLD, 2.75)
    return VGroup(finger, nail).rotate(-0.14, about_point=p(0.4, 0.16)).shift(p(-0.23, 0.20))


def rooting_arc(angle):
    return Arc(radius=0.92, start_angle=-2.15, angle=angle, arc_center=p(-0.30, -0.57),
               color=INK, stroke_width=5).add_tip(tip_length=0.16)


class S07Rooting(SpokenScene):
    def construct(self):
        marker = cursor(BIRTH - 0.20)
        old_rail = rail()
        factors = text_at("Agent · Dose · Individual vulnerability", 0, 2.66, 32)
        cells_at_birth = cells(True).scale(1.17).move_to(p(-4.12, 0.44))
        early = VGroup(embryo("bud"), neural_tube()).scale(0.60).move_to(p(-0.79, 0.60))
        late = VGroup(fetal_figure(), fetal_brain()).scale(0.64).move_to(p(2.69, 0.57))
        face = newborn_profile()
        pivot = p(-1.66, -1.22)
        finger = fingertip()
        arc = rooting_arc(1.5)

        self.add(stage(), old_rail, marker, tag(), cells_at_birth, early, late, factors)
        self.at("at birth", lead=0)
        self.play(FadeOut(cells_at_birth), FadeOut(early), FadeOut(factors),
                  ReplacementTransform(late, face), marker.animate.move_to(cursor(BIRTH + 0.18)),
                  run_time=1.82)
        self.play(swap(old_rail, rail(False), 0.66))
        self.at("stroke a newborn's", lead=0.72)
        self.play(FadeIn(finger, shift=LEFT * 0.77), run_time=0.72)
        self.play(finger.animate.shift(p(-0.16, 0.10)), run_time=0.86)
        self.at("head turns toward")
        self.play(Rotate(face, angle=-0.13, about_point=pivot), Create(arc), run_time=1.55)
        self.at("the brainstem controls", lead=0.32)
        label = text_at("Rooting reflex", 3.13, 1.23, 41)
        self.play(face[3].animate.set_fill(TEAL, 0.91), FadeOut(finger), FadeIn(label), run_time=0.42)
        self.at("it typically fades")
        self.play(Transform(arc, rooting_arc(0.40).set_opacity(0.42)),
                  Transform(face, newborn_profile(mature=True)),
                  marker.animate.move_to(cursor(3.94)), run_time=1.78)
        self.play(FadeOut(arc), run_time=0.55)
        self.finish()


def stroke_path(points, width, color):
    line = VMobject(stroke_color=color, stroke_width=width)
    line.set_points_smoothly([p(*point) for point in points])
    line.set_cap_style(CapStyleType.ROUND)
    return line


def limb_path(points, width=23):
    outside = stroke_path(points, width + 6, INK)
    inside = stroke_path(points, width, SKIN_LIGHT)
    return VGroup(outside, inside)


def child_head():
    face = contour((-1.88, 0.59), [
        (-2.50, 0.71, -2.93, 1.25, -2.87, 1.92), (-2.86, 2.57, -2.25, 2.91, -1.65, 2.88),
        (-1.01, 2.85, -0.51, 2.42, -0.52, 1.85), (-0.34, 1.70, -0.24, 1.56, -0.35, 1.50),
        (-0.42, 1.46, -0.46, 1.40, -0.47, 1.28), (-0.48, 0.91, -0.75, 0.69, -1.12, 0.65),
        (-1.35, 0.58, -1.63, 0.55, -1.88, 0.59),
    ], SKIN_LIGHT)
    ear = contour((-1.98, 1.58), [
        (-2.24, 1.80, -2.38, 1.45, -2.14, 1.34),
    ], None, INK, 3)
    eye = VGroup(oval(0.27, 0.15, -0.94, 1.76, INK, INK, 1.5),
                 Dot(p(-0.88, 1.75), radius=0.062, color=SKIN_DARK))
    return VGroup(face, ear, eye)


def child_torso(seated):
    body = contour((-2.00, 0.86), [
        (-2.48, 0.74, -2.74, 0.42, -2.72, -0.02), (-2.70, -0.46, -2.91, -0.84, -2.73, -1.18),
        (-2.54, -1.55, -1.74, -1.65, -1.36, -1.37), (-1.09, -1.15, -1.08, -0.76, -1.03, -0.45),
        (-0.94, 0.04, -0.78, 0.42, -1.15, 0.70), (-1.41, 0.83, -1.67, 0.96, -2.00, 0.86),
    ])
    if not seated:
        body.scale(0.85, about_point=p(-1.68, 0.75)).shift(DOWN * 0.12)
    return body


def hands(mode):
    locations = {
        "support": [(-2.99, -1.76), (0.12, -1.68)],
        "lift": [(-1.30, -0.88), (0.31, -1.04)],
        "free": [(-0.55, -0.54), (0.94, -0.84)],
        "hold": [(0.73, -0.51), (1.39, -0.71)],
        "turn": [(0.69, -0.35), (1.52, -0.63)],
        "inspect": [(0.62, -0.20), (1.53, -0.42)],
        "lift toy": [(-0.23, 0.23), (0.78, 0.48)],
        "step": [(-3.16, -0.01), (0.43, 0.22)],
        "fingers": [(-3.00, -0.31), (0.82, 0.47)],
    }
    left, right = locations[mode]
    open_hand = {
        "support": (-0.10, 0.12), "lift": (-0.75, 0.88), "free": (-0.38, 0.32), "hold": (-0.8, -0.78),
        "turn": (-0.60, -0.75), "inspect": (-0.48, -0.66),
        "lift toy": (-0.11, -0.54),
        "step": (0.35, -0.5), "fingers": (0.45, 0.72),
    }
    angles = open_hand[mode]
    result = []
    for (x, y), angle in zip((left, right), angles):
        palm = oval(0.55, 0.40, x, y, SKIN_LIGHT)
        fingers = VGroup(*(oval(0.24, 0.092, x + 0.26, y + offset, SKIN_LIGHT, INK, 1.25)
                           for offset in (-0.105, 0.015, 0.135)))
        result.append(VGroup(fingers, palm).rotate(angle, about_point=p(x, y)))
    return VGroup(*result)


def child_arms(mode):
    routes = {
        "support": ([(-2.43, 0.42), (-2.63, -0.54), (-2.99, -1.76)],
                    [(-1.15, 0.38), (-0.31, -0.62), (0.12, -1.68)]),
        "lift": ([(-2.43, 0.42), (-2.42, -0.63), (-1.30, -0.88)],
                 [(-1.15, 0.38), (-0.53, -0.56), (0.31, -1.04)]),
        "free": ([(-2.43, 0.42), (-2.19, -0.51), (-0.55, -0.54)],
                 [(-1.15, 0.38), (-0.47, -0.50), (0.94, -0.84)]),
        "hold": ([(-2.43, 0.42), (-1.72, -0.41), (0.73, -0.51)],
                 [(-1.15, 0.38), (-0.32, -0.27), (1.39, -0.71)]),
        "turn": ([(-2.43, 0.42), (-1.84, -0.25), (0.69, -0.35)],
                 [(-1.15, 0.38), (-0.23, -0.20), (1.52, -0.63)]),
        "inspect": ([(-2.43, 0.42), (-1.80, -0.14), (0.62, -0.20)],
                    [(-1.15, 0.38), (-0.03, -0.08), (1.53, -0.42)]),
        "lift toy": ([(-2.43, 0.42), (-1.62, -0.39), (-0.23, 0.23)],
                     [(-1.15, 0.38), (-0.50, 0.02), (0.78, 0.48)]),
        "step": ([(-2.38, 0.38), (-2.81, 0.10), (-3.16, -0.01)],
                 [(-1.19, 0.43), (-0.46, 0.18), (0.43, 0.22)]),
        "fingers": ([(-2.38, 0.38), (-2.75, 0.01), (-3.00, -0.31)],
                    [(-1.19, 0.43), (-0.33, 0.58), (0.82, 0.47)]),
    }
    left, right = routes[mode]
    return VGroup(limb_path(left, 15), limb_path(right, 19))


def child_legs(pose):
    routes = {
        "stand": ([(-2.12, -0.73), (-2.15, -1.36), (-2.30, -1.92)],
                  [(-1.59, -0.75), (-1.51, -1.46), (-1.56, -1.94)]),
        "step": ([(-2.15, -0.75), (-2.12, -1.35), (-2.29, -1.93)],
                 [(-1.59, -0.73), (-0.98, -1.17), (-0.64, -1.74)]),
        "sit": ([(-1.94, -1.10), (-1.16, -1.55), (-0.22, -1.85)],
                [(-2.00, -1.19), (-1.17, -1.79), (0.19, -1.87)]),
    }
    legs = VGroup()
    for track in routes[pose]:
        x, y = track[-1]
        legs.add(VGroup(limb_path(track, 27), oval(0.67, 0.32, x + 0.17, y, SKIN_LIGHT)))
    return legs


def infant(pose="stand", arms="step"):
    seated = pose == "sit"
    figure = VGroup(child_legs(pose), child_torso(seated), child_head(), child_arms(arms), hands(arms))
    return figure


def direction_arrow(start, end):
    return Arrow(p(*start), p(*end), buff=0, color=TEAL, stroke_width=6,
                 max_tip_length_to_length_ratio=0.10)


def outward_arrow():
    return direction_arrow((-1.23, -0.44), (1.70, -0.44))


def finger_detail():
    palm = oval(0.94, 1.04, 3.74, -0.91, SKIN_LIGHT)
    fingers = VGroup(*(oval(width, 0.25, 4.21 + (width - 0.85) / 2, y, SKIN_LIGHT, INK, 2.3)
                       for width, y in ((0.91, -0.55), (1.08, -0.83), (0.89, -1.11))))
    thumb = oval(0.48, 0.30, 3.80, -0.36, SKIN_LIGHT).rotate(0.88)
    inset = oval(2.83, 2.08, 4.05, -0.77, SKIN_DARK, TEAL, 3)
    return VGroup(inset, fingers, thumb, palm)


def flexed_detail():
    inset = finger_detail()
    for finger, angle in zip(inset[1], (0.41, 0.20, -0.27)):
        finger.rotate(angle, about_point=finger.get_left())
    return inset


class S08MotorControl(SpokenScene):
    def construct(self):
        figure = infant()
        face = newborn_profile(mature=True)
        old = text_at("Rooting reflex", 3.13, 1.23, 41)
        marker = cursor(3.94)
        tip = figure[2]
        tip.rotate(-0.12, about_point=p(-1.61, 0.72))
        down = direction_arrow((2.14, 2.12), (2.14, -1.78))
        out = outward_arrow()
        l1 = text_at("Head to toe", 4.19, 1.05, 36, TEAL)
        l2 = text_at("Cephalocaudal\ndevelopment", 4.32, 0.96, 33, TEAL)
        l3 = text_at("Center outward", 3.96, 1.28, 34, TEAL)
        l4 = text_at("Proximodistal\ndevelopment", 3.96, 1.15, 33, TEAL)

        self.add(stage(), rail(False), marker, tag(), face, old)
        self.at("as reflexes fade", lead=0)
        self.play(ReplacementTransform(face, figure), FadeOut(old), run_time=1.24)
        self.at("deliberate movement")
        self.play(Rotate(tip, 0.16, about_point=p(-1.61, 0.72)), run_time=0.63)
        self.play(Rotate(tip, -0.04, about_point=p(-1.61, 0.72)), run_time=0.66)
        self.at("control tends to")
        self.play(Create(down), run_time=0.96)
        self.at("head to toe")
        self.play(Transform(figure[0], child_legs("step")), FadeIn(l1),
                  marker.animate.move_to(cursor(4.30)), run_time=1.42)
        self.at("a pattern called", lead=-0.43)
        self.play(swap(l1, l2), run_time=1.07)
        self.at("it also tends", lead=0.80)
        self.play(FadeOut(l2), FadeOut(down), run_time=0.22)
        self.play(GrowArrow(out, run_time=0.44), FadeIn(l3, run_time=0.30),
                  Transform(figure[0], child_legs("stand"), run_time=0.72))
        self.at("from the body's center", lead=0.70)
        self.play(Transform(figure[3], child_arms("fingers")),
                  Transform(figure[4], hands("fingers")), run_time=1.25)
        self.at("center outward", lead=0.08)
        detail = finger_detail()
        self.play(FadeIn(detail, scale=0.62), run_time=0.65)
        self.at("that pattern is called", lead=0.63)
        self.play(swap(l3, l4, run_time=0.46))
        self.at("proximodistal development", lead=0.17)
        finger_set = figure[4][1][0]
        flex_on_body = LaggedStart(*(finger.animate.rotate(angle, about_point=finger.get_left())
                                    for finger, angle in zip(finger_set, (0.29, 0.20, -0.24))),
                                  lag_ratio=0.53)
        flex_in_detail = LaggedStart(*(finger.animate.rotate(angle, about_point=finger.get_left())
                                      for finger, angle in zip(detail[1], (0.41, 0.20, -0.27))),
                                    lag_ratio=0.53)
        self.play(flex_on_body, flex_in_detail, run_time=1.40)
        self.finish()


def walk_figure(pose):
    return infant(pose).scale(0.87, about_point=p(-1.50, 0.70)).shift(p(-0.74, 0.18))


def walk_scale():
    plot = Plot(box=(-5.68, 5.68, -2.75, -2.47), xr=(6, 20), yr=(0, 1),
                xticks=[6, 20], color=INK, size=28)
    name = text_at("Age in months", 0, -3.44, 28)
    return plot, VGroup(plot.axes[0], plot.ticks, plot.tick_labels, name)


def walk_marks(plot):
    x0, x1 = [plot.pt(x, 1)[0] for x in (EARLY_WALK, LATE_WALK)]
    y = -1.93
    band = RoundedRectangle(width=x1 - x0, height=0.31, corner_radius=0.13,
                            stroke_width=0, fill_color=BLUE, fill_opacity=1).move_to(p((x0 + x1) / 2, y))
    edges = VGroup(*(Line(p(x, y + 0.13), p(x, RAIL_Y + 0.09), color=BLUE, stroke_width=3)
                     for x in (x0, x1)))
    tails = VGroup(Line(p(-5.68, y), p(x0 - 0.15, y), color=GREY, stroke_width=6),
                   Line(p(x1 + 0.15, y), p(5.68, y), color=GREY, stroke_width=6))
    a = M(f"{EARLY_WALK:g}", 29, BLUE).move_to(p(x0, -3.13))
    b = M(f"{LATE_WALK:g}", 29, BLUE).move_to(p(x1, -3.13))
    return band, edges, tails, a, b


def walking_dots(plot):
    return VGroup(*(Dot(p(plot.pt(x, 1)[0], -1.93), radius=0.22, color=BLUE,
                        stroke_color=STAGE, stroke_width=3)
                    for x in (EARLY_WALK, LATE_WALK)))


def omission_marks():
    return VGroup(text_at("1%", -4.80, -1.48, 28), text_at("1%", 4.76, -1.48, 28))


def walking_equation():
    terms = [M(term, 36, TEXT) for term in (f"{LATE_WALK:g}", "−", f"{EARLY_WALK:g}", "=")]
    value = M(f"{WALK_WIDTH:g}", 36, BLUE)
    unit = T("months", 28, TEXT)
    return VGroup(*terms, value, unit).arrange(RIGHT, buff=0.14).move_to(p(3.40, 0.19))


def endpoint_readout(value, x):
    card = boxed_label(f"{value:g}", BLUE, size=42, box=(1.75, 0.86),
                       min_size=42, stroke=3, pad=0.14)
    card.box.set_fill("#315E70", 1)
    card.label.set_color(TEXT)
    return card.move_to(p(x, 0.17))


class S09WalkingWindow(SpokenScene):
    def construct(self):
        old_rail = rail(False)
        marker = cursor(4.30)
        figure = infant("stand", "fingers")
        finger_set = figure[4][1][0]
        for finger, angle in zip(finger_set, (0.29, 0.20, -0.24)):
            finger.rotate(angle, about_point=finger.get_left())
        arrow = outward_arrow()
        old = text_at("Proximodistal\ndevelopment", 3.96, 1.15, 33, TEAL)
        plot, axis = walk_scale()
        band, edges, tails, a, b = walk_marks(plot)
        heading = text_at("Walking alone", 3.38, 1.45, 40, BLUE)
        measure = walking_equation()
        schematic = tag()

        detail = flexed_detail()
        self.add(stage(), old_rail, marker, schematic, figure, arrow, detail, old)
        self.at("healthy babies can", lead=0)
        self.play(FadeOut(arrow), FadeOut(old), FadeOut(detail), Transform(figure, walk_figure("stand")),
                  run_time=1.05)
        self.at("start walking at")
        self.play(Transform(figure, walk_figure("step")), run_time=1.04)
        self.at("different ages", lead=0)
        self.play(FadeOut(old_rail), FadeOut(marker), FadeOut(schematic), run_time=0.38)
        self.play(FadeIn(axis), run_time=1.02)
        self.at("study's window for")
        self.play(FadeIn(heading), GrowFromEdge(band, LEFT), Create(edges), run_time=2.08)
        self.at("at each end", lead=0.55)
        percents = omission_marks()
        self.play(Create(tails[0]), Create(tails[1]), FadeIn(percents), run_time=1.45)
        dots = walking_dots(plot)
        early_readout = endpoint_readout(EARLY_WALK, 2.39)
        late_readout = endpoint_readout(LATE_WALK, 4.47)
        self.at("8 .2", lead=0.03)
        self.add(early_readout)
        self.play(FadeIn(a), GrowFromCenter(dots[0]), run_time=0.71)
        self.at("17 .6", lead=0.03)
        self.add(late_readout)
        self.play(FadeIn(b), GrowFromCenter(dots[1]), run_time=0.71)
        self.at("subtract the earlier")
        self.remove(early_readout, late_readout)
        self.play(FadeOut(b, shift=UP * 0.10), FadeOut(a, shift=UP * 0.10), FadeOut(percents), run_time=0.40)
        self.play(LaggedStart(*(FadeIn(term, shift=UP * 0.31) for term in measure[:4]), lag_ratio=0.33),
                  band.animate.stretch(1.45, 1), run_time=1.42)
        self.at("9 .4")
        self.play(FadeIn(measure[4]), FadeIn(measure[5]), run_time=0.82)
        self.finish()


def toy(view="front"):
    face = RoundedRectangle(corner_radius=0.15, width=0.93, height=0.76, stroke_width=3,
                            stroke_color=GOLD, fill_color="#946B28", fill_opacity=1)
    if view == "front":
        side = Polygon(p(0.43, -0.38), p(0.63, -0.24), p(0.63, 0.47), p(0.43, 0.35),
                       color=GOLD, stroke_width=2, fill_color="#5D451D", fill_opacity=1)
        pattern = Circle(radius=0.17, stroke_color=GOLD, stroke_width=3,
                         fill_color=STAGE, fill_opacity=1).move_to(p(-0.07, 0))
        return VGroup(side, face, pattern).move_to(p(1.18, -0.48))
    face.stretch(0.83, 0)
    side = Polygon(p(0.35, -0.36), p(0.69, -0.08), p(0.62, 0.60), p(0.35, 0.35),
                   color=GOLD, stroke_width=2, fill_color="#5D451D", fill_opacity=1)
    pattern = Triangle(color=GOLD, stroke_width=3, fill_color=STAGE, fill_opacity=1).scale(0.16)
    pattern.shift(LEFT * 0.07)
    return VGroup(side, face, pattern).rotate(0.16).move_to(p(1.20, -0.37))


def ready_toy():
    return toy().move_to(p(1.90, -1.57))


def predict_question():
    return question_card(QUESTION, y=2.58, size=42, color=TEXT, left=0.25, max_w=5.65)


def play_closeup(mobject):
    return mobject.scale(1.06, about_point=p(-0.55, -1.36))


def seated_for_play():
    figure = infant("sit", "free")
    figure[2].rotate(-0.26, about_point=p(-1.61, 0.65))
    return play_closeup(figure)


def predict_world():
    return VGroup(stage(), rail(False), cursor(4.01), tag(),
                  seated_for_play(), play_closeup(ready_toy()))


class S10Predict(SpokenScene):
    def construct(self):
        plot, axis = walk_scale()
        band, edges, tails, _, _ = walk_marks(plot)
        band.stretch(1.45, 1)
        heading = text_at("Walking alone", 3.38, 1.45, 40, BLUE)
        chart = VGroup(axis, band, edges, tails, walking_dots(plot), walking_equation(), heading)
        figure = walk_figure("step")
        marker = cursor(4.50)
        waiting = ready_toy()

        self.add(stage(), chart, figure)
        self.at("part of that variation", lead=0)
        self.play(FadeOut(chart), Transform(figure, infant("stand")), run_time=1.19)
        self.play(FadeIn(rail(False)), FadeIn(tag()), FadeIn(marker), run_time=0.55)
        self.at("growing bodies and")
        self.play(Transform(figure[0], child_legs("step")), run_time=1.60)
        self.at("a new posture")
        self.play(Transform(figure, infant("sit", "support")),
                  marker.animate.move_to(cursor(4.01)), run_time=1.64)
        self.at("what a baby can")
        self.play(FadeIn(waiting), run_time=0.85)
        self.at("once a baby can sit")
        self.play(Transform(figure[3], child_arms("lift")), Transform(figure[4], hands("lift")),
                  run_time=0.63)
        self.at("with both hands", lead=0.56)
        self.play(FadeIn(predict_question(), run_time=0.30),
                  Transform(figure[3], child_arms("free"), run_time=1.38),
                  Transform(figure[4], hands("free"), run_time=1.38))
        self.at("with a toy", lead=-0.16)
        self.play(Transform(figure, seated_for_play()), Transform(waiting, play_closeup(ready_toy())),
                  run_time=1.33, rate_func=rate_functions.ease_in_quad)
        self.finish()


class S11PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(predict_world(), predict_question())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S12Play(SpokenScene):
    def construct(self):
        field, age_rail, marker, schematic, figure, plaything = predict_world()
        head = figure[2]
        self.add(field, age_rail, marker, schematic, figure, plaything)
        self.at("with two hands", lead=0)
        self.play(Transform(figure[3], play_closeup(child_arms("hold"))),
                  Transform(figure[4], play_closeup(hands("hold"))),
                  Transform(plaything, play_closeup(toy())), run_time=2.25)
        self.at("turn it")
        self.play(Transform(plaything, play_closeup(toy("turned"))),
                  Transform(figure[3], play_closeup(child_arms("turn"))),
                  Transform(figure[4], play_closeup(hands("turn"))), run_time=0.76)
        self.at("inspect it", lead=-0.06)
        self.play(Rotate(head, -0.06, about_point=p(-1.48, 0.77)), run_time=0.78)
        self.at("sitting opens new ways")
        inspecting = infant("sit", "inspect")
        inspecting[2].rotate(-0.32, about_point=p(-1.61, 0.65))
        self.play(Transform(figure, inspecting),
                  Transform(plaything, toy("turned").shift(UP * 0.18)), run_time=1.97)
        self.at("the toy is the same")
        self.play(Transform(plaything, toy().shift(UP * 0.20)),
                  Transform(figure[3], child_arms("turn")), Transform(figure[4], hands("turn")),
                  run_time=1.64)
        self.at("what the baby can learn")
        near_face = toy("turned").move_to(p(0.39, 0.39)).rotate(0.23)
        self.play(Transform(plaything, near_face), Transform(figure[3], child_arms("lift toy")),
                  Transform(figure[4], hands("lift toy")),
                  Rotate(head, -0.13, about_point=p(-1.48, 0.77)), run_time=0.78)
        self.at("changes as the baby")
        self.play(Rotate(plaything, -0.21), marker.animate.move_to(cursor(4.35)), run_time=1.22)
        self.finish()


class S13End(EndCard):
    LINE = "To understand an experience’s effects, ask what was developing then."
