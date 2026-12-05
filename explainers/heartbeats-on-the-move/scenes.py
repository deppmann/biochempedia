"""Heartbeats on the Move · one schematic cutaway from pump to pulse count.

Coral marks the heart and vessels, teal the lungs and oxygen, gold the brain
and its signals, green the muscles, and white the timer, touch, and counts.
"""
from bp_parts import *
from bp_style import EndCard


CORAL = RED
CORAL_LIGHT = "#FF9C90"
HEART_REST = "#B13136"
HEART_CONTRACTED = "#FFB7A1"
SKIN = "#374354"
OUTLINE = "#78869A"
LUNG_FILL = "#245961"
MUSCLE_FILL = "#345647"
BLOOD = "#8C403F"
TIMER_AT = np.array([4.0, 0.12, 0])
TIMER_R = 2.0
PAUSED_WAVE_X = 3.25
QUIET, AFTER_MOVING, AFTER_A_MINUTE = 22, 34, 27  # lesson's made-up 15 s counts
REST_RHYTHM, ACTIVE_RHYTHM = 1.25, 1.95  # animation rhythms, unmarked


def point(x, y):
    return np.array([x, y, 0.0])


def shape(start, *segments, color=OUTLINE, fill=None, width=2.4):
    """Draw a schematic outline from line endpoints and cubic control points."""
    m = VMobject(stroke_color=color, stroke_width=width, fill_color=fill or color,
                 fill_opacity=1 if fill else 0)
    m.start_new_path(point(*start))
    for segment in segments:
        if len(segment) == 2:
            m.add_line_to(point(*segment))
        else:
            m.add_cubic_bezier_curve_to(*(point(*xy) for xy in segment))
    if fill:
        m.close_path()
    return m


def route(*coordinates, color=CORAL, width=4):
    m = VMobject(stroke_color=color, stroke_width=width)
    return m.set_points_smoothly([point(*xy) for xy in coordinates])


def round_mark(center, radius, color, width=4):
    return Circle(radius=radius, color=color, stroke_width=width).move_to(center)


def label(text, x, y, color=TEXT, size=30):
    return T(text, size, color).move_to(point(x, y))


def scope():
    return scope_tag(size=28, color=TEXT)


def beat_squeeze(phase):
    """A quick contraction followed by a longer release in each beat."""
    p = phase % 1
    return np.exp(-((p - 0.23) / 0.12) ** 2)


class Body(VGroup):
    """The shared landmarks stay fixed when the focus, activity, or chair changes."""

    def __init__(self, seated=False):
        super().__init__()
        torso = shape(
            (-4.06, 1.96), ((-4.35, 1.7), (-4.95, 1.71), (-5.12, 1.25)),
            ((-5.39, 0.82), (-5.3, -0.30), (-5.34, -1.05)),
            ((-5.40, -1.42), (-5.12, -1.57), (-4.92, -1.29)),
            (-4.65, -0.33), ((-4.70, -0.95), (-4.82, -1.62), (-4.39, -1.81)),
            ((-4.1, -1.97), (-3.0, -1.95), (-2.8, -1.71)),
            ((-2.52, -1.45), (-2.80, -0.63), (-2.72, -0.34)),
            ((-2.22, -0.83), (-1.91, -0.90), (-1.54, -0.86)),
            ((-0.99, -0.78), (-0.13, -0.57), (0.55, -0.57)),
            ((0.91, -0.58), (1.19, -0.49), (1.47, -0.34)),
            ((1.71, -0.20), (1.59, -0.01), (1.40, -0.06)),
            (0.96, -0.12), ((1.09, 0.06), (1.00, 0.22), (0.82, 0.12)),
            (0.50, -0.04), ((-0.15, -0.11), (-0.85, -0.24), (-1.53, -0.28)),
            ((-1.92, -0.27), (-2.15, 0.57), (-2.30, 1.02)),
            ((-2.44, 1.50), (-3.03, 1.59), (-3.29, 1.86)),
            (-3.31, 2.11), (-4.06, 2.11), fill=SKIN,
        )
        head = shape(
            (-4.11, 2.09), ((-4.36, 2.21), (-4.49, 2.52), (-4.43, 2.86)),
            ((-4.41, 3.31), (-4.08, 3.54), (-3.65, 3.53)),
            ((-3.28, 3.52), (-3.03, 3.3), (-3.0, 2.99)),
            (-2.83, 2.79), ((-2.78, 2.73), (-2.84, 2.69), (-2.96, 2.67)),
            ((-2.95, 2.19), (-3.09, 2.12), (-3.36, 2.12)),
            ((-3.65, 2.07), (-3.82, 2.09), (-4.11, 2.09)), fill=SKIN,
        )
        if seated:
            self.chair = VMobject(stroke_color=OUTLINE, stroke_width=8).set_points_as_corners(
                [point(-4.96, -0.76), point(-4.76, -2.03), point(-2.52, -2.03)]
            )
            legs = shape(
                (-4.55, -1.51), ((-4.48, -1.98), (-4.11, -2.16), (-3.72, -2.16)),
                (-2.31, -2.10), (-2.13, -3.43), (-1.38, -3.43),
                ((-1.29, -3.27), (-1.44, -3.15), (-1.67, -3.11)),
                (-1.76, -1.94), ((-1.81, -1.54), (-2.11, -1.38), (-2.51, -1.53)),
                (-3.66, -1.69), (-4.55, -1.51), fill=SKIN,
            )
            self.leg_lines = VGroup(Line(point(-4.64, -2.05), point(-4.82, -3.48), color=OUTLINE,
                                         stroke_width=7),
                                    Line(point(-2.84, -2.12), point(-2.64, -3.48), color=OUTLINE,
                                         stroke_width=7))
            self.add(self.chair, self.leg_lines)
        else:
            legs = shape(
                (-4.60, -1.54), (-4.62, -3.21), (-4.83, -3.32), (-4.85, -3.49),
                (-4.06, -3.49), (-3.77, -2.17), (-3.47, -3.49), (-2.67, -3.49),
                (-2.70, -3.32), (-2.89, -3.22), (-2.82, -1.56), fill=SKIN,
            )
        lung_a = shape(
            (-3.83, 1.47), ((-4.23, 1.50), (-4.56, 0.99), (-4.61, 0.39)),
            ((-4.67, 0.01), (-4.54, -0.20), (-4.31, -0.14)),
            ((-3.92, -0.08), (-3.75, 0.15), (-3.77, 0.61)),
            ((-3.78, 1.11), (-3.66, 1.41), (-3.83, 1.47)), color=TEAL, fill=LUNG_FILL,
        )
        lung_b = shape(
            (-3.43, 1.48), ((-3.10, 1.52), (-2.84, 1.12), (-2.71, 0.57)),
            ((-2.59, 0.14), (-2.66, -0.10), (-2.90, -0.12)),
            ((-3.19, -0.15), (-3.33, 0.05), (-3.40, 0.40)),
            ((-3.49, 0.76), (-3.55, 1.37), (-3.43, 1.48)), color=TEAL, fill=LUNG_FILL,
        )
        self.lungs = VGroup(lung_a, lung_b)
        self.airway = route((-2.93, 2.69), (-3.42, 2.62), (-3.63, 2.24), (-3.63, 1.51),
                            (-4.16, 1.02), color=TEAL, width=3).set_stroke(opacity=0.59)
        airway_fork = route((-3.63, 1.51), (-3.40, 1.37), (-3.07, 1.06), color=TEAL,
                            width=3).set_stroke(opacity=0.59)
        self.arm_path = route((-3.39, 0.76), (-2.96, 1.15), (-2.51, 0.99), (-2.17, 0.36),
                              (-1.71, -0.51), (-0.67, -0.42), (0.62, -0.29), color=BLOOD, width=9)
        self.wrist = Dot(point(0.62, -0.29), radius=0.079, color=CORAL_LIGHT)
        self.thumb = Dot(point(0.87, 0.05), radius=0.03).set_opacity(0)
        self.neck = Dot(point(-3.64, 1.85), radius=0.03).set_opacity(0)
        self.heart = shape(
            (-3.50, 1.16), ((-3.65, 1.41), (-3.96, 1.22), (-3.86, 0.91)),
            ((-3.78, 0.61), (-3.44, 0.40), (-3.14, 0.24)),
            ((-3.06, 0.47), (-2.94, 0.88), (-3.13, 1.16)),
            ((-3.28, 1.34), (-3.44, 1.30), (-3.50, 1.16)),
            color=CORAL_LIGHT, fill=HEART_REST, width=2.5,
        ).scale(1.15)
        self.brain = shape(
            (-4.10, 2.88), ((-4.10, 3.07), (-3.94, 3.18), (-3.80, 3.15)),
            ((-3.70, 3.24), (-3.51, 3.18), (-3.46, 3.08)),
            ((-3.29, 3.08), (-3.26, 2.86), (-3.39, 2.78)),
            ((-3.48, 2.67), (-3.65, 2.72), (-3.71, 2.77)),
            ((-3.89, 2.70), (-4.08, 2.74), (-4.10, 2.88)), color=GOLD, fill="#654F30",
        )
        self.arm_muscle = Ellipse(width=0.29, height=0.77, color=GREEN, stroke_width=2,
                                  fill_color=MUSCLE_FILL, fill_opacity=1).rotate(0.49).move_to(point(-2.37, 0.55))
        self.leg_muscle = Ellipse(width=0.44, height=1.05, color=GREEN, stroke_width=2,
                                  fill_color=MUSCLE_FILL, fill_opacity=1)
        if seated:
            self.leg_muscle.rotate(PI / 2).move_to(point(-3.12, -1.89))
        else:
            self.leg_muscle.rotate(0.10).move_to(point(-3.24, -2.39))
        self.muscles = VGroup(self.arm_muscle, self.leg_muscle)
        leg_end = (-3.12, -1.89) if seated else (-3.24, -2.55)
        self.leg_path = route((-3.42, 0.69), (-3.60, -0.16), (-3.45, -1.23), leg_end,
                              color=BLOOD, width=7)
        self.pickup_path = route((-4.16, 0.69), (-3.98, 0.44), (-3.60, 0.54), (-3.43, 0.76),
                                 color=BLOOD, width=6)
        self.leg_path.set_stroke(opacity=0)
        self.pickup_path.set_stroke(opacity=0)
        self.muscles.set_opacity(0)
        self.brain.set_opacity(0)
        self.add(legs, torso, head, self.lungs, self.airway, airway_fork, self.leg_path, self.pickup_path,
                 self.arm_path, self.heart, self.brain, self.muscles, self.wrist, self.thumb, self.neck)

    def focus(self):
        return self.scale(1.055, about_point=point(-3.4, 1.02)).shift(UP * 0.14)

    def delivery(self):
        self.leg_path.set_stroke(opacity=1)
        self.pickup_path.set_stroke(opacity=1)
        self.muscles.set_opacity(0.88)
        return self


def circulation(scene, body, rate=REST_RHYTHM, breath_rate=0.36):
    """Drive the heart's squeeze and the lungs' expansion from separate clocks."""
    rhythm = ValueTracker(rate)
    breathing = ValueTracker(breath_rate)
    beat_phase = ValueTracker(0)
    breath_phase = ValueTracker(0)
    beat_phase.add_updater(lambda v, dt: v.increment_value(rhythm.get_value() * dt))
    breath_phase.add_updater(lambda v, dt: v.increment_value(breathing.get_value() * dt))
    scene.add(beat_phase, breath_phase)
    heart_base = body.heart.copy()
    lungs_base = [lung.copy() for lung in body.lungs]
    heart_dark, heart_bright = ManimColor(HEART_REST), ManimColor(HEART_CONTRACTED)
    lung_rest, lung_full = ManimColor(LUNG_FILL), ManimColor(TEAL)

    def contract(m):
        squeeze = beat_squeeze(beat_phase.get_value())
        m.become(heart_base.copy().stretch(1 - 0.20 * squeeze, 0).stretch(1 - 0.14 * squeeze, 1))
        m.set_fill(interpolate_color(heart_dark, heart_bright, squeeze))

    def breathe(group):
        expansion = 0.5 - 0.5 * np.cos(TAU * breath_phase.get_value())
        for lung, base in zip(group, lungs_base):
            lung.become(base.copy().stretch(1 + 0.16 * expansion, 0)
                        .stretch(1 + 0.11 * expansion, 1, about_edge=UP))
            lung.set_fill(interpolate_color(lung_rest, lung_full, 0.77 * expansion))

    body.heart.add_updater(contract)
    body.lungs.add_updater(breathe)
    return rhythm, breathing, beat_phase, breath_phase


def wrist_pulse(body, beat_phase):
    wave = round_mark(ORIGIN, 0.16, CORAL_LIGHT, width=6)
    leading_edge = VMobject(stroke_color=CORAL_LIGHT, stroke_width=10)
    tap = round_mark(body.wrist.get_center(), 0.18, CORAL_LIGHT, width=3)
    tap_base = tap.copy()

    def travel(m):
        p = (beat_phase.get_value() - 0.23) % 1
        along = min(1, p / 0.83)
        m.move_to(body.arm_path.point_from_proportion(along))
        m.set_stroke(opacity=0 if p > 0.85 else 0.9)
        leading_edge.pointwise_become_partial(body.arm_path, max(0, along - 0.16), along)
        leading_edge.set_stroke(CORAL_LIGHT, width=10, opacity=0.94 if p < 0.85 else 0)
        tap.become(tap_base.copy().scale(1 + 0.75 * p).set_stroke(opacity=max(0, (p - 0.7) / 0.3)))

    wave.add_updater(travel, call_updater=True)
    return VGroup(leading_edge, wave, tap)


def timer_ring(opacity=1):
    return round_mark(TIMER_AT, TIMER_R, TEXT, width=6).set_stroke(opacity=opacity)


def timer_quarters():
    return VGroup(*[
        Arc(radius=TIMER_R, start_angle=PI / 2 - i * PI / 2 - 0.047,
            angle=-PI / 2 + 0.094, arc_center=TIMER_AT, color=TEXT, stroke_width=10)
        for i in range(4)
    ])


def timer_sample():
    sample = label("made-up sample", TIMER_AT[0], TIMER_AT[1] + 0.56, size=26)
    terms = VGroup(M("22", 42), M("× 4", 42), M("= 88", 42)).arrange(RIGHT, buff=0.19)
    return sample, terms.move_to(TIMER_AT + DOWN * 0.29)


def question():
    card = question_card("Press firmly or lightly?", y=3.05, color=TEXT, size=36, left=-6.1)
    options = VGroup()
    for x, name in ((1.55, "Firmly"), (4.05, "Lightly")):
        dot = round_mark(point(x, 3.05), 0.115, TEXT, width=3)
        words = T(name, 29, TEXT).next_to(dot, RIGHT, buff=0.18)
        options.add(VGroup(dot, words))
    card.add(options)
    return card, options


class Wrist(VGroup):
    """Side section. Pressure lowers the skin and narrows the soft vessel locally."""

    def __init__(self):
        super().__init__()
        self.pressure = ValueTracker(0)
        self.touch = ValueTracker(0)
        self.wave_x = ValueTracker(-5.2)
        self.wave_strength = ValueTracker(1)
        xs = np.linspace(-5.95, 5.95, 96)

        def contact_profile():
            return np.exp(-((xs - 0.95) / 1.13) ** 4)

        def skin_geometry(section):
            top = -0.36 - 0.56 * self.pressure.get_value() * contact_profile()
            edge = [point(x, y) for x, y in zip(xs, top)]
            section.set_points_as_corners([*edge, point(5.95, -2.52), point(-5.95, -2.52), edge[0]])

        def vessel_edges(x):
            squeeze = self.pressure.get_value() * np.exp(-((x - 0.95) / 1.13) ** 4)
            wave = np.exp(-((x - self.wave_x.get_value()) / 0.69) ** 2) * self.wave_strength.get_value()
            radius = (0.34 + 0.23 * wave) * (1 - 0.84 * squeeze)
            center = -1.41 - 0.20 * squeeze
            return center, radius

        def vessel_geometry(tube):
            center, radius = vessel_edges(xs)
            upper = [point(x, y) for x, y in zip(xs, center + radius)]
            lower = [point(x, y) for x, y in zip(xs, center - radius)]
            tube.set_points_as_corners([*upper, *lower[::-1], upper[0]])

        def pulse_geometry(band):
            x = self.wave_x.get_value()
            wave_xs = np.linspace(x - 0.64, x + 0.64, 24)
            center, radius = vessel_edges(wave_xs)
            dome = radius * np.sin(np.linspace(0, PI, len(wave_xs))) ** 0.75
            upper = [point(a, b) for a, b in zip(wave_xs, center + dome)]
            lower = [point(a, b) for a, b in zip(wave_xs, center - dome)]
            band.set_points_as_corners([*upper, *lower[::-1], upper[0]])
            band.set_fill(opacity=0.88 * self.wave_strength.get_value())

        self.skin = VMobject(stroke_color=OUTLINE, stroke_width=3, fill_color=SKIN, fill_opacity=1)
        self.tube = VMobject(stroke_color=CORAL, stroke_width=4, fill_color=BLOOD, fill_opacity=1)
        self.pulse_band = VMobject(stroke_width=0, fill_color=CORAL_LIGHT)
        self.wave = round_mark(ORIGIN, 0.20, HEART_CONTRACTED, width=5)
        self.tap = round_mark(point(0.82, -0.34), 0.19, CORAL_LIGHT, width=4)
        self.fingers = VGroup(*[
            RoundedRectangle(width=0.87, height=2.17, corner_radius=0.39, color=TEXT,
                             stroke_width=3.5, fill_color="#303848", fill_opacity=1).move_to(point(x, 0.92 + rise))
            for x, rise in ((0.51, 0.0), (1.44, 0.14))
        ])
        self.finger_bases = [finger.get_center().copy() for finger in self.fingers]
        self.skin.add_updater(skin_geometry, call_updater=True)
        self.tube.add_updater(vessel_geometry, call_updater=True)
        self.pulse_band.add_updater(pulse_geometry, call_updater=True)
        self.wave.add_updater(self.follow_wave, call_updater=True)
        self.fingers.add_updater(self.follow_pressure)
        self.add(self.skin, self.tube, self.pulse_band, self.wave, self.fingers, self.tap)

    def follow_wave(self, wave):
        x = self.wave_x.get_value()
        depth = self.pressure.get_value() * np.exp(-((x - 0.95) / 1.13) ** 4)
        wave.move_to(point(x, -1.41 - 0.20 * depth))
        wave.set_stroke(opacity=self.wave_strength.get_value() * (1 - 0.96 * depth))
        tap = np.exp(-((x - 0.95) / 0.58) ** 2) * (1 - self.pressure.get_value())
        self.tap.set_stroke(opacity=tap, width=4 + 3 * tap)

    def follow_pressure(self, fingers):
        for finger, base in zip(fingers, self.finger_bases):
            hover_gap = base[1] - 0.725
            finger.move_to(base + DOWN * (hover_gap + 0.56 * self.pressure.get_value())
                           * self.touch.get_value())

    def prepare(self, wave_x, contact=0):
        self.touch.set_value(contact)
        self.wave_x.set_value(wave_x)
        self.update(0)
        return self


def oxygen_stream(paths, spacing=0.14, speed=0.7):
    """Packets of oxygen enter or travel along the visible routes."""
    dots = VGroup(*[Dot(radius=0.09, color="#70EBE5") for _ in paths for _ in range(5)])
    clock = ValueTracker(0)
    clock.add_updater(lambda t, dt: t.increment_value(dt * speed))

    def flow(group):
        for i, path in enumerate(paths):
            for j, dot in enumerate(group[5 * i:5 * (i + 1)]):
                p = (clock.get_value() - j * spacing - i * 0.12) % 1
                dot.move_to(path.point_from_proportion(p))
                dot.set_opacity(min(1, p * 12, (1 - p) * 12))

    dots.add_updater(flow, call_updater=True)
    return clock, dots


def nerve_glow(body):
    ring = Ellipse(width=1.16, height=0.7, color=GOLD, stroke_width=5).move_to(body.brain)
    return ring


def working_arcs(body):
    return VGroup(*[
        Arc(radius=radius, start_angle=-0.45, angle=1.1, color=GREEN, stroke_width=4)
        .move_arc_center_to(muscle.get_center())
        for muscle in body.muscles for radius in (0.47, 0.65)
    ])


def recovery_pace(t):
    # The lesson's three sample observations give the resting limit and the first-minute drop.
    # This interpolates the teaching example on an untimed axis, with no age or rate norms.
    remaining = (AFTER_A_MINUTE - QUIET) / (AFTER_MOVING - QUIET)
    return QUIET + (AFTER_MOVING - QUIET) * remaining ** t


def recovery_picture():
    plot = Plot(box=(1.94, 6.20, -2.12, 2.21), xr=(0, 3), yr=(20, 36),
                color=OUTLINE)
    plot.add(label("schematic pace", 3.42, 2.56, TEXT, 29))
    baseline = plot.hline(QUIET, color=TEXT)
    baseline.add(label("quiet pace", 3.25, -1.25, TEXT, 28))
    return plot, baseline


def comparison():
    plot = Plot(box=(1.94, 6.32, -1.95, 2.45), xr=(0, 3), yr=(0, 36), color=OUTLINE)
    bars, names = VGroup(), VGroup()
    for x, count, name in ((0.5, QUIET, "Quiet"), (1.5, AFTER_MOVING, "After\nmoving"),
                           (2.5, AFTER_A_MINUTE, "After\n1 min")):
        bottom, top = plot.pt(x, 0), plot.pt(x, count)
        bar = RoundedRectangle(width=0.86, height=top[1] - bottom[1], corner_radius=0.13,
                               color=CORAL_LIGHT, stroke_width=2.5, fill_color=BLOOD, fill_opacity=1)
        bars.add(bar.move_to((bottom + top) / 2 + UP * 0.045))
        names.add(T(name, 28, TEXT).next_to(bottom, DOWN, buff=0.20))
    return plot, bars, names, label("one heart shifting", 4.13, 2.93, TEXT, 33)


class S00Hook(SpokenScene):
    def construct(self):
        body = Body()
        timer = timer_ring(0.19)
        self.add(body, timer, scope())
        rate, _, phase, _ = circulation(self, body)
        self.add(wrist_pulse(body, phase))
        self.at("your heart beats")
        self.at("why can you")
        wrist_question = label("Why the wrist tap?", 2.83, 2.64, TEXT, 38)
        self.play(FadeIn(wrist_question), run_time=0.34)
        self.at("watch each beat")
        self.at("its pace shifts")
        self.play(rate.animate.set_value(1.65), run_time=1.43)
        self.at("a timer turns")
        self.play(FadeOut(wrist_question), timer.animate.set_stroke(opacity=0.85), run_time=0.65)
        self.play(rate.animate.set_value(REST_RHYTHM), run_time=1.0)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Heartbeats on the Move"
    TITLE = "Heartbeats on the Move"

    def construct(self):
        body = Body()
        timer = timer_ring(0.85)
        self.add(body, timer, scope())
        _, _, phase, _ = circulation(self, body)
        self.add(wrist_pulse(body, phase))
        first, second = self.TITLE.rsplit(" the ", 1)
        title = T(first + "\nthe " + second, 47, TEXT, font=TITLE_FONT).move_to(point(3.88, 0.82))
        rule = Line(point(2.37, -0.35), point(5.39, -0.35), color=GOLD, stroke_width=4)
        self.play(FadeOut(timer), run_time=0.2)
        self.play(FadeIn(title), Create(rule), run_time=0.27)
        self.wait(1.53)


class S02HeartAndPulse(SpokenScene):
    def construct(self):
        body = Body()
        self.add(body, scope())
        self.at("the heart is")
        self.play(Transform(body, Body().focus()), run_time=0.88)
        _, _, phase, _ = circulation(self, body)
        heart = label("heart", -0.02, 1.35, CORAL_LIGHT)
        lungs = label("lungs", -0.02, 2.15, TEAL)
        fist = round_mark(point(-1.35, 1.89), 0.56, TEXT, width=5)
        fist_size = T("fist size", 28, TEXT).next_to(fist, DOWN, buff=0.17)
        self.at("muscular pump")
        self.play(FadeIn(heart), run_time=0.62)
        self.at("the size of")
        self.play(Create(fist), FadeIn(fist_size), run_time=0.64)
        self.at("it sits behind")
        sternum = Line(point(-3.70, 1.78), point(-3.70, 0.65), color=TEXT, stroke_width=4)
        self.play(FadeOut(fist), FadeOut(fist_size), Create(sternum), FadeIn(lungs), run_time=0.79)
        self.at("tilts slightly left")
        tilt = ArcBetweenPoints(point(-3.83, 0.55), point(-3.16, 0.14), angle=0.4,
                                color=CORAL_LIGHT, stroke_width=4)
        self.play(FadeOut(sternum), Create(tilt), run_time=0.78)
        self.at("each squeeze pushes")
        self.play(FadeOut(tilt), FadeOut(heart), FadeOut(lungs), run_time=0.52)
        self.add(wrist_pulse(body, phase))
        self.at("near the skin")
        pulse_label = label("pulse", 2.31, 0.42, CORAL_LIGHT, 34)
        self.play(FadeIn(pulse_label), run_time=0.48)
        self.finish()


class S03SafeSpots(SpokenScene):
    def construct(self):
        body = Body().focus()
        self.add(body, scope())
        _, _, phase, _ = circulation(self, body)
        self.at("just left of")
        chest = Ellipse(width=1.28, height=1.45, color=CORAL_LIGHT, stroke_width=4).move_to(body.heart)
        chest.add_updater(lambda m: m.set_stroke(width=3.8 + 4.5 * beat_squeeze(phase.get_value())))
        self.play(Create(chest), run_time=0.74)
        self.at("skip the thumb")
        self.play(FadeOut(chest), run_time=0.34)
        thumb = round_mark(body.thumb.get_center(), 0.17, CORAL_LIGHT, width=5)
        original = thumb.copy()
        thumb.add_updater(lambda m: m.become(original.copy().scale(1 + 1.05 * (phase.get_value() % 1))
                                             .set_stroke(opacity=0.92 * (1 - phase.get_value() % 1))))
        thumb_note = label("thumb has own pulse", 3.78, 0.77, TEXT)
        self.play(FadeIn(thumb), FadeIn(thumb_note), run_time=0.48)
        self.at("never press the neck")
        self.play(FadeOut(thumb), FadeOut(thumb_note), run_time=0.28)
        center = body.neck.get_center()
        no_neck = VGroup(round_mark(center, 0.34, CORAL, width=6),
                         Line(center + UL * 0.23, center + DR * 0.23, color=CORAL, stroke_width=6))
        neck_note = label("never press neck", 1.47, 1.96, TEXT, 34)
        self.play(Create(no_neck), FadeIn(neck_note), run_time=0.53)
        self.at("blood flow to")
        self.play(no_neck.animate.set_stroke(width=8), run_time=0.65)
        self.play(FadeOut(no_neck), FadeOut(neck_note), run_time=0.47)
        self.finish()


class S04PredictPressure(SpokenScene):
    def construct(self):
        body = Body().focus()
        self.add(body, scope())
        _, _, phase, _ = circulation(self, body)
        markers = wrist_pulse(body, phase)
        self.add(markers)
        wrist = Wrist().prepare(-5.16)
        self.at("sometimes a wrist")
        self.play(FadeOut(body), FadeOut(markers), FadeIn(wrist, scale=0.82, target_position=body.wrist),
                  run_time=0.85)
        self.play(wrist.wave_x.animate.set_value(5.1), run_time=3.08, rate_func=linear)
        self.at("pressing harder might")
        wrist.wave_x.set_value(-5.3)
        self.play(wrist.wave_x.animate.set_value(4.5), run_time=3.14, rate_func=linear)
        self.at("to feel that tap")
        card, options = question()
        wrist.wave_x.set_value(-5.3)
        self.play(FadeIn(card.question), wrist.wave_x.animate.set_value(-1.16), run_time=1.45,
                  rate_func=linear)
        self.at("press firmly into")
        self.play(FadeIn(options[0]), wrist.wave_x.animate.set_value(-0.18), run_time=0.85,
                  rate_func=linear)
        self.at("rest two fingers")
        self.play(FadeIn(options[1]), wrist.wave_x.animate.set_value(0.60),
                  run_time=0.53, rate_func=linear)
        lead_out = self.narration_s + 0.35 - self.elapsed()
        self.play(wrist.wave_x.animate.set_value(PAUSED_WAVE_X), run_time=lead_out, rate_func=linear)
        self.finish()


class S05PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        card, _ = question()
        self.add(Wrist().prepare(PAUSED_WAVE_X), card, scope())
        self.wait(4.5)


class S06RevealPressure(SpokenScene):
    def construct(self):
        wrist = Wrist().prepare(PAUSED_WAVE_X)
        card, options = question()
        self.add(wrist, card, scope())
        self.at("lightly")
        self.play(options[1][0].animate.set_fill(TEXT, opacity=1), wrist.wave_x.animate.set_value(5.10),
                  run_time=0.58, rate_func=linear)
        self.at("that can feel surprising")
        self.play(FadeOut(card), wrist.touch.animate.set_value(1), run_time=1.15)
        self.at("pressing harder feels")
        wrist.wave_x.set_value(-5.1)
        self.play(wrist.pressure.animate.set_value(0.76), wrist.wave_x.animate.set_value(-0.26),
                  run_time=2.4, rate_func=linear)
        self.at("instead pressing too")
        squished = label("squished vessel", 0.93, -3.08, CORAL_LIGHT, 34)
        self.play(wrist.pressure.animate.set_value(1), wrist.wave_x.animate.set_value(0.96),
                  run_time=1.52, rate_func=linear)
        self.play(FadeIn(squished), wrist.wave_strength.animate.set_value(0.15), run_time=0.62)
        self.at("hide the tap")
        self.play(wrist.wave_x.animate.set_value(4.85), run_time=1.35, rate_func=linear)
        self.at("a light touch")
        light = label("light touch", 0.93, -3.08, TEXT, 34)
        wrist.wave_x.set_value(-3.15)
        self.play(wrist.pressure.animate.set_value(0), wrist.wave_strength.animate.set_value(1),
                  wrist.wave_x.animate.set_value(0.67), swap(squished, light, 0.95),
                  run_time=1.18, rate_func=linear)
        self.play(wrist.wave_x.animate.set_value(4.6), run_time=1.13, rate_func=linear)
        self.finish()


class S07OxygenAndGuidingIdea(SpokenScene):
    def construct(self):
        wrist = Wrist().prepare(4.60, contact=1)
        self.add(wrist, scope())
        body = Body()
        self.at("the blood itself")
        self.play(FadeOut(wrist), FadeIn(body, scale=1.04), run_time=0.8)
        _, _, phase, _ = circulation(self, body)
        markers = wrist_pulse(body, phase)
        self.add(markers)
        self.at("each breath draws")
        self.remove(markers)
        air_clock, air = oxygen_stream([body.airway], speed=0.67)
        self.add(air_clock, air)
        self.at("bringing oxygen")
        oxygen = label("oxygen", 2.18, 1.23, "#70EBE5", 36)
        self.play(FadeIn(oxygen), run_time=0.53)
        self.at("in the lungs blood")
        self.play(FadeOut(air), body.pickup_path.animate.set_stroke(opacity=1), run_time=0.63)
        self.remove(air_clock)
        pickup_clock, pickup = oxygen_stream([body.pickup_path], speed=0.63)
        self.add(pickup_clock, pickup)
        self.at("for muscles and")
        muscle_note = label("muscles", 1.33, -1.99, GREEN, 34)
        self.play(FadeOut(oxygen), body.leg_path.animate.set_stroke(opacity=1), body.muscles.animate.set_opacity(0.88),
                  run_time=0.73)
        arm_delivery = body.arm_path.get_subcurve(0.01, 0.37)
        clock, delivery = oxygen_stream([arm_delivery, body.leg_path], speed=0.64)
        self.add(clock, delivery)
        self.play(FadeIn(muscle_note), run_time=0.42)
        self.at("a heart changes speed")
        rule = fit_text("A heart changes speed\nto match what the\nbody is doing.", max_w=4.55, size=37,
                        min_size=30, max_lines=3).move_to(point(3.72, 0.93))
        self.play(FadeOut(muscle_note), FadeIn(rule), run_time=0.72)
        self.finish()


class S08SpeedingUp(SpokenScene):
    def construct(self):
        body = Body().delivery()
        self.add(body, scope())
        rhythm, breathing, phase, _ = circulation(self, body)
        arcs = working_arcs(body)
        arcs.add_updater(lambda group: group.set_stroke(opacity=0.25 + 0.67 * beat_squeeze(phase.get_value())))
        self.at("during brisk marching")
        self.play(Create(arcs), body.muscles.animate.set_fill(GREEN, opacity=0.83), run_time=1.1)
        self.at("working leg and arm")
        working = label("working muscles", 3.27, -1.62, GREEN, 36)
        self.play(FadeIn(working), run_time=0.62)
        self.at("brain and nerve")
        glow = nerve_glow(body)
        signals = label("brain signals", 1.58, 2.71, GOLD, 34)
        self.play(body.brain.animate.set_opacity(1), Create(glow), FadeOut(working), run_time=0.65)
        self.play(FadeIn(signals), run_time=0.43)
        self.at("match the heart")
        signal_path = route((-3.76, 2.92), (-3.73, 2.34), (-3.58, 1.86), (-3.43, 1.18),
                            color=GOLD, width=4)
        self.play(Create(signal_path), rhythm.animate.set_value(ACTIVE_RHYTHM),
                  breathing.animate.set_value(0.59), run_time=1.52)
        self.at("the heart pumps")
        self.play(FadeOut(glow), FadeOut(signals), FadeOut(signal_path), FadeOut(arcs),
                  body.brain.animate.set_opacity(0), run_time=0.65)
        self.at("carrying oxygen through")
        clock, dots = oxygen_stream([body.arm_path.get_subcurve(0.01, 0.37), body.leg_path], speed=0.87)
        self.add(clock, dots)
        self.finish()


class S09GradualSettling(SpokenScene):
    def construct(self):
        body = Body().delivery()
        body.muscles.set_fill(GREEN, opacity=0.83)
        self.add(body, scope())
        rhythm, breathing, _, _ = circulation(self, body, ACTIVE_RHYTHM, 0.59)
        arcs = working_arcs(body).set_opacity(0.60)
        self.add(arcs)
        self.at("when movement stops")
        self.play(FadeOut(arcs), body.muscles.animate.set_fill(MUSCLE_FILL), run_time=1.57)
        self.at("the heart does not")
        self.play(rhythm.animate.set_value(1.82), breathing.animate.set_value(0.51), run_time=2.44)
        self.at("calming brain signals")
        glow = nerve_glow(body)
        calming = label("calming signals", 1.83, 2.68, GOLD, 34)
        self.play(Create(glow), body.brain.animate.set_opacity(1), run_time=0.61)
        self.play(FadeIn(calming), run_time=0.40)
        self.at("the heart ease")
        self.play(rhythm.animate.set_value(1.58), breathing.animate.set_value(0.42), run_time=1.68)
        self.play(FadeOut(glow), FadeOut(calming), body.brain.animate.set_opacity(0), run_time=0.44)
        self.at("then the pace settles")
        plot, baseline = recovery_picture()
        self.play(FadeIn(plot), FadeIn(baseline), run_time=0.35)
        curve = plot.curve(recovery_pace, color=CORAL_LIGHT, width=7)
        self.play(Create(curve), rhythm.animate.set_value(1.32), breathing.animate.set_value(0.36),
                  run_time=2.58, rate_func=linear)
        self.at("while muscles recover")
        recovery = label("muscles recovering", -0.90, -2.20, GREEN, 29)
        self.play(FadeIn(recovery), body.muscles.animate.set_opacity(0.68), run_time=0.64)
        self.finish()


class S10FairTimerMath(SpokenScene):
    def construct(self):
        body = Body().delivery()
        body.muscles.set_opacity(0.68)
        seated = Body(seated=True)
        plot, baseline = recovery_picture()
        curve = plot.curve(recovery_pace, color=CORAL_LIGHT, width=7)
        self.add(body, plot, baseline, curve, scope())
        self.at("a timer turns")
        ring = timer_ring(0.76)
        self.play(FadeOut(baseline), run_time=0.25)
        self.play(ReplacementTransform(curve, ring), FadeOut(plot), run_time=0.98)
        self.remove(body)
        self.add(seated)
        circulation(self, seated)
        trace = Arc(radius=TIMER_R, start_angle=PI / 2, angle=-TAU / 4,
                    arc_center=TIMER_AT, color=TEXT, stroke_width=10)
        seconds = T("15 seconds", 34, TEXT).move_to(TIMER_AT)
        self.at("keep every count")
        self.play(Create(trace, rate_func=linear), FadeIn(seconds), run_time=1.75)
        self.at("a minute contains")
        quarter_arcs = timer_quarters()
        self.play(FadeOut(ring), ReplacementTransform(trace, quarter_arcs[0]), run_time=0.44)
        self.play(LaggedStart(*[Create(a) for a in quarter_arcs[1:]], lag_ratio=0.72), run_time=2.22)
        self.at("multiply your count")
        formula = T("count × 4\n≈ beats/min", 36, TEXT).move_to(TIMER_AT + UP * 0.19)
        self.play(swap(seconds, formula, 0.68), run_time=0.68)
        self.at("in a made")
        sample, terms = timer_sample()
        self.play(swap(formula, sample, 0.65))
        self.at("22 times")
        self.play(FadeIn(terms[0]), run_time=0.30)
        self.at("4 equals")
        self.play(FadeIn(terms[1]), run_time=0.26)
        self.at("equals 88")
        self.play(FadeIn(terms[2]), run_time=0.29)
        self.finish()


class S11VariationAndReturn(SpokenScene):
    def construct(self):
        body = Body(seated=True)
        self.add(body, scope())
        rhythm, _, _, breathing_phase = circulation(self, body, breath_rate=0.29)
        plot, bars, names, heading = comparison()
        sample, equation = timer_sample()
        ring = timer_quarters()
        self.add(sample, equation, ring)
        self.at("sample numbers are")
        self.play(FadeOut(sample), FadeOut(equation), FadeOut(ring), run_time=0.47)
        note = label("Samples are never targets", 4.13, 2.93, TEXT, 29)
        self.play(FadeIn(plot), FadeIn(names), FadeIn(note), run_time=0.48)
        self.play(LaggedStart(*(GrowFromEdge(bar, DOWN) for bar in bars), lag_ratio=0.65),
                  run_time=2.53)
        self.play(swap(note, heading, 0.58))
        self.at("even at rest")
        breathing = label("breathing link", -0.41, 1.73, TEAL, 30)
        breathing_phase.set_value(0)
        rhythm.add_updater(lambda v: v.set_value(REST_RHYTHM + 0.22 * np.sin(TAU * breathing_phase.get_value())))
        self.play(FadeIn(breathing), run_time=0.50)
        self.at("breathing in and")
        breathing_phase.set_value(0.08)
        self.at("the bars let")
        rhythm.clear_updaters()
        rhythm.set_value(REST_RHYTHM)
        self.play(FadeOut(breathing), run_time=0.26)
        for bar in bars:
            self.play(bar.animate.set_fill(CORAL, opacity=0.86), run_time=0.4)
            self.play(bar.animate.set_fill(BLOOD), run_time=0.52)
        self.at("resting or moving")
        self.finish()


class S12End(EndCard):
    LINE = "A heart changes speed to match what the body is doing."
