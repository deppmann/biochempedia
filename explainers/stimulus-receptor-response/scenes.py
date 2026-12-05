"""Chapter 1 of Stimulus, Receptor, Message, Response.

Color map: white for the figure and timer, gold for the start cue or a general stimulus,
orange for force, yellow for light, green for blood chemistry, teal for receptors, blue
for nerves and their messages, purple for brain, red for movement, and cyan for memory.
"""

import numpy as np

from bp_parts import *
from bp_style import EndCard


ORANGE = "#FF9D62"
PURPLE = "#A888E0"
CYAN = "#70F0EB"
FIELD = "#29303C"
BODY = "#69778E"
FAR_LIMB = "#424E62"
RAIL = "#536379"
INK = "#171E29"

RUN_EAR = (-0.52, 1.99)
RUN_BRAIN = (-0.22, 2.42)
RUN_LEG = (1.92, -1.75)
BRAIN = (1.67, 2.57)
SENSOR = (0.25, 1.06)
SHOULDER = (0.49, 1.16)
ELBOW = (-0.76, -0.42)
OPEN_ARM = 4.02
BENT_ARM = 1.75
QUESTION = "Where is the sensor?"


def pt(xy):
    return np.array([*xy, 0.0])


def line(a, b, color=TEXT, width=3):
    return Line(pt(a), pt(b), color=color, stroke_width=width)


def contour(start, *segments, color=TEXT, width=3, fill=None):
    """Make a vector path. Segments are straight endpoints or cubic control pairs plus endpoint."""
    shape = VMobject(stroke_color=color, stroke_width=width)
    shape.start_new_path(pt(start))
    for segment in segments:
        if len(segment) == 2:
            shape.add_line_to(pt(segment))
        else:
            shape.add_cubic_bezier_curve_to(*(pt(xy) for xy in segment))
    if fill is not None:
        shape.close_path()
        shape.set_fill(fill, 1)
    return shape


def surface():
    return RoundedRectangle(width=12.96, height=6.84, corner_radius=0.22,
                            stroke_color=RAIL, stroke_width=1.4,
                            fill_color=FIELD, fill_opacity=1).move_to(UP * 0.04)


def tag():
    return scope_tag(size=28, color=TEXT).shift(LEFT * 0.45 + UP * 0.22)


def heading(words, xy, color=TEXT, size=32):
    return T(words, size, color, weight=SEMIBOLD).move_to(pt(xy))


def block(xy, height=0.76):
    x, y = xy
    rail = contour((x - 0.20, y), (x + 0.76, y), (x + 0.91, y + 0.16),
                   (x - 0.26, y + 0.16), color=RAIL, width=2, fill=FAR_LIMB)
    wedge = contour((x, y + 0.16), (x + 0.71, y + 0.16), (x + 0.36, y + height),
                    (x + 0.20, y + height), color=TEXT, width=2, fill=RAIL)
    face = line((x, y + 0.17), (x + 0.20, y + height), TEXT, 4)
    return VGroup(rail, wedge, face), face


def sprint(pushed=False):
    """The same profile, start blocks, and ground line for hook, title, and replay."""
    ground = line((-5.95, -2.81), (5.70, -2.81), RAIL, 2)
    rear_block, _ = block((3.96, -2.81), 0.64)
    push_block, face = block((2.82, -2.81))
    rear_leg = contour((1.76, 0.47), ((2.56, 0.40), (3.18, 0.23), (3.42, -0.56)),
                       ((3.67, -1.44), (3.81, -1.87), (4.06, -2.29)),
                       ((4.16, -2.50), (4.03, -2.59), (3.83, -2.48)),
                       ((3.32, -2.09), (3.09, -1.52), (2.73, -0.88)),
                       ((2.55, -0.66), (1.98, -0.66), (1.64, -0.49)),
                       color="#AEB9CB", fill=FAR_LIMB)
    rear_arm = contour((0.27, 1.30), ((0.51, 1.12), (0.42, 0.70), (0.09, 0.24)),
                       ((-0.41, -0.49), (-1.12, -1.60), (-1.43, -2.45)),
                       (-1.80, -2.65), (-2.20, -2.65), (-2.16, -2.52), (-1.84, -2.37),
                       ((-1.63, -1.38), (-1.11, -0.33), (-0.76, 0.35)),
                       ((-0.45, 1.09), (-0.18, 1.51), (0.27, 1.30)),
                       color="#AEB9CB", fill=FAR_LIMB)
    profile = contour(
        (-0.86, 2.70),
        ((-0.27, 2.90), (0.30, 2.62), (0.36, 2.20)),
        ((0.43, 1.93), (0.36, 1.73), (0.61, 1.60)),
        ((1.61, 1.42), (2.57, 1.03), (2.70, 0.40)),
        ((2.83, -0.08), (2.47, -0.53), (1.94, -0.55)),
        ((1.29, -0.52), (0.82, -0.10), (0.42, 0.48)),
        ((0.18, 0.89), (-0.07, 1.26), (-0.43, 1.47)),
        ((-0.68, 1.48), (-0.93, 1.38), (-1.07, 1.55)),
        (-1.22, 1.80), (-1.44, 1.89), (-1.26, 2.11),
        ((-1.28, 2.34), (-1.15, 2.60), (-0.86, 2.70)), fill=BODY,
    )
    front_arm = contour((0.53, 1.43), ((0.90, 1.24), (0.77, 0.74), (0.48, 0.37)),
                        ((0.16, -0.09), (-0.20, -0.46), (-0.34, -0.87)),
                        ((-0.55, -1.46), (-0.60, -2.10), (-0.79, -2.46)),
                        (-1.11, -2.66), (-1.54, -2.66), (-1.51, -2.54), (-1.25, -2.38),
                        ((-1.12, -1.74), (-1.08, -1.00), (-0.91, -0.53)),
                        ((-0.73, 0.03), (-0.39, 0.61), (-0.03, 1.13)),
                        ((0.12, 1.39), (0.29, 1.53), (0.53, 1.43)), fill=BODY)
    front_leg = sprint_leg(pushed)
    eye = Dot(pt((-1.05, 2.21)), radius=0.045, color=TEXT)
    ear = Arc(radius=0.15, start_angle=-1.1, angle=3.0,
              arc_center=pt(RUN_EAR), color=TEXT, stroke_width=2.3)
    figure = VGroup(rear_leg, rear_arm, profile, front_leg, front_arm, eye, ear)
    world = VGroup(ground, rear_block, push_block, figure)
    world.profile, world.front_leg, world.face = profile, front_leg, face
    world.block_wedge = push_block[1]
    return world


def sprint_leg(pushed):
    knee = (1.18, -1.28) if pushed else (0.96, -1.18)
    ankle = (2.76, -2.19) if pushed else (2.59, -2.16)
    x, y = knee
    ax, ay = ankle
    return contour((2.53, 0.52), ((2.77, 0.06), (2.48, -0.29), (2.14, -0.49)),
                   ((1.85, -0.65), (x + 0.46, y + 0.40), (x + 0.38, y + 0.23)),
                   ((x + 0.71, y - 0.11), (ax - 0.39, ay + 0.38), (ax, ay + 0.20)),
                   ((ax + 0.20, ay + 0.27), (ax + 0.34, ay + 0.10), (ax + 0.25, ay - 0.03)),
                   (ax + 0.05, ay - 0.34), ((ax - 0.03, ay - 0.46), (ax - 0.16, ay - 0.46), (ax - 0.19, ay - 0.38)),
                   ((ax - 0.27, ay - 0.24), (x + 0.70, y - 0.72), (x + 0.08, y - 0.44)),
                   ((x - 0.24, y - 0.27), (x - 0.33, y + 0.04), (x - 0.09, y + 0.46)),
                   ((x + 0.11, y + 0.82), (1.54, -0.06), (1.71, 0.33)),
                   ((1.93, 0.70), (2.25, 0.84), (2.53, 0.52)), fill=BODY)


def stopwatch(angle=PI / 2):
    """An ungraduated schematic stopwatch. The hand can run, but has no numeric scale."""
    center = pt((4.71, 1.26))
    radius = 1.12
    rim = Circle(radius, color=WHITE, stroke_width=3.4, fill_color=INK, fill_opacity=1).move_to(center)
    crown = RoundedRectangle(width=0.34, height=0.20, corner_radius=0.05, color=WHITE,
                             stroke_width=2, fill_color=INK, fill_opacity=1).next_to(rim, UP, buff=0.02)
    center_pin = Dot(center, radius=0.075, color=WHITE)
    phase = ValueTracker(angle)

    def elapsed_sector(origin, r, a):
        return Sector(radius=r * 0.93, start_angle=a, angle=max(0.0001, PI / 2 - a),
                      arc_center=origin, stroke_width=0, fill_color=WHITE, fill_opacity=0.67)

    elapsed = elapsed_sector(center, radius, angle)
    hand = Line(center, center + 0.96 * np.array([np.cos(angle), np.sin(angle), 0]),
                color=WHITE, stroke_width=6)
    clock = VGroup(rim, crown, elapsed, hand, center_pin)

    def tick(m, dt):
        phase.increment_value(-0.40 * dt)
        a = phase.get_value()
        origin = rim.get_center()
        m.become(elapsed_sector(origin, rim.width / 2, a))
        tip = origin + rim.width * 0.425 * np.array([np.cos(a), np.sin(a), 0])
        hand.put_start_and_end_on(origin, tip)

    clock.start = lambda: elapsed.add_updater(tick)
    clock.stop = lambda: elapsed.remove_updater(tick)
    return clock


def sound(front, scale=1):
    """The leading edge sits at front. Sound approaches the left side of the profile."""
    arcs = VGroup()
    for offset, radius, opacity in ((0, 1.52, 1), (0.46, 1.26, 0.84), (0.92, 1.02, 0.69)):
        arc = AnnularSector(inner_radius=radius - 0.27, outer_radius=radius,
                            start_angle=-0.67, angle=1.34,
                            arc_center=pt((front[0] - radius - offset, front[1])),
                            stroke_width=0, fill_color=GOLD, fill_opacity=opacity)
        arcs.add(arc)
    return arcs.scale(scale, about_point=pt(front))


def upright(eye_closed=False, elbow_view=False, push=False, foot_pressed=False):
    """Standing side-view cutaway. All internal routes use these same landmarks."""
    far_leg = contour((1.56, -0.75), ((2.17, -0.92), (2.07, -1.42), (1.72, -1.96)),
                      ((1.42, -2.28), (1.18, -2.72), (1.03, -2.95)),
                      (0.41, -3.08), ((0.14, -3.11), (-0.03, -3.00), (0.10, -2.85)),
                      (0.59, -2.60), ((0.70, -2.02), (0.81, -1.47), (1.00, -0.96)),
                      color="#AEB9CB", fill=FAR_LIMB)
    toe_x = 3.17 if foot_pressed else 2.96
    contour_body = contour(
        (1.30, 3.23), ((1.93, 3.39), (2.44, 3.10), (2.49, 2.62)),
        ((2.54, 2.24), (2.27, 2.03), (2.32, 1.82)),
        ((2.38, 1.56), (2.94, 1.48), (3.00, 0.89)),
        ((2.96, 0.36), (2.71, -0.11), (2.86, -0.54)),
        ((3.12, -1.17), (2.94, -1.69), (2.66, -1.98)),
        ((2.60, -2.25), (toe_x - 0.05, -2.64), (toe_x, -2.80)),
        ((toe_x + 0.15, -2.98), (toe_x + 0.03, -3.16), (2.69, -3.13)),
        (2.22, -3.08), ((2.06, -2.70), (1.73, -2.47), (1.61, -1.96)),
        ((1.52, -1.57), (1.67, -1.33), (1.56, -1.13)),
        ((0.84, -1.05), (0.57, -0.81), (0.62, -0.30)),
        ((0.76, 0.19), (0.32, 0.52), (0.24, 0.94)),
        ((0.17, 1.27), (0.51, 1.63), (1.29, 1.75)),
        (1.43, 1.98), ((1.25, 2.02), (0.96, 1.98), (0.91, 2.16)),
        (0.88, 2.36), (0.64, 2.43), (0.86, 2.70),
        ((0.87, 2.99), (1.03, 3.15), (1.30, 3.23)), fill=BODY,
    )
    far_arm = contour((2.45, 1.45), ((3.08, 1.46), (3.28, 0.71), (3.18, -0.04)),
                      ((3.15, -0.62), (3.05, -1.32), (2.87, -1.66)),
                      ((2.72, -1.86), (2.52, -1.81), (2.53, -1.57)),
                      ((2.59, -1.02), (2.52, -0.55), (2.58, -0.01)),
                      ((2.21, 0.47), (2.11, 1.25), (2.45, 1.45)),
                      color="#AEB9CB", fill=FAR_LIMB)
    eye = line((0.98, 2.65), (1.23, 2.63), TEXT, 2.2) if eye_closed else Dot(pt((1.11, 2.66)), 0.05, color=TEXT)
    ear = Arc(radius=0.13, start_angle=-1.15, angle=3.0, arc_center=pt((1.99, 2.43)),
              color=TEXT, stroke_width=2)
    world = VGroup(far_leg, far_arm, contour_body, eye, ear)
    world.profile = contour_body
    if not elbow_view:
        arm = contour((0.81, 1.49), ((1.19, 1.43), (1.33, 1.09), (1.29, 0.72)),
                      ((1.19, 0.21), (1.15, -0.08), (1.27, -0.48)),
                      ((1.39, -0.83), (1.50, -1.35), (1.39, -1.54)),
                      ((1.22, -1.75), (0.97, -1.62), (0.94, -1.32)),
                      ((0.75, -0.90), (0.72, -0.43), (0.66, -0.05)),
                      ((0.53, 0.48), (0.42, 1.27), (0.81, 1.49)),
                      color="#AEB9CB", fill=BODY)
        world.add(arm)
    if push:
        b, face = block((3.11, -3.15), 0.71)
        world.add(b)
        world.face = face
    return world


def capsule(a, b, thickness, color=TEXT, fill=BODY):
    a, b = pt(a), pt(b)
    d = b - a
    return RoundedRectangle(width=np.linalg.norm(d) + thickness, height=thickness,
                            corner_radius=thickness / 2, stroke_color=color, stroke_width=2.5,
                            fill_color=fill, fill_opacity=1).rotate(angle_of_vector(d)).move_to((a + b) / 2)


def hand_tip(angle):
    return (ELBOW[0] + 1.62 * np.cos(angle), ELBOW[1] + 1.62 * np.sin(angle))


def angle_mark(angle):
    shoulder_angle = angle_of_vector(pt(SHOULDER) - pt(ELBOW))
    start, end = sorted((angle, shoulder_angle))
    return AnnularSector(inner_radius=0.33, outer_radius=1.49, start_angle=start,
                         angle=max(0.001, end - start), arc_center=pt(ELBOW),
                         stroke_color=GOLD, stroke_width=2.7, fill_color=GOLD, fill_opacity=0.28)


def upper_arm():
    return capsule(SHOULDER, ELBOW, 0.55, WHITE, "#AAB9CF")


def bent_forearm(angle):
    return capsule(ELBOW, hand_tip(angle), 0.48, WHITE, "#AAB9CF")


def elbow_picture(angle):
    arm = VGroup(upper_arm(), bent_forearm(angle))
    return VGroup(upright(eye_closed=True, elbow_view=True), angle_mark(angle), arm)


def predict_card():
    return question_card(QUESTION, y=2.18, size=37, left=-6.00, max_w=5.0)


def receptor(xy, color=TEAL, opacity=0.36):
    return RoundedRectangle(width=0.50, height=0.36, corner_radius=0.07,
                            stroke_color=color, stroke_width=3,
                            fill_color=color, fill_opacity=opacity).move_to(pt(xy))


def hub(xy=BRAIN, scale=1):
    x, y = xy
    outline = contour(
        (-0.59, -0.03), ((-0.75, 0.25), (-0.45, 0.49), (-0.24, 0.40)),
        ((-0.09, 0.58), (0.18, 0.55), (0.31, 0.42)),
        ((0.53, 0.47), (0.65, 0.33), (0.60, 0.20)),
        ((0.80, 0.07), (0.70, -0.19), (0.53, -0.24)),
        ((0.45, -0.39), (0.22, -0.40), (0.12, -0.30)),
        ((-0.09, -0.39), (-0.37, -0.32), (-0.40, -0.18)),
        ((-0.52, -0.17), (-0.56, -0.11), (-0.59, -0.03)),
        color=PURPLE, width=3.5, fill="#493E61",
    )
    fold = contour((-0.32, 0.22), ((-0.17, 0.27), (-0.13, 0.03), (0.01, 0.11)),
                   ((0.09, 0.15), (0.28, 0.30), (0.38, 0.16)),
                   color=PURPLE, width=2.2)
    return VGroup(outline, fold).scale(scale, about_point=ORIGIN).shift(pt((x, y)))


def inbound():
    return contour((0.46, 1.06), ((0.83, 1.13), (1.14, 1.40), (1.36, 1.76)),
                   ((1.51, 1.96), (1.52, 2.16), (1.57, 2.30)), color=BLUE, width=3)


def outbound():
    return contour((1.97, 2.37), ((2.29, 1.97), (1.82, 1.59), (1.90, 1.26)),
                   ((2.00, 0.80), (2.16, 0.06), (2.35, -0.66)),
                   ((2.41, -0.81), (2.48, -0.94), (2.49, -1.11)), color=BLUE, width=3.2)


def bundle(path):
    return VGroup(path.copy().shift(LEFT * 0.13), path, path.copy().shift(RIGHT * 0.13))


def packet(path, at=0):
    return Dot(path.point_from_proportion(at), radius=0.157, color=BLUE).set_stroke(WHITE, width=2)


def nerve_detail():
    """A magnified portion of the nerve, showing its individual fibers."""
    sheath = capsule((-5.41, -0.61), (-1.42, -0.61), 1.15, BLUE, "#20394D")
    fibers = VGroup(*(line((-5.61, y), (-1.23, y), BLUE, 8) for y in (-0.94, -0.61, -0.28)))
    leader = DashedLine(pt((-0.83, -0.61)), pt((0.86, 1.32)), color=BLUE, stroke_width=2)
    return VGroup(sheath, leader), fibers


def travel(mob, path, start=0, end=1):
    return UpdateFromAlphaFunc(
        mob, lambda m, alpha: m.move_to(path.point_from_proportion(interpolate(start, end, alpha)))
    )


def muscle(xy=(2.40, -1.53), angle=-0.98, tense=False):
    return Ellipse(width=0.76 if tense else 1.02, height=0.49 if tense else 0.34,
                   stroke_color=RED, stroke_width=3.3, fill_color=RED,
                   fill_opacity=0.77 if tense else 0.34).rotate(angle).move_to(pt(xy))


def activate(sensor):
    return sensor.animate.set_fill(TEAL, 0.93)


def memory_tile():
    x, y = BRAIN
    tile = RoundedRectangle(width=0.58, height=0.39, corner_radius=0.06, stroke_color=CYAN,
                            stroke_width=2.8, fill_color=INK, fill_opacity=1).move_to(pt((x, y)))
    marks = VGroup(line((x - 0.15, y + 0.065), (x + 0.15, y + 0.065), CYAN, 2),
                   line((x - 0.15, y - 0.065), (x + 0.07, y - 0.065), CYAN, 2))
    return VGroup(tile, marks)


def pressure(tip=(0.10, 1.06), strong=False):
    x, y = tip
    h, w = (0.49, 2.27) if strong else (0.40, 2.10)
    shaft = h * 0.62
    return contour((x, y), (x - 0.49, y + h), (x - 0.49, y + shaft),
                   (x - w, y + shaft), (x - w, y - shaft), (x - 0.49, y - shaft),
                   (x - 0.49, y - h), color=ORANGE, width=2.4, fill=ORANGE)


def heat_swatch(center=(-3.23, 0.85)):
    x, y = center
    shades = (ORANGE, "#F0B677", "#D4C6AA", "#8BC9E2", BLUE)
    bars = VGroup(*(Rectangle(width=0.64, height=0.29, stroke_width=0, fill_color=color,
                              fill_opacity=1).move_to(pt((x + (i - 2) * 0.64, y - 0.64)))
                    for i, color in enumerate(shades)))
    sample = RoundedRectangle(width=3.20, height=0.84, corner_radius=0.08, stroke_color=TEXT,
                              stroke_width=2.5, fill_color="#F3A16E", fill_opacity=1).move_to(pt(center))
    cursor = Triangle(stroke_width=0, fill_color=TEXT, fill_opacity=1).scale(0.105).move_to(pt((x - 1.28, y - 0.94)))
    return VGroup(bars, sample, cursor), sample, cursor


def cooling(sample, cursor):
    return AnimationGroup(sample.animate.set_fill("#4185C9"), cursor.animate.shift(RIGHT * 2.56))


class S00Hook(SpokenScene):
    def construct(self):
        world, clock = sprint(), stopwatch()
        question = question_card("Gun to push: what happens?", y=0.90, size=37, left=-5.95, max_w=4.5)
        self.add(surface(), world, tag(), question)
        start_wave = sound((-3.05, 2.35), scale=0.98)
        self.at("starting gun")
        self.play(Create(start_wave), run_time=0.92)
        self.at("sprinter's push")
        self.play(Transform(world.front_leg, sprint_leg(True)), world.face.animate.set_stroke(RED, 7),
                  world.block_wedge.animate.set_fill(RED, 0.69), run_time=0.67)
        self.at("international race", lead=0.68)
        self.play(FadeOut(question), FadeOut(start_wave), world.face.animate.set_stroke(TEXT, 4),
                  Transform(world.front_leg, sprint_leg(False)), world.block_wedge.animate.set_fill(RAIL, 1),
                  run_time=0.77)
        self.at("certified system", lead=0.57)
        clock_label = heading("Clock", (4.71, 2.86), size=31)
        self.play(FadeIn(clock), FadeIn(clock_label), run_time=0.83)
        self.at("at the gun")
        zero = M("0", 31, WHITE).move_to(pt((4.71, -0.22)))
        wave = sound((-3.35, 1.99))
        clock.start()
        self.add(zero)
        self.play(FadeIn(wave), run_time=0.38)
        self.play(wave.animate.shift(RIGHT * 2.06), FadeOut(zero), run_time=1.4, rate_func=linear)
        self.at("a push", lead=0.30)
        self.play(Transform(world.front_leg, sprint_leg(True)),
                  world.face.animate.set_stroke(RED, 7), FadeOut(wave), run_time=0.67)
        clock.stop()
        self.at("inside the runner")
        self.play(world.profile.animate.set_fill("#7A8AA2"), run_time=1.0)
        self.at("several steps")
        self.play(FadeOut(clock_label), FadeOut(clock), world.profile.animate.set_fill(BODY), run_time=1.0)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Stimulus to Signal: Why Reactions Take Time"
    LESSON = "Stimulus, Receptor, Message, Response"

    def construct(self):
        world = sprint(pushed=True)
        world.face.set_stroke(RED, 7)
        title = T(self.TITLE.replace(": ", ":\n").replace(" Take Time", "\nTake Time"),
                  41, TEXT, font=TITLE_FONT, line_spacing=1.0)
        title.move_to(pt((-3.96, 1.38)))
        rule = line((-5.57, -0.03), (-4.10, -0.03), GOLD, 4)
        wave = sound((-3.91, -0.78), scale=0.7)
        self.add(surface(), world, tag(), title)
        self.play(Create(rule), FadeIn(wave), run_time=0.40)
        self.play(wave.animate.shift(RIGHT * 1.41), run_time=0.80, rate_func=linear)
        self.play(FadeOut(wave), run_time=0.40)
        self.wait(0.40)


class S02MillisecondsMath(SpokenScene):
    def construct(self):
        panel = surface()
        world, clock = sprint(pushed=True), stopwatch(angle=-0.25)
        world.face.set_stroke(RED, 7)
        self.add(panel, world, tag(), clock)
        self.at("a sprint start")
        self.play(FadeOut(world), clock.animate.move_to(pt((-4.00, 0.57))).scale(1.46),
                  run_time=2.12)
        title = heading("Time scale", (2.26, 2.68), WHITE, size=36)
        scale = RoundedRectangle(width=7.3, height=1.27, corner_radius=0.10, stroke_color=WHITE,
                                 stroke_width=3, fill_color=RAIL, fill_opacity=1).move_to(pt((2.46, 0.20)))
        self.play(FadeIn(title), DrawBorderThenFill(scale), run_time=1.32)
        self.at("second contains")
        one_second = M("1 s", 39, WHITE).move_to(pt((2.46, 1.44)))
        self.play(FadeIn(one_second), scale.animate.set_fill("#8799B4"), run_time=1.22)
        self.at("equal parts")
        equal = M("1 s = 1,000 ms", 39, WHITE).move_to(one_second)
        self.play(swap(one_second, equal, run_time=0.95))
        self.at("find a tenth")
        divisions = VGroup(*(line((-1.19 + i * 0.73, -0.435), (-1.19 + i * 0.73, 0.835),
                                   WHITE, 4) for i in range(1, 10)))
        self.play(LaggedStart(*(Create(tick) for tick in divisions), lag_ratio=0.23), run_time=1.75)
        self.at("divide the milliseconds")
        rule = caption("milliseconds per second ÷ 10", size=32, y=-1.02).move_to(pt((2.46, -1.03)))
        self.play(FadeIn(rule), run_time=0.65)
        self.at("by ten", lead=0.1)
        selected = RoundedRectangle(width=0.68, height=1.215, corner_radius=0.065, stroke_width=0,
                                    fill_color=GOLD, fill_opacity=1).move_to(pt((-0.825, 0.20)))
        self.play(GrowFromEdge(selected, LEFT), scale.animate.set_fill(RAIL), run_time=0.82)
        self.at("thousand divided")
        first = M("1,000", 41, WHITE)
        divide = M("÷ 10", 41, WHITE)
        result = M("= 100 ms", 41, GOLD)
        VGroup(first, divide, result).arrange(RIGHT, buff=0.23).move_to(pt((2.46, -2.10)))
        self.play(FadeOut(rule), FadeIn(first), run_time=0.48)
        self.at("divided by ten")
        self.play(FadeIn(divide), run_time=0.63)
        self.at("equals one hundred")
        self.play(FadeIn(result), run_time=0.80)
        self.finish()


class S03SignalChain(SpokenScene):
    def construct(self):
        body = upright()
        self.add(surface(), body, tag())
        wave = sound((-3.87, 1.06))
        stimulus = heading("Stimulus", (-3.24, 2.32), GOLD, size=35)
        self.at("first comes")
        self.play(Create(wave), run_time=0.74)
        self.at("a stimulus", lead=0)
        self.play(FadeIn(stimulus), run_time=0.62)
        self.at("detectable change")
        self.play(wave.animate.shift(RIGHT * 2.25), run_time=3.24, rate_func=linear)
        self.at("special cell", lead=0.55)
        sensor = receptor(SENSOR)
        self.play(FadeOut(stimulus), DrawBorderThenFill(sensor), run_time=0.84)
        self.at("sensory receptor", lead=0.42)
        label = heading("Sensory receptor", (-3.08, 2.32), TEAL, size=35)
        self.play(FadeIn(label), run_time=0.58)
        self.at("detects the change", lead=0.15)
        self.play(wave.animate.shift(RIGHT * 1.62), activate(sensor), run_time=1.71)
        self.at("starts a signal", lead=0.05)
        path = inbound()
        fibers = bundle(path).set_stroke(BLUE, 5)
        signal = packet(path)
        self.play(FadeOut(wave), FadeIn(signal), Create(fibers), run_time=1.22)
        self.at("a nerve a bundle", lead=0.2)
        nerve_label = heading("Nerve", (-3.08, 2.32), BLUE, size=35)
        detail, enlarged_fibers = nerve_detail()
        self.play(swap(label, nerve_label, run_time=0.75), FadeIn(detail), run_time=0.75)
        self.play(fibers.animate.set_stroke(BLUE, 7), Create(enlarged_fibers), run_time=0.82)
        self.at("carries that message")
        magnified_signal = packet(enlarged_fibers[1]).scale(1.30)
        self.add(magnified_signal)
        self.play(travel(signal, path, end=0.68), travel(magnified_signal, enlarged_fibers[1]),
                  run_time=1.67, rate_func=linear)
        self.play(FadeOut(VGroup(nerve_label, detail, enlarged_fibers, magnified_signal)), run_time=0.41)
        self.finish()


class S04BrainToMuscle(SpokenScene):
    def construct(self):
        body, brain = upright(push=True), hub()
        sensor = receptor(SENSOR, opacity=0.93)
        path, motor_path = inbound(), outbound()
        fibers = bundle(path).set_stroke(BLUE, 7)
        signal = packet(path, 0.68)
        clock = stopwatch()
        self.add(surface(), body, tag(), fibers, sensor, signal)
        self.at("follow that message")
        self.play(FadeIn(brain), FadeIn(clock), travel(signal, path, start=0.68), run_time=1.03)
        clock.start()
        self.at("to the brain", lead=0)
        brain_label = heading("Brain", (-3.05, 2.32), PURPLE, size=35)
        self.play(FadeIn(brain_label), FadeOut(signal), run_time=0.65)
        self.at("brain sorts")
        branches = VGroup(
            contour((1.57, 2.32), ((1.40, 2.45), (1.38, 2.72), (1.56, 2.83)), color=PURPLE, width=4.5),
            contour((1.57, 2.32), ((1.70, 2.52), (1.97, 2.54), (2.01, 2.75)), color=PURPLE, width=4.5),
        )
        self.play(Create(branches), FadeOut(sensor), FadeOut(fibers), run_time=1.72)
        self.at("coordinates the next step")
        self.play(branches.animate.set_stroke(WHITE, 3.8), run_time=0.83)
        self.at("to start a push")
        self.play(FadeOut(branches), Create(motor_path), FadeOut(brain_label), run_time=1.18)
        self.at("brain sends messages")
        motor = packet(motor_path)
        self.add(motor)
        self.play(travel(motor, motor_path), run_time=2.17, rate_func=linear)
        self.at("the leg muscles")
        leg = muscle()
        self.play(FadeOut(motor), FadeIn(leg), run_time=0.74)
        self.at("those muscles tight")
        self.play(Transform(leg, muscle(tense=True)), run_time=0.97)
        self.at("the foot pushes", lead=0.34)
        self.play(Transform(body.profile, upright(foot_pressed=True).profile),
                  body.face.animate.set_stroke(RED, 8), run_time=0.66)
        clock.stop()
        self.finish()


class S05GuidingIdea(SpokenScene):
    def construct(self):
        body, clock = upright(push=True), stopwatch()
        brain, sensor, path, motor_path = hub(), receptor(SENSOR), inbound(), outbound()
        wave = sound((-2.78, 1.06))
        self.add(surface(), body, tag(), clock)
        self.at("trace that path")
        self.play(Create(wave), run_time=0.80)
        clock.start()
        self.at("the first change")
        self.play(wave.animate.shift(RIGHT * 1.6), run_time=1.52, rate_func=linear)
        self.at("specialized receptors", lead=0.87)
        self.play(FadeIn(sensor), wave.animate.shift(RIGHT * 1.16), run_time=1.18)
        self.at("start nerve messages")
        signal = packet(path)
        self.play(activate(sensor), FadeOut(wave), Create(path), FadeIn(signal), run_time=0.63)
        self.play(travel(signal, path), run_time=0.76, rate_func=linear)
        self.at("to the brain", lead=0)
        self.play(FadeIn(brain), FadeOut(signal), run_time=0.55)
        self.at("each step")
        motor = packet(motor_path)
        self.play(FadeOut(path), FadeOut(sensor), Create(motor_path), FadeIn(motor), run_time=0.67)
        self.play(travel(motor, motor_path), run_time=0.77, rate_func=linear)
        movement = muscle()
        self.at("takes measurable time")
        self.play(FadeIn(movement), FadeOut(motor), run_time=0.43)
        self.play(Transform(movement, muscle(tense=True)), Transform(body.profile, upright(foot_pressed=True).profile),
                  body.face.animate.set_stroke(RED, 8), run_time=0.65)
        clock.stop()
        self.at("the brain can also")
        self.play(FadeOut(movement), FadeOut(motor_path), FadeOut(clock),
                  Transform(body.profile, upright().profile),
                  body.face.animate.set_stroke(TEXT, 4), run_time=0.72)
        self.at("keep some information")
        memory = memory_tile()
        self.play(DrawBorderThenFill(memory[0]), LaggedStart(*(Create(m) for m in memory[1]), lag_ratio=0.30),
                  run_time=1.08)
        self.at("as a memory")
        memory_label = heading("Memory", (-3.0, 2.32), CYAN, size=35)
        self.play(FadeIn(memory_label), run_time=0.68)
        self.finish()


class S06ThreeClasses(SpokenScene):
    def construct(self):
        body = upright()
        self.add(surface(), body, tag())
        skin_sensor = receptor(SENSOR)
        eye_sensor = receptor((1.46, 2.65)).scale(0.80)
        chemical_sensor = receptor((2.38, 0.20))
        self.at("different receptors")
        self.play(LaggedStart(FadeIn(skin_sensor), FadeIn(eye_sensor), FadeIn(chemical_sensor),
                              lag_ratio=0.62), run_time=2.14)
        self.at("kinds of changes", lead=0)
        force = pressure()
        force.shift(LEFT * 2.75)
        self.play(FadeOut(eye_sensor), FadeOut(chemical_sensor), GrowFromEdge(force, LEFT), run_time=1.06)
        self.at("pressure on skin", lead=0.82)
        self.play(force.animate.shift(RIGHT * 2.75), run_time=1.0)
        self.at("mechanical input", lead=0.05)
        force_label = heading("Mechanical: pressure", (-3.25, 2.33), ORANGE, size=33)
        route = inbound()
        signal = packet(route)
        self.play(FadeIn(force_label), activate(skin_sensor), run_time=0.52)
        self.at("physical force")
        self.play(Create(route), FadeIn(signal), run_time=0.48)
        self.play(travel(signal, route, end=0.74), run_time=1.16, rate_func=linear)
        eye_route = contour((1.63, 2.65), ((1.78, 2.56), (1.99, 2.26), (2.15, 2.39)), color=BLUE, width=4)
        eye_outline = Ellipse(width=0.62, height=0.43, stroke_color=WHITE, stroke_width=2.3,
                              fill_color=INK, fill_opacity=1).move_to(pt((1.18, 2.65)))
        ray = contour((-5.20, 2.98), (1.43, 2.69), (1.43, 2.61), (-5.20, 2.35),
                      color=YELLOW, width=1.5, fill=YELLOW)
        self.at("light and electromagnetic", lead=0.5)
        self.play(FadeOut(force), FadeOut(force_label), FadeOut(route), FadeOut(signal),
                  FadeOut(skin_sensor), run_time=0.52)
        self.play(FadeIn(eye_outline), GrowFromEdge(ray, LEFT), FadeIn(eye_sensor), run_time=1.15)
        light_label = heading("Electromagnetic: light", (-3.12, 1.90), YELLOW, size=33)
        self.play(FadeIn(light_label), run_time=0.65)
        self.at("receptors in the eye")
        light_packet = packet(eye_route)
        self.play(activate(eye_sensor), Create(eye_route), FadeIn(light_packet), run_time=0.61)
        self.play(travel(light_packet, eye_route), run_time=0.98, rate_func=linear)
        vessel = capsule((-5.25, -0.51), (-1.92, -0.51), 1.19, "#B2D4C5", "#243B36")
        vessel_link = DashedLine(pt((-1.34, -0.51)), pt((2.38, 0.20)), color="#B2D4C5", stroke_width=2)
        molecules = VGroup(*(Dot(pt(xy), radius=r, color=GREEN) for xy, r in
                             [((-5.54, -0.61), 0.20), ((-5.26, -0.24), 0.16),
                              ((-5.10, -0.79), 0.16), ((-4.90, -0.47), 0.20),
                              ((-4.54, -0.22), 0.17), ((-4.43, -0.72), 0.20), ((-4.12, -0.44), 0.17)]))
        wall_sensor = receptor((-1.96, -0.17)).scale(1.12)
        self.at("some receptors detect")
        self.play(FadeOut(ray), FadeOut(light_label), FadeOut(eye_sensor), FadeOut(eye_outline),
                  FadeOut(eye_route), FadeOut(light_packet), run_time=0.55)
        self.play(DrawBorderThenFill(vessel), Create(vessel_link), FadeIn(chemical_sensor), FadeIn(wall_sensor),
                  run_time=1.0)
        self.at("tiny particles", lead=0)
        self.play(LaggedStart(*(GrowFromCenter(dot) for dot in molecules), lag_ratio=0.45), run_time=1.60)
        self.at("particular molecules")
        self.play(molecules.animate.shift(RIGHT * 2.02), run_time=1.74, rate_func=linear)
        self.at("chemical inputs", lead=0.45)
        chemical_label = heading("Chemical: blood chemistry", (-3.20, 1.53), GREEN, size=32)
        chemical_route = contour((2.55, 0.35), ((2.64, 0.72), (2.46, 1.01), (2.48, 1.48)), color=BLUE, width=3.8)
        chemical_packet = packet(chemical_route)
        self.play(FadeIn(chemical_label), activate(chemical_sensor), activate(wall_sensor), run_time=0.52)
        self.play(Create(chemical_route), FadeIn(chemical_packet), run_time=0.43)
        self.play(travel(chemical_packet, chemical_route), run_time=0.80, rate_func=linear)
        self.finish()


class S07MoreReceptors(SpokenScene):
    def construct(self):
        body = upright()
        self.add(surface(), body, tag())
        swatch, sample, cursor = heat_swatch()
        sensor = receptor(SENSOR)
        self.at("receptors can also")
        self.play(FadeIn(swatch), FadeIn(sensor), run_time=0.94)
        self.at("a change in temperature", lead=0.35)
        self.play(cooling(sample, cursor), run_time=1.47)
        self.play(activate(sensor), run_time=0.54)
        self.at("those sensors")
        thermo = heading("Thermoreceptor", (-3.19, 2.25), TEAL, size=35)
        self.play(FadeIn(thermo), run_time=0.81)
        self.at("some forces", lead=1.0)
        force = pressure(strong=True).shift(LEFT * 2.45)
        self.play(FadeOut(swatch), FadeOut(thermo), FadeOut(sensor), run_time=0.63)
        self.play(GrowFromEdge(force, LEFT), run_time=1.02)
        self.at("can harm", lead=0.75)
        force_label = heading("Potentially harmful force", (-3.25, 2.25), ORANGE, size=32)
        self.play(force.animate.shift(RIGHT * 2.45), FadeIn(force_label), run_time=1.63)
        self.at("sensors called nociceptors", lead=0.47)
        nociceptor = receptor(SENSOR)
        self.play(FadeIn(nociceptor), run_time=0.74)
        nociceptor_label = heading("Nociceptor", (-3.25, 2.25), TEAL, size=35)
        self.play(swap(force_label, nociceptor_label, run_time=0.82))
        self.at("respond to these")
        self.play(activate(nociceptor), run_time=0.72)
        self.at("potentially harmful inputs")
        self.play(force.animate.shift(LEFT * 0.55), nociceptor.animate.set_fill(TEAL, 0.36),
                  run_time=0.85)
        self.at("some nerve endings", lead=0.45)
        ending = contour((0.42, 1.07), ((0.70, 1.14), (1.03, 1.16), (1.17, 1.48)), color=BLUE, width=3.0)
        self.play(FadeOut(nociceptor_label), Create(ending), run_time=0.61)
        self.play(force.animate.shift(RIGHT * 0.55), activate(nociceptor), run_time=0.69)
        self.play(FadeOut(force), nociceptor.animate.set_fill(TEAL, 0.36), run_time=0.48)
        self.at("more than one kind", lead=0.11)
        swatch, sample, cursor = heat_swatch((-2.39, 1.06))
        self.play(FadeIn(swatch), run_time=0.59)
        self.play(cooling(sample, cursor), run_time=0.74)
        self.play(activate(nociceptor), run_time=0.46)
        self.finish()


class S08PredictInternal(SpokenScene):
    def construct(self):
        body, _, arm = elbow_picture(OPEN_ARM)
        upper, open_forearm = arm
        schematic = tag()
        self.add(surface(), body, upper, open_forearm, schematic)
        self.at("with your eyes closed", lead=0.37)
        eye = body[3]
        self.play(Indicate(eye, color=WHITE, scale_factor=1.6), run_time=1.0)
        self.at("picture bending your elbow")
        angle = ValueTracker(OPEN_ARM)
        forearm = always_redraw(lambda: bent_forearm(angle.get_value()))
        arc = always_redraw(lambda: angle_mark(angle.get_value()))
        self.remove(upper, open_forearm)
        self.add(arc, upper, forearm)
        self.play(angle.animate.set_value(3.51), run_time=2.32)
        self.at("as your hand nears")
        self.play(angle.animate.set_value(2.88), run_time=1.78)
        self.at("notice how far")
        self.play(angle.animate.set_value(2.54), run_time=1.75)
        self.at("where would a receptor")
        self.play(FadeIn(predict_card()), run_time=0.56)
        self.at("detect that change", lead=0)
        self.play(angle.animate.set_value(BENT_ARM), run_time=1.90, rate_func=rate_functions.ease_in_cubic)
        # Replace live geometry with the same static geometry used by the silent hold.
        self.remove(body, upper, forearm, arc, schematic)
        self.add(elbow_picture(BENT_ARM), schematic)
        self.finish()


class S09PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(surface(), elbow_picture(BENT_ARM), tag(), predict_card())
        self.wait(4.5)


class S10RevealInternal(SpokenScene):
    def construct(self):
        torso, still_arc, arm = elbow_picture(BENT_ARM)
        upper, still_forearm = arm
        sensor = receptor(ELBOW, opacity=0.93)
        joint_focus = Circle(radius=0.51, stroke_color=TEAL, stroke_width=5.5,
                             fill_color=TEAL, fill_opacity=0.63).move_to(pt(ELBOW))
        self.add(surface(), torso, still_arc, upper, still_forearm, tag(), joint_focus, sensor)
        self.at("receptors in your joints", lead=0)
        self.play(FadeOut(joint_focus), run_time=0.74)
        self.at("help track their position")
        joint_label = heading("Joint receptor", (-3.78, 1.24), TEAL, size=35)
        self.play(FadeIn(joint_label), run_time=0.72)
        angle = ValueTracker(BENT_ARM)
        forearm = always_redraw(lambda: bent_forearm(angle.get_value()))
        arc = always_redraw(lambda: angle_mark(angle.get_value()))
        self.remove(still_arc, upper, still_forearm)
        self.add(arc, upper, forearm)
        self.bring_to_front(sensor)
        self.at("as your elbow bends", lead=0.58)
        self.play(angle.animate.set_value(2.49), run_time=0.64)
        self.play(angle.animate.set_value(BENT_ARM), run_time=1.33)
        brain = hub()
        joint_path = contour((-0.55, -0.40), ((-0.20, 0.01), (0.43, 0.61), (0.85, 1.05)),
                             ((1.26, 1.51), (1.35, 1.95), (1.56, 2.32)), color=BLUE, width=6.0)
        signal = packet(joint_path)
        self.at("a message travels", lead=0.15)
        self.play(Create(joint_path), FadeIn(signal), run_time=0.75)
        self.play(travel(signal, joint_path, end=0.65), run_time=1.38, rate_func=linear)
        self.at("to the brain", lead=0.45)
        self.play(FadeIn(brain), travel(signal, joint_path, start=0.65), run_time=0.88)
        other_body = upright(eye_closed=True)
        self.at("other sensors inside")
        forearm.clear_updaters()
        arc.clear_updaters()
        self.play(FadeOut(VGroup(arc, upper, forearm, sensor, joint_path, brain, joint_label, signal)),
                  Transform(torso, other_body), run_time=0.82)
        internal = heading("Inside the body", (-3.22, 2.11), TEXT, size=33)
        interior = Ellipse(width=0.94, height=1.38, stroke_color=TEAL,
                           stroke_width=3.6).move_to(pt((1.95, 0.67)))
        region = DashedVMobject(interior, num_dashes=16, dashed_ratio=0.64)
        swatch, sample, cursor = heat_swatch((-3.08, 0.67))
        callout_end = interior.get_left() + LEFT * 0.12
        heat_callout = DashedLine(sample.get_right() + RIGHT * 0.12, callout_end,
                                  color="#AEB9CB", stroke_width=2.6, dash_length=0.13)
        self.play(FadeIn(internal), FadeIn(region), run_time=0.64)
        self.play(FadeIn(swatch), FadeIn(heat_callout), run_time=0.55)
        self.at("temperature changes", lead=0.30)
        self.play(cooling(sample, cursor), run_time=1.02)
        self.at("signs of possible harm", lead=0.38)
        harm = pressure(tip=(-2.11, 0.67), strong=True)
        harm_callout = DashedLine(harm.get_right() + RIGHT * 0.12, callout_end,
                                  color="#AEB9CB", stroke_width=2.6, dash_length=0.13)
        self.play(FadeOut(swatch), FadeOut(heat_callout), run_time=0.28)
        self.play(GrowFromEdge(harm, LEFT), FadeIn(harm_callout), run_time=1.03)
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        world, clock = sprint(), stopwatch()
        brain = hub(RUN_BRAIN, scale=0.52)
        ear = receptor(RUN_EAR).scale(0.55)
        self.add(surface(), world, tag(), clock)
        self.at("back at the blocks")
        self.play(world.face.animate.set_stroke(WHITE, 6), run_time=0.88)
        self.at("ear receptors", lead=0.36)
        self.play(FadeIn(ear), run_time=0.66)
        self.at("starting sound", lead=0.83)
        wave = sound((-3.08, 1.99))
        clock.start()
        self.play(Create(wave), run_time=0.63)
        self.play(wave.animate.shift(RIGHT * 1.75), run_time=1.27, rate_func=linear)
        self.play(activate(ear), FadeOut(wave), run_time=0.49)
        self.at("nerves carry a message")
        ear_path = contour((-0.40, 2.00), ((-0.05, 1.96), (0.20, 2.10), (-0.12, 2.34)),
                           color=BLUE, width=3.3)
        message = packet(ear_path).scale(0.65)
        self.play(FadeIn(brain), run_time=0.35)
        self.play(Create(ear_path), FadeIn(message), run_time=0.40)
        self.play(travel(message, ear_path), run_time=0.99)
        self.at("which sorts it")
        self.play(FadeOut(ear), FadeOut(message), FadeOut(ear_path),
                  brain[1].animate.set_stroke(WHITE, 3), run_time=0.79)
        self.at("brain sends messages")
        route = contour((-0.06, 2.31), ((0.19, 1.32), (0.97, 1.22), (1.63, 0.83)),
                        ((2.20, 0.54), (2.19, 0.08), (1.79, -0.38)),
                        ((1.49, -0.66), (0.83, -0.80), (1.06, -1.16)),
                        ((1.16, -1.32), (1.42, -1.52), RUN_LEG), color=BLUE, width=3.4)
        signal = packet(route)
        self.play(Create(route), FadeIn(signal), run_time=0.60)
        self.play(travel(signal, route), run_time=1.11, rate_func=linear)
        self.at("the leg muscles", lead=0)
        leg = muscle(RUN_LEG, angle=-0.49)
        self.play(FadeIn(leg), FadeOut(signal), FadeOut(route), run_time=0.62)
        self.at("the block sends the push", lead=0.65)
        contracted = muscle(RUN_LEG, angle=-0.49, tense=True)
        self.play(Transform(leg, contracted), Transform(world.front_leg, sprint_leg(True)),
                  world.face.animate.set_stroke(RED, 8), run_time=1.20)
        clock.stop()
        self.at("at every step", lead=0.15)
        self.play(FadeOut(leg), FadeOut(clock), FadeOut(world),
                  brain.animate.scale(3.6).move_to(pt((0.0, 0.15))), run_time=1.13)
        self.finish()


class S12End(EndCard):
    LINE = "Specialized receptors start nerve messages,\nand each step toward movement takes time."
