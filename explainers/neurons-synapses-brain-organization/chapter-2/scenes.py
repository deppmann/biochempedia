"""One Brain, Many Networks.

Grey: anatomy and diagram scaffolding. Gold: neural activity. Teal: chemical
transmission across the synapse. White: callosal fibers. Orange: hormones.
Coral, green, purple, blue: frontal, parietal, temporal, occipital cortex.
"""

from bp_parts import *
from bp_style import EndCard

config.background_color = BG

CORAL = "#FF8E80"
PURPLE = "#A888E0"
ORANGE = "#F0A35C"
BODY = "#4A5362"
ANATOMY = "#424B5C"
DEEP = "#666F81"
FOLD = "#737E91"
VESSEL = "#915F55"
LOBES = (CORAL, GREEN, PURPLE, BLUE)
QUESTION = "Which hemisphere sees it first?"
EYE = (-1.58, 2.39)
BRAIN = (-2.52, 2.56)
SPINE = ((-2.60, 2.43), (-2.67, 1.64), (-2.61, 0.79), (-2.53, -0.20), (-2.60, -1.25))
SENSORY = (EYE, (-1.97, 2.45), BRAIN)
INTERNAL = ((-2.64, 1.42), (-2.23, 1.02), (-1.93, 0.57), (-2.05, 0.18), (-2.36, -0.41))
BLOOD = ((-2.51, 0.14), (-2.86, 0.46), (-3.24, 0.01), (-3.33, -0.78),
         (-3.35, -1.67), (-3.45, -2.47), (-3.10, -2.42), (-2.70, -1.34),
         (-2.02, -1.49), (-1.55, -2.43), (-1.43, -2.62), (-1.48, -2.18),
         (-1.77, -1.30), (-1.61, -0.51), (-1.50, 0.40),
         (-1.80, 0.95), (-2.39, 0.91), (-2.56, 0.59), (-2.51, 0.14))


def point(x, y):
    return np.array([x, y, 0.0])


def contour(points, stroke=GREY, width=2.7, fill=None, opacity=1.0):
    """Smooth anatomical outline or open tract from schematic landmarks."""
    anchors = [point(x, y) for x, y in points]
    if fill is not None:
        anchors.append(anchors[0])
    shape = VMobject(stroke_color=stroke, stroke_width=width, fill_color=fill or BG,
                     fill_opacity=opacity if fill is not None else 0)
    return shape.set_points_smoothly(anchors)


def label(words, x, y, color=TEXT, size=30):
    return T(words, size, color, weight=MEDIUM).move_to(point(x, y))


def leader(start, end, color=GREY):
    return Line(point(*start), point(*end), color=color, stroke_width=2.2)


def track(points, color=GOLD, width=5):
    a = contour(points, stroke=color, width=width)
    a.set_stroke(opacity=0.65)
    return a


def traffic(path, color=GOLD, count=3, radius=0.095, span=0.4, start=0.0, end=1.0):
    """A finite train of signals along a tract, with gradual entry and exit."""
    length = path.get_arc_length()
    streak = VMobject().set_points(path.get_points().copy()).set_stroke(color=color, width=24, opacity=0)
    sparks = VGroup(*[
        VGroup(Dot(radius=radius * 2.45, color=color), Dot(radius=radius * 1.45, color=color))
        for _ in range(count)
    ])
    signal = VGroup(streak, sparks)
    trail_fraction = min(0.62, 3.15 / max(length, 0.1))

    def advance(group, alpha):
        trace, dots = group
        front = start + (end - start) * (1 + span) * alpha
        behind = max(0, front - trail_fraction)
        if length > 1.05 and behind < min(front, end):
            trace.pointwise_become_partial(path, behind, min(front, end))
            trace.set_stroke(opacity=0.80 if color == ORANGE else 0.94)
        else:
            trace.set_stroke(opacity=0)
        for index, spark in enumerate(dots):
            t = start + (end - start) * ((1 + span) * alpha - index * span / max(1, count - 1))
            spark.move_to(path.point_from_proportion(np.clip(t, 0, 1)))
            intensity = np.clip(min(t, 1 - t) / 0.11, 0, 1)
            if 0 < t < 1:
                spark[0].set_opacity(0.37 * intensity)
                spark[1].set_opacity(intensity)
            else:
                spark.set_opacity(0)

    advance(signal, 0)
    return UpdateFromAlphaFunc(signal, advance, rate_func=linear, remover=True)


def arm_geometry(raised=0.0):
    return ((-1.43, 0.96), (-0.92, 0.17 + 0.18 * raised), (-0.25, -0.19 + 0.35 * raised),
            (0.63, 0.03 + 0.35 * raised), (1.46, 0.53 + 0.45 * raised),
            (1.88, 0.72 + 0.50 * raised))


def motor_tract(raised=0.0, width=5):
    return track((BRAIN, (-2.67, 1.58), (-2.57, 0.99), *arm_geometry(raised)), width=width)


def arm(raised=0.0):
    return contour((
        (-1.72, 1.12), (-1.08, 1.05), (-0.66, 0.54 + 0.2 * raised),
        (-0.18, 0.14 + 0.34 * raised), (0.66, 0.30 + 0.35 * raised),
        (1.47, 0.79 + 0.45 * raised), (1.90, 0.95 + 0.53 * raised),
        (2.18, 1.22 + 0.47 * raised), (2.40, 1.20 + 0.55 * raised),
        (2.34, 0.93 + 0.66 * raised), (2.55, 0.97 + 0.68 * raised),
        (2.63, 0.73 + 0.56 * raised), (2.21, 0.53 + 0.54 * raised),
        (1.80, 0.50 + 0.47 * raised), (0.81, -0.16 + 0.32 * raised),
        (-0.23, -0.53 + 0.34 * raised), (-1.15, -0.32 + 0.15 * raised), (-1.73, 0.39),
    ), fill=BODY)


def notebook(x=2.39, y=1.32, angle=-0.28, scale=1.0):
    cover = RoundedRectangle(corner_radius=0.08, width=0.96, height=1.18, color=TEXT,
                             stroke_width=2.8, fill_color="#495469", fill_opacity=1)
    binding = Line(point(-0.27, -0.53), point(-0.27, 0.53), color=TEXT, stroke_width=2)
    page = VGroup(*[Line(point(-0.10, h), point(0.31, h), color=GREY, stroke_width=2)
                    for h in (0.22, 0.03, -0.16)])
    # Keep the notebook above the nerve path and pulses as they animate.
    return VGroup(cover, binding, page).scale(scale).rotate(angle).move_to(point(x, y)).set_z_index(1)


def standing_body(raised=0.0):
    """The same silhouette, head, eye and limbs for each whole-body beat."""
    legs = contour((
        (-3.64, -0.82), (-2.44, -0.95), (-1.53, -0.91), (-1.37, -1.49),
        (-0.90, -2.61), (-0.27, -3.21), (-0.53, -3.41), (-1.32, -3.30),
        (-1.73, -2.91), (-2.40, -1.84), (-2.80, -2.86), (-3.22, -3.28),
        (-4.32, -3.38), (-4.48, -3.15), (-3.85, -2.93), (-3.64, -2.54),
        (-3.81, -1.61),
    ), fill=BODY)
    far_arm = contour((
        (-3.65, 1.02), (-3.98, 0.67), (-4.26, -0.09), (-4.52, -0.84),
        (-4.51, -1.16), (-4.19, -1.16), (-3.85, -0.69), (-3.47, 0.07),
        (-3.37, 0.73),
    ), fill=BODY)
    trunk = contour((
        (-3.70, 1.02), (-3.20, 1.30), (-2.89, 1.48), (-2.21, 1.46),
        (-1.86, 1.23), (-1.29, 0.96), (-1.32, 0.12), (-1.54, -0.60),
        (-1.51, -1.13), (-2.15, -1.33), (-3.13, -1.32), (-3.74, -1.15),
        (-3.75, -0.45), (-3.84, 0.39),
    ), fill=BODY)
    head = contour((
        (-2.91, 1.37), (-3.17, 1.79), (-3.48, 2.27), (-3.40, 2.89), (-2.96, 3.34),
        (-2.27, 3.46), (-1.78, 3.24), (-1.53, 2.83), (-1.48, 2.52), (-1.20, 2.24),
        (-1.48, 2.08), (-1.50, 1.77), (-1.84, 1.62), (-2.20, 1.64), (-2.17, 1.40),
    ), fill=BODY)
    brain = contour((
        (-3.15, 2.42), (-3.12, 2.80), (-2.83, 3.04), (-2.44, 3.08),
        (-2.07, 2.96), (-1.88, 2.65), (-2.02, 2.43), (-2.40, 2.35), (-2.66, 2.33),
    ), stroke="#ADB5C2", width=2, fill=DEEP)
    eye = Dot(point(*EYE), radius=0.057, color=TEXT)
    g = VGroup(legs, far_arm, trunk, arm(raised), head, brain, eye)
    g.arm, g.head, g.brain, g.eye = g[3], head, brain, eye
    return g


def organs():
    heart = contour(((-2.07, 0.76), (-1.85, 0.82), (-1.72, 0.61), (-1.98, 0.33),
                     (-2.29, 0.57), (-2.27, 0.77)), fill=DEEP, stroke="#B2BAC8", width=2)
    stomach = contour(((-2.52, 0.03), (-2.35, -0.03), (-2.30, -0.21), (-1.96, -0.16),
                       (-1.89, -0.46), (-2.14, -0.68), (-2.58, -0.60), (-2.65, -0.34)),
                      fill=DEEP, stroke="#B2BAC8", width=2)
    return VGroup(heart, stomach)


def catch(scene, body, book, nerve, seconds=0.8):
    scene.play(Transform(body.arm, arm(0.9)), Transform(nerve, motor_tract(0.9)),
               Transform(book, notebook(2.47, 1.55, -0.18)), run_time=seconds)


def body_cortex():
    """Four cortical areas within the silhouette's head, in posterior–anterior order."""
    return VGroup(*[
        Dot(point(x, y), radius=0.12, color=color)
        for (x, y), color in zip(
            ((-2.12, 2.76), (-2.48, 2.90), (-2.49, 2.55), (-2.87, 2.72)), LOBES
        )
    ])


def vision_world(raised=0.9):
    body = standing_body(raised)
    notes = notebook(2.47, 1.55, -0.18)
    nerve = motor_tract(raised)
    return body, notes, nerve


def synapse_detail():
    left = contour(((2.38, -0.61), (3.35, -0.62), (4.05, -0.42), (4.42, -0.65),
                    (4.53, -1.17), (4.42, -1.70), (4.10, -1.87), (3.39, -1.58), (2.38, -1.57)),
                   fill=ANATOMY)
    right = contour(((5.18, -0.55), (5.66, -0.45), (6.23, -0.64), (6.38, -1.16),
                     (6.23, -1.72), (5.70, -1.89), (5.17, -1.78), (4.98, -1.29)),
                    fill=ANATOMY)
    incoming = track(((2.50, -1.10), (3.41, -1.10), (4.34, -1.17)))
    chemical = track(((4.43, -1.17), (4.72, -1.22), (5.10, -1.17)), TEAL, 0)
    return VGroup(left, right), incoming, chemical


# Side view uses the same anatomy in the structure and cortical beats.
SIDE_OFFSET = -0.78
OUTER_BRAIN = ((-3.95, -0.54), (-4.05, 0.51), (-3.59, 1.49), (-2.79, 2.19),
               (-1.55, 2.70), (-0.30, 2.77), (0.91, 2.62), (2.18, 2.36),
               (3.07, 1.68), (3.50, 0.75), (3.30, -0.20), (2.55, -0.84),
               (1.58, -1.13), (0.65, -1.51), (-0.47, -1.50), (-1.57, -1.06),
               (-2.79, -1.12), (-3.52, -0.95))


def side_landmark(x, y):
    return (x + SIDE_OFFSET, y)


def side_brain():
    stem = contour(((-0.69, -0.32), (0.29, -0.39), (0.76, -1.25), (0.42, -1.78),
                    (0.17, -2.67), (-0.32, -2.77), (-0.54, -2.26), (-0.68, -1.67), (-1.04, -1.10)),
                   fill=DEEP)
    cerebellum = contour(((-3.56, -0.75), (-2.93, -0.63), (-2.12, -0.74), (-1.41, -1.04),
                          (-1.23, -1.53), (-1.63, -1.92), (-2.37, -2.14), (-3.07, -1.99),
                          (-3.66, -1.62), (-3.86, -1.21)), fill=DEEP)
    cortex = contour(OUTER_BRAIN, fill=ANATOMY, width=3.5)
    folds = VGroup(*[
        contour(points, stroke=FOLD, width=2.4) for points in (
            ((-3.60, -0.36), (-3.24, -0.07), (-3.39, 0.44), (-2.95, 0.82)),
            ((-3.50, 0.97), (-3.07, 1.15), (-2.72, 1.62), (-2.11, 1.68), (-1.86, 2.16)),
            ((-1.50, 2.35), (-1.24, 1.89), (-0.75, 1.83), (-0.69, 1.23)),
            ((-2.38, 1.34), (-2.27, 0.97), (-1.59, 0.90), (-1.13, 1.13)),
            ((-3.21, -0.61), (-2.62, -0.49), (-2.53, -0.04), (-1.98, 0.27)),
            ((0.04, 2.36), (0.45, 1.92), (0.43, 1.48), (0.78, 1.16)),
            ((0.90, 2.20), (1.27, 1.91), (1.83, 1.87), (2.12, 1.48)),
            ((2.30, 1.89), (2.63, 1.61), (2.59, 1.09), (2.96, 0.86)),
            ((0.93, 0.82), (1.28, 0.65), (1.84, 0.96), (2.37, 0.63), (2.93, 0.43)),
            ((0.92, -0.23), (1.34, -0.06), (1.77, -0.30), (2.45, -0.26)),
            ((0.71, -0.88), (0.17, -1.07), (-0.42, -0.97), (-0.78, -0.69)),
        )
    ])
    rear_folds = VGroup(*[
        contour(((-3.61 + j * 0.19, -1.05 - j * 0.20), (-2.87, -1.17 - j * 0.25),
                 (-2.24, -1.10 - j * 0.23), (-1.55 - j * 0.13, -1.35 - j * 0.19)),
                stroke=FOLD, width=2.2)
        for j in range(3)
    ])
    profile = contour(((-4.16, -1.95), (-4.45, -0.91), (-4.50, 0.39), (-4.08, 1.70),
                       (-3.19, 2.63), (-2.00, 3.20), (-0.43, 3.33), (1.20, 3.13),
                       (2.55, 2.91), (3.60, 2.16), (3.89, 1.06), (4.41, 0.08),
                       (4.10, -0.19), (3.86, -0.21), (3.70, -1.16),
                       (3.12, -1.60), (2.37, -1.67), (2.03, -2.71)),
                      stroke=GREY, width=2.2)
    profile.set_stroke(opacity=0.42)
    brain = VGroup(profile, stem, cerebellum, cortex, folds, rear_folds).shift(RIGHT * SIDE_OFFSET)
    brain.stem, brain.cerebellum, brain.cortex = stem, cerebellum, cortex
    brain.folds, brain.rear_folds = folds, rear_folds
    return brain


def inner_brain():
    hippocampus = contour(((-1.78, 0.08), (-1.34, 0.53), (-0.68, 0.56), (-0.08, 0.28),
                           (0.18, -0.28), (-0.16, -0.40), (-0.56, -0.03), (-0.97, 0.07), (-1.46, -0.18)),
                          stroke=GREY, fill=DEEP)
    amygdala = contour(((0.20, -0.34), (0.60, -0.38), (0.87, -0.67), (0.51, -0.91),
                        (0.17, -0.76)), stroke=GREY, fill=DEEP)
    hypothalamus = contour(((-0.56, -0.26), (-0.24, -0.40), (-0.18, -0.71),
                            (-0.42, -0.96), (-0.79, -0.77), (-0.85, -0.45)), stroke=GREY, fill=DEEP)
    return VGroup(hippocampus, amygdala, hypothalamus).shift(RIGHT * SIDE_OFFSET)


def cortex_lobes():
    """The bordering patches on the visible side of the brain."""
    outlines = (
        ((0.04, 2.69), (0.94, 2.60), (2.16, 2.32), (3.03, 1.65), (3.45, 0.76),
         (3.30, 0.05), (2.83, 0.26), (2.24, 0.36), (1.75, 0.16), (1.20, 0.03),
         (0.66, 0.35), (0.31, 0.89), (0.18, 1.63)),
        ((-2.65, 2.15), (-1.52, 2.65), (-0.36, 2.72), (0.04, 2.67), (0.18, 1.66),
         (0.32, 0.88), (0.64, 0.37), (0.19, 0.43), (-0.55, 0.39), (-1.27, 0.21),
         (-1.86, 0.06), (-2.05, 0.56), (-2.43, 1.18)),
        ((-1.87, 0.05), (-1.27, 0.22), (-0.53, 0.40), (0.19, 0.41), (0.67, 0.34),
         (1.22, 0.03), (1.78, 0.18), (2.30, 0.38), (2.84, 0.28), (3.29, 0.05),
         (3.13, -0.34), (2.50, -0.82), (1.56, -1.13), (0.65, -1.47), (-0.47, -1.46),
         (-1.52, -1.02), (-1.70, -0.53)),
        ((-3.92, -0.53), (-4.01, 0.50), (-3.55, 1.46), (-2.71, 2.12), (-2.43, 1.15),
         (-2.06, 0.55), (-1.88, 0.04), (-1.72, -0.51), (-1.56, -1.04), (-2.78, -1.08),
         (-3.50, -0.93)),
    )
    return VGroup(*[
        contour(coords, stroke=color, width=2.2, fill=color, opacity=0.38)
        for coords, color in zip(outlines, LOBES)
    ]).shift(RIGHT * SIDE_OFFSET)


# Dorsal view. The line of sight and the callosum stay registered across four scenes.
HALF_OUTLINE = ((0.18, 1.92), (0.64, 2.24), (1.53, 2.30), (2.41, 2.10),
                (3.12, 1.69), (3.56, 1.08), (3.75, 0.26), (3.61, -0.63),
                (3.20, -1.42), (2.54, -1.97), (1.77, -2.30), (0.96, -2.23),
                (0.42, -1.94), (0.23, -1.35), (0.25, -0.54), (0.21, 0.26), (0.25, 1.16))
HALF_FOLDS = (
    ((0.73, 1.92), (1.03, 1.52), (1.64, 1.55), (1.97, 1.18)),
    ((2.16, 1.82), (2.60, 1.63), (2.59, 1.13), (3.02, 0.92), (3.20, 0.52)),
    ((0.66, 1.05), (1.16, 0.93), (1.37, 0.51), (1.92, 0.66), (2.16, 0.99)),
    ((0.71, 0.33), (1.07, 0.11), (1.59, 0.28), (1.87, -0.03)),
    ((2.38, 0.52), (2.62, 0.15), (3.15, 0.07), (3.26, -0.22)),
    ((1.33, -0.35), (1.84, -0.53), (2.32, -0.34), (2.76, -0.65), (3.24, -0.57)),
    ((0.65, -0.83), (1.16, -0.86), (1.45, -1.19), (1.92, -1.11), (2.18, -0.78)),
    ((2.63, -0.97), (2.48, -1.37), (2.79, -1.55)),
    ((0.88, -1.59), (1.21, -1.85), (1.64, -1.83), (2.08, -1.50)),
)


def dorsal_brain():
    halves = VGroup()
    for sign in (-1, 1):
        outline = contour([(sign * x, y) for x, y in HALF_OUTLINE], fill=ANATOMY, width=3.3)
        folds = VGroup(*[contour([(sign * x, y) for x, y in fold], stroke=FOLD, width=2.3)
                         for fold in HALF_FOLDS])
        halves.add(VGroup(outline, folds))
    return halves


def hemisphere_labels():
    return VGroup(label("left hemisphere", -2.23, -2.79),
                  label("right hemisphere", 2.23, -2.79))


def gaze():
    eyes = VGroup()
    for x in (-0.65, 0.65):
        eyes.add(VGroup(Ellipse(width=0.67, height=0.34, color=TEXT, stroke_width=2.3).move_to(point(x, 2.76)),
                        Dot(point(x, 2.81), radius=0.072, color=TEXT)))
    fixation = Dot(point(0, 3.51), color=GOLD, radius=0.075)
    rays = VGroup(*[DashedLine(point(x, 2.98), point(x * 0.19, 3.37), color=GREY,
                               stroke_width=2, dash_length=0.085) for x in (-0.65, 0.65)])
    return VGroup(eyes, rays, fixation)


def choice_paths():
    start = point(-4.56, 0.83)
    left = DashedLine(start, point(-2.37, 0.09), color=GOLD, stroke_width=5, dash_length=0.14)
    right = DashedLine(start, point(2.24, 0.94), color=GOLD, stroke_width=5, dash_length=0.14)
    for arrow in (left, right):
        arrow.add_tip(tip_length=0.20, tip_width=0.17)
    return VGroup(left, right)


def predict_frame():
    brain = dorsal_brain()
    for hemisphere in brain:
        hemisphere[0].set_fill("#555F72")
    names = hemisphere_labels()
    book = notebook(-5.18, 1.08, -0.31, 0.88)
    field = place_label(label("left visual field", 0, 0, size=28), book, dirs=(DOWN,), buff=0.35)
    paths = choice_paths()
    question = question_card(QUESTION, y=3.17, size=35).set_x(0)
    return brain, names, book, field, paths, question


def hand_marker(sign):
    """Hand endpoints for the crossed motor pathways."""
    coords = ((-0.30, -0.24), (-0.33, -0.02), (-0.52, 0.15), (-0.54, 0.29),
              (-0.42, 0.32), (-0.27, 0.21), (-0.29, 0.51), (-0.18, 0.59),
              (-0.09, 0.37), (-0.08, 0.67), (0.03, 0.68), (0.10, 0.36),
              (0.18, 0.53), (0.28, 0.50), (0.26, 0.27), (0.38, 0.36),
              (0.47, 0.29), (0.42, 0.11), (0.29, -0.23), (0.09, -0.37))
    hand = contour(coords, width=2.6, fill=BODY)
    if sign < 0:
        hand.flip(UP)
    return hand.move_to(point(sign * 4.83, -1.93))


def callosum(divided=False):
    left = ((-1.43, -0.24), (-1.05, -0.15), (-0.64, -0.08), (-0.23 if divided else -0.12, -0.03))
    right = tuple((-x, y) for x, y in reversed(left))
    points = (left, right) if divided else (left + ((0, -0.03),) + right,)
    return VGroup(*[VGroup(contour(segment, stroke=GREY, width=21),
                            contour(segment, stroke=WHITE, width=13)) for segment in points])


def split_mark():
    return DashedLine(point(0, -0.62), point(0, 0.48), color=TEXT, stroke_width=3.1,
                      dash_length=0.105)


def cortex_network(sign=1, color=GOLD):
    hubs = ((0.78, -0.34), (1.37, 0.69), (2.09, 0.38), (2.65, -0.37), (1.65, -0.97))
    pts = [(sign * x, y) for x, y in hubs]
    branches = VGroup(*[track((pts[a], pts[b]), color, 3) for a, b in ((0, 1), (1, 2), (2, 3), (2, 4), (4, 0))])
    nodes = VGroup(*[Dot(point(*xy), radius=0.12, color=color) for xy in pts])
    return VGroup(branches, nodes)


def imaging_brain():
    return dorsal_brain().scale(0.79).shift(LEFT * 3.11 + UP * 0.1)


def scalp_sensors():
    points = ((-3.36, 1.76), (-4.29, 1.70), (-5.19, 1.34), (-5.74, 0.68),
              (-5.95, -0.12), (-5.62, -0.92), (-4.96, -1.54), (-3.89, -1.77),
              (-2.42, -1.77), (-1.31, -1.47), (-0.69, -0.84), (-0.39, -0.04),
              (-0.61, 0.72), (-1.15, 1.33), (-2.03, 1.70), (-2.88, 1.76))
    return VGroup(*[Dot(point(*xy), radius=0.098, color=TEXT, stroke_color=BG, stroke_width=2)
                    for xy in points])


def eeg_example(t):
    """Illustrative fast electrical trace, without an amplitude scale."""
    envelope = 0.48 + 0.36 * np.sin(2 * PI * 1.3 * t + 0.2) ** 2
    return envelope * (0.70 * np.sin(2 * PI * 8.2 * t) + 0.22 * np.sin(2 * PI * 15.3 * t + 0.6))


def oxygen_example(t):
    """Illustrative slower response, with a flat pre-change reference segment."""
    elapsed = max(0.0, t - 2.2)
    return 0.21 + 0.63 * (elapsed / 2.3) ** 2 * np.exp(2 - 2 * elapsed / 2.3)


def eeg_plot():
    return Plot(box=(0.67, 6.18, -1.53, 1.34), xr=(0, 1), yr=(-1.10, 1.10),
                xlabel="milliseconds", label_size=28)


def oxygen_plot():
    return Plot(box=(0.67, 6.18, -1.53, 1.34), xr=(0, 8), yr=(0, 1.06),
                xlabel="time", label_size=28)


def oxygen_reference(plot):
    baseline = Line(plot.pt(0, 0.21), plot.pt(2.2, 0.21), color=GREY, stroke_width=5)
    name = place_label(label("baseline", 0, 0, size=28), baseline, dirs=(UP,), buff=0.36).shift(RIGHT * 0.14)
    guide = DashedLine(plot.pt(2.23, 0.21), plot.pt(8.0, 0.21), color=GREY,
                       dash_length=0.1, stroke_width=3)
    return VGroup(baseline, name, guide)


def mri_slice(width, height, x, y):
    outer = contour(((-1.0, 0.08), (-0.86, 0.57), (-0.40, 0.83), (0.08, 0.87),
                     (0.56, 0.77), (0.91, 0.51), (1.0, 0.01), (0.77, -0.52),
                     (0.31, -0.76), (-0.26, -0.77), (-0.8, -0.52)), stroke=TEXT, fill=FOLD)
    ring = contour(((-0.77, 0.07), (-0.57, 0.54), (0.0, 0.65), (0.59, 0.51),
                    (0.78, 0.04), (0.60, -0.40), (0.02, -0.58), (-0.57, -0.38)),
                   stroke="#B6BEC9", width=2, fill=ANATOMY)
    midline = contour(((0.0, 0.65), (-0.07, 0.25), (0.09, -0.09), (0.02, -0.58)),
                      stroke=TEXT, width=2)
    ventricles = VGroup(*[
        contour(((sign * 0.11, 0.10), (sign * 0.43, 0.24), (sign * 0.36, -0.05),
                 (sign * 0.18, -0.28)), stroke=DEEP, width=0, fill=BG) for sign in (-1, 1)
    ])
    return VGroup(outer, ring, midline, ventricles).stretch_to_fit_width(width).stretch_to_fit_height(height).move_to(point(x, y))


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        body = standing_body()
        book = notebook(2.33, 2.16)
        nerve = motor_tract()
        sensory = track(SENSORY)
        self.add(body, nerve, book, sensory, scope_tag(size=28))
        self.at("neurons relay")
        self.play(traffic(nerve, count=1, radius=0.16), run_time=0.85)
        synapse = Dot(nerve.point_from_proportion(0.60), radius=0.15, color=TEAL)
        self.play(FadeIn(synapse), run_time=0.26)
        catch(self, body, book, nerve, seconds=0.70)
        self.at("how does your")
        questions = VGroup(label("?", -3.75, 2.42, GOLD, 44), label("?", 0.36, 0.93, GOLD, 44),
                           label("?", -1.34, 0.34, GOLD, 44), label("?", -3.35, -0.56, GOLD, 44))
        self.play(LaggedStart(*[FadeIn(q) for q in questions], lag_ratio=0.32), run_time=1.72)
        self.at("one neuron fires")
        detail, incoming, chemical = synapse_detail()
        diagram = VGroup(detail, incoming, chemical)
        diagram.scale(2.35).move_to(point(0, 0.1))
        self.play(FadeOut(questions), run_time=0.27)
        self.play(FadeOut(synapse), FadeOut(body), FadeOut(book), FadeOut(nerve),
                  FadeOut(sensory), FadeIn(detail, scale=0.83), FadeIn(incoming), run_time=0.65)
        self.at("electrical pulse")
        self.play(traffic(incoming, count=1, radius=0.22), run_time=1.12)
        self.at("signals chemically")
        self.play(traffic(chemical, TEAL, count=4, radius=0.14), run_time=1.01)
        self.at("across a gap")
        self.play(detail[1].animate.set_fill(TEAL, 0.46).set_stroke(TEAL, 3.7), run_time=1.14)
        self.at("yet catching")
        body = standing_body()
        nerve = motor_tract()
        book = notebook(2.33, 2.01)
        self.play(FadeOut(detail), FadeOut(incoming), FadeIn(body), FadeIn(nerve), FadeIn(book),
                  FadeIn(sensory), run_time=0.87)
        self.at("your eyes")
        self.play(traffic(sensory, count=1, radius=0.13), run_time=0.65)
        self.at("muscles")
        catch(self, body, book, nerve, seconds=0.83)
        self.at("automatic organ controls")
        internal = track(INTERNAL)
        self.play(FadeIn(organs()), Create(internal), traffic(internal, radius=0.13), run_time=1.40)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Neurons, Synapses and Brain Organization"
    TITLE = "One Brain, Many Networks"

    def construct(self):
        body, book, nerve = vision_world()
        internal = track(INTERNAL)
        self.add(body, nerve, book, track(SENSORY), organs(), internal, scope_tag(size=28))
        title = T(self.TITLE.replace(", ", ",\n", 1), 48, font=TITLE_FONT, line_spacing=0.95)
        title.move_to(point(3.55, -0.73))
        self.play(FadeIn(title), traffic(nerve, count=2, radius=0.12), run_time=0.72)
        self.play(traffic(internal, count=2, radius=0.10), run_time=0.96)
        self.play(FadeOut(title), run_time=0.28)
        self.finish()


class S02NervousDivisions(SpokenScene):
    def construct(self):
        body, book, motor = vision_world()
        organs_group = organs()
        spine = track(SPINE, width=13)
        brain_focus = body.brain.copy().set_fill(GOLD, 0.64).set_stroke(GOLD, 4.2)
        self.add(body, book, organs_group, scope_tag(size=28))
        self.at("your central nervous")
        self.play(FadeIn(brain_focus), run_time=0.79)
        central = label("central nervous system", 2.43, 2.79, GOLD)
        pointer = leader((-1.78, 2.64), (0.13, 2.79), GOLD)
        self.play(Create(pointer), FadeIn(central), run_time=0.70)
        self.at("the brain and spinal")
        detail_brain = body.brain.copy().set_fill(GOLD, 0.64).set_stroke(GOLD, 4.2)
        detail_spine = spine.copy().set_stroke(GOLD, width=16, opacity=1)
        VGroup(detail_brain, detail_spine).scale(1.28, about_point=point(*BRAIN)).shift(
            point(4.43, 1.61) - point(*BRAIN)
        )
        self.play(FadeIn(detail_brain, scale=0.86), run_time=0.52)
        self.at("spinal cord")
        self.play(Create(spine), Create(detail_spine), run_time=1.13)
        self.at("interprets input")
        sensory = track(SENSORY)
        self.play(Create(sensory), traffic(sensory, count=2, radius=0.125),
                  detail_brain.animate.set_fill(GOLD, 0.97), run_time=1.06)
        self.at("plans action")
        self.play(traffic(spine, count=2, radius=0.14), traffic(detail_spine, count=2, radius=0.18),
                  brain_focus.animate.set_fill(GOLD, 0.93), run_time=1.49)
        self.at("peripheral nerves branch")
        internal = track(INTERNAL)
        peripheral = label("peripheral nerves", 3.75, -0.83, GOLD)
        self.play(FadeOut(central), FadeOut(pointer), FadeOut(detail_brain), FadeOut(detail_spine),
                  Create(motor), Create(internal), run_time=0.93)
        self.play(FadeIn(peripheral), traffic(motor, count=2, radius=0.13), run_time=0.74)
        self.at("steer voluntary muscles")
        voluntary = label("somatic: voluntary", 3.75, -0.83, GOLD)
        self.play(swap(peripheral, voluntary), internal.animate.set_stroke(opacity=0.28), run_time=0.61)
        self.play(traffic(motor, radius=0.16), run_time=1.33)
        self.at("while autonomic")
        auto = label("autonomic: automatic", 3.75, -0.83, GOLD)
        self.play(swap(voluntary, auto), motor.animate.set_stroke(opacity=0.32),
                  internal.animate.set_stroke(opacity=0.85), run_time=0.72)
        self.at("run organs largely")
        self.play(traffic(internal, count=4, radius=0.17),
                  organs_group[0].animate.set_fill(GOLD, 0.78).set_stroke(GOLD, 4), run_time=1.28)
        self.play(traffic(internal, count=3, radius=0.17),
                  organs_group[1].animate.set_fill(GOLD, 0.78).set_stroke(GOLD, 4), run_time=1.68)
        self.at("keep working")
        self.play(traffic(internal, count=4, radius=0.13), Transform(body.arm, arm(0.52)),
                  Transform(motor, motor_tract(0.52)), Transform(book, notebook(2.47, 1.36, -0.18)),
                  run_time=1.35)
        self.at("as your arm")
        self.play(traffic(internal, count=3, radius=0.12), traffic(motor, radius=0.12),
                  Transform(body.arm, arm(0.9)), Transform(book, notebook(2.47, 1.55, -0.18)),
                  Transform(motor, motor_tract(0.9)), run_time=1.35)
        self.finish()


class S03EndocrineBridge(SpokenScene):
    def construct(self):
        body, book, motor = vision_world()
        vessel = track(BLOOD, VESSEL, width=14).set_stroke(opacity=0.92)
        gland = contour(((-2.76, 0.25), (-2.60, 0.36), (-2.39, 0.28), (-2.29, 0.12),
                         (-2.48, 0.02), (-2.73, 0.05)), stroke=ORANGE, fill=ORANGE, opacity=0.63)
        self.add(body, motor, book, scope_tag(size=28))
        self.at("fast nerves also")
        self.play(traffic(motor, count=3, radius=0.13), run_time=1.25)
        self.play(FadeIn(gland), run_time=0.55)
        self.at("endocrine glands")
        gland_name = label("endocrine gland", 2.88, -1.07, ORANGE)
        gland_leader = leader((-2.29, 0.04), (1.25, -0.92), ORANGE)
        self.play(Create(gland_leader), FadeIn(gland_name), run_time=0.57)
        self.at("releasing hormones")
        self.play(Create(vessel), traffic(vessel, ORANGE, count=4, radius=0.13, end=0.52), run_time=2.63)
        self.at("carried in blood")
        self.play(traffic(vessel, ORANGE, count=5, radius=0.14, end=0.86), run_time=1.82)
        self.at("as blood carries")
        self.play(FadeOut(gland_name), FadeOut(gland_leader),
                  traffic(vessel, ORANGE, count=6, radius=0.13), run_time=4.53)
        self.at("neural signals are")
        fast = label("fast neural", 4.55, 0.45, GOLD)
        slow = label("longer hormone", 3.91, -1.19, ORANGE)
        self.play(FadeIn(fast), traffic(motor, count=2, radius=0.17),
                  traffic(vessel, ORANGE, count=5, radius=0.11, end=0.67), run_time=0.93)
        self.play(traffic(vessel, ORANGE, count=5, radius=0.13, span=0.52), run_time=1.75)
        self.at("while hormone responses")
        self.play(FadeIn(slow), traffic(vessel, ORANGE, count=6, radius=0.118), run_time=2.92)
        self.finish()


class S04BrainStructures(SpokenScene):
    def construct(self):
        body, book, motor = vision_world()
        brain = side_brain()
        seed = body.brain.copy()
        self.add(body, motor, book, scope_tag(size=28), seed)
        self.at("inside your brain")
        self.play(FadeOut(body), FadeOut(book), FadeOut(motor),
                  seed.animate.scale(5.0).move_to(brain.cortex.get_center()), run_time=0.93)
        self.play(FadeOut(seed), FadeIn(brain), run_time=0.63)
        weight = label("about 3 pounds", 4.92, 2.25)
        self.at("weighing about")
        self.play(FadeIn(weight), run_time=0.50)
        self.play(brain.stem.animate.set_fill(GOLD, 0.62).set_stroke(GOLD, 4.0), run_time=0.64)
        self.at("brainstem runs")
        stem = label("brainstem", 4.82, -2.44, GOLD)
        stem_link = leader(side_landmark(0.18, -2.47), (3.66, -2.44))
        self.play(FadeOut(weight), Create(stem_link), FadeIn(stem), run_time=0.65)
        stem_signal = track(tuple(side_landmark(*p) for p in ((-0.46, -0.72), (-0.07, -1.26),
                                                           (0.01, -1.85), (-0.22, -2.58))))
        self.at("vital jobs like")
        self.play(traffic(stem_signal, radius=0.13), run_time=1.80)
        self.at("your cerebellum", lead=0.65)
        self.play(brain.cerebellum.animate.set_fill(GOLD, 0.48).set_stroke(GOLD, 4.0),
                  brain.stem.animate.set_fill(DEEP, 1).set_stroke(GREY, 2.7), run_time=0.55)
        cerebellum = label("cerebellum", -3.70, -2.78, GOLD)
        cere_link = leader((-3.70, -2.11), (-3.70, -2.39))
        self.play(FadeOut(stem), FadeOut(stem_link), Create(cere_link), FadeIn(cerebellum), run_time=0.65)
        self.at("coordinates balance")
        sweep = track(tuple(side_landmark(*p) for p in ((-3.62, -1.21), (-3.01, -1.68),
                                                       (-2.38, -1.68), (-1.56, -1.53))))
        self.play(traffic(sweep, count=4, radius=0.13), run_time=2.58)
        self.at("deep inside", lead=0.15)
        inner = inner_brain()
        self.play(FadeOut(cerebellum), FadeOut(cere_link), FadeIn(inner),
                  brain.cerebellum.animate.set_fill(DEEP, 1).set_stroke(GREY, 2.7),
                  brain.folds.animate.set_stroke(opacity=0.40), run_time=0.83)
        active = None
        for cue, name, shape, y, source, duration in (
            ("the hippocampus helps", "hippocampus", inner[0], 0.84, (-0.38, 0.40), 1.66),
            ("the amygdala helps", "amygdala", inner[1], -0.57, (0.86, -0.64), 1.62),
            ("the hypothalamus keeps", "hypothalamus", inner[2], -2.00, (-0.38, -0.88), 1.46),
        ):
            self.at(cue, lead=0.46)
            changes = [shape.animate.set_fill(GOLD, 0.68).set_stroke(GOLD, 3.4)]
            if active:
                old_shape, old_overlay = active
                changes.extend([FadeOut(old_overlay), old_shape.animate.set_fill(DEEP, 1).set_stroke(GREY, 2.7)])
            self.play(*changes, run_time=0.48)
            name_label = label(name, 4.88, y, GOLD)
            overlay = VGroup(name_label, leader(side_landmark(*source), (name_label.get_left()[0] - 0.20, y)))
            self.play(FadeIn(overlay), run_time=0.40)
            signal = track((side_landmark(*source), side_landmark(0.30, 0.64),
                            side_landmark(1.31, 0.82), side_landmark(2.66, 0.69)))
            self.play(traffic(signal, count=3, radius=0.135), run_time=duration)
            active = shape, overlay
        self.play(FadeOut(active[1]), FadeOut(inner), brain.folds.animate.set_stroke(opacity=1), run_time=0.36)
        self.finish()


class S05CortexGuidingIdea(SpokenScene):
    def construct(self):
        brain = side_brain()
        lobes = cortex_lobes()
        self.add(brain, scope_tag(size=28))
        self.at("the folded outer")
        self.play(LaggedStart(*[FadeIn(lobe) for lobe in lobes], lag_ratio=0.17), run_time=1.71)
        self.remove(brain.folds)
        self.add(brain.folds)
        self.at("the cerebral cortex")
        cortex_name = label("cerebral cortex", 4.79, 2.07)
        cortical_link = leader((1.63, 2.24), (3.32, 2.09))
        self.play(FadeIn(cortex_name), Create(cortical_link), run_time=0.66)
        self.at("four regions called")
        self.play(LaggedStart(*[lobe.animate.set_fill(opacity=0.53) for lobe in lobes], lag_ratio=0.26),
                  run_time=2.12)
        self.play(FadeOut(cortex_name), FadeOut(cortical_link), run_time=0.46)
        previous = None
        for idx, (cue, name, x, y, src, dest, duration) in enumerate((
            ("frontal lobes", "frontal", 4.30, 1.03, (3.38, 1.02), (3.63, 1.03), 1.03),
            ("parietal lobes", "parietal", -3.32, 3.42, (-1.79, 2.57), (-3.22, 3.15), 1.98),
            ("temporal lobes", "temporal", 2.98, -1.87, (2.38, -0.90), (2.63, -1.53), 1.36),
            ("occipital lobes", "occipital", -5.47, -2.44, (-3.49, -0.93), (-5.08, -2.15), 2.22),
        )):
            self.at(cue, lead=0.22)
            theme = LOBES[idx]
            marker = VGroup(label(name, x, y, theme), leader(side_landmark(*src), dest, theme))
            anims = [lobes[idx].animate.set_fill(opacity=0.81), FadeIn(marker)]
            if previous:
                anims.extend((FadeOut(previous), lobes[idx - 1].animate.set_fill(opacity=0.46)))
            self.play(*anims, run_time=0.54)
            self.play(lobes[idx].animate.set_fill(opacity=0.60), run_time=duration)
            previous = marker
        self.at("nerves hormones", lead=0.66)
        body = standing_body()
        book = notebook(2.33, 2.0)
        nerve = motor_tract()
        cortex = body_cortex()
        vessel = track(BLOOD, VESSEL, 10)
        shrinking = brain.cortex.copy()
        self.add(shrinking)
        self.play(FadeOut(brain), FadeOut(lobes), FadeOut(previous),
                  shrinking.animate.scale(0.18).move_to(body.brain), run_time=0.66)
        self.play(FadeOut(shrinking), FadeIn(body), FadeIn(nerve), FadeIn(book), run_time=0.46)
        self.at("hormones", lead=0.0)
        self.play(Create(vessel), traffic(vessel, ORANGE, count=4, radius=0.12), run_time=0.75)
        self.at("brain regions work")
        self.play(FadeIn(cortex), traffic(nerve, count=2, radius=0.15),
                  traffic(vessel, ORANGE, count=5, radius=0.11), run_time=1.42)
        self.at("coordinate that catch")
        catch(self, body, book, nerve, seconds=0.88)
        self.finish()


class S06PredictCrossing(SpokenScene):
    def construct(self):
        body, book, motor = vision_world()
        brain, names, falling, field, paths, question = predict_frame()
        seed = body.brain.copy()
        cortex = body_cortex()
        self.add(body, motor, book, cortex, scope_tag(size=28))
        self.at("the cortex has")
        self.add(seed)
        self.play(FadeOut(body), FadeOut(book), FadeOut(motor), FadeOut(cortex),
                  seed.animate.scale(4.2).move_to(ORIGIN), run_time=0.79)
        self.play(FadeOut(seed), FadeIn(brain), run_time=0.72)
        self.at("called hemispheres")
        self.play(FadeIn(names), run_time=0.55)
        self.at("left half mainly")
        left_hand = track(((-1.62, -0.28), (-0.73, -0.91), (0.80, -1.38),
                           (2.82, -1.65), (4.23, -1.93)), width=6.8)
        right_hand = left_hand.copy().flip(UP, about_point=ORIGIN)
        hand_left, hand_right = hand_marker(-1), hand_marker(1)
        self.play(FadeIn(hand_left), FadeIn(hand_right), brain[0][0].animate.set_fill(GOLD, 0.25), run_time=0.48)
        self.play(Create(left_hand), traffic(left_hand, count=2, radius=0.165),
                  hand_right.animate.set_fill(GOLD, 0.59), run_time=1.42)
        self.at("the right mainly")
        self.play(Create(right_hand), traffic(right_hand, count=2, radius=0.165),
                  hand_left.animate.set_fill(GOLD, 0.59), hand_right.animate.set_fill(BODY, 1),
                  brain[0][0].animate.set_fill(ANATOMY, 1), brain[1][0].animate.set_fill(GOLD, 0.25),
                  run_time=1.91)
        self.at("stare straight ahead")
        look = gaze()
        self.play(FadeOut(left_hand), FadeOut(right_hand), FadeOut(hand_left), FadeOut(hand_right),
                  brain[1][0].animate.set_fill(ANATOMY, 1), FadeIn(look), run_time=0.70)
        self.at("notebook slips")
        self.play(FadeIn(falling, shift=DOWN * 0.47), run_time=0.65)
        self.at("left of your gaze")
        self.play(FadeIn(field), run_time=0.63)
        self.play(FadeOut(look), run_time=0.46)
        self.at("which hemisphere sees")
        self.play(Write(question.question), Create(paths[0]), Create(paths[1]), run_time=1.33)
        self.play(*[hemisphere[0].animate.set_fill("#555F72") for hemisphere in brain],
                  run_time=1.46, rate_func=linear)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.add(*predict_frame(), scope_tag(size=28))
        self.wait(4.5)


class S08RevealCallosum(SpokenScene):
    def construct(self):
        brain, names, book, field, choices, question = predict_frame()
        solid = Arrow(point(-4.56, 0.83), point(2.26, 0.94), buff=0, color=GOLD, stroke_width=5)
        self.add(brain, names, book, field, choices, question, scope_tag(size=28))
        self.at("your right hemisphere")
        self.play(FadeOut(question), FadeOut(choices), Create(solid),
                  brain[0][0].animate.set_fill(ANATOMY, 1),
                  brain[1][0].animate.set_fill(GOLD, 0.30).set_stroke(GOLD, 3.4),
                  run_time=0.73, rate_func=linear)
        self.at("vision crosses")
        self.play(traffic(solid, count=2, radius=0.16),
                  brain[1][0].animate.set_fill(GOLD, 0.41), run_time=1.65)
        self.at("what you see left")
        self.play(traffic(solid, count=4, radius=0.165), run_time=3.03)
        bridge = callosum()
        self.at("a thick bridge")
        self.play(FadeOut(solid), FadeOut(book), FadeOut(field), FadeIn(bridge),
                  brain[1][0].animate.set_fill(ANATOMY, 1).set_stroke(GREY, 3.3), run_time=1.0)
        self.at("the corpus callosum")
        name = label("corpus callosum", 0, 3.15)
        pointer = leader((0.0, 2.84), (0.0, 0.14))
        self.play(Create(pointer), FadeIn(name), run_time=0.62)
        cross = track(((-1.54, -0.23), (0.0, -0.03), (1.55, -0.22)))
        return_cross = cross.copy().reverse_points()
        self.at("shares information")
        self.play(traffic(cross, count=3, radius=0.13),
                  brain[1][0].animate.set_fill(GOLD, 0.25), run_time=1.28)
        self.play(traffic(return_cross, count=3, radius=0.13),
                  brain[1][0].animate.set_fill(ANATOMY, 1),
                  brain[0][0].animate.set_fill(GOLD, 0.25), run_time=1.42)
        self.at("contains roughly")
        axons = label("about 200 million axons", 0, 3.15, WHITE, 32)
        self.play(swap(name, axons), brain[0][0].animate.set_fill(ANATOMY, 1), run_time=0.59)
        self.play(traffic(cross, count=5, radius=0.125), run_time=1.02)
        self.at("nerve fibers called")
        self.play(traffic(return_cross, count=5, radius=0.105), run_time=1.55)
        self.at("in most people")
        speech = label("speech · most people", -2.68, 3.10, GOLD)
        network = cortex_network(-1)
        self.play(FadeOut(axons), FadeOut(pointer), Create(network[0]), FadeIn(network[1]),
                  brain[0][0].animate.set_fill(GOLD, 0.26), run_time=0.94)
        self.at("networks on the left")
        self.play(FadeIn(speech), traffic(network[0][1], count=2, radius=0.14),
                  traffic(network[0][4], count=2, radius=0.14), run_time=1.38)
        self.finish()


class S09LateralizationMyth(SpokenScene):
    def construct(self):
        brain = dorsal_brain()
        names = hemisphere_labels()
        bridge = callosum()
        network = cortex_network(-1)
        speech = label("speech · most people", -2.68, 3.10, GOLD)
        brain[0][0].set_fill(GOLD, 0.26)
        self.add(brain, bridge, names, network, speech, scope_tag(size=28))
        self.at("surgeons sometimes")
        self.play(FadeOut(network), FadeOut(speech), brain[0][0].animate.set_fill(ANATOMY, 1), run_time=0.76)
        self.at("cut that bridge")
        cut = split_mark()
        severed = callosum(divided=True)
        self.play(Create(cut), ReplacementTransform(bridge, severed), run_time=0.93)
        self.at("treat severe epilepsy")
        self.play(cut.animate.set_stroke(color=GOLD, width=5),
                  brain[0][0].animate.set_stroke(TEXT, 5), brain[1][0].animate.set_stroke(TEXT, 5),
                  run_time=1.35)
        self.at("with the bridge cut")
        left = track(((-2.73, -0.81), (-2.27, -0.45), (-1.42, -0.24), (-0.30, -0.04)))
        right = left.copy().flip(UP, about_point=ORIGIN)
        self.play(Create(left), Create(right), brain[0][0].animate.set_stroke(GREY, 3.3),
                  brain[1][0].animate.set_stroke(GREY, 3.3), run_time=1.40)
        self.at("cannot share information")
        self.play(traffic(left, count=4, radius=0.14, end=0.91),
                  traffic(right, count=4, radius=0.14, end=0.91),
                  brain[0][0].animate.set_fill(GOLD, 0.23),
                  brain[1][0].animate.set_fill(GOLD, 0.23), run_time=2.42)
        self.at("researchers can test")
        left_network, right_network = cortex_network(-1), cortex_network()
        self.play(FadeOut(left), FadeOut(right), Create(left_network[0]), FadeIn(left_network[1]),
                  brain[0][0].animate.set_fill(ANATOMY, 1), run_time=1.23)
        self.play(Create(right_network[0]), FadeIn(right_network[1]),
                  brain[1][0].animate.set_fill(ANATOMY, 1), run_time=1.14)
        self.at("that division of work")
        self.play(traffic(left_network[0][0], radius=0.13), traffic(right_network[0][0], radius=0.13),
                  brain[0][0].animate.set_fill("#596477"),
                  brain[1][0].animate.set_fill("#596477"), run_time=0.85)
        self.at("is called lateralization")
        self.play(FadeIn(label("lateralization", 0, 3.13, GOLD, 37)), run_time=0.68)
        self.finish()


class S10ImagingTools(SpokenScene):
    def construct(self):
        brain = dorsal_brain()
        for hemisphere in brain:
            hemisphere[0].set_fill("#596477")
        cut, severed = split_mark().set_stroke(color=GOLD, width=5), callosum(divided=True)
        bridge = callosum()
        overlays = VGroup(hemisphere_labels(), cortex_network(-1), cortex_network(),
                          label("lateralization", 0, 3.13, GOLD, 37))
        self.add(brain, severed, cut, overlays, scope_tag(size=28))
        self.at("tools probe intact")
        self.play(FadeOut(cut), FadeOut(overlays), ReplacementTransform(severed, bridge),
                  brain[0][0].animate.set_fill(ANATOMY, 1),
                  brain[1][0].animate.set_fill(ANATOMY, 1), run_time=0.81)
        self.play(Transform(brain, imaging_brain()), FadeOut(bridge), run_time=1.04)
        sensors = scalp_sensors()
        self.play(LaggedStart(*[FadeIn(sensor) for sensor in sensors], lag_ratio=0.06), run_time=1.46)
        self.at("eeg uses scalp")
        eeg_name = label("EEG: electrical timing", 3.42, 2.24, GOLD, 31)
        eeg = eeg_plot()
        clock = ValueTracker(0)
        live_eeg = always_redraw(lambda: eeg.curve(lambda t: eeg_example(t + clock.get_value()), color=GOLD, width=4.6))
        self.play(FadeIn(eeg_name), FadeIn(eeg), run_time=0.74)
        self.at("scalp sensors")
        self.add(live_eeg)
        self.play(clock.animate.set_value(0.62), run_time=3.71, rate_func=linear)
        self.at("in milliseconds")
        self.play(clock.animate.set_value(0.91), run_time=1.42, rate_func=linear)
        self.at("structural mr")
        self.remove(live_eeg)
        slice1 = mri_slice(2.70, 2.15, 1.85, 0.72)
        slice2 = mri_slice(2.70, 2.15, 4.95, -0.78)
        self.play(Succession(AnimationGroup(FadeOut(sensors), FadeOut(eeg_name), FadeOut(eeg)),
                             FadeIn(slice1), run_time=0.63))
        anatomy_name = label("structural MRI: anatomy", 3.43, 2.24, TEXT, 29)
        self.play(FadeIn(anatomy_name), FadeIn(slice2), run_time=0.49)
        self.at("maps detailed anatomy")
        self.play(slice1.animate.scale(0.94), run_time=1.80)
        self.at("functional mr")
        oxygen = oxygen_plot()
        oxygen_name = label("fMRI: blood oxygen", 3.42, 2.24, TEXT, 31)
        self.play(Succession(AnimationGroup(FadeOut(slice1), FadeOut(slice2), FadeOut(anatomy_name)),
                             FadeIn(oxygen), run_time=0.58))
        sample = ValueTracker(0)
        oxygen_trace = oxygen.live_curve(oxygen_example, sample, color=TEXT, width=9)
        oxygen_dot = oxygen.dot(sample.get_value, lambda: oxygen_example(sample.get_value()),
                               color=TEXT, ring=TEXT, radius=0.16)
        self.play(FadeIn(oxygen_name), run_time=0.45)
        self.at("track slower blood")
        self.add(oxygen_trace, oxygen_dot)
        self.play(sample.animate.set_value(5.25), run_time=2.62, rate_func=linear)
        self.at("a baseline gives")
        baseline, baseline_name, guide = oxygen_reference(oxygen)
        self.play(Create(baseline), FadeIn(baseline_name), Create(guide),
                  sample.animate.set_value(6.3), run_time=1.12)
        self.at("a reference for")
        self.play(sample.animate.set_value(8.0), run_time=1.64, rate_func=linear)
        self.finish()


def closing_instruments():
    eeg = eeg_plot().curve(eeg_example, color=GOLD, width=6.5, n=190).set_width(2.58)
    oxygen = oxygen_plot().curve(oxygen_example, color=TEXT, width=6.5).set_width(2.58)
    eeg.move_to(point(2.88, -1.43))
    oxygen.move_to(point(5.62, -1.43))
    return VGroup(VGroup(eeg, label("EEG", 2.88, -0.54, TEXT, 30)),
                  VGroup(oxygen, label("fMRI", 5.62, -0.54, TEXT, 30)))


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        brain = imaging_brain()
        oxygen = oxygen_plot()
        trace = oxygen.curve(oxygen_example, color=TEXT, width=9)
        dot = Dot(oxygen.pt(8.0, oxygen_example(8.0)), radius=0.16, color=TEXT)
        plot_display = VGroup(oxygen, trace, oxygen_reference(oxygen), dot,
                              label("fMRI: blood oxygen", 3.42, 2.24, TEXT, 31))
        body = standing_body()
        book = notebook(2.33, 2.0)
        motor = motor_tract()
        hormones = track(BLOOD, VESSEL, 11)
        cortex = body_cortex()
        self.add(brain, plot_display, scope_tag(size=28))
        self.at("from a split")
        self.play(FadeOut(plot_display), brain.animate.scale(0.26).move_to(body.brain), run_time=0.98)
        self.play(FadeIn(body), FadeOut(brain), FadeIn(motor), FadeIn(book), run_time=0.60)
        self.at("brain scan")
        catch(self, body, book, motor, seconds=0.78)
        self.at("fast nerves")
        self.play(traffic(motor, count=2, radius=0.15), run_time=0.95)
        self.at("slower hormones")
        self.play(Create(hormones), traffic(hormones, ORANGE, count=3, radius=0.13, end=0.63), run_time=0.92)
        self.at("specialized regions")
        self.play(LaggedStart(*[FadeIn(area) for area in cortex], lag_ratio=0.19),
                  traffic(motor, count=3, radius=0.15), traffic(hormones, ORANGE, count=5, radius=0.125),
                  run_time=2.30)
        self.at("next explore")
        inset_center = point(5.05, 1.85)
        inset_scale = 0.34
        inset = dorsal_brain().scale(inset_scale, about_point=ORIGIN).shift(inset_center)
        bridge = callosum().scale(inset_scale, about_point=ORIGIN).shift(inset_center)
        self.play(FadeIn(inset), FadeIn(bridge), run_time=0.83)
        self.at("bridge between hemispheres")
        cut = split_mark().scale(0.75, about_point=ORIGIN).shift(inset_center)
        question = label("?", inset_center[0], 3.11, GOLD, 38)
        self.play(inset.animate.scale(1.15, about_point=inset_center),
                  bridge.animate.scale(1.15, about_point=inset_center), run_time=0.97)
        self.at("is cut")
        self.play(Create(cut), FadeIn(question), run_time=0.67)
        self.at("how studies match")
        self.play(LaggedStart(*[AnimationGroup(Create(trace), FadeIn(name)) for trace, name in closing_instruments()],
                              lag_ratio=0.36),
                  *[outline.animate.set_opacity(0.72) for outline, folds in inset],
                  *[folds.animate.set_stroke(opacity=0.72) for outline, folds in inset],
                  run_time=2.16)
        self.finish()


class S12End(EndCard):
    LINE = "Fast nerves, slower hormones, and specialized brain regions coordinate in networks."
