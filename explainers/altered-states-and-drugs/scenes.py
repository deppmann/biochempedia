"""Synaptic mechanisms and four classes of psychoactive drugs."""

from bp_parts import *
from bp_style import EndCard

# Grey: membranes and transporters. Gold: natural messengers and activity gauge.
# Teal: agonists and opioids. Red: antagonists and breathing risk.
# Purple: reuptake plugs and hallucinogens (different shapes). Blue: GABA and
# inhibition. Orange: alerting signals, including dopamine in the stimulant beat.
PURPLE = "#A888E0"
ORANGE = "#FFA55C"
CELL = "#384350"
CELL_INNER = "#424F5D"
RECEPTOR = "#515F6D"
LESSON_NAME = "Altered States and Psychoactive Drugs"

SOCKETS = (-2.88, 0.0, 2.88)
GATE_X = 3.65
GAUGE_X = 3.22
GAUGE_BOTTOM = -2.25
GAUGE_TOP = 1.9
BASELINE = 0.51


def point(x, y):
    return np.array([x, y, 0.0])


def site(x, y, close=False):
    """Map the same synapse landmarks into the wide and close compositions."""
    if close:
        return point(x, y)
    return point(-2.32 + 0.69 * x, -0.18 + 0.89 * y)


def block(w, h, where, ink=GREY, fill=CELL, radius=0.16, opacity=1, width=2.3):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius,
        stroke_color=ink, stroke_width=width, fill_color=fill, fill_opacity=opacity,
    ).move_to(where)


def synapse(close=False):
    """Sending terminal, transporter and three receiving sockets, in section."""
    # A notch in the sending membrane separates the two sides of its transporter.
    terminal = Polygon(
        *[point(x, y) for x, y in [
            (-5.97, 2.26), (-5.37, 2.75), (5.35, 2.75), (5.97, 2.26),
            (5.97, 1.72), (5.58, 1.21), (5.08, 1.03), (4.00, 1.03),
            (4.00, 1.66), (3.30, 1.66), (3.30, 1.03), (-5.08, 1.03),
            (-5.58, 1.21), (-5.97, 1.72),
        ]],
        stroke_color=GREY, stroke_width=2.7, fill_color=CELL, fill_opacity=1,
    )
    terminal.joint_type = LineJointType.ROUND
    interior = block(9.6, 0.46, point(0, 2.17), CELL_INNER, CELL_INNER, radius=0.19, width=0)
    rails = VGroup(*[
        block(0.22, 0.86, point(x, 1.31), GREY, RECEPTOR, radius=0.08)
        for x in (GATE_X - 0.33, GATE_X + 0.33)
    ])
    lower = block(11.94, 1.32, point(0, -2.10), GREY, CELL, radius=0.35, width=2.7)
    lower_inner = block(10.55, 0.32, point(0, -2.36), CELL_INNER, CELL_INNER, radius=0.14, width=0)
    sockets = VGroup()
    for x in SOCKETS:
        cup = VMobject(stroke_color=GREY, stroke_width=2.7, fill_color=RECEPTOR, fill_opacity=1)
        cup.set_points_as_corners([
            point(x - 0.59, -1.53), point(x - 0.57, -1.01),
            point(x - 0.38, -0.95), point(x - 0.24, -1.20),
            point(x + 0.24, -1.20), point(x + 0.38, -0.95),
            point(x + 0.57, -1.01), point(x + 0.59, -1.53),
            point(x - 0.59, -1.53),
        ])
        sockets.add(cup)
    world = VGroup(terminal, interior, rails, lower, lower_inner, sockets)
    if not close:
        world.stretch(0.69, 0, about_point=ORIGIN)
        world.stretch(0.89, 1, about_point=ORIGIN)
        world.shift(point(-2.32, -0.18))
    world.rails = rails
    world.sockets = sockets
    return world


def glow(x, color, close=False, opacity=0.56):
    """A local patch of receiving membrane lights when its receptor signals."""
    return block(
        2.33 if close else 1.61, 0.43 if close else 0.38, site(x, -1.94, close),
        color, color, radius=0.17, opacity=opacity, width=0,
    )


def messenger(x, y, color=GOLD, close=False, radius=0.30):
    return Dot(site(x, y, close), radius=radius if close else radius * 0.90,
               color=color, stroke_color=BG, stroke_width=1.5)


def plug(x, y, close=False):
    return block(0.71 if close else 0.49, 0.52 if close else 0.46,
                 site(x, y, close), PURPLE, PURPLE, radius=0.10)


def label(words, x, y, color=TEXT, size=32):
    return T(words, size=size, color=color, weight=MEDIUM).move_to(point(x, y))


def heading(words, color=TEXT, x=-2.32, y=2.96):
    return label(words, x, y, color, 38)


def case_card(words, x, y, color=TEXT, width=4.05):
    return boxed_label(words, color=color, size=32, box=(width, 0.83),
                       pad=0.17, fill_opacity=0.31).move_to(point(x, y))


def activity(value=BASELINE, color=GOLD):
    """Vertical schematic gauge. Its fill and needle share one tracker."""
    level = ValueTracker(value)
    h = GAUGE_TOP - GAUGE_BOTTOM
    center = point(GAUGE_X, (GAUGE_TOP + GAUGE_BOTTOM) / 2)
    frame = block(1.0, h, center, GOLD, "#242A33", radius=0.18, width=2.8)
    foot, travel = GAUGE_BOTTOM + 0.15, h - 0.30

    def fill():
        height = travel * level.get_value()
        return block(0.78, height, point(GAUGE_X, foot + height / 2), color, color,
                     radius=0.10, opacity=0.86, width=0)

    baseline_y = foot + travel * BASELINE
    baseline = DashedLine(point(GAUGE_X - 0.76, baseline_y), point(GAUGE_X + 0.79, baseline_y),
                          dash_length=0.10, dashed_ratio=0.57, color=TEXT, stroke_width=2.7)
    needle = always_redraw(lambda: Line(
        point(GAUGE_X - 0.39, foot + travel * level.get_value()),
        point(GAUGE_X + 0.39, foot + travel * level.get_value()),
        color=TEXT, stroke_width=4.5,
    ))
    meter = VGroup(frame, always_redraw(fill), baseline, needle)
    meter.level = level
    return meter


def meter_label(words, color=GOLD):
    return label(words, 4.14, 2.38, color, 34)


def baseline_label():
    return label("baseline", 4.93, -0.28, TEXT, 28)


def cns_icon(x=5.45, y=0.38, size=1.0):
    """A profile icon with a separate stem joining the spinal cord."""
    p = lambda a, b: point(x + a * size, y + b * size)
    outline = VMobject(stroke_color=GREY, stroke_width=2.6, fill_color=CELL_INNER, fill_opacity=1)
    outline.set_points_smoothly([
        p(-0.84, 0.00), p(-0.91, 0.33), p(-0.77, 0.59), p(-0.55, 0.63),
        p(-0.39, 0.83), p(-0.12, 0.88), p(0.11, 0.77), p(0.37, 0.80),
        p(0.61, 0.67), p(0.63, 0.48), p(0.83, 0.36), p(0.86, 0.13),
        p(0.71, -0.04), p(0.49, -0.07), p(0.39, -0.22), p(0.12, -0.21),
        p(-0.19, -0.10), p(-0.55, -0.14), p(-0.84, 0.00),
    ])
    cord = Line(p(0.21, -0.32), p(0.21, -1.15), stroke_width=8 * size, color=GREY)
    stem = block(0.34 * size, 0.38 * size, p(0.21, -0.23),
                 GREY, RECEPTOR, radius=0.10 * size)
    icon = VGroup(cord, outline, stem)
    icon.brain = outline
    icon.cord = cord
    icon.stem = stem
    return icon


def path(mob, *positions):
    trajectory = VMobject()
    trajectory.set_points_smoothly([mob.get_center(), *positions])
    return MoveAlongPath(mob, trajectory)


def docking(tokens, sockets, close=False):
    return [path(token, site(x, -0.99, close)) for token, x in zip(tokens, sockets)]


def gate_emphasis(close=False, color=GREY):
    return RoundedRectangle(
        width=1.89 if close else 0.90, height=1.41 if close else 1.02,
        corner_radius=0.15, color=color, stroke_width=3.5,
        fill_color=color, fill_opacity=0.30,
    ).move_to(site(GATE_X, 1.31, close))


def introducing_tokens():
    return VGroup(messenger(-1.44, 0.24), messenger(-0.15, 0.58), messenger(1.45, 0.13))


def gaba_tokens(docked=False):
    y = -0.98 if docked else 0.55
    return VGroup(*(messenger(x, y, BLUE) for x in SOCKETS))


def gaba_arrow(boosted=False):
    return Arrow(site(-5.39, -0.02), site(-3.39, -0.02), buff=0,
                 color=BLUE, stroke_width=13 if boosted else 4,
                 max_tip_length_to_length_ratio=0.22, max_stroke_width_to_length_ratio=12)


def gaba_label(words="GABA: inhibitory"):
    return caption(words, size=34, color=BLUE, y=-3.02).set_x(-2.32)


def prediction():
    question = question_card("Boost GABA: faster or slower?", y=3.19, color=TEXT, size=39, max_w=9.5)
    question.set_x(-1.53)
    rule = block(question.width, 0.15, point(question.get_x(), 2.72),
                 GOLD, GOLD, radius=0.07, width=0)
    options = []
    for x, direction in ((4.51, UP), (5.67, DOWN)):
        ring = Circle(radius=0.45, color=TEXT, stroke_width=3.3).move_to(point(x, -1.43))
        arrow = Arrow(ring.get_center() - direction * 0.19, ring.get_center() + direction * 0.19,
                      buff=0, color=TEXT, stroke_width=4, max_tip_length_to_length_ratio=0.4)
        options.append(VGroup(ring, arrow))
    return VGroup(question, *options, rule)


def predict_world():
    return VGroup(
        synapse(), activity(), meter_label("CNS activity"), cns_icon(),
        gaba_tokens(docked=True), gaba_arrow(boosted=True), gaba_label(),
        scope_tag(),
    )


def brake():
    """A pad descends toward the firing line as inhibition increases."""
    pad = block(1.58, 0.42, point(5.20, 0.25), BLUE, BLUE, radius=0.09)
    track = Line(point(4.39, -1.03), point(6.01, -1.03), color=GREY, stroke_width=5)
    ram = Line(point(5.20, 0.73), pad.get_top(), color=BLUE, stroke_width=7)
    return VGroup(track, pad, ram)


def rise(words, y):
    icon = Arrow(point(5.12, y - 0.30), point(5.12, y + 0.41), buff=0,
                 color=ORANGE, stroke_width=10, max_stroke_width_to_length_ratio=18)
    text = place_label(T(words, size=29, color=ORANGE), icon, dirs=(DOWN,), buff=0.13)
    return VGroup(icon, text)


def relay_signal(y, amplitude, color, pattern, width=6):
    """Unscaled pulse symbols for a qualitative signal, with no quantitative axes."""
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners([
        point(2.27 + 4.10 * i / (len(pattern) - 1), y + amplitude * step)
        for i, step in enumerate(pattern)
    ])


def sensory_signals(distortion):
    """Animate three schematic sensory signals with different degrees of distortion."""
    signals = VGroup()
    x = np.linspace(0, 1, 81)
    for i, color in enumerate((PURPLE, BLUE, TEAL)):
        value = np.sin(2 * PI * (2.0 * x + i * 0.05))
        shifted = np.sin(2 * PI * (2.0 * x + (i + 1) * 0.19 * np.sin(2 * PI * x) + i * 0.05))
        envelope = 0.23 + distortion * 0.19 * np.sin(PI * x) ** 2
        y = 1.05 - i * 0.98 + envelope * ((1 - distortion) * value + distortion * shifted)
        signal = VMobject(stroke_color=color, stroke_width=8)
        signal.set_points_smoothly([point(2.30 + 4.05 * a, b) for a, b in zip(x, y)])
        signals.add(signal)
    return signals


class S00Hook(SpokenScene):
    def construct(self):
        world, meter = synapse(), activity()
        neutral = meter_label("brain activity")
        base = baseline_label()
        self.add(world, meter, neutral, base, scope_tag())

        self.at("wake you")
        alert = meter_label("alertness", ORANGE)
        lifted = activity(color=ORANGE)
        self.remove(meter)
        self.add(lifted)
        self.play(swap(neutral, alert, 0.45), lifted.level.animate.set_value(0.85), run_time=0.88)

        self.at("eases pain")
        pain = meter_label("pain", TEAL)
        lowered = activity(color=TEAL)
        self.remove(lifted)
        self.add(lowered)
        self.play(swap(alert, pain, 0.52), lowered.level.animate.set_value(0.24), run_time=1.55)

        self.at("psychoactive drugs")
        self.play(FadeOut(pain), FadeOut(lowered), run_time=0.40)
        meter = activity()
        self.play(FadeIn(meter), FadeIn(neutral), run_time=0.62)

        self.at("shift alertness")
        experiences = [case_card(words, -2.32, -0.10, ink) for words, ink in [
            ("Alertness", ORANGE), ("Perception", PURPLE), ("Mood", TEXT),
        ]]
        self.play(FadeIn(experiences[0]), run_time=0.42)
        self.at("perception")
        self.play(swap(experiences[0], experiences[1], 0.55))
        self.at("mood")
        self.play(swap(experiences[1], experiences[2], 0.63))

        self.at("different parts")
        q = boxed_label("?", color=GOLD, size=68, pad=0.26, fill_opacity=0.31).move_to(point(-2.32, -0.15))
        self.play(swap(experiences[2], q, 0.88))

        self.at("the reason starts")
        tokens = introducing_tokens()
        self.play(FadeOut(q), run_time=0.38)
        self.play(FadeIn(tokens, shift=DOWN * 0.18), run_time=0.53)

        self.at("microscopic gaps")
        self.play(*[path(token, site(x, -0.58)) for token, x in zip(tokens, (-2.16, 0.1, 2.02))],
                  run_time=2.03)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Altered Signals: How Psychoactive Drugs Work"
    LESSON = LESSON_NAME

    def construct(self):
        self.add(synapse(), activity(), meter_label("brain activity"), baseline_label(), scope_tag())
        tokens = VGroup(*(messenger(x, -0.58) for x in (-2.16, 0.1, 2.02)))
        title = fit_text(self.TITLE, max_w=11.5, size=46, min_size=32, font=TITLE_FONT).move_to(point(-0.35, 3.04))
        self.add(tokens, title)
        self.play(*docking(tokens, SOCKETS), run_time=self.narration_s, rate_func=smooth)


class S02SynapseBasics(SpokenScene):
    def construct(self):
        wide, close = synapse(), synapse(close=True)
        meter = VGroup(activity(), meter_label("brain activity"), baseline_label())
        previous = gaba_tokens(docked=True).set_color(GOLD)
        self.add(wide, meter, previous, scope_tag())

        self.at("at a junction")
        self.play(FadeOut(meter), FadeOut(previous), run_time=0.38)
        self.play(ReplacementTransform(wide, close), run_time=1.16)
        bracket = BraceBetweenPoints(point(-5.43, -1.41), point(-5.43, 1.03),
                                     direction=LEFT, color=GREY, buff=0.06)
        gap = VGroup(bracket, place_label(T("synaptic gap", size=32), bracket, dirs=(RIGHT,), buff=0.24))
        self.at("neurons communicate")
        self.play(FadeIn(gap), close[1].animate.set_fill(GREY, 0.72), run_time=0.68)

        self.at("across a tiny gap")
        crossing_x = (-0.6, 1.05, 2.65)
        crossing = VGroup(*(messenger(x, 0.62, close=True) for x in crossing_x))
        self.play(FadeIn(crossing), run_time=0.42)
        self.play(*[path(token, site(x, -0.45, True)) for token, x in zip(crossing, crossing_x)],
                  run_time=1.02)

        self.at("neuron releases")
        tokens = VGroup(*(messenger(x, 1.52, close=True) for x in SOCKETS))
        self.play(FadeOut(gap), FadeOut(crossing), FadeIn(tokens),
                  close[1].animate.set_fill(CELL_INNER), run_time=0.41)
        self.play(*[path(token, site(x, 0.53, True)) for token, x in zip(tokens, SOCKETS)], run_time=1.84)
        transmitters = heading("Neurotransmitters", GOLD, x=0, y=3.28)
        self.at("neurotransmitters")
        self.play(FadeIn(transmitters), run_time=0.48)

        self.at("each messenger fits")
        self.play(FadeOut(transmitters), *docking(tokens, SOCKETS, True), run_time=1.82)
        receptors = label("receptors", -4.53, -0.44)
        self.at("called receptors")
        self.play(FadeIn(receptors), run_time=0.58)

        self.at("shifting its firing")
        lit = VGroup(*(glow(x, GOLD, True) for x in SOCKETS))
        self.play(FadeIn(lit), run_time=1.20)

        self.at("then gates called")
        gate = gate_emphasis(True)
        extra = messenger(2.0, 0.37, close=True)
        left_rail, right_rail = close.rails
        opening = RIGHT * 0.16
        self.play(FadeOut(receptors), FadeOut(lit), FadeIn(gate), FadeIn(extra),
                  left_rail.animate.shift(-opening), right_rail.animate.shift(opening), run_time=0.55)
        transport = label("transporter", 4.60, -0.44)
        self.play(FadeIn(transport), path(extra, site(GATE_X, 0.38, True),
                                         site(GATE_X, 1.20, True), site(GATE_X, 2.17, True)),
                  run_time=2.30)
        self.play(left_rail.animate.shift(opening), right_rail.animate.shift(-opening), run_time=0.42)
        self.finish()


class S03AgonistAntagonist(SpokenScene):
    def construct(self):
        world = synapse(True)
        tokens = VGroup(*(messenger(x, -0.99, close=True) for x in SOCKETS))
        gate = VGroup(gate_emphasis(True), label("transporter", 4.60, -0.44),
                      messenger(GATE_X, 2.17, close=True))
        self.add(world, tokens, gate, scope_tag())

        self.at("receptors check shapes")
        marks = VGroup(*[socket.copy().set_stroke(GOLD, 4).set_fill(GOLD, 0.5) for socket in world.sockets])
        self.play(FadeOut(gate), FadeIn(marks), run_time=0.77)
        self.bring_to_front(tokens)

        self.at("outside molecules")
        wedge = Polygon(point(-0.34, 0.25), point(0.34, 0.25),
                        point(0.21, -0.22), point(-0.21, -0.22),
                        stroke_color=TEAL, stroke_width=2.5, fill_color=TEAL, fill_opacity=1)
        wedge.move_to(site(SOCKETS[0], 0.47, True))
        self.play(FadeOut(marks), FadeOut(tokens), FadeIn(wedge, shift=DOWN * 0.29), run_time=1.7)

        self.at("agonist mimics")
        agonist = label("agonist", -4.55, 0.42, TEAL)
        reference = messenger(-1.25, 0.47, close=True)
        self.play(FadeIn(agonist), FadeIn(reference), run_time=0.65)

        self.at("binding a receptor")
        self.play(path(wedge, site(SOCKETS[0], -0.98, True)), FadeOut(reference), run_time=1.20)

        self.at("switching it on")
        lit = glow(SOCKETS[0], TEAL, True)
        self.play(FadeIn(lit), run_time=1.2)

        self.at("an antagonist")
        antagonist = block(0.68, 0.54, site(0, 0.55, True), RED, RED, radius=0.10)
        self.play(FadeOut(agonist), FadeOut(wedge), FadeOut(lit), FadeIn(antagonist), run_time=0.64)
        antagonist_name = label("antagonist", 1.80, 0.55, RED)
        self.play(FadeIn(antagonist_name), run_time=0.65)

        self.at("occupies the receptor")
        self.play(path(antagonist, site(0, -0.94, True)), run_time=2.22)

        self.at("blocking the natural")
        incoming = messenger(0.13, 0.57, close=True)
        self.play(FadeIn(incoming), run_time=0.27)
        self.play(path(incoming, site(0.08, -0.40, True), site(-0.79, 0.05, True)), run_time=2.10)
        self.play(world.sockets[1].animate.set_fill(RED, 0.43), run_time=0.38)
        self.finish()


class S04ReuptakeBlocker(SpokenScene):
    def construct(self):
        world = synapse(True)
        antagonist = block(0.68, 0.54, site(0, -0.94, True), RED, RED, radius=0.10)
        carry = VGroup(antagonist, label("antagonist", 1.80, 0.55, RED),
                       messenger(-0.79, 0.05, close=True))
        world.sockets[1].set_fill(RED, 0.43)
        self.add(world, carry, scope_tag())

        self.at("alter cleanup")
        gate = gate_emphasis(True)
        self.play(FadeOut(carry), world.sockets[1].animate.set_fill(RECEPTOR, 1), run_time=0.47)
        self.play(FadeIn(gate), run_time=0.58)
        name = label("transporter", GATE_X, 3.24)
        self.play(FadeIn(name), run_time=0.55)

        self.at("transporter proteins pull")
        first, second, third = (messenger(x, y, close=True) for x, y in [
            (0.02, -0.54), (1.54, -0.08), (2.68, 0.44),
        ])
        signal = Arrow(site(GATE_X, -0.67, True), site(GATE_X, 0.72, True),
                       buff=0, color=GOLD, stroke_width=12)
        self.play(FadeIn(first), FadeIn(second), FadeIn(third), GrowArrow(signal), run_time=0.43)
        self.play(LaggedStart(
            path(third, site(GATE_X, 0.63, True), site(GATE_X, 2.30, True), site(1.81, 2.13, True)),
            path(second, site(GATE_X, 0.54, True), site(GATE_X, 2.27, True), site(2.71, 2.15, True)),
            path(first, site(1.60, 0.44, True), site(GATE_X, 0.62, True), site(GATE_X, 2.12, True)),
            lag_ratio=0.25,
        ), run_time=3.48)

        self.at("called reuptake")
        reuptake = label("reuptake", GATE_X, 3.24, GOLD)
        self.play(swap(name, reuptake, 0.62), FadeOut(signal),
                  FadeOut(first), FadeOut(second), FadeOut(third), run_time=0.71)

        self.at("a reuptake blocker")
        blocker = plug(GATE_X, 0.41, True)
        self.play(FadeOut(reuptake), FadeIn(blocker), run_time=0.53)
        blocker_name = label("reuptake blocker", GATE_X, 3.24, PURPLE)
        self.play(FadeIn(blocker_name), path(blocker, site(GATE_X, 1.31, True)),
                  gate.animate.set_stroke(PURPLE, 4).set_fill(PURPLE, 0.43), run_time=1.69)

        self.at("cleanup slows")
        lingering = VGroup(*(messenger(x, y, close=True) for x, y in [
            (-2.31, 0.57), (0.39, 0.35), (2.39, 0.28),
        ]))
        self.play(FadeOut(blocker_name), FadeOut(gate), FadeIn(lingering), run_time=0.48)
        self.play(path(lingering[2], site(GATE_X - 0.06, 0.94, True), site(2.93, 0.31, True)),
                  path(lingering[0], site(SOCKETS[0], -0.99, True)), run_time=1.30)
        first_glow = glow(SOCKETS[0], GOLD, True)
        self.play(FadeIn(first_glow), run_time=0.37)

        self.at("keep stimulating receptors")
        self.play(path(lingering[0], site(-3.18, -0.42, True), site(SOCKETS[0], -0.99, True)),
                  *docking(lingering[1:], SOCKETS[1:], True), run_time=1.16)
        lit = VGroup(*(glow(x, GOLD, True) for x in SOCKETS[1:]))
        self.play(FadeIn(lit), run_time=0.50)
        self.finish()


class S05PredictBrake(SpokenScene):
    def construct(self):
        wide, close = synapse(), synapse(True)
        tag = scope_tag()
        carry = VGroup(plug(GATE_X, 1.31, True),
                       *(messenger(x, -0.99, close=True) for x in SOCKETS),
                       *(glow(x, GOLD, True) for x in SOCKETS))
        self.add(close, carry, tag)

        self.at("what matters next")
        self.play(FadeOut(carry), run_time=0.40)
        self.play(ReplacementTransform(close, wide), run_time=1.64)

        self.at("central nervous system")
        meter, icon, name = activity(), cns_icon(), meter_label("CNS activity")
        self.play(FadeIn(icon), FadeIn(meter), run_time=1.02)
        self.play(FadeIn(name), run_time=0.54)

        self.at("the brain and spinal")
        self.play(icon.brain.animate.set_fill(GREY, 0.93), run_time=0.52)
        self.play(icon.cord.animate.set_stroke(TEXT, 10), run_time=0.69)

        self.at("boosts signaling")
        tokens, boost = gaba_tokens(), gaba_arrow()
        self.play(FadeIn(tokens, shift=DOWN * 0.24), GrowArrow(boost),
                  icon.brain.animate.set_fill(CELL_INNER, 1),
                  icon.cord.animate.set_stroke(GREY, 8), run_time=1.24)

        self.at("an inhibitory messenger")
        self.play(FadeIn(gaba_label()), run_time=0.52)
        self.play(*docking(tokens, SOCKETS), Transform(boost, gaba_arrow(True)), run_time=2.12)

        question, faster, slower, rule = prediction()
        self.at("does overall nervous")
        self.play(FadeIn(question), run_time=0.9)
        self.at("speed up")
        self.play(GrowFromCenter(faster), run_time=0.63)
        self.at("slow down", lead=0.04)
        self.play(GrowFromCenter(slower), run_time=1.03)
        self.play(GrowFromEdge(rule, LEFT), run_time=0.54)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(predict_world(), prediction())
        self.wait(4.5)


class S07RevealDepressants(SpokenScene):
    def construct(self):
        world = predict_world()
        syn, meter, name, icon, tokens, boost, gaba, tag = world
        question = prediction()
        self.add(world, question)

        self.at("slow down")
        question[2][0].set_fill(BLUE, 0.88)
        question[2][1].set_color(BG)
        self.play(meter.level.animate.set_value(0.35), run_time=1.38)

        self.at("boosting an inhibitory")
        pedal = brake()
        self.play(FadeOut(question), FadeOut(icon), FadeIn(pedal), run_time=1.15)
        track, pad, ram = pedal
        self.play(pad.animate.shift(DOWN * 0.91), ram.animate.put_start_and_end_on(
            ram.get_start(), pad.get_top() + DOWN * 0.91),
            meter.level.animate.set_value(0.27), run_time=2.88)

        self.at("depressants lower")
        depressants = case_card("Depressants", -2.32, 2.96, BLUE)
        self.play(FadeIn(depressants), meter.level.animate.set_value(0.22), run_time=1.37)
        effects = label("Alertness ↓\nCoordination ↓", 5.28, -2.22, BLUE, 29)
        self.play(FadeIn(effects), run_time=0.74)

        self.at("high doses slow")
        warning = label("High dose: slow breathing", 4.18, -2.87, RED, 29)
        risk = Dot(point(3.93, -1.65), radius=0.11, color=RED)
        self.play(FadeOut(effects), meter.level.animate.set_value(0.13), run_time=0.70)
        self.play(FadeIn(risk), FadeIn(warning), run_time=0.60)

        self.at("benzodiazepines boost", lead=0.95)
        self.play(FadeOut(warning), FadeOut(risk), meter.level.animate.set_value(0.38), run_time=0.75)
        benzo = case_card("Benzodiazepines", -2.32, 2.96, BLUE)
        boosted = gaba_label("GABA boost")
        self.play(swap(depressants, benzo, 0.58), swap(gaba, boosted, 0.58), run_time=0.75)
        self.play(pad.animate.shift(DOWN * 0.09), ram.animate.put_start_and_end_on(
            ram.get_start(), pad.get_top() + DOWN * 0.09),
            meter.level.animate.set_value(0.30), run_time=1.67)

        self.at("alcohol boosts GABA")
        alcohol = case_card("Alcohol", -2.32, 2.96, BLUE)
        self.play(swap(benzo, alcohol, 0.64), run_time=0.77)
        glutamate = Arrow(point(4.20, 1.63), point(6.31, 1.63), buff=0, color=ORANGE,
                          stroke_width=17, max_tip_length_to_length_ratio=0.24,
                          max_stroke_width_to_length_ratio=12)
        glutamate_name = place_label(T("glutamate", size=28, color=ORANGE), glutamate, dirs=(DOWN,), buff=0.17)
        self.play(GrowArrow(glutamate), FadeIn(glutamate_name), run_time=0.66)

        self.at("weakens glutamate")
        self.play(glutamate.animate.scale(0.48, about_point=glutamate.get_left()).set_opacity(0.43),
                  meter.level.animate.set_value(0.20), run_time=2.31)

        self.at("a drug's effect")
        action = Circle(radius=0.37, color=BLUE, stroke_width=4).move_to(tokens[1])
        target = SurroundingRectangle(boosted, buff=0.14, corner_radius=0.12, color=BLUE, stroke_width=2.5)
        self.play(FadeOut(alcohol), FadeOut(glutamate_name), FadeOut(glutamate), FadeOut(pedal),
                  run_time=0.74)
        self.play(Create(action), Create(target), run_time=1.48)
        self.finish()


class S08Stimulants(SpokenScene):
    def construct(self):
        syn = synapse()
        meter, name = activity(0.20, ORANGE), meter_label("CNS activity")
        tokens, boost, gaba = gaba_tokens(True), gaba_arrow(True), gaba_label("GABA boost")
        action = Circle(radius=0.37, color=BLUE, stroke_width=4).move_to(tokens[1])
        target = SurroundingRectangle(gaba, buff=0.14, corner_radius=0.12, color=BLUE, stroke_width=2.5)
        self.add(syn, meter, name, tokens, boost, gaba, action, target, scope_tag())

        self.at("now switch targets")
        self.play(*[FadeOut(obj) for obj in (tokens, boost, gaba, action, target)],
                  meter.level.animate.set_value(BASELINE), run_time=1.20)
        title = heading("Stimulants", ORANGE)
        self.at("to stimulants")
        self.play(FadeIn(title), run_time=0.65)

        self.at("raise alertness")
        alertness, heart = rise("alertness", 1.35), rise("heart rate", -0.26)
        self.play(FadeIn(alertness, shift=UP * 0.16), meter.level.animate.set_value(0.70), run_time=0.9)
        self.at("heart rate")
        self.play(FadeIn(heart, shift=UP * 0.16), meter.level.animate.set_value(0.81), run_time=1.38)

        self.at("examples range from")
        everyday = case_card("Caffeine · nicotine", -2.32, -0.02, ORANGE, width=5.48)
        self.play(FadeIn(everyday), run_time=1.17)
        self.at("to cocaine")
        examples = case_card("Cocaine · methamphetamine", -2.32, -0.02, ORANGE, width=5.48)
        self.play(swap(everyday, examples, 0.85), run_time=1.30)

        self.at("stronger stimulants boost")
        dopa = VGroup(*(messenger(x, 1.11, ORANGE, radius=0.26) for x in SOCKETS))
        dopa_name = gaba_label("Dopamine").set_color(ORANGE)
        self.play(FadeOut(examples), FadeOut(alertness), FadeOut(heart), FadeIn(dopa), run_time=0.66)
        self.play(FadeIn(dopa_name), *[path(m, site(x, -0.23)) for m, x in zip(dopa, SOCKETS)],
                  run_time=1.77)

        self.at("blocking reuptake")
        blocker = plug(GATE_X, 1.31)
        self.play(FadeIn(blocker, shift=UP * 0.36),
                  path(dopa[2], site(GATE_X, 0.77), site(2.89, 0.28)), run_time=0.74)

        self.at("increasing release")
        self.play(FadeOut(blocker), run_time=0.33)
        second = VGroup(*(messenger(x + 0.52, 1.12, ORANGE, radius=0.26) for x in SOCKETS))
        self.add(second)
        self.play(*[path(m, site(x + 0.56, 0.34)) for m, x in zip(second, SOCKETS)],
                  *docking(dopa, SOCKETS), run_time=1.26)
        self.finish()


class S09Opioids(SpokenScene):
    def construct(self):
        syn, meter = synapse(), activity(0.81, ORANGE)
        meter_name, stimulant = meter_label("CNS activity"), heading("Stimulants", ORANGE)
        carry = VGroup(
            *(messenger(x, -0.99, ORANGE, radius=0.26) for x in SOCKETS),
            *(messenger(x + 0.56, 0.34, ORANGE, radius=0.26) for x in SOCKETS),
            gaba_label("Dopamine").set_color(ORANGE),
        )
        self.add(syn, meter, meter_name, stimulant, carry, scope_tag())

        self.at("next opioids")
        opioids = VGroup(*(messenger(x, 0.61, TEAL, radius=0.34) for x in (0.52, 2.88)))
        self.play(FadeOut(carry), FadeOut(stimulant), FadeOut(meter), FadeOut(meter_name), run_time=0.58)
        self.play(FadeIn(opioids, shift=DOWN * 0.34), run_time=0.70)
        name = label("opioids", -0.58, 2.96, TEAL, 37)
        self.play(FadeIn(name), path(opioids[1], site(2.88, -0.18)), run_time=0.46)

        self.at("morphine oxycodone")
        prescribed = case_card("Morphine · oxycodone", 4.34, 0.20, TEAL, 4.36)
        self.play(FadeIn(prescribed), run_time=0.70)

        self.at("heroin and fentanyl")
        examples = case_card("Heroin · fentanyl", 4.34, 0.20, TEAL, 4.36)
        self.play(swap(prescribed, examples, 0.78))

        self.at("mimic the body's")
        endorphins = messenger(SOCKETS[0], 0.61, radius=0.34)
        self.play(FadeOut(examples), FadeIn(endorphins, shift=DOWN * 0.25), run_time=0.52)
        self.play(path(endorphins, site(SOCKETS[0], -0.99)),
                  path(opioids[1], site(SOCKETS[2], -0.99)), run_time=2.26)

        self.at("including endorphins")
        endorphin_name = label("endorphins", -4.21, 2.96, GOLD, 36)
        pain_pattern = (0, 0, 0.52, -0.45, 0.92, -0.82, 0.33, 0, 0, 0.59, -0.47,
                        0.90, -0.74, 0.42, 0, 0)
        wave = relay_signal(0.04, 1.19, GOLD, pain_pattern, width=8)
        wave_name = label("pain signal", 4.34, 2.17, GOLD, 32)
        self.play(FadeIn(endorphin_name), Create(wave), run_time=1.67)
        self.play(FadeIn(wave_name), run_time=0.42)

        self.at("they ease pain")
        eased = label("pain eased", 4.34, 2.17, TEAL, 32)
        self.play(swap(wave_name, eased, 0.76),
                  Transform(wave, relay_signal(0.04, 0.29, TEAL, pain_pattern, width=8)),
                  run_time=2.77)

        self.at("at high doses")
        icon = cns_icon(x=4.38, y=0.63, size=1.15)
        bar_frame = block(3.45, 0.39, point(4.34, -1.40), GREY, "#272E38",
                          radius=0.15, width=2.5)
        breath = ValueTracker(0.19)
        rhythm_color = ValueTracker(0)

        def breathing_bar():
            width = 0.43 + 2.65 * breath.get_value()
            color = interpolate_color(ManimColor(TEXT), ManimColor(RED), rhythm_color.get_value())
            return block(width, 0.21, point(4.34, -1.40), color, color,
                         radius=0.09, width=0)

        rhythm = always_redraw(breathing_bar)
        self.play(FadeOut(wave), FadeOut(eased), FadeOut(endorphin_name), run_time=0.44)
        self.play(FadeIn(icon), FadeIn(bar_frame), FadeIn(rhythm), run_time=0.46)
        self.play(breath.animate.set_value(0.78), run_time=0.30)
        self.play(breath.animate.set_value(0.19), run_time=0.31)

        self.at("quiet brainstem breathing")
        self.play(icon.stem.animate.set_stroke(RED, 4).set_fill(RED, 0.64),
                  rhythm_color.animate.set_value(1), breath.animate.set_value(0.63), run_time=1.32)

        self.at("dangerously slowing breathing")
        slowed = label("brainstem breathing slowed", 4.36, -2.48, RED, 24)
        self.play(FadeIn(slowed, run_time=0.35), breath.animate(run_time=1.63).set_value(0.19))
        self.finish()


class S10Hallucinogens(SpokenScene):
    def construct(self):
        syn, meter = synapse(), activity()
        meter_name, tag = meter_label("CNS activity"), scope_tag()
        self.add(syn, meter, meter_name, tag)

        self.at("fourth major class")
        drugs = VGroup(*(messenger(x, 0.38, PURPLE, radius=0.28) for x in SOCKETS))
        self.play(FadeIn(drugs, shift=DOWN * 0.33), run_time=1.10)
        heading_label = heading("Hallucinogens", PURPLE)
        self.play(FadeIn(heading_label), run_time=0.66)

        self.at("alters perception")
        distortion = ValueTracker(0)
        waves = always_redraw(lambda: sensory_signals(distortion.get_value()))
        result = label("perception shifted", 4.34, 2.20, PURPLE, 33)
        self.play(FadeOut(meter_name), FadeOut(meter), run_time=0.49)
        self.play(FadeIn(waves), run_time=0.68)
        self.play(FadeIn(result), distortion.animate.set_value(0.39), run_time=1.72)

        self.at("cause vivid distortions")
        self.play(distortion.animate.set_value(1), run_time=3.55)

        self.at("classic examples")
        lsd = case_card("LSD", -5.21, 2.96, PURPLE, 1.91)
        psilocybin = case_card("psilocybin", -2.64, 2.96, PURPLE, 2.63)
        mescaline = case_card("mescaline", 0.27, 2.96, PURPLE, 2.61)
        self.play(FadeOut(heading_label), run_time=0.44)
        self.at("LSD")
        self.play(FadeIn(lsd), run_time=0.54)
        self.at("psilocybin")
        self.play(FadeIn(psilocybin), run_time=0.50)
        self.at("mescaline")
        self.play(FadeIn(mescaline), run_time=0.47)

        self.at("act mainly through")
        self.play(LaggedStart(*docking(drugs, SOCKETS), lag_ratio=0.16), run_time=1.26)
        serotonin = gaba_label("Serotonin receptors").set_color(PURPLE)
        self.at("serotonin receptors")
        self.play(FadeIn(serotonin), run_time=0.48)
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        syn = synapse()
        waves = sensory_signals(1)
        result = label("perception shifted", 4.34, 2.20, PURPLE, 33)
        carry = VGroup(*(messenger(x, -0.99, PURPLE, radius=0.28) for x in SOCKETS),
                       case_card("LSD", -5.21, 2.96, PURPLE, 1.91),
                       case_card("psilocybin", -2.64, 2.96, PURPLE, 2.63),
                       case_card("mescaline", 0.27, 2.96, PURPLE, 2.61),
                       gaba_label("Serotonin receptors").set_color(PURPLE))
        self.add(syn, waves, result, carry, scope_tag())

        self.at("each drug class")
        meter, name = activity(), meter_label("brain activity").set_y(2.72)
        self.play(FadeOut(carry), FadeOut(waves), FadeOut(result), run_time=0.50)
        self.play(FadeIn(meter), FadeIn(name), run_time=0.52)
        badges = VGroup(*[
            boxed_label(words, color=color, size=28, pad=0.15).move_to(point(x, y))
            for words, color, x, y in [
                ("Depressants", BLUE, -4.48, 2.91),
                ("Stimulants", ORANGE, -0.26, 2.91),
                ("Opioids", TEAL, -4.48, -3.15),
                ("Hallucinogens", PURPLE, -0.26, -3.15),
            ]
        ])
        self.play(LaggedStart(*(FadeIn(badge) for badge in badges), lag_ratio=0.34), run_time=2.32)

        self.at("specific neurotransmitters")
        gold = VGroup(*(messenger(x, 0.56, radius=0.28) for x in SOCKETS))
        self.play(FadeIn(gold), run_time=0.42)
        self.play(LaggedStart(*docking(gold, SOCKETS), lag_ratio=0.12), run_time=1.41)
        lit = VGroup(*(glow(x, GOLD, opacity=0.73) for x in SOCKETS))
        self.play(FadeIn(lit), run_time=0.63)

        self.at("trace single")
        self.play(FadeOut(badges), FadeOut(gold), FadeOut(lit), FadeOut(meter), FadeOut(name), run_time=0.65)
        tiles = VGroup(*[
            VGroup(
                boxed_label("?", color=color, size=45, pad=0.29, fill_opacity=0.12).move_to(point(4.23, y)),
                label(words, 4.23, y - 0.90, color, 29),
            ) for words, color, y in [("alertness", ORANGE, 1.52), ("breathing", TEAL, -0.42)]
        ])
        self.play(LaggedStart(*(FadeIn(tile, shift=UP * 0.12) for tile in tiles), lag_ratio=0.69),
                  run_time=1.68)

        self.at("later we will see")
        self.play(FadeOut(tiles), run_time=0.43)
        meter.level.set_value(0.87)
        self.play(FadeIn(meter), FadeIn(name), run_time=0.76)

        self.at("brain pushes back")
        self.play(meter.level.animate.set_value(BASELINE), run_time=1.31)

        self.at("chemical shifts repeat")
        center = point(GAUGE_X, -0.15)
        ticks = VGroup()
        for a in np.linspace(0, TAU, 18, endpoint=False):
            ticks.add(Line(center + point(1.08 * np.cos(a), 2.29 * np.sin(a)),
                           center + point(1.40 * np.cos(a), 2.55 * np.sin(a)),
                           color=GOLD, stroke_width=6))
        self.play(LaggedStart(*(Create(tick) for tick in ticks), lag_ratio=0.17),
                  meter.level.animate.set_value(0.77), run_time=0.95)
        self.play(meter.level.animate.set_value(BASELINE), run_time=1.09)
        self.finish()


class S12End(EndCard):
    LINE = "Different drugs shift consciousness by changing different signals in different ways."
