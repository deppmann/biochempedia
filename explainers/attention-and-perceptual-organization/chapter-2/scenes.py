"""Chapter 2 of Attention and Perceptual Organization."""

import os

from bp_parts import *


# COLOR MAP: BLUE incoming signals, GOLD directed attention and shared capacity,
# TEAL targets and goals, PURPLE practiced habits, GREY context, RED interference.
PURPLE = "#A888E0"
FLOOR = "#353D48"
FURNITURE = "#526070"
SCAN_FIELD = "#292F39"
SCAN_RIM = "#515B68"
PAPER = "#F6F5F0"
INK_GREEN = "#176F3D"

RADIOLOGISTS = 24
MISSED = 20
SQUARES = 63.3
WORDS = 110.3
EXTRA = WORDS - SQUARES
SQUARES_SD = 10.8
WORDS_SD = 18.8


def pt(x, y):
    return np.array([x, y, 0.0])


def heading(text, color=GOLD, size=36):
    return T(text, size, color, weight=BOLD).move_to(pt(-0.45, 3.31))


def panel(w, h, center, fill, edge=None, radius=0.18, stroke=2.5):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, color=edge or fill,
        fill_color=fill, fill_opacity=1, stroke_width=stroke if edge else 0,
    ).move_to(center)


def seated(pos, angle, color, wave=False):
    pivot = pt(0.29, -0.07)
    arm = Line(pivot, pt(0.54, 0.24) if wave else pt(0.37, 0.24),
               color=color, stroke_width=8)
    person = VGroup(
        Ellipse(width=0.76, height=0.51, fill_color=color, fill_opacity=0.72,
                stroke_width=0).shift(DOWN * 0.12),
        Dot(pt(0, 0.09), radius=0.19, color=color),
        Line(pt(-0.29, -0.07), pt(-0.37, 0.24), color=color, stroke_width=8),
        arm,
    )
    person.rotate(angle, about_point=ORIGIN).shift(pos)
    person.arm = arm
    return person


TABLES = (pt(0.15, 1.50), pt(-4.22, 1.26), pt(4.16, 1.26), pt(-4.22, -1.33))
FRIEND = TABLES[0] + DOWN * 0.76
LISTENER = pt(0.23, -1.77)
SOURCES = (FRIEND, pt(-3.40, 1.00), pt(3.35, 0.99), pt(-3.39, -1.31))


def cafeteria(waving=False):
    """The same overhead room, four tables and two people in each cafeteria beat."""
    floor = panel(12.35, 5.55, pt(0, -0.08), FLOOR, FURNITURE, radius=0.24)
    doors = VGroup(*[
        Line(pt(x - 0.64, -2.84), pt(x + 0.64, -2.84), color=GREY, stroke_width=5)
        for x in (-3.66, 3.66)
    ])
    tables = VGroup()
    for i, center in enumerate(TABLES):
        table = panel(2.42, 0.85, center, FURNITURE, GREY, radius=0.23)
        diners = []
        if i != 0:
            diners.append(seated(center + DOWN * 0.72 + LEFT * 0.48, 0, GREY))
        diners.extend([
            seated(center + UP * 0.69 + LEFT * 0.48, PI, GREY),
            seated(center + UP * 0.69 + RIGHT * 0.53, PI, GREY),
        ])
        tables.add(VGroup(table, *diners))
    friend = seated(FRIEND, PI, TEAL, wave=waving)
    listener = seated(LISTENER, 0, TEXT)
    room = VGroup(floor, doors, tables, friend, listener)
    room.friend = friend
    return room


def focus_beam(target=FRIEND):
    direction = normalize(target - LISTENER)
    normal = np.cross(OUT, direction)
    start = LISTENER + direction * 0.38
    end = target - direction * 0.34
    light = Polygon(
        start + normal * 0.085, end + normal * 0.47,
        end - normal * 0.47, start - normal * 0.085,
        stroke_width=0, fill_color=GOLD, fill_opacity=0.28,
    )
    ray = Arrow(start, end, buff=0, color=GOLD, stroke_width=5, tip_length=0.19)
    return VGroup(light, ray)


def sound_front(index, fraction, color, opacity=1.0):
    """A wavefront spreads away from a talker toward the listener."""
    source = SOURCES[index]
    direction = LISTENER - source
    theta = np.arctan2(direction[1], direction[0])
    return Arc(
        radius=np.linalg.norm(direction) * fraction, arc_center=source,
        start_angle=theta - 0.30, angle=0.60, color=color,
        stroke_width=9, stroke_opacity=opacity,
    )


def sound_stream(index, color, opacity=1.0):
    return VGroup(*[sound_front(index, f, color, opacity) for f in (0.23, 0.38, 0.53, 0.68, 0.83)])


def streams(selected=False):
    return VGroup(*[
        sound_stream(i, (TEAL if i == 0 else GREY) if selected else BLUE,
                     0.30 if selected and i else 0.72)
        for i in range(len(SOURCES))
    ])


def transmit(indices, color=BLUE, run_time=2.4):
    """A finite packet of sound propagates from each specified table."""
    def advance(fronts, alpha):
        for i, (index, packet) in enumerate(zip(indices, fronts)):
            for j, front in enumerate(packet):
                delay = i * 0.03 + j * 0.11
                phase = np.clip((alpha - delay) / (0.70 - i * 0.03), 0, 1)
                visibility = min(1.0, phase * 6, (1 - phase) * 6)
                wave = sound_front(index, 0.18 + 0.70 * phase, color, visibility)
                front.become(wave.set_stroke(width=18))

    fronts = VGroup(*[
        VGroup(*[sound_front(i, 0.18, color, 0) for _ in range(3)])
        for i in indices
    ])
    return UpdateFromAlphaFunc(fronts, advance, rate_func=linear, run_time=run_time,
                               remover=True)


class S00LinkAndHook(SpokenScene):
    def construct(self):
        room = cafeteria()
        scope = scope_tag(size=28, color=TEXT)
        question = heading("How can focus hide things?")
        incoming = streams()
        self.add(room, scope)
        self.at("shifting light and sound")
        self.play(transmit(range(4)), run_time=2.30)
        self.at("steady cafeteria")
        self.play(FadeIn(question), run_time=0.52)
        self.at("voices collide")
        self.play(LaggedStart(*[Create(group) for group in incoming], lag_ratio=0.22),
                  transmit(range(4), run_time=2.7), run_time=2.7)
        self.at("follow one friend")
        friend_ring = Circle(radius=0.84, fill_color=TEAL, fill_opacity=0.79,
                             stroke_color=TEAL, stroke_width=4).move_to(FRIEND)
        friend_ring.set_z_index(-1)
        room[0].set_z_index(-2)
        self.play(transmit([0], run_time=2.75), GrowFromCenter(friend_ring),
                  run_time=2.65)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Attention and Perceptual Organization"
    TITLE = "When Focus Meets Habit"

    def construct(self):
        room = cafeteria(waving=True)
        title = T(self.TITLE, 43, TEXT, font=TITLE_FONT).move_to(pt(-0.42, 3.28))
        self.add(room, streams(), scope_tag(size=28, color=TEXT))
        arm = room.friend.arm
        self.play(FadeIn(title, run_time=0.32), transmit(range(4), run_time=2),
                  Rotate(arm, angle=-0.72, about_point=arm.get_start(),
                         rate_func=there_and_back, run_time=1.8))


class S02SelectiveAttention(SpokenScene):
    def construct(self):
        room, incoming = cafeteria(), streams()
        focus = focus_beam()
        active = streams(selected=True)
        selective = heading("selective attention")
        cocktail = heading("cocktail party effect")
        self.add(room, focus[0], incoming, scope_tag(size=28, color=TEXT))
        self.at("selective attention")
        self.play(GrowArrow(focus[1]), run_time=1.6)
        self.play(FadeIn(selective), run_time=0.42)
        self.at("dimming competing input")
        self.play(Transform(incoming, active),
                  room[2][1:].animate.set_opacity(0.29), run_time=2.05)
        self.at("ears and brain")
        voice_detail = panel(3.66, 1.60, pt(3.89, -1.47), PAPER, radius=0.15)
        self.play(FadeIn(voice_detail), transmit([0], TEAL, run_time=1.30),
                  run_time=1.30)
        pitch = VMobject(stroke_color="#18747C", stroke_width=7)
        pitch.set_points_as_corners([
            pt(x, -1.47 + 0.37 * np.sin(2 * PI * (x - 2.30) / 0.61))
            for x in np.linspace(2.30, 5.48, 125)
        ])
        timing = VGroup(*[
            Line(pt(x, -1.87), pt(x, -1.07), stroke_color="#18747C", stroke_width=10)
            for x in (2.45, 2.66, 2.87, 4.64, 4.85, 5.06)
        ])
        direction = Arrow(pt(5.40, -1.22), pt(2.43, -1.82), buff=0,
                          color="#18747C", stroke_width=8, tip_length=0.31)
        markers = VGroup(*[
            T(word, 28, TEAL).move_to(pt(x, -3.27))
            for word, x in zip(("pitch", "timing", "direction"), (-2.65, -0.33, 2.25))
        ])
        for cue, marker, animation in zip(
            ("pitch", "timing", "direction"), markers,
            (Create(pitch), swap(pitch, timing, 0.52), swap(timing, direction, 0.56)),
        ):
            self.at(cue)
            self.play(FadeIn(marker, shift=UP * 0.06), animation, run_time=0.51)
        self.at("your goal keeps")
        self.play(FadeOut(VGroup(voice_detail, direction, markers)),
                  transmit([0], TEAL, run_time=2.05))
        self.at("the cocktail party effect")
        self.play(swap(selective, cocktail, run_time=0.82))
        self.finish()


SEARCH_POINTS = (pt(-4.32, -1.77), pt(-4.70, -0.48), pt(-4.10, 1.22),
                 pt(-2.06, 1.48), pt(-1.54, 0.21), pt(-1.62, -1.45))
HIDDEN = pt(-1.47, 1.34)


def gorilla():
    """An anonymous silhouette embedded in the schematic scan."""
    ink = ManimColor("#A1A7AB")
    body = Ellipse(width=0.66, height=0.53, color=ink, fill_opacity=0.72,
                   stroke_width=0).shift(DOWN * 0.05)
    head = Circle(radius=0.15, color=ink, fill_opacity=1, stroke_width=0).shift(UP * 0.20)
    brow = Ellipse(width=0.26, height=0.10, color=SCAN_FIELD, fill_opacity=0.7,
                   stroke_width=0).shift(UP * 0.185)
    limbs = VGroup(*[
        CubicBezier(pt(sign * 0.23, 0.09), pt(sign * 0.44, 0.01),
                    pt(sign * 0.43, -0.22), pt(sign * 0.44, -0.31),
                    stroke_color=ink, stroke_width=9)
        for sign in (-1, 1)
    ])
    return VGroup(body, head, limbs, brow).move_to(HIDDEN)


def chest_scan(show_hidden=False):
    """A schematic axial slice, with fixed landmarks for prediction and reveal."""
    mount = panel(6.28, 5.42, pt(-3.15, -0.12), SCAN_FIELD, SCAN_RIM)
    chest = Ellipse(width=5.65, height=4.63, stroke_color=GREY, stroke_width=3.5,
                    fill_color="#858C97", fill_opacity=1).move_to(pt(-3.15, -0.12))
    inside = Ellipse(width=5.26, height=4.29, stroke_width=0,
                     fill_color="#68727E", fill_opacity=1).move_to(chest)
    lungs = VGroup()
    for sign in (-1, 1):
        tip = pt(-3.16 + sign * 1.34, 1.82)
        lower = pt(-3.16 + sign * 1.47, -1.95)
        lung = VMobject(stroke_color="#A2AAB4", stroke_width=2.5,
                        fill_color="#424C58", fill_opacity=1)
        outer = CubicBezier(tip, pt(-3.16 + sign * 2.70, 1.25),
                            pt(-3.16 + sign * 2.89, -1.65), lower)
        inner = CubicBezier(lower, pt(-3.16 + sign * 0.10, -2.12),
                            pt(-3.16 + sign * 0.49, 2.04), tip)
        lung.set_points(np.vstack([outer.get_points(), inner.get_points()]))
        lung.close_path()
        lungs.add(lung)
    sternum = Ellipse(width=0.41, height=0.23, color=TEXT, fill_opacity=0.62,
                      stroke_width=0).move_to(pt(-3.15, 1.80))
    vertebra = Ellipse(width=0.67, height=0.49, color=TEXT, fill_opacity=0.67,
                       stroke_width=0).move_to(pt(-3.15, -1.71))
    tissue = VGroup(mount, chest, inside, lungs, sternum, vertebra)
    nodules = VGroup(*[Dot(p, radius=0.076, color=TEAL) for p in SEARCH_POINTS])
    dark_shape = gorilla().set_opacity(0.34)
    return tissue, nodules, dark_shape if show_hidden else dark_shape.set_opacity(0)


def searchlight(at):
    return Circle(radius=0.79, stroke_color=GOLD, stroke_width=5,
                  fill_color=GOLD, fill_opacity=0.57).move_to(at)


def predict_question():
    question = question_card("Most experts: spot or miss?", y=3.29, size=36, left=-4.78)
    choices = VGroup(*[
        boxed_label(label, TEXT, size=35, box=(3.22, 0.95), fill_opacity=0.24)
        for label in ("Spot", "Miss")
    ]).arrange(DOWN, buff=0.24).move_to(pt(3.01, 0.32))
    question.add(choices)
    question.chips = choices
    return question


class S03PredictGorilla(SpokenScene):
    def construct(self):
        room, incoming, focus = cafeteria(), streams(selected=True), focus_beam()
        tissue, nodules, hidden = chest_scan(show_hidden=True)
        scope = scope_tag(size=28, color=TEXT)
        cocktail = heading("cocktail party effect")
        self.add(room, focus[0], incoming, focus[1], cocktail, scope)
        self.at("tight focus")
        self.play(FadeOut(cocktail), FadeOut(incoming), FadeOut(room[1:]),
                  FadeOut(focus[1]), run_time=0.63)
        self.play(focus[0].animate.become(tissue[0].copy()), FadeOut(room[0]), run_time=1.08)
        self.remove(focus[0])
        self.add(tissue[0])
        self.play(FadeIn(tissue[1:]), run_time=1.28)
        self.at("real scan study")
        sample = T("24 trained radiologists", 33, TEXT).move_to(pt(3.04, 1.28))
        self.play(FadeIn(sample), run_time=0.6)
        self.at("searched chest scans")
        lit = searchlight(pt(-5.00, -1.44))
        self.play(FadeIn(lit), run_time=0.38)
        self.at("for small spots")
        self.play(LaggedStart(*[FadeIn(dot, scale=0.35) for dot in nodules], lag_ratio=0.15),
                  lit.animate.move_to(SEARCH_POINTS[2]), run_time=2.13)
        self.at("the final scan")
        self.play(FadeOut(sample), lit.animate.move_to(SEARCH_POINTS[3]), run_time=0.75)
        self.at("a gorilla image")
        self.play(FadeIn(hidden), run_time=0.46)
        self.at("over 48 times")
        comparison = T(">48× average\nnodule volume", 35, TEXT, line_spacing=0.9)
        comparison.move_to(pt(3.08, 0.46))
        self.play(FadeIn(comparison), lit.animate.move_to(SEARCH_POINTS[4]), run_time=1.37)
        self.play(lit.animate.move_to(pt(-2.43, -0.50)), run_time=1.13)
        self.at("will most experts")
        question = predict_question()
        self.play(FadeOut(comparison), run_time=0.32)
        self.play(FadeIn(question.question), run_time=0.49)
        self.at("spot it", lead=0.12)
        self.play(FadeIn(question.chips[0]), run_time=0.40)
        self.at("or miss it", lead=0)
        self.play(FadeIn(question.chips[1]), lit.animate(rate_func=linear).move_to(SEARCH_POINTS[5]),
                  run_time=1.31)
        self.finish()


class S04PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*chest_scan(show_hidden=True), searchlight(SEARCH_POINTS[5]),
                 scope_tag(size=28, color=TEXT), predict_question())
        self.wait(float(os.environ["KX_DURATION"]))


def study_grid():
    units = VGroup(*[
        panel(0.51, 0.44, pt(0, 0), SCAN_FIELD, GREY, radius=0.07, stroke=1.7)
        for _ in range(RADIOLOGISTS)
    ]).arrange_in_grid(rows=4, cols=6, buff=0.105).move_to(pt(3.11, 0.43))
    return units


class S05RevealInattentional(SpokenScene):
    def construct(self):
        tissue, nodules, hidden = chest_scan(show_hidden=True)
        light = searchlight(SEARCH_POINTS[5])
        scope = scope_tag(size=28, color=TEXT)
        question = predict_question()
        question.chips[1][0].set_fill(RED, 0.94).set_stroke(RED, 3.5)
        question.chips[1][1].set_color(BG)
        self.add(tissue, nodules, hidden, light, scope, question)
        self.at("most missed it")
        self.wait(1.60)
        grid = study_grid()
        source = T("Drew et al. 2013", 28, TEXT).move_to(pt(3.11, 1.83))
        self.play(FadeOut(question), run_time=0.40)
        self.play(LaggedStart(*[FadeIn(unit, scale=0.75) for unit in grid], lag_ratio=0.055),
                  FadeIn(source), run_time=0.62)
        self.at("divide the")
        rule = T("missed ÷ total", 34, GOLD).move_to(pt(3.11, -1.36))
        self.play(FadeIn(rule), run_time=0.32)
        self.play(LaggedStart(*[u.animate.set_fill(RED, 1).set_stroke(RED, 1.7)
                                for u in grid[:MISSED]], lag_ratio=0.07), run_time=0.67)
        self.at("by 24 total")
        numbers = M(f"{MISSED} ÷ {RADIOLOGISTS}", 35, GOLD).move_to(rule)
        self.play(swap(rule, numbers, run_time=0.55),
                  LaggedStart(*[u.animate.set_fill(TEAL, 1).set_stroke(TEAL, 1.7)
                                for u in grid[MISSED:]], lag_ratio=0.13), run_time=0.55)
        self.at("about 0")
        decimal = M(f"{MISSED} ÷ {RADIOLOGISTS} ≈ {MISSED / RADIOLOGISTS:.2f}",
                    35, GOLD).move_to(rule)
        self.play(swap(numbers, decimal, run_time=0.60))
        self.at("or 83%")
        percent = boxed_label(f"≈ {MISSED / RADIOLOGISTS:.0%}", GOLD, size=47,
                              box=(3.62, 0.88), fill_opacity=0.93).move_to(rule)
        percent.label.set_color(BG)
        self.play(swap(decimal, percent, run_time=0.72))
        self.at("eye tracking showed")
        route = VMobject(stroke_color=GOLD, stroke_width=5)
        route.set_points_as_corners([SEARCH_POINTS[5], SEARCH_POINTS[1],
                                     SEARCH_POINTS[2], HIDDEN])
        glint = Dot(SEARCH_POINTS[5], radius=0.10, color=GOLD)
        gaze = searchlight(SEARCH_POINTS[5]).set_fill(GOLD, 0.52)
        self.play(ReplacementTransform(light, gaze), FadeIn(glint), run_time=0.46)
        self.play(Create(route, rate_func=linear),
                  MoveAlongPath(glint, route, rate_func=linear),
                  MoveAlongPath(gaze, route, rate_func=linear), run_time=3.48)
        self.at("the gorilla")
        ring = Circle(radius=0.47, stroke_color=GOLD, stroke_width=4).move_to(HIDDEN)
        self.play(Create(ring), FadeOut(glint), FadeOut(gaze), run_time=0.55)
        self.at("searching for nodules")
        self.play(FadeOut(route), run_time=1.1)
        self.at("miss during focus search")
        self.play(FadeOut(VGroup(grid, source, percent)), run_time=0.85)
        label = T("inattentional\nblindness", 42, GOLD, line_spacing=0.92,
                  weight=BOLD).move_to(pt(3.12, 0.48))
        self.at("inattentional blindness")
        self.play(FadeIn(label, shift=UP * 0.09), run_time=0.7)
        self.finish()


def capacity_gauge(x):
    bottom, height = -1.92, 3.62
    frame = panel(1.02, height, pt(x, bottom + height / 2), SCAN_FIELD, GOLD,
                  radius=0.16)
    level = ValueTracker(0)
    def fill():
        h = max(0.001, level.get_value() * (height - 0.28))
        return Rectangle(width=0.74, height=h, stroke_width=0,
                         fill_color=GOLD, fill_opacity=0.88).move_to(pt(x, bottom + 0.14 + h / 2))

    return frame, always_redraw(fill), level


def impact(center):
    return VGroup(*[
        Line(center + 0.22 * pt(np.cos(a), np.sin(a)),
             center + (0.48 if i % 2 else 0.68) * pt(np.cos(a), np.sin(a)),
             stroke_color=RED, stroke_width=5)
        for i, a in enumerate(np.linspace(0.0, TAU, num=8, endpoint=False))
    ])


def tray_icon(center):
    tray = panel(0.78, 0.46, ORIGIN, "#743842", RED, radius=0.08)
    rim = Line(pt(-0.27, 0.11), pt(0.28, 0.11), stroke_color=RED, stroke_width=2)
    return VGroup(tray, rim).rotate(-0.43).move_to(center)


class S06CaptureAndIdea(SpokenScene):
    def construct(self):
        tissue, nodules, hidden = chest_scan(show_hidden=True)
        eye_ring = Circle(radius=0.47, stroke_color=GOLD, stroke_width=4).move_to(HIDDEN)
        previous_label = T("inattentional\nblindness", 42, GOLD, line_spacing=0.92,
                           weight=BOLD).move_to(pt(3.12, 0.48))
        scope = scope_tag(size=28, color=TEXT)
        room, incoming, focus = cafeteria(), streams(selected=True), focus_beam()
        self.add(tissue, nodules, hidden, eye_ring, previous_label, scope)
        self.at("deliberate focus")
        self.play(FadeOut(previous_label), run_time=0.45)
        tissue[0].set_z_index(-1)
        room[0].set_z_index(-1)
        self.play(FadeOut(VGroup(tissue[1:], nodules, hidden, eye_ring)),
                  Transform(tissue[0], room[0].copy()),
                  FadeIn(room[1:]), run_time=1.20)
        self.remove(tissue[0])
        self.add(room[0])
        self.play(FadeIn(incoming), FadeIn(focus), run_time=1.38)
        self.at("sudden tray crash")
        crash = pt(3.76, -0.70)
        tray = tray_icon(crash)
        sparks = impact(crash)
        self.play(FadeIn(tray, shift=DOWN * 0.47), Create(sparks), run_time=0.64)
        self.at("your own name")
        name = boxed_label("your name!", RED, size=30, fill_opacity=0.13)
        name.move_to(pt(4.46, -2.02))
        self.play(FadeIn(name), run_time=0.50)
        self.at("pull your focus")
        self.play(Transform(focus, focus_beam(crash)), run_time=0.64)
        capture = heading("attentional capture")
        self.at("attentional capture")
        self.play(FadeIn(capture), FadeOut(sparks), FadeOut(name), run_time=0.74)
        self.at("attention has limited capacity")
        smaller_room = VGroup(room, incoming, focus, tray)
        frame, fill, level = capacity_gauge(4.66)
        capacity = T("limited capacity", 30, GOLD).move_to(pt(4.63, 2.11))
        self.play(smaller_room.animate.scale(0.68, about_point=ORIGIN).shift(LEFT * 2.02),
                  FadeOut(capture), FadeIn(frame), run_time=1.05)
        self.add(fill)
        self.play(level.animate.set_value(0.88), FadeIn(capacity), run_time=1.22)
        self.at("filters noise")
        self.play(incoming[1:].animate.set_opacity(0.10), run_time=0.62)
        self.at("sudden cues")
        target = tray.get_center()
        alert = Circle(radius=0.82, stroke_color=RED, stroke_width=4,
                       fill_color=RED, fill_opacity=0.72).move_to(target)
        self.play(GrowFromCenter(alert), run_time=0.39)
        self.play(FadeOut(alert), run_time=0.39)
        self.at("practiced habits")
        habit = Arrow(pt(0.70, -1.32), pt(3.97, -1.32), buff=0.08,
                      stroke_width=6, color=PURPLE, tip_length=0.22)
        habit_stream = Polygon(pt(0.60, -1.74), pt(3.90, -1.50), pt(3.90, -1.12),
                               pt(0.60, -0.91), fill_color=PURPLE,
                               fill_opacity=0.76, stroke_width=0)
        self.play(GrowFromEdge(habit_stream, LEFT), GrowArrow(habit), run_time=1.10)
        self.finish()


TASK_X = 3.85


def recipe_icon(center):
    page = panel(1.17, 1.38, center, BG, TEAL, radius=0.08, stroke=2.8)
    lines = VGroup(*[
        VGroup(Dot(center + pt(-0.33, y), radius=0.042, color=TEAL),
               Line(center + pt(-0.18, y), center + pt(0.31, y),
                    color=TEAL, stroke_width=3))
        for y in (0.31, 0, -0.31)
    ])
    return VGroup(page, lines)


def conversation_icon(center):
    a = panel(1.03, 0.64, center + pt(-0.24, 0.24), BG, TEAL,
              radius=0.18, stroke=2.8)
    b = panel(0.85, 0.52, center + pt(0.34, -0.28), BG, TEAL,
              radius=0.16, stroke=2.8)
    tails = VGroup(
        Line(a.get_bottom() + LEFT * 0.16, a.get_bottom() + pt(-0.33, -0.21),
             color=TEAL, stroke_width=3),
        Line(b.get_bottom() + RIGHT * 0.14, b.get_bottom() + pt(0.29, -0.18),
             color=TEAL, stroke_width=3),
    )
    return VGroup(a, b, tails)


def task_cards():
    cards = []
    for x, label, icon in ((-TASK_X, "follow recipe", recipe_icon),
                           (TASK_X, "talk with friend", conversation_icon)):
        shell = panel(3.92, 3.81, pt(x, 0.02), "#263A42", TEAL, radius=0.21)
        title = T(label, 32, TEXT, weight=BOLD).move_to(pt(x, 1.29))
        picture = icon(pt(x, 0.25))
        meter = panel(2.80, 0.65, pt(x, -1.23), BG, TEAL, radius=0.075, stroke=1.6)
        cards.append(VGroup(shell, title, picture, meter))
    return cards


def task_progress(tracker, x):
    def fill():
        width = max(0.001, 2.61 * tracker.get_value())
        return Rectangle(width=width, height=0.49, stroke_width=0,
                         fill_color=TEAL, fill_opacity=1).move_to(pt(x - 1.305 + width / 2, -1.23))
    return always_redraw(fill)


class S07DividedAttention(SpokenScene):
    def construct(self):
        frame, fill, level = capacity_gauge(0)
        level.set_value(0.88)
        left, right = task_cards()
        scope = scope_tag(size=28, color=TEXT)
        capacity = T("limited capacity", 30, GOLD).move_to(pt(0, 2.15))
        title = heading("divided attention")
        rays = VGroup(*[
            Arrow(pt(sign * 0.58, 0.13), pt(sign * 1.80, 0.13), buff=0.06,
                  color=GOLD, stroke_width=4, tip_length=0.17)
            for sign in (-1, 1)
        ])
        a, b = ValueTracker(0), ValueTracker(0)
        meter_a, meter_b = task_progress(a, -TASK_X), task_progress(b, TASK_X)
        self.add(frame, fill, scope, capacity)
        self.at("divided attention")
        self.play(FadeIn(title), run_time=0.54)
        self.at("split focus between tasks")
        self.play(GrowArrow(rays[0]), GrowArrow(rays[1]), run_time=1.3)
        self.at("following a recipe")
        self.play(FadeIn(left, shift=LEFT * 0.13), run_time=0.82)
        self.add(meter_a)
        self.at("while talking")
        self.play(FadeIn(right, shift=RIGHT * 0.13), run_time=0.64)
        self.add(meter_b)
        self.play(a.animate.set_value(0.34), b.animate.set_value(0.30), run_time=1.20)
        self.at("demanding tasks interfere")
        common = boxed_label("language and decisions", TEXT, size=30, fill_opacity=0.10)
        common.move_to(pt(0, -2.53))
        connection = VGroup(*[
            Line(pt(sign * 0.38, -1.97), pt(sign * 0.92, common.get_top()[1]),
                 stroke_color=GOLD, stroke_width=3) for sign in (-1, 1)
        ])
        self.play(Create(connection), run_time=0.68)
        self.play(FadeIn(common), run_time=0.48)
        sparks = impact(pt(0, -0.37)).scale(1.40)
        self.at("both need language")
        self.play(Create(sparks), a.animate.set_value(0.45), b.animate.set_value(0.40),
                  run_time=1.88)
        self.at("exact cost depends")
        note = caption("cost varies with practice", 30, color=GOLD, y=-3.30)
        self.play(FadeOut(sparks), FadeIn(note), a.animate.set_value(0.87),
                  b.animate.set_value(0.82), run_time=2.45)
        self.finish()


def stimulus_card():
    return panel(7.45, 5.26, pt(0, -0.08), PAPER, radius=0.25)


def ink_word():
    return T("RED", 112, INK_GREEN, weight=BOLD).move_to(pt(0, -0.02))


def stimulus_square():
    return Square(side_length=2.07, fill_color=INK_GREEN, fill_opacity=1,
                  stroke_width=0).move_to(pt(0, -0.02))


class S08StroopSetup(SpokenScene):
    def construct(self):
        left, right = task_cards()
        a, b = ValueTracker(0.87), ValueTracker(0.82)
        previous_cards = VGroup(left, right, task_progress(a, -TASK_X), task_progress(b, TASK_X))
        card, word = stimulus_card(), ink_word()
        self.add(previous_cards)
        self.at("conflict can also strike")
        self.play(FadeOut(VGroup(left[1:], right[1:], previous_cards[2:])), run_time=0.39)
        self.play(Transform(left[0], card.copy()), Transform(right[0], card.copy()), run_time=1.48)
        self.remove(previous_cards, left[0], right[0])
        self.add(card)
        self.at("single printed item")
        self.play(FadeIn(word, scale=0.92), run_time=0.82)
        read = T("read word", 29, PURPLE, weight=BOLD).move_to(pt(-5.23, 1.07))
        name = T("name ink\ncolor", 29, TEAL, weight=BOLD, line_spacing=0.85)
        name.move_to(pt(5.18, 1.12))
        habit = Arrow(pt(-5.22, 0.58), pt(-0.41, -1.50), buff=0,
                      stroke_width=6, color=PURPLE, tip_length=0.22)
        goal = Arrow(pt(5.19, 0.48), pt(0.40, -1.50), buff=0,
                     stroke_width=6, color="#18747C", tip_length=0.22)
        self.at("word red comes")
        self.play(GrowArrow(habit), run_time=0.85)
        self.play(FadeIn(read), run_time=0.38)
        self.at("name its green ink")
        self.play(GrowArrow(goal), run_time=0.78)
        self.play(FadeIn(name), run_time=0.34)
        title = heading("Stroop effect")
        self.at("that slowdown")
        sparks = impact(pt(0, -1.58))
        self.play(Create(sparks), run_time=0.52)
        self.play(FadeIn(title), run_time=0.57)
        self.at("in 1935")
        sample = T("1935  ·  100 college students", 30, TEXT).move_to(pt(0, -3.22))
        self.play(FadeOut(VGroup(read, name, habit, goal, sparks)), run_time=0.5)
        self.play(FadeIn(sample), run_time=0.63)
        self.at("named colors on")
        sheets = T("100 items per sheet", 30, TEXT).move_to(sample)
        self.play(swap(sample, sheets, run_time=0.67))
        square = stimulus_square()
        self.at("of solid squares")
        self.play(swap(word, square, run_time=0.85))
        self.at("and mismatched words")
        self.play(swap(square, word, run_time=0.73))
        self.finish()


def stroop_chart():
    plot = Plot(box=(-5.69, 0.78, -2.55, 2.48), xr=(0, 100), yr=(0, 130),
                yticks=(0, 30, 60, 90, 130), size=28, color=GREY)
    axis = T("mean seconds per 100 items", 28, TEXT).move_to(pt(-3.23, 2.86))
    title = T("Stroop 1935, N = 100", 32, GOLD, weight=BOLD).move_to(pt(3.56, 2.87))
    square_x, words_x = 25, 73
    bars = VGroup(*[
        Rectangle(width=1.79, height=plot.pt(x, value)[1] - plot.pt(x, 0)[1],
                  stroke_width=0, fill_color=color, fill_opacity=0.91)
        .move_to((plot.pt(x, 0) + plot.pt(x, value)) / 2)
        for x, value, color in ((square_x, SQUARES, TEAL), (words_x, WORDS, RED))
    ])
    names = VGroup(*[
        T(label, 28, color, line_spacing=0.86).move_to(pt(plot.pt(x, 0)[0], -3.12))
        for x, label, color in ((square_x, "solid squares\n63.3 s", TEAL),
                                (words_x, "mismatched\nwords 110.3 s", RED))
    ])
    return VGroup(plot, axis, title), plot, bars, names


def penalties():
    return T("Includes uncorrected\nerror penalties", 28, TEXT, line_spacing=0.88).move_to(pt(3.60, 1.84))


def stroop_chart_field():
    return panel(6.60, 5.10, pt(-2.39, -0.02), "#303945", radius=0.14)


def gap_marker(plot):
    a, b = (plot.pt(89, y) for y in (SQUARES, WORDS))
    band = Rectangle(width=0.35, height=b[1] - a[1], stroke_width=0,
                     fill_color=GOLD, fill_opacity=0.92).move_to((a + b) / 2 + LEFT * 0.18)
    return VGroup(
        band, Line(a, b, color=GOLD, stroke_width=4),
        *[Line(p + LEFT * 0.15, p + RIGHT * 0.15, color=GOLD, stroke_width=4)
          for p in (a, b)],
    )


def spread_mark(plot, x, mean, sd):
    a, b = (plot.pt(x, y) for y in (mean - sd, mean + sd))
    core = VGroup(Line(a, b), *[Line(p + LEFT * 0.23, p + RIGHT * 0.23) for p in (a, b)])
    return VGroup(core.copy().set_stroke(BG, 7), core.set_stroke(TEXT, 3.5))


def math_line(value, size=34, y=0.55):
    return M(value, size, GOLD).move_to(pt(3.63, y))


def percent_result():
    text = math_line(f"({EXTRA:g} ÷ {SQUARES:g}) × 100 ≈ {EXTRA / SQUARES:.0%}", 25)
    text.set_color(BG)
    backing = panel(text.width + 0.29, 0.67, text.get_center(), GOLD, radius=0.12)
    return VGroup(backing, text)


def calculation_bands():
    width = 4.07
    baseline = Rectangle(width=width, height=0.55, stroke_width=0,
                         fill_color=TEAL, fill_opacity=0.96).move_to(pt(3.55, -0.26))
    extra = Rectangle(width=width * EXTRA / SQUARES, height=0.55, stroke_width=0,
                      fill_color=GOLD, fill_opacity=0.98)
    extra.align_to(baseline, LEFT).set_y(-1.03)
    return baseline, extra


def spread_band(plot, x, mean, sd):
    bottom, top = (plot.pt(x, y) for y in (mean - sd, mean + sd))
    return Rectangle(width=1.39, height=top[1] - bottom[1], stroke_width=0,
                     fill_color=TEXT, fill_opacity=0.72).move_to((top + bottom) / 2)


class S09StroopMath(SpokenScene):
    def construct(self):
        axes, plot, bars, names = stroop_chart()
        card, words = stimulus_card(), ink_word()
        chart_field = stroop_chart_field()
        strip = panel(5.52, 2.68, pt(3.74, -0.23), FLOOR, radius=0.18)
        caveat = penalties()
        self.add(card, words)
        self.at("solid squares averaged")
        self.play(Transform(card, chart_field), FadeOut(words), run_time=0.65)
        self.play(FadeIn(axes), GrowFromEdge(bars[0], DOWN), run_time=2.04)
        self.play(FadeIn(names[0]), run_time=0.51)
        self.at("mismatched words averaged")
        self.play(GrowFromEdge(bars[1], DOWN), run_time=2.37)
        self.play(FadeIn(names[1]), FadeIn(caveat), run_time=0.65)
        self.at("subtract 63")
        gap = gap_marker(plot)
        difference = math_line(f"{WORDS:g} − {SQUARES:g}")
        self.play(GrowFromEdge(gap[0], DOWN), Create(gap[1:]), FadeIn(strip), run_time=1.45)
        self.play(FadeIn(difference), run_time=0.70)
        self.at("for 47 extra")
        seconds = math_line(f"{WORDS:g} − {SQUARES:g} = {EXTRA:g} s", 31)
        baseline, extra = calculation_bands()
        self.play(swap(difference, seconds, run_time=0.78),
                  TransformFromCopy(gap[0], extra), run_time=1.38)
        self.at("divide that by")
        formula = T("(extra ÷ baseline) × 100", 30, GOLD).move_to(seconds)
        self.play(swap(seconds, formula, run_time=0.74),
                  TransformFromCopy(bars[0], baseline), run_time=1.18)
        self.at("and multiply by")
        numbers = math_line(f"({EXTRA:g} ÷ {SQUARES:g}) × 100", 33)
        outline = Rectangle(width=baseline.width, height=extra.height, stroke_color=GOLD,
                            stroke_width=2, fill_opacity=0).align_to(extra, LEFT).set_y(extra.get_y())
        self.play(swap(formula, numbers, run_time=0.80), Create(outline), run_time=1.14)
        self.at("took about 74")
        result = percent_result()
        self.play(swap(numbers, result, run_time=0.67),
                  extra.animate.set_fill(GOLD, 1).stretch_to_fit_height(0.73),
                  FadeOut(outline), run_time=0.85)
        self.finish()


class S10SpreadAndScope(SpokenScene):
    def construct(self):
        axes, plot, bars, names = stroop_chart()
        chart_field = stroop_chart_field()
        strip = panel(5.52, 2.68, pt(3.74, -0.23), FLOOR, radius=0.18)
        previous = percent_result()
        gap, caveat = gap_marker(plot), penalties()
        baseline, extra = calculation_bands()
        extra.stretch_to_fit_height(0.73)
        self.add(chart_field, axes, bars, names, caveat, strip, previous, gap, baseline, extra)
        self.at("times include penalties")
        self.play(FadeOut(VGroup(previous, gap, baseline, extra)), run_time=0.86)
        self.play(Indicate(caveat, color=GOLD, scale_factor=1.045),
                  strip.animate.set_fill(SCAN_FIELD), run_time=1.05)
        sd = boxed_label("standard deviation", GOLD, size=30, box=(4.56, 0.61),
                         fill_opacity=0.92).move_to(pt(3.62, 0.68))
        sd.label.set_color(BG)
        self.at("standard deviation")
        self.play(FadeIn(sd), run_time=0.67)
        whiskers = (spread_mark(plot, 25, SQUARES, SQUARES_SD),
                    spread_mark(plot, 73, WORDS, WORDS_SD))
        left_sd = M(f"±{SQUARES_SD:g} s", 34, TEAL).move_to(pt(2.45, -0.22))
        right_sd = M(f"±{WORDS_SD:g} s", 34, RED).move_to(pt(4.80, -0.22))
        bands = (spread_band(plot, 25, SQUARES, SQUARES_SD),
                 spread_band(plot, 73, WORDS, WORDS_SD))
        self.at("rose from 10")
        self.play(GrowFromCenter(bands[0]), Create(whiskers[0]), FadeIn(left_sd), run_time=0.76)
        self.at("to 18")
        self.play(GrowFromCenter(bands[1]), Create(whiskers[1]), FadeIn(right_sd), run_time=0.81)
        spread = T("wider individual spread", 28, TEXT).move_to(pt(3.62, -1.01))
        self.play(FadeIn(spread), run_time=0.55)
        self.at("1991 review")
        badge = boxed_label("1991 review: ~400 studies", GOLD, size=29, fill_opacity=0.92)
        badge.label.set_color(BG)
        badge.move_to(pt(3.80, -2.40))
        self.play(FadeIn(badge), run_time=0.82)
        self.at("roughly 400 studies")
        self.play(Indicate(badge.label, scale_factor=1.035, color=BG), run_time=1.2)
        self.at("reliable color")
        reliable_gap = gap_marker(plot)
        self.play(GrowFromEdge(reliable_gap[0], DOWN), Create(reliable_gap[1:]),
                  bars[1].animate.set_fill("#FF897E", 1), run_time=1.62)
        scope = boxed_label("times varied across people", GOLD, size=28, fill_opacity=0.85)
        scope.label.set_color(BG)
        scope.move_to(badge)
        self.at("still these data")
        self.play(FadeOut(VGroup(spread, reliable_gap)), swap(badge, scope, run_time=1.15),
                  bars[1].animate.set_fill(RED, 0.91),
                  run_time=1.15)
        self.at("affects everyone equally")
        self.play(*[band.animate.set_fill(GOLD, 0.98).stretch_to_fit_width(1.76)
                    for band in bands], run_time=1.42)
        self.finish()


def blank_clipboard():
    shell = panel(3.28, 4.19, pt(3.25, 0.25), SCAN_FIELD, GOLD, radius=0.22)
    paper = panel(2.76, 3.57, pt(3.25, 0.25), PAPER, radius=0.08)
    clasp = panel(1.26, 0.50, pt(3.25, 2.15), GOLD, radius=0.10)
    return VGroup(shell, paper, clasp)


class S11Handoff(SpokenScene):
    def construct(self):
        room, focus, incoming = cafeteria(), focus_beam(), streams(selected=True)
        cafe = VGroup(room, focus[0], incoming, focus[1])
        cafe.scale(0.50, about_point=ORIGIN).shift(pt(-3.27, 0.01))
        scope = scope_tag(size=28, color=TEXT)
        title = T("color naming", 34, TEXT, weight=BOLD).move_to(pt(2.98, 2.81))
        plot = Plot(box=(0.56, 5.56, -1.43, 2.02), xr=(0, 100), yr=(0, 130),
                    yticks=(), color=GREY)
        bars = VGroup(*[
            Rectangle(width=0.93, height=plot.pt(x, v)[1] - plot.pt(x, 0)[1],
                      stroke_width=0, fill_color=color, fill_opacity=1)
            .move_to((plot.pt(x, 0) + plot.pt(x, v)) / 2)
            for x, v, color in ((24, SQUARES, TEAL), (49, WORDS, RED))
        ])
        chart = VGroup(plot, bars)
        self.add(scope, room)
        self.at("focus is a narrow beam")
        self.play(FadeIn(VGroup(focus[0], incoming)), GrowArrow(focus[1]),
                  FadeIn(chart), FadeIn(title), run_time=1.70)
        self.at("competing signals")
        red_source = pt(-1.24, -0.45)
        red_signal = Polygon(pt(-0.67, -0.75), pt(-0.67, 0.17), pt(-3.27, -0.59),
                             pt(-3.27, -0.92), stroke_width=0,
                             fill_color=RED, fill_opacity=0.92)
        self.play(Flash(red_source, color=RED, flash_radius=0.35, line_length=0.14),
                  GrowFromEdge(red_signal, RIGHT), run_time=0.95)
        self.at("practiced habits")
        intrude = Arrow(pt(-1.40, 0.87), pt(-2.89, 0.26), buff=0, color=PURPLE,
                        stroke_width=5, tip_length=0.17)
        violet = Polygon(pt(-1.07, 1.07), pt(-1.07, 0.30), pt(-2.91, -0.47),
                         pt(-3.25, 0.04), fill_color=PURPLE, fill_opacity=0.97,
                         stroke_width=0)
        self.play(GrowArrow(intrude), GrowFromEdge(violet, RIGHT), run_time=1.0)
        self.at("testing its limits")
        self.play(FadeOut(VGroup(intrude, violet, red_signal)), run_time=0.82)
        self.at("check whether mismatched")
        blanks = VGroup(*[
            DashedVMobject(Rectangle(width=0.63, height=1.23, stroke_width=3,
                                     stroke_color=GREY).move_to((plot.pt(x, 0) + UP * 0.67)),
                           num_dashes=15)
            for x in (72, 91)
        ])
        q = T("?", 46, GOLD, weight=BOLD).move_to(pt(4.67, 0.28))
        reading = T("word\nreading", 28, TEXT).move_to(pt(4.63, -2.13))
        colors = T("color\nnaming", 28, TEXT).move_to(pt(2.38, -2.13))
        comparison = panel(2.00, 2.56, pt(4.63, -0.15), FLOOR, radius=0.12).set_z_index(-1)
        self.play(FadeOut(title), FadeIn(colors), FadeIn(reading),
                  FadeIn(comparison), Create(blanks), run_time=1.30)
        self.play(FadeIn(q, scale=0.6), run_time=0.55)
        self.at("by the same amount")
        self.play(Indicate(q, color=GOLD, scale_factor=1.17), run_time=0.93)
        self.at("plan your own fair")
        self.play(FadeOut(VGroup(chart, blanks, reading, colors, q, comparison)), run_time=0.62)
        clipboard = blank_clipboard()
        label = T("classroom test plan", 32, GOLD).move_to(pt(3.25, -2.39))
        self.play(FadeIn(clipboard, shift=UP * 0.19), run_time=0.81)
        self.play(FadeIn(label), run_time=0.55)
        self.finish()


class S12End(EndCard):
    LINE = "Limited attention filters noise, yet sudden cues and habits intrude."
