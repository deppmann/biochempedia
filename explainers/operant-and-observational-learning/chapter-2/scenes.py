"""Observational learning in the shared dark Behavior Track world.

BLUE models and rules, TEAL learners and voluntary actions, GREEN open paths
and performed actions, RED blocked steps and aggressive acts, GOLD rewards
and motivation, PURPLE memory, GREY neutral baselines and no-model controls.
"""

from bp_parts import *

PURPLE = "#A888E0"
STAGE = "#233643"
PANEL = "#22323F"
RAIL = "#4B6375"
MODEL_X = -4.66
LEARNER_X = 4.66
FLOOR = -0.57
GATE_X = (-4.41, -1.47, 1.47, 4.41)
GATE_NAMES = ("Attention", "Retention", "Reproduction", "Motivation")
GATE_COLORS = (BLUE, PURPLE, TEAL, GOLD)
TRACK_Y = (1.48, 0, -1.48)
TRACK_COLORS = (RED, BLUE, GREY)
MEANS = (13.7, 0.7)


def pt(x, y):
    return np.array([x, y, 0.0])


def panel(x, y, w, h, fill=PANEL, edge=RAIL):
    return RoundedRectangle(
        corner_radius=0.20, width=w, height=h,
        stroke_color=edge, stroke_width=2, fill_color=fill, fill_opacity=1,
    ).move_to(pt(x, y))


def tag():
    return scope_tag(size=28).shift(LEFT * 0.12 + UP * 0.05)


def heading(text, color=TEXT):
    return fit_text(text, max_w=11.6, size=40, min_size=32, color=color).move_to(pt(0, 3.28))


def limb(a, b, c, color, width):
    path = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
    path.set_points_as_corners([a, b, c])
    path.set_cap_style(CapStyleType.ROUND)
    path.joint_type = LineJointType.ROUND
    return path


def person(x, y, color, scale=1, pose="ready", facing=1):
    """Articulated schematic, anchored at the floor rather than its bounds."""
    knee_front, foot_front, knee_back, foot_back, hand_a, hand_b, crouch = {
        "ready": ((.34, .58), (.48, 0), (-.31, .62), (-.45, 0), (.55, 1.25), (.32, 1.04), 0),
        "step": ((.48, .59), (.65, .12), (-.18, .56), (-.24, 0), (.57, 1.48), (-.36, 1.21), .05),
        "cross": ((.05, .68), (-.20, .10), (-.27, .53), (-.41, 0), (.67, 1.35), (-.33, 1.44), .09),
        "set": ((.38, .57), (.48, 0), (-.30, .58), (-.45, 0), (.55, 1.83), (.72, 1.64), .13),
        "shoot": ((.34, .62), (.42, .07), (-.30, .62), (-.39, 0), (.72, 2.26), (.43, 2.14), 0),
        "jump": ((.44, .73), (.38, .35), (-.31, .71), (-.41, .26), (.79, 1.62), (-.56, 1.48), .10),
        "reach": ((.41, .57), (.52, 0), (-.29, .58), (-.43, 0), (.91, 1.29), (.46, 1.09), .11),
    }[pose]

    def q(a, b):
        return pt(x + facing * scale * a, y + scale * b)

    hip = q(0, 1.03 - crouch)
    chest = q(.08, 1.64 - crouch)
    legs = VGroup(
        limb(hip, q(*knee_back), q(*foot_back), color, 10 * scale),
        limb(hip, q(*knee_front), q(*foot_front), color, 12 * scale),
    )
    shoes = VGroup(*[
        Line(q(*foot), q(foot[0] + .17, foot[1]), color=color, stroke_width=11 * scale)
        for foot in (foot_back, foot_front)
    ])
    arms = VGroup(
        limb(chest, q(.27, (1.48 + hand_b[1]) / 2), q(*hand_b), color, 8 * scale),
        limb(chest, q(.27, (1.56 + hand_a[1]) / 2), q(*hand_a), color, 9 * scale),
    )
    torso = Polygon(q(-.25, 1.57 - crouch), q(.30, 1.66 - crouch),
                    q(.22, .99 - crouch), q(-.22, 1.00 - crouch),
                    color=color, stroke_width=3, fill_color=color, fill_opacity=.86)
    head = Circle(radius=.255 * scale, fill_color=color, fill_opacity=1,
                  color=color, stroke_width=2).move_to(q(.14, 2.04 - crouch))
    eye = Dot(q(.29, 2.10 - crouch), radius=.033 * scale, color=BG)
    return VGroup(legs, shoes, arms, torso, head, eye)


def stage():
    """The floor and lanes stay fixed from the hook through the four gates."""
    board = panel(0, -.05, 12.68, 5.62, STAGE)
    floor = Line(pt(-6.03, FLOOR - .16), pt(6.03, FLOOR - .16),
                 color=RAIL, stroke_width=3)
    pads = VGroup(*[
        RoundedRectangle(corner_radius=.16, width=2.36, height=.29, stroke_width=0,
                         fill_color=ink, fill_opacity=.22).move_to(pt(x, FLOOR - .03))
        for x, ink in ((MODEL_X, BLUE), (LEARNER_X, TEAL))
    ])
    return VGroup(board, pads, floor, tag())


def actors(learner_facing=-1):
    return (person(MODEL_X, FLOOR, BLUE),
            person(LEARNER_X, FLOOR, TEAL, facing=learner_facing))


def role_labels():
    return VGroup(T("Model", 32, BLUE).move_to(pt(MODEL_X, 2.19)),
                  T("Learner", 32, TEAL).move_to(pt(LEARNER_X, 2.19)))


def footwork(x, color):
    steps = ((-.75, -1.42), (-.12, -1.90), (.22, -1.30), (.73, -1.78))
    prints = VGroup(*[
        RoundedRectangle(corner_radius=.085, width=.22, height=.41,
                         color=color, stroke_width=0, fill_opacity=.92)
        .rotate(angle).move_to(pt(x + a, b))
        for (a, b), angle in zip(steps, (.36, -.24, .24, -.32))
    ])
    route = VMobject(stroke_color=color, stroke_width=3, stroke_opacity=.6)
    route.set_points_as_corners([pt(x + a, b) for a, b in steps])
    return VGroup(route, prints)


def trace_steps(scene, actor, x, ink, run_time, facing=1, marks=None):
    if marks is None:
        marks = footwork(x, ink)
    poses = [person(x + shift, FLOOR, ink, pose=pose, facing=facing)
             for shift, pose in ((-.25, "step"), (.08, "cross"), (.31, "step"), (0, "ready"))]
    scene.play(
        Create(marks[0]), LaggedStart(*[GrowFromCenter(step) for step in marks[1]], lag_ratio=.64),
        Succession(*[Transform(actor, target) for target in poses]), run_time=run_time,
    )
    return marks


def watching_arc():
    curve = ArcBetweenPoints(pt(-3.27, .52), pt(3.27, .52), angle=-.60,
                             color=BLUE, stroke_width=11)
    tip = Triangle(stroke_width=0, fill_color=BLUE, fill_opacity=1).scale(.21)
    tip.rotate(-.30 - PI / 2).move_to(curve.get_end())
    return VGroup(curve, tip)


def center_question():
    return T("?", 100, GOLD, weight=BOLD).move_to(pt(0, 1.15))


def coach_screen():
    frame = panel(MODEL_X, .63, 2.83, 2.75, fill="#28566B", edge=BLUE)
    figure = person(MODEL_X, -.43, BLUE, scale=.91, pose="reach")
    return VGroup(frame, figure)


def observed_stage():
    _, learner = actors()
    model_label = T("Model: person you watch", 30, BLUE).move_to(pt(-3.86, -1.65))
    arc_label = T("Observational learning", 34, BLUE).move_to(pt(0, 1.81))
    return VGroup(stage(), coach_screen(), learner, watching_arc(), model_label, arc_label)


def caution_examples():
    """Two skills for which trial and error carries a cost."""
    shelves = VGroup(*[panel(x, .51, 2.92, 3.12, fill="#432C37", edge=RED)
                       for x in (-1.57, 1.57)])
    labels = VGroup(T("Highway\nmerge", 30, RED).move_to(pt(-1.57, 1.39)),
                    T("Gymnastics\nvault", 30, RED).move_to(pt(1.57, 1.39)))
    highway = VGroup(
        Line(pt(-2.65, .48), pt(-.48, .48), color=GREY, stroke_width=6),
        Line(pt(-2.66, -.58), pt(-1.58, -.03), color=GREY, stroke_width=6),
        Arrow(pt(-2.47, -.25), pt(-.65, .22), buff=0, color=RED, stroke_width=8),
    )
    vault = VGroup(
        RoundedRectangle(corner_radius=.14, width=1.50, height=.33, color=RED,
                         stroke_width=0, fill_opacity=1).move_to(pt(1.78, -.18)),
        Line(pt(1.78, -.28), pt(1.78, -.75), color=GREY, stroke_width=7),
        ArcBetweenPoints(pt(.58, -.12), pt(2.64, -.09), angle=-1.88,
                         color=RED, stroke_width=7),
    )
    return shelves, labels, highway, vault


def basketball(x, y):
    return Circle(radius=.144, color=BG, stroke_width=2,
                  fill_color=GOLD, fill_opacity=1).move_to(pt(x, y))


def shot_geometry(x, facing):
    start = pt(x + .72 * facing, FLOOR + 2.26)
    end = pt(x + 2.41 * facing, .69)
    # Normalized flight time: linear horizontal travel and constant downward acceleration.
    points = [(1 - t) * start + t * end + UP * (4.6 * t * (1 - t))
              for t in np.linspace(0, 1, 45)]
    path = VMobject(stroke_color=GOLD, stroke_width=3)
    path.set_points_smoothly(points)
    rim_y = 1.05
    hoop = VGroup(
        Line(pt(end[0] - .29, rim_y), pt(end[0] + .29, rim_y), color=GOLD, stroke_width=5),
        Polygon(pt(end[0] - .25, rim_y - .09), pt(end[0] + .25, rim_y - .09),
                pt(end[0] + .14, rim_y - .39), pt(end[0] - .14, rim_y - .39),
                color=GREY, stroke_width=2, fill_color=GREY, fill_opacity=.18),
    )
    return path, hoop


def fly_shot(ball, path, seconds):
    return AnimationGroup(Create(path), MoveAlongPath(ball, path, rate_func=linear),
                          run_time=seconds)


def arch(index, state):
    """Gate walls stay fixed while their aperture and route change."""
    x = GATE_X[index]
    ink = {"neutral": RAIL, "open": GREEN, "closed": RED, "dim": GREY,
           "active": GATE_COLORS[index]}[state]
    left = pt(x - .64, -2.17)
    top_left = pt(x - .64, -1.64)
    top_right = pt(x + .64, -1.64)
    right = pt(x + .64, -2.17)
    inside = RoundedRectangle(corner_radius=.27, width=1.12, height=.99,
                              stroke_width=0, fill_color=ink,
                              fill_opacity={"neutral": 0, "open": .61, "closed": .65,
                                            "dim": .15, "active": .48}[state])
    inside.move_to(pt(x, -1.68))
    hoop = VGroup(
        Line(left, top_left, color=ink, stroke_width=9),
        ArcBetweenPoints(top_left, top_right, angle=-PI, color=ink, stroke_width=9),
        Line(top_right, right, color=ink, stroke_width=9),
    )
    lintel = Line(pt(x - .37, -1.76), pt(x + .37, -1.76), color=ink,
                  stroke_width=4, stroke_opacity=0)
    if state == "closed":
        lintel.put_start_and_end_on(pt(x, -2.15), pt(x, -1.12)).set_stroke(opacity=1, width=12)
    elif state in ("open", "active"):
        lintel.set_stroke(opacity=.69)
    return VGroup(inside, hoop, lintel)


def bridge(states=("neutral",) * 4, labels=True):
    base = Line(pt(-6.07, -1.89), pt(6.07, -1.89), color=RAIL, stroke_width=4)
    gates = VGroup(*[arch(i, state) for i, state in enumerate(states)])
    names = VGroup(*[T(name, 30, ink).move_to(pt(x, -2.43))
                     for name, ink, x in zip(GATE_NAMES, GATE_COLORS, GATE_X)])
    return VGroup(base, gates, names) if labels else VGroup(base, gates)


def gate_change(rails, index, state):
    return Transform(rails[1][index], arch(index, state))


def route_to(x, start=-6.01):
    return Line(pt(start, -1.89), pt(x, -1.89), color=TEAL, stroke_width=7)


def board_prop(x=MODEL_X):
    deck = RoundedRectangle(corner_radius=.08, width=1.69, height=.15,
                            color=BLUE, fill_color=BLUE, fill_opacity=1,
                            stroke_width=2).move_to(pt(x, FLOOR - .05))
    wheels = VGroup(*[Dot(pt(x + j, FLOOR - .14), radius=.093, color=GREY)
                      for j in (-.57, .57)])
    return VGroup(deck, wheels)


def kickflip(actor, skate, seconds):
    original = skate.copy()
    original_actor = actor.copy()
    tucked = person(MODEL_X, FLOOR, BLUE, pose="jump")
    posture = list(zip(actor.family_members_with_points(),
                       original_actor.family_members_with_points(),
                       tucked.family_members_with_points()))

    def board_motion(mob, t):
        mob.become(original).rotate(-TAU * t, about_point=original.get_center())
        mob.shift(UP * (.80 * np.sin(PI * t)))

    def jump_motion(mob, t):
        lift = np.sin(PI * t)
        for part, standing, jumping in posture:
            part.interpolate(standing, jumping, lift)
            part.shift(UP * (.60 * lift))

    return AnimationGroup(UpdateFromAlphaFunc(skate, board_motion),
                          UpdateFromAlphaFunc(actor, jump_motion), run_time=seconds)


def chat():
    bubble = boxed_label("chatting", GREY, size=28, box=(2.05, .62),
                         pad=.14, min_size=28).move_to(pt(4.45, 2.28))
    bottom = bubble.get_bottom()[1]
    tail = Polygon(pt(4.66, bottom), pt(4.95, bottom), pt(4.95, 1.80),
                   color=GREY, stroke_width=2, fill_color=GREY, fill_opacity=.3)
    return VGroup(bubble, tail)


def predict_question():
    card = question_card("Is motivation alone enough?", y=3.25, size=40, max_w=11.4)
    card.question.move_to(pt(0, 3.24))
    card.chips = VGroup(*[
        boxed_label(answer, TEXT, size=37, box=(2.34, 1.16), fill_opacity=.28)
        .move_to(pt(x, 1.05))
        for answer, x in (("yes", -1.36), ("no", 1.36))
    ])
    card.add(card.chips)
    return card


def attention_question():
    return T("?", 45, GOLD, weight=BOLD).move_to(pt(GATE_X[0], -1.38))


def predict_picture():
    model, learner = actors(learner_facing=1)
    return VGroup(stage(), bridge(("neutral", "neutral", "neutral", "active")),
                  model, learner, board_prop(), chat(), attention_question(), predict_question())


def lab():
    lanes = VGroup(*[
        panel(0, y, 12.12, 1.24, fill=PANEL, edge=color)
        for y, color in zip(TRACK_Y, TRACK_COLORS)
    ])
    return VGroup(stage()[0], lanes, heading("1961 lab test", BLUE), tag())


def child(x, y, color):
    return person(x, y - .43, color, scale=.42)


def assigned_children():
    return VGroup(*[child(-4.87, y, col) for y, col in zip(TRACK_Y, TRACK_COLORS)])


def bobo(x, y, scale=1):
    body = Ellipse(width=.94 * scale, height=1.17 * scale, color=RED, stroke_width=4,
                   fill_color="#512D34", fill_opacity=1).move_to(pt(x, y + .56 * scale))
    head = Circle(radius=.30 * scale, color=RED, stroke_width=4,
                  fill_color="#512D34", fill_opacity=1).move_to(pt(x, y + 1.27 * scale))
    eyes = VGroup(*[Dot(pt(x + j * scale, y + 1.31 * scale), color=RED, radius=.033 * scale)
                    for j in (-.10, .10)])
    foot = Ellipse(width=1.22 * scale, height=.26 * scale, color=RED, stroke_width=3,
                   fill_color="#512D34", fill_opacity=1).move_to(pt(x, y))
    return VGroup(foot, body, head, eyes)


def word_marks(x, y):
    """Speech marks leave their words unspecified."""
    bubble = panel(x, y, 1.63, .80, fill="#713841", edge=RED)
    strokes = VGroup(*[
        Line(pt(x - .54, y + .16 - i * .16), pt(x + j, y + .16 - i * .16),
             color=TEXT, stroke_width=3) for i, j in enumerate((.45, .22, .37))
    ])
    return VGroup(bubble, strokes)


def toy_pieces(x, y):
    return VGroup(
        Circle(radius=.26, color=BLUE, fill_opacity=.70, stroke_width=3).move_to(pt(x, y)),
        Line(pt(x + .98, y + .30), pt(x + 1.58, y + .30), color=BLUE, stroke_width=11),
        Line(pt(x + 1.82, y - .27), pt(x + 2.47, y - .27), color=BLUE, stroke_width=11),
    )


def interval_grid():
    """Twenty columns by twelve rows represent the 240 scoring intervals."""
    origin_x, origin_y, side = -5.72, 1.50, .29
    board = panel(-2.82, -.24, 6.35, 4.04, fill=PANEL, edge=RAIL)
    lines = VGroup()
    for i in range(21):
        x = origin_x + i * side
        lines.add(Line(pt(x, origin_y), pt(x, origin_y - 12 * side), color=RAIL, stroke_width=2))
    for j in range(13):
        y = origin_y - j * side
        lines.add(Line(pt(origin_x, y), pt(origin_x + 20 * side, y), color=RAIL, stroke_width=2))
    marks = VGroup(*[
        Square(side_length=.255, color=GOLD, stroke_width=0, fill_opacity=1)
        .move_to(pt(origin_x + (i + .5) * side, origin_y - (j + .5) * side))
        for i, j in ((1, 0), (7, 1), (16, 3), (5, 6), (11, 8), (18, 10))
    ])
    return VGroup(board, lines, marks)


def scoring():
    return VGroup(stage()[0], interval_grid(), heading("240 five-second intervals", BLUE), tag())


def score_example():
    backing = panel(3.34, -.07, 3.52, 2.71, fill="#534633", edge=GOLD)
    mark = Square(side_length=.81, color=GOLD, stroke_width=0, fill_opacity=1).move_to(pt(3.34, .30))
    label = T("Act recorded", 30, TEXT).move_to(pt(3.34, -.82))
    return VGroup(backing, mark, label)


def result_plot():
    return Plot(box=(-2.04, 5.60, -2.19, 2.24), xr=(0, 15), yr=(0, 2),
                xticks=(0, 5, 10, 15), size=28, color=GREY)


def result_row(plot, which):
    name, sample, value, y, ink = (
        ("Aggressive woman", "6 girls", MEANS[0], 1.46, RED),
        ("No model", "12 girls", MEANS[1], .55, GREY),
    )[which]
    row_y = plot.pt(0, y)[1]
    background = panel(-4.27, row_y, 3.94, 1.37,
                       fill=("#593841" if which == 0 else "#455C6C"), edge=ink)
    background.set_stroke(width=0)
    group_name = T(name, 30, TEXT).move_to(pt(-4.27, row_y + .24))
    count = T(sample, 28, TEXT).move_to(pt(-4.27, row_y - .23))
    label = VGroup(background, count, group_name)
    length = plot.pt(value, y)[0] - plot.pt(0, y)[0]
    bar = RoundedRectangle(corner_radius=min(.11, length / 3), width=length, height=.80,
                           stroke_width=0, fill_color=ink, fill_opacity=1)
    bar.move_to(plot.pt(0, y) + RIGHT * length / 2)
    number = M(f"{value:.1f}", 36, TEXT).next_to(bar, UP if which == 0 else RIGHT, buff=.18)
    if which == 0:
        number.align_to(bar, RIGHT)
    return label, bar, number


def results():
    plot = result_plot()
    return VGroup(stage()[0], heading("Girls: copied-word intervals"), plot,
                  *[VGroup(*result_row(plot, i)) for i in range(2)])


class S00Hook(SpokenScene):
    def construct(self):
        model, learner = actors()
        question, roles = center_question(), role_labels()
        self.add(stage(), model, learner, question)
        self.at("how can watching")
        self.play(FadeIn(roles), run_time=.65)
        self.at("teach a new action")
        self.play(Transform(model, person(MODEL_X + .52, FLOOR, BLUE, pose="step")),
                  run_time=1.20)
        self.at("without direct rewards")
        sight = watching_arc().shift(DOWN * .63)
        self.play(Create(sight), run_time=1.15)
        self.at("direct consequences")
        action = boxed_label("Action", TEAL, 32).move_to(pt(-1.57, .36))
        reward = boxed_label("Reward", GOLD, 32).move_to(pt(1.57, .36))
        forward = Arrow(action.get_right() + RIGHT * .14, reward.get_left() + LEFT * .14,
                        buff=0, color=GOLD, stroke_width=5)
        back = ArcBetweenPoints(pt(1.57, -.12), pt(-1.57, -.12), angle=-.46,
                                color=TEAL, stroke_width=4)
        self.play(FadeOut(VGroup(question, sight)), run_time=.42)
        self.play(FadeIn(action), run_time=.27)
        self.play(GrowArrow(forward), FadeIn(reward), run_time=.85)
        self.at("trial and error")
        self.play(Create(back), run_time=.77)
        self.at("guessing can be slow")
        self.play(FadeOut(VGroup(action, forward, reward, back)),
                  Transform(model, person(MODEL_X, FLOOR, BLUE)), run_time=.95)
        self.at("at practice")
        self.play(FadeIn(question), run_time=.38)
        self.at("you watch a teammate's")
        trace_steps(self, model, MODEL_X, BLUE, 2.18)
        self.at("copy it on your")
        trace_steps(self, learner, LEARNER_X, TEAL, 1.56, facing=-1)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Operant Conditioning and Observational Learning"
    TITLE = "Observational Learning: From Watching to Action"

    def construct(self):
        model, learner = actors()
        take = fit_text(self.TITLE, max_w=11.9, size=41, min_size=33, font=TITLE_FONT)
        take.move_to(pt(0, 3.24))
        self.add(stage(), model, learner, role_labels(), center_question(),
                 footwork(MODEL_X, BLUE), footwork(LEARNER_X, TEAL))
        self.play(FadeIn(take), run_time=.25)
        self.play(
            Succession(Transform(model, person(MODEL_X, FLOOR, BLUE, pose="step")),
                       Transform(model, person(MODEL_X, FLOOR, BLUE))),
            Succession(Transform(learner, person(LEARNER_X, FLOOR, TEAL, facing=-1, pose="step")),
                       Transform(learner, person(LEARNER_X, FLOOR, TEAL, facing=-1))),
            run_time=1.46,
        )
        self.play(FadeOut(take), run_time=.25)
        self.wait(.05)


class S02DefineObservational(SpokenScene):
    def construct(self):
        model, learner = actors()
        self.add(stage(), model, learner)
        shelves, labels, highway, vault = caution_examples()
        self.at("learns to merge")
        self.play(FadeIn(shelves[0]), Create(highway), run_time=1.02)
        self.play(FadeIn(labels[0]), run_time=.39)
        self.at("perform a gymnastics", lead=.50)
        self.play(FadeIn(shelves[1]), Create(vault), FadeIn(labels[1]), run_time=.85)
        self.at("guessing", lead=.08)
        self.play(FadeOut(VGroup(shelves, labels, highway, vault)), run_time=.78)
        world = observed_stage()
        self.at("observational learning", lead=.53)
        self.play(Create(world[3]), run_time=1.10)
        self.play(FadeIn(world[5]), run_time=.43)
        self.at("by watching someone else")
        self.play(Transform(learner, person(LEARNER_X - .46, FLOOR, TEAL, pose="reach", facing=-1)),
                  run_time=1.13)
        self.at("here a model", lead=.60)
        world[1][0].set_fill("#1B495D")
        self.play(Transform(model, person(MODEL_X, -.43, BLUE, scale=.91, pose="reach")),
                  FadeIn(world[1][0]), run_time=.93)
        self.bring_to_front(model)
        self.play(FadeIn(world[4]), run_time=.46)
        self.at("and may copy")
        self.play(Transform(learner, person(LEARNER_X, FLOOR, TEAL, facing=-1)), run_time=.90)
        self.at("like a coach or")
        self.play(world[1][0].animate.set_fill("#28566B"), run_time=.96)
        self.finish()


class S03FourSteps(SpokenScene):
    def construct(self):
        previous = observed_stage()
        self.add(previous)
        model, learner = actors()
        rails = bridge()
        self.at("social learning theory")
        self.play(FadeOut(VGroup(*previous[1:])), run_time=.58)
        self.play(FadeIn(model), FadeIn(learner), Create(rails[0]), run_time=.85)
        self.at("four steps")
        self.play(LaggedStart(*[Create(gate) for gate in rails[1]], lag_ratio=.24),
                  run_time=1.0)
        self.at("basketball free throw", lead=.40)
        path, hoop = shot_geometry(MODEL_X, 1)
        ball = basketball(MODEL_X + .55, FLOOR + 1.83)
        self.play(Transform(model, person(MODEL_X, FLOOR, BLUE, pose="shoot")),
                  ball.animate.move_to(path.get_start()), FadeIn(hoop), run_time=.71)
        self.play(fly_shot(ball, path, 1.10))

        self.at("attention means", lead=.36)
        focus = Polygon(pt(-3.02, .76), pt(MODEL_X - .75, -.38),
                        pt(MODEL_X + .64, -.38), color=BLUE, stroke_width=4,
                        fill_color=BLUE, fill_opacity=.38)
        self.play(FadeOut(VGroup(path, ball)), run_time=.33)
        self.play(GrowFromPoint(focus, pt(-3.02, .76)), gate_change(rails, 0, "active"),
                  Transform(model, person(MODEL_X, FLOOR, BLUE, pose="set")), run_time=.86)
        self.play(FadeIn(rails[2][0]), run_time=.34)

        self.at("retention means", lead=.36)
        memory = panel(-.16, 1.16, 2.56, 1.64, fill="#312E4A", edge=PURPLE)
        recall = path.copy().set_height(memory.height * .72).move_to(memory).set_color(PURPLE)
        self.play(FadeOut(focus), FadeIn(memory), gate_change(rails, 1, "active"), run_time=.59)
        self.play(Create(recall), FadeIn(rails[2][1]), run_time=.84)

        self.at("reproduction means", lead=.36)
        self.play(FadeOut(VGroup(memory, recall)), gate_change(rails, 2, "active"),
                  Transform(learner, person(LEARNER_X, FLOOR, TEAL, pose="set", facing=-1)),
                  run_time=.82)
        self.play(FadeIn(rails[2][2]), run_time=.36)
        track = ArcBetweenPoints(pt(4.07, 1.19), pt(2.57, 1.89), angle=-.99,
                                 color=TEAL, stroke_width=12)
        self.play(Create(track), Transform(learner, person(LEARNER_X, FLOOR, TEAL,
                                                            pose="shoot", facing=-1)),
                  run_time=1.20)

        self.at("motivation gives", lead=.33)
        level = ValueTracker(.03)
        # This qualitative gauge has no percentage or unreported measurement.
        gauge = dial(level, pt(.04, .57), radius=1.23, color=GOLD, fmt="", size=28)
        gauge.remove(gauge[-1])
        self.play(FadeOut(track), FadeIn(gauge), gate_change(rails, 3, "active"),
                  Transform(learner, person(LEARNER_X, FLOOR, TEAL, pose="set", facing=-1)),
                  run_time=.64)
        self.play(FadeIn(rails[2][3]), run_time=.35)
        self.at("whether the models move", lead=.62)
        ball.move_to(pt(MODEL_X + .55, FLOOR + 1.83))
        self.add(ball)
        self.play(Transform(model, person(MODEL_X, FLOOR, BLUE, pose="shoot")),
                  ball.animate.move_to(path.get_start()), run_time=.50)
        self.play(fly_shot(ball, path, .92), level.animate.set_value(.95), run_time=.92)
        self.at("paid off", lead=.08)
        signal = route_to(6.02)
        learner_path, learner_hoop = shot_geometry(LEARNER_X, -1)
        self.play(LaggedStart(*[gate_change(rails, i, "open") for i in range(4)], lag_ratio=.19),
                  Create(signal), FadeOut(gauge), FadeIn(learner_hoop), run_time=.66)
        copy_ball = basketball(LEARNER_X - .55, FLOOR + 1.83)
        self.play(Transform(learner, person(LEARNER_X, FLOOR, TEAL, pose="shoot", facing=-1)),
                  copy_ball.animate.move_to(learner_path.get_start()), run_time=.23)
        self.play(MoveAlongPath(copy_ball, learner_path, rate_func=linear), run_time=.60)
        self.finish()


class S04PredictChain(SpokenScene):
    def construct(self):
        model, learner = actors()
        rails, board = bridge(("open",) * 4), board_prop()
        self.add(stage(), rails, model, learner)
        self.at("now test this chain")
        self.play(*[gate_change(rails, i, "neutral") for i in range(4)], run_time=.94)
        self.at("copy a flip trick")
        self.play(FadeIn(board), run_time=.65)
        self.at("chats with a friend")
        bubble = chat()
        self.play(Transform(learner, person(LEARNER_X, FLOOR, TEAL, facing=1)),
                  FadeIn(bubble), run_time=.86)
        self.at("a skateboarder lands", lead=.83)
        self.play(kickflip(model, board, 1.78))
        self.at("motivation stays high")
        doubt = attention_question()
        self.play(gate_change(rails, 3, "active"), run_time=.75)
        self.play(FadeIn(doubt), run_time=.45)
        self.at("can strong motivation")
        card = predict_question()
        self.play(FadeIn(card.question), run_time=.80)
        self.at("all the way to action", lead=.02)
        self.play(FadeIn(card.chips[0]), run_time=.54)
        no_box, no_text = card.chips[1]
        arrival = UP * .52
        no_box.shift(arrival).set_fill(opacity=.06)
        no_text.shift(arrival)
        self.play(GrowFromCenter(no_box), run_time=.71)
        self.play(no_box.animate.shift(-arrival).set_fill(opacity=.28),
                  FadeIn(no_text.shift(-arrival), shift=-arrival), rate_func=linear, run_time=.87)
        self.finish()


class S05PredictPause(Scene):
    def construct(self):
        config.background_color = BG
        self.camera.background_color = BG
        self.add(predict_picture())
        self.wait(4.5)


class S06RevealAndGuidingIdea(SpokenScene):
    def construct(self):
        picture = predict_picture()
        _, rails, model, learner, board, bubble, doubt, card = picture
        self.add(picture)
        self.at("now")
        card.chips[1][0].set_fill(RED, 1).set_stroke(RED)
        card.chips[1][1].set_color(BG)
        self.at("chatting breaks attention")
        blocked = route_to(GATE_X[0] - .17)
        self.play(FadeOut(doubt), run_time=.30)
        self.play(gate_change(rails, 0, "closed"), Create(blocked), run_time=.78)
        self.at("never sees where")
        self.play(kickflip(model, board, 2.12))
        self.at("without noticing that key")
        self.play(FadeOut(card), gate_change(rails, 1, "dim"), run_time=.85)
        missed = panel(0, .72, 4.25, 2.22, fill="#4C3A66", edge=PURPLE)
        lost_trace = footwork(0, PURPLE).shift(UP * 2.35)
        lost_trace[0].set_stroke(opacity=.55)
        lost_trace[1].set_fill(opacity=.85)
        self.play(FadeIn(missed), FadeIn(lost_trace), run_time=.74)
        self.at("foot placement to remember")
        self.play(FadeOut(VGroup(missed, lost_trace)), gate_change(rails, 2, "dim"),
                  run_time=.96)

        self.at("watching a model turns")
        self.play(FadeOut(VGroup(blocked, board, bubble)), run_time=.86)
        self.at("when attention")
        self.play(gate_change(rails, 0, "open"),
                  Transform(learner, person(LEARNER_X, FLOOR, TEAL, facing=-1)), run_time=.55)
        self.at("retention")
        self.play(gate_change(rails, 1, "open"), run_time=.55)
        self.at("reproduction")
        self.play(gate_change(rails, 2, "open"), run_time=.55)
        self.at("and motivation")
        self.play(gate_change(rails, 3, "open"), run_time=.57)
        self.at("all hold")
        self.play(Create(route_to(6.02)), run_time=1.14)
        self.finish()


class S07WhyExperimentAndDesign(SpokenScene):
    def construct(self):
        board = stage()[0]
        model, learner = actors(learner_facing=-1)
        chain = VGroup(bridge(("open",) * 4), model, learner, route_to(6.02), tag())
        self.add(board, chain)
        watching = boxed_label("Watching", BLUE, 32).move_to(pt(-1.78, .89))
        coaching = boxed_label("Coaching", TEAL, 32).move_to(pt(1.78, .89))
        rewards = boxed_label("Rewards", GOLD, 32).move_to(pt(-1.78, -.89))
        habit = boxed_label("Habit", GREY, 32).move_to(pt(1.78, -.89))
        self.at("everyday life mixes")
        self.play(FadeOut(chain), run_time=.53)
        self.play(FadeIn(watching), run_time=.45)
        self.at("with coaching")
        self.play(FadeIn(coaching), run_time=.45)
        self.at("rewards")
        self.play(FadeIn(rewards), run_time=.41)
        self.at("and habit")
        self.play(FadeIn(habit), run_time=.40)
        links = VGroup(*[
            Line(a, b, color=RAIL, stroke_width=5)
            for a, b in ((pt(-.62, .61), pt(.57, -.64)), (pt(-.60, -.62), pt(.61, .62)))
        ])
        self.at("casual observation")
        self.play(Create(links), run_time=.93)
        self.at("cannot prove what taught")
        self.play(FadeOut(VGroup(coaching, rewards, habit, links)),
                  watching.animate.move_to(pt(0, 1.32)), run_time=1.17)
        study = lab()
        self.at("in 1961")
        self.play(FadeIn(study[2]), FadeIn(study[3]), run_time=.84)
        names = VGroup(*[T(name, 33, TEXT).move_to(pt(0, y))
                         for name, y in zip(("Albert Bandura", "Dorothea Ross", "Sheila Ross"),
                                            (1.27, .31, -.65))])
        self.at("albert bandura")
        self.play(swap(watching, names[0], run_time=.65))
        self.at("dorothea ross")
        self.play(FadeIn(names[1]), run_time=.52)
        self.at("and sheila ross")
        self.play(FadeIn(names[2]), run_time=.54)
        trio = VGroup(*[person(x, -1.05, BLUE, scale=.79) for x in (-1.66, 0, 1.66)])
        sample = T("72 children", 36, TEXT).move_to(pt(0, 1.60))
        self.at("they matched 72", lead=.31)
        self.play(FadeOut(names), run_time=.37)
        self.play(LaggedStart(*[FadeIn(c) for c in trio], lag_ratio=.26), run_time=.91)
        self.play(FadeIn(sample), run_time=.59)
        self.at("starting aggression")
        bracket = BraceBetweenPoints(pt(-2.46, -1.20), pt(2.46, -1.20), DOWN, color=BLUE)
        matched = T("Matched by starting aggression", 32, BLUE).move_to(pt(0, -1.92))
        self.play(GrowFromCenter(bracket), FadeIn(matched), run_time=.76)
        self.at("randomly split")
        self.play(FadeOut(VGroup(sample, matched, bracket)), run_time=.39)
        trio.set_z_index(1)
        self.play(LaggedStart(*[Create(track) for track in study[1]], lag_ratio=.10),
                  run_time=.77)
        assigned = assigned_children()
        self.play(LaggedStart(*[Transform(c, dest) for c, dest in zip(trio, assigned)],
                              lag_ratio=.16), run_time=1.9)
        self.finish()


class S08BoboProcedure(SpokenScene):
    def construct(self):
        lab_layout, pupils = lab(), assigned_children()
        self.add(lab_layout, pupils)
        labels = [T(c, 30, ink).move_to(pt(-2.36, y))
                  for c, y, ink in zip(("Aggressive model", "Calm model", "No model"),
                                       TRACK_Y, TRACK_COLORS)]
        adult = person(.02, 1.01, RED, scale=.45)
        doll = bobo(1.55, 1.08, .62)
        aggressive_track, calm_track, control_track = lab_layout[1]
        self.at("one group watched")
        self.play(aggressive_track.animate.set_fill("#51343F"), FadeIn(adult), FadeIn(doll),
                  run_time=.87)
        self.play(FadeIn(labels[0]), run_time=.41)
        self.at("hit an inflatable")
        self.play(Transform(adult, person(1.00, 1.01, RED, scale=.45, pose="reach")),
                  Rotate(doll, angle=-.63, about_point=pt(1.55, 1.08)), run_time=.92)
        self.play(Rotate(doll, angle=.63, about_point=pt(1.55, 1.08)), run_time=.81)
        self.at("say specific phrases")
        words = word_marks(3.69, 1.49)
        self.play(GrowFromPoint(words[0], pt(2.68, 1.44)), run_time=.54)
        self.play(LaggedStart(*[Create(w) for w in words[1]], lag_ratio=.34), run_time=.98)

        self.at("another watched")
        builder = person(.48, -.47, BLUE, scale=.45, pose="reach")
        pieces = toy_pieces(1.54, -.02)
        self.play(aggressive_track.animate.set_fill(PANEL), calm_track.animate.set_fill("#284D60"),
                  FadeIn(builder), FadeIn(pieces), run_time=.83)
        self.play(FadeIn(labels[1]), run_time=.40)
        self.at("assemble tinker toys")
        self.play(pieces[1].animate.move_to(pt(2.04, -.02)), run_time=.78)
        self.play(pieces[2].animate.rotate(PI / 2).move_to(pt(1.54, -.27)), run_time=.84)

        self.at("the control group")
        bypass = Arrow(pt(-.52, TRACK_Y[2]), pt(2.76, TRACK_Y[2]),
                       buff=0, color=GREY, stroke_width=11)
        self.play(calm_track.animate.set_fill(PANEL), control_track.animate.set_fill("#3B4C58"),
                  GrowArrow(bypass), run_time=.70)
        self.play(FadeIn(labels[2]), run_time=.53)

        self.at("after the same brief", lead=.50)
        common = panel(3.59, 0, .82, 4.22, fill="#57492E", edge=GOLD)
        frustration = T("Mild frustration", 30, GOLD).move_to(pt(0, -2.52))
        markings = VGroup(*[
            Arrow(pt(2.72, y), pt(4.58, y), buff=0, color=color, stroke_width=8)
            for y, color in zip(TRACK_Y, TRACK_COLORS)
        ])
        self.play(FadeOut(VGroup(words, pieces, bypass)), control_track.animate.set_fill(PANEL),
                  run_time=.36)
        self.play(FadeIn(common), Create(markings), FadeIn(frustration), run_time=.70)
        self.at("marked specific acts", lead=.35)
        score = scoring()
        self.play(FadeOut(VGroup(*lab_layout[1:3], pupils, *labels, adult, doll,
                                 builder, common, markings, frustration)),
                  run_time=.53)
        self.play(FadeIn(score[1][0]), Create(score[1][1]), run_time=.94)
        marks = score[1][2]
        self.play(LaggedStart(*[GrowFromCenter(mark) for mark in marks], lag_ratio=.33),
                  run_time=.68)
        self.at("each of")
        self.play(FadeIn(score[2]), run_time=.65)
        self.at("play intervals")
        example = score_example()
        self.play(FadeIn(example[0]), GrowFromCenter(example[1]), run_time=.69)
        self.play(FadeIn(example[2]), run_time=.36)
        self.finish()


class S09BoboResultAndLimits(SpokenScene):
    def construct(self):
        score = scoring()
        example = score_example()
        self.add(score, example)
        numerator = T("Total copied-word\nintervals", 35, GOLD).move_to(pt(3.35, .58))
        rule = Line(pt(.97, -.04), pt(5.83, -.04), color=GREY, stroke_width=4)
        denominator = T("Number of children", 33, TEXT).move_to(pt(3.40, -.64))
        self.at("add the children's counts")
        self.play(FadeOut(example), run_time=.36)
        marks = score[1][2]
        tally = VGroup(*[
            Square(side_length=.52, color=GOLD, stroke_width=0, fill_opacity=1)
            .move_to(pt(x, 1.56))
            for x in (1.52, 2.26, 3.00, 3.74, 4.48, 5.22)
        ])
        self.play(LaggedStart(*[TransformFromCopy(mark, total)
                                for mark, total in zip(marks, tally)], lag_ratio=.24),
                  run_time=2.27)
        self.play(FadeIn(numerator), run_time=.67)
        self.at("divide by the number")
        self.play(Create(rule), run_time=.65)
        self.play(FadeIn(denominator), run_time=.66)
        self.play(denominator.animate.set_color(BLUE), run_time=.57)

        self.at("among six girls", lead=.55)
        self.play(FadeOut(VGroup(*score[1:], tally, numerator, rule, denominator)), run_time=.55)
        plot = result_plot()
        first, tall, high = result_row(plot, 0)
        second, short, low = result_row(plot, 1)
        self.play(FadeIn(heading("Girls: copied-word intervals")), Create(plot.axes),
                  FadeIn(VGroup(plot.ticks, plot.tick_labels)), run_time=.78)
        self.play(FadeIn(first[0]), FadeIn(first[1]), run_time=.40)
        self.at("aggressive woman")
        self.play(FadeIn(first[2]), run_time=.59)
        self.at("average was 13", lead=.02)
        self.play(GrowFromEdge(tall, LEFT), run_time=1.06)
        self.play(FadeIn(high), run_time=.40)
        self.at("among 12 girls")
        self.play(FadeIn(second[0]), FadeIn(second[1]), run_time=.58)
        self.at("saw no model")
        self.play(FadeIn(second[2]), run_time=.59)
        self.at("it was 0", lead=.02)
        self.play(GrowFromEdge(short, LEFT), FadeIn(low), run_time=.53)
        self.finish()


class S10ReturnAndHandoff(SpokenScene):
    def construct(self):
        chart = results()
        self.add(chart)
        self.at("studies replicated", lead=.45)
        self.play(FadeOut(VGroup(*chart[1:])), run_time=.48)
        toy = bobo(-.10, -1.92, scale=2.72)
        echoes = VGroup(bobo(-3.68, -1.30, 1.85), bobo(3.48, -1.30, 1.85))
        self.play(FadeIn(toy), run_time=.48)
        self.at("replicated this imitation")
        self.play(LaggedStart(*[FadeIn(item) for item in echoes], lag_ratio=.55), run_time=1.61)
        self.at("related designs")
        replication = T("Imitation replicated", 34, BLUE).move_to(pt(0, 3.22))
        self.play(FadeIn(replication), run_time=.69)
        self.at("toy play cannot settle")
        self.play(FadeOut(VGroup(echoes, replication)), toy.animate.shift(LEFT * 2.56), run_time=1.10)
        self.at("whether violent media")
        limit = T("?", 120, GOLD, weight=BOLD).move_to(pt(2.50, .71))
        self.play(Write(limit), run_time=1.28)
        self.at("real world harm")
        harm = T("Real-world harm?", 41, TEXT).move_to(pt(2.50, -.92))
        self.play(FadeIn(harm), run_time=.74)
        self.at("researchers still contest")
        self.play(limit.animate.set_color(TEXT), run_time=.78)

        self.at("watching a teammate's", lead=.37)
        model, learner = actors()
        rails = bridge()
        backdrop = stage()
        self.play(FadeOut(VGroup(toy, limit, harm)), run_time=.46)
        self.add(backdrop[1], backdrop[2], backdrop[3])
        self.play(FadeIn(model), FadeIn(learner), FadeIn(rails), run_time=.72)
        self.at("footwork drill can")
        model_marks = footwork(-2.72, BLUE).scale(.65).set_y(-.15)
        trace_steps(self, model, MODEL_X, BLUE, 3.03, marks=model_marks)
        self.at("without direct rewards")
        self.play(FadeOut(model_marks), run_time=.68)

        self.at("performance follows")
        fill = route_to(6.02)
        self.play(Create(Line(pt(-6.01, -1.89), pt(-5.2, -1.89), color=TEAL, stroke_width=7)),
                  run_time=.90)
        self.at("when attention")
        self.play(gate_change(rails, 0, "open"), run_time=.54)
        self.at("memory")
        self.play(gate_change(rails, 1, "open"), run_time=.54)
        self.at("skill and")
        self.play(gate_change(rails, 2, "open"), run_time=.43)
        self.at("and motivation")
        self.play(gate_change(rails, 3, "open"), run_time=.53)
        self.at("connect within")
        self.play(Create(fill), run_time=.65)
        learner_marks = footwork(2.72, TEAL).scale(.65).set_y(-.15)
        trace_steps(self, learner, LEARNER_X, TEAL, 1.13, facing=-1, marks=learner_marks)
        self.finish()


class S11End(EndCard):
    LINE = "Watching becomes action when attention,\nretention, reproduction, and motivation all hold."
