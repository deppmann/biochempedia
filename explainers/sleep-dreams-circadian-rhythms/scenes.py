"""Two timers and the active sleeping brain.

Gold: the SCN and circadian wake signal. Blue: sleep pressure. Purple: the
pineal gland and melatonin. Teal: NREM. Orange: REM. Grey: anatomy and
scaffolding. Pale yellow: incoming light. White: alertness and the EEG.
"""

from bp_parts import *
from bp_style import EndCard

PURPLE = "#A888E0"
ORANGE = "#F5A66A"
SKY_DAY = "#345A78"
SKY_DUSK = "#554160"
SKY_DIM = "#302A40"
BRAIN_FILL = "#344559"
FACE_FILL = "#263343"
TRACK_FILL = "#202D3F"

X0, X1 = -5.9, 5.9
Y0, Y1 = -2.41, -0.05
AFTERNOON, BEDTIME = 8, 16
CYCLE_HOURS = 24
SHARES = (5, 45, 25, 25)
QUESTION = "Stop or keep cycling?"
OPTIONS = ("Stop", "Keep cycling")
CHOICES_AT = (3.30, 1.32, 0)
SCOPE_Y = -3.31


def point(x, y):
    return np.array([x, y, 0.0])


def text_at(label, x, y, size=30, color=TEXT):
    return T(label, size, color).move_to(point(x, y))


def panel(width, height, center, fill, stroke=GREY):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.23,
        stroke_color=stroke, stroke_width=2, fill_color=fill, fill_opacity=1,
    ).move_to(center)


def contour(start, segments, color, width=3, fill=None):
    """A closed anatomical silhouette, or an open anatomical detail."""
    shape = VMobject(stroke_color=color, stroke_width=width)
    shape.start_new_path(point(*start))
    for h1, h2, end in segments:
        shape.add_cubic_bezier_curve_to(point(*h1), point(*h2), point(*end))
    if fill is not None:
        shape.close_path()
        shape.set_fill(fill, opacity=1)
    return shape


def eyelid(y):
    return contour((-1.98, y), [
        ((-1.80, y - 0.14), (-1.52, y - 0.14), (-1.34, y)),
    ], TEXT, width=4)


def head_picture(sleeping=False):
    """One right-facing profile shared by the timers and sleep-stage scenes."""
    profile = contour((-5.75, 0.25), [
        ((-5.46, 0.49), (-4.85, 0.50), (-4.33, 0.53)),
        ((-4.28, 0.72), (-4.58, 0.89), (-4.78, 1.14)),
        ((-5.32, 1.55), (-5.35, 2.32), (-4.94, 2.77)),
        ((-4.42, 3.33), (-3.29, 3.53), (-2.36, 3.23)),
        ((-1.38, 2.99), (-1.24, 2.56), (-1.23, 2.18)),
        ((-1.25, 2.05), (-0.73, 1.96), (-0.84, 1.77)),
        ((-0.96, 1.64), (-1.32, 1.72), (-1.17, 1.46)),
        ((-1.09, 1.22), (-1.27, 0.99), (-1.79, 1.01)),
        ((-2.22, 1.01), (-2.35, 0.88), (-2.41, 0.57)),
        ((-1.96, 0.51), (-1.58, 0.39), (-1.43, 0.25)),
    ], GREY, fill=FACE_FILL)
    brain = contour((-4.66, 2.14), [
        ((-4.81, 2.52), (-4.47, 2.93), (-4.06, 2.95)),
        ((-3.68, 3.20), (-3.24, 3.11), (-3.00, 2.96)),
        ((-2.57, 3.04), (-2.18, 2.77), (-2.16, 2.53)),
        ((-2.03, 2.31), (-2.30, 2.01), (-2.59, 2.05)),
        ((-2.76, 2.09), (-2.83, 1.87), (-3.13, 1.81)),
        ((-3.26, 1.76), (-3.14, 1.49), (-3.35, 1.44)),
        ((-3.56, 1.47), (-3.51, 1.78), (-3.73, 1.85)),
        ((-4.10, 1.77), (-4.54, 1.91), (-4.66, 2.14)),
    ], GREY, width=2.6, fill=BRAIN_FILL)
    folds = VGroup(
        contour((-4.45, 2.32), [
            ((-4.26, 2.68), (-3.95, 2.34), (-3.79, 2.55)),
            ((-3.67, 2.69), (-3.80, 2.84), (-3.55, 2.93)),
        ], GREY, width=2),
        contour((-4.06, 2.07), [
            ((-3.64, 2.08), (-3.70, 2.32), (-3.37, 2.38)),
            ((-3.13, 2.42), (-3.02, 2.29), (-2.82, 2.38)),
        ], GREY, width=2),
        contour((-3.29, 2.73), [
            ((-3.09, 2.56), (-2.84, 2.86), (-2.56, 2.63)),
        ], GREY, width=2),
    )
    lens = Ellipse(width=0.60, height=0.28, color=TEXT, stroke_width=2.4)
    lens.set_fill(BG, 1).move_to(point(-1.66, 2.13))
    pupil = Dot(point(-1.54, 2.13), radius=0.073, color=TEXT)
    eye = VGroup(lens, pupil)
    lid = eyelid(2.13)
    group = VGroup(profile, brain, folds, lid if sleeping else eye)
    group.brain, group.folds, group.eye, group.lid = brain, folds, eye, lid
    return group


def sun_disk(center_y):
    """Draw the part of the sun above the window's fixed horizon."""
    radius, horizon = 0.46, 1.08
    first = np.arcsin(np.clip((horizon - center_y) / radius, -1, 1))
    angles = np.linspace(first, PI - first, 96)
    return Polygon(
        *[point(4.88 + radius * np.cos(a), center_y + radius * np.sin(a)) for a in angles],
        stroke_width=0, fill_color=YELLOW, fill_opacity=1,
    )


def dusk_transition(sky):
    height = ValueTracker(2.21)
    sky.sun.add_updater(lambda sun: sun.become(sun_disk(height.get_value())).set_z_index(1))
    return AnimationGroup(height.animate.set_value(1.08), sky.window.animate.set_fill(SKY_DUSK, 1))


def sky_picture(state="day", shutter=False):
    """A fixed window, seen in daylight, dim evening or with the shutter closed."""
    center = point(3.30, 1.61)
    if shutter:
        return VGroup(panel(5.45, 2.66, center, SKY_DIM))
    window = panel(5.45, 2.66, center, SKY_DAY if state == "day" else SKY_DUSK)
    sun = sun_disk(2.21 if state == "day" else 1.08)
    horizon = Line(point(0.79, 1.08), point(5.81, 1.08), color=GREY, stroke_width=2)
    window.set_z_index(0)
    sun.set_z_index(1)
    horizon.set_z_index(2)
    window_picture = VGroup(window, sun, horizon)
    window_picture.window, window_picture.sun, window_picture.horizon = window, sun, horizon
    return window_picture


def track_plot(axis_labels=True, stages=False):
    """The same normalized, qualitative 24-hour coordinates throughout."""
    ticks = ((0, "Morning"), (AFTERNOON, "Afternoon"), (BEDTIME, "Bedtime"), (24, "Morning"))
    plot = Plot((X0, X1, Y0, Y1), (0, CYCLE_HOURS), (0, 1),
                xticks=ticks if axis_labels else (), size=28, stroke=2.5)
    ground = panel(12.66, 2.44 if stages else 2.67,
                   point(0, -1.04 if stages else -1.15), TRACK_FILL, stroke=TRACK_FILL)
    return ground, plot


def schematic():
    return scope_tag(size=24, color=TEXT).move_to(point(5.52, -3.43))


def wake(hour):
    """One schematic circadian cycle, using the lesson's near-24-hour period."""
    return 0.15 + 0.34 * (1 + np.cos(TAU * (hour - AFTERNOON) / CYCLE_HOURS))


def pressure(hour):
    """Schematic homeostatic build during waking and drain during sleep."""
    if hour <= BEDTIME:
        return 0.22 + 0.68 * hour / BEDTIME
    return 0.90 - 0.68 * (hour - BEDTIME) / (CYCLE_HOURS - BEDTIME)


def curve_fill(plot, fn, start, stop, color, opacity):
    xs = np.linspace(start, stop, 100)
    points = [plot.pt(start, 0), *(plot.pt(x, fn(x)) for x in xs), plot.pt(stop, 0)]
    return Polygon(*points, stroke_width=0, fill_color=color, fill_opacity=opacity)


def under_curve(plot, fn, tracker, color, start=0, opacity=0.22):
    """A fill that grows with the same tracker as its curve."""
    return always_redraw(lambda: curve_fill(
        plot, fn, start, max(start + 0.01, tracker.get_value()), color, opacity,
    ))


def scan_band(plot, tracker, color=TEXT):
    return always_redraw(lambda: Rectangle(
        width=0.53, height=Y1 - Y0, stroke_width=0, fill_color=color, fill_opacity=0.42,
    ).move_to(point(plot.pt(tracker.get_value(), 0)[0], (Y0 + Y1) / 2)))


def time_pins(plot, hour):
    """Shared time cursor and the two values at the same moment."""
    return VGroup(
        scan_band(plot, hour),
        plot.dot(hour.get_value, lambda: wake(hour.get_value()), color=GOLD, radius=0.12),
        plot.dot(hour.get_value, lambda: pressure(hour.get_value()), color=BLUE, radius=0.12),
    )


def rhythm_legend(both=False):
    gold = text_at("Circadian wake signal", 0.67 if both else 3.30, 3.32, 29, GOLD)
    if both:
        blue = text_at("Sleep pressure", 4.35, 3.32, 29, BLUE)
        return VGroup(gold, blue)
    return VGroup(gold)


def marker(plot, hour, level):
    return VGroup(
        Circle(radius=0.25, stroke_color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=0.25),
        Dot(radius=0.115, color=TEXT),
    ).move_to(plot.pt(hour, level))


def optic_picture():
    crossing = point(-2.89, 2.01)
    eye_back = point(-2.01, 2.13)
    path = VGroup(
        VMobject(stroke_color=GREY, stroke_width=3).set_points_smoothly(
            [eye_back, point(-2.45, 2.18), crossing, point(-3.19, 1.88)]),
        VMobject(stroke_color=GREY, stroke_width=3).set_points_smoothly(
            [point(-2.21, 1.91), crossing, point(-3.19, 2.15)]),
    )
    node = VGroup(
        Dot(point(-2.97, 2.30), radius=0.086, color=GOLD),
        Dot(point(-2.76, 2.31), radius=0.086, color=GOLD),
    )
    label = text_at("SCN", -2.49, 1.38, 30, GOLD)
    return path, node, label


def light_to_eye():
    beams = VGroup()
    for y in (1.96, 2.13, 2.30):
        beams.add(Line(point(0.51, y + 0.13), point(-1.31, y), color=YELLOW, stroke_width=3))
    return beams


def light_cone():
    return Polygon(point(0.52, 2.81), point(0.52, 1.36), point(-1.30, 2.13),
                   stroke_width=0, fill_color=YELLOW, fill_opacity=0.37)


def brain_focus(node, color):
    return Ellipse(width=1.27, height=0.90, stroke_width=2.8, stroke_color=color,
                   fill_color=color, fill_opacity=0.48).move_to(node.get_center())


def predict_card():
    card = question_card(QUESTION, OPTIONS, y=SCOPE_Y, size=32, chip_size=28,
                         chips_at=CHOICES_AT)
    for choice in card.chips:
        choice[0].stretch_to_fit_width(3.64).set_fill("#586171", 1)
        choice.align_to(point(1.48, 0), LEFT)
    panel_shape = panel(6.30, 0.66, card.question.get_center(), "#463721", stroke=GOLD)
    card.question = VGroup(panel_shape, card.question)
    group = VGroup(card.chips, card.question)
    group.chips, group.question = card.chips, card.question
    return group


def prediction_plot(plot):
    split = 12
    known = plot.curve(wake, x1=split, color=GOLD, width=6)
    branches = VGroup(
        DashedVMobject(plot.curve(lambda hour: wake(split), x0=split, color=GOLD, width=4), num_dashes=14),
        DashedVMobject(plot.curve(wake, x0=split, color=GOLD, width=4), num_dashes=16),
    )
    return known, branches


def predict_picture():
    head = head_picture()
    sky = sky_picture(shutter=True)
    ground, plot = track_plot(axis_labels=False)
    known, branches = prediction_plot(plot)
    optic, node, label = optic_picture()
    room = text_at("No Sun or clocks", 3.30, 2.66)
    return VGroup(head, sky, ground, plot, known, branches, optic, node, label, room, schematic())


def melatonin_meter(level):
    center = point(3.30, 1.38)
    frame = panel(3.64, 1.64, center, "#241D35", stroke=PURPLE)
    base = frame.get_bottom()[1] + 0.16

    def fill():
        h = 1.30 * max(0.01, level.get_value())
        return Rectangle(width=3.30, height=h, stroke_width=0, fill_color=PURPLE,
                         fill_opacity=0.86).move_to(point(center[0], base + h / 2))

    return VGroup(frame, always_redraw(fill))


def sleep_span(plot, opacity=0.27):
    x = plot.pt(BEDTIME, 0)[0]
    return Rectangle(width=X1 - x, height=Y1 - Y0, stroke_width=0,
                     fill_color=TEAL, fill_opacity=opacity).move_to(
        point((x + X1) / 2, (Y0 + Y1) / 2),
    )


def timer_world(sleeping=False):
    head, sky = head_picture(sleeping), sky_picture("dusk")
    ground, plot = track_plot()
    return head, sky, ground, plot, rhythm_legend(both=True)


def eeg_panel():
    return panel(5.45, 2.66, point(3.30, 1.61), "#283849")


HEAD_ZOOM = 1.10
HEAD_CENTER = point(-3.26, 1.75)


def scalp_sensors(zoomed=False):
    coords = ((-4.76, 2.92), (-3.99, 3.24), (-3.15, 3.36), (-2.42, 3.23))
    nodes = VGroup(*[Dot(point(x, y), radius=0.095, color=TEXT) for x, y in coords])
    if zoomed:
        nodes.scale(HEAD_ZOOM, about_point=HEAD_CENTER)
    return nodes


def sleeping_closeup():
    head = head_picture(sleeping=True).scale(HEAD_ZOOM, about_point=HEAD_CENTER)
    head.brain.set_fill("#516685", 1)
    head.folds.set_stroke(TEXT, 2.7)
    sensor_label = text_at("EEG sensors", -0.43, 3.46, 28)
    return head, scalp_sensors(zoomed=True), sensor_label


def thermometer():
    tube = panel(0.30, 1.05, point(3.30, 1.62), SKY_DIM, stroke=TEXT)
    bulb = Dot(point(3.30, 0.89), radius=0.19, color=TEAL)
    liquid = Line(point(3.30, 0.97), point(3.30, 2.00), color=TEAL, stroke_width=8)
    return VGroup(tube, bulb, liquid), liquid


def eeg_trace(kind, duration=1):
    """Illustrative waveforms encoding the lesson's relative speeds and sizes."""
    plot = Plot((1.01, 5.56, 0.67, 2.36), (0, 1), (-1, 1))
    waveforms = {
        "mixed": lambda t: 0.25 * np.sin(TAU * 9 * t) + 0.17 * np.sin(TAU * 14 * t),
        "theta": lambda t: 0.36 * np.sin(TAU * 5 * t) + 0.08 * np.sin(TAU * 8 * t),
        "delta": lambda t: 0.72 * np.sin(TAU * 2 * t) + 0.14 * np.sin(TAU * 4 * t),
        "pulse": lambda t: sum(0.67 * np.exp(-((t - k) / 0.016) ** 2) -
                               0.25 * np.exp(-((t - k - 0.022) / 0.020) ** 2)
                               for k in (0.10, 0.29, 0.55, 0.90)),
    }
    return plot.curve(waveforms[kind], x1=duration, color=TEAL if kind == "pulse" else TEXT,
                      width=4.2, n=240)


def wave_label(label):
    return text_at(label, 3.3, 2.57, 29)


def rem_eye(pupil_x=3.30):
    backdrop = panel(5.45, 2.66, point(3.30, 1.61), "#4D372E")
    lid = eyelid(2.13).scale(4.0).move_to(point(3.30, 1.81)).set_stroke(TEXT, 5)
    outline = Ellipse(width=2.95, height=1.10, stroke_color=ORANGE, stroke_width=2.5,
                      fill_color=ORANGE, fill_opacity=0.30).move_to(point(3.30, 1.55))
    pupil = Dot(point(pupil_x, 1.41), radius=0.28, color=ORANGE)
    return backdrop, outline, lid, pupil


def night_picture(center_y=-1.40, scale=1.0, left=X0, right=X1):
    """Five illustrative cycles within the lesson's stated four-to-six range."""
    plot = Plot((left, right, center_y - 0.75 * scale, center_y + 0.75 * scale),
                (0, 5), (0, 1))
    arcs = VGroup()
    for index in range(5):
        phase = np.linspace(index, index + 1, 56)
        coords = [plot.pt(t, 0.12 + 0.75 * np.sin(PI * (t - index))) for t in phase]
        start, end = plot.pt(index, 0), plot.pt(index + 1, 0)
        nrem = Polygon(start, *coords[:43], plot.pt(phase[42], 0),
                       stroke_width=0, fill_color=TEAL, fill_opacity=0.66)
        rem = Polygon(plot.pt(phase[42], 0), *coords[42:], end,
                      stroke_width=0, fill_color=ORANGE, fill_opacity=0.82)
        arc = plot.curve(lambda t: 0.12 + 0.75 * np.sin(PI * (t - index)),
                         x0=index, x1=index + 1, color=TEXT, width=2.8)
        arcs.add(VGroup(nrem, rem, arc))
    divider = Line(point(left, center_y - 0.75 * scale), point(right, center_y - 0.75 * scale),
                   color=GREY, stroke_width=2.3)
    return divider, arcs


def shares_picture():
    """Widths are computed from the typical adult shares in the lesson table."""
    group, blocks, labels = VGroup(), VGroup(), VGroup()
    palette = ("#6FD2D4", TEAL, "#25949D", ORANGE)
    left = X0
    y, height = -1.46, 1.18
    for name, share, color in zip(("N1", "N2", "N3", "REM"), SHARES, palette):
        width = (X1 - X0) * share / sum(SHARES)
        center = point(left + width / 2, y)
        block = Rectangle(width=width - 0.04, height=height, stroke_color=color,
                          stroke_width=2.2, fill_color=color, fill_opacity=0.12).move_to(center)
        label = text_at(name, center[0], y, 29)
        left += width
        blocks.add(block)
        labels.add(label)
    title = text_at("Typical adult night", 0, -0.56, 32)
    group.add(blocks, labels, title)
    return group, blocks, labels


def stage_note(label, x, color):
    return boxed_label(label, color, 30, fill_opacity=0.16).move_to(point(x, -2.81))


class S00Hook(SpokenScene):
    def construct(self):
        head = head_picture()
        sky = sky_picture()
        ground, plot = track_plot()
        focus = marker(plot, AFTERNOON, 0.80)
        self.add(head, sky, ground, plot, schematic())

        self.at("why do you")
        question = text_at("?", 3.02, 1.82, 78)
        self.play(FadeIn(focus), GrowFromCenter(question), run_time=1.3)
        self.at("feeling sharp")
        glow = curve_fill(plot, lambda t: 0.80, 6.3, 9.7, TEXT, 0.26)
        self.play(FadeIn(glow), run_time=1.4)
        self.at("you've been awake")
        awake = ValueTracker(0)
        band = under_curve(plot, lambda _: 0.24, awake, TEXT, opacity=0.62)
        self.add(band)
        self.play(FadeOut(question), awake.animate.set_value(AFTERNOON), run_time=2.35, rate_func=linear)
        self.at("your focus holds")
        focus_word = text_at("Alertness", -3.95, -0.43, 30)
        self.play(FadeIn(focus_word), glow.animate.set_fill(TEXT, 0.48), run_time=1.28)
        self.at("later your eyelids")
        self.play(
            dusk_transition(sky), FadeOut(glow), FadeOut(band),
            focus.animate.move_to(plot.pt(BEDTIME, 0.24)), run_time=1.62,
        )
        sky.sun.clear_updaters()
        self.at("you're ready")
        self.play(ReplacementTransform(head.eye, head.lid), FadeOut(focus_word), run_time=1.03)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Sleep, Dreams and Circadian Rhythms"
    TITLE = "Two Timers and the Active Sleeping Brain"

    def construct(self):
        head, sky = head_picture(sleeping=True), sky_picture("dusk")
        ground, plot = track_plot()
        self.add(head, sky.window, ground, plot, marker(plot, BEDTIME, 0.24), schematic())
        lesson = text_at(self.LESSON.replace("and ", "and\n"), 3.30, 2.30, 23)
        title = T(self.TITLE.replace("the ", "the\n"), 33, font=TITLE_FONT,
                  line_spacing=0.82).move_to(point(3.30, 1.28))
        self.play(FadeIn(lesson), FadeIn(title), run_time=0.35)
        self.wait(1.65)


class S02CircadianClock(SpokenScene):
    def construct(self):
        head, sky, ground, plot, _ = timer_world()
        optic, node, label = optic_picture()
        hour = ValueTracker(0)
        self.add(head, sky, ground, plot, schematic())

        self.at("the answer starts")
        fill = under_curve(plot, wake, hour, GOLD, opacity=0.30)
        live = plot.live_curve(wake, hour, GOLD)
        dot = plot.dot(hour.get_value, lambda: wake(hour.get_value()), color=GOLD)
        self.add(fill, live, dot)
        self.play(hour.animate.set_value(8), run_time=1.65, rate_func=linear)
        self.at("circadian rhythm", lead=-0.25)
        legend = text_at("Circadian rhythm", 3.30, 3.34, 30, GOLD)
        self.play(FadeIn(legend), hour.animate.set_value(12), run_time=1.00)
        self.at("cycle repeating")
        self.play(hour.animate.set_value(24), run_time=2.7, rate_func=linear)
        self.at("a tiny brain cluster")
        focus = brain_focus(node, GOLD)
        self.play(Create(optic), FadeOut(dot), GrowFromCenter(focus), run_time=0.75)
        closeup = VGroup(*[Circle(radius=0.38, stroke_color=GOLD, stroke_width=3,
                                  fill_color=GOLD, fill_opacity=0.58).move_to(point(x, 1.42))
                          for x in (2.86, 3.74)])
        self.play(GrowFromCenter(node), FadeOut(VGroup(sky[1], sky[2])),
                  sky.window.animate.set_fill(BRAIN_FILL, 1), FadeIn(closeup), run_time=1.52)
        self.at("suprachiasmatic nucleus")
        name = text_at("Suprachiasmatic\nnucleus", 3.30, 2.35, 30, GOLD)
        self.play(FadeOut(focus), sky.window.animate.set_fill(SKY_DIM, 1),
                  FadeIn(name), FadeIn(label), run_time=1.47)
        self.at("light -sensing cells")
        beams, cone = light_to_eye(), light_cone()
        self.play(FadeOut(VGroup(name, closeup)), sky.window.animate.set_fill(SKY_DAY, 1), run_time=0.47)
        self.play(Create(beams), FadeIn(cone), run_time=0.82)
        self.at("send it brightness")
        pulse_dot = Dot(optic[0].get_start(), radius=0.12, color=YELLOW)
        path = VMobject().set_points_smoothly(
            [optic[0].get_start(), point(-2.45, 2.18), point(-2.89, 2.01), node.get_center()])
        self.play(MoveAlongPath(pulse_dot, path), run_time=0.94)
        self.play(FadeOut(pulse_dot), run_time=0.38)
        self.finish()


class S03PredictClock(SpokenScene):
    def construct(self):
        head, _, ground, plot, _ = timer_world()
        optic, node, label = optic_picture()
        known, branches = prediction_plot(plot)
        future = plot.curve(wake, x0=12, color=GOLD, width=6)
        legend = text_at("Circadian rhythm", 3.30, 3.34, 30, GOLD)
        beams, cone = light_to_eye(), light_cone()
        unshuttered = sky_picture()
        self.add(head, unshuttered.window, ground, plot, known, future, legend,
                 optic, node, label, schematic(), beams, cone)

        self.at("because daylight")
        self.play(FadeIn(VGroup(unshuttered.sun, unshuttered.horizon)), run_time=1.26)
        self.at("think sunrise creates")
        self.play(FadeOut(future), FadeOut(legend), run_time=1.6)
        self.at("place volunteers")
        shutter = sky_picture(shutter=True)
        self.play(FadeOut(VGroup(beams, cone)), FadeOut(unshuttered), GrowFromEdge(shutter, LEFT),
                  FadeOut(VGroup(plot.ticks, plot.tick_labels)), run_time=1.8)
        self.at("without clocks")
        room = text_at("No Sun or clocks", 3.30, 2.66)
        self.play(FadeIn(room), Create(branches), run_time=1.5)
        self.at("will their internal")
        card = predict_card()
        self.play(FadeIn(card.question, shift=UP * 0.06), run_time=0.92)
        self.at("stop or keep", lead=0.08)
        self.play(FadeIn(card.chips[0]), run_time=0.90)
        self.at("keep cycling", lead=-0.43)
        self.play(FadeIn(card.chips[1]), run_time=1.20)
        self.finish()


class S04PredictPause(PredictPause):
    def construct(self):
        self.add(predict_picture(), predict_card())
        self.wait(self.narration_s)


class S05RevealMelatonin(SpokenScene):
    def construct(self):
        head, sky, ground, plot, known, branches, optic, node, label, room, scope = predict_picture()
        card = predict_card()
        self.add(head, sky, ground, plot, known, branches, optic, node, label, room, scope,
                 card.chips, card.question)

        self.at("it keeps cycling")
        selected = card.chips[1]
        selected[0].set_fill("#392A16", 1)
        self.play(selected[0].animate.set_stroke(GOLD, width=4.5),
                  selected[1].animate.set_color(YELLOW), FadeOut(branches), run_time=0.95)
        hour = ValueTracker(12)
        live = plot.live_curve(wake, hour, GOLD, x0=12)
        fill = under_curve(plot, wake, hour, GOLD, opacity=0.29)
        self.add(live, fill)
        self.at("about every")
        bracket = VGroup(
            Line(point(X0, -0.14), point(X1, -0.14), color=GOLD, stroke_width=2),
            *[Line(point(x, -0.14), point(x, -0.30), color=GOLD, stroke_width=2) for x in (X0, X1)],
        )
        period = text_at("About 24 hours", 2.65, -0.46, 29, GOLD)
        self.play(Create(bracket), FadeIn(period), hour.animate.set_value(24), run_time=2.95)
        self.at("daylight aligns")
        self.play(FadeOut(VGroup(room, card.chips, card.question, bracket, period)), run_time=0.32)
        day = sky_picture()
        self.play(FadeOut(sky), FadeIn(day), run_time=0.65)
        sunrises = VGroup(*[text_at("Sunrise", x, -2.81, 28, YELLOW) for x in (X0 + 0.10, X1 - 0.10)])
        wake_peak = marker(plot, AFTERNOON, wake(AFTERNOON))
        morning_cues = VGroup(*[
            Rectangle(width=0.66, height=2.22, stroke_width=0, fill_color=YELLOW,
                      fill_opacity=0.48).move_to(point(x, -1.23))
            for x in (X0 + 0.36, X1 - 0.36)
        ])
        peak_area = curve_fill(plot, wake, 6, 10, GOLD, 0.50)
        self.play(FadeIn(sunrises), FadeIn(morning_cues), run_time=0.94)
        self.play(GrowFromCenter(wake_peak), FadeIn(peak_area), run_time=1.12)

        self.at("the scn signals")
        pineal = Dot(point(-3.79, 2.38), radius=0.13, color=PURPLE)
        link = Arrow(point(-3.10, 2.30), point(-3.58, 2.38), buff=0, stroke_width=3.2,
                     max_tip_length_to_length_ratio=0.24, color=GOLD)
        signal = brain_focus(node, GOLD)
        self.play(Create(link), GrowFromCenter(signal), FadeOut(VGroup(wake_peak, peak_area, morning_cues, sunrises)), run_time=1.0)
        self.play(GrowFromCenter(pineal), signal.animate.move_to(pineal).set_fill(PURPLE, 0.40)
                  .set_stroke(PURPLE), run_time=0.84)
        self.at("through melatonin")
        level = ValueTracker(0.08)
        meter = melatonin_meter(level)
        melatonin = text_at("Melatonin", 3.30, 2.51, 30, PURPLE)
        self.play(FadeOut(VGroup(day.sun, day.horizon, signal)),
                  day.window.animate.set_fill(SKY_DUSK, 1), FadeIn(meter), run_time=0.9)
        self.play(FadeIn(melatonin), run_time=0.45)
        self.at("the pineal gland")
        gland = text_at("Pineal gland", -5.19, 3.43, 28, PURPLE)
        leader = VMobject(stroke_color=PURPLE, stroke_width=2.6).set_points_as_corners(
            [point(-3.92, 2.38), point(-4.37, 2.38), point(-5.09, 3.19)],
        )
        self.play(FadeIn(gland), Create(leader), level.animate.set_value(0.33), run_time=1.42)
        self.at("normally rises")
        self.play(level.animate.set_value(0.87), run_time=2.9, rate_func=smooth)
        self.at("light during")
        light = text_at("Light at night", 3.30, 3.29, 30, YELLOW)
        self.play(day.window.animate.set_fill(SKY_DAY, 1), FadeIn(light), run_time=0.61)
        self.at("quickly lowers")
        self.play(level.animate.set_value(0.12), run_time=1.0)
        self.finish()


class S06SleepPressureAndIdea(SpokenScene):
    def construct(self):
        head, sky, ground, plot, legend = timer_world()
        wake_line = plot.curve(wake, color=GOLD)
        wake_fill = curve_fill(plot, wake, 0, 24, GOLD, 0.22)
        hour = ValueTracker(0)
        self.add(head, sky, ground, plot, wake_fill, wake_line, legend[0], schematic())

        self.at("alongside that daily")
        blue_fill = under_curve(plot, pressure, hour, BLUE, opacity=0.31)
        blue_line = plot.live_curve(pressure, hour, BLUE)
        blue_dot = plot.dot(hour.get_value, lambda: pressure(hour.get_value()), color=BLUE)
        self.add(blue_fill, blue_line, blue_dot)
        self.play(hour.animate.set_value(4), run_time=2.05, rate_func=linear)
        self.at("pressure builds")
        self.play(hour.animate.set_value(BEDTIME), FadeIn(legend[1]), run_time=2.75, rate_func=linear)
        self.at("is homeostatic")
        asleep = sleep_span(plot)
        homeostat = text_at("Homeostatic", 3.02, 2.11, 30, BLUE)
        self.play(FadeIn(asleep), FadeIn(homeostat), run_time=1.03)
        self.bring_to_front(blue_fill, blue_line, blue_dot, wake_line)
        self.at("sleep drains")
        self.play(hour.animate.set_value(24), run_time=2.65, rate_func=linear)
        self.at("together a daily")
        self.play(FadeOut(homeostat), FadeOut(blue_dot),
                  wake_fill.animate.set_fill(GOLD, 0.39), run_time=1.2)
        self.at("steer alertness")
        cursor = ValueTracker(AFTERNOON)
        pins = time_pins(plot, cursor)
        self.add(pins)
        self.play(cursor.animate.set_value(BEDTIME), run_time=2.54, rate_func=linear)
        self.at("cycling sleep")
        self.play(asleep.animate.set_fill(TEAL, 0.57), FadeOut(pins), run_time=0.85)
        self.finish()


class S07AllNighterSolved(SpokenScene):
    def construct(self):
        head, _, ground, plot, legend = timer_world()
        sky = sky_picture()
        blue_fill = curve_fill(plot, pressure, 0, 24, BLUE, 0.30)
        gold_fill = curve_fill(plot, wake, 0, 24, GOLD, 0.26)
        self.add(head, sky, ground, plot, sleep_span(plot, 0.33), gold_fill, blue_fill,
                 plot.curve(wake, color=GOLD), plot.curve(pressure, color=BLUE), legend, schematic())
        hour = ValueTracker(3)
        pins = time_pins(plot, hour)

        self.at("watch both timers")
        self.add(pins)
        self.play(hour.animate.set_value(AFTERNOON), run_time=2.8, rate_func=linear)
        self.at("by afternoon")
        part = curve_fill(plot, pressure, 4, AFTERNOON, BLUE, 0.59)
        self.play(FadeIn(part), run_time=1.35)
        self.at("clock's wake signal")
        high = curve_fill(plot, wake, 4, AFTERNOON, GOLD, 0.65)
        self.play(FadeOut(part), FadeIn(high), run_time=1.75)
        self.at("near bedtime")
        self.play(FadeOut(high), hour.animate.set_value(13), run_time=1.8)
        self.at("higher still")
        self.play(blue_fill.animate.set_fill(BLUE, 0.53), run_time=0.93)
        self.at("wake signal falls")
        self.play(hour.animate.set_value(BEDTIME), gold_fill.animate.set_fill(GOLD, 0.16),
                  dusk_transition(sky), run_time=1.8, rate_func=linear)
        sky.sun.clear_updaters()
        self.at("feeling sharp")
        focus = marker(plot, AFTERNOON, 0.88)
        self.play(FadeIn(focus), FadeOut(pins), run_time=0.55)
        alert = curve_fill(plot, lambda _: 0.86, 7.25, 8.75, TEXT, 0.35)
        drowsy = curve_fill(plot, lambda _: 0.14, 15.25, 16.75, TEXT, 0.35)
        self.add(alert)
        self.play(focus.animate.move_to(plot.pt(BEDTIME, 0.12)), ReplacementTransform(alert, drowsy),
                  ReplacementTransform(head.eye, head.lid), run_time=1.88)
        self.finish()


class S08EnteringSleepEeg(SpokenScene):
    def construct(self):
        head, sky, ground, plot, legend = timer_world(sleeping=True)
        stage_ground, _ = track_plot(stages=True)
        timers = VGroup(sleep_span(plot, 0.33), curve_fill(plot, wake, 0, 24, GOLD, 0.16),
                       curve_fill(plot, pressure, 0, 24, BLUE, 0.53), plot.curve(wake, color=GOLD),
                       plot.curve(pressure, color=BLUE), marker(plot, BEDTIME, 0.12))
        self.add(head, sky, ground, plot, timers, legend, schematic())

        self.at("look inside")
        brain_window = eeg_panel()
        self.play(FadeOut(sky), FadeIn(brain_window), FadeOut(legend), run_time=1.35)
        self.at("a sleeper looks")
        self.play(head.animate.scale(HEAD_ZOOM, about_point=HEAD_CENTER), run_time=1.23)
        self.at("brain never shuts")
        self.play(head.folds.animate.set_stroke(TEXT, 2.7),
                  head.brain.animate.set_fill("#516685", 1), run_time=2.0)
        self.at("scalp sensors record")
        sensors = scalp_sensors(zoomed=True)
        self.play(LaggedStart(*[GrowFromCenter(dot) for dot in sensors], lag_ratio=0.25), run_time=1.1)
        self.play(FadeIn(text_at("EEG sensors", -0.43, 3.46, 28)), run_time=0.6)
        self.at("electroencephalogram")
        trace = eeg_trace("mixed")
        self.play(Create(trace), run_time=2.45, rate_func=linear)
        self.play(FadeIn(wave_label("EEG")), run_time=0.53)
        self.at("across a night")
        divider, arcs = night_picture()
        self.play(FadeOut(timers), FadeOut(plot), ReplacementTransform(ground, stage_ground),
                  Create(divider), run_time=0.42)
        self.play(LaggedStart(*[FadeIn(a) for a in arcs], lag_ratio=0.55), run_time=1.35)
        self.at("four to six")
        self.play(FadeIn(text_at("4–6 cycles", 0, -2.79, 31)), run_time=0.76)
        self.finish()


class S09NremStages(SpokenScene):
    def construct(self):
        head, sensors, sensor_label = sleeping_closeup()
        eeg = eeg_panel()
        trace = eeg_trace("mixed")
        eeg_label = wave_label("EEG")
        divider, arcs = night_picture()
        cycles = text_at("4–6 cycles", 0, -2.79, 31)
        ground, _ = track_plot(stages=True)
        self.add(head, sensors, sensor_label, eeg, trace, eeg_label, ground,
                 divider, arcs, cycles, schematic())

        self.at("each cycle lasts")
        start = X0
        end = X0 + (X1 - X0) / 5
        bracket = Line(point(start, -2.32), point(end, -2.32), color=TEAL, stroke_width=4)
        length = text_at("90–110 min", (start + end) / 2, -2.70, 29, TEAL)
        self.play(Create(bracket), FadeOut(cycles),
                  arcs[1:].animate.set_opacity(0.27), run_time=1.34)
        self.at("90 to 110")
        self.play(FadeIn(length), run_time=0.82)
        self.at("three stages of")
        shares, blocks, labels = shares_picture()
        self.play(FadeOut(VGroup(divider, arcs, bracket, length)), FadeIn(shares[2]), run_time=0.64)
        self.play(LaggedStart(*[FadeIn(b) for b in blocks], lag_ratio=0.25), run_time=1.45)
        nrem_right = blocks[2].get_right()[0]
        nrem_line = Line(point(X0, -2.24), point(nrem_right, -2.24), stroke_color=TEAL, stroke_width=3)
        nrem_label = text_at("Non-REM sleep", (X0 + nrem_right) / 2, -2.78, 29, TEAL)
        self.play(FadeIn(labels[:3]), Create(nrem_line), FadeIn(nrem_label), run_time=0.60)
        self.at("eyes lack rapid")
        eye_accent = head.lid.copy().set_stroke(TEAL, 5)
        self.play(Create(eye_accent), run_time=0.79)

        self.at("light n1 brings")
        theta = eeg_trace("theta")
        self.play(ReplacementTransform(trace, theta), FadeOut(VGroup(eye_accent, nrem_line, nrem_label)),
                  blocks[0].animate.set_fill("#6FD2D4", 0.53), run_time=1.22)
        self.at("theta waves")
        theta_label = wave_label("Theta waves")
        self.play(swap(eeg_label, theta_label, 0.65))
        self.at("5 of")
        n1 = stage_note("N1 · ≈5%", -4.86, TEAL)
        self.play(FadeIn(n1), run_time=0.83)

        self.at("in n2")
        pulse_wave = eeg_trace("pulse")
        pulse_title = wave_label("Heart rate slows")
        self.play(FadeOut(theta_label), FadeOut(n1), run_time=0.20)
        self.play(blocks[1].animate.set_fill(TEAL, 0.56), FadeIn(pulse_title),
                  ReplacementTransform(theta, pulse_wave), run_time=0.33)
        self.at("body temperature", lead=-0.16)
        temp_title = wave_label("Body temperature drops")
        temperature, liquid = thermometer()
        self.play(FadeOut(VGroup(pulse_wave, pulse_title)), run_time=0.20)
        self.play(FadeIn(VGroup(temperature, temp_title)), run_time=0.27)
        self.play(liquid.animate.put_start_and_end_on(point(3.30, 0.97), point(3.30, 1.48)), run_time=0.90)
        self.finish()


class S10N3AndRem(SpokenScene):
    def construct(self):
        head, sensors, sensor_label = sleeping_closeup()
        eeg = eeg_panel()
        ground, _ = track_plot(stages=True)
        shares, blocks, labels = shares_picture()
        blocks[0].set_fill("#6FD2D4", 0.53)
        blocks[1].set_fill(TEAL, 0.56)
        temperature, liquid = thermometer()
        liquid.put_start_and_end_on(point(3.30, 0.97), point(3.30, 1.48))
        temp_title = wave_label("Body temperature drops")
        self.add(head, sensors, sensor_label, eeg, ground, blocks, labels[:3], shares[2],
                 temperature, temp_title, schematic())

        self.at("deep n3")
        self.play(blocks[2].animate.set_fill("#1E6474", 1),
                  FadeOut(temperature), FadeOut(temp_title), run_time=1.6)
        self.at("25 of")
        n3 = stage_note("N3 · ≈25%", blocks[2].get_x(), TEAL)
        self.play(FadeIn(n3), run_time=0.88)
        self.at("large slow delta")
        delta = eeg_trace("delta")
        delta_label = wave_label("Delta waves")
        self.play(Create(delta), eeg.animate.set_fill("#20515E", 1), run_time=1.89, rate_func=linear)
        self.play(FadeIn(delta_label), run_time=0.71)
        self.at("high sleep pressure")
        pressure_label = stage_note("High sleep pressure", -2.45, BLUE)
        pressure_arrow = Arrow(pressure_label.get_right() + RIGHT * 0.18, n3.get_left() + LEFT * 0.17, buff=0,
                               color=BLUE, stroke_width=3.0, max_tip_length_to_length_ratio=0.27)
        self.play(FadeIn(pressure_label), run_time=0.85)
        self.at("increases n3 sleep")
        n3_x = blocks[2].get_right()[0] - 0.43
        n3_up = Arrow(point(n3_x, -1.79), point(n3_x, -1.10), buff=0,
                      color=TEXT, stroke_width=5)
        self.play(blocks[2].animate.set_fill("#277484", 1).set_stroke("#6FD2D4", width=4),
                  Create(pressure_arrow), GrowArrow(n3_up), run_time=1.20)
        self.at("rapid eye movement")
        self.play(FadeOut(VGroup(pressure_label, pressure_arrow, n3, n3_up)), FadeOut(delta),
                  FadeOut(delta_label), eeg.animate.set_fill("#283849", 1),
                  blocks[2].animate.set_stroke("#25949D", width=2.2), run_time=0.62)
        self.play(blocks[3].animate.set_fill(ORANGE, 0.52), run_time=1.45)
        self.at("covers about")
        rem = stage_note("REM · ≈25%", blocks[3].get_x(), ORANGE)
        self.play(FadeIn(labels[3]), FadeIn(rem), run_time=1.13)

        self.at("in rem the")
        eye_panel, under_lid, close_lid, pupil = rem_eye()
        eye_title = wave_label("Under the closed lid")
        self.play(ReplacementTransform(eeg, eye_panel), FadeIn(under_lid), Create(close_lid),
                  FadeIn(pupil), FadeIn(eye_title), run_time=1.33)
        self.at("can dart beneath")
        self.play(Succession(
            pupil.animate.move_to(point(4.12, 1.41)), pupil.animate.move_to(point(2.48, 1.41)),
            pupil.animate.move_to(point(3.79, 1.41)), lag_ratio=1,
        ), run_time=1.11)
        self.at("body stays still")
        self.play(pupil.animate.move_to(point(3.30, 1.41)), run_time=0.53)
        self.finish()


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        head, sensors, sensor_label = sleeping_closeup()
        sky = sky_picture("dusk")
        old_sky, eye_outline, lid, pupil = rem_eye()
        ground, _ = track_plot(axis_labels=False, stages=True)
        timer_ground, plot = track_plot(axis_labels=False)
        divider, arcs = night_picture()
        shares, blocks, labels = shares_picture()
        for block, fill, opacity in zip(blocks, ("#6FD2D4", TEAL, "#277484", ORANGE), (0.53, 0.56, 1, 0.52)):
            block.set_fill(fill, opacity)
        rem_note = stage_note("REM · ≈25%", blocks[3].get_x(), ORANGE)
        eye_title = wave_label("Under the closed lid")
        self.add(head, sensors, sensor_label, old_sky, eye_outline, lid, pupil, eye_title, ground,
                 shares, rem_note, schematic())
        benefits = VGroup(
            stage_note("Recovery", -3.46, TEAL),
            stage_note("Alertness", 0, TEAL),
            stage_note("Memory", 3.46, TEAL),
        )

        self.at("sleep supports physical")
        self.play(FadeOut(VGroup(labels, shares[2], rem_note, sensor_label, eye_title)), run_time=0.26)
        self.play(FadeOut(VGroup(sensors, eye_outline, lid, pupil, blocks)),
                  FadeOut(old_sky), FadeIn(sky), FadeIn(divider), FadeIn(arcs),
                  head.animate.scale(1 / HEAD_ZOOM, about_point=HEAD_CENTER), run_time=0.54)
        self.play(FadeIn(benefits[0]), run_time=0.95)
        self.at("daytime alertness")
        self.play(FadeIn(benefits[1]), run_time=0.92)
        self.at("stabilizing new")
        self.play(FadeIn(benefits[2]), head.brain.animate.set_fill("#516685", 1), run_time=1.47)
        self.at("your clock and")
        gold = plot.curve(wake, x1=BEDTIME, color=GOLD)
        blue = plot.curve(pressure, x1=BEDTIME, color=BLUE)
        wake_area = curve_fill(plot, wake, 0, BEDTIME, GOLD, 0.37)
        pressure_area = curve_fill(plot, pressure, 0, BEDTIME, BLUE, 0.39)
        onset = plot.pt(BEDTIME, 0)
        bedside = night_picture(center_y=-1.52, scale=0.92, left=onset[0])
        self.play(FadeOut(benefits), ReplacementTransform(ground, timer_ground),
                  Transform(VGroup(divider, arcs), VGroup(*bedside)), run_time=0.68)
        self.play(Create(gold), Create(blue), FadeIn(wake_area), FadeIn(pressure_area), run_time=0.91)
        self.at("set bedtime")
        onset_band = Line(onset, onset + UP * 2.33, color=TEXT, stroke_width=5)
        onset_text = text_at("Bedtime", onset[0], -2.76, 29)
        legend = rhythm_legend(both=True)
        self.play(Create(onset_band), FadeIn(onset_text), FadeIn(legend), run_time=0.8)
        self.at("brain stays active")
        self.play(head.folds.animate.set_stroke(TEXT, 2.7), head.brain.animate.set_fill("#66819C", 1),
                  LaggedStart(*[arc[:2].animate.set_fill(opacity=0.90) for arc in arcs], lag_ratio=0.25),
                  run_time=2.28)
        self.at("sleep labs test")
        sensors = scalp_sensors()
        wider_night = VGroup(*night_picture(center_y=-1.58, scale=0.95))
        self.play(FadeIn(sensors), FadeOut(VGroup(onset_band, onset_text, gold, blue, wake_area, pressure_area, legend)),
                  Transform(VGroup(divider, arcs), wider_night), run_time=1.06)
        self.at("short sleep")
        handoff = VGroup(text_at("Short sleep", -3.8, -0.44, 29),
                         text_at("Dreaming", 0, -0.44, 29),
                         text_at("Evening light", 3.8, -0.44, 29))
        self.play(FadeIn(handoff[0]), run_time=0.59)
        self.at("dreaming and")
        self.play(FadeIn(handoff[1]), run_time=0.55)
        self.at("evening light")
        self.play(FadeIn(handoff[2]), sky.window.animate.set_fill(SKY_DAY, 1), run_time=0.87)
        self.finish()


class S12End(EndCard):
    LINE = "Two timers guide sleep timing, and sleep unfolds in cycles."
