"""A carried study board for Watching Patterns vs. Testing Cause."""

from bp_parts import *
from bp_style import EndCard


# COLOR MAP
# TEAL: changed condition (jogging, chatter, or the experimental design)
# GREY: comparison condition, shared materials, and board furniture
# BLUE: observation and tired students
# GOLD: wide-awake students and schematic quiz averages (distinct shapes)
# ORANGE: assignment by chance and rival explanations
LEFT_X, RIGHT_X = -3.25, 3.25
ROOM_X = (LEFT_X, RIGHT_X)
TOP, BOTTOM, HEADING = 2.68, -2.69, 3.24
SHORT_TIME, EXTRA_TIME = 0.83, 1.85
PREDICTION = "Did silence improve scores?"
HOOK_QUESTION = "Did running cause the boost?"
STUDENTS = (GOLD, BLUE) * 6
# Stop flipping once a room has six. 0 routes left and 1 routes right.
FIRST_FLIPS = (0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0)
SECOND_FLIPS = (1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0)


def point(x, y):
    return np.array([x, y, 0.0])


def plate(w, h, color, at, fill=0.18, stroke=2, radius=0.14):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_color=color,
        stroke_width=stroke, fill_color=color, fill_opacity=fill,
    ).move_to(at)


def heading(words, color=TEXT, size=36):
    return fit_text(words, max_w=10.8, size=size, color=color, min_size=28).move_to(point(0, HEADING))


def question(words):
    return question_card(words, y=HEADING, size=36, max_w=10.8)


def panels(left, right, colors=(TEAL, GREY)):
    board = TwoPanel(left, right, colors=colors, top=TOP, bottom=BOTTOM,
                     width=12.66, gap=0.34, size=34)
    for frame, label, color in zip(
        (board.left_frame, board.right_frame), (board.left_head, board.right_head), colors
    ):
        frame.set_fill(color, opacity=0.24)
        label.set_color(TEXT)
    return board


def student(color, at):
    marker = Circle(radius=0.26, color=color, stroke_width=2.2,
                    fill_color=color, fill_opacity=0.93)
    head = Dot(point(0, 0.083), radius=0.060, color=BG)
    shoulders = Arc(radius=0.111, start_angle=0, angle=PI,
                    arc_center=point(0, -0.095), color=BG, stroke_width=3.1)
    return VGroup(marker, head, shoulders).move_to(at)


def track_position(index, laps=0):
    angle = TAU * (index / 6 + laps) + PI / 7
    return point(LEFT_X + 2.02 * np.cos(angle), 0.45 + 0.63 * np.sin(angle))


def bench_position(index):
    row, column = divmod(index, 3)
    return point(RIGHT_X + (column - 1) * 1.32, (0.90, 0.10)[row])


def track_furniture():
    lane = VGroup(*[
        Ellipse(width=w, height=h, color=TEAL, stroke_width=2.5,
                fill_color=TEAL, fill_opacity=f).move_to(point(LEFT_X, 0.45))
        for w, h, f in [(5.14, 2.06, 0.27), (3.0, 0.75, 0.12)]
    ])
    bench = VGroup(*[
        plate(4.9, 0.65, GREY, point(RIGHT_X, y), fill=0.40)
        for y in (0.90, 0.10)
    ])
    return VGroup(lane, bench)


def track_students():
    return VGroup(
        *[student(GOLD, track_position(i)) for i in range(6)],
        *[student(BLUE, bench_position(i)) for i in range(6)],
    )


def score(x, fraction, width=3.28):
    """A filled slot showing only a schematic ordering of quiz averages."""
    base_y = -2.09
    slot = plate(width, 0.84, GOLD, point(x, base_y + 0.42), fill=0.08)
    height = 0.67 * fraction
    bar = Rectangle(width=width - 0.20, height=height, stroke_width=0,
                    fill_color=GOLD, fill_opacity=0.92)
    bar.move_to(point(x, base_y + 0.08 + height / 2))
    return slot, bar


def track_scores():
    left_slot, left_bar = score(LEFT_X, 1.0)
    right_slot, right_bar = score(RIGHT_X, 0.53)
    return VGroup(left_slot, right_slot), VGroup(left_bar, right_bar)


def quiz_label():
    return T("Quiz average", 30, GOLD, weight="SEMIBOLD").move_to(point(0, -3.13))


def scope():
    return scope_tag(size=28, color=TEXT)


def alertness_key(compact=False):
    awake = T("Wide awake", 30, GOLD, weight="SEMIBOLD")
    tired = T("Tired", 30, BLUE, weight="SEMIBOLD")
    if compact:
        keys = VGroup(*[
            VGroup(Dot(radius=0.105, color=color), name).arrange(RIGHT, buff=0.15)
            for color, name in ((GOLD, awake), (BLUE, tired))
        ])
        return keys.arrange(RIGHT, buff=0.55).move_to(point(0, -3.13))
    return VGroup(awake.move_to(point(LEFT_X, -3.13)), tired.move_to(point(RIGHT_X, -3.13)))


def starting_positions():
    # Keep waiting students below the destinations and room tools, inside the board.
    return [point(x, y) for x in (-2.04, -1.25, -0.48, 0.48, 1.25, 2.04) for y in (-1.83, -2.41)]


def room_position(side, index):
    row, column = divmod(index, 3)
    return point(ROOM_X[side] + (column - 1) * 1.30, (0.57, -0.16)[row])


def room_destinations(flips):
    counts = [0, 0]
    destinations = []
    for i in range(12):
        if 6 in counts:
            side = counts.index(6) ^ 1
            by_flip = False
        else:
            side = flips[i]
            by_flip = True
        destinations.append((room_position(side, counts[side]), side, by_flip))
        counts[side] += 1
    return destinations


def mixed_students():
    return VGroup(*[
        student(color, dest)
        for color, (dest, _, _) in zip(STUDENTS, room_destinations(SECOND_FLIPS))
    ])


def coin_face(at, side=None):
    color = ORANGE
    edge = Circle(radius=0.39, color=color, stroke_width=4,
                  fill_color=BG, fill_opacity=1).move_to(at)
    if side is None:
        mark = Circle(radius=0.19, color=color, stroke_width=2.7).move_to(at)
    else:
        direction = LEFT if side == 0 else RIGHT
        mark = Arrow(at - direction * 0.20, at + direction * 0.20,
                     buff=0, color=color, stroke_width=4, tip_length=0.12)
    return VGroup(edge, mark)


def move_joggers(scene, students, run_time, turns=1):
    scene.play(
        *[MoveAlongPath(token, ParametricFunction(
            lambda t, i=i: track_position(i, t), t_range=(0, turns, 0.02)
        ), rate_func=linear) for i, token in enumerate(students[:6])],
        run_time=run_time,
    )


def clipboard(at):
    sheet = plate(1.05, 1.17, BLUE, at, fill=0.18, stroke=3)
    clasp = plate(0.47, 0.25, BLUE, at + UP * 0.60, fill=0.95, radius=0.06)
    strokes = VGroup(*[
        Line(at + point(-0.27, y), at + point(0.27, y), color=BLUE, stroke_width=3)
        for y in (-0.24, 0.0, 0.24)
    ])
    return VGroup(sheet, clasp, strokes)


def weather_icon(x, rainy):
    at = point(x, 1.13)
    if not rainy:
        sun = Circle(radius=0.25, color=GOLD, fill_color=GOLD, fill_opacity=0.65,
                     stroke_width=2).move_to(at)
        rays = VGroup(*[
            Line(at + 0.34 * d, at + 0.47 * d, color=GOLD, stroke_width=3)
            for d in (rotate_vector(RIGHT, n * TAU / 8) for n in range(8))
        ])
        return VGroup(sun, rays)
    cloud = VGroup(*[
        Circle(radius=r, fill_color=GREY, fill_opacity=1, stroke_width=0).move_to(at + point(dx, dy))
        for r, dx, dy in [(0.20, -0.26, 0), (0.30, 0, 0.11), (0.20, 0.26, -0.03)]
    ])
    rain = VGroup(*[
        Line(at + point(dx, -0.24), at + point(dx - 0.07, -0.43),
             stroke_width=4, color=BLUE) for dx in (-0.18, 0.06, 0.30)
    ])
    return VGroup(cloud, rain)


def rider(at, helmet):
    a, b = point(-0.43, -0.29), point(0.44, -0.29)
    seat, crank, stem = point(-0.22, 0.02), point(0.06, -0.27), point(0.29, 0.08)
    wheels = [Circle(radius=0.21, color=GREY, stroke_width=3).move_to(p) for p in (a, b)]
    frame = [Line(start, end, color=BLUE, stroke_width=3.5)
             for start, end in ((a, seat), (seat, crank), (crank, a), (crank, stem),
                                (stem, seat), (stem, b))]
    head = Dot(point(0.11, 0.49), radius=0.105, color=TEXT)
    body = [Line(start, end, color=TEXT, stroke_width=4)
            for start, end in ((seat, point(-0.03, 0.34)), (point(-0.03, 0.34), stem),
                               (seat, point(0.12, 0.01)), (point(0.12, 0.01), crank))]
    bike = VGroup(*wheels, *frame, *body, head)
    if helmet:
        bike.add(Arc(radius=0.123, start_angle=-0.06, angle=PI + 0.22,
                     arc_center=head.get_center(), color=TEAL, stroke_width=6))
    return bike.move_to(at)


def flag(at):
    mast = Line(at + DOWN * 0.23, at + UP * 0.27, color=ORANGE, stroke_width=3)
    pennant = Polygon(at + UP * 0.27, at + point(0.39, 0.14), at + UP * 0.01,
                       color=ORANGE, stroke_width=1, fill_color=ORANGE, fill_opacity=0.85)
    return VGroup(mast, pennant)


def starting_notice():
    label = heading("Starting difference", ORANGE)
    pennant = flag(point(label.get_left()[0] - 0.54, HEADING))
    return VGroup(pennant, label)


def bind_arrow(x, y_top, y_bottom):
    return Arrow(point(x, y_top), point(x, y_bottom), buff=0, color=TEAL,
                 stroke_width=4, tip_length=0.15)


def check_bar(x, y, width=2.9):
    track = plate(width, 0.36, GREY, point(x, y), fill=0.34)
    mark = VMobject(color=TEXT, stroke_width=4).set_points_as_corners([
        point(x - 0.11, y), point(x - 0.025, y - 0.075), point(x + 0.13, y + 0.095)
    ])
    return VGroup(track, mark)


def sound_waves(at, muted=False):
    color = GREY if muted else TEAL
    source = Dot(at + LEFT * 0.43, radius=0.075, color=color)
    wave = VGroup(source, *[
        Arc(radius=r, start_angle=-0.75, angle=1.5,
            arc_center=source.get_center(), color=color, stroke_width=4.2)
        for r in (0.26, 0.48, 0.70)
    ])
    if muted:
        wave.add(Line(at + point(-0.53, -0.38), at + point(0.44, 0.40),
                      color=TEXT, stroke_width=4))
    return wave


def room_sounds(y=1.47):
    return VGroup(
        sound_waves(point(LEFT_X + 0.08, y)),
        sound_waves(point(RIGHT_X + 0.08, y), muted=True),
    )


def word_list(at):
    page = plate(0.65, 0.76, GREY, at, fill=0.24, radius=0.08)
    lines = [
        Line(at + point(-0.19, y), at + point(0.19, y), color=TEXT, stroke_width=2.3)
        for y in (0.16, 0, -0.16)
    ]
    return VGroup(page, *lines)


def timer_fill(x, width, color=GREY):
    left = x - 0.26
    return plate(width, 0.19, color, point(left + width / 2, -1.12),
                 fill=1, stroke=0, radius=0.085)


def room_tools(times=(SHORT_TIME, SHORT_TIME)):
    books, cases, fills = VGroup(), VGroup(), VGroup()
    for x, width in zip(ROOM_X, times):
        books.add(word_list(point(x - 1.34, -1.12)))
        cases.add(plate(2.17, 0.39, GREY, point(x + 0.72, -1.12), fill=0.11))
        fills.add(timer_fill(x, width))
    return books, cases, fills


def time_ring():
    return plate(2.43, 0.65, ORANGE, point(RIGHT_X + 0.72, -1.12),
                 fill=0, stroke=3, radius=0.18)


def prediction_score():
    slot, bar = score(RIGHT_X, 0.88)
    return VGroup(slot, bar).shift(DOWN * 0.38)


def prediction_picture():
    books, cases, fills = room_tools((SHORT_TIME, EXTRA_TIME))
    board = panels("Chatter", "Quiet")
    board.left_frame.set_fill(TEAL, opacity=0.10)
    board.right_frame.set_fill(GREY, opacity=0.16)
    return VGroup(
        board, room_sounds(), mixed_students(), books, cases, fills,
        time_ring(), prediction_score(), quiz_label(), scope()
    )


def balanced_scale():
    stand = Polygon(point(-0.57, -1.32), point(0.57, -1.32), point(0, 0.14),
                    color=GREY, stroke_width=2.5, fill_color=GREY, fill_opacity=0.65)
    arm = Line(point(-2.36, 0.17), point(2.36, 0.17), color=ORANGE, stroke_width=6)
    pivot = Dot(point(0, 0.17), radius=0.105, color=TEXT)
    pans = VGroup(*[
        VGroup(
            plate(1.78, 0.18, GREY, point(x, 0.17), fill=0.95, radius=0.08),
            student(GOLD, point(x - 0.39, 0.54)),
            student(BLUE, point(x + 0.39, 0.54)),
        ) for x in (-2.05, 2.05)
    ])
    return stand, VGroup(arm, pans, pivot)


class S00Hook(SpokenScene):
    def construct(self):
        board = panels("Jogging", "Seated")
        furniture = track_furniture()
        students = track_students()
        slots, bars = track_scores()
        q = question(HOOK_QUESTION)

        self.add(board, furniture, students, slots, scope())
        self.at("joggers outscore")
        self.play(GrowFromEdge(bars[0], DOWN), GrowFromEdge(bars[1], DOWN),
                  run_time=1.9)
        self.play(FadeIn(quiz_label()), run_time=0.45)
        self.at("did running sharpen")
        self.play(FadeIn(q), run_time=0.65)
        self.at("picture 12 students")
        self.play(
            *[Circumscribe(group, color=col, buff=0.15, stroke_width=4)
              for group, col in ((students[:6], GOLD), (students[6:], BLUE))],
            board.left_frame.animate(rate_func=there_and_back).set_fill(TEAL, opacity=0.38),
            board.right_frame.animate(rate_func=there_and_back).set_fill(GREY, opacity=0.38),
            run_time=1.6,
        )
        self.at("jog on the track")
        move_joggers(self, students, 3.15)
        self.at("how can a scientist")
        self.play(
            Create(Underline(q.question, buff=0.14, color=GOLD, stroke_width=3)),
            run_time=1.40,
        )
        self.finish()


class S01Title(TitleCard):
    LESSON = "Observation vs. Experiment"
    TITLE = "Watching Patterns vs. Testing Cause"

    def construct(self):
        students = track_students()
        slots, bars = track_scores()
        self.add(panels("Jogging", "Seated"), track_furniture(), students, slots, bars,
                 quiz_label(), scope(), heading(self.TITLE, size=42))
        move_joggers(self, students, self.narration_s)


class S02ChoiceTrap(SpokenScene):
    def construct(self):
        board = panels("Jogging", "Seated")
        furniture, students = track_furniture(), track_students()
        slots, bars = track_scores()
        quiz = quiz_label()
        choice = heading("Choice sort")
        key = alertness_key()
        origins = starting_positions()
        title = heading(S01Title.TITLE, size=42)
        self.add(board, furniture, students, slots, bars, quiz, scope(), title)

        self.at("first look closely")
        self.play(FadeOut(VGroup(quiz, slots, bars)), swap(title, choice, run_time=1.0),
                  *[token.animate.move_to(origins[2 * (i % 6) + (i >= 6)])
                    for i, token in enumerate(students)], run_time=2.9)
        self.at("wide awake students")
        self.play(FadeIn(key[0]), run_time=0.50)
        self.at("choose the track")
        self.play(LaggedStart(
            *[token.animate.move_to(track_position(i)) for i, token in enumerate(students[:6])],
            lag_ratio=0.12), run_time=1.10)
        self.at("tired students")
        self.play(FadeIn(key[1]), run_time=0.45)
        self.at("choose the bench")
        self.play(LaggedStart(
            *[token.animate.move_to(bench_position(i)) for i, token in enumerate(students[6:])],
            lag_ratio=0.12), run_time=1.20)
        self.at("groups already differ")
        notice = starting_notice()
        self.play(swap(choice, notice), run_time=0.75)
        self.play(
            Circumscribe(students[:6], color=GOLD, buff=0.15, stroke_width=4),
            Circumscribe(students[6:], color=BLUE, buff=0.15, stroke_width=4),
            run_time=1.50,
        )
        self.at("a higher quiz average")
        arrow = bind_arrow(LEFT_X, -0.63, -1.16)
        self.play(FadeIn(slots), GrowFromEdge(bars[0], DOWN), GrowFromEdge(bars[1], DOWN),
                  GrowArrow(arrow), run_time=0.90)
        self.at("cannot prove jogging")
        cross = Cross(arrow, stroke_color=ORANGE, stroke_width=6).stretch_to_fit_width(0.49)
        self.play(arrow.animate.set_opacity(0.34), Create(cross), run_time=1.55)
        self.finish()


class S03ObservationalStudy(SpokenScene):
    def construct(self):
        board = panels("Jogging", "Seated")
        furniture, students = track_furniture(), track_students()
        slots, bars = track_scores()
        key = alertness_key()
        notice = starting_notice()
        arrow = bind_arrow(LEFT_X, -0.63, -1.16).set_opacity(0.34)
        cross = Cross(arrow, stroke_color=ORANGE, stroke_width=6).stretch_to_fit_width(0.49)
        paper = clipboard(point(-5.60, -1.66)).set_z_index(2)
        schematic = scope()
        self.add(board, furniture, students, slots, bars, arrow, cross, key, notice, schematic)

        self.at("this trap can happen")
        self.play(FadeOut(VGroup(arrow, cross, key)), run_time=0.7)
        self.at("researchers record behavior")
        outline = plate(12.98, 5.71, BLUE, point(0, -0.005), fill=0, stroke=3)
        self.play(Create(outline), FadeIn(paper, shift=UP * 0.38), run_time=2.0)
        self.at("observational study uses")
        study = heading("Observational study", BLUE)
        self.play(swap(notice, study), run_time=0.9)
        watch = caption("Direct watching", y=-3.19)
        surveys = caption("Surveys", y=-3.19)
        records = caption("Existing records", y=-3.19)
        self.at("direct watching")
        self.play(FadeIn(watch), run_time=0.65)
        self.at("surveys")
        self.play(swap(watch, surveys), run_time=0.73)
        self.at("existing records")
        self.play(swap(surveys, records), run_time=0.80)

        self.at("it can show")
        self.play(FadeOut(VGroup(furniture, students, slots, bars, paper, records)), run_time=0.45)
        weather_board = panels("Sunny morning", "Rainy morning", (BLUE, BLUE))
        weather = VGroup(weather_icon(LEFT_X, False), weather_icon(RIGHT_X, True))
        lanes = VGroup(*[
            plate(5.21, 1.42, BLUE, point(x, -0.64), fill=0.24) for x in ROOM_X
        ])
        bikes = VGroup(*[
            rider(point(x + off, -0.62), helmet)
            for x in ROOM_X for off, helmet in [(-1.50, True), (0.48, False)]
        ])
        self.play(
            Transform(board.left_frame, weather_board.left_frame),
            Transform(board.right_frame, weather_board.right_frame),
            swap(board.left_head, weather_board.left_head),
            swap(board.right_head, weather_board.right_head),
            FadeIn(lanes), FadeIn(weather), FadeIn(bikes),
            run_time=0.65,
        )
        self.at("bike riders wear helmets")
        self.play(bikes.animate.shift(RIGHT * 0.93), rate_func=linear, run_time=3.26)
        pattern = Arrow(point(-2.6, -2.28), point(2.6, -2.28),
                        color=BLUE, buff=0, stroke_width=6, tip_length=0.20)
        self.play(GrowArrow(pattern), run_time=0.65)
        pattern_label = T("Everyday pattern", 30, BLUE).move_to(point(LEFT_X, -1.79))
        self.play(FadeIn(pattern_label), run_time=0.47)
        self.at("other differences")
        flags = VGroup(*[flag(point(x, -1.90)).scale(1.46) for x in (-5.63, RIGHT_X)])
        self.play(LaggedStart(*[GrowFromEdge(f, DOWN) for f in flags], lag_ratio=0.7),
                  board.left_frame.animate.set_fill(BLUE, opacity=0.34),
                  board.right_frame.animate.set_fill(BLUE, opacity=0.34),
                  run_time=1.55)
        self.at("rival explanations")
        rivals = caption("Rival explanations", y=-3.19, color=ORANGE)
        self.play(FadeIn(rivals), board.left_frame.animate.set_fill(BLUE, opacity=0.24),
                  board.right_frame.animate.set_fill(BLUE, opacity=0.24), run_time=0.85)
        self.finish()


class S04GuidingIdea(SpokenScene):
    def construct(self):
        board = panels("Observation", "Controlled experiment", (BLUE, TEAL))
        view = VGroup(*[rider(point(LEFT_X + x, 0.15), helmet)
                        for x, helmet in [(-1.03, True), (1.03, False)]])
        sight = clipboard(point(LEFT_X - 1.96, 0.15)).scale(0.80)
        changed = room_sounds(0.18)[0].scale(1.65).move_to(point(RIGHT_X, 0.20))
        signal = plate(3.6, 1.74, TEAL, point(RIGHT_X, 0.20), fill=0.22, stroke=3)
        frame = plate(5.25, 1.4, BLUE, point(LEFT_X, 0.20), fill=0.22)
        pattern = T("Reveals patterns", 32, BLUE, weight="SEMIBOLD").move_to(point(LEFT_X, -1.19))
        one = T("Changes one factor", 32, TEAL, weight="SEMIBOLD").move_to(point(RIGHT_X, -1.00))
        cause = T("Tests cause", 32, TEAL, weight="SEMIBOLD").move_to(point(RIGHT_X, -1.77))
        self.add(board.left_frame, board.right_frame, frame, view)

        self.at("here is the big idea")
        self.play(view.animate.shift(RIGHT * 0.40), run_time=1.28)
        self.play(FadeIn(sight), run_time=0.58)
        self.at("observation reveals everyday patterns")
        self.play(FadeIn(board.left_head), board.left_frame.animate.set_fill(BLUE, opacity=0.39),
                  run_time=0.68)
        self.play(FadeIn(pattern), run_time=0.70)
        self.at("controlled experiment")
        self.play(FadeIn(signal), FadeIn(board.right_head),
                  board.right_frame.animate.set_fill(TEAL, opacity=0.42),
                  board.left_frame.animate.set_fill(BLUE, opacity=0.24), run_time=0.78)
        self.at("changes one factor")
        self.play(Create(changed), run_time=0.80)
        self.play(FadeIn(one), run_time=0.46)
        self.at("test cause")
        self.play(FadeIn(cause), signal.animate.set_fill(TEAL, opacity=0.50), run_time=0.83)
        self.at("instead of only watching")
        self.play(frame.animate.set_fill(BLUE, opacity=0.49),
                  signal.animate.set_fill(TEAL, opacity=0.22), run_time=1.30)
        self.at("researchers build a fair test")
        bars = VGroup(check_bar(RIGHT_X, -1.04), check_bar(RIGHT_X, -1.78))
        self.play(FadeOut(VGroup(one, cause)), frame.animate.set_fill(BLUE, opacity=0.22),
                  board.right_frame.animate.set_fill(TEAL, opacity=0.29), run_time=0.85)
        self.at("every other step")
        self.play(LaggedStart(*[GrowFromEdge(bar, LEFT) for bar in bars], lag_ratio=0.45),
                  run_time=2.03)
        self.finish()


class S05ExperimentParts(SpokenScene):
    def construct(self):
        board = panels("Hallway chatter", "Quiet")
        sounds = room_sounds(0.75)
        books, cases, fills = room_tools()
        self.add(board.left_frame, board.right_frame)

        self.at("imagine testing whether")
        self.play(Create(sounds[0]), board.left_frame.animate.set_fill(TEAL, opacity=0.43),
                  run_time=1.49)
        self.at("hallway chatter hurts")
        self.play(FadeIn(board.left_head), run_time=0.79)
        self.at("memory for vocabulary words")
        self.play(GrowFromCenter(books[0]), board.left_frame.animate.set_fill(TEAL, opacity=0.24),
                  run_time=1.42)
        self.at("one factor changed")
        self.play(Create(sounds[1]), GrowFromCenter(books[1]),
                  board.right_frame.animate.set_fill(GREY, opacity=0.46),
                  run_time=1.35)
        self.play(FadeIn(board.right_head), run_time=0.51)
        self.at("silence versus recorded chatter")
        bracket = VGroup(
            Line(point(-3.25, -0.13), point(3.25, -0.13), color=TEAL, stroke_width=3),
            *[Line(point(x, -0.13), point(x, 0.15), color=TEAL, stroke_width=3) for x in ROOM_X],
        )
        self.play(Create(bracket), board.left_frame.animate.set_fill(TEAL, opacity=0.39),
                  run_time=1.72)
        independent = heading("Independent variable", TEAL)
        self.at("independent variable")
        self.play(FadeIn(independent), run_time=1.12)
        self.at("the measured outcome")
        slots = VGroup(*[score(x, 0.1)[0] for x in ROOM_X])
        self.play(FadeOut(VGroup(books, bracket, independent)),
                  board.left_frame.animate.set_fill(TEAL, opacity=0.24),
                  board.right_frame.animate.set_fill(GREY, opacity=0.24), run_time=0.65)
        self.play(LaggedStart(*[GrowFromCenter(slot) for slot in slots], lag_ratio=0.25),
                  run_time=1.0)
        words = caption("Words recalled", color=GOLD)
        dependent = heading("Dependent variable", GOLD)
        self.at("words students recall")
        self.play(FadeIn(words), run_time=0.79)
        self.at("dependent variable")
        self.play(FadeIn(dependent),
                  *[slot.animate.set_fill(GOLD, opacity=0.24).set_stroke(width=4.5)
                    for slot in slots], run_time=1.18)
        self.at("for comparison")
        self.play(FadeOut(VGroup(dependent, words, slots)), run_time=0.70)
        control = panels("Hallway chatter", "Control group: quiet").right_head
        self.at("control group does")
        self.play(swap(board.right_head, control, run_time=0.68),
                  board.right_frame.animate.set_fill(GREY, opacity=0.44))
        self.at("the same steps")
        self.play(GrowFromCenter(books), GrowFromCenter(cases), GrowFromEdge(fills, LEFT),
                  Transform(sounds, room_sounds()), board.right_frame.animate.set_fill(GREY, opacity=0.24),
                  run_time=1.72)
        self.finish()


class S06RandomAssignment(SpokenScene):
    def construct(self):
        board = panels("Hallway chatter", "Control group: quiet")
        sounds = room_sounds()
        books, cases, fills = room_tools()
        tokens = VGroup(*[
            student(color, origin) for color, origin in zip(STUDENTS, starting_positions())
        ]).set_z_index(2)
        key = alertness_key(compact=True)
        coin_at = point(0, -1.02)
        coin = coin_face(coin_at).set_z_index(3)
        self.add(board, sounds, books, cases, fills)

        self.at("even matched rooms")
        self.play(Indicate(books, scale_factor=1.055, color=TEXT), run_time=1.44)
        self.at("who enters each group")
        self.play(LaggedStart(*[GrowFromCenter(t) for t in tokens], lag_ratio=0.08), run_time=1.58)
        self.at("rather than letting volunteers choose")
        self.play(FadeIn(key), run_time=1.15)
        self.at("researchers flip a coin")
        self.play(FadeIn(coin, shift=UP * 0.63), run_time=0.29)

        edge_scale = 0.13
        for token, (dest, side, by_flip) in zip(tokens, room_destinations(FIRST_FLIPS)):
            if by_flip:
                self.play(coin.animate.stretch(edge_scale, 0), run_time=0.12)
                next_coin = coin_face(coin_at, side).set_z_index(3).stretch(edge_scale, 0)
                self.replace(coin, next_coin)
                coin = next_coin
                self.play(coin.animate.stretch(1 / edge_scale, 0),
                          token.animate.move_to(dest), run_time=0.19)
            else:
                self.play(token.animate.move_to(dest), run_time=0.27)
        self.at("that is random assignment")
        assignment = heading("Random assignment", ORANGE)
        self.play(FadeIn(assignment), run_time=0.75)

        self.at("may leave small groups different")
        self.play(*[t.animate.move_to(p) for t, p in zip(tokens, starting_positions())],
                  run_time=0.75)
        self.play(LaggedStart(
            *[t.animate.move_to(dest) for t, (dest, _, _) in zip(tokens, room_destinations(SECOND_FLIPS))],
            lag_ratio=0.14,
        ), run_time=1.58)
        self.at("starting differences balance")
        self.play(FadeOut(VGroup(tokens, coin, sounds, books, cases, fills, key, assignment)),
                  run_time=0.56)
        stand, scale = balanced_scale()
        balanced = heading("Balanced across many sorts", ORANGE)
        scale.rotate(-0.23, about_point=point(0, 0.17))
        self.play(FadeIn(stand), FadeIn(scale), run_time=0.43)
        self.play(scale.animate.rotate(0.23, about_point=point(0, 0.17)), FadeIn(balanced),
                  run_time=0.95)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        board, sound, students, books, cases, fills, ring, result, quiz, schematic = prediction_picture()
        board.left_frame.set_fill(TEAL, opacity=0.24)
        board.right_frame.set_fill(GREY, opacity=0.24)
        fills[1].become(timer_fill(RIGHT_X, SHORT_TIME))
        coin = coin_face(point(0, -1.12))
        self.add(board, sound, cases, fills, schematic)

        self.at("now test your fair test radar")
        self.play(FadeIn(coin), run_time=1.20)
        self.at("a coin flip sorts")
        origins = starting_positions()
        for token, origin in zip(students, origins):
            token.move_to(origin)
        self.play(FadeIn(students), Transform(coin, coin.copy().stretch(0.13, 0)), run_time=0.52)
        self.play(Transform(coin, coin_face(point(0, -1.12))), LaggedStart(
            *[t.animate.move_to(dest) for t, (dest, _, _) in zip(students, room_destinations(SECOND_FLIPS))],
            lag_ratio=0.15,
        ), run_time=2.65)
        self.at("both study the same word list")
        self.play(FadeOut(coin), GrowFromCenter(books),
                  board.left_frame.animate.set_fill(TEAL, opacity=0.36),
                  board.right_frame.animate.set_fill(GREY, opacity=0.36), run_time=1.75)
        self.at("extra study time")
        self.play(Transform(fills[1], timer_fill(RIGHT_X, EXTRA_TIME)),
                  board.left_frame.animate.set_fill(TEAL, opacity=0.24),
                  board.right_frame.animate.set_fill(ORANGE, opacity=0.35), run_time=1.18)
        self.play(Create(ring), run_time=0.65)
        self.at("quiet group scores higher")
        self.play(FadeIn(result[0]), GrowFromEdge(result[1], DOWN), FadeIn(quiz),
                  run_time=0.90)
        self.at("did silence cause")
        self.play(
            FadeIn(question(PREDICTION), run_time=0.68),
            board.left_frame.animate(run_time=2.5, rate_func=linear).set_fill(TEAL, opacity=0.10),
            board.right_frame.animate(run_time=2.5, rate_func=linear).set_fill(GREY, opacity=0.16),
        )
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(prediction_picture(), question(PREDICTION))
        self.wait(4.5)


class S09Reveal(SpokenScene):
    def construct(self):
        board, sounds, students, books, cases, fills, ring, result, quiz, schematic = prediction_picture()
        q = question(PREDICTION)
        unclear = heading("Cause still unclear", ORANGE)
        self.add(board, sounds, students, books, cases, fills, ring, result, quiz, schematic, q)

        self.at("not necessarily")
        self.play(swap(q, unclear), board.left_frame.animate.set_fill(TEAL, opacity=0.24),
                  board.right_frame.animate.set_fill(GREY, opacity=0.24), run_time=1.25)
        self.at("after a fair coin flip")
        self.play(
            *[Circumscribe(VGroup(*[token for token in students if sign * token.get_x() > 0]),
                           color=ORANGE, buff=0.10, stroke_width=4) for sign in (-1, 1)],
            run_time=1.25,
        )
        self.at("extra study time changes")
        self.play(
            fills[1].animate.set_fill(ORANGE, opacity=1),
            board.right_frame.animate.set_fill(ORANGE, opacity=0.43),
            Indicate(ring, scale_factor=1.05, color=ORANGE), run_time=1.8,
        )
        self.at("a rival explanation")
        rival = T("Rival explanation", 30, ORANGE, weight="SEMIBOLD").move_to(point(RIGHT_X, -1.80))
        pin = flag(point(RIGHT_X + 2.14, -1.79))
        self.play(FadeOut(VGroup(result, quiz)),
                  board.right_frame.animate.set_fill(GREY, opacity=0.25), run_time=0.53)
        self.play(Create(pin), FadeIn(rival), run_time=0.83)
        self.at("more time could lift scores")
        self.play(
            Circumscribe(fills[1], color=ORANGE, buff=0.065, stroke_width=4, time_width=1.6),
            board.right_frame.animate.set_fill(ORANGE, opacity=0.38),
            run_time=2.25,
        )
        self.at("test cause fairly")
        self.play(FadeOut(VGroup(unclear, rival, pin, ring)),
                  Transform(fills[1], timer_fill(RIGHT_X, SHORT_TIME)),
                  board.right_frame.animate.set_fill(GREY, opacity=0.24),
                  run_time=1.48)
        self.at("one factor can change")
        self.play(Indicate(sounds[0], scale_factor=1.13, color=TEAL),
                  board.left_frame.animate.set_fill(TEAL, opacity=0.42), run_time=0.97)
        self.at("other steps stay matched")
        matched = heading("Matched conditions")
        self.play(FadeIn(matched), board.left_frame.animate.set_fill(TEAL, opacity=0.24),
                  run_time=0.94)
        self.finish()


class S10ReturnAndHandoff(SpokenScene):
    def construct(self):
        board = panels("Chatter", "Quiet")
        track = panels("Jogging", "Seated")
        sounds, furniture = room_sounds(), track_furniture().set_z_index(0)
        books, cases, fills = room_tools()
        students, track_class = mixed_students().set_z_index(2), track_students()
        matched = heading("Matched conditions")
        schematic = scope()
        self.add(board, sounds, students, books, cases, fills, matched, schematic)

        self.at("return to our track puzzle")
        self.play(FadeOut(VGroup(sounds, books, cases, fills, matched)), run_time=0.55)
        self.play(swap(board.left_head, track.left_head), swap(board.right_head, track.right_head),
                  FadeIn(furniture), run_time=1.03)
        gold = [s for i, s in enumerate(students) if i % 2 == 0]
        blue = [s for i, s in enumerate(students) if i % 2 == 1]
        self.at("watching self")
        self.play(*[token.animate.move_to(target) for token, target in zip(gold + blue, track_class)],
                  run_time=1.54)
        self.at("shows a pattern")
        pattern = heading("Pattern only", BLUE)
        outline = plate(12.98, 5.71, BLUE, point(0, -0.005), fill=0, stroke=3)
        observed_slots, observed_bars = track_scores()
        self.play(Create(outline), FadeIn(pattern), FadeIn(observed_slots),
                  *[GrowFromEdge(bar, DOWN) for bar in observed_bars], run_time=0.85)
        self.at("starting alertness")
        key = alertness_key(compact=True)
        self.play(FadeIn(key), run_time=0.68)
        self.play(
            Circumscribe(VGroup(*gold), color=GOLD, buff=0.15, stroke_width=4),
            Circumscribe(VGroup(*blue), color=BLUE, buff=0.15, stroke_width=4),
            run_time=1.24,
        )

        self.at("random assignment")
        coin_at = point(0, -0.70)
        coin = coin_face(coin_at)
        random = heading("Random assignment", ORANGE)
        counts = [0, 0]
        targets = []
        for _, side, _ in room_destinations(SECOND_FLIPS):
            targets.append(track_position(counts[side]) if side == 0 else bench_position(counts[side]))
            counts[side] += 1
        self.play(
            FadeOut(VGroup(outline, observed_slots, observed_bars)), swap(pattern, random),
            FadeIn(coin, shift=UP * 0.54),
            LaggedStart(*[t.animate.move_to(dest) for t, dest in zip(students, targets)], lag_ratio=0.14),
            run_time=1.07,
        )
        self.at("matched control group", lead=0.05)
        timers = VGroup(*[check_bar(x, -0.96, 2.5) for x in ROOM_X])
        self.play(FadeOut(coin), GrowFromCenter(timers), run_time=0.91)
        self.at("one changed factor")
        one = heading("One changed factor", TEAL)
        self.play(swap(random, one), run_time=0.68)
        slots, _ = track_scores()
        self.at("test whether running")
        self.play(LaggedStart(*[GrowFromCenter(slot) for slot in slots], lag_ratio=0.40),
                  run_time=1.40)
        self.at("when is observation")
        badge = boxed_label("Observational study", color=BLUE, size=38, pad=0.25,
                            fill_opacity=0.20).move_to(point(0, 0.58))
        mark = T("?", 48, BLUE, weight=BOLD).move_to(point(0, -0.75))
        observation_frame = plate(12.66, TOP - BOTTOM, BLUE, point(0, (TOP + BOTTOM) / 2),
                                  fill=0.24, stroke=3).set_z_index(-1)
        self.play(FadeOut(VGroup(students, furniture, timers, slots, key, one, board.left_frame,
                                 board.right_frame, track.left_head, track.right_head, schematic)),
                  FadeIn(observation_frame),
                  run_time=0.48)
        self.play(FadeIn(badge), FadeIn(mark), run_time=1.33)
        self.finish()


class S11End(EndCard):
    LINE = "Observation reveals patterns; controlled experiments change one factor to test cause."
