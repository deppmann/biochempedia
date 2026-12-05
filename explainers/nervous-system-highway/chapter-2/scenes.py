"""Chapter 2 of The Nervous System Highway.

Color map: grey body and skin, gold brain and spinal cord, blue incoming sensory
pathways, orange skeletal-muscle commands, yellow stimuli, green autonomic
commands, teal conduction measurements, and pale blue-grey travel-time and model accents.
"""
from bp_parts import *
from bp_style import EndCard


TIME_ACCENT = "#B8C7D6"


def point(x, y):
    return np.array([x, y, 0.0])


def trace(coords, color, width=5, opacity=1.0):
    line = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    line.set_points_smoothly([point(*xy) for xy in coords])
    return line


def outline(coords, fill=GREY, opacity=0.49, stroke=GREY, width=3):
    shape = trace([*coords, coords[0]], stroke, width)
    return shape.set_fill(fill, opacity)


def arm(side=1):
    """The forearm pivots at the elbow while the upper arm stays at the shoulder."""
    upper = outline([(0.79, 1.73), (1.28, 1.72), (1.62, 1.21), (1.91, 0.68),
                     (1.67, 0.46), (1.4, 0.68), (1.12, 1.15), (0.8, 1.31)])
    elbow = (1.67, 0.68)
    lower = outline([(1.53, 0.76), (1.82, 0.88), (2.04, 0.61), (2.25, 0.36),
                     (2.42, 0.17), (2.23, 0.02), (1.97, 0.24), (1.72, 0.42)])
    motor = VGroup(trace([(0.0, 1.6), (0.8, 1.58), (1.32, 1.23), elbow], ORANGE),
                   trace([elbow, (2.02, 0.38), (2.24, 0.19)], ORANGE))
    group = VGroup(upper, lower, motor)
    if side == -1:
        group.flip(UP, about_point=ORIGIN)
    return group, motor, lower


def leg(side=1):
    thigh = outline([(0.04, -0.42), (0.85, -0.4), (0.97, -0.87), (0.82, -1.54),
                     (0.7, -1.99), (0.24, -2.0), (0.1, -1.48), (0.05, -0.95)])
    shin = outline([(0.27, -1.78), (0.74, -1.75), (0.82, -2.07), (0.73, -2.82),
                    (0.86, -3.04), (0.75, -3.17), (0.25, -3.14), (0.22, -2.78)])
    knee = (0.50, -1.84)
    motor = VGroup(trace([(0.0, 0.68), (0.54, 0.05), (0.54, -1.08), knee], ORANGE),
                   trace([knee, (0.53, -2.43), (0.48, -2.93)], ORANGE))
    group = VGroup(thigh, shin, motor)
    if side == -1:
        group.flip(UP, about_point=ORIGIN)
    return group, motor, shin


def heart_icon():
    heart = outline([(0.0, -0.51), (-0.43, -0.12), (-0.56, 0.17), (-0.43, 0.38),
                     (-0.2, 0.42), (0.0, 0.24), (0.2, 0.42), (0.43, 0.38),
                     (0.56, 0.17), (0.43, -0.12)], GREEN, 0.72, GREEN, 4.5)
    return heart


def gut_line(coords, color=GREEN):
    outer = trace(coords, color, 30, 0.75)
    lumen = trace(coords, BG, 18)
    return VGroup(outer, lumen)


def body_world(at=ORIGIN, scale=1.0, skeletal=1.0, autonomic=0.0, sensory=False):
    """One fixed pose and route map, with a separate color layer for each lane."""
    arm_r, arm_motor, forearm = arm()
    arm_l, arm_other, _ = arm(-1)
    leg_r, leg_motor, shin = leg()
    leg_l, leg_other, _ = leg(-1)
    trunk = outline([(-0.46, 2.27), (-0.54, 1.97), (-1.04, 1.72), (-1.12, 1.33),
                     (-0.85, 0.76), (-0.79, 0.29), (-0.97, -0.42), (-0.74, -0.77),
                     (0.0, -0.86), (0.74, -0.77), (0.97, -0.42), (0.79, 0.29),
                     (0.85, 0.76), (1.12, 1.33), (1.04, 1.72), (0.54, 1.97),
                     (0.46, 2.27)])
    head = Ellipse(width=1.55, height=1.50, stroke_color=GREY, stroke_width=3,
                   fill_color=GREY, fill_opacity=0.49).move_to(point(0, 2.55))
    brain = outline([(-0.57, 2.65), (-0.48, 2.92), (-0.24, 3.02), (0.01, 2.96),
                     (0.24, 3.02), (0.49, 2.91), (0.55, 2.68), (0.38, 2.5),
                     (0.1, 2.52), (-0.2, 2.5), (-0.46, 2.49)], GOLD, 0.54, GOLD)
    spine = trace([(0, 2.56), (0.02, 1.85), (0, 1.02), (0.03, 0.20), (0, -0.47)], GOLD, 9)
    heart = heart_icon().scale(0.58).move_to(point(-0.54, 0.9))
    gut = gut_line([(-0.43, 0.25), (-0.55, 0.06), (-0.38, -0.03),
                    (-0.18, -0.15), (-0.32, -0.27), (-0.57, -0.25)])
    gut[0].set_stroke(width=13)
    gut[1].set_stroke(width=6)
    eye = Circle(0.108, color=GREEN, stroke_width=3, fill_opacity=0.45).move_to(point(0.29, 2.29))
    to_heart = trace([(0, 1.46), (-0.25, 1.29), (-0.46, 1.05)], GREEN)
    to_gut = trace([(0, 0.91), (-0.13, 0.60), (-0.27, 0.44), (-0.43, 0.25)], GREEN)
    to_eye = trace([(0.03, 2.54), (0.19, 2.43), (0.29, 2.29)], GREEN)
    incoming = trace([(2.24, 0.3), (1.82, 0.83), (1.34, 1.39), (0.76, 1.73), (0, 1.76)], BLUE)
    to_brain = trace([(0, 1.76), (-0.11, 2.06), (-0.09, 2.52), (-0.24, 2.72)], BLUE)
    arms = [arm_motor, arm_other]
    legs = [leg_motor, leg_other]
    for part, route in [(arm_r, arm_motor), (arm_l, arm_other), (leg_r, leg_motor), (leg_l, leg_other)]:
        part.remove(route)
    anatomy = VGroup(leg_l, leg_r, arm_l, arm_r, trunk, head)
    motor = VGroup(*arms, *legs).set_stroke(opacity=skeletal)
    organs = VGroup(to_heart, to_gut, to_eye, heart, gut, eye)
    if autonomic == 0:
        organs.set_opacity(0)
    else:
        for path in (to_heart, to_gut, to_eye):
            path.set_stroke(opacity=autonomic)
    world = VGroup(anatomy, VGroup(brain, spine), motor, organs)
    if sensory:
        world.add(incoming, to_brain)
    world.scale(scale, about_point=ORIGIN).shift(at)
    world.arms, world.legs = arms, legs
    world.brain, world.spine = brain, spine
    world.forearm, world.elbow = forearm, arm_motor[1].get_start()
    world.shin, world.knee = shin, leg_motor[1].get_start()
    world.heart, world.gut, world.eye = heart, gut, eye
    world.to_heart, world.to_gut, world.to_eye = to_heart, to_gut, to_eye
    world.incoming, world.to_brain = incoming, to_brain
    return world


def surface_limb(y=-0.15, bent=False):
    """A grey limb close-up and the same teal nerve track used for the model trip."""
    coords = [(-5.75, y + 0.83), (-3.48, y + 1.06), (-1.35, y + 0.85),
              (0.28, y + 0.55), (2.62, y + 0.43), (4.96, y + 0.31),
              (5.33, y - 0.13), (4.83, y - 0.43), (1.4, y - 0.62),
              (-0.35, y - 0.52), (-2.55, y - 0.76), (-4.6, y - 0.89), (-5.6, y - 0.74)]
    if bent:
        coords[5:8] = [(4.58, y + 0.43), (4.84, y + 0.02), (5.64, y - 0.19)]
    limb = outline(coords, GREY, 0.50)
    nerve = Line(point(-4.6, y), point(4.65, y), color=TEAL, stroke_width=5).set_stroke(opacity=0.65)
    return limb, nerve


def distance_bracket(nerve, y):
    a, b = nerve.get_start()[0], nerve.get_end()[0]
    return VGroup(Line(point(a, y), point(b, y), color=TEAL, stroke_width=3),
                  Line(point(a, y - 0.11), point(a, y + 0.11), color=TEAL, stroke_width=3),
                  Line(point(b, y - 0.11), point(b, y + 0.11), color=TEAL, stroke_width=3))


def signal(path, color, radius=0.145):
    return VGroup(Dot(path.get_start(), radius=radius * 1.55, color=color).set_opacity(0.30),
                  Dot(path.get_start(), radius=radius, color=color))


def continuous_route(path):
    """Join the two limb segments for a pulse that crosses the joint."""
    if isinstance(path, VGroup):
        return path[0].copy().append_points(path[1].points)
    return path


def travel(path, color, radius=0.20):
    """A temporary pulse and short illuminated segment moving along a single route."""
    path = continuous_route(path)
    bead = signal(path, color, radius)
    light = path.copy().set_stroke(color, width=16, opacity=0.94)
    return AnimationGroup(MoveAlongPath(bead, path, rate_func=linear, remover=True),
                          ShowPassingFlash(light, time_width=0.46, rate_func=linear))


def illuminated_route(path, color, width=20):
    """Trace the distance covered by the illustrated signal."""
    return Create(continuous_route(path).copy().set_stroke(color, width=width, opacity=0.94),
                  rate_func=linear, remover=True)


def heartbeat(heart, cycles=1):
    """Cardiac contraction around the heart's own center."""
    return Succession(*[heart.animate(rate_func=there_and_back).scale(0.70) for _ in range(cycles)])


def meter_panel(center, color):
    return RoundedRectangle(width=7.8, height=2.42, corner_radius=0.24, color=color,
                            stroke_width=3, fill_color=color, fill_opacity=0.18).move_to(center)


def predict_world():
    limb, nerve = surface_limb(-1.9, bent=True)
    inputs = VGroup(M("1 m", 33, TEAL), M("at 50 m/s", 33, TEAL))
    inputs.arrange(RIGHT, buff=0.21).move_to(point(0, -3.12))
    formula = T("time = distance ÷ speed", 38).move_to(point(-1.70, -0.18))
    conversion = boxed_label("1 s = 1,000 ms", TIME_ACCENT, 34, box=(4.28, 0.83),
                             fill_opacity=0.22).move_to(point(3.93, -0.18))
    pulse = signal(nerve, TEAL, 0.16)
    q = question_card("How long does the signal take?", ["2 ms", "20 ms", "200 ms"],
                      y=1.55, size=36, chip_size=33)
    q.shift(RIGHT * 0.5)
    choices = VGroup(*[boxed_label(choice, TEXT, 34, box=(2.28, 0.90), fill_opacity=0.26)
                       for choice in ("2 ms", "20 ms", "200 ms")])
    choices.arrange(RIGHT, buff=0.36).next_to(q.question, UP, buff=0.31)
    q.remove(q.chips)
    q.chips = choices
    q.add(choices)
    pulse.set_z_index(2)
    return limb, nerve, pulse, inputs, formula, conversion, q


def prediction_panel():
    return RoundedRectangle(width=8.72, height=2.37, corner_radius=0.22,
                            stroke_width=2.5, stroke_color=GREY, stroke_opacity=0.68,
                            fill_color=GREY, fill_opacity=0.29).move_to(point(0, 2.03)).set_z_index(-1)


def start_marker(nerve):
    start = nerve.get_start()
    return Circle(radius=0.47, stroke_width=4, stroke_color=TEAL, fill_color=TEAL,
                  fill_opacity=0.48).move_to(start)


class S00LinkAndHook(SpokenScene):
    def construct(self):
        body = body_world(LEFT * 0.55, skeletal=0.7, sensory=True)
        tag = scope_tag(size=28, color=TEXT)
        stimulus = Dot(body.incoming.get_start(), radius=0.19, color=YELLOW)
        self.add(body, tag)
        self.at("spinal reflexes")
        self.play(FadeIn(stimulus, scale=0.6), run_time=0.35)
        self.play(travel(body.incoming, BLUE), run_time=0.95)
        self.play(travel(body.arms[0], ORANGE), travel(body.to_brain, BLUE),
                  FadeOut(stimulus), run_time=1.45)

        self.at("what shifts your heartbeat")
        heart = heart_icon().scale(2.55).move_to(point(3.45, 0.25))
        hook = T("What shifts your heartbeat?", 36, GREEN, weight=BOLD).move_to(point(3.12, 2.16))
        body_at_side = body.copy().shift(LEFT * 1.9)
        self.play(Transform(body, body_at_side), GrowFromCenter(heart), run_time=1.0)
        self.play(FadeIn(hook), run_time=0.55)

        self.at("your heart changes pace")
        self.play(heartbeat(heart, 2), run_time=2.55)
        self.play(heartbeat(heart, 3), run_time=2.35)

        self.at("how are outgoing nerves sorted")
        to_heart = body.to_heart.copy().set_stroke(GREEN, 6, opacity=1)
        self.play(FadeOut(hook), Create(to_heart), run_time=0.75)
        self.play(travel(to_heart, GREEN), heartbeat(heart), run_time=1.0)
        self.at("how fast do signals")
        self.play(travel(body.arms[0], ORANGE), travel(body.legs[0], ORANGE), run_time=1.65)
        self.finish()


class S01Title(TitleCard):
    LESSON = "The Nervous System Highway"
    TITLE = "Automatic Control and Highway Speed"

    def construct(self):
        body = body_world(LEFT * 3.25, skeletal=0.72, autonomic=0.72)
        title = T(self.TITLE.replace(" and ", "\nand "), 49, font=TITLE_FONT, line_spacing=0.88)
        lesson = T(self.LESSON, 28, TEAL)
        rule = Line(LEFT * 0.80, RIGHT * 0.80, color=TEAL, stroke_width=4)
        title_group = VGroup(lesson, title, rule).arrange(DOWN, aligned_edge=LEFT, buff=0.29)
        title_group.move_to(point(2.75, 0.32))
        self.add(body, title_group, scope_tag(size=28, color=TEXT))
        self.play(travel(body.arms[0], ORANGE), travel(body.legs[0], ORANGE),
                  travel(body.to_heart, GREEN), travel(body.to_eye, GREEN), run_time=1.83)
        self.wait(0.17)


class S02SkeletalMotor(SpokenScene):
    def construct(self):
        body = body_world(skeletal=0, autonomic=1)
        body.remove(body[3])
        arm_path, leg_path = body.arms[0], body.legs[0]
        autonomic_paths = VGroup(body.to_heart, body.to_gut)
        organs = VGroup(body.heart, body.gut)
        arm_path.set_stroke(opacity=1)
        leg_path.set_stroke(opacity=1)
        self.add(body, scope_tag(size=28, color=TEXT))
        self.at("outgoing motor pathways")
        arm_area = outline([(1.13, 1.46), (1.28, 1.52), (1.55, 1.16),
                            (1.68, 0.88), (1.47, 0.90)], ORANGE, 0.74, ORANGE)
        thigh_area = outline([(0.29, -0.72), (0.74, -0.65), (0.76, -1.10),
                              (0.60, -1.72), (0.37, -1.50)], ORANGE, 0.66, ORANGE)
        self.play(Create(arm_path), Create(leg_path), Create(autonomic_paths), FadeIn(organs), run_time=1.45)
        self.at("split into two groups")
        self.play(illuminated_route(arm_path, ORANGE, width=25),
                  illuminated_route(leg_path, ORANGE, width=25),
                  illuminated_route(body.to_heart, GREEN, width=12),
                  illuminated_route(body.to_gut, GREEN, width=12), run_time=2.30)

        self.at("the first group drives")
        bone = outline([(-5.64, -0.49), (-5.27, -0.58), (-3.40, -0.69),
                        (-3.0, -0.59), (-2.87, -0.79), (-3.02, -1.04), (-3.43, -0.94),
                        (-5.28, -0.84), (-5.60, -0.93), (-5.77, -0.75)], GREY, 0.82, TEXT)
        muscle = outline([(-5.42, -0.53), (-4.94, 0.01), (-4.40, 0.23), (-3.81, 0.08),
                          (-3.16, -0.64), (-3.80, -0.37), (-4.48, -0.34),
                          (-4.94, -0.42)], ORANGE, 0.86, ORANGE)
        label = T("Skeletal-muscle\npathways", 39, ORANGE).move_to(point(-4.33, 1.50))
        self.play(GrowFromEdge(bone, LEFT), GrowFromCenter(thigh_area),
                  FadeOut(autonomic_paths), FadeOut(organs), run_time=0.88)
        self.play(GrowFromEdge(muscle, LEFT), run_time=0.90)
        self.play(FadeIn(label), travel(arm_path, ORANGE), run_time=0.98)

        self.at("voluntary moves")
        self.play(FadeOut(bone), FadeOut(muscle), illuminated_route(arm_path, ORANGE),
                  GrowFromCenter(arm_area), run_time=0.80)
        self.play(Rotate(body.forearm, 1.88, about_point=body.elbow, rate_func=there_and_back),
                  Rotate(arm_path[1], 1.88, about_point=body.elbow, rate_func=there_and_back),
                  FadeOut(arm_area), run_time=1.46)
        self.play(travel(leg_path, ORANGE, 0.13), FadeOut(thigh_area), run_time=0.41)
        self.play(Rotate(body.shin, 0.52, about_point=body.knee, rate_func=there_and_back),
                  Rotate(leg_path[1], 0.52, about_point=body.knee, rate_func=there_and_back), run_time=1.25)

        self.at("automatic skeletal actions")
        diaphragm = ArcBetweenPoints(point(2.68, -0.78), point(5.70, -0.78), angle=-0.76,
                                    stroke_width=13, color=ORANGE)
        contracted = ArcBetweenPoints(point(2.68, -1.00), point(5.70, -1.00), angle=-0.19,
                                      stroke_width=13, color=ORANGE)
        lungs = VGroup(Ellipse(1.22, 1.76).rotate(-0.16).move_to(point(3.45, 0.30)),
                       Ellipse(1.22, 1.76).rotate(0.16).move_to(point(4.92, 0.30)))
        lungs.set_fill(GREY, 0.37).set_stroke(GREY, 3)
        lane = trace([(0.04, 1.67), (1.0, 1.70), (2.62, 0.93), (2.47, 0.02),
                      (2.68, -0.78)], ORANGE, 4)
        name = place_label(T("diaphragm", 33, ORANGE), contracted, dirs=(DOWN,), buff=0.27)
        self.play(FadeOut(label), FadeIn(lungs), Create(diaphragm), Create(lane), run_time=0.70)
        self.play(travel(lane, ORANGE), FadeIn(name), run_time=0.76)
        self.play(Transform(diaphragm, contracted, rate_func=there_and_back), run_time=1.40)
        self.finish()


class S03Autonomic(SpokenScene):
    def construct(self):
        body = body_world(skeletal=0.32, autonomic=0.86)
        eye = VGroup(outline([(-1, 0), (-0.46, 0.39), (0, 0.46), (0.46, 0.39),
                              (1, 0), (0.46, -0.39), (0, -0.46), (-0.46, -0.39)], GREY, 0.37),
                     Circle(0.35, color=GREEN, fill_opacity=0.66, stroke_width=3),
                     Circle(0.16, color=BG, fill_opacity=1, stroke_width=0)).move_to(point(4.3, 1.60))
        gut = gut_line([(3.0, 0.22), (3.64, 0.38), (4.73, 0.28), (5.01, -0.22),
                        (4.49, -0.56), (3.53, -0.53), (3.25, -0.95), (3.64, -1.20),
                        (4.74, -1.19)])
        heart = heart_icon().scale(2.40).move_to(point(4.15, 0.1))
        tag = scope_tag(size=28, color=TEXT)
        label = T("autonomic\nnervous system", 38, GREEN).move_to(point(-4.25, 1.10))
        gland = Circle(0.14, color=GREEN, fill_opacity=0.75, stroke_width=3).move_to(point(0.66, 2.06))
        to_gland = trace([(0.02, 2.43), (0.36, 2.22), (0.66, 2.06)], GREEN, 4)
        for obj in (body.to_gut, body.to_eye, body.to_heart, body.gut, body.eye, body.heart):
            body[3].remove(obj)
        self.add(body, tag)
        self.at("the second group")
        self.play(Create(body.to_heart), FadeIn(body.heart), run_time=1.05)
        self.at("autonomic nervous system")
        self.play(FadeIn(label), Create(body.to_gut), FadeIn(body.gut), run_time=1.35)
        self.at("controlling internal organs")
        self.play(Create(to_gland), Create(body.to_eye), FadeIn(body.eye), run_time=0.85)
        self.play(travel(to_gland, GREEN, 0.105), FadeIn(gland),
                  illuminated_route(body.to_gut, GREEN, width=28), run_time=1.42)
        self.play(FadeIn(gut), run_time=1.40)
        self.at("regulates smooth muscle")
        self.play(FadeOut(label), FadeOut(to_gland), FadeOut(gland), run_time=0.63)
        self.play(ShowPassingFlash(gut[0].copy().set_stroke(GREEN, width=39, opacity=0.65),
                                   time_width=0.18), FadeIn(eye), run_time=1.30)
        self.play(eye[2].animate(rate_func=there_and_back).scale(0.56), run_time=0.67)

        self.at("cardiac muscle")
        self.play(FadeOut(eye), FadeOut(gut), GrowFromCenter(heart), run_time=0.66)
        self.play(heartbeat(heart, 2), run_time=1.75)
        self.at("starts each beat itself")
        self.play(heartbeat(heart, 2), run_time=1.80)
        self.at("adjusts the pace")
        name = T("Heart: adjusts beat pace", 31, GREEN).move_to(point(4.04, -1.51))
        self.play(travel(body.to_heart, GREEN), FadeIn(name), heartbeat(heart, 2), run_time=0.89)
        self.play(heartbeat(heart), run_time=0.91)
        self.finish()


class S04PupilAndGuidingIdea(SpokenScene):
    def construct(self):
        body = body_world(skeletal=0.52, autonomic=0.82)
        tag = scope_tag(size=28, color=TEXT)
        coords = [(1.0, 1.32), (2.35, 1.72), (4.68, 1.57), (5.33, 0.68),
                  (4.47, 0.19), (2.65, 0.20), (2.13, -0.64), (3.02, -1.22),
                  (5.50, -1.19)]
        gut = gut_line(coords)
        food = Ellipse(0.30, 0.22, color=TEXT, fill_opacity=1, stroke_width=0)
        food.move_to(gut[0].get_start()).set_z_index(2)
        dim_body = body_world(LEFT * 3.45, scale=0.83, skeletal=0.25, autonomic=0.82)
        connector = trace([(-3.56, 0.17), (-2.1, 0.54), (-0.49, 1.26), (1.0, 1.32)], GREEN, 4)
        self.add(body, tag)
        self.at("follow an autonomic command")
        self.play(Transform(body, dim_body), FadeIn(gut), run_time=1.0)
        self.play(Create(connector), travel(body.to_gut, GREEN), run_time=0.76)
        self.play(travel(connector, GREEN), FadeIn(food), run_time=1.3)

        self.at("smooth muscle in your gut")
        name = T("Smooth muscle moves food", 33, GREEN).move_to(point(3.42, -2.06))
        squeeze = gut[0].copy().set_stroke(GREEN, 40, opacity=0.95)
        self.play(FadeIn(name), MoveAlongPath(food, gut[0], rate_func=linear),
                  ShowPassingFlash(squeeze, time_width=0.19, rate_func=linear), run_time=3.60)

        self.at("commands never arrive")
        self.play(FadeOut(connector), FadeOut(gut), FadeOut(food), FadeOut(name), run_time=0.48)
        overview = body_world(skeletal=0.95, autonomic=0.84)
        self.play(Transform(body, overview), run_time=0.81)
        self.play(illuminated_route(body.legs[0], ORANGE, width=27), travel(body.legs[0], ORANGE),
                  illuminated_route(body.to_gut, GREEN, width=22), run_time=1.54)
        self.at("track each motor command")
        muscle_end = outline([(1.24, 1.50), (1.65, 1.20), (1.77, 0.76), (1.56, 0.73),
                              (1.29, 1.04), (1.13, 1.38)], ORANGE, 0.88, ORANGE)
        gut_end = Circle(radius=0.38, stroke_color=GREEN, stroke_width=4,
                         fill_color=GREEN, fill_opacity=0.38).move_to(body.gut)
        self.play(illuminated_route(body.arms[0], ORANGE, width=25),
                  illuminated_route(body.to_gut, GREEN, width=22), run_time=0.95)
        self.play(GrowFromCenter(muscle_end), GrowFromCenter(gut_end), run_time=0.65)
        self.at("its target tells you")
        skeletal = boxed_label("Skeletal muscle", ORANGE, 33, box=(3.65, 0.79),
                               fill_opacity=0.32).move_to(point(4.22, 0.68))
        automatic = boxed_label("Internal organs", GREEN, 33, box=(3.65, 0.79),
                                fill_opacity=0.32).move_to(point(-4.22, 0.68))
        self.add(skeletal, automatic)
        self.play(illuminated_route(body.arms[0], ORANGE), illuminated_route(body.to_gut, GREEN), run_time=1.65)
        self.at("distance and speed")
        rule = T("Distance and speed\ngive travel time", 34, TEAL).move_to(point(4.14, -1.71))
        self.play(FadeIn(rule), FadeOut(muscle_end), FadeOut(gut_end),
                  illuminated_route(body.legs[0], ORANGE, width=29), run_time=1.78)
        self.finish()


class S05SpeedAndUnits(SpokenScene):
    def construct(self):
        body = body_world(LEFT * 4.0, scale=0.83, skeletal=0.72, autonomic=0.63)
        top = meter_panel(point(2.54, 1.57), TEAL)
        bottom = meter_panel(point(2.54, -1.35), TIME_ACCENT)
        title = T("Nerve conduction speed", 35, TEAL, weight=BOLD).move_to(point(2.13, 2.24))
        units = M("m/s", 31, TEAL).move_to(point(5.73, 2.23))
        track = Line(point(-0.74, 1.25), point(4.82, 1.25), color=TEAL, stroke_width=3)
        marks = VGroup(*[Line(point(x, 1.16), point(x, 1.32), color=TEAL, stroke_width=3)
                         for x in np.linspace(-0.74, 4.82, 6)])
        distance = ValueTracker(0.005)

        def covered_track():
            end = interpolate(track.get_start(), track.get_end(), distance.get_value())
            return Rectangle(width=end[0] - track.get_start()[0], height=0.29,
                             stroke_width=0, fill_color=TEAL, fill_opacity=0.78).move_to(
                                 (track.get_start() + end) / 2)

        coverage = always_redraw(covered_track)
        bead = signal(track, TEAL, 0.14)
        bead.add_updater(lambda m: m.move_to(track.point_from_proportion(distance.get_value())))
        more = Arrow(point(5.5, 0.9), point(5.5, 1.69), buff=0, color=TEAL, stroke_width=6)
        speed_text = T("Larger m/s = faster signal", 32, TEAL).move_to(point(2.58, 0.73))
        time_text = T("Smaller ms = less waiting", 32, TIME_ACCENT).move_to(point(2.57, -2.05))
        time_head = T("Travel time", 34, TIME_ACCENT, weight=BOLD).move_to(point(2.54, -0.54))
        conversion = M("1,000 ms = 1 s", 44, TIME_ACCENT).move_to(point(2.54, -1.40))
        wait_track = RoundedRectangle(width=5.45, height=0.36, corner_radius=0.17,
                                      stroke_width=2.5, stroke_color=TIME_ACCENT).move_to(point(2.36, -1.32))
        x0 = wait_track.get_left()[0] + 0.07
        wait_fraction = ValueTracker(0.92)

        def waiting_fill():
            width = (wait_track.width - 0.14) * wait_fraction.get_value()
            return RoundedRectangle(width=width, height=0.23, corner_radius=0.11, stroke_width=0,
                                    fill_color=TIME_ACCENT, fill_opacity=0.85).move_to(point(x0 + width / 2, -1.32))

        waiting = always_redraw(waiting_fill)
        self.add(body, scope_tag(size=28, color=TEXT))
        self.at("scientists measure that travel rate")
        self.play(FadeIn(top, shift=LEFT * 0.25), Create(track), run_time=1.15)
        self.play(FadeIn(marks), run_time=0.55)
        self.at("nerve conduction speed")
        self.play(FadeIn(title), run_time=0.49)
        self.add(coverage, bead)
        self.at("meters per second")
        self.play(FadeIn(units), distance.animate.set_value(0.38), rate_func=linear, run_time=1.9)

        self.at("a larger number")
        distance.set_value(0.005)
        self.play(GrowArrow(more), FadeIn(speed_text), distance.animate.set_value(0.98),
                  rate_func=linear, run_time=4.07)
        self.play(FadeIn(bottom, shift=LEFT * 0.25), run_time=0.82)
        self.at("thousand milliseconds")
        self.play(FadeIn(conversion), run_time=0.75)
        seconds = VGroup(*[Rectangle(width=0.41, height=0.20, stroke_width=0,
                                     fill_color=TIME_ACCENT, fill_opacity=0.72)
                           for _ in range(10)]).arrange(RIGHT, buff=0.06).move_to(point(2.54, -2.07))
        self.play(LaggedStart(*(FadeIn(block) for block in seconds), lag_ratio=0.20), run_time=2.02)
        self.at("a smaller number")
        self.play(FadeOut(seconds), swap(conversion, time_head, run_time=0.80), run_time=0.80)
        self.play(Create(wait_track), FadeIn(time_text), run_time=0.65)
        self.add(waiting)
        self.play(wait_fraction.animate.set_value(0.25), rate_func=linear, run_time=2.56)
        self.finish()


class S06MeasuringSpeed(SpokenScene):
    def construct(self):
        limb, nerve = surface_limb()
        body = body_world(LEFT * 4.0, scale=0.83, skeletal=0.72, autonomic=0.63)
        pads = VGroup(*[RoundedRectangle(width=0.88, height=0.24, corner_radius=0.10,
                                         stroke_width=3, stroke_color=TEAL, fill_color=TEAL,
                                         fill_opacity=0.56).move_to(point(x, y))
                        for x, y in [(-4.6, 0.85), (4.65, 0.26)]])
        links = VGroup(*[DashedLine(pad.get_bottom(), end, color=TEAL, stroke_width=3)
                         for pad, end in zip(pads, [nerve.get_start(), nerve.get_end()])])
        electrode_label = T("Surface electrodes", 38, TEAL).move_to(point(0, 2.65))
        measure = distance_bracket(nerve, 1.45)
        distance_label = place_label(T("distance", 30, TEAL), measure, dirs=(UP,), buff=0.17)
        timer_shape = Circle(0.51, color=TIME_ACCENT, stroke_width=4).move_to(point(-1.65, -1.95))
        timer_name = T("travel time", 33, TIME_ACCENT).move_to(point(0.15, -1.96))
        timer_ticks = trace([(-1.65, -1.59), (-1.65, -1.83), (-1.53, -1.97)], TIME_ACCENT, 4)
        timer_progress = Arc(radius=0.51, start_angle=PI / 2, angle=-TAU, arc_center=timer_shape.get_center(),
                             color=TIME_ACCENT, stroke_width=9)
        formula = T("speed = distance ÷ time", 43).move_to(point(0, -3.0))
        tag = scope_tag(size=28, color=TEXT)

        self.add(body, tag)
        self.at("how do scientists measure")
        self.play(Indicate(body.arms[0], color=TEAL, scale_factor=1), run_time=1.0)
        self.play(FadeOut(body), FadeIn(limb), run_time=1.08)
        self.play(Create(nerve), run_time=1.50)
        self.at("flat surface electrodes")
        self.play(FadeIn(pads[0]), FadeIn(pads[1]), run_time=0.70)
        self.play(FadeIn(electrode_label), Create(links), run_time=1.0)
        self.play(Create(measure), FadeIn(distance_label), run_time=1.06)

        self.at("brief electrical pulse")
        self.play(Indicate(pads[0], color=TEXT, scale_factor=1.08), FadeIn(timer_shape),
                  FadeIn(timer_ticks), FadeIn(timer_name), run_time=0.63)
        self.play(illuminated_route(nerve, TEAL, width=33), travel(nerve, TEAL, 0.27),
                  Create(timer_progress, rate_func=linear), run_time=3.75)
        self.at("arrival farther along", lead=0.10)
        self.play(Indicate(pads[1], color=TEXT, scale_factor=1.08), run_time=0.88)
        self.at("dividing distance by travel time")
        self.play(FadeIn(formula), run_time=0.60)
        self.play(Indicate(measure, color=TEAL, scale_factor=1.015),
                  Indicate(timer_ticks, color=TEXT, scale_factor=1.06), run_time=1.84)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        limb, nerve = surface_limb()
        model, track, pulse, inputs, formula, conversion, q = predict_world()
        previous = T("speed = distance ÷ time", 43).move_to(point(0, -3.0))
        self.add(limb, nerve, previous, scope_tag(size=28, color=TEXT))
        self.at("now flip that formula")
        self.play(Transform(limb, model), Transform(nerve, track), FadeOut(previous), run_time=1.55)
        self.at("travel time equals distance")
        self.play(FadeIn(formula, shift=DOWN * 0.16), run_time=0.74)
        distance_word = formula[5:13]
        numerator = Line(distance_word.get_corner(DL) + DOWN * 0.20,
                         distance_word.get_corner(DR) + DOWN * 0.20, color=TEAL, stroke_width=4)
        self.play(Create(numerator), run_time=0.71)
        self.play(FadeOut(numerator), run_time=0.30)

        self.at("imagine a signal crossing")
        self.play(limb.animate.set_fill(GREY, 0.83), GrowFromCenter(pulse), run_time=1.23)
        length = distance_bracket(track, -2.68)
        span = Rectangle(width=track.get_length(), height=0.24, stroke_width=0,
                         fill_color=TEAL, fill_opacity=0.65).move_to(length)
        self.at("1 meter leg nerve")
        self.play(Create(length), GrowFromEdge(span, LEFT), FadeIn(inputs[0]), run_time=1.02)
        self.at("leg nerve at 50")
        self.play(FadeIn(inputs[1]), track.animate.set_stroke(TEAL, opacity=0.92), run_time=1.14)
        self.play(FadeOut(length), FadeOut(span), run_time=0.66)

        self.at("holds 1 ,000")
        self.add(conversion)
        self.at("does that trip take")
        self.play(FadeIn(q.question), run_time=0.52)
        self.at("2 milliseconds")
        self.play(FadeIn(q.chips[0]), run_time=0.61)
        self.at("20 milliseconds")
        self.play(FadeIn(q.chips[1]), run_time=0.62)
        self.at("or 200 milliseconds")
        self.play(FadeIn(q.chips[2]), run_time=0.68)
        marker = start_marker(track).set_z_index(1)
        self.play(FadeIn(prediction_panel(), rate_func=linear), GrowFromCenter(marker),
                  run_time=1.55)
        self.finish()


class S08PredictPause(NarratedScene):
    def construct(self):
        limb, track, pulse, inputs, formula, conversion, q = predict_world()
        limb.set_fill(GREY, 0.83)
        track.set_stroke(TEAL, opacity=0.92)
        marker = start_marker(track).set_z_index(1)
        self.add(prediction_panel(), limb, track, marker, pulse, inputs, formula, conversion, q,
                 scope_tag(size=28, color=TEXT))
        self.wait(4.5)


def equation(pieces, y, tight_after=()):
    row = VGroup(*[M(word, 40, color) for word, color in pieces])
    for i in range(1, len(row)):
        row[i].next_to(row[i - 1], RIGHT, buff=0.06 if i - 1 in tight_after else 0.33)
    return row.move_to(point(0, y))


class S09RevealMath(SpokenScene):
    def construct(self):
        limb, track, pulse, inputs, formula, conversion, q = predict_world()
        track.set_stroke(TEAL, opacity=0.92)
        marker = start_marker(track).set_z_index(1)
        answer = boxed_label("20 ms", TEAL, 40, box=(2.28, 0.90), fill_opacity=0.57)
        answer.label.set_color(TEXT)
        answer.move_to(q.chips[1])
        self.add(limb, track, marker, pulse, inputs, formula, conversion, q.question,
                 q.chips[0], answer, q.chips[2], scope_tag(size=28, color=TEXT))
        seconds = 1 / 50
        milliseconds = 1000 * seconds
        row1 = equation([("1 m", TEAL), ("÷", TEXT), ("50 m/s", TEAL),
                         ("=", TEXT), (f"{seconds:.2f} s", TIME_ACCENT)], 2.19)
        row2 = equation([(f"{seconds:.2f}", TIME_ACCENT), ("s", TIME_ACCENT), ("×", TEXT),
                         ("1,000 ms/", TEXT), ("s", TIME_ACCENT), ("=", TEXT),
                         (f"{milliseconds:.0f} ms", TEAL)], 0.72, tight_after=(0, 3))
        rows = [RoundedRectangle(width=10.35, height=1.02, corner_radius=0.22,
                                 stroke_width=2.5, stroke_color=color, stroke_opacity=0.60,
                                 fill_color=color, fill_opacity=0.32).move_to(row)
                for row, color in [(row1, TEAL), (row2, TIME_ACCENT)]]
        elapsed = ValueTracker(0.0)
        readout = counter("{:.0f} ms", elapsed, point(-4.1, -0.54), size=34, color=TIME_ACCENT)
        latency = T("travel time", 28, TIME_ACCENT).move_to(point(-2.0, -0.54))
        span = Rectangle(width=track.get_length(), height=0.24, stroke_width=0,
                         fill_color=TEAL, fill_opacity=0.67).move_to(distance_bracket(track, -2.68))
        denominator = RoundedRectangle(width=row1[2].width + 0.33, height=0.79, corner_radius=0.16,
                                       stroke_width=0, fill_color=TEAL, fill_opacity=0.67).move_to(row1[2])
        multiplier = RoundedRectangle(width=row2[3:5].width + 0.33, height=0.79, corner_radius=0.16,
                                      stroke_width=0, fill_color=TIME_ACCENT, fill_opacity=0.36).move_to(row2[3:5])
        row1[2].set_color(TEXT)
        row2[4].set_color(TEXT)

        self.at("20 milliseconds")
        self.play(Indicate(answer.box, color=TEAL, scale_factor=1), run_time=0.55)
        self.play(FadeOut(q.question), FadeOut(q.chips[0]), FadeOut(q.chips[2]),
                  FadeOut(formula), FadeOut(conversion), run_time=0.60)
        self.play(FadeOut(answer), run_time=0.50)
        self.at("1 meter divided")
        self.play(FadeIn(rows[0]), FadeIn(row1[0]), GrowFromEdge(span, LEFT), run_time=0.56)
        self.at("divided by 50")
        self.play(FadeIn(row1[1]), run_time=0.30)
        self.at("50 meters per second")
        self.play(FadeIn(denominator), FadeIn(row1[2]), run_time=0.66)
        self.at("equals 0")
        self.play(FadeIn(row1[3]), run_time=0.33)
        self.at("0 .02 seconds")
        self.play(FadeIn(row1[4]), FadeOut(span), run_time=0.74)

        self.at("multiply 0")
        self.play(FadeIn(rows[1]), FadeIn(row2[0]), FadeIn(row2[1]), run_time=0.62)
        self.at("seconds by 1")
        self.play(FadeIn(row2[2]), run_time=0.34)
        self.at("1 ,000 milliseconds")
        self.play(FadeIn(multiplier), FadeIn(row2[3]), FadeIn(row2[4]), run_time=0.71)
        self.at("per second to get")
        self.add(readout, latency)
        self.play(Indicate(row2[1], color=TEXT, scale_factor=1.08),
                  Indicate(row2[4], color=TEXT, scale_factor=1.08), FadeOut(marker),
                  MoveAlongPath(pulse, track, rate_func=linear),
                  illuminated_route(track, TEAL, width=28),
                  elapsed.animate(rate_func=linear).set_value(milliseconds), run_time=1.50)
        self.at("get 20 milliseconds")
        self.play(FadeIn(row2[5]), FadeIn(row2[6]), run_time=0.37)
        self.at("fast yet still measurable")
        measured = RoundedRectangle(width=4.20, height=0.65, corner_radius=0.14,
                                    stroke_color=TIME_ACCENT, stroke_width=2.5,
                                    fill_color=TIME_ACCENT, fill_opacity=0.26).move_to(point(-2.97, -0.54))
        self.add(measured.set_z_index(-1))
        self.play(Indicate(pulse, color=TEAL, scale_factor=1.36), run_time=0.75)
        self.finish()


def study_axis():
    axis = Plot(box=(-1.34, 5.73, 0.29, 1.80), xr=(0, 60), yr=(0, 1),
                xticks=[0, 10, 20, 30, 40, 50, 60], xlabel="Conduction speed (m/s)",
                size=28, label_size=31, color=TEXT)
    model = Line(axis.pt(50, 0), axis.pt(50, 0.56), color=TIME_ACCENT, stroke_width=5)
    focus = Rectangle(width=axis.pt(55, 0)[0] - axis.pt(48, 0)[0], height=1.15,
                      fill_color=TEAL, fill_opacity=0.73, stroke_width=3, stroke_color=TEAL)
    focus.move_to(point((axis.pt(48, 0)[0] + axis.pt(55, 0)[0]) / 2, 0.895))
    band = T("250 adults: ~48–55 m/s", 34, TEAL, weight=BOLD).move_to(point(2.48, 2.15))
    return axis, model, focus, band


class S10HumanStudyLimits(SpokenScene):
    def construct(self):
        body = body_world(LEFT * 4.0, scale=0.83, skeletal=0)
        axis, model, focus, band_label = study_axis()
        model_label = T("Model", 30, TIME_ACCENT).next_to(model.get_end(), UP, buff=0.19)
        cohort = T("250 healthy adults in Malaysia", 34, TEAL).move_to(point(2.46, 2.17))
        limb_label = T("Four limb nerves", 30).move_to(point(1.88, 1.27))
        fiber_coord = [(0.04, -1.56), (1.44, -1.46), (3.78, -1.57), (5.15, -1.46)]
        fiber = trace(fiber_coord, TEAL, 38, 0.65)
        fiber_core = trace(fiber_coord, BG, 17)
        fiber_label = T("Large, fast limb fibers", 31, TEAL).move_to(point(2.33, -2.27))
        limit = boxed_label("Children, pain and organ fibers:\nlimited evidence", TEAL, 30, fill_opacity=0.20).move_to(point(2.52, -2.17))
        nerves = [p.copy().set_stroke(TEAL, width=6, opacity=0.88) for p in [*body.arms, *body.legs]]
        tag = scope_tag(size=28, color=TEXT)
        prior = T("Model: 50 m/s", 38, TEAL).move_to(point(2.48, 2.17))
        self.add(body, prior, tag)
        self.at("real human measurements")
        self.play(Create(axis.axes[0]), run_time=0.90)
        self.play(FadeIn(axis.ticks), FadeIn(axis.tick_labels), FadeIn(axis.xlabel), run_time=0.85)
        self.play(Create(model), FadeIn(model_label), run_time=0.73)
        self.at("surface tests in 250")
        self.play(swap(prior, cohort, run_time=0.75))
        self.play(LaggedStart(*(Create(path) for path in nerves), lag_ratio=0.38), run_time=2.42)
        self.at("checked four limb nerves")
        self.play(FadeIn(limb_label), run_time=0.54)
        self.play(*(travel(path, TEAL, 0.12) for path in nerves), run_time=1.24)

        self.at("mean speeds fell near")
        self.play(FadeOut(limb_label), FadeOut(model_label), FadeOut(cohort), run_time=0.40)
        self.play(GrowFromEdge(focus, DOWN), run_time=1.55)
        self.bring_to_front(model)
        self.play(FadeIn(band_label), run_time=0.60)

        self.at("nerve fibers carry signals")
        self.play(Create(fiber), Create(fiber_core), run_time=0.95)
        self.play(illuminated_route(fiber_core, TEAL, width=18), travel(fiber_core, TEAL, 0.23), run_time=1.40)
        self.at("these tests mostly measure")
        self.play(FadeIn(fiber_label), illuminated_route(fiber_core, TEAL, width=24), run_time=2.05)
        self.play(Indicate(fiber, color=TEAL, scale_factor=1.02), run_time=1.15)
        self.at("tell us little about kids")
        self.play(FadeOut(fiber), FadeOut(fiber_core), run_time=0.52)
        self.play(swap(fiber_label, limit, run_time=0.90))
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        body = body_world(LEFT * 4.0, scale=0.83, skeletal=0)
        centered = body_world(skeletal=0.82, autonomic=0.8)
        study_arms = [p.copy().set_stroke(TEAL, width=6, opacity=0.88) for p in body.arms]
        study_legs = [p.copy().set_stroke(TEAL, width=6, opacity=0.88) for p in body.legs]
        axis, model, focus, band = study_axis()
        study = VGroup(axis.axes[0], axis.ticks, axis.tick_labels, axis.xlabel, focus, model, band)
        skeletal = T("Skeletal muscle", 34, ORANGE).move_to(point(4.08, 1.09))
        automatic = T("Organs and glands", 34, GREEN).move_to(point(-4.25, 1.09))
        target = boxed_label("Compare arm and leg\nspeeds", TEAL, 34, fill_opacity=0.22)
        target.move_to(point(4.06, -1.42))
        relay = boxed_label("Plan a fair\nhand-squeeze relay", ORANGE, 33, fill_opacity=0.22)
        relay.move_to(target)
        self.add(body, *study_arms, *study_legs, study, scope_tag(size=28, color=TEXT))
        self.at("the muscle or gland")
        self.play(FadeOut(study), *(FadeOut(p) for p in [*study_arms, *study_legs]), run_time=0.39)
        self.play(Transform(body, centered), run_time=0.80)
        self.play(travel(body.arms[0], ORANGE), FadeIn(skeletal), run_time=1.0)
        self.play(travel(body.to_heart, GREEN), travel(body.to_gut, GREEN), FadeIn(automatic),
                  heartbeat(body.heart), run_time=1.41)

        self.at("even fast signals take time")
        teal_arm = body.arms[0].copy()
        teal_leg = body.legs[0].copy()
        self.play(illuminated_route(teal_arm, TEAL, 24), illuminated_route(teal_leg, TEAL, 24),
                  FadeOut(skeletal), FadeOut(automatic), run_time=2.26)
        self.at("ahead read the full limb speed table")
        self.play(FadeIn(target), run_time=0.63)
        self.at("compare arm and leg lanes")
        self.play(illuminated_route(teal_arm, TEAL, 24), illuminated_route(teal_leg, TEAL, 24), run_time=2.23)
        self.at("plan a fair hand squeeze relay")
        self.play(swap(target, relay, run_time=0.65))
        self.play(travel(body.arms[0], ORANGE, 0.13), run_time=0.40)
        self.play(Rotate(body.forearm, 0.96, about_point=centered.elbow, rate_func=there_and_back),
                  Rotate(body.arms[0][1], 0.96, about_point=centered.elbow, rate_func=there_and_back),
                  run_time=1.06)
        self.finish()


class S12End(EndCard):
    LINE = "Follow each motor command to its target and time its trip."
