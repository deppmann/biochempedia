"""Chapter 2 of Forgetting, Reconstruction and Eyewitness Memory."""
from bp_parts import *

# COLOR MAP: TEAL = memory traces, GOLD = recall and certainty, RED = contamination,
# PURPLE = fixed viewing conditions, BLUE = investigative procedures and data.
PURPLE = "#A888E0"
LESSON_TITLE = "Forgetting, Reconstruction and Eyewitness Memory"
FILM_TITLE = "Protecting Memory Like Trace Evidence"
PREDICT_QUESTION = "Which officer should run it?"
SPEED_MEANS = (
    ("smashed", 40.8),
    ("collided", 39.3),
    ("bumped", 38.1),
    ("hit", 34.0),
    ("contacted", 31.8),
)


def xy(x, y):
    return np.array([x, y, 0.0])


def tray(width, height, color, x=0, y=0, fill=0.18):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.18,
        stroke_color=color, stroke_width=2.5, fill_color=color, fill_opacity=fill,
    ).move_to(xy(x, y))


def bench():
    """The gold edge and blue evidence mount share one work surface."""
    return tray(12.5, 0.48, GOLD, y=-2.63, fill=0.35)


def trace(x, y, scale=1):
    tile = tray(2.2, 1.55, TEAL, fill=0.34)
    pieces = VGroup(
        Polygon(xy(-0.64, -0.35), xy(-0.64, 0.38), xy(-0.1, 0.38), xy(0.06, -0.03),
                fill_color=TEAL, fill_opacity=0.91, stroke_width=0),
        Polygon(xy(0.07, -0.21), xy(-0.02, -0.4), xy(0.63, -0.4), xy(0.63, 0.38),
                xy(0.08, 0.38), xy(0.26, -0.03),
                fill_color=TEAL, fill_opacity=0.64, stroke_width=0),
    )
    return VGroup(tile, pieces).scale(scale).move_to(xy(x, y))


def evidence_mount():
    return VGroup(
        tray(4.55, 4.65, BLUE, -3.65, 0.06, 0.25),
        tray(3.05, 2.28, BLUE, -3.65, 0.06, 0.2),
    )


def report_board():
    board = tray(7.1, 4.65, BLUE, 2.52, 0.06, 0.29)
    track = tray(5.8, 0.99, BLUE, 2.52, -0.26, 0.16)
    report = T("2014 report", 31).move_to(xy(2.52, 1.82))
    period = T("US since 1989", 28).move_to(xy(2.52, 1.22))
    total = T(">300 DNA exonerations", 34, BLUE).move_to(xy(2.52, 0.61))
    risk = VGroup(
        tray(6.30, 0.84, RED, 2.52, -1.33, 0.52),
        T("mistaken eyewitness identification", 28, TEXT).move_to(xy(2.52, -1.33)),
    )
    # The report gives "almost three-quarters", so the coral portion is schematic.
    portion = RoundedRectangle(
        width=5.5 * 0.74, height=0.71, corner_radius=0.1,
        stroke_width=0, fill_color=RED, fill_opacity=0.95,
    ).move_to(xy(2.52 - 5.5 / 2 + 5.5 * 0.74 / 2, -0.26))
    denominator = RoundedRectangle(
        width=5.5, height=0.71, corner_radius=0.1,
        stroke_width=0, fill_color=BLUE, fill_opacity=0.68,
    ).move_to(xy(2.52, -0.26))
    return board, track, report, period, total, risk, portion, denominator


def lock(color=PURPLE):
    body = tray(1.62, 1.18, color, y=-0.28, fill=0.65)
    shackle = Arc(radius=0.52, start_angle=0, angle=PI, arc_center=xy(0, 0.29),
                  color=color, stroke_width=8)
    key = VGroup(Dot(xy(0, -0.16), radius=0.092, color=BG),
                 Line(xy(0, -0.19), xy(0, -0.48), color=BG, stroke_width=5))
    return VGroup(shackle, body, key)


def condition_icons():
    lamp = VGroup(
        VMobject(color=PURPLE, stroke_width=5).set_points_as_corners(
            [xy(-0.42, -0.41), xy(-0.42, 0.4), xy(0.19, 0.4), xy(0.32, 0.21)]),
        Polygon(xy(0.19, 0.17), xy(0.44, 0.17), xy(0.58, -0.38), xy(0.05, -0.38),
                fill_color=PURPLE, fill_opacity=0.25, stroke_width=0),
    )
    distance = VGroup(
        Dot(xy(-0.52, 0), radius=0.12, color=PURPLE), Dot(xy(0.52, 0), radius=0.12, color=PURPLE),
        DashedLine(xy(-0.33, 0), xy(0.33, 0), dash_length=0.10, color=PURPLE, stroke_width=4),
    )
    eye = VGroup(
        ArcBetweenPoints(xy(-0.58, 0), xy(0.58, 0), angle=-1.18, color=PURPLE, stroke_width=4),
        ArcBetweenPoints(xy(-0.58, 0), xy(0.58, 0), angle=1.18, color=PURPLE, stroke_width=4),
        Dot(ORIGIN, radius=0.13, color=PURPLE),
    )
    stress = VMobject(color=PURPLE, stroke_width=5).set_points_as_corners(
        [xy(-0.58, -0.03), xy(-0.29, -0.03), xy(-0.16, 0.24), xy(0.04, -0.35),
         xy(0.22, 0.38), xy(0.37, -0.03), xy(0.62, -0.03)]
    )
    centers = (xy(-4.72, 1.04), xy(-1.91, 1.04), xy(-4.72, -0.43), xy(-1.91, -0.43))
    icons = (lamp, distance, eye, stress)
    return [
        VGroup(tray(2.50, 1.37, PURPLE, p[0], p[1] - 0.10, 0.35),
               icon.scale(0.85).move_to(p + UP * 0.18),
               T(name, 28, TEXT).move_to(p + DOWN * 0.46))
        for icon, name, p in zip(icons, ("dim light", "distance", "brief glance", "stress"), centers)
    ]


def slider(name, y, offset):
    center = xy(4.10, y)
    rail = Line(center + LEFT * 1.05, center + RIGHT * 1.05, color=BLUE, stroke_width=6)
    knob = RoundedRectangle(
        width=0.38, height=0.52, corner_radius=0.09,
        fill_color=BLUE, fill_opacity=1, stroke_width=0,
    ).move_to(center)
    label = T(name, 28, BLUE).move_to(xy(1.96, y))
    return VGroup(rail, knob, label), knob, center + RIGHT * offset


def crash_clip(x=0, y=0, width=5.5, height=3.2):
    screen = tray(width, height, BLUE, fill=0.24)
    cars = VGroup()
    for direction in (-1, 1):
        car = VGroup(
            tray(1.12, 0.45, BLUE, fill=0.55),
            Circle(radius=0.13, stroke_width=2, stroke_color=BLUE, fill_color=BG, fill_opacity=1)
            .move_to(xy(-0.34, -0.25)),
            Circle(radius=0.13, stroke_width=2, stroke_color=BLUE, fill_color=BG, fill_opacity=1)
            .move_to(xy(0.34, -0.25)),
        ).shift(RIGHT * direction * 1.24)
        cars.add(car)
    g = VGroup(screen, cars)
    fit(cars, max_w=width * 0.81, max_h=height * 0.57)
    return g.move_to(xy(x, y)), cars


def speed_chart():
    """The left edge, scale and row positions are shared by both chart scenes."""
    axes = Plot(
        box=(-3.40, 4.42, -2.22, 2.35), xr=(0, 45), yr=(0, 5),
        xticks=(0, 10, 20, 30, 40), size=28, color=GREY,
    )
    frame = tray(12.42, 5.34, BLUE, y=-0.14, fill=0.24)
    heading = T("computed: Loftus & Palmer 1974", 35).move_to(xy(-0.56, 3.08))
    unit = T("mph", 28).move_to(xy(4.76, -2.01))
    bars, values, names = VGroup(), VGroup(), VGroup()
    for i, (verb, value) in enumerate(SPEED_MEANS):
        y = 1.92 - 0.85 * i
        end = axes.pt(value, 0)[0]
        bars.add(Rectangle(
            width=end - axes.x0, height=0.57, stroke_width=0, fill_color=BLUE, fill_opacity=0.86,
        ).move_to(xy((end + axes.x0) / 2, y)))
        names.add(T(verb, 30).move_to(xy(-3.72, y), aligned_edge=RIGHT))
        values.add(M(f"{value:.1f}", 29).move_to(xy(end + 0.20, y), aligned_edge=LEFT))
    return VGroup(frame, heading, axes, unit), names, bars, values


def shield(x=0, y=0.05, scale=1, filled=0):
    """Four adjoining pieces fit around the same memory tile."""
    regions = (
        [(-2.05, 1.47), (-0.09, 1.95), (-0.09, 1.03), (-1.16, 0.75), (-2.05, 0.75)],
        [(0.09, 1.95), (2.05, 1.47), (2.05, 0.75), (1.16, 0.75), (0.09, 1.03)],
        [(2.05, 0.55), (1.89, -0.68), (1.38, -1.45), (0.09, -2.17),
         (0.09, -1.15), (0.78, -0.76), (1.08, -0.28), (1.19, 0.55)],
        [(-2.05, 0.55), (-1.19, 0.55), (-1.08, -0.28), (-0.78, -0.76),
         (-0.09, -1.15), (-0.09, -2.17), (-1.38, -1.45), (-1.89, -0.68)],
    )
    slots = VGroup(*[
        Polygon(*[xy(px * scale, py * scale) + xy(x, y) for px, py in points],
                stroke_color=BLUE, stroke_width=2.9,
                fill_color=BLUE, fill_opacity=0.82 if i < filled else 0.17)
        for i, points in enumerate(regions)
    ])
    tile = trace(x, y + 0.11 * scale, 0.78 * scale)
    return VGroup(slots, tile), slots


def shield_status(filled):
    return shield(0, -2.70, 0.43, filled)


def safeguards_heading():
    return T("Four safeguards", 35, BLUE).move_to(xy(0, 2.75))


def fixed_conditions():
    plate = tray(3.76, 4.33, PURPLE, -4.16, 0.04, 0.30)
    heading = T("estimator variables", 28, PURPLE).move_to(xy(-4.16, 1.65))
    padlock = lock().scale(1.28).move_to(xy(-4.16, -0.04))
    return plate, heading, padlock


def silhouette(color=BLUE, style=0, officer=False):
    head = Circle(radius=0.29, color=color, fill_color=color,
                  fill_opacity=0.62, stroke_width=2).move_to(xy(0, 0.20))
    shoulders = Polygon(xy(-0.55, -0.52), xy(-0.49, -0.27), xy(-0.23, -0.12), xy(0.23, -0.12),
                        xy(0.49, -0.27), xy(0.55, -0.52),
                        stroke_color=color, fill_color=color, fill_opacity=0.48, stroke_width=2)
    if officer:
        hair = VGroup(
            Polygon(xy(-0.34, 0.34), xy(-0.29, 0.60), xy(0.29, 0.60), xy(0.34, 0.34),
                    fill_color=color, fill_opacity=0.80, stroke_width=0),
            Line(xy(-0.38, 0.34), xy(0.38, 0.34), color=color, stroke_width=4),
        )
    else:
        hair = Arc(radius=0.275, start_angle=0.25 + style * 0.07, angle=2.43,
                   arc_center=xy(0, 0.20), color=color, stroke_width=5)
    return VGroup(shoulders, head, hair)


def lineup():
    panel = tray(5.56, 3.72, BLUE, y=0.29, fill=0.30)
    photos = VGroup()
    for i in range(6):
        pos = xy((i % 3 - 1) * 1.73, 1.15 if i < 3 else -0.57)
        photo = tray(1.46, 1.49, BLUE, fill=0.22).move_to(pos)
        portrait = silhouette(style=i % 4).move_to(pos)
        photos.add(VGroup(photo, portrait))
    return VGroup(panel, photos), panel, photos


def officer(x, letter, knows):
    figure = silhouette(color=GREY, officer=True).scale(1.38).move_to(xy(x, 0.65))
    folder = VGroup(tray(1.20, 0.58, GREY, x, -0.49, 0.30),
                    tray(0.47, 0.14, GREY, x - 0.29, -0.12, 0.54))
    plate = tray(2.85, 3.73, BLUE, x, 0.29, 0.17)
    name = T(f"Officer {letter}", 29).move_to(xy(x, 1.81))
    text = T(knows, 28).move_to(xy(x, -1.08))
    return VGroup(plate, figure, folder, name, text)


def prediction():
    photo_lineup, _, _ = lineup()
    protection, _ = shield_status(2)
    a = officer(-4.58, "A", "knows suspect")
    b = officer(4.58, "B", "does not know")
    q = question_card(PREDICT_QUESTION, y=3.03, size=42).move_to(xy(0, 3.03))
    return photo_lineup, protection, a, b, q


def instruction_card():
    panel = tray(8.75, 4.20, BLUE, y=0.63, fill=0.27)
    title = T("Unbiased instructions", 36, BLUE).move_to(xy(0, 2.36))
    instruction = T("Culprit may be absent", 41).move_to(xy(0, 1.37))
    # Two possible paths reach the same investigation.
    paths = VGroup(*[
        VMobject(color=BLUE, stroke_width=5).set_points_as_corners(
            [xy(0, 0.80), xy(sign * 1.7, 0.26), xy(sign * 1.7, -0.10), xy(0, -0.65)])
        for sign in (-1, 1)
    ])
    result = T("Investigation continues either way", 34).move_to(xy(0, -1.10))
    return panel, title, instruction, paths, result


def taste_test():
    plate = tray(8.65, 3.65, BLUE, y=0.40, fill=0.24)
    server = silhouette(color=BLUE).scale(2.23).move_to(xy(-2.47, 0.50))
    cups = VGroup()
    for x in (0.85, 2.50):
        cup = Polygon(xy(-0.54, 0.63), xy(0.54, 0.63), xy(0.39, -0.68), xy(-0.39, -0.68),
                      stroke_color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=0.44)
        cups.add(cup.move_to(xy(x, 0.59)))
    caption_text = T("Brand hidden from server", 33).move_to(xy(0, -0.98))
    return plate, server, cups, caption_text


def video_camera(x, y):
    return VGroup(
        tray(1.48, 0.93, BLUE, x - 0.26, y, 0.47),
        Polygon(xy(x + 0.49, y + 0.23), xy(x + 1.05, y + 0.45),
                xy(x + 1.05, y - 0.45), xy(x + 0.49, y - 0.23),
                stroke_color=BLUE, stroke_width=3, fill_color=BLUE, fill_opacity=0.57),
    )


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        mount = evidence_mount()
        memory = trace(0.35, -1.16)
        board, track, report, period, total, risk, portion, denominator = report_board()
        self.add(bench(), mount, memory)
        self.at("rebuilds events")
        fragments = memory[1]
        fragments[0].shift(LEFT * 0.19 + UP * 0.19)
        fragments[1].shift(RIGHT * 0.19 + DOWN * 0.19)
        self.play(fragments[0].animate.shift(RIGHT * 0.19 + DOWN * 0.19),
                  fragments[1].animate.shift(LEFT * 0.19 + UP * 0.19), run_time=2.5)
        self.at("untouched video", lead=0.40)
        q = question_card("How can investigators\nprotect memory?", color=GOLD, size=43,
                          max_w=6.65).move_to(xy(2.52, 0.42))
        self.play(memory.animate.move_to(mount.get_center()), run_time=1.40)
        self.play(FadeIn(q), run_time=0.75)
        self.at("how can investigators")
        self.play(mount[1].animate.set_fill(BLUE, 0.42), run_time=1.25)
        self.at("a 2014 report", lead=0.75)
        self.play(swap(q, board, run_time=0.95))
        self.play(FadeIn(report), run_time=0.4)
        self.at("united states cases")
        self.play(FadeIn(period), GrowFromEdge(track, LEFT), run_time=1.50)
        self.at("d n a testing")
        self.play(GrowFromEdge(denominator, LEFT), run_time=2.5)
        self.play(FadeIn(total), run_time=0.6)
        self.at("almost three", lead=0.15)
        self.play(GrowFromEdge(portion, LEFT), FadeIn(scope_tag(size=28, color=TEXT)), run_time=0.95)
        self.at("a mistaken eyewitness")
        self.play(FadeIn(risk), run_time=0.65)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = FILM_TITLE

    def construct(self):
        title = T(self.TITLE.replace(" Like ", "\nLike "), 52, font=TITLE_FONT, line_spacing=1.08)
        title.move_to(xy(2.52, 0.36))
        rule = Line(xy(1.06, -0.92), xy(3.98, -0.92), color=GOLD, stroke_width=4)
        self.add(bench(), evidence_mount(), trace(-3.65, 0.06), tray(7.1, 4.65, BLUE, 2.52, 0.06, 0.19))
        self.play(FadeIn(title), GrowFromCenter(rule), run_time=0.43)
        self.wait(self.narration_s - self.elapsed())


class S02EstimatorVsSystem(SpokenScene):
    def construct(self):
        panels = TwoPanel("estimator variables", "system variables", colors=(PURPLE, BLUE),
                          top=2.52, bottom=-2.18, width=12.5, gap=0.46)
        panels.left_frame.set_fill(PURPLE, 0.26)
        panels.right_frame.set_fill(BLUE, 0.23)
        split = DashedLine(xy(0, -2.14), xy(0, 2.52), color=GREY, dash_length=0.13)
        end = T("event ends", 29).move_to(xy(0, 3.01))
        mount = evidence_mount()
        memory = trace(-3.65, 0.06)
        self.add(bench(), mount, memory)
        self.at("split eyewitness")
        self.play(ReplacementTransform(mount[0], panels.left_frame),
                  FadeOut(mount[1]), Create(split), run_time=1.5)
        self.play(FadeIn(end), FadeIn(panels.right_frame), run_time=0.7)
        self.at("event conditions")
        padlock = lock().scale(0.81).move_to(xy(-3.24, 0.96))
        self.play(memory.animate.scale(0.52).move_to(xy(-3.24, -1.73)),
                  GrowFromCenter(padlock), run_time=2.0)
        self.at("estimator variables")
        self.play(FadeIn(panels.left_head), run_time=0.6)
        self.at("examples include")
        self.play(FadeOut(padlock), run_time=0.42)
        icons = condition_icons()
        for cue, icon in zip(("dim streetlights", "distance", "brief glance", "high stress"), icons):
            self.at(cue, lead=0.30)
            self.play(GrowFromCenter(icon[0]), FadeIn(icon[1]), run_time=0.40)
            self.play(FadeIn(icon[2]), run_time=0.32)
        self.at("procedures investigators", lead=0.35)
        self.play(FadeOut(VGroup(*icons)), run_time=0.35)
        self.play(memory.animate.move_to(xy(3.24, -1.73)), run_time=1.40)
        self.at("system variables")
        self.play(FadeIn(panels.right_head), run_time=0.55)
        for cue, name, y, offset in (
            ("interview wording", "wording", 1.18, 0.66),
            ("lineup setup", "lineup", 0.20, -0.58),
            ("and feedback", "feedback", -0.78, 0.34),
        ):
            self.at(cue, lead=0.35)
            row, knob, stop = slider(name, y, offset)
            self.play(FadeIn(row), run_time=0.30)
            self.play(knob.animate.move_to(stop), run_time=0.42)
        self.finish()


class S03WordingData(SpokenScene):
    def construct(self):
        chart, names, bars, values = speed_chart()
        wording, knob, stop = slider("wording", 1.18, 0.66)
        knob.move_to(stop)
        study = tray(12.42, 4.88, BLUE, y=0.09, fill=0.24)
        clip, cars = crash_clip(-2.18, 0.0, 5.65, 3.3)
        study_label = T("45 students", 32).move_to(xy(-2.18, -2.02))
        self.add(study, wording)
        self.at("loftus and palmer")
        self.play(FadeIn(clip), run_time=1.15)
        self.at("speed questions verb")
        self.play(knob.animate.shift(LEFT * 1.22), run_time=1.4)
        self.at("students watched")
        self.play(FadeIn(study_label), run_time=0.45)
        self.at("crash clips")
        self.play(cars[0].animate.shift(RIGHT * 0.65), cars[1].animate.shift(LEFT * 0.65),
                  run_time=0.75)
        self.play(FadeOut(VGroup(study, wording, clip, study_label)), run_time=0.35)
        self.play(FadeIn(chart), run_time=0.65)
        self.at("smashed averaged")
        bars[0].set_fill(GOLD)
        self.play(FadeIn(names[0]), GrowFromEdge(bars[0], LEFT), run_time=0.55)
        self.at("40 .8 miles")
        self.play(FadeIn(values[0]), run_time=0.40)
        for i in range(1, 4):
            self.play(GrowFromEdge(bars[i], LEFT), FadeIn(names[i]), FadeIn(values[i]), run_time=0.58)
        self.at("contacted averaged")
        bars[4].set_fill(GOLD)
        self.play(FadeIn(names[4]), GrowFromEdge(bars[4], LEFT), run_time=0.57)
        self.at("31 .8", lead=0.15)
        self.play(FadeIn(values[4]), run_time=0.40)
        self.at("subtract", lead=0.78)
        self.play(FadeOut(VGroup(*list(chart)[1:], names, bars, values)), run_time=0.64)
        lhs = M("40.8", 58, GOLD).move_to(xy(-3.83, 0.06))
        sub = M("− 31.8", 58, GOLD).move_to(xy(-0.84, 0.06))
        result = M(f"= {SPEED_MEANS[0][1] - SPEED_MEANS[-1][1]:.1f} mph", 56, BLUE).move_to(xy(3.37, 0.06))
        self.at("31 .8 from", lead=0.2)
        self.play(FadeIn(sub), run_time=0.65)
        self.at("from 40")
        self.play(FadeIn(lhs), run_time=0.70)
        self.at("that leaves 9")
        result_plate = tray(4.72, 1.35, BLUE, 3.37, 0.06, 0.23)
        self.play(GrowFromCenter(result_plate), run_time=0.52)
        self.play(FadeIn(result), run_time=0.55)
        self.at("9 miles per hour", lead=-1.52)
        self.play(FadeOut(VGroup(lhs, sub, result_plate, result)), run_time=0.22)
        self.play(FadeIn(VGroup(*list(chart)[1:], names, bars, values)), run_time=0.33)
        self.finish()


class S04GuidingIdea(SpokenScene):
    def construct(self):
        chart, names, bars, values = speed_chart()
        bars[0].set_fill(GOLD)
        bars[4].set_fill(GOLD)
        chart_all = VGroup(chart, names, bars, values)
        assumption = T("Assuming no verb effect", 31).move_to(xy(-3.30, -3.09))
        p_value = M("Overall p < 0.005", 31, GOLD).move_to(xy(3.58, -3.09))
        self.add(chart_all)
        self.at("suppose the verb")
        self.play(FadeIn(assumption), run_time=0.80)
        self.at("overall differences")
        self.play(LaggedStart(*[
            bar.animate.set_fill(BLUE, opacity=0.98) for bar in bars
        ], lag_ratio=0.30), run_time=2.20)
        self.at("under half a percent")
        self.play(FadeIn(p_value), run_time=0.65)
        self.at("investigators cannot change", lead=0.45)
        plate, heading, padlock = fixed_conditions()
        protection, slots = shield()
        self.play(FadeOut(VGroup(chart_all, assumption, p_value)), run_time=0.4)
        self.play(FadeIn(bench()), FadeIn(plate), run_time=0.65)
        self.play(GrowFromCenter(padlock), run_time=0.74)
        self.at("past viewing conditions")
        self.play(FadeIn(heading), run_time=0.60)
        self.at("fair procedures", lead=0.55)
        self.play(FadeIn(protection[1]), run_time=0.64)
        self.at("protect eyewitness memory")
        self.play(FadeIn(slots[0], shift=DR * 0.23), FadeIn(slots[1], shift=DL * 0.23), run_time=1.46)
        self.at("research guidelines")
        self.play(FadeIn(slots[2], shift=UL * 0.25), FadeIn(slots[3], shift=UR * 0.25), run_time=1.26)
        self.at("four lineup safeguards")
        self.play(FadeIn(safeguards_heading()), run_time=0.60)
        self.finish()


class S05FillersAndInstructions(SpokenScene):
    def construct(self):
        protection, slots = shield()
        _, panel, photos = lineup()
        background = VGroup(bench(), *fixed_conditions(), safeguards_heading())
        fillers = T("Fair fillers", 38, BLUE).move_to(xy(0, 2.84))
        self.add(background, protection)
        self.at("first use fair", lead=0)
        self.play(FadeOut(background), protection.animate.scale(0.43, about_point=xy(0, 0.05))
                  .shift(DOWN * 2.75), run_time=0.64)
        self.play(slots[0].animate.set_fill(BLUE, 0.82), Create(panel), run_time=0.6)
        self.play(FadeIn(fillers), run_time=0.36)
        self.at("place the suspect")
        self.play(FadeIn(photos[1]), run_time=0.66)
        self.at("five non")
        self.play(LaggedStart(*[FadeIn(photos[i]) for i in (0, 2, 3, 4, 5)],
                              lag_ratio=0.44), run_time=2.62)
        one = M("1", 42, BLUE).move_to(xy(3.43, 1.15))
        five = M("+ 5", 42, BLUE).move_to(xy(4.23, 1.15))
        six = M("= 6 photos", 38, BLUE).move_to(xy(4.65, 0.25))
        self.at("one suspect plus")
        self.play(FadeIn(one), photos[1][0].animate.set_fill(BLUE, 0.55), run_time=0.66)
        self.at("five matched fillers")
        self.play(FadeIn(five), *[photos[i][0].animate.set_fill(BLUE, 0.55) for i in (0, 2, 3, 4, 5)],
                  run_time=0.8)
        self.at("six photos")
        self.play(FadeIn(six), panel.animate.set_fill(BLUE, 0.44), run_time=0.66)
        self.at("keep the suspect")
        self.play(*[photo[0].animate.set_fill(BLUE, 0.22) for photo in photos], run_time=1.18)
        self.at("second give", lead=0.55)
        card, title, instruction, paths, result = instruction_card()
        self.play(FadeOut(VGroup(panel, photos, fillers, one, five, six)), run_time=0.45)
        self.play(slots[1].animate.set_fill(BLUE, 0.82), FadeIn(card), run_time=0.65)
        self.play(FadeIn(title), run_time=0.46)
        self.at("the culprit may")
        self.play(FadeIn(instruction), run_time=0.50)
        self.at("may not be present")
        self.play(LaggedStart(*[Create(path) for path in paths], lag_ratio=0.45), run_time=1.54)
        self.at("investigation continues")
        self.play(FadeIn(result), run_time=0.74)
        self.finish()


class S06PredictBlind(SpokenScene):
    def construct(self):
        photo_lineup, protection, a, b, question = prediction()
        self.add(protection, photo_lineup)
        self.at("test a third safeguard")
        self.play(protection[0][2].animate.set_stroke(BLUE, width=4.5), run_time=0.95)
        self.at("the lineup already")
        self.play(photo_lineup[0].animate.set_fill(BLUE, 0.47), run_time=1.16)
        self.at("fair fillers")
        self.play(photo_lineup[0].animate.set_fill(BLUE, 0.30), run_time=1.25)
        self.at("unbiased instructions")
        self.play(LaggedStart(*[FadeIn(mob) for mob in list(a)[:4]], lag_ratio=0.24), run_time=1.7)
        self.at("a knows which")
        self.play(FadeIn(a[4]), run_time=0.6)
        self.at("while officer b", lead=1.05)
        self.play(LaggedStart(*[FadeIn(mob) for mob in list(b)[:4]], lag_ratio=0.28), run_time=1.35)
        self.play(FadeIn(b[4]), run_time=0.65)
        self.at("both promise")
        self.play(a[2].animate.set_color(TEXT), b[2].animate.set_color(TEXT), run_time=1.5)
        self.at("does it matter")
        self.play(FadeIn(question), run_time=0.62)
        self.at("who runs the lineup", lead=-0.67)
        self.play(*[choice[0].animate.set_fill(BLUE, 0.54) for choice in (a, b)],
                  protection[0][2].animate.set_stroke(BLUE, width=2.9), run_time=1.30, rate_func=linear)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        photo_lineup, protection, a, b, question = prediction()
        a[2].set_color(TEXT)
        b[2].set_color(TEXT)
        for choice in (a, b):
            choice[0].set_fill(BLUE, 0.54)
        self.add(photo_lineup, protection, a, b, question)
        self.wait(4.5)


class S08RevealDoubleBlind(SpokenScene):
    def construct(self):
        photo_lineup, protection, a, b, question = prediction()
        slots = protection[0]
        a[2].set_color(TEXT)
        b[2].set_color(TEXT)
        for choice in (a, b):
            choice[0].set_fill(BLUE, 0.54)
        self.add(photo_lineup, protection, a, b, question)
        self.at("yes")
        self.play(FadeOut(question), a[0].animate.set_fill(BLUE, 0.17),
                  b[0].animate.set_fill(BLUE, 0.66), b[1].animate.set_color(BLUE),
                  run_time=0.90, rate_func=linear)
        self.at("an officer who knows")
        self.play(a[0].animate.set_fill(BLUE, 0.06), a[1].animate.set_color(GREY),
                  a[2].animate.set_color(RED), run_time=1.65)
        self.at("steer the pick")
        blocker = Line(xy(-2.85, -1.25), xy(-2.85, 0.45), color=BLUE, stroke_width=6)
        # The ripples emerge into the gap beside Officer A and stop short of the blocker.
        cues = VGroup(*[
            Arc(radius=radius, start_angle=-1.14, angle=2.28, color=RED, stroke_width=4)
            .stretch_to_fit_width(0.065).move_to(xy(-3.08 + i * 0.057, -0.39))
            for i, radius in enumerate((0.27, 0.37, 0.48))
        ])
        cue_label = T("nods, pauses", 28, RED).move_to(xy(-4.58, -2.63))
        self.play(Create(blocker), FadeIn(cue_label), run_time=0.62)
        self.play(LaggedStart(*[Create(cue) for cue in cues], lag_ratio=0.40), run_time=0.82)
        self.at("nods or pauses")
        self.play(cues.animate.shift(RIGHT * 0.02),
                  photo_lineup[0].animate.set_fill(BLUE, 0.49), run_time=1.40)
        self.at("neither witness nor officer")
        witness = T("Witness", 30, BLUE).move_to(xy(-4.58, 2.83))
        blind = T("Suspect unknown to both", 35).move_to(xy(0, 3.02))
        self.play(FadeOut(VGroup(a, cues, cue_label, blocker)), run_time=0.54)
        figure = silhouette(color=BLUE).scale(1.52).move_to(xy(-4.58, 0.83))
        witness.move_to(xy(-4.58, -0.69))
        self.play(FadeIn(figure), FadeIn(witness), photo_lineup[0].animate.set_fill(BLUE, 0.30), run_time=0.74)
        self.at("knows which photo")
        self.play(FadeIn(blind), run_time=0.67)
        self.at("makes it double")
        double_blind = T("Double-blind", 38, BLUE).move_to(xy(0, 3.02))
        self.play(swap(blind, double_blind), slots[2].animate.set_fill(BLUE, 0.82), run_time=0.75)
        self.at("like a server", lead=0.15)
        plate, server, cups, brand = taste_test()
        self.play(FadeOut(VGroup(b, witness, double_blind, photo_lineup[1])),
                  ReplacementTransform(photo_lineup[0], plate), ReplacementTransform(figure, server), run_time=0.62)
        self.play(LaggedStart(*[FadeIn(cup) for cup in cups], lag_ratio=0.3), run_time=0.62)
        self.at("cannot see the brands")
        self.play(FadeIn(brand), run_time=0.45)
        self.at("b cannot cue")
        photo_lineup, _, _ = lineup()
        self.play(FadeOut(VGroup(server, cups, brand)), ReplacementTransform(plate, photo_lineup[0]),
                  run_time=0.54)
        self.play(FadeIn(photo_lineup[1]), FadeIn(b), run_time=0.56)
        self.finish()


class S09Confidence(SpokenScene):
    def construct(self):
        photo_lineup, _, photos = lineup()
        protection, slots = shield_status(3)
        self.add(photo_lineup, protection)
        camera = video_camera(-4.61, 0.64)
        meter_panel = tray(3.54, 4.33, GOLD, 4.76, 0.39, 0.28)
        reading = ValueTracker(0)
        meter = dial(reading, xy(4.76, 0.37), radius=1.39, color=GOLD,
                     fmt="First reading", scale=1, size=28)
        stage = T("Before feedback", 29, GOLD).move_to(xy(4.76, 2.16))
        heading = T("Immediate confidence", 37, GOLD).move_to(xy(0, 3.03))
        self.at("fourth")
        self.play(slots[3].animate.set_fill(BLUE, 0.82), FadeIn(meter_panel), run_time=0.82)
        self.play(FadeIn(heading), FadeIn(meter), FadeIn(camera), run_time=0.58)
        self.at("exact certainty")
        self.play(reading.animate.set_value(0.57), run_time=1.24)
        self.at("before any feedback")
        example = scope_tag(size=28, color=TEXT)
        self.play(FadeIn(stage), FadeIn(example), run_time=0.75)
        self.at("thirty seven percent", lead=0.72)
        board = tray(12, 4.15, BLUE, y=0.60, fill=0.29)
        survey = T("One confident eyewitness enough to convict?", 31).move_to(xy(-0.15, 2.29))
        adults = T("37% of surveyed adults", 34, BLUE).move_to(xy(-3.06, 1.39))
        adults_track = tray(4.7, 0.76, BLUE, -3.06, 0.37, 0.21)
        adults_fill = Rectangle(width=4.46 * 0.37, height=0.54, fill_color=BLUE,
                                fill_opacity=1, stroke_width=0).move_to(xy(-3.06 - 2.23 + 4.46 * 0.37 / 2, 0.37))
        experts = T("0 of 16 experts", 34, BLUE).move_to(xy(3.06, 1.39))
        experts_track = tray(4.7, 0.76, BLUE, 3.06, 0.37, 0.21)
        self.play(FadeOut(VGroup(camera, photo_lineup[1], meter_panel, meter, heading, stage, example)),
                  ReplacementTransform(photo_lineup[0], board), run_time=0.52)
        self.play(FadeIn(adults), FadeIn(adults_track), run_time=0.74)
        self.play(GrowFromEdge(adults_fill, LEFT), run_time=1.99)
        self.at("one confident eyewitness")
        self.play(FadeIn(survey), run_time=0.68)
        self.at("was enough to convict")
        self.play(adults_track.animate.set_fill(BLUE, 0.41), run_time=1.08)
        self.at("zero of sixteen experts")
        self.play(FadeIn(experts_track), run_time=0.75)
        self.play(FadeIn(experts), run_time=0.64)
        self.at("video record the lineup", lead=0.50)
        photo_lineup, _, photos = lineup()
        self.play(FadeOut(VGroup(survey, adults, adults_track, adults_fill, experts_track, experts)), run_time=0.24)
        self.play(ReplacementTransform(board, photo_lineup[0]), run_time=0.44)
        self.play(FadeIn(photo_lineup[1]), GrowFromCenter(camera), run_time=0.76)
        self.play(FadeIn(T("Video record", 29, BLUE).move_to(xy(-4.61, -0.25))), run_time=0.45)
        self.at("avoid repeated tests")
        repeat = T("Avoid repeat tests", 29, BLUE).move_to(xy(4.55, 0.85))
        ghost = tray(2.70, 1.06, RED, 4.55, 0.04, 0.31)
        cross = VGroup(Line(xy(4.25, -0.25), xy(4.85, 0.33), color=RED, stroke_width=5),
                       Line(xy(4.25, 0.33), xy(4.85, -0.25), color=RED, stroke_width=5))
        self.play(FadeIn(repeat), GrowFromCenter(ghost), run_time=0.75)
        self.at("with the same suspect")
        self.play(Create(cross), ghost.animate.set_fill(RED, 0.64), run_time=0.75)
        self.at("a witness can feel")
        certainty = T("Certain about a\nmistaken pick", 31, GOLD, line_spacing=1.3).move_to(xy(4.55, -0.55))
        self.play(FadeOut(VGroup(repeat, ghost, cross)), run_time=0.37)
        self.at("feel certain")
        self.play(photos[4][0].animate.set_stroke(GOLD, width=6).set_fill(GOLD, 0.59), run_time=0.58)
        self.at("about a mistake")
        self.play(FadeIn(certainty), photos[4][0].animate.set_stroke(RED, width=6).set_fill(RED, 0.54), run_time=0.66)
        self.finish()


class S10Handoff(SpokenScene):
    def construct(self):
        plate, title, padlock = fixed_conditions()
        protection, slots = shield(filled=4)
        safeguards = safeguards_heading()
        card = tray(3.73, 4.33, BLUE, 4.24, 0.04, 0.29)
        preview = T("Recall one\nweek later?", 34, BLUE, line_spacing=1.12).move_to(xy(4.24, 1.27))
        self.add(bench(), plate, title)
        self.at("stay locked in place")
        self.play(GrowFromCenter(padlock), run_time=1.12)
        self.at("fair procedures")
        self.play(FadeIn(protection[1]), run_time=0.52)
        self.at("help protect eyewitness", lead=0.3)
        self.play(LaggedStart(*[FadeIn(s) for s in slots], lag_ratio=0.27), run_time=1.48)
        self.play(FadeIn(safeguards), run_time=0.40)
        self.at("a separate experiment")
        self.play(FadeIn(card), run_time=0.82)
        self.at("recall a week after")
        self.play(FadeIn(preview), run_time=0.7)
        self.at("a crash clip")
        clip, _ = crash_clip(4.24, -0.45, width=2.71, height=1.46)
        self.play(FadeIn(clip), run_time=0.80)
        self.at("could wording shift")
        question = T("Could wording\nshift later recall?", 30, BLUE, line_spacing=1.2).move_to(xy(4.24, 1.27))
        memo = tray(1.95, 1.46, BLUE, 4.24, -0.45, 0.50)
        query = T("?", 52, TEXT).move_to(memo)
        self.play(swap(preview, question, run_time=0.93), ReplacementTransform(clip, memo),
                  run_time=0.96)
        self.play(FadeIn(query), run_time=0.58)
        self.at("design your own")
        clip, _ = crash_clip(4.24, -0.45, width=2.71, height=1.46)
        study = T("Your wording study", 28, BLUE).move_to(xy(4.24, 1.28))
        self.play(FadeOut(query), run_time=0.24)
        self.play(swap(question, study, run_time=0.90), ReplacementTransform(memo, clip))
        self.at("keep the clip identical")
        first, _ = crash_clip(3.45, -0.37, width=1.37, height=1.16)
        second, _ = crash_clip(5.03, -0.37, width=1.37, height=1.16)
        self.play(ReplacementTransform(clip, first), run_time=0.58)
        self.play(TransformFromCopy(first, second), run_time=0.80)
        self.finish()


class S11End(EndCard):
    LINE = "Past viewing conditions stay fixed; fair procedures protect eyewitness memory."
