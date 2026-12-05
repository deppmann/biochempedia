"""Teaching animation for Everyday Stressors and Evidence-Based Coping."""
from bp_parts import *

# Orange: stressors and body alarm. Teal: rest, reserves, and calming habits.
# Blue: practical action. Purple: daily buffers. Red: rev-up venting.
ORANGE = "#F5A256"
PURPLE = "#A888E0"
PANEL = "#252F40"
SILHOUETTE = "#344357"
ALARM_BODY = "#76513E"
OUTLINE = "#637994"
BODY_X = -4.22
ALARM_BODY_SHIFT = RIGHT * 0.55
ALARM_PANEL_LEFT = -1.32

# Qualitative profiles from the lesson's quiz and overlapping-deadline examples.
# The parameter is diagram position, not elapsed minutes or a measured alarm level.
REST = 0.20
QUIZ = [(0, REST), (0.08, REST), (0.43, 0.91), (0.50, 0.91), (1, REST)]
DEADLINES = [
    (0, REST), (0.15, 0.84), (0.31, 0.47), (0.46, 0.92),
    (0.62, 0.55), (0.76, 0.96), (0.91, 0.65), (1, 0.65),
]
QUESTION = "Where can you make progress?"
CHOICES = ("update", "worksheet")


def point(x, y):
    return np.array([x, y, 0.0])


def label(words, x, y, color=TEXT, size=30):
    return T(words, size, color).move_to(point(x, y))


def frame(w=8.08, h=6.03, x=2.39, y=-0.12, fill=PANEL, stroke=OUTLINE):
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.28, stroke_color=stroke,
        stroke_width=2, fill_color=fill, fill_opacity=1,
    ).move_to(point(x, y)).set_z_index(-2)


def contour(coords, color, width=3, fill=None, opacity=1):
    shape = VMobject(stroke_color=color, stroke_width=width)
    shape.set_points_smoothly([point(x, y) for x, y in coords])
    if fill:
        shape.set_fill(fill, opacity=opacity)
    return shape


def body(alarm=TEAL):
    """The carried head and chest, with independently animated organ silhouettes."""
    outline = contour([
        (0, 2.94), (-0.77, 2.47), (-0.88, 1.72), (-0.57, 1.06),
        (-0.79, 0.74), (-1.56, 0.46), (-1.91, -0.39), (-1.83, -1.95),
        (-1.51, -2.73), (0, -2.89), (1.51, -2.73), (1.83, -1.95),
        (1.91, -0.39), (1.56, 0.46), (0.79, 0.74), (0.57, 1.06),
        (0.88, 1.72), (0.77, 2.47), (0, 2.94),
    ], OUTLINE, 3.6, ALARM_BODY if alarm == ORANGE else SILHOUETTE).set_z_index(1)
    left_shoulder = contour([(-1.61, -0.31), (-1.39, 0.25), (-0.84, 0.48)], alarm, 4)
    right_shoulder = left_shoulder.copy().flip(UP, about_point=ORIGIN)
    brain = contour([
        (-0.48, 1.99), (-0.45, 2.24), (-0.25, 2.33), (-0.08, 2.51),
        (0.13, 2.42), (0.35, 2.42), (0.51, 2.18), (0.42, 1.96),
        (0.17, 1.88), (-0.16, 1.88), (-0.48, 1.99),
    ], alarm, 3, alarm, 0.25)
    folds = VGroup(
        contour([(-0.27, 2.19), (-0.10, 2.22), (0.01, 2.10)], alarm, 2),
        contour([(0.10, 2.30), (0.23, 2.23), (0.29, 2.12)], alarm, 2),
    )
    brain = VGroup(brain, folds)
    ear = Arc(radius=0.12, start_angle=PI / 2, angle=PI, color=OUTLINE, stroke_width=3).move_to(point(-0.72, 1.68))
    lobe = contour([
        (-0.17, -0.25), (-0.49, -0.18), (-0.84, -0.55), (-1.15, -1.34),
        (-1.09, -1.73), (-0.74, -1.78), (-0.22, -1.45), (-0.17, -0.25),
    ], alarm, 3, alarm, 0.27)
    lungs = VGroup(lobe, lobe.copy().flip(UP, about_point=ORIGIN))
    airway = VGroup(
        Line(point(0, 0.35), point(0, -0.30)),
        Line(point(0, -0.22), point(-0.41, -0.66)),
        Line(point(0, -0.22), point(0.41, -0.66)),
    ).set_stroke(alarm, 3, opacity=0.65)
    heart = contour([
        (0.07, -0.77), (-0.14, -0.65), (-0.27, -0.87), (-0.03, -1.22),
        (0.17, -1.39), (0.44, -1.04), (0.43, -0.80), (0.23, -0.69), (0.07, -0.77),
    ], alarm, 3, alarm, 0.90).set_z_index(3)
    for part in (left_shoulder, right_shoulder, ear, airway, lungs, brain):
        part.set_z_index(2)
    torso = VGroup(outline, left_shoulder, right_shoulder, ear, airway, lungs, brain, heart)
    torso.shift(point(BODY_X, 0))
    torso.brain, torso.ear, torso.lungs, torso.heart = brain, ear, lungs, heart
    torso.outline = outline
    torso.shoulders = VGroup(left_shoulder, right_shoulder)
    torso.organs = VGroup(airway, lungs, brain, heart, left_shoulder, right_shoulder)
    return torso


def cycle(part, beats, amplitude, time, slowing=False):
    """A finite heartbeat or inhalation cycle during a narrated response."""
    resting = part.copy()

    def change(mob, alpha):
        phase = (1.5 * alpha - 0.5 * alpha ** 2) if slowing else alpha
        envelope = (1 - 0.65 * alpha) if slowing else 1
        expansion = amplitude * envelope * np.sin(PI * beats * phase) ** 2
        mob.become(resting.copy().scale(1 + expansion))

    return UpdateFromAlphaFunc(part, change, run_time=time, rate_func=linear)


def activity(torso, seconds, quick=True):
    return AnimationGroup(
        cycle(torso.heart, 4 if quick else 2, 0.19, seconds, slowing=not quick),
        cycle(torso.lungs, 2 if quick else 1, 0.10, seconds, slowing=not quick),
    )


def alarm_state(torso, color):
    return AnimationGroup(
        torso.organs.animate.set_color(color),
        torso.outline.animate.set_fill(ALARM_BODY if color == ORANGE else SILHOUETTE),
    )


def schematic():
    return scope_tag(size=28, color=TEXT).set_y(-3.52)


def alarm_plot(left):
    plot = Plot(box=(left, 5.83, -1.06, 1.90), xr=(0, 1), yr=(0, 1))
    plot.axes.set_stroke(OUTLINE, 2.2)
    baseline = DashedLine(plot.pt(0, REST), plot.pt(1, REST), color=TEAL,
                          stroke_width=3, dash_length=0.16, dashed_ratio=0.55)
    resting = label("resting baseline", left + 1.98, -0.76, TEAL, 28)
    axis = label("body alarm", left + 1.30, 2.15, TEXT, 30)
    return plot, VGroup(plot, baseline, resting, axis)


def trace(plot, knots, left, right, start=0, end=1, width=8, color=ORANGE):
    """Smoothly interpolate the lesson's qualitative milestones for a schematic trace."""
    xs, ys = np.array(knots).T

    def level(x):
        fraction = (x - left) / (right - left)
        i = np.clip(np.searchsorted(xs, fraction, side="right") - 1, 0, len(xs) - 2)
        u = np.clip((fraction - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
        return ys[i] + (ys[i + 1] - ys[i]) * (u * u * (3 - 2 * u))

    x0, x1 = (left + t * (right - left) for t in (start, end))
    stroke = plot.curve(level, x0=x0, x1=x1, color=color, width=width)
    floor = plot.pt(0, REST)[1]
    outline = [plot.pt(x, level(x)) for x in np.linspace(x0, x1, 101)]
    fill = VMobject(fill_color=color, fill_opacity=0.45, stroke_width=0)
    fill.set_points_as_corners(area_points(outline, floor))
    profile = VGroup(fill, stroke)
    profile.floor, profile.outline = floor, outline
    return profile


def area_points(outline, floor):
    first, last = outline[0], outline[-1]
    return [point(first[0], floor), *outline, point(last[0], floor), point(first[0], floor)]


def draw_profile(profile):
    _, stroke = profile
    full_stroke = stroke.copy()
    outline = profile.outline

    def reveal(group, alpha):
        fill, path = group
        path.pointwise_become_partial(full_stroke, 0, alpha)
        position = alpha * (len(outline) - 1)
        cursor = min(int(position), len(outline) - 2)
        tip = interpolate(outline[cursor], outline[cursor + 1], position - cursor)
        fill.set_points_as_corners(area_points([*outline[:cursor + 1], tip], profile.floor))

    return UpdateFromAlphaFunc(profile, reveal, rate_func=linear)


def alarm_panel(left=-1.65):
    right = 6.43
    plot, axes = alarm_plot(left + 0.85)
    panel = frame(w=right - left, x=(left + right) / 2)
    return plot, panel, axes


def hook_world(alarm=TEAL, *, panel_left=-1.65):
    plot, panel, axes = alarm_panel(panel_left)
    return body(alarm), plot, VGroup(panel, axes, schematic())


def opening_traces(plot):
    return trace(plot, QUIZ, 0.04, 0.44), trace(plot, DEADLINES, 0.51, 0.99)


def opening_labels():
    return VGroup(label("5-min quiz", 0.95, -1.44, ORANGE),
                  label("weeks of deadlines", 3.91, 2.15, ORANGE),
                  label("Saturday", 5.10, -1.44, ORANGE))


def timer(x, y, text, color=ORANGE, radius=0.60, *, sweep=0.55 * PI, sweep_opacity=0.55):
    center = point(x, y)
    rim = Circle(radius=radius, color=color, stroke_width=4, fill_color=BG, fill_opacity=1).move_to(center)
    hand = VGroup(
        AnnularSector(inner_radius=0.025, outer_radius=radius * 0.85, angle=sweep,
                      start_angle=0.15 * PI, color=color, stroke_width=0, fill_opacity=sweep_opacity).shift(center),
        Line(center, center + UP * radius * 0.82, color=color, stroke_width=5),
    )
    lab = label(text, x, y - radius - 0.29, color, 28)
    return VGroup(rim, hand, lab), hand


def signal(path, seconds=0.85, count=3, radius=0.072):
    """Send the sensory or alarm signal in one direction along its path."""
    packets = VGroup(*[
        Dot(path.get_start(), radius=radius, color=ORANGE).set_z_index(4) for _ in range(count)
    ])

    def move(group, alpha):
        for i, packet in enumerate(group):
            position = np.clip(alpha * 1.48 - i * 0.22, 0, 1)
            packet.move_to(path.point_from_proportion(position))
            packet.set_opacity(np.sin(PI * position) ** 0.35)

    return UpdateFromAlphaFunc(packets, move, run_time=seconds, rate_func=linear, remover=True)


def hallway():
    doorway = Polygon(point(-1.20, -0.47), point(-1.20, 0.58), point(-0.20, 0.58),
                      point(-0.20, -0.47), stroke_color=ORANGE, stroke_width=4,
                      fill_color=ORANGE, fill_opacity=0.64)
    perspective = VGroup(
        Line(point(-1.20, -0.47), point(-1.64, -0.82)),
        Line(point(-0.20, -0.47), point(0.19, -0.82)),
        Line(point(-1.20, 0.58), point(-1.58, 0.91)),
        Line(point(-0.20, 0.58), point(0.17, 0.91)),
    ).set_stroke(ORANGE, 3)
    noise = VGroup(*[
        Arc(radius=r, angle=PI * 0.56, start_angle=-PI * 0.28,
            arc_center=point(-0.73, 0.06), color=TEXT, stroke_width=5)
        for r in (0.19, 0.32, 0.45)
    ])
    scale = 0.59
    g = VGroup(doorway, perspective).scale(scale, about_point=ORIGIN)
    offset = point(-6.10, 0.84) - g.get_center()
    g.shift(offset)
    noise.scale(scale, about_point=ORIGIN).shift(offset)
    return g, noise


class S00Hook(SpokenScene):
    def construct(self):
        torso, plot, backdrop = hook_world()
        q = label("Why does some stress linger?", -0.44, 3.38, TEXT, 42)
        quiz_label, deadline_label, saturday = opening_labels()
        self.add(backdrop, torso, q)
        self.at("why does some", lead=0)
        self.play(cycle(torso.lungs, 1, 0.07, 2.55))
        self.at("five minute pop")
        self.play(draw_profile(trace(plot, QUIZ, 0.04, 0.44, end=0.5)),
                  torso.heart.animate.set_color(ORANGE), run_time=1.25)
        self.play(FadeIn(quiz_label), cycle(torso.heart, 3, 0.19, 1.25))
        self.at("then your pulse", lead=-0.10)
        self.play(draw_profile(trace(plot, QUIZ, 0.04, 0.44, start=0.5)),
                  cycle(torso.heart, 2, 0.14, 1.50, slowing=True))
        self.play(torso.heart.animate.set_color(TEAL), run_time=0.48)
        self.at("yet weeks of")
        self.play(draw_profile(trace(plot, DEADLINES, 0.51, 0.99, end=0.46)),
                  alarm_state(torso, ORANGE), run_time=1.12)
        self.play(FadeIn(deadline_label), run_time=0.35)
        self.play(draw_profile(trace(plot, DEADLINES, 0.51, 0.99, start=0.46)),
                  activity(torso, 2.65), run_time=1.37)
        self.at("into saturday", lead=0.05)
        self.play(FadeIn(saturday), cycle(torso.heart, 3, 0.17, 1.62))
        self.finish()


class S01Title(TitleCard):
    LESSON = "Everyday Stressors and Evidence-Based Coping"
    TITLE = "Stress Alarms: Match Coping to the Demand"

    def construct(self):
        torso, plot, backdrop = hook_world(ORANGE)
        quiz, deadlines = opening_traces(plot)
        self.add(backdrop, torso, quiz, deadlines, opening_labels())
        title = fit_text(self.TITLE, max_w=11.6, size=44, min_size=32, font=TITLE_FONT).move_to(point(-0.35, 3.38))
        self.play(FadeIn(title), cycle(torso.heart, 2, 0.13, 0.48), run_time=0.48)
        self.play(cycle(torso.heart, 3, 0.15, 1.10))
        self.play(FadeOut(title), run_time=0.42)


class S02BodyAlarm(SpokenScene):
    def construct(self):
        torso, plot, backdrop = hook_world(ORANGE)
        quiz, deadlines = opening_traces(plot)
        old = VGroup(quiz, deadlines, opening_labels())
        self.add(backdrop, old, torso)
        plot, panel, axes = alarm_panel(ALARM_PANEL_LEFT)
        self.at("any event that", lead=0)
        self.play(FadeOut(old), torso.animate.shift(ALARM_BODY_SHIFT),
                  Transform(backdrop[0], panel), Transform(backdrop[1], axes),
                  run_time=1.10)
        self.play(alarm_state(torso, TEAL), run_time=0.55)
        hall, noise = hallway()
        clock, hand = timer(-5.91, 0.99, "timed test", radius=0.76, sweep=PI, sweep_opacity=1.0)
        clock.remove(clock[2])
        self.play(FadeIn(clock), run_time=0.78)
        self.at("called a stressor", lead=0.1)
        stressor = label("stressor", -5.91, 1.98, ORANGE)
        self.play(FadeIn(stressor), run_time=0.42)
        self.at("like a timed", lead=0.20)
        self.play(Rotate(hand, -1.6 * PI, about_point=clock[0].get_center()), run_time=1.03)
        self.at("or noisy hallway", lead=0.20)
        self.play(FadeOut(clock), FadeIn(hall), run_time=0.72)
        self.play(LaggedStart(*[Create(arc) for arc in noise], lag_ratio=0.52),
                  hall[0].animate.set_fill("#FFBF81"), run_time=1.55)
        senses = label("signals from\nyour senses", -5.65, 2.77, ORANGE)
        path = VMobject(stroke_color=ORANGE, stroke_width=5).set_points_smoothly([
            noise.get_right(), torso.ear.get_center(), torso.brain.get_center(),
        ]).set_z_index(3)
        self.at("first signals from")
        self.play(Create(path), FadeIn(senses), signal(path, 2.29, radius=0.115),
                  hall[0].animate.set_fill(ORANGE, 0.19), run_time=2.29)
        self.play(torso.brain[0].animate.set_color(ORANGE).set_fill(ORANGE, 0.72),
                  torso.brain[1].animate.set_color(ORANGE), run_time=0.49)
        self.at("brain then tells")
        self.play(FadeOut(VGroup(hall, noise, stressor, senses, path)),
                  signal(Line(torso.brain.get_center(), torso.heart.get_center()), 1.0), run_time=1.0)
        self.at("heart to beat")
        self.play(torso.heart.animate.set_color(ORANGE),
                  draw_profile(trace(plot, QUIZ[:4], 0.32, 0.78, end=0.55)), run_time=0.42)
        self.play(cycle(torso.heart, 3, 0.23, 0.85))
        self.at("breathing to quicken")
        self.play(signal(Line(torso.brain.get_center(), torso.lungs.get_center()), 0.48),
                  torso.lungs.animate.set_color(ORANGE), run_time=0.48)
        self.play(cycle(torso.lungs, 2, 0.14, 0.78),
                  draw_profile(trace(plot, QUIZ[:4], 0.32, 0.78, start=0.55)), run_time=0.78)
        self.at("your muscles to")
        self.play(signal(Line(torso.brain.get_center(), torso.shoulders.get_right()), 0.50),
                  torso.shoulders.animate.set_color(ORANGE).stretch(0.88, 0), run_time=0.65)
        self.play(cycle(torso.heart, 3, 0.17, 0.75), run_time=0.75)
        self.finish()


class S03AcuteStressor(SpokenScene):
    def construct(self):
        torso, plot, backdrop = hook_world(panel_left=ALARM_PANEL_LEFT)
        torso.shift(ALARM_BODY_SHIFT)
        torso.organs.set_color(ORANGE)
        rise = trace(plot, QUIZ[:4], 0.32, 0.78)
        self.add(backdrop, torso, rise)
        plot, panel, axes = alarm_panel()
        self.at("an acute stressor", lead=0)
        self.play(torso.animate.shift(-ALARM_BODY_SHIFT),
                  Transform(backdrop[0], panel), Transform(backdrop[1], axes),
                  FadeOut(rise), run_time=0.90)
        self.play(alarm_state(torso, TEAL), run_time=0.45)
        acute = label("acute stressor", 3.65, 2.15, ORANGE, 33)
        clock, hand = timer(4.81, -1.80, "10-min quiz", radius=0.59)
        self.play(FadeIn(acute), run_time=0.50)
        self.at("like a 10")
        self.play(FadeIn(clock), run_time=0.57)
        start = trace(plot, QUIZ, 0.04, 0.66, end=0.43)
        pivot = clock[0].get_center()
        self.play(draw_profile(start), Rotate(hand, -PI * 0.55, about_point=pivot),
                  run_time=1.80)
        self.at("short stress bursts")
        self.play(alarm_state(torso, ORANGE), run_time=0.55)
        self.play(Rotate(hand, -PI * 0.45, about_point=pivot, rate_func=linear),
                  activity(torso, 1.55), run_time=1.55)
        self.at("stay alert", lead=0.28)
        peak = trace(plot, QUIZ, 0.04, 0.66, start=0.43, end=0.50)
        self.play(Rotate(hand, -PI * 0.50, about_point=pivot, rate_func=linear),
                  draw_profile(peak), torso.brain[0].animate.set_fill(ORANGE, 0.92), run_time=1.65)
        self.at("once the quiz")
        self.play(Rotate(hand, -PI * 0.5, about_point=pivot, rate_func=linear), run_time=0.95)
        self.at("alarm signals usually")
        self.play(draw_profile(trace(plot, QUIZ, 0.04, 0.66, start=0.50)), run_time=2.02)
        self.at("heart rate and")
        self.play(activity(torso, 1.6, quick=False), FadeOut(clock), run_time=1.6)
        self.play(alarm_state(torso, TEAL), run_time=0.55)
        self.play(torso.brain[0].animate.set_fill(TEAL, 0.25), run_time=0.35)
        self.finish()


def resource_bar(x, words, remaining=1.0):
    center = point(x, -1.76)
    box = RoundedRectangle(width=0.94, height=1.04, corner_radius=0.12,
                           color=OUTLINE, stroke_width=2).move_to(center)
    full = RoundedRectangle(width=0.68, height=0.78, corner_radius=0.07,
                            stroke_width=0, fill_color=TEAL, fill_opacity=0.9).move_to(center)
    full.stretch(remaining, 1, about_point=full.get_bottom())
    caption = label(words, x, -2.58, TEXT, 28)
    return VGroup(box, full, caption), full


class S04ChronicStressor(SpokenScene):
    def construct(self):
        torso, plot, backdrop = hook_world()
        acute = label("acute stressor", 3.65, 2.15, ORANGE, 33)
        chronic = label("chronic stressor", 3.65, 2.15, ORANGE, 33)
        single = trace(plot, QUIZ, 0.04, 0.66)
        first = trace(plot, DEADLINES, 0.04, 0.98, end=0.31)
        self.add(torso, backdrop, single, acute)
        self.at("a chronic stressor", lead=0)
        self.play(ReplacementTransform(single, first), swap(acute, chronic, run_time=1.0), run_time=1.15)
        self.at("lasts or repeats")
        weeks = label("3 weeks", 4.99, -0.76, TEXT, 28)
        self.play(FadeIn(weeks), alarm_state(torso, ORANGE), run_time=1.3)
        self.at("like overlapping projects")
        second = trace(plot, DEADLINES, 0.04, 0.98, start=0.31, end=0.62)
        self.play(draw_profile(second), activity(torso, 3.1), run_time=3.1)
        self.at("the alarm fires", lead=0.65)
        third = trace(plot, DEADLINES, 0.04, 0.98, start=0.62)
        self.play(draw_profile(third), activity(torso, 2.75), run_time=2.75)
        self.at("missing recovery time")
        gap_x = 0.04 + 0.94 * 0.62
        gap = DoubleArrow(plot.pt(gap_x, REST) + UP * 0.025, plot.pt(gap_x, 0.55) + DOWN * 0.04,
                          buff=0, color=TEAL, stroke_width=3.5, tip_length=0.13)
        missed = label("too little recovery time", 2.57, -1.41, TEAL, 31)
        self.play(GrowFromCenter(gap), run_time=0.71)
        self.play(FadeIn(missed), run_time=0.57)
        self.at("over time that")
        specs = recovery_bars()
        self.play(FadeOut(missed), run_time=0.40)
        self.play(*[FadeIn(g) for g, _ in specs], run_time=0.52)
        self.at("wears down energy", lead=0.20)
        for (_, fill), duration in zip(specs, (0.95, 0.85, 0.92)):
            self.play(fill.animate.stretch(0.29, 1, about_point=fill.get_bottom()), run_time=duration)
        self.play(cycle(torso.heart, 3, 0.16, 0.82))
        self.finish()


def recovery_bars(remaining=1.0):
    return [resource_bar(x, words, remaining) for x, words in ((0.51, "energy"), (2.58, "focus"), (4.65, "sleep"))]


def check_at(location, color=BLUE, scale=1.0):
    return contour([(-0.13, 0), (-0.025, -0.10), (0.18, 0.15)], color, 4.5).scale(scale).move_to(location)


def paper(x, y, width=1.47, height=1.74, color=TEXT):
    sheet = RoundedRectangle(width=width, height=height, corner_radius=0.12,
                             color=color, stroke_width=3, fill_color=BG, fill_opacity=0.62).move_to(point(x, y))
    rows, checks = VGroup(), VGroup()
    for offset in (0.29, 0, -0.29):
        row_y = y + height * offset
        rows.add(Square(side_length=0.16, stroke_color=color, stroke_width=2).move_to(point(x - width * 0.29, row_y)),
                 Line(point(x - width * 0.11, row_y), point(x + width * 0.30, row_y),
                      color=color, stroke_width=2.4))
        checks.add(check_at(point(x - width * 0.28, row_y), BLUE, 0.82))
    return VGroup(sheet, rows), checks


def load_blocks(x, y, width=0.64, height=0.34, gap=0.12, opacity=0.62):
    return VGroup(*[
        RoundedRectangle(width=width, height=height, corner_radius=0.08, stroke_width=2, color=ORANGE,
                         fill_color=ORANGE, fill_opacity=opacity).move_to(point(x, y + row * (height + gap)))
        for row in (1, 0, -1)
    ])


def breath_wave(x, y, span=2.0, height=0.28):
    wave = VMobject(stroke_color=TEAL, stroke_width=6)
    wave.set_points_smoothly([
        point(x + span * (t - 0.5), y + height * np.sin(TAU * t)) for t in np.linspace(0, 1, 33)
    ])
    return wave


def coping_fork():
    source = boxed_label("Can you change it?", ORANGE, size=28).move_to(point(0.55, 0.23))
    start = source.box.get_right()
    split = start + RIGHT * 0.25
    stem = Line(start, split, color=ORANGE, stroke_width=5)
    upper_end, lower_end = point(3.42, 1.38), point(3.22, -1.50)
    upper = CubicBezier(split, split + RIGHT * 0.20 + UP * 0.08,
                        upper_end + LEFT * 0.25, upper_end, color=BLUE, stroke_width=5)
    lower = CubicBezier(split, split + RIGHT * 0.20 + DOWN * 0.08,
                        lower_end + LEFT * 0.25, lower_end, color=TEAL, stroke_width=5)
    practical = label("problem-focused", 4.41, 2.41, BLUE, 31)
    calming = label("emotion-focused", 4.66, -0.12, TEAL, 31)
    return source, stem, upper, lower, practical, calming


class S05CopingRule(SpokenScene):
    def construct(self):
        torso, plot, backdrop = hook_world(ORANGE)
        chronic = label("chronic stressor", 3.65, 2.15, ORANGE, 33)
        ongoing = trace(plot, DEADLINES, 0.04, 0.98)
        bars = VGroup(*[g for g, _ in recovery_bars(0.29)])
        weeks = label("3 weeks", 4.99, -0.76, TEXT, 28)
        self.add(torso, backdrop, ongoing, chronic, bars, weeks)
        self.at("coping means the", lead=0)
        source, stem, upper, lower, practical, calming = coping_fork()
        self.play(FadeOut(VGroup(chronic, bars, weeks)), FadeOut(backdrop[1:]), run_time=0.65)
        self.play(ReplacementTransform(ongoing[0], source.box), FadeOut(ongoing[1]), run_time=1.72)
        self.play(FadeIn(source.label), Create(stem), run_time=0.72)
        self.at("or calm your")
        self.play(torso.outline.animate.set_fill("#5D4B43"), activity(torso, 1.73), run_time=1.73)
        self.at("match practical steps")
        self.play(Create(upper), run_time=1.35)
        checklist, checks = paper(4.40, 1.17, height=1.52, color=BLUE)
        checklist[0].set_fill("#34566C", 1)
        load = load_blocks(5.72, 1.17, width=0.82, height=0.42, gap=0.10, opacity=0.9)
        self.play(FadeIn(checklist), FadeIn(load), run_time=0.62)
        self.at("and calming habits")
        self.play(Create(lower), run_time=1.10)
        wave = breath_wave(4.63, -1.50)
        calm_panel = frame(w=2.70, h=1.43, x=4.68, y=-1.50, fill="#30666C", stroke=TEAL).set_z_index(-1)
        self.play(FadeIn(calm_panel), Create(wave), run_time=1.37)
        self.at("problem focused coping")
        self.play(FadeIn(practical), run_time=0.52)
        for i, (mark, task) in enumerate(zip(checks, load), 1):
            completed = RoundedRectangle(width=1.28, height=0.36, corner_radius=0.07,
                                          stroke_width=0, fill_color=BLUE, fill_opacity=0.31)
            completed.move_to(point(4.40, mark.get_y())).set_z_index(-1)
            self.play(Create(mark), FadeIn(completed),
                      FadeOut(task, scale=0.35, shift=LEFT * 0.42), run_time=1.02)
        self.at("emotion focused coping")
        self.play(FadeIn(calming), run_time=0.45)
        self.play(alarm_state(torso, TEAL), run_time=1.17)
        self.play(cycle(torso.lungs, 1, 0.13, 1.93, slowing=True))
        self.finish()


def tablet(x, y):
    tablet_frame = RoundedRectangle(width=2.63, height=2.01, corner_radius=0.24,
                                    color=TEXT, stroke_width=3.2, fill_color=BG, fill_opacity=0.86).move_to(point(x, y))
    display = RoundedRectangle(width=2.26, height=1.64, corner_radius=0.13,
                               color=OUTLINE, stroke_width=2,
                               fill_color=SILHOUETTE, fill_opacity=1).move_to(point(x, y))
    ring = Circle(radius=0.72, color=OUTLINE, stroke_width=4).move_to(point(x, y))
    spinner = AnnularSector(inner_radius=0.16, outer_radius=0.72, angle=PI,
                           start_angle=PI / 2, color=TEXT, stroke_width=0,
                           fill_opacity=0.92).shift(point(x, y))
    return VGroup(tablet_frame, display, ring, spinner), spinner


def turn(spinner, duration, turns=1):
    return Rotate(spinner, -TAU * turns, about_point=point(0.63, 0.79),
                  run_time=duration, rate_func=linear)


def prediction_world():
    torso, panel = body(ORANGE), frame()
    device, spinner = tablet(0.63, 0.79)
    worksheet, checks = paper(4.32, 0.79, width=1.81, height=2.02)
    card = question_card(QUESTION, CHOICES, y=-2.30, size=35, chip_size=30, color=GOLD, max_w=7)
    card.question.set_x(2.38)
    card.chips[0].move_to(point(0.63, -0.88))
    card.chips[1].move_to(point(4.32, -0.88))
    return torso, panel, device, spinner, worksheet, checks, card


class S06Predict(SpokenScene):
    def construct(self):
        torso, panel, device, spinner, worksheet, _, card = prediction_world()
        self.add(torso, panel, device)
        self.at("now test that", lead=0)
        self.at("your tablet is", lead=0.36)
        self.play(turn(spinner, 2.45), cycle(torso.heart, 4, 0.15, 2.45))
        self.at("a paper worksheet", lead=0.35)
        self.play(FadeIn(worksheet), turn(spinner, 1.65), run_time=1.65)
        self.at("the update has")
        self.play(turn(spinner, 1.50), run_time=1.50)
        self.play(FadeIn(card.chips), run_time=0.46)
        self.at("where can you")
        self.play(FadeIn(card.question, run_time=0.48), turn(spinner, 2.40, 3))
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        torso, panel, device, _, worksheet, _, card = prediction_world()
        self.add(torso, panel, device, worksheet, card)
        # The matching final frame of the question begins the five-second hold.
        self.wait(5 - 1 / config.frame_rate)


class S08Reveal(SpokenScene):
    def construct(self):
        torso, panel, device, spinner, worksheet, checks, card = prediction_world()
        self.at("you can work", lead=0)
        card.chips[1].set_color(BLUE)
        worksheet[0].set_fill("#406B81", 1)
        self.add(torso, panel, device, worksheet, card)
        self.play(turn(spinner, 1.62, 2))
        self.at("start with one")
        first_row = RoundedRectangle(width=1.64, height=0.40, corner_radius=0.10,
                                     stroke_width=0, fill_color=BLUE, fill_opacity=0.24)
        first_row.move_to(point(4.32, checks[0].get_y()))
        self.play(FadeIn(first_row), Create(checks[0]), turn(spinner, 1.55), run_time=1.55)
        self.at("while the update")
        self.play(turn(spinner, 2.60, 2))
        self.at("many weeks need")
        tasks = load_blocks(3.00, 0.43, width=3.45, height=0.51, gap=0.0)
        week = label("busy week", 3.0, 2.16, ORANGE, 34)
        self.play(FadeOut(VGroup(device, worksheet, checks[0], card, first_row)), run_time=0.51)
        self.play(FadeIn(tasks), FadeIn(week), run_time=0.73)
        self.at("calm your body")
        wave = breath_wave(0.12, -0.62, span=2.04, height=0.29)
        self.play(Create(wave), alarm_state(torso, TEAL), run_time=0.94)
        self.at("then act on")
        checklist, ticks = paper(0.18, 0.99, width=1.24, height=1.30, color=BLUE)
        result = label("both tools together", 2.65, -2.14, TEXT, 33)
        self.play(FadeIn(checklist), Create(ticks[0]), run_time=0.57)
        self.play(tasks[0].animate.shift(UP * 0.36).stretch(0.76, 0),
                  tasks[2].animate.shift(DOWN * 0.36).stretch(0.76, 0),
                  Create(ticks[1]), Create(ticks[2]), FadeIn(result), run_time=1.14)
        self.finish()


def person(x, y, factor=1, color=PURPLE):
    group = VGroup(
        Circle(radius=0.16, fill_color=color, fill_opacity=0.38, color=color, stroke_width=3).shift(UP * 0.33),
        contour([(-0.35, -0.32), (-0.25, -0.08), (0, 0.03), (0.25, -0.08), (0.35, -0.32)],
                color, 3, color, 0.38),
    )
    return group.scale(factor).move_to(point(x, y))


def sleep_and_focus():
    moon = Difference(Circle(radius=0.47), Circle(radius=0.43).shift(RIGHT * 0.21 + UP * 0.16),
                      color=PURPLE, stroke_width=2, fill_color=PURPLE, fill_opacity=0.65).move_to(point(0.49, -1.68))
    eye = VGroup(
        contour([(-0.56, 0), (-0.25, 0.25), (0, 0.30), (0.25, 0.25), (0.56, 0),
                 (0.25, -0.25), (0, -0.30), (-0.25, -0.25), (-0.56, 0)],
                PURPLE, 3, PURPLE, 0.28),
        Circle(radius=0.15, color=PURPLE, stroke_width=3, fill_opacity=0.8, fill_color=PURPLE),
    ).move_to(point(3.51, -1.68))
    return moon, eye


def runner(x, y):
    head = Dot(point(0.22, 0.63), radius=0.13, color=PURPLE)
    limbs = VGroup(
        contour([(0.15, 0.41), (-0.09, 0.03), (-0.47, -0.34), (-0.73, -0.32)], PURPLE, 5),
        contour([(-0.08, 0.03), (0.32, -0.04), (0.14, -0.43)], PURPLE, 5),
        contour([(-0.36, 0.04), (-0.27, 0.29), (0.12, 0.40), (0.38, 0.23), (0.57, 0.41)], PURPLE, 5),
    )
    return VGroup(head, limbs).scale(1.15).move_to(point(x, y))


class S09DailyBuffers(SpokenScene):
    def construct(self):
        torso, plot, backdrop = hook_world()
        continuing = trace(plot, DEADLINES, 0.09, 0.94)
        self.add(torso, backdrop, continuing)
        self.at("everyday habits also", lead=0)
        shield = ArcBetweenPoints(point(-1.85, -1.87), point(-1.85, 3.31), angle=-0.33,
                                  color=PURPLE, stroke_width=13)
        demand = RoundedRectangle(width=1.03, height=0.52, corner_radius=0.15, color=ORANGE,
                                  fill_color=ORANGE, fill_opacity=0.78, stroke_width=2).move_to(point(4.8, 3.31))
        shield_contact = point(shield.get_right()[0] + demand.width / 2, demand.get_y())
        self.play(Create(shield), FadeIn(demand), run_time=0.93)
        self.play(demand.animate.move_to(shield_contact), run_time=1.45)
        self.play(FadeOut(demand, scale=0.20), shield.animate.set_stroke(width=17), run_time=0.65)
        self.at("enough sleep protects")
        moon, focus = sleep_and_focus()
        sleep_label = label("sleep", 0.49, -2.51, PURPLE, 29)
        focus_label = label("daytime focus", 3.53, -2.51, TEXT, 29)
        self.play(GrowFromCenter(moon), FadeIn(sleep_label), run_time=0.50)
        self.play(Create(focus), FadeIn(focus_label), run_time=0.55)
        self.at("and supportive friends", lead=0.10)
        self.play(FadeOut(VGroup(moon, focus, sleep_label, focus_label)), run_time=0.36)
        support = VGroup(person(0.82, -1.71, 1.0), person(1.68, -1.63, 1.22))
        self.play(FadeIn(support), run_time=0.68)
        self.play(FadeIn(label_support := label("trusted people", 1.25, -2.51, PURPLE)), run_time=0.55)
        self.at("can dampen the")
        eased = [(x, REST + (y - REST) * 0.64) for x, y in DEADLINES]
        eased_curve = trace(plot, eased, 0.09, 0.94)
        self.play(Transform(continuing, eased_curve),
                  cycle(torso.lungs, 1, 0.11, 2.10, slowing=True), run_time=2.10)
        self.at("in one lab")
        study_label = label("Lab study", 2.39, 2.28, TEXT, 36)
        runner_frame = RoundedRectangle(width=1.75, height=1.84, corner_radius=0.18,
                                        color=PURPLE, stroke_width=3,
                                        fill_color=BG, fill_opacity=0.47).move_to(point(0.14, 0.29))
        self.play(FadeOut(VGroup(backdrop[1], continuing, support, label_support)), run_time=0.58)
        self.play(ReplacementTransform(shield, runner_frame), FadeIn(study_label), run_time=0.84)
        self.at("researchers tracked adults")
        athlete = runner(0.14, 0.32)
        self.play(Create(athlete), run_time=0.98)
        self.at("usual exercise habits")
        self.play(FadeIn(label("usual\nexercise", 0.14, -1.36, PURPLE, 28)), run_time=0.54)
        self.at("measured mood after", lead=0.35)
        mini = Plot(box=(1.42, 3.58, -0.46, 1.0), xr=(0, 1), yr=(0, 1))
        event = trace(mini, QUIZ, 0.02, 0.99, width=6)
        self.play(draw_profile(event), FadeIn(label("stressful\ntask", 2.52, -1.36, ORANGE, 28)), run_time=0.90)
        survey, _ = paper(4.93, 0.29)
        self.play(FadeIn(survey), FadeIn(label("mood\nsurvey", 4.93, -1.36, TEXT, 28)), run_time=0.60)
        self.finish()


def kettle(x, y):
    vessel = contour([(-0.65, -0.56), (-0.71, -0.12), (-0.46, 0.36), (0.22, 0.40),
                      (0.52, 0.15), (0.70, -0.52), (-0.65, -0.56)], RED, 4, RED, 0.62)
    handle = ArcBetweenPoints(point(0.44, 0.25), point(0.61, -0.40), angle=-2.1, color=RED, stroke_width=5)
    spout = Polygon(point(-0.53, 0.20), point(-0.98, 0.45), point(-1.14, 0.34), point(-0.65, -0.15),
                    color=RED, stroke_width=4, fill_color=RED, fill_opacity=0.24)
    lid = Line(point(-0.40, 0.46), point(0.24, 0.46), color=RED, stroke_width=4.5)
    steam = VGroup(*[
        contour([(dx, 0.65), (dx - 0.14, 0.91), (dx + 0.07, 1.19), (dx - 0.03, 1.48)], RED, 5)
        for dx in (-0.36, -0.04, 0.27)
    ])
    for group in (vessel, handle, spout, lid, steam):
        group.scale(1.37, about_point=ORIGIN).shift(point(x, y))
    return VGroup(vessel, handle, spout, lid), steam


def pillow(x, y):
    return contour([(-1.0, -0.53), (-0.92, -0.14), (-0.95, 0.16), (-1, 0.57),
                    (-0.54, 0.49), (0.54, 0.49), (1, 0.57), (0.95, 0.16),
                    (0.92, -0.14), (1, -0.53), (0.54, -0.48), (-0.54, -0.48), (-1, -0.53)],
                   RED, 4, RED, 0.34).shift(point(x, y))


def report_stack(x, y):
    cards = VGroup(*[
        RoundedRectangle(width=0.73, height=0.67, corner_radius=0.07,
                         color=TEXT, stroke_width=2, fill_color=BG, fill_opacity=1)
        .move_to(point(x - i * 0.13, y + i * 0.12)) for i in (3, 2, 1, 0)
    ])
    report = label("154 reports", x + 1.63, y, TEXT, 30)
    return cards, report


class S10VentingMyth(SpokenScene):
    def construct(self):
        torso = body(TEAL)
        pot, steam = kettle(1.31, 0.41)
        self.add(torso, frame())
        self.at("not every popular", lead=0)
        self.at("habit actually helps", lead=0.44)
        self.play(FadeIn(pot, scale=0.63), run_time=2.04)
        self.at("movies compare anger")
        self.play(LaggedStart(*[FadeIn(plume, shift=UP * 0.36) for plume in steam], lag_ratio=0.33),
                  pot[0].animate.set_fill(RED, 0.93), run_time=1.88)
        cushion = pillow(1.31, 0.36)
        self.at("by hitting a")
        self.play(ReplacementTransform(pot, cushion), FadeOut(steam), run_time=1.03)
        alarm = ValueTracker(0.22)
        gauge = dial(alarm, point(4.70, 0.42), radius=1.10, label="body alarm", color=ORANGE)
        gauge.remove(gauge[3])  # schematic gauge without a numerical reading
        gauge[-1].shift(UP * 0.29)
        gauge_panel = frame(w=3.00, h=2.77, x=4.70, y=0.61, fill="#2A3647", stroke=OUTLINE).set_z_index(-1)
        self.play(FadeIn(gauge_panel), FadeIn(gauge), FadeIn(schematic()), run_time=0.54)
        self.at("yet hitting things")
        strike = VGroup(*[
            Line(point(-0.74, y), point(0.14 + dx, y), color=RED, stroke_width=4)
            for y, dx in ((0.14, -0.13), (0.37, 0), (0.60, -0.13))
        ])
        self.play(Create(strike), cushion.animate.stretch(0.72, 0, about_point=cushion.get_right()),
                  alarm.animate.set_value(0.58), run_time=0.59)
        self.play(FadeOut(strike), cushion.animate.become(pillow(1.31, 0.36)),
                  alarm.animate.set_value(0.86), alarm_state(torso, ORANGE), run_time=1.35)
        self.play(activity(torso, 1.10), run_time=1.10)
        self.at("across 154 reports")
        cards, reports = report_stack(-0.55, -1.49)
        self.play(FadeOut(cushion), run_time=0.41)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.13) for c in cards], lag_ratio=0.36),
                  run_time=0.96)
        self.play(FadeIn(reports), run_time=0.52)
        self.at("failed to reduce", lead=0.50)
        finding = boxed_label("anger: no overall drop", TEXT, size=28, box=(3.86, 0.73),
                              min_size=28, fill_opacity=0.14).move_to(point(3.91, -2.16))
        self.play(FadeIn(finding), run_time=1.02)
        self.at("feeling more worked")
        self.play(activity(torso, 1.90), gauge_panel.animate.set_fill("#654D3A"), run_time=1.90)
        self.at("feeling less angry", lead=0.25)
        self.play(finding.box.animate.set_fill(TEXT, 0.25), run_time=0.87)
        self.finish()


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        torso, plot, backdrop = hook_world()
        rising = trace(plot, QUIZ, 0.04, 0.44, end=0.5)
        self.add(torso, backdrop, rising)
        self.at("brief alarms usually", lead=0)
        falling = trace(plot, QUIZ, 0.04, 0.44, start=0.5)
        self.play(draw_profile(falling),
                  cycle(torso.lungs, 1, 0.10, 2.92), run_time=2.92)
        self.at("while ongoing stressors")
        deadline_label = opening_labels()[1]
        overdue = trace(plot, DEADLINES, 0.51, 0.99)
        self.play(draw_profile(overdue), FadeIn(deadline_label),
                  run_time=2.33)
        self.at("when you can fix", lead=0.7)
        self.play(FadeOut(VGroup(rising, falling, overdue, deadline_label, backdrop[1])), run_time=0.48)
        practical = boxed_label("practical step", BLUE, size=30).move_to(point(0.23, 1.11))
        load = load_blocks(4.78, 1.11, width=2.21, height=0.30)
        route = Arrow(practical.get_right() + RIGHT * 0.19, load.get_left() + LEFT * 0.22,
                      color=BLUE, buff=0, stroke_width=5, tip_length=0.18)
        self.play(FadeIn(load), FadeIn(practical), run_time=0.56)
        self.at("take practical steps")
        self.play(GrowArrow(route), run_time=0.56)
        self.play(FadeOut(load[0], scale=0.40), load[1].animate.stretch(0.53, 0),
                  load[2].animate.stretch(0.53, 0), run_time=0.76)
        self.at("when you can only")
        wait_tag = boxed_label("fixed wait", ORANGE, size=30).move_to(point(0.23, -1.14))
        wave = breath_wave(4.26, -1.14, span=3.2, height=0.34)
        self.play(FadeIn(wait_tag), run_time=0.68)
        self.at("calm your body")
        self.play(Create(wave), cycle(torso.lungs, 1, 0.13, 1.81, slowing=True), run_time=1.81)
        self.at("next see how", lead=0.35)
        lungs = torso.lungs.copy()
        self.add(lungs)
        remaining = VGroup(practical, load[1], load[2], route, wait_tag, backdrop[0], backdrop[2])
        self.play(FadeOut(remaining), FadeOut(torso), lungs.animate.scale(2.05).move_to(point(-2.4, -0.11)),
                  wave.animate.shift(LEFT * 1.85 + UP * 1.38), run_time=1.72)
        self.at("five minute calming", lead=0.35)
        clock, hand = timer(4.91, 0.09, "5 min", TEAL, radius=0.69)
        self.play(FadeIn(clock), run_time=0.48)
        self.play(Rotate(hand, -0.75 * PI, about_point=clock[0].get_center(), rate_func=linear),
                  cycle(lungs, 1, 0.13, 2.23), run_time=2.23)
        self.finish()


class S12End(EndCard):
    LINE = "Match practical steps to changeable stress, and calming habits to fixed waits."
