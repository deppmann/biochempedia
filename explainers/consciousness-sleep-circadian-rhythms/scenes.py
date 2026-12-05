"""How the Brain Times Sleep, in one side-view sleep lab.

BLUE: brain waves and sleep stages. TEAL: eye recording. VIOLET: chin
muscle tone. CORAL: sleep pressure. GOLD: daylight and the brain clock.
TEXT: questions and responses. The assays and timelines are schematic.
"""

from bp_parts import *
from bp_style import EndCard


VIOLET = "#A888E0"
CORAL = "#FC786D"
SHELL = "#40566A"
SCREEN = "#233649"
BAY = "#202C3B"
CLOTH = "#737F96"
SKIN = "#DAD6CD"
NIGHT = "#263A59"
DAY = "#856843"
BED_X = -4.72
BED_Y = -1.20
STANDARD = (-2.76, 4.14)
WIDE = (-2.76, 6.45)
DAY_BOUNDS = (-2.38, 5.95, -0.95, 2.17)
QUESTION = "Whose sleep pressure is higher?"
QUESTION_STYLE = dict(color=TEXT, size=41, y=-3.12)


def pt(x, y):
    return np.array([x, y, 0.0])


def panel(w, h, x, y, fill, edge=SHELL, radius=0.19):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=fill, fill_opacity=1,
        stroke_color=edge, stroke_width=2.5,
    ).move_to(pt(x, y))


def lab_bed(x=BED_X, y=BED_Y, scale=1, raised=0, eyes_closed=True):
    """The head and backrest turn about the same bed hinge in each bay."""
    hinge = pt(0, 0)
    foot = panel(1.64, 0.29, 0.83, -0.08, "#A5B2BD", SHELL, radius=0.09)
    back = panel(1.63, 0.29, -0.82, -0.08, "#A5B2BD", SHELL, radius=0.09)
    pillow = Ellipse(width=0.75, height=0.26, color=TEXT, stroke_width=1.2,
                     fill_color="#A6B8CB", fill_opacity=1).move_to(pt(-1.17, 0.13))
    torso = RoundedRectangle(width=1.12, height=0.38, corner_radius=0.16,
                            stroke_width=0, fill_color=CLOTH, fill_opacity=1).move_to(pt(-0.43, 0.25))
    head = Ellipse(width=0.61, height=0.51, stroke_width=0, fill_color=SKIN,
                   fill_opacity=1).move_to(pt(-1.14, 0.38)).rotate(-0.16)
    hair = Arc(radius=0.25, start_angle=0.64 * PI, angle=0.91 * PI,
              arc_center=pt(-1.16, 0.38), stroke_color="#757581", stroke_width=8)
    nose = Polygon(pt(-1.14, 0.63), pt(-1.03, 0.69), pt(-0.99, 0.59),
                   stroke_width=0, fill_color=SKIN, fill_opacity=1)
    eye = (Line(pt(-1.18, 0.53), pt(-1.075, 0.55), stroke_color=BG, stroke_width=2.5)
           if eyes_closed else Dot(pt(-1.13, 0.545), radius=0.038, color=BG))
    hand = Line(pt(-0.78, 0.31), pt(-0.09, 0.30), stroke_color=SKIN, stroke_width=9)
    upper = VGroup(back, pillow, torso, head, hair, nose, eye, hand)
    upper.rotate(-raised, about_point=hinge)
    legs = RoundedRectangle(width=1.61, height=0.35, corner_radius=0.13,
                            stroke_width=0, fill_color=CLOTH, fill_opacity=1).move_to(pt(0.76, 0.19))
    frame = VGroup(
        Line(pt(-1.50, -0.25), pt(1.51, -0.25), color=SHELL, stroke_width=10),
        Line(pt(-0.80, -0.31), pt(0.43, -0.99), color=GREY, stroke_width=6),
        Line(pt(0.79, -0.31), pt(-0.43, -0.99), color=GREY, stroke_width=6),
        Line(pt(-1.18, -1.01), pt(1.18, -1.01), color=SHELL, stroke_width=10),
    )
    wheels = VGroup(*[Circle(radius=0.12, color=GREY, stroke_width=2.5,
                             fill_color=SCREEN, fill_opacity=1).move_to(pt(k, -1.13))
                      for k in (-0.96, 0.96)])
    group = VGroup(frame, wheels, foot, legs, upper)
    group.scale(scale, about_point=ORIGIN).shift(pt(x, y))
    group.eye = eye
    group.hand = hand
    group.head = head
    return group


def clock_face(x, y, radius, phase):
    """An analog daily clock with an unnumbered face and an advancing hand."""
    center = pt(x, y)
    face = Circle(radius=radius, color=GOLD, stroke_width=3.2,
                  fill_color=BG, fill_opacity=0.86).move_to(center)
    ticks = VGroup()
    for a in np.linspace(0, TAU, 12, endpoint=False):
        direction = pt(np.sin(a), np.cos(a))
        ticks.add(Line(center + radius * 0.81 * direction, center + radius * 0.93 * direction,
                       stroke_color=GOLD, stroke_width=2.0))
    hand = always_redraw(lambda: Line(
        center, center + radius * 0.70 * pt(np.sin(phase.get_value()), np.cos(phase.get_value())),
        stroke_color=GOLD, stroke_width=5,
    ))
    return VGroup(face, ticks, hand, Dot(center, radius=radius * 0.08, color=GOLD))


def lab_window(phase, day=False):
    x, y = 5.43, 0.33
    sky = panel(2.04, 4.53, x, y, DAY if day else NIGHT)
    mullion = Line(pt(x - 0.98, -0.58), pt(x + 0.98, -0.58), color=SHELL, stroke_width=4)
    sill = Line(pt(x - 1.10, -1.95), pt(x + 1.10, -1.95), color=SHELL, stroke_width=7)
    dial_face = clock_face(x, 0.64, 0.79, phase)
    return VGroup(sky, mullion, sill, dial_face), sky


def monitor(span=STANDARD):
    x0, x1 = span
    x = (x0 + x1) / 2
    case = panel(x1 - x0, 5.23, x, 0.28, SHELL, "#647F91")
    screen = panel(x1 - x0 - 0.35, 4.88, x, 0.28, SCREEN, SCREEN, radius=0.12)
    foot = Line(pt(x - 0.72, -2.56), pt(x + 0.72, -2.56), color=SHELL, stroke_width=7)
    return VGroup(case, screen, foot)


def schematic():
    return scope_tag(size=28, color=TEXT)


def bracket(x0, x1, y, color=TEXT, down=True):
    end = -0.13 if down else 0.13
    return VGroup(
        Line(pt(x0, y), pt(x1, y), color=color, stroke_width=2.5),
        Line(pt(x0, y), pt(x0, y + end), color=color, stroke_width=2.5),
        Line(pt(x1, y), pt(x1, y + end), color=color, stroke_width=2.5),
    )


def label(text, x, y, color=TEXT, size=30, **kwargs):
    return T(text, size=size, color=color, **kwargs).move_to(pt(x, y))


def polyline(points, color, width=5, opacity=1):
    return VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity,
                    fill_opacity=0).set_points_as_corners(points)


def eeg(x0, x1, y, phase, mode, height, seconds=1.9, width=5.5):
    """Compute EEG samples using representative frequencies from the lesson's stage table.

    The blend moves from beta (17 Hz) to alpha (9 Hz) to delta (1.4 Hz).
    Heights are illustrative voltages, and the display has no quantitative axes.
    """
    x = np.linspace(x0, x1, 260)
    t = np.linspace(0, seconds, len(x))

    def draw():
        u = t + phase.get_value()
        stage = mode.get_value()
        slow = np.sin(TAU * 1.4 * u) + 0.13 * np.sin(TAU * 2.8 * u + 0.7)
        relaxed = 0.29 * np.sin(TAU * 9 * u)
        waking = 0.22 * np.sin(TAU * 17 * u) + 0.06 * np.sin(TAU * 24 * u + 0.4)
        blend = np.clip(stage, 0, 1)
        delta = np.clip(stage - 1, 0, 1)
        wave = (1 - delta) * ((1 - blend) * waking + blend * relaxed) + delta * slow
        return polyline(np.c_[x, y + height * wave, np.zeros_like(x)], BLUE, width)

    return always_redraw(draw)


# Each row is one illustrative cycle. The normalized durations reflect the lesson:
# N3 concentrates early and REM intervals lengthen toward morning. No time scale is implied.
CYCLES = (
    ((0.12, 1), (0.18, 2), (0.43, 3), (0.14, 2), (0.13, 0)),
    ((0.25, 2), (0.31, 3), (0.22, 2), (0.22, 0)),
    ((0.34, 2), (0.14, 3), (0.23, 2), (0.29, 0)),
    ((0.57, 2), (0.43, 0)),
    ((0.48, 2), (0.52, 0)),
)


def night_strip(x0, x1, low, high, progress=5, width=4, emphasize=()):
    """Build a hypnogram from stage intervals, with separate REM and N3 rails."""
    def at(t, stage):
        return pt(x0 + (x1 - x0) * t / len(CYCLES), high - stage / 3 * (high - low))

    points, segments = [], []
    for cycle, stages in enumerate(CYCLES):
        start = float(cycle)
        for length, stage in stages:
            if start >= progress:
                break
            end = min(start + length, progress)
            a, b = at(start, stage), at(end, stage)
            points.extend([a, b])
            if stage in emphasize:
                band_height = 0.37 if stage == 3 else 0.32
                if end - start > 0.005:
                    offset = UP * band_height if stage == 3 else DOWN * band_height
                    segments.append(Polygon(a, b, b + offset, a + offset,
                                            stroke_width=0, fill_color=BLUE, fill_opacity=0.55))
                segments.append(Line(a, b, color=BLUE, stroke_width=width + 5))
            start += length
    return VGroup(polyline(points, BLUE, width, 0.73), *segments) if points else VGroup()


def night_endpoints():
    return VGroup(label("Bedtime", -1.67, -1.87), label("Morning", 5.19, -1.87))


def night_deep_label():
    return label("Deep N3", 0.28, -1.79, BLUE)


def hook_picture(phase, mode, clock, progress, day=False):
    bed = lab_bed()
    window, sky = lab_window(clock, day)
    case = monitor()
    wave = eeg(-2.27, 3.67, 0.67, phase, mode, 1.10)
    rail = always_redraw(lambda: night_strip(-2.28, 3.65, -1.78, -1.13, progress.get_value(), 3.2))
    return bed, window, case, wave, rail, sky


def recording_channel(index, phase):
    colors = (BLUE, TEAL, VIOLET)
    y = (1.14, -0.04, -1.22)[index]
    if index == 0:
        return eeg(-2.30, 6.01, y, phase, ValueTracker(0), 1.38, width=4.1)

    x = np.linspace(-2.30, 6.01, 250)
    t = np.linspace(0, 1.9, len(x))

    def draw():
        u = t + phase.get_value()
        if index == 1:
            # Biphasic pulses represent a burst of eye movements on a qualitative record.
            offset = (u + 0.11) % 0.58 - 0.29
            v = 6.0 * offset * np.exp(-((offset / 0.075) ** 2))
        else:
            # Fast, low-amplitude activity on a separate muscle channel.
            v = 0.11 * np.sin(TAU * 19 * u) + 0.056 * np.sin(TAU * 29 * u + 0.7)
        return polyline(np.c_[x, y + v, np.zeros_like(x)], colors[index], 4.1)

    return always_redraw(draw)


def sensors():
    points = (pt(-6.02, -0.64), pt(-5.85, -0.66), pt(-5.65, -0.77))
    pads = VGroup(*[Dot(p, radius=0.071, color=c, stroke_color=BG, stroke_width=1.4)
                    for p, c in zip(points, (BLUE, TEAL, VIOLET))])
    wires = [
        polyline([p, pt(-5.14 + i * 0.19, 0.98 - i * 0.46),
                  pt(-3.27, 0.98 - i * 0.46), pt(-2.77, y)], c, width=2.7)
        for i, (p, y, c) in enumerate(zip(points, (1.14, -0.04, -1.22), (BLUE, TEAL, VIOLET)))
    ]
    return pads, wires


def firing_cells(sync, phase):
    centers = [pt(-5.96 + 0.74 * col, 0.54 + 0.69 * row)
               for row in range(3) for col in range(4)]
    bodies = VGroup(*[Circle(radius=0.235, stroke_color=BLUE, stroke_width=2.1,
                            fill_color=SCREEN, fill_opacity=1).move_to(c) for c in centers])
    dots = VGroup()
    for i, p in enumerate(centers):
        size_phase = 1.21 * i

        def spike(c=p, a=size_phase):
            theta = TAU * 1.4 * (0.93 + phase.get_value()) + a * (1 - sync.get_value())
            firing = (0.5 + 0.5 * np.sin(theta)) ** 9
            return Dot(c, radius=0.042 + 0.135 * firing, color=BLUE,
                       fill_opacity=0.25 + 0.75 * firing)

        dots.add(always_redraw(spike))
    return VGroup(bodies, dots)


def pressure_awake(hour):
    """Illustrative normalized Process S, with a saturating buildup during waking."""
    return 1 - 0.86 * np.exp(-hour / 9.5)


def wake_signal(hour):
    """Illustrative Process C, using the lesson's roughly 24-hour day and evening maximum."""
    return 0.45 + 0.37 * np.cos(TAU * (hour - 11.4) / 24)


def day_plot():
    return Plot(DAY_BOUNDS, xr=(0, 16), yr=(0, 1), color="#8398A8", stroke=2.2)


def day_labels():
    # Each label sits just above its own curve, with clearance over the full playback.
    return label("Sleep pressure", -0.36, 1.22, CORAL), label("Wake signal", 3.92, 2.18, GOLD)


def day_strip():
    return night_strip(-2.32, 6.00, -1.84, -1.31, width=3.0)


def trace_fill(plot, fn, tracker, color, depth=None, opacity=0.42):
    """Fill the plotted gauge or add body to a qualitative line as it is drawn."""
    def draw():
        end = tracker.get_value()
        if end <= plot.xr[0] + 0.001:
            return VMobject()
        xs = np.linspace(plot.xr[0], end, 65)
        top = [plot.pt(x, fn(x)) for x in xs]
        lower = [plot.pt(x, plot.yr[0] if depth is None else max(plot.yr[0], fn(x) - depth))
                 for x in reversed(xs)]
        return Polygon(*top, *lower, stroke_width=0, fill_color=color, fill_opacity=opacity)
    return always_redraw(draw)


def day_records(plot, time, wake_time=None):
    wake_time = time if wake_time is None else wake_time
    s = plot.live_curve(pressure_awake, time, CORAL, width=8)
    c = plot.live_curve(wake_signal, wake_time, GOLD, width=8)
    sd = plot.dot(time.get_value, lambda: pressure_awake(time.get_value()), CORAL, CORAL, radius=0.13)
    cd = plot.dot(wake_time.get_value, lambda: wake_signal(wake_time.get_value()), GOLD, GOLD, radius=0.13)
    sf = trace_fill(plot, pressure_awake, time, CORAL, depth=0.20)
    cf = trace_fill(plot, wake_signal, wake_time, GOLD, depth=0.17, opacity=0.52)
    return VGroup(sf, s, sd), VGroup(cf, c, cd)


GAUGE_Y = 0.81


def prediction_bays(asleep=True, awake=True, time=TAU / 4):
    """Return the exact same room for the question, silent hold and reveal."""
    frames = TwoPanel("Asleep", "Still awake", colors=(TEXT, TEXT),
                      top=2.31, bottom=-2.44, gap=0.38, width=12.96, size=34)
    for f in (frames.left_frame, frames.right_frame):
        f.set_fill(BAY, opacity=1).set_stroke(SHELL, width=2.8)
    lx, rx = frames.area("left")[0][0], frames.area("right")[0][0]
    left_bed = lab_bed(lx, -0.94, 0.99, eyes_closed=asleep)
    right_bed = lab_bed(rx, -0.94, 0.99, raised=0.26 if awake else 0, eyes_closed=False)
    gauges = VGroup(*[panel(4.80, 1.42, x, GAUGE_Y, SCREEN, CORAL, radius=0.13) for x in (lx, rx)])
    clock = clock_face(0, 3.04, 0.60, ValueTracker(time))
    return frames, left_bed, right_bed, gauges, clock


def comparison_backdrop():
    return VGroup(*prediction_bays(), schematic())


def prediction_prompt():
    card = question_card(QUESTION, **QUESTION_STYLE)
    back = panel(card.width + 0.80, 0.72, card.get_x(), card.get_y(), SCREEN, SHELL)
    return VGroup(back, card)


def pressure_change(x, y, tracker, sleeping):
    """Two qualitative one-hour paths from the same bedtime level."""
    points = Plot((x - 2.02, x + 2.02, y - 0.54, y + 0.54), (0, 1), (0, 1))
    if sleeping:
        fn = lambda t: 0.53 * np.exp(-0.95 * t)
    else:
        fn = lambda t: 1 - 0.47 * np.exp(-0.78 * t)
    return VGroup(
        VGroup(trace_fill(points, fn, tracker, CORAL, opacity=0.66),
               points.live_curve(fn, tracker, CORAL, width=7.5)),
        Dot(points.pt(0, fn(0)), radius=0.094, color=TEXT),
        points.dot(tracker.get_value, lambda: fn(tracker.get_value()), CORAL, CORAL, radius=0.12),
    )


class S00Hook(SpokenScene):
    def construct(self):
        phase, mode, clock, progress = [ValueTracker(v) for v in (0, 2, 4.2, 0.83)]
        bed, window, case, wave, rail, _ = hook_picture(phase, mode, clock, progress)
        prompt = question_card("Why deep sleep early?", color=TEXT, size=34, y=2.15)
        prompt.question.set_x(0.69)
        self.add(bed, window, case, wave, rail, prompt, schematic())
        self.at("Why does deep sleep")
        self.play(phase.animate.set_value(0.8), run_time=2.60, rate_func=linear)
        self.at("Look at the tall")
        self.play(phase.animate.set_value(1.70), run_time=2.94, rate_func=linear)
        self.at("They cluster near bedtime")
        early = label("Bedtime", -1.42, -0.82, BLUE)
        self.play(FadeIn(early), phase.animate.set_value(2.35), progress.animate.set_value(1.5),
                  run_time=1.66, rate_func=linear)
        self.at("then give way")
        self.play(phase.animate.set_value(3.14), progress.animate.set_value(2.55),
                  mode.animate.set_value(0), run_time=2.47, rate_func=linear)
        self.at("The room gets quiet")
        self.play(phase.animate.set_value(4.43), progress.animate.set_value(5),
                  clock.animate.set_value(5.35), FadeOut(early), run_time=3.86, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    LESSON = "States of Consciousness, Sleep Architecture and Circadian Rhythms"
    TITLE = "How the Brain Times Sleep"

    def construct(self):
        phase, mode, clock, progress = [ValueTracker(v) for v in (4.43, 0, 5.35, 5)]
        bed, window, case, wave, rail, _ = hook_picture(phase, mode, clock, progress)
        title = fit_text(self.TITLE, max_w=6.12, size=41, min_size=33, font=TITLE_FONT)
        title.move_to(pt(0.69, 2.10))
        self.add(bed, window, case, wave, rail, title, schematic())
        self.play(phase.animate.set_value(5.20), run_time=self.narration_s, rate_func=linear)


class S02Recording(SpokenScene):
    def construct(self):
        bed = lab_bed()
        window, _ = lab_window(ValueTracker(5.35))
        case = monitor()
        phase = ValueTracker(5.20)
        old = eeg(-2.27, 3.67, 0.67, phase, ValueTracker(0), 1.10)
        rail = night_strip(-2.28, 3.65, -1.78, -1.13, width=3.2)
        self.add(bed, window, case, old, rail, schematic())
        self.at("Researchers follow those changes")
        self.play(FadeOut(window), FadeOut(rail), phase.animate.set_value(5.51),
                  run_time=1.05)
        self.play(Transform(case, monitor(WIDE)), phase.animate.set_value(5.82), run_time=0.85)
        pads, wires = sensors()
        self.at("sensors on the sleeper")
        self.play(LaggedStart(*[FadeIn(pad) for pad in pads], lag_ratio=0.26), run_time=0.83)
        self.wait(0.38)
        self.play(Create(wires[0]), run_time=1.05)
        brain, eye, muscle = [recording_channel(i, phase) for i in range(3)]
        names = [
            label("Brain waves", -0.99, 1.78, BLUE),
            label("Eye movements", -0.80, 0.46, TEAL),
            label("Chin muscle tone", -0.62, -0.61, VIOLET),
        ]
        self.remove(old)
        self.add(brain)
        self.at("brain waves from the scalp")
        self.play(FadeIn(names[0]), phase.animate.set_value(6.66), run_time=0.88)
        self.play(Create(wires[1]), run_time=0.78)
        self.add(eye)
        self.at("eye movements")
        self.play(FadeIn(names[1]), phase.animate.set_value(6.88), run_time=0.54)
        self.play(Create(wires[2]), run_time=0.62)
        self.add(muscle)
        self.at("tension in the chin")
        self.play(FadeIn(names[2]), phase.animate.set_value(7.05), run_time=1.00)
        self.at("Together these signals")
        self.play(phase.animate.set_value(8.02), run_time=3.05, rate_func=linear)
        self.at("Researchers score")
        scoring = bracket(2.81, 4.97, 1.92)
        interval = label("30 seconds", 3.89, 2.28)
        sides = VGroup(*[Line(pt(x, 1.78), pt(x, -1.62), color=TEXT, stroke_width=2.0,
                              stroke_opacity=0.30) for x in (2.81, 4.97)])
        self.play(Create(scoring), FadeIn(sides), run_time=0.68)
        self.at("30 seconds")
        self.play(FadeIn(interval), phase.animate.set_value(9.04), run_time=2.69, rate_func=linear)
        self.finish()


class S03DeepWaves(SpokenScene):
    def construct(self):
        bed = lab_bed()
        phase, stage = ValueTracker(9.04), ValueTracker(0)
        pads, wires = sensors()
        names = [
            label("Brain waves", -0.99, 1.78, BLUE),
            label("Eye movements", -0.80, 0.46, TEAL),
            label("Chin muscle tone", -0.62, -0.61, VIOLET),
        ]
        other = VGroup(recording_channel(1, phase), recording_channel(2, phase), *names[1:])
        small = recording_channel(0, phase)
        self.add(bed, monitor(WIDE), pads, *wires, small, names[0], other, schematic())
        self.at("Start with the brain waves")
        self.play(FadeOut(other), FadeOut(pads), *[FadeOut(w) for w in wires],
                  FadeOut(names[0]), run_time=0.75)
        self.remove(small)
        wave = eeg(-2.30, 5.99, 0.23, phase, stage, 1.62)
        self.add(wave)
        self.play(Transform(bed, lab_bed(raised=0.10, eyes_closed=False)),
                  phase.animate.set_value(9.83), run_time=1.42, rate_func=linear)
        self.at("When you close your eyes")
        self.play(Transform(bed, lab_bed(raised=0.10)), phase.animate.set_value(10.21),
                  run_time=1.25)
        self.at("the faster waking waves")
        self.play(stage.animate.set_value(1), phase.animate.set_value(10.84),
                  run_time=2.76, rate_func=linear)
        self.at("As you sink")
        self.play(Transform(bed, lab_bed()), phase.animate.set_value(11.20), run_time=1.12)
        sync = ValueTracker(0)
        cells = firing_cells(sync, phase)
        self.play(FadeIn(cells), run_time=0.58)
        self.at("large groups")
        self.play(sync.animate.set_value(1), phase.animate.set_value(12.05),
                  run_time=2.67, rate_func=linear)
        self.at("This produces")
        self.play(stage.animate.set_value(2), phase.animate.set_value(12.91),
                  run_time=1.78, rate_func=linear)
        self.at("waves of stage")
        self.play(FadeOut(cells), FadeIn(label("Deep N3 sleep", 1.85, 2.18, BLUE, 34)),
                  phase.animate.set_value(13.45), run_time=1.18, rate_func=linear)
        self.finish()


class S04NightCycles(SpokenScene):
    def construct(self):
        phase = ValueTracker(13.45)
        wave = eeg(-2.30, 5.99, 0.23, phase, ValueTracker(2), 1.62)
        deep_wave = label("Deep N3 sleep", 1.85, 2.18, BLUE, 34)
        self.add(lab_bed(), monitor(WIDE), wave, deep_wave, schematic())
        self.at("Deep sleep is one stop")
        self.play(phase.animate.set_value(13.86), run_time=1.04, rate_func=linear)
        progress = ValueTracker(0.02)
        strip = always_redraw(lambda: night_strip(-2.26, 5.99, -1.44, 1.17,
                                                 progress.get_value(), 5.6, (3, 0)))
        room_context = night_strip(-2.26, 5.99, -1.44, 1.17, width=3.2).set_stroke(opacity=0.34)
        self.play(FadeOut(wave), FadeOut(deep_wave), FadeIn(room_context), run_time=0.52)
        self.add(strip)
        self.play(progress.animate.set_value(0.66), run_time=2.28, rate_func=linear)
        self.at("A cycle averages")
        cycle = bracket(-2.26, -0.61, 1.56, BLUE)
        cycle_focus = RoundedRectangle(width=1.65, height=2.97, corner_radius=0.10,
                                       fill_color="#547286", fill_opacity=0.82, stroke_width=0)
        cycle_focus.move_to(pt(-1.435, -0.17))
        # Draw the epoch selection behind the record and its bracket.
        self.add(cycle_focus)
        self.bring_to_front(room_context, strip)
        self.play(FadeIn(cycle_focus), Create(cycle), progress.animate.set_value(0.74), run_time=0.75)
        self.at("about 90 minutes")
        length = label("About 90 minutes", -0.57, 2.17, BLUE)
        self.play(FadeIn(length), progress.animate.set_value(0.87), run_time=1.46)
        self.at("includes rapid eye movement")
        self.play(progress.animate.set_value(1), run_time=1.78, rate_func=linear)
        self.at("or REM sleep")
        rem = label("REM sleep", 4.88, 1.76, BLUE)
        self.play(FadeIn(rem), FadeOut(cycle_focus), run_time=0.46)
        self.at("Across the night")
        self.play(FadeOut(cycle), FadeOut(length), FadeOut(room_context),
                  FadeIn(night_endpoints()), run_time=0.54)
        self.play(progress.animate.set_value(1.78), run_time=0.45, rate_func=linear)
        self.at("deep sleep clusters")
        self.play(FadeIn(night_deep_label()),
                  progress.animate.set_value(2.72), run_time=1.65, rate_func=linear)
        self.at("REM periods grow longer")
        self.play(progress.animate.set_value(5), run_time=2.32, rate_func=linear)
        self.finish()


class S05TwoSignals(SpokenScene):
    def construct(self):
        stage = night_strip(-2.26, 5.99, -1.44, 1.17, width=5.6, emphasize=(3, 0))
        labels = VGroup(night_endpoints(), night_deep_label(), label("REM sleep", 4.88, 1.76, BLUE))
        clock = ValueTracker(0.40)
        # The clock is in the unoccupied upper part of the bedside bay in these shots.
        dial_face = clock_face(-4.70, 1.18, 1.21, clock)
        plot = day_plot()
        time, wake_time = ValueTracker(0), ValueTracker(0)
        coral, gold = day_records(plot, time, wake_time)
        pressure_label, wake_label = day_labels()
        self.add(lab_bed(), monitor(WIDE), stage, labels, schematic())
        self.at("What puts sleep")
        self.play(FadeOut(labels), run_time=0.48)
        self.play(Transform(stage, day_strip()), Create(plot), run_time=1.75)
        self.at("The longer you stay awake")
        self.add(coral)
        self.play(time.animate.set_value(2.8), run_time=1.72, rate_func=linear)
        self.at("the more sleep pressure")
        self.play(FadeIn(pressure_label), time.animate.set_value(6.15), run_time=2.48, rate_func=linear)
        self.at("Sleep pressure and your daily brain clock")
        self.play(FadeIn(dial_face), run_time=0.69)
        self.play(clock.animate.set_value(1.61), time.animate.set_value(10.8),
                  run_time=4.87, rate_func=linear)
        self.at("The clock sends")
        self.add(gold)
        self.play(wake_time.animate.set_value(4.6), run_time=0.82, rate_func=linear)
        self.at("a wake signal")
        self.play(FadeIn(wake_label), wake_time.animate.set_value(8.6), run_time=0.70)
        self.play(time.animate.set_value(16), wake_time.animate.set_value(16),
                  clock.animate.set_value(3.44), run_time=2.50, rate_func=linear)
        self.finish()


class S06LightAndBedtime(SpokenScene):
    def construct(self):
        bed = lab_bed()
        case = monitor(WIDE)
        plot = day_plot()
        time = ValueTracker(16)
        curves = VGroup(*day_records(plot, time))
        dial_face = clock_face(-4.70, 1.18, 1.21, ValueTracker(3.44))
        chart = VGroup(case, day_strip(), plot, curves, *day_labels())
        self.add(bed, dial_face, chart, schematic())
        self.at("Daily light helps reset")
        clock = ValueTracker(3.44)
        window, sky = lab_window(clock)
        self.play(FadeOut(chart), FadeOut(dial_face), run_time=0.46)
        profile = lab_bed(-0.3, -0.65, 2.46, raised=0.7, eyes_closed=False)
        self.play(Transform(bed, profile), FadeIn(window), run_time=1.09)
        self.play(sky.animate.set_fill(DAY), clock.animate.set_value(4.08), run_time=1.92)
        self.at("Light signals travel")
        eye = profile.eye.get_center()
        region = profile.head.get_center() + pt(-0.15, -0.16)
        path = polyline([eye, eye + pt(0.005, -0.17), region], GOLD, width=6)
        clock_rim = window[3][0]
        callout = Line(region, clock_rim.get_left(), color=GOLD, stroke_width=3.8)
        spot = Dot(region, radius=0.18, color=GOLD, stroke_color=NIGHT, stroke_width=2.4)
        eye_light = Dot(eye, radius=0.11, color=GOLD)
        self.play(GrowFromCenter(eye_light), run_time=0.33)
        self.at("from your eyes")
        self.play(Create(path), run_time=0.38, rate_func=linear)
        self.play(Create(callout), GrowFromCenter(spot), run_time=1.06, rate_func=linear)
        self.play(clock_rim.animate.set_fill("#685125", opacity=1),
                  clock.animate.set_value(4.42), run_time=0.81)
        self.at("keeps daily time")
        self.play(FadeOut(VGroup(eye_light, path, spot, callout)), run_time=0.33)
        nightly_clock = ValueTracker(2.58)
        dial_face = clock_face(-4.70, 1.18, 1.21, nightly_clock)
        time.set_value(11.4)
        self.play(FadeOut(window), Transform(bed, lab_bed(raised=0.42, eyes_closed=False)),
                  run_time=0.62)
        self.play(FadeIn(chart), FadeIn(dial_face), run_time=0.55)
        self.at("By bedtime")
        bedtime = label("Bedtime", 5.15, -0.68, GOLD)
        falling_end = plot.curve(wake_signal, x0=11.4, color=GOLD, width=4, opacity=0.49)
        bedtime_marker = Circle(radius=0.19, color=GOLD, stroke_width=3).move_to(
            plot.pt(16, wake_signal(16)))
        self.play(FadeIn(bedtime), FadeIn(bedtime_marker), FadeIn(falling_end),
                  time.animate.set_value(12.1), nightly_clock.animate.set_value(2.79), run_time=0.72)
        self.at("wake signal is falling")
        self.play(time.animate.set_value(15.1), nightly_clock.animate.set_value(3.32),
                  run_time=2.30, rate_func=linear)
        self.at("That leaves less")
        self.play(Transform(bed, lab_bed(raised=0.12)), time.animate.set_value(16),
                  nightly_clock.animate.set_value(3.44), run_time=2.33, rate_func=linear)
        self.at("sleep pressure is high")
        self.play(Transform(bed, lab_bed()), FadeOut(falling_end), run_time=0.92)
        self.finish()


QUESTION = "Whose sleep pressure is higher?"
QUESTION_STYLE = dict(color=TEXT, size=34, y=-3.04)


class S07Predict(SpokenScene):
    def construct(self):
        bays, left, right, gauges, _ = prediction_bays(asleep=False, awake=False)
        _, final_left, final_right, _, _ = prediction_bays()
        phases = ValueTracker(TAU / 6)
        shared = clock_face(0, 3.04, 0.60, phases)
        original = VGroup(lab_bed(), clock_face(-4.70, 1.18, 1.21, ValueTracker(3.44)))
        self.add(original, schematic())
        self.at("Now imagine two people")
        self.play(FadeOut(original), run_time=0.48)
        self.play(FadeIn(bays.left_frame), FadeIn(bays.right_frame), FadeIn(shared),
                  run_time=0.72)
        self.play(FadeIn(left), FadeIn(right), run_time=0.62)
        self.at("the same sleep pressure")
        self.play(FadeIn(gauges), run_time=0.62)
        start = label("Bedtime", -3.15, -3.17, GOLD)
        end = label("1 hour later", 3.15, -3.17, GOLD)
        span = bracket(-3.15, 3.15, -2.79, GOLD)
        span_progress = ValueTracker(0)
        def time_passed():
            start_point = pt(-3.15, -2.79)
            end_point = pt(-3.15 + 6.30 * span_progress.get_value(), -2.79)
            if span_progress.get_value() <= 0.001:
                return VGroup(Dot(start_point, color=GOLD, radius=0.095))
            return VGroup(Line(start_point, end_point, color=GOLD, stroke_width=14),
                          Dot(end_point, color=GOLD, radius=0.115))
        tick = always_redraw(time_passed)
        self.play(Create(span), FadeIn(start), run_time=0.52)
        self.add(tick)
        self.at("One goes to sleep")
        self.play(Transform(left, final_left), FadeIn(bays.left_head), run_time=1.23)
        self.at("the other stays awake")
        self.play(Transform(right, final_right), FadeIn(bays.right_head), run_time=1.36)
        self.at("An hour later")
        self.play(span_progress.animate.set_value(1), phases.animate.set_value(TAU / 4),
                  FadeIn(end), run_time=2.55, rate_func=linear)
        self.at("Whose sleep pressure")
        self.play(FadeOut(tick), FadeOut(span), FadeOut(start), FadeOut(end), run_time=1.06)
        self.wait(1.00)
        self.play(FadeIn(prediction_prompt()), run_time=0.30)
        self.finish()


class S08PredictPause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_STYLE
    SECONDS = 4.5

    def backdrop(self):
        return comparison_backdrop()

    def construct(self):
        # The authored pause holds the comparison before either gauge reveals an answer.
        self.add(self.backdrop(), prediction_prompt())
        self.wait(self.SECONDS)


def bedside_signals(last):
    """Separate qualitative pressure and wake strips beside the EEG monitor."""
    housing = panel(3.64, 2.84, BED_X, 1.21, SCREEN, SHELL)
    pressure = Plot((-6.28, -3.17, 1.23, 1.85), (11.4, 16), (0, 1))
    circadian = Plot((-6.28, -3.17, -0.04, 0.64), (11.4, 16), (0, 1))
    p = pressure.live_curve(pressure_awake, last, CORAL, width=5.5)
    c = circadian.live_curve(wake_signal, last, GOLD, width=5.5)
    pc = label("Sleep pressure", BED_X, 2.13, CORAL)
    cc = label("Wake signal", BED_X, 0.85, GOLD)
    return housing, VGroup(p, pc), VGroup(c, cc)


def early_sleep_pressure():
    housing = panel(3.64, 1.36, BED_X, 1.67, SCREEN)
    track = panel(3.02, 0.30, BED_X, 1.35, BAY, SHELL, radius=0.09)
    width = 2.90 * pressure_awake(16)
    fill = panel(width, 0.19, track.get_left()[0] + 0.06 + width / 2, 1.35,
                 CORAL, CORAL, radius=0.07).set_stroke(width=0).set_fill(opacity=0.8)
    return VGroup(housing, track, fill, label("Sleep pressure", BED_X, 1.98, CORAL)), fill


class S09PressureReveal(SpokenScene):
    def construct(self):
        bays, left, right, gauges, clock = prediction_bays()
        self.add(bays, left, right, gauges, clock, schematic())
        self.at("The person who stayed awake")
        for display in gauges:
            display.set_fill("#60404C", opacity=1)
        a, b = ValueTracker(0), ValueTracker(0)
        lc, rc = bays.area("left")[0][0], bays.area("right")[0][0]
        asleep, sleep_start, sleep_dot = pressure_change(lc, GAUGE_Y, a, True)
        awake, wake_start, awake_dot = pressure_change(rc, GAUGE_Y, b, False)
        self.play(FadeIn(sleep_start), FadeIn(wake_start), run_time=0.46)
        self.add(asleep, sleep_dot, awake, awake_dot)
        self.play(a.animate.set_value(0.13), b.animate.set_value(0.33),
                  run_time=1.03, rate_func=linear)
        self.at("has higher sleep pressure")
        self.play(a.animate.set_value(0.40), b.animate.set_value(0.65),
                  run_time=2.15, rate_func=linear)
        self.at("It kept building")
        self.play(b.animate.set_value(1), run_time=1.39, rate_func=linear)
        self.at("while sleep let it drain")
        self.play(a.animate.set_value(1), run_time=2.43, rate_func=linear)
        self.at("Early in the night")
        phase = ValueTracker(0.68)
        sleeper, window, case, wave, rail, _ = hook_picture(
            phase, ValueTracker(2), ValueTracker(3.44), ValueTracker(1.55))
        pressure, fill = early_sleep_pressure()
        self.remove(bays, left, right, gauges, clock, asleep, awake,
                    sleep_start, wake_start, sleep_dot, awake_dot)
        self.add(sleeper, window, case, wave, rail, pressure)
        self.at("strong slow waves")
        self.play(phase.animate.set_value(1.28), run_time=1.64, rate_func=linear)
        self.at("sleep pressure is still high")
        self.play(fill.animate.set_fill(opacity=1), phase.animate.set_value(2.02),
                  run_time=1.65, rate_func=linear)
        self.finish()


def response_button():
    return VGroup(panel(0.68, 0.27, -3.38, -0.56, SHELL, GREY, radius=0.09),
                  panel(0.39, 0.15, -3.38, -0.39, TEXT, SHELL, radius=0.06))


ATTENTION_ROWS = (0.36, -0.80)


def attention_groups():
    return VGroup(*[label(name, -1.58, y) for name, y in zip(("Short", "Long"), ATTENTION_ROWS)])


def sleepiness_display():
    prompt = VGroup(label("Sleepiness rating", 0.69, 1.76, size=36),
                    label("Less sleepy", -0.05, 0.97, size=28),
                    label("More sleepy", 2.75, 0.97, size=28),
                    label("Example ratings", 0.69, -1.68, size=28))
    tracks = VGroup(*[Line(pt(-0.56, y), pt(3.26, y), color=GREY, stroke_width=3)
                      for y in ATTENTION_ROWS])
    marks = VGroup(*[Dot(pt(x, y), radius=0.14, color=TEXT)
                     for x, y in zip((2.67, 0.40), ATTENTION_ROWS)])
    return VGroup(prompt, tracks), marks


class S10Attention(SpokenScene):
    def construct(self):
        phase = ValueTracker(2.02)
        bed, window, case, wave, rail, sky = hook_picture(
            phase, ValueTracker(2), ValueTracker(3.44), ValueTracker(1.55))
        pressure, fill = early_sleep_pressure()
        fill.set_fill(opacity=1)
        self.add(bed, window, case, wave, rail, pressure, schematic())
        self.at("When sleep runs short")
        self.play(FadeOut(pressure), phase.animate.set_value(2.67),
                  run_time=0.93, rate_func=linear)
        self.play(sky.animate.set_fill(DAY), phase.animate.set_value(3.60),
                  run_time=1.50, rate_func=linear)
        self.at("daytime attention")
        self.play(Transform(bed, lab_bed(raised=0.83, eyes_closed=False)),
                  FadeOut(wave), FadeOut(rail), run_time=1.29)
        self.at("Researchers assigned")
        short_y, long_y = ATTENTION_ROWS
        groups = attention_groups()
        spans = VGroup(panel(2.36, 0.46, 0.62, short_y, BLUE, BLUE),
                       panel(3.82, 0.46, 1.35, long_y, BLUE, BLUE))
        in_bed = label("Time in bed", 0.69, 1.76, BLUE, 36)
        self.play(GrowFromEdge(spans[0], LEFT), FadeIn(groups[0]), run_time=0.92)
        self.at("amounts of time in bed")
        self.play(GrowFromEdge(spans[1], LEFT), FadeIn(groups[1]), FadeIn(in_bed), run_time=1.25)
        self.at("Then they measured attention")
        self.play(FadeOut(spans), FadeOut(in_bed), run_time=0.42)
        button = response_button()
        target_x = -0.43
        standbys = VGroup(*[Circle(radius=0.16, stroke_color=GREY, stroke_width=3)
                            .move_to(pt(target_x, y)) for y in ATTENTION_ROWS])
        timing = VGroup(label("Reaction time", 0.69, 1.76, size=36),
                        label("Example trials", 0.69, -1.68, size=28))
        self.play(FadeIn(button), FadeIn(standbys), FadeIn(timing), run_time=0.55)
        self.at("by timing button presses")
        hand = bed.hand.get_end()
        button_top = button[1].get_top()
        pressed = DOWN * 0.066
        trials = VGroup()
        for y, end, duration in ((long_y, 1.36, 0.43), (short_y, 3.16, 0.86)):
            signal = Dot(pt(target_x, y), radius=0.11, color=TEXT)
            interval = bracket(target_x, end, y, TEXT)
            press = Dot(pt(end, y), radius=0.13, color=TEXT)
            reach = Line(hand, button_top, stroke_width=9, color=SKIN)
            self.play(FadeIn(signal), run_time=0.14)
            self.play(Create(interval), Create(reach), run_time=duration, rate_func=linear)
            self.play(FadeIn(press), reach.animate.put_start_and_end_on(hand, button_top + pressed),
                      button[1].animate.shift(pressed).set_fill(GREY), run_time=0.16)
            self.play(FadeOut(reach), button[1].animate.shift(-pressed).set_fill(TEXT), run_time=0.23)
            trials.add(signal, interval, press)
        self.at("They also asked")
        self.play(FadeOut(VGroup(trials, standbys, timing, button)), run_time=0.35)
        rating, marks = sleepiness_display()
        self.play(FadeIn(rating), run_time=0.42)
        self.at("rate their sleepiness")
        self.play(FadeIn(marks, lag_ratio=0.45), run_time=0.63)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        bed = lab_bed(raised=0.83, eyes_closed=False)
        clock = ValueTracker(3.44)
        window, sky = lab_window(clock, day=True)
        rating, marks = sleepiness_display()
        comparison = VGroup(attention_groups(), rating, marks)
        last, phase = ValueTracker(12.1), ValueTracker(0.18)
        housing, pressure, wake = bedside_signals(last)
        self.add(bed, window, monitor(), comparison, schematic())
        self.at("Back at bedtime")
        self.play(FadeOut(comparison), Transform(bed, lab_bed()), run_time=0.58)
        self.add(housing, pressure, wake)
        self.play(last.animate.set_value(13.32), run_time=0.85, rate_func=linear)
        rail = always_redraw(lambda: night_strip(-2.28, 3.65, -1.78, -1.13, 1.55, 3.2))
        wave = eeg(-2.27, 3.67, 0.67, phase, ValueTracker(2), 1.10)
        self.at("the tall waves")
        self.add(wave, rail)
        self.play(phase.animate.set_value(1.37), last.animate.set_value(14.1),
                  run_time=3.72, rate_func=linear)
        self.at("The clock helps explain")
        self.play(clock.animate.set_value(4.25), last.animate.set_value(15.1),
                  phase.animate.set_value(2.64), run_time=3.92, rate_func=linear)
        self.at("Together the time of day")
        self.play(sky.animate.set_fill(NIGHT), clock.animate.set_value(4.61),
                  last.animate.set_value(16), phase.animate.set_value(3.86),
                  run_time=3.66, rate_func=linear)
        self.finish()


class S12End(EndCard):
    LINE = "Sleep follows both the need for rest and the brain clock."
