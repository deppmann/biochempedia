"""Two-way nerve traffic, drawn on one carried body schematic.

GREY: anatomy, nerve sheaths and chart axes. GOLD: brain, spinal cord and
central processing. BLUE: incoming sensory signals. ORANGE: outgoing motor
signals and muscle responses. YELLOW: the external heat or visual stimulus.
"""
from bp_parts import *
from bp_style import EndCard


# Body coordinates shared by the full view, the upper-body view and the chart.
HAND = (-3.24, 0.51)
ELBOW = (-2.20, 0.47)
SHOULDER = (-1.22, 1.12)
MUSCLE = (-1.72, 0.80)
CORD = (0, 0.75)
EYE = (-0.36, 2.46)
RIGHT_EYE = (0.36, 2.46)
BRAIN = (0, 2.77)
KNEE = (-0.83, -2.11)
THIGH = (-0.75, -1.53)
LUMBAR = (0, -0.64)
IN_ARM = (HAND, (-2.77, 0.43), ELBOW, SHOULDER, (-0.64, 0.88), CORD)
OUT_ARM = (CORD, (-0.66, 0.64), (-1.19, 0.85), MUSCLE)
IN_EYE = (EYE, (-0.3, 2.59), BRAIN)
IN_RIGHT_EYE = (RIGHT_EYE, (0.3, 2.59), BRAIN)
OUT_CHOICE = (
    BRAIN, (0, 2.22), (0, 1.69), (0, 0.49), (-0.67, 0.45),
    (-1.14, 0.64), (-1.99, 0.32), (-2.50, 0.28), (-3.11, 0.41),
)
IN_KNEE = (KNEE, (-0.92, -1.70), (-0.56, -1.15), LUMBAR)
OUT_KNEE = (LUMBAR, (-0.22, -0.98), THIGH)
REACH = (
    (-1.48, 1.38), (-2.25, 0.81), (-2.91, 0.76), (-3.23, 0.74),
    (-3.54, 0.57), (-3.48, 0.35), (-3.16, 0.28), (-2.80, 0.20),
    (-2.07, 0.22), (-1.53, 0.49), (-1.15, 0.74),
)
WITHDRAW = (
    (-1.48, 1.38), (-1.86, 0.57), (-2.02, 0.81), (-2.08, 1.15),
    (-2.22, 1.47), (-2.45, 1.41), (-2.51, 1.10), (-2.60, 0.78),
    (-2.29, 0.20), (-1.76, 0.24), (-1.15, 0.74),
)
ANATOMY_TOP = (
    (-0.39, 1.96), (-0.41, 2.15), (-0.66, 2.52), (-0.65, 2.93),
    (-0.46, 3.23), (0, 3.36), (0.46, 3.23), (0.65, 2.93),
    (0.66, 2.52), (0.41, 2.15), (0.39, 1.96), (0.48, 1.76),
    (1.11, 1.58), (1.48, 1.34), (1.69, 0.83), (1.88, 0.24),
    (2.10, -0.20), (2.43, -0.83), (2.38, -1.12), (2.18, -1.22),
    (1.99, -1.02), (1.65, -0.55), (1.36, -0.14), (1.06, 0.60),
)
ANATOMY_BASE = (
    (1.11, -1.12), (1.21, -1.81), (1.25, -2.41), (1.23, -2.99),
    (1.42, -3.19), (1.36, -3.36), (0.69, -3.36), (0.58, -3.16),
    (0.47, -2.61), (0.30, -1.74), (0, -1.09), (-0.30, -1.74),
    (-0.47, -2.61), (-0.58, -3.16), (-0.69, -3.36), (-1.36, -3.36),
    (-1.42, -3.19), (-1.23, -2.99), (-1.25, -2.41), (-1.21, -1.81),
    (-1.11, -1.12),
)
FULL = (1, 0, 0)
CNS_VIEW = (1.24, -0.33, -0.99)
UPPER = (1.25, 0.55, -1.05)
COMPACT = (0.69, -4.05, 0.32)


def xy(x, y):
    return np.array([x, y, 0.0])


def world_point(p, view=FULL):
    scale, x, y = view
    return xy(p[0] * scale + x, p[1] * scale + y)


def trace(points, color, width=5, opacity=1, view=FULL):
    return (VMobject()
            .set_points_as_corners([world_point(p, view) for p in points])
            .set_stroke(color, width, opacity)
            .set_cap_style(CapStyleType.ROUND))


def soft_polygon(points, radius=0.18, **style):
    """Round the corners of a closed teaching silhouette."""
    vertices = np.array([xy(*p) for p in points])
    before = vertices + radius * (np.roll(vertices, 1, axis=0) - vertices)
    after = vertices + radius * (np.roll(vertices, -1, axis=0) - vertices)
    shape = VMobject(**style).start_new_path(before[0])
    for i, vertex in enumerate(vertices):
        if i:
            shape.add_line_to(before[i])
        shape.add_cubic_bezier_curve_to(
            before[i] + (vertex - before[i]) * 2 / 3,
            after[i] + (vertex - after[i]) * 2 / 3,
            after[i],
        )
    return shape.close_path()


def silhouette(view=FULL, upper=False, withdrawn=False):
    base = ((1.11, -1.12), (0.82, -1.40), (-0.82, -1.40), (-1.11, -1.12)) if upper else ANATOMY_BASE
    arm = WITHDRAW if withdrawn else REACH
    points = (*ANATOMY_TOP, (0.96, -0.26), *base, (-0.96, -0.26),
              *reversed(arm), (-1.11, 1.58), (-0.48, 1.76))
    scale, x, y = view
    return soft_polygon(points, color=GREY, stroke_width=2.6, stroke_opacity=0.76,
                        fill_color=GREY, fill_opacity=0.48).scale(scale, about_point=ORIGIN).shift(xy(x, y))


def central(view=FULL):
    scale = view[0]
    brain = soft_polygon(
        ((-0.48, 2.69), (-0.47, 2.90), (-0.30, 3.06), (-0.09, 3.04),
         (0.05, 3.12), (0.27, 3.05), (0.43, 2.93), (0.48, 2.73),
         (0.33, 2.56), (0.12, 2.53), (0.02, 2.42), (-0.12, 2.54), (-0.35, 2.54)),
        radius=0.35, color=GOLD, fill_color=GOLD, fill_opacity=0.70, stroke_width=2.5,
    ).scale(scale, about_point=ORIGIN).shift(world_point((0, 0), view))
    cord = trace(((0, 2.52), (0, 1.7), (0, 0.7), (0, -0.88)), GOLD, 10 * scale, view=view)
    return VGroup(cord, brain)


def body(view=FULL, upper=False):
    return VGroup(silhouette(view, upper), central(view))


def protection(view):
    bone = "#B9C1CD"
    skull = trace(((-0.46, 2.22), (-0.65, 2.56), (-0.61, 2.97), (-0.42, 3.22),
                   (0, 3.33), (0.42, 3.22), (0.61, 2.97), (0.65, 2.56), (0.46, 2.22)),
                  bone, 3, view=view)
    backbone = VGroup(*[
        RoundedRectangle(width=0.53, height=0.20, corner_radius=0.07,
                         color=bone, stroke_width=4, fill_color=bone, fill_opacity=0.61).move_to(world_point((0, y), view))
        for y in np.arange(-0.80, 1.96, 0.23)
    ])
    return VGroup(skull, backbone).set_z_index(1)


def cranial(view=FULL, opacity=1):
    branches = (
        ((0.19, 2.64), (0.36, 2.48), (0.50, 2.45)),
        ((0.12, 2.55), (0.17, 2.26), (0.32, 2.12)),
        ((0.09, 2.48), (0.16, 2.09), (0.34, 1.83)),
    )
    return VGroup(*[trace([(sign * x, y) for x, y in branch], "#C9CED8", 9,
                          opacity, view) for branch in branches for sign in (-1, 1)])


def spinal(view=FULL, opacity=1):
    branches = (
        ((0, 1.39), (0.56, 1.27), (0.96, 1.36)),
        ((0, 0.75), (0.71, 0.96), (1.28, 1.13), (1.53, 0.53)),
        ((0, 0.3), (0.5, 0.35), (0.85, 0.58)),
        ((0, -0.12), (0.52, -0.09), (0.76, 0.09)),
        ((0, -0.5), (0.4, -0.46), (0.78, -0.31)),
        ((0, -0.82), (0.48, -1.23), (0.79, -1.78), (0.89, -2.46), (0.9, -3.1)),
    )
    arm = ((0, 0.75), (0.74, 0.95), (1.27, 1.14), (1.51, 0.44),
           (1.76, -0.26), (2.20, -0.96))
    return VGroup(*[trace([(sign * x, y) for x, y in branch], "#C9CED8", 9,
                          opacity, view) for branch in branches for sign in (-1, 1)],
                  trace(IN_ARM, "#C9CED8", 10, opacity, view),
                  trace(arm, "#C9CED8", 10, opacity, view))


def route(incoming, outgoing, view=FULL, opacity=1):
    return VGroup(trace(incoming, BLUE, 12, opacity, view),
                  trace(outgoing, ORANGE, 12, opacity, view))


def point_light(p, color, view=FULL, radius=0.12):
    return Dot(world_point(p, view), radius=radius, color=color)


def nerve_length(points):
    return float(np.linalg.norm(np.diff(np.array(points), axis=0), axis=1).sum())


def signal(points, color, seconds, view=FULL, length=2.45, thickness=20):
    """Send one finite pulse down a nerve at constant distance per second."""
    coords = np.array([world_point(p, view) for p in points])
    distances = np.r_[0, np.cumsum(np.linalg.norm(np.diff(coords, axis=0), axis=1))]
    distance = distances[-1]
    width = length * view[0]
    stroke_width = thickness * view[0]
    glow = VMobject().set_cap_style(CapStyleType.ROUND).set_z_index(3)

    def advance(mob, alpha):
        front = alpha * (distance + width)
        lo, hi = np.clip([front - width, front], 0, distance)
        positions = np.r_[lo, distances[(distances > lo) & (distances < hi)], hi]
        vertices = np.column_stack([np.interp(positions, distances, axis) for axis in coords.T])
        mob.set_points_as_corners(vertices).set_stroke(color, stroke_width, 0.98 if hi > lo else 0)

    return UpdateFromAlphaFunc(glow, advance, run_time=seconds, rate_func=linear, remover=True)


def pulse_through(incoming, outgoing, view, speed, delay=0):
    """Compare routes using the same path speed, with time for local processing."""
    first = signal(incoming, BLUE, (nerve_length(incoming) + 3.00) / speed,
                   view, length=3.00, thickness=24)
    second = signal(outgoing, ORANGE, (nerve_length(outgoing) + 3.00) / speed,
                    view, length=3.00, thickness=24)
    return Succession(first, Wait(delay), second)


def focus(point, color, view=FULL, radius=0.22, seconds=0.7):
    ring = Circle(radius=radius, color=color, stroke_width=5).move_to(world_point(point, view))
    return Succession(GrowFromCenter(ring, run_time=seconds * 0.42),
                      FadeOut(ring, scale=1.8, run_time=seconds * 0.58))


def muscle(view=FULL):
    scale = view[0]
    return (Ellipse(width=0.98 * scale, height=0.43 * scale, color=ORANGE,
                    fill_color=ORANGE, fill_opacity=0.85, stroke_width=2.5)
            .rotate(0.43).move_to(world_point(MUSCLE, view)))


def pan(view=FULL):
    scale, x, y = view
    shape = soft_polygon(
        ((-6.10, 0.10), (-4.87, 0.10), (-5.12, -0.35), (-5.88, -0.35)),
        color="#C8CFDA", stroke_width=5, fill_color=GREY, fill_opacity=0.68,
    )
    rim = Ellipse(width=1.33, height=0.29, color="#C8CFDA", stroke_width=3,
                  fill_color=BG, fill_opacity=0.5).move_to(xy(-5.48, 0.14))
    handle = trace(((-4.90, 0.20), (-4.44, 0.37), (-3.45, 0.48)), "#C8CFDA", 8)
    drawing = VGroup(shape, rim, handle)
    if view == UPPER:
        drawing.stretch(0.80, 0, about_point=xy(-3.45, 0.48))
    return drawing.scale(scale, about_point=ORIGIN).shift(xy(x, y))


def heat(view=FULL):
    core = Ellipse(width=0.99, height=0.46, stroke_width=0,
                   fill_color=YELLOW, fill_opacity=0.73).move_to(world_point((-3.51, 0.48), view))
    return VGroup(core, *[
        trace(((HAND[0] + x, HAND[1] + y), (HAND[0] + x * 2.0, HAND[1] + y * 2.0)),
              YELLOW, 10, view=view) for x, y in ((-0.21, 0.31), (0, 0.39), (0.23, 0.31))
    ])


def snack_icons():
    apple = VGroup(
        soft_polygon(((-0.40, 0.16), (-0.20, 0.36), (0, 0.28), (0.20, 0.36),
                      (0.40, 0.16), (0.33, -0.21), (0.15, -0.39), (0, -0.34),
                      (-0.15, -0.39), (-0.33, -0.21)),
                     color=YELLOW, stroke_width=3, fill_color=YELLOW, fill_opacity=0.65),
        trace(((0, 0.29), (0.08, 0.54)), YELLOW, 3),
    )
    cracker = VGroup(
        RoundedRectangle(width=0.73, height=0.70, corner_radius=0.12, color=YELLOW,
                         fill_color=YELLOW, fill_opacity=0.65, stroke_width=3),
        *[Dot(xy(x, y), radius=0.036, color=YELLOW) for x in (-0.18, 0.18) for y in (-0.16, 0.16)],
    )
    return VGroup(apple, cracker).scale(1.26).arrange(RIGHT, buff=0.48).move_to(xy(-4.22, 1.94))


def processing(view=FULL):
    points = ((-0.23, 2.72), (-0.07, 2.93), (0.23, 2.79))
    return points, VGroup(*[point_light(p, TEXT, view, radius=0.068) for p in points])


def label(text, color, x=3.95, y=0.30, size=32):
    return T(text, size, color).move_to(xy(x, y))


def scheme():
    return scope_tag(size=28, color=TEXT)


def concept_card(text, color, x, y, size=30):
    card = boxed_label(text, color, size=size, pad=0.24, fill_opacity=0.40)
    card.label.set_color(TEXT)
    return card.move_to(xy(x, y))


class S00Hook(SpokenScene):
    def construct(self):
        diagram = body()
        pan_drawing, rays = pan(), heat()
        pan_label = place_label(T("Hot pan", 32, YELLOW), pan_drawing, dirs=(DOWN,), buff=0.4)
        self.add(diagram, scheme(), pan_drawing)
        self.at("why does your hand")
        self.play(Create(rays), pan_drawing[0].animate.set_fill(YELLOW, opacity=0.82),
                  run_time=0.53)
        self.play(Transform(diagram[0], silhouette(withdrawn=True)), run_time=0.87)
        self.play(FadeIn(pan_label), FadeOut(rays), run_time=0.55)
        self.at("your fingers brush")
        self.play(Transform(diagram[0], silhouette()),
                  pan_drawing[0].animate.set_fill(GREY, opacity=0.68), run_time=0.95)
        self.at("hot pan and")
        self.play(Create(rays), pan_drawing[0].animate.set_fill(YELLOW, opacity=0.82), run_time=0.38)
        self.play(Transform(diagram[0], silhouette(withdrawn=True)), FadeOut(rays), run_time=0.8)
        self.play(FadeOut(pan_label), FadeOut(pan_drawing), run_time=0.45)

        self.at("picking a snack")
        snacks = snack_icons()
        eyes = trace(((-2.6, 2.12), (-1.61, 2.25), EYE), YELLOW, 4)
        snack_label = place_label(T("Picking a snack", 32, YELLOW), snacks, dirs=(UP,), buff=0.24)
        self.play(FadeIn(snacks), Transform(diagram[0], silhouette()), run_time=0.65)
        self.play(FadeIn(snack_label), Create(eyes), run_time=0.62)
        reply = route(IN_EYE, OUT_CHOICE)
        self.play(Create(reply[0]), run_time=0.52)
        self.play(focus(BRAIN, TEXT, radius=0.18, seconds=0.7))
        self.at("watch the paths")
        self.play(Create(reply[1]), run_time=0.68)
        self.play(signal(OUT_CHOICE, ORANGE, 1.52),
                  FadeOut(snacks), FadeOut(snack_label), FadeOut(eyes), run_time=1.52)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Two-Way Nerves: Fast Loops and Slower Choices"
    LESSON = "The Nervous System Highway"

    def construct(self):
        diagram = body()
        reply = route(IN_EYE, OUT_CHOICE, opacity=0.65)
        title = label(self.TITLE.replace(": ", ":\n").replace(" and ", " and\n"),
                      TEXT, x=4.10, y=1.36, size=39)
        lesson = label(self.LESSON, GOLD, x=4.05, y=2.55, size=28)
        rule = Line(xy(3.01, 0.33), xy(5.19, 0.33), color=GOLD, stroke_width=4)
        self.add(diagram, reply, scheme())
        self.play(FadeIn(VGroup(title, lesson, rule)),
                  signal(IN_EYE, BLUE, 0.40, length=0.40), run_time=0.40)
        self.play(signal(OUT_CHOICE, ORANGE, 1.20, length=1.3, thickness=25))
        self.play(FadeOut(reply), run_time=0.40)


class S02Cns(SpokenScene):
    def construct(self):
        diagram = body()
        frame = protection(CNS_VIEW)
        name = concept_card("Central nervous\nsystem", GOLD, 4.03, 1.95)
        brain = concept_card("Brain: choices\nand memory", GOLD, 4.03, 1.95)
        cord = concept_card("Spinal cord:\nrelay + reflexes", GOLD, 4.03, 1.95)
        self.add(diagram, scheme())
        self.at("start at the center")
        close = body(CNS_VIEW, upper=True)
        close[1][0].set_stroke(opacity=0.40)
        close[1][1].set_fill(opacity=0.26).set_stroke(opacity=0.60)
        self.play(Transform(diagram, close), run_time=1.48)
        self.at("brain and spinal cord")
        self.play(diagram[1][1].animate.set_fill(GOLD, opacity=0.95).set_stroke(opacity=1), run_time=0.56)
        self.play(diagram[1][0].animate.set_stroke(width=27, opacity=1), run_time=0.64)
        self.at("inside your skull")
        diagram[1].set_z_index(2)
        self.play(Create(frame[0]), diagram[1][1].animate.set_fill(GOLD, opacity=0.33),
                  diagram[1][0].animate.set_stroke(width=10), run_time=0.78)
        self.play(LaggedStart(*[GrowFromCenter(bone) for bone in frame[1]], lag_ratio=0.10), run_time=1.25)
        self.at("central nervous system")
        self.play(FadeIn(name), run_time=0.55)
        self.at("brain handles awareness")
        steps, activity = processing(CNS_VIEW)
        self.play(swap(name, brain), diagram[1][1].animate.set_fill(GOLD, opacity=1), run_time=0.72)
        self.play(LaggedStart(*[GrowFromCenter(node) for node in activity], lag_ratio=0.55), run_time=1.12)
        self.at("voluntary choices")
        self.play(focus(steps[-1], TEXT, CNS_VIEW, 0.12, 1.25),
                  diagram[1][1].animate.set_fill(GOLD, opacity=0.50), FadeOut(activity), run_time=1.25)
        self.at("spinal cord does")
        self.play(swap(brain, cord), signal(((0, -0.84), (0, 2.52)), GOLD, 1.2, CNS_VIEW))
        self.at("relay messages")
        self.play(signal(((0, 2.52), (0, -0.84)), GOLD, 1.45, CNS_VIEW))
        self.at("it also organizes")
        self.play(signal(IN_ARM, BLUE, 1.1, CNS_VIEW))
        self.play(focus(CORD, GOLD, CNS_VIEW, seconds=0.52))
        self.play(signal(OUT_ARM, ORANGE, 1.13, CNS_VIEW))
        self.play(FadeOut(cord), FadeOut(frame),
                  diagram[1][1].animate.set_fill(GOLD, opacity=0.70), run_time=0.58)
        self.finish()


class S03Pns(SpokenScene):
    def construct(self):
        diagram = body(CNS_VIEW, upper=True)
        head, branches = cranial(), spinal()
        name = label("Peripheral nervous system", TEXT, y=2.03)
        cranial_label = label("12 cranial nerve pairs", TEXT, y=1.47)
        spinal_label = label("31 spinal nerve pairs", TEXT, y=-1.47)
        self.add(diagram, scheme())
        self.at("that center connects")
        self.play(Transform(diagram, body()), run_time=1.05)
        self.play(LaggedStart(Create(head), Create(branches), lag_ratio=0.38), run_time=2.45)
        self.at("branching outer nerves")
        self.play(FadeIn(name), run_time=0.52)
        self.at("linking sensors")
        self.play(signal(IN_ARM, BLUE, 1.34, length=3.75, thickness=24),
                  branches.animate.set_stroke(opacity=0.34), run_time=1.34)
        self.at("muscles and organs")
        effector = muscle()
        motor_branch = trace(OUT_ARM, ORANGE, 15)
        self.play(Create(motor_branch), signal(OUT_ARM, ORANGE, 0.98, thickness=22),
                  GrowFromCenter(effector), run_time=0.98)
        self.play(FadeOut(effector), FadeOut(motor_branch), run_time=0.72)
        self.at("twelve pairs of")
        self.play(swap(name, cranial_label), branches.animate.set_stroke(opacity=0.22),
                  head.animate.set_stroke(width=11), run_time=0.95)
        self.at("serve your head")
        self.play(signal(((0, 2.64), (-0.26, 2.26), (-0.31, 1.81)), TEXT, 2.0, length=1.2, thickness=14),
                  signal(((0, 2.64), (0.26, 2.26), (0.31, 1.81)), TEXT, 2.0, length=1.2, thickness=14))
        self.at("thirty -one pairs")
        self.play(swap(cranial_label, spinal_label), head.animate.set_stroke(width=9, opacity=0.30), run_time=0.72)
        self.play(LaggedStart(*[b.animate.set_stroke(opacity=1) for b in branches],
                              lag_ratio=0.18), run_time=2.55)
        self.play(FadeOut(spinal_label), run_time=0.45)
        self.finish()


LANE_SENSOR = (-4.81, 0.90)
LANE_MUSCLE = (-4.81, -0.90)
LANE_IN = ((-4.04, 0.90), (4.25, 0.90))
LANE_OUT = ((4.25, -0.90), (-4.04, -0.90))


def arm_nerve():
    sheath = RoundedRectangle(width=8.65, height=3.5, corner_radius=0.46, color=GREY,
                              stroke_width=4, fill_color=GREY, fill_opacity=0.38)
    divider = DashedLine(xy(-3.9, 0), xy(3.9, 0), color=GREY, stroke_width=3, dash_length=0.25)
    hub = RoundedRectangle(width=0.85, height=3.5, corner_radius=0.33, color=GOLD,
                           stroke_width=4, fill_color=GOLD, fill_opacity=0.28).move_to(xy(5.05, 0))
    return VGroup(sheath, divider, hub)


def lane(points, color):
    start, end = xy(*points[0]), xy(*points[-1])
    return Arrow(start, end, color=color, buff=0.16,
                 stroke_width=7, max_tip_length_to_length_ratio=0.036)


class S04TwoLanes(SpokenScene):
    def construct(self):
        full = VGroup(body(), cranial(opacity=0.30), spinal())
        self.add(full, scheme())
        self.at("inside many limb nerves")
        arm = trace(IN_ARM, "#C9CED8", 10)
        self.play(Create(arm), run_time=0.78)
        cross_section = arm_nerve()
        cross_section[0].set_z_index(-2)
        self.play(FadeOut(full), FadeOut(arm), GrowFromPoint(cross_section[0], arm.get_center()),
                  run_time=0.92)
        self.play(Create(cross_section[1]), FadeIn(cross_section[2]), run_time=0.66)
        self.at("signals run in opposite")
        blue, orange = lane(LANE_IN, BLUE), lane(LANE_OUT, ORANGE)
        self.play(Create(blue), run_time=0.98)
        self.play(Create(orange), run_time=1.0)
        self.at("two -way highway")
        self.play(signal(LANE_IN, BLUE, 1.9), signal(LANE_OUT, ORANGE, 1.9))
        self.at("incoming sensory pathways")
        incoming = label("Sensory pathway (in)", BLUE, x=0, y=2.28, size=35)
        sensory_lane = RoundedRectangle(width=8.25, height=1.40, corner_radius=0.17,
                                        stroke_width=0, fill_color=BLUE, fill_opacity=0.24
                                        ).move_to(xy(0, 0.9)).set_z_index(-1)
        receptor = VGroup(*[Circle(radius=r, color=BLUE, stroke_width=3).move_to(xy(*LANE_SENSOR))
                            for r in (0.12, 0.26, 0.41)])
        self.play(FadeIn(incoming), run_time=0.60)
        self.at("sensory receptors")
        self.play(GrowFromCenter(receptor), FadeIn(sensory_lane), run_time=0.74)
        self.play(signal(LANE_IN, BLUE, 2.48, length=3.0))
        self.at("the center")
        self.play(focus((5.05, 0.90), GOLD, radius=0.17, seconds=0.68),
                  cross_section[2].animate.set_fill(GOLD, opacity=0.64), run_time=0.68)
        self.at("outgoing motor pathways")
        outgoing = label("Motor pathway (out)", ORANGE, x=0, y=-2.28, size=35)
        motor_lane = sensory_lane.copy().set_fill(ORANGE).move_to(xy(0, -0.9))
        self.play(FadeIn(outgoing), FadeIn(motor_lane), FadeOut(sensory_lane),
                  cross_section[2].animate.set_fill(GOLD, opacity=0.28), run_time=0.48)
        self.play(signal(LANE_OUT, ORANGE, 2.82, length=3.0))
        self.at("muscles or glands")
        effector = Ellipse(width=0.83, height=0.48, color=ORANGE, stroke_width=3,
                           fill_color=ORANGE, fill_opacity=0.68).move_to(xy(*LANE_MUSCLE))
        self.play(GrowFromCenter(effector), run_time=0.5)
        self.play(effector.animate.stretch(0.78, 0).stretch(1.22, 1), run_time=0.58)
        self.finish()


class S05GuidingIdea(SpokenScene):
    def construct(self):
        diagram = body()
        reflex = route(IN_ARM, OUT_ARM)
        choice = route(IN_EYE, OUT_CHOICE)
        arm_nerve_trace = trace(IN_ARM, GREY, 19)
        self.at("this highway explains")
        self.add(diagram, scheme())
        self.play(Create(arm_nerve_trace), run_time=0.90)
        self.play(focus(CORD, GOLD, seconds=0.55))
        self.at("response times differ")
        branching = VGroup(cranial(opacity=0.48), spinal(opacity=0.72))
        self.play(Create(branching), run_time=1.22)
        self.at("short spinal loops")
        short = concept_card("Short spinal loop", GOLD, 4.13, 0.36)
        long = concept_card("Longer brain route", GOLD, 4.13, 1.62)
        self.play(Create(reflex[0]), branching.animate.set_stroke(opacity=0.22), run_time=0.94)
        self.play(Create(reflex[1]), signal(IN_ARM, BLUE, 0.82), run_time=0.82)
        self.play(FadeIn(short), run_time=0.44)
        self.at("longer brain routes", lead=0.60)
        self.play(Create(choice[0]), FadeIn(long), run_time=0.63)
        self.play(Create(choice[1]), signal(OUT_CHOICE, ORANGE, 1.46), run_time=1.46)

        self.at("a reflex arc")
        self.play(FadeOut(long), FadeOut(short), FadeOut(branching), FadeOut(arm_nerve_trace),
                  choice.animate.set_stroke(opacity=0.14),
                  reflex.animate.set_stroke(opacity=0.20), run_time=0.74)
        arc_label = concept_card("Reflex arc", GOLD, 4.13, 0.36)
        self.play(FadeIn(arc_label), focus(HAND, BLUE, seconds=0.85))
        self.at("from a sensor")
        receptor = point_light(HAND, BLUE, radius=0.23)
        self.play(GrowFromCenter(receptor), run_time=0.5)
        self.play(signal(IN_ARM, BLUE, 1.25, length=3.3, thickness=24),
                  reflex[0].animate.set_stroke(opacity=1), run_time=1.25)
        self.at("spinal cord or brainstem")
        self.play(focus(CORD, GOLD, seconds=0.62))
        self.play(focus((0, 2.41), GOLD, radius=0.15, seconds=0.7),
                  diagram[1][0].animate.set_stroke(width=30), run_time=0.81)
        self.at("it ends at an effector")
        effector = muscle()
        self.play(signal(OUT_ARM, ORANGE, 0.92),
                  reflex[1].animate.set_stroke(opacity=1), run_time=0.92)
        self.play(GrowFromCenter(effector), swap(arc_label, concept_card("Effector:\nmuscle or gland", ORANGE, 4.22, 0.35)),
                  run_time=0.86)
        self.play(effector.animate.stretch(0.8, 0, about_point=effector.get_center()).stretch(1.2, 1),
                  run_time=0.78)
        self.finish()


class S06FiveSteps(SpokenScene):
    def construct(self):
        diagram = body(UPPER, upper=True)
        pan_drawing, rays = pan(UPPER), heat(UPPER)
        reflex = route(IN_ARM, OUT_ARM, UPPER)
        hub = point_light(CORD, GOLD, UPPER)
        receptor = point_light(HAND, BLUE, UPPER)
        effector = muscle(UPPER)

        def badge(text, color):
            return concept_card(text, color, 4.02, 1.49)

        self.add(diagram, scheme())
        self.at("watch all five parts")
        self.play(FadeIn(pan_drawing), run_time=1.35)
        self.at("fingers brush a hot")
        self.play(LaggedStart(*[Create(ray) for ray in rays], lag_ratio=0.3), run_time=1.1)
        self.at("skin receptors detect")
        first = badge("1. Sensory receptor", BLUE)
        self.play(GrowFromCenter(receptor), FadeOut(rays), run_time=0.55)
        self.play(FadeIn(first), run_time=0.52)
        self.at("sensory pathway carries")
        second = badge("2. Sensory pathway", BLUE)
        self.play(Create(reflex[0]), swap(first, second), run_time=1.02)
        self.play(signal(IN_ARM, BLUE, 2.06, UPPER))
        self.at("spinal cord relays")
        third = badge("3. Spinal cord", GOLD)
        self.play(GrowFromCenter(hub), diagram[1][1].animate.set_opacity(0.48), run_time=0.72)
        self.play(swap(second, third))
        self.at("locally instead of waiting")
        self.play(focus(CORD, GOLD, UPPER, radius=0.22, seconds=1.21))
        self.at("motor pathway carries")
        fourth = badge("4. Motor pathway", ORANGE)
        self.play(Create(reflex[1]), swap(third, fourth), run_time=0.88)
        self.play(signal(OUT_ARM, ORANGE, 1.53, UPPER))
        self.at("arm muscles pull")
        fifth = badge("5. Effector (muscle)", ORANGE)
        self.play(GrowFromCenter(effector), swap(fourth, fifth), run_time=0.79)
        self.play(FadeOut(reflex), FadeOut(receptor), FadeOut(hub),
                  Transform(diagram[0], silhouette(UPPER, upper=True, withdrawn=True)),
                  effector.animate.move_to(world_point((-1.70, 0.72), UPPER)).stretch(0.79, 0).stretch(1.18, 1),
                  run_time=1.26)
        self.finish()


def visual_cue(view):
    return trace(((1.32, 2.78), RIGHT_EYE), YELLOW, 6, view=view)


def process_steps(view, seconds, nodes):
    points = ((-0.23, 2.72), (-0.07, 2.93), (0.23, 2.79))
    beats = [AnimationGroup(GrowFromCenter(node, run_time=seconds / 3),
                            focus(p, GOLD, view, 0.1, seconds / 3))
             for p, node in zip(points, nodes)]
    return Succession(*beats)


def stopwatch():
    strip = RoundedRectangle(width=6.35, height=2.65, corner_radius=0.28, stroke_color=GREY,
                             stroke_width=3, fill_color=GREY, fill_opacity=0.37).move_to(xy(3.15, 0.32))
    clock = VGroup(
        Circle(radius=0.32, color=GOLD, stroke_width=3.5).move_to(xy(3.15, 1.95)),
        Line(xy(3.15, 2.27), xy(3.15, 2.42), color=GOLD, stroke_width=3.5),
        Line(xy(3.03, 2.42), xy(3.27, 2.42), color=GOLD, stroke_width=3.5),
        trace(((3.15, 2.12), (3.15, 1.95), (3.25, 1.88)), GOLD, 3),
    ).shift(UP * 0.18)
    start, end = 0.59, 5.72
    ticks = VGroup(*[
        Line(xy(x, 0.10), xy(x, 0.40 if i in (0, 10) else 0.28),
             color=TEXT, stroke_width=2.5) for i, x in enumerate(np.linspace(start, end, 11))
    ])
    track = Line(xy(start, 0.1), xy(end, 0.1), color=TEXT, stroke_width=3)
    return VGroup(strip, clock, ticks, track)


def second_bar():
    return Rectangle(width=5.13, height=0.44, stroke_width=0,
                     fill_color=GOLD, fill_opacity=0.82).move_to(xy(3.155, -0.24))


class S07BrainRouteAndMs(SpokenScene):
    def construct(self):
        diagram = body()
        self.add(diagram, scheme())
        self.at("choosing a snack")
        self.play(Transform(diagram, body(COMPACT)), run_time=0.8)
        vision = route(IN_RIGHT_EYE, OUT_CHOICE, COMPACT)
        cue = visual_cue(COMPACT)
        snacks = snack_icons().scale(0.83).move_to(xy(-1.94, 2.64))
        self.play(FadeIn(snacks), Create(cue), run_time=0.67)
        self.play(Create(vision[0]), run_time=0.74)
        self.at("with more processing steps")
        _, nodes = processing(COMPACT)
        self.play(process_steps(COMPACT, 1.55, nodes),
                  Succession(Wait(0.65), FadeOut(snacks, cue, run_time=0.85)))
        self.play(Create(vision[1]), signal(OUT_CHOICE, ORANGE, 1.55, COMPACT, thickness=22),
                  run_time=1.55)

        watch = stopwatch()
        self.at("scientists time fast")
        self.play(FadeIn(watch[0]), GrowFromCenter(watch[1]), run_time=0.77)
        self.play(Create(watch[3]), LaggedStart(*[Create(tick) for tick in watch[2]], lag_ratio=0.14),
                  run_time=0.80)
        self.at("in milliseconds")
        sweep = second_bar()
        self.play(Succession(GrowFromEdge(sweep, LEFT, rate_func=linear, run_time=1.0),
                             FadeOut(sweep, run_time=0.34)))
        self.at("one thousand milliseconds")
        milliseconds = label("1,000 ms", TEXT, x=4.57, y=0.98, size=36)
        seconds = label("1 second", TEXT, x=1.70, y=0.98, size=36)
        equals = label("=", GOLD, x=3.14, y=0.98, size=36)
        self.play(FadeIn(milliseconds), run_time=0.65)
        self.at("equal one second")
        self.play(FadeIn(seconds), FadeIn(equals), run_time=0.75)
        self.play(GrowFromEdge(sweep, LEFT, rate_func=linear, run_time=1.0))
        self.at("nerve signals move fast")
        self.play(signal(IN_RIGHT_EYE, BLUE, 0.76, COMPACT, length=0.46),
                  FadeOut(sweep, run_time=0.56))
        self.play(focus(BRAIN, TEXT, COMPACT, radius=0.14, seconds=0.70))
        self.play(signal(OUT_CHOICE, ORANGE, 1.88, COMPACT))
        self.play(FadeOut(nodes), run_time=0.44)
        self.finish()


QUESTION = "How much longer will the visual reaction take?"
OPTIONS = ("Slightly longer", "Twice as long", "About 10× or more")


def comparison_body():
    return body(COMPACT), route(IN_KNEE, OUT_KNEE, COMPACT), route(IN_RIGHT_EYE, OUT_CHOICE, COMPACT)


def comparison_chart():
    plot = Plot(box=(-1.04, 6.34, -1.01, 2.62), xr=(0, 3), yr=(0, 500),
                yticks=(0, 100, 200, 300, 400, 500), color="#B0B8C6", size=28)
    grid = VGroup(*[
        Line(plot.pt(0, y), plot.pt(3, y), color=GREY, stroke_width=1.6, stroke_opacity=0.42)
        for y in (100, 200, 300, 400, 500)
    ])
    heading = label("Adult response time (ms)", TEXT, x=1.65, y=3.12, size=32)
    return plot, grid, heading


def response_bar(plot, category, ms):
    width = 0.81
    ground = plot.pt(category, 0)
    top = plot.pt(category, ms)
    height = top[1] - ground[1]
    soft_edge = min(0.14, height * 0.25)
    bounds = np.linspace(top[1] - soft_edge, top[1], 5)
    bands = [(ground[1], bounds[0], 0.83), *zip(bounds[:-1], bounds[1:], (0.74, 0.55, 0.35, 0.17))]
    return VGroup(*[
        Rectangle(width=width, height=b - a, stroke_width=0, fill_color=ORANGE,
                  fill_opacity=alpha).move_to(xy(ground[0], (a + b) / 2))
        for a, b, alpha in bands
    ])


def measure_label(plot, category, text, color=TEXT):
    return label(text, color, x=plot.pt(category, 0)[0], y=-1.54, size=28)


def knee_measure(plot):
    tick = Line(plot.pt(0, 20), plot.pt(0, 20) + RIGHT * 0.12, color=ORANGE, stroke_width=3)
    bar = response_bar(plot, 0.54, 20)
    key = boxed_label("Knee reflex\n~20 ms", GREY, size=28, pad=0.11, fill_opacity=0.42)
    key.label.set_color(TEXT)
    key.move_to(xy(plot.pt(0.54, 0)[0] - 0.035, -1.54))
    return VGroup(tick, bar, key)


def visual_bound(plot):
    start = plot.pt(1.51, 200)
    finish = plot.pt(1.51, 500) + UP * 0.19
    arrow = Arrow(start, finish, buff=0, color=ORANGE, stroke_width=22,
                  max_tip_length_to_length_ratio=0.12)
    return arrow, measure_label(plot, 1.51, "Visual reaction\n>200 ms")


def choice_measure(plot):
    return response_bar(plot, 2.52, 500), measure_label(plot, 2.52, "Choice\n~500 ms")


def predict_card(complete=False):
    card = question_card(QUESTION, OPTIONS, y=-3.43, size=30, chip_size=28).shift(RIGHT * 0.50)
    for box, _ in card.chips:
        box.set_fill(GREY, opacity=0.48 if complete else 0.07)
    return card


def predict_backdrop():
    plot, grid, heading = comparison_chart()
    diagram, knee, choice = comparison_body()
    key = measure_label(plot, 1.51, "Visual reaction\n?")
    return VGroup(diagram, knee, choice, plot, grid, heading, knee_measure(plot), key)


class S08Predict(SpokenScene):
    def construct(self):
        diagram, knee, choice = comparison_body()
        plot, grid, heading = comparison_chart()
        measurement = knee_measure(plot)
        unknown = measure_label(plot, 1.51, "Visual reaction\n?")
        watch = stopwatch()
        equation = VGroup(label("1 second", TEXT, x=1.70, y=0.98, size=36),
                          label("=", GOLD, x=3.14, y=0.98, size=36),
                          label("1,000 ms", TEXT, x=4.57, y=0.98, size=36))
        self.add(diagram, choice, watch, equation)
        self.at("now compare measured adult")
        self.play(FadeOut(equation), run_time=0.36)
        self.play(ReplacementTransform(watch, grid), run_time=0.89)
        self.play(Create(plot.axes), FadeIn(heading), run_time=0.62)
        self.play(LaggedStart(*[FadeIn(VGroup(tick, number)) for tick, number in
                                zip(plot.ticks, plot.tick_labels)], lag_ratio=0.22), run_time=1.16)
        self.at("knee tap reflex")
        tap = Ellipse(width=1.48, height=0.72, color=YELLOW, stroke_width=4,
                      fill_color=YELLOW, fill_opacity=0.84)
        tap.next_to(world_point(KNEE, COMPACT), LEFT, buff=0)
        self.play(GrowFromCenter(tap), run_time=0.50)
        self.play(FadeOut(tap), Create(knee[0]),
                  signal(IN_KNEE, BLUE, 1.10, COMPACT, thickness=22), run_time=1.10)
        self.play(focus(LUMBAR, GOLD, COMPACT, radius=0.14, seconds=0.68))
        self.at("thigh muscle activity")
        self.play(Create(knee[1]), signal(OUT_KNEE, ORANGE, 0.94, COMPACT, thickness=22), run_time=0.94)
        thigh = Ellipse(width=0.59, height=0.91, stroke_width=2, color=ORANGE,
                        fill_color=ORANGE, fill_opacity=0.92).move_to(world_point(THIGH, COMPACT))
        self.play(GrowFromCenter(thigh), run_time=0.55)
        self.at("about 20 milliseconds")
        self.play(Create(measurement[0]), GrowFromEdge(measurement[1], DOWN),
                  FadeOut(thigh), run_time=0.56)
        self.play(FadeIn(measurement[2]), run_time=0.55)
        self.at("compare a voluntary")
        cue = Circle(radius=0.46, stroke_color=YELLOW, stroke_width=6,
                     fill_color=YELLOW, fill_opacity=0.85).move_to(xy(-2.71, 2.45))
        light = trace(((-3.18, 2.49), world_point(RIGHT_EYE, COMPACT)[:2]), YELLOW, 8)
        self.play(GrowFromCenter(cue), run_time=0.45)
        self.play(Create(light), FadeOut(cue), signal(IN_RIGHT_EYE, BLUE, 0.61, COMPACT), run_time=0.61)
        self.play(focus(BRAIN, GOLD, COMPACT, radius=0.16, seconds=0.45), FadeOut(light), run_time=0.45)
        self.play(signal(OUT_CHOICE, ORANGE, 1.58, COMPACT, length=3.45, thickness=24))
        self.play(FadeIn(unknown), run_time=0.55)
        card = predict_card()
        self.at("will it take")
        self.play(FadeIn(card.question), run_time=0.32)
        self.play(FadeIn(card.chips[0]), run_time=0.53)
        self.at("twice as long")
        self.play(FadeIn(card.chips[1]), run_time=0.70)
        self.at("about ten times")
        self.play(FadeIn(card.chips[2]), run_time=1.40)
        self.at("or more", lead=-0.80)
        self.play(*[box.animate.set_fill(GREY, opacity=0.48) for box, _ in card.chips],
                  rate_func=linear, run_time=0.57)
        self.finish()


class S09PredictPause(PredictPause):
    def backdrop(self):
        return predict_backdrop()

    def construct(self):
        self.add(self.backdrop(), predict_card(complete=True))
        self.wait(self.narration_s)


class S10Reveal(SpokenScene):
    def construct(self):
        diagram, knee, choice = comparison_body()
        plot, grid, heading = comparison_chart()
        measurement = knee_measure(plot)
        unknown = measure_label(plot, 1.51, "Visual reaction\n?")
        note = scope_tag("Drawn to scale", size=28, color=TEXT)
        card = predict_card(complete=True)
        self.add(diagram, knee, choice, plot, grid, heading, measurement, unknown, card)
        self.at("about 10 times")
        winner = card.chips[2]
        self.play(winner[0].animate.set_fill(GOLD, opacity=0.52).set_stroke(GOLD),
                  FadeOut(card.chips[0]), FadeOut(card.chips[1]), FadeOut(card.question),
                  rate_func=linear, run_time=0.36)
        self.at("in adult tests")
        self.play(FadeOut(winner), FadeIn(note), run_time=0.67)
        self.at("visual reactions took")
        self.play(signal(OUT_CHOICE, ORANGE, 1.02, COMPACT, thickness=22))
        self.at("over 200 milliseconds")
        lower_bound, key = visual_bound(plot)
        self.play(GrowArrow(lower_bound),
                  grid[1].animate.set_stroke(ORANGE, width=5.5, opacity=0.85), run_time=1.26)
        self.play(swap(unknown, key), run_time=0.66)

        self.at("divide visual reaction time")
        words = boxed_label("Visual time ÷ reflex time", GREY, size=36, fill_opacity=0.52)
        words.label.set_color(TEXT)
        words.move_to(xy(0, -3.13))
        self.play(FadeIn(words))
        self.at("reflex time to compare")
        self.play(Indicate(measurement[1], color=GOLD, scale_factor=1), run_time=0.85)
        terms = VGroup(boxed_label("200", GOLD, size=38, fill_opacity=0.40), M("÷", size=40),
                       boxed_label("20", GOLD, size=38, fill_opacity=0.40), M("=", size=40),
                       boxed_label("10×", GOLD, size=38, fill_opacity=0.40))
        for i in (0, 2, 4):
            terms[i].label.set_color(TEXT)
        terms.arrange(RIGHT, buff=0.25).move_to(xy(0, -3.13))
        self.at("200 divided by 20")
        self.play(swap(words, terms[0]), run_time=0.55)
        self.at("divided by 20")
        self.play(FadeIn(terms[1]), run_time=0.39)
        self.at("20 equals 10")
        self.play(FadeIn(terms[2]), terms[0].box.animate.set_fill(GREY, opacity=0.22).set_stroke(GREY), run_time=0.27)
        self.play(FadeIn(terms[3]), run_time=0.27)
        self.play(FadeIn(terms[4]), terms[2].box.animate.set_fill(GREY, opacity=0.22).set_stroke(GREY), run_time=0.38)
        self.play(terms[4].box.animate.set_fill(GOLD, opacity=0.48), run_time=0.47)
        self.at("adding a choice")
        self.play(FadeOut(terms), run_time=0.57)
        self.at("near half a second")
        choice_bar, choice_key = choice_measure(plot)
        self.play(GrowFromEdge(choice_bar, DOWN), run_time=1.54)
        self.play(FadeIn(choice_key), run_time=0.72)
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        small, knee, small_choice = comparison_body()
        plot, grid, heading = comparison_chart()
        grid[1].set_stroke(ORANGE, width=5.5, opacity=0.85)
        chart = VGroup(plot, grid, heading, knee_measure(plot), *visual_bound(plot), *choice_measure(plot),
                       scope_tag("Drawn to scale", size=28, color=TEXT))
        reflex = route(IN_ARM, OUT_ARM, opacity=0.38)
        choice = route(IN_RIGHT_EYE, OUT_CHOICE, opacity=0.38)
        self.add(small, knee, small_choice, chart)
        self.at("pathway length and processing")
        self.play(FadeOut(chart), FadeOut(knee), FadeOut(small_choice), run_time=0.52)
        self.play(Transform(small, body()), run_time=0.75)
        self.play(FadeIn(reflex), FadeIn(choice), FadeIn(scheme()), run_time=0.55)
        _, nodes = processing()
        speed, processing_time = 4.14, 1.22
        toward_brain = signal(IN_RIGHT_EYE, BLUE, (nerve_length(IN_RIGHT_EYE) + 3.00) / speed,
                             length=3.00, thickness=24)
        later_command = signal(OUT_CHOICE, ORANGE, (nerve_length(OUT_CHOICE) + 3.00) / speed,
                               length=3.00, thickness=24)
        self.play(AnimationGroup(pulse_through(IN_ARM, OUT_ARM, FULL, speed, delay=0.19),
                                 Succession(toward_brain, process_steps(FULL, processing_time, nodes),
                                            later_command)))
        self.at("handle quick spinal loops")
        arm_muscle = muscle().scale(1.18)
        self.play(GrowFromCenter(arm_muscle), signal(OUT_ARM, ORANGE, 0.94, thickness=22),
                  reflex.animate.set_stroke(opacity=1), choice.animate.set_stroke(opacity=0.20), run_time=0.94)
        self.play(arm_muscle.animate.stretch(0.74, 0).stretch(1.21, 1), run_time=0.41)
        self.at("slower brain choices")
        self.play(FadeOut(arm_muscle), signal(OUT_CHOICE, ORANGE, 1.96, length=3.78, thickness=24),
                  choice.animate.set_stroke(opacity=1), reflex.animate.set_stroke(opacity=0.30), run_time=1.96)
        self.play(FadeOut(nodes), run_time=0.28)
        self.at("automatic organ control")
        heart = soft_polygon(((0.47, 0.32), (0.26, 0.58), (0.23, 0.78), (0.38, 0.93),
                              (0.55, 0.88), (0.64, 0.78), (0.78, 0.84), (0.91, 0.69),
                              (0.88, 0.51), (0.70, 0.35)),
                             color=TEXT, stroke_width=3.5, fill_color=TEXT, fill_opacity=0.90)
        eyes = VGroup(*[Ellipse(width=0.20, height=0.11, color=TEXT, stroke_width=2.5)
                        .move_to(xy(*eye)) for eye in (EYE, RIGHT_EYE)])
        self.play(GrowFromCenter(heart.scale(1.42).shift(RIGHT * 0.10)),
                  choice.animate.set_stroke(opacity=0.30), run_time=0.77)
        self.play(Create(eyes), run_time=0.57)
        self.at("measured nerve speeds")
        self.play(signal(IN_ARM, BLUE, 1.42, length=2.7, thickness=22),
                  signal(OUT_CHOICE, ORANGE, 1.91, length=3.45, thickness=22))
        self.finish()


class S12End(EndCard):
    LINE = "Short spinal loops rush reflexes; longer brain routes guide slower choices."
