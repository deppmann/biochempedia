"""The Body's Two-Speed Alarm, in one carried schematic of the body.

Color map: WHITE sensory cues and brain, ORANGE sympathetic alarm and adrenaline,
BLUE parasympathetic recovery, GOLD cortisol, GREY anatomy and circulation.
"""
from bp_parts import *
from bp_style import EndCard


BODY_X = -2.57
ANATOMY = "#485563"
VESSEL = "#9DAFBE"
BOARD = "#252E3A"
SUGAR = "#B7DC99"


def point(x, y):
    return np.array([x, y, 0.0])


def body_point(x, y):
    return point(BODY_X + x, y)


def outline(start, curves, color=GREY, fill=ANATOMY, stroke=2.5):
    shape = VMobject(stroke_color=color, stroke_width=stroke, fill_color=fill, fill_opacity=1)
    shape.start_new_path(point(*start))
    for control_a, control_b, end in curves:
        shape.add_cubic_bezier_curve_to(point(*control_a), point(*control_b), point(*end))
    shape.close_path()
    return shape


def silhouette():
    half = [
        (0.87, 3.24), (1.05, 2.14), (0.59, 1.68),
        (0.58, 1.43), (1.08, 1.45), (1.50, 1.12),
        (1.86, 0.36), (2.19, -0.52), (2.18, -0.95),
        (1.97, -1.04), (1.72, -0.76), (1.44, -0.29),
        (1.21, 0.30), (1.07, -0.23), (1.29, -0.92),
        (1.27, -1.46), (1.07, -2.18), (0.99, -2.91),
        (1.13, -3.04), (1.03, -3.19), (0.54, -3.19),
        (0.40, -2.96), (0.43, -2.28), (0.24, -1.49),
        (0, -1.30),
    ]
    edge = [(0, 3.36), *half, *[(-x, y) for x, y in reversed(half[:-1])]]
    shape = VMobject(stroke_color=GREY, stroke_width=3, fill_color=ANATOMY, fill_opacity=1)
    shape.set_points_smoothly([body_point(x, y) for x, y in [*edge, edge[0]]])
    return shape


def brain_icon():
    brain = outline((-0.53, -0.1), [
        ((-0.73, 0.08), (-0.54, 0.31), (-0.33, 0.3)),
        ((-0.23, 0.49), (-0.02, 0.43), (0.09, 0.37)),
        ((0.28, 0.47), (0.49, 0.32), (0.48, 0.23)),
        ((0.69, 0.17), (0.68, -0.12), (0.45, -0.19)),
        ((0.35, -0.32), (0.15, -0.28), (0.07, -0.23)),
        ((-0.10, -0.34), (-0.38, -0.24), (-0.53, -0.1)),
    ], WHITE, "#D5DDEA")
    folds = VGroup(*[
        ArcBetweenPoints(point(*a), point(*b), angle=1.15, color=ANATOMY, stroke_width=2.7)
        for a, b in [((-0.35, 0.22), (-0.34, -0.08)),
                     ((-0.03, 0.30), (-0.10, -0.12)),
                     ((0.26, 0.23), (0.31, -0.12))]
    ])
    return VGroup(brain, folds).move_to(body_point(0, 2.67)).set_z_index(2)


def heart_icon(color=GREY):
    return outline((0, -0.36), [
        ((-0.22, -0.21), (-0.53, 0.06), (-0.38, 0.25)),
        ((-0.27, 0.41), (-0.08, 0.37), (0.01, 0.19)),
        ((0.16, 0.39), (0.36, 0.38), (0.42, 0.17)),
        ((0.52, -0.03), (0.25, -0.27), (0, -0.36)),
    ], color, color).scale(0.83).move_to(body_point(0.24, 0.53)).set_z_index(4)


def airways_icon(wide=False):
    lung = outline((-0.20, 0.51), [
        ((-0.47, 0.68), (-0.76, 0.27), (-0.78, -0.03)),
        ((-0.86, -0.44), (-0.70, -0.61), (-0.44, -0.54)),
        ((-0.22, -0.52), (-0.17, -0.30), (-0.17, -0.06)),
        ((-0.17, 0.14), (-0.12, 0.42), (-0.20, 0.51)),
    ], GREY, "#687788", 2)
    lungs = VGroup(lung, lung.copy().flip(UP, about_point=ORIGIN)).flip(RIGHT)
    tubes = VGroup(
        Line(point(0, 0.83), point(0, 0.31)),
        Line(point(0, 0.36), point(-0.47, 0.01)),
        Line(point(0, 0.36), point(0.47, 0.01)),
    ).set_stroke(ORANGE if wide else VESSEL, width=8 if wide else 4)
    picture = VGroup(lungs, tubes).move_to(body_point(0, 0.79)).set_z_index(1)
    if wide:
        picture.stretch(1.12, 0)
    return picture


def pupil(wide=False):
    eye = Ellipse(width=0.44, height=0.24, stroke_width=2, color=WHITE, fill_color=TEXT, fill_opacity=1)
    iris = Dot(radius=0.096 if wide else 0.047, color=ORANGE if wide else BG)
    return VGroup(eye, iris).move_to(body_point(0, 2.12)).set_z_index(3)


def sweat():
    drop = outline((0, 0.12), [
        ((-0.08, 0.01), (-0.11, -0.06), (-0.05, -0.10)),
        ((0.02, -0.15), (0.11, -0.10), (0.08, -0.03)),
        ((0.06, 0.02), (0.02, 0.09), (0, 0.12)),
    ], ORANGE, ORANGE, 1.5)
    return VGroup(*[drop.copy().move_to(body_point(x, y))
                    for x, y in [(-2.32, -0.77), (-2.47, -0.91), (-2.27, -1.05)]]).set_z_index(3)


def bell_icon():
    bell = outline((-0.34, -0.19), [
        ((-0.27, -0.09), (-0.25, -0.02), (-0.24, 0.10)),
        ((-0.20, 0.39), (0.20, 0.39), (0.24, 0.10)),
        ((0.25, -0.02), (0.27, -0.09), (0.34, -0.19)),
        ((0.14, -0.23), (-0.14, -0.23), (-0.34, -0.19)),
    ], WHITE, BOARD)
    return VGroup(bell, Dot(point(0, -0.31), radius=0.055, color=WHITE)).move_to(point(-6.06, 2.36))


def bell_rings():
    center = bell_icon().get_center()
    return VGroup(*[
        Arc(radius=r, start_angle=-0.48, angle=0.96, arc_center=center, color=WHITE, stroke_width=3.5)
        for r in (0.73, 1.21, 1.72, 2.23, 2.59)
    ])


def bike_icon():
    rear, front, crank, seat, fork = [
        point(*p) for p in [(-0.47, -0.14), (0.49, -0.14), (0.02, -0.14), (-0.15, 0.21), (0.33, 0.22)]
    ]
    wheels = [Circle(radius=0.23, stroke_color=WHITE, stroke_width=5.0, fill_color=GREY,
                     fill_opacity=0.70).move_to(p) for p in (rear, front)]
    frame = VMobject(stroke_color=WHITE, stroke_width=2.5).set_points_as_corners(
        [rear, seat, fork, crank, rear, seat, crank]
    )
    return VGroup(*wheels, frame, Line(front, point(0.27, 0.4), color=WHITE),
                  Line(point(0.27, 0.4), point(0.43, 0.4), color=WHITE),
                  Line(point(-0.28, 0.24), point(-0.08, 0.24), color=WHITE)).move_to(point(-5.73, 2.34))


def crowd_thought():
    cloud = Ellipse(width=3.06, height=1.83, stroke_color=WHITE, stroke_width=2.5,
                    fill_color=BOARD, fill_opacity=1).move_to(point(3.42, 1.25))
    tail = VGroup(Dot(point(1.57, 1.69), radius=0.09, color=WHITE),
                  Dot(point(1.27, 1.83), radius=0.055, color=WHITE))
    people = VGroup()
    for x, y in [(2.55, 1.38), (3.13, 1.38), (3.71, 1.38), (4.29, 1.38), (2.84, 0.99), (4.0, 0.99)]:
        people.add(Dot(point(x, y), radius=0.125, color=WHITE),
                   RoundedRectangle(width=0.38, height=0.28, corner_radius=0.11, stroke_width=0,
                                    fill_color=WHITE, fill_opacity=1).move_to(point(x, y - 0.25)))
    return VGroup(cloud, tail, people).scale(1.25, about_point=point(3.42, 1.25))


def hand_icon():
    start = (-0.35, -0.60)
    edge = [
        (-0.47, -0.27), (-0.50, -0.03), (-0.77, 0.18), (-0.77, 0.33),
        (-0.64, 0.35), (-0.40, 0.13), (-0.40, 0.73), (-0.29, 0.84),
        (-0.18, 0.73), (-0.18, 0.33), (-0.09, 0.92), (0.04, 0.93),
        (0.12, 0.83), (0.10, 0.35), (0.21, 0.77), (0.33, 0.75),
        (0.39, 0.65), (0.33, 0.27), (0.47, 0.52), (0.57, 0.48),
        (0.60, 0.38), (0.49, -0.16), (0.30, -0.37), (0.28, -0.60), start,
    ]
    hand = VMobject(stroke_color=GREY, stroke_width=3, fill_color=ANATOMY, fill_opacity=1)
    hand.set_points_as_corners([point(*p) for p in [start, *edge]])
    return hand.move_to(point(3.45, 0.37))


def nerve_path(coords, color, width=7):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [body_point(x, y) for x, y in coords]
    ).set_z_index(2)


def nerves():
    # Tracts are schematic and kept visually separate from blood vessels.
    orange = [(-0.27, 2.39), (-0.37, 1.78), (-0.38, 1.24), (-0.40, -0.24), (-0.61, -0.61)]
    blue = [(0.25, 2.39), (0.40, 1.75), (0.56, 1.26), (0.57, 0.82), (0.31, 0.53)]
    return VGroup(
        nerve_path(orange, ORANGE),
        nerve_path([(-0.38, 1.19), (-0.56, 0.93), (-0.73, 0.70)], ORANGE),
        nerve_path([(-0.39, 0.65), (-0.06, 0.51), (0.24, 0.53)], ORANGE),
    ), nerve_path(blue, BLUE)


def travel(path, color, radius=0.13):
    signal = Dot(path.get_start(), radius=radius, color=color).set_z_index(7)
    flash = path.copy().set_stroke(color, width=29, opacity=0.66).set_z_index(path.z_index + 1)
    return AnimationGroup(
        ShowPassingFlash(flash, time_width=0.45, rate_func=linear),
        Succession(FadeIn(signal, run_time=0.13),
                   MoveAlongPath(signal, path, rate_func=linear, run_time=1),
                   FadeOut(signal, run_time=0.19)),
    )


def beat_heart(heart, count=3, expansion=1.29):
    def systole(alpha):
        return 0.5 - 0.5 * np.cos(TAU * count * alpha)
    return heart.animate(rate_func=systole).scale(expansion)


def breathing(airways, count=1, expansion=1.24):
    def inhale(alpha):
        return 0.5 - 0.5 * np.cos(TAU * count * alpha)
    return airways.animate(rate_func=inhale).stretch(expansion, 0)


def closeup(icon, x, y, height):
    return icon.copy().set_height(height).move_to(point(x, y))


def upkeep_icon():
    return outline((0.08, 0.48), [
        ((0.05, 0.26), (0.20, 0.22), (0.31, 0.32)),
        ((0.64, 0.42), (0.69, -0.01), (0.52, -0.20)),
        ((0.36, -0.39), (0.02, -0.34), (-0.13, -0.49)),
        ((-0.32, -0.43), (-0.14, -0.20), (0.04, -0.14)),
        ((0.19, -0.04), (0.09, 0.06), (0.01, 0.17)),
        ((-0.09, 0.29), (-0.10, 0.41), (-0.08, 0.48)),
        ((-0.03, 0.52), (0.03, 0.52), (0.08, 0.48)),
    ], VESSEL, "#8290A0").move_to(body_point(-0.15, -0.56)).set_z_index(3)


def kidney():
    return outline((0.27, -0.02), [
        ((0.03, 0.03), (0.03, 0.22), (0.25, 0.31)),
        ((0.22, 0.59), (-0.27, 0.58), (-0.39, 0.25)),
        ((-0.57, -0.05), (-0.40, -0.53), (-0.07, -0.47)),
        ((0.13, -0.45), (0.29, -0.27), (0.27, -0.02)),
    ], VESSEL, "#687788")


def adrenal_cap(color=GOLD):
    return outline((-0.31, -0.10), [
        ((-0.30, 0.08), (-0.10, 0.36), (0.04, 0.31)),
        ((0.16, 0.21), (0.23, 0.02), (0.32, -0.08)),
        ((0.13, -0.17), (-0.14, -0.17), (-0.31, -0.10)),
    ], color, color, 2)


def adrenal_organs():
    kidneys = VGroup(kidney().scale(0.71).move_to(body_point(-0.65, -0.62)),
                     kidney().flip(UP).scale(0.71).move_to(body_point(0.65, -0.62))).set_z_index(2)
    caps = VGroup(*[adrenal_cap(VESSEL).scale(0.58).move_to(body_point(x, -0.24))
                    for x in (-0.65, 0.65)]).set_z_index(3)
    return kidneys, caps


def blood_loop():
    return outline((-0.14, 1.29), [
        ((-0.95, 1.30), (-1.05, 0.56), (-0.91, -0.05)),
        ((-0.90, -0.65), (-0.67, -1.02), (-0.20, -1.02)),
        ((0.43, -1.02), (0.87, -0.67), (0.87, 0.19)),
        ((0.87, 0.76), (0.67, 1.34), (-0.14, 1.29)),
    ], VESSEL, ANATOMY, stroke=3).shift(RIGHT * BODY_X).set_fill(opacity=0).set_z_index(2)


def body_world(wide=False, alarm=False, blood=False):
    """Fixed coordinates for the body and every organ carried between scenes."""
    world = VGroup(silhouette(), brain_icon())
    world.brain = world[1]
    world.airways = airways_icon(wide)
    world.heart = heart_icon(ORANGE if alarm else GREY)
    world.loop = blood_loop()
    world.kidneys, world.caps = adrenal_organs()
    if blood:
        world.add(world.loop, world.kidneys, world.caps)
    return world


def messenger_dots(color, fractions):
    loop = blood_loop()
    return VGroup(*[Dot(loop.point_from_proportion(fraction), radius=0.147, color=color)
                    for fraction in fractions]).set_z_index(5)


def blood_motion(dots, start_fractions, distance, path=None):
    loop = blood_loop() if path is None else path

    def move(group, alpha):
        for dot, start in zip(group, start_fractions):
            dot.move_to(loop.point_from_proportion((start + distance * alpha) % 1))

    return UpdateFromAlphaFunc(dots, move, rate_func=linear)


def stress_label(label, color, x=3.48, y=1.8, size=32):
    return fit_text(label, max_w=5.55, size=size, min_size=28, color=color).move_to(point(x, y))


class S00Hook(SpokenScene):
    def construct(self):
        body = body_world()
        bell = bell_icon()
        ear = Arc(radius=0.16, start_angle=PI / 2, angle=PI, color=WHITE, stroke_width=3)
        ear.move_to(body_point(-0.82, 2.39)).set_z_index(3)
        offset = point(-0.21, -0.15)
        body.shift(-offset)
        ear.shift(-offset)
        crossing = VGroup(*[
            Polygon(point(x, -3.52), point(x + 0.52, -3.52), point(x + 0.36, -3.27),
                    point(x - 0.08, -3.27), stroke_width=0, fill_color=GREY, fill_opacity=0.50)
            for x in (-1.35, -0.50, 0.35, 1.20)
        ])
        tag = scope_tag(size=28, color=TEXT)
        self.add(body, ear, bell, tag)
        self.at("bell rings")
        rings = bell_rings()
        self.play(LaggedStart(*[Create(ring, run_time=0.66) for ring in rings], lag_ratio=0.48), run_time=1.78)
        self.at("at a crosswalk")
        self.play(FadeIn(crossing), run_time=0.50)
        self.at("you hop back")
        question = stress_label("How does your\nheart settle?", TEXT, y=1.68, size=44)
        self.play(body.animate.shift(offset), ear.animate.shift(offset), FadeIn(question), run_time=0.48)
        self.at("your heart pounds")
        body.heart.set_fill(ORANGE).set_stroke(ORANGE)
        detail = closeup(heart_icon(ORANGE), 3.45, -0.40, 1.70)
        self.play(FadeIn(body.heart), FadeIn(detail), FadeOut(VGroup(bell, *rings[2:], crossing, ear)),
                  *[ring.animate.set_stroke(opacity=0.24) for ring in rings[:2]], run_time=0.48)
        self.play(beat_heart(body.heart, 2), beat_heart(detail, 2), run_time=0.65)
        self.at("breaths deepen")
        open_airways = airways_icon(True)
        self.add(body.airways)
        air_detail = closeup(open_airways, 3.45, -0.43, 1.80)
        self.play(Transform(body.airways, open_airways), FadeOut(detail), run_time=0.33)
        self.play(FadeIn(air_detail), run_time=0.44)
        self.at("palms turn damp")
        drops = sweat()
        drops_detail = closeup(drops, 3.45, -0.43, 1.58)
        self.play(FadeOut(air_detail), run_time=0.34)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in drops], lag_ratio=0.25),
                  LaggedStart(*[GrowFromCenter(d) for d in drops_detail], lag_ratio=0.22), run_time=1.22)
        self.at("how does your brain")
        self.play(FadeOut(VGroup(drops, drops_detail)), run_time=0.44)
        self.play(Indicate(body.brain, color=WHITE, scale_factor=1.10),
                  FadeIn(detail), run_time=0.46)
        self.play(beat_heart(detail, 4), beat_heart(body.heart, 4), run_time=1.75)
        self.finish()


class S01Title(TitleCard):
    TITLE = "The Body's Two-Speed Alarm"
    LESSON = "The Body's Alarm System"

    def construct(self):
        body = body_world(wide=True, alarm=True)
        self.add(body, body.airways, body.heart, scope_tag(size=28, color=TEXT))
        title = fit_text(self.TITLE.replace(" Two-Speed", "\nTwo-Speed"), max_w=5.65, size=47,
                         min_size=35, font=TITLE_FONT).move_to(point(3.36, 1.25))
        rule = Line(point(2.24, 0.17), point(4.48, 0.17), color=GOLD, stroke_width=3)
        fading_rings = bell_rings()[:2].set_stroke(opacity=0.24)
        self.add(title, rule, fading_rings)
        self.play(breathing(body.airways, 1), beat_heart(body.heart, 4),
                  FadeOut(fading_rings), run_time=self.narration_s)


class S02Autonomic(SpokenScene):
    def construct(self):
        body = body_world(wide=True, alarm=True)
        self.add(body, body.airways, body.heart, scope_tag(size=28, color=TEXT))
        self.at("a nerve signal")
        route = nerve_path([(-0.85, 2.32), (-0.61, 2.29), (-0.41, 2.51), (-0.16, 2.64)], WHITE)
        brain_detail = closeup(body.brain, 3.84, 0.78, 1.52)
        ear_detail = Arc(radius=0.43, start_angle=PI / 2, angle=PI, color=WHITE,
                         stroke_width=9).move_to(point(1.83, 0.17))
        route_detail = VMobject(stroke_color=WHITE, stroke_width=6).set_points_as_corners(
            [point(1.89, 0.16), point(2.17, 0.16), point(2.43, 0.50), point(3.13, 0.70)]
        )
        self.play(FadeIn(VGroup(brain_detail, ear_detail)), run_time=0.65)
        self.play(travel(route, WHITE), travel(route_detail, WHITE, radius=0.23), run_time=2.07)
        self.at("raising a hand")
        hand = closeup(hand_icon(), 3.45, 0.58, 2.74)
        self.play(FadeOut(VGroup(brain_detail, ear_detail)), run_time=0.26)
        self.play(FadeIn(hand, shift=DOWN * 0.76), run_time=0.69)
        choice = place_label(T("voluntary choice", 30, TEXT), hand, dirs=(DOWN,), buff=0.29)
        self.play(FadeIn(choice), run_time=0.40)
        self.at("many internal organs")
        automatic = closeup(body.airways, 3.45, 0.35, 2.08)
        heart = closeup(body.heart, 3.82, 0.0, 1.04)
        self.play(FadeOut(hand), FadeOut(choice), run_time=0.48)
        self.play(FadeIn(VGroup(automatic, heart)), run_time=0.45)
        self.play(beat_heart(heart, 5), breathing(automatic, 1, 1.34), run_time=2.03)
        self.at("an automatic nerve network")
        trunk = nerve_path([(0, 2.40), (0, 1.64), (0, 0.95), (0, -0.92)], WHITE)
        to_heart = nerve_path([(0, 0.96), (0.25, 0.54)], WHITE)
        to_airways = nerve_path([(0, 1.22), (-0.31, 1.02), (-0.57, 0.66)], WHITE)
        self.play(Create(trunk), FadeOut(VGroup(automatic, heart)), run_time=1.35)
        self.at("the autonomic nervous system")
        name = stress_label("autonomic\nnervous system", TEXT, y=1.80, size=41)
        self.play(FadeIn(name), run_time=0.63)
        self.at("adjusts your heart")
        heart.move_to(point(3.91, -0.62))
        automatic.move_to(point(3.45, -0.26))
        self.play(Create(to_heart), travel(to_heart, WHITE), FadeIn(heart), run_time=0.63)
        self.play(beat_heart(heart, 2), beat_heart(body.heart, 2), run_time=0.91)
        self.play(Create(to_airways), travel(to_airways, WHITE), FadeIn(automatic), run_time=0.62)
        self.play(breathing(automatic, 1, 1.40), breathing(body.airways, 1), run_time=1.56)
        self.finish()


class S03TwoBranches(SpokenScene):
    def construct(self):
        body = body_world()
        fast, calm = nerves()
        self.add(body, body.airways, body.heart, scope_tag(size=28, color=TEXT))
        self.at("two opposing nerve branches")
        branch_map = closeup(VGroup(fast.copy(), calm.copy()), 3.46, -0.36, 3.67)
        branch_map[0].set_stroke(width=17)
        branch_map[1].set_stroke(width=17)
        self.play(Create(fast), Create(branch_map[0]), run_time=1.28)
        self.play(Create(calm), Create(branch_map[1]), run_time=1.38)
        self.at("orange sympathetic nervous system")
        fast_name = stress_label("sympathetic · action", ORANGE, y=2.21, size=37)
        self.play(FadeIn(fast_name), run_time=0.56)
        self.at("your alarm branch")
        branch_flash = branch_map[0][0].copy().set_stroke(ORANGE, width=62, opacity=0.77)
        self.play(travel(fast[0], ORANGE),
                  ShowPassingFlash(branch_flash, time_width=0.51), run_time=2.06)
        self.at("speeds up your heart")
        fast_heart = closeup(heart_icon(ORANGE), 3.49, -0.60, 1.60)
        self.play(FadeOut(branch_map), body.heart.animate.set_fill(ORANGE).set_stroke(ORANGE), run_time=0.25)
        self.play(FadeIn(fast_heart), run_time=0.27)
        self.play(beat_heart(body.heart, 2), beat_heart(fast_heart, 2), run_time=0.68)
        self.at("widens airways and pupils")
        eye = pupil()
        self.add(eye)
        lungs_detail = closeup(airways_icon(True), 2.64, -0.62, 1.55)
        eye_detail = closeup(pupil(True), 4.54, -0.62, 0.72)
        self.play(FadeOut(fast_heart), run_time=0.31)
        self.play(Transform(body.airways, airways_icon(True)), FadeIn(lungs_detail), run_time=0.64)
        self.play(Transform(eye, pupil(True)), FadeIn(eye_detail), run_time=0.63)
        self.at("activates sweat glands")
        drops = sweat()
        spray = closeup(drops, 3.49, -0.65, 1.61)
        self.play(FadeOut(VGroup(lungs_detail, eye_detail)), run_time=0.32)
        self.play(LaggedStart(*[GrowFromCenter(drop) for drop in drops], lag_ratio=0.35),
                  LaggedStart(*[GrowFromCenter(drop) for drop in spray], lag_ratio=0.35), run_time=1.18)
        self.at("blue parasympathetic nervous system")
        calm_name = stress_label("parasympathetic\ncalming", BLUE, y=-0.70, size=39)
        self.play(FadeOut(VGroup(eye, drops, spray)), run_time=0.41)
        self.play(FadeIn(calm_name), calm.animate.set_stroke(width=11), run_time=0.83)
        self.at("calming branch for recovery")
        self.play(travel(calm, BLUE), run_time=1.70)
        self.finish()


class S04NotAllSpeedUp(SpokenScene):
    def construct(self):
        body = body_world(wide=True, alarm=True)
        fast, calm = nerves()
        upkeep = upkeep_icon()
        self.add(body, body.airways, body.heart, fast, scope_tag(size=28, color=TEXT))
        self.at("here is a surprise")
        self.play(FadeIn(upkeep), run_time=0.63)
        self.at("the alarm does not")
        up_arrow = Arrow(point(4.80, 0.70), point(4.80, 1.60), color=ORANGE, buff=0)
        heart_detail = closeup(body.heart, 3.49, 1.16, 1.53)
        self.play(GrowArrow(up_arrow), FadeIn(heart_detail), run_time=0.61)
        self.play(beat_heart(body.heart, 4), beat_heart(heart_detail, 4), run_time=2.05)
        self.at("to send blood")
        arm_flow = nerve_path([(-0.25, 0.47), (-0.82, 0.81), (-1.30, 0.71), (-1.62, 0.04), (-1.97, -0.66)], ORANGE, 5)
        leg_flow = nerve_path([(0.25, 0.49), (0.63, 0.10), (0.91, -1.10), (0.80, -1.87), (0.68, -2.60)], ORANGE, 5)
        self.play(FadeOut(VGroup(heart_detail, up_arrow)), run_time=0.46)
        self.play(LaggedStart(travel(arm_flow, ORANGE, radius=0.20),
                              travel(leg_flow, ORANGE, radius=0.20), lag_ratio=0.24), run_time=1.92)
        self.at("it turns down")
        upkeep_name = stress_label("routine upkeep", TEXT, y=-1.73, size=37)
        upkeep_detail = closeup(upkeep, 3.48, -0.14, 1.87)
        down_arrow = Arrow(point(4.80, 0.35), point(4.80, -0.60), color=ORANGE, buff=0)
        self.play(GrowArrow(down_arrow), FadeIn(upkeep_detail), run_time=0.50)
        self.play(upkeep.animate.set_fill("#495662").set_stroke("#87919D"),
                  upkeep_detail.animate.set_fill("#495662").set_stroke("#87919D"),
                  FadeIn(upkeep_name), run_time=1.05)
        self.at("the calming branch")
        to_upkeep = nerve_path([(0.25, 2.39), (0.40, 1.75), (0.61, 0.89), (0.55, 0.10), (-0.06, -0.47)], BLUE, 4.5)
        self.play(FadeOut(down_arrow), travel(to_upkeep, BLUE), run_time=0.78)
        self.at("restores that upkeep")
        self.play(upkeep.animate.set_fill("#7BACC2").set_stroke(BLUE),
                  upkeep_detail.animate.set_fill("#7BACC2").set_stroke(BLUE), run_time=1.47)
        self.finish()


class S05SocialAndHormones(SpokenScene):
    def construct(self):
        body = body_world()
        fast, _ = nerves()
        bell = bell_icon()
        self.add(body, bell, scope_tag(size=28, color=TEXT))
        self.at("physical scares")
        thought = crowd_thought()
        self.play(FadeOut(bell), run_time=0.85)
        self.play(Create(thought[0]), FadeIn(thought[1]), run_time=1.18)
        self.at("expecting a crowd")
        name = stress_label("expecting a crowd", TEXT, y=-0.27)
        self.play(LaggedStart(*[FadeIn(person) for person in thought[2]], lag_ratio=0.12), FadeIn(name), run_time=1.04)
        self.at("switch on your body's alarm")
        thought_route = Line(point(1.03, 1.98), body_point(0.44, 2.69), color=WHITE, stroke_width=3)
        self.play(travel(thought_route, WHITE), Indicate(body.brain, color=WHITE, scale_factor=1.14), run_time=1.26)
        self.play(Create(fast), travel(fast[0], ORANGE), run_time=2.03)
        self.at("nerves are only part")
        self.play(FadeOut(thought), FadeOut(name), Create(body.loop), run_time=1.50)
        self.play(FadeIn(body.kidneys), run_time=0.72)
        self.at("the brain also signals glands")
        self.play(travel(fast[0], ORANGE), FadeIn(body.caps), run_time=1.70)
        self.at("release hormones")
        fractions = [0.30, 0.34, 0.38]
        messengers = messenger_dots(YELLOW, fractions)
        hormone = stress_label("hormones in blood", TEXT, y=0.45, size=36)
        blood_detail = closeup(body.loop, 3.48, 0.53, 3.48).set_stroke(width=7)
        detail_dots = VGroup(*[Dot(blood_detail.point_from_proportion(f), radius=0.25, color=YELLOW)
                               for f in fractions])
        hormone.move_to(point(3.48, -1.75))
        self.play(FadeIn(messengers), Create(blood_detail), run_time=0.49)
        self.play(FadeIn(hormone), FadeIn(detail_dots), run_time=0.39)
        self.play(blood_motion(messengers, fractions, 0.52),
                  blood_motion(detail_dots, fractions, 0.52, path=blood_detail), run_time=2.43)
        self.finish()


def adrenal_detail():
    """The kidney inset magnifies the cap so the source of each hormone is visible."""
    board = RoundedRectangle(width=5.00, height=5.50, corner_radius=0.24, stroke_width=2,
                             stroke_color=VESSEL, fill_color=BOARD, fill_opacity=1).move_to(point(3.48, 0.22))
    enlarged_kidney = kidney().scale(2.40).move_to(point(3.38, -0.72)).set_fill("#8495A7")
    rim = adrenal_cap(VESSEL).scale(4.01).move_to(point(3.39, 0.93))
    rim.set_fill("#939EB2")
    core = adrenal_cap(ORANGE).scale(2.34).move_to(point(3.42, 0.83))
    link = Line(body_point(0.73, -0.24), point(0.98, 0.45), color=VESSEL, stroke_width=2.5)
    return board, enlarged_kidney, rim, core, link


class S06AdrenalTwoSpeeds(SpokenScene):
    def construct(self):
        body = body_world(blood=True)
        fast, _ = nerves()
        self.add(body, body.loop, body.kidneys, body.caps, fast, scope_tag(size=28, color=TEXT))
        board, enlarged_kidney, rim, core, link = adrenal_detail()
        self.at("one adrenal gland")
        self.play(Create(link), FadeIn(board), run_time=0.52)
        gland_name = stress_label("adrenal gland", TEXT, y=2.26, size=37)
        self.play(FadeIn(enlarged_kidney), run_time=0.69)
        self.play(FadeIn(rim, shift=DOWN * 0.60), run_time=0.79)
        self.play(FadeIn(gland_name), run_time=0.48)
        self.at("under sudden stress")
        to_adrenal = nerve_path([(-0.24, 2.37), (-0.30, 1.60), (0.02, 0.38), (0.59, -0.22)], ORANGE, 4)
        inset_nerve = VMobject(stroke_color=ORANGE, stroke_width=5).set_points_as_corners(
            [point(1.79, 1.58), point(2.17, 1.58), point(2.52, 1.21), point(3.18, 0.89)]
        )
        self.play(travel(to_adrenal, ORANGE), run_time=1.36)
        inset_flash = inset_nerve.copy().set_stroke(ORANGE, width=49, opacity=0.77)
        self.play(ShowPassingFlash(inset_flash, time_width=0.49),
                  travel(inset_nerve, ORANGE, radius=0.22), run_time=1.29)
        self.at("its orange core")
        self.play(GrowFromCenter(core), run_time=0.68)
        self.at("release adrenaline")
        adrenaline_name = stress_label("adrenaline · seconds", ORANGE, y=-2.01, size=32)
        fractions = [0.70, 0.74, 0.78, 0.82]
        adrenaline = messenger_dots(ORANGE, fractions)
        self.play(FadeIn(adrenaline), run_time=0.39)
        release_path = ArcBetweenPoints(point(3.42, 0.83), point(5.23, -0.86), angle=-0.87)
        self.play(FadeIn(adrenaline_name), blood_motion(adrenaline, fractions, 0.55),
                  travel(release_path, ORANGE, radius=0.25), run_time=2.45)
        self.at("adrenaline boosts your pulse")
        gland_detail = VGroup(enlarged_kidney, rim, core)
        heart_detail = closeup(heart_icon(ORANGE), 3.47, 0.20, 2.00)
        self.play(FadeOut(VGroup(gland_detail, gland_name, link)), FadeIn(body.heart), run_time=0.36)
        body.heart.set_fill(ORANGE).set_stroke(ORANGE)
        self.play(FadeIn(heart_detail), run_time=0.39)
        self.play(beat_heart(body.heart, 2), beat_heart(heart_detail, 2), run_time=0.89)
        self.at("widens airways")
        self.add(body.airways)
        lungs_detail = closeup(airways_icon(True), 3.47, 0.20, 2.05)
        self.play(FadeOut(heart_detail), run_time=0.31)
        self.play(Transform(body.airways, airways_icon(True)), FadeIn(lungs_detail), run_time=0.71)
        self.at("rushes energy to muscles")
        limb = nerve_path([(0.73, -0.26), (0.91, -1.09), (0.80, -1.94), (0.68, -2.60)], ORANGE)
        self.play(FadeOut(lungs_detail), run_time=0.34)
        self.play(travel(limb, ORANGE, radius=0.21),
                  blood_motion(adrenaline, [f + 0.55 for f in fractions], 0.44), run_time=1.74)
        self.at("for ongoing challenges")
        self.play(FadeOut(adrenaline), FadeOut(adrenaline_name),
                  FadeIn(VGroup(gland_detail, gland_name, link)), run_time=0.74)
        self.at("the gold outer part")
        self.play(rim.animate.set_fill(GOLD).set_stroke(GOLD),
                  body.caps[1].animate.set_fill(GOLD).set_stroke(GOLD), run_time=0.73)
        self.at("can release a slower hormone")
        gold = messenger_dots(GOLD, [0.69, 0.73, 0.77])
        gold_release = ArcBetweenPoints(point(4.04, 1.11), point(5.25, -0.89), angle=-0.79)
        self.play(LaggedStart(*[FadeIn(dot) for dot in gold], lag_ratio=0.60),
                  travel(gold_release, GOLD, radius=0.25), run_time=1.60)
        self.at("called cortisol")
        self.play(FadeIn(stress_label("cortisol · slower", GOLD, y=-2.01, size=32)), run_time=0.50)
        self.finish()


def alarm_gauge(label, color, y, value):
    """A schematic bar. The fill has one tracker and stays inside its track."""
    x = 3.47
    frame = RoundedRectangle(width=5.45, height=1.61, corner_radius=0.20, fill_color=BOARD,
                             fill_opacity=1, stroke_color=VESSEL, stroke_width=1.8).move_to(point(x, y))
    heading = fit_text(label, max_w=4.85, size=32, min_size=28, color=color).move_to(point(x, y + 0.29))
    track = RoundedRectangle(width=4.72, height=0.66, corner_radius=0.12, stroke_width=0,
                             fill_color="#101820", fill_opacity=1).move_to(point(x, y - 0.31))
    left = track.get_left() + RIGHT * 0.07
    level = ValueTracker(value)

    def fill():
        width = 4.58 * level.get_value()
        return RoundedRectangle(width=width, height=0.52, corner_radius=min(0.10, width / 2),
                                stroke_width=0, fill_color=color, fill_opacity=1).move_to(left + RIGHT * width / 2)

    gauge = VGroup(frame, heading, track)
    gauge.heading = heading
    gauge.track = track
    gauge.level = level
    gauge.bar = always_redraw(fill)
    return gauge


def clocks(fast, slow):
    upper = alarm_gauge("Fast signals · seconds", ORANGE, 1.55, fast)
    lower = alarm_gauge("Cortisol · tens of minutes", GOLD, -0.40, slow)
    tag = scope_tag(size=28, color=TEXT).move_to(point(1.61, 2.83))
    return upper, lower, tag


def gold_in_blood():
    return messenger_dots(GOLD, [0.04, 0.13, 0.25, 0.38, 0.52, 0.64, 0.76, 0.89])


def sugar_icon():
    crystals = VGroup(*[Square(side_length=0.22, stroke_width=1.5, stroke_color=SUGAR,
                               fill_color=SUGAR, fill_opacity=0.78).rotate(PI / 4).move_to(point(x, y))
                        for x, y in [(-5.50, -0.92), (-5.29, -0.67), (-5.10, -0.91)]])
    label = place_label(T("blood sugar", 30, SUGAR), crystals, dirs=(DOWN,), buff=0.24)
    return VGroup(crystals, label)


class S07CortisolAndGuiding(SpokenScene):
    def construct(self):
        body = body_world(wide=True, alarm=True, blood=True)
        body.caps[1].set_fill(GOLD).set_stroke(GOLD)
        fast, slow, tag = clocks(0.12, 0.10)
        gold = gold_in_blood()
        fractions = [0.04, 0.13, 0.25, 0.38, 0.52, 0.64, 0.76, 0.89]
        self.add(body, body.airways, body.heart)
        self.at("cortisol travels in blood")
        self.play(LaggedStart(*[FadeIn(dot) for dot in gold], lag_ratio=0.17), run_time=1.0)
        self.at("keep blood sugar available")
        sugar = sugar_icon()
        self.play(FadeIn(sugar[0]), blood_motion(gold, fractions, 0.14), run_time=0.93)
        self.play(FadeIn(sugar[1]), run_time=0.62)
        self.at("building and clearing")
        self.play(FadeIn(slow), FadeIn(tag), run_time=0.70)
        self.add(slow.bar)
        self.play(slow.level.animate.set_value(0.43), blood_motion(gold, [f + 0.14 for f in fractions], 0.14), run_time=2.27)
        self.at("two alarm speeds")
        self.play(FadeIn(fast), FadeOut(sugar), run_time=0.66)
        self.add(fast.bar)
        self.play(fast.level.animate.set_value(0.93), slow.level.animate.set_value(0.55), run_time=0.86)
        self.at("fast signals and slower cortisol")
        self.play(beat_heart(body.heart, 6), breathing(body.airways, 2),
                  slow.level.animate.set_value(0.78),
                  blood_motion(gold, [f + 0.28 for f in fractions], 0.72), run_time=5.42)
        self.finish()


PREDICT_QUESTION = "Does cortisol clear immediately?"
PREDICT_OPTIONS = ["Yes", "Separately"]


def prediction_card():
    card = question_card(PREDICT_QUESTION, PREDICT_OPTIONS, left=0.82, y=-1.80,
                         max_w=5.36, color=TEXT, size=36, chip_size=33)
    for option, text, x in zip(card.chips, PREDICT_OPTIONS, (1.78, 4.49)):
        button = boxed_label(text, color=TEXT, size=33, box=(1.80 if text == "Yes" else 3.20, 0.86),
                              pad=0.18, min_size=28, fill_opacity=0.49)
        option.become(button.move_to(point(x, -2.80)))
    return card


def recovery_world(fast_level=0.54, slow_level=0.78):
    body = body_world(wide=True, alarm=True, blood=True)
    body.caps[1].set_fill(GOLD).set_stroke(GOLD)
    _, calming_path = nerves()
    calming_path.set_stroke(width=12)
    fast, slow, tag = clocks(fast_level, slow_level)
    gold = gold_in_blood()
    cover = RoundedRectangle(width=4.72, height=0.66, corner_radius=0.12, stroke_width=0,
                             fill_color="#8495A7", fill_opacity=1).move_to(slow.track)
    return body, calming_path, fast, slow, tag, gold, cover


class S08Predict(SpokenScene):
    def construct(self):
        body, calm, fast, slow, tag, gold, cover = recovery_world(0.93)
        bike = closeup(bike_icon(), 2.95, -2.24, 1.39)
        self.add(body, body.airways, body.heart, fast, fast.bar, slow, slow.bar, tag, gold, bike)
        self.at("the bicycle rolls past")
        self.play(bike.animate(rate_func=linear).shift(RIGHT * 1.22), run_time=1.24)
        self.play(FadeOut(bike, shift=RIGHT * 0.78), run_time=0.53)
        self.at("the scare ends")
        self.play(FadeIn(cover), FadeOut(gold), run_time=0.66)
        self.play(Create(calm), run_time=1.03)
        self.at("blue calming nerves")
        settling_heart = closeup(body.heart, 3.46, -2.20, 1.20)
        self.play(travel(calm, BLUE), FadeIn(settling_heart), run_time=0.54)
        self.play(beat_heart(settling_heart, 3), beat_heart(body.heart, 3), run_time=1.79)
        self.at("racing heart")
        self.play(beat_heart(body.heart, 2), beat_heart(settling_heart, 2),
                  fast.level.animate.set_value(0.54), run_time=1.36)
        self.at("does that calming branch")
        question = prediction_card()
        self.play(FadeOut(settling_heart), run_time=0.61)
        self.play(FadeIn(question.question), run_time=0.61)
        self.at("gold cortisol right away")
        self.play(FadeIn(question.chips[0]), run_time=0.55)
        self.at("clear separately", lead=-0.20)
        self.play(FadeIn(question.chips[1], rate_func=lambda alpha: alpha ** 2), run_time=1.65)
        self.finish()


class S09PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        body, calm, fast, slow, tag, _, cover = recovery_world()
        self.add(body, body.airways, body.heart, calm, fast, fast.bar, slow, slow.bar, tag,
                 cover, prediction_card())
        self.wait(4.5)


class S10Reveal(SpokenScene):
    def construct(self):
        body, calm, fast, slow, tag, gold, cover = recovery_world()
        question = prediction_card()
        self.add(body, body.airways, body.heart, calm, fast, fast.bar, slow, slow.bar, tag,
                 cover, question)
        self.at("separately")
        choice = question.chips[1]
        self.remove(cover)
        self.add(gold)
        self.play(choice[0].animate.set_fill(GOLD, 0.30).set_stroke(GOLD),
                  choice[1].animate.set_color(GOLD), run_time=0.64)
        self.at("calming nerves act directly")
        settling_heart = closeup(body.heart, 3.46, -2.20, 1.20)
        self.play(FadeOut(question), run_time=0.49)
        self.play(travel(calm, BLUE), FadeIn(settling_heart), run_time=1.76)
        self.at("your pulse begins settling")
        self.play(beat_heart(body.heart, 3), beat_heart(settling_heart, 3),
                  fast.level.animate.set_value(0.31), run_time=2.38)
        self.at("your pulse can approach")
        self.play(beat_heart(body.heart, 2), beat_heart(settling_heart, 2, expansion=1.18),
                  fast.level.animate.set_value(0.15), run_time=2.09)
        self.at("cortisol is still circulating")
        fractions = [0.04, 0.13, 0.25, 0.38, 0.52, 0.64, 0.76, 0.89]
        self.play(FadeOut(settling_heart), blood_motion(gold, fractions, 0.30), run_time=2.92)
        self.at("gold cortisol already rides")
        circulation = body.loop.copy().set_stroke(GOLD, width=48, opacity=0.69)
        self.play(blood_motion(gold, [f + 0.30 for f in fractions], 0.30),
                  ShowPassingFlash(circulation, time_width=0.33, rate_func=linear), run_time=3.06)
        self.at("release drops")
        rim_detail = closeup(adrenal_cap(GOLD), 3.46, -2.24, 1.26)
        self.play(FadeIn(rim_detail), run_time=0.42)
        self.play(body.caps[1].animate.set_fill(VESSEL).set_stroke(VESSEL),
                  rim_detail.animate.set_fill(ANATOMY).set_stroke(VESSEL),
                  slow.level.animate.set_value(0.70), run_time=0.91)
        self.at("your body clears it")
        self.play(FadeOut(rim_detail), FadeOut(gold[3]), FadeOut(gold[5]),
                  slow.level.animate.set_value(0.57), run_time=1.37)
        self.finish()


def measurement_icons():
    cuff = VGroup(
        RoundedRectangle(width=0.69, height=0.42, corner_radius=0.09, stroke_color=WHITE,
                         stroke_width=2.8, fill_color=BOARD, fill_opacity=1),
        RoundedRectangle(width=0.30, height=0.18, corner_radius=0.04, stroke_color=WHITE,
                         stroke_width=2, fill_color=ANATOMY, fill_opacity=1),
    ).rotate(-0.78).move_to(body_point(1.52, 0.44)).set_z_index(6)
    swab = VGroup(
        Line(point(-0.39, -0.16), point(0.41, -0.45), color=WHITE, stroke_width=2.4),
        Ellipse(width=0.27, height=0.12, stroke_width=0, fill_color=WHITE, fill_opacity=1)
        .rotate(-0.33).move_to(point(-0.37, -0.16)),
    ).move_to(body_point(0.79, 1.86)).set_z_index(6)
    return cuff, swab


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        body, calm, fast, slow, tag, _, _ = recovery_world(0.15, 0.57)
        body.caps[1].set_fill(VESSEL).set_stroke(VESSEL)
        # These are the six dots remaining after the reveal's circulation and clearance.
        remaining = [0.04, 0.13, 0.25, 0.52, 0.76, 0.89]
        fractions = [f + 0.60 for f in remaining]
        gold = messenger_dots(GOLD, [f % 1 for f in fractions])
        self.add(body, body.airways, body.heart, calm, fast, fast.bar, slow, slow.bar, tag, gold)
        self.at("wind down on two clocks")
        resting_heart = closeup(body.heart, 3.46, -2.23, 1.36)
        self.play(FadeIn(resting_heart), run_time=0.58)
        self.play(beat_heart(body.heart, 1), beat_heart(resting_heart, 1, expansion=1.17),
                  slow.level.animate.set_value(0.49), blood_motion(gold, fractions, 0.16), run_time=1.63)
        self.at("fast signals fire in seconds")
        self.play(Indicate(fast.heading, color=ORANGE, scale_factor=1.025),
                  fast.level.animate.set_value(0.12), beat_heart(resting_heart, 2, expansion=1.22), run_time=1.55)
        self.at("calming nerves and slow cortisol clearance")
        self.play(FadeOut(resting_heart), run_time=0.38)
        self.play(travel(calm, BLUE), beat_heart(body.heart, 3),
                  slow.level.animate.set_value(0.31),
                  blood_motion(gold, [f + 0.16 for f in fractions], 0.27), run_time=3.27)
        self.at("on separate clocks")
        remaining_gold = gold[1::2]
        remaining_fractions = [f + 0.43 for f in fractions[1::2]]
        self.play(LaggedStart(FadeOut(gold[0]), FadeOut(gold[2]), FadeOut(gold[4]), lag_ratio=0.65),
                  blood_motion(remaining_gold, remaining_fractions, 0.24),
                  slow.level.animate(rate_func=linear).set_value(0.15), run_time=3.13)
        self.at("scientists measure both clocks")
        cuff, swab = measurement_icons()
        mark = T("?", size=51, color=WHITE).move_to(body_point(1.45, 2.57))
        cuff_detail = closeup(cuff, 2.36, -2.31, 1.48)
        cuff_detail[0].set_fill(ANATOMY)
        swab_detail = closeup(swab, 4.64, -2.33, 0.63)
        self.play(FadeIn(cuff, shift=RIGHT * 0.14), FadeIn(cuff_detail, shift=RIGHT * 0.40), run_time=0.87)
        self.at("during a speaking test")
        self.play(FadeIn(swab, shift=DR * 0.14), FadeIn(swab_detail, shift=DR * 0.38), run_time=1.06)
        self.at("without adding extra stress")
        self.play(FadeIn(mark), slow.level.animate.set_value(0.12), run_time=1.89)
        self.finish()


class S12End(EndCard):
    LINE = "Calming nerves slow your heart while cortisol clears on a slower clock."
