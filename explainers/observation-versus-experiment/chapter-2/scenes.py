"""Observation vs. Experiment, chapter 2.

Blue records everyday behavior, teal marks an assigned change, grey marks
matched conditions, gold marks measured outcomes, and orange marks chance or
a limit of the evidence.
"""

from bp_parts import *
from bp_style import EndCard

OBS_X, EXP_X = -3.12, 3.12
RUN_MEAN, SEAT_MEAN = 47.9, 43.0
RUN_N, SEAT_N = 26, 25
GAP = round(RUN_MEAN - SEAT_MEAN, 1)
PERCENT = 100 * GAP / SEAT_MEAN
QUESTION = "Why might scores rise?"


def point(x, y):
    return np.array([x, y, 0.0])


def label(text, x=0, y=3.26, *, size=36, color=TEXT):
    return T(text, size, color).move_to(point(x, y))


def panel(color, width=12.42, height=5.62, x=0, y=0, fill=0.23):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.22,
        stroke_color=color, stroke_width=2.5, fill_color=color, fill_opacity=fill,
    ).move_to(point(x, y))


def tag(text, x, y, color=TEXT):
    return boxed_label(text, color, size=30, min_size=28, pad=0.17).move_to(point(x, y))


def study_board():
    board = TwoPanel("Observational study", "Controlled experiment",
                     colors=(BLUE, TEAL), top=2.81, bottom=-2.81, width=12.42, gap=0.46, size=36)
    board.left_frame.set_fill(BLUE, 0.24)
    board.right_frame.set_fill(TEAL, 0.24)
    return board


def clipboard(x, y, scale=1):
    paper = RoundedRectangle(width=2.05, height=2.55, corner_radius=0.16,
                             color=BLUE, stroke_width=4, fill_color=BG, fill_opacity=0.8)
    clip = RoundedRectangle(width=0.91, height=0.37, corner_radius=0.1,
                            stroke_color=BLUE, fill_color=BLUE, fill_opacity=1).move_to(UP * 1.23)
    rules = VGroup(*[
        Line(point(-0.60, row), point(0.64, row), color=BLUE, stroke_width=4)
        for row in (0.65, 0.21, -0.23, -0.67)
    ])
    return VGroup(paper, clip, rules).scale(scale).move_to(point(x, y))


def guiding_clipboard():
    return clipboard(OBS_X, .08, 1.08)


def experiment_icon(x, y):
    rows = VGroup(*[
        RoundedRectangle(width=2.65, height=0.39, corner_radius=0.15, color=GREY,
                         stroke_width=2, fill_color=GREY, fill_opacity=0.68).move_to(point(x, row))
        for row in (y - 0.61, y)
    ])
    change = RoundedRectangle(width=2.65, height=0.39, corner_radius=0.15,
                              color=TEAL, stroke_width=3, fill_color=TEAL,
                              fill_opacity=0.92).move_to(point(x, y + 0.61))
    return VGroup(rows, change)


def coin(x, y, radius=0.6):
    face = Circle(radius=radius, color=ORANGE, stroke_width=4,
                  fill_color=ORANGE, fill_opacity=0.44)
    rim = Circle(radius=radius * 0.72, color=ORANGE, stroke_width=2)
    slash = Line(DL * radius * 0.30, UR * radius * 0.30, color=ORANGE, stroke_width=4)
    return VGroup(face, rim, slash).move_to(point(x, y))


def flip_token(token, half_turns):
    full_width = token.width
    return UpdateFromAlphaFunc(
        token,
        lambda mob, alpha: mob.stretch_to_fit_width(
            full_width * (0.15 + 0.85 * abs(np.cos(PI * half_turns * alpha)))
        ),
    )


def limit_frame():
    return RoundedRectangle(width=12.94, height=6.0, corner_radius=0.28, color=ORANGE, stroke_width=4)


def shield(x, y):
    return Polygon(point(-1, .77), point(0, 1.08), point(1, .77), point(.77, -.47),
                   point(0, -1.02), point(-.77, -.47), color=ORANGE, stroke_width=4,
                   fill_color=ORANGE, fill_opacity=.47).move_to(point(x, y))


def bloom_branch():
    twigs = VMobject(color=BLUE, stroke_width=9)
    twigs.set_points_as_corners([point(-4.5, -1.65), point(-3.4, -0.73), point(-2.35, 0.22),
                                point(-1.4, 0.83), point(-0.10, 1.45)])
    sprays = [
        ((-3.4, -.73), (-4.17, .25)), ((-3.0, -.37), (-3.1, 1.25)),
        ((-2.35, .22), (-1.93, 1.62)), ((-2.35, .22), (-1.28, -.30)),
        ((-1.4, .83), (-.62, .23)), ((-1.08, .98), (-.91, 1.76)),
        ((-3.02, -.046), (-3.47, .22)), ((-3.055, .521), (-2.34, .78)),
    ]
    stems = VGroup(twigs, *[Line(point(*a), point(*b), color=BLUE, stroke_width=5) for a, b in sprays])
    blooms = VGroup()
    open_tips = [(-4.17, .25), (-3.1, 1.25), (-1.93, 1.62), (-1.28, -.30), (-.1, 1.45),
                 (-3.47, .22), (-2.34, .78)]
    for x, y in open_tips:
        flower = VGroup(*[
            Circle(radius=.143, stroke_width=0, fill_color=GOLD, fill_opacity=.92)
            .move_to(.142 * np.array([np.cos(a), np.sin(a), 0]))
            for a in np.linspace(0, TAU, 5, endpoint=False)
        ], Dot(radius=.085, color=BG))
        blooms.add(flower.move_to(point(x, y)))
    for x, y in ((-.62, .23), (-.91, 1.76), (-2.83, -.22)):
        blooms.add(Ellipse(width=.22, height=.34, stroke_color=GOLD, stroke_width=2,
                           fill_color=GOLD, fill_opacity=.35).rotate(-.5).move_to(point(x, y)))
    return VGroup(stems, blooms)


def calendar():
    strip = panel(BLUE, width=5.08, height=1.56, x=2.90, y=.08, fill=.14)
    top = Line(point(.36, .43), point(5.44, .43), stroke_width=2, color=BLUE)
    dividers = VGroup(*[Line(point(x, -.68), point(x, .43), color=BLUE, stroke_width=1.4)
                        for x in (1.36, 2.39, 3.42, 4.44)])
    return VGroup(strip, top, dividers)


def students_at(x, y, count, *, columns=9, spacing=.27):
    rows = (count + columns - 1) // columns
    return VGroup(*[
        Dot(point(x + (i % columns - (columns - 1) / 2) * spacing,
                  y + ((rows - 1) / 2 - i // columns) * spacing),
            radius=.085, color=TEXT)
        for i in range(count)
    ])


def break_lanes(title_left="Running outdoors: 26", title_right="Seated indoors: 25"):
    lanes = TwoPanel(title_left, title_right, colors=(TEAL, GREY),
                     top=1.02, bottom=-2.56, width=11.82, gap=.45, size=32)
    lanes.left_frame.set_fill(TEAL, .24)
    lanes.right_frame.set_fill(GREY, .24)
    lanes.left_head.set_color(TEXT)
    lanes.right_head.set_color(TEXT)
    return lanes


def number_sheet(x, y, width=2.9, height=2.95, path=(0, 1, 2, 3, 4)):
    paper = panel(GOLD, width=width, height=height, x=x, y=y, fill=.33)
    sites = [(-.31, .23), (.28, .31), (.08, -.03), (-.28, -.26), (.28, -.28), (-.08, .35)]
    points = [point(x + u * width, y + v * height) for u, v in sites]
    dots = VGroup(*[Dot(p, radius=.086, color=GOLD) for p in points])
    route = VMobject(color=GOLD, stroke_width=5)
    route.set_points_as_corners([points[i] for i in path])
    return VGroup(paper, dots), route, points[path[-1]]


def attention_stack():
    centers = [(-4.05, -.15), (-1.75, -.15), (.55, -.15), (2.85, -.15)]
    paths = [(0, 1, 2, 3, 4), (3, 0, 5, 1, 2), (1, 5, 0, 2, 4), (4, 2, 3, 0, 5)]
    return [number_sheet(*p, width=1.98, height=3.50, path=path)
            for p, path in zip(centers, paths)]


def clock_face(x, y, radius, color=GOLD):
    center = point(x, y)
    face = Circle(radius=radius, color=color, stroke_width=4, fill_color=color,
                  fill_opacity=.19).move_to(center)
    marks = VGroup(*[
        Line(center + .77 * radius * v, center + .91 * radius * v, color=color, stroke_width=3)
        for v in (UP, RIGHT, DOWN, LEFT)
    ])
    hand = Line(center, center + UP * radius * .70, color=color, stroke_width=5)
    return VGroup(face, marks, Dot(center, radius=.065, color=color)), hand


def mean_chart():
    """Cohort means from the lesson table, mapped linearly to a 0–60 axis."""
    plot = Plot(box=(-4.75, 5.57, -1.99, 2.40), xr=(0, 60), yr=(0, 1),
                xticks=(0, 10, 20, 30, 40, 50, 60), size=28, color=GREY, stroke=2.5)
    bars, labels, scores = [], [], []
    for y, color, mean, group, count in ((1.21, TEAL, RUN_MEAN, "Running", RUN_N),
                                           (-.77, GREY, SEAT_MEAN, "Seated", SEAT_N)):
        x0, x1 = plot.pt(0, 0)[0], plot.pt(mean, 0)[0]
        bar = RoundedRectangle(width=x1 - x0, height=1.38, corner_radius=.10,
                               stroke_color=color, stroke_width=5, fill_color=GOLD,
                               fill_opacity=.73).move_to(point((x0 + x1) / 2, y))
        bars.append(bar)
        label_y = y + (1.10 if group == "Running" else 1.0)
        labels.append(label(f"{group}: {count}", x=-3.45, y=label_y, size=32, color=color))
        scores.append(M(f"{mean:.1f}", 36, TEXT).move_to(point(x1 + .82, y)))
    return plot, VGroup(*bars), VGroup(*labels), VGroup(*scores)


def mean_title():
    return label("2020 study means")


def gap_bracket(plot):
    x0, x1 = plot.pt(SEAT_MEAN, 0)[0], plot.pt(RUN_MEAN, 0)[0]
    return VGroup(
        Line(point(x0, .18), point(x1, .18), color=ORANGE, stroke_width=5),
        *[Line(point(x, .03), point(x, .34), color=ORANGE, stroke_width=4) for x in (x0, x1)],
    )


def gap_fill(plot):
    x0, x1 = plot.pt(SEAT_MEAN, 0)[0], plot.pt(RUN_MEAN, 0)[0]
    return Rectangle(width=x1 - x0 - .09, height=1.18, stroke_width=0,
                     fill_color=GOLD, fill_opacity=.94).move_to(point((x0 + x1) / 2 - .03, 1.21))


def math_line(parts, size=39):
    return VGroup(*[M(text, size, color) for text, color in parts]).arrange(RIGHT, buff=.30).move_to(DOWN * 3.16)


def timing_board():
    frame = TwoPanel("Before break", "After break", colors=(GREY, GOLD),
                     top=2.76, bottom=-2.65, width=12.42, gap=.46, size=34)
    frame.left_frame.set_fill(GREY, .22)
    frame.right_frame.set_fill(GOLD, .23)
    left, left_route, _ = number_sheet(OBS_X, .05, width=3.45, height=2.85)
    right, right_route, _ = number_sheet(EXP_X, .05, width=3.45, height=2.85)
    return frame, left, right, left_route, right_route


def predict_question():
    card = question_card(QUESTION, y=3.30, size=38)
    card.question.set_x(0)
    return card.question


def question_mark():
    return label("?", x=5.21, y=1.55, size=56, color=GOLD)


def no_before_sheet(sheet):
    center = sheet.get_center()
    return VGroup(*[Line(center - offset, center + offset, color=ORANGE, stroke_width=7)
                    for offset in (.72 * UR, .72 * UL)])


class S00LinkAndHook(SpokenScene):
    def construct(self):
        board = study_board()
        observe = clipboard(OBS_X, -.24, 1.16)
        experiment = experiment_icon(EXP_X, -.24)
        scope = scope_tag(size=28)
        question = question_card("Weaker science?", y=3.30, color=TEXT, size=36).question.set_x(0)
        left = VGroup(board.left_frame, board.left_head, observe)
        strike = Line(question.get_left() + LEFT * .18, question.get_right() + RIGHT * .18,
                      color=ORANGE, stroke_width=5).shift(DOWN * .012)
        strike.layout_ok = "covered"  # Deliberate strike-through of the opening misconception.
        limit = limit_frame()

        self.add(board, observe, experiment, scope)
        self.at("experiments test cause")
        self.play(experiment[1].animate.set_fill(TEAL, .40), run_time=.62, rate_func=there_and_back)
        self.at("is observation weaker")
        self.play(left.animate.set_opacity(.32), FadeIn(question), run_time=.88)
        self.at("now")  # The alignment transcribed the spoken "No" as "Now."
        self.play(Create(strike), run_time=.32)
        self.play(FadeOut(question), FadeOut(strike), run_time=.42)
        self.play(left.animate.become(VGroup(study_board().left_frame, study_board().left_head,
                                            clipboard(OBS_X, -.24, 1.16))), run_time=1.0)
        self.at("many behavior questions")
        obstacle = shield(0, -.25).scale(.76)
        self.play(DrawBorderThenFill(obstacle), run_time=1.0)
        self.at("cannot safely")
        self.play(board.right_frame.animate.set_fill(TEAL, .08),
                  obstacle.animate.set_fill(ORANGE, .82), run_time=1.67)
        self.at("and even a fair experiment")
        self.play(FadeOut(obstacle), Create(limit),
                  board.right_frame.animate.set_fill(TEAL, .24), run_time=1.52)
        self.at("shows what it actually tested")
        self.play(limit.animate.set_stroke(width=6), run_time=.92, rate_func=there_and_back)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Observation vs. Experiment"
    TITLE = "Picking the Right Design and Reading Fair-Test Data"

    def construct(self):
        title = fit_text(self.TITLE, max_w=12.1, size=44, min_size=36, font=TITLE_FONT).move_to(UP * 3.32)
        lesson = label(self.LESSON, y=-3.25, size=28, color=TEXT)
        board = study_board()
        token = coin(0, -.24, radius=.53)
        self.add(board, clipboard(OBS_X, -.24, 1.16), experiment_icon(EXP_X, -.24))
        self.play(FadeIn(title), FadeIn(lesson), GrowFromCenter(token), run_time=.48)
        self.wait(max(.1, self.narration_s - self.elapsed()))


class S02WhenObservationWins(SpokenScene):
    def construct(self):
        frame = panel(BLUE)
        title = label("Observational study", color=BLUE)
        record = clipboard(-2.90, .25, 1.18)
        obstacle = shield(.59, .06)
        token = coin(3.34, .06, radius=.73)
        branch = bloom_branch()
        dates = calendar()
        marker = Dot(point(4.95, -.13), radius=.205, color=GOLD)
        trend = tag("Earlier on average", 2.92, -1.29, BLUE)

        carried = VGroup(study_board(), clipboard(OBS_X, -.24, 1.16), experiment_icon(EXP_X, -.24))
        self.add(carried, scope_tag(size=28))
        self.at("changing a factor")
        self.play(FadeOut(carried), FadeIn(frame), run_time=.60)
        self.play(FadeIn(record), FadeIn(token), FadeIn(title), run_time=.44)
        self.at("unsafe or unethical")
        self.play(DrawBorderThenFill(obstacle), run_time=.76)
        block = tag("Unsafe or unethical", .59, -1.58, ORANGE)
        self.play(FadeIn(block), run_time=.38)
        self.at("researchers can still record")
        self.play(FadeOut(obstacle), FadeOut(token), FadeOut(block), run_time=.45)
        record_tag = tag("Record behavior", -2.90, -2.17, BLUE)
        rules = record[2].copy().set_stroke(width=7)
        self.play(FadeIn(record_tag), Create(rules), run_time=.85)
        self.remove(rules)
        self.at("washington observers recorded")
        self.play(FadeOut(record_tag), ReplacementTransform(record, branch[0]), run_time=1.30)
        self.at("peak cherry bloom")
        self.play(LaggedStart(*[GrowFromCenter(b) for b in branch[1]], lag_ratio=.15), run_time=1.32)
        self.at("about 70 percent")
        amount = tag("About 70% open", 2.95, 1.42, GOLD)
        self.play(FadeIn(amount), run_time=.62)
        self.at("over decades")
        self.play(Create(dates), FadeIn(marker), run_time=1.24)
        self.at("shifted earlier on average")
        self.play(marker.animate.move_to(point(1.88, -.13)), run_time=1.35)
        self.play(FadeIn(trend), run_time=.48)
        self.at("the dates alone")
        boundary = tag("Cause still unknown", 2.92, -2.14, ORANGE)
        self.play(FadeIn(boundary), run_time=.70)
        self.finish()


class S03GuidingIdea(SpokenScene):
    def construct(self):
        board = study_board()
        observe = guiding_clipboard()
        experiment = experiment_icon(EXP_X, -.24)
        outline = limit_frame()
        title = label("Match design to question", y=3.39)
        limits = label("Check evidence limits", y=-3.32, size=32, color=ORANGE)
        record = tag("Record naturally", OBS_X, -2.18, BLUE)
        record.label.set_color(TEXT)
        token = coin(EXP_X - 1.38, .02, radius=.59)
        by_chance = label("Assign by chance", x=EXP_X + 1.04, y=.02, size=30, color=ORANGE)
        change = tag("Change one factor", EXP_X, -1.20, TEAL)
        match = tag("Match other steps", EXP_X, -2.18, TEXT)

        self.add(panel(BLUE), label("Observational study", color=BLUE), bloom_branch(),
                 calendar(), Dot(point(1.88, -.13), radius=.205, color=GOLD),
                 tag("About 70% open", 2.95, 1.42, GOLD), tag("Earlier on average", 2.92, -1.29, BLUE),
                 tag("Cause still unknown", 2.92, -2.14, ORANGE), scope_tag(size=28))
        self.at("that gives us")
        previous = VGroup(*self.mobjects)
        self.play(FadeOut(previous), run_time=.35)
        self.play(FadeIn(board), FadeIn(observe), FadeIn(experiment), run_time=.66)
        self.at("match the study design")
        self.play(Write(title), board.left_frame.animate.set_fill(BLUE, .35),
                  board.right_frame.animate.set_fill(TEAL, .35), run_time=1.30)
        self.at("keep conclusions within")
        self.play(Create(outline), board.left_frame.animate.set_fill(BLUE, .24),
                  board.right_frame.animate.set_fill(TEAL, .24), run_time=1.46)
        self.at("evidence actually tested")
        self.play(FadeIn(limits), run_time=.61)
        self.at("use observation")
        rules = observe[2].copy().set_stroke(width=7)
        self.play(Create(rules), board.left_frame.animate.set_fill(BLUE, .39), run_time=1.24)
        self.remove(rules)
        self.play(FadeIn(record), run_time=.6)
        self.at("unethical or impossible")
        self.play(record.box.animate.set_fill(BLUE, .40),
                  board.left_frame.animate.set_fill(BLUE, .29), run_time=1.34)
        self.at("a fair experiment")
        self.play(FadeOut(experiment), GrowFromCenter(token),
                  board.left_frame.animate.set_fill(BLUE, .24),
                  board.right_frame.animate.set_fill(TEAL, .39), run_time=.72)
        self.at("assigns")
        self.play(FadeIn(by_chance), run_time=.44)
        self.at("one safe change")
        self.play(FadeIn(change), run_time=.58)
        self.at("by chance")
        self.play(flip_token(token, 2), run_time=.67)
        self.at("matches other steps", lead=0)
        bars = experiment[0].move_to(point(EXP_X, .38))
        self.play(FadeOut(token), FadeOut(by_chance), run_time=.32)
        self.play(LaggedStart(*[GrowFromCenter(b) for b in bars], lag_ratio=.28), FadeIn(match), run_time=.60)
        self.finish()


class S04BreakStudySetup(SpokenScene):
    def construct(self):
        study = panel(TEAL)
        title = label("2020 break study", color=TEAL)
        sample = students_at(0, .45, RUN_N + SEAT_N, columns=13, spacing=.35)
        sample_tag = tag("51 students", 0, 1.79, TEAL)
        lanes = break_lanes()
        token = coin(0, 1.83, .49)
        run_group = students_at(-3.05, -1.04, RUN_N)
        sit_group = students_at(3.05, -1.04, SEAT_N)
        break_time = label("10-minute breaks", y=-3.24, size=32)
        leader = Dot(point(-3.05, -1.86), radius=.14, color=TEAL)
        leader_tag = label("Leader", x=-3.05, y=-2.21, size=28)
        run_icon, sit_icon = break_activity_icons()

        self.add(study_board(), guiding_clipboard(), experiment_icon(EXP_X, -.24))
        self.at("now test that rule")
        prior = VGroup(*self.mobjects)
        self.play(FadeOut(prior), run_time=.44)
        self.play(DrawBorderThenFill(study), FadeIn(title), run_time=1.25)
        self.at("real break study")
        self.play(LaggedStart(*[GrowFromCenter(d) for d in sample], lag_ratio=.027), run_time=3.69)
        self.at("sorted 51")
        self.play(FadeIn(sample_tag), sample.animate.scale(.67).move_to(point(0, .85)), run_time=.82)
        self.at("by chance")
        self.play(swap(sample_tag, token, run_time=.43))
        self.play(flip_token(token, 3), run_time=.82)
        self.at("10 minute breaks")
        self.play(FadeIn(lanes.left_frame), FadeIn(lanes.right_frame), FadeIn(break_time), run_time=.68)
        self.play(
            LaggedStart(
                ReplacementTransform(VGroup(*sample[:RUN_N]), run_group, path_arc=-.40),
                ReplacementTransform(VGroup(*sample[RUN_N:]), sit_group, path_arc=.40),
                lag_ratio=.25,
            ),
            run_time=1.42,
        )
        self.at("26 ran outdoors")
        self.play(FadeIn(lanes.left_head), FadeIn(run_icon), lanes.left_frame.animate.set_fill(TEAL, .43),
                  run_group.animate.shift(RIGHT * .53), run_time=.82)
        self.at("with a leader")
        self.play(GrowFromCenter(leader), FadeIn(leader_tag), run_time=.68)
        self.at("25 stayed seated indoors")
        self.play(FadeIn(lanes.right_head), FadeIn(sit_icon), lanes.left_frame.animate.set_fill(TEAL, .24),
                  lanes.right_frame.animate.set_fill(GREY, .43), run_time=1.07)
        self.finish()


class S04AttentionTest(SpokenScene):
    def construct(self):
        study = panel(TEAL)
        lanes = break_lanes()
        start = VGroup(lanes, label("2020 break study", color=TEAL),
                       students_at(-2.52, -1.04, RUN_N), students_at(3.05, -1.04, SEAT_N),
                       Dot(point(-3.05, -1.86), radius=.14, color=TEAL),
                       label("Leader", x=-3.05, y=-2.21, size=28),
                       label("10-minute breaks", y=-3.24, size=32), coin(0, 1.83, .49), *break_activity_icons())
        sheets = attention_stack()
        papers = VGroup(*[sheet for sheet, _, _ in sheets])
        timer, hand = clock_face(4.78, -.15, .74)
        title = label("Visual attention", color=GOLD)
        average = label("Average of four highest numbers", y=-3.20, size=32, color=GOLD)
        marks = VGroup(*[Circle(radius=.18, color=TEXT, stroke_width=4).move_to(p)
                         for _, _, p in sheets])

        lanes.right_frame.set_fill(GREY, .43)
        self.add(study, start)
        self.at("right after the break")
        self.play(FadeOut(start), run_time=.52)
        self.play(LaggedStart(*[FadeIn(paper, shift=UP * .18) for paper in papers], lag_ratio=.18),
                  FadeIn(timer), FadeIn(hand), run_time=1.30)
        self.at("connected numbers")
        self.play(Create(sheets[0][1]), papers[0][0].animate.set_fill(GOLD, .66),
                  Rotate(hand, -PI / 2, about_point=timer.get_center()), run_time=2.25)
        self.add(scope_tag(size=28))
        self.at("visual attention")
        self.play(FadeIn(title), run_time=.66)
        self.at("how quickly students found")
        self.play(
            LaggedStart(*[AnimationGroup(Create(route), sheet[0].animate.set_fill(GOLD, .66))
                          for sheet, route, _ in sheets[1:]], lag_ratio=.62),
            Rotate(hand, -3 * PI / 2, about_point=timer.get_center()),
            run_time=3.33,
        )
        self.at("scores averaged")
        self.play(
            LaggedStart(*[AnimationGroup(Create(mark), paper[0].animate.set_fill(GOLD, .36))
                          for mark, paper in zip(marks, papers)], lag_ratio=.45, run_time=1.51),
            Write(average, run_time=.80),
        )
        self.finish()


class S05ShowMath(SpokenScene):
    def construct(self):
        plot, bars, groups, scores = mean_chart()
        title = mean_title()
        formula = label("Gap = Running − Seated", color=GOLD)
        equation = math_line([
            (f"{RUN_MEAN:.1f}", TEAL), ("−", TEXT), (f"{SEAT_MEAN:.1f}", TEXT),
            ("=", TEXT), (f"{GAP:.1f} points", GOLD),
        ])
        bracket = gap_bracket(plot)

        self.add(plot, title)
        self.at("runners averaged")
        self.play(FadeIn(groups[0]), GrowFromEdge(bars[0], LEFT), run_time=1.35)
        self.at(".9.")
        self.play(FadeIn(scores[0]), run_time=.50)
        self.at("seated students averaged")
        self.play(FadeIn(groups[1]), GrowFromEdge(bars[1], LEFT), run_time=1.28)
        self.at(".0.")
        self.play(FadeIn(scores[1]), run_time=.50)
        self.at("subtract the seeded average")
        self.play(swap(title, formula, run_time=1.10),
                  bars[1].animate.set_fill(GOLD, .38), run_time=1.10)
        self.at("from the running average")
        self.play(Create(bracket), bars[0].animate.set_fill(GOLD, .38),
                  run_time=1.32)
        self.at("47 .9 minus")
        self.play(FadeIn(equation[0]), run_time=.53)
        self.at("minus 43")
        self.play(FadeIn(equation[1]), FadeIn(equation[2]), run_time=.68)
        self.at("equals 4 .9")
        difference = gap_fill(plot)
        self.play(FadeIn(equation[3]), FadeIn(equation[4]), FadeIn(difference), run_time=.94)
        self.finish()


class S05PercentGap(SpokenScene):
    def construct(self):
        plot, bars, groups, scores = mean_chart()
        subtraction = label("Gap = Running − Seated", color=GOLD)
        prior = math_line([
            (f"{RUN_MEAN:.1f}", TEAL), ("−", TEXT), (f"{SEAT_MEAN:.1f}", TEXT),
            ("=", TEXT), (f"{GAP:.1f} points", GOLD),
        ])
        division = label("Gap ÷ Seated × 100", color=GOLD)
        equation = math_line([
            (f"{GAP:.1f}", GOLD), ("÷", TEXT), (f"{SEAT_MEAN:.1f}", TEXT),
            ("× 100", TEXT), ("≈", TEXT), (f"{PERCENT:.0f}%", GOLD),
        ])
        higher = label("Higher than seated", x=2.92, y=2.35, size=30, color=GOLD)
        bracket = gap_bracket(plot)

        for bar in bars:
            bar.set_fill(GOLD, .38)
        difference = gap_fill(plot)
        self.add(plot, bars, groups, scores, subtraction, prior, bracket, difference)
        self.at("percent increase")
        self.play(FadeOut(prior), run_time=.62)
        self.at("divide the gap")
        self.play(swap(subtraction, division, run_time=1.23),
                  bars[1].animate.set_fill(GOLD, .76), run_time=1.23)
        self.at("then multiply")
        work = panel(GOLD, width=9.55, height=.86, y=-3.16, fill=.32)
        self.play(DrawBorderThenFill(work), run_time=1.20)
        self.at("4 .9 divided")
        self.play(FadeIn(equation[0]), difference.animate.set_fill(ORANGE, .98),
                  bars[0].animate.set_fill(GOLD, .19), run_time=.80)
        self.at("divided by 43")
        self.play(FadeIn(equation[1]), FadeIn(equation[2]),
                  bars[1].animate.set_fill(GOLD, .90), run_time=.90)
        self.at("times 100")
        self.play(FadeIn(equation[3]), run_time=.75)
        self.at("about 11 percent")
        self.play(FadeIn(equation[4]), FadeIn(equation[5]),
                  work.animate.set_fill(GOLD, .19), bars[0].animate.set_fill(GOLD, .73), run_time=.74)
        self.play(FadeIn(higher), run_time=.42)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        frame, left, right, _, _ = timing_board()
        plot, bars, groups, scores = mean_chart()
        chart = VGroup(plot, bars, groups, scores, gap_bracket(plot), mean_title())
        title = label("2020 break study")
        cross = no_before_sheet(left)

        self.add(chart)
        self.at("now spot a design puzzle")
        self.play(FadeOut(chart), run_time=.46)
        self.play(FadeIn(frame), FadeIn(title), run_time=.67)
        left[0].set_fill(GOLD, .055).set_stroke(opacity=.33)
        left[1].set_opacity(.20)
        right[0].set_fill(GOLD, .07).set_stroke(opacity=.43)
        right[1].set_opacity(.26)
        self.play(LaggedStart(FadeIn(left, shift=RIGHT * .48), FadeIn(right, shift=LEFT * .48),
                              lag_ratio=.55), run_time=1.54)
        self.at("measured visual attention")
        self.play(Transform(right, timing_board()[2]), run_time=1.15)
        self.at("never before it")
        self.play(Create(cross), frame.left_frame.animate.set_fill(GREY, .10), run_time=.81)
        self.at("timed sheets before and after")
        self.play(FadeOut(cross), Transform(left, timing_board()[1]),
                  frame.left_frame.animate.set_fill(GREY, .22), run_time=1.35)
        self.at("what might lift second")
        self.play(swap(title, predict_question(), run_time=1.32))
        self.at("without running")
        self.play(Write(question_mark()), right[0].animate.set_fill(GOLD, .65),
                  frame.right_frame.animate.set_fill(GOLD, .39),
                  run_time=self.narration_s + .36 - self.elapsed(), rate_func=linear)
        self.finish()


class S07PredictPause(NarratedScene):
    def construct(self):
        frame, left, right, _, _ = timing_board()
        right[0].set_fill(GOLD, .65)
        frame.right_frame.set_fill(GOLD, .39)
        self.add(frame, left, right, predict_question(), question_mark())
        self.wait(self.narration_s)


class S08Reveal(SpokenScene):
    def construct(self):
        frame, left, right, left_route, right_route = timing_board()
        question, mark = predict_question(), question_mark()
        practice = label("Practice effect", color=GOLD)
        possible = label("Possible practice effect", y=-3.22, size=32, color=GOLD)
        flag = tag("Starting skill unmeasured", OBS_X, -2.10, ORANGE)
        pointer = Dot(left_route.get_start(), radius=.142, color=GOLD)
        dashed = no_before_sheet(left)
        dashed.set_stroke(opacity=.82)

        right[0].set_fill(GOLD, .65)
        frame.right_frame.set_fill(GOLD, .39)
        self.add(frame, left, right, question, mark)
        self.at("practice")
        self.play(swap(question, practice, run_time=.53), FadeOut(mark),
                  right[0].animate.set_fill(GOLD, .33), left[0].animate.set_fill(GOLD, .53),
                  frame.right_frame.animate.set_fill(GOLD, .23), run_time=.72, rate_func=linear)
        self.at("getting used to")
        self.add(pointer)
        self.play(Create(left_route), MoveAlongPath(pointer, left_route),
                  left[0].animate.set_fill(GOLD, .68), run_time=1.49, rate_func=linear)
        self.at("could lift second scores")
        self.play(FadeIn(possible), pointer.animate.move_to(right_route.get_start()), run_time=.28)
        self.play(Create(right_route), MoveAlongPath(pointer, right_route),
                  right[0].animate.set_fill(GOLD, .68), run_time=.83, rate_func=linear)
        self.remove(pointer)
        self.at("skipped the test before")
        self.play(FadeOut(left_route), left.animate.set_opacity(.20), run_time=1.0)
        self.play(Create(dashed), run_time=.73)
        self.at("possible practice effect")
        self.play(FadeOut(right_route), right[0].animate.set_fill(GOLD, .33), run_time=1.15)
        self.at("yet skipping it")
        self.play(FadeOut(possible), run_time=.50)
        self.at("starting visual attention")
        self.play(FadeIn(flag, shift=UP * .12), frame.left_frame.animate.set_fill(ORANGE, .34),
                  run_time=1.24)
        self.at("chance head start")
        self.play(frame.left_frame.animate.set_fill(ORANGE, .19),
                  frame.left_head.animate.set_color(TEXT),
                  flag.box.animate.set_fill(ORANGE, .37), flag.label.animate.set_color(TEXT), run_time=1.27)
        self.finish()


def score_clusters(plot):
    """Illustrative spreads only, with no claimed observations or variance."""
    clusters = VGroup()
    pattern = [(-9, -.19), (-7, .17), (-5, -.38), (-4, .35), (-3, -.05), (-2, .18),
               (-1, -.28), (0, .40), (1, -.03), (2, -.34), (3, .29), (5, .13), (7, -.16), (9, .25)]
    for mean, y, color in ((RUN_MEAN, 1.21, TEAL), (SEAT_MEAN, -.77, GREY)):
        cloud = VGroup(*[Dot(point(plot.pt(mean + dx, 0)[0], y + dy), radius=.127, color=GOLD)
                         for dx, dy in pattern])
        average = Line(point(plot.pt(mean, 0)[0], y - .60),
                       point(plot.pt(mean, 0)[0], y + .60), color=color, stroke_width=5)
        clusters.add(VGroup(average, cloud))
    return clusters


def activity_icon(x, y, color, seated=False):
    joints = {
        "head": (.13, .98), "shoulder": (0, .56), "hip": (-.32, -.04),
        "hands": (.77, .53), "elbow": (.41, .18), "knee": (.47, -.25), "foot": (.87, -.78),
        "other_hand": (-.65, -.04), "other_elbow": (-.44, .36),
        "other_knee": (-.63, -.58), "other_foot": (-1.06, -.47),
    }
    if seated:
        joints.update(head=(-.18, .98), shoulder=(-.22, .57), hip=(-.22, -.18),
                      elbow=(.09, .12), hands=(.43, -.11), knee=(.58, -.18), foot=(.60, -.86),
                      other_hand=(.22, -.09), other_elbow=(-.02, .07),
                      other_knee=(.39, -.18), other_foot=(.40, -.86))
    paths = [("shoulder", "hip", "knee", "foot"), ("hip", "other_knee", "other_foot"),
             ("shoulder", "elbow", "hands"), ("shoulder", "other_elbow", "other_hand")]
    limbs = VGroup()
    for path in paths:
        bones = VMobject(color=color, stroke_width=10)
        bones.set_points_as_corners([point(*joints[name]) for name in path])
        limbs.add(bones)
    limbs.add(Dot(point(*joints["head"]), radius=.21, color=color))
    if seated:
        limbs.add(Line(point(-.74, -.23), point(-.32, -.23), color=GREY, stroke_width=7),
                  Line(point(-.65, -.23), point(-.65, -.85), color=GREY, stroke_width=7))
    return limbs.move_to(point(x, y))


def break_activity_icons():
    return (
        activity_icon(-5.08, -.90, TEAL).scale(.56),
        activity_icon(5.08, -.90, GREY, seated=True).scale(.56),
    )


def self_ratings_panel(elapsed=False):
    frame = panel(GOLD, fill=.25)
    title = label("Changes in self-ratings", color=GOLD)
    timer, hand = clock_face(-2.75, .02, 1.68)
    center = timer.get_center()
    arc = Arc(radius=1.68, start_angle=PI / 2, angle=-PI,
              arc_center=center, color=GOLD, stroke_width=12)
    thirty = label("30 min", x=-2.75, y=-2.06, size=34, color=GOLD)
    gap = tag("No clear gap", 2.82, .02, ORANGE)
    if elapsed:
        hand.rotate(-PI, about_point=center)
    return VGroup(frame, title, timer, hand, arc, thirty, gap)


class S09StudyLimits(SpokenScene):
    def construct(self):
        plot, bars, groups, scores = mean_chart()
        title = mean_title()
        whole = label("Whole breaks compared", y=-3.18, size=32, color=ORANGE)
        clusters = score_clusters(plot)
        schematic = scope_tag(size=28)
        follow = TwoPanel("Run", "Sit", colors=(TEAL, GREY),
                          top=2.50, bottom=-2.55, width=12.42, gap=.46, size=34)
        follow.left_frame.set_fill(TEAL, .24)
        follow.right_frame.set_fill(GREY, .24)
        run = activity_icon(OBS_X, -.10, TEAL)
        sit = activity_icon(EXP_X, -.10, GREY, seated=True)
        follow_title = label("Indoor follow-up")
        result = tag("Higher right after running", OBS_X, -1.93, GOLD)
        ratings, ratings_title, timer, hand, elapsed_arc, thirty, gap = self_ratings_panel()

        self.add(plot, bars, groups, scores, title)
        self.at("study compared")
        self.play(FadeIn(whole), run_time=.68)
        self.at("scores varied")
        self.play(FadeOut(bars), FadeOut(scores), FadeOut(whole), run_time=.48)
        self.play(LaggedStart(*[FadeIn(c, scale=.77) for c in clusters], lag_ratio=.32),
                  FadeIn(schematic), run_time=1.33)
        self.at("small follow")
        self.remove(plot, groups, title, *clusters, schematic)
        self.add(follow.left_frame, follow.right_frame)
        self.play(FadeIn(follow.left_head), FadeIn(follow.right_head),
                  FadeIn(follow_title), FadeIn(run), FadeIn(sit), run_time=.82)
        self.at("higher scores")
        self.play(Indicate(run, color=GOLD, scale_factor=1.12), run_time=1.52)
        self.play(FadeIn(result), run_time=.59)
        self.at("than after sitting")
        self.play(Indicate(sit, color=GREY, scale_factor=1.07), run_time=.82)
        self.at("students also rated")
        self.remove(*follow, run, sit, follow_title, result)
        self.add(ratings, timer[0])
        self.play(FadeIn(ratings_title), FadeIn(timer[1]), FadeIn(timer[2]), FadeIn(hand), run_time=.92)
        self.at("30 minutes later")
        self.play(Rotate(hand, -PI, about_point=timer.get_center()), Create(elapsed_arc),
                  run_time=1.38, rate_func=linear)
        self.play(FadeIn(thirty), run_time=.40)
        self.at("no longer showed")
        self.play(FadeIn(gap, shift=UP * .12), run_time=.84)
        self.finish()


class S10ReturnAndClose(SpokenScene):
    def construct(self):
        ratings = self_ratings_panel(elapsed=True)
        review = panel(GOLD, fill=.24)
        review_title = label("2021 review: 16 studies", color=GOLD)
        paper, _, _ = number_sheet(0, .17, width=3.34, height=3.42)
        paper[1].set_opacity(.50)
        gains = label("Some attention-task gains", y=-2.13, size=36, color=GOLD)
        mostly = label("Mostly no clear effect", y=-2.13, size=36)
        outline = limit_frame()
        caution = label("Check limits", y=-3.30, size=32, color=ORANGE)
        board = study_board()
        observe, experiment = clipboard(OBS_X, -.24, 1.16), experiment_icon(EXP_X, -.24)

        self.add(ratings)
        self.at("2021 review")
        self.play(FadeOut(ratings), run_time=.47)
        self.play(DrawBorderThenFill(review), FadeIn(review_title), run_time=.92)
        self.at("16 controlled school break studies")
        self.play(FadeIn(paper, scale=.70), run_time=1.35)
        self.at("gains on some attention")
        self.play(paper[0].animate.set_fill(GOLD, .74), run_time=.99)
        self.play(Write(gains), run_time=.93)
        self.at("most results showed")
        self.play(swap(gains, mostly, run_time=1.23), paper[0].animate.set_fill(GOLD, .24),
                  run_time=1.23)
        self.at("urged caution")
        self.play(Create(outline), review.animate.set_fill(GOLD, .13), run_time=1.37)
        self.at("pick the design")
        self.play(FadeOut(VGroup(review, review_title, paper, mostly)), run_time=.43)
        self.play(FadeIn(board), FadeIn(observe), FadeIn(experiment), run_time=.92)
        self.at("keep every claim")
        self.play(FadeIn(caution), outline.animate.set_stroke(width=6), run_time=1.25)
        self.finish()


class S11End(EndCard):
    LINE = "Match the study design to the question, and check its limits."
