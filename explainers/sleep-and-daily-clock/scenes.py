"""Your Daily Clock and Active Sleep.

Colour map: GOLD light and eye signals, TEAL circadian timing, ORANGE sleep
pressure, PURPLE melatonin, GREEN attention and memory, CORAL focus slips.
Slate is the shared room and head. The plots and unnumbered gauges are schematic.
"""
from bp_parts import *
from bp_style import EndCard
from layout_check import Checker

ORANGE = "#F5A34F"
PURPLE = "#A888E0"
CORAL = RED
SLATE = "#34465D"
SLATE_DARK = "#253345"
SLATE_LIGHT = "#647B95"
INK = "#151D29"
TEAL_FILL = "#28656E"
PURPLE_FILL = "#534477"
PLOT_BOX = (0.95, 4.92, -1.92, 1.9)
DAY = 24
BEDTIME = 17  # Hours since schematic morning, when the circadian wake signal is low.
PRESSURE_AT_WAKE = 0.17
LATE_SHIFT = 2
SHORT_NIGHT_START = BEDTIME + LATE_SHIFT
LATE_SLEEP_PRESSURE_LEVEL = 0.92  # Schematic gauge level at delayed sleep onset.


def point(x, y):
    return np.array([x, y, 0.0])


def bezier(start, segments, **style):
    path = VMobject(**style)
    path.start_new_path(point(*start))
    for controls in segments:
        path.add_cubic_bezier_curve_to(*(point(*pair) for pair in controls))
    return path


def head_world(zoom=1, asleep=False, dark=False, screen_lit=False):
    """The same head, eye and clock attachment point throughout the film."""
    skin = SLATE_DARK if dark else SLATE
    if screen_lit:
        skin = "#575143"
    silhouette = bezier(
        (-2.58, -2.92),
        [
            ((-2.56, -2.43), (-2.59, -1.91), (-3.06, -1.82)),
            ((-3.66, -1.87), (-4.43, -1.95), (-4.43, -1.44)),
            ((-4.43, -1.14), (-4.35, -0.95), (-4.45, -0.77)),
            ((-4.57, -0.65), (-4.94, -0.70), (-4.85, -0.42)),
            ((-4.68, -0.12), (-4.41, 0.15), (-4.42, 0.59)),
            ((-4.46, 1.82), (-3.57, 2.60), (-2.29, 2.65)),
            ((-0.92, 2.78), (0.26, 1.92), (0.35, 0.66)),
            ((0.50, -0.59), (-0.10, -1.19), (-0.55, -1.77)),
            ((-0.79, -2.11), (-0.70, -2.58), (-0.57, -2.92)),
            ((-1.24, -3.05), (-1.94, -3.05), (-2.58, -2.92)),
        ],
        stroke_color=SLATE_LIGHT, stroke_width=4, fill_color=skin, fill_opacity=1,
    )
    brain = bezier(
        (-3.86, 0.65),
        [
            ((-4.00, 1.33), (-3.45, 1.91), (-2.97, 1.89)),
            ((-2.79, 2.19), (-2.39, 2.27), (-2.10, 2.13)),
            ((-1.77, 2.32), (-1.26, 2.06), (-1.18, 1.87)),
            ((-0.63, 1.87), (-0.20, 1.42), (-0.36, 1.02)),
            ((-0.06, 0.78), (-0.31, 0.16), (-0.71, 0.12)),
            ((-0.90, -0.33), (-1.45, -0.39), (-1.75, -0.16)),
            ((-2.11, -0.35), (-2.76, -0.21), (-2.85, 0.00)),
            ((-3.28, -0.04), (-3.83, 0.18), (-3.86, 0.65)),
        ],
        stroke_color=SLATE_LIGHT, stroke_width=2.5,
        fill_color="#455B74" if not dark else "#35475F", fill_opacity=1,
    )
    eye_at = point(-4.02, 0.32)
    if asleep:
        eye = ArcBetweenPoints(eye_at + LEFT * 0.26, eye_at + RIGHT * 0.21, angle=0.65,
                               color=TEXT, stroke_width=4)
    else:
        eye = VGroup(
            Ellipse(width=0.47, height=0.23, color=TEXT, stroke_width=2.5,
                    fill_color=INK, fill_opacity=1).move_to(eye_at),
            Dot(eye_at + LEFT * 0.08, radius=0.065, color=GOLD),
        )
    mouth = Line(point(-4.35, -1.10), point(-4.08, -1.12), color=SLATE_LIGHT, stroke_width=3)
    group = VGroup(silhouette, brain, eye, mouth)
    anchor = point(-2.15, 0.2)
    group.scale(zoom, about_point=anchor)
    group.eye_at = anchor + zoom * (eye_at - anchor)
    group.clock_at = anchor + zoom * (point(-2.05, 0.85) - anchor)
    group.silhouette = silhouette
    group.eye = eye
    group.brain = brain
    return group


def tablet(center=(-5.92, -0.46, 0), lit=True):
    shell = RoundedRectangle(width=1.02, height=1.85, corner_radius=0.16,
                             stroke_color=GOLD if lit else SLATE_LIGHT, stroke_width=4,
                             fill_color=INK, fill_opacity=1).move_to(center)
    glass = RoundedRectangle(width=0.76, height=1.48, corner_radius=0.10,
                             stroke_width=0, fill_color=GOLD if lit else SLATE_DARK,
                             fill_opacity=0.93).move_to(shell).shift(UP * 0.055)
    return VGroup(shell, glass).rotate(-0.17, about_point=shell.get_center())


def light_rays(source, target, strength=1):
    """A beam from the actual light source, converging on the eye."""
    a, b = np.array(source), np.array(target)
    cone = Polygon(a + DOWN * 0.53, a + UP * 0.62, b + UP * 0.12, b + DOWN * 0.12,
                   stroke_width=0, fill_color=GOLD, fill_opacity=0.32 * strength)
    rays = VGroup(*[
        Line(a + UP * offset, b + UP * offset * 0.16, color=GOLD, stroke_width=3,
             stroke_opacity=0.78 * strength)
        for offset in (-0.38, 0, 0.45)
    ])
    return VGroup(cone, rays)


def lamp(lit=True):
    base = RoundedRectangle(width=1.64, height=0.19, corner_radius=0.08,
                            stroke_width=0, fill_color=SLATE_LIGHT, fill_opacity=1).move_to(point(3.68, -2.87))
    stem = Line(point(3.68, -2.80), point(3.68, 0.22), color=SLATE_LIGHT, stroke_width=6)
    shade = Polygon(point(3.04, 1.18), point(4.32, 1.18), point(4.78, 0.04), point(2.58, 0.04),
                    stroke_color=GOLD if lit else SLATE_LIGHT, stroke_width=4,
                    fill_color=GOLD if lit else SLATE_DARK, fill_opacity=1)
    basin = Polygon(point(2.64, 0.02), point(4.72, 0.02), point(5.69, -2.73), point(1.67, -2.73),
                    stroke_width=0, fill_color=GOLD, fill_opacity=0.25 if lit else 0)
    switch = Line(point(4.20, 0.04), point(4.20, -0.55), color=SLATE_LIGHT, stroke_width=3)
    return VGroup(basin, stem, base, shade, switch)


def brain_clock(phase, center, radius=0.72):
    """Full 24-hour clock face. Its hand and the plot use the same phase."""
    face = Circle(radius=radius, color=TEAL, stroke_width=4, fill_color=INK,
                  fill_opacity=1).move_to(center)
    marks = VGroup(*[
        Line(center + radius * 0.74 * direction, center + radius * 0.91 * direction,
             color=TEAL, stroke_width=3)
        for direction in (UP, RIGHT, DOWN, LEFT)
    ])

    def hand():
        angle = TAU * (phase.get_value() + 8) / DAY
        axis = np.array([np.sin(angle), np.cos(angle), 0])
        return VGroup(
            Line(center - radius * 0.20 * axis, center + radius * 0.66 * axis,
                 color=TEAL, stroke_width=7),
            Dot(center, radius=0.09, color=TEAL),
        )

    return VGroup(face, marks, always_redraw(hand))


def wake_drive(hour, shift=0):
    # 24 h cosine, peak at 17:00, from Sleep and Rhythms' schematic model.
    # The baseline and amplitude here normalize the wake signal for display.
    return 0.50 + 0.37 * np.cos(TAU * (hour - 9 - shift) / DAY)


def build_pressure(hours, start=PRESSURE_AT_WAKE):
    # Sleep and Rhythms, "The two-process model in numbers" (illustrative τ in hours).
    return 1 - (1 - start) * np.exp(-hours / 18)


def drain_pressure(hours, start):
    return start * np.exp(-hours / 4)


def melatonin(hour, evening_light=0):
    # A normalized evening rise. The attenuation endpoint uses the lesson's
    # Chang et al. screen comparison (55.1% suppression); neither axis is quantitative.
    evening = np.clip((hour - 10) / (DAY - 10), 0, 1)
    return (1 - 0.551 * evening_light) * (0.08 + 0.77 * (1 - np.cos(PI * evening)) / 2)


def daily_axes():
    axes = Plot(box=PLOT_BOX, xr=(0, DAY), yr=(0, 1),
                xticks=[(0, "Morning"), (12, "Evening"), (24, "Morning")], color=GREY, size=28, stroke=2.5)
    axes.tick_labels.set_color(TEXT)
    return axes


def hormone_axes():
    axes = Plot(box=PLOT_BOX, xr=(0, DAY), yr=(0, 1),
                xticks=[(12, "Evening"), (24, "Night")], color=GREY, size=28, stroke=2.5)
    axes.tick_labels.set_color(TEXT)
    return axes


def phase_curve(axes, fn, end=DAY, color=TEAL, fill_color=TEAL_FILL):
    if end < 0.01:
        return VGroup()
    trace = axes.curve(fn, x1=end, color=color, width=6, n=72)
    points = [*trace.get_start_anchors(), trace.get_end()]
    shade = Polygon(axes.pt(0, 0), *points, axes.pt(end, 0), stroke_width=0,
                    fill_color=fill_color, fill_opacity=0.83)
    return VGroup(shade, trace)


def schematic():
    return scope_tag(size=28, color=TEXT)


def gauge(level, center=(5.98, -0.15, 0), height=3.65, width=1.05):
    """The reference film's filled vertical gauge, without numeric ticks."""
    outline = RoundedRectangle(width=width, height=height, corner_radius=0.14,
                               color=ORANGE, stroke_width=3, fill_color=INK, fill_opacity=1).move_to(center)
    floor = outline.get_bottom() + UP * 0.14

    def fill():
        h = max(0.025, (height - 0.28) * level.get_value())
        fill_bar = RoundedRectangle(width=width - 0.26, height=h,
                                    corner_radius=min(0.09, h / 2), stroke_width=0,
                                    fill_color=ORANGE, fill_opacity=0.93)
        return fill_bar.move_to(floor + UP * h / 2)

    return VGroup(outline, always_redraw(fill))


def pressure_label():
    return T("Sleep\npressure", 29, ORANGE, line_spacing=0.84).move_to(point(5.91, 2.36))


def rhythm_label():
    return T("Circadian rhythm (24 h)", 30, TEAL).move_to(point(2.72, 2.64))


def solar_symbol(color=GOLD):
    core = Circle(radius=0.20, color=color, fill_color=color, fill_opacity=1, stroke_width=0)
    rays = VGroup(*[
        Line(0.27 * np.array([np.cos(a), np.sin(a), 0]), 0.38 * np.array([np.cos(a), np.sin(a), 0]),
             color=color, stroke_width=3)
        for a in np.arange(8) * TAU / 8
    ])
    return VGroup(core, rays)


def lunar_symbol():
    disk = Circle(radius=0.29)
    mask = Circle(radius=0.254).shift(point(0.12, 0.10))
    return Difference(disk, mask, color=TEXT, fill_color=TEXT, fill_opacity=1, stroke_width=0)


def receptor_path(head):
    start, end = head.eye_at + RIGHT * 0.2, head.clock_at + LEFT * 0.69
    path = CubicBezier(start, start + point(0.48, 0.27), end + point(-0.47, -0.08), end,
                       stroke_color=GOLD, stroke_width=4)
    cells = VGroup(*[Dot(head.eye_at + point(x, y), radius=0.07, color=GOLD)
                     for x, y in ((0.07, 0.12), (0.18, 0.10), (0.23, -0.01), (0.14, -0.09))])
    return cells, path


def melatonin_channel(head):
    start = head.clock_at + point(0.16, -0.76)
    route = CubicBezier(start, start + point(0.40, -0.23), start + point(0.60, -0.99),
                        start + point(0.04, -2.27), color=PURPLE, stroke_width=6)
    return route


def traveling_signal(path, color, radius=0.105, count=4, run_time=2.3):
    return LaggedStart(*[
        Succession(FadeIn(dot, run_time=0.14),
                   MoveAlongPath(dot, path, rate_func=linear, run_time=1.25),
                   FadeOut(dot, run_time=0.14))
        for dot in (Dot(path.get_start(), radius=radius, color=color) for _ in range(count))
    ], lag_ratio=0.32, run_time=run_time)


def focus_symbol(center):
    disk = Circle(radius=0.66, stroke_color=GREEN, stroke_width=3,
                  fill_color="#243D32", fill_opacity=1)
    target = Circle(radius=0.34, color=GREEN, stroke_width=4)
    return VGroup(disk, target, Dot(radius=0.12, color=GREEN)).move_to(center)


def memory_symbol(center):
    disk = Circle(radius=0.66, stroke_color=GREEN, stroke_width=3,
                  fill_color="#243D32", fill_opacity=1)
    nodes = [point(-0.26, -0.15), point(0.04, 0.27), point(0.30, -0.16)]
    links = VGroup(Line(nodes[0], nodes[1], color=GREEN, stroke_width=5),
                   Line(nodes[1], nodes[2], color=GREEN, stroke_width=5))
    return VGroup(disk, links, *[Dot(p, radius=0.11, color=GREEN) for p in nodes]).move_to(center)


def predict_picture(level, shift):
    head = head_world(dark=True)
    screen = tablet()
    beam = light_rays(screen.get_right() + LEFT * 0.16, head.eye_at)
    clock = brain_clock(shift, head.clock_at)
    pressure = gauge(level)
    return VGroup(head, screen, beam, clock, pressure, pressure_label(), schematic())


def predict_card():
    prompt = question_card("Erase pressure, or keep building?",
                           ("○  erases pressure", "○  keeps building"),
                           size=39, chip_size=29, color=TEXT, y=3.21,
                           chips_at=point(2.98, 0.22))
    for option in prompt.chips:
        option[0].set_fill("#52637A", opacity=1)
    return prompt


def sleep_window(start):
    """Same clock positions in both sleep-window comparisons. The dawn end stays fixed."""
    left, right, y = 0.76, 4.95, -1.48
    length = right - left
    track = RoundedRectangle(width=length, height=0.64, corner_radius=0.14,
                             stroke_color=SLATE_LIGHT, stroke_width=3,
                             fill_color=SLATE_DARK, fill_opacity=1).move_to(point((left + right) / 2, y))

    def fill():
        x = left + 0.12 + (length - 0.24) * (start.get_value() - BEDTIME) / (DAY - BEDTIME)
        width = right - 0.12 - x
        return RoundedRectangle(width=width, height=0.42, corner_radius=0.09, stroke_width=0,
                                fill_color=TEAL, fill_opacity=0.97).move_to(point(x + width / 2, y))

    dawn = Line(point(right, y - 0.42), point(right, y + 0.42), color=TEXT, stroke_width=4)
    bed_label = T("Bedtime", 28, TEXT).move_to(point(left + 0.38, y - 0.77))
    wake_label = T("Wake", 28, TEXT).move_to(point(right - 0.16, y - 0.77))
    return VGroup(track, always_redraw(fill), dawn, bed_label, wake_label)


class S00Hook(SpokenScene, TitleCard):
    LESSON = "Sleep and the Daily Clock"
    TITLE = "Your Daily Clock and Active Sleep"

    def construct(self):
        head, screen, bedside = head_world(screen_lit=True), tablet(), lamp()
        beam = light_rays(screen.get_right() + LEFT * 0.16, head.eye_at)
        question = T("?", 91, GOLD, weight=BOLD).move_to(point(-3.25, 3.13))
        self.add(head, bedside, screen, beam)
        self.at("why are you")
        self.play(FadeIn(question, scale=0.85), run_time=0.65)
        self.at("yet groggy")
        tired_eye = head_world(asleep=True).eye
        self.play(Transform(head.eye, tired_eye), head.silhouette.animate.set_fill(SLATE),
                  Indicate(question, color=GOLD, scale_factor=1.18), run_time=1.7)
        self.at("you finish reading")
        lit_head = head_world(screen_lit=True)
        self.play(FadeOut(question), Transform(head.eye, lit_head.eye),
                  head.silhouette.animate.set_fill("#69604B"),
                  Transform(beam, light_rays(screen.get_right() + LEFT * 0.16, head.eye_at, 1.35)),
                  run_time=1.25)
        self.at("then switch off")
        dark_head, dark_lamp = head_world(dark=True), lamp(lit=False)
        self.play(Transform(bedside, dark_lamp), Transform(head, dark_head),
                  screen.animate.shift(DOWN * 1.63),
                  Transform(beam, light_rays(point(-5.54, -2.10), dark_head.eye_at, 0.28)), run_time=1.75)
        self.at("two hidden body systems")
        self.play(FadeOut(bedside), run_time=0.65)
        self.finish()


class S01Title(TitleCard):
    LESSON = S00Hook.LESSON
    TITLE = S00Hook.TITLE

    def construct(self):
        head = head_world(dark=True)
        screen = tablet(center=(-5.92, -2.09, 0))
        beam = light_rays(point(-5.54, -2.10), head.eye_at, 0.28)
        title = T(self.TITLE.replace(" and ", "\nand "), 51, font=TITLE_FONT,
                  line_spacing=0.95).move_to(point(3.43, 0.15))
        rule = Line(point(2.54, -1.23), point(4.32, -1.23), color=GOLD, stroke_width=4)
        self.add(head, screen, beam, title)
        self.play(GrowFromCenter(rule), Indicate(beam, color=GOLD, scale_factor=1), run_time=1.75)
        self.wait(0.25)


class S02CircadianRhythm(SpokenScene):
    def construct(self):
        head = head_world(dark=True)
        screen = tablet(center=(-5.92, -2.09, 0))
        beam = light_rays(point(-5.54, -2.10), head.eye_at, 0.28)
        axes = daily_axes()
        hour = ValueTracker(0)
        clock = brain_clock(hour, head.clock_at)
        trace = always_redraw(lambda: phase_curve(axes, wake_drive, min(DAY, hour.get_value())))
        dot = axes.dot(lambda: hour.get_value() % DAY, lambda: wake_drive(hour.get_value()),
                       color=TEXT, ring=TEAL, radius=0.095)
        sun = solar_symbol().move_to(point(-5.72, 1.12))
        moon = lunar_symbol().move_to(sun)
        self.add(head, screen, beam)
        self.at("the first system")
        self.play(FadeOut(screen), FadeOut(beam), FadeIn(clock), FadeIn(axes), FadeIn(schematic()), run_time=1.35)
        self.at("circadian rhythm")
        self.add(trace, dot)
        self.play(FadeIn(rhythm_label()), FadeIn(sun), Transform(head, head_world()),
                  hour.animate.set_value(3), run_time=1.25, rate_func=linear)
        self.at("a body pattern")
        self.play(hour.animate.set_value(12), run_time=3.88, rate_func=linear)
        self.at("shifts your alertness")
        self.play(ReplacementTransform(sun, moon), hour.animate.set_value(17), run_time=2.2, rate_func=linear)
        self.at("keeps running")
        self.play(hour.animate.set_value(21), run_time=1.72, rate_func=linear)
        self.at("steady darkness")
        self.play(FadeOut(moon), Transform(head, head_world(dark=True)),
                  hour.animate.set_value(DAY + 5), run_time=1.13, rate_func=linear)
        self.finish()


class S03SleepPressure(SpokenScene):
    def construct(self):
        head, axes = head_world(dark=True), daily_axes()
        hour = ValueTracker(5)
        level = ValueTracker(build_pressure(5))
        clock = brain_clock(hour, head.clock_at)
        column = gauge(level)
        dot = axes.dot(lambda: hour.get_value(), lambda: wake_drive(hour.get_value()), ring=TEAL, radius=0.095)
        end_level = build_pressure(BEDTIME)
        self.add(head, clock, axes, phase_curve(axes, wake_drive), rhythm_label(), dot, schematic())
        self.at("the second system")
        self.play(FadeIn(column), run_time=1.10)
        self.at("sleep pressure")
        self.play(FadeIn(pressure_label()), run_time=0.75)
        self.at("the drive to sleep")
        self.play(Indicate(column[0], color=ORANGE, scale_factor=1.04), run_time=1.55)
        self.at("it builds steadily")
        self.add(level)
        level.add_updater(lambda m: m.set_value(build_pressure(hour.get_value())))
        self.play(hour.animate.set_value(BEDTIME), run_time=2.06, rate_func=linear)
        self.at("and drains")
        level.clear_updaters()
        level.add_updater(lambda m: m.set_value(drain_pressure(hour.get_value() - BEDTIME, end_level)))
        self.play(hour.animate.set_value(DAY - 0.02), run_time=2.45, rate_func=linear)
        level.clear_updaters()
        self.at("when high sleep pressure")
        # Replay the wake-to-sleep turning point, on the same daily axis.
        self.play(FadeOut(dot), run_time=0.28)
        hour.set_value(BEDTIME)
        level.set_value(end_level)
        self.play(FadeIn(dot), run_time=0.48)
        halo = Circle(radius=0.39, color=TEAL, stroke_width=5,
                      fill_color=TEAL, fill_opacity=0.18).move_to(axes.pt(BEDTIME, wake_drive(BEDTIME)))
        night = Rectangle(width=1.40, height=3.70, stroke_width=0, fill_color=TEAL, fill_opacity=0.22)
        night.move_to(axes.pt(BEDTIME + 1, 0.50))
        self.at("nighttime dip")
        self.play(FadeIn(night), FadeIn(halo, scale=0.45), run_time=1.05)
        self.at("falling asleep")
        easy = T("Easy sleep", 32, TEXT).move_to(point(2.98, -3.07))
        self.play(FadeIn(easy), run_time=0.8)
        self.finish()


class S04EyeToClock(SpokenScene):
    def construct(self):
        head, axes = head_world(dark=True), daily_axes()
        close = head_world(zoom=1.13, dark=True)
        hour, shift = ValueTracker(BEDTIME), ValueTracker(0)
        clock = brain_clock(hour, head.clock_at)
        wave = always_redraw(lambda: phase_curve(axes, lambda x: wake_drive(x, shift.get_value())))
        screen = tablet(center=(-5.98, -0.50, 0))
        beam = light_rays(point(-5.62, -0.46), close.eye_at)
        cells, path = receptor_path(close)
        self.add(head, clock, axes, wave, rhythm_label(), schematic())
        self.at("you might think eyes")
        self.play(Transform(head, close), clock.animate.move_to(close.clock_at), run_time=2.15)
        self.remove(clock)
        clock = brain_clock(hour, close.clock_at)
        self.add(clock)
        self.at("they also time")
        halo = Circle(radius=0.86, color=TEAL, stroke_width=5).move_to(close.clock_at)
        self.play(FadeIn(halo, scale=0.85), run_time=0.6)
        self.play(FadeOut(halo), run_time=0.55)
        self.at("light sensing cells")
        self.play(FadeIn(screen), Create(beam), run_time=0.78)
        self.play(FadeIn(cells, scale=0.65), run_time=0.61)
        self.at("pick up brightness")
        eye_glow = Circle(radius=0.44, stroke_width=0, fill_color=GOLD, fill_opacity=0.40).move_to(close.eye_at)
        self.play(FadeIn(eye_glow, scale=0.35), Indicate(cells, color=GOLD, scale_factor=1.13), run_time=0.85)
        self.at("light can nudge")
        self.play(FadeOut(eye_glow), Create(path), run_time=0.5)

        def clock_lights_up(dial_face, amount):
            resting = ManimColor(INK)
            lit = ManimColor("#32666F")
            dial_face[0].set_fill(interpolate_color(resting, lit, amount))

        response = UpdateFromAlphaFunc(clock, clock_lights_up, rate_func=there_and_back, run_time=0.99)
        self.play(traveling_signal(path, GOLD, radius=0.21, count=3, run_time=1.65),
                  Succession(Wait(0.66), response))
        self.at("the timing of the light")
        self.play(shift.animate.set_value(-2), hour.animate.set_value(BEDTIME - 2),
                  run_time=1.36, rate_func=linear)
        self.at("which way")
        self.play(shift.animate.set_value(2), hour.animate.set_value(BEDTIME + 2),
                  run_time=1.52, rate_func=linear)
        self.finish()


class S05MelatoninAndIdea(SpokenScene):
    def construct(self):
        head = head_world(zoom=1.13, dark=True)
        hour = ValueTracker(BEDTIME + 2)
        clock = brain_clock(hour, head.clock_at)
        screen = tablet(center=(-5.98, -0.50, 0))
        beam = light_rays(point(-5.62, -0.46), head.eye_at)
        cells, nerve = receptor_path(head)
        daily = daily_axes()
        old_plot = VGroup(daily, phase_curve(daily, lambda t: wake_drive(t, 2)), rhythm_label())
        axes = hormone_axes()
        channel = melatonin_channel(head)
        progress, exposure = ValueTracker(10), ValueTracker(0)
        hormone_wave = always_redraw(lambda: phase_curve(
            axes, lambda t: melatonin(t, exposure.get_value()), progress.get_value(), color=PURPLE,
            fill_color=PURPLE_FILL,
        ))
        rises = T("Melatonin rises", 32, PURPLE).move_to(point(2.93, 2.55))
        held = T("Melatonin held back", 30, PURPLE).move_to(rises)
        self.add(head, clock, screen, beam, cells, nerve, old_plot, schematic())
        self.at("evening darkness")
        self.play(FadeOut(screen), FadeOut(beam), FadeOut(cells), FadeOut(nerve),
                  FadeOut(old_plot), run_time=1.25)
        self.at("brain release")
        self.play(Create(channel), FadeIn(axes), run_time=0.68)
        self.add(hormone_wave)
        self.play(FadeIn(rises), progress.animate.set_value(14), run_time=1.40, rate_func=linear)
        self.at("a hormone that carries")
        self.play(progress.animate.set_value(DAY), traveling_signal(channel, PURPLE, radius=0.13, count=6),
                  run_time=4.45, rate_func=linear)
        self.at("bright evening light")
        self.play(FadeOut(rises), FadeIn(screen), FadeIn(beam), FadeIn(cells), Create(nerve), run_time=0.72)
        self.play(exposure.animate.set_value(1), traveling_signal(nerve, GOLD, count=3),
                  run_time=1.90, rate_func=linear)
        self.at("daytime is still")
        self.play(FadeIn(held), Indicate(beam, color=GOLD, scale_factor=1), run_time=1.48)
        self.at("daily light sets")
        self.play(FadeOut(VGroup(axes, hormone_wave, channel, held)), hour.animate.set_value(BEDTIME + 4),
                  run_time=1.35, rate_func=linear)
        self.at("regular sleep")
        level = ValueTracker(build_pressure(BEDTIME))
        self.play(FadeIn(gauge(level)), FadeIn(pressure_label()), FadeOut(screen),
                  FadeOut(beam), FadeOut(cells), FadeOut(nerve), run_time=0.58)
        self.play(level.animate.set_value(drain_pressure(3.5, build_pressure(BEDTIME))),
                  hour.animate.set_value(DAY), run_time=0.95, rate_func=linear)
        self.at("support focus")
        focus = focus_symbol(point(1.78, 0.39))
        memory = memory_symbol(point(3.83, 0.39))
        self.play(FadeIn(focus, scale=0.70), run_time=0.55)
        self.play(FadeIn(T("Focus", 29, GREEN).next_to(focus, DOWN, buff=0.28)),
                  FadeIn(memory, scale=0.70), run_time=0.53)
        self.play(FadeIn(T("Memory", 29, GREEN).next_to(memory, DOWN, buff=0.28)), run_time=0.42)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        level = ValueTracker(PRESSURE_AT_WAKE)
        phase = ValueTracker(8)
        world = predict_picture(level, phase)
        head, screen, beam, clock, column, label, tag = world
        question = predict_card()
        self.add(head, clock, column, tag)
        self.at("staying awake")
        self.play(level.animate.set_value(build_pressure(BEDTIME)),
                  phase.animate.set_value(BEDTIME), run_time=2.78, rate_func=linear)
        self.at("already high")
        self.play(FadeIn(label), run_time=0.64)
        self.at("late at night")
        self.play(FadeIn(screen, shift=UP * 0.48), run_time=1.22)
        self.at("bright tablet screen")
        self.play(Create(beam), phase.animate.set_value(BEDTIME + LATE_SHIFT), run_time=1.8)
        self.at("does bright light")
        self.play(FadeIn(question.question), run_time=0.58)
        self.at("erase sleep pressure")
        self.play(FadeIn(question.chips[0]), run_time=0.68)
        self.at("building", lead=0.02)
        self.play(FadeIn(question.chips[1], shift=UP * 0.10), run_time=1.38,
                  rate_func=rate_functions.ease_in_cubic)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(predict_picture(ValueTracker(build_pressure(BEDTIME)), ValueTracker(BEDTIME + LATE_SHIFT)),
                 predict_card())
        checker = Checker(self)
        checker.sample()
        self.wait(4.5)
        checker.sample()
        checker.flush()


class S08Reveal(SpokenScene):
    def construct(self):
        level, phase = ValueTracker(build_pressure(BEDTIME)), ValueTracker(BEDTIME + LATE_SHIFT)
        world = predict_picture(level, phase)
        head, screen, beam, clock, column, label, tag = world
        prompt = predict_card()
        self.add(world, prompt)
        self.at("sleep pressure keeps building")
        self.play(FadeOut(prompt.question), FadeOut(prompt.chips[0]), run_time=0.23, rate_func=linear)
        self.at("keeps building")
        answer = chip("✓  keeps building", ORANGE, 29).move_to(prompt.chips[1])
        self.play(swap(prompt.chips[1], answer), level.animate.set_value(0.82), run_time=1.35)
        self.at("bright light in")
        self.play(FadeOut(answer), run_time=0.43)
        axes = hormone_axes()
        exposure = ValueTracker(0)
        wave = always_redraw(lambda: phase_curve(axes, lambda t: melatonin(t, exposure.get_value()),
                                                  color=PURPLE, fill_color=PURPLE_FILL))
        self.play(FadeIn(axes), FadeIn(wave), run_time=0.63)
        self.at("holds back melatonin")
        self.play(exposure.animate.set_value(1), Indicate(beam, color=GOLD, scale_factor=1),
                  run_time=1.42, rate_func=linear)
        self.at("push your clock later")
        self.play(FadeOut(axes), FadeOut(wave), phase.animate.set_value(BEDTIME + 2 * LATE_SHIFT),
                  run_time=1.58, rate_func=linear)
        bedtime = ValueTracker(BEDTIME)
        night = sleep_window(bedtime)
        self.at("if you fall asleep later")
        self.play(FadeIn(night), run_time=0.68)
        self.play(bedtime.animate.set_value(SHORT_NIGHT_START),
                  level.animate.set_value(LATE_SLEEP_PRESSURE_LEVEL), run_time=1.26, rate_func=linear)
        self.at("the usual time")
        self.play(Indicate(night[2], color=TEXT, scale_factor=1.15), run_time=0.84)
        self.at("your night gets shorter")
        self.play(level.animate.set_value(drain_pressure(DAY - SHORT_NIGHT_START, LATE_SLEEP_PRESSURE_LEVEL)),
                  phase.animate.set_value(DAY), FadeOut(screen), FadeOut(beam), run_time=1.52, rate_func=linear)
        self.finish()


def sleeping_head(zoom=1.21):
    return head_world(zoom=zoom, asleep=True, dark=True)


def power_symbol(center):
    arc = Arc(radius=0.62, start_angle=0.69 * PI, angle=1.62 * PI, arc_center=center,
              stroke_color=SLATE_LIGHT, stroke_width=10)
    stem = Line(center + UP * 0.08, center + UP * 0.75, color=SLATE_LIGHT, stroke_width=10)
    return VGroup(arc, stem)


def brain_network(head, linked=True):
    c = head.brain.get_center()
    points = [c + point(x, y) for x, y in ((-1.36, 0.08), (-0.83, 0.62), (-0.46, 0.28),
              (-0.60, -0.52), (0.03, -0.27), (0.33, 0.66), (0.77, 0.20), (1.21, 0.56), (1.10, -0.27))]
    edges = [(0, 1), (1, 2), (0, 3), (2, 3), (2, 4), (2, 5), (3, 4), (4, 6), (5, 6), (6, 7), (6, 8)]
    veins = VGroup(*[Line(points[a], points[b], color=GREEN, stroke_width=5,
                         stroke_opacity=0.87 if linked else 0.18) for a, b in edges])
    nodes = VGroup(*[Dot(p, radius=0.12, color=GREEN, fill_opacity=1 if linked else 0.40) for p in points])
    return VGroup(veins, nodes)


def focus_track(position, slipped=False):
    left, right, y = 1.05, 6.12, -0.39
    h = 0.72
    box = RoundedRectangle(width=right - left, height=h, corner_radius=0.16,
                           color=SLATE_LIGHT, stroke_width=3,
                           fill_color=SLATE_DARK, fill_opacity=1).move_to(point((left + right) / 2, y))

    def progress():
        start = left + 0.12
        end = start + (right - start - 0.12) * position.get_value()
        segments = [(start, end, GREEN)]
        if slipped:
            mid = start + (end - start) * 0.58
            segments = [(start, mid - 0.34, GREEN), (mid - 0.25, mid + 0.25, CORAL), (mid + 0.34, end, GREEN)]
        return VGroup(*[
            RoundedRectangle(height=h - 0.24, width=max(0.015, b - a), corner_radius=0.06,
                             stroke_width=0, fill_color=color, fill_opacity=1).move_to(point((a + b) / 2, y))
            for a, b, color in segments
        ])

    return VGroup(box, always_redraw(progress))


def lab_steps(cursor):
    x_values = (1.81, 3.55, 5.30)

    def steps():
        return VGroup(*[
            boxed_label(str(index), GREEN if cursor.get_value() >= index else TEXT,
                        size=30, box=(0.80, 0.72), fill_opacity=0.18).move_to(point(x, -1.57))
            for index, x in enumerate(x_values, 1)
        ])

    return always_redraw(steps)


class S09ActiveAttention(SpokenScene):
    def construct(self):
        level = ValueTracker(drain_pressure(DAY - SHORT_NIGHT_START, LATE_SLEEP_PRESSURE_LEVEL))
        phase = ValueTracker(DAY)
        head, close = sleeping_head(1), sleeping_head()
        clock = brain_clock(phase, head.clock_at)
        column = gauge(level)
        gauge_label = pressure_label()
        self.add(head, clock, column, gauge_label, schematic())
        off = power_symbol(close.brain.get_center())
        self.at("lying still")
        self.play(Transform(head, close), FadeOut(clock), run_time=1.75)
        small_clock = brain_clock(phase, point(4.32, 1.06), radius=0.53)
        self.at("powering off")
        self.play(FadeIn(off), FadeIn(small_clock), run_time=0.88)
        self.at("your brain stays active")
        self.play(FadeOut(off), run_time=0.36)
        network = brain_network(close)
        self.play(LaggedStart(*[Create(line) for line in network[0]], lag_ratio=0.16),
                  FadeIn(network[1]), run_time=2.32)
        active = T("Active brain", 31, GREEN).move_to(point(-2.04, -1.78))
        self.play(FadeIn(active), run_time=0.6)
        self.at("sleep protects sustained attention")
        self.play(FadeOut(small_clock), FadeOut(column), FadeOut(gauge_label), run_time=0.53)
        progress = ValueTracker(0.01)
        track = focus_track(progress)
        name = T("Sustained attention", 33, GREEN).move_to(point(3.55, 0.92))
        self.play(FadeIn(track), run_time=0.55)
        self.play(FadeIn(name), run_time=0.61)
        self.at("keeping steady focus")
        self.play(progress.animate.set_value(1), run_time=3.35, rate_func=linear)
        self.at("in a lab")
        step = ValueTracker(0)
        steps = lab_steps(step)
        self.play(FadeIn(steps), progress.animate.set_value(0.03), run_time=0.69)
        self.at("track one step")
        self.play(step.animate.set_value(3.1), progress.animate.set_value(1), run_time=2.78, rate_func=linear)
        self.at("after short sleep")
        broken = focus_track(progress, slipped=True)
        self.play(FadeOut(steps), ReplacementTransform(track[1], broken[1]), run_time=1.17)
        slip = T("Focus slip", 30, CORAL).move_to(point(3.89, -1.53))
        self.at("keeping that focus steady")
        self.play(FadeIn(slip), Indicate(broken[1][1], color=CORAL, scale_factor=1), run_time=1.42)
        self.finish()


def recall_bars(sleep, awake, x=(2.33, 4.86)):
    floor, height = -1.73, 3.32
    labels = VGroup(*[
        T(text, 29, TEXT).move_to(point(center, -2.31))
        for center, text in zip(x, ("After sleep", "Time awake"))
    ])

    def bar(center, tracker, color):
        h = max(0.025, height * tracker.get_value())
        return RoundedRectangle(width=1.43, height=h, corner_radius=min(0.13, h / 2),
                                stroke_width=0, fill_color=color, fill_opacity=0.92).move_to(point(center, floor + h / 2))

    return VGroup(always_redraw(lambda: bar(x[0], sleep, GREEN)),
                  always_redraw(lambda: bar(x[1], awake, GREY)), labels)


class S10MemoryConsolidation(SpokenScene):
    def construct(self):
        head = sleeping_head()
        loose = brain_network(head, linked=False)
        linked = brain_network(head)
        self.add(head, loose, schematic())
        self.at("sleep supports memory consolidation")
        self.play(Transform(loose[1], linked[1]), head.brain.animate.set_fill("#4C6E58"), run_time=1.4)
        label = T("Memory consolidation", 30, GREEN).move_to(point(-2.27, -1.77))
        self.play(FadeIn(label), run_time=0.55)
        self.at("helps stabilize")
        self.play(Transform(loose[0], linked[0]), head.brain.animate.set_fill("#4E795C"), run_time=2.85)
        self.at("177 articles")
        heading = T("177 articles", 35, TEXT).move_to(point(3.55, 2.39))
        comparison = RoundedRectangle(width=5.22, height=5.52, corner_radius=0.22,
                                      stroke_color=SLATE, stroke_width=3,
                                      fill_color=SLATE_DARK, fill_opacity=1).move_to(point(3.74, 0.09))
        comparison.set_z_index(-2)
        sleep, awake = ValueTracker(0.02), ValueTracker(0.02)
        bars = recall_bars(sleep, awake)
        self.play(FadeIn(comparison), FadeIn(heading), FadeIn(bars[2]), run_time=1.1)
        self.at("remembered more after sleep")
        self.add(bars[0], bars[1])
        self.play(sleep.animate.set_value(0.83), awake.animate.set_value(0.50),
                  run_time=3.16, rate_func=linear)
        self.at("leaving some results unreported")
        # Mark just the apparent gap. This comparison has no numbered axis.
        top_awake, top_sleep = -1.73 + 3.32 * 0.50, -1.73 + 3.32 * 0.83
        gap = Line(point(4.02, top_awake), point(4.02, top_sleep), color=GREEN, stroke_width=5)
        area = Rectangle(width=4.43, height=top_sleep - top_awake, stroke_width=0,
                         fill_color=GREEN, fill_opacity=0.30).move_to(point(3.60, (top_awake + top_sleep) / 2))
        area.set_z_index(-1)
        self.play(Create(gap), FadeIn(area), run_time=2.18)
        self.at("look bigger")
        self.play(Indicate(gap, color=GREEN, scale_factor=1.13), run_time=0.85)
        self.at("accounting")
        self.play(FadeOut(area), FadeOut(gap), sleep.animate.set_value(0.64), run_time=2.13, rate_func=linear)
        self.at("benefit smaller")
        note = T("Smaller adjusted gap", 30, GREEN).move_to(point(3.54, 1.46))
        self.play(FadeIn(note), run_time=0.66)
        self.finish()


def paper_book(center):
    pages = Polygon(point(-0.57, 0.67), point(0.52, 0.74), point(0.57, -0.65), point(-0.52, -0.73),
                    stroke_color=SLATE_LIGHT, stroke_width=3, fill_color=TEXT, fill_opacity=0.91)
    spine = Line(point(-0.46, 0.57), point(-0.42, -0.60), stroke_width=4, color=SLATE_LIGHT)
    lines = VGroup(*[
        Line(point(-0.29, y), point(0.37, y + 0.035), color=SLATE_LIGHT, stroke_width=2)
        for y in (0.39, 0.17, -0.05, -0.27)
    ])
    return VGroup(pages, spine, lines).move_to(center)


def outcome_track(level, symbol, name, y):
    shape = symbol(point(1.62, y))
    base = RoundedRectangle(width=3.10, height=0.48, corner_radius=0.13, color=GREEN,
                            stroke_width=2.5, fill_color=INK, fill_opacity=1).move_to(point(4.27, y))

    def fill():
        w = 2.86 * level.get_value()
        return RoundedRectangle(width=w, height=0.27, corner_radius=0.08, stroke_width=0,
                                fill_color=GREEN, fill_opacity=0.93).move_to(point(2.84 + w / 2, y))

    label = T(name, 28, GREEN).move_to(point(4.26, y + 0.53))
    return VGroup(shape, base, always_redraw(fill), label)


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        head, close = head_world(dark=True), sleeping_head()
        network = brain_network(close)
        self.add(close, network)
        self.at("groggy morning")
        self.play(Transform(close, head), FadeOut(network), run_time=1.63)
        phase, level = ValueTracker(BEDTIME), ValueTracker(build_pressure(BEDTIME))
        clock, column = brain_clock(phase, head.clock_at), gauge(level)
        screen = tablet()
        beam = light_rays(screen.get_right() + LEFT * 0.16, head.eye_at)
        self.at("a bright late screen")
        tag = schematic()
        self.play(FadeIn(screen), FadeIn(clock), FadeIn(column), FadeIn(tag), run_time=0.62)
        self.play(Create(beam), run_time=0.29)
        self.at("can shift your clock")
        self.play(phase.animate.set_value(BEDTIME + LATE_SHIFT), run_time=0.96, rate_func=linear)
        self.at("without draining")
        label = pressure_label()
        self.play(FadeIn(label), Circumscribe(column, color=ORANGE, stroke_width=6, buff=0.09), run_time=1.37)
        self.at("a shorter night")
        start = ValueTracker(BEDTIME)
        night = sleep_window(start)
        self.play(FadeIn(night), FadeOut(column), FadeOut(label), run_time=0.52)
        self.play(start.animate.set_value(SHORT_NIGHT_START), run_time=1.37, rate_func=linear)
        focus, memory = ValueTracker(1), ValueTracker(1)
        f = outcome_track(focus, focus_symbol, "Focus", 1.48)
        m = outcome_track(memory, memory_symbol, "Memory", -0.05)
        self.at("the brain work")
        self.play(FadeIn(f), run_time=0.50)
        self.play(FadeIn(m), run_time=0.51)
        self.at("supports focus")
        self.play(focus.animate.set_value(0.57), memory.animate.set_value(0.61), run_time=1.70, rate_func=linear)
        self.at("next how can")
        self.play(FadeOut(beam), FadeOut(clock), FadeOut(night), FadeOut(f), FadeOut(m), FadeOut(tag), run_time=0.65)
        dim = tablet(center=(-5.98, 0.12, 0), lit=False)
        self.play(Transform(screen, dim), run_time=0.62)
        self.at("evening screens fairly")
        book = paper_book(point(-5.91, -1.81))
        self.play(FadeIn(book, shift=UP * 0.16), run_time=0.70)
        self.play(FadeIn(T("?", 79, GOLD, weight=BOLD).move_to(point(3.52, 0.50)), scale=0.85), run_time=0.76)
        self.finish()


class S12End(EndCard):
    LINE = "Daily light sets your clock; regular sleep supports focus and memory."
