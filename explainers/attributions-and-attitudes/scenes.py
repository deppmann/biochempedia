"""A tabletop replay uses one phone and two index cards to track what gets noticed.

TEAL marks observable actions, BLUE context and evidence, GOLD traits and
evaluations, and PURPLE surface cues. Everything else is tabletop or screen art.
"""

from layout_check import Checker

from bp_parts import (
    Arc, ArcBetweenPoints, BG, BLUE, BOLD, Circle, Create, CubicBezier, DEGREES, Dot,
    DOWN, EndCard, FadeIn, FadeOut, GOLD,
    Indicate, LEFT, Line, MoveAlongPath, PI, Polygon,
    RIGHT, RoundedRectangle, Rotate, Scene, SpokenScene, Succession,
    T, TEAL, TEXT, TITLE_FONT, Transform, TitleCard, TwoPanel, UP, VGroup, VMobject,
    boxed_label, fit_text, linear, np, question_card, swap,
)

PURPLE = "#A888E0"
INK = "#17202B"
GLASS = "#202938"
METAL = "#445269"
PAPER = "#F1E8D5"
GOLD_PAPER = "#F0D59B"
BLUE_PAPER = "#CBE7EB"
ROAD = "#56657C"
SKY = "#303D53"
VERGE = "#283D46"
SKIN = "#D8A58C"

LEFT_CARD = -4.48
RIGHT_CARD = 4.48
CARD_Y = -2.91
SCREEN_Y = 0.59
SCREEN_W = 9.22
SCREEN_H = 4.86
SWERVED = (-1.69, -0.12)
STRAIGHT = (0.14, 0.45)
QUESTION = "Replay or rewind?"


def point(x, y):
    return np.array([x, y, 0.0])


def slab(w, h, x, y, color, radius=0.15, edge=None, stroke=2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=color, fill_opacity=1,
        stroke_color=edge or color, stroke_width=stroke if edge else 0,
    ).move_to(point(x, y))


def shape(vertices, color, edge=None, stroke=2):
    return Polygon(
        *(point(x, y) for x, y in vertices), fill_color=color, fill_opacity=1,
        stroke_color=edge or color, stroke_width=stroke if edge else 0,
    )


def rule(a, b, color, width=3):
    return Line(point(*a), point(*b), color=color, stroke_width=width)


def phone():
    shadow = slab(10.03, 5.57, 0.07, SCREEN_Y - 0.09, "#0A0D13", 0.35)
    body = slab(9.85, 5.43, 0, SCREEN_Y, "#101720", 0.33, METAL, 2.7)
    glass = slab(SCREEN_W, SCREEN_H, 0, SCREEN_Y, GLASS, 0.12)
    lens = Dot(point(4.76, SCREEN_Y), radius=0.055, color=METAL)
    return VGroup(shadow, body, glass, lens)


def paper_face(x, y=CARD_Y, w=4.06, h=1.20, color=PAPER, edge=None):
    shadow = slab(w + 0.05, h + 0.03, x + 0.04, y - 0.05, "#0A0D13", 0.12)
    return VGroup(shadow, slab(w, h, x, y, color, 0.11, edge, 2.5))


def note(x, text=None, color=GOLD, icon=None, w=4.06, h=1.20, y=CARD_Y):
    paper = GOLD_PAPER if color == GOLD else BLUE_PAPER
    face = paper_face(x, y, w, h, paper if text else PAPER, color if text else None)
    if text is None:
        return face.add(
            rule((x - w / 2 + 0.24, y + 0.29), (x + w / 2 - 0.24, y + 0.29), "#AF9E86", 2),
            rule((x - w / 2 + 0.24, y + 0.05), (x + w / 2 - 0.24, y + 0.05), "#C7BBA4", 2),
            rule((x - w / 2 + 0.24, y - 0.19), (x + w / 2 - 0.24, y - 0.19), "#C7BBA4", 2),
        )
    label = fit_text(text, max_w=w - (1.14 if icon else 0.44), size=33,
                     min_size=28, color=INK, weight=BOLD, max_lines=2)
    label.move_to(point(x + (0.47 if icon else 0), y))
    if icon:
        icon.scale_to_fit_height(0.55).move_to(point(x - w / 2 + 0.48, y))
        face.add(icon)
    face.add(label)
    face.label = label
    return face


def turn_card(scene, old, new, run_time=0.85):
    """A paper card turns edge-on before the other face is readable."""
    if hasattr(old, "label"):
        scene.play(swap(old, new, run_time=run_time))
    else:
        scene.play(
            Succession(
                old.animate(run_time=run_time * 0.42).stretch(0.035, 0),
                FadeOut(old, run_time=0.08),
                FadeIn(new, run_time=run_time * 0.58 - 0.08),
            )
        )


def portrait(color=GOLD, facing=1):
    shoulders = slab(1.76, 0.81, 0, -0.73, color, 0.33)
    neck = slab(0.39, 0.56, 0.13 * facing, -0.36, SKIN, 0.12)
    head = Circle(radius=0.58, fill_color="#432E36", fill_opacity=1, stroke_width=0)
    face = Circle(radius=0.50, fill_color=SKIN, fill_opacity=1, stroke_width=0)
    face.shift(point(0.11 * facing, -0.07))
    ear = Dot(point(-0.36 * facing, -0.06), radius=0.13, color=SKIN)
    eye = Dot(point(0.35 * facing, -0.07), radius=0.057, color=INK)
    result = VGroup(shoulders, neck, head, face, ear, eye)
    result.eye = eye
    return result


def driver_icon():
    return portrait("#826333")


def road_icon():
    return VGroup(
        shape([(-0.76, -0.5), (-0.24, 0.5), (0.24, 0.5), (0.76, -0.5)], "#3A5B68"),
        rule((0, -0.32), (0, -0.10), BLUE_PAPER, 6),
        rule((0, 0.08), (0, 0.25), BLUE_PAPER, 5),
    )


def rear_car(x=0, y=0):
    wheels = VGroup(*(slab(0.24, 0.46, dx, -0.19, INK, 0.08) for dx in (-0.72, 0.72)))
    body = shape(
        [(-0.81, -0.27), (-0.97, -0.13), (-0.95, 0.22), (-0.64, 0.39),
         (-0.45, 0.65), (0.45, 0.65), (0.64, 0.39), (0.95, 0.22),
         (0.97, -0.13), (0.81, -0.27)],
        TEAL, "#9AD9DD", 2.3,
    )
    rear_glass = shape([(-0.59, 0.36), (-0.40, 0.57), (0.40, 0.57), (0.59, 0.36)], "#20404C")
    lamps = VGroup(*(slab(0.30, 0.10, dx, 0.10, "#F19683", 0.037) for dx in (-0.67, 0.67)))
    bumper = rule((-0.68, -0.17), (0.68, -0.17), "#1E606A", 4)
    plate = slab(0.33, 0.14, 0, -0.03, "#C3DADD", 0.025)
    return VGroup(wheels, body, rear_glass, lamps, bumper, plate).move_to(point(x, y))


def roadway(position=SWERVED):
    sky = slab(9.17, 4.78, 0, SCREEN_Y, SKY, 0.09)
    hills = shape(
        [(-4.56, 1.09), (-4.56, 1.78), (-3.1, 2.25), (-1.76, 1.76), (-0.93, 2.04),
         (0.14, 1.71), (1.32, 2.25), (2.21, 1.94), (3.26, 2.28), (4.56, 1.85), (4.56, 1.09)],
        "#40546A",
    )
    bank = shape([(-4.57, -1.77), (-4.57, 1.40), (4.57, 1.40), (4.57, -1.77)], VERGE)
    asphalt = shape([(-4.25, -1.77), (-0.61, 1.42), (0.67, 1.42), (4.25, -1.77)], ROAD)
    edges = VGroup(
        rule((-4.20, -1.72), (-0.62, 1.42), "#9CAFB8", 3),
        rule((4.20, -1.72), (0.67, 1.42), "#9CAFB8", 3),
    )
    dashes = VGroup(*(
        shape([(-w, y), (-0.63 * w, y + h), (0.63 * w, y + h), (w, y)], "#B7C4CC")
        for w, y, h in ((0.071, 0.93, 0.22), (0.110, 0.18, 0.39), (0.16, -1.18, 0.62))
    ))
    hood = shape(
        [(-4.56, -1.79), (-4.56, -1.64), (-2.94, -1.57), (-1.55, -1.38),
         (1.55, -1.38), (2.94, -1.57), (4.56, -1.64), (4.56, -1.79)], "#1C2739",
    )
    car = rear_car(*position)
    road = VGroup(sky, hills, bank, asphalt, edges, dashes, hood, car)
    road.car, road.hood = car, hood
    return road


def pothole(x=0.71, y=-0.62):
    rim = shape(
        [(-1.04, -0.02), (-0.73, 0.25), (-0.29, 0.20), (0.13, 0.39),
         (0.58, 0.24), (1.02, 0.07), (0.71, -0.21), (0.31, -0.28),
         (-0.15, -0.35), (-0.58, -0.18)],
        "#9CBCD0",
    )
    pit = rim.copy().scale(0.84).set_fill("#182538")
    cut = VGroup(
        rule((-0.70, 0.17), (-1.03, 0.29), "#8497AC", 2.5),
        rule((0.75, -0.15), (1.06, -0.27), "#8497AC", 2.5),
    )
    return VGroup(cut, rim, pit).move_to(point(x, y))


def corners(target, color, pad=0.17, length=0.24):
    x1, x2 = target.get_left()[0] - pad, target.get_right()[0] + pad
    y1, y2 = target.get_bottom()[1] - pad, target.get_top()[1] + pad
    marks = VGroup()
    for x, dx in ((x1, length), (x2, -length)):
        for y, dy in ((y1, length), (y2, -length)):
            marks.add(rule((x, y), (x + dx, y), color, 4),
                      rule((x, y), (x, y + dy), color, 4))
    return marks


def touch_hand(x, y, color=SKIN, angle=0, scale=0.75):
    palm = slab(0.46, 0.64, 0.08, -0.14, color, 0.18)
    finger = slab(0.19, 0.69, -0.09, 0.22, color, 0.09)
    thumb = slab(0.19, 0.39, -0.19, -0.06, color, 0.09).rotate(30 * DEGREES)
    cuff = slab(0.48, 0.16, 0.08, -0.41, "#4A576F", 0.045)
    return VGroup(palm, finger, thumb, cuff).scale(scale).rotate(angle).move_to(point(x, y))


def controls():
    dock = slab(8.68, 0.85, 0, -1.26, "#142131", 0.19)
    replay = Circle(radius=0.28, stroke_color=TEAL, stroke_width=2.5,
                    fill_color=GLASS, fill_opacity=1).move_to(point(-3.68, -1.26))
    loop = Arc(radius=0.127, start_angle=0.25 * PI, angle=1.63 * PI,
               arc_center=point(-3.68, -1.26), color=TEXT, stroke_width=3)
    tip = shape([(-3.61, -1.16), (-3.64, -1.25), (-3.53, -1.22)], TEXT)
    rail = rule((1.40, -1.26), (3.76, -1.26), "#8B9DB1", 5)
    handle = Dot(point(3.53, -1.26), radius=0.115, color=TEAL)
    question = question_card(QUESTION, y=-1.26, color=TEXT, size=34, max_w=4.0)
    question.move_to(point(-0.92, -1.26))
    group = VGroup(dock, replay, loop, tip, rail, handle, question)
    group.dock, group.replay, group.track, group.handle, group.question = (
        dock, VGroup(replay, loop, tip), rail, handle, question
    )
    return group


def prediction():
    return (
        phone(), roadway(), note(LEFT_CARD, "Driver trait", icon=driver_icon()),
        note(RIGHT_CARD, "Outside cause", BLUE, road_icon()), controls(),
        touch_hand(0.14, -2.25, scale=1.05),
    )


def replay_ready():
    road = roadway()
    hole = pothole()
    return road, hole


def term(text, color=TEXT):
    badge = boxed_label(text, color, size=32, min_size=28, pad=0.22)
    badge.box.set_fill("#172436", opacity=1)
    return badge.move_to(point(0, 2.46))


class S00Hook(SpokenScene):
    def construct(self):
        shell, road = phone(), roadway(STRAIGHT)
        left, right = note(LEFT_CARD), note(RIGHT_CARD)
        self.add(shell, road, left, right)
        self.at("why did that driver")
        self.play(road.car.animate.scale(1.10).shift(0.98 * LEFT).rotate(10 * DEGREES),
                  run_time=1.54)
        self.at("from the car behind")
        self.play(road.car.animate.scale(1.12).shift(point(1.33, -0.05)).rotate(-10 * DEGREES),
                  road.hood.animate.stretch(1.9, 1, about_edge=DOWN), run_time=1.68)
        self.at("a sudden lurch")
        self.play(road.car.animate.scale(1 / 1.232).move_to(point(*SWERVED)).rotate(12 * DEGREES),
                  run_time=1.26)
        self.play(road.car.animate.rotate(-12 * DEGREES), run_time=0.62)
        self.at("one glimpse")
        focus = road.car.copy().scale(1.70).shift(point(-0.16, 0.47))
        action = corners(focus, TEAL, pad=0.19)
        self.play(Transform(road.car, focus), run_time=0.72)
        self.play(Create(action), run_time=0.54)
        self.at("to explain it")
        self.play(FadeOut(action), Transform(road.car, rear_car(*SWERVED)),
                  road.hood.animate.stretch(1 / 1.9, 1, about_edge=DOWN), run_time=0.66)
        self.play(Rotate(left, 4 * DEGREES), Rotate(right, -4 * DEGREES), run_time=1.10)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Attributions and Attitudes"
    LESSON = "Social Thinking: Attributions and Attitudes"

    def construct(self):
        shell, road = phone(), roadway()
        left = note(LEFT_CARD).rotate(4 * DEGREES)
        right = note(RIGHT_CARD).rotate(-4 * DEGREES)
        replay = VGroup(shell, road)
        title = fit_text(self.TITLE, size=53, min_size=44, max_w=8.64,
                         font=TITLE_FONT).move_to(point(0, 0.91))
        matte = slab(8.84, 1.39, 0, 0.91, "#13202E", 0.18)
        self.add(left, right, replay)
        self.play(replay.animate.rotate(0.9 * DEGREES, about_point=point(-4.44, -1.85)),
                  FadeIn(matte), run_time=0.28)
        self.play(FadeIn(title), run_time=0.30)
        self.wait(0.91)
        self.play(FadeOut(title), run_time=0.24)
        self.play(FadeOut(matte),
                  replay.animate.rotate(-0.9 * DEGREES, about_point=point(-4.44, -1.85)),
                  run_time=0.28)


class S02Attribution(SpokenScene):
    def construct(self):
        shell, road = phone(), roadway()
        left = note(LEFT_CARD).rotate(4 * DEGREES)
        right = note(RIGHT_CARD).rotate(-4 * DEGREES)
        self.add(shell, road, left, right)
        self.at("an explanation")
        self.play(left.animate.rotate(-4 * DEGREES).shift(0.08 * UP),
                  right.animate.rotate(4 * DEGREES).shift(0.08 * UP),
                  run_time=1.42)
        word = term("Attribution")
        self.at("is an attribution")
        self.play(FadeIn(word, shift=0.12 * UP), run_time=0.92)
        driver = note(LEFT_CARD, "Driver trait", icon=driver_icon())
        self.at("calling the driver")
        self.play(FadeOut(word), left.animate.shift(0.08 * DOWN), run_time=0.38)
        turn_card(self, left, driver, 1.10)
        self.at("something about the person")
        self.play(Rotate(driver, 4 * DEGREES), run_time=0.93)
        disposition = term("Dispositional attribution", GOLD)
        self.at("that's a dispositional")
        self.play(FadeIn(disposition), run_time=0.82)
        outside = note(RIGHT_CARD, "Outside cause", BLUE, road_icon())
        self.at("looking for a cause")
        self.play(FadeOut(disposition), right.animate.shift(0.08 * DOWN), run_time=0.40)
        turn_card(self, right, outside, 1.04)
        self.play(Rotate(outside, -4 * DEGREES), run_time=0.70)
        situation = term("Situational attribution", BLUE)
        self.at("be a situational")
        self.play(FadeIn(situation), run_time=0.72)
        self.play(FadeOut(situation), driver.animate.rotate(-4 * DEGREES).shift(0.34 * RIGHT),
                  outside.animate.rotate(4 * DEGREES).shift(0.34 * LEFT), run_time=0.66)
        self.finish()


class S03Predict(SpokenScene):
    def construct(self):
        shell, road, left, right, ui, hand = prediction()
        left.shift(0.34 * RIGHT)
        right.shift(0.34 * LEFT)
        self.add(shell, road, left, right)
        self.at("the replay opens")
        self.play(left.animate.shift(0.34 * LEFT), right.animate.shift(0.34 * RIGHT),
                  run_time=0.82)
        self.play(road.car.animate.rotate(8 * DEGREES).shift(0.13 * LEFT), run_time=0.64)
        self.play(road.car.animate.rotate(-8 * DEGREES).shift(0.13 * RIGHT), run_time=0.67)
        self.at("you can replay")
        self.play(FadeIn(ui.dock), FadeIn(ui.replay), run_time=0.43)
        self.play(road.car.animate.move_to(point(*STRAIGHT)).scale(1.22), run_time=0.27)
        self.play(Transform(road.car, rear_car(*SWERVED)), run_time=0.84)
        self.at("or drag the video")
        self.play(Create(ui.track), FadeIn(ui.handle), run_time=0.78)
        hand.shift(point(1.74, -0.20))
        self.play(FadeIn(hand, shift=0.19 * DOWN), run_time=1.05)
        self.at("which move")
        self.play(FadeIn(ui.question), run_time=0.56)
        self.play(hand.animate.shift(point(-1.74, 0.20)), run_time=2.85, rate_func=linear)
        self.finish()


class S04PredictPause(Scene):
    def setup(self):
        self.camera.background_color = BG

    def construct(self):
        self.add(*prediction())
        checker = Checker(self)
        checker.sample()
        self.wait(4.5)
        checker.flush()


class S05Reveal(SpokenScene):
    def construct(self):
        shell, road, driver, outside, ui, hand = prediction()
        self.add(shell, road, driver, outside, ui, hand)
        self.at("drag it back")
        self.play(hand.animate.move_to(point(3.51, -1.47)), run_time=0.41)
        self.play(
            ui.handle.animate.shift(1.98 * LEFT), hand.animate.shift(1.98 * LEFT),
            road.car.animate.move_to(point(*STRAIGHT)), run_time=1.02,
        )
        self.play(FadeOut(ui), FadeOut(hand, shift=0.22 * DOWN), run_time=0.50)
        hole = pothole(0.53, -1.20).scale(0.37)
        self.at("a pothole comes")
        self.add(hole)
        self.play(
            Transform(hole, pothole()), road.car.animate.move_to(point(0.71, 0.08)),
            run_time=1.48,
        )
        self.at("right in the car's path")
        self.play(MoveAlongPath(
            road.car,
            CubicBezier(point(0.71, 0.08), point(0.58, -0.14),
                        point(-1.51, -0.36), point(*SWERVED)),
        ), run_time=1.66)
        self.at("if you call the driver")
        driver.set_z_index(2)
        self.play(Rotate(driver, -5 * DEGREES), run_time=0.45)
        self.play(driver.animate.move_to(point(1.94, 0.12)).scale(1.07),
                  run_time=1.18)
        self.at("and overlook the road")
        blue_paper = VGroup(*outside[:2])
        self.play(FadeOut(VGroup(*outside[2:])), run_time=0.27)
        self.play(blue_paper.animate.move_to(driver).rotate(-5 * DEGREES), run_time=0.64)
        self.remove(blue_paper)
        outside = note(RIGHT_CARD, "Outside cause", BLUE, road_icon())
        error = term("Fundamental attribution error", GOLD)
        self.at("the fundamental attribution error")
        self.play(FadeIn(error), run_time=0.85)
        self.at("giving character too much weight")
        self.play(driver.animate.move_to(point(LEFT_CARD, CARD_Y)).scale(1 / 1.07)
                  .rotate(5 * DEGREES), FadeIn(outside), run_time=1.53)
        evidence = corners(hole, BLUE, pad=0.19)
        self.at("when explaining someone else's")
        self.play(Create(evidence), run_time=0.92)
        self.play(FadeOut(error), FadeOut(evidence), run_time=0.8)
        self.finish()


def worksheet():
    page = slab(2.23, 1.52, -0.89, -0.88, PAPER, 0.08).rotate(-10 * DEGREES)
    lines = VGroup(*(
        rule((-1.64, -0.51 - i * 0.24), (-0.20, -0.51 - i * 0.24), "#95A2AC", 2.4)
        for i in range(4)
    )).rotate(-10 * DEGREES)
    pencil = slab(0.87, 0.075, -0.22, -1.06, "#996F4E", 0.025).rotate(37 * DEGREES)
    return VGroup(page, lines, pencil)


def hallway():
    wall = slab(9.17, 4.78, 0, SCREEN_Y, "#4B5868", 0.09)
    floor = shape([(-4.56, -1.77), (-4.56, -0.64), (4.56, -0.64), (4.56, -1.77)], "#35485A")
    frame = slab(3.95, 4.12, 2.14, 0.57, "#C0A691", 0.08)
    opening = slab(3.54, 3.80, 2.14, 0.52, "#2F405A", 0.035)
    hall_floor = shape([(0.39, -1.34), (0.39, -0.18), (3.89, -0.18),
                        (3.89, -1.34)], "#72879C")
    tile = VGroup(*(rule((0.44, y), (3.84, y), "#8A9DAE", 2) for y in (-0.54, -0.97)))
    desk = shape([(-4.56, -1.76), (-4.56, -0.56), (-2.00, -0.24),
                  (0.15, -0.54), (0.63, -1.76)], "#B38E71")
    student = portrait(TEAL).scale(1.02).move_to(point(-2.62, 0.61))
    paper = worksheet()
    plate = VGroup(wall, floor, frame, opening, hall_floor, tile, desk, paper, student)
    plate.student, plate.paper = student, paper
    return plate


def footsteps():
    pants = "#6793A7"
    foot1 = VGroup(rule((0, 0.43), (-0.14, -0.20), pants, 15),
                   slab(0.51, 0.17, -0.02, -0.22, PAPER, 0.07))
    foot2 = VGroup(rule((0.12, 0.46), (0.35, -0.21), pants, 15),
                   slab(0.48, 0.17, 0.47, -0.22, PAPER, 0.07))
    return VGroup(foot1, foot2).move_to(point(0.94, -0.71))


def perspective_end():
    school = hallway()
    school.student.eye.shift(point(0.06, 0.10))
    classmate = portrait("#687B9A", facing=-1).scale(0.90).move_to(point(2.77, 0.21))
    return school, classmate


class S06Perspective(SpokenScene):
    def construct(self):
        shell = phone()
        road, hole = replay_ready()
        driver = note(LEFT_CARD, "Driver trait", icon=driver_icon())
        outside = note(RIGHT_CARD, "Outside cause", BLUE, road_icon())
        self.add(shell, road, hole, driver, outside)
        self.at("the clues we notice")
        reticle = corners(hole, BLUE, pad=0.19)
        self.play(Create(reticle), run_time=0.82)
        self.at("our explanations")
        self.play(Rotate(outside, -4 * DEGREES), run_time=0.67)
        self.at("what we come to like")
        self.play(FadeOut(reticle), Rotate(outside, 4 * DEGREES), run_time=0.63)
        school = hallway()
        self.at("in a noisy hallway")
        self.play(swap(VGroup(road, hole), school, run_time=0.82),
                  FadeOut(outside), FadeOut(driver))
        steps = footsteps()
        self.play(FadeIn(steps), run_time=0.29)
        noise = note(RIGHT_CARD, "Hallway noise", BLUE)
        self.at("you blame the noise")
        self.play(steps.animate.shift(2.33 * RIGHT),
                  school.student.eye.animate.shift(point(0.06, 0.10)),
                  FadeIn(noise, shift=0.17 * LEFT), run_time=1.15)
        self.play(FadeOut(steps), run_time=0.31)
        self.at("a classmate may")
        observer = portrait("#687B9A", facing=-1).scale(0.90).move_to(point(2.77, 0.21))
        self.play(FadeIn(observer, shift=0.4 * LEFT), run_time=0.76)
        discipline = note(LEFT_CARD, "Lack of discipline")
        self.at("your lack of discipline")
        self.play(FadeIn(discipline, shift=0.17 * RIGHT), run_time=0.92)
        bias = term("Actor-observer bias")
        self.at("this actor observer bias")
        self.play(FadeIn(bias), FadeOut(noise, shift=0.20 * RIGHT),
                  FadeOut(discipline, shift=0.20 * LEFT), run_time=0.90)
        qualifier = boxed_label("Mainly in limited conditions", BLUE, size=30,
                                pad=0.20).move_to(point(0, CARD_Y))
        negative = boxed_label("For example, negative events", BLUE, size=30,
                               pad=0.20).move_to(point(0, CARD_Y))
        self.at("under limited conditions")
        self.play(FadeIn(qualifier), run_time=0.65)
        self.at("such as negative events")
        self.play(swap(qualifier, negative, run_time=0.78))
        self.play(FadeOut(bias), FadeOut(negative), run_time=0.36)
        self.finish()


def basketball_court():
    wall = slab(9.17, 4.78, 0, SCREEN_Y, "#405069", 0.09)
    wall_pad = shape([(-4.55, -0.59), (-4.55, 0.48), (4.55, 0.48), (4.55, -0.59)], "#344052")
    floor = shape([(-4.55, -1.76), (-4.55, -0.59), (4.55, -0.59), (4.55, -1.76)], "#BF9477")
    chalk = ArcBetweenPoints(point(0.72, -0.63), point(2.35, -1.71),
                             angle=1.02, color="#E8CBB0", stroke_width=3)
    stance = VGroup(rule((-2.73, -0.58), (-2.96, -1.40), "#253749", 17),
                    rule((-2.41, -0.57), (-2.11, -1.42), "#253749", 17),
                    slab(0.49, 0.18, -2.88, -1.45, PAPER, 0.08),
                    slab(0.49, 0.18, -2.00, -1.45, PAPER, 0.08))
    player = portrait(TEAL).scale(0.91).move_to(point(-2.55, 0.03))
    arm = rule((-2.05, -0.18), (-1.57, 0.48), SKIN, 12)
    backboard = slab(1.43, 0.91, 3.25, 1.82, "#B9CCD7", 0.08, "#E7EAF0", 3)
    rim = slab(1.22, 0.10, 2.85, 1.29, "#BA6952", 0.04)
    net = VGroup(
        rule((2.28, 1.28), (2.56, 0.78), TEXT, 2.5),
        rule((3.42, 1.28), (3.13, 0.78), TEXT, 2.5),
        rule((2.57, 0.78), (3.14, 0.78), TEXT, 2.5),
        rule((2.51, 1.26), (2.91, 0.79), TEXT, 2),
        rule((3.13, 1.26), (2.81, 0.79), TEXT, 2),
    )
    court = VGroup(wall, wall_pad, floor, chalk, stance, arm, player, backboard, net, rim)
    court.player, court.arm = VGroup(stance, player, arm), arm
    return court


def basketball(x=-1.46, y=0.61):
    ball = Circle(radius=0.235, color="#6B3232", stroke_width=2,
                  fill_color="#ED9A62", fill_opacity=1)
    seams = VGroup(rule((-0.21, 0.04), (0.21, 0.04), "#6B3232", 2),
                   ArcBetweenPoints(point(-0.07, -0.21), point(0.07, 0.21), angle=1.12,
                                    color="#6B3232", stroke_width=2))
    return VGroup(ball, seams).move_to(point(x, y))


def culture_cards():
    trait = note(-2.12, "Traits", w=3.58, y=0.03, h=1.58)
    context = note(2.12, "Social rules\nand context", BLUE, w=3.58, y=0.03, h=1.58)
    return trait, context


class S07OutcomesAndCulture(SpokenScene):
    def construct(self):
        school, classmate = perspective_end()
        self.add(phone(), school, classmate)
        court, ball = basketball_court(), basketball()
        swipe = touch_hand(3.36, -1.37, angle=34 * DEGREES)
        self.at("a win can flip")
        self.play(FadeIn(swipe), run_time=0.30)
        self.play(swipe.animate.shift(1.68 * LEFT), run_time=0.53)
        self.play(swap(VGroup(school, classmate), VGroup(court, ball), run_time=0.72),
                  FadeOut(swipe))
        self.at("a player credits practice", lead=0.43)
        self.play(MoveAlongPath(
            ball, CubicBezier(point(-1.46, 0.61), point(-0.95, 2.84),
                             point(2.10, 3.20), point(2.85, 1.31)),
        ), run_time=1.30)
        practice = note(LEFT_CARD, "Practice")
        self.play(ball.animate.shift(1.52 * DOWN), FadeIn(practice, shift=0.20 * RIGHT),
                  run_time=0.50)
        self.at("then blames")
        self.play(FadeOut(ball), court.player.animate.shift(2.69 * RIGHT), run_time=0.60)
        miss = basketball(1.23, 0.61)
        self.add(miss)
        self.play(MoveAlongPath(
            miss, CubicBezier(point(1.23, 0.61), point(1.39, 2.16),
                             point(1.96, 2.50), point(2.49, 1.47)),
        ), run_time=0.91)
        slippery = note(RIGHT_CARD, "Slippery floor", BLUE)
        self.play(MoveAlongPath(
            miss, CubicBezier(point(2.49, 1.47), point(2.36, 1.16),
                             point(1.25, 0.88), point(1.64, -1.26)),
        ), swap(practice, slippery, run_time=0.77), run_time=0.77)
        bias = term("Self-serving bias")
        self.at("that's self serving", lead=-0.10)
        self.play(FadeIn(bias), run_time=0.36)
        trait, context = culture_cards()
        group = term("More group-centered", BLUE)
        self.at("more group centered")
        self.play(FadeOut(VGroup(court, miss, slippery, bias)),
                  run_time=0.49)
        self.play(FadeIn(trait, shift=0.67 * UP), FadeIn(context, shift=0.67 * UP),
                  FadeIn(group), run_time=0.69)
        self.at("often weigh context more")
        self.play(context.animate.scale(1.09).shift(0.24 * UP),
                  run_time=1.17)
        individual = term("More individual-centered", GOLD)
        self.at("than individual centered")
        self.play(swap(group, individual, run_time=0.72),
                  context.animate.scale(1 / 1.09).shift(0.24 * DOWN),
                  trait.animate.shift(0.26 * UP), run_time=0.92)
        self.at("individuals vary widely")
        variation = term("Varies within both")
        first = touch_hand(-0.47, -1.20, angle=-20 * DEGREES, scale=0.62)
        second = touch_hand(0.31, 1.57, color="#AD7C64", angle=PI + 0.25, scale=0.62)
        self.play(swap(individual, variation, run_time=0.62),
                  FadeIn(first, shift=0.25 * UP))
        self.play(first.animate.shift(point(-0.30, -0.22)),
                  trait.animate.shift(point(-0.13, -0.54)),
                  context.animate.shift(point(-0.10, 0.36)), run_time=0.54)
        self.play(FadeOut(first), run_time=0.18)
        self.play(FadeIn(second, shift=0.35 * DOWN), run_time=0.24)
        self.play(second.animate.shift(0.25 * RIGHT),
                  trait.animate.shift(point(0.13, 0.28)),
                  context.animate.shift(point(0.10, -0.36)), run_time=0.52)
        self.play(FadeOut(second), run_time=0.21)
        self.finish()


def attitudes_sheet():
    paper = paper_face(0, SCREEN_Y, 8.65, 4.34, GOLD_PAPER, GOLD)
    ys = (1.87, 0.59, -0.69)
    rows = VGroup(*(
        VGroup(
            slab(7.70, 0.91, 0, y, "#FAE6BC", 0.11),
            Dot(point(-3.35, y), radius=0.10, color="#88682D"),
            T(label, 39, INK, weight=BOLD).move_to(point(-2.97, y), aligned_edge=LEFT),
        )
        for label, y in zip(("Feelings", "Beliefs", "Inclinations"), ys)
    ))
    return paper, rows



def evaluation_subjects():
    person = portrait("#966E34").scale(0.79)
    object_icon = sneaker("#E0C083").scale(0.77)
    bulb = VGroup(
        Circle(radius=0.38, fill_color="#B27D2C", fill_opacity=1, stroke_width=0)
        .move_to(point(0, 0.22)),
        slab(0.45, 0.34, 0, -0.11, "#B27D2C", 0.08),
        slab(0.41, 0.18, 0, -0.30, "#66502B", 0.07),
        rule((0, 0.78), (0, 0.98), "#B27D2C", 4),
        rule((-0.48, 0.57), (-0.64, 0.72), "#B27D2C", 4),
        rule((0.48, 0.57), (0.64, 0.72), "#B27D2C", 4),
    )
    return tuple(
        VGroup(slab(2.00, 2.03, x, 0.17, "#FAE6BC", 0.13), art.move_to(point(x, 0.17)))
        for x, art in zip((-2.58, 0, 2.58), (person, object_icon, bulb))
    )

def clock_face(x, y):
    return VGroup(
        Circle(radius=0.42, color=BLUE_PAPER, stroke_width=3).move_to(point(x, y)),
        rule((x, y + 0.25), (x, y), TEXT, 3),
        rule((x, y), (x + 0.13, y + 0.07), TEXT, 3),
        Dot(point(x, y), radius=0.045, color=TEXT),
    )


def bubble(x, y, w, color):
    tail = shape([(x + w / 2 - 0.31, y - 0.15), (x + w / 2 - 0.08, y - 0.44),
                  (x + w / 2 - 0.55, y - 0.30)], color)
    return VGroup(
        tail, slab(w, 0.62, x, y, color, 0.19),
        rule((x - w / 2 + 0.27, y + 0.09), (x + w / 2 - 0.27, y + 0.09), TEXT, 2.4),
        rule((x - w / 2 + 0.27, y - 0.09), (x + w / 2 - 0.70, y - 0.09), TEXT, 2.4),
    )


def group_chat():
    backdrop = slab(9.17, 4.78, 0, SCREEN_Y, "#334865", 0.09)
    rail = slab(2.83, 4.48, -2.98, SCREEN_Y, "#253750", 0.12)
    clock = clock_face(-2.98, 1.15)
    midnight = fit_text("Past midnight", max_w=2.61, color=TEXT, size=32,
                        min_size=28).move_to(point(-2.98, 0.32))
    chat = VGroup(backdrop, rail, clock, midnight)
    messages = VGroup(
        bubble(0.23, 1.99, 2.46, "#466C86"),
        bubble(2.39, 1.04, 3.1, "#247B86"),
        bubble(0.58, 0.09, 3.27, "#466C86"),
        bubble(2.36, -0.86, 3.15, "#247B86"),
    )
    return chat, messages


class S08Attitudes(SpokenScene):
    def construct(self):
        trait, context = culture_cards()
        variation = term("Varies within both")
        self.add(phone(), trait, context, variation)
        sheet, rows = attitudes_sheet()
        self.at("an attitude is")
        self.play(FadeOut(context, shift=0.58 * UP), FadeOut(variation), run_time=0.38)
        self.play(swap(trait, sheet, run_time=0.60))
        attitude = T("Attitude", 45, INK, weight=BOLD).move_to(point(0, SCREEN_Y))
        self.at("a lasting evaluation")
        self.play(FadeIn(attitude, shift=0.17 * UP), run_time=0.80)
        person, object_icon, idea = evaluation_subjects()
        self.at("of a person")
        self.play(attitude.animate.shift(1.25 * UP), FadeIn(person, shift=0.12 * UP),
                  run_time=0.60)
        self.at("object or idea")
        self.play(FadeIn(object_icon, shift=0.12 * UP), run_time=0.49)
        self.play(FadeIn(idea, shift=0.12 * UP), run_time=0.50)
        self.at("it includes what")
        self.play(FadeOut(VGroup(attitude, person, object_icon, idea)), run_time=0.40)
        self.play(FadeIn(rows, shift=0.20 * UP), run_time=0.74)
        self.at("and are inclined to do")
        self.play(Indicate(rows[2][1], color="#9B702D", scale_factor=1.42), run_time=0.88)
        sleep = note(LEFT_CARD, "I value sleep")
        self.at("you can value sleep")
        self.play(FadeOut(VGroup(sheet, rows)), FadeIn(sleep, shift=0.4 * DOWN),
                  run_time=0.67)
        chat, messages = group_chat()
        hand = touch_hand(3.91, -1.25, color=TEAL)
        self.at("and still scroll")
        self.play(FadeIn(chat), FadeIn(messages, shift=0.21 * UP), run_time=0.64)
        self.play(FadeIn(hand), run_time=0.42)
        self.play(hand.animate.shift(0.65 * UP), run_time=0.66)
        self.at("a lively group chat")
        incoming = bubble(0.55, -0.86, 3.27, "#466C86")
        self.play(FadeOut(messages[0], shift=0.45 * UP),
                  *(m.animate.shift(0.95 * UP) for m in list(messages)[1:]),
                  FadeIn(incoming, shift=0.53 * UP),
                  hand.animate.shift(0.54 * UP), run_time=1.43)
        self.play(FadeOut(hand, shift=0.35 * DOWN), run_time=0.56)
        self.at("that single choice", lead=-0.32)
        self.play(FadeOut(sleep, shift=0.16 * LEFT), run_time=0.50)
        self.finish()


def scrolled_chat():
    chat, messages = group_chat()
    return VGroup(chat, *(m.shift(0.95 * UP) for m in list(messages)[1:]),
                  bubble(0.55, -0.86, 3.27, "#466C86"))


def side_car(color):
    body = shape([(-1.22, -0.18), (-1.23, 0.14), (-0.92, 0.34), (-0.61, 0.72),
                  (0.49, 0.72), (0.87, 0.30), (1.14, 0.18), (1.23, -0.18)],
                 color, "#C6D3DC", 2)
    window = shape([(-0.68, 0.31), (-0.48, 0.59), (0.40, 0.59), (0.65, 0.31)], "#263E52")
    wheels = VGroup(*(Circle(radius=0.23, fill_color=INK, fill_opacity=1,
                            stroke_color="#98ABBA", stroke_width=2).move_to(point(x, -0.17))
                      for x in (-0.72, 0.72)))
    return VGroup(body, window, wheels)


def fuel_icon():
    pump = VGroup(
        slab(0.85, 1.13, -0.14, 0, BLUE, 0.10),
        slab(0.57, 0.30, -0.14, 0.26, "#21384B", 0.045),
        slab(1.05, 0.15, -0.14, -0.51, BLUE_PAPER, 0.045),
    )
    hose = VMobject(color=BLUE_PAPER, stroke_width=5)
    hose.set_points_as_corners([point(0.22, -0.15), point(0.50, -0.37),
                               point(0.62, -0.24), point(0.62, 0.26), point(0.44, 0.43)])
    return VGroup(pump, hose)


def safety_icon():
    shield = shape([(-0.51, 0.45), (0, 0.60), (0.51, 0.45), (0.42, -0.14),
                    (0, -0.57), (-0.42, -0.14)], BLUE)
    check = VGroup(rule((-0.25, 0.02), (-0.04, -0.18), "#233D50", 7),
                   rule((-0.04, -0.18), (0.27, 0.24), "#233D50", 7))
    return VGroup(shield, check)


def car_comparison():
    glass = slab(9.17, 4.78, 0, SCREEN_Y, "#354B60", 0.09)
    bar = slab(8.62, 0.31, 0, 2.63, "#51677B", 0.11)
    lights = VGroup(*(Dot(point(x, 2.63), radius=0.043, color="#ADBCC7")
                      for x in (-4.06, -3.88, -3.70)))
    lanes = VGroup(*(slab(4.14, 2.07, x, 1.34, "#24384B", 0.13) for x in (-2.18, 2.18)))
    cars = VGroup(side_car("#6EA6AD").move_to(point(-2.18, 1.36)),
                  side_car("#BEC5CD").move_to(point(2.18, 1.36)))
    toolbar = slab(8.50, 1.57, 0, -0.68, "#263D53", 0.13)
    fuel = fuel_icon().scale(0.82).move_to(point(-2.18, -0.57))
    safety = safety_icon().scale(0.82).move_to(point(2.18, -0.57))
    plate = VGroup(glass, bar, lights, lanes, cars, toolbar)
    return plate, fuel, safety


def files_on_card():
    face = paper_face(LEFT_CARD, color=BLUE_PAPER, edge=BLUE)
    lines = VGroup(
        T("Fuel data", 28, INK, weight=BOLD).move_to(point(LEFT_CARD, CARD_Y + 0.25)),
        T("Safety ratings", 28, INK, weight=BOLD).move_to(point(LEFT_CARD, CARD_Y - 0.25)),
    )
    return face.add(lines)


def route_bracket(color):
    return VGroup(
        rule((-2.17, -3.22), (2.17, -3.22), color, 2.8),
        rule((-2.17, -3.22), (-2.17, -3.05), color, 2.8),
        rule((2.17, -3.22), (2.17, -3.05), color, 2.8),
    )


def route_name(text, color):
    label = fit_text(text, max_w=4.36, size=32, min_size=28, color=color,
                     max_lines=1).move_to(point(0, -2.80))
    return VGroup(route_bracket(color), label)


def chosen_car(comparison):
    winner = comparison[4][1]
    evaluated = winner.copy().scale(1.46 * 1.29).move_to(point(0, 0.67))
    selection = slab(6.42, 3.13, 0, 0.67, "#776341", 0.24, GOLD, 2.8)
    focus = corners(evaluated, GOLD_PAPER, pad=0.21, length=0.32)
    return winner, evaluated, selection, focus


def central_end():
    comparison, _, _ = car_comparison()
    _, evaluated, selection, focus = chosen_car(comparison)
    comparison.remove(comparison[3], comparison[5], comparison[4])
    comparison.add(selection, evaluated, focus)
    return (comparison, files_on_card(), note(RIGHT_CARD, "Car I'd choose"),
            route_name("Central route", BLUE))


class S09CentralRoute(SpokenScene):
    def construct(self):
        chat = scrolled_chat()
        self.add(phone(), chat)
        comparison, fuel, safety = car_comparison()
        self.at("messages can shift")
        self.play(swap(chat, VGroup(comparison, fuel, safety), run_time=1.26))
        notes = files_on_card()
        self.at("suppose you're buying a car")
        self.play(FadeIn(notes, shift=0.18 * RIGHT), run_time=0.55)
        markings = corners(VGroup(comparison[4]), BLUE, pad=0.16, length=0.18)
        self.play(Create(markings), run_time=0.70)
        self.at("you might compare fuel data")
        hand = touch_hand(-2.00, -1.04)
        self.play(FadeOut(markings), FadeIn(hand), run_time=0.24)
        self.play(fuel.animate.scale(0.50).move_to(point(-5.95, CARD_Y + 0.26)),
                  hand.animate.move_to(point(-6.13, -2.45)), run_time=0.72)
        self.play(FadeOut(fuel), FadeOut(hand), run_time=0.25)
        self.at("and safety ratings")
        hand = touch_hand(2.38, -1.04)
        self.play(FadeIn(hand), run_time=0.18)
        self.play(safety.animate.scale(0.50).move_to(point(-5.96, CARD_Y - 0.14)),
                  hand.animate.move_to(point(-6.13, -2.45)), run_time=0.74)
        self.play(FadeOut(safety), FadeOut(hand), run_time=0.25)
        choice = note(RIGHT_CARD, "Car I'd choose")
        self.at("see which car suits you")
        winner, evaluated, selection, focus = chosen_car(comparison)
        self.play(FadeOut(comparison[5]), run_time=0.55)
        self.at("carefully weighing reasons", lead=0.43)
        selection.set_z_index(1)
        winner.set_z_index(2)
        focus.set_z_index(2)
        self.play(FadeOut(VGroup(comparison[3], comparison[4][0])),
                  FadeIn(selection), Transform(winner, evaluated),
                  FadeIn(route_name("Central route", BLUE)), run_time=0.52)
        self.at("central route to persuasion")
        self.play(Create(focus), FadeIn(choice, shift=0.23 * LEFT), run_time=0.65)
        self.finish()


def sneaker(color="#D9CAEE"):
    upper = shape(
        [(-0.99, -0.13), (-1.10, 0.02), (-0.90, 0.44), (-0.59, 0.57),
         (-0.38, 0.31), (-0.07, 0.32), (0.28, 0.06), (0.62, 0.04),
         (0.98, -0.04), (1.12, -0.26), (0.99, -0.45), (-0.98, -0.45)],
        color, "#372F50", 2.8,
    )
    sole = slab(2.12, 0.19, -0.01, -0.37, "#F3E7EF", 0.08, "#786993", 2)
    seam = rule((-0.79, 0.04), (0.05, -0.01), "#786993", 5)
    laces = VGroup(*(rule((x, 0.26 - i * 0.075), (x + 0.14, 0.12 - i * 0.075),
                         "#55436D", 4) for i, x in enumerate((-0.28, -0.08, 0.11))))
    return VGroup(upper, sole, seam, laces)


def sneaker_ad():
    backdrop = slab(9.17, 4.78, 0, SCREEN_Y, "#493A60", 0.09)
    spotlight = shape([(-2.87, 2.61), (0.85, 2.61), (4.16, -1.48),
                       (-1.36, -1.48)], "#645078")
    platform = shape([(-4.53, -1.75), (-4.53, -1.32), (4.53, -1.32),
                      (4.53, -1.75)], "#332B49")
    dancer = portrait(PURPLE).scale(1.10).move_to(point(-2.10, 1.33))
    back_leg = rule((-2.49, 0.23), (-2.70, -1.20), "#292A44", 20)
    front_leg = VGroup(rule((-1.83, 0.24), (-1.33, -0.42), "#372D54", 20),
                       rule((-1.33, -0.42), (-0.43, -0.94), "#372D54", 20))
    resting_shoe = sneaker().scale(0.56).move_to(point(-2.47, -1.16))
    step = sneaker().scale(0.84).move_to(point(-0.06, -0.94)).rotate(-9 * DEGREES)
    mic = VGroup(rule((-1.03, 0.50), (-0.67, 0.98), "#25283D", 12),
                 Dot(point(-0.66, 1.00), radius=0.13, color="#CED0DE"))
    arm = rule((-1.63, 0.69), (-1.03, 0.51), SKIN, 10)
    backdrop = VGroup(backdrop, spotlight, platform)
    artist = VGroup(back_leg, front_leg, dancer, arm, mic, resting_shoe, step)
    return backdrop, artist, step


def step_forward(scene, artist, step, distance=1.2, run_time=1.36):
    # The whole figure advances, and the leading shoe rolls onto its sole.
    scene.play(artist.animate.shift(distance * RIGHT), run_time=run_time * 0.73)
    scene.play(step.animate.rotate(9 * DEGREES).shift(0.09 * DOWN),
               run_time=run_time * 0.27)


def sneaker_cue(step):
    frame = slab(3.60, 1.97, 2.40, 0.59, "#826B9D", 0.18, PURPLE, 2.7)
    detail = sneaker().scale(1.24).move_to(frame)
    marks = corners(step, PURPLE, pad=0.16, length=0.21)
    return VGroup(frame, detail, marks)


def sneaker_evidence():
    return note(2.40, "Evidence", BLUE, w=3.60, h=0.82, y=2.20)


def ad_end():
    backdrop, artist, step = sneaker_ad()
    artist.shift(1.2 * RIGHT)
    step.rotate(9 * DEGREES).shift(0.09 * DOWN)
    cue = sneaker_cue(step)
    return backdrop, artist, cue, sneaker_evidence()


class S10PeripheralRoute(SpokenScene):
    def construct(self):
        comparison, notes, choice, central = central_end()
        self.add(phone(), comparison, notes, choice, central)
        backdrop, artist, step = sneaker_ad()
        hand = touch_hand(3.76, -1.36, angle=36 * DEGREES)
        self.at("when you're tired")
        self.play(FadeIn(hand), run_time=0.44)
        self.play(hand.animate.shift(2.05 * LEFT), run_time=1.04)
        self.at("lean on a quicker clue")
        self.play(swap(comparison, VGroup(backdrop, artist), run_time=0.85),
                  FadeOut(hand), FadeOut(VGroup(notes, choice, central), run_time=0.38))
        self.at("an ad can make sneakers")
        self.play(artist.animate.shift(0.28 * RIGHT), run_time=0.86)
        self.at("a favorite artist wearing them")
        step_forward(self, artist, step, distance=0.92)
        shoes = note(RIGHT_CARD, "Shoes I like")
        self.play(FadeIn(shoes, shift=0.19 * LEFT), run_time=0.70)
        cue = sneaker_cue(step)
        peripheral = route_name("Peripheral route", PURPLE)
        self.at("letting a surface cue")
        self.play(FadeIn(cue, shift=point(0, 0.24)), run_time=0.96)
        self.at("sway you is", lead=0.12)
        self.play(FadeIn(peripheral, shift=0.21 * RIGHT), run_time=0.45)
        self.at("some ads mix cues")
        evidence = sneaker_evidence()
        self.play(FadeIn(evidence, shift=0.14 * LEFT), FadeOut(peripheral), run_time=0.70)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        shell = phone()
        backdrop, artist, cue, evidence = ad_end()
        shoes = note(RIGHT_CARD, "Shoes I like")
        self.add(shell, backdrop, artist, cue, evidence, shoes)
        panels = TwoPanel("Car comparison", "Sneaker ad", colors=(BLUE, PURPLE),
                          width=8.90, gap=0.30, top=2.10, bottom=-1.30, size=30)
        browser, fuel, safety = car_comparison()
        browser.add(fuel, safety)
        left_thumb = panels.put(browser, "left").scale(0.92).shift(0.30 * UP)
        ad, performer, _ = sneaker_ad()
        right_thumb = panels.put(VGroup(ad, performer), "right").scale(0.92).shift(0.30 * UP)
        self.at("attitude shifts based")
        self.play(FadeOut(VGroup(backdrop, artist, cue, evidence)), run_time=0.30)
        self.play(FadeIn(panels), FadeIn(left_thumb), FadeIn(right_thumb),
                  run_time=0.65)
        car = note(-2.30, "Car I'd choose", w=3.72, h=0.85, y=-2.85)
        shoe = note(2.30, "Shoes I like", w=3.72, h=0.85, y=-2.85)
        self.at("based on careful thinking")
        self.play(swap(shoes, shoe, run_time=0.68), FadeIn(car, shift=0.20 * UP))
        later = T("Later", 30, TEXT, weight=BOLD).move_to(point(0, 2.60))
        schematic = T("schematic", 32, TEXT).move_to(point(2.99, 2.60))
        self.at("tend to last longer")
        self.play(FadeIn(later), FadeIn(schematic), run_time=0.55)
        self.play(shoe.label.animate.set_color("#655336"), run_time=0.99)
        challenged = VGroup(*(T("Challenged", 28, TEXT).move_to(point(x, -0.93))
                              for x in (-2.30, 2.30)))
        self.at("when challenged")
        self.play(FadeIn(challenged), car[1].animate.set_stroke(GOLD, width=4.6),
                  shoe.label.animate.set_color("#796443"), run_time=0.60)
        self.at("pay attention to what catches")
        self.play(FadeOut(VGroup(panels, left_thumb, right_thumb, car, shoe, later,
                                 schematic, challenged)), run_time=0.55)
        road = roadway((0.72, 0.47))
        hole = pothole()
        road_art = VGroup(road, hole)
        self.play(FadeIn(road_art), run_time=1.03)
        self.at("the pothole gives")
        evidence_marks = corners(hole, BLUE, pad=0.17, length=0.21)
        self.play(Create(evidence_marks), run_time=0.46)
        self.at("evidence about the swerve")
        self.play(MoveAlongPath(
            road.car,
            CubicBezier(point(0.72, 0.47), point(0.60, -0.05),
                        point(-1.41, -0.21), point(*SWERVED)),
        ), run_time=1.31)
        self.play(FadeOut(evidence_marks), run_time=0.56)
        right_ad, performer, shoe_step = sneaker_ad()
        right_art = VGroup(right_ad, performer).scale(0.46).move_to(point(2.27, SCREEN_Y))
        self.at("the artist can make")
        self.play(road_art.animate.scale(0.494).move_to(point(-2.22, SCREEN_Y)),
                  FadeIn(right_art, shift=0.16 * LEFT), run_time=0.72)
        step_forward(self, performer, shoe_step, distance=0.50, run_time=0.93)
        shoe_mark = corners(shoe_step, PURPLE, pad=0.08, length=0.13)
        self.play(Create(shoe_mark), run_time=0.64)
        self.at("at a glance")
        self.play(FadeOut(VGroup(road_art, right_art, shoe_mark)), run_time=0.62)
        self.finish()


class S12End(EndCard):
    LINE = "The clues you notice shape explanations and attitudes."
