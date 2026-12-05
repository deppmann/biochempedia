"""Probing the Living Brain. The reaching participant is drawn in one oblique cutaway.

Pale gray = anatomy and tracer; teal = left hemisphere; violet = right hemisphere;
gold = neural activity; amber = blood oxygenation; coral = disruption.
"""

from bp_parts import *
from bp_style import EndCard

VIOLET = "#A888E0"
AMBER = "#F3A357"
CORAL = "#FF786F"
ANATOMY = "#D5DBE5"
BODY = "#495465"
SKIN = "#8996A7"
LEFT_TISSUE = "#265C66"
RIGHT_TISSUE = "#57486F"
VESSEL_DARK = "#99592F"
PREDICT = "What will the scan show?"
PREDICT_CARD = dict(left=1.15, y=0.67, size=32, color=AMBER, max_w=5.1)


def pt(x, y):
    return np.array([x, y, 0.0])


def contour(points, stroke=ANATOMY, width=2.5, fill=None, opacity=1, closed=False):
    path = VMobject(stroke_color=stroke, stroke_width=width, stroke_opacity=opacity)
    coords = [pt(*pair) for pair in points]
    path.set_points_smoothly([*coords, coords[0]] if closed else coords)
    if fill:
        path.set_fill(fill, 1)
    return path


def label(text, x, y, color=TEXT, size=34):
    return T(text, size, color, weight=MEDIUM).move_to(pt(x, y), aligned_edge=LEFT)


def pane_label(text, x, y, color=TEXT):
    return boxed_label(text, color=color, size=32, min_size=28).move_to(pt(x, y), aligned_edge=LEFT)


def connect(points, color=GREY):
    return VMobject(stroke_color=color, stroke_width=2).set_points_as_corners([pt(*p) for p in points])


BRAIN_EDGE = [
    (-4.32, 1.58), (-4.48, 1.93), (-4.24, 2.36), (-3.84, 2.58), (-3.56, 2.72),
    (-3.12, 2.66), (-2.80, 2.77), (-2.42, 2.72), (-2.11, 2.79), (-1.73, 2.67),
    (-1.34, 2.65), (-1.00, 2.46), (-0.68, 2.26), (-0.58, 1.93), (-0.72, 1.56),
    (-1.01, 1.42), (-1.19, 1.22), (-1.64, 1.14), (-2.06, 1.19), (-2.43, 1.08),
    (-2.85, 0.98), (-3.27, 1.08), (-3.67, 1.07), (-4.02, 1.21),
]
NEAR_EDGE = [
    (-4.32, 1.58), (-4.22, 1.96), (-3.94, 2.17), (-3.65, 2.21), (-3.37, 2.41),
    (-2.98, 2.42), (-2.62, 2.54), (-2.24, 2.54), (-1.93, 2.60), (-1.57, 2.51),
    (-1.21, 2.52), (-0.99, 2.35), *BRAIN_EDGE[12:],
]
FOLDS = [
    [(-4.10, 1.49), (-3.84, 1.56), (-3.77, 1.92), (-3.48, 1.99)],
    [(-3.93, 2.18), (-3.71, 2.09), (-3.48, 2.06), (-3.23, 2.21)],
    [(-3.72, 1.16), (-3.57, 1.35), (-3.28, 1.42), (-3.23, 1.72), (-2.98, 1.89)],
    [(-3.24, 2.40), (-3.10, 2.24), (-2.93, 2.19), (-2.70, 2.28), (-2.46, 2.22)],
    [(-3.04, 1.09), (-2.86, 1.30), (-2.58, 1.43), (-2.48, 1.64), (-2.63, 1.89)],
    [(-2.40, 2.52), (-2.25, 2.35), (-2.34, 2.13), (-2.12, 1.94)],
    [(-2.30, 1.26), (-2.16, 1.52), (-1.91, 1.66), (-1.64, 1.61), (-1.48, 1.46)],
    [(-1.79, 2.51), (-1.75, 2.31), (-1.91, 2.08), (-1.72, 1.96), (-1.53, 2.03)],
    [(-1.41, 2.48), (-1.23, 2.25), (-1.31, 2.05), (-1.10, 1.93), (-0.77, 1.99)],
    [(-1.48, 1.21), (-1.30, 1.41), (-1.29, 1.65), (-1.08, 1.80)],
]
FOCUS = (-1.64, 2.11)
SECOND_SITE = (-2.63, 2.31)
CLOSE_ANCHOR = pt(-2.55, 1.4)
CLOSE_SCALE = 1.37
CLOSE_SHIFT = pt(-0.10, -0.39)
CORTEX_ROUTE = [(-3.96, 1.65), (-3.38, 1.85), (-2.79, 2.03), (-2.19, 1.94), FOCUS]
CORD = [(-2.55, 0.84), (-2.53, 0.38), (-2.53, -0.20), (-2.74, -1.25), (-2.79, -2.33)]
MOTOR_ROUTE = [CORD[0], (-2.53, 0.34), (-2.54, -0.28), (-2.12, -0.63),
               (-1.39, -1.30), (-0.67, -1.78), (0.22, -1.64), (0.85, -1.45)]
SENSORY_ROUTE = [(-2.58, 0.61), (-2.62, -0.10), (-2.50, -0.39), (-2.04, -0.84),
                 (-1.00, -1.87), (-0.51, -1.97), (0.57, -1.70), (1.41, -1.55), (3.10, -1.47)]


def close_position(xy):
    return (pt(*xy) - CLOSE_ANCHOR) * CLOSE_SCALE + CLOSE_ANCHOR + CLOSE_SHIFT


def close_shape(mob):
    return mob.scale(CLOSE_SCALE, about_point=CLOSE_ANCHOR).shift(CLOSE_SHIFT)


def cerebellum():
    shape = contour([(-4.08, 0.77), (-3.89, 1.07), (-3.41, 1.10), (-3.04, 0.83),
                     (-3.11, 0.52), (-3.51, 0.36), (-3.86, 0.47)], ANATOMY, 2, "#596778", closed=True)
    folds = [
        contour([(-3.98, y + 0.10), (-3.76, y + 0.04), (-3.48, y + 0.02), (-3.20, y + 0.08)],
                "#A1B0C1", 1.8)
        for y in (0.51, 0.63, 0.75, 0.87)
    ]
    return VGroup(shape, *folds)


def head():
    skull = contour([(-4.70, 1.80), (-4.60, 2.32), (-4.30, 2.69), (-3.68, 2.91),
                     (-2.76, 2.95), (-1.76, 2.96), (-0.88, 2.77), (-0.39, 2.38),
                     (-0.28, 1.85), (0.02, 1.49), (-0.26, 1.36), (-0.27, 1.07),
                     (-0.47, 0.71), (-0.89, 0.56), (-1.43, 0.55), (-1.75, 0.16),
                     (-1.84, -0.53), (-2.44, -0.55), (-3.14, -0.35), (-3.13, 0.11),
                     (-4.06, 0.24), (-4.52, 0.73), (-4.71, 1.33)], SKIN, 3, "#303B4A", closed=True)
    far = contour(BRAIN_EDGE, VIOLET, 3, RIGHT_TISSUE, closed=True)
    near = contour(NEAR_EDGE, TEAL, 3, LEFT_TISSUE, closed=True)
    folds = VGroup(*(contour(points, TEAL, 2.1, opacity=0.85) for points in FOLDS))
    far_folds = VGroup(*(contour(points, VIOLET, 2, opacity=0.9) for points in [
        [(-4.34, 1.96), (-4.15, 2.23), (-3.92, 2.30)],
        [(-3.67, 2.30), (-3.76, 2.43), (-3.55, 2.59), (-3.35, 2.54)],
        [(-3.16, 2.47), (-3.11, 2.56), (-2.92, 2.64)],
        [(-2.52, 2.59), (-2.51, 2.68), (-2.36, 2.67)],
        [(-1.90, 2.66), (-1.72, 2.59), (-1.57, 2.61)],
    ]))
    stem = contour([(-2.94, 1.15), (-2.78, 0.97), (-2.61, 0.61),
                    (-2.54, 0.39), (-2.35, 0.48), (-2.31, 0.89), (-2.14, 1.22)],
                   ANATOMY, 2.1, "#748290", closed=True)
    face = VGroup(
        contour([(-0.83, 1.46), (-0.68, 1.52), (-0.51, 1.49)], ANATOMY, 2.1),
        Dot(pt(-0.60, 1.46), radius=0.044, color=ANATOMY),
        contour([(-0.55, 1.02), (-0.43, 0.99), (-0.32, 1.01)], SKIN, 2),
    )
    return VGroup(skull, stem, cerebellum(), far, near, folds, far_folds, face)


def reaching_arm(reach):
    """The forearm extends from the seated cutaway and closes at the mug handle."""
    wrist = 1.50 + 1.18 * reach
    y = -1.86 + 0.39 * reach
    elbow = -1.14 + 0.58 * reach
    elbow_y = -1.81 + 0.28 * reach
    cuff = wrist - 0.27
    arm = contour([(-2.11, -0.54), (-1.45, -0.89), (elbow - 0.34, elbow_y + 0.19),
                   (elbow, elbow_y), (0.50, -1.39), (cuff, y + 0.17),
                   (cuff + 0.04, y - 0.19), (0.57, -1.83), (elbow + 0.04, elbow_y - 0.53),
                   (elbow - 0.42, elbow_y - 0.44), (-1.67, -1.47), (-2.13, -1.22)], SKIN, 3,
                  "#677587", closed=True)
    palm = contour([(cuff - 0.04, y + 0.13), (wrist + 0.13, y + 0.19),
                    (wrist + 0.41, y + 0.11), (wrist + 0.53, y - 0.02),
                    (wrist + 0.39, y - 0.19), (wrist + 0.16, y - 0.23), (cuff, y - 0.15)],
                   ANATOMY, 2, SKIN, closed=True)
    fingers = VGroup(*(contour([(wrist + 0.08, y + h), (wrist + 0.35, y + h - 0.035),
                               (wrist + 0.49, y + h - 0.065 - 0.075 * reach)], ANATOMY, 1.3)
                       for h in (0.11, 0.02, -0.065)))
    return VGroup(arm, palm, fingers)


def mug():
    handle = Ellipse(width=0.78, height=0.75, stroke_color=ANATOMY, stroke_width=4).move_to(pt(3.39, -1.50))
    cup = contour([(3.53, -1.06), (4.70, -1.06), (4.61, -1.77), (4.47, -2.19),
                   (4.10, -2.27), (3.74, -2.19), (3.61, -1.87)], ANATOMY, 3, "#808C9B", closed=True)
    rim = Ellipse(width=1.20, height=0.33, stroke_color=ANATOMY, stroke_width=2.6,
                  fill_color="#303946", fill_opacity=1).move_to(pt(4.12, -1.06))
    reflection = contour([(4.42, -1.30), (4.40, -1.63), (4.35, -1.96)], "#AFB8C5", 2.1)
    return VGroup(handle, cup, rim, reflection)


class Cutaway:
    """A seated participant built at two registered magnifications, with the same mug."""

    def __init__(self, reach=1.0, close=False):
        seat = RoundedRectangle(width=0.72, height=3.0, corner_radius=0.26, stroke_color=SKIN,
                                stroke_width=2, fill_color="#202835", fill_opacity=1).move_to(pt(-4.33, -1.79))
        body = contour([(-3.11, 0.06), (-2.69, -0.29), (-1.78, -0.31), (-1.32, -0.71),
                        (-1.46, -1.49), (-1.49, -2.55), (-0.04, -2.80), (0.36, -3.34),
                        (-3.69, -3.32), (-3.94, -2.63), (-3.82, -1.19), (-3.60, -0.45)],
                       SKIN, 3, BODY, closed=True)
        spine = contour(CORD, ANATOMY, 9).set_z_index(1)
        self.body = VGroup(seat, body, spine)
        self.head = head()
        self.reach = ValueTracker(reach)
        self.arm = reaching_arm(reach)
        self.arm.add_updater(lambda arm: arm.become(reaching_arm(self.reach.get_value())))
        table = RoundedRectangle(width=5.70, height=0.18, corner_radius=0.07, stroke_color=SKIN,
                                 stroke_width=2, fill_color=BODY, fill_opacity=1).move_to(pt(3.00, -2.37))
        self.tabletop = VGroup(table, mug())
        self.close = close
        if close:
            close_shape(self.head)

    def add(self, scene):
        if not self.close:
            scene.add(self.body)
        scene.add(self.head, self.tabletop, self.arm)

    def framing(self, close):
        if close:
            return self.head.animate.scale(CLOSE_SCALE, about_point=CLOSE_ANCHOR).shift(CLOSE_SHIFT)
        return self.head.animate.shift(-CLOSE_SHIFT).scale(1 / CLOSE_SCALE, about_point=CLOSE_ANCHOR)


def patch_extent(level):
    center = pt(*FOCUS)
    outer = Ellipse(width=0.29 + 0.92 * level, height=0.20 + 0.77 * level,
                    stroke_color=AMBER, stroke_width=2.0,
                    fill_color=AMBER, fill_opacity=0.15 + 0.59 * level).rotate(0.28).move_to(center)
    inner = Ellipse(width=0.14 + 0.25 * level, height=0.10 + 0.21 * level,
                    stroke_width=0, fill_color=AMBER,
                    fill_opacity=0.30 + 0.60 * level).rotate(0.28).move_to(center)
    return VGroup(outer, inner)


def patch(level=0.86, close=False):
    mark = patch_extent(level)
    return close_shape(mark) if close else mark


def live_patch(level):
    return always_redraw(lambda: patch(level.get_value()))


def schematic():
    return scope_tag(size=28, color=ANATOMY)


def signal(scene, path, seconds, color=GOLD, radius=0.105, accompany=()):
    """A traveling signal with a short trail on the route currently being discussed."""
    phase = ValueTracker(0)
    dot = Dot(radius=radius, color=color).set_z_index(2)
    trail = VMobject(stroke_color=color, stroke_width=6).set_z_index(2)
    dot.add_updater(lambda m: m.move_to(path.point_from_proportion(phase.get_value())))
    trail.add_updater(
        lambda m: m.pointwise_become_partial(path, max(0, phase.get_value() - 0.26), phase.get_value())
    )
    scene.add(trail, dot)
    scene.play(phase.animate.set_value(1), *accompany, run_time=seconds, rate_func=linear)
    scene.remove(trail, dot)


class S00Hook(SpokenScene):
    def construct(self):
        world = Cutaway(reach=0.19)
        blood = ValueTracker(0.03)
        overlay = live_patch(blood)
        question = question_card("Why does the scan light up late?", left=0.30, y=1.72,
                                 size=37, color=AMBER, max_w=5.85)
        world.add(self)
        self.add(overlay, schematic(), question)
        self.at("why does this")
        self.play(world.reach.animate.set_value(0.59), run_time=2.8)
        self.at("a hand is already")
        self.play(FadeOut(question), world.reach.animate.set_value(0.85), run_time=2.65)
        self.at("brain has coordinated")
        self.play(world.reach.animate.set_value(0.95), blood.animate.set_value(0.22), run_time=2.18)
        self.at("bright patch on")
        self.play(blood.animate.set_value(0.88), run_time=2.53)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Probing the Living Brain"
    LESSON = "Nervous System Architecture, Brain Imaging and Behavior"

    def construct(self):
        world = Cutaway(reach=0.95)
        overlay = patch(0.88)
        world.add(self)
        self.add(overlay, schematic())
        title = fit_text(self.TITLE, max_w=6.1, size=52, min_size=45, max_lines=2,
                         font=TITLE_FONT).move_to(pt(3.18, 1.28))
        self.play(FadeIn(title, shift=UP * 0.13), run_time=0.35)
        self.play(FadeOut(overlay), world.reach.animate.set_value(1.0), run_time=0.9)
        self.wait(0.42)
        self.play(FadeOut(title), run_time=0.24)


class S02BodyPathways(SpokenScene):
    def construct(self):
        world = Cutaway()
        world.add(self)
        self.add(schematic())
        bracket = connect([(-4.63, 2.62), (-4.99, 2.62), (-4.99, -2.31), (-3.20, -2.31)])
        central_focus = contour(BRAIN_EDGE, ANATOMY, 4.0, closed=True).set_fill(ANATOMY, 0.34)
        central = label("Central nervous system", 0.40, 2.23)
        central_line = connect([(0.16, 2.22), (-0.17, 2.22)])
        periphery = VGroup(contour(MOTOR_ROUTE, ANATOMY, 4), contour(SENSORY_ROUTE, SKIN, 3.7))
        branches = VGroup(
            contour([(-1.04, -1.69), (-0.72, -1.43), (-0.42, -1.23)], SKIN, 2.8),
            contour([(0.61, -1.69), (0.87, -1.83), (1.18, -1.77)], SKIN, 2.8),
            contour([(1.48, -1.56), (1.82, -1.28), (2.30, -1.21)], SKIN, 2.8),
        )
        peripheral = label("Peripheral nerves", 0.40, 0.46)
        peripheral_line = connect([(0.22, 0.46), (-0.22, 0.46), (-1.50, -0.71)])
        self.at("to follow the reach")
        self.play(Create(bracket), world.body[2].animate.set_stroke(ANATOMY, width=14),
                  DrawBorderThenFill(central_focus), run_time=3.28)
        self.at("central nervous system")
        self.play(FadeIn(central), Create(central_line), run_time=0.82)
        self.at("nerves linking this")
        self.play(FadeOut(central_focus), Create(periphery), Create(branches),
                  FadeIn(peripheral), Create(peripheral_line), run_time=1.68)
        self.at("peripheral nervous system")
        self.play(periphery.animate.set_stroke(ANATOMY, width=7.8), run_time=1.24)
        self.at("signals from skin")
        touch = Ellipse(width=1.14, height=0.55)
        touch.set_stroke(GOLD, 3).set_fill(GOLD, 0.87).move_to(pt(2.88, -1.47))
        self.play(FadeIn(touch), run_time=0.22)
        sensory = contour(list(reversed(SENSORY_ROUTE)), GOLD, 10)
        signal(self, sensory.copy(), 1.25, radius=0.14, accompany=(Create(sensory),))
        self.at("commands to skeletal")
        muscle = contour([(-0.83, -1.69), (-0.18, -1.47), (0.48, -1.49),
                          (1.04, -1.44), (1.62, -1.57), (1.04, -1.77), (0.23, -1.83)],
                         GOLD, 2, closed=True).set_fill(GOLD, 0.75)
        self.play(FadeOut(VGroup(touch, sensory)), run_time=0.18)
        motor = contour(MOTOR_ROUTE, GOLD, 10)
        signal(self, motor.copy(), 0.96, radius=0.14, accompany=(Create(motor),))
        self.play(FadeIn(muscle), run_time=0.35)
        self.play(FadeOut(VGroup(central, central_line, peripheral, peripheral_line, bracket,
                                periphery, branches, muscle, motor)), run_time=0.53)
        self.finish()


class S03Coordination(SpokenScene):
    def construct(self):
        world = Cutaway()
        world.add(self)
        self.add(schematic())
        cortex = close_shape(contour(NEAR_EDGE, TEAL, 5.8, closed=True))
        cortex_tag = label("Cerebral cortex", 0.77, 2.39, TEAL)
        thalamus = close_shape(Ellipse(width=0.74, height=0.47, stroke_color=ANATOMY,
                                      stroke_width=2.5, fill_color="#A6B2BE", fill_opacity=1)
                               .rotate(0.25).move_to(pt(-2.72, 1.61)))
        relay = close_shape(contour([(-2.72, 1.61), (-3.12, 1.64), (-3.57, 1.92), (-3.98, 1.70)]))
        thal_tag = label("Thalamus", -5.36, -1.81)
        thal_line = connect([(-3.00, 1.02), (-3.22, 0.42), (-4.26, -0.72), (-4.26, -1.35)])
        visual = close_shape(Ellipse(width=0.72, height=0.83, color=GOLD,
                                     fill_color=GOLD, fill_opacity=0.80).rotate(-0.30).move_to(pt(-3.92, 1.70)))
        frontal = close_shape(Ellipse(width=1.10, height=0.69, color=GOLD,
                                      fill_color=GOLD, fill_opacity=0.72).rotate(0.40).move_to(pt(*FOCUS)))
        cereb = close_shape(cerebellum()).set_stroke(ANATOMY, width=3.6)
        cereb_tag = label("Cerebellum", -6.20, -1.47)
        cereb_line = connect([(-5.31, -1.19), (-5.31, -0.92), (-4.35, 0.05)])
        self.at("the cerebral cortex", lead=0)
        self.play(world.framing(True), FadeOut(world.body), run_time=1.35)
        self.play(Create(cortex), run_time=1.02)
        self.at("folded outer layer")
        self.play(FadeIn(cortex_tag), run_time=0.58)
        self.at("the thalamus relays")
        self.play(FadeOut(VGroup(cortex, cortex_tag)), GrowFromCenter(thalamus), run_time=0.63)
        self.play(FadeIn(thal_tag), Create(thal_line), run_time=0.53)
        self.at("visual signals to")
        signal(self, relay, 1.60, radius=0.17)
        self.at("areas of cortex")
        self.play(FadeOut(VGroup(thal_tag, thal_line, thalamus)), FadeIn(visual), run_time=0.67)
        self.at("see the mug")
        signal(self, close_shape(contour(CORTEX_ROUTE)), 0.90)
        self.at("plan the reach")
        self.play(FadeIn(frontal), run_time=0.57)
        self.at("behind the brainstem")
        self.play(FadeOut(VGroup(visual, frontal)), DrawBorderThenFill(cereb), run_time=1.21)
        self.at("cerebellum helps coordinate")
        self.play(FadeIn(cereb_tag), Create(cereb_line), run_time=0.67)
        self.play(world.reach.animate.set_value(0.97), run_time=0.9)
        self.play(FadeOut(VGroup(cereb_tag, cereb_line, cereb)), run_time=0.65)
        self.finish()


def structural_slice(ct=False):
    """Registered schematic slice. Contrast changes while the landmarks stay fixed."""
    shade = "#333944" if ct else "#707982"
    rim = "#F1F2F4" if ct else "#ABB6C2"
    gray = "#737981" if ct else "#CED3D9"
    mid = "#606670" if ct else "#A2ADB9"
    perimeter = contour([(-4.43, 1.55), (-4.43, 2.16), (-3.96, 2.57), (-3.02, 2.72),
                         (-2.25, 2.75), (-1.42, 2.65), (-0.64, 2.24), (-0.63, 1.56),
                         (-1.20, 1.10), (-2.39, 0.92), (-3.56, 0.99), (-4.12, 1.22)],
                        rim, 6 if ct else 3, shade, closed=True)
    tissue = contour(NEAR_EDGE, gray, 2.8, gray, closed=True).scale(0.87).shift(DOWN * 0.09)
    inner = contour([(-3.95, 1.69), (-3.64, 1.94), (-3.28, 1.86), (-2.89, 1.98),
                     (-2.48, 2.04), (-2.02, 1.88), (-1.36, 2.05), (-1.11, 1.71),
                     (-1.62, 1.47), (-2.16, 1.48), (-2.59, 1.36), (-3.11, 1.31),
                     (-3.57, 1.43)], mid, 2, mid, closed=True)
    ventricle = contour([(-3.30, 1.69), (-3.00, 1.79), (-2.67, 1.70), (-2.48, 1.80),
                         (-2.04, 1.76), (-1.84, 1.65)], shade, 7.5 if ct else 6)
    folds = VGroup(*(contour(points, shade, 2, opacity=0.80) for points in FOLDS))
    folds.scale(0.85, about_point=tissue.get_center()).shift(DOWN * 0.06)
    return close_shape(VGroup(perimeter, tissue, inner, folds, ventricle))


class S04Anatomy(SpokenScene):
    def construct(self):
        world = Cutaway(close=True)
        world.add(self)
        self.add(schematic())
        mri = structural_slice()
        ct = structural_slice(ct=True)
        mri_tag = pane_label("Structural MRI", 0.70, 2.01, ANATOMY)
        ct_tag = pane_label("CT", 0.70, 2.01, ANATOMY)
        anatomy_tag = label("Brain structure", 1.21, 1.08)
        self.at("structural magnetic resonance")
        self.play(Rotate(world.head, angle=-0.07, about_point=close_position((-2.52, 1.61))),
                  run_time=1.72)
        self.at("maps anatomy")
        self.play(FadeIn(mri[0], scale=0.90), run_time=1.05)
        self.at("magnetic fields and")
        self.play(LaggedStart(FadeIn(mri[1]), FadeIn(mri[2]), Create(mri[3]), FadeIn(mri[4]),
                              lag_ratio=0.15), run_time=1.58)
        self.play(FadeIn(mri_tag), run_time=0.44)
        self.at("computed tomography")
        self.play(FadeOut(mri_tag), run_time=0.46)
        self.at("tissue density")
        self.play(Transform(mri, ct), run_time=1.48)
        self.play(FadeIn(ct_tag), run_time=0.52)
        self.at("both show brain")
        self.play(FadeIn(anatomy_tag), run_time=0.78)
        self.at("the reach also", lead=0.43)
        self.play(FadeOut(VGroup(mri, ct_tag, anatomy_tag)),
                  Rotate(world.head, angle=0.07, about_point=close_position((-2.52, 1.61))),
                  run_time=0.43)
        self.play(world.framing(False), FadeIn(world.body), world.reach.animate.set_value(0.60),
                  run_time=0.86)
        self.at("raises a question")
        signal(self, contour(CORTEX_ROUTE), 2.53, radius=0.22,
               accompany=(world.reach.animate.set_value(1.0),))
        self.finish()


SENSOR_POINTS = [(-4.02, 2.91), (-3.48, 3.02), (-2.91, 3.06), (-2.32, 3.08), (-1.72, 3.06)]
EEG_SOURCE = (-2.89, 2.24)


def scalp_sensors():
    return VGroup(*(RoundedRectangle(width=0.31, height=0.17, corner_radius=0.06,
                                     stroke_color=ANATOMY, stroke_width=2.4,
                                     fill_color="#A8B5C4", fill_opacity=1).move_to(pt(*xy))
                    for xy in SENSOR_POINTS))


def eeg_wave(t):
    """Illustrative summed voltage of synchronized groups, over a short millisecond window."""
    return sum(np.exp(-((t - delay) / 3.2) ** 2) * np.sin(TAU * (t - delay) / 3.9)
               for delay in (3.7, 4.1, 4.5)) / 3


def voltage_field(plot, end=10):
    xs = np.linspace(0, end, 100)
    points = [plot.pt(x, eeg_wave(x)) for x in xs]
    area = VMobject(fill_color=GOLD, fill_opacity=0.8, stroke_width=0)
    return area.set_points_as_corners([plot.pt(0, 0), *points, plot.pt(end, 0), plot.pt(0, 0)])


def eeg_display():
    plot = Plot(box=(0.47, 6.13, 0.32, 2.52), xr=(0, 10), yr=(-0.9, 0.9), stroke=2)
    baseline = Line(plot.pt(0, 0), plot.pt(10, 0), stroke_color=GREY, stroke_width=2)
    trace = plot.curve(eeg_wave, color=GOLD, width=7.5)
    heading = label("EEG", 0.47, 2.47, GOLD, 39)
    display = RoundedRectangle(width=5.94, height=2.61, corner_radius=0.16, stroke_width=2.2,
                               stroke_color="#6D6250", fill_color="#393326", fill_opacity=1)
    display.move_to(pt(3.30, 1.44))
    return plot, display, baseline, trace, heading


def cortical_source():
    return VGroup(*(Dot(pt(x, y), radius=0.12, color=GOLD)
                    for x, y in [EEG_SOURCE, (-3.08, 2.15), (-2.73, 2.28)]))


def scalp_spread():
    return VGroup(*(contour([EEG_SOURCE, ((EEG_SOURCE[0] + x) / 2, 2.68), (x, y - 0.09)],
                            GOLD, 3.2, opacity=0.65)
                    for x, y in SENSOR_POINTS))


def scalp_layers():
    """A transparent view of the skull and scalp immediately under the EEG electrodes."""
    skull_arc = [(-4.46, 2.44), (-4.15, 2.63), (-3.68, 2.76), (-3.10, 2.81),
                 (-2.38, 2.82), (-1.72, 2.82), (-1.27, 2.77)]
    scalp_arc = [(-4.50, 2.71), (-4.11, 2.97), (-3.68, 3.07), (-3.01, 3.12),
                  (-2.38, 3.14), (-1.73, 3.14), (-1.25, 3.05)]
    band = contour([*scalp_arc, *reversed(skull_arc)], ANATOMY, 2.5, ANATOMY, closed=True)
    return VGroup(band.set_fill(ANATOMY, 0.86), contour(scalp_arc, SKIN, 3.2))


def scalp_field(wide=True):
    width = 3.02 if wide else 1.08
    x, y = EEG_SOURCE
    return contour([(x - 0.18, y + 0.02), (x - width / 2, 2.91), (x, 3.04),
                    (x + width / 2, 2.98), (x + 0.20, y + 0.02)], GOLD, 3.8,
                   closed=True).set_fill(GOLD, 0.58 if wide else 0.69)


def eeg_timing():
    tag = pane_label("1–10 ms timing", 0.47, -0.28, GOLD)
    leader = connect([(-1.66, 3.08), (-0.19, 3.08), (-0.19, -0.28), (0.26, -0.28)])
    return VGroup(leader, tag)


class S05FastTiming(SpokenScene):
    def construct(self):
        world = Cutaway()
        world.add(self)
        self.add(schematic())
        pads = scalp_sensors()
        source = cortical_source()
        plot, display, baseline, trace, heading = eeg_display()
        quick_path = contour([EEG_SOURCE, (-2.93, 2.61), SENSOR_POINTS[2]])
        spread = scalp_spread()
        timing = eeg_timing()
        self.add(pads.shift(UP * 0.40))
        self.at("scalp sensors record")
        self.play(pads.animate.shift(DOWN * 0.40), run_time=1.15)
        self.at("electrical signals from")
        self.play(LaggedStart(*(GrowFromCenter(cell) for cell in source), lag_ratio=0.36),
                  FadeIn(display), run_time=1.75)
        self.at("neurons signaling together")
        signal(self, quick_path, 1.22)
        sweep = ValueTracker(0.1)
        field = always_redraw(lambda: voltage_field(plot, sweep.get_value()))
        self.add(field)
        self.play(FadeIn(baseline), Create(trace), sweep.animate.set_value(10),
                  run_time=2.0, rate_func=linear)
        self.at("this is electroencephalography")
        self.play(FadeIn(heading), run_time=0.48)
        self.at("signals reach the scalp")
        layers = scalp_layers()
        narrow_field = scalp_field(wide=False)
        self.play(FadeIn(layers), DrawBorderThenFill(narrow_field), run_time=1.32)
        self.bring_to_front(pads)
        self.at("the skull and scalp")
        self.play(Create(spread[2]), run_time=0.55)
        self.at("spread them out")
        self.play(LaggedStart(Create(spread[1]), Create(spread[3]), Create(spread[0]), Create(spread[4]),
                              lag_ratio=0.23), pads.animate.set_fill(GOLD),
                  Transform(narrow_field, scalp_field()), run_time=1.64)
        self.at("timing down to milliseconds")
        self.play(Create(timing[0]), FadeIn(timing[1]), run_time=0.76)
        self.at("blurrier location")
        self.play(spread.animate.set_stroke(opacity=0.34), narrow_field.animate.set_fill(opacity=0.33),
                  run_time=0.96)
        self.finish()


def tissue_vessel():
    chamber = Ellipse(width=5.75, height=4.87, stroke_color=TEAL, stroke_width=3,
                      fill_color="#23444F", fill_opacity=1).move_to(pt(-2.72, 0.43))
    tissue = VGroup(*(contour(points, "#395E6B", 2) for points in [
        [(-4.76, 1.19), (-4.50, 1.79), (-3.75, 1.81), (-3.52, 2.46)],
        [(-4.96, 0.43), (-4.40, 0.59), (-3.95, 0.46), (-3.44, 0.77)],
        [(-4.79, -0.67), (-4.01, -0.64), (-3.86, -0.16), (-3.24, -0.03)],
        [(-3.98, -1.31), (-3.41, -1.34), (-3.04, -0.99), (-2.75, -0.65)],
        [(-2.55, 2.60), (-2.30, 1.95), (-1.78, 1.69), (-1.26, 1.73)],
        [(-1.02, -1.06), (-1.51, -0.83), (-1.86, -1.07), (-2.09, -1.61)],
        [(-0.48, -0.46), (-0.89, 0.02), (-1.31, -0.14), (-1.59, 0.18)],
    ]))
    track = contour([(-4.88, -0.22), (-4.24, 0.08), (-3.65, 0.83),
                     (-3.05, 1.19), (-2.38, 0.99), (-1.82, 0.61), (-0.57, 0.67)])
    wall = track.copy().set_stroke(ANATOMY, 42)
    blood = track.copy().set_stroke(VESSEL_DARK, 35)
    return VGroup(chamber, tissue, wall, blood), track


def venous_fill(track, flow):
    fill = VMobject(stroke_color=AMBER, stroke_width=34)
    fill.add_updater(lambda segment: segment.pointwise_become_partial(track, 0.015, flow.get_value()))
    return fill


def field_bundle(bent=False):
    lines = VGroup()
    for i in range(7):
        x = -4.32 + 0.53 * i
        displacement = (i - 3) * 0.16 + 0.32 if bent else 0
        lines.add(contour([(x, -1.04), (x, -0.30), (x + displacement, 0.48),
                           (x + displacement * 1.3, 1.20), (x, 2.02)],
                          BLUE, 5.2, opacity=0.91))
    return lines


def anchored_vessel():
    vessel = contour([(-2.08, 1.96), (-1.88, 2.09), (-1.70, 2.03),
                      (-1.54, 2.17), (-1.27, 2.24)], AMBER, 4.3)
    return close_shape(vessel)


class S06BloodSignal(SpokenScene):
    def construct(self):
        world = Cutaway()
        world.add(self)
        plot, display, baseline, trace, heading = eeg_display()
        pads = scalp_sensors().set_fill(GOLD)
        spread = scalp_field().set_fill(opacity=0.33)
        old = VGroup(display, voltage_field(plot), baseline, trace, heading, scalp_layers(),
                     scalp_spread().set_stroke(opacity=0.34), eeg_timing(), cortical_source(), spread)
        self.add(old, pads, schematic())
        location, timing, cause = VGroup(
            pane_label("Location", 0.0, 0.0),
            pane_label("Timing", 0.0, 0.0),
            pane_label("Cause", 0.0, 0.0),
        ).arrange(RIGHT, buff=0.22).move_to(pt(3.28, 1.78))
        overlay = patch(0.84)
        fmri = pane_label("Functional MRI", 0.47, 2.38, AMBER)
        resolution = label("1–3 mm spatial resolution", 1.00, 1.30, AMBER, 32)
        leader = connect([(-1.22, 2.12), (-0.57, 2.11), (0.67, 1.30), (0.81, 1.30)], AMBER)
        tissue, track = tissue_vessel()
        flow = ValueTracker(0.10)
        blood = venous_fill(track, flow)
        hemo = pane_label("Oxygen-poor hemoglobin", 0.41, 1.35, AMBER)
        hemo_leader = connect([(-1.07, 0.65), (-0.48, 0.65), (0.23, 1.34)], AMBER)
        self.at("each tool trades off")
        self.play(FadeOut(old), FadeOut(pads, shift=UP * 0.22), run_time=0.74)
        self.at("location", lead=0.35)
        self.play(FadeIn(location), run_time=0.36)
        self.at("timing", lead=0.37)
        self.play(FadeIn(timing), run_time=0.36)
        self.at("cause", lead=0.22)
        self.play(FadeIn(cause), run_time=0.36)
        self.at("match it to your")
        self.play(FadeOut(VGroup(location, timing, cause)), run_time=0.58)
        self.play(GrowFromCenter(overlay), run_time=1.52)
        self.at("functional mr")
        self.play(FadeIn(fmri), run_time=0.67)
        self.at("imaps activity more")
        self.play(world.framing(True), FadeOut(world.body), Transform(overlay, patch(0.84, close=True)),
                  run_time=1.45)
        self.at("1 to 3 millimeters")
        self.play(FadeIn(resolution), Create(leader), run_time=0.56)
        self.wait(0.55)
        self.play(FadeOut(VGroup(fmri, resolution, leader)), run_time=0.40)
        self.play(FadeOut(VGroup(world.head, overlay)), FadeIn(tissue, scale=0.26), run_time=1.08)
        self.at("active neurons draw")
        self.add(blood)
        self.play(flow.animate.set_value(0.63), run_time=2.61, rate_func=linear)
        self.at("changing how much")
        self.play(flow.animate.set_value(0.80), run_time=1.38, rate_func=linear)
        self.play(FadeIn(hemo), Create(hemo_leader), run_time=0.54)
        self.at("carries oxygen")
        self.play(flow.animate.set_value(0.86), run_time=1.24)
        self.at("hemoglobin without oxygen")
        straight = field_bundle()
        self.play(Create(straight), run_time=1.15)
        self.at("distorts the local magnetic")
        self.play(Transform(straight, field_bundle(bent=True)), run_time=1.56)
        self.at("the scanner detects")
        blood.clear_updaters()
        self.play(FadeOut(VGroup(hemo, hemo_leader, straight)), run_time=0.32)
        self.play(FadeOut(VGroup(tissue, blood)), FadeIn(world.head),
                  FadeIn(patch(0.84, close=True)), FadeIn(anchored_vessel()), run_time=0.84)
        self.finish()


NEURAL_RAIL = 1.71
BLOOD_BASELINE = -0.18
BURSTS = (1.0, 3.25)


def response_plot():
    return Plot(box=(1.12, 6.22, BLOOD_BASELINE, 0.78), xr=(0, 16.5), yr=(0, 1.85), stroke=2)


def blood_response(t):
    """Schematic BOLD kernel with the lesson's example 5 s peak and 14 s overall response."""
    if t <= 0 or t >= 14:
        return 0
    if t <= 5:
        return 0.5 * (1 - np.cos(PI * t / 5))
    return 0.5 * (1 + np.cos(PI * (t - 5) / 9))


def strip_panel(y, height, shade, border):
    return RoundedRectangle(width=5.51, height=height, corner_radius=0.13, fill_color=shade,
                            fill_opacity=1, stroke_color=border, stroke_width=2).move_to(pt(3.67, y))


def timeline():
    neural = VGroup(
        strip_panel(2.33, 1.61, "#373025", "#68573A"),
        Line(pt(1.12, NEURAL_RAIL), pt(6.22, NEURAL_RAIL), color=GOLD, stroke_width=2).set_opacity(0.55),
        label("Neural activity", 1.12, 2.72, GOLD),
    )
    plot = response_plot()
    answer = VGroup(strip_panel(0.37, 2.04, "#3F2E26", "#795239"),
                    Line(plot.pt(0, 0), plot.pt(16.5, 0), color=AMBER, stroke_width=2.5).set_opacity(0.65))
    ticks = VGroup(*(Line(pt(plot.pt(x, 0)[0], NEURAL_RAIL), pt(plot.pt(x, 0)[0], 2.22),
                           color=GOLD, stroke_width=13) for x in BURSTS))
    return neural, answer, ticks


def timeline_world(scene, level=0.84):
    world = Cutaway(close=True)
    world.add(scene)
    overlay = patch(level, close=True)
    scene.add(overlay, anchored_vessel(), schematic())
    return overlay


class S07Predict(SpokenScene):
    def construct(self):
        overlay = timeline_world(self, level=0.08)
        neural, answer, ticks = timeline()
        first_curve = response_plot().curve(lambda t: blood_response(t - BURSTS[0]),
                                            x0=BURSTS[0], x1=BURSTS[1], color=AMBER, width=6)
        question = question_card(PREDICT, **PREDICT_CARD)
        self.at("picture 2 brief bursts")
        self.play(FadeIn(neural[0]), Create(neural[1]), run_time=1.1)
        self.play(FadeIn(neural[2]), run_time=0.46)
        self.at("that same spot", lead=0.25)
        self.play(GrowFromEdge(ticks[0], DOWN), run_time=0.46)
        self.at("the scan's response")
        self.play(FadeIn(answer[0]), Create(answer[1]), run_time=0.66)
        self.at("response to the", lead=0)
        bright = patch(1.0, close=True)
        bright[0].set_fill(AMBER, 0.95)
        self.play(Create(first_curve), Transform(overlay, bright), run_time=2.48, rate_func=linear)
        self.at("when the later", lead=0.24)
        burst = close_shape(Ellipse(width=1.12, height=0.79, stroke_color=GOLD, stroke_width=4,
                                    fill_color=GOLD, fill_opacity=0.88).move_to(pt(*FOCUS)))
        self.play(GrowFromEdge(ticks[1], DOWN), FadeIn(burst), run_time=0.44)
        self.play(FadeOut(burst), Transform(overlay, patch(0.84, close=True)), run_time=0.63)
        self.at("what might the scan")
        self.play(answer[0].animate.set_fill("#5C3926"), run_time=1.4)
        self.at("blood responses overlap", lead=0)
        self.play(FadeOut(first_curve), answer[0].animate.set_fill("#191D26"), FadeIn(question),
                  run_time=2.28)
        self.finish()


class S08PredictPause(PredictPause):
    QUESTION = PREDICT
    CARD = PREDICT_CARD
    SECONDS = 4.5

    def construct(self):
        timeline_world(self)
        neural, answer, ticks = timeline()
        answer[0].set_fill("#191D26")
        self.add(neural, answer, ticks, question_card(self.QUESTION, **self.CARD))
        self.wait(self.SECONDS)


class S09Lag(SpokenScene):
    def construct(self):
        world = Cutaway(reach=1, close=True)
        overlay = patch(0.84, close=True)
        vessel = anchored_vessel()
        world.add(self)
        neural, answer, ticks = timeline()
        question = question_card(PREDICT, **PREDICT_CARD)
        answer[0].set_fill("#191D26")
        self.add(overlay, vessel, schematic(), neural, answer, ticks, question)
        plot = response_plot()
        curve = plot.curve(lambda t: sum(blood_response(t - burst) for burst in BURSTS),
                           color=AMBER, width=6.5)
        def area_under_curve(end):
            points = [plot.pt(x, sum(blood_response(x - burst) for burst in BURSTS))
                      for x in np.linspace(0, end, 64)]
            return Polygon(plot.pt(0, 0), *points, plot.pt(end, 0),
                           stroke_width=0, fill_color=AMBER, fill_opacity=0.64)

        reveal = ValueTracker(0.1)
        envelope = always_redraw(lambda: area_under_curve(reveal.get_value()))
        oxygen = label("Blood oxygenation", 1.12, 1.11, AMBER, size=32)
        self.at("the responses can")
        self.play(FadeOut(question), answer[0].animate.set_fill("#3F2E26"), run_time=0.36)
        self.at("blur into 1 broad rise")
        self.add(envelope)
        self.play(Create(curve), reveal.animate.set_value(16.5), run_time=5.03, rate_func=linear)
        self.at("blood oxygenation")
        envelope.clear_updaters()
        self.play(FadeIn(oxygen), envelope.animate.set_fill(AMBER, 0.86), run_time=0.70)
        self.at("lags neural activity")
        # Near the peak of the summed response, both gold bursts are already over.
        xs = np.linspace(*plot.xr, 160)
        peak = max(xs, key=lambda t: sum(blood_response(t - burst) for burst in BURSTS))
        lag = DoubleArrow(plot.pt(BURSTS[1], 0) + DOWN * 0.22, plot.pt(peak, 0) + DOWN * 0.22,
                          buff=0, color=AMBER, stroke_width=4, tip_length=0.10)
        self.play(GrowFromCenter(lag), run_time=0.72)
        self.at("that's why the bright", lead=0.10)
        self.play(FadeOut(VGroup(neural, answer, ticks, curve, envelope, oxygen, lag, vessel)),
                  Transform(overlay, patch(0.03)), world.framing(False), FadeIn(world.body),
                  world.reach.animate.set_value(0.19), run_time=0.76)
        blood = ValueTracker(0.03)
        self.remove(overlay)
        self.add(live_patch(blood))
        self.play(world.reach.animate.set_value(0.77), run_time=0.51)
        self.at("builds after the hand", lead=0)
        self.play(world.reach.animate.set_value(1.0), blood.animate.set_value(0.84), run_time=2.03)
        self.finish()


def lesion(wide=False):
    points = [(-2.26, 2.17), (-1.83, 2.51), (-1.23, 2.47), (-0.87, 2.16),
              (-1.10, 1.73), (-1.64, 1.62), (-2.08, 1.78)]
    if wide:
        points = [(-2.60, 2.32), (-2.02, 2.70), (-1.30, 2.60), (-0.72, 2.37),
                  (-0.76, 1.88), (-1.46, 1.45), (-2.20, 1.60)]
    area = contour(points, CORAL, 8 if wide else 10, closed=True)
    area.set_fill(CORAL, 0.62 if wide else 0.68)
    return area


def tracer_dots():
    positions = [(-3.85, 1.49), (-3.34, 2.25), (-3.00, 1.36), (-2.74, 2.42), (-2.47, 1.63),
                 (-2.23, 2.42), (-2.03, 1.54), (-1.84, 2.25), (-1.50, 1.55), (-1.02, 2.09)]
    return VGroup(*(Dot(pt(x, y), radius=0.126, color=ANATOMY) for x, y in positions))


def uptake_overlay():
    outer = contour([(-2.68, 1.58), (-2.51, 1.95), (-2.16, 2.08), (-1.90, 2.40),
                     (-1.50, 2.47), (-1.18, 2.21), (-1.26, 1.94), (-1.70, 1.76),
                     (-2.10, 1.62)], ANATOMY, 2.5, closed=True).set_fill(ANATOMY, 0.52)
    inner = outer.copy().scale(0.65).shift(pt(0.19, 0.06)).set_fill(ANATOMY, 0.85)
    return VGroup(outer, inner)


class S10Observation(SpokenScene):
    def construct(self):
        world = Cutaway()
        overlay = patch(0.84)
        tracer = close_shape(tracer_dots())
        world.add(self)
        self.add(overlay, schematic())
        tracer_label = pane_label("Radioactive tracer", 1.12, 1.20, ANATOMY)
        pet = pane_label("PET", 1.12, 2.20, ANATOMY)
        linked = label("Activity linked to the task", 1.12, 1.20, size=31)
        map_area = close_shape(uptake_overlay())
        damaged = close_shape(lesion()).set_stroke(width=5).set_fill(CORAL, 0.30)
        self.at("positron emission tomography")
        self.play(FadeOut(overlay), world.framing(True), FadeOut(world.body), run_time=1.58)
        self.at("records activity indirectly")
        self.play(LaggedStart(*(GrowFromCenter(dot) for dot in tracer), lag_ratio=0.24), run_time=2.54)
        self.at("it follows a")
        self.play(FadeIn(tracer_label), run_time=0.51)
        self.at("radioactive tracer")
        self.play(tracer.animate.scale(0.40).move_to(map_area), FadeIn(map_area), FadeIn(pet),
                  run_time=1.65)
        self.at("track processes such")
        self.play(FadeOut(tracer_label), tracer.animate.set_opacity(0.45), run_time=0.50)
        self.at("these recordings show")
        self.play(FadeIn(linked), world.reach.animate.set_value(0.26), run_time=1.20)
        self.at("linked to a task")
        self.play(world.reach.animate.set_value(1.0), run_time=2.24)
        self.at("to test whether", lead=0.45)
        self.play(FadeOut(VGroup(linked, pet, map_area, tracer)), run_time=0.25)
        self.play(FadeIn(damaged), run_time=0.49)
        self.at("behavior after disruption")
        self.play(damaged.animate.set_stroke(width=10).set_fill(CORAL, 0.68), run_time=1.37)
        self.finish()


def coil(site=FOCUS):
    x = site[0] + 0.11
    y = 3.09 if site == FOCUS else 3.17
    loop_l = Ellipse(width=0.65, height=0.29, stroke_color=ANATOMY, stroke_width=4,
                     fill_color="#394350", fill_opacity=1).rotate(0.15).move_to(pt(x - 0.27, y))
    loop_r = Ellipse(width=0.65, height=0.29, stroke_color=ANATOMY, stroke_width=4,
                     fill_color="#394350", fill_opacity=1).rotate(0.13).move_to(pt(x + 0.27, y + 0.04))
    handle = RoundedRectangle(width=0.80, height=0.19, corner_radius=0.07, stroke_color=ANATOMY,
                              stroke_width=2.6, fill_color=BODY, fill_opacity=1).rotate(0.27)
    handle.move_to(pt(x + 0.86, y + 0.19))
    return VGroup(handle, loop_r, loop_l).scale(1.20)


def cortical_pulse(site=FOCUS):
    x, y = site
    mark = Ellipse(width=1.02, height=0.67, color=CORAL,
                   fill_color=CORAL, fill_opacity=0.78).rotate(0.19).move_to(pt(x, y))
    field = contour([(x - 0.50, 2.96), (x - 0.40, 2.46), (x, y + 0.03),
                     (x + 0.40, 2.46), (x + 0.50, 2.96)], CORAL, 2.4,
                    closed=True).set_fill(CORAL, 0.42)
    rays = VGroup(field, *(contour([(x + j * 0.20, 2.92), (x + j * 0.16, (2.9 + y) / 2),
                                   (x + j * 0.09, y + 0.18)], CORAL, 4.6)
                           for j in (-1, 0, 1)))
    return rays, mark


class S11Disruption(SpokenScene):
    def construct(self):
        world = Cutaway(close=True)
        world.add(self)
        damaged = close_shape(lesion())
        halo = close_shape(lesion(wide=True))
        lesion_label = pane_label("Lesion", 1.13, 1.95, CORAL)
        lesion_line = connect([(-0.31, 2.03), (0.92, 1.95)], CORAL)
        hardware = coil()
        tms_label = pane_label("TMS", 0.53, 2.12, CORAL)
        rays, target = cortical_pulse()
        self.add(damaged, schematic())
        self.at("a lesion is")
        self.play(damaged.animate.set_fill(CORAL, 0.97), run_time=2.27)
        self.play(FadeIn(lesion_label), run_time=0.58)
        self.at("rarely isolate 1 structure")
        self.play(Transform(damaged, halo), Create(lesion_line), run_time=1.95)
        self.at("for temporary disruption")
        self.play(FadeOut(VGroup(damaged, lesion_label, lesion_line)), world.framing(False),
                  FadeIn(world.body), run_time=1.32)
        self.play(FadeIn(hardware.shift(UP * 0.30)), run_time=0.83)
        self.at("transcranial magnetic stimulation")
        self.play(hardware.animate.shift(DOWN * 0.30), FadeIn(tms_label), run_time=1.77)
        self.at("magnetic pulse from")
        self.play(Create(rays), run_time=0.75)
        self.play(GrowFromCenter(target), FadeOut(rays), run_time=0.58)
        self.at("to surface cortex")
        self.play(FadeOut(VGroup(target, tms_label)), hardware.animate.shift(UP * 0.23), run_time=0.65)
        self.finish()


def case_label(text):
    return pane_label(text, 0.48, 1.98, CORAL)


class S12Cause(SpokenScene):
    def construct(self):
        world = Cutaway()
        world.add(self)
        hardware = coil().shift(UP * 0.23)
        self.add(hardware, schematic())
        fake = case_label("Fake click")
        other_site = case_label("Other site")
        other_time = case_label("Other time")
        target_site = case_label("Target site and time")
        result = label("Behavior changes", 0.48, 0.81, CORAL)
        flat = Line(pt(0.52, 0.81), pt(1.12, 0.81), color=ANATOMY, stroke_width=6)
        no_change = label("No change", 1.35, 0.81, ANATOMY, size=32)
        control_result = VGroup(flat, no_change)
        click = VGroup(*(Arc(radius=r, start_angle=-0.45, angle=0.75,
                             arc_center=pt(-0.24, 3.20), color=ANATOMY, stroke_width=5.7)
                         for r in (0.40, 0.69, 0.98)))
        self.at("a fake click")
        self.play(FadeIn(fake), run_time=0.43)
        self.play(LaggedStart(*(Create(arc) for arc in click), lag_ratio=0.39), run_time=0.75)
        self.play(FadeOut(click), hardware.animate.shift(DOWN * 0.23), run_time=0.58)
        self.play(Create(flat), FadeIn(no_change), run_time=0.37)
        self.at("researchers compare it")
        self.play(FadeOut(VGroup(fake, control_result)), run_time=0.25)
        self.play(FadeIn(other_site), Transform(hardware, coil(SECOND_SITE)), run_time=0.61)
        self.at("real pulses at")
        rays, mark = cortical_pulse(SECOND_SITE)
        self.play(Create(rays), run_time=0.30)
        self.play(FadeOut(rays), FadeIn(mark), run_time=0.32)
        self.play(FadeOut(mark), Create(flat), FadeIn(no_change), run_time=0.33)
        self.at("and times", lead=0)
        self.play(FadeOut(VGroup(other_site, control_result)), run_time=0.22)
        self.play(FadeIn(other_time), Transform(hardware, coil()), run_time=0.38)
        rays, mark = cortical_pulse()
        self.play(Create(rays), run_time=0.26)
        self.play(FadeOut(rays), FadeIn(mark), run_time=0.27)
        self.play(FadeOut(mark), Create(flat), FadeIn(no_change), run_time=0.25)
        self.at("a change only for", lead=0)
        self.play(FadeOut(VGroup(other_time, control_result)), run_time=0.22)
        self.play(FadeIn(target_site), run_time=0.37)
        self.at("target pulses supports")
        self.play(Create(rays), run_time=0.33)
        self.play(FadeOut(rays), FadeIn(mark), run_time=0.42)
        self.play(world.reach.animate.set_value(0.44), FadeIn(result), run_time=0.52)
        self.at("a causal role")
        route = contour(list(reversed(CORTEX_ROUTE)))
        self.play(FadeOut(mark), run_time=0.29)
        signal(self, route, 1.33, color=GOLD)
        self.at("and its network")
        self.play(FadeOut(VGroup(hardware, target_site, result)), world.reach.animate.set_value(1),
                  run_time=1.05)
        self.finish()


class S13End(EndCard):
    LINE = "Match brain tools to questions about anatomy, activity, and cause."
