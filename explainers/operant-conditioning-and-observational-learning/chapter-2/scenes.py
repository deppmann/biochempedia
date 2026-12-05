"""A schematic demonstration room for Learning Without Direct Rewards."""
from bp_parts import *
from bp_style import EndCard

# TEAL: actions; GOLD: rewards and safety; CORAL: unpleasant events.
# BLUE: response records; PURPLE: models and memories; charcoal/GREY: apparatus.
PURPLE = "#A888E0"
CORAL = "#FC6255"
CHARCOAL = "#343A45"
SCREEN = "#262E3C"
EDGE = "#687689"
FLOOR = -2.22
QUESTION = "Stronger reaction to this square?"
QUESTION_STYLE = dict(y=-0.65, color=TEXT, size=38)


def p(x, y):
    return np.array([x, y, 0.0])


def slab(points, fill, edge=None, width=2):
    return Polygon(*(p(x, y) for x, y in points), color=edge or fill,
                   fill_color=fill, fill_opacity=1, stroke_width=width)


def block(w, h, x, y, fill, edge=None, radius=0.12, width=2):
    return RoundedRectangle(width=w, height=h, corner_radius=radius,
                            stroke_color=edge or fill, stroke_width=width,
                            fill_color=fill, fill_opacity=1).move_to(p(x, y))


def roundel(x, y, radius, color):
    return Dot(p(x, y), radius=radius, color=color)


def stroke(points, color, width):
    path = VMobject()
    path.set_points_as_corners([p(x, y) for x, y in points])
    path.set_stroke(color, width)
    path.set_cap_style(CapStyleType.ROUND)
    path.joint_type = LineJointType.ROUND
    return path


def screen():
    return block(12.65, 5.88, 0, 0.32, SCREEN, EDGE, radius=0.20, width=3)


def bench():
    return VGroup(
        slab([(-6.15, -2.42), (6.15, -2.42), (6.15, -3.02), (-6.15, -3.02)], "#303641"),
        slab([(-6.15, -2.42), (-5.50, -1.82), (5.50, -1.82), (6.15, -2.42)], "#484F5B", EDGE),
    )


def tray():
    return slab([(3.95, -2.30), (5.88, -2.30), (5.48, -1.92), (4.19, -1.92)],
                BG, GOLD, 3.5)


def room():
    return VGroup(screen(), bench(), tray())


def reward():
    return VGroup(
        slab([(4.47, -2.17), (4.74, -2.01), (4.97, -2.12), (4.76, -2.22)], GOLD),
        slab([(4.99, -2.16), (5.18, -2.03), (5.41, -2.15), (5.14, -2.24)], GOLD),
    )


def palm(x, y, color, scale=1, direction=1, outline=False):
    """An open hand seen palm-on, used for both the gesture and its memory."""
    shape = slab([
        (-0.17, -0.34), (-0.22, -0.13), (-0.39, 0.04), (-0.41, 0.14),
        (-0.34, 0.18), (-0.23, 0.08), (-0.27, 0.46), (-0.20, 0.50),
        (-0.13, 0.47), (-0.08, 0.23), (-0.08, 0.62), (0.02, 0.64),
        (0.08, 0.58), (0.08, 0.25), (0.15, 0.54), (0.23, 0.53),
        (0.27, 0.47), (0.24, 0.18), (0.32, 0.36), (0.40, 0.34),
        (0.42, 0.26), (0.34, -0.03), (0.24, -0.21), (0.18, -0.34),
    ], color, width=2.5)
    if outline:
        shape.set_fill(color, opacity=0.12).set_stroke(color, width=3.8)
    if direction < 0:
        shape.flip(UP, about_point=ORIGIN)
    return shape.scale(scale, about_point=ORIGIN).shift(p(x, y))


def figure(x, y, scale, color, facing):
    """A side-on silhouette with a separately posed arm and a movable gaze."""
    def q(a, b):
        return p(x + facing * scale * a, y + scale * b)

    legs = VGroup(
        stroke([q(-0.20, 1.36)[:2], q(-0.35, 0.67)[:2], q(-0.45, 0.09)[:2],
                q(-0.19, 0.09)[:2]], color, 13 * scale),
        stroke([q(0.22, 1.36)[:2], q(0.23, 0.67)[:2], q(0.38, 0.09)[:2],
                q(0.68, 0.09)[:2]], color, 13 * scale),
    )
    torso = block(1.15 * scale, 1.77 * scale, *q(0, 1.99)[:2], color, radius=0.34 * scale)
    shoulder = stroke([q(-0.38, 2.61)[:2], q(-0.64, 1.86)[:2], q(-0.55, 1.39)[:2]], color, 12 * scale)
    neck = block(0.42 * scale, 0.56 * scale, *q(0.02, 2.83)[:2], color, radius=0.09 * scale)
    head = Ellipse(width=1.10 * scale, height=1.26 * scale, stroke_width=0,
                   fill_color=color, fill_opacity=1).move_to(q(0.06, 3.51))
    nose = slab([q(0.48, 3.62)[:2], q(0.69, 3.41)[:2], q(0.43, 3.35)[:2]], color)
    eye = Dot(q(0.35, 3.58), radius=0.059 * scale, color=BG)
    body = VGroup(legs, shoulder, torso, neck, head, nose, eye)
    body.eye = eye
    body.face = q(0.35, 3.58)
    return body


def gesture(x, y, scale, color, facing, lift):
    shoulder = p(x + facing * 0.36 * scale, y + 2.55 * scale)
    elbow = p(x + facing * 0.83 * scale, y + (1.86 + 0.42 * lift) * scale)
    wrist = p(x + facing * (0.69 + 0.75 * lift) * scale, y + (1.40 + 2.06 * lift) * scale)
    arm = stroke([shoulder[:2], elbow[:2], wrist[:2]], color, 21 * scale)
    angle = facing * -0.55 * (1 - lift)
    hand = palm(*wrist[:2], color, 0.89 * scale, facing).rotate(angle, about_point=wrist)
    return VGroup(arm, hand)


def model(lift):
    x, y, scale = -3.75, FLOOR, 1.31
    return figure(x, y, scale, PURPLE, 1), gesture(x, y, scale, PURPLE, 1, lift)


def child(lift):
    x, y, scale = 2.9, FLOOR, 1.01
    return figure(x, y, scale, TEAL, -1), gesture(x, y, scale, TEAL, -1, lift)


def memory_palm():
    return palm(0, 0.85, PURPLE, 1.92, outline=True)


def title_label(text, color=TEXT):
    return T(text, 36, color, weight=BOLD).move_to(p(0, 2.66))


def notice(actor, toward):
    return actor.eye.animate.move_to(actor.face + toward)


class S00Hook(SpokenScene):
    def construct(self):
        adult, arm = model(0.35)
        kid, hand = child(0.04)
        self.add(room(), adult, arm, kid, hand)
        self.at("Consequences shape actions")
        self.play(Transform(arm, model(0.72)[1]), run_time=2.2)
        self.at("What can watching teach")
        hook = question_card("What can watching teach?", y=-2.72, color=TEXT, size=32).question
        self.play(FadeIn(hook), notice(kid, p(-0.08, 0.10)), run_time=0.75)
        self.at("adult makes a gesture", lead=0.38)
        self.play(FadeOut(hook), Transform(arm, model(1)[1]), run_time=1.35)
        self.at("child copies it")
        self.play(Transform(hand, child(0.76)[1]), run_time=2.52)
        self.at("How did the child")
        question = question_card("How did the child pick up the action?", y=-2.72, color=TEXT, size=34)
        self.play(Transform(hand, child(0.91)[1]), FadeIn(question), run_time=1.35)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Learning Without Direct Rewards"
    LESSON = "Operant Conditioning and Observational Learning"

    def construct(self):
        adult, arm = model(1)
        kid, hand = child(0.91)
        kid.eye.move_to(kid.face + p(-0.08, 0.10))
        title = T(self.TITLE.replace("Without ", "Without\n"), 43, font=TITLE_FONT).move_to(p(-0.28, -0.94))
        self.add(room(), adult, arm, kid, hand)
        self.play(Transform(hand, child(1)[1]), FadeIn(title), run_time=0.85)
        self.wait(max(0.05, self.narration_s - self.elapsed()))


def doorway():
    return VGroup(
        block(2.86, 4.58, -3.6, 0.04, CHARCOAL, GREY, width=3.5),
        block(2.32, 3.98, -3.6, -0.12, BG, EDGE, width=2.5),
        stroke([(-4.92, -2.23), (-2.27, -2.23)], GREY, 4),
    )


def rain(cx, top):
    return VGroup(*(stroke([(cx + dx, top + dy), (cx + dx - 0.15, top + dy - 0.49)], CORAL, 6.2)
                    for dx, dy in [(-0.89, 0.05), (-0.39, -0.63), (0.07, 0.25),
                                   (0.52, -0.28), (0.96, -0.68), (1.35, 0.32)]))


def shock(x, y, size=1):
    return slab([(-0.07, 0.60), (0.38, 0.60), (0.12, 0.10), (0.42, 0.10),
                 (-0.29, -0.61), (-0.12, -0.04), (-0.42, -0.04)], CORAL
                ).scale(size, about_point=ORIGIN).shift(p(x, y))


def umbrella(x, y):
    dome = Sector(radius=1.49, start_angle=0, angle=PI, stroke_color=TEAL,
                  stroke_width=3, fill_color=TEAL, fill_opacity=1).shift(p(x, y))
    shaft = stroke([(x, y), (x, y - 1.16), (x - 0.29, y - 1.16)], TEAL, 6)
    return VGroup(shaft, dome)


def safety_crossing():
    floor = VGroup(block(3.05, 0.82, -1.88, -0.45, CHARCOAL, EDGE),
                   block(3.05, 0.82, 1.88, -0.45, CHARCOAL, EDGE))
    person = figure(-1.88, -0.14, 0.50, TEAL, 1)
    return floor, person


class S02EscapeAvoidance(SpokenScene):
    def construct(self):
        display, table, empty = room()
        door = doorway()
        walker = figure(-0.42, FLOOR, 0.96, TEAL, -1)
        self.add(display, table, empty)
        self.at("Your own actions")
        self.play(ReplacementTransform(table, door), FadeOut(empty), FadeIn(walker), run_time=1.40)
        drops = rain(-0.47, 2.25)
        self.play(FadeIn(drops), run_time=0.32)
        self.play(drops.animate.shift(DOWN * 0.91), run_time=1.68, rate_func=linear)
        self.at("Stepping inside")
        self.play(walker.animate.shift(LEFT * 3.17), drops.animate.shift(DOWN * 0.72), run_time=1.48)
        escape = T("Escape", 36, TEAL).move_to(p(-3.60, -2.96))
        self.at("is escape", lead=0)
        self.play(FadeIn(escape), run_time=0.35)
        self.play(FadeOut(drops), run_time=0.40)
        guest = figure(2.48, FLOOR, 0.96, TEAL, -1)
        bolt = shock(4.63, 1.85)
        self.at("Opening an umbrella")
        self.play(FadeIn(guest), FadeIn(bolt), run_time=0.42)
        canopy = umbrella(2.48, 0.99)
        self.play(GrowFromPoint(canopy, p(2.48, 0.27)), run_time=0.88)
        self.play(FadeOut(bolt), run_time=0.28)
        runoff = VGroup(*[stroke([(x, 2.55 - i * 0.21), (x - 0.08, 2.34 - i * 0.21)], CORAL, 4)
                          for i, x in enumerate([1.43, 3.39, 2.42, 2.93])])
        self.play(FadeIn(runoff), run_time=0.30)
        self.at("is avoidance", lead=0)
        avoidance = T("Avoidance", 36, TEAL).move_to(p(2.48, -2.96))
        self.play(FadeIn(avoidance), run_time=0.28)
        self.play(runoff.animate.shift(DOWN * 0.48), run_time=0.66)
        self.at("Ending or preventing")
        outer_drops = runoff.copy()
        for drop, x in zip(outer_drops, [0.92, 4.04, 0.82, 4.14]):
            drop.set_x(x)
        passing_rain = rain(-0.22, 2.06)
        self.play(FadeOut(runoff), FadeOut(canopy, scale=0.05, shift=DOWN * 0.99), run_time=0.73)
        self.play(GrowFromPoint(canopy, p(2.48, 0.27)), FadeIn(passing_rain), run_time=0.76)
        self.play(FadeIn(outer_drops), passing_rain.animate.shift(DOWN * 2.4), run_time=0.89)
        self.play(outer_drops.animate.shift(DOWN * 2.10), run_time=0.83, rate_func=linear)
        self.play(FadeOut(outer_drops), FadeOut(passing_rain), run_time=0.40)
        examples = VGroup(door, walker, guest, canopy)
        negative = title_label("Negative reinforcement", TEAL).set_y(2.78)
        self.at("negative reinforcement")
        self.play(examples.animate.fade(0.32), FadeIn(negative), run_time=0.44)
        sides, crossing = safety_crossing()
        cue = boxed_label("Safe", GOLD, size=36).move_to(p(1.87, 2.60))
        self.at("A sign of safety")
        self.play(FadeOut(examples), FadeOut(escape), FadeOut(avoidance), FadeOut(negative), run_time=0.30)
        self.play(FadeIn(bench()), FadeIn(sides), FadeIn(crossing), run_time=0.32)
        self.play(crossing.animate.shift(RIGHT * 3.76), run_time=0.97)
        self.play(FadeIn(cue), run_time=0.34)
        self.at("keep avoidance going", lead=0.54)
        reset = safety_crossing()[1]
        self.play(FadeOut(cue), FadeOut(crossing), FadeIn(reset), run_time=0.30)
        crossing = reset
        self.play(crossing.animate.shift(RIGHT * 3.76), run_time=0.89)
        self.play(FadeIn(cue), run_time=0.31)
        self.finish()


def raccoon():
    """The training prop and replay show the two actions at the same slot."""
    tail = VGroup(
        Ellipse(width=2.08, height=0.79, color=GREY, fill_color=GREY, fill_opacity=1),
        *[stroke([(x, -0.28), (x + 0.19, 0.28)], CHARCOAL, 12) for x in (-0.63, -0.26, 0.11)],
    ).rotate(0.55).move_to(p(-4.94, -1.17))
    body = Ellipse(width=2.55, height=3.51, color=GREY, fill_color=GREY,
                   fill_opacity=1, stroke_width=2).move_to(p(-3.46, -0.56))
    belly = Ellipse(width=1.59, height=2.04, stroke_width=0, fill_color="#BDC4CF",
                    fill_opacity=1).move_to(p(-3.06, -0.93))
    ears = VGroup(*(VGroup(roundel(x, 2.07, 0.38, GREY), roundel(x, 2.10, 0.21, CHARCOAL))
                    for x in (-4.35, -2.65)))
    face = Ellipse(width=2.61, height=1.76, color=GREY, fill_color=GREY,
                   fill_opacity=1).move_to(p(-3.44, 1.25))
    mask = slab([(-4.67, 1.56), (-3.93, 1.51), (-3.53, 1.23), (-3.05, 1.58), (-2.28, 1.68),
                 (-2.31, 1.27), (-3.10, 0.91), (-3.61, 1.03), (-4.16, 0.95), (-4.56, 1.20)], CHARCOAL)
    muzzle = Ellipse(width=0.92, height=0.54, stroke_width=0, fill_color=TEXT,
                     fill_opacity=1).move_to(p(-3.25, 0.86))
    eyes = VGroup(roundel(-3.98, 1.39, 0.075, TEXT), roundel(-2.94, 1.41, 0.075, TEXT))
    return VGroup(tail, body, belly, ears, face, mask, muzzle, eyes, roundel(-3.03, 1.00, 0.13, BG))


def coin_box():
    case = block(1.87, 2.22, 2.40, -1.03, "#4D5765", GREY)
    lid = slab([(1.47, 0.08), (1.81, 0.64), (3.09, 0.64), (3.33, 0.08)], "#788495", GREY)
    slot = block(0.94, 0.12, 2.42, 0.37, BG, radius=0.045)
    return VGroup(case, lid, slot)


def coin(x, y):
    return VGroup(roundel(x, y, 0.25, TEXT), Circle(radius=0.17, color=EDGE, stroke_width=2).move_to(p(x, y)))


def raccoon_paw(x, y, other=False):
    shoulder = (-2.87, -0.50) if other else (-3.64, 0.18)
    elbow = (-2.10, -0.70) if other else (-2.01, 0.20)
    arm = stroke([shoulder, elbow, (x, y)], GREY, 20 if other else 25)
    hand = Ellipse(width=0.56, height=0.37, stroke_width=0, fill_color=TEAL,
                   fill_opacity=1).move_to(p(x, y))
    return VGroup(arm, hand)


def coin_setup():
    return room(), raccoon(), coin_box()


def rub_coins(left, right, a, b):
    return AnimationGroup(
        Transform(left, raccoon_paw(-0.24, 0.41)),
        Transform(right, raccoon_paw(0.46, 0.31, other=True)),
        a.animate.move_to(p(0.03, 0.34)), b.animate.move_to(p(0.22, 0.48)),
    )


class S03Limits(SpokenScene):
    def construct(self):
        apparatus, animal, box = coin_setup()
        left = raccoon_paw(-1.48, -0.60)
        right = raccoon_paw(-0.95, -0.71, other=True)
        a, b = coin(-1.26, -0.46), coin(-0.68, -0.62)
        food = reward()
        self.add(apparatus)
        self.at("Food rewards have limits")
        self.play(FadeIn(box), FadeIn(animal, shift=RIGHT * 0.32), run_time=1.52)
        self.play(FadeIn(left), FadeIn(a), run_time=0.64)
        self.at("Trainers rewarded a raccoon")
        self.play(Transform(left, raccoon_paw(2.37, 1.05)), a.animate.move_to(p(2.42, 0.97)), run_time=2.12)
        self.at("in a box")
        self.play(a.animate.move_to(p(2.42, 0.37)).scale(0.25), run_time=0.47)
        self.remove(a)
        self.play(FadeIn(food, shift=DOWN * 0.26), run_time=0.77)
        self.at("It began rubbing")
        a = coin(-1.26, -0.46)
        self.play(Transform(left, raccoon_paw(-1.48, -0.60)), FadeOut(food), run_time=0.75)
        self.play(FadeIn(right), FadeIn(a), FadeIn(b), run_time=0.31)
        self.play(rub_coins(left, right, a, b), run_time=1.25)
        rubbing = boxed_label("Coin rubbing", TEAL, size=35, fill_opacity=0.34).move_to(p(0, 2.62))
        self.at("The trainers read this")
        self.play(FadeIn(rubbing), run_time=0.61)
        self.play(Transform(left, raccoon_paw(-0.65, 1.03)), a.animate.move_to(p(-0.37, 0.91)),
                  Transform(right, raccoon_paw(-0.01, 0.78, other=True)), b.animate.move_to(p(-0.20, 0.72)),
                  run_time=1.66)
        self.at("disrupting the trained action")
        intended = DashedLine(p(0.50, 0.79), p(2.36, 0.40), color=TEXT, stroke_width=5, dash_length=0.16)
        self.play(Create(intended), run_time=0.82)
        self.play(rub_coins(left, right, a, b), run_time=1.20)
        self.at("instinctive drift")
        self.play(FadeOut(intended), swap(rubbing, title_label("Instinctive drift", TEAL), run_time=0.68))
        self.finish()


class S03aCoinPath(NarratedScene):
    def construct(self):
        apparatus, animal, box = coin_setup()
        left = raccoon_paw(-1.48, -0.60)
        a = coin(-1.26, -0.46)
        trained = title_label("Trained action", TEAL)
        drift = title_label("Instinctive drift", TEAL)
        self.add(apparatus, animal, box, left, a)
        self.play(FadeIn(trained), run_time=0.45)
        self.play(Transform(left, raccoon_paw(2.37, 1.05)), a.animate.move_to(p(2.42, 0.97)), run_time=1.73)
        self.play(a.animate.move_to(p(2.42, 0.37)).scale(0.25), run_time=0.50)
        self.remove(a)
        self.play(Transform(left, raccoon_paw(-1.48, -0.60)), run_time=0.62)
        self.play(swap(trained, drift, run_time=0.64))
        a = coin(-1.26, -0.46)
        b = coin(-0.68, -0.62)
        right = raccoon_paw(-0.95, -0.71, other=True)
        self.play(FadeIn(a), FadeIn(b), FadeIn(right), run_time=0.38)
        self.play(Transform(left, raccoon_paw(-0.86, -0.06)), a.animate.move_to(p(-0.65, 0.11)), run_time=0.63)
        self.play(rub_coins(left, right, a, b), run_time=1.25)
        self.play(Rotate(a, -0.68, about_point=b.get_center()),
                  Transform(left, raccoon_paw(-0.19, 0.69)), run_time=1.00, rate_func=there_and_back)
        self.finish()


# These waypoints lie on the same connected floor plan used in both views.
START = (-1.65, -1.18)
CORNER = (0.05, -1.18)
JUNCTION = (0.05, 0.57)
OFFICE = (1.57, 0.57)
EXPLORE = [START, CORNER, (0.05, -0.02), (-1.62, -0.02), (0.05, -0.02),
           JUNCTION, (0.05, 1.20), JUNCTION, OFFICE, JUNCTION, CORNER, START]
DIRECT = [START, CORNER, JUNCTION, OFFICE]


def floor_plan(center, color, scale=1):
    plate = block(4.26, 3.19, 0, 0, CHARCOAL, color, radius=0.16, width=3)
    floor = VGroup(plate,
        stroke([(-1.78, -0.59), (-0.40, -0.59), (-0.40, 0.32), (-1.78, 0.32)], color, 4),
        stroke([(0.53, -1.40), (0.53, 0.16), (1.84, 0.16)], color, 4),
        stroke([(0.53, 1.30), (0.53, 0.96), (1.84, 0.96)], color, 4),
        stroke([(1.43, 0.41), (1.43, 0.74)], color, 4),
    )
    return floor.scale(scale, about_point=ORIGIN).shift(center)


def route(points, center, color, scale=1):
    return stroke(points, color, 11).scale(scale, about_point=ORIGIN).shift(center)


def plans():
    left_center = p(-2.77, 0.24)
    right_center = p(2.77, 0.24)
    office = T("Office", 31, TEAL).move_to(left_center + p(1.28, -0.24))
    return left_center, right_center, floor_plan(left_center, GREY), floor_plan(right_center, PURPLE), office


class S04LatentLearning(SpokenScene):
    def construct(self):
        left_at, right_at, left, right, office = plans()
        table = bench()
        self.add(screen(), table, tray())
        self.at("Learning can also happen")
        self.play(Transform(table, left), run_time=2.34)
        walk = route(EXPLORE, left_at, TEAL)
        explorer = roundel(*walk.get_start()[:2], 0.13, TEAL).set_z_index(2)
        left_route = route(DIRECT, left_at, TEAL)
        dest = Circle(radius=0.19, stroke_color=TEAL, stroke_width=4).move_to(left_route.get_end())
        empty_floor = right[0].copy()
        self.at("Explore a campus building")
        self.play(FadeIn(explorer), FadeIn(empty_floor), run_time=0.34)
        rooms = VGroup(
            block(1.21, 0.79, -1.11, -0.12, "#55496D", PURPLE, radius=0.05),
            block(1.25, 0.67, 1.13, 0.57, "#55496D", PURPLE, radius=0.05),
        ).shift(right_at)
        self.play(MoveAlongPath(explorer, walk), Create(walk),
                  Succession(Create(right[1:]), LaggedStart(*[FadeIn(zone) for zone in rooms], lag_ratio=0.65)),
                  run_time=4.25, rate_func=linear)
        self.play(FadeOut(walk), run_time=0.35)
        self.at("Later you can go straight")
        self.play(Create(dest), FadeIn(office), run_time=0.38)
        self.play(Create(left_route), MoveAlongPath(explorer, left_route), run_time=2.10, rate_func=linear)
        self.at("latent learning")
        self.play(FadeIn(title_label("Latent learning", PURPLE)), run_time=0.53)
        self.finish()


def corridor(vanishing_x):
    """One eye-level corridor, with the corner ahead in the first view."""
    x = vanishing_x
    return VGroup(
        slab([(-6.15, -2.94), (-6.15, 2.94), (x - 1.14, 1.71), (x - 1.14, -1.18)], "#39434F", EDGE),
        slab([(6.15, -2.94), (6.15, 2.94), (x + 1.14, 1.71), (x + 1.14, -1.18)], "#39434F", EDGE),
        slab([(-6.15, -2.94), (x - 1.14, -1.18), (x + 1.14, -1.18), (6.15, -2.94)], "#515B68", EDGE),
        slab([(x - 1.14, -1.18), (x + 1.14, -1.18), (x + 1.14, 1.71), (x - 1.14, 1.71)], SCREEN, EDGE),
    )


def office_door(x, scale=1):
    panel = VGroup(block(1.25, 2.21, 0, 0, CHARCOAL, GREY, width=3.5),
                   block(0.98, 1.99, 0, -0.07, "#556371", EDGE),
                   roundel(0.34, -0.23, 0.055, TEAL))
    return panel.scale(scale, about_point=p(0, -1.08)).shift(p(x, -0.08))


class S04aShowTheRoute(NarratedScene):
    def construct(self):
        left_at, _, left, right, office = plans()
        walk = route(DIRECT, left_at, TEAL)
        token = roundel(*walk.get_end()[:2], 0.13, TEAL)
        dest = Circle(radius=0.19, stroke_color=TEAL, stroke_width=4).move_to(walk.get_end())
        heading = title_label("Latent learning", PURPLE)
        display, empty = screen(), tray()
        self.add(display, empty, left, right, walk, token, dest, heading, office)
        hall = corridor(2.65)
        mini_at = p(-3.78, 0.74)
        mini_map = floor_plan(mini_at, PURPLE, 0.72)
        mini_path = route(DIRECT, mini_at, PURPLE, 0.72)
        memory_token = roundel(*mini_path.get_start()[:2], 0.10, PURPLE)
        self.play(FadeOut(heading), FadeOut(office), run_time=0.29)
        self.play(FadeOut(empty), FadeOut(display), FadeOut(walk), FadeOut(dest), FadeOut(token),
                  FadeOut(left), FadeIn(hall), run_time=0.60)
        self.bring_to_front(right)
        self.play(Transform(right, mini_map), run_time=0.74)
        self.add(memory_token)
        self.play(MoveAlongPath(memory_token, mini_path), Create(mini_path),
                  run_time=2.90, rate_func=linear)
        door = office_door(0.75)
        self.play(Transform(hall, corridor(0.75)), FadeIn(door), run_time=0.93)
        self.play(Transform(door, office_door(0.75, 1.39)), run_time=0.74)
        hand = palm(1.77, -1.89, TEAL, 0.76).rotate(-0.27)
        self.add(hand)
        self.play(hand.animate.move_to(p(1.15, -0.61)), run_time=0.80)
        open_door = slab([(0.05, -1.14), (0.73, -0.89), (0.73, 0.95), (0.05, 1.56)], "#556371", GREY, 3)
        self.play(Transform(door[1], open_door), FadeOut(door[2]), hand.animate.shift(LEFT * 0.48),
                  run_time=0.61)
        self.finish()


class S05LearnAndDo(SpokenScene):
    def construct(self):
        adult, arm = model(0.14)
        kid, hand = child(0.02)
        self.add(room(), adult, arm, kid, hand)
        self.at("You can learn an action")
        self.play(Transform(arm, model(1)[1]), run_time=2.12)
        self.play(notice(kid, p(-0.06, 0.06)), run_time=0.79)
        observational = caption("Observational learning", size=38, color=PURPLE, y=-3.37).set_x(0)
        self.at("observational learning")
        self.play(FadeIn(observational), run_time=0.63)
        self.play(notice(kid, p(-0.10, 0.13)), run_time=0.49)
        attention = title_label("Attention", PURPLE).move_to(p(0.55, 2.87))
        self.at("Attention means")
        self.play(swap(observational, attention, run_time=0.62))
        gaze = DashedLine(kid.eye.get_center() + p(-0.38, 0.10), arm[1].get_center() + p(0.44, 0),
                          color=PURPLE, stroke_width=3, dash_length=0.12)
        focus = Circle(radius=0.53, stroke_color=PURPLE, stroke_width=5,
                       fill_color=PURPLE, fill_opacity=0.16).move_to(arm[1])
        self.play(Create(gaze), FadeIn(focus), adult.animate.set_opacity(0.52), run_time=1.02)
        self.play(FadeOut(gaze), run_time=0.26)
        retained = memory_palm()
        retention = title_label("Retention", PURPLE)
        self.at("retention means")
        self.play(Transform(arm, model(0.14)[1]), FadeOut(focus), FadeIn(retained),
                  adult.animate.set_opacity(1), run_time=1.22)
        self.play(swap(attention, retention, run_time=0.62))
        self.at("Doing it takes")
        performance = title_label("Ability and motivation", TEAL)
        self.play(swap(retention, performance, run_time=0.62))
        self.play(Transform(hand, child(0.47)[1]), run_time=0.89)
        self.play(Transform(hand, child(0.02)[1]), run_time=0.88)
        self.finish()


def inflatable(x, y, scale=1):
    """A weighted inflatable toy, pivoting at its base."""
    base = Ellipse(width=1.62, height=0.39, stroke_width=2.5, color=GREY,
                   fill_color=CHARCOAL, fill_opacity=1).move_to(p(0, 0.20))
    body = block(1.47, 2.38, 0, 1.46, "#A4AFBF", GREY, radius=0.64)
    inset = block(1.02, 0.70, 0, 1.14, "#64758B", radius=0.30)
    head = roundel(0, 2.94, 0.65, "#BBC6D4")
    features = VGroup(roundel(-0.19, 3.03, 0.065, CHARCOAL), roundel(0.19, 3.03, 0.065, CHARCOAL),
                      ArcBetweenPoints(p(-0.20, 2.83), p(0.20, 2.83), angle=1.0, color=CHARCOAL, stroke_width=3))
    return VGroup(base, body, inset, head, features).scale(scale, about_point=ORIGIN).shift(p(x, y))


def observation_record():
    return block(2.12, 1.23, 3.77, 1.54, SCREEN, BLUE, width=3)


def observation_tick():
    return stroke([(3.41, 1.53), (3.65, 1.31), (4.12, 1.79)], BLUE, 7)


def approach_arc(x, y, scale, color):
    return ArcBetweenPoints(p(x - 0.24 * scale, y + 0.42 * scale), p(x + 1.02 * scale, y + 0.64 * scale),
                            angle=-0.58, color=color, stroke_width=4.5)


def tip_toy(toy, x, y, angle=-0.31):
    return Rotate(toy, angle=angle, about_point=p(x, y), rate_func=there_and_back)


def bobo_stage():
    doll = inflatable(-0.07, FLOOR, 1.03)
    kid = figure(-3.62, FLOOR, 0.95, TEAL, 1)
    return room(), doll, kid


class S06Bobo(SpokenScene):
    def construct(self):
        setup, doll, kid = bobo_stage()
        model_actor = figure(-3.78, -1.50, 0.97, PURPLE, 1)
        toy = inflatable(-1.13, -1.50, 0.90)
        self.add(setup, model_actor, toy)
        self.at("studied what preschoolers")
        self.play(model_actor.animate.shift(RIGHT * 0.32), run_time=1.34)
        self.at("an adult model")
        action = approach_arc(-2.74, 0.69, 0.84, PURPLE)
        self.play(Create(action), run_time=0.66)
        self.play(tip_toy(toy, -1.13, -1.50), run_time=1.16)
        self.play(FadeOut(action), run_time=0.26)
        self.at("20 minutes of play")
        timing = title_label("20-minute play session", BLUE)
        self.play(FadeOut(model_actor), FadeOut(toy), run_time=0.40)
        self.play(FadeIn(kid), FadeIn(doll), FadeIn(timing), run_time=0.72)
        self.at("children copied new acts")
        arc = approach_arc(-2.17, 0.32, 1.02, TEAL)
        self.play(kid.animate.shift(RIGHT * 0.42), Create(arc), run_time=0.89)
        self.play(tip_toy(doll, -0.07, FLOOR), run_time=1.31)
        self.play(FadeOut(arc), run_time=0.28)
        self.at("without direct rewards")
        record, tick = observation_record(), observation_tick()
        self.play(FadeIn(record), run_time=0.42)
        self.play(Create(tick), run_time=0.69)
        generalization = title_label("Long-term generalization?")
        muted_grey = interpolate_color(ManimColor(SCREEN), ManimColor(GREY), 0.65)
        bystander = figure(3.31, FLOOR, 1.03, muted_grey, -1)
        self.at("Whether toy imitation", lead=0.42)
        self.play(FadeOut(tick), FadeOut(record), FadeOut(kid),
                  swap(timing, generalization, run_time=0.60), run_time=0.60)
        self.at("lasting violence", lead=1.0)
        self.play(FadeIn(bystander), run_time=0.87, rate_func=linear)
        self.finish()


class S06aShowTheMeasure(NarratedScene):
    def construct(self):
        setup, doll, kid = bobo_stage()
        board, tick = observation_record(), observation_tick()
        self.add(setup, doll, kid)
        self.play(FadeIn(board), run_time=0.65)
        arc = approach_arc(-2.17, 0.32, 1.02, TEAL)
        self.play(kid.animate.shift(RIGHT * 0.42), Create(arc), run_time=1.16)
        self.play(Rotate(doll, -0.31, about_point=p(-0.07, FLOOR)), run_time=1.04)
        self.play(Create(tick), FadeOut(arc), run_time=0.72)
        self.play(Rotate(doll, 0.31, about_point=p(-0.07, FLOOR)), run_time=1.64)
        self.play(FadeOut(kid, shift=LEFT * 0.45), run_time=0.74)
        self.finish()


def model_trial():
    actor = figure(-3.73, -1.03, 0.95, PURPLE, 1)
    arm = gesture(-3.73, -1.03, 0.95, PURPLE, 1, 1)
    kid, hand = child(0.02)
    memory = palm(0, 0.70, PURPLE, 1.42, outline=True)
    return room(), actor, arm, kid, hand, memory


def model_prize():
    return reward().scale(1.47).move_to(p(-1.48, -0.72))


class S07ObservedOutcomes(SpokenScene):
    def construct(self):
        setup, actor, arm, kid, hand, memory = model_trial()
        doll = inflatable(-0.07, FLOOR, 1.03)
        record, tick = observation_record(), observation_tick()
        self.add(setup, doll, record, tick)
        self.at("Watching a model")
        self.play(FadeOut(doll, shift=LEFT * 2.0), FadeOut(record), FadeOut(tick),
                  FadeIn(actor), FadeIn(arm), run_time=0.94)
        prize = model_prize()
        self.play(FadeIn(prize, shift=DOWN * 0.22), run_time=0.67)
        self.play(FadeIn(kid), FadeIn(hand), FadeIn(memory), run_time=0.57)
        self.play(Transform(hand, child(1)[1]), run_time=1.76)
        reinforcement = title_label("Vicarious reinforcement", GOLD).move_to(p(1.3, 2.60))
        self.at("vicarious reinforcement", lead=0.88)
        self.play(FadeIn(reinforcement), run_time=0.40)
        self.at("Seeing punishment", lead=1.20)
        self.play(FadeOut(reinforcement), FadeOut(prize), Transform(hand, child(0.02)[1]), run_time=1.10)
        penalty = VGroup(
            slab([(-1.49, 0.03), (-0.94, -0.52), (-1.49, -1.07), (-2.04, -0.52)], CORAL),
            stroke([(-1.49, -0.26), (-1.49, -0.59)], BG, 5),
            roundel(-1.49, -0.75, 0.05, BG),
        )
        self.play(Transform(arm, gesture(-3.73, -1.03, 0.95, PURPLE, 1, 0.26)), run_time=0.55)
        self.play(Transform(arm, gesture(-3.73, -1.03, 0.95, PURPLE, 1, 1)), run_time=0.84)
        self.play(FadeIn(penalty), run_time=0.50)
        self.play(notice(kid, p(-0.08, 0.10)), run_time=0.61)
        punishment = title_label("Vicarious punishment", CORAL).move_to(p(0.79, 2.83))
        self.at("vicarious punishment")
        self.play(FadeIn(punishment), run_time=0.52)
        self.play(FadeOut(penalty), FadeOut(actor), FadeOut(arm), run_time=0.81)
        self.at("In one study")
        self.play(FadeOut(punishment), run_time=0.64)
        self.at("offering incentives later")
        self.play(FadeIn(reward(), shift=DOWN * 0.56), run_time=0.96)
        self.at("brought out actions")
        self.play(Transform(hand, child(1)[1]), run_time=1.95)
        self.finish()


def stimulus(x=0, y=1.31, size=1.59, paired=True):
    return block(size, size, x, y, TEXT, CORAL if paired else BLUE, radius=0.025, width=5)


def prediction():
    return question_card(QUESTION, **QUESTION_STYLE)


def emotion_model():
    return figure(-3.42, -0.92, 0.94, PURPLE, 1)


class S08Predict(SpokenScene):
    def construct(self):
        kid, hand = child(0.02)
        actor = emotion_model()
        self.add(room(), kid, hand)
        self.at("Watching might also change")
        self.play(FadeIn(actor), notice(kid, p(-0.08, 0.10)), run_time=0.99)
        cue = shock(-1.72, 0.62, 0.76)
        square = stimulus(-1.24, 1.04, 1.24)
        self.at("mild shocks paired")
        self.play(FadeIn(square), FadeIn(cue), run_time=0.62)
        self.play(FadeOut(cue), run_time=0.54)
        instruction = boxed_label("Expect a shock", TEXT, size=35).move_to(p(-0.34, -0.64))
        self.at("told to expect shocks")
        self.play(FadeIn(instruction), run_time=0.64)
        self.play(FadeOut(actor), FadeOut(kid), FadeOut(hand), run_time=1.67)
        self.at("Could the square")
        self.play(swap(instruction, prediction().question, run_time=0.84))
        self.at("a stronger reaction", lead=0.57)
        self.play(Transform(square, stimulus()), run_time=2.48, rate_func=rush_into)
        self.finish()


class S09PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(room(), stimulus(), prediction())
        self.wait(float(os.environ["KX_DURATION"]))


def response(sample, height):
    """Normalized illustration of the reported ordering; no measured values are implied."""
    progress = np.clip((sample - 0.19) / 0.43, 0, 1)
    rise = progress * progress * (3 - 2 * progress)
    recovery = 1 - 0.47 * np.clip((sample - 0.62) / 0.38, 0, 1)
    return 0.12 + height * rise * recovery


def reaction_plots():
    axes = [Plot(box=(start, end, -0.76, 1.82), xr=(0, 1), yr=(0, 1), color=GREY, stroke=2.4)
            for start, end in [(-4.44, -0.72), (1.32, 5.04)]]
    curves = [plot.curve(lambda t: response(t, height), color=BLUE, width=11)
              for plot, height in zip(axes, [0.80, 0.33])]
    squares = [stimulus(-5.30, 0.64, 0.91), stimulus(0.48, 0.64, 0.91, paired=False)]
    tag = scope_tag(size=28, color=TEXT).move_to(p(4.82, -1.23))
    return axes, curves, squares, tag


class S10VicariousEmotion(SpokenScene):
    def construct(self):
        actor, cue = emotion_model(), shock(-1.72, 0.62, 0.76)
        square = stimulus()
        self.add(room(), square, actor)
        self.at("in one study")
        self.play(FadeIn(cue), run_time=0.49)
        self.at("told to expect shocks")
        instruction = boxed_label("Expect a shock", TEXT, size=35).move_to(p(0, -0.64))
        self.play(FadeIn(instruction), run_time=0.68)
        self.play(FadeOut(cue), FadeOut(instruction), FadeOut(actor), run_time=0.94)
        axes, curves, squares, tag = reaction_plots()
        self.at("Later that square alone")
        self.play(Transform(square, squares[0]), FadeIn(axes[0]), FadeIn(tag), run_time=0.91)
        self.play(Create(curves[0]), run_time=2.02, rate_func=linear)
        self.at("an unpaired square")
        self.play(FadeIn(squares[1]), FadeIn(axes[1]), run_time=0.59)
        self.play(Create(curves[1]), run_time=1.88, rate_func=linear)
        measure = boxed_label("Skin conductance", BLUE, size=36, fill_opacity=0.30).move_to(p(0, 2.64))
        self.at("measures arousal")
        self.play(FadeIn(measure), run_time=0.59)
        guides = VGroup(*(DashedLine(plot.pt(0.02, response(0.62, height)), plot.pt(0.58, response(0.62, height)),
                                      color=BLUE, stroke_width=4, dash_length=0.13)
                          for plot, height in zip(axes, (0.80, 0.33))))
        self.play(Create(guides), run_time=1.22)
        self.at("Learning an emotional response")
        self.play(FadeOut(measure), FadeOut(guides), run_time=0.62)
        effect = boxed_label("Vicarious emotion", PURPLE, size=36, fill_opacity=0.30).move_to(p(0, 2.64))
        self.at("vicarious emotion", lead=0.42)
        self.play(FadeIn(effect), run_time=0.77)
        self.finish()


class S10aReactionTraces(NarratedScene):
    def construct(self):
        axes, curves, squares, tag = reaction_plots()
        heading = boxed_label("Vicarious emotion", PURPLE, size=36, fill_opacity=0.30).move_to(p(0, 2.64))
        paired = T("Paired", 33, TEXT).move_to(p(-2.65, 2.52))
        unpaired = T("Unpaired", 33, TEXT).move_to(p(3.30, 2.52))
        replay = [curve.copy() for curve in curves]
        self.add(room(), *axes, *curves, *squares, tag, heading)
        self.play(Uncreate(curves[0]), Uncreate(curves[1]), FadeOut(heading),
                  FadeOut(squares[0]), FadeOut(squares[1]), run_time=1.13)
        self.play(FadeIn(squares[0], shift=RIGHT * 0.40), FadeIn(paired), run_time=0.68)
        self.play(Create(replay[0]), run_time=2.05, rate_func=linear)
        self.play(FadeIn(squares[1], shift=RIGHT * 0.38), FadeIn(unpaired), run_time=0.67)
        self.play(Create(replay[1]), run_time=2.05, rate_func=linear)
        self.finish()


def macaque():
    """A schematic macaque profile looking toward the demonstration."""
    head = Ellipse(width=2.19, height=2.84, stroke_width=0, fill_color=GREY,
                   fill_opacity=1).move_to(p(-4.50, 0.87))
    neck = slab([(-5.31, -2.17), (-5.15, 0.18), (-3.96, 0.09), (-3.46, -2.17)], GREY)
    ear = VGroup(roundel(-5.19, 0.76, 0.37, CHARCOAL), roundel(-5.19, 0.76, 0.19, GREY))
    mask = Ellipse(width=1.36, height=1.59, stroke_width=0, fill_color="#B0BCC9",
                   fill_opacity=1).move_to(p(-3.98, 0.93))
    muzzle = Ellipse(width=1.38, height=0.81, stroke_width=0, fill_color="#A1ADBB",
                     fill_opacity=1).move_to(p(-3.68, 0.50))
    eye = roundel(-3.62, 1.23, 0.10, BG)
    return VGroup(neck, head, ear, mask, muzzle, roundel(-3.17, 0.65, 0.105, CHARCOAL), eye)


def grasp(x, y, color, closure):
    wrist = stroke([(x - 1.38, y - 0.73), (x - 0.17, y - 0.28)], color, 19)
    palm_base = block(0.64, 0.57, x - 0.13, y - 0.16, color, radius=0.21)
    fingers = [
        stroke([(x - 0.20, y + 0.04), (x - 0.03 + i * 0.11, y + 0.52 - i * 0.09),
                (x + 0.40 + i * 0.034 - 0.16 * closure, y + 0.66 - i * 0.09 - 0.50 * closure)],
               color, 6.2)
        for i in range(4)
    ]
    thumb = stroke([(x - 0.10, y - 0.29), (x + 0.32, y - 0.32), (x + 0.43 - 0.08 * closure, y - 0.26 + 0.21 * closure)], color, 7)
    return VGroup(wrist, palm_base, *fingers, thumb)


def cell():
    branches = VGroup(
        stroke([(4.53, 1.14), (3.74, 1.53), (3.40, 1.99)], BLUE, 4),
        stroke([(3.74, 1.53), (3.29, 1.43)], BLUE, 4),
        stroke([(4.64, 1.40), (4.45, 1.98), (4.00, 2.21)], BLUE, 4),
        stroke([(4.45, 1.98), (4.63, 2.26)], BLUE, 4),
        stroke([(4.95, 1.04), (5.47, 0.83), (5.82, 0.48)], BLUE, 4),
        stroke([(5.47, 0.83), (5.91, 0.94)], BLUE, 4),
    )
    soma = Circle(radius=0.40, stroke_color=BLUE, stroke_width=3.6, fill_color=SCREEN,
                  fill_opacity=1).move_to(p(4.68, 1.13))
    return VGroup(branches, soma, roundel(4.68, 1.13, 0.14, BLUE))


def spike_trace(active):
    plot = Plot(box=(3.20, 5.96, -0.78, 0.19), xr=(0, 1), yr=(-0.3, 1), color=SCREEN)
    # A schematic spike symbol, with matching shapes for both activations.
    def waveform(t):
        return active * (max(0, 1 - abs(t - 0.48) / 0.06) - 0.23 * max(0, 1 - abs(t - 0.55) / 0.08))
    return plot.curve(waveform, color=BLUE, width=4)


class S11MirrorNeurons(SpokenScene):
    def construct(self):
        ape = macaque()
        hand = grasp(-2.62, -1.47, TEAL, 0)
        food = roundel(-1.01, -1.27, 0.21, GOLD)
        neuron = cell()
        baseline = spike_trace(0)
        spike = spike_trace(1)
        signal = roundel(4.68, 1.13, 0.26, BLUE)
        axes, curves, squares, tag = reaction_plots()
        old = VGroup(*axes, *curves, squares[1], tag,
                     T("Paired", 33, TEXT).move_to(p(-2.65, 2.52)),
                     T("Unpaired", 33, TEXT).move_to(p(3.30, 2.52)))
        self.add(room(), old, squares[0])
        self.at("Watching can engage")
        self.play(FadeOut(old), FadeIn(ape), FadeIn(hand), ReplacementTransform(squares[0], food), run_time=1.55)
        self.play(Create(neuron), Create(baseline), run_time=1.05)
        self.at("In macaques")
        self.play(Transform(hand, grasp(-1.52, -1.31, TEAL, 0)), run_time=1.51)
        self.at("the monkey grasps food", lead=0.58)
        self.play(Transform(hand, grasp(-1.52, -1.31, TEAL, 1)), run_time=0.81)
        self.play(Transform(baseline, spike), FadeIn(signal), run_time=0.43)
        self.play(FadeOut(signal), run_time=0.22)
        self.at("watches a similar grasp", lead=0.47)
        other_food = roundel(1.46, 0.83, 0.21, GOLD)
        observed = grasp(0.94, 0.79, PURPLE, 0)
        self.play(FadeIn(observed), FadeIn(other_food), Transform(baseline, spike_trace(0)), run_time=0.52)
        self.play(Transform(observed, grasp(0.94, 0.79, PURPLE, 1)), run_time=0.84)
        self.play(Transform(baseline, spike_trace(1)), FadeIn(signal), run_time=0.40)
        self.play(FadeOut(signal), run_time=0.22)
        self.at("mirror neurons")
        name = T("Mirror neuron", 33, BLUE).move_to(p(4.62, 2.68))
        self.play(FadeIn(name), run_time=0.59)
        self.play(FadeOut(hand), FadeOut(food), FadeOut(other_food), run_time=0.59)
        self.at("Seeing and feeling")
        hand = grasp(0.94, -0.90, TEAL, 0)
        self.play(FadeIn(hand), Transform(observed, grasp(0.94, 0.79, PURPLE, 0)), run_time=0.82)
        self.play(Transform(hand, grasp(0.94, -0.90, TEAL, 1)),
                  Transform(observed, grasp(0.94, 0.79, PURPLE, 1)), run_time=1.42)
        self.at("may help build")
        account = T("One account", 34, TEXT).move_to(p(0.26, 2.62))
        self.play(FadeIn(account), run_time=0.42)
        self.play(observed.animate.shift(DOWN * 0.40), hand.animate.shift(UP * 0.36), run_time=1.43)
        self.at("remains debated", lead=0.45)
        self.play(swap(account, T("Still debated", 34, TEXT).move_to(account), run_time=0.77))
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        adult, arm = model(0.14)
        kid, hand = child(0.02)
        remembered = memory_palm()
        self.add(room(), adult, arm, kid, hand)
        self.at("The child's copied gesture")
        self.play(Create(remembered), run_time=1.48)
        self.at("noticing and remembering")
        recall = boxed_label("Remembered action", PURPLE, size=35, fill_opacity=0.31).move_to(p(0, 2.60))
        self.play(FadeIn(recall), notice(kid, p(-0.08, 0.10)), run_time=0.80)
        self.at("Watching gave the child")
        self.play(Transform(hand, child(0.63)[1]), run_time=2.40)
        self.at("could show it")
        self.play(Transform(hand, child(1)[1]), run_time=1.09)
        self.play(FadeOut(remembered), FadeOut(recall), run_time=0.67)
        self.finish()


class S13End(EndCard):
    LINE = "Watching can teach an action before you ever perform it."
