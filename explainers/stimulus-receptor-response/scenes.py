"""Stimulus to Signal, drawn as one stick figure whose own lines carry messages.

Color map: white figure and clock, gold sound, orange force, yellow light,
green chemicals, teal receptors, blue messages, purple brain, red muscle.
"""

from bp_parts import *
from bp_style import EndCard, SpokenScene, TitleCard

ORANGE = "#FF9D62"
PURPLE = "#A888E0"
FIELD = "#29303C"
RAIL = "#536379"
INK = "#171E29"
CLOCK_AT = (4.82, 2.12)
CLOCK_STOP = 0.79
FIGURE_SCALE = 1.17
HEAD_RADIUS = 0.65 * FIGURE_SCALE
ELBOW_QUESTION = "Where would a receptor have to be?"


def point(xy):
    return np.array([*xy, 0.0])


def stage_point(xy):
    return FIGURE_SCALE * point(xy) + point((1.0, -0.25))


def label(words, xy, color=TEXT, size=32):
    return T(words, size, color, weight=SEMIBOLD).move_to(point(xy))


def stroke(a, b, color=TEXT, width=7):
    return Line(a, b, stroke_width=width, color=color)


def landscape():
    field = RoundedRectangle(width=13.52, height=6.84, corner_radius=0.25,
                             stroke_color=RAIL, stroke_width=1.5,
                             fill_color=FIELD, fill_opacity=1).move_to(DOWN * 0.33)
    return VGroup(field, scope_tag(size=28, color=TEXT))


def track():
    ground = stroke(stage_point((-6.10, -2.61)), stage_point((1.00, -2.61)), RAIL, 2)
    wedges = [
        Polygon(stage_point((x - 0.55, -2.61)), stage_point((x + 0.27, -2.61)),
                stage_point((x - 0.21, -1.99)), stroke_color=TEXT,
                stroke_width=2.4, fill_color=RAIL, fill_opacity=1)
        for x in (-5.15, -3.18)
    ]
    return VGroup(ground, *wedges)


CROUCH = {
    "head": (-0.43, 1.79), "shoulder": (-1.02, 0.86), "hip": (-3.39, 0.03),
    "elbow_far": (-1.06, -1.28), "tip_far": (-0.53, -2.60),
    "elbow": (0.04, -1.03), "tip": (0.54, -2.60),
    "knee_far": (-2.05, -1.05), "foot_far": (-3.17, -2.35),
    "knee": (-3.63, -1.40), "foot": (-5.09, -2.37),
}
STANDING = {
    "head": (-2.12, 2.03), "shoulder": (-2.12, 1.25), "hip": (-2.12, -0.56),
    "elbow_far": (-3.35, 0.06), "tip_far": (-4.20, -1.15),
    "elbow": (-0.39, 0.08), "tip": (0.98, -0.69),
    "knee_far": (-2.95, -1.68), "foot_far": (-3.42, -2.83),
    "knee": (-1.34, -1.66), "foot": (-0.87, -2.83),
}
PUSH = {
    **CROUCH, "head": (-0.14, 1.99), "shoulder": (-0.72, 1.08),
    "hip": (-2.86, 0.45), "elbow": (0.14, -0.94), "elbow_far": (-0.95, -1.15),
    "knee": (-3.84, -0.97), "foot": (-5.05, -2.41), "knee_far": (-1.62, -0.91),
}
ARM_OPEN = np.arctan2(-0.77, 1.37)
UPPER_ARM = point(STANDING["shoulder"]) - point(STANDING["elbow"])
ARM_BENT = angle_of_vector(UPPER_ARM) - 0.21
GUN_MUZZLE = stage_point((-5.36, 1.73))


class Figure:
    """Shared joint positions also drive the pulse paths and the red thigh oval."""

    def __init__(self, upright=0, push=0, bend=0):
        self.upright = ValueTracker(upright)
        self.push = ValueTracker(push)
        self.bend = ValueTracker(bend)
        self.x = ValueTracker(0)
        self.age = 0
        self.breath = ValueTracker(1)
        self.art = self.draw()

    def positions(self):
        up, push, bend = (t.get_value() for t in (self.upright, self.push, self.bend))
        joints = {name: interpolate(interpolate(point(xy), point(PUSH[name]), push),
                                     point(STANDING[name]), up) for name, xy in CROUCH.items()}
        angle = interpolate(ARM_OPEN, ARM_BENT, bend)
        tip = point(STANDING["elbow"]) + 1.57 * np.array([np.cos(angle), np.sin(angle), 0])
        joints["tip"] = interpolate(joints["tip"], tip, up)
        breath = 0.10 * self.breath.get_value() * np.sin(1.9 * self.age)
        for name, joint in joints.items():
            if name in ("head", "shoulder", "hip", "elbow", "elbow_far"):
                joint[1] += breath
            elif name == "tip":
                joint[1] += breath * up
        joints = {name: stage_point(joint[:2]) + RIGHT * self.x.get_value()
                  for name, joint in joints.items()}
        joints["brain"] = joints["head"] + UP * 0.39
        joints["ear"] = joints["head"] + LEFT * (0.32 * HEAD_RADIUS)
        joints["eye"] = joints["head"] + RIGHT * HEAD_RADIUS
        joints["neck"] = joints["head"] + DOWN * HEAD_RADIUS
        joints["blood"] = interpolate(joints["hip"], joints["shoulder"], 0.42)
        joints["muscle"] = interpolate(joints["hip"], joints["knee"], 0.47)
        return joints

    def draw(self):
        j = self.positions()
        paths = (
            ("shoulder", "elbow_far", "tip_far"), ("hip", "knee_far", "foot_far"),
            ("shoulder", "elbow", "tip"), ("hip", "knee", "foot"),
            ("hip", "shoulder", "neck"),
        )
        limbs = [stroke(j[a], j[b], width=8)
                 for route in paths for a, b in zip(route, route[1:])]
        dots = [Dot(j[k], radius=0.086, color=TEXT)
                for k in ("hip", "shoulder", "knee", "knee_far", "elbow", "elbow_far")]
        head = Circle(HEAD_RADIUS, color=TEXT, stroke_width=5).move_to(j["head"])
        brain = RoundedRectangle(width=1.09, height=0.42, corner_radius=0.20,
                                 stroke_width=0, fill_color=PURPLE, fill_opacity=1).move_to(j["brain"])
        return VGroup(*limbs, *dots, head, brain)

    def move(self):
        def breathe(mob, dt):
            self.age += dt
            mob.become(self.draw())
        self.art.add_updater(breathe)
        return self.art

    def receptor(self, joint):
        return always_redraw(lambda: Dot(self.positions()[joint], radius=0.13, color=TEAL))

    def ear_marker(self):
        def connection():
            joints = self.positions()
            return stroke(joints["ear"], joints["brain"], BLUE, 3).set_stroke(opacity=0.55)

        return VGroup(always_redraw(connection), self.receptor("ear"))


def muscle(figure):
    def oval():
        j = figure.positions()
        flex = figure.push.get_value()
        return Ellipse(width=1.06 - 0.39 * flex, height=0.40 + 0.12 * flex,
                       color=RED, stroke_width=1, fill_opacity=1).rotate(
            angle_of_vector(j["knee"] - j["hip"])
        ).move_to(j["muscle"])
    return always_redraw(oval)


class Clock:
    """Unnumbered schematic dial. The fill and hand share the same phase."""

    def __init__(self, phase=0):
        self.phase = ValueTracker(phase)
        self.x = ValueTracker(CLOCK_AT[0])
        self.art = always_redraw(self.draw)

    def draw(self):
        c = point((self.x.get_value(), CLOCK_AT[1]))
        a = self.phase.get_value() * TAU
        r = 0.71
        rim = Circle(r, color=TEXT, stroke_width=4, fill_color=INK,
                     fill_opacity=1).move_to(c)
        stem = RoundedRectangle(width=0.35, height=0.16, corner_radius=0.04,
                                color=TEXT, stroke_width=2).next_to(rim, UP, buff=0.04)
        fill = Sector(radius=r - 0.12, start_angle=PI / 2 - a, angle=max(0.001, a),
                      arc_center=c, stroke_width=0, fill_color=TEXT, fill_opacity=0.34)
        hand = stroke(c, c + (r - 0.19) * np.array([np.sin(a), np.cos(a), 0]), width=5)
        return VGroup(rim, stem, fill, hand, Dot(c, radius=0.075, color=TEXT))

    def run(self, scene, until, stop=CLOCK_STOP):
        remaining = scene.t_of(until) - scene.elapsed()
        speed = (stop - self.phase.get_value()) / max(0.1, remaining)
        self.art.add_updater(lambda m, dt: self.phase.set_value(
            min(stop, self.phase.get_value() + speed * dt)
        ))

    def stop(self):
        self.art.clear_updaters()
        self.phase.set_value(CLOCK_STOP)
        self.art.become(self.draw())


def starter():
    return VGroup(
        RoundedRectangle(width=0.65, height=0.24, corner_radius=0.06,
                         stroke_width=0, fill_color=GOLD, fill_opacity=1),
        Polygon(point((-0.22, 0)), point((-0.02, 0)), point((-0.15, -0.38)),
                point((-0.38, -0.38)), stroke_width=0, fill_color=GOLD, fill_opacity=1),
    ).move_to(GUN_MUZZLE + point((-0.39, -0.05)))


def wave(scene, origin, receiver, seconds=2.1, color=GOLD, spread=0.15, *, during=()):
    """A finite advancing train of schematic wavefronts."""
    progress = ValueTracker(0)
    distance = np.linalg.norm(receiver - origin)
    direction = angle_of_vector(receiver - origin)

    def fronts():
        result = VGroup()
        for i in range(4):
            fraction = np.clip(1.33 * progress.get_value() - 0.09 * i, 0, 1.06)
            opacity = min(1, fraction * 15, (1.06 - fraction) * 15)
            result.add(Arc(radius=max(0.01, distance * fraction),
                           start_angle=direction - spread, angle=2 * spread,
                           arc_center=origin, color=color, stroke_width=7).set_opacity(opacity))
        return result

    arcs = always_redraw(fronts)
    scene.add(arcs)
    scene.play(progress.animate.set_value(1), *during, run_time=seconds, rate_func=linear)
    scene.remove(arcs)


def signal(scene, path, seconds=1.7, *, during=(), color=BLUE):
    """Send one luminous pulse along the line segments, with a short trailing edge."""
    progress = ValueTracker(0)

    def trail():
        nodes = np.array(path())
        lengths = np.r_[0, np.cumsum(np.linalg.norm(np.diff(nodes, axis=0), axis=1))]
        fraction = progress.get_value()
        g = VGroup()
        for i in range(5, -1, -1):
            u = np.clip(fraction * 1.16 - i * 0.028, 0, 1)
            here = [np.interp(u * lengths[-1], lengths, nodes[:, axis]) for axis in range(3)]
            opacity = min(1, u * 36, (1 - u) * 36) * (1 - i * 0.13)
            g.add(Dot(here, radius=0.15 - i * 0.010, color=color).set_opacity(opacity))
        return g

    packet = always_redraw(trail)
    scene.add(packet)
    scene.play(progress.animate.set_value(1), *during, run_time=seconds, rate_func=linear)
    scene.remove(packet)


def route(figure, *joints):
    def points():
        positions = figure.positions()
        return [positions[name] for name in joints]
    return points


def ear_signal(scene, figure, seconds=1.55):
    signal(scene, route(figure, "ear", "brain"), seconds)


def thigh_signal(scene, figure, seconds, *, during=()):
    signal(scene, route(figure, "brain", "neck", "shoulder", "hip", "muscle"),
           seconds, during=during)


def press(scene, figure, clock, seconds=1.25):
    scene.play(figure.push.animate.set_value(1), run_time=seconds)
    contact = Dot(figure.positions()["foot"], radius=0.21, color=ORANGE)
    scene.play(FadeIn(contact), run_time=0.18)
    clock.stop()
    scene.play(FadeOut(contact), run_time=0.40)


def race(scene, *, phase=0, push=0, ear=False, leg=False, gun=True, motion=True):
    figure = Figure(push=push)
    clock = Clock(phase)
    scene.add(landscape(), track(), figure.move() if motion else figure.art, clock.art)
    if gun:
        scene.add(starter())
    if ear:
        scene.add(figure.ear_marker())
    if leg:
        scene.add(muscle(figure))
    return figure, clock


def inset_ring(center=(3.97, 0.12), radius=1.65):
    return Circle(radius, stroke_color=RAIL, stroke_width=3, fill_color=INK,
                  fill_opacity=1).move_to(point(center))


INSET_EAR = point((4.29, -1.17))
INSET_BRAIN = point((4.57, -0.70))


def ear_inset():
    ring = inset_ring((4.27, -1.29))
    head = Circle(0.98, color=TEXT, stroke_width=4).move_to(point((4.57, -1.17)))
    brain = RoundedRectangle(width=1.28, height=0.54, corner_radius=0.25,
                             stroke_width=0, fill_color=PURPLE, fill_opacity=1).move_to(INSET_BRAIN)
    fiber = stroke(INSET_EAR, INSET_BRAIN, BLUE, 3).set_stroke(opacity=0.55)
    receptor = Dot(INSET_EAR, radius=0.16, color=TEAL)
    title = label("ear: receptor cells\nstart a signal", (4.27, 0.93), TEAL, 28)
    return VGroup(ring, head, brain, fiber, receptor, title)


def nerve_inset():
    ring = inset_ring()
    fibers = VGroup(*[
        stroke(point((2.75, y)), point((5.19, y)), BLUE, 4)
        for y in (-0.33, -0.10, 0.13, 0.36, 0.59)
    ])
    title = place_label(T("nerve: fiber bundle", 32, BLUE), ring, dirs=(UP,), buff=0.24)
    return VGroup(ring, fibers, title)


class S00Hook(SpokenScene):
    def construct(self):
        runner, clock = race(self)
        question = label("Gun to push: what happens?", (-2.45, 3.48), size=37)
        self.add(question)
        self.at("starting gun")
        clock.run(self, "the block sends")
        wave(self, GUN_MUZZLE, runner.positions()["ear"], seconds=3.15)
        self.at("a certified system")
        wave(self, GUN_MUZZLE, runner.positions()["ear"], seconds=2.65)
        self.at("the block sends")
        self.add(muscle(runner))
        press(self, runner, clock, 0.72)
        self.at("before that push")
        self.play(question.animate.set_opacity(0.60), run_time=1.45)
        self.play(runner.push.animate.set_value(0), run_time=2.1)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Stimulus to Signal: Why Reactions Take Time"
    LESSON = "Stimulus, Receptor, Message, Response"

    def construct(self):
        runner, _ = race(self, phase=CLOCK_STOP)
        title = fit_text(self.TITLE, max_w=11.65, size=44, min_size=34, font=TITLE_FONT)
        title.move_to(point((-0.25, 3.48)))
        self.add(title)
        wave(self, GUN_MUZZLE, runner.positions()["ear"], seconds=self.narration_s)


class S02EarReceptor(SpokenScene):
    def construct(self):
        runner, clock = race(self)
        clock.run(self, "starts a signal", stop=0.22)
        self.at("first comes a stimulus")
        wave(self, GUN_MUZZLE, stage_point((-2.03, 1.73)), seconds=0.9)
        self.at("a stimulus")
        word = label("stimulus", (-3.85, 3.48), GOLD)
        self.play(FadeIn(word), run_time=0.35)
        self.at("the sound from")
        travel = 4.35
        arrival = self.t_of("reaches the ear") - self.elapsed() - 0.28
        detect = Succession(Wait(arrival), FadeIn(runner.ear_marker(), run_time=0.20),
                            Wait(travel - arrival - 0.20))
        wave(self, GUN_MUZZLE, runner.positions()["ear"], seconds=travel, during=(detect,))
        self.play(FadeOut(word), run_time=0.38)
        inset = ear_inset()
        self.play(FadeIn(inset), run_time=0.55)
        wave(self, point((2.88, -1.17)), INSET_EAR, seconds=1.7, spread=0.34)
        self.at("sensory receptor")
        self.play(FadeIn(label("sensory receptor", (-2.32, 3.48), TEAL)), run_time=0.4)
        self.at("starts a signal")
        signal(self, lambda: [INSET_EAR, INSET_BRAIN], seconds=1.45)
        self.finish()


class S03NerveToBrain(SpokenScene):
    def construct(self):
        runner, clock = race(self, phase=0.22, ear=True, gun=False)
        clock.run(self, "coordinates the next", stop=0.40)
        previous = ear_inset()
        self.add(previous)
        self.at("a nerve carries")
        ear_signal(self, runner, 2.45)
        self.at("is a bundle")
        bundle = nerve_inset().shift(DOWN * 1.36)
        self.play(swap(previous, bundle), run_time=0.65)
        signal(self, lambda: [point((2.75, -1.23)), point((5.19, -1.23))], seconds=3.2)
        self.at("from the ear receptor")
        self.play(FadeOut(bundle), run_time=0.37)
        self.at("into the brain")
        ear_signal(self, runner, 1.62)
        self.at("sorts incoming signals")
        brain_label = label("brain", (0.50, 3.48), PURPLE)
        halo = always_redraw(lambda: Circle(0.49, color=PURPLE, stroke_width=3)
                             .move_to(runner.positions()["brain"]).set_stroke(opacity=0.66))
        self.play(FadeIn(brain_label), FadeIn(halo), run_time=0.62)
        self.at("coordinates the next")
        self.play(FadeOut(halo), run_time=1.5)
        self.finish()


class S04BrainToPush(SpokenScene):
    def construct(self):
        runner, clock = race(self, phase=0.40, ear=True, gun=False)
        clock.run(self, "stops the clock")
        self.at("brain sends a new")
        spinal = label("spinal cord", (-3.75, 1.38))
        leg = label("leg muscle", (-5.05, -0.33), RED)
        labels = Succession(FadeIn(spinal, run_time=0.45), Wait(2.40),
                            FadeOut(spinal, run_time=0.35),
                            FadeIn(muscle(runner), run_time=0.45),
                            FadeIn(leg, run_time=0.38), Wait(0.97))
        thigh_signal(self, runner, seconds=5.0, during=(labels,))
        self.at("muscles tighten straightening")
        self.play(runner.push.animate.set_value(0.88), run_time=2.83)
        self.at("pushes against the blocks")
        press(self, runner, clock, seconds=1.4)
        self.finish()


class S05ChainTime(SpokenScene):
    def construct(self):
        runner, clock = race(self)
        self.at("starting gun")
        clock.run(self, "measurable time")
        wave(self, GUN_MUZZLE, runner.positions()["ear"], seconds=2.85)
        self.at("specialized receptors")
        self.add(runner.ear_marker())
        self.at("start nerve messages")
        ear_signal(self, runner, 1.78)
        self.at("the brain and each")
        self.add(muscle(runner))
        thigh_signal(self, runner, seconds=1.51)
        self.at("toward movement takes")
        press(self, runner, clock, seconds=1.28)
        self.finish()


def time_scale():
    center_x = 4.38
    panel = RoundedRectangle(width=4.64, height=2.98, corner_radius=0.23,
                             stroke_color=RAIL, stroke_width=3,
                             fill_color=INK, fill_opacity=1).move_to(point((center_x, -1.35)))
    title = label("time scale", (center_x, -0.40), size=30)
    edges = np.linspace(center_x - 1.93, center_x + 1.93, 11)
    bar = Rectangle(width=edges[-1] - edges[0], height=0.34, color=TEXT,
                    stroke_width=2.5, fill_color=TEXT, fill_opacity=0.30).move_to(point((center_x, -1.56)))
    whole = M("1 s = 1,000 ms", 33, TEXT).move_to(point((center_x, -1.00)))
    ticks = VGroup(*[stroke(point((x, -1.72)), point((x, -1.40)), TEXT, 3) for x in edges[1:-1]])
    first = Rectangle(width=edges[1] - edges[0], height=0.34, stroke_width=0,
                      fill_color=TEXT, fill_opacity=1).move_to(point(((edges[0] + edges[1]) / 2, -1.56)))
    result = M("1,000 ÷ 10 = 100 ms", 28, TEXT).move_to(point((center_x, -2.22)))
    return VGroup(panel, title, bar, whole, ticks, first, result)


class S06Milliseconds(SpokenScene):
    def construct(self):
        runner, clock = Figure(push=1), Clock(CLOCK_STOP)
        blocks = track()
        self.add(landscape(), blocks, runner.move(), clock.art)
        self.at("the whole chain")
        self.play(runner.push.animate.set_value(0), runner.x.animate.set_value(-0.20),
                  blocks.animate.shift(LEFT * 0.20), clock.x.animate.set_value(3.57), run_time=2.1)
        panel, title, bar, whole, ticks, first, result = time_scale()
        self.at("counted in milliseconds")
        self.play(FadeIn(panel, shift=UP * 0.45), run_time=0.95)
        self.play(FadeIn(title), run_time=0.38)
        self.at("one second equals")
        self.play(GrowFromEdge(bar, LEFT), run_time=0.7)
        self.play(FadeIn(whole), run_time=0.65)
        self.at("divide 1000 by 10")
        divide = M("1,000 ÷ 10", 33, TEXT).move_to(result)
        self.play(LaggedStart(*(Create(tick) for tick in ticks), lag_ratio=0.15), run_time=1.15)
        self.play(FadeIn(divide), run_time=0.50)
        self.at("tenth of a second")
        self.play(FadeIn(first), swap(divide, result), run_time=0.90)
        self.finish()


def force_arrow(tip, length=1.55, width=8):
    return Arrow(tip + RIGHT * length, tip + RIGHT * 0.14, buff=0,
                 color=ORANGE, stroke_width=width, max_tip_length_to_length_ratio=0.24)


def chemical_inset():
    ring = inset_ring()
    center = point((4.62, 0.12))
    fiber = stroke(center, point((5.33, 0.12)), BLUE, 5)
    receptor = Dot(center, radius=0.15, color=TEAL)
    dots = VGroup(*[Dot(point(xy), radius=0.115, color=GREEN) for xy in
                    ((2.91, 0.54), (3.19, -0.41), (3.08, 0.09), (3.57, 0.40), (3.58, -0.30))])
    title = label("chemical: molecules in blood", (4.03, 2.31), GREEN, 28)
    return VGroup(ring, fiber, receptor, title), dots


CHEMICAL_CONTACT = (point((4.43, 0.20)), point((4.43, 0.00)))


class S07ThreeInputs(SpokenScene):
    def construct(self):
        figure = Figure()
        figure.x.set_value(-0.20)
        blocks, clock = track().shift(LEFT * 0.20), Clock(CLOCK_STOP)
        clock.x.set_value(3.57)
        scale = time_scale()
        self.add(landscape(), blocks, figure.move(), clock.art, scale)
        self.at("your body senses")
        self.play(FadeOut(scale), run_time=0.48)
        self.play(figure.upright.animate.set_value(1), figure.x.animate.set_value(0),
                  FadeOut(blocks), FadeOut(clock.art), run_time=2.72)
        self.at("different receptors pick")
        self.play(figure.bend.animate.set_value(0.10), run_time=2.5)
        self.play(figure.bend.animate.set_value(0), run_time=0.63)
        self.at("pressure on your fingertip")
        touch = figure.receptor("tip")
        push = force_arrow(figure.positions()["tip"])
        mechanical = label("mechanical: pressure", (3.89, -1.57), ORANGE)
        self.add(touch)
        self.play(GrowArrow(push), run_time=0.68)
        self.play(FadeIn(mechanical), run_time=0.37)
        signal(self, route(figure, "tip", "elbow", "shoulder", "neck", "brain"), seconds=2.0)
        self.at("a physical force")
        self.play(push.animate.shift(LEFT * 0.09), run_time=0.65)
        self.play(FadeOut(push), FadeOut(mechanical), FadeOut(touch), run_time=0.47)
        self.at("light is an electromagnetic")
        eye = figure.receptor("eye")
        ray = stroke(point((1.44, 2.07)), figure.positions()["eye"] + RIGHT * 0.12,
                     YELLOW, 9)
        light = label("electromagnetic: light", (3.90, 1.47), YELLOW)
        self.add(eye)
        self.play(Create(ray), run_time=0.70)
        self.play(FadeIn(light), run_time=0.39)
        signal(self, route(figure, "eye", "brain"), seconds=2.0)
        self.play(FadeOut(ray), FadeOut(light), FadeOut(eye), run_time=0.48)
        self.at("inside your body")
        inset, dots = chemical_inset()
        blood = figure.receptor("blood")
        self.play(FadeIn(inset), FadeIn(dots), FadeIn(blood), run_time=0.67)
        self.at("chemical receptors detect")
        self.play(dots[3].animate.move_to(CHEMICAL_CONTACT[0]),
                  dots[4].animate.move_to(CHEMICAL_CONTACT[1]), run_time=1.82)
        signal(self, route(figure, "blood", "shoulder", "neck", "brain"), seconds=2.0)
        self.finish()


def gradient_swatch(center):
    colors = color_gradient([BLUE, TEXT, ORANGE], 10)
    cells = VGroup(*[Rectangle(width=0.144, height=0.36, stroke_width=0,
                               fill_color=color, fill_opacity=1) for color in colors])
    return cells.arrange(RIGHT, buff=0).move_to(point(center))


def skin_route(figure, side):
    return route(figure, *side, "shoulder", "neck", "brain")


class S08TempAndHarm(SpokenScene):
    def construct(self):
        figure = Figure(upright=1)
        inset, dots = chemical_inset()
        dots[3].move_to(CHEMICAL_CONTACT[0])
        dots[4].move_to(CHEMICAL_CONTACT[1])
        blood = figure.receptor("blood")
        self.add(landscape(), figure.move(), inset, dots, blood)
        self.play(FadeOut(inset), FadeOut(dots), FadeOut(blood), run_time=0.44)
        self.at("detect temperature changes")
        thermal = figure.receptor("elbow_far")
        swatch = gradient_swatch((-4.48, 0.53))
        temperature = label("thermoreceptor", (-4.43, 1.23), TEAL, 30)
        self.add(thermal)
        self.play(GrowFromEdge(swatch, LEFT), run_time=0.88)
        self.at("called thermoreceptors")
        self.play(FadeIn(temperature), run_time=0.36)
        signal(self, skin_route(figure, ("elbow_far",)), seconds=2.0)
        self.at("some forces temperatures")
        self.play(FadeOut(temperature), FadeOut(swatch), FadeOut(thermal), run_time=0.45)
        harm = force_arrow(figure.positions()["tip"], length=2.22, width=10)
        force = label("potentially harmful force", (3.98, -1.57), ORANGE, 30)
        self.play(GrowArrow(harm), run_time=1.35)
        self.play(FadeIn(force), run_time=0.56)
        self.at("called nociceptors")
        noxious = figure.receptor("tip")
        self.add(noxious)
        noxious_label = label("nociceptor", (2.35, 0.01), TEAL)
        self.play(FadeIn(noxious_label), run_time=0.50)
        signal(self, skin_route(figure, ("tip", "elbow")), seconds=2.18)
        self.at("some nerve endings")
        self.play(FadeOut(harm), FadeOut(force), FadeOut(noxious), FadeOut(noxious_label),
                  run_time=0.52)
        ring = inset_ring()
        dot = Dot(point((3.94, 0.12)), color=TEAL, radius=0.15)
        fiber = stroke(point((3.94, 0.12)), point((5.23, 0.12)), BLUE, 5)
        title = label("multi-input nerve ending", (3.96, 2.25), TEAL, 30)
        self.play(FadeIn(VGroup(ring, fiber, dot, title)), run_time=0.66)
        self.at("more than one kind")
        cold_to_warm = gradient_swatch((3.24, 0.62)).stretch_to_fit_width(1.03)
        self.play(FadeIn(cold_to_warm, shift=DOWN * 0.17), run_time=0.35)
        inset_path = lambda: [point((3.94, 0.12)), point((5.23, 0.12))]
        signal(self, inset_path, seconds=0.93)
        short_arrow = force_arrow(point((3.94, 0.12)), length=0.94).rotate(PI, about_point=point((3.94, 0.12)))
        self.play(swap(cold_to_warm, short_arrow), run_time=0.62)
        signal(self, inset_path, seconds=0.95)
        self.finish()


def angle_mark(figure):
    def mark():
        j = figure.positions()
        forearm = angle_of_vector(j["tip"] - j["elbow"])
        upper = angle_of_vector(j["shoulder"] - j["elbow"])
        return Arc(radius=0.56, arc_center=j["elbow"], start_angle=forearm,
                   angle=upper - forearm, color=TEXT, stroke_width=3)
    return always_redraw(mark)


def predict_card():
    return question_card(ELBOW_QUESTION, max_w=11.2, size=42, color=GOLD).move_to(
        point((-1.48, 3.47)))


def eyes_closed():
    return label("eyes closed", (0.74, 2.37), size=29)


class S09ElbowPredict(SpokenScene):
    def construct(self):
        figure = Figure(upright=1)
        self.add(landscape(), figure.move())
        self.at("with your eyes closed")
        self.play(FadeIn(eyes_closed()), run_time=0.5)
        self.at("picture bending your elbow")
        self.add(angle_mark(figure))
        self.play(figure.bend.animate.set_value(0.55), run_time=3.05)
        self.at("toward your shoulder")
        self.play(figure.bend.animate.set_value(0.77), run_time=1.36)
        self.at("where would a receptor")
        self.play(FadeIn(predict_card()), run_time=0.55)
        remaining = self.narration_s + 0.4 - self.elapsed()
        self.wait(remaining - 2.0)
        settle = Succession(Wait(1.80), figure.breath.animate(run_time=0.20).set_value(0))
        self.play(figure.bend.animate.set_value(1), settle, run_time=2.0, rate_func=linear)
        self.finish()


class S10PredictPause(Scene):
    def construct(self):
        figure = Figure(upright=1, bend=1)
        self.add(landscape(), figure.art, angle_mark(figure), eyes_closed(), predict_card())
        self.camera.background_color = BG
        self.wait(5.0)


def elbow_inset(figure):
    center = point((3.87, -0.22))
    ring = inset_ring((3.87, -0.22))
    upper = stroke(center, center + 1.31 * normalize(UPPER_ARM))
    forearm = always_redraw(lambda: stroke(
        center, center + 1.31 * point((np.cos(interpolate(ARM_OPEN, ARM_BENT, figure.bend.get_value())),
                                      np.sin(interpolate(ARM_OPEN, ARM_BENT, figure.bend.get_value()))))))
    dot = Dot(center, radius=0.17, color=TEAL)
    return VGroup(ring, upper, forearm, dot, label("elbow joint", (3.87, 1.88), TEAL))


class S11ElbowReveal(SpokenScene):
    def construct(self):
        figure = Figure(upright=1, bend=1)
        question, eyes, angle = predict_card(), eyes_closed(), angle_mark(figure)
        self.add(landscape(), figure.move(), question, eyes, angle)
        self.at("receptors in your joints")
        self.play(FadeOut(question), FadeOut(eyes), FadeOut(angle),
                  figure.bend.animate.set_value(0.92), run_time=0.38)
        self.add(figure.receptor("elbow"))
        inset = elbow_inset(figure)
        joint = label("joint receptor", (0.95, -0.93), TEAL, 29)
        self.play(FadeIn(inset), run_time=0.55)
        self.play(FadeIn(joint), run_time=0.48)
        self.play(figure.bend.animate.set_value(0.45), run_time=2.5)
        self.at("as your elbow bends")
        self.play(figure.bend.animate.set_value(0.74), run_time=1.75)
        self.at("send a message")
        signal(self, route(figure, "elbow", "shoulder", "neck", "brain"), seconds=2.67,
               during=(figure.bend.animate.set_value(1),))
        self.finish()


class S12ReturnToGun(SpokenScene):
    def construct(self):
        figure = Figure(upright=1, bend=1)
        blocks, clock = track(), Clock()
        inset = elbow_inset(figure)
        self.add(landscape(), figure.move(), inset)
        self.at("back at the starting blocks")
        self.play(FadeOut(inset), run_time=0.42)
        self.play(figure.upright.animate.set_value(0), figure.bend.animate.set_value(0),
                  FadeIn(blocks), FadeIn(clock.art), FadeIn(starter()), run_time=1.21)
        self.at("ear receptors detect")
        self.add(figure.ear_marker())
        clock.run(self, "every step takes time")
        wave(self, GUN_MUZZLE, figure.positions()["ear"], seconds=1.72)
        self.at("nerves carry the message")
        ear_signal(self, figure, 2.22)
        self.at("signals the leg muscles")
        self.add(muscle(figure))
        thigh_signal(self, figure, seconds=1.95)
        self.at("every step takes time")
        press(self, figure, clock, seconds=1.34)
        self.finish()


class S13End(EndCard):
    LINE = "Specialized receptors start nerve messages, and each step toward movement takes time."
