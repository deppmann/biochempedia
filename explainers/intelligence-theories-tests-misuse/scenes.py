"""Intelligence: Models, Norms, and Fair Tests.

BLUE: fluid reasoning and the pattern task. GOLD: crystallized knowledge and vocabulary.
TEAL: shared reasoning, test scores and their peer distribution. GREEN: sound measurement
and access. RED: misleading measurements and barriers. WHITE: peer dots and neutral marks.
"""

from bp_parts import *


TITLE = "Intelligence: Models, Norms, and Fair Tests"
LESSON = "Intelligence: Theories, Testing and Misuse"
TASK_X = 4.65
TASK_Y = -0.55
DIAL_CENTER = (0, -1.1, 0)
FULL_BELL = (-5.85, 5.85, -2.05, 2.30)
MEAN, SD = 100, 15
AGE_BAR_LEFT = -5.85
SHORT_AGE, LONG_AGE, REVEAL_AGE = 3.25, 4.55, 5.35


def point(x, y):
    return np.array([x, y, 0.0])


def panel(width, height, color, at=ORIGIN, fill=0.27):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.22,
        stroke_color=color, stroke_width=2.4, fill_color=color, fill_opacity=fill,
    ).move_to(at)


def label(text, x, y, size=34, color=TEXT):
    return T(text, size, color).move_to(point(x, y))


def pattern_card(solved=False):
    """A sample task. Completing the last tile extends the diagonal color rule."""
    frame = panel(2.95, 3.65, BLUE, fill=0.26)
    cells, glyphs = VGroup(), VGroup()
    for row in range(3):
        for col in range(3):
            at = point((col - 1) * 0.77, (1 - row) * 0.77)
            cell = RoundedRectangle(
                width=0.63, height=0.63, corner_radius=0.1,
                stroke_color=BLUE, stroke_opacity=0.69, stroke_width=2,
                fill_color=BG, fill_opacity=0.72,
            ).move_to(at)
            cells.add(cell)
            if row == col == 2 and not solved:
                glyphs.add(VGroup(T("?", 28, TEXT).move_to(at)))
            elif (row + col) % 2 == 0:
                glyphs.add(Square(side_length=0.26, stroke_width=0, fill_color=BLUE,
                                  fill_opacity=1).rotate(PI / 4).move_to(at))
            else:
                glyphs.add(Dot(at, radius=0.13, color=TEXT))
    card = VGroup(frame, cells, glyphs)
    card.answer = Square(side_length=0.26, stroke_width=0, fill_color=BLUE, fill_opacity=1)
    card.answer.rotate(PI / 4)
    card.blank = glyphs[-1]
    return card


def solve_pattern(card):
    return Transform(card.blank, card.answer.copy().move_to(card.blank))


def vocabulary_card():
    """A vocabulary question typeset as a quiz sheet."""
    frame = panel(2.95, 3.65, GOLD, fill=0.28)
    word = label("Swift", 0, 0.79, 36, TEXT)
    rule = Line(point(-1.08, 0.42), point(1.08, 0.42), color=GOLD, stroke_width=3)
    choices = VGroup()
    for y, choice in ((0.03, "Quick"), (-0.55, "Quiet"), (-1.13, "Small")):
        ring = Circle(radius=0.09, color=GOLD, stroke_width=2.4).move_to(point(-0.98, y))
        text = T(choice, 28, TEXT).next_to(ring, RIGHT, buff=0.18)
        choices.add(VGroup(ring, text))
    card = VGroup(frame, word, rule, choices)
    card.correct = choices[0][0]
    return card


def score_dial(tracker, center=DIAL_CENTER, radius=2.25, mode="mystery"):
    """Carry the same dial geometry from the testing report to the bathroom scale."""
    c = np.array(center, dtype=float)
    instrument = dial(tracker, c, radius=radius, color=TEAL, fmt="{:.0f} lb", scale=200, size=42)
    background = Arc(radius=radius, start_angle=0, angle=PI, arc_center=c,
                     stroke_width=0, fill_color=TEAL, fill_opacity=0.33)
    background.close_path()
    instrument.add_to_back(background)
    if mode != "weight":
        instrument.remove(instrument[4])
        if mode != "ratio":
            instrument.remove(instrument[3], instrument[2])
        if mode == "mystery":
            instrument.add(M("???", 55, TEXT).move_to(c + UP * 0.42))
    return instrument


def opening_world(solved=False):
    pattern = pattern_card(solved).move_to(point(-TASK_X, TASK_Y))
    vocab = vocabulary_card().move_to(point(TASK_X, TASK_Y))
    return pattern, vocab, score_dial(ValueTracker(0.0)), scope_tag()


def task_flow(start, end, color, seconds, count=5, bend=0.18, radius=0.16):
    """A finite stream of task results, each following the same route."""
    start, end = np.array(start), np.array(end)
    delta = end - start
    path = CubicBezier(start, start + delta / 3 + UP * bend,
                       end - delta / 3 + UP * bend, end)
    motions = []
    for _ in range(count):
        dot = Dot(start, radius=radius, color=color)
        motions.append(Succession(
            FadeIn(dot, run_time=0.13),
            MoveAlongPath(dot, path, run_time=1.05, rate_func=linear),
            FadeOut(dot, run_time=0.15),
        ))
    return LaggedStart(*motions, lag_ratio=0.33, run_time=seconds)


def opening_flows(seconds):
    return AnimationGroup(
        task_flow(point(-3.11, TASK_Y), point(-1.52, TASK_Y), BLUE, seconds),
        task_flow(point(3.11, TASK_Y), point(1.52, TASK_Y), GOLD, seconds),
        lag_ratio=0.18, run_time=seconds,
    )


def reasoning_hub():
    return boxed_label("General intelligence (g)", TEAL, size=37, box=(5.2, 0.86),
                       min_size=32, fill_opacity=0.34).move_to(point(0, 2.78))


def branch(hub, card, color, direction):
    start = hub.get_bottom() + direction * 1.42
    end = card.get_top() + DOWN * 0.01
    return CubicBezier(start, start + DOWN * 0.58, end + UP * 0.55, end,
                       stroke_color=color, stroke_width=13)


def ability_world(solved=False):
    hub = reasoning_hub()
    pattern = pattern_card(solved).move_to(point(-TASK_X, -0.35))
    vocab = vocabulary_card().move_to(point(TASK_X, -0.35))
    connections = VGroup(branch(hub, pattern, BLUE, LEFT), branch(hub, vocab, GOLD, RIGHT))
    fluid = place_label(T("Fluid intelligence", 32, BLUE), pattern, dirs=(DOWN,), buff=0.23)
    crystal = place_label(T("Crystallized intelligence", 30, GOLD), vocab, dirs=(DOWN,), buff=0.23)
    crystal.shift(LEFT * .20)
    return hub, pattern, vocab, connections, fluid, crystal


def gaussian(score):
    z = (score - MEAN) / SD
    return np.exp(-0.5 * z**2) / (SD * np.sqrt(2 * np.pi))


def bell_area(plot, low, high, opacity, color=TEAL):
    points = [plot.pt(x, gaussian(x)) for x in np.linspace(low, high, 101)]
    outline = [plot.pt(low, 0), *points, plot.pt(high, 0)]
    area = VMobject(stroke_width=0, fill_color=color, fill_opacity=opacity)
    area.set_points_as_corners(outline)
    area.close_path()
    return area


def bell_world(box=FULL_BELL):
    plot = Plot(box=box, xr=(55, 145), yr=(0, gaussian(MEAN)), color=WHITE, stroke=2.5)
    plot.axes.remove(plot.axes[1])
    fill = bell_area(plot, 55, 145, opacity=0.43)
    curve = plot.curve(gaussian, color=TEAL, width=6)
    return plot, fill, curve


def bell_peers(plot, radius=.061):
    """Illustrative same-age peers inside the distribution, not sample data."""
    positions = ((69, .55), (76, .4), (81, .67), (85, .35), (89, .66), (92, .29), (94, .80),
                 (97, .48), (100, .24), (100, .73), (104, .55), (107, .33),
                 (109, .75), (113, .47), (117, .31), (122, .64), (129, .42))
    return VGroup(*[Dot(plot.pt(score, gaussian(score) * height), radius=radius, color=WHITE)
                    for score, height in positions])


def age_bar(y, width, color):
    return panel(width, .82, color, point(AGE_BAR_LEFT + width / 2, y), fill=0.53)


def ratio_world(calendar_width):
    numerator = age_bar(0.47, SHORT_AGE, TEAL)
    denominator = age_bar(-1.17, calendar_width, WHITE)
    top_caption = label("Mental age", -4.2, 1.17, 32, TEAL)
    bottom_caption = label("Calendar age", -4.2, -1.89, 32)
    divide = Line(point(AGE_BAR_LEFT, -0.35), point(-0.35, -0.35),
                  color=WHITE, stroke_width=3.5)
    times = label("× 100", 0.55, -0.35, 38)
    equals = label("=", 1.98, -0.35, 38)
    tracker = ValueTracker(.72)
    result = score_dial(tracker, center=(4.45, -0.95, 0), radius=1.64, mode="empty")
    result_label = label("Ratio IQ", 4.45, -1.70, 32, TEAL)
    ages = VGroup(numerator, denominator, top_caption, bottom_caption, divide)
    equation = VGroup(times, equals, result, result_label)
    return ages, equation, tracker


def age_trends():
    return label("Levels off", -1.22, 0.47, 29, TEAL), label("Keeps rising", -3.62, -2.52, 29)


def ratio_question():
    q = question_card("Which way?", ("flat", "rise", "drop"), y=3.16, color=TEXT,
                      size=41, chip_size=30)
    q.question.set_x(0)
    for choice in q.chips:
        choice[0].stretch_to_fit_width(2.35).stretch_to_fit_height(.90)
        choice[0].set_fill(WHITE, .49)
    q.chips.arrange(RIGHT, buff=.30).next_to(q.question, DOWN, buff=.29)
    return q


class S00Hook(SpokenScene):
    def construct(self):
        pattern, vocab, score, scope = opening_world()
        self.add(pattern, vocab, score, scope)
        self.at("can one")
        question = label("One score for all thinking?", 0, 2.78, 47)
        self.play(Write(question), run_time=1.55)
        self.at("one morning")
        self.play(pattern[0].animate.set_fill(BLUE, 0.43), run_time=1.40)
        self.at("visual pattern puzzle")
        self.play(solve_pattern(pattern), run_time=1.25)
        self.at("then take")
        self.play(vocab[0].animate.set_fill(GOLD, 0.58), run_time=.73)
        self.at("vocabulary quiz")
        choice = vocab[3][0]
        choice_backing = panel(2.44, .48, GOLD, point(TASK_X, TASK_Y + .03), fill=.56)
        choice_backing.set_stroke(width=0)
        choice.set_z_index(1)
        self.play(FadeIn(choice_backing), vocab.correct.animate.set_fill(GOLD, 1), run_time=1.06)
        self.at("yet a testing report")
        self.play(FadeOut(choice_backing), vocab[0].animate.set_fill(GOLD, .42), run_time=.7)
        self.at("can combine")
        self.play(opening_flows(2.30), run_time=2.30)
        self.at("a single number")
        self.play(score[0].animate.set_fill(TEAL, 0.51), run_time=0.95)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON
    TITLE = TITLE

    def construct(self):
        pattern, vocab, score, scope = opening_world(solved=True)
        pattern[0].set_fill(BLUE, .43)
        vocab[0].set_fill(GOLD, .42)
        vocab.correct.set_fill(GOLD, 1)
        score[0].set_fill(TEAL, .51)
        self.add(pattern, vocab, score, scope)
        title = fit_text(self.TITLE, max_w=12.1, size=45, min_size=37,
                         max_lines=1, font=TITLE_FONT).move_to(point(0, 2.87))
        lesson = label(self.LESSON, 0, 2.18, 28, TEXT)
        self.play(FadeIn(title), FadeIn(lesson), run_time=.38)
        self.play(opening_flows(1.61), run_time=1.61)
        self.finish()


class S02ConstructAndG(SpokenScene):
    def construct(self):
        pattern, vocab, score, scope = opening_world(solved=True)
        pattern[0].set_fill(BLUE, .43)
        vocab.correct.set_fill(GOLD, 1)
        vocab[0].set_fill(GOLD, .42)
        score[0].set_fill(TEAL, .51)
        self.add(pattern, vocab, score, scope)
        self.at("psychological construct")
        colors = (GOLD, BLUE, TEAL)
        xs = (-3.34, 0.12, 3.58)
        headings = ("Word analogies", "Visual patterns", "Number series")
        data = ((88, 82, 74, 68), (84, 79, 78, 64), (90, 75, 72, 70))
        columns = VGroup(*[panel(3.24, 4.23, c, point(x, -0.55), fill=.28)
                           for x, c in zip(xs, colors)])
        heading_labels = [label(name, x, 1.17, 28, c)
                          for name, x, c in zip(headings, xs, colors)]
        students = Ledger([(s, "", TEXT) for s in ("A", "B", "C", "D")],
                          top_left=(-6.03, .53), row_h=.88, key_w=.65, width=1.2, size=30)
        rows = VGroup(*[row[0] for row in students.rows])
        ys = [row.get_y() for row in rows]
        title = label("Scores on thinking tasks", 0, 2.47, 39)
        example = scope_tag("schematic example")
        self.play(FadeOut(pattern), FadeOut(vocab), FadeOut(score), FadeOut(scope), run_time=.53)
        self.play(FadeIn(columns), FadeIn(rows), FadeIn(title), FadeIn(example), run_time=1.16)

        bars = []
        for x, c, values in zip(xs, colors, data):
            column = VGroup()
            for y, value in zip(ys, values):
                width = 1.86 * value / 100
                bar = Rectangle(width=width, height=.38, stroke_width=0,
                                fill_color=c, fill_opacity=.85)
                bar.move_to(point(x - 1.31 + width / 2, y))
                column.add(VGroup(bar, M(str(value), 29, TEXT).move_to(point(x + 1.05, y))))
            bars.append(column)

        for cue, heading, column in zip(("across analogies", "visual patterns", "number series"),
                                         heading_labels, bars):
            self.at(cue)
            self.play(FadeIn(heading), *[GrowFromEdge(item[0], LEFT) for item in column],
                      *[FadeIn(item[1]) for item in column], run_time=.72)

        self.at("student scores tend")
        for index in (3, 2, 1, 0):
            self.play(*[column[index][0].animate.set_fill(color, 1)
                        for column, color in zip(bars, colors)],
                      run_time=.23)
            self.play(*[column[index][0].animate.stretch_to_fit_height(.53)
                        for column in bars], run_time=.38)
        self.at("spearman grouped")
        self.play(FadeOut(title), run_time=.52)
        self.at("factor analysis")
        hub = reasoning_hub()
        paths = VGroup(*[CubicBezier(point(x, 1.57), point(x, 2.22), point(k, 1.92), point(k, 2.35),
                                     stroke_color=TEAL, stroke_width=4)
                         for x, k in zip(xs, (-1.58, 0, 1.58))])
        self.play(LaggedStart(*[Create(path) for path in paths], lag_ratio=.22), run_time=2.55)
        self.at("general intelligence")
        self.play(FadeIn(hub), run_time=.93)
        self.play(FadeOut(VGroup(columns, rows, *heading_labels, *bars, paths, example)), run_time=1.25)
        self.finish()


class S03FluidCrystallized(SpokenScene):
    def construct(self):
        hub, pattern, vocab, connections, fluid, crystal = ability_world()
        self.add(hub)
        self.at("models link", lead=1.04)
        self.play(Create(connections[0]), FadeIn(pattern[0]), run_time=1.68)
        self.at("distinct abilities")
        self.play(Create(connections[1]), FadeIn(vocab[0]), run_time=1.59)
        self.at("fluid intelligence")
        self.play(FadeIn(fluid), LaggedStart(*[FadeIn(item) for item in pattern[1:]], lag_ratio=.28),
                  run_time=1.33)
        self.at("unfamiliar patterns")
        self.play(solve_pattern(pattern), pattern[0].animate.set_fill(BLUE, .43), run_time=1.31)
        self.at("without memorized facts")
        self.play(vocab[0].animate.set_fill(GOLD, .35), run_time=1.42)
        self.at("crystallized intelligence")
        self.play(FadeIn(crystal), FadeIn(vocab[1]), FadeIn(vocab[2]), run_time=1.34)
        self.at("learned vocabulary")
        self.play(LaggedStart(*[FadeIn(item) for item in vocab[3]], lag_ratio=.43), run_time=1.9)
        self.at("skills from schooling")
        self.play(vocab.correct.animate.set_fill(GOLD, 1), vocab[0].animate.set_fill(GOLD, .42), run_time=1.68)
        self.at("overall scores")
        score = score_dial(ValueTracker(.0))
        self.play(FadeIn(score), run_time=.85)
        self.at("blend both")
        self.play(task_flow(point(-3.10, -.35), point(-1.48, -.35), BLUE, 1.64, count=2),
                  task_flow(point(3.10, -.35), point(1.48, -.35), GOLD, 1.64, count=2),
                  run_time=1.64)
        self.finish()


class S04BroaderModels(SpokenScene):
    def construct(self):
        hub, pattern, vocab, connections, fluid, crystal = ability_world(solved=True)
        pattern[0].set_fill(BLUE, .43)
        vocab[0].set_fill(GOLD, .42)
        vocab.correct.set_fill(GOLD, 1)
        score = score_dial(ValueTracker(0.0))
        art = VGroup(hub.box, connections, pattern, vocab[0])
        lettering = VGroup(hub.label, vocab[1], vocab[2], vocab[3], fluid, crystal)
        self.add(art, lettering, score)
        self.at("other models")
        self.play(FadeOut(lettering), FadeOut(score), run_time=.55)
        self.play(art.animate.scale(.44).move_to(point(-3.91, 0)), run_time=1.37)
        compact_hub = label("General intelligence (g)", -3.91, hub.box.get_y() + .28, 28, TEAL)
        hub.box.move_to(compact_hub).stretch_to_fit_width(compact_hub.width + .43)
        hub.box.stretch_to_fit_height(compact_hub.height + .29)
        compact_word = label("Swift", vocab[0].get_x(), vocab[0].get_y(), 28)
        skill_labels = VGroup(label("Fluid", pattern.get_x(), -1.44, 29, BLUE),
                              label("Crystallized", vocab[0].get_x(), -1.44, 29, GOLD))
        self.play(FadeIn(compact_hub), FadeIn(compact_word), FadeIn(skill_labels), run_time=.52)

        tile_x = (0.18, 1.80, 3.42, 5.04)
        tiles = VGroup(*[panel(1.35, 1.33, GREY, point(tile_x[i % 4], .52 - (i // 4) * 1.57),
                               fill=.42) for i in range(8)])
        leaf_center = tiles[-1].get_center()
        leaf = Ellipse(width=.38, height=.72, stroke_width=0, fill_color=GREEN, fill_opacity=1)
        leaf.rotate(-.65).move_to(leaf_center)
        leaf_vein = Line(leaf_center + DL * .23, leaf_center + UR * .22, color=BG, stroke_width=2)
        proposal = label("Gardner’s proposal", 2.62, 2.10, 37)
        self.at("gardner proposed")
        self.play(FadeIn(proposal), LaggedStart(*[GrowFromCenter(tile) for tile in tiles[:7]],
                                                lag_ratio=.31), run_time=3.25)
        self.at("an eighth")
        self.play(GrowFromCenter(tiles[7]), run_time=.55)
        self.at("about nature")
        self.play(FadeIn(leaf), Create(leaf_vein), run_time=1.0)
        self.play(FadeOut(VGroup(proposal, tiles, leaf, leaf_vein)), run_time=.70)

        sternberg = panel(6.10, 1.83, GREY, point(2.96, 1.39), fill=.36)
        sternberg_name = label("Sternberg", 2.96, 1.87, 34)
        skills = [label(text, x, 1.01, 29)
                  for text, x in zip(("Analytical", "Creative", "Practical"), (1.04, 2.96, 4.88))]
        self.at("sternberg highlighted")
        self.play(FadeIn(sternberg), FadeIn(sternberg_name), run_time=.66)
        for cue, skill in zip(("analytical", "creative", "practical skills"), skills):
            self.at(cue)
            self.play(FadeIn(skill, shift=UP*.13), run_time=.73)

        emotions = panel(6.50, 1.83, GREY, point(3.02, -1.06), fill=.24)
        emotion_name = label("Emotional intelligence", 3.02, -.61, 34)
        emotion_steps = [label(text, x, -1.45, 25)
                         for text, x in zip(("Recognize", "Understand", "Manage"), (1.02, 3.22, 5.28))]
        self.at("emotional intelligence")
        self.play(FadeIn(emotions), FadeIn(emotion_name), run_time=1.04)
        for cue, step in zip(("recognizing", "understanding", "managing emotions"), emotion_steps):
            self.at(cue)
            backing = panel(step.width + .34, .64, GREY, step.get_center(), fill=.49)
            backing.set_stroke(width=0)
            self.play(GrowFromCenter(backing), run_time=.41)
            self.play(FadeIn(step, shift=UP*.10), run_time=.44)

        self.at("both spotlight")
        region = panel(6.10, 4.18, TEAL, point(-3.68, -.18), fill=.25).set_z_index(-1)
        region.set_stroke(width=0)
        boundary = DashedVMobject(region.copy().set_fill(opacity=0), num_dashes=58)
        boundary.set_stroke(TEAL, width=2.8)
        self.play(FadeIn(region), Create(boundary), run_time=1.82)
        self.at("standard tests omit")
        self.play(FadeIn(label("Standard tests", region.get_x(), -2.68, 30, TEAL)), run_time=.8)
        self.finish()


class S05RatioPredict(SpokenScene):
    def construct(self):
        stairs = VGroup()
        for index in range(5):
            x = -5.10 + index * 1.38
            h = .60 + index * .61
            step = Rectangle(width=1.37, height=h, color=TEAL, stroke_width=2.5,
                             fill_color=TEAL, fill_opacity=.37).move_to(point(x, -2.42 + h / 2))
            task = VGroup(*[Rectangle(width=.66, height=.073, stroke_width=0,
                                      fill_color=WHITE, fill_opacity=.9) for _ in range(2)])
            task.arrange(DOWN, buff=.095).move_to(step.get_top() + DOWN * .29)
            stairs.add(VGroup(step, task))
        title = label("Binet–Simon (1905)", -2.47, 2.69, 43, TEAL)
        self.add(title, stairs[0])
        self.at("built a school scale")
        self.play(LaggedStart(*[GrowFromEdge(step, DOWN) for step in stairs[1:]], lag_ratio=.42),
                  run_time=1.72)
        self.at("children needing support")
        support = boxed_label("Classroom support", GREEN, size=32, fill_opacity=.3)
        support.move_to(point(3.87, 1.48))
        arrow = Arrow(point(.95, .85), support.get_left() + LEFT*.14, buff=0,
                      color=GREEN, stroke_width=5, max_tip_length_to_length_ratio=.2)
        self.play(GrowArrow(arrow), FadeIn(support), run_time=1.56)

        self.at("mental age meant")
        age = label("Typical age of passing", -2.40, -3.02, 32, TEAL)
        self.play(FadeOut(support), FadeOut(arrow), FadeIn(age), run_time=.63)
        self.at("typically passed")
        groups = VGroup(*[Line(point(x - .48, -2.67), point(x + .48, -2.67),
                               color=TEAL, stroke_width=5) for x in (-4.41, -2.34, -.27)])
        self.play(LaggedStart(*[Create(group) for group in groups], lag_ratio=.55), run_time=1.83)

        ages, equation, _ = ratio_world(SHORT_AGE)
        numerator, denominator, top_caption, bottom_caption, divide = ages
        times, equals, result, result_label = equation
        self.at("testers divided")
        self.play(FadeOut(VGroup(title, stairs, age, groups)), run_time=.47)
        self.play(GrowFromEdge(numerator, LEFT), Create(divide), FadeIn(top_caption), run_time=.89)
        self.at("calendar age")
        self.play(GrowFromEdge(denominator, LEFT), FadeIn(bottom_caption), run_time=.94)
        self.at("multiplied by 100")
        self.play(Write(times), run_time=1.01)
        self.play(Write(equals), FadeIn(result), FadeIn(result_label), run_time=1.05)

        levels_off, keeps_rising = age_trends()
        self.at("levels off")
        self.play(FadeIn(levels_off), numerator.animate.set_fill(TEAL, .81), run_time=1.0)
        self.at("calendar age rises")
        self.play(Transform(denominator, age_bar(-1.17, LONG_AGE, WHITE)), FadeIn(keeps_rising),
                  run_time=2.03)
        q = ratio_question()
        self.at("does the ratio")
        self.play(FadeIn(q.question), run_time=.47)
        for cue, choice, seconds in zip(("stay flat", "rise or drop", "or drop"),
                                        q.chips, (.62, .52, 1.45)):
            self.at(cue)
            self.play(FadeIn(choice, shift=DOWN*.15), run_time=seconds, rate_func=linear)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        ages, equation, _ = ratio_world(LONG_AGE)
        ages[0].set_fill(TEAL, .81)
        self.add(ages, equation, *age_trends(), ratio_question())
        self.wait(4.5)


class S07RevealDeviation(SpokenScene):
    def construct(self):
        ages, equation, tracker = ratio_world(LONG_AGE)
        numerator, denominator = ages[:2]
        numerator.set_fill(TEAL, .81)
        levels_off, keeps_rising = age_trends()
        question = ratio_question()
        self.add(ages, equation, levels_off, keeps_rising, question)
        self.at("it drops")
        flat, rise, drop = question.chips
        drop[1].set_color(BG)
        equation[2][0].set_fill(TEAL, .74)
        result = score_dial(tracker, center=(4.45, -.95, 0), radius=1.64, mode="ratio")
        arc, needle = result[2], result[3]
        self.play(FadeOut(flat), FadeOut(rise), drop[0].animate.set_stroke(RED).set_fill(RED, .89),
                  FadeIn(arc), FadeIn(needle), run_time=1.39)
        self.at("steady top number")
        self.play(numerator.animate.set_fill(TEAL, 1), run_time=.86)
        self.at("larger bottom number", lead=.35)
        self.play(Transform(denominator, age_bar(-1.17, REVEAL_AGE, WHITE)),
                  tracker.animate.set_value(tracker.get_value() * LONG_AGE / REVEAL_AGE), run_time=2.64)
        self.at("unfairly lowering")
        self.play(equation[2][0].animate.set_fill(RED, .56), run_time=.85)
        self.play(FadeOut(VGroup(question.question, drop)), FadeOut(levels_off), FadeOut(keeps_rising),
                  run_time=1.0)

        plot, fill, curve = bell_world()
        title = label("Wechsler deviation IQ (1939)", 0, 2.97, 38, TEAL)
        average = label("100", 0, -2.42, 31)
        self.at("popularized deviation")
        self.play(FadeOut(ages), FadeOut(equation), FadeOut(needle), FadeOut(arc), run_time=.65)
        self.play(Create(plot.axes), Create(curve), FadeIn(fill), run_time=1.58)
        self.play(FadeIn(title), FadeIn(average), run_time=.8)
        peers = bell_peers(plot, radius=.104)
        self.at("same age average")
        self.play(LaggedStart(*[FadeIn(dot, shift=DOWN*.38) for dot in peers], lag_ratio=.17),
                  fill.animate.set_fill(TEAL, .63), run_time=2.35)
        self.at("intelligence tests compare")
        self.play(fill.animate.set_fill(TEAL, .47), run_time=.91)

        self.at("task performance")
        tasks = boxed_label("Tasks", BLUE, size=29).move_to(point(-4.17, -2.91))
        group = boxed_label("Peer group", TEAL, size=29).move_to(point(0, -3.16))
        fairness = boxed_label("Fairness", GREEN, size=29).move_to(point(4.17, -2.91))
        self.play(FadeIn(tasks), run_time=.73)
        self.at("against peers")
        self.play(FadeIn(group), fill.animate.set_fill(TEAL, .57), run_time=1.13)
        self.at("fairness shape")
        self.play(FadeIn(fairness), fill.animate.set_fill(TEAL, .43), run_time=.95)
        self.finish()


class S08BellCurveMath(SpokenScene):
    def construct(self):
        plot, fill, curve = bell_world()
        peers = bell_peers(plot, radius=.104)
        original = label("100", 0, -2.42, 31)
        self.add(plot, fill, curve, peers, original)
        self.at("standardization tests")
        self.play(FadeIn(label("Standardization", 0, 2.96, 39, TEAL)),
                  fill.animate.set_fill(TEAL, .57), run_time=1.05)
        self.at("representative group")
        halos = VGroup(*[Circle(radius=.18, color=WHITE, stroke_width=5.5).move_to(dot) for dot in peers])
        self.play(LaggedStart(*[Create(halo) for halo in halos], lag_ratio=.14), run_time=2)
        self.at("uniform rules")
        timer = Circle(radius=.42, color=WHITE, stroke_width=3).move_to(point(-4.39, 1.53))
        hand = Line(timer.get_center(), timer.get_center() + UP*.25, color=WHITE, stroke_width=3)
        check = VGroup(*[VGroup(Line(point(-5.09, y), point(-4.99, y-.10), color=WHITE, stroke_width=3),
                                Line(point(-4.99, y-.10), point(-4.82, y+.09), color=WHITE, stroke_width=3),
                                Line(point(-4.68, y), point(-3.85, y), color=WHITE, stroke_width=3))
                         for y in (.46, .09, -.28)])
        rules = panel(2.28, 2.55, GREY, point(-4.47, .81), fill=.50)
        self.play(FadeIn(rules), FadeOut(halos), run_time=.48)
        self.play(Create(timer), Create(hand), Create(check), run_time=.62)
        self.play(Rotate(hand, angle=-PI/2, about_point=timer.get_center()), run_time=.95)
        self.at("comparison norms")
        norm = label("Comparison norms", 3.95, 1.2, 30, TEAL)
        self.play(FadeOut(VGroup(rules, timer, hand, check)), FadeIn(norm),
                  fill.animate.set_fill(TEAL, .30), run_time=1.12)
        self.play(FadeOut(norm), FadeOut(peers), run_time=.7)
        self.at("average is 100")
        average_line = Line(plot.pt(MEAN, 0), plot.pt(MEAN, gaussian(MEAN)),
                            color=WHITE, stroke_width=9)
        average = label("Average = 100", 0, -2.48, 32)
        self.play(Create(average_line), swap(original, average, run_time=.94), run_time=1.22)

        self.at("spread step")
        sd = label("Standard deviation", 3.66, 1.52, 30, TEAL)
        arrow_y = -1.26
        center = point(0, arrow_y)
        high = point(plot.pt(MEAN + SD, 0)[0], arrow_y)
        low = point(plot.pt(MEAN - SD, 0)[0], arrow_y)
        right = Arrow(center + RIGHT*.14, high, buff=0, color=WHITE, stroke_width=12,
                      tip_length=.31, max_stroke_width_to_length_ratio=8).set_z_index(2)
        left = Arrow(center + LEFT*.14, low, buff=0, color=WHITE, stroke_width=12,
                     tip_length=.31, max_stroke_width_to_length_ratio=8).set_z_index(2)
        self.play(FadeIn(sd), run_time=1.03)
        self.at("15 points")
        measure = label("15 points", 3.66, .95, 32, TEAL)
        right_step = bell_area(plot, MEAN, MEAN + SD, .36)
        self.play(FadeIn(measure), GrowArrow(right), FadeIn(right_step), run_time=1.43)
        self.at("one step each way")
        left_step = bell_area(plot, MEAN - SD, MEAN, .36)
        self.play(GrowArrow(left), FadeIn(left_step), run_time=1.02)
        product = T("2 × 15", 32, TEXT)
        total = T("= 30 points", 32, TEXT)
        VGroup(product, total).arrange(RIGHT, buff=.21).move_to(point(0, -3.18))
        self.at("2 times 15")
        self.play(Write(product), run_time=.77)
        self.at("30 points")
        self.play(Write(total), FadeOut(sd), FadeOut(measure), run_time=1.39)
        self.at("about 68 percent")
        band = bell_area(plot, MEAN - SD, MEAN + SD, .66)
        band.set_z_index(1)
        curve.set_z_index(2)
        percent = label("About 68%", 0, .51, 45, WHITE).set_z_index(3)
        self.play(FadeOut(average_line), run_time=.31)
        self.play(FadeOut(right_step), FadeOut(left_step), FadeIn(band), FadeIn(percent), run_time=1.36)
        self.finish()


def bathroom_scale(tracker):
    center = (-2.45, -.30, 0)
    body = panel(6.30, 5.55, TEAL, point(-2.45, -.22), fill=.31)
    gauge = score_dial(tracker, center=center, radius=2.16, mode="weight")
    plate = panel(4.29, 1.01, GREY, point(-2.45, -2.05), fill=.34)
    weight = panel(2.23, .63, WHITE, point(-2.45, -2.05), fill=.68)
    return VGroup(body, gauge, plate), weight


class S09ReliabilityValidity(SpokenScene):
    def construct(self):
        plot, fill, curve = bell_world()
        self.add(plot, fill, curve)
        self.at("neat curve")
        tracker = ValueTracker(0)
        scale, weight = bathroom_scale(tracker)
        self.play(plot.animate.set_stroke(opacity=.13), curve.animate.set_stroke(opacity=.17),
                  fill.animate.set_fill(opacity=.12), run_time=1.03)
        self.play(FadeIn(scale), run_time=1.21)
        self.add(scope_tag())

        comparison = TwoPanel("Reading 1", "Reading 2", colors=(GREEN, GREEN), top=1.64,
                              bottom=-.72, width=4.56, gap=.22, size=29).shift(RIGHT*3.79)
        comparison.left_frame.set_fill(GREEN, .25)
        comparison.right_frame.set_fill(GREEN, .25)
        c1 = point(comparison.left_head.get_x(), -.03)
        c2 = point(comparison.right_head.get_x(), -.03)
        v1 = M("150 lb", 33, WHITE).move_to(c1)
        v2 = M("150 lb", 33, WHITE).move_to(c2)
        reliability = label("Reliability", 3.79, 2.36, 38, GREEN)
        self.at("reliability means")
        self.play(FadeIn(reliability), FadeIn(comparison), run_time=1.08)
        self.at("similar scores")
        self.play(FadeIn(weight, shift=DOWN*.31), tracker.animate.set_value(.75), run_time=.62)
        self.play(FadeIn(v1), run_time=.28)
        self.play(FadeOut(weight, shift=UP*.23), tracker.animate.set_value(0), run_time=.39)
        self.at("similar conditions")
        self.play(FadeIn(weight, shift=DOWN*.31), tracker.animate.set_value(.75), run_time=.95)
        self.play(FadeIn(v2), run_time=.85)

        self.at("validity means")
        validity = label("Does it give the right weight?", 3.79, -1.48, 29, GREEN)
        self.play(FadeOut(weight, shift=UP*.23), tracker.animate.set_value(0),
                  FadeIn(validity), run_time=.58)
        self.at("evidence supports")
        self.play(FadeOut(v1), FadeOut(v2), run_time=.91)
        validity_heading = label("Validity", 3.79, -2.07, 37, GREEN)
        self.play(FadeIn(validity_heading), run_time=.85)

        self.at("10 pounds high")
        offset = boxed_label("+10 lb", RED, size=30, fill_opacity=.18).move_to(point(-4.63, 2.00))
        self.play(FadeIn(offset), tracker.animate.set_value(.05), run_time=.55)
        self.at("high twice")
        high1 = M("160 lb", 33, WHITE).move_to(c1)
        high2 = M("160 lb", 33, WHITE).move_to(c2)
        self.play(FadeIn(weight, shift=DOWN*.24), tracker.animate.set_value(.80),
                  FadeIn(high1), run_time=.46)
        self.play(FadeOut(weight), tracker.animate.set_value(.05), run_time=.26)
        self.play(FadeIn(weight, shift=DOWN*.24), tracker.animate.set_value(.80),
                  FadeIn(high2), run_time=.49)
        self.at("consistent readings")
        consistent = label("✓ Consistent", 3.79, 2.36, 38, GREEN)
        self.play(swap(reliability, consistent, run_time=.58))
        self.at("both weights are wrong")
        wrong = label("✕ Valid weight", 3.79, -1.48, 34, RED)
        self.play(swap(validity, wrong, run_time=1.02), FadeOut(validity_heading))
        self.finish()


FAIR_BELL = (1.16, 6.16, -2.15, 2.30)
RETURN_BELL = (-2.55, 2.55, -1.93, 2.32)


def math_card():
    card = panel(3.44, 3.68, BLUE, point(-4.54, -.21), fill=.31)
    sign = M("+  −\n×  ÷", 57, BLUE).move_to(point(-4.54, .14))
    heading = label("Math problem", -4.54, -1.38, 30, TEXT)
    return VGroup(card, sign, heading)


class S10Fairness(SpokenScene):
    def construct(self):
        plot, fill, curve = bell_world(FAIR_BELL)
        peers = bell_peers(plot)
        math = math_card()
        heading = label("Fairness", 0, 2.99, 45, GREEN)
        self.add(plot, fill, curve, heading, scope_tag())
        self.at("gives every group")
        self.play(FadeIn(math), run_time=1.07)
        self.at("equal chance")
        self.play(task_flow(point(-2.76, .72), plot.pt(91, .011), WHITE, 2.53, radius=.11),
                  task_flow(point(-2.76, -.97), plot.pt(107, .006), WHITE, 2.53,
                            bend=-.14, radius=.11), run_time=2.53)

        self.at("unfamiliar sports")
        barrier = panel(.79, 2.45, RED, point(-.75, -.08), fill=.26)
        tag = boxed_label("Sports slang trap", RED, size=29, fill_opacity=.35)
        tag.move_to(point(-.75, 1.95))
        self.play(GrowFromCenter(barrier), FadeIn(tag), run_time=1.56)
        stopped = VGroup(*[Dot(point(-1.42 - i*.28, .78 - i*.42), radius=.11, color=WHITE)
                           for i in range(4)])
        start_x = math[0].get_right()[0] + .23
        self.at("block some students")
        self.play(LaggedStart(*[MoveAlongPath(dot, Line(point(start_x, dot.get_y()), dot.get_center()))
                                 for dot in stopped], lag_ratio=.19),
                  barrier.animate.set_fill(RED, .94),
                  task_flow(point(-2.76, -1.46), plot.pt(102, .006), WHITE, 2.63,
                            bend=-.34, count=3, radius=.11), run_time=2.63)
        self.at("the score reflects")
        bias = boxed_label("Math + slang familiarity", RED, size=30, fill_opacity=.40)
        bias.label.set_color(TEXT)
        bias.move_to(point(-2.19, -2.71))
        self.play(FadeIn(bias), run_time=1.02)
        self.at("as well as math")
        plain = boxed_label("Plain-language problem", GREEN, size=29, fill_opacity=.32)
        plain.move_to(point(-.57, 2.15))
        self.play(FadeOut(barrier), FadeOut(bias), swap(tag, plain, run_time=.77), run_time=.77)
        destinations = sorted(peers[8:12], key=lambda peer: peer.get_y(), reverse=True)
        self.play(LaggedStart(*[MoveAlongPath(dot, Line(dot.get_center(), destination.get_center()))
                                 for dot, destination in zip(stopped, destinations)], lag_ratio=.18),
                  run_time=1.02)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        pattern, vocab, _, scope = opening_world(solved=True)
        plot, fill, curve = bell_world(RETURN_BELL)
        pattern[0].set_fill(BLUE, .43)
        vocab.correct.set_fill(GOLD, 1)
        vocab[0].set_fill(GOLD, .42)
        self.add(plot, fill, curve, scope)
        self.at("morning pattern puzzle")
        self.play(FadeIn(pattern, shift=RIGHT*.20), run_time=1.39)
        self.at("vocabulary quiz")
        self.play(FadeIn(vocab, shift=LEFT*.20), run_time=1.04)
        self.play(task_flow(point(-3.10, -.58), point(-1.02, -.58), BLUE, 1.70, count=3),
                  task_flow(point(3.10, -.58), point(1.02, -.58), GOLD, 1.70, count=3))
        self.at("scores on well")
        plot_group = VGroup(plot, fill, curve)
        dial_small = score_dial(ValueTracker(0), center=(-1.69, .08, 0), radius=1.08)
        dial_label = label("Test score", -1.69, -.29, 28, TEAL)
        dial_small[-1].set_opacity(0)
        achievement = boxed_label("School\nachievement", GREEN, size=29, fill_opacity=.30)
        achievement.move_to(point(1.60, .60))
        dotted = DashedLine(point(-.57, .59), achievement.get_left() + LEFT*.13,
                            dash_length=.09, color=TEXT, stroke_width=3)
        relation = label("Tend to rise together", 0, -1.39, 30)
        self.play(FadeOut(plot_group), run_time=.48)
        self.play(FadeIn(dial_small), FadeIn(dial_label), run_time=.60)
        self.at("tend to rise")
        self.play(Create(dotted), FadeIn(achievement), run_time=1.26)
        self.at("school achievement")
        self.play(FadeIn(relation), run_time=.92)
        self.at("they sample tasks")
        self.play(FadeOut(VGroup(dial_small, dial_label, dotted, achievement, relation)), run_time=.55)
        self.play(FadeIn(plot_group), run_time=.86)
        self.at("personal worth")
        self.play(task_flow(point(-3.10, -.58), point(-1.01, -.58), BLUE, 1.82, count=3),
                  task_flow(point(3.10, -.58), point(1.01, -.58), GOLD, 1.82, count=3))
        self.at("sampled tasks")
        chip_y = -2.95
        tasks = boxed_label("Sampled tasks", BLUE, size=31).move_to(point(-4.65, chip_y))
        norms = boxed_label("Peer norms", TEAL, size=31).move_to(point(0, chip_y))
        fair = boxed_label("Fairness", GREEN, size=31).move_to(point(3.90, chip_y))
        for chip in (norms, fair):
            chip.box.stretch_to_fit_height(tasks.box.height)
        self.play(FadeIn(tasks), run_time=.88)
        self.at("peer norms")
        self.play(FadeIn(norms), run_time=.78)
        self.at("its fairness")
        arc = ArcBetweenPoints(point(-2.88, 1.79), point(2.88, 1.79), angle=-1.05,
                               stroke_color=GREEN, stroke_width=5)
        self.play(Create(arc), FadeIn(fair), run_time=1.13)
        self.finish()


class S12End(EndCard):
    LINE = "Every intelligence score depends on sampled tasks, peer norms, and fairness."
