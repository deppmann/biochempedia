"""A rainy campus curb and its verge, drawn as one flat landscape.

GOLD follows the focal person or animal, BLUE the setting and other actors,
TEAL a social tie or benefit, and CORAL a cost or bodily arousal.
Deep blue-grays are surfaces and shadows; TEXT is neutral narration labeling.
"""

import os

from bp_parts import *
from bp_style import EndCard

CORAL = RED
NIGHT = "#182939"
ROAD = "#202C3A"
GLASS = "#345873"
SLATE = "#426A84"
CURB = "#718497"
WALL = "#28445A"
PAVEMENT = "#425365"
HAIR = "#202A38"
VERGE = "#264950"
LEAF = "#356260"
SKIN = "#F0C1A0"
SOIL = "#1E353D"
QUESTION = "Which motive favors stopping?"
LESSON_TITLE = "Interpersonal Behavior, Self-Presentation and Social Biology"


def pt(x, y):
    return np.array([x, y, 0.0])


def shape(start, *segments, color, outline=None, width=2, closed=True, opacity=1):
    """Draw a filled silhouette from line endpoints and cubic Bézier segments."""
    art = VMobject()
    art.start_new_path(pt(*start))
    for segment in segments:
        if len(segment) == 2:
            art.add_line_to(pt(*segment))
        else:
            art.add_cubic_bezier_curve_to(*(pt(*segment[i:i + 2]) for i in (0, 2, 4)))
    if closed:
        art.close_path()
        art.set_fill(color, opacity)
    art.set_stroke(outline or color, width if outline or not closed else 0)
    art.set_cap_style(CapStyleType.ROUND)
    art.joint_type = LineJointType.ROUND
    return art


def oval(x, y, w, h, color):
    return Ellipse(width=w, height=h, stroke_width=0, fill_color=color, fill_opacity=1).move_to(pt(x, y))


def stroke(a, b, color, width=3):
    return Line(pt(*a), pt(*b), color=color, stroke_width=width).set_cap_style(CapStyleType.ROUND)


def heading(text, color=TEXT, x=0, y=3.05):
    return fit_text(text, max_w=11.0, size=34, min_size=28, color=color).move_to(pt(x, y))


def cost_tag(text, x=0, y=3.04):
    return boxed_label(text, CORAL, size=30, fill_opacity=0.13).move_to(pt(x, y))


def schematic():
    return scope_tag("Schematic", size=28, color=TEXT)


def door():
    """Blue glass campus entry, shared by the curb and the reciprocal encounters."""
    panel = shape((-0.95, -0.69), (5.45, -0.69), (5.45, 2.33), (-0.95, 2.33),
                  color=GLASS, outline=CURB, width=3)
    panes = VGroup(
        shape((-0.8, -0.58), (1.28, -0.58), (1.28, 2.20), (-0.8, 2.20), color="#20374F"),
        shape((1.38, -0.58), (3.50, -0.58), (3.50, 2.20), (1.38, 2.20), color="#38627A"),
        shape((3.61, -0.58), (5.30, -0.58), (5.30, 2.20), (3.61, 2.20), color=SLATE),
    )
    posts = VGroup(*(stroke((x, -0.67), (x, 2.30), CURB, 4) for x in (1.33, 3.56)))
    handles = VGroup(stroke((1.68, 0.45), (1.68, 0.92), BLUE, 5),
                     stroke((3.26, 0.45), (3.26, 0.92), BLUE, 5))
    canopy = shape((-1.2, 2.30), (5.7, 2.30), (5.45, 2.62), (-0.95, 2.62), color=SLATE)
    return VGroup(panel, panes, posts, handles, canopy)


def street():
    """Campus wall, glass entry, curb, verge and the open lane."""
    wall = shape((-6.78, -0.85), (6.78, -0.85), (6.78, 2.62), (-6.78, 2.62), color=WALL)
    sidewalk = shape((-6.78, -1.67), (6.78, -1.67), (6.78, -0.69), (-6.78, -0.69), color=PAVEMENT)
    road = shape((-6.78, -3.78), (6.78, -3.78), (6.78, -1.66), (-6.78, -1.66), color=ROAD)
    edge = stroke((-6.75, -1.66), (6.75, -1.66), CURB, 5)
    lane = VGroup(*(stroke((x, -3.34), (x + 1.55, -3.34), CURB, 3) for x in (-5.8, -1.2, 3.4)))
    entry = door()
    world = VGroup(wall, sidewalk, road, entry, edge, lane)
    world.entry = entry
    return world


def rain_on_glass():
    positions = [(-1.9, 2.02), (-1.3, 1.56), (-0.7, 2.09), (0.2, 1.78),
                 (0.8, 2.12), (1.5, 1.69), (2.2, 2.06), (3.1, 1.85),
                 (3.8, 2.14), (4.5, 1.54), (5.2, 1.92), (5.8, 2.11)]
    return VGroup(*(stroke((x, y), (x - 0.22, y - 0.49), BLUE, 3.8).set_opacity(0.65)
                    for x, y in positions))


def hatchback(x, ground, scale=1, color=BLUE, signal=False):
    body = shape((-2.70, 0.46), (-2.72, 0.88, -2.62, 1.32, -2.48, 1.46),
                 (-1.89, 2.04), (-1.62, 2.28, -1.39, 2.33, -1.04, 2.33), (0.62, 2.33),
                 (1.10, 2.33, 1.32, 2.10, 1.78, 1.48), (2.43, 1.29),
                 (2.74, 1.19, 2.78, 0.86, 2.75, 0.45), (2.57, 0.32), (-2.55, 0.32),
                 color=color, outline=TEXT, width=2)
    rear_glass = shape((-2.27, 1.51), (-1.78, 2.02), (-1.46, 2.15, -1.24, 2.15, -0.82, 2.15),
                       (-0.67, 2.15), (-0.67, 1.51), color=GLASS)
    front_glass = shape((-0.49, 1.51), (-0.49, 2.15), (0.60, 2.15),
                        (0.94, 2.15, 1.12, 1.91, 1.50, 1.51), color=GLASS)
    sill = stroke((-2.39, 0.62), (2.46, 0.62), SLATE, 3)
    handle = stroke((0.02, 1.28), (0.39, 1.28), ROAD, 4)
    light = shape((-2.66, 0.96), (-2.36, 0.96), (-2.36, 1.20), (-2.60, 1.20),
                    color=CORAL if signal else SLATE)
    headlight = shape((2.40, 0.94), (2.75, 0.94), (2.64, 1.12), (2.38, 1.15), color=TEXT)
    wheels = VGroup()
    for wheel_x in (-1.65, 1.64):
        wheels.add(VGroup(oval(wheel_x, 0.48, 0.96, 0.96, BG),
                          oval(wheel_x, 0.48, 0.54, 0.54, CURB),
                          oval(wheel_x, 0.48, 0.20, 0.20, SLATE)))
    car = VGroup(body, rear_glass, front_glass, sill, handle, light, headlight, wheels)
    car.scale(scale, about_point=ORIGIN).shift(pt(x, ground))
    car.front_glass = front_glass
    car.wheels = wheels
    return car


def coat_pose(pose):
    """Profile of a hooded pedestrian; hands and coat move together on contact."""
    lean, reach, hands_y, step = {
        "stand": (0.0, 0.46, 1.35, 0.02),
        "cold": (0.26, 0.67, 1.92, 0.12),
        "look": (0.28, 0.59, 1.45, 0.11),
        "walk": (0.19, 0.78, 1.42, 0.37),
        "reach": (0.37, 1.19, 1.63, 0.34),
        "push": (0.61, 1.51, 1.16, 0.47),
        "drive": (0.83, 1.51, 1.16, 0.56),
        "receive": (0.13, 1.01, 1.49, 0.13),
    }[pose]
    return lean, reach, hands_y, step


def pedestrian(x, ground, color, pose="stand", scale=1.0, facing=1):
    lean, reach, hands_y, step = coat_pose(pose)
    hip = pt(-0.08, 1.03)
    layers = VGroup()
    for foot_x, shade in ((-0.22 - step, SLATE), (0.30 + step, CURB)):
        layers.add(Line(hip, pt(foot_x, 0.14), color=shade, stroke_width=18)
                   .set_cap_style(CapStyleType.ROUND))
        layers.add(oval(foot_x + 0.06, 0.13, 0.43, 0.20, NIGHT))
    layers.add(shape((-0.52, 1.01), (-0.43, 1.49, lean - 0.39, 1.82, lean - 0.23, 1.97),
                     (lean + 0.23, 1.99), (lean + 0.31, 1.68, 0.42, 1.36, 0.42, 1.07),
                     (0.14, 0.98, -0.25, 0.94, -0.52, 1.01), color=color))
    layers.add(shape((lean + 0.01, 1.83), (lean + 0.13, 1.60), (0.15, 1.20), (0.09, 1.10),
                     color=TEXT, width=2, closed=False))
    layers.add(oval(lean + 0.06, 2.11, 0.90, 0.97, color),
               oval(lean + 0.26, 2.09, 0.47, 0.64, SKIN),
               oval(lean + 0.40, 2.19, 0.074, 0.082, NIGHT))
    sleeve = interpolate_color(ManimColor(color), ManimColor(BG), 0.28)
    layers.add(shape((lean + 0.12, 1.76), (reach - 0.26, hands_y - 0.14),
                     (reach, hands_y), color=sleeve, width=15, closed=False),
               oval(reach, hands_y, 0.26, 0.22, SKIN))
    if facing == -1:
        layers.flip(about_point=ORIGIN)
    return layers.scale(scale, about_point=ORIGIN).shift(pt(x, ground))


def driver_at_wheel(pose="watch"):
    """Large foreground view through the same commuter's wet windshield."""
    lean, shoulder_y, grip_x, mouth_height = {
        "watch": (0.0, -0.35, -2.01, 0.07),
        "tense": (0.24, -0.05, -1.90, 0.12),
        "alert": (0.35, 0.30, -1.83, 0.12),
        "shout": (0.54, 0.08, -1.86, 0.38),
        "decide": (0.05, -0.44, -2.22, 0.07),
    }[pose]
    hood = oval(-4.53 + lean, 0.99, 2.24, 2.7, GOLD)
    face = shape((-4.69 + lean, 0.01), (-4.88 + lean, 1.49, -4.28 + lean, 2.06, -3.77 + lean, 1.86),
                 (-3.46 + lean, 1.49), (-3.41 + lean, 1.25), (-3.11 + lean, 1.02),
                 (-3.39 + lean, 0.86), (-3.48 + lean, 0.46, -3.71 + lean, 0.30, -4.03 + lean, 0.29),
                 (-4.11 + lean, 0.01), color=SKIN)
    torso = shape((-6.62, -2.69), (-6.48, -0.92, -5.75, shoulder_y + 0.04, -5.15, shoulder_y + 0.13),
                  (-4.41, shoulder_y + 0.25, -3.65, shoulder_y, -3.02, -1.02),
                  (-2.86, -2.72), color=GOLD)
    seam = shape((-5.15, shoulder_y), (-4.36, -0.48), (-3.91, -2.42), color=TEXT, width=3, closed=False)
    arm = shape((-4.75, -0.96), (-3.49, -1.67), (grip_x - 0.06, -0.91),
                color=GOLD, outline="#A97B32", width=26, closed=False)
    wheel = VGroup(oval(-1.57, -1.42, 1.30, 1.79, CURB), oval(-1.57, -1.42, 0.98, 1.45, NIGHT),
                   stroke((-1.99, -1.46), (-1.17, -1.46), CURB, 7),
                   stroke((-1.57, -1.47), (-1.57, -2.13), CURB, 7))
    hand = oval(grip_x, -0.91, 0.40, 0.28, SKIN)
    brow = stroke((-3.97 + lean, 1.47), (-3.63 + lean, 1.42 - (0.12 if pose in ("tense", "alert", "shout") else 0)), NIGHT, 3)
    eye = oval(-3.69 + lean, 1.32, 0.11, 0.09, NIGHT)
    mouth = oval(-3.51 + lean, 0.73, 0.19, mouth_height, NIGHT)
    hair = shape((-4.67 + lean, 1.27), (-4.71 + lean, 1.62, -4.37 + lean, 2.02, -3.80 + lean, 1.90),
                 (-3.68 + lean, 1.74), (-4.10 + lean, 1.72, -4.30 + lean, 1.37, -4.67 + lean, 1.27),
                 color=HAIR)
    return VGroup(torso, seam, hood, face, hair, eye, brow, mouth, arm, wheel, hand)


def cockpit(pose="watch", parked=True, slow_x=3.9):
    landscape = street()
    stranded = hatchback(3.54, -1.59, 0.86)
    stranger = pedestrian(0.27, -1.55, BLUE, "cold", 0.95)
    scenery = VGroup(stranded, stranger) if parked else VGroup(hatchback(slow_x, -1.62, 0.86, signal=True))
    dash = shape((-6.78, -3.77), (6.78, -3.77), (6.78, -2.23),
                 (3.93, -2.09), (-0.82, -2.18), (-6.78, -2.78), color=NIGHT)
    dash_edge = shape((-6.73, -2.79), (-0.85, -2.19), (4.17, -2.11), (6.74, -2.23),
                      color=CURB, width=4, closed=False)
    frame = shape((-6.78, 2.38), (-6.78, 2.65), (-2.89, 2.65), (-1.42, 2.57), (-2.74, 2.38),
                  color=SLATE)
    rain = rain_on_glass()
    driver = driver_at_wheel(pose)
    return landscape, scenery, VGroup(dash, dash_edge, frame), rain, driver


def lane_arrow():
    return Arrow(pt(0.24, -2.96), pt(5.90, -2.96), buff=0, color=BLUE,
                 stroke_width=13, tip_length=0.35)


def prediction_scene():
    world, scenery, trim, rain, driver = cockpit("decide")
    question = question_card(QUESTION, y=3.10, size=36, max_w=10.8)
    question.set_x(0.9)
    return VGroup(world, scenery, trim, rain, driver), question


def help_scene(progress=0, pose="push", looking=False):
    world = street()
    car_x, ground = 2.64 + progress, -2.30
    car = hatchback(car_x, ground, 1.05)
    helper = pedestrian(-2.0 + progress, ground, GOLD, pose, 1.25)
    stranger = pedestrian(-0.53 + progress, -1.42, BLUE, "cold", 0.79)
    if looking:
        stranger = driver_in_window(car, True)
    return world, car, stranger, helper


def driver_in_window(car, glances_back=False):
    x, y, _ = car.front_glass.get_center()
    return VGroup(oval(x - 0.12, y - 0.20, 0.66, 0.34, BLUE),
                  oval(x - 0.13 if glances_back else x + 0.02, y + 0.06, 0.42, 0.48, BLUE),
                  oval(x - 0.27 if glances_back else x + 0.19, y + 0.04, 0.21, 0.34, SKIN))


def tie(a, b, bend=0.28):
    return ArcBetweenPoints(pt(*a), pt(*b), angle=bend, color=TEAL, stroke_width=6)


class S00Rain(SpokenScene):
    def construct(self):
        world, parked, trim, rain, driver = cockpit()
        self.add(world, parked, trim, rain, driver)
        self.at("Settings shape")
        self.play(rain.animate.shift(DOWN * 0.95 + LEFT * 0.40),
                  Transform(parked[1], pedestrian(0.04, -1.55, BLUE, "cold", 0.95)),
                  Transform(driver, driver_at_wheel("decide")), run_time=2.95, rate_func=linear)
        self.at("Why help")
        self.play(Transform(parked[1], pedestrian(0.27, -1.55, BLUE, "look", 0.95)), run_time=1.65)
        self.at("A commuter snaps")
        slow = hatchback(3.05, -1.62, 0.86, signal=True)
        self.play(FadeOut(parked), FadeOut(rain), run_time=0.30)
        self.play(FadeIn(slow), Transform(driver, driver_at_wheel("shout")), run_time=0.60)
        self.play(slow.animate.shift(RIGHT * 0.55), run_time=0.85)
        self.at("then sees")
        self.play(FadeOut(slow), run_time=0.38)
        later = cockpit("watch")
        self.play(FadeIn(later[1]), FadeIn(later[3]), Transform(driver, later[4]), run_time=1.65)
        self.at("Stopping to push")
        self.remove(later[1], later[3], trim, driver)
        car = hatchback(1.9, -2.30, 1.05)
        commuter = hatchback(-4.36, -2.93, 0.76, color=GOLD)
        person = pedestrian(-1.55, -1.40, BLUE, "cold", 0.86)
        self.add(car, commuter, person)
        self.play(commuter.animate.shift(RIGHT * 1.0 + UP * 0.27), run_time=2.4)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = "Cost, Conflict and Cooperation"

    def construct(self):
        world = street()
        stalled = hatchback(1.9, -2.30, 1.05)
        commuter = hatchback(-3.36, -2.66, 0.76, color=GOLD)
        stranger = pedestrian(-1.55, -1.40, BLUE, "cold", 0.86)
        gx, gy, _ = commuter.front_glass.get_center()
        droplets = VGroup(*(stroke((gx + dx, gy + 0.15), (gx + dx - 0.06, gy + 0.04), TEXT, 2)
                            for dx in (-0.28, -0.08, 0.12, 0.32)))
        self.add(world, stalled, stranger, commuter, droplets)
        shade = shape((-6.76, 0.96), (6.76, 0.96), (6.76, 3.78), (-6.76, 3.78), color=BG, opacity=0.98)
        # The upper title area clears the doorway entirely before the type appears.
        self.add(shade)
        title = T(self.TITLE, size=50, font=TITLE_FONT).move_to(pt(0, 2.54))
        lesson = fit_text(self.LESSON, max_w=12, size=28, min_size=28).move_to(pt(0, 1.58))
        rule = stroke((-1.15, 1.12), (1.15, 1.12), GOLD, 4)
        self.play(FadeIn(title), FadeIn(lesson), GrowFromCenter(rule),
                  commuter.animate.shift(RIGHT * 0.43 + UP * 0.19),
                  droplets.animate.shift(RIGHT * 0.40 + UP * 0.10), run_time=1.05)
        self.play(FadeOut(droplets, shift=DOWN * 0.11 + LEFT * 0.04), run_time=0.95)


class S02Arousal(SpokenScene):
    def construct(self):
        world, traffic, trim, rain, driver = cockpit(parked=False, slow_x=3.4)
        self.add(world, traffic, trim, rain, driver)
        self.at("The slow driver")
        self.play(traffic.animate.shift(RIGHT * 0.50), run_time=2.6, rate_func=rush_from)
        self.at("Frustration can")
        self.play(Transform(driver, driver_at_wheel("tense")), run_time=2.12)
        self.at("making aggression")
        tension = VGroup(
            ArcBetweenPoints(pt(-6.43, -0.20), pt(-5.69, 0.13), angle=-0.57, color=CORAL, stroke_width=10),
            ArcBetweenPoints(pt(-6.56, 0.14), pt(-5.74, 0.53), angle=-0.57, color=CORAL, stroke_width=8),
            ArcBetweenPoints(pt(-2.56, -1.08), pt(-2.19, -0.56), angle=-0.60, color=CORAL, stroke_width=8),
        )
        self.play(LaggedStart(*(Create(mark) for mark in tension), lag_ratio=0.26), run_time=2.35)
        self.at("That alert state")
        self.play(Transform(driver, driver_at_wheel("alert")), run_time=1.01)
        self.at("called arousal")
        arousal = heading("Arousal", CORAL, x=-3.74)
        self.play(FadeIn(arousal), tension.animate.set_stroke(width=13), run_time=1.32)
        self.at("that venting")
        shout_marks = VGroup(
            stroke((-2.49, 0.93), (-2.08, 1.16), CORAL, 6),
            stroke((-2.43, 0.73), (-1.94, 0.73), CORAL, 7),
            stroke((-2.49, 0.52), (-2.08, 0.30), CORAL, 6),
        )
        self.play(Transform(driver, driver_at_wheel("shout")),
                  *(Create(mark) for mark in shout_marks), run_time=0.46)
        # The shout ends, but the tension in the shoulders and grip stays.
        self.play(Transform(driver, driver_at_wheel("alert")), FadeOut(shout_marks), run_time=0.76)
        self.at("Across studies")
        evidence = heading("Across studies", x=1.83)
        self.play(FadeOut(arousal), FadeIn(evidence), run_time=0.75)
        self.at("arousal raising activities", lead=0.35)
        result = boxed_label("No overall benefit", CORAL, size=38, fill_opacity=0.24).move_to(pt(1.7, -2.70))
        self.play(FadeIn(result), run_time=0.45)
        self.at("for anger")
        measured = heading("Anger and aggression", x=1.7, y=-3.43)
        self.play(FadeIn(measured), run_time=0.55)
        self.finish()


class S03PredictHelping(SpokenScene):
    def construct(self):
        view, question = prediction_scene()
        world, scenery, trim, rain, driver = view
        # Preserve the same front seat while the stalled hatchback returns to view.
        self.add(world, scenery, trim, rain, driver)
        self.at("Seeing someone suffer")
        self.play(Transform(scenery[1], pedestrian(0.50, -1.55, BLUE, "reach", 0.95)), run_time=2.5,
                  rate_func=linear)
        self.at("Imagine the commuter")
        exit_path = lane_arrow()
        self.play(FadeIn(exit_path, shift=RIGHT * 0.38), run_time=0.72)
        self.at("can drive on")
        self.play(exit_path.animate.set_stroke(width=16), run_time=0.75)
        self.at("avoid seeing")
        self.play(Transform(scenery[1], pedestrian(0.27, -1.55, BLUE, "push", 0.95)), run_time=1.63)
        self.at("One reason to help")
        concern = boxed_label("Concern", TEAL, size=34).move_to(pt(2.43, 3.10))
        self.play(FadeIn(concern), Transform(driver, driver_at_wheel("watch")),
                  Transform(scenery[1], pedestrian(0.40, -1.55, BLUE, "push", 0.95)), run_time=1.80)
        self.at("Another is to ease")
        distress = boxed_label("Ease own distress", CORAL, size=34).move_to(pt(-2.52, 3.10))
        self.play(FadeIn(distress), Transform(driver, driver_at_wheel("decide")), run_time=1.55)
        self.at("Which motive could")
        still = pedestrian(0.27, -1.55, BLUE, "cold", 0.95)
        self.play(FadeOut(VGroup(concern, distress)), Transform(scenery[1], still), run_time=0.64)
        self.play(FadeIn(question), run_time=0.46)
        self.at("leaving is easy")
        self.play(FadeOut(exit_path, shift=RIGHT * 0.52), run_time=1.10)
        self.finish()


class S04Think(Scene):
    def construct(self):
        self.add(*prediction_scene())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S05Empathy(SpokenScene):
    def construct(self):
        view, question = prediction_scene()
        street_world, parked, trim, rain, driver = view
        self.add(street_world, parked, trim, rain, driver, question)
        self.at("Driving away")
        exit_label = heading("Easy exit", BLUE, x=0.9)
        self.play(swap(question, exit_label, run_time=0.5))
        route = lane_arrow()
        self.play(GrowArrow(route), run_time=0.43, rate_func=linear)
        self.at("ease the commuter's", lead=0.58)
        distress = boxed_label("Ease own distress", CORAL, size=34).move_to(pt(-2.52, 3.10))
        self.play(FadeIn(distress), run_time=0.27)
        self.at("In experiments")
        self.play(FadeOut(exit_label), FadeOut(route), run_time=0.46)
        self.at("people who felt", lead=0.55)
        self.remove(parked, trim, rain, driver, distress)
        _, car, stranger, _ = help_scene()
        commuter = pedestrian(-4.25, -2.30, GOLD, "stand", 1.25)
        self.add(car, stranger, commuter)
        self.play(Transform(commuter, pedestrian(-3.05, -2.30, GOLD, "walk", 1.25)), run_time=1.65)
        self.at("often helped")
        self.play(Transform(commuter, pedestrian(-2.35, -2.30, GOLD, "reach", 1.25)), run_time=1.85)
        self.at("supports an empathy")
        self.play(Transform(commuter, pedestrian(-2.0, -2.30, GOLD, "push", 1.25)), run_time=1.4)
        self.play(Transform(commuter, pedestrian(-1.60, -2.30, GOLD, "drive", 1.25)),
                  car.animate.shift(RIGHT * 0.40),
                  Transform(stranger, pedestrian(0.13, -1.42, BLUE, "look", 0.79)), run_time=2.32)
        self.at("motivate altruism")
        connection = tie((-0.72, 1.14), (0.22, 0.89), -0.70).set_stroke(width=9)
        self.play(Create(connection), run_time=1.6)
        self.at("personal cost")
        tag = cost_tag("Time and discomfort", x=-3.9, y=1.02)
        self.play(FadeIn(tag), run_time=0.65)
        cabin = driver_in_window(car, True)
        self.play(FadeOut(stranger), FadeOut(connection), run_time=0.40)
        self.play(FadeIn(cabin), run_time=0.45)
        self.play(VGroup(car, cabin, commuter).animate.shift(RIGHT * 0.30), run_time=1.95)
        self.finish()


def verge():
    """The planted strip below the curb, at the animals' scale."""
    skyline = shape((-6.78, -1.90), (6.78, -1.90), (6.78, 1.96), (-6.78, 1.96), color=NIGHT)
    pavement = shape((-6.78, 0.94), (6.78, 0.94), (6.78, 1.57), (-6.78, 1.57), color=ROAD)
    shoulder = shape((-6.78, 0.70), (6.78, 0.70), (6.78, 0.94), (-6.78, 0.94), color=CURB)
    lawn = shape((-6.78, -3.78), (6.78, -3.78), (6.78, 0.70), (-6.78, 0.70), color=VERGE)
    bank = shape((-6.78, -3.78), (6.78, -3.78), (6.78, -2.71),
                 (4.31, -2.21, 2.39, -2.71, 0.39, -2.52),
                 (-2.37, -2.25, -3.70, -2.90, -6.78, -2.43), color=SOIL)
    grasses = VGroup()
    for x, y in [(-6.1, -2.35), (-4.35, -2.78), (-0.25, -2.73), (2.18, -2.97), (5.65, -2.62)]:
        grasses.add(shape((x, y), (x - 0.31, y + 0.58), (x + 0.04, y + 0.29),
                          (x + 0.25, y + 0.55), (x + 0.15, y), color=LEAF))
    return VGroup(skyline, pavement, shoulder, lawn, bank, grasses)


def squirrel(x, ground, color, pose="alert", scale=1, facing=1):
    """Ground-squirrel silhouette with the same landmarks in each pose."""
    rise, reach, lip, tail_tip = {
        "rest": (0.0, 0.00, 0.10, 0.00),
        "alert": (0.36, 0.02, 0.06, 0.17),
        "call": (0.47, 0.09, 0.28, 0.25),
        "low": (-0.32, 0.35, 0.05, -0.35),
        "display": (0.57, 0.34, 0.16, 0.52),
        "care": (-0.28, 0.38, 0.06, -0.13),
    }[pose]
    dark = interpolate_color(ManimColor(color), ManimColor(NIGHT), 0.43)
    shade = interpolate_color(ManimColor(color), ManimColor(TEXT), 0.34)
    tail = shape((-0.49, 0.38), (-1.43, 0.61, -1.92, 1.14, -1.72, 1.84 + tail_tip),
                 (-1.63, 2.16 + tail_tip, -1.90, 2.32 + tail_tip, -1.98, 2.36 + tail_tip),
                 (-1.28, 2.55 + tail_tip, -0.96, 2.13 + tail_tip, -1.01, 1.65 + tail_tip),
                 (-1.09, 1.15, -0.85, 0.70, -0.26, 0.75), color=dark)
    body = shape((-0.60, 0.24), (-1.02, 0.39, -0.93, 0.91, -0.58, 1.03),
                 (-0.34, 1.09, -0.29, 1.33 + rise, 0.07 + reach, 1.52 + rise),
                 (0.53 + reach, 1.46 + rise, 0.53, 1.00, 0.53, 0.76),
                 (0.82, 0.51, 0.57, 0.33, 0.12, 0.23), color=color)
    chest = shape((0.31 + reach, 1.57 + rise), (0.64 + reach, 1.36 + rise, 0.72, 1.05, 0.60, 0.81),
                  (0.53, 0.68, 0.14, 0.48, 0.03, 0.55), (0.40, 0.91, 0.17, 1.28, 0.31 + reach, 1.57 + rise),
                  color=shade)
    head = shape((-0.08 + reach, 1.43 + rise), (-0.28 + reach, 1.65 + rise, -0.07 + reach, 1.94 + rise, 0.29 + reach, 1.96 + rise),
                 (0.66 + reach, 1.99 + rise, 0.69 + reach, 1.69 + rise, 0.91 + reach, 1.65 + rise),
                 (1.05 + reach, 1.59 + rise, 0.94 + reach, 1.47 + rise, 0.78 + reach, 1.43 + rise),
                 (0.49 + reach, 1.31 + rise, 0.20 + reach, 1.28 + rise, -0.08 + reach, 1.43 + rise),
                 color=color)
    ear = VGroup(oval(0.06 + reach, 1.90 + rise, 0.36, 0.42, dark),
                 oval(0.08 + reach, 1.94 + rise, 0.17, 0.22, shade))
    nose = oval(0.94 + reach, 1.60 + rise, 0.15, 0.11, NIGHT)
    eye = oval(0.51 + reach, 1.72 + rise, 0.13, 0.13, NIGHT)
    mouth = oval(0.83 + reach, 1.48 + rise, 0.19, lip, NIGHT)
    paws = VGroup(oval(-0.16, 0.18, 0.93, 0.28, dark), oval(0.59, 0.37 + 0.60 * rise, 0.67, 0.25, color))
    animal = VGroup(tail, body, chest, paws, ear, head, eye, nose, mouth)
    if facing == -1:
        animal.flip(about_point=ORIGIN)
    return animal.scale(scale, about_point=ORIGIN).shift(pt(x, ground))


def kin_pair(caller="alert", sibling="rest"):
    return (squirrel(-3.29, -2.28, GOLD, caller, 1.16),
            squirrel(3.29, -2.28, TEAL, sibling, 1.16, facing=-1))


def hawk_shadow(x, y, scale=1):
    return shape((-2.00, 0.12), (-0.93, 0.60, -0.52, 0.35, -0.24, 0.08),
                 (0.05, 0.44), (0.33, 0.08),
                 (0.91, 0.54, 1.46, 0.35, 2.0, 0.03), (1.37, -0.02), (0.83, -0.25),
                 (0.39, -0.31), (0.07, -0.65), (-0.22, -0.31), (-0.90, -0.23), (-1.45, -0.03),
                 color=BG, opacity=0.75).scale(scale, about_point=ORIGIN).shift(pt(x, y))


class S06KinSelection(SpokenScene):
    def construct(self):
        land = verge()
        caller, sibling = kin_pair("rest", "rest")
        self.add(land, caller, sibling, schematic())
        self.at("To explain conflict")
        shadow = hawk_shadow(-3.2, 1.86)
        self.play(FadeIn(shadow), Transform(caller, kin_pair("alert")[0]), run_time=1.17)
        self.play(shadow.animate.shift(RIGHT * 4.8), run_time=1.47)
        self.at("ask what the action")
        risk = cost_tag("Cost", x=-3.35)
        self.play(FadeOut(shadow), FadeIn(risk), Transform(caller, kin_pair("call")[0]), run_time=0.95)
        self.at("who benefits")
        benefit = heading("Benefit", TEAL, x=3.30)
        self.play(Transform(sibling, kin_pair("call", "alert")[1]), FadeIn(benefit), run_time=1.23)
        self.at("Inclusive fitness counts")
        fitness = heading("Inclusive fitness")
        self.play(FadeOut(VGroup(risk, benefit)), run_time=0.35)
        self.play(FadeIn(fitness), run_time=0.55)
        self.at("your offspring")
        young_left = squirrel(-1.07, -2.67, GOLD, "rest", 0.61)
        self.play(FadeIn(young_left, shift=UP * 0.25), Transform(caller, kin_pair()[0]), run_time=0.8)
        self.at("the extra offspring")
        young_right = squirrel(1.01, -2.67, TEAL, "rest", 0.61, facing=-1)
        self.play(FadeIn(young_right, shift=UP * 0.25), run_time=1.48)
        self.at("weighted by relatedness")
        weighting = heading("Weighted by relatedness", y=2.15)
        self.play(FadeIn(weighting), run_time=1.35)
        self.at("Relatedness is the chance")
        self.play(FadeOut(VGroup(fitness, weighting, young_left, young_right)), run_time=0.46)
        ancestor = heading("Shared ancestor", x=0.0, y=3.12)
        marker = oval(0, 2.13, 0.49, 0.49, TEXT)
        left_end, right_end = pt(-3.29, 0.99), pt(3.29, 0.99)
        left = Line(pt(-0.26, 1.96), left_end, color=GOLD, stroke_width=4)
        right = Line(pt(0.26, 1.96), right_end, color=TEAL, stroke_width=4)
        self.play(FadeIn(marker), Create(left), Create(right), run_time=1.20)
        self.at("sharing a gene version")
        copies = VGroup(oval(-0.29, 1.95, 0.26, 0.26, TEXT), oval(0.29, 1.95, 0.26, 0.26, TEXT))
        self.add(copies)
        self.play(MoveAlongPath(copies[0], left), MoveAlongPath(copies[1], right), run_time=1.55)
        self.at("common ancestry")
        self.play(FadeIn(ancestor), run_time=0.55)
        self.finish()


class S07Hamilton(SpokenScene):
    def construct(self):
        equation_y = 2.42
        caller, sibling = kin_pair()
        self.add(verge(), caller, sibling)
        self.at("Hamilton's rule")
        title = heading("Hamilton’s rule")
        self.play(Transform(caller, kin_pair("call")[0]), FadeIn(title), run_time=1.6)
        self.at("selection favors helping")
        self.play(Transform(sibling, kin_pair("call", "alert")[1]), run_time=1.25)
        self.at("relatedness times", lead=0.55)
        relation = T("Relatedness", 36, TEXT)
        multiply = T("×", 38, TEXT)
        benefit = T("benefit", 36, TEAL)
        greater = T(">", 38, TEXT)
        cost = T("cost", 36, CORAL)
        formula = VGroup(relation, multiply, benefit, greater, cost).arrange(RIGHT, buff=0.26).move_to(pt(0, equation_y))
        self.play(FadeIn(relation), run_time=0.45)
        self.at("times benefit")
        self.play(FadeIn(multiply), FadeIn(benefit), run_time=0.50)
        self.at("exceeds the cost")
        self.play(FadeIn(greater), FadeIn(cost), run_time=0.59)
        self.at("In a made")
        example = heading("Schematic example")
        self.play(swap(title, example, run_time=0.7))
        self.at("an alarm call")
        self.play(FadeOut(formula), Transform(caller, kin_pair("call")[0]), run_time=0.72)
        self.at("three expected offspring")
        three = M("3", 52, TEAL).move_to(pt(3.24, equation_y))
        expected = heading("Expected offspring", x=0.0, y=-3.15)
        self.play(FadeIn(three), FadeIn(expected), run_time=0.83)
        self.at("full sibling")
        self.play(Transform(sibling, kin_pair("call", "call")[1]), run_time=1.13)
        self.at("is one half")
        half = M("0.50", 48, TEXT).next_to(three, LEFT, buff=0.68)
        self.play(FadeIn(half), run_time=0.72)
        self.at("Half times three")
        product = M("0.50 × 3 = 1.50", 52, TEXT).move_to(pt(0, equation_y))
        product.set_color_by_t2c({"3": TEAL})
        self.play(swap(VGroup(three, half), product, run_time=0.96))
        self.at("above the cost")
        compare = M("1.50 > 1", 58, TEXT).move_to(pt(0, equation_y))
        compare[-1].set_color(CORAL)
        comparison_cost = cost_tag("Cost 1", x=compare[-1].get_x(), y=0.20)
        self.play(swap(product, VGroup(compare, comparison_cost), run_time=0.68))
        self.play(Transform(sibling, squirrel(3.47, -2.38, TEAL, "low", 1.16, facing=-1)), run_time=0.92)
        self.finish()


class S08Reciprocity(SpokenScene):
    def construct(self):
        world = street()
        giver = pedestrian(-2.40, -2.23, GOLD, "walk", 1.62)
        partner = pedestrian(2.85, -2.23, TEAL, "walk", 1.62, facing=-1)
        self.add(world, giver, partner, schematic().shift(UP * 0.42))
        self.at("Unrelated partners")
        self.play(Transform(giver, pedestrian(-2.19, -2.23, GOLD, "receive", 1.62)),
                  Transform(partner, pedestrian(2.75, -2.23, TEAL, "receive", 1.62, facing=-1)), run_time=2.25)
        self.at("help each other")
        marker = VGroup(oval(-0.47, 0.36, 0.92, 0.92, TEAL), oval(-0.47, 0.36, 0.35, 0.35, TEXT))
        path = ArcBetweenPoints(pt(-0.47, 0.36), pt(1.11, 0.36), angle=-0.86)
        self.play(FadeIn(marker), run_time=0.34)
        self.play(MoveAlongPath(marker, path), run_time=2.05)
        self.at("partner who remembers")
        self.play(Transform(partner, pedestrian(2.75, -2.23, TEAL, "look", 1.62, facing=-1)),
                  marker.animate.shift(RIGHT * 0.65 - UP * 0.30), run_time=1.55)
        self.at("return it later")
        later = heading("Later")
        self.play(world.entry[1].animate.set_fill("#254457"), FadeIn(later), run_time=1.20)
        self.play(Transform(partner, pedestrian(2.75, -2.23, TEAL, "receive", 1.62, facing=-1)),
                  marker.animate.move_to(path.get_end()), run_time=0.90)
        self.at("later return")
        self.play(MoveAlongPath(marker, path.copy().reverse_points()), run_time=2.2)
        self.at("called reciprocal")
        name = heading("Reciprocal altruism", TEAL)
        self.play(swap(later, name, run_time=0.7))
        self.play(Transform(giver, pedestrian(-2.19, -2.23, GOLD, "look", 1.62)),
                  marker.animate.shift(LEFT * 0.64 + DOWN * 0.29), run_time=1.19)
        self.finish()


def food_item(x, y):
    return VGroup(oval(x, y, 0.67, 0.44, TEAL),
                  shape((x + 0.04, y + 0.11), (x + 0.12, y + 0.42, x + 0.34, y + 0.45, x + 0.45, y + 0.45),
                        (x + 0.40, y + 0.21, x + 0.27, y + 0.14, x + 0.04, y + 0.11), color=TEAL))


class S09Contests(SpokenScene):
    def construct(self):
        left = squirrel(-3.6, -2.42, GOLD, "rest", 1.34)
        right = squirrel(3.6, -2.42, BLUE, "alert", 1.34, facing=-1)
        self.add(verge(), left, right, schematic())
        self.at("What pays can")
        self.play(Transform(left, squirrel(-3.6, -2.42, GOLD, "alert", 1.34)),
                  Transform(right, squirrel(3.6, -2.42, BLUE, "low", 1.34, facing=-1)), run_time=2.1)
        self.at("In a food contest")
        food = food_item(0, -1.91)
        self.play(FadeIn(food), run_time=0.55)
        self.at("fighting can win")
        reward = heading("Food benefit", TEAL, y=2.46)
        self.play(FadeIn(reward), left.animate.shift(RIGHT * 0.89), right.animate.shift(LEFT * 0.89), run_time=1.0)
        self.at("risk injury")
        risk = cost_tag("Injury cost", y=3.23)
        self.play(FadeIn(risk), run_time=0.63)
        self.at("When injury is costly")
        self.play(Indicate(risk.box, color=CORAL, scale_factor=1.08),
                  Transform(right, squirrel(2.71, -2.42, BLUE, "alert", 1.34, facing=-1)), run_time=1.26)
        self.at("conditional restraint")
        restraint = heading("Conditional restraint", y=2.46)
        self.play(swap(reward, restraint, run_time=0.65))
        self.at("displaying unless attacked")
        self.play(Transform(left, squirrel(-2.71, -2.42, GOLD, "display", 1.34)), run_time=1.10)
        self.at("can persist")
        self.play(Transform(right, squirrel(3.64, -2.42, BLUE, "low", 1.34, facing=-1)), run_time=1.47)
        self.at("Such restraint can")
        self.play(FadeOut(VGroup(left, right, food, risk, restraint)), run_time=0.62)
        stable = heading("Evolutionarily stable")
        self.at("evolutionarily stable")
        group = VGroup(*(squirrel(x, y, GOLD, "display", 0.83) for x, y in
                         [(-4.13, -0.69), (-1.13, -0.69), (-3.72, -2.94), (-0.72, -2.94)]))
        self.play(FadeIn(stable), LaggedStart(*(FadeIn(animal) for animal in group), lag_ratio=0.22), run_time=1.58)
        self.at("Once common")
        rare = squirrel(4.2, -2.26, BLUE, "low", 1.22, facing=-1)
        self.play(FadeIn(rare), run_time=0.58)
        self.at("resists being outcompeted")
        self.play(Transform(rare, squirrel(3.11, -2.26, BLUE, "alert", 1.22, facing=-1)), run_time=1.47)
        self.at("a rare alternative")
        self.play(Transform(rare, squirrel(4.08, -2.26, BLUE, "low", 1.22, facing=-1)), run_time=1.09)
        self.finish()


def bush():
    branch = VGroup(
        shape((2.34, -2.65), (2.96, -1.98, 3.89, -0.90, 4.78, -0.28), color=CURB, width=7, closed=False),
        shape((3.29, -1.49), (2.93, -0.91, 2.57, -0.38, 1.27, 0.34), color=CURB, width=5, closed=False),
        shape((3.98, -0.89), (4.45, -0.74, 5.06, -1.26, 5.85, -1.00), color=CURB, width=5, closed=False),
    )
    for x, y, angle in [(1.70, 0.21, -0.53), (2.75, -0.52, -0.76), (3.43, -0.90, 0.4),
                        (4.76, -0.35, 0.28), (5.43, -0.93, -0.2), (4.65, -1.31, -0.42)]:
        branch.add(oval(x, y, 1.23, 0.46, LEAF).rotate(angle))
    berries = VGroup(*(oval(x, y, 0.29, 0.31, TEAL) for x, y in
                       [(1.49, -0.37), (2.12, -0.48), (3.04, -0.96), (4.62, -0.83), (5.72, -1.31)]))
    return branch, berries


def bird(x, y, pose="look", scale=1):
    head_x, head_y = {"look": (0.65, 0.70), "pick": (1.03, 0.31), "scan": (0.70, 0.88)}[pose]
    body = shape((-0.88, -0.45), (-0.56, 0.60, 0.12, 0.87, 0.73, 0.37),
                 (1.12, -0.25, 0.45, -0.68, -0.34, -0.65), color=GOLD)
    tail = shape((-0.62, -0.32), (-2.01, -0.64), (-1.54, -0.93), (-0.23, -0.60), color="#9E7433")
    wing = shape((-0.86, -0.39), (-0.54, 0.19, -0.01, 0.32, 0.37, 0.19),
                 (0.24, -0.35, -0.33, -0.55, -0.86, -0.39), color="#B38435")
    head = oval(head_x, head_y, 1.03, 1.03, GOLD)
    bill = shape((head_x + 0.41, head_y - 0.04), (head_x + 0.82, head_y - 0.15),
                 (head_x + 0.42, head_y - 0.27), color=SKIN)
    eye = oval(head_x + 0.20, head_y + 0.12, 0.15, 0.15, NIGHT)
    feet = VGroup(stroke((-0.25, -0.58), (-0.31, -0.89), SKIN, 4),
                  stroke((0.17, -0.61), (0.35, -0.91), SKIN, 4))
    art = VGroup(tail, feet, body, wing, head, bill, eye)
    return art.scale(scale, about_point=ORIGIN).shift(pt(x, y))


class S10OtherTradeoffs(SpokenScene):
    def construct(self):
        animal = squirrel(-3.29, -2.37, GOLD, "rest", 1.43)
        mate = squirrel(0.05, -2.37, BLUE, "rest", 1.12, facing=-1)
        young = VGroup(squirrel(3.33, -2.64, GOLD, "rest", 0.60),
                       squirrel(4.86, -2.62, GOLD, "low", 0.52, facing=-1))
        self.add(verge(), animal, mate, schematic())
        self.at("The same trade")
        self.play(Transform(animal, squirrel(-3.29, -2.37, GOLD, "alert", 1.43)), run_time=1.35)
        self.at("applies to mating")
        self.play(Transform(mate, squirrel(0.05, -2.37, BLUE, "alert", 1.12, facing=-1)), run_time=1.40)
        self.at("Time and effort")
        mating = heading("Mating effort", GOLD)
        self.play(FadeIn(mating), Transform(animal, squirrel(-3.29, -2.37, GOLD, "display", 1.43)), run_time=1.65)
        self.at("must be balanced")
        self.play(FadeOut(mate), FadeIn(young), run_time=0.65)
        care = heading("Parental care", GOLD)
        self.at("with parental care")
        self.play(swap(mating, care, run_time=0.79),
                  Transform(animal, squirrel(0.77, -2.37, GOLD, "care", 1.43)), run_time=1.55)
        self.at("While foraging")
        self.play(FadeOut(VGroup(animal, care, young)), run_time=0.4)
        branch, berries = bush()
        forager = bird(-1.15, -0.56, "look", 1.48)
        self.play(FadeIn(VGroup(branch, berries, forager)), run_time=0.74)
        self.at("energy gained")
        gain = heading("Energy gained", TEAL)
        self.play(FadeIn(gain), Transform(forager, bird(-1.30, -0.56, "pick", 1.48)), run_time=0.63)
        self.play(FadeOut(berries[0]), run_time=0.42)
        self.at("against search time")
        search = heading("Search time and effort", CORAL)
        self.play(swap(gain, search, run_time=0.73), Transform(forager, bird(-0.63, -0.69, "pick", 1.48)),
                  run_time=1.05)
        self.play(FadeOut(berries[1]), Transform(forager, bird(-0.93, -0.50, "scan", 1.48)), run_time=0.70)
        self.at("risk of predators")
        shade = hawk_shadow(-1.35, 0.88, 1.47).set_fill(BG, opacity=0.36)
        self.add(shade)
        danger = heading("Predation risk", CORAL)
        self.play(shade.animate.shift(RIGHT * 4.5), Transform(forager, bird(-1.28, -0.74, "scan", 1.48)),
                  swap(search, danger, run_time=0.85), run_time=1.45)
        self.finish()


def hormone_network():
    nodes_at = [(-3.20, -0.30), (-1.75, 1.01), (-0.46, 0.14), (1.11, -1.13), (2.66, -0.21), (3.73, 0.87)]
    connections = VGroup(*(stroke(nodes_at[a], nodes_at[b], CURB, 5)
                           for a, b in [(0, 1), (1, 2), (0, 2), (2, 3), (2, 4), (3, 4), (4, 5)]))
    nodes = VGroup(*(oval(x, y, 0.64, 0.64, BLUE) for x, y in nodes_at))
    return connections, nodes


class S11Return(SpokenScene):
    def construct(self):
        branch, berries = bush()
        forager = bird(-1.28, -0.74, "scan", 1.48)
        land = verge()
        self.add(land, VGroup(branch, berries[2], berries[3], berries[4], forager, schematic()))
        self.at("These trade")
        self.play(FadeOut(self.mobjects[1]), run_time=0.64)
        links, nodes = hormone_network()
        hormone = oval(-5.02, 0.15, 0.40, 0.40, GOLD)
        self.at("through hormones")
        self.play(FadeIn(hormone), FadeIn(nodes), run_time=0.66)
        self.at("working within")
        network = heading("Hormones in networks")
        self.play(Create(links), FadeIn(network), hormone.animate.move_to(pt(-0.46, 0.14)), run_time=1.64)
        self.at("Baseline testosterone")
        self.play(FadeOut(VGroup(links, nodes, hormone, network)), run_time=0.45)
        association_y = -0.30
        testosterone = boxed_label("Baseline testosterone", TEXT, size=34).move_to(pt(-3.21, association_y))
        aggression = boxed_label("Aggression", TEXT, size=34).move_to(pt(3.62, association_y))
        self.play(FadeIn(testosterone), FadeIn(aggression), run_time=1.0)
        self.at("only a tiny link")
        association = heading("Tiny association")
        dotted = DashedLine(testosterone.get_right() + RIGHT * 0.29, aggression.get_left() + LEFT * 0.29,
                            color=CURB, stroke_width=4, dash_length=0.13)
        self.play(Create(dotted), FadeIn(association), run_time=1.3)
        self.at("Back at the curb")
        self.remove(land, testosterone, aggression, association, dotted)
        world, car, stranger, helper = help_scene(0.70, looking=True)
        neutral_driver = driver_in_window(car)
        concern = boxed_label("Concern", TEAL, size=34).move_to(pt(-0.35, 3.20))
        tag = cost_tag("Time and discomfort").next_to(concern, LEFT, buff=0.32)
        self.add(world, car, neutral_driver, helper, tag)
        self.play(FadeIn(concern), run_time=0.33)
        self.at("concern may explain")
        moved_driver = stranger.copy().shift(LEFT * 0.25 + UP * 0.17)
        self.play(Transform(neutral_driver, moved_driver), run_time=1.25)
        self.at("accepts the cost")
        link = tie((-0.08, 0.99), (3.37, 0.36), -0.52)
        self.play(Create(link), run_time=1.05)
        self.at("Ask what either person")
        self.play(VGroup(car, helper, neutral_driver, link).animate.shift(RIGHT * 0.61), run_time=2.55)
        self.finish()


class SEnd(EndCard):
    LINE = "To explain conflict or cooperation, ask who pays and who benefits."
