"""Broken Boundaries and Shifted States — the same sleep lab by night and day.

Color map: BLUE for brain/stage, TEAL for breathing/blood oxygen, VIOLET
for muscle tone, GOLD for the clock and light, TEXT for reports and prompts.
The neutral figure, bed and equipment share the house GREY/BG palette.
Records use illustrative levels and intervals; no values are patient data.
"""

from bp_parts import *
from bp_style import EndCard


VIOLET = "#A888E0"
WALL = "#17212D"
FLOOR = "#222E3C"
CASE = "#536379"
SCREEN = "#304458"
SKIN = "#D9D8D2"
HAIR = "#5A5356"
LINEN = "#637589"
MATTRESS = "#9BAABA"

MONITOR_X = 1.18
MONITOR_W = 6.8
REPORT_X = -0.72
REPORT_Y = 0.73
PREDICTION_REPORT_Y = 1.12
QUESTION = "Same report, same result?"
QUESTION_STYLE = dict(y=3.22, color=TEXT, size=39)


def point(x, y):
    return np.array([x, y, 0.0])


def box(w, h, x, y, fill, edge=None, radius=0.15):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=fill,
        fill_opacity=1, stroke_color=edge or fill, stroke_width=2 if edge else 0,
    ).move_to(point(x, y))


def outline(w, h, x, y, color=TEXT, opacity=0.12):
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.18, color=color, stroke_width=2.4,
        fill_color=color, fill_opacity=opacity,
    ).move_to(point(x, y))


def path(coords, color, width=4):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [point(x, y) for x, y in coords]
    )


def subject_label(text, x, y, color=TEXT, size=32):
    return T(text, size, color).move_to(point(x, y))


def monitor(x=MONITOR_X, width=MONITOR_W):
    case = box(width, 4.95, x, 0.12, CASE, radius=0.27)
    screen = box(width - 0.33, 4.60, x, 0.18, SCREEN, radius=0.19)
    neck = box(0.36, 0.50, x, -2.55, CASE)
    foot = box(1.57, 0.19, x, -2.83, CASE, radius=0.075)
    return VGroup(neck, foot, case, screen)


def window(day=False):
    sky = box(1.63, 2.65, 5.66, 1.02, "#958460" if day else "#263B53", CASE)
    lamp = Circle(radius=0.27, stroke_width=0, fill_color=GOLD,
                  fill_opacity=1 if day else 0.72).move_to(point(5.66, 1.44 if day else 1.72))
    mullion = Line(point(4.91, 0.78), point(6.41, 0.78), color=CASE, stroke_width=3)
    sill = box(1.88, 0.12, 5.66, -0.36, CASE, radius=0.05)
    return VGroup(sky, lamp, mullion, sill)


def clock(tracker):
    gauge = dial(tracker, point(5.66, -1.70), radius=0.61, color=GOLD)
    # A clock/light cue with no numerical readings.
    gauge.remove(gauge[-1])
    return gauge


def bed(raised=False):
    base = box(3.82, 0.34, -4.66, -1.95, CASE, radius=0.13)
    leg_a = box(0.18, 0.75, -6.13, -2.38, CASE, radius=0.07)
    leg_b = box(0.18, 0.75, -3.25, -2.38, CASE, radius=0.07)
    lower = box(2.38, 0.29, -3.95, -1.63, MATTRESS, radius=0.13)
    back = box(1.67, 0.31, -5.28, -1.58, MATTRESS, radius=0.13)
    pillow = box(0.89, 0.30, -5.72, -1.32, TEXT, radius=0.14)
    support = VGroup(back, pillow)
    angle = -0.95 if raised else -0.42
    support.rotate(angle, about_point=point(-4.62, -1.55))
    return VGroup(leg_a, leg_b, base, lower, support)


def participant(pose="rest", eyes=False):
    """The sleeper's outline, with the torso isolated for visible breathing."""
    raised = pose in ("upright", "slump", "slight")
    angle = {"rest": 0.35, "upright": 1.04, "slight": 0.77, "slump": 0.78}[pose]
    hip = point(-4.64, -1.31)
    axis = point(-np.cos(angle), np.sin(angle))
    head_at = hip + axis * (1.38 if raised else 1.44) + UP * 0.38
    if pose == "slump":
        head_at += RIGHT * 0.23 + DOWN * 0.12
    blanket = box(2.26, 0.53, -3.86, -1.31, LINEN, radius=0.24)
    seam = path([(-4.51, -1.10), (-3.25, -1.10)], MATTRESS, 2)
    torso = box(1.92, 0.80, 0, 0, LINEN, radius=0.37)
    torso.rotate(-angle).move_to(hip + axis * 0.65 + UP * 0.23)
    collar_at = hip + axis * 1.19 + UP * 0.31
    collar = Circle(radius=0.20, stroke_width=0, fill_color=SKIN,
                    fill_opacity=1).move_to(collar_at)
    head = Ellipse(width=0.85, height=0.96, stroke_width=0,
                   fill_color=SKIN, fill_opacity=1).move_to(head_at)
    hair = Arc(radius=0.381, start_angle=0.18, angle=2.62,
               arc_center=head_at + UP * 0.05, color=HAIR, stroke_width=14)
    eye_at = head_at + RIGHT * 0.14
    eye = (Dot(eye_at, radius=0.047, color=BG) if eyes else
           Line(eye_at + LEFT * 0.07, eye_at + RIGHT * 0.07, color=HAIR, stroke_width=3))
    mouth = Line(head_at + point(0.10, -0.19), head_at + point(0.20, -0.19),
                 color=HAIR, stroke_width=2)
    face = VGroup(collar, head, hair, eye, mouth)
    hand_at = hip + axis * 0.32 + RIGHT * 0.26 + UP * 0.19
    arm = Line(hand_at + axis * 0.50, hand_at, color=MATTRESS, stroke_width=18)
    hand = Dot(hand_at, color=SKIN, radius=0.13)
    figure = VGroup(blanket, seam, torso, face, arm, hand)
    figure.torso = torso
    return figure


def lab(day=False, pose="rest", eyes=False):
    wall = box(13.44, 6.50, 0, 0.44, WALL, radius=0.18)
    floor = box(13.44, 0.88, 0, -3.20, FLOOR, radius=0.14)
    frame = VGroup(wall, floor)
    light = ValueTracker(0.83 if day else 0.19)
    return frame, window(day), clock(light), light, bed(pose == "upright"), participant(pose, eyes), monitor()


# Stage levels and interval widths encode only the sequence and the relative
# early/late pattern described in the lesson. REM uses brighter blue segments.
NIGHT = (
    (0.00, 0.79), (0.08, 0.55), (0.17, 0.17), (0.27, 0.51),
    (0.32, 0.72), (0.38, 0.49), (0.45, 0.22), (0.51, 0.50),
    (0.56, 0.72), (0.66, 0.52), (0.77, 0.72), (0.94, 0.46), (1.00, 0.46),
)
REM_SPANS = ((0.32, 0.38), (0.56, 0.66), (0.77, 0.94))
WAKE = ((0, 0.76), (0.23, 0.76), (0.28, 0.72), (0.41, 0.76),
        (0.65, 0.76), (0.69, 0.73), (0.78, 0.76), (1, 0.76))
INTRUSION = ((0, 0.76), (0.38, 0.76), (0.42, 0.31), (0.72, 0.31),
             (0.77, 0.76), (1, 0.76))
INTERRUPTED = ((0, 0.24), (0.19, 0.24), (0.29, 0.84), (0.37, 0.84),
               (0.45, 0.25), (0.53, 0.25), (0.65, 0.84), (0.71, 0.84),
               (0.78, 0.24), (0.86, 0.24), (0.94, 0.84), (1, 0.84))
AWAKENINGS = ((0, 0.32), (0.19, 0.32), (0.24, 0.83), (0.30, 0.83),
              (0.38, 0.50), (0.50, 0.50), (0.55, 0.83), (0.60, 0.83),
              (0.68, 0.23), (0.76, 0.23), (0.81, 0.83), (0.87, 0.83),
              (0.95, 0.39), (1, 0.39))


def record_plot(left=-1.78, right=4.24, bottom=-1.62, top=1.24):
    return Plot(box=(left, right, bottom, top), xr=(0, 1), yr=(0, 1), color=GREY, stroke=2)


def steps(plot, levels, color=BLUE, width=12, end=1):
    vertices = [plot.pt(*levels[0])]
    for (_, before), (x, after) in zip(levels, levels[1:]):
        vertices.append(plot.pt(min(x, end), before))
        if end < x:
            break
        vertices.append(plot.pt(x, after))
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(vertices)


def rail_mark(plot, fraction, color=TEXT):
    at = plot.pt(fraction, 0)
    return Triangle(color=color, stroke_width=0, fill_color=color, fill_opacity=1).scale(0.105).move_to(at + DOWN * 0.20)


def report_panel():
    panel = outline(3.70, 2.16, 2.45, -0.67, opacity=0.26)
    label = subject_label("Experience report", 2.45, -0.03, size=30)
    return VGroup(panel, label)


def report_bubble():
    bubble = outline(2.24, 1.35, REPORT_X, REPORT_Y, opacity=0.21)
    tail = path([(REPORT_X + x, REPORT_Y + y)
                 for x, y in [(-0.74, -0.55), (-1.11, -0.76), (-1.07, -0.32)]], TEXT, 2.4)
    return VGroup(tail, bubble)


def tree_image():
    trunk = box(0.13, 0.47, 0, -0.18, TEXT, radius=0.03)
    crown = VGroup(*[
        Dot(point(x, y), radius=r, color=TEXT)
        for x, y, r in [(-0.20, 0.08, 0.22), (0.20, 0.08, 0.22), (0, 0.29, 0.26)]
    ])
    return VGroup(trunk, crown).move_to(point(REPORT_X, REPORT_Y + 0.03))


def report_choices():
    choices = TwoPanel("Whole story", "Any thought or image", colors=(TEXT, TEXT),
                       top=0.18, bottom=-2.10, width=6.45, gap=0.23, size=28).shift(RIGHT * MONITOR_X)
    choices.right_head.become(subject_label("Any thought\nor image", 2.85, -0.40, size=28))
    for frame in (choices.left_frame, choices.right_frame):
        frame.set_fill(TEXT, opacity=0.22)
    return choices


def prediction_question():
    question = question_card(QUESTION, **QUESTION_STYLE)
    plate = outline(question.width + 0.60, 0.79, -0.50, 3.22, opacity=0.23)
    return VGroup(plate, question)


def orexin_cells():
    coords = [(-1.02, 0.71), (-0.30, 1.11), (0.48, 0.83), (1.24, 1.13), (2.09, 0.73),
              (2.88, 0.98), (3.65, 0.65), (-0.64, -0.53), (0.12, -0.84), (0.93, -0.48),
              (1.72, -0.74), (2.49, -0.36), (3.35, -0.66)]
    cells = VGroup()
    for i, (x, y) in enumerate(coords):
        center = point(x, y)
        soma = Circle(radius=0.23, color=BLUE, stroke_width=3,
                      fill_color=BLUE, fill_opacity=0.64).move_to(center)
        arms = VGroup()
        for theta in (0.3, 2.3, 4.1):
            theta += i * 0.53
            direction = point(np.cos(theta), np.sin(theta))
            arms.add(Line(center + 0.21 * direction, center + 0.43 * direction,
                          color=BLUE, stroke_width=2.8))
        cells.add(VGroup(arms, soma, Dot(center, radius=0.067, color=BLUE)))
    return cells


def airway(opening=0.64):
    # Opposing walls of the same cross-section, with the passage in dark teal.
    x, y = -4.60, 0.73
    p = Plot(box=(x - 1.44, x + 1.44, y - 1, y + 1), xr=(-1, 1), yr=(-1, 1))
    wall = lambda t: 0.70 - (0.70 - opening) * np.exp(-7 * t * t)
    upper = p.curve(wall, color=TEAL, width=6)
    lower = p.curve(lambda t: -wall(t), color=TEAL, width=6)
    fill = Polygon(
        *[p.pt(t, wall(t)) for t in np.linspace(-1, 1, 45)],
        *[p.pt(t, -wall(t)) for t in np.linspace(1, -1, 45)],
        fill_color=TEAL, fill_opacity=0.42, stroke_width=0,
    )
    return VGroup(fill, upper, lower)


def oxygen(t):
    # Schematic dips lag each narrowing and recover before the next cycle.
    return 0.75 - sum(
        depth * np.exp(-((t - center) / spread) ** 2)
        for center, depth, spread in [(0.24, 0.44, 0.061), (0.60, 0.50, 0.064), (0.89, 0.40, 0.044)]
    )


class S00Hook(SpokenScene):
    def construct(self):
        room, sky, gauge, _, base, figure, display = lab()
        plot = record_plot(bottom=-1.70, top=1.78)
        trace = steps(plot, NIGHT[:8])
        tag = scope_tag(size=28, color=TEXT)
        question = question_card("When boundaries blur?", y=3.22, size=43, color=TEXT)
        title_plate = outline(question.width + 0.62, 0.78, -0.50, 3.22, opacity=0.20)
        self.add(room, sky, gauge, base, figure, display, plot, tag)
        self.at("Sleep runs in stages")
        self.play(Create(trace), run_time=2.6, rate_func=linear)
        self.at("What happens")
        self.play(FadeIn(title_plate), FadeIn(question), run_time=0.65)
        unresolved = DashedLine(trace.get_end(), plot.pt(0.61, 0.50), color=BLUE,
                                stroke_width=4, dash_length=0.11)
        self.play(Create(unresolved), run_time=1.55)
        self.at("An overnight recording")
        self.play(FadeOut(unresolved), run_time=0.28)
        progress = ValueTracker(0.51)
        self.remove(trace)
        trace = always_redraw(lambda: steps(plot, NIGHT, end=progress.get_value()))
        self.add(trace)
        self.play(progress.animate.set_value(0.92), run_time=2.72, rate_func=linear)
        trace.clear_updaters()
        self.at("Watch this sleeper")
        # Show the sleeper beside a second, closer slice of the same record.
        near = trace.copy().stretch_to_fit_width(5.45).move_to(point(MONITOR_X, 0.36))
        chest = figure.torso
        self.play(Transform(trace, near),
                  chest.animate.stretch(1.08, 1, about_edge=DOWN), run_time=1.35)
        self.play(chest.animate.stretch(1 / 1.08, 1, about_edge=DOWN), run_time=1.31)
        self.at("disturbances break up sleep", lead=0.35)
        chopped = steps(plot, INTERRUPTED)
        self.play(FadeOut(trace), run_time=0.23)
        self.play(Create(chopped), run_time=1.53, rate_func=linear)
        self.at("others change what happens", lead=0.10)
        self.play(FadeOut(chopped), run_time=0.25)
        self.play(Create(steps(plot, NIGHT[:8])), run_time=1.65, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    LESSON = "States of Consciousness, Sleep Architecture and Circadian Rhythms"
    TITLE = "Broken Boundaries and Shifted States"

    def construct(self):
        room, sky, gauge, _, base, figure, display = lab()
        plot = record_plot(bottom=-1.70, top=1.78)
        trace = steps(plot, NIGHT[:8])
        title = fit_text(self.TITLE, max_w=11.45, min_size=34, size=47,
                         font=TITLE_FONT).move_to(point(0, 3.25))
        self.add(room, sky, gauge, base, figure, display, plot, trace, title, scope_tag(size=28, color=TEXT))
        self.play(Create(steps(plot, NIGHT[7:10])),
                  figure.torso.animate.stretch(1.065, 1, about_edge=DOWN), run_time=1.05)
        self.play(figure.torso.animate.stretch(1 / 1.065, 1, about_edge=DOWN), run_time=0.93)


class S02InsomniaAndBreathing(SpokenScene):
    def construct(self):
        room, sky, gauge, light, base, figure, display = lab()
        plot = record_plot()
        trace = steps(plot, WAKE[:2])
        tag = scope_tag(size=28, color=TEXT)
        title = boxed_label("Insomnia disorder", size=36, color=TEXT, fill_opacity=0.20)
        title.move_to(point(MONITOR_X, 1.85))
        bracket = path([(-1.62, -0.97), (-1.62, -1.13), (4.03, -1.13), (4.03, -0.97)], GOLD, 3)
        time_label = subject_label("Time for sleep", MONITOR_X, -0.78, GOLD)
        self.add(room, sky, gauge, base, figure, display, plot, trace, tag)
        self.at("With insomnia disorder")
        self.play(FadeIn(title), run_time=0.55)
        self.at("trouble sleeping persists", lead=0.75)
        self.remove(trace)
        progress = ValueTracker(0.23)
        trace = always_redraw(lambda: steps(plot, WAKE, end=progress.get_value()))
        self.add(trace)
        self.play(progress.animate.set_value(1), run_time=2.0, rate_func=linear)
        self.at("enough time for sleep", lead=0.25)
        self.play(Create(bracket), run_time=0.65)
        awake = subject_label("Awake", -0.87, 0.89, BLUE, 29)
        self.play(FadeIn(time_label), FadeIn(awake), run_time=0.45)
        self.at("daytime functioning", lead=0.25)
        self.play(Transform(sky, window(True)), light.animate.set_value(0.83),
                  Transform(base, bed(True)), Transform(figure, participant("upright", True)), run_time=2.1)
        self.at("Breathing can interrupt", lead=0.35)
        trace.clear_updaters()
        tube = airway()
        self.play(FadeIn(tube, scale=0.76), Transform(sky, window()), light.animate.set_value(0.19),
                  Transform(base, bed()), Transform(figure, participant()),
                  FadeOut(VGroup(plot, trace, bracket, time_label, title, awake)), run_time=1.65)
        apnea = boxed_label("Obstructive sleep apnea", size=32, color=TEXT, fill_opacity=0.20)
        apnea.move_to(point(MONITOR_X, 1.88))
        o2_plot = record_plot(bottom=0.04, top=1.02)
        stage_plot = record_plot(bottom=-1.87, top=-0.67)
        o2_label = subject_label("Blood oxygen", MONITOR_X, 1.14, TEAL, size=28)
        arousal = subject_label("Arousal", MONITOR_X, -0.43, BLUE, size=28)
        self.at("In obstructive sleep", lead=0.10)
        self.play(FadeIn(apnea), Transform(tube, airway(0.27)), run_time=0.85)
        self.play(Transform(tube, airway()), FadeIn(o2_plot), FadeIn(stage_plot), run_time=0.54)
        self.at("airway repeatedly narrows", lead=0.60)
        self.play(Transform(tube, airway(0.05)), run_time=1.22)
        self.play(Transform(tube, airway()), run_time=1.5)
        self.at("Oxygen dips", lead=0.31)
        self.add(o2_label)
        record = ValueTracker(0.01)
        airway_live = always_redraw(lambda: airway(0.64 - sum(
            0.59 * np.exp(-((record.get_value() - t) / 0.09) ** 2) for t in (0.17, 0.52, 0.82)
        )))
        self.remove(tube)
        self.add(airway_live, o2_plot.live_curve(oxygen, record, color=TEAL, width=5))
        self.play(record.animate.set_value(0.29), run_time=1.04, rate_func=linear)
        self.at("brief awakenings", lead=0.24)
        self.add(arousal, always_redraw(lambda: steps(stage_plot, INTERRUPTED, end=record.get_value())))
        self.play(record.animate.set_value(1), run_time=2.32, rate_func=linear)
        self.finish()


class S03Narcolepsy(SpokenScene):
    def construct(self):
        room, sky, gauge, _, base, figure, display = lab(True, "upright", True)
        cells = orexin_cells()
        label = boxed_label("Orexin", color=BLUE, size=36, fill_opacity=0.23)
        label.move_to(point(MONITOR_X, 1.78))
        tag = scope_tag(size=28, color=TEXT)
        self.add(room, sky, gauge, base, figure, display, tag)
        self.at("Orexin is a brain signal")
        self.play(FadeIn(cells, scale=0.54), run_time=1.04)
        self.play(FadeIn(label), run_time=0.38)
        self.at("helps stabilize wakefulness", lead=0.70)
        wake_rail = box(4.65, 0.37, MONITOR_X, -1.58, BLUE, radius=0.12)
        self.play(Create(wake_rail), run_time=1.95)
        self.at("Narcolepsy type 1", lead=0.30)
        title = boxed_label("Narcolepsy type 1", color=TEXT, size=34, pad=0.16, fill_opacity=0.20)
        title.move_to(point(MONITOR_X, 1.97))
        self.play(swap(label, title, 1.0), run_time=1.0)
        self.at("severe loss", lead=0.30)
        lost = VGroup(*(cell for i, cell in enumerate(cells) if i not in (2, 7, 11)))
        self.play(FadeOut(wake_rail), FadeOut(lost, scale=0.36, lag_ratio=0.12), run_time=2.35)
        self.at("Sleep can intrude", lead=0.48)
        plot = record_plot()
        trace = steps(plot, INTRUSION)
        sleep = subject_label("Sleep", plot.pt(0.57, 0)[0], -0.31, TEXT, 29)
        self.play(FadeOut(cells), FadeOut(title), FadeIn(plot), run_time=0.61)
        self.play(LaggedStart(
            AnimationGroup(Create(trace), Transform(figure, participant("slight")), run_time=1.53),
            FadeIn(sleep, run_time=0.30), lag_ratio=0.62,
        ))
        self.at("Strong emotion", lead=0.65)
        stage = record_plot(bottom=0.55, top=1.32)
        awake = subject_label("Awake", 2.91, 1.49, BLUE, 30)
        emotion = chip("Strong emotion", TEXT, size=30).move_to(point(-4.60, 1.72))
        muscle = record_plot(bottom=-1.83, top=-0.33)
        muscle_label = subject_label("Muscle tone", MONITOR_X, -0.11, VIOLET, 29)
        tone_up = muscle.curve(lambda t: 0.71, color=VIOLET, width=13)
        self.play(FadeOut(VGroup(plot, trace, sleep)), Transform(figure, participant("upright", True)), run_time=0.55)
        self.play(FadeIn(emotion), FadeIn(stage), FadeIn(awake), FadeIn(muscle), FadeIn(muscle_label),
                  FadeIn(tone_up), Create(stage.curve(lambda t: 0.46, color=BLUE)), run_time=0.48)
        self.at("trigger a sudden", lead=0.55)
        tone_drop = muscle.curve(lambda t: 0.71 - 0.59 / (1 + np.exp(-65 * (t - 0.56))), color=VIOLET, width=13)
        self.play(Transform(figure, participant("slump", True)), Transform(tone_up, tone_drop), run_time=0.90)
        self.at("stay conscious", lead=0.22)
        marker = rail_mark(stage, 0.30, BLUE)
        self.add(marker)
        self.play(marker.animate.move_to(rail_mark(stage, 0.87, BLUE)),
                  FadeOut(emotion, run_time=0.40), run_time=1.35, rate_func=linear)
        self.finish()


def night_display():
    return monitor(0, 11.26), record_plot(-4.92, 4.92, -1.37, 1.17)


def event_marker(plot):
    # The marker travels only on the observation rail. It does not identify a sleep stage.
    return Dot(plot.pt(0.61, 0) + UP * 0.36, radius=0.12, color=TEXT)


class S04Parasomnias(SpokenScene):
    def construct(self):
        room, sky, gauge, _, base, figure, display = lab(True, "upright", True)
        wide, plot = night_display()
        progress = ValueTracker(0.02)
        trace = always_redraw(lambda: steps(plot, NIGHT, end=progress.get_value()))
        tag = scope_tag(size=28, color=TEXT)
        heading = boxed_label("Parasomnias", size=37, color=TEXT, pad=0.25, fill_opacity=0.27)
        heading.move_to(point(0, 1.83))
        self.add(room, sky, gauge, base, figure, display, tag)
        self.at("Unwanted events")
        self.play(FadeOut(VGroup(sky, gauge, base, figure)), Transform(display, wide), run_time=1.12)
        self.add(trace)
        self.play(FadeIn(plot), progress.animate.set_value(0.38), run_time=1.15)
        self.at("are called parasomnias")
        self.play(FadeIn(heading), progress.animate.set_value(0.67), run_time=1.15)
        self.play(progress.animate.set_value(1), run_time=1.50, rate_func=linear)
        self.at("study an event", lead=0.35)
        rail = box(9.86, 0.31, 0, -1.75, CASE, radius=0.12)
        marker = event_marker(plot).set_y(-1.71)
        marker.set_radius(0.16)
        event = subject_label("Event", marker.get_x(), 1.87, size=29)
        self.play(FadeIn(rail), FadeOut(heading), run_time=0.68)
        self.play(GrowFromCenter(marker), run_time=0.48)
        self.play(FadeIn(event), run_time=0.55)
        self.at("Deep sleep clusters", lead=0.47)
        deep = subject_label("Deep sleep", -2.63, 1.93, BLUE)
        deep_lines = VGroup(*[
            box(plot.pt(b, level)[0] - plot.pt(a, level)[0], 0.48,
                plot.pt((a+b)/2, level)[0], plot.pt(a, level)[1], BLUE, radius=0.12)
            for a, b, level in [(0.17, 0.27, 0.17), (0.45, 0.51, 0.22)]
        ])
        deep_windows = VGroup(*[
            outline(plot.pt(b, 0)[0] - plot.pt(a, 0)[0], 2.24,
                    plot.pt((a+b)/2, 0)[0], -0.12, BLUE, opacity=0.31)
            for a, b in [(0.17, 0.27), (0.45, 0.51)]
        ])
        self.play(FadeOut(event), FadeIn(deep_windows), FadeIn(deep_lines), run_time=0.70)
        self.play(FadeIn(deep), run_time=0.50)
        self.at("rapid eye movement", lead=0.40)
        rem = subject_label("REM sleep", 2.74, 1.93, BLUE)
        bars = VGroup(*[box(plot.pt(b, 0.72)[0] - plot.pt(a, 0.72)[0], 0.42,
                            plot.pt((a+b)/2, 0.72)[0], plot.pt(a, 0.72)[1], BLUE, radius=0.10)
                        for a, b in REM_SPANS])
        self.play(LaggedStart(*(GrowFromEdge(b, LEFT) for b in bars), lag_ratio=0.50), run_time=2.55)
        self.play(FadeIn(rem), run_time=0.48)
        self.at("the time of an event", lead=0.28)
        # Bring the head up to the time rail, without drawing a line to a named stage.
        head = outline(0.91, 0.42, plot.pt(0.20, 0)[0], -1.75, opacity=0.70)
        marker.set_z_index(1)
        self.play(FadeIn(head), rail.animate.set_fill(GREY, opacity=1),
                  FadeOut(deep_windows), run_time=0.74)
        self.play(head.animate.set_x(marker.get_x()), run_time=1.77, rate_func=linear)
        self.finish()


def observation_display():
    display, _ = night_display()
    event_plot = record_plot(-4.92, 4.92, 0.49, 1.04)
    brain = record_plot(-4.92, 4.92, -1.75, -0.40)
    awake = brain.hline(0.92, color=GREY)
    awake_label = subject_label("Awake", 4.09, -0.22, BLUE, 28)
    event_label = subject_label("Observed event", -2.95, 1.68, size=30)
    brain_label = subject_label("Brain recording", -2.94, 0.01, BLUE, 30)
    return display, event_plot, brain, awake, awake_label, event_label, brain_label


class S05PartialAwakening(SpokenScene):
    def construct(self):
        room, _, _, _, _, _, _ = lab()
        display, rail, plot, reference, awake, event, brain = observation_display()
        marker = Dot(rail.pt(0.30, 0), radius=0.12, color=TEXT)
        tag = scope_tag(size=28, color=TEXT)
        event_rail = box(9.86, 0.36, 0, 0.49, CASE, radius=0.14)
        marker.scale(1.45)
        self.add(room, display, rail, event_rail, plot, reference, awake, event, brain, marker, tag)
        self.at("One boundary blurs")
        self.play(marker.animate.move_to(rail.pt(0.61, 0)), run_time=1.55, rate_func=linear)
        self.at("awakening starts", lead=0.22)
        trace = plot.curve(lambda t: 0.12 + 0.49 / (1 + np.exp(-35 * (t - 0.60))),
                           color=BLUE, width=13)
        self.play(Create(trace), run_time=2.70, rate_func=linear)
        self.at("person may have little", lead=0.72)
        _, sky, gauge, _, base, figure, small = lab(True, "upright", True)
        blank = outline(3.86, 2.09, MONITOR_X, -0.39, opacity=0.33)
        recall = subject_label("Morning recall", MONITOR_X, 1.46, size=35)
        self.play(FadeOut(VGroup(rail, event_rail, plot, reference, awake, event, brain, marker, trace)),
                  Transform(display, small), FadeIn(VGroup(sky, gauge, base, figure)),
                  FadeIn(blank), run_time=1.54)
        self.at("remember little by morning", lead=0.47)
        self.play(FadeIn(recall, shift=UP * 0.26), run_time=0.57)
        self.at("Matching an observed event", lead=0.43)
        wide, rail, plot, reference, awake, event, brain = observation_display()
        trace = plot.curve(lambda t: 0.12 + 0.49 / (1 + np.exp(-35 * (t - 0.60))), color=BLUE, width=13)
        marker = Dot(rail.pt(0.61, 0), radius=0.12, color=TEXT)
        self.play(FadeOut(VGroup(blank, recall, sky, gauge, base, figure)), Transform(display, wide),
                  run_time=1.05)
        self.play(FadeIn(VGroup(rail, event_rail, plot, reference, awake, event, brain, marker, trace)), run_time=0.72)
        self.at("brain recording helps", lead=0.10)
        guide = DashedLine(rail.pt(0.61, 0) + DOWN * 0.15, plot.pt(0.61, 0.49) + UP * 0.16,
                           color=TEXT, stroke_width=3, dash_length=0.09)
        self.play(Create(guide), run_time=0.75)
        self.at("what stage the person", lead=0.50)
        alignment = outline(1.31, 2.35, guide.get_x(), -0.56, BLUE, opacity=0.38)
        self.play(FadeIn(alignment), run_time=0.57)
        matched = Circle(radius=0.24, color=BLUE, stroke_width=5, fill_color=BLUE,
                         fill_opacity=0.56).move_to(plot.pt(0.61, 0.43))
        self.play(GrowFromCenter(matched), run_time=0.90)
        self.finish()


class S06MatchEvidence(SpokenScene):
    def construct(self):
        room, sky, gauge, _, base, figure, display = lab()
        plot = record_plot(bottom=-1.36, top=1.34)
        progress = ValueTracker(0.38)
        stage_live = always_redraw(lambda: steps(plot, NIGHT, end=progress.get_value()))
        head = rail_mark(plot, 0.28, BLUE)
        tag = scope_tag(size=28, color=TEXT)
        self.add(room, sky, gauge, base, figure, display, plot, stage_live, tag)
        self.at("understand a shift", lead=0.40)
        self.play(Create(head), run_time=0.65)
        self.play(head.animate.move_to(rail_mark(plot, 0.48, BLUE)),
                  progress.animate.set_value(0.52), run_time=1.60)
        self.at("check what changes", lead=0.55)
        stage_field = outline(6.29, 3.57, 1.18, -0.08, BLUE, opacity=0.33)
        self.add(stage_field)
        self.bring_to_front(plot, stage_live, head)
        self.play(FadeIn(stage_field), head.animate.move_to(rail_mark(plot, 0.61, BLUE)),
                  progress.animate.set_value(0.62), run_time=1.18)
        self.at("body behavior and experience", lead=0.19)
        body = figure.torso
        self.play(body.animate.stretch(1.075, 1, about_edge=DOWN), run_time=0.80)
        self.play(body.animate.stretch(1 / 1.075, 1, about_edge=DOWN),
                  progress.animate.set_value(0.84), run_time=1.24)
        self.at("A recording tells you", lead=0.48)
        strip = record_plot(bottom=-1.41, top=1.14, right=0.48)
        strip_trace = steps(strip, NIGHT[3:10])
        stage_label = boxed_label("Sleep stage", color=BLUE, size=29, pad=0.12, fill_opacity=0.22)
        stage_label.move_to(point(-0.50, 2.02))
        stage = strip_trace
        self.play(FadeOut(stage_live), FadeOut(stage_field), Transform(plot, strip),
                  Transform(head, rail_mark(strip, 0.61, BLUE)), run_time=0.75)
        self.play(Create(stage), run_time=0.90)
        self.play(FadeIn(stage_label), run_time=0.62)
        self.at("To study dreaming", lead=0.26)
        panel = report_panel()
        self.play(FadeIn(panel, shift=UP * 0.35), run_time=1.13)
        self.at("wake sleepers", lead=0.28)
        self.play(Transform(figure, participant("slight", True)), run_time=1.34)
        self.at("They ask what", lead=0.32)
        # The source report bubble is carried into the prediction. Put the remaining
        # stage slice below it, clear of the bubble outline and its tail.
        low = record_plot(bottom=-1.64, top=-0.20, right=0.53)
        self.play(Transform(plot, low), Transform(stage, steps(low, NIGHT[3:10])),
                  Transform(head, rail_mark(low, 0.61, BLUE)), run_time=0.75)
        self.play(FadeIn(report_bubble()), run_time=1.30)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        room, sky, gauge, _, base, figure, display = lab(False, "slight", True)
        bubble, panel, choices = report_bubble(), report_panel(), report_choices()
        low = record_plot(bottom=-1.64, top=-0.20, right=0.53)
        stage = VGroup(low, steps(low, NIGHT[3:10]), rail_mark(low, 0.61, BLUE),
                       boxed_label("Sleep stage", color=BLUE, size=29, pad=0.12, fill_opacity=0.22).move_to(point(-0.50, 2.02)))
        question = prediction_question()
        tag = scope_tag(size=28, color=TEXT)
        self.add(room, sky, gauge, base, figure, display, stage, panel, bubble, tag)
        self.at("Suppose a sleeper", lead=0.20)
        offset = point(MONITOR_X - REPORT_X, PREDICTION_REPORT_Y - REPORT_Y)
        self.play(FadeOut(stage), FadeOut(tag), run_time=1.13)
        self.at("just one image", lead=0.35)
        image = tree_image()
        self.play(GrowFromCenter(image), run_time=1.10)
        self.at("after waking", lead=0.02)
        self.play(FadeOut(panel), run_time=0.36)
        self.play(bubble.animate.shift(offset), image.animate.shift(offset), run_time=0.52)
        self.at("One team counts", lead=0.36)
        self.play(FadeIn(VGroup(choices.left_frame, choices.left_head)), run_time=0.34)
        self.at("Another team counts", lead=0.36)
        self.play(FadeIn(VGroup(choices.right_frame, choices.right_head)), run_time=0.34)
        self.at("Will both teams", lead=0.25)
        self.play(FadeIn(question[1]), run_time=0.43)
        self.at("as a dream", lead=0.03)
        self.play(FadeIn(question[0], rate_func=rate_functions.ease_in_quart),
                  bubble[-1].animate.set_fill(TEXT, opacity=0.46), run_time=1.32)
        self.bring_to_front(question[1])
        self.finish()


def prediction_world():
    room, sky, gauge, _, base, figure, display = lab(False, "slight", True)
    offset = point(MONITOR_X - REPORT_X, PREDICTION_REPORT_Y - REPORT_Y)
    choices, bubble, image = report_choices(), report_bubble().shift(offset), tree_image().shift(offset)
    bubble[-1].set_fill(TEXT, opacity=0.46)
    world = VGroup(room, sky, gauge, base, figure, display)
    return world, choices, bubble, image


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        world, choices, bubble, image = prediction_world()
        self.add(world, choices, bubble, image, prediction_question())
        self.wait(4.5)


class S09ReportResult(SpokenScene):
    def construct(self):
        world, choices, bubble, image = prediction_world()
        left, right = image.copy(), image.copy()
        self.add(world, choices, bubble, image, left, right)
        self.at("Only the team counting")
        self.play(left.animate.scale(0.65).move_to(point(-2.41, 1.03)),
                  right.animate.scale(0.65).move_to(point(1.20, 0.90)), run_time=0.92)
        self.play(left.animate.move_to(point(-2.41, -0.98)),
                  right.animate.move_to(point(1.20, -1.39)), run_time=0.80)
        self.play(right.animate.move_to(point(2.85, -1.39)), run_time=0.73)
        self.at("sleeper gave both", lead=0.23)
        original_frame = bubble[-1]
        self.play(original_frame.animate.set_fill(TEXT, opacity=0.22).set_stroke(TEXT, width=4),
                  run_time=1.25)
        self.at("What changed was the rule", lead=0.48)
        self.play(original_frame.animate.set_fill(TEXT, opacity=0.21),
                  choices.left_frame.animate.set_fill(TEXT, opacity=0.08),
                  choices.right_frame.animate.set_fill(TEXT, opacity=0.35),
                  run_time=1.12)
        self.play(FadeOut(left), FadeOut(right), FadeOut(bubble), FadeOut(image), run_time=0.84)
        self.at("researchers wake sleepers", lead=1.19)
        panel = report_panel()
        plot = record_plot(right=0.38, bottom=-1.50, top=1.46)
        self.play(swap(VGroup(choices.left_frame, choices.right_frame, choices.left_head, choices.right_head),
                       panel, 1.12), FadeIn(plot), run_time=1.12)
        tracker = rail_mark(plot, 0.04, BLUE)
        scan = ValueTracker(0.04)
        self.add(always_redraw(lambda: steps(plot, AWAKENINGS, end=scan.get_value())), tracker)
        for x in (0.24, 0.55, 0.81):
            report = outline(1.84, 0.68, 2.45, -0.88, opacity=0.22)
            self.play(tracker.animate.move_to(rail_mark(plot, x, BLUE)), scan.animate.set_value(x),
                      run_time=1.0, rate_func=linear)
            self.play(FadeIn(report), run_time=0.23)
            self.play(FadeOut(report), run_time=0.24)
        self.add(scope_tag(size=28, color=TEXT))
        self.finish()


def pain_display():
    frame = outline(1.50, 2.57, 3.00, -0.29, TEXT, opacity=0.09)
    label = subject_label("Reported pain", 2.92, 1.45, TEXT, size=29)
    level = ValueTracker(0.92)

    def fill():
        h = 2.32 * level.get_value()
        return box(1.20, h, 3.00, -1.45 + h / 2, TEXT, radius=0.08)

    return frame, label, level, always_redraw(fill)


class S10Hypnosis(SpokenScene):
    def construct(self):
        room, sky, gauge, light, base, figure, display = lab(False, "slight", True)
        self.add(room, sky, gauge, base, figure, display)
        self.at("Attention also changes")
        self.play(Transform(sky, window(True)), light.animate.set_value(0.83),
                  Transform(base, bed(True)), Transform(figure, participant("upright", True)), run_time=2.72)
        self.at("In hypnosis", lead=0.42)
        card = outline(4.45, 2.16, MONITOR_X, 0.16, opacity=0.34)
        focus = subject_label("Focus", MONITOR_X, 0.16, size=42)
        self.play(FadeOut(VGroup(sky, gauge)), DrawBorderThenFill(card), run_time=1.57)
        self.at("focuses closely", lead=0.22)
        self.play(FadeIn(focus), run_time=0.68)
        self.at("responsive to suggestion", lead=0.58)
        suggestion = fit_text("Pain relief\nsuggestion", max_w=2.68, size=32,
                              min_size=28).move_to(point(-0.42, 0.44))
        self.play(FadeOut(focus), run_time=0.27)
        self.play(Transform(card, outline(3.06, 1.83, -0.42, 0.44)), run_time=0.68)
        self.play(FadeIn(suggestion), run_time=0.66)
        self.at("controlled experiments", lead=0.46)
        frame, label, level, fill = pain_display()
        tag = scope_tag(size=28, color=TEXT)
        study = subject_label("In the experiment", MONITOR_X, 1.98, size=30)
        self.play(Create(frame), FadeIn(study), run_time=0.72)
        self.add(fill, label, tag)
        self.at("suggestions eased induced pain", lead=0.26)
        self.play(level.animate.set_value(0.30), run_time=2.14)
        self.at("respond readily", lead=0.20)
        readily = subject_label("More responsive", -0.42, -1.10, size=28)
        less = subject_label("Less responsive", -0.42, -1.10, size=28)
        self.play(FadeIn(readily), run_time=0.56)
        self.wait(0.55)
        self.play(FadeOut(readily), level.animate.set_value(0.92), run_time=0.55)
        self.play(FadeIn(less), run_time=0.44)
        self.play(level.animate.set_value(0.69), run_time=0.84)
        self.at("does not prove chronic", lead=0.30)
        self.play(FadeOut(VGroup(study, frame, label, fill, tag, less, suggestion, card)), run_time=0.95)
        limit = subject_label("Chronic pain relief?", MONITOR_X, 0.82, size=36)
        unknown = outline(3.05, 1.02, MONITOR_X, -0.41)
        self.play(FadeIn(limit), Create(unknown), run_time=0.85)
        self.finish()


def breath_view():
    # Magnify the same participant's head and shoulders, then isolate the moving chest.
    model = participant("upright", True)
    close = VGroup(model.torso, model[3], model[4], model[5])
    close.set_height(3.17).move_to(point(MONITOR_X, -0.31))
    chest = Ellipse(width=1.16, height=0.90, stroke_color=TEAL, stroke_width=5,
                    fill_color=TEAL, fill_opacity=0.45).rotate(-0.94)
    chest.move_to(model.torso.get_center() + point(0.14, 0.13))
    return VGroup(close, chest)


class S11MindfulnessAndReturn(SpokenScene):
    def construct(self):
        room, sky, gauge, _, base, figure, display = lab(True, "upright", True)
        breath = breath_view()
        label = subject_label("Breath sensation", MONITOR_X, 1.81, TEAL, 35)
        self.add(room, sky, gauge, base, figure, display)
        self.at("Mindfulness meditation")
        self.play(GrowFromCenter(breath), run_time=1.37)
        self.at("trains attention", lead=0.21)
        self.play(breath[1].animate.scale(1.23, about_edge=DL).set_fill(TEAL, opacity=0.91),
                  figure.torso.animate.stretch(1.08, 1, about_edge=DOWN), run_time=1.55)
        self.at("present sensations", lead=0.35)
        breath_field = outline(5.44, 4.20, MONITOR_X, 0.08, TEAL, opacity=0.33)
        self.add(breath_field)
        self.bring_to_front(breath)
        self.play(FadeIn(breath_field),
                  breath[1].animate.scale(1 / 1.23, about_edge=DL).set_fill(TEAL, opacity=0.45),
                  figure.torso.animate.stretch(1 / 1.08, 1, about_edge=DOWN), run_time=1.23)
        self.at("such as breathing", lead=0.25)
        self.play(FadeIn(label), breath[1].animate.scale(1.22, about_edge=DL).set_fill(TEAL, opacity=0.91), run_time=1.31)
        self.at("In studies of mindfulness", lead=0.35)
        groups = TwoPanel("Mindfulness group", "Comparison group", colors=(TEXT, TEXT),
                          top=1.62, bottom=-1.87, width=6.42, gap=0.22, size=28).shift(RIGHT * MONITOR_X)
        self.play(FadeOut(label), FadeOut(breath), FadeOut(breath_field), run_time=0.62)
        for frame in (groups.left_frame, groups.right_frame):
            frame.set_fill(TEXT, opacity=0.23)
        self.play(FadeIn(VGroup(groups.left_frame, groups.left_head)), run_time=0.75)
        self.at("the comparison group matters", lead=0.50)
        self.play(FadeIn(VGroup(groups.right_frame, groups.right_head)), run_time=0.45)
        self.at("judging changes in symptoms", lead=0.38)
        reports = VGroup()
        bars = VGroup()
        # Equal schematic changes show why the comparison group's report matters.
        for side in ("left", "right"):
            x = groups.area(side)[0][0] + MONITOR_X
            reports.add(outline(2.82, 1.57, x, -0.63),
                        subject_label("Symptom report", x, -0.19, size=24),
                        outline(2.08, 0.38, x, -0.89))
            bars.add(box(1.48, 0.24, x - 0.23, -0.89, TEXT, radius=0.10))
        change_tag = scope_tag("Schematic change", size=28, color=TEXT)
        self.play(FadeIn(reports), FadeIn(change_tag), run_time=0.40)
        self.play(*(GrowFromEdge(bar, LEFT) for bar in bars), run_time=0.97)
        plot = record_plot()
        tag = scope_tag(size=28, color=TEXT)
        slice_view = VGroup(plot, steps(plot, NIGHT[2:10]),
                            subject_label("Sleep stage", MONITOR_X, 1.91, BLUE), tag)
        self.at("checking sleep", lead=0.60)
        self.play(swap(VGroup(groups, reports, bars, change_tag), slice_view, 1.13), run_time=1.13)
        report = report_panel()
        report.move_to(point(MONITOR_X, -0.15))
        self.at("a dream report", lead=0.46)
        self.play(swap(slice_view, report, 0.92), run_time=0.92)
        self.at("focused attention", lead=0.13)
        self.play(swap(report, VGroup(breath, label), 1.03), run_time=1.03)
        self.at("what the evidence actually measures", lead=0.29)
        self.play(breath[1].animate.scale(1 / 1.22, about_edge=DL), run_time=1.68)
        self.finish()


class S12End(EndCard):
    LINE = "Ask what the evidence actually measures\nbefore naming a shift in awareness."
