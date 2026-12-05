"""Chapter 2: rereading, retrieval practice and one-week recall."""
from pathlib import Path
from runpy import run_path

from bp_parts import *
from bp_style import EndCard

# Chapter 1 colour map: GOLD = memory/recall, BLUE = study, RED = repeated
# reading, TEAL = spaced review/self-testing, GREY = axes/forgotten ideas,
# TEXT = timing and labels. PURPLE = subjective confidence.
chapter_one = run_path(str(Path(__file__).resolve().parents[1] / "scenes.py"))
point = chapter_one["point"]
panel = chapter_one["panel"]
bracket = chapter_one["bracket"]
terms_card = chapter_one["terms_card"]
week_timeline = chapter_one["week_timeline"]
FIELD, PAPER, FORGOTTEN = (chapter_one[name] for name in ("FIELD", "PAPER", "FORGOTTEN"))
PURPLE = "#C4A5F2"
ACTIVE_PAPER = "#3D4D64"
MEMORY_PAPER = "#624B27"
LESSON_TITLE = chapter_one["LESSON_TITLE"]

SIDE_X = (-3.35, 3.35)
READ_MIN, TEST_MIN = 5, 10
REREAD, SELF_TEST = 40, 61
GAP = SELF_TEST - REREAD
QUESTION = "Who remembered more?"


def label(words, x, y, color=TEXT, size=32):
    return T(words, size, color, weight=BOLD).move_to(point(x, y))


def filled_box(width, height, x, y, color, opacity=1):
    return Rectangle(width=width, height=height, stroke_width=0,
                     fill_color=color, fill_opacity=opacity).move_to(point(x, y))


def study_stage():
    """The Chapter 1 week timeline, with its original scale and landmarks."""
    field, rail, _, tag, _, _, _, _ = week_timeline()
    field.stretch_to_fit_height(5.05).set_y(0.46)
    return field, rail, tag


def marks(width, x, y, color=GOLD, rows=3):
    return VGroup(*[
        filled_box(width * length, 0.16, x - width * (1 - length) / 2, y - 0.42 * i,
                   color, 0.85)
        for i, length in enumerate((1, 0.76, 0.89, 0.68, 0.84)[:rows])
    ])


def page(x, y, color, width=3.7, height=3.55):
    return panel(width, height, x, y, PAPER, color)


def rereading_book(unmarked=False):
    cover = panel(5.45, 4.87, SIDE_X[0], 0.38, FIELD, RED)
    left = page(-4.62, 0.38, RED, 2.32, 4.35)
    right = page(-2.07, 0.38, RED, 2.32, 4.35)
    highlights = VGroup(marks(1.55, -4.62, 0.98, rows=5), marks(1.55, -2.07, 0.98, rows=5))
    if unmarked:
        highlights.set_fill(FORGOTTEN, 0.58)
    return cover, VGroup(left, right), highlights


def closed_book(x=-3.35, y=0.38):
    cover = panel(4.10, 4.45, x, y, FIELD, BLUE)
    spine = Line(point(x - 1.71, y - 1.86), point(x - 1.71, y + 1.86),
                 color=BLUE, stroke_width=4, stroke_opacity=0.70)
    edge = marks(2.22, x + 0.12, y - 1.73, TEXT, rows=1).set_opacity(0.32)
    return VGroup(cover, spine, edge)


def quiz_sheet():
    sheet = page(SIDE_X[1], 0.38, TEAL, 4.10, 4.45)
    rules = marks(2.74, SIDE_X[1], 0.95, GREY, rows=5).set_opacity(0.25)
    return VGroup(sheet, rules)


def opening_pair(closed=False, unmarked=False):
    if closed:
        book = closed_book()
    else:
        book = VGroup(*rereading_book(unmarked))
    return book, VGroup(closed_book(2.96, 0.38), quiz_sheet())


def brain():
    # Outlined cartoon silhouette and folds, with room for idea tiles inside.
    outline = VMobject(stroke_color=GREY, stroke_width=4, fill_color=PAPER, fill_opacity=1)
    outline.set_points_smoothly([
        point(-5.18, 0.13), point(-5.36, 0.73), point(-4.98, 1.03),
        point(-4.74, 1.55), point(-4.08, 1.68), point(-3.55, 1.99),
        point(-3.02, 1.71), point(-2.40, 1.79), point(-1.94, 1.32),
        point(-1.57, 1.07), point(-1.49, 0.46), point(-1.96, 0.02),
        point(-2.54, -0.05), point(-3.02, -0.39), point(-3.66, -0.21),
        point(-4.24, -0.38), point(-4.69, -0.05), point(-5.18, 0.13),
    ])
    folds = VGroup(*[
        ArcBetweenPoints(point(x, y), point(x + 0.54, y + 0.42), angle=1.4,
                         color=GREY, stroke_width=2.5)
        for x, y in ((-4.68, 0.83), (-3.87, 1.33), (-2.91, 1.15), (-2.42, 0.41))
    ])
    return VGroup(outline, folds)


def idea(x, y, width=1.12):
    return panel(width, 0.36, x, y, GOLD)


def flashcard(prompt=True):
    face = page(-2.60, 0.48, TEAL, 5.6, 4.22)
    if prompt:
        content = label("?", -2.60, 0.48, TEAL, 111)
    else:
        content = marks(2.92, -2.60, 0.88, GOLD)
    return VGroup(face, content)


def remembered_answer(checked=False):
    sheet = page(3.25, 0.48, GOLD, 4.0, 2.04)
    if checked:
        sheet.set_fill(MEMORY_PAPER, 1).set_stroke(GOLD, 5)
    return VGroup(sheet, marks(2.92, 3.25, 0.88, GOLD))


def flip(scene, old, new, seconds):
    """Turn a card edge-on before showing its reverse."""
    scene.play(FadeOut(old[1]), run_time=seconds * 0.19)
    scene.play(old[0].animate.stretch(0.025, dim=0), run_time=seconds * 0.38)
    scene.play(
        ReplacementTransform(old[0], new[0]),
        FadeIn(new[1], rate_func=squish_rate_func(smooth, 0.71, 1)),
        run_time=seconds * 0.43,
    )


def period_block(left, y, minutes, color, height=1.19, unit=0.99):
    width = minutes * unit
    return panel(width, height, left + width / 2, y, color)


def periods(aligned=False):
    read_left = -4.95 if aligned else -2.48
    read = period_block(read_left, 1.12, READ_MIN, BLUE)
    test = period_block(-4.95, -0.76, TEST_MIN, TEAL)
    read_label = label("5 min", read.get_x(), 1.99, BLUE)
    test_label = label("10 min", test.get_x(), 0.13, TEAL)
    return read, test, read_label, test_label


def plan_lane(index):
    """Four consecutive periods. Width remains proportional to minutes."""
    y = 1.23 if index == 0 else -0.78
    color = RED if index == 0 else TEAL
    actions = (READ_MIN,) * 4 if index == 0 else (READ_MIN, TEST_MIN, TEST_MIN, TEST_MIN)
    scale = 0.255
    gap = 0.16
    left = -4.95
    total = scale * sum(actions) + (len(actions) - 1) * gap
    frame = panel(total + 0.30, 0.96, left + total / 2, y, FIELD, color)
    blocks = VGroup()
    for time in actions:
        ink = BLUE if time == READ_MIN else TEAL
        blocks.add(period_block(left, y, time, ink, height=0.65, unit=scale))
        left += time * scale + gap
    name = "Read four times" if index == 0 else "Read once, test 3 times"
    head = label(name, -4.95, y + 0.83, color).align_to(point(-4.95, 0), LEFT)
    return VGroup(frame, blocks, head)


def comparison_panels():
    pair = TwoPanel("Rereaders", "Self-testers", colors=(RED, TEAL), top=2.98, bottom=-2.44,
                    gap=0.52, width=12.86, size=34)
    for side in (pair.left_frame, pair.right_frame):
        side.set_fill(FIELD, 1)
    return pair


def confidence_gauge(tracker, x, y, radius=1.38):
    gauge = dial(tracker, point(x, y), radius=radius, color=PURPLE, fmt="")
    gauge.remove(gauge[3])  # The study comparison supplies only an ordering.
    return gauge


def answer_slot(x):
    # A dashed outline identifies a blank answer space without suggesting a score.
    return DashedVMobject(page(x, -1.10, TEXT, 4.36, 1.57).set_fill(opacity=0),
                         num_dashes=37, dashed_ratio=0.60)


def prediction_picture(levels=(0.82, 0.40)):
    pair = comparison_panels()
    trackers = [ValueTracker(level) for level in levels]
    gauges = VGroup(*(confidence_gauge(t, x, 0.41) for t, x in zip(trackers, SIDE_X)))
    slots = VGroup(*(answer_slot(x) for x in SIDE_X))
    head = label("Confidence", 0, 3.32, PURPLE, 31)
    delay = label("1 week later", 2.93, -2.84, TEXT, 29)
    halves = label("Half of each group", -3.71, -2.84, TEXT, 29)
    question = question_card(QUESTION, size=38, y=-3.39)
    return pair, trackers, gauges, slots, head, delay, halves, question, scope_tag(size=28, color=TEXT)


def recall_plot():
    frame = panel(12.80, 6.56, 0, 0.04)
    axis = Plot(box=(-4.94, 5.31, -2.25, 2.57), xr=(0, 10), yr=(0, 100),
                yticks=[(0, "0%"), (25, "25"), (50, "50"), (75, "75"), (100, "100")],
                size=28)
    axis.tick_labels.set_color(TEXT)
    guides = VGroup(*[
        Line(axis.pt(0, y), axis.pt(10, y), stroke_width=1.4,
             stroke_color=GREY, stroke_opacity=0.38)
        for y in (25, 50, 75, 100)
    ])
    title = label("1-week recall", 2.28, 3.06, size=34)
    y_label = T("Main ideas recalled (%)", 28, TEXT).move_to(point(-5.54, 2.79), aligned_edge=DL)
    names = VGroup(
        label("Rereaders", axis.pt(2.35, 0)[0], -2.67, RED, 31),
        label("Self-testers", axis.pt(7.60, 0)[0], -2.67, TEAL, 31),
    )
    return axis, VGroup(frame, guides, axis, title, names), y_label


def recall_bar(axis, index, score):
    x = (2.35, 7.60)[index]
    width = 2.94
    base, top = axis.pt(x, 0), axis.pt(x, score)
    rect = Rectangle(width=width, height=top[1] - base[1], fill_color=GOLD,
                     fill_opacity=0.82, stroke_color=(RED, TEAL)[index], stroke_width=4)
    return rect.move_to((base + top) / 2)


def bar_number(bar, score):
    return label(f"{score}%", bar.get_x(), bar.get_top()[1] - 0.36, BG, 34)


def subtraction():
    parts = VGroup(M(str(SELF_TEST), 45, GOLD), M(f"− {REREAD}", 45, GOLD),
                   M(f"= {GAP} pts", 45, GOLD))
    return parts.arrange(RIGHT, buff=0.37).move_to(point(2.12, 1.93))


def math_panel():
    return panel(6.06, 0.88, 2.12, 1.93, BG)


def gap_band(axis, level=SELF_TEST):
    y0, y1 = axis.pt(0, REREAD)[1], axis.pt(0, level)[1]
    return filled_box(2.02, max(y1 - y0, 0.005), 0.19, (y0 + y1) / 2, TEAL, 0.58)


def gap_guides(axis):
    _, low, _ = axis.pt(0, REREAD)
    _, high, _ = axis.pt(0, SELF_TEST)
    x = 0.78
    # Leave a gutter between the gap annotation and both bar tops.
    low_guide = DashedLine(point(-1.02, low), point(x - 0.12, low), color=TEXT,
                          stroke_width=2.8, dash_length=0.13)
    high_guide = DashedLine(point(x + 0.12, high), point(1.38, high), color=TEXT,
                           stroke_width=2.8, dash_length=0.13)
    span = bracket(low, high, -x, TEXT, cap=0.12).rotate(PI / 2, about_point=ORIGIN)
    return low_guide, high_guide, span


def recall_result():
    axis, chart, definition = recall_plot()
    reread = recall_bar(axis, 0, REREAD)
    tested = recall_bar(axis, 1, SELF_TEST)
    scores = VGroup(bar_number(reread, REREAD), bar_number(tested, SELF_TEST))
    return axis, VGroup(chart, definition, reread, tested, scores)


def evidence_card():
    return panel(11.65, 5.11, 0, 0.31)


def lab_icon(x, y):
    flask = Polygon(point(x - 0.36, y + 1.13), point(x + 0.36, y + 1.13),
                    point(x + 0.36, y + 0.29), point(x + 1.03, y - 0.91),
                    point(x - 1.03, y - 0.91), point(x - 0.36, y + 0.29),
                    stroke_color=TEXT, stroke_width=4, fill_color=PAPER, fill_opacity=1)
    liquid = Polygon(point(x - 0.56, y - 0.34), point(x + 0.56, y - 0.34),
                     point(x + 0.80, y - 0.76), point(x - 0.80, y - 0.76),
                     fill_color=TEAL, fill_opacity=0.76, stroke_width=0)
    return VGroup(flask, liquid)


def classroom_icon(x, y):
    board = panel(2.47, 1.54, x, y + 0.44, PAPER, TEXT)
    lesson = marks(1.42, x, y + 0.64, TEXT, rows=2)
    seats = VGroup(*(panel(0.52, 0.46, x + offset, y - 0.72, GREY)
                     for offset in (-0.83, 0, 0.83)))
    return VGroup(board, lesson, seats)


def habits(grouped):
    field, rail, tag = study_stage()
    positions = ((-3.38, 1.13), (-3.38, -0.27), (3.38, 1.13), (3.38, -0.27))
    if not grouped:
        positions = ((-4.36, 1.13), (-1.45, -0.27), (1.45, 1.13), (4.36, -0.27))
    tiles = VGroup(*[
        boxed_label(term, color, size=30, box=(2.74, 0.84), min_size=28, fill_opacity=0.30 if grouped else 0.13)
        .move_to(point(x, y))
        for (term, color), (x, y) in zip(
            (("Testing", TEAL), ("Spacing", TEAL), ("Rereading", RED), ("Highlighting", RED)),
            positions)
    ])
    for tile in tiles:
        tile.label.set_color(TEXT)
    headings = VGroup(label("Very useful", -3.38, 2.27, TEAL, 35),
                      label("Less useful", 3.38, 2.27, RED, 35))
    return field, rail, tag, tiles, headings


def preference_icons():
    pair = TwoPanel("Pictures", "Sound", colors=(TEXT, TEXT), top=2.96, bottom=-1.93,
                    gap=0.52, width=12.86, size=34)
    for side in (pair.left_frame, pair.right_frame):
        side.set_fill(FIELD, 1).set_stroke(GREY, 2, 0.60)

    eye = VGroup(
        ArcBetweenPoints(LEFT * 1.62, RIGHT * 1.62, angle=-1.48, color=TEXT, stroke_width=5),
        ArcBetweenPoints(LEFT * 1.62, RIGHT * 1.62, angle=1.48, color=TEXT, stroke_width=5),
        Circle(radius=0.45, color=TEXT, fill_color=GREY, fill_opacity=0.72, stroke_width=4),
        Dot(radius=0.17, color=BG),
    ).move_to(point(-3.35, 0.49))
    ear_outline = VMobject(stroke_color=TEXT, stroke_width=5)
    ear_outline.set_points_smoothly([
        point(2.54, 0.91), point(2.57, 1.48), point(3.17, 1.80), point(3.90, 1.68),
        point(4.20, 1.15), point(4.13, 0.51), point(3.73, 0.10), point(3.51, -0.47),
        point(2.95, -0.75), point(2.67, -0.31),
    ])
    inner = VMobject(stroke_color=GREY, stroke_width=4)
    inner.set_points_smoothly([
        point(2.86, 0.79), point(3.05, 1.35), point(3.58, 1.35), point(3.80, 0.91),
        point(3.55, 0.58), point(3.23, 0.38), point(3.15, 0.03),
    ])
    return pair, eye, VGroup(ear_outline, inner)


def change_picture(old, new, seconds=0.9):
    """Clear the previous teaching graphic before introducing the new one."""
    return swap(old, new, run_time=seconds)


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        field, rail, tag = study_stage()
        block = panel(5.60, 3.68, 0, 0.24, TEAL)
        science, _, _ = terms_card()
        self.add(field, rail, tag, block)
        self.at("in those spaced reviews")
        self.play(ReplacementTransform(block, science[0]), run_time=0.64)
        self.play(FadeIn(science[2]), run_time=0.43)
        self.play(FadeIn(science[1]), run_time=0.45)
        notebook, quiz = opening_pair(unmarked=True)
        self.at("reread or self")
        self.play(FadeOut(science, scale=0.94), run_time=0.25)
        self.play(GrowFromEdge(notebook, RIGHT), GrowFromEdge(quiz, LEFT), run_time=1.46)
        self.at("picture your highlighted")
        self.play(LaggedStart(*[line.animate.set_fill(GOLD, 0.98) for line in notebook[2]],
                              lag_ratio=0.46), run_time=1.62)
        self.at("the notes are")
        self.play(notebook[1][0].animate.set_fill(ACTIVE_PAPER, 1).set_stroke(RED, 4), run_time=0.86)
        self.at("words look familiar")
        self.play(notebook[1][1].animate.set_fill(ACTIVE_PAPER, 1).set_stroke(RED, 4), run_time=1.15)
        self.at("closing the book")
        self.play(ReplacementTransform(notebook, closed_book()), run_time=1.84)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Why Testing Yourself Beats Rereading"
    LESSON = LESSON_TITLE

    def construct(self):
        field, rail, tag = study_stage()
        notebook, quiz = opening_pair()
        title = T(self.TITLE, size=52, font=TITLE_FONT, color=WHITE)
        fit(title, max_w=11.5)
        title.move_to(point(0, 0.45))
        plaque = panel(12.65, 1.27, 0, 0.45, BG, GOLD)
        title.set_z_index(3)
        plaque.set_z_index(2)
        # Keep the title plaque in its own band, clear of the books.
        for item in (notebook, quiz):
            item.scale(0.72).shift(DOWN * 0.46)
        plaque.set_y(2.94)
        title.set_y(2.94)
        self.add(field, rail, tag, notebook, quiz, plaque, title)
        self.wait(2)


class S02RetrievalPractice(SpokenScene):
    def construct(self):
        field, rail, tag = study_stage()
        book, quiz = opening_pair(closed=True)
        mind = brain()
        self.add(field, rail, tag, book, quiz)
        self.at("pulling facts out")
        self.play(ReplacementTransform(book, mind), run_time=0.64)
        thought = idea(-3.25, 0.62)
        self.play(FadeIn(thought), run_time=0.30)
        self.play(thought.animate.move_to(point(3.05, 0.95)), run_time=1.63)
        name = label("Retrieval practice", 0, 3.25, TEAL, 38)
        self.at("called retrieval practice")
        self.play(FadeIn(name), run_time=0.62)
        self.at("you can write")
        thought_two = idea(-3.39, 0.36, 0.84)
        thought_three = idea(-3.22, 0.07, 1.00)
        self.play(FadeIn(thought_two), FadeIn(thought_three), run_time=0.43)
        self.play(
            LaggedStart(thought_two.animate.stretch_to_fit_width(2.62).move_to(point(3.35, 0.53)),
                        thought_three.animate.stretch_to_fit_width(2.27).move_to(point(3.18, 0.02)),
                        lag_ratio=0.42),
            quiz[1][0].animate.set_fill(ACTIVE_PAPER, 1),
            run_time=1.68,
        )
        card = flashcard()
        self.at("or answer each")
        self.play(FadeOut(mind), FadeOut(name), FadeOut(VGroup(thought, thought_two, thought_three)),
                  run_time=0.33)
        self.play(ReplacementTransform(quiz, card), run_time=0.76)
        retrieved = remembered_answer()
        self.play(FadeIn(retrieved, shift=RIGHT * 0.34), run_time=1.04)
        checked = flashcard(prompt=False)
        self.at("you flip it")
        flip(self, card, checked, 1.48)
        self.at("a quiz can")
        comparison = VGroup(*[checked[1][i].copy() for i in range(3)])
        self.play(
            LaggedStart(*[
                mark.animate.move_to(retrieved[1][i]).set_opacity(0.12)
                for i, mark in enumerate(comparison)
            ], lag_ratio=0.28),
            retrieved[0].animate.set_fill(MEMORY_PAPER, 1),
            run_time=2.13,
        )
        self.remove(comparison)
        self.at("practice bringing them back")
        self.play(retrieved[0].animate.set_stroke(GOLD, 5), run_time=1.55)
        self.finish()


class S02PracticeVisual(NarratedScene):
    def construct(self):
        field, rail, tag = study_stage()
        checked, answer = flashcard(False), remembered_answer(checked=True)
        self.add(field, rail, tag, checked, answer)
        prompt = flashcard()
        self.play(FadeOut(answer), run_time=0.65)
        flip(self, checked, prompt, 1.73)
        new_answer = remembered_answer()
        self.wait(0.60)
        self.play(FadeIn(new_answer, shift=RIGHT * 0.55), run_time=1.80)
        self.wait(0.60)
        flip(self, prompt, flashcard(False), 1.68)
        self.wait(max(0.07, self.narration_s - self.elapsed()))


class S03ExperimentSetup(SpokenScene):
    def construct(self):
        field, rail, tag = study_stage()
        current = VGroup(flashcard(False), remembered_answer())
        self.add(field, rail, tag, current)
        study = label("Roediger and Karpicke · 2006", 0, 3.30, size=37)
        students = label("180 U.S. college students", 0, 0.42, size=44)
        self.at("in 2006")
        self.play(FadeOut(current), FadeIn(study), run_time=0.72)
        self.at("tested 180")
        self.play(Write(students), run_time=2.0)
        read, test, read_label, test_label = periods()
        self.at("read short science")
        self.play(FadeOut(study), FadeOut(students), run_time=0.49)
        self.play(GrowFromEdge(read, LEFT), run_time=1.28)
        self.at("five minute blocks")
        self.play(FadeIn(read_label), run_time=0.43)
        self.at("on ten minute tests", lead=0.48)
        self.play(GrowFromEdge(test, LEFT), run_time=0.65)
        self.play(FadeIn(test_label), run_time=0.37)
        self.at("wrote ideas from memory")
        answers = VGroup(*(idea(x, -0.76, 0.9) for x in (-3.35, -1.55, 0.30)))
        self.play(LaggedStart(*(FadeIn(tile, shift=RIGHT * 0.28) for tile in answers),
                              lag_ratio=0.42), run_time=2.10)
        self.at("no one told them")
        feedback = boxed_label("No answer feedback", TEXT, size=29, fill_opacity=0.30)
        feedback.move_to(point(3.11, 2.45))
        self.play(FadeIn(feedback), run_time=0.68)
        self.at("compare four readings")
        self.play(FadeOut(VGroup(read, test, read_label, test_label, feedback, answers)),
                  run_time=0.45)
        first, second = plan_lane(0), plan_lane(1)
        self.play(GrowFromEdge(VGroup(*first[:2]), LEFT), FadeIn(first[2]), run_time=0.77)
        self.at("one reading and")
        self.play(GrowFromEdge(VGroup(*second[:2]), LEFT), FadeIn(second[2]), run_time=1.12)
        self.finish()


class S03PlansVisual(NarratedScene):
    def construct(self):
        field, rail, tag = study_stage()
        lanes = [plan_lane(i) for i in range(2)]
        self.add(field, rail, tag, *lanes)
        position = ValueTracker(-4.95)
        cursor = always_redraw(lambda: Dot(point(position.get_value(), -2.20),
                                           radius=0.10, color=WHITE))

        def active_pages():
            pages = VGroup()
            for lane in lanes:
                for block in lane[1]:
                    left = block.get_left()[0]
                    phase = (position.get_value() - left) / block.width
                    if not 0 < phase < 1:
                        continue
                    x, y = block.get_center()[:2]
                    open_amount = smooth(min(1, phase / 0.27, (1 - phase) / 0.14))
                    width = max(0.001, block.width * 0.71 * open_amount)
                    pages.add(filled_box(width, 0.41, x, y, TEXT, 0.95))
                    if block.width > 1.5 and phase > 0.42:
                        arrival = smooth(min(1, (phase - 0.42) / 0.25))
                        gold_x = x - 0.30 * (1 - arrival)
                        idea_opacity = min(arrival, open_amount)
                        pages.add(filled_box(width * 0.52, 0.12, gold_x, y, GOLD, idea_opacity))
            return pages

        pages = always_redraw(active_pages)
        self.add(cursor, pages)
        self.play(position.animate.set_value(4.99), run_time=7.55, rate_func=linear)
        self.play(FadeOut(cursor), run_time=0.33)
        self.wait(max(0.07, self.narration_s - self.elapsed()))


class S04PredictOneWeek(SpokenScene):
    def construct(self):
        field, rail, tag = study_stage()
        plans = VGroup(plan_lane(0), plan_lane(1))
        self.add(field, rail, plans, tag)
        pair, trackers, gauges, slots, head, delay, halves, question, _ = prediction_picture((0.05, 0.05))
        self.at("after practice")
        strips = [VGroup(lane[0], lane[1]) for lane in plans]
        self.play(FadeOut(VGroup(*(lane[2] for lane in plans))), FadeOut(rail), run_time=0.40)
        self.play(
            ReplacementTransform(field, pair),
            *(strip.animate.scale(0.44).move_to(point(x, -1.10))
              for strip, x in zip(strips, SIDE_X)),
            run_time=1.17,
        )
        self.at("rereaders were more")
        self.play(FadeIn(head), FadeIn(gauges), run_time=0.55)
        self.play(trackers[0].animate.set_value(0.82), trackers[1].animate.set_value(0.40),
                  run_time=2.70)
        self.at("half of each group")
        self.play(FadeIn(halves), run_time=0.60)
        self.at("final blank sheet")
        self.play(*(ReplacementTransform(strip, slot) for strip, slot in zip(strips, slots)),
                  run_time=0.76)
        self.at("test a week later")
        self.play(FadeIn(delay, shift=RIGHT * 0.28), run_time=0.96)
        self.at("which group remembered")
        self.play(Write(question.question), run_time=1.12)
        self.at("the confident readers")
        self.play(pair.left_frame.animate.set_fill(ACTIVE_PAPER, 1).set_stroke(RED, 4),
                  run_time=0.88)
        self.at("the self testers")
        self.play(pair.right_frame.animate.set_fill(ACTIVE_PAPER, 1).set_stroke(TEAL, 4),
                  run_time=1.18)
        self.play(
            pair.left_frame.animate.set_fill(FIELD, 1),
            pair.right_frame.animate.set_fill(FIELD, 1),
            run_time=0.88,
        )
        self.finish()


class S05PredictPause(PredictPause):
    """The script supplies a 4.5-second unanimated prediction beat."""

    def construct(self):
        pair, _, gauges, slots, head, delay, halves, question, tag = prediction_picture()
        pair.left_frame.set_stroke(RED, 4)
        pair.right_frame.set_stroke(TEAL, 4)
        self.add(pair, gauges, slots, head, delay, halves, question, tag)
        self.wait(self.narration_s)


class S06RevealAndMath(SpokenScene):
    def construct(self):
        pair, _, gauges, slots, head, delay, halves, question, tag = prediction_picture()
        pair.left_frame.set_stroke(RED, 4)
        pair.right_frame.set_stroke(TEAL, 4)
        self.add(pair, gauges, slots, head, delay, halves, question, tag)
        axis, chart, definition = recall_plot()
        self.at("the self testers")
        answer = boxed_label("Self-testers recalled more", TEXT, size=32, pad=0.21,
                             fill_opacity=0.23).move_to(point(2.15, 1.95))
        answer.box.set_fill(TEAL, 0.27).set_stroke(TEAL, 3)
        self.play(FadeOut(VGroup(gauges, head, delay, halves, question, tag)),
                  FadeOut(pair), FadeOut(slots, shift=DOWN * 0.30, scale=0.78),
                  FadeIn(chart[0]), run_time=0.58)
        self.play(Create(chart[2].axes), FadeIn(answer), run_time=0.82)
        self.play(FadeIn(chart[1]), FadeIn(chart[2].ticks), FadeIn(chart[2].tick_labels),
                  FadeIn(chart[3]), FadeIn(chart[4]), run_time=0.96)
        self.at("scores show percent")
        self.play(Write(definition), run_time=1.07)
        rule = label("Self-test − reread = gap", 0, -3.45, GOLD, 36)
        self.at("subtract rereaders score")
        self.play(Write(rule), run_time=1.42)
        self.at("after a week")
        self.play(FadeOut(answer), chart[4][1].animate.set_color(WHITE), run_time=1.12)
        tested = recall_bar(axis, 1, SELF_TEST)
        self.at("61 percent", lead=1.1)
        self.play(GrowFromEdge(tested, DOWN), run_time=0.95)
        self.at("61 percent", lead=0.13)
        self.play(FadeIn(bar_number(tested, SELF_TEST)), run_time=0.20)
        reread = recall_bar(axis, 0, REREAD)
        self.at("and rereaders averaged")
        self.play(chart[4][1].animate.set_color(TEAL), GrowFromEdge(reread, DOWN), run_time=1.0)
        self.at("40 percent")
        self.play(FadeIn(bar_number(reread, REREAD)), run_time=0.20)
        equation = subtraction()
        working = math_panel()
        self.at("61 minus", lead=0.44)
        self.play(FadeOut(rule), GrowFromEdge(working, LEFT), run_time=0.34)
        self.play(FadeIn(equation[0]), run_time=0.22)
        self.at("40 gives")
        self.play(FadeIn(equation[1]), run_time=0.43)
        low, high, span = gap_guides(axis)
        self.at("21 percentage points")
        # The band occupies the gutter between the two measured bar heights.
        band = gap_band(axis)
        self.play(FadeIn(equation[2]), Create(low), run_time=0.59)
        self.play(GrowFromEdge(band, DOWN), Create(span), Create(high), run_time=1.12)
        self.bring_to_front(low, high, span)
        self.at("for lasting recall")
        self.play(tested.animate.set_fill(GOLD, 1).set_stroke(TEAL, 7), run_time=1.56)
        self.at("generally beats rereading")
        self.play(reread.animate.set_fill(GOLD, 0.62).set_stroke(RED, 7), run_time=1.18)
        self.at("rereading feels easier")
        self.play(tested.animate.set_fill(GOLD, 0.82).set_stroke(TEAL, 4),
                  reread.animate.set_fill(GOLD, 0.82).set_stroke(RED, 4), run_time=1.43)
        self.finish()


class S06GapVisual(NarratedScene):
    def construct(self):
        axis, result = recall_result()
        low, high, span = gap_guides(axis)
        equation = subtraction()
        band = gap_band(axis)
        working = math_panel()
        self.add(result, working, band, low, high, span, equation)
        trace = Dot(low.get_start(), radius=0.13, color=WHITE)
        self.play(FadeIn(trace), run_time=0.26)
        lower_joint = span[0].get_start()
        upper_joint = span[0].get_end()
        self.play(trace.animate.move_to(lower_joint), band.animate.set_fill(TEAL, 0.16),
                  run_time=1.47, rate_func=linear)
        track = ValueTracker(REREAD)
        growing = always_redraw(lambda: gap_band(axis, track.get_value()))
        self.add(growing)
        self.bring_to_front(low, high, span, trace)
        self.play(trace.animate.move_to(upper_joint), track.animate.set_value(SELF_TEST),
                  run_time=2.12, rate_func=linear)
        self.play(trace.animate.move_to(high.get_end()), run_time=1.20, rate_func=linear)
        self.play(FadeOut(trace), equation[2].animate.set_color(WHITE),
                  working.animate.set_fill(MEMORY_PAPER, 1), run_time=0.75)
        self.play(equation[2].animate.set_color(GOLD), working.animate.set_fill(BG, 1),
                  run_time=0.82)
        self.wait(max(0.07, self.narration_s - self.elapsed()))


class S07IllusionOfCompetence(SpokenScene):
    def construct(self):
        field, rail, tag = study_stage()
        lane = plan_lane(0)
        self.add(field, rail, tag, lane)
        self.at("after four readings")
        self.play(lane.animate.scale(1.30).move_to(point(-1.45, 0.72)), run_time=1.40)
        tracker = ValueTracker(0.10)
        gauge = confidence_gauge(tracker, 0, -0.60, radius=2.43)
        confidence = label("Rereaders’ confidence", 0, 2.37, PURPLE, 38)
        self.at("students felt more")
        self.play(change_picture(lane, gauge, 0.83), FadeIn(confidence), run_time=0.83)
        self.play(tracker.animate.set_value(0.82), run_time=2.62)
        axis, chart, definition = recall_plot()
        single = recall_bar(axis, 0, REREAD)
        self.at("yet the more confident")
        self.remove(field, rail, tag, gauge, confidence)
        self.add(chart[0], chart[1], axis, chart[3], chart[4][0], definition)
        self.play(GrowFromEdge(single, DOWN), run_time=0.75)
        self.play(FadeIn(bar_number(single, REREAD)), run_time=0.29)
        self.at("remembered less")
        self.play(single.animate.set_stroke(RED, 7), run_time=1.16)
        trap = label("Illusion of competence", 2.05, 0.79, PURPLE, 38)
        self.at("the illusion of competence")
        self.play(Write(trap), run_time=1.25)
        self.finish()


class S08ReplicationsAndHabits(SpokenScene):
    def construct(self):
        axis, chart, definition = recall_plot()
        single = recall_bar(axis, 0, REREAD).set_stroke(RED, 7)
        trap = label("Illusion of competence", 2.05, 0.79, PURPLE, 38)
        old = VGroup(chart[0], chart[1], axis, chart[3], chart[4][0], definition, single,
                     bar_number(single, REREAD), trap)
        self.add(old)
        field, rail, tag = study_stage()
        card = evidence_card()
        self.at("does the benefit")
        self.remove(old)
        self.add(field, rail, tag)
        card.set_fill(PAPER).stretch_to_fit_height(3.84).set_y(0.36)
        prompt = label("Beyond one experiment?", 0, 0.39, size=43)
        self.play(GrowFromCenter(card), FadeIn(prompt), run_time=0.81)
        first = label("61 studies (2014)", 0, 1.47, size=44)
        self.at("61 studies found")
        self.play(FadeOut(prompt), FadeIn(first), run_time=0.86)
        test = boxed_label("Practice testing", TEAL, size=33, box=(4.03, 0.95),
                           min_size=28, fill_opacity=0.35).move_to(point(-3.21, 0.16))
        restudy = boxed_label("Restudying", RED, size=33, box=(4.03, 0.95),
                              min_size=28, fill_opacity=0.35).move_to(point(3.21, 0.16))
        test.label.set_color(TEXT)
        restudy.label.set_color(TEXT)
        relation = label(">", 0, 0.11, GOLD, 52)
        self.at("testing beat studying")
        self.play(FadeIn(test), FadeIn(restudy), run_time=1.02)
        self.play(Write(relation), run_time=0.62)
        average = label("On average", 0, -0.60, size=29)
        self.at("on average")
        self.play(FadeIn(average), run_time=0.56)
        varied = label("Results varied", 0, -1.27, size=32)
        self.at("results varied")
        self.play(FadeIn(varied), card.animate.set_fill(ACTIVE_PAPER, 1), run_time=0.76)
        second = label("118 articles (2017)", 0, 1.85, size=42)
        self.at("across 118 articles")
        self.play(change_picture(VGroup(first, test, restudy, relation, average, varied), second, 1.48),
                  card.animate.set_fill(PAPER, 1), run_time=1.48)
        lab, school = lab_icon(-2.99, 0.24), classroom_icon(2.99, 0.24)
        labs = label("Labs", -2.99, -1.15, size=30)
        classroom = label("Classrooms", 2.99, -1.15, size=30)
        self.at("helped in labs")
        self.play(FadeIn(lab), FadeIn(school), run_time=0.73)
        self.play(FadeIn(labs), FadeIn(classroom), run_time=0.60)
        self.at("another review rated")
        _, _, _, tiles, heads = habits(False)
        _, _, _, grouped, _ = habits(True)
        self.play(change_picture(VGroup(card, second, lab, school, labs, classroom), tiles, 1.13))
        self.at("testing and spacing")
        self.play(tiles[0].animate.move_to(grouped[0]), tiles[1].animate.move_to(grouped[1]),
                  run_time=0.95)
        self.at("very useful")
        self.play(FadeIn(heads[0]), *(tile.box.animate.set_fill(TEAL, 0.30) for tile in tiles[:2]),
                  run_time=0.50)
        self.at("rereading and highlighting")
        self.play(tiles[2].animate.move_to(grouped[2]), tiles[3].animate.move_to(grouped[3]),
                  run_time=0.92)
        self.at("less useful")
        self.play(FadeIn(heads[1]), *(tile.box.animate.set_fill(RED, 0.30) for tile in tiles[2:]),
                  run_time=0.67)
        self.finish()


class S09LearningStyles(SpokenScene):
    def construct(self):
        field, rail, tag, tiles, headings = habits(True)
        self.add(field, rail, tag, tiles, headings)
        pair, eye, ear = preference_icons()
        self.at("those ratings were")
        self.play(FadeOut(headings),
                  *(tile.box.animate.set_fill(color, 0.12)
                    for tile, color in zip(tiles, (TEAL, TEAL, RED, RED))),
                  run_time=0.90)
        self.at("the learning styles")
        self.play(FadeOut(rail), FadeOut(tiles), run_time=0.40)
        self.play(ReplacementTransform(field, pair), run_time=0.72)
        claim = label("Learning styles claim", 0, 3.28, size=34)
        matching = label("Matching teaching to preference", 0, -2.42, size=32)
        self.play(FadeIn(claim), Create(eye), Create(ear), run_time=1.03)
        self.at("it matches each")
        self.play(Write(matching), run_time=1.39)
        self.at("people can prefer")
        self.play(pair.left_frame.animate.set_fill(ACTIVE_PAPER, 1), run_time=0.73)
        self.at("pictures or sound")
        self.play(pair.right_frame.animate.set_fill(ACTIVE_PAPER, 1), run_time=0.91)
        self.at("a review of controlled")
        review = label("Controlled experiments", 0, 3.28, size=34)
        self.play(swap(claim, review, run_time=1.03),
                  pair.left_frame.animate.set_fill(FIELD, 1),
                  pair.right_frame.animate.set_fill(FIELD, 1),
                  run_time=1.03)
        result = label("No credible evidence", 0, -3.17, size=37)
        self.at("no credible evidence")
        self.play(Write(result), run_time=1.22)
        self.at("matching lessons to")
        self.play(matching.animate.set_color(WHITE), run_time=1.10)
        self.finish()


class S10StudyLimits(SpokenScene):
    def construct(self):
        _, chart = recall_result()
        self.add(chart)
        self.at("look back at the experiment")
        self.play(chart[3].animate.set_stroke(TEAL, 7), run_time=1.30)
        self.at("six separate groups")
        field, rail, tag = study_stage()
        groups = VGroup(*[
            boxed_label("30", GOLD, size=36, box=(1.80, 0.89)).move_to(point(x, y))
            for y in (1.17, -0.28) for x in (-2.48, 0, 2.48)
        ])
        cohort = label("U.S. college students", 0, 2.43, size=34)
        self.play(FadeOut(chart), run_time=0.48)
        self.play(FadeIn(field), FadeIn(rail), FadeIn(tag), run_time=0.48)
        self.play(LaggedStart(*(FadeIn(group, shift=UP * 0.13) for group in groups),
                              lag_ratio=0.20), run_time=1.56)
        self.play(FadeIn(cohort), run_time=0.63)
        self.at("individual scores varied")
        variation = boxed_label("Individual scores varied", GOLD, size=40, box=(8.48, 1.47))
        variation.move_to(point(0, 0.42))
        self.play(change_picture(VGroup(groups, cohort), variation, 1.46))
        self.at("each test took")
        read, test, read_label, test_label = periods()
        self.play(FadeOut(variation), run_time=0.43)
        self.play(GrowFromEdge(read, LEFT), FadeIn(read_label), run_time=0.64)
        self.play(GrowFromEdge(test, LEFT), FadeIn(test_label), run_time=1.05)
        self.at("harder to compare")
        self.play(read.animate.align_to(test, LEFT),
                  read_label.animate.set_x(-2.475), run_time=1.40)
        self.finish()


class S10PeriodsVisual(NarratedScene):
    def construct(self):
        field, rail, tag = study_stage()
        read, test, read_label, test_label = periods(aligned=True)
        self.add(field, rail, tag, read, test, read_label, test_label)
        tracker = ValueTracker(-4.95)
        cursor = always_redraw(lambda: VGroup(
            Line(point(tracker.get_value(), -2.20), point(tracker.get_value(), -1.56),
                 color=WHITE, stroke_width=3),
            Dot(point(tracker.get_value(), -2.20), radius=0.10, color=WHITE),
        ))
        self.add(cursor)
        self.play(tracker.animate.set_value(0), run_time=2.45, rate_func=linear)
        self.play(read.animate.set_fill(BLUE, 0.50), run_time=0.50)
        self.play(tracker.animate.set_value(4.95), run_time=2.45, rate_func=linear)
        self.play(FadeOut(cursor), FadeOut(read_label), FadeOut(test_label), run_time=0.38)
        _, _, _, _, _, _, reviews, spaced = week_timeline()
        self.play(FadeOut(read), ReplacementTransform(test, reviews), FadeIn(spaced), run_time=1.5)
        self.wait(max(0.07, self.narration_s - self.elapsed()))


class S11ReturnAndHandoff(SpokenScene):
    def construct(self):
        field, rail, tag = study_stage()
        _, _, _, _, _, _, reviews, spaced = week_timeline()
        self.add(field, rail, tag, reviews, spaced)
        quiz = quiz_sheet().set_z_index(1)
        book = closed_book(2.96, 0.38)
        mind = brain()
        self.at("practicing pulling facts")
        self.play(FadeOut(spaced), FadeIn(book), ReplacementTransform(reviews, quiz),
                  FadeIn(mind), run_time=1.22)
        thought = idea(-3.03, 0.67).set_z_index(2)
        self.play(FadeIn(thought), run_time=0.36)
        self.play(thought.animate.move_to(point(3.16, 0.95)), run_time=1.38)
        self.at("better chance of sticking")
        self.play(quiz[0].animate.set_stroke(TEAL, 5), run_time=1.38)
        self.at("what happened just")
        empty = DashedVMobject(page(-3.35, 0.19, TEXT, 4.86, 2.32).set_fill(opacity=0),
                               num_dashes=40, dashed_ratio=0.63)
        score_label = label("5-minute scores", -3.35, 1.85, size=32)
        self.play(FadeOut(mind), run_time=0.44)
        self.play(FadeIn(empty, shift=RIGHT * 0.42), run_time=0.95)
        self.play(FadeIn(score_label), run_time=0.55)
        self.at("inspect the full table")
        self.play(empty.animate.set_stroke(TEXT, 4), run_time=0.95)
        self.at("design your own fair")
        plan = VGroup(page(3.35, 0.38, TEAL, 4.10, 4.45),
                      marks(2.74, 3.35, 0.75, TEAL, rows=4),
                      label("Study plan", 3.35, 1.69, TEAL, 35))
        plan[1].set_z_index(2)
        plan[2].set_z_index(2)
        self.play(FadeOut(thought), FadeOut(quiz[1]), FadeOut(book), run_time=0.35)
        self.play(ReplacementTransform(quiz[0], plan[0]), Write(plan[2]),
                  LaggedStart(*(GrowFromEdge(line, LEFT) for line in plan[1]), lag_ratio=0.12),
                  run_time=1.36)
        self.finish()


class S12End(EndCard):
    LINE = "Easy rereading generally builds less lasting recall than self-quizzing."
