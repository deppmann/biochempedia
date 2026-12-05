"""Four Gates From Watching to Copying.

BLUE: model and sensory signals. TEAL: learner and stored memory.
GOLD: the behavior. GREEN: helpful outcomes and motivation.
CORAL: distractions and setbacks. GREY: uncopied habits and the bridge.
"""

from bp_parts import *
from bp_style import EndCard


CORAL = RED
DECK = "#313B4C"
TABLETOP = "#414D61"
RAIL = "#546278"
GATE_X = (-3.36, -1.12, 1.12, 3.36)
MODEL_X, LEARNER_X = -5.28, 5.28
LANE = 0.02
FEET = -0.72
PATTERN = (0.26, 0.53, 0.36)
GATES = ("attention", "memory", "ability", "motivation")
PREDICT = "Can eagerness replace details?"


def pt(x, y):
    return np.array([x, y, 0.0])


def panel(x, y, w, h, color, opacity=0.17, stroke=2.5, radius=0.2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_color=color,
        stroke_width=stroke, fill_color=color, fill_opacity=opacity,
    ).move_to(pt(x, y))


def segment(a, b, color, width, opacity=1):
    return Line(a, b, color=color, stroke_width=width, stroke_opacity=opacity).set_cap_style(CapStyleType.ROUND)


def bridge():
    """The tabletop and its support are fixed landmarks in every view."""
    front = panel(0, -1.78, 12.55, 1.38, DECK, 1, stroke=0, radius=0.22)
    face = panel(0, -1.79, 12.08, 0.90, "#3A4658", 1, stroke=0, radius=0.14)
    deck = Polygon(pt(-6.15, FEET), pt(6.15, FEET), pt(6.34, -1.18),
                   pt(-6.34, -1.18), stroke_width=0, fill_color=TABLETOP, fill_opacity=1)
    rim = segment(pt(-6.23, -1.21), pt(6.23, -1.21), RAIL, 3)
    return VGroup(front, face, deck, rim)


def figure(x, color, face=1, scale=1, base=FEET):
    """A seated profile, with a separate arm for demonstration or copying."""
    def h(dx, dy):
        return pt(x + face * scale * dx, base + scale * dy)

    torso = panel(0, 0, 1.08 * scale, 1.37 * scale, color, 0.60, radius=0.31 * scale)
    torso.move_to(h(-0.10, 0.73))
    neck = segment(h(-0.05, 1.25), h(-0.05, 1.68), color, 12 * scale)
    head = Circle(radius=0.46 * scale, stroke_color=color, stroke_width=2.6,
                  fill_color=color, fill_opacity=0.67).move_to(h(0, 1.97))
    nose = Polygon(h(0.37, 2.04), h(0.52, 1.86), h(0.34, 1.81),
                   stroke_width=0, fill_color=color, fill_opacity=0.84)
    eye = Dot(h(0.24, 2.05), radius=0.037 * scale, color=BG)
    ear = Arc(radius=0.106 * scale, start_angle=-PI / 2, angle=PI,
              arc_center=h(-0.17, 1.96), color=BG, stroke_width=1.6)
    arm = VMobject(color=color, stroke_width=12 * scale).set_points_as_corners(
        [h(0.06, 1.02), h(0.31, 0.53), h(0.63, 0.37)]
    ).set_cap_style(CapStyleType.ROUND)
    hand = Dot(h(0.63, 0.37), radius=0.10 * scale, color=color)
    pencil = segment(h(0.60, 0.38), h(1.06, 0.13), GOLD, 5 * scale)
    tip = Dot(h(1.06, 0.13), radius=0.035 * scale, color=GOLD)
    g = VGroup(neck, torso, head, nose, eye, ear, arm, hand)
    g.head, g.eye, g.ear = head, eye, ear
    g.held = VGroup(pencil, tip)
    g.pivot = h(0.63, 0.37)
    g.facing = face
    return g


def marks(x, y=LANE, missing=(), color=GOLD, scale=1, slots=False):
    """The same short–long–medium pattern carries across the film."""
    group = VGroup()
    for i, height in enumerate(PATTERN):
        cx = x + (i - 1) * 0.26 * scale
        if i in missing:
            if slots:
                group.add(panel(cx, y + height * scale / 2, 0.125 * scale, height * scale,
                                CORAL, 0, stroke=1.8, radius=0.045 * scale))
        else:
            group.add(panel(cx, y + height * scale / 2, 0.125 * scale, height * scale,
                            color, 1, stroke=0, radius=0.055 * scale))
    return group


def signal_packet(x, y):
    """An enlarged visualization of the sound pattern in transit."""
    glow = panel(x, y + 0.36, 1.36, 1.02, GOLD, 0.64, stroke=3.0, radius=0.25)
    return VGroup(glow, marks(x, y, color=BG, scale=1.27))


def move_marks(pattern, x, run_time):
    return pattern.animate(run_time=run_time, rate_func=linear).set_x(x)


def tap(pencil, person, seconds, delay=0):
    """The pencil tips strike on a shared beat, with a delay for each classmate."""
    rest = pencil.copy()

    def stroke(mob, alpha):
        t = max(0, alpha * seconds - delay)
        angle = person.facing * 0.35 * max(0, np.sin(TAU * t / 0.86)) ** 5
        mob.become(rest.copy().rotate(-angle, about_point=person.pivot))

    return UpdateFromAlphaFunc(pencil, stroke, run_time=seconds, rate_func=linear)


def lunchroom(crowd=False):
    model = figure(MODEL_X, BLUE)
    xs = (1.45, 3.36, LEARNER_X) if crowd else (LEARNER_X,)
    learners = VGroup(*(figure(x, TEAL, face=-1) for x in xs))
    pencils = VGroup(model.held, *(learner.held for learner in learners))
    return bridge(), model, learners, pencils


def spread(scene, model, learners, pencils, seconds):
    """Repeat the model's visible beat as it passes from person to person."""
    train = VGroup(*(signal_packet(-4.06, -0.27) for _ in range(3)))

    def propagate(group, alpha):
        for i, pattern in enumerate(group):
            position = np.clip((alpha - i * 0.17) / 0.66, 0, 1)
            pattern.set_x(-4.03 + 8.13 * position)
            opacity = min(1, 9 * position, 11 * (1 - position))
            pattern[0].set_fill(opacity=0.75 * opacity).set_stroke(opacity=opacity)
            pattern[1].set_fill(opacity=opacity)

    actions = [tap(pencil, person, seconds, delay=i * 0.30)
               for i, (pencil, person) in enumerate(zip(pencils, [model, *learners]))]
    scene.play(UpdateFromAlphaFunc(train, propagate, rate_func=linear), *actions, run_time=seconds)
    scene.remove(train)


def habit(x, y, kind):
    """Three unrelated motions, pictured dimly when they go uncopied."""
    if kind == 0:
        return Arc(radius=0.29, start_angle=0.2, angle=1.5 * PI, arc_center=pt(x, y),
                   color=GREY, stroke_width=3.5, stroke_opacity=0.48)
    if kind == 1:
        return VGroup(*(segment(pt(x + i * 0.16, y - 0.18), pt(x + i * 0.16, y + 0.18), GREY, 4, 0.48)
                        for i in (-1, 0, 1)))
    return Polygon(pt(x - 0.27, y - 0.10), pt(x, y + 0.22), pt(x + 0.27, y - 0.10),
                   stroke_color=GREY, stroke_width=3, stroke_opacity=0.48, fill_opacity=0)


def uncopied():
    icons = VGroup()
    for i, x in enumerate((-3.05, -1.69, -0.33)):
        mark = habit(x, 1.60, i).scale(1.38)
        back = panel(x, 1.60, 1.08, 0.91, GREY, 0.36, stroke=0, radius=0.19)
        icons.add(VGroup(back, mark))
    return icons


def reject_habits(icons):
    """Uncopied motions pass behind the beat and recede."""
    return icons.animate.shift(RIGHT * 0.68).set_fill(opacity=0.13).set_stroke(opacity=0.24)


def trophy():
    body = Polygon(pt(-0.48, 0.15), pt(0.48, 0.15), pt(0.32, -0.21), pt(0.13, -0.37),
                   pt(-0.13, -0.37), pt(-0.32, -0.21), stroke_color=GREY,
                   fill_color=GREY, fill_opacity=0.38, stroke_width=2.8)
    left = Arc(radius=0.19, start_angle=PI / 2, angle=PI, arc_center=pt(-0.43, -0.02), color=GREY)
    right = Arc(radius=0.19, start_angle=-PI / 2, angle=PI, arc_center=pt(0.43, -0.02), color=GREY)
    return VGroup(left, right, body, segment(pt(0, -0.35), pt(0, -0.58), GREY, 7),
                  segment(pt(-0.28, -0.59), pt(0.28, -0.59), GREY, 7))


def model_screen():
    return VGroup(panel(MODEL_X, 0.43, 2.12, 3.02, BLUE, 0.23),
                  segment(pt(MODEL_X - 0.44, -0.97), pt(MODEL_X + 0.44, -0.97), BLUE, 4))


def arch(x, color=TEAL, opacity=0.6):
    """Two uprights and a semicircular lintel leave a clear lane for the beat."""
    r = 0.87
    path = VMobject(stroke_color=color, stroke_width=20, stroke_opacity=opacity)
    path.start_new_path(pt(x - r, FEET))
    path.add_line_to(pt(x - r, 1.05))
    path.append_points(Arc(radius=r, start_angle=PI, angle=-PI, arc_center=pt(x, 1.05)).points)
    path.add_line_to(pt(x + r, FEET))
    return path.set_cap_style(CapStyleType.ROUND)


def gate_light(x, color=TEAL, strength=0.45):
    face = arch(x, color, opacity=0)
    face.close_path()
    return face.set_fill(color, opacity=strength)


def gate_label(i):
    return T(GATES[i], 29, TEXT, weight=MEDIUM).move_to(pt(GATE_X[i], -1.76))


def action_pad():
    g = panel(LEARNER_X, -0.16, 1.76, 1.01, TEAL, 0.23)
    return g


def gate_world():
    return bridge(), figure(MODEL_X, BLUE), VGroup(*(arch(x) for x in GATE_X)), action_pad()


def memory(x, y, scale=1, missing=(), stored=True):
    """An enclosed pattern. Empty places stay in position when cues are missed."""
    box = panel(x, y, 1.56 * scale, 1.10 * scale, TEAL, 0.31, radius=0.30 * scale)
    bars = marks(x, y - 0.27 * scale, missing, scale=scale, slots=True)
    return VGroup(box, bars) if stored else box


def close_learner():
    return figure(4.72, TEAL, face=-1, scale=1.37)


def sensory_world():
    pupil = close_learner()
    chamber = memory(1.44, 1.14, 1.66, stored=False)
    bars = marks(1.44, 0.69, scale=1.66)
    name = place_label(T("memory", 32, TEAL, weight=MEDIUM), chamber, dirs=(UP,), buff=0.25)
    return pupil, chamber, bars, name


def cloud(x, y):
    lobes = VGroup(*(Circle(radius=r, stroke_width=0, fill_color=CORAL, fill_opacity=0.64)
                     .move_to(pt(x + dx, y + dy)) for dx, dy, r in
                     ((-0.42, 0, 0.27), (-0.17, 0.16, 0.35), (0.18, 0.13, 0.32), (0.41, -0.02, 0.27))))
    return lobes


def distraction():
    return cloud(GATE_X[0] + 0.10, 0.88).scale(1.24)


def clock(center, radius):
    ring = Circle(radius=radius, color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.27).move_to(center)
    ticks = VGroup(*(segment(center + (radius - 0.10) * rotate_vector(UP, i * PI / 2),
                          center + (radius - 0.03) * rotate_vector(UP, i * PI / 2), TEAL, 2)
                     for i in range(4)))
    hand = segment(center, center + UP * radius * 0.66, TEXT, 3.2)
    return VGroup(ring, ticks), hand


def gesture(x, y, supple=False):
    color = TEAL if supple else CORAL
    palm = panel(x - 0.14, y - 0.11, 0.40, 0.52, color, 1.0, stroke=0, radius=0.16)
    wrist = segment(pt(x - 0.36, y - 0.48), pt(x - 0.15, y - 0.22), color, 12)
    fingers = VGroup(*(segment(pt(x - 0.27 + i * 0.12, y + 0.06),
                               pt(x - 0.16 + i * 0.16, y + h), color, 6)
                      for i, h in enumerate((0.36, 0.47, 0.44, 0.33))))
    thumb = segment(pt(x + 0.06, y - 0.20), pt(x + 0.20, y - 0.08), color, 7)
    return VGroup(wrist, fingers, thumb, palm)


def motivation(level, x=GATE_X[3], y=0.22, radius=0.83):
    # The needle is qualitative. There is no measured motivation score.
    gauge = dial(level, pt(x, y), radius=radius, color=GREEN, fmt="", size=30)
    fill = always_redraw(lambda: Sector(
        radius=radius * 0.94, start_angle=PI, angle=-PI * level.get_value(),
        arc_center=pt(x, y), fill_color=GREEN, fill_opacity=0.66, stroke_width=0,
    ))
    return VGroup(fill, gauge)


def juggling_markers():
    return VGroup(*(segment(pt(x - 0.14, y - 0.24), pt(x + 0.14, y + 0.24), GOLD, 14)
                    for x, y in ((-5.92, 2.02), (-5.18, 2.51), (-4.59, 1.86))))


def juggle(markers):
    rests = [m.copy() for m in markers]

    def flight(group, alpha):
        for i, m in enumerate(group):
            # Each marker follows a short ballistic-looking toss before the held pose.
            start = rests[i].get_center()
            span = 0.76 * (-1 if i == 1 else 1)
            arc = 4 * alpha * (1 - alpha)
            m.become(rests[i].copy().rotate(arc * (1.3 + 0.25 * i))
                     .move_to(start + pt(span * np.sin(TAU * alpha), (0.32 + i * 0.05) * arc)))

    return UpdateFromAlphaFunc(markers, flight, rate_func=linear)


def predict_stage(level):
    deck, model, gates, _ = gate_world()
    learners = figure(LEARNER_X, TEAL, face=-1)
    labels = VGroup(gate_label(0), gate_label(3))
    return (deck, model, gates[0], gates[3], learners, labels, juggling_markers(),
            distraction(), motivation(level), T("split focus", 29, CORAL).move_to(pt(GATE_X[0], 2.25)))


def predict_question():
    card = question_card(PREDICT, y=3.23, size=39, color=TEXT, max_w=10.1)
    plate = panel(-0.50, 3.23, 8.10, 0.89, GOLD, 0.34, stroke=2.7, radius=0.22)
    return VGroup(plate, card)


def motion_arc(start, end, color, angle=-0.38):
    """A broad schematic signal, visible along its path as it travels."""
    return ArcBetweenPoints(start, end, angle=angle, color=color, stroke_width=45)


def praise_icon(x, y):
    rays = VGroup(*(segment(pt(x, y) + 0.34 * rotate_vector(RIGHT, i * TAU / 8),
                            pt(x, y) + 0.51 * rotate_vector(RIGHT, i * TAU / 8), GREEN, 3.2)
                    for i in range(8)))
    check = VMobject(color=GREEN, stroke_width=7).set_points_as_corners(
        [pt(x - 0.16, y), pt(x - 0.035, y - 0.12), pt(x + 0.19, y + 0.15)]
    ).set_cap_style(CapStyleType.ROUND)
    return VGroup(rays, check)


def penalty_icon(x, y):
    circle = Circle(radius=0.37, color=CORAL, stroke_width=3.6, fill_color=CORAL, fill_opacity=0.18)
    circle.move_to(pt(x, y))
    return VGroup(circle, segment(pt(x - 0.13, y), pt(x + 0.13, y), CORAL, 6))


def notebook(x, y):
    cover = panel(x, y, 0.71, 0.91, GOLD, 0.78, stroke=2.5, radius=0.10)
    spine = segment(pt(x - 0.19, y - 0.33), pt(x - 0.19, y + 0.33), BG, 2.5, 0.65)
    rules = VGroup(*(segment(pt(x - 0.02, y + dy), pt(x + 0.21, y + dy), BG, 2, 0.65)
                     for dy in (0.12, -0.03, -0.18)))
    return VGroup(cover, spine, rules)


def heart(x, y):
    shape = VMobject(fill_color=GREEN, fill_opacity=0.85, stroke_width=0)
    shape.start_new_path(pt(x, y - 0.18))
    shape.add_cubic_bezier_curve_to(pt(x - 0.56, y + 0.17), pt(x - 0.20, y + 0.47), pt(x, y + 0.18))
    shape.add_cubic_bezier_curve_to(pt(x + 0.20, y + 0.47), pt(x + 0.56, y + 0.17), pt(x, y - 0.18))
    return shape


def scissors(x, y):
    loops = VGroup(*(Circle(radius=0.13, color=CORAL, stroke_width=3).move_to(pt(x + dx, y - 0.19))
                     for dx in (-0.18, 0.18)))
    blades = VGroup(segment(pt(x - 0.12, y - 0.08), pt(x + 0.22, y + 0.27), CORAL, 4),
                    segment(pt(x + 0.12, y - 0.08), pt(x - 0.22, y + 0.27), CORAL, 4))
    return VGroup(loops, blades)


class S00Hook(SpokenScene):
    def construct(self):
        deck, model, learners, pencils = lunchroom(crowd=True)
        question = question_card("Why did it spread?", y=3.03, size=48)
        self.add(deck, model, learners, pencils, question, scope_tag(size=28))
        self.at("by friday")
        spread(self, model, learners, pencils, 6.48)
        self.at("nobody handed out")
        cup = trophy().scale(1.42).move_to(pt(-0.88, 1.22))
        slash = segment(pt(-1.62, 0.43), pt(-0.13, 1.98), CORAL, 10)
        self.play(GrowFromCenter(cup), run_time=0.73)
        self.play(Create(slash), run_time=0.57)
        self.play(FadeOut(VGroup(cup, slash)), run_time=0.53)
        spread(self, model, learners, pencils, 1.74)
        self.at("why did that beat")
        habits = uncopied()
        self.play(FadeIn(habits, shift=RIGHT * 0.45), run_time=0.61)
        self.at("other habits")
        self.play(reject_habits(habits), run_time=1.04)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Learning by Watching Others"
    TITLE = "Four Gates From Watching to Copying"

    def construct(self):
        deck, model, learners, pencils = lunchroom(crowd=True)
        title = T(self.TITLE, 46, TEXT, font=TITLE_FONT).move_to(pt(0, 3.15))
        lesson = T(self.LESSON, 28, BLUE).move_to(pt(0, 2.51))
        habits = uncopied().shift(RIGHT * 0.68).set_fill(opacity=0.13).set_stroke(opacity=0.24)
        self.add(deck, model, learners, pencils, habits, title, lesson, scope_tag(size=28))
        spread(self, model, learners, pencils, 2)


class S02ObsLearning(SpokenScene):
    def construct(self):
        deck, model, learners, pencils = lunchroom()
        learner = learners[0]
        self.add(deck, model, learner, pencils, scope_tag(size=28))
        self.at("that lunchroom beat")
        spread(self, model, learners, pencils, 2.90)
        self.at("direct rewards")
        cup = trophy().scale(1.67).move_to(pt(-0.4, 1.17))
        strike = segment(pt(-1.26, 0.28), pt(0.45, 2.06), CORAL, 9)
        self.play(FadeIn(cup), run_time=0.46)
        self.play(Create(strike), run_time=0.45)
        self.play(FadeOut(VGroup(cup, strike)), run_time=0.70)
        self.at("observational learning")
        idea = caption("Observational learning", 39, TEXT)
        self.play(FadeIn(idea), run_time=0.56)
        self.at("picking up a behavior")
        spread(self, model, learners, pencils, 3.05)
        self.at("the person you watch")
        labels = VGroup(
            T("model", 31, BLUE, weight=MEDIUM).move_to(pt(MODEL_X, -1.77)),
            T("learner", 31, TEAL, weight=MEDIUM).move_to(pt(LEARNER_X, -1.77)),
        )
        self.play(FadeIn(labels), run_time=0.68)
        self.at("live or on screen")
        screen = model_screen()
        self.play(GrowFromCenter(screen), run_time=1.52)
        self.at("these habits")
        spread(self, model, learners, pencils, 3.48)
        self.finish()


class S03SensoryToMemory(SpokenScene):
    def construct(self):
        deck, model, learners, pencils = lunchroom()
        pupil, chamber, bars, name = sensory_world()
        source = model_screen()
        self.add(deck, model, learners[0], pencils, source, scope_tag(size=28))
        self.at("how does simply watching")
        self.play(ReplacementTransform(learners[0], pupil), FadeOut(pencils[1]), run_time=2.22)
        self.at("detectors called receptors")
        eye = Circle(radius=0.21, color=BLUE, stroke_width=7).move_to(pupil.eye)
        ear = Circle(radius=0.23, color=BLUE, stroke_width=7).move_to(pupil.ear)
        self.play(Create(eye), Create(ear), run_time=1.1)
        self.at("in your eyes")
        sight = motion_arc(pt(-4.68, 1.48), eye.get_center(), BLUE, angle=-0.25)
        sound = motion_arc(pt(-4.30, -0.36), ear.get_center(), GOLD, angle=0.46)
        self.play(ShowPassingFlash(sight, time_width=0.40), run_time=2.05)
        self.at("sights and sounds")
        self.play(ShowPassingFlash(sound, time_width=0.40), run_time=2.12)
        self.at("they send nerve messages")
        nerve = ArcBetweenPoints(eye.get_center(), chamber.get_right(), angle=-0.56, color=BLUE, stroke_width=5)
        second = ArcBetweenPoints(ear.get_center(), chamber.get_top() + RIGHT * 0.54,
                                  angle=0.50, color=BLUE, stroke_width=5)
        self.play(GrowFromCenter(chamber), Create(nerve), Create(second), run_time=0.73)
        self.play(ShowPassingFlash(nerve.copy().set_stroke(width=36), time_width=0.54),
                  ShowPassingFlash(second.copy().set_stroke(width=36), time_width=0.54), run_time=1.37)
        self.play(FadeOut(VGroup(eye, ear, nerve, second)), run_time=0.40)
        self.at("your brain can store")
        self.play(LaggedStart(*(GrowFromEdge(b, DOWN) for b in bars), lag_ratio=0.40), run_time=1.56)
        self.at("in memory before")
        self.play(FadeIn(name), chamber.animate.set_fill(TEAL, opacity=0.80), run_time=0.55)
        self.finish()


class S04FourGatesAndIdea(SpokenScene):
    def construct(self):
        deck, model, gates, pad = gate_world()
        pupil, chamber, stored, name = sensory_world()
        screen = model_screen()
        chamber.set_fill(TEAL, opacity=0.80)
        self.add(deck, model, model.held, screen, pupil, chamber, stored, name, scope_tag(size=28))
        self.at("yet storing a move")
        self.play(FadeOut(name), chamber.animate.set_fill(TEAL, opacity=0.41), run_time=0.53)
        self.at("same as doing it")
        self.play(FadeOut(VGroup(pupil, chamber, screen, model.held)),
                  stored.animate.scale(0.65).move_to(pt(-4.62, 0.28)),
                  FadeIn(pad), run_time=1.57)
        lights = VGroup(*(gate_light(x) for x in GATE_X))
        for i, phrase in enumerate(("yet focus", "memory skill", "skill and", "a reason to try")):
            self.at(phrase)
            self.play(GrowFromEdge(gates[i], DOWN), GrowFromEdge(lights[i], DOWN), run_time=0.53)
        self.at("four gates stand")
        stored.set_z_index(2)
        packet = signal_packet(GATE_X[0], -0.17).set_z_index(2)
        self.play(ReplacementTransform(stored, packet, rate_func=linear), FadeOut(lights), run_time=0.55)
        self.play(move_marks(packet, LEARNER_X, 2.08))
        self.at("each gate matters")
        self.play(FadeOut(packet), pad.animate.set_fill(TEAL, opacity=0.55), run_time=0.64)
        self.finish()


class S05Gates1To3(SpokenScene):
    def construct(self):
        deck, model, gates, pad = gate_world()
        self.add(deck, model, gates, pad, scope_tag(size=28))
        first, second, third = (gate_label(i) for i in range(3))
        beat = marks(-4.68)
        self.at("first attention")
        focused = gate_light(GATE_X[0], strength=0.62)
        self.play(FadeIn(beat), FadeIn(first), GrowFromEdge(focused, DOWN), run_time=0.78)
        self.play(move_marks(beat, GATE_X[0], 1.38))
        self.at("split your focus")
        fog = distraction()
        self.play(FadeIn(fog, shift=LEFT * 0.34),
                  focused.animate.set_fill(CORAL, opacity=0.43), run_time=0.72)
        self.at("may miss details")
        self.play(beat[0].animate.shift(pt(-0.54, 0.31)).set_opacity(0),
                  beat[2].animate.shift(pt(0.23, 0.52)).set_opacity(0), run_time=1.12)
        self.at("copy fewer beats")
        self.play(FadeOut(fog), FadeOut(beat), FadeOut(focused), run_time=0.55)
        clean = marks(GATE_X[0] - 0.55)
        self.play(FadeIn(clean), run_time=0.28)
        self.play(move_marks(clean, GATE_X[1], 1.51))
        self.at("second memory")
        stored = memory(GATE_X[1], 0.29, stored=False)
        clean.set_z_index(2)
        rim, hand = clock(pt(GATE_X[1], 2.57), 0.52)
        self.play(FadeIn(second), GrowFromCenter(stored), GrowFromCenter(rim), FadeIn(hand),
                  clean.animate.set_y(0.02 + max(PATTERN) / 2), run_time=0.74)
        self.at("keep those steps")
        sweep = ValueTracker(0)
        elapsed = always_redraw(lambda: Sector(radius=0.50, start_angle=PI / 2,
                                angle=-max(0.001, sweep.get_value()), arc_center=rim.get_center(),
                                fill_color=TEAL, fill_opacity=0.83, stroke_width=0).set_z_index(1))
        hand.set_z_index(2)
        self.add(elapsed)
        self.play(Rotate(hand, angle=-1.54 * PI, about_point=rim.get_center(), rate_func=linear),
                  sweep.animate(rate_func=linear).set_value(1.54 * PI),
                  stored.animate.set_fill(TEAL, opacity=0.75), run_time=2.87)
        self.at("third your body")
        stiff = gesture(GATE_X[2], 0.92).scale(1.02)
        fast = marks(GATE_X[2])
        self.play(FadeOut(VGroup(rim, hand, elapsed)), GrowFromCenter(stiff), FadeIn(third),
                  FadeIn(fast, shift=RIGHT * 0.37), run_time=0.93)
        self.at("physical ability")
        self.play(Wiggle(fast, scale_value=1.02, rotation_angle=0.17, n_wiggles=2), run_time=0.65)
        self.play(ReplacementTransform(stiff, gesture(GATE_X[2], 0.92, supple=True).scale(1.02)), run_time=0.54)
        next_beat = signal_packet(GATE_X[2] + 0.63, -0.30)
        self.play(ReplacementTransform(fast, next_beat), run_time=0.48)
        self.play(move_marks(next_beat, GATE_X[2] + 1.75, 0.77))
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        level = ValueTracker(0.20)
        deck, model, first, fourth, learner, labels, markers, fog, meter, split = predict_stage(level)
        connecting = VGroup(arch(GATE_X[1]), arch(GATE_X[2]), gate_label(1), gate_label(2))
        self.add(deck, model, first, fourth, learner, labels[0], connecting, scope_tag(size=28))
        self.at("now test how")
        self.play(FadeOut(connecting), run_time=1.28)
        self.at("watch a friend")
        self.play(FadeIn(markers, shift=UP * 0.38), run_time=0.48)
        self.play(juggle(markers), run_time=1.93)
        self.at("a spelling list")
        self.play(FadeIn(fog, shift=LEFT * 0.38), FadeIn(split), run_time=1.08)
        self.at("later you feel eager")
        self.play(FadeIn(meter), run_time=0.76)
        self.play(level.animate.set_value(0.86), run_time=1.72)
        self.at("that's motivation")
        self.play(FadeIn(labels[1]), run_time=0.54)
        self.at("can it make up")
        plate, question = predict_question()
        plate.set_z_index(-1)
        self.play(FadeIn(question), run_time=0.50)
        self.at("step you missed", lead=-1.42)
        self.add(plate)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*predict_stage(ValueTracker(0.86)), predict_question(), scope_tag(size=28))

        # The prediction frame holds exactly as left. Include the static frame
        # in the same layout report as the narrated scenes.
        from layout_check import Checker

        check = Checker(self)
        self.wait(float(os.environ["KX_DURATION"]))
        check.sample()
        check.flush()


class S08Reveal(SpokenScene):
    def construct(self):
        level = ValueTracker(0.86)
        deck, model, first, fourth, learner, labels, markers, fog, meter, split = predict_stage(level)
        self.add(deck, model, first, fourth, learner, labels, markers, fog, meter, split, scope_tag(size=28))
        self.at("an earlier gate")
        blocked = gate_light(GATE_X[0], CORAL, strength=0.53)
        self.play(GrowFromEdge(blocked, UP), run_time=0.56)
        self.bring_to_front(fog)
        incoming = marks(GATE_X[0] - 0.97, -0.15, scale=1.36)
        self.play(FadeIn(incoming), run_time=0.48)
        self.play(move_marks(incoming, GATE_X[0], 1.37))
        self.at("if split focus")
        lost = incoming[1]
        survivors = VGroup(incoming[0], incoming[2]).set_z_index(2)
        self.play(lost.animate.shift(pt(-0.98, 0.43)).scale(1.37).set_color(CORAL),
                  survivors.animate.shift(RIGHT * 0.95),
                  blocked.animate.set_fill(CORAL, opacity=0.89), run_time=0.73)
        self.play(blocked.animate.set_fill(CORAL, opacity=0.32), run_time=0.75)
        self.at("never reaches memory")
        second = arch(GATE_X[1])
        chamber = memory(GATE_X[1], 0.29, missing=(1,), stored=False)
        gap = marks(GATE_X[1], missing=(1,), slots=True)[1].set_z_index(2)
        self.play(FadeOut(lost), FadeIn(second), GrowFromCenter(chamber), FadeIn(gate_label(1)), run_time=0.56)
        self.play(survivors.animate.scale(1 / 1.36).move_to(marks(GATE_X[1], missing=(1,))),
                  FadeIn(gap), run_time=1.04)
        self.at("high motivation at the end")
        third = arch(GATE_X[2])
        self.play(FadeIn(third), FadeIn(gate_label(2)), FadeOut(VGroup(markers, split)), run_time=0.64)
        copy_pattern = marks(GATE_X[1], missing=(1,)).set_z_index(2)
        carried = gate_light(GATE_X[3], GREEN, strength=0.36)
        self.add(copy_pattern)
        self.play(move_marks(copy_pattern, GATE_X[3], 2.22), FadeIn(carried))
        self.at("your brain never stored")
        pad = action_pad()
        pad.set_fill(TEAL, opacity=0.53)
        pad_pattern = marks(LEARNER_X, -0.42, missing=(1,), slots=True)
        self.play(FadeOut(learner), GrowFromCenter(pad), FadeOut(carried),
                  copy_pattern.animate(run_time=1.27, rate_func=linear).move_to(pad_pattern))
        final_gap = pad_pattern[1].set_z_index(2)
        self.play(FadeIn(final_gap), run_time=0.40)
        self.at("each gate can stop")
        self.play(blocked.animate.set_fill(CORAL, opacity=0.80),
                  fog.animate.set_fill(CORAL, opacity=0.91), first.animate.set_stroke(CORAL, opacity=0.88),
                  run_time=1.13)
        self.finish()


class S09Vicarious(SpokenScene):
    def construct(self):
        deck, model, gates, _ = gate_world()
        level = ValueTracker(0.46)
        chamber = memory(GATE_X[1], 0.29, scale=1.72)
        meter = motivation(level, GATE_X[3], 0.18, radius=1.28)
        big_gate = arch(GATE_X[3], GREEN, opacity=0.39)
        big_gate.scale(1.48, about_point=pt(GATE_X[3], FEET))
        self.add(deck, model, gates[3], chamber, scope_tag(size=28))
        self.at("back to the fourth")
        self.play(Transform(gates[3], big_gate), run_time=0.83)
        self.at("fourth gate", lead=-0.26)
        self.play(FadeIn(meter), FadeIn(gate_label(3)), run_time=0.75)
        self.at("vicarious means")
        seen = motion_arc(pt(-4.78, 1.35), pt(2.34, 1.67), BLUE)
        self.play(ShowPassingFlash(seen, time_width=0.55), run_time=3.75)
        self.at("seeing a model earn")
        praise = praise_icon(-3.60, 1.55).scale(1.93)
        self.play(GrowFromCenter(praise), run_time=0.83)
        green_path = motion_arc(praise.get_center(), pt(2.86, 1.73), GREEN, angle=-0.49)
        self.at("can push motivation")
        self.play(ShowPassingFlash(green_path, time_width=0.57),
                  level.animate.set_value(0.86), run_time=2.44)
        self.at("vicarious reinforcement")
        reinforce = caption("Vicarious reinforcement", 32, GREEN)
        self.play(FadeIn(reinforce), run_time=0.60)
        self.at("seeing a model face")
        self.play(FadeOut(VGroup(reinforce, praise)), run_time=0.45)
        penalty = penalty_icon(-3.60, 1.55).scale(1.79)
        self.play(GrowFromCenter(penalty), run_time=0.73)
        self.at("pull it down")
        coral_path = motion_arc(penalty.get_center(), pt(2.86, 1.73), CORAL, angle=-0.49)
        self.play(ShowPassingFlash(coral_path, time_width=0.57),
                  level.animate.set_value(0.19), run_time=1.72)
        self.at("vicarious punishment")
        self.play(FadeIn(caption("Vicarious punishment", 32, CORAL)), run_time=0.68)
        self.finish()


class S10ProsocialAndScreens(SpokenScene):
    def construct(self):
        deck = bridge()
        model = figure(-3.77, BLUE, scale=1.28)
        student = figure(-0.86, TEAL, face=-1, scale=1.2)
        watcher = figure(4.32, TEAL, face=-1, scale=1.11)
        book = notebook(-2.78, -0.27).scale(1.24).rotate(-0.35)
        self.add(deck, model, student, watcher, book, scope_tag(size=28))
        self.at("seeing someone thanked")
        lift = ArcBetweenPoints(book.get_center(), pt(-1.72, 0.27), angle=-0.95)
        self.play(MoveAlongPath(book, lift), run_time=1.58)
        thank = praise_icon(-0.89, 2.95).scale(1.15)
        self.play(GrowFromCenter(thank), run_time=0.65)
        self.at("encourage others to help")
        seen = motion_arc(thank.get_center(), pt(3.97, 1.47), GREEN, angle=-0.28)
        self.play(ShowPassingFlash(seen, time_width=0.62), run_time=2.37)
        self.at("that return is prosocial")
        prosocial = caption("Prosocial behavior", 34, GREEN)
        self.play(FadeIn(prosocial), run_time=0.65)
        self.at("feeds grab attention")
        phone = panel(-3.77, 0.88, 2.55, 4.06, BLUE, 0.25, stroke=4, radius=0.25)
        speaker = segment(pt(-4.06, 2.66), pt(-3.47, 2.66), BLUE, 4)
        self.play(FadeOut(VGroup(student, book, thank, prosocial)), GrowFromCenter(phone), Create(speaker), run_time=1.17)
        self.at("clips often show likes")
        likes = VGroup(heart(-1.75, 0.55).scale(1.53),
                       heart(-0.86, 1.41).scale(1.68), heart(-1.98, 1.78).scale(1.60))
        self.play(LaggedStart(*(FadeIn(like, shift=UP * 0.45) for like in likes), lag_ratio=0.26), run_time=1.10)
        self.at("cut downsides")
        downside = boxed_label("cut downside", CORAL, size=31, pad=0.32, fill_opacity=0.58).move_to(pt(1.18, 0.33))
        downside.label.set_color(TEXT)
        cut = scissors(0.1, 1.37).scale(1.30)
        self.play(FadeIn(downside), FadeIn(cut, shift=DOWN * 0.2), run_time=0.54)
        self.play(cut.animate.shift(pt(1.02, -0.13)), run_time=0.62)
        self.at("before copying a peer")
        self.play(FadeOut(downside, shift=DOWN * 0.67), FadeOut(cut), run_time=0.58)
        highlight = motion_arc(pt(-2.14, 1.63), pt(3.85, 1.57), BLUE, angle=-0.30)
        self.play(ShowPassingFlash(highlight, time_width=0.51), run_time=2.88)
        self.at("ask if the move")
        safe = question_card("Is it safe?", y=2.98, size=43)
        self.play(FadeOut(likes), FadeIn(safe), run_time=0.77)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        deck, model, learners, pencils = lunchroom()
        learner = learners[0]
        arches = VGroup(*(arch(x) for x in GATE_X))
        labels = VGroup(*(gate_label(i) for i in range(4)))
        self.add(deck, model, learner, pencils, scope_tag(size=28))
        self.at("that solves the lunchroom")
        spread(self, model, learners, pencils, 2.48)
        self.at("your brain can store")
        chamber = memory(GATE_X[1], 1.13, stored=False)
        stored = marks(GATE_X[1], 0.86)
        self.play(GrowFromCenter(chamber), run_time=0.55)
        self.play(LaggedStart(*(GrowFromEdge(b, DOWN) for b in stored), lag_ratio=0.30),
                  chamber.animate.set_fill(TEAL, opacity=0.65), run_time=1.47)
        self.at("your foregates steer")
        self.play(FadeOut(VGroup(chamber, stored)), FadeIn(arches), FadeIn(labels), run_time=0.67)
        blocked = VGroup(habit(-3.83, 0.88, 0), habit(-1.62, 0.88, 1), habit(0.62, 0.88, 2))
        bars = VGroup(*(segment(pt(x, 0.55), pt(x, 1.12), GREY, 5, 0.62) for x in GATE_X[:3]))
        self.add(blocked, bars)
        beat = signal_packet(-4.22, -0.31)
        self.play(move_marks(beat, 4.35, 2.26))
        self.at("how can scientists test")
        view = RoundedRectangle(width=12.18, height=3.78, corner_radius=0.24,
                                stroke_color=BLUE, stroke_width=8, stroke_opacity=0.82)
        view.move_to(pt(0, 0.47))
        self.play(Create(view), tap(pencils[1], learner, 2.62), FadeOut(beat), run_time=2.62)
        self.finish()


class S12End(EndCard):
    LINE = "Watching can teach without direct rewards, but copying takes four steps."
