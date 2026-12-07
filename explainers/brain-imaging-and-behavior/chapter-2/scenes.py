"""How Hemispheres Specialize. All anatomy and signal paths are schematic."""

from bp_parts import *
from bp_style import EndCard

# Colour map: pale grey anatomy, teal left hemisphere, violet right hemisphere,
# gold neural signals, amber blood oxygenation, coral interruption.
VIOLET = "#A888E0"
AMBER = "#E58A47"
ANATOMY = "#C4CBD8"
ANATOMY_FILL = "#303849"
BUBBLE_FILL = "#546075"
SLATE = "#3C4659"
CORAL = RED
LEFT_FILL = "#24505A"
RIGHT_FILL = "#463960"
LEFT_FOCUS = "#2D737C"
RIGHT_FOCUS = "#655181"
LEFT_DIM = "#1A333C"
RIGHT_DIM = "#2F263F"
FIXATION = "#EEF1FA"

LESSON_TITLE = "Nervous System Architecture, Brain Imaging and Behavior"
DETAIL = (0.0, -0.18, 0.94)
INSET = (0.52, 1.59, 0.56)
VISION = (0.0, -1.61, 0.63)
SCAN = (-0.85, -0.12, 0.92)
FINGERS = (-4.37, -1.02)
GRIP = (-4.06, -0.78)
QUESTION = "Can speech learn the object?"


def point(x, y):
    return np.array([x, y, 0.0])


def anatomy_path(start, segments, stroke=ANATOMY, width=3, fill=None):
    path = VMobject(stroke_color=stroke, stroke_width=width)
    path.start_new_path(point(*start))
    for handle_a, handle_b, end in segments:
        path.add_cubic_bezier_curve_to(point(*handle_a), point(*handle_b), point(*end))
    if fill is not None:
        path.close_path()
        path.set_fill(fill, opacity=1)
    return path


def track(points, color, width=4, opacity=1):
    line = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    line.set_points_as_corners([point(*xy) for xy in points])
    return line


def hemisphere(side):
    """A posterior silhouette with simplified cortical folds."""
    color, fill = (TEAL, LEFT_FILL) if side < 0 else (VIOLET, RIGHT_FILL)
    outline = anatomy_path(
        (-0.16, 0.90),
        [
            ((-0.20, 1.48), (-0.04, 2.32), (-0.82, 2.42)),
            ((-1.24, 2.69), (-1.92, 2.49), (-2.18, 2.27)),
            ((-2.99, 2.40), (-3.67, 1.84), (-3.73, 1.27)),
            ((-4.23, 1.00), (-4.31, 0.40), (-4.05, -0.04)),
            ((-4.31, -0.62), (-4.03, -1.23), (-3.54, -1.42)),
            ((-3.44, -2.03), (-2.82, -2.25), (-2.35, -2.13)),
            ((-1.98, -2.50), (-1.37, -2.48), (-0.98, -2.14)),
            ((-0.37, -2.14), (-0.09, -1.69), (-0.20, -1.17)),
            ((-0.18, -0.41), (-0.08, 0.31), (-0.16, 0.90)),
        ],
        stroke=color, width=4.8, fill=fill,
    )
    folds = VGroup(
        anatomy_path((-3.62, 1.22), [
            ((-3.17, 1.43), (-3.03, 0.95), (-2.58, 0.94)),
            ((-1.99, 0.95), (-2.20, 1.68), (-1.72, 1.77)),
            ((-1.39, 1.87), (-1.26, 1.64), (-1.02, 1.68)),
        ], color, 2.3),
        anatomy_path((-3.96, -0.34), [
            ((-3.47, 0.16), (-3.04, -0.42), (-2.81, 0.05)),
            ((-2.59, 0.53), (-2.14, 0.48), (-1.82, 0.21)),
        ], color, 2.3),
        anatomy_path((-3.48, -1.36), [
            ((-3.02, -1.49), (-2.94, -0.91), (-2.53, -0.95)),
            ((-2.04, -1.02), (-2.14, -1.62), (-1.64, -1.65)),
            ((-1.30, -1.68), (-1.22, -1.33), (-0.94, -1.19)),
        ], color, 2.3),
        anatomy_path((-2.26, -2.08), [
            ((-2.17, -1.91), (-2.13, -1.69), (-2.24, -1.51)),
        ], color, 2.3),
        anatomy_path((-1.17, 1.07), [
            ((-1.38, 0.82), (-1.35, 0.49), (-1.15, 0.31)),
        ], color, 2.3),
    ).set_stroke(opacity=0.46)
    # Manim may promote animated children to scene-level objects. Keep the
    # folds and bridge above the silhouette even after a fill changes.
    half = VGroup(outline.set_z_index(-1), folds.set_z_index(1))
    if side > 0:
        half.flip(UP, about_point=ORIGIN)
    return half


def registration(view, x, y):
    cx, cy, scale = view
    return point(cx + scale * x, cy + scale * y)


def bundle_height(x):
    return 0.81 - 0.25 * x**2


def callosum(view, gap=0.0):
    """A fiber bundle under the medial margins, split without moving the hemispheres."""
    chunks = [(-1.38, 1.38)] if gap == 0 else [(-1.38, -gap), (gap, 1.38)]
    pieces = VGroup()
    for low, high in chunks:
        xs = np.linspace(low, high, 31)
        center = [bundle_height(x) for x in xs]
        ribbon = Polygon(
            *[registration(view, x, y + 0.17) for x, y in zip(xs, center)],
            *[registration(view, x, y - 0.17) for x, y in reversed(list(zip(xs, center)))],
            stroke_color=ANATOMY, stroke_width=1.5, fill_color=ANATOMY, fill_opacity=1,
        )
        strands = VGroup(*[
            VMobject(stroke_color="#657084", stroke_width=1.25).set_points_as_corners(
                [registration(view, x, y + offset) for x, y in zip(xs, center)]
            ) for offset in (-0.085, 0.0, 0.085)
        ])
        pieces.add(VGroup(ribbon, strands))
    return pieces.set_z_index(2)


def cut_ends(view, emphasized=False):
    width = 7 if emphasized else 4
    return VGroup(*[
        Line(registration(view, x, bundle_height(x) - 0.18),
             registration(view, x, bundle_height(x) + 0.18),
             color=CORAL, stroke_width=width)
        for x in (-0.22, 0.22)
    ]).set_z_index(2)


def brain(view, cut=False):
    cx, cy, scale = view
    halves = VGroup(hemisphere(-1), hemisphere(1)).scale(scale, about_point=ORIGIN).shift(point(cx, cy))
    bridge = callosum(view, 0.22 if cut else 0)
    if cut:
        bridge.add(cut_ends(view))
    return VGroup(halves, bridge)


def cortex_patch(view, location, color, strength=0.24, radius=0.68):
    center = registration(view, *location)
    screen_radius = view[2] * radius
    rim = Circle(radius=screen_radius, color=color, stroke_width=2.5,
                 fill_color=color, fill_opacity=strength).move_to(center)
    core = Dot(center, radius=screen_radius * 0.22, color=color)
    return VGroup(rim, core).set_z_index(3)


def cup():
    mug = RoundedRectangle(corner_radius=0.13, width=0.59, height=0.66,
                           stroke_color=ANATOMY, stroke_width=2.6,
                           fill_color=SLATE, fill_opacity=1).move_to(point(-5.53, -1.17))
    handle = ArcBetweenPoints(point(-5.24, -0.99), point(-5.24, -1.36),
                              angle=-PI, color=ANATOMY, stroke_width=2.6)
    lip = Ellipse(width=0.56, height=0.13, stroke_color=ANATOMY, stroke_width=2,
                  fill_color=BG, fill_opacity=1).move_to(point(-5.53, -0.87))
    return VGroup(handle, mug, lip)


def seated_body():
    torso = anatomy_path(
        (0.14, -0.14),
        [
            ((-0.53, -0.38), (-0.56, -0.93), (-0.39, -1.65)),
            ((-0.35, -2.03), (-0.01, -2.37), (0.52, -2.43)),
            ((1.10, -2.47), (1.96, -2.54), (2.25, -2.15)),
            ((2.36, -1.61), (2.28, -0.99), (1.92, -0.57)),
            ((1.62, -0.24), (1.36, -0.14), (1.19, 0.32)),
            ((0.92, 0.34), (0.63, 0.16), (0.14, -0.14)),
        ], fill=ANATOMY_FILL,
    )
    head = anatomy_path(
        (-0.77, -0.29),
        [
            ((-1.42, 0.24), (-2.03, 1.53), (-1.66, 2.34)),
            ((-1.37, 3.02), (-0.42, 3.24), (0.56, 3.19)),
            ((1.54, 3.18), (2.45, 2.74), (2.65, 1.95)),
            ((2.70, 1.63), (2.66, 1.53), (2.87, 1.33)),
            ((3.02, 1.20), (2.89, 1.08), (2.69, 1.05)),
            ((2.72, 0.88), (2.67, 0.85), (2.65, 0.72)),
            ((2.66, 0.42), (2.34, 0.27), (2.00, 0.28)),
            ((1.60, 0.29), (1.35, 0.07), (1.46, -0.42)),
            ((0.89, -0.34), (0.51, 0.01), (0.15, -0.33)),
            ((-0.14, -0.56), (-0.52, -0.50), (-0.77, -0.29)),
        ], fill=ANATOMY_FILL,
    )
    seat = anatomy_path((0.11, -2.63), [
        ((1.35, -2.61), (2.47, -2.90), (2.57, -2.29)),
        ((2.69, -1.85), (2.81, -1.25), (2.68, -0.74)),
    ], GREY, 5)
    spine = anatomy_path((0.53, 0.45), [
        ((0.43, -0.10), (0.22, -0.52), (0.43, -1.11)),
        ((0.57, -1.55), (0.72, -1.81), (0.79, -2.29)),
    ], ANATOMY, 7)
    desk = track([(-6.17, -3.19), (-6.17, -1.54), (-0.86, -1.54)], GREY, 3)
    return VGroup(seat, desk, torso, head, spine)


def hand_setup(resting=False):
    """The left forearm and hand form one silhouette, with an articulated grip."""
    arm = anatomy_path(
        (0.12, -0.26),
        [
            ((-0.49, -0.30), (-0.59, -0.96), (-1.24, -1.04)),
            ((-2.24, -1.03), (-2.87, -0.94), (-3.59, -0.94)),
            ((-3.83, -0.88), (-4.18, -0.74), (-4.46, -0.83)),
            ((-4.68, -1.03), (-4.49, -1.29), (-4.20, -1.31)),
            ((-3.97, -1.37), (-3.74, -1.29), (-3.51, -1.30)),
            ((-2.71, -1.39), (-1.82, -1.69), (-1.04, -1.68)),
            ((-0.34, -1.60), (0.17, -1.38), (0.53, -0.94)),
        ],
        fill=ANATOMY_FILL, width=3,
    )
    fingers = VGroup(
        anatomy_path((-4.46, -0.91), [
            ((-4.37, -1.03), (-4.22, -1.04), (-4.11, -0.98)),
        ], ANATOMY, 2.6),
        anatomy_path((-4.53, -1.07), [
            ((-4.43, -1.20), (-4.16, -1.22), (-4.03, -1.12)),
        ], ANATOMY, 2.6),
    )
    group = VGroup(arm, fingers)
    if resting:
        group.stretch(0.55, 0, about_point=point(0.18, -0.55)).shift(DOWN * 0.23)
    return group


def screen():
    front = Polygon(point(-3.18, -1.47), point(-2.29, -1.49), point(-2.29, 0.66),
                    point(-3.18, 0.79), color=ANATOMY, stroke_width=2.6,
                    fill_color=SLATE, fill_opacity=1)
    side = Polygon(point(-3.18, 0.79), point(-3.38, 0.61), point(-3.38, -1.46),
                   point(-3.18, -1.47), color=GREY, stroke_width=2.3,
                   fill_color=ANATOMY_FILL, fill_opacity=1)
    foot = track([(-3.53, -1.48), (-2.07, -1.48)], ANATOMY, 3.5)
    return VGroup(front, side, foot)


def speech_bubble(tail=(-1.10, 2.22), body=(-2.55, 2.82)):
    bx, by = body
    tx, ty = tail
    rx, ry = 1.05, 0.50
    return anatomy_path(
        (bx + 0.65, by - 0.42),
        [
            ((bx + 0.80, by - 0.50), (tx - 0.15, ty + 0.12), (tx, ty)),
            ((tx - 0.05, ty + 0.20), (bx + 0.88, by - 0.36), (bx + 0.90, by - 0.25)),
            ((bx + 1.15, by + 0.10), (bx + 0.75, by + ry), (bx, by + ry)),
            ((bx - 0.75, by + ry), (bx - rx, by + 0.35), (bx - rx, by)),
            ((bx - rx, by - 0.35), (bx - 0.75, by - ry), (bx, by - ry)),
            ((bx + 0.30, by - ry), (bx + 0.50, by - 0.46), (bx + 0.65, by - 0.42)),
        ], fill=BUBBLE_FILL, width=3.1,
    )


def object_in_hand(kind):
    if kind == "unknown":
        item = Polygon(point(-0.36, -0.10), point(-0.22, 0.18), point(0.04, 0.28),
                       point(0.36, 0.01), point(0.17, -0.20), point(-0.11, -0.24),
                       color=ANATOMY, stroke_width=2.3, fill_color="#747F94", fill_opacity=1)
    elif kind == "brush":
        handle = RoundedRectangle(width=0.85, height=0.15, corner_radius=0.07,
                                  color=ANATOMY, stroke_width=1.8,
                                  fill_color="#747F94", fill_opacity=1)
        head = RoundedRectangle(width=0.29, height=0.24, corner_radius=0.06,
                                color=ANATOMY, stroke_width=1.8,
                                fill_color=SLATE, fill_opacity=1).move_to(point(-0.35, 0.02))
        item = VGroup(handle, head)
    else:
        shaft = RoundedRectangle(width=0.75, height=0.13, corner_radius=0.06,
                                 color=ANATOMY, stroke_width=1.8,
                                 fill_color="#747F94", fill_opacity=1)
        loop = Circle(radius=0.18, color=ANATOMY, stroke_width=2.6,
                      fill_color=SLATE, fill_opacity=1).move_to(point(-0.33, 0))
        teeth = track([(0.16, 0), (0.16, -0.15), (0.32, -0.15), (0.32, 0)], ANATOMY, 3)
        item = VGroup(shaft, teeth, loop)
    return item.move_to(point(*GRIP)).rotate(-0.21)


def cutaway(cut=False, resting=False):
    """Shared set, with the brain removable as the view tightens."""
    setup = VGroup(seated_body(), hand_setup(resting), cup()).set_z_index(-2)
    return setup, brain(INSET, cut=cut)


def schematic():
    return scope_tag(size=28, color=ANATOMY)


def pulse_dot(position, radius=0.2):
    return Dot(position, radius=radius, color=GOLD,
               stroke_color=FIXATION, stroke_width=1.3).set_z_index(5)


TOUCH_REGION = (2.48, -0.55)
SPEECH_REGION = (-2.18, -0.52)
VISION_REGION = (2.12, -1.42)


def touch_route():
    """Aggregate crossing, with no indicated anatomical crossing point."""
    start = point(*FINGERS)
    end = registration(INSET, *TOUCH_REGION)
    first = point(-1.25, -1.19)
    middle = point(0.64, -0.86)
    line = VMobject(stroke_color=GOLD, stroke_width=10)
    line.start_new_path(start)
    line.add_cubic_bezier_curve_to(start + RIGHT * 0.6, first + LEFT * 0.7, first)
    line.add_cubic_bezier_curve_to(first + RIGHT * 0.65, middle + LEFT * 0.6, middle)
    line.add_cubic_bezier_curve_to(middle + RIGHT * 0.8, end + DOWN * 0.95, end)
    return line.set_z_index(4)


def transfer_route(view):
    start = registration(view, *TOUCH_REGION)
    end = registration(view, *SPEECH_REGION)
    line = VMobject(stroke_color=GOLD, stroke_width=10)
    line.start_new_path(start)
    line.add_cubic_bezier_curve_to(
        registration(view, 2.45, 0.34), registration(view, 1.15, 0.64),
        registration(view, 0.0, 0.81),
    )
    line.add_cubic_bezier_curve_to(
        registration(view, -1.16, 0.73), registration(view, -2.06, 0.33), end,
    )
    return line.set_z_index(4)


def color_halves(head, left, right):
    head[0][0][0].set_fill(left)
    head[0][1][0].set_fill(right)


def focus_halves(head, left, right):
    return AnimationGroup(head[0][0][0].animate.set_fill(left),
                          head[0][1][0].animate.set_fill(right))


def predicted_view():
    setup, head = cutaway(cut=True)
    color_halves(head, LEFT_DIM, RIGHT_DIM)
    marker = pulse_dot(point(*FINGERS))
    question = question_card(QUESTION, size=36, y=-3.04)
    return setup, head, marker, question


def speech_label(view):
    target = Dot(registration(view, *SPEECH_REGION), radius=0.30)
    if view == INSET:
        return T("Speech", 30, TEAL).move_to(point(-3.07, 1.67))
    return place_label(T("Speech", 30, TEAL), target, dirs=(UP,), buff=0.40)


def fixation_field(y=2.81, width=6.55):
    half_w = width / 2
    field = RoundedRectangle(width=width, height=0.94, corner_radius=0.15,
                             stroke_color=ANATOMY, stroke_width=2.5,
                             fill_color=ANATOMY_FILL, fill_opacity=1).move_to(point(0, y))
    divider = Line(point(0, y - 0.46), point(0, y + 0.46),
                   color=ANATOMY, stroke_width=2)
    dot = Dot(point(0, y), radius=0.099, color=FIXATION)
    half = RoundedRectangle(width=half_w - 0.12, height=0.80, corner_radius=0.11,
                            stroke_width=0, fill_color=VIOLET, fill_opacity=0.46)
    half.move_to(point(-half_w / 2, y))
    return field, divider, dot, half


def eye(center_x):
    center = point(center_x, 1.35)
    cup_outline = Ellipse(width=1.43, height=0.89, stroke_color=ANATOMY, stroke_width=2.8,
                          fill_color=ANATOMY_FILL, fill_opacity=1).move_to(center)
    lens = ArcBetweenPoints(center + point(-0.22, 0.32), center + point(0.22, 0.32),
                             angle=1.65, color=ANATOMY, stroke_width=2)
    retina = Arc(radius=0.43, start_angle=PI + 0.22, angle=PI - 0.44,
                 arc_center=center + UP * 0.08, color=ANATOMY, stroke_width=3.7)
    return VGroup(cup_outline, lens, retina)


def optic_routes():
    nasal, temporal = (-1.46, 1.11), (2.15, 1.11)
    light = [track([(-2.42, 2.58), endpoint], VIOLET, 2.7, 0.84)
             for endpoint in (nasal, temporal)]
    rim = registration(VISION, *VISION_REGION)
    crosses = anatomy_path(nasal, [
        ((-1.26, 0.62), (-0.22, 0.48), (0.25, 0.10)),
        ((0.71, -0.25), (0.77, -1.75), (rim[0], rim[1])),
    ], GOLD, 9.5)
    stays = anatomy_path(temporal, [
        ((2.03, 0.46), (1.82, 0.36), (1.77, -0.20)),
        ((1.76, -0.81), (1.93, -2.01), (rim[0], rim[1])),
    ], GOLD, 9.5)
    return light, (crosses.set_z_index(4), stays.set_z_index(4))


def travel(path, token, seconds):
    """Reveal a route behind the signal as it travels."""
    motion = UpdateFromFunc(token, lambda dot: dot.move_to(path.get_end()))
    return AnimationGroup(Create(path, rate_func=linear), motion, run_time=seconds)


class S00Hook(SpokenScene):
    def construct(self):
        setup, head = cutaway()
        item = object_in_hand("unknown")
        shield, bubble = screen(), speech_bubble()
        self.add(setup, head, shield, item, schematic())
        self.at("a hand")
        self.play(Rotate(item, 0.68, about_point=point(*GRIP)), run_time=1.42)
        self.at("cannot name")
        self.play(Rotate(item, -0.35, about_point=point(*GRIP)),
                  GrowFromPoint(bubble, point(-1.10, 2.22)), run_time=0.88)
        self.at("brain regions working")
        self.play(focus_halves(head, LEFT_FOCUS, RIGHT_FOCUS), run_time=1.5)
        self.at("different tests reveal")
        self.play(focus_halves(head, LEFT_FILL, RIGHT_FILL), FadeOut(bubble),
                  FadeOut(item, shift=DOWN * 0.16), run_time=1.25)
        self.finish()


class S01Title(TitleCard):
    TITLE = "How Hemispheres Specialize"
    LESSON = LESSON_TITLE

    def construct(self):
        setup, head = cutaway()
        shield = screen()
        self.add(setup, head, shield, schematic())
        title = T(self.TITLE, 48, font=TITLE_FONT).move_to(point(0, -3.05))
        rule = Line(point(-1.06, -3.54), point(1.06, -3.54), color=GOLD, stroke_width=3.5)
        self.play(FadeOut(setup), FadeOut(shield), Transform(head, brain(DETAIL)), run_time=0.62)
        self.play(FadeIn(title), GrowFromCenter(rule), run_time=0.30)
        self.wait(0.81)
        self.play(FadeOut(title), FadeOut(rule), run_time=0.25)


class S02Bridge(SpokenScene):
    def construct(self):
        head = brain(DETAIL)
        self.add(head, schematic())
        left = T("Left hemisphere", 34, TEAL).move_to(point(-2.63, 2.79))
        right = T("Right hemisphere", 34, VIOLET).move_to(point(2.63, 2.79))
        self.at("called a hemisphere")
        self.play(FadeIn(left), FadeIn(right), run_time=0.72)
        self.at("signals normally")
        self.play(focus_halves(head, LEFT_FOCUS, RIGHT_DIM), run_time=0.8)
        route = VMobject(stroke_color=GOLD, stroke_width=10).set_points_as_corners([
            registration(DETAIL, x, bundle_height(x)) for x in np.linspace(-1.31, 1.31, 45)
        ]).set_z_index(4)
        bead = pulse_dot(route.get_start(), radius=0.22)
        self.at("pass between the two")
        self.add(bead)
        self.play(travel(route, bead, 2.15), focus_halves(head, LEFT_DIM, RIGHT_FOCUS),
                  run_time=2.15)
        self.at("thick bundle")
        self.play(FadeOut(bead), FadeOut(route), focus_halves(head, LEFT_FILL, RIGHT_FILL),
                  run_time=1.36)
        self.at("the bundle is called")
        self.play(focus_halves(head, LEFT_DIM, RIGHT_DIM), run_time=1.02)
        self.at("corpus callosum", lead=-0.67)
        label = T("Corpus callosum", 32, ANATOMY).move_to(point(0, -2.94))
        self.play(FadeIn(label), run_time=0.48)
        self.at("acts as a bridge")
        self.play(FadeOut(left), FadeOut(right),
                  focus_halves(head, LEFT_FILL, RIGHT_FILL), run_time=1.22)
        self.play(FadeOut(label), run_time=0.52)
        self.finish()


class S03Vision(SpokenScene):
    def construct(self):
        head = brain(DETAIL)
        self.add(head, schematic())
        self.at("signals enter")
        field, divider, gaze, half = fixation_field()
        self.play(Transform(head, brain(VISION)), FadeIn(field), FadeIn(divider), run_time=1.52)
        eyes = VGroup(eye(-1.78), eye(1.78))
        self.at("fix your eyes", lead=0.8)
        self.play(FadeIn(eyes), run_time=0.72)
        self.at("on a center dot")
        self.play(FadeIn(gaze, scale=1.6), run_time=0.45)
        self.at("each eye sees")
        label = place_label(T("Left visual field", 28, VIOLET), half, dirs=(LEFT,), buff=0.32)
        self.play(FadeIn(half), run_time=0.51)
        self.play(FadeIn(label), run_time=0.48)
        light, axons = optic_routes()
        self.at("fibers from both eyes", lead=0.6)
        tokens = [pulse_dot(path.get_start(), 0.17) for path in light]
        self.add(*tokens)
        self.play(*[travel(path, token, 1.13) for path, token in zip(light, tokens)],
                  half.animate.set_fill(VIOLET, opacity=0.73), run_time=1.13)
        self.at("send each half")
        self.play(*[travel(path, token, 2.05) for path, token in zip(axons, tokens)],
                  focus_halves(head, LEFT_DIM, RIGHT_FOCUS), run_time=2.05)
        destination = cortex_patch(VISION, VISION_REGION, VIOLET, 0.60, radius=0.85)
        loc_label = T("Right visual cortex", 29, VIOLET).move_to(point(4.71, -2.68))
        self.at("opposite hemisphere", lead=0.35)
        self.play(FadeIn(destination), FadeIn(loc_label), FadeOut(VGroup(*tokens)), run_time=0.49)
        self.wait(0.63)
        setup, small_brain = cutaway()
        self.play(FadeOut(VGroup(field, half, divider, gaze, eyes, label, loc_label,
                                *light, *axons, destination)),
                  Transform(head, small_brain), FadeIn(setup), run_time=0.96)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        setup, cut_head, marker, question = predicted_view()
        head = brain(INSET)
        self.add(setup, head, schematic())
        self.at("hands also have")
        forearm = setup[1][0]
        self.play(forearm.animate.set_fill("#627087"), run_time=0.84)
        self.at("paths into the brain")
        self.play(forearm.animate.set_fill(ANATOMY_FILL), run_time=1.65)
        self.at("cuts the bridge")
        self.play(Transform(head[1], cut_head[1]),
                  focus_halves(head, LEFT_DIM, RIGHT_DIM), run_time=1.35)
        self.at("between the hemispheres")
        self.play(focus_halves(head, LEFT_FILL, RIGHT_FILL), run_time=1.13)
        self.at("can the speaking")
        self.play(FadeIn(marker), run_time=0.56)
        self.at("find out what")
        self.play(FadeIn(question), forearm.animate.set_fill("#5D6B82"), run_time=0.95)
        self.at("where the cut lies", lead=0.05)
        self.play(Indicate(head[1][-1], color=CORAL, scale_factor=1.45),
                  forearm.animate.set_fill(ANATOMY_FILL), run_time=1.10)
        self.play(focus_halves(head, LEFT_DIM, RIGHT_DIM), rate_func=linear,
                  run_time=max(0.15, self.narration_s + 0.37 - self.elapsed()))
        self.remove(head)
        self.add(cut_head)
        self.finish()


class S05PredictPause(MovingCameraScene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*predicted_view(), schematic())
        self.play(self.camera.frame.animate.scale(0.985),
                  rate_func=there_and_back, run_time=4.5)


class S06Touch(SpokenScene):
    def construct(self):
        setup, head, marker, question = predicted_view()
        self.add(setup, head, marker, question, schematic())
        self.at("not directly", lead=0)
        self.play(FadeOut(question), focus_halves(head, LEFT_FILL, RIGHT_FILL), run_time=0.50)
        self.at("fine touch", lead=0.44)
        route = touch_route()
        self.play(travel(route, marker, 2.7),
                  setup[1][0].animate.set_fill("#475365"), run_time=2.7)
        self.at("right hemisphere")
        right_patch = cortex_patch(INSET, TOUCH_REGION, VIOLET, 0.65, radius=0.89)
        self.play(FadeIn(right_patch), focus_halves(head, LEFT_FILL, RIGHT_FOCUS),
                  setup[1][0].animate.set_fill(ANATOMY_FILL), run_time=0.90)
        self.at("cut breaks the main")
        stumps = head[1][-1]
        self.play(Indicate(stumps, scale_factor=1.45, color=CORAL),
                  focus_halves(head, LEFT_DIM, RIGHT_FILL), run_time=2.20)
        self.at("networks on that")
        speech = cortex_patch(INSET, SPEECH_REGION, TEAL)
        self.play(Create(speech[0]), FadeIn(speech[1]),
                  focus_halves(head, LEFT_FILL, RIGHT_FILL), run_time=0.86)
        self.at("spoken language", lead=0.85)
        self.play(FadeIn(speech_label(INSET)), run_time=0.54)
        self.finish()


class S07SplitBrain(SpokenScene):
    def construct(self):
        setup, head = cutaway(cut=True)
        route = touch_route()
        speech = cortex_patch(INSET, SPEECH_REGION, TEAL)
        right_patch = cortex_patch(INSET, TOUCH_REGION, VIOLET, 0.65, radius=0.89)
        marker, lab = pulse_dot(route.get_end()), speech_label(INSET)
        self.add(setup, head, route, right_patch, marker, speech, lab, schematic())
        self.at("tested that link")
        self.play(FadeOut(VGroup(route, marker, lab)),
                  focus_halves(head, LEFT_FOCUS, RIGHT_FOCUS), run_time=0.92)
        self.at("had cut this bridge")
        self.play(Indicate(head[1][-1], color=CORAL, scale_factor=1.55),
                  focus_halves(head, LEFT_DIM, RIGHT_DIM), run_time=1.85)
        self.at("connections between hemispheres")
        shield = screen()
        self.play(FadeIn(shield, shift=UP * 0.55), run_time=1.46)
        self.at("they put familiar")
        self.play(FadeOut(right_patch), FadeOut(speech),
                  focus_halves(head, LEFT_FILL, RIGHT_FILL), run_time=1.03)
        item = object_in_hand("key")
        self.at("out of sight")
        self.play(FadeIn(item, shift=RIGHT * 0.43), run_time=0.67)
        replacement = object_in_hand("brush")
        self.at("his left hand", lead=0.15)
        self.play(swap(item, replacement, run_time=1.08))
        self.at("used most of them")
        self.play(Rotate(replacement, -1.05, about_point=point(*GRIP)), run_time=0.55)
        grip = VGroup(replacement, setup[1])
        self.play(Rotate(grip, -0.105, about_point=point(0.14, -0.64),
                         rate_func=there_and_back), run_time=1.65)
        self.at("could not name them")
        self.play(GrowFromPoint(speech_bubble(), point(-1.10, 2.22)), run_time=0.85)
        self.finish()


class S08Lateralization(SpokenScene):
    def construct(self):
        setup, head = cutaway(cut=True)
        shield, item, bubble = screen(), object_in_hand("brush"), speech_bubble()
        item.rotate(-1.05, about_point=point(*GRIP))
        self.add(setup, head, shield, item, bubble, schematic())
        zoom = (0, -0.46, 0.83)
        right_patch = cortex_patch(zoom, TOUCH_REGION, VIOLET, 0.65, radius=0.89)
        touch_end = registration(zoom, *TOUCH_REGION)
        violet_path = anatomy_path(
            (-0.35, -3.10),
            [
                ((0.25, -2.40), (1.05, -2.05), (1.45, -1.55)),
                ((1.80, -1.15), (1.98, -1.00), (touch_end[0], touch_end[1])),
            ],
            VIOLET, 8.0,
        ).set_z_index(4)
        speech = cortex_patch(zoom, SPEECH_REGION, TEAL)
        speech_pt = registration(zoom, *SPEECH_REGION)
        speech_lab = T("Speech", 30, TEAL).move_to(point(-4.65, speech_pt[1]))
        speech_link = Line(
            speech_lab.get_right() + RIGHT * 0.12,
            speech[0].get_left() + LEFT * 0.08,
            color=TEAL, stroke_width=2.5,
        ).set_z_index(3)
        self.at("one hemisphere", lead=0)
        self.play(FadeOut(VGroup(setup, shield, item, bubble)),
                  Transform(head, brain(zoom, cut=True)),
                  FadeIn(VGroup(right_patch, violet_path, speech, speech_lab, speech_link)),
                  run_time=1.30)
        self.at("take a stronger role")
        self.play(focus_halves(head, LEFT_FILL, RIGHT_FOCUS), run_time=1.60)
        concept = T("Lateralization", 40, TEXT).move_to(point(0, 2.83))
        self.at("is called")
        self.play(FadeIn(concept), run_time=0.67)
        self.at("results vary by task")
        self.play(FadeOut(VGroup(concept, right_patch, violet_path)),
                  focus_halves(head, LEFT_FILL, RIGHT_FILL), run_time=0.50)
        field, divider, gaze, _ = fixation_field(y=2.82)
        self.play(FadeIn(VGroup(field, divider, gaze)), run_time=0.75)
        gap = head[1][-1]
        self.at("after a complete cut")
        self.play(Indicate(gap, color=CORAL, scale_factor=1.45),
                  focus_halves(head, LEFT_DIM, RIGHT_DIM), run_time=1.15)
        flash = Dot(point(-1.91, 2.82), radius=0.16, color=FIXATION)
        output = speech_bubble(tail=(-2.65, 0.70), body=(-4.55, 2.25))
        reported_location = Dot(point(-4.85, 2.25), radius=0.11, color=FIXATION)
        self.at("located flashes", lead=0.25)
        self.play(FadeIn(flash, scale=1.8), run_time=0.25)
        self.play(FadeOut(flash), run_time=0.30)
        self.play(GrowFromPoint(output, point(-2.65, 0.70)),
                  focus_halves(head, LEFT_FILL, RIGHT_FILL), run_time=0.65)
        self.play(FadeIn(reported_location), run_time=0.45)
        self.finish()


REGIONS = ((1.77, 1.22), (2.91, -0.23), (1.34, -1.43))
REST_TAG = (4.69, 1.72)


def activity(t):
    """A shared, uncalibrated example of activity rising and falling at rest."""
    return 0.5 - 0.5 * np.cos(TAU * t)


def resting_plots():
    """Two copies of the same illustrative time course, with no scales or axes."""
    return [Plot(box=(3.42, 6.00, y, y + 0.53), xr=(0.0, 1.0), yr=(0.0, 1.0))
            for y in (0.52, -0.54)]


def rest_patches():
    return VGroup(*[cortex_patch(SCAN, location, AMBER, 0.62, radius=0.81)
                    for location in REGIONS[:2]])


class S09RestingScan(SpokenScene):
    def construct(self):
        setup, head = cutaway()
        self.add(setup, head, schematic())
        self.at("left brained or right")
        self.play(Transform(setup[1], hand_setup(resting=True)), run_time=1.84)
        self.at("scanned over a thousand")
        self.play(FadeOut(setup), Transform(head, brain(SCAN)), run_time=1.76)
        rest = T("Resting, no task", 31, TEXT).move_to(point(*REST_TAG))
        self.at("resting quietly")
        self.play(FadeIn(rest), focus_halves(head, LEFT_DIM, RIGHT_DIM), run_time=1.04)
        fmri = T("Functional MRI", 32, TEXT).move_to(rest)
        self.at("used functional MRI")
        self.play(swap(rest, fmri, run_time=0.90),
                  focus_halves(head, LEFT_FILL, RIGHT_FILL), run_time=0.90)
        patches = rest_patches()
        self.at("tracks blood oxygenation")
        self.play(FadeIn(patches, scale=0.68), run_time=1.40)
        resting_activity = T("Resting activity", 31, AMBER).move_to(fmri)
        self.at("brain regions changed")
        self.play(swap(fmri, resting_activity, run_time=0.72))
        plots = resting_plots()
        traces = VGroup(*[plot.curve(activity, color=AMBER, width=4.5) for plot in plots])
        self.at("changed activity together", lead=0.08)
        self.play(Create(traces[0], rate_func=linear), Create(traces[1], rate_func=linear),
                  *[patch[0].animate(rate_func=there_and_back).set_fill(AMBER, opacity=1)
                    for patch in patches], run_time=2.23)
        self.finish()


def edge(start, end, color=AMBER, width=5, opacity=1):
    return Line(start, end, color=color, buff=0.10, stroke_width=width,
                stroke_opacity=opacity).set_z_index(4)


def comparison_bracket():
    return track([(-0.01, -2.56), (-0.01, -2.81), (2.38, -2.81), (2.38, -2.56)], ANATOMY, 2.5)


def network_positions(view=SCAN):
    return [registration(view, *xy) for xy in REGIONS]


class S10Connections(SpokenScene):
    def construct(self):
        head = brain(SCAN)
        patches = rest_patches()
        traces = VGroup(*[plot.curve(activity, color=AMBER, width=4.5) for plot in resting_plots()])
        lab = T("Resting activity", 31, AMBER).move_to(point(*REST_TAG))
        self.add(head, patches, traces, lab, schematic())
        self.at("activity in two regions")
        first, second, third = network_positions()
        mid = (first + second) / 2
        self.play(Transform(traces[0], edge(first, mid, width=9)),
                  Transform(traces[1], edge(second, mid, width=9)),
                  focus_halves(head, LEFT_FILL, RIGHT_FOCUS), run_time=2.0)
        linkage = edge(first, second, width=9)
        self.remove(traces)
        self.add(linkage)
        self.at("suppose one hemisphere")
        self.play(FadeOut(lab), focus_halves(head, LEFT_DIM, RIGHT_FOCUS), run_time=0.90)
        pulse_bead = pulse_dot(first, radius=0.16)
        self.add(pulse_bead)
        self.play(MoveAlongPath(pulse_bead, linkage), run_time=1.30)
        self.play(FadeOut(pulse_bead), run_time=0.30)
        self.at("favoring one side")
        preference = T("Side preference", 31, AMBER).move_to(point(*REST_TAG))
        pref_link = Line(preference.get_left() + LEFT * 0.12, mid + RIGHT * 0.16,
                         color=AMBER, stroke_width=2.5).set_z_index(4)
        self.play(FadeIn(preference), Create(pref_link),
                  focus_halves(head, LEFT_DIM, RIGHT_FILL),
                  *[p[0].animate(rate_func=there_and_back).set_fill(AMBER, opacity=0.95) for p in patches],
                  run_time=1.30)
        self.play(Indicate(linkage, color=GOLD, scale_factor=1.08),
                  focus_halves(head, LEFT_DIM, RIGHT_FOCUS), run_time=1.10)
        self.at("on others", lead=0.45)
        third_patch = cortex_patch(SCAN, REGIONS[2], AMBER, 0.62, radius=0.81)
        second_linkage = edge(second, third, width=9)
        bracket = comparison_bracket()
        self.play(FadeIn(third_patch), Create(second_linkage), Create(bracket),
                  focus_halves(head, LEFT_FILL, RIGHT_FILL), run_time=0.75)

        def scan_outline(dx, dy):
            outline = brain(SCAN)
            for m in outline.family_members_with_points():
                m.set_fill(opacity=0)
                m.set_stroke(ANATOMY, width=2.5, opacity=0.45)
            return outline.shift(point(dx, dy)).set_z_index(-2)

        scan_a = scan_outline(-0.22, 0.06)
        scan_b = scan_outline(0.22, -0.06)
        closed_head_parts = (head[0][0][0], head[0][1][0], head[1][0][0])
        dim_head = [
            m.animate.set_opacity(0.35) if m in closed_head_parts else m.animate.set_stroke(opacity=0.35)
            for m in head.family_members_with_points()
        ]
        self.play(FadeOut(VGroup(preference, pref_link)),
                  *dim_head, FadeIn(scan_a), run_time=0.55)
        self.play(FadeOut(scan_a), FadeIn(scan_b), run_time=0.55)
        self.finish()


def cluster(side):
    """Local edges in one hemisphere, with a distinguished pair sharing a hub."""
    color = TEAL if side < 0 else VIOLET
    bank = [(1.06, 1.65), (2.85, 1.07), (1.96, -0.22), (3.21, -0.61),
            (1.12, -1.55), (2.42, -1.62)]
    if side < 0:
        bank = [(1.31, 1.62), (3.12, 0.98), (2.01, -0.02), (1.13, -0.81),
                (1.76, -1.64), (3.07, -1.04)]
    positions = [registration(SCAN, side * x, y) for x, y in bank]
    dots = VGroup(*[Dot(p, radius=0.17, color=color, fill_opacity=0.75) for p in positions])
    dots.set_z_index(5)
    background = VGroup(*[edge(positions[a], positions[b], color, 2.4, 0.46)
                          for a, b in [(0, 1), (1, 3), (3, 5), (4, 5), (0, 3)]])
    focused = VGroup(*[edge(positions[a], positions[b], color, 9)
                       for a, b in [(0, 2), (2, 4)]])
    hub = cortex_patch(SCAN, (side * bank[2][0], bank[2][1]), color, 0.62, radius=0.60)
    return dots, background, focused, hub


class S11LocalNetworks(SpokenScene):
    def construct(self):
        head = brain(SCAN)
        patches = rest_patches()
        third_patch = cortex_patch(SCAN, REGIONS[2], AMBER, 0.62, radius=0.81)
        first, second, third = network_positions()
        comp = VGroup(patches, third_patch, edge(first, second, width=9),
                      edge(second, third, width=9), comparison_bracket())
        self.add(head, comp, schematic())
        left, right = cluster(-1), cluster(1)
        left_core = VGroup(left[2], left[3], left[0][0], left[0][2], left[0][4])
        right_core = VGroup(right[2], right[3], right[0][0], right[0][2], right[0][4])
        left_bound = RoundedRectangle(
            corner_radius=0.45, width=left_core.width + 0.36, height=left_core.height + 0.36,
            stroke_color=TEAL, stroke_width=3.0, fill_color=TEAL, fill_opacity=0.16,
        ).move_to(left_core).set_z_index(2)
        right_bound = RoundedRectangle(
            corner_radius=0.45, width=right_core.width + 0.36, height=right_core.height + 0.36,
            stroke_color=VIOLET, stroke_width=3.0, fill_color=VIOLET, fill_opacity=0.16,
        ).move_to(right_core).set_z_index(2)
        self.at("some networks", lead=0)
        self.play(FadeOut(comp, scale=0.85), run_time=0.80)
        self.at("strong specialization on each side")
        self.play(FadeIn(left[0]), Create(left[1]),
                  FadeIn(right[0]), Create(right[1]), run_time=1.30)
        self.at("stayed local to particular networks")
        self.play(Create(left[2]), FadeIn(left_bound), FadeIn(left[3]), run_time=1.05)
        self.play(Create(right[2]), FadeIn(right_bound), FadeIn(right[3]), run_time=1.05)
        self.at("did not spread across")
        self.play(left_bound.animate(rate_func=there_and_back).set_fill(TEAL, opacity=0.36),
                  right_bound.animate(rate_func=there_and_back).set_fill(VIOLET, opacity=0.36),
                  Indicate(left[2], color=TEAL, scale_factor=1.05),
                  Indicate(right[2], color=VIOLET, scale_factor=1.05), run_time=1.40)
        age = boxed_label("Ages 7 to 29", TEXT, size=34, pad=0.34, fill_opacity=0.26)
        age.move_to(point(4.85, 0.64))
        self.at("ages 7 to 29")
        self.play(FadeIn(age), run_time=0.80)
        self.at("in that sample")
        self.play(FadeOut(age), run_time=0.63)
        conclusion = caption("Specific networks specialize", y=-3.16, size=34)
        self.at("no support for an overall")
        self.play(FadeIn(conclusion), FadeOut(left[1]), FadeOut(right[1]), run_time=1.20)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        setup, small_brain = cutaway()
        head = brain(SCAN)
        shield, bubble = screen(), speech_bubble()
        speech = cortex_patch(INSET, SPEECH_REGION, TEAL)
        speech_lab = speech_label(INSET)
        item = object_in_hand("unknown").rotate(0.68, about_point=point(*GRIP))
        self.add(head, schematic())
        self.at("back at the hand", lead=0)
        self.play(Transform(head, small_brain),
                  FadeIn(VGroup(setup, shield, item, speech, speech_lab)), run_time=1.05)
        self.at("using an object")
        self.play(Rotate(item, -0.68, about_point=point(*GRIP)), run_time=0.73)
        self.at("saying its name")
        self.play(focus_halves(head, LEFT_FOCUS, RIGHT_FILL), run_time=0.87)
        source = cortex_patch(INSET, TOUCH_REGION, VIOLET, 0.54, radius=0.86)
        self.at("different pathways")
        self.play(FadeIn(source), focus_halves(head, LEFT_FOCUS, RIGHT_FOCUS), run_time=0.84)
        self.at("labels like left")
        self.play(FadeOut(source), focus_halves(head, LEFT_FILL, RIGHT_FILL), run_time=0.85)
        self.at("which networks contribute")
        self.play(Indicate(speech[0], color=TEAL, scale_factor=1.15), run_time=0.80)
        route = touch_route()
        marker = pulse_dot(route.get_start())
        self.at("how the two sides share", lead=0.50)
        self.add(marker)
        self.play(travel(route, marker, 0.95),
                  setup[1][0].animate.set_fill("#475365"), run_time=0.95)
        transfer = transfer_route(INSET)
        self.play(FadeIn(source), setup[1][0].animate.set_fill(ANATOMY_FILL),
                  travel(transfer, marker, 0.85),
                  focus_halves(head, LEFT_FOCUS, RIGHT_FILL), run_time=0.85)
        self.play(GrowFromPoint(bubble, point(-1.10, 2.22)), run_time=0.45)
        self.play(FadeOut(VGroup(route, transfer, marker)), run_time=0.40)
        self.finish()


class S13End(EndCard):
    LINE = "Hemisphere specialization belongs to specific brain networks."
