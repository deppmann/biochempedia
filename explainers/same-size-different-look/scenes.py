"""A tabletop demonstration of sensation, perception, and how to check size."""

import os

from bp_parts import *


# Shared palette: blue paper, amber context, gold light, teal eye/signal,
# purple perception, and green for measurements made on the table.
PAPER = "#FAF6ED"
TABLE = "#504944"
TABLE_RIM = "#655B53"
INK = "#22242C"
BLUE_EDGE = "#23758F"
AMBER = "#E6A23F"
AMBER_EDGE = "#995614"
PURPLE = "#A888E0"
PURPLE_DARK = "#2D2441"
BUBBLE_QUESTION = "#C5AAEE"
EYE_DARK = "#102B30"
GREEN_EDGE = "#346649"
GREEN_PAPER = "#C6E3B1"
PAPER_CENTER = np.array([0.0, -0.92, 0.0])
BAR_X = -0.52
BAR_Y = (0.53, -1.61)
BAR_WIDTH = 4.68
BAR_HEIGHT = 0.66
EYE_AT = np.array([-2.86, 2.61, 0.0])
BRAIN_AT = np.array([2.83, 2.61, 0.0])
QUESTION = "Same drawing, same look?"
VIEWER_HEADING_Y = 3.26
REPORT_Y = 2.37


def tabletop():
    rim = RoundedRectangle(width=13.36, height=7.40, corner_radius=0.29,
                           stroke_width=0, fill_color=TABLE_RIM, fill_opacity=1)
    surface = RoundedRectangle(width=13.32, height=7.28, corner_radius=0.27,
                               stroke_width=0, fill_color=TABLE, fill_opacity=1)
    surface.shift(UP * 0.04)
    return VGroup(rim, surface)


def paper_sheet(width, height, center):
    shadow = RoundedRectangle(width=width, height=height, corner_radius=0.09,
                              stroke_width=0, fill_color=INK, fill_opacity=0.35)
    shadow.move_to(center + RIGHT * 0.07 + DOWN * 0.095)
    face = RoundedRectangle(width=width, height=height, corner_radius=0.085,
                             stroke_width=0, fill_color=PAPER, fill_opacity=1)
    face.move_to(center)
    return VGroup(shadow, face)


def blue_bar(y):
    return Rectangle(width=BAR_WIDTH, height=BAR_HEIGHT, stroke_color=BLUE_EDGE,
                     stroke_width=2.5, fill_color=BLUE, fill_opacity=1).move_to([BAR_X, y, 0])


def drawing(amber_opacity=1, moved=False):
    """The same sheet, two cutouts, and nearby shapes whenever the drawing returns."""
    sheet = paper_sheet(9.55, 5.23, PAPER_CENTER)
    bars = VGroup(*(blue_bar(y) for y in BAR_Y))
    clues = VGroup(
        RoundedRectangle(width=0.54, height=0.76, corner_radius=0.1).rotate(-30 * DEGREES)
        .move_to([2.64, 0.77, 0]),
        RoundedRectangle(width=0.99, height=1.15, corner_radius=0.13).rotate(24 * DEGREES)
        .move_to([2.85 + (0.98 if moved else 0), -1.44, 0]),
    )
    clues.set_fill(AMBER, opacity=amber_opacity).set_stroke(AMBER_EDGE, width=2.5, opacity=amber_opacity)
    return sheet, bars, clues


def length_brackets(bar):
    """Matching brackets trace the horizontal extent of a cutout."""
    x0, x1 = bar.get_left()[0], bar.get_right()[0]
    y = bar.get_top()[1] + 0.31
    return VMobject(stroke_color=BLUE_EDGE, stroke_width=11).set_points_as_corners([
        [x0, y - 0.19, 0], [x0, y, 0], [x1, y, 0], [x1, y - 0.19, 0],
    ])


def paper_caption(text, y=-3.05):
    return caption(text, size=39, color=INK, y=y).set_x(-0.45)


def paper_label(text, y, fill, x=0, color=INK, size=37):
    label = boxed_label(text, size=size, color=color, pad=0.23, stroke=2.2, fill_opacity=1)
    label.box.set_fill(fill).set_stroke(color, opacity=0.84)
    return label.move_to([x, y, 0])


def head_caption(text):
    return caption(text, size=38, color=TEXT, y=VIEWER_HEADING_Y).set_x(0)


def schematic():
    return scope_tag(size=28, color=INK).move_to([3.65, -3.09, 0])


def seeing():
    """The same schematic eye and brain, set above the paper."""
    eye_outline = VMobject(stroke_color=TEAL, stroke_width=5.5,
                           fill_color=EYE_DARK, fill_opacity=1)
    eye_outline.set_points([
        [-0.92, 0, 0], [-0.42, 0.65, 0], [0.42, 0.65, 0], [0.92, 0, 0],
        [0.92, 0, 0], [0.42, -0.65, 0], [-0.42, -0.65, 0], [-0.92, 0, 0],
    ])
    iris = Circle(radius=0.29, stroke_color=TEAL, stroke_width=3,
                  fill_color=TEAL, fill_opacity=0.83)
    pupil = Dot(point=LEFT * 0.035, radius=0.105, color=BG)
    eye = VGroup(eye_outline, iris, pupil).move_to(EYE_AT)

    # A single scalloped outline leaves room inside for the suggested impression.
    outline = VMobject(stroke_color=PURPLE, stroke_width=5.5,
                       fill_color=PURPLE_DARK, fill_opacity=1)
    outline.start_new_path([-1.29, -0.07, 0])
    for h1, h2, end in (
        ((-1.42, 0.30), (-1.08, 0.63), (-0.74, 0.56)),
        ((-0.62, 0.83), (-0.18, 0.85), (0.06, 0.65)),
        ((0.30, 0.83), (0.76, 0.78), (0.87, 0.51)),
        ((1.22, 0.50), (1.42, 0.23), (1.30, -0.05)),
        ((1.45, -0.40), (1.14, -0.60), (0.80, -0.55)),
        ((0.70, -0.77), (0.27, -0.80), (0.04, -0.62)),
        ((-0.14, -0.76), (-0.62, -0.75), (-0.78, -0.55)),
        ((-1.12, -0.61), (-1.40, -0.42), (-1.29, -0.07)),
    ):
        outline.add_cubic_bezier_curve_to([*h1, 0], [*h2, 0], [*end, 0])
    outline.shift(BRAIN_AT)
    fold = CubicBezier(
        BRAIN_AT + [0.06, 0.64, 0], BRAIN_AT + [0.32, 0.53, 0],
        BRAIN_AT + [-0.18, 0.47, 0], BRAIN_AT + [0.02, 0.40, 0],
        stroke_color=PURPLE, stroke_width=3.2,
    )
    return eye, VGroup(outline, fold)


def impression(center, widths=(1.57, 0.78), gap=0.19):
    """A possible report, separate from the two physical paper bars."""
    return VGroup(*(
        RoundedRectangle(width=width, height=0.23, corner_radius=0.06,
                         stroke_width=0, fill_color=BLUE, fill_opacity=1)
        .move_to(np.array(center) + UP * offset)
        for width, offset in zip(widths, (gap, -gap))
    ))


def light_path(start):
    """Gold travels from the indicated sheet feature and stops at the eye."""
    start = np.array(start)
    end = EYE_AT + DOWN * 0.39
    return CubicBezier(start, start + UP * 0.63, end + DOWN * 0.69, end)


def signal_path():
    """The teal signal begins at the eye and stops at the brain."""
    start = EYE_AT + RIGHT * 0.92
    end = BRAIN_AT + LEFT * 1.29
    return CubicBezier(start, start + RIGHT * 0.96, end + LEFT * 0.91, end)


def send_pulse(path, color, run_time):
    """Draw a short travelling packet with a bright front and a fading tail."""
    halo = VMobject(stroke_color=color, stroke_width=24, stroke_opacity=0.39)
    trail = VMobject(stroke_color=color, stroke_width=11)
    front = Dot(radius=0.165, color=color)
    packet = VGroup(halo, trail, front).set_z_index(2)

    def travel(group, alpha):
        lead = min(alpha * 1.60, 1)
        tail = min(max(alpha * 1.60 - 0.60, 0), 1)
        halo.pointwise_become_partial(path, tail, lead)
        trail.pointwise_become_partial(path, min(tail + 0.06, lead), lead)
        front.move_to(path.point_from_proportion(lead))
        fade = min(alpha * 8, (1 - alpha) * 7, 1)
        halo.set_stroke(opacity=0.39 * fade)
        trail.set_stroke(opacity=fade)
        front.set_opacity(fade)

    travel(packet, 0)
    return UpdateFromAlphaFunc(packet, travel, rate_func=linear, run_time=run_time, remover=True)


def receive_light(eye, run_time):
    """Light briefly fills the eye as the gold packet reaches it."""
    dark, light = ManimColor(EYE_DARK), ManimColor(GOLD)

    def illuminate(outline, alpha):
        strength = np.interp(alpha, [0.0, 0.47, 0.64, 0.81, 1.0], [0, 0, 0.93, 0.93, 0])
        outline.set_fill(interpolate_color(dark, light, strength))

    return UpdateFromAlphaFunc(eye[0], illuminate, rate_func=linear, run_time=run_time)


def ruler_for(bar, number_zero):
    """An unnumbered metric scale apart from its zero datum, aligned to the bar."""
    zero = bar.get_left()[0]
    top = bar.get_bottom()[1] - 0.10
    unit = bar.width / 8
    left = zero - 0.31
    right = zero + bar.width + 0.35
    body = RoundedRectangle(width=right - left, height=0.77, corner_radius=0.075,
                            stroke_color=GREEN_EDGE, stroke_width=2.5,
                            fill_color=GREEN_PAPER, fill_opacity=1)
    body.move_to([(left + right) / 2, top - 0.385, 0])
    ticks = VGroup()
    for i in range(17):
        x = zero + i * unit / 2
        length = 0.29 if i == 0 else 0.18 if i % 2 == 0 else 0.09
        ticks.add(Line([x, top - 0.035, 0], [x, top - length, 0],
                       color=GREEN_EDGE, stroke_width=3 if i == 0 else 2))
    scale = VGroup(body, ticks)
    if number_zero:
        scale.add(T("0", 28, INK, weight=BOLD).move_to([zero, top - 0.524, 0]))
    return scale


def yarn_for(bar):
    y = bar.get_bottom()[1] - 0.20
    return Line([bar.get_left()[0], y, 0], [bar.get_right()[0], y, 0],
                color=GREEN_EDGE, stroke_width=17, cap_style=CapStyleType.ROUND)


def viewers(asking=False):
    silhouettes, bubbles, marks = VGroup(), VGroup(), VGroup()
    for side in (-1, 1):
        x = side * 4.50
        head = Circle(radius=0.29, color=PURPLE, fill_opacity=1, stroke_width=0)
        head.move_to([x - side * 0.057, 2.67, 0])
        shoulders = Ellipse(width=1.22, height=0.57, color=PURPLE, fill_opacity=0.76, stroke_width=0)
        shoulders.move_to([x, 2.09, 0])
        silhouettes.add(VGroup(shoulders, head))

        bubble = RoundedRectangle(width=2.50, height=1.04, corner_radius=0.34,
                                  stroke_color=PURPLE, stroke_width=3.5,
                                  fill_color=BUBBLE_QUESTION if asking else PURPLE_DARK, fill_opacity=1)
        bubble.move_to([side * 2.38, REPORT_Y, 0])
        links = VGroup(
            Dot([side * 3.78, 2.50, 0], radius=0.055, color=PURPLE),
            Dot([side * 3.94, 2.33, 0], radius=0.031, color=PURPLE),
        )
        bubbles.add(VGroup(bubble, links))
        marks.add(T("?", size=69, color=INK, weight=BOLD).move_to(bubble))
    return silhouettes, bubbles, marks


def predict_question():
    return question_card(QUESTION, y=VIEWER_HEADING_Y, color=TEXT, size=40).question.set_x(0)


def equal_report():
    card = RoundedRectangle(width=1.70, height=1.04, corner_radius=0.22,
                            stroke_color=PURPLE, stroke_width=3,
                            fill_color=PURPLE_DARK, fill_opacity=1).move_to([0, REPORT_Y, 0])
    return card, impression(card.get_center(), widths=(1.08, 1.08))


def enlarged_drawing():
    sheet, bars, _ = drawing()
    VGroup(sheet, bars).scale(1.055, about_point=PAPER_CENTER).shift(UP * 0.16)
    return sheet, bars


def aligned_cutouts():
    sheet, bars = enlarged_drawing()
    bars[0].move_to(bars[1])
    return sheet, bars


class S01Title(TitleCard):
    LESSON = "Same Size, Different Look"
    TITLE = "Why Equal Shapes Look Different"

    def construct(self):
        sheet, bars, clues = drawing()
        self.add(tabletop(), sheet, bars, clues)
        title = fit_text(self.TITLE, max_w=8.9, size=54, min_size=38, color=INK, font=TITLE_FONT)
        title.move_to([0, -0.54, 0])
        self.play(FadeIn(title, shift=UP * 0.10), run_time=0.40)
        self.wait(1.36)
        self.play(FadeOut(title), run_time=0.24)


class S00Hook(SpokenScene):
    def construct(self):
        sheet, bars, clues = drawing(amber_opacity=0.19)
        clues[1].shift(RIGHT * 0.38)
        self.add(tabletop(), sheet, bars, clues)
        self.at("Can two equal shapes")
        question = head_caption("Can equal shapes look different?").set_y(2.62)
        self.play(FadeIn(question), run_time=0.68)
        self.at("Here are two blue", lead=0.33)
        guides = VGroup(*(length_brackets(bar) for bar in bars))
        self.play(FadeOut(question, run_time=0.65),
                  *(Create(guide, run_time=2.18) for guide in guides))
        self.at("Watch what happens", lead=0.48)
        self.play(FadeOut(guides), run_time=0.37)
        self.play(clues[0].animate.set_fill(opacity=1).set_stroke(opacity=1), run_time=0.78)
        self.play(clues[1].animate.set_fill(opacity=1).set_stroke(opacity=1).shift(LEFT * 0.38),
                  run_time=2.31, rate_func=linear)
        self.at("The answer starts")
        self.finish()


class S02TwoSteps(SpokenScene):
    def construct(self):
        sheet, bars, clues = drawing()
        eye, brain = seeing()
        tag = schematic()
        sensation = paper_label("sensation", y=-0.54, color="#184D4E", fill="#AFDEDC")
        perception = paper_label("perception", y=-0.54, fill=BUBBLE_QUESTION)
        sensed_shapes = impression(BRAIN_AT, widths=(1.63, 1.63), gap=0.13)
        self.add(tabletop(), sheet, bars, clues)

        self.at("Your eyes first")
        self.play(FadeIn(eye), clues.animate.set_fill(opacity=0.24).set_stroke(opacity=0.24), run_time=0.68)
        self.at("detect light", lead=0.45)
        self.play(send_pulse(light_path([-1.20, 0.91, 0]), GOLD, 2.48), receive_light(eye, 2.48))
        self.play(FadeIn(tag), run_time=0.40)
        self.at("That's sensation", lead=0.05)
        self.play(FadeIn(sensation), run_time=0.55)

        self.at("Your eyes then send", lead=0.24)
        self.play(FadeOut(sensation), FadeIn(brain), run_time=0.64)
        self.at("send signals", lead=0.16)
        self.play(send_pulse(signal_path(), TEAL, 2.47))
        self.at("Your brain uses the signals")
        self.play(Succession(*(GrowFromCenter(bar) for bar in sensed_shapes)), run_time=2.14)
        self.at("distances and sizes", lead=0.35)
        self.play(
            sensed_shapes[0].animate.shift(UP * 0.135),
            sensed_shapes[1].animate.shift(DOWN * 0.135),
            run_time=1.30,
        )
        self.at("That's perception", lead=0.05)
        self.play(FadeIn(perception), run_time=0.52)
        self.finish()


class S03ContextAndIllusion(SpokenScene):
    def construct(self):
        sheet, bars, clues = drawing(amber_opacity=0.24)
        eye, brain = seeing()
        tag = schematic()
        perception = paper_label("perception", y=-0.54, fill=BUBBLE_QUESTION)
        previous_pair = impression(BRAIN_AT, widths=(1.63, 1.63), gap=0.265)
        context = paper_label("visual context", y=-0.31, x=2.73, color="#673B18", fill="#F3CA85", size=34)
        illusion = paper_label("visual illusion", y=-0.53, fill=BUBBLE_QUESTION)
        unequal = impression(BRAIN_AT)
        ruler = ruler_for(bars[0], number_zero=False).shift(LEFT * 0.62)
        self.add(tabletop(), sheet, bars, clues, eye, brain, tag, perception, previous_pair)

        self.at("Your brain also uses")
        self.play(FadeOut(perception), FadeOut(previous_pair),
                  clues[0].animate.set_fill(opacity=1).set_stroke(opacity=1), run_time=1.20)
        self.at("the lines and shapes", lead=0.10)
        self.play(
            clues[1].animate.set_fill(opacity=1).set_stroke(opacity=1),
            send_pulse(light_path([2.10, 0.83, 0]), GOLD, 2.62),
            run_time=2.62,
        )
        self.at("Those nearby clues", lead=0.64)
        self.play(send_pulse(signal_path(), TEAL, 1.85))
        self.at("visual context", lead=0.30)
        self.play(FadeIn(context), run_time=0.54)

        self.at("When a shape looks", lead=0.26)
        self.play(
            eye.animate.set_opacity(0.32), FadeOut(context),
            LaggedStart(*(GrowFromCenter(bar) for bar in unequal), lag_ratio=0.32),
            run_time=1.62,
        )
        self.at("than a ruler", lead=0.16)
        self.play(FadeIn(ruler), run_time=0.29)
        self.play(ruler.animate.shift(RIGHT * 0.62), run_time=0.50)
        self.at("or direct comparison", lead=0.12)
        self.play(ruler.animate.shift(DOWN * (BAR_Y[0] - BAR_Y[1])), run_time=1.25)
        self.play(FadeOut(ruler), run_time=0.39)
        self.at("that's a visual illusion", lead=0.06)
        self.play(FadeIn(illusion), run_time=0.60)
        self.finish()


class S04GuidingIdea(SpokenScene):
    def construct(self):
        sheet, bars, clues = drawing()
        eye, brain = seeing()
        eye.set_opacity(0.32)
        tag = schematic()
        unequal = impression(BRAIN_AT)
        illusion = paper_label("visual illusion", y=-0.53, fill=BUBBLE_QUESTION)
        guides = VGroup(*(length_brackets(bar) for bar in bars))
        self.add(tabletop(), sheet, bars, clues, eye, brain, tag, unequal, illusion)

        self.at("The blue bars")
        self.play(FadeOut(illusion), FadeOut(unequal), run_time=0.37)
        self.play(*(Create(guide) for guide in guides), run_time=1.36)
        self.at("stay the same size", lead=-0.40)
        self.play(FadeOut(guides), run_time=0.51)

        self.at("Light from the bars", lead=0.24)
        clue_outline = clues.copy().scale(1.07).set_fill(opacity=0).set_stroke(AMBER_EDGE, width=4)
        for border, clue in zip(clue_outline, clues):
            border.scale(1.16).move_to(clue)
        self.play(eye.animate.set_opacity(1),
                  send_pulse(light_path([-1.20, 0.91, 0]), GOLD, 1.38), run_time=1.38)
        self.at("the shapes around them", lead=0.38)
        self.play(
            Succession(FadeIn(clue_outline, run_time=0.36), FadeOut(clue_outline, run_time=1.28)),
            send_pulse(light_path([2.66, 1.17, 0]), GOLD, 2.04), run_time=2.04,
        )
        self.at("Eyes take in light", lead=0.13)
        self.play(send_pulse(light_path([-1.20, 0.91, 0]), GOLD, 1.30), receive_light(eye, 1.30))
        self.at("and your brain uses", lead=0.19)
        self.play(send_pulse(signal_path(), TEAL, 1.24))
        self.at("lines to judge size", lead=0.65)
        self.play(eye.animate.set_opacity(0.32),
                  LaggedStart(*(GrowFromCenter(bar) for bar in unequal), lag_ratio=0.35),
                  run_time=1.38)
        self.finish()


class S05WhyExplanations(SpokenScene):
    def construct(self):
        sheet, bars, clues = drawing()
        eye, brain = seeing()
        eye.set_opacity(0.32)
        unequal = impression(BRAIN_AT)
        tag = schematic()
        road = VGroup(
            Line([-3.72, -2.43, 0], [-0.99, 1.30, 0], color=AMBER_EDGE, stroke_width=12),
            Line([3.72, -2.43, 0], [0.99, 1.30, 0], color=AMBER_EDGE, stroke_width=12),
        )
        edge_shapes = VGroup(
            VMobject(stroke_width=12, stroke_color=AMBER_EDGE).set_points_as_corners(
                [[-3.73, 1.35, 0], [-3.73, -1.34, 0], [-1.84, -1.34, 0]]
            ),
            VMobject(stroke_width=12, stroke_color=AMBER_EDGE).set_points_as_corners(
                [[2.69, 1.35, 0], [2.69, -1.34, 0], [0.80, -1.34, 0]]
            ),
        )
        depth = ValueTracker(0.09)

        def road_span():
            left, right = (line.point_from_proportion(depth.get_value()) for line in road)
            return Line(left, right, stroke_width=22, stroke_color=AMBER_EDGE)

        distance = paper_label("possible distance clue", y=-2.94, x=-0.55, fill="#F3CA85", size=35)
        edges = paper_label("possible edge effects", y=-2.94, x=-0.55, fill="#F3CA85", size=35)
        uncertain = paper_caption("still being tested")
        self.add(tabletop(), sheet, bars, clues, eye, brain, unequal, tag)

        self.at("Scientists are still testing")
        self.play(FadeOut(eye), FadeOut(brain), FadeOut(unequal), run_time=0.55)
        self.at("why context shifts", lead=0.30)
        self.play(FadeOut(bars, run_time=0.65), FadeOut(clues, run_time=0.65),
                  *(Create(line, run_time=2.85) for line in road))
        self.at("One idea", lead=0.14)
        self.play(FadeIn(distance), run_time=0.58)
        self.at("narrowing lines suggest distance", lead=0.12)
        span = road_span()
        self.play(Create(span), run_time=1.03)
        span.add_updater(lambda line: line.become(road_span()))
        self.at("because roads look narrower", lead=0.18)
        self.play(depth.animate.set_value(0.93), rate_func=linear, run_time=2.70)
        span.clear_updaters()
        self.play(FadeOut(span), run_time=0.39)

        self.at("Another looks", lead=0.41)
        self.play(FadeOut(distance), run_time=0.33)
        self.play(*(Transform(line, edge) for line, edge in zip(road, edge_shapes)), run_time=0.85)
        self.play(FadeIn(bars[0]), run_time=0.29)
        self.at("edges and shapes interact", lead=0.20)
        self.play(FadeIn(edges), run_time=0.45)
        self.play(road[0].animate.shift(RIGHT * 0.65), road[1].animate.shift(LEFT * 0.64), run_time=1.75)
        self.at("No single explanation", lead=0.19)
        self.play(swap(edges, uncertain, run_time=0.75))
        self.at("settled for every illusion", lead=0.18)
        self.play(FadeOut(road), run_time=1.02)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        sheet, bars, clues = drawing()
        silhouettes, bubbles, marks = viewers()
        question = predict_question()
        uncertain = paper_caption("still being tested")
        tag = schematic()
        self.add(tabletop(), sheet, bars[0], uncertain, tag)

        self.at("Now imagine")
        self.play(FadeOut(uncertain), FadeOut(tag), run_time=0.39)
        self.play(FadeIn(bars[1]), FadeIn(clues), run_time=0.52)
        self.at("two people looking", lead=0.10)
        self.play(LaggedStart(*(FadeIn(viewer) for viewer in silhouettes), lag_ratio=0.42), run_time=2.09)
        self.at("The bars and the shapes", lead=0.20)
        self.play(Create(bubbles[0][0]), FadeIn(bubbles[0][1]), run_time=1.23)
        self.at("stay in place for both people", lead=0.22)
        self.play(Create(bubbles[1][0]), FadeIn(bubbles[1][1]), run_time=1.25)

        self.at("Will they both notice", lead=0.15)
        self.play(FadeIn(question), run_time=0.60)
        self.at("in how big the bars look", lead=0.0)
        self.play(*(bubble[0].animate.set_fill(BUBBLE_QUESTION) for bubble in bubbles),
                  *(FadeIn(mark) for mark in marks), run_time=2.40, rate_func=rate_functions.ease_in_quad)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        sheet, bars, clues = drawing()
        silhouettes, bubbles, marks = viewers(asking=True)
        self.add(tabletop(), sheet, bars, clues, silhouettes, bubbles, marks, predict_question())
        self.wait(5)


class S08Reveal(SpokenScene):
    def construct(self):
        sheet, bars, clues = drawing()
        silhouettes, bubbles, marks = viewers(asking=True)
        question = predict_question()
        possibilities = head_caption("possible impressions")
        tag = schematic()
        strong = impression(bubbles[0][0].get_center(), widths=(1.87, 0.75))
        weak = impression(bubbles[1][0].get_center(), widths=(1.51, 1.23))
        report, equal = equal_report()
        observed = head_caption("looked equal")
        self.add(tabletop(), sheet, bars, clues, silhouettes, bubbles, marks, question)

        self.at("The illusion can vary", lead=0)
        self.play(FadeOut(marks), *(bubble[0].animate.set_fill(PURPLE_DARK) for bubble in bubbles),
                  run_time=0.34, rate_func=linear)
        self.play(swap(question, possibilities, run_time=0.68))
        self.play(FadeIn(tag), run_time=0.48)

        self.at("Someone may see a strong", lead=0.20)
        self.play(LaggedStart(*(GrowFromCenter(bar) for bar in strong), lag_ratio=0.38), run_time=1.43)
        self.at("a weak one", lead=0.47)
        self.play(LaggedStart(*(GrowFromCenter(bar) for bar in weak), lag_ratio=0.40), run_time=0.66)
        self.at("or none at all", lead=0.03)
        self.play(FadeIn(report), run_time=0.46)
        self.play(LaggedStart(*(GrowFromCenter(bar) for bar in equal), lag_ratio=0.40), run_time=1.31)
        self.at("If your child sees", lead=0.02)
        self.play(FadeOut(strong), FadeOut(weak), run_time=0.48)

        self.at("record what they saw", lead=0.15)
        self.play(FadeOut(possibilities), Indicate(report, color=PURPLE, scale_factor=1), run_time=1.34)
        self.at("That tells you how", lead=0.20)
        self.play(FadeIn(observed), run_time=0.54)
        self.finish()


class S09CheckSize(SpokenScene):
    def construct(self):
        sheet, bars, clues = drawing()
        silhouettes, bubbles, _ = viewers()
        report, equal = equal_report()
        self.add(tabletop(), sheet, bars, clues, silhouettes, bubbles, report, equal)
        tag = schematic()
        observed = head_caption("looked equal")
        self.add(tag, observed)

        self.at("Guessing by eye")
        self.play(FadeOut(silhouettes), FadeOut(bubbles), FadeOut(report), FadeOut(equal),
                  FadeOut(tag), FadeOut(observed), run_time=0.76)
        large_sheet, large_bars = enlarged_drawing()
        self.play(FadeOut(clues), Transform(sheet, large_sheet), Transform(bars, large_bars), run_time=1.51)

        ruler = ruler_for(bars[0], number_zero=True).shift(LEFT * 0.85)
        # Both tools keep their scale when moved to the other bar.
        gap = bars[0].get_y() - bars[1].get_y()
        self.at("To check length", lead=0.18)
        self.play(FadeIn(ruler, shift=RIGHT * 0.74), run_time=0.78)
        self.at("line up a centimeter", lead=0.10)
        self.play(ruler.animate.shift(RIGHT * 0.85), run_time=1.38)
        self.at("one end", lead=-0.39)
        self.play(ruler.animate.shift(DOWN * gap), run_time=1.12)

        yarn = yarn_for(bars[0])
        self.at("Younger children can", lead=0.42)
        self.play(FadeOut(ruler), run_time=0.32)
        self.play(Create(yarn), run_time=1.62)
        self.at("then check it against", lead=0.14)
        self.play(yarn.animate.shift(DOWN * gap), run_time=1.42)
        self.play(FadeOut(yarn), run_time=0.43)

        self.at("Or stack cutouts", lead=0.18)
        lift = ArcBetweenPoints(bars[0].get_center(), bars[1].get_center(), angle=-PI / 2.7)
        self.bring_to_front(bars[0])
        self.play(MoveAlongPath(bars[0], lift), run_time=2.00)
        self.at("their edges line up", lead=0.31)
        self.play(Create(length_brackets(bars[1])), run_time=0.82)
        self.finish()


class S10FairTest(SpokenScene):
    def construct(self):
        sheet, bars = aligned_cutouts()
        original_paper, original_bars, clues = drawing()
        guide = length_brackets(bars[1])
        fair = paper_label("fair test", y=-2.99, fill="#C0DAA9")
        changed = paper_label("What changed?", y=-2.99, fill="#F3CA85")
        self.add(tabletop(), sheet, bars[1], bars[0], guide)

        self.at("Measuring tells you")
        self.play(FadeOut(guide), run_time=0.42)
        self.play(
            Transform(sheet, original_paper),
            Transform(bars[0], original_bars[0]), Transform(bars[1], original_bars[1]),
            run_time=2.46,
        )
        self.at("To test whether", lead=0.18)
        self.play(FadeIn(clues), run_time=1.54)
        self.at("leave the bars where", lead=0.18)
        fixed = VGroup(*(length_brackets(bar) for bar in bars))
        self.play(*(Create(guide) for guide in fixed), run_time=1.16)
        self.play(FadeOut(fixed), run_time=0.41)
        self.at("Move just one nearby shape", lead=0.86)
        self.play(clues[1].animate.shift(RIGHT * 0.98), run_time=2.53)

        self.at("Keeping everything else", lead=0.18)
        keep = VGroup(*(length_brackets(bar) for bar in bars))
        self.play(*(Create(guide) for guide in keep), run_time=1.24)
        self.at("makes it a fair test", lead=0.29)
        self.play(FadeOut(keep), FadeIn(fair), run_time=0.65)
        self.at("A change in how", lead=0.31)
        self.play(swap(fair, changed, run_time=0.93))
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        table = tabletop()
        sheet, bars, clues = drawing(moved=True)
        changed = paper_label("What changed?", y=-2.99, fill="#F3CA85")
        centers = [np.array([x, 0.25, 0]) for x in (-4.16, 0, 4.16)]
        puzzles = VGroup(*(paper_sheet(3.68, 4.72, center) for center in centers))
        labels = VGroup(*(
            fit_text(name, max_w=3.10, size=36, min_size=28, color=INK, weight=MEDIUM).move_to(center)
            for name, center in zip(("arrow fins", "neighbor circles", "road lines"), centers)
        ))
        _, generic_bars, _ = drawing()
        ruler = ruler_for(generic_bars[1], number_zero=True).set_y(-2.82)
        eye, brain = seeing()
        tag = schematic()
        self.add(table, sheet, bars, clues, changed)

        self.at("Now try")
        self.play(FadeOut(changed), FadeOut(bars), FadeOut(clues), run_time=0.46)
        self.play(
            FadeOut(sheet),
            LaggedStart(FadeIn(puzzles[1], shift=UP * 0.24),
                        FadeIn(puzzles[0], shift=LEFT * 0.43),
                        FadeIn(puzzles[2], shift=RIGHT * 0.43), lag_ratio=0.23),
            run_time=1.46,
        )
        self.at("arrow fins", lead=0.36)
        self.play(FadeIn(labels[0]), run_time=0.54)
        self.at("neighbor circles", lead=0.38)
        self.play(FadeIn(labels[1]), run_time=0.56)
        self.at("road lines", lead=0.32)
        self.play(FadeIn(labels[2]), run_time=0.55)

        self.at("Guess first then measure", lead=0.12)
        ruler.set_x(-3.30)
        self.play(FadeIn(ruler), run_time=0.40)
        self.at("then measure or stack", lead=0.13)
        self.play(ruler.animate.set_x(3.24), run_time=1.02)
        self.play(FadeOut(ruler), FadeOut(labels), run_time=0.30)
        self.play(FadeOut(puzzles), run_time=0.28)

        sheet, bars, clues = drawing()
        self.at("see what shifts", lead=0.22)
        self.play(FadeIn(sheet), FadeIn(bars), FadeIn(clues), run_time=0.65)
        self.at("when one surrounding clue", lead=0.21)
        self.play(clues[1].animate.shift(RIGHT * 0.98), run_time=1.58)

        self.at("Light enters your eyes", lead=0.64)
        self.play(FadeIn(eye), FadeIn(tag), run_time=0.58)
        self.play(send_pulse(light_path([2.66, 1.17, 0]), GOLD, 1.65), receive_light(eye, 1.65))
        self.at("nearby shapes guide", lead=0.18)
        self.play(FadeIn(brain), run_time=0.48)
        self.play(send_pulse(signal_path(), TEAL, 1.65))
        self.finish()


class S12End(EndCard):
    LINE = "Eyes detect light; your brain uses nearby clues to judge size."
