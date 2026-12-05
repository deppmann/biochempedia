"""Campus noticeboard explainer for When Attitudes Guide Action.

Color map: GOLD = attitudes and beliefs, TEAL = actions and tendencies,
BLUE = arguments and evidence, PURPLE = surface cues, CORAL = outside pressure.
"""

from bp_parts import *
from bp_style import EndCard, TitleCard

PURPLE = "#A888E0"
CORAL = "#FF8A82"
PAPER = "#1A2733"
BOARD = "#304952"
TRIM = "#71949C"
PAVING = "#293B48"
RUBBER = "#162129"
SKIN = "#E8B38D"
COAT = "#517283"
QUEST = "Credibility at both ends?"


def point(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, x, y, fill, edge=None, radius=0.18):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_width=2.3 if edge else 0,
        stroke_color=edge or fill, fill_color=fill, fill_opacity=1,
    ).move_to(point(x, y))


def stroke(points, color, width=5):
    line = VMobject(stroke_color=color, stroke_width=width)
    line.set_points_as_corners([point(x, y) for x, y in points])
    line.set_cap_style(CapStyleType.ROUND)
    line.joint_type = LineJointType.ROUND
    return line


def sheet(w, h, x, y, edge=TRIM, fill=PAPER):
    return plate(w, h, x, y, fill, edge)


def board(close=False, title=False):
    """The campus display, either seen from the path or in close-up."""
    if close:
        return VGroup(
            plate(12.5, 6.92, 0, 0.08, BOARD, TRIM),
            plate(11.96, 6.38, 0, 0.08, PAPER),
            Dot(point(-5.99, 3.27), radius=0.045, color=TRIM),
            Dot(point(5.99, -3.12), radius=0.045, color=TRIM),
        )
    center, width = (-0.53, 10.62) if title else (-3.05, 6.35)
    legs = VGroup(*[
        plate(0.24, 4.70, center + offset, -0.65, BOARD, radius=0.06)
        for offset in (-0.36 * width, 0.36 * width)
    ])
    frame = plate(width, 2.75, center, 1.68, TRIM)
    panel = plate(width - 0.17, 2.58, center, 1.68, PAPER)
    return VGroup(legs, frame, panel)


def campus(title=False):
    paving = Polygon(
        point(-6.69, -3.53), point(6.69, -3.53), point(6.69, -0.81),
        point(3.92, -0.48), point(-6.69, -1.72),
        stroke_width=0, fill_color=PAVING, fill_opacity=1,
    )
    lane = Polygon(
        point(4.12, -3.53), point(6.69, -3.53), point(6.69, -0.81),
        point(5.38, -0.64), stroke_width=0, fill_color="#455765", fill_opacity=1,
    )
    lane_marks = VGroup(
        Line(point(4.19, -3.42), point(5.42, -0.76), color=TRIM, stroke_width=3),
        Line(point(5.38, -3.13), point(5.69, -2.45), color=TEXT, stroke_width=4),
        Line(point(5.97, -1.87), point(6.22, -1.32), color=TEXT, stroke_width=3),
    )
    rack = VGroup()
    for x in (0.56, 1.16, 1.76):
        rail = VMobject(color=TRIM, stroke_width=7)
        rail.set_points_smoothly([point(x, -2.92), point(x, -1.89),
                                  point(x + 0.25, -1.63), point(x + 0.5, -1.9),
                                  point(x + 0.5, -2.92)])
        rack.add(rail)
    return VGroup(paving, lane, lane_marks, board(title=title), rack)


def wheel(center, radius):
    rim = Circle(radius, color=TEAL, stroke_width=6, fill_color=RUBBER, fill_opacity=1)
    spokes = VGroup(*[
        Line(ORIGIN, radius * 0.91 * rotate_vector(RIGHT, i * TAU / 8),
             color=TRIM, stroke_width=2)
        for i in range(8)
    ])
    return VGroup(rim, spokes, Dot(radius=radius * 0.11, color=TEAL)).move_to(center)


def bicycle():
    rear, front = point(-1.13, -0.63), point(1.13, -0.63)
    rims = VGroup(wheel(rear, 0.71), wheel(front, 0.71))
    frame = VGroup(
        stroke([(-1.13, -0.63), (-0.13, -0.63), (-0.53, 0.46),
                (-1.13, -0.63)], TEAL, 9),
        stroke([(-0.53, 0.46), (0.66, 0.53), (-0.13, -0.63)], TEAL, 9),
        stroke([(1.13, -0.63), (0.58, 0.77), (0.56, 0.97), (0.91, 0.97)], TEAL, 9),
        stroke([(-0.53, 0.46), (-0.62, 0.81)], TEAL, 7),
        stroke([(-0.89, 0.83), (-0.46, 0.83)], TEXT, 9),
        Circle(0.17, color=TEXT, stroke_width=3).move_to(point(-0.13, -0.63)),
        stroke([(-0.13, -0.63), (0.15, -0.81), (0.32, -0.81)], TEXT, 4),
    )
    return VGroup(rims, frame)


def parked_bike():
    return bicycle().flip(UP).scale(1.28).move_to(point(1.92, -1.29))


def roll(bike, dx, run_time):
    wheels, frame = bike
    travel = RIGHT * dx
    return AnimationGroup(
        frame.animate.shift(travel),
        *[
            UpdateFromAlphaFunc(
                rim,
                lambda mob, alpha, start=rim.copy(), radius=rim.width / 2:
                    mob.become(start.copy().rotate(-alpha * dx / radius).shift(alpha * travel)),
            )
            for rim in wheels
        ],
        lag_ratio=0, run_time=run_time, rate_func=smooth,
    )


def keys():
    ring = Circle(0.26, color=TEAL, stroke_width=6)
    shaft = Polygon(
        point(0.17, -0.12), point(0.37, -0.16), point(0.88, -0.68),
        point(0.72, -0.84), point(0.56, -0.67), point(0.61, -0.60),
        point(0.50, -0.48), point(0.45, -0.53),
        point(0.18, -0.25), stroke_width=0, fill_color=TEAL, fill_opacity=1,
    )
    fob = plate(0.37, 0.58, -0.17, -0.34, TEAL, radius=0.15).rotate(-0.31)
    return VGroup(shaft, fob, ring)


def face(x, y, scale=1, color=SKIN):
    head = Circle(0.57, stroke_width=0, fill_color=color, fill_opacity=1).move_to(point(x, y))
    eye = Dot(point(x + 0.19, y + 0.01), radius=0.044, color=PAPER)
    hair = AnnularSector(inner_radius=0.45, outer_radius=0.59, angle=2.4, start_angle=0.61,
                        color=RUBBER, fill_opacity=1, stroke_width=0, arc_center=point(x, y))
    smile = ArcBetweenPoints(point(x + 0.10, y - 0.21), point(x + 0.31, y - 0.19),
                             angle=0.62, color=PAPER, stroke_width=2.5)
    return VGroup(head, hair, eye, smile).scale(scale, about_point=point(x, y))


def student(x=-1.60, reach=(-0.55, -0.54), stride=0.0):
    head = face(x, 0.84)
    coat = Polygon(
        point(x - 0.31, 0.24), point(x + 0.38, 0.22), point(x + 0.60, -1.32),
        point(x - 0.40, -1.32), point(x - 0.61, -0.21),
        color=COAT, fill_opacity=1, stroke_width=0,
    )
    pack = plate(0.62, 1.18, x - 0.51, -0.50, "#3D5369", radius=0.19)
    legs = VGroup(
        stroke([(x - 0.19, -1.28), (x - 0.38 - stride * 0.4, -2.23),
                (x - 0.42 - stride, -3.08)], "#728B9F", 19),
        stroke([(x + 0.37, -1.26), (x + 0.41 + stride * 0.62, -2.18),
                (x + 0.52 + stride, -3.08)], "#98ABB8", 19),
        stroke([(x - 0.44 - stride, -3.10), (x - 0.10 - stride, -3.10)], RUBBER, 15),
        stroke([(x + 0.50 + stride, -3.10), (x + 0.86 + stride, -3.10)], RUBBER, 15),
    )
    hand_x, hand_y = reach
    arm = stroke([(x + 0.24, 0.02), ((x + hand_x) / 2 + 0.12, hand_y - 0.38),
                  (hand_x, hand_y)], "#6E9CAD", 19)
    hand = Dot(point(hand_x, hand_y), radius=0.14, color=SKIN)
    return VGroup(legs, pack, coat, head, arm, hand)


def thought(words="Cut emissions", x=2.55, y=1.83):
    return boxed_label(words, GOLD, size=38, min_size=28, box=(3.92, 1.09),
                       pad=0.31, fill_opacity=0.15).move_to(point(x, y))


def lateness():
    center = point(4.85, 0.50)
    clock = Circle(0.49, color=CORAL, stroke_width=5, fill_color=PAPER, fill_opacity=1).move_to(center)
    hands = stroke([(4.85, 0.78), (4.85, 0.50), (5.08, 0.44)], CORAL, 4)
    label = place_label(T("Running late", 29, CORAL), clock, dirs=(DOWN,), buff=0.24)
    return VGroup(clock, hands, label)


def bus():
    wheels = VGroup(wheel(point(-4.64, -0.77), 0.56), wheel(point(-1.76, -0.77), 0.56))
    body = plate(5.10, 2.65, -3.32, 0.58, "#3A747F", TEAL, radius=0.38)
    band = plate(4.73, 0.31, -3.32, 0.14, TEAL, radius=0.12)
    windows = VGroup(*[
        plate(0.84, 0.89, x, 1.13, "#243C50", radius=0.10)
        for x in (-5.14, -4.12, -3.10, -2.08)
    ])
    door = plate(0.49, 1.52, -1.16, 0.78, "#253F4A", TRIM, radius=0.08)
    lamps = VGroup(Dot(point(-5.67, -0.37), radius=0.10, color=CORAL), Dot(point(-1.0, -0.37), radius=0.10, color=TEXT))
    return VGroup(body, band, windows, door, lamps, wheels)


def traffic_icon():
    cars = VGroup()
    for x, y in [(-0.29, 0.13), (0.25, -0.04)]:
        cars.add(plate(0.56, 0.27, x, y, GOLD, radius=0.08))
        for dx in (-0.14, 0.14):
            cars.add(Dot(point(x + dx, y - 0.13), radius=0.057, color=PAPER))
    bubble = plate(1.41, 0.86, 0, 0.06, "#463A27", GOLD)
    return VGroup(bubble, cars)


def pass_and_hand():
    ticket = plate(0.58, 0.42, 0.39, 0.06, "#28707C", TEAL, radius=0.07)
    mark = stroke([(0.26, 0.07), (0.35, -0.01), (0.51, 0.15)], TEXT, 3)
    cuff = stroke([(-0.95, -0.31), (-0.66, -0.19), (-0.49, -0.10)], "#28707C", 15)
    palm = Polygon(
        point(-0.57, -0.18), point(-0.60, -0.03), point(-0.43, 0.12),
        point(-0.12, 0.17), point(-0.06, 0.13), point(-0.09, 0.07),
        point(-0.32, 0.02), point(-0.21, -0.06), point(-0.24, -0.13),
        point(-0.42, -0.10), point(-0.46, -0.18),
        stroke_width=0, fill_color=TEAL, fill_opacity=1,
    )
    hand = VGroup(cuff, palm)
    return VGroup(ticket, mark), hand


def route_board(tab_x=0.0, motivation=0.46, ability=0.46):
    ground = board(close=True)
    rail = plate(8.95, 0.23, 0, -0.75, "#466775", radius=0.11)
    tab = plate(1.13, 0.84, tab_x, -0.75, TEAL, radius=0.16)
    grip = stroke([(tab_x - 0.10, -0.87), (tab_x - 0.10, -0.64)], PAPER, 3)
    grip2 = grip.copy().shift(RIGHT * 0.2)
    knob = VGroup(tab, grip, grip2)
    scale = VGroup(
        T("Elaboration · thinking effort", 29).move_to(point(0, -1.57)),
        T("low", 28).move_to(point(-4.47, -1.57)),
        T("high", 28).move_to(point(4.47, -1.57)),
    )
    handles = VGroup()
    for x, name, height in [(-3.0, "Motivation", motivation), (3.0, "Ability", ability)]:
        body = plate(1.02, 0.14, x, -2.12, "#466775", radius=0.07)
        lever = plate(0.23, 0.69, x, -2.05 + height * 0.40, TEAL, radius=0.10)
        label = T(name, 29).move_to(point(x, -2.67))
        handles.add(VGroup(body, lever, label))
    tag = scope_tag("Schematic", size=28, color=TRIM).move_to(point(4.90, -2.89))
    return ground, rail, knob, handles, tag, scale


def print_message(x=0, y=1.18, height=2.09):
    page = sheet(4.1, height, x, y, TRIM, "#223640")
    scale = height / 2.09
    heading = T("Bike to class", 38, TEAL, weight=BOLD).move_to(point(x, y + 0.48 * scale))
    mark = bicycle().set_height(0.94 * scale).move_to(point(x, y - 0.37 * scale))
    return VGroup(page, heading, mark)


def speaker(x=-2.92, y=0.96):
    panel = plate(2.65, 2.48, x, y, "#322B48", PURPLE)
    bust = Polygon(
        point(x - 0.92, y - 0.91), point(x - 0.69, y - 0.37), point(x - 0.29, y - 0.23),
        point(x + 0.36, y - 0.26), point(x + 0.68, y - 0.47), point(x + 0.89, y - 0.91),
        color=PURPLE, fill_opacity=1, stroke_width=0,
    )
    return VGroup(panel, bust, face(x, y + 0.28, 1.03))


def music_note(x, y):
    stem = stroke([(x, y - 0.20), (x, y + 0.65), (x + 0.47, y + 0.49)], PURPLE, 8)
    bulb = Ellipse(width=0.43, height=0.29, color=PURPLE, fill_opacity=1, stroke_width=0)
    bulb.rotate(0.38).move_to(point(x - 0.16, y - 0.24))
    return VGroup(stem, bulb)


def reasons_page(words, x, y, w=4.00, h=1.75):
    page = sheet(w, h, x, y, BLUE, "#233C4C")
    label = fit_text(words, max_w=w - 0.50, size=37, min_size=28, color=BLUE, weight=BOLD)
    label.move_to(point(x, y + 0.38))
    rules = VGroup(*[
        stroke([(x - w / 2 + 0.40, y + dy), (x + w * end, y + dy)], BLUE, 4)
        for dy, end in [(-0.11, 0.33), (-0.37, 0.16)]
    ]).set_opacity(0.66)
    return VGroup(page, label, rules)


def unfold(page, edge, duration):
    """Open the paper before showing its lettering and illustration."""
    return Succession(
        GrowFromEdge(page[0], edge, run_time=duration * 0.57),
        FadeIn(page[1:], run_time=duration * 0.43),
    )


def predict_picture():
    ground, rail, knob, handles, tag, scale = route_board()
    portrait = speaker(-2.08, 1.04)
    message = print_message(1.84, 0.56, height=1.73)
    credibility = T("Source credibility", 33, TEXT, weight=BOLD).move_to(point(1.84, 1.87))
    question = question_card(QUEST, y=2.74, color=TEXT, size=42, max_w=8.2).set_x(0)
    return ground, rail, knob, handles, tag, scale, portrait, message, credibility, question


def stored_reason(x, y, title="Bike to class"):
    holder = thought(title, x, y)
    slip = reasons_page("Reason", x, y - 1.48, w=2.70, h=1.43)
    return holder, slip


class S01Title(TitleCard, MovingCameraScene):
    TITLE = "When Attitudes Guide Action"
    LESSON = "Attitudes and Persuasion"

    def construct(self):
        base, bike = campus(title=True), parked_bike()
        title = T(self.TITLE, 56, TEXT, font=TITLE_FONT).move_to(point(-0.53, 1.78))
        lesson = fit_text(self.LESSON, max_w=9, size=31, min_size=28,
                          color=TRIM).move_to(point(-0.53, 0.96))
        exiting = student(4.74, (5.30, -0.30), stride=0.56)
        keyring = keys().scale(0.63).move_to(point(5.49, -0.56))
        self.add(base, bike, exiting, keyring, title, lesson)
        self.play(
            FadeOut(exiting, shift=RIGHT * 0.55), FadeOut(keyring, shift=RIGHT * 0.55),
            self.camera.frame.animate.set(width=13.94).move_to(point(-0.08, 0.06)),
            run_time=1.0,
        )
        self.wait(1.0)


class S00Hook(SpokenScene, MovingCameraScene):
    def construct(self):
        base, bike = campus(), parked_bike()
        rider = student(reach=(-0.72, -0.26))
        keyring = keys().move_to(point(-0.38, -0.66))
        value = thought()
        self.camera.frame.set(width=10.9).move_to(point(0.90, -0.13))
        self.add(base, rider, bike, value, keyring)
        self.at("why drive")
        raised = student(reach=(-0.66, 0.41))
        self.play(Transform(rider, raised), keyring.animate.shift(UP * 0.67).rotate(-0.15), run_time=2.15)
        self.at("on a busy morning")
        self.play(self.camera.frame.animate.set(width=config.frame_width).move_to(ORIGIN),
                  Transform(rider, student(-0.80, (-0.11, 0.45), stride=0.41)),
                  keyring.animate.shift(point(0.55, 0.04)).rotate(0.13), run_time=2.14)
        self.at("still takes the car", lead=0.43)
        self.bring_to_front(rider, keyring)
        self.play(Transform(rider, student(2.48, (3.12, 0.39), stride=-0.31)),
                  keyring.animate.shift(point(3.23, -0.06)).rotate(-0.13),
                  run_time=2.25)
        self.at("look at what")
        self.play(Transform(rider, student(4.74, (5.30, -0.30), stride=0.56)),
                  keyring.animate.move_to(point(5.49, -0.56)).scale(0.63),
                  run_time=2.65)
        self.finish()


class S02AttitudeParts(SpokenScene):
    def construct(self):
        base = board(close=True)
        illustration = bus()
        card = sheet(5.76, 5.17, 2.87, 0.13, GOLD, "#342D28")
        heading = T("Attitude", 41, GOLD, weight=BOLD).move_to(point(2.92, 2.12))
        relaxed = face(0.93, 0.91, 0.73, GOLD)
        traffic = traffic_icon().scale(0.90).move_to(point(0.93, -0.31))
        tendency_icon = VGroup(
            stroke([(-0.44, -0.28), (-0.19, -0.28), (0.21, 0.24), (0.44, 0.24)], TEAL, 5),
            stroke([(0.26, 0.41), (0.44, 0.24), (0.26, 0.07)], TEAL, 5),
        ).move_to(point(0.93, -1.55))
        affect = T("Affective · feelings", 30).set_y(0.91).align_to(point(1.78, 0), LEFT)
        belief = T("Cognitive · beliefs", 30).set_y(-0.31).align_to(point(1.78, 0), LEFT)
        tendency = T("Behavioral · tendency", 28).set_y(-1.55).align_to(point(1.78, 0), LEFT)
        self.add(base, illustration)
        self.at("an attitude")
        self.play(GrowFromEdge(card, LEFT), run_time=1.78)
        self.at("person idea", lead=0.02)
        self.play(FadeIn(heading, shift=UP * 0.11), run_time=0.8)
        self.at("it includes feelings")
        self.play(FadeIn(relaxed, shift=UP * 0.14), run_time=1.04)
        self.at("the effective part")
        self.play(FadeIn(affect), run_time=0.67)
        self.at("and beliefs")
        self.play(GrowFromCenter(traffic), run_time=1.36)
        self.at("the cognitive part")
        self.play(FadeIn(belief), run_time=0.76)
        self.at("how you lean")
        self.play(Create(tendency_icon), run_time=1.10)
        detail = plate(4.26, 1.59, -3.32, -1.69, "#243C50")
        close_pass, close_hand = pass_and_hand()
        for obj in (close_pass, close_hand):
            obj.scale(1.77, about_point=ORIGIN).shift(point(-3.26, -1.60))
        close_hand.shift(LEFT * 0.34)
        self.at("the behavioral part")
        self.play(FadeIn(tendency), illustration.animate.shift(UP * 0.65),
                  FadeIn(detail), run_time=0.62)
        self.play(FadeIn(close_pass), FadeIn(close_hand), run_time=0.38)
        self.at("that leaning can differ", lead=0.15)
        self.play(close_hand.animate.shift(RIGHT * 0.37), run_time=0.71)
        self.at("what you do", lead=0)
        self.play(close_hand.animate.shift(LEFT * 0.37 + DOWN * 0.12), run_time=0.63)
        self.finish()


class S03SpecificAndAccessible(SpokenScene):
    def construct(self):
        base, bike = campus(), parked_bike()
        rider = student(reach=(-1.09, -0.76))
        keyring, value = keys().move_to(point(-0.34, -0.65)), thought()
        clock = lateness()
        self.add(base, bike, value, rider, keyring)
        self.at("convenience and habit")
        self.play(FadeIn(clock, shift=UP * 0.16), run_time=0.67)
        self.play(Transform(rider, student(reach=(-0.62, -0.23))),
                  keyring.animate.shift(UP * 0.22), run_time=1.28)
        self.at("harder than a broad value")
        self.play(Rotate(clock[1], -0.92, about_point=clock[0].get_center()),
                  run_time=1.23)
        self.at("an attitude about biking")
        specific = thought("Bike to class")
        self.play(swap(value, specific, run_time=1.0), FadeOut(clock), FadeOut(keyring),
                  Transform(rider, student(reach=(-0.78, -0.85))))
        self.at("gives you a better clue")
        self.play(Transform(rider, student(reach=(0.09, -0.18))),
                  specific.animate.move_to(point(2.55, 1.17)), run_time=2.05)
        self.at("it helps if")
        self.play(FadeOut(specific), Transform(rider, student(reach=(-0.72, -0.82))),
                  run_time=0.69)
        self.at("comes to mind quickly", lead=0.40)
        self.play(Transform(rider, student(reach=(0.73, -0.05))),
                  FadeIn(specific, shift=UP * 0.45), run_time=0.71)
        self.at("that speed is called")
        term = T("Attitude accessibility", 31, GOLD).move_to(point(2.66, 2.86))
        self.play(specific.animate.move_to(point(2.66, 1.91)),
                  FadeIn(term, shift=UP * 0.15), run_time=1.58)
        self.finish()


class S04ExperienceAndExpectations(SpokenScene):
    def construct(self):
        base, bike = campus(), parked_bike()
        rider = student(reach=(0.73, -0.05))
        value = thought("Bike to class", x=2.66, y=1.91)
        term = T("Attitude accessibility", 31, GOLD).move_to(point(2.66, 2.86))
        self.add(base, bike, rider, value, term)
        self.at("writing yourself")
        self.play(roll(bike, 0.85, 2.33), FadeOut(term, run_time=0.48),
                  Transform(rider, student(-0.81, (1.58, -0.05), 0.35), run_time=2.33))
        self.at("than hearing about it")
        self.play(roll(bike, 0.57, 1.72),
                  Transform(rider, student(-0.24, (2.15, -0.05), -0.30), run_time=1.72))
        self.at("you're also more likely")
        self.play(value.animate.move_to(point(2.55, 1.83)),
                  Transform(rider, student(-0.24, (0.64, -0.70))), run_time=1.35)
        expectation = boxed_label("Expectation", CORAL, size=32, pad=0.25).move_to(point(5.08, 0.61))
        pointer = Arrow(
            expectation.get_bottom() + RIGHT * 0.14 + DOWN * 0.15, point(5.91, -0.95),
            color=CORAL, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.22,
        )
        self.at("when fewer people", lead=1.38)
        self.play(FadeIn(expectation), GrowArrow(pointer), run_time=0.46)
        self.at("do otherwise", lead=0)
        self.play(FadeOut(expectation, shift=RIGHT * 0.10, run_time=0.47),
                  FadeOut(pointer, run_time=0.47),
                  Transform(rider, student(-0.24, (2.15, -0.05)), run_time=1.38))
        self.at("so what happens")
        message = print_message(-3.05, 1.68)
        self.play(unfold(message, RIGHT, 2.25))
        self.finish()


class S05Effort(SpokenScene):
    def construct(self):
        ground, rail, knob, handles, tag, scale = route_board(tab_x=-0.95)
        message = print_message(-2.82, 1.04)
        value = thought("Bike to class", x=2.39, y=1.83)
        bike = bicycle().set_height(1.12).move_to(point(4.32, 0.41))
        self.add(ground, message)
        self.at("persuasion means changing")
        self.play(FadeIn(value, shift=RIGHT * 0.2), run_time=1.04)
        self.play(FadeIn(bike), value.animate.shift(point(0.40, -0.07)), run_time=1.68)
        self.at("how closely you think")
        self.play(GrowFromEdge(rail, LEFT), FadeIn(tag), run_time=1.84)
        self.play(FadeIn(knob), run_time=0.49)
        self.at("your new view")
        self.play(knob.animate.shift(RIGHT * 1.90), run_time=2.08)
        self.at("the elaboration likelihood model")
        heading = fit_text("Elaboration Likelihood Model", max_w=8, size=38,
                           min_size=28, weight=BOLD).move_to(point(0, 2.74))
        self.play(FadeIn(heading, shift=UP * 0.13), FadeIn(scale, run_time=0.62),
                  run_time=1.27)
        self.at("thinking effort")
        self.play(knob.animate.shift(LEFT * 0.95), run_time=1.64)
        self.at("it depends on")
        self.play(FadeOut(heading), FadeOut(value), FadeOut(bike), run_time=0.67)
        self.at("motivation and ability", lead=0.38)
        self.play(FadeIn(handles[0], shift=UP * 0.13), run_time=0.70)
        self.play(FadeIn(handles[1], shift=UP * 0.13), run_time=0.75)
        self.finish()


class S06Routes(SpokenScene):
    def construct(self):
        ground, rail, knob, handles, tag, scale = route_board()
        message = print_message(-2.82, 1.04)
        argument = reasons_page("Arguments", 2.78, 1.19, w=4.15, h=1.91)
        central = T("Central route", 35, BLUE, weight=BOLD).move_to(point(2.78, 2.59))
        portrait = speaker(-2.92, 0.96).scale(0.72)
        notes = music_note(-0.93, 0.94)
        peripheral = T("Peripheral route", 35, PURPLE, weight=BOLD).move_to(point(-2.92, 2.62))
        self.add(ground, rail, knob, handles, tag, scale, message)
        self.at("when you care")
        self.play(handles[0][1].animate.shift(UP * 0.24), run_time=0.65)
        self.play(handles[1][1].animate.shift(UP * 0.24), knob.animate.shift(RIGHT * 3.27),
                  run_time=2.18)
        self.at("weigh the arguments", lead=0.55)
        self.play(unfold(argument, DOWN, 2.06))
        self.at("that's the central route")
        self.play(FadeIn(central, shift=UP * 0.13), run_time=0.73)
        self.at("when interest or focus drops")
        self.play(handles[1][1].animate.shift(DOWN * 0.39), FadeOut(central), run_time=0.75)
        self.play(knob.animate.shift(LEFT * 6.53), FadeOut(argument, shift=DOWN * 0.22),
                  FadeOut(message), run_time=1.68)
        self.at("music or a speaker's appeal", lead=0.07)
        self.play(GrowFromCenter(portrait), Create(notes), run_time=1.23)
        self.at("can carry more weight", lead=0.08)
        self.play(portrait.animate.scale(1 / 0.72), run_time=2.26)
        self.at("the peripheral route", lead=0.38)
        self.play(FadeIn(peripheral, shift=UP * 0.12), run_time=0.88)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        ground, rail, knob, handles, tag, scale, portrait, message, credibility, question = predict_picture()
        earlier = speaker(-2.92, 0.96)
        peripheral = T("Peripheral route", 35, PURPLE, weight=BOLD).move_to(point(-2.92, 2.62))
        knob.shift(LEFT * 3.26)
        handles[0][1].shift(UP * 0.24)
        handles[1][1].shift(DOWN * 0.15)
        notes = music_note(-0.93, 0.94)
        self.add(ground, rail, knob, handles, tag, scale, earlier, peripheral, notes)
        self.at("now the campus board")
        self.play(FadeOut(peripheral), FadeOut(notes), Transform(earlier, portrait), run_time=1.64)
        self.at("seems knowledgeable and trustworthy", lead=0.42)
        self.play(unfold(message, LEFT, 2.06))
        self.at("that's source credibility")
        self.play(FadeIn(credibility, shift=UP * 0.12), run_time=1.22)
        self.at("the speaker and message stay")
        self.play(knob.animate.shift(RIGHT * 3.26),
                  handles[0][1].animate.shift(DOWN * 0.24),
                  handles[1][1].animate.shift(UP * 0.15), run_time=2.61)
        self.at("can credibility matter")
        self.play(FadeIn(question, shift=RIGHT * 1.25), run_time=4.21, rate_func=linear)
        self.finish()


class S08PredictPause(NarratedScene):
    """Hold the same frame for the 4.5 seconds of silence in the script."""

    def construct(self):
        self.add(*predict_picture())
        self.wait(self.narration_s)


class S09PredictReveal(SpokenScene):
    def construct(self):
        ground, rail, knob, handles, tag, scale, portrait, message, credibility, question = predict_picture()
        value = thought("Bike to class", x=2.81, y=1.06)
        self.add(ground, rail, knob, handles, tag, scale, portrait, message, credibility, question)
        self.at("yes")
        self.play(FadeOut(question, shift=UP * 0.24), FadeOut(credibility),
                  run_time=0.47, rate_func=linear)
        self.play(swap(message, value, run_time=1.08))
        self.at("with little effort")
        self.play(knob.animate.shift(LEFT * 3.25), portrait.animate.shift(RIGHT * 0.83),
                  run_time=1.88)
        self.at("credible speaker's word", lead=0.06)
        self.play(value.animate.shift(LEFT * 0.39), run_time=1.49)
        self.at("with more effort", lead=0.42)
        self.play(value.animate.shift(RIGHT * 0.39), run_time=0.62)
        self.play(FadeOut(value), portrait.animate.shift(LEFT * 0.83),
                  knob.animate.shift(RIGHT * 6.48), run_time=1.08)
        evidence = reasons_page("Evidence", 2.34, 1.02, w=4.23, h=1.87)
        expertise = T("Expertise", 31, TEXT).move_to(point(-2.08, 2.70))
        self.at("weigh their expertise")
        self.play(unfold(evidence, LEFT, 0.92), FadeIn(expertise, run_time=0.92))
        self.at("alongside the evidence")
        self.play(expertise.animate.move_to(point(2.34, 2.48)), run_time=1.39)
        self.at("fatigue")
        self.play(handles[1][1].animate.shift(DOWN * 0.26), run_time=1.03)
        self.at("closer look harder")
        self.play(knob.animate.shift(LEFT * 2.40), run_time=2.42)
        self.finish()


class S10ReasonsLast(SpokenScene):
    def construct(self):
        objection = reasons_page("Objection", -2.92, 0.95, w=4.23, h=2.10)
        answer = reasons_page("Answer", 2.32, 0.95, w=4.23, h=2.10)
        self.add(board(close=True))
        self.at("a message can be")
        self.play(unfold(objection[:2], LEFT, 0.52))
        self.at("can be more persuasive", lead=0.25)
        self.play(unfold(answer[:2], LEFT, 0.52))
        self.at("raises an objection")
        self.play(Create(objection[2]), run_time=0.77)
        self.at("and answers it")
        self.play(Create(answer[2]), run_time=1.25)
        self.at("when you work through")
        self.play(FadeOut(objection, shift=LEFT * 0.14), run_time=0.70)
        holder, slip = stored_reason(-2.70, 0.81)
        self.play(FadeIn(holder, shift=UP * 0.20), run_time=0.63)
        self.at("you rehearse the reasons")
        self.play(FadeOut(answer), FadeIn(slip, shift=RIGHT * 1.95), run_time=1.46)
        self.play(FadeOut(slip, shift=UP * 0.19), run_time=1.24)
        challenge = reasons_page("Challenge", 2.81, 0.95, w=4.64, h=2.10)
        self.at("those reasons keep it easy")
        self.play(unfold(slip, UP, 2.13))
        self.at("and help you", lead=0.12)
        self.play(FadeIn(challenge, shift=LEFT * 0.38), run_time=0.66)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        base, bike = campus(), parked_bike()
        rider = student(reach=(-1.13, -0.85))
        value = thought()
        keyring = keys().move_to(point(-0.32, -0.60))
        clock = lateness()
        self.add(base, bike, value, rider, keyring)
        self.at("the student can care")
        self.play(Transform(rider, student(reach=(-0.63, -0.21))),
                  keyring.animate.shift(UP * 0.28), run_time=2.97)
        self.at("when rushed", lead=0.62)
        self.play(FadeIn(clock, shift=UP * 0.09), run_time=0.89)
        self.at("a favorable view of biking", lead=0.26)
        specific = thought("Bike to class")
        self.play(swap(value, specific, run_time=1.22), FadeOut(clock))
        self.at("guide that commute")
        self.play(Transform(rider, student(reach=(-0.24, 0.01))),
                  keyring.animate.shift(RIGHT * 0.24 + DOWN * 0.31), run_time=1.64)
        self.at("easily to mind")
        self.play(FadeOut(keyring, shift=DOWN * 0.34),
                  Transform(rider, student(reach=(0.74, -0.05))), run_time=1.36)
        self.at("thinking through the reasons")
        reason = boxed_label("Reason", BLUE, size=31, box=(2.30, 0.69), pad=0.17).move_to(point(2.55, 2.94))
        self.play(FadeIn(reason, shift=UP * 0.14), run_time=1.06)
        self.at("help that view stick")
        self.play(roll(bike, 1.34, 2.63),
                  Transform(rider, student(-0.26, (2.08, -0.05), stride=0.39), run_time=2.63))
        self.finish()


class S12End(EndCard):
    LINE = "Attitudes backed by reasons are more likely to guide action."
