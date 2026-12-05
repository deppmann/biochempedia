"""Personality across days and years, in one spiral notebook.

Colour map: BLUE = the first classmate, TEAL = the second, GOLD = averages,
TEXT = settings, evidence, and neutral marks. Slate and grey are paper and rules.
"""
import os

from bp_parts import *
from bp_style import EndCard

LESSON_TITLE = "Traits, Situations and Behavior Consistency"
FILM_TITLE = "Personality Across Days and Years"
PAGE = "#303C4E"
PAGE_LIGHT = "#354255"
COVER = "#212B3A"
PAPER_EDGE = "#697991"
INK = "#212C3C"
FACE = "#243446"
NEUTRAL = TEXT
LEFT_PAGE, RIGHT_PAGE = -3.06, 3.06
SCORE_X = -3.15
SCHOOL = (-1.35, 0.80)
ADULT = (-0.48, 1.67)
QUESTION = "What happens to the average?"


def point(x, y):
    return np.array([x, y, 0.0])


def box(w, h, x, y, fill, border=None, radius=0.15, stroke=2, opacity=1):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=fill,
        fill_opacity=opacity, stroke_color=border or fill,
        stroke_width=stroke if border else 0,
    ).move_to(point(x, y))


def label(words, x, y, size=32, color=TEXT, **kwargs):
    return T(words, size, color, **kwargs).move_to(point(x, y))


def tab(words, x, y, color=TEXT, size=30):
    return boxed_label(words, color, size=size, pad=0.24, fill_opacity=0.09).move_to(point(x, y))


def segment(x1, y1, x2, y2, color=TEXT, width=2, opacity=1):
    return Line(point(x1, y1), point(x2, y2), color=color, stroke_width=width, stroke_opacity=opacity)


def notebook():
    """The cover, two ruled leaves, and binding are fixed across cuts."""
    cover = box(12.86, 6.92, 0, -0.08, COVER, PAPER_EDGE, radius=0.25)
    leaf_edges = box(12.60, 6.67, 0, -0.03, PAPER_EDGE, radius=0.21)
    leaves = VGroup(*(box(5.96, 6.54, x, 0.05, c, radius=0.19)
                      for x, c in [(LEFT_PAGE, PAGE), (RIGHT_PAGE, PAGE_LIGHT)]))
    rules = VGroup(*(segment(x - 2.66, y, x + 2.66, y, PAPER_EDGE, 1, 0.16)
                     for x in (LEFT_PAGE, RIGHT_PAGE) for y in (-2.40, -1.78, -1.16, -0.54, 0.08, 0.70, 1.32, 1.94, 2.56)))
    rings = VGroup(*(Ellipse(width=0.47, height=0.13, color=PAPER_EDGE, stroke_width=2.3)
                     .move_to(point(0, y)) for y in np.linspace(-2.96, 3.00, 15)))
    return VGroup(cover, leaf_edges, leaves, rules, rings)


def page_turn(scene, side=1, run_time=1.25):
    """A leaf lifts at the binding when the notebook changes subject."""
    edge = side * 5.97
    hinge_top, hinge_bottom = point(side * 0.16, 3.14), point(side * 0.16, -3.04)
    leaf = Polygon(hinge_top, point(edge, 3.14), point(edge, -3.04), hinge_bottom,
                   color=PAPER_EDGE, stroke_width=2, fill_color=PAGE_LIGHT, fill_opacity=1)
    lifted = Polygon(hinge_top, point(-side * 0.76, 2.68), point(-side * 0.76, -2.67), hinge_bottom,
                     color=PAPER_EDGE, stroke_width=2, fill_color=PAPER_EDGE, fill_opacity=1)
    leaf.stretch(0.02, 0, about_point=hinge_top)
    flat = box(5.70, 6.18, side * 3.02, 0.05, PAGE_LIGHT, PAPER_EDGE)
    scene.play(Transform(leaf, flat), run_time=run_time * 0.36)
    scene.play(Transform(leaf, lifted), run_time=run_time * 0.39)
    scene.play(FadeOut(leaf, shift=-0.2 * side * RIGHT), run_time=run_time * 0.25)


def portrait(color, x, y, adult=False, scale=1):
    """A school portrait and its later retest share hair, glasses, and ink."""
    frame = box(2.44, 2.48, 0, 0, INK, color, radius=0.22)
    field = box(2.13, 2.17, 0, 0, color, radius=0.14, opacity=0.20)
    shoulders = Ellipse(width=1.66, height=0.72, stroke_width=0, fill_color=color, fill_opacity=0.89).move_to(DOWN * 0.64)
    face = Ellipse(width=0.97 if adult else 1.02, height=1.31 if adult else 1.18,
                   fill_color=FACE, fill_opacity=1, stroke_color=color, stroke_width=3).move_to(UP * 0.17)
    hair = ArcBetweenPoints(point(-0.45, 0.43), point(0.45, 0.43), angle=-1.25 if color == BLUE else -1.95)
    hair.set_stroke(color, 9 if adult else 12)
    eyes = VGroup(*(Dot(point(dx, 0.20), radius=0.042, color=TEXT) for dx in (-0.18, 0.18)))
    smile = ArcBetweenPoints(point(-0.18, -0.10), point(0.18, -0.10), angle=0.68).set_stroke(color, 2.4)
    features = VGroup()
    if color == TEAL:
        for dx in (-0.18, 0.18):
            features.add(box(0.26, 0.16, dx, 0.21, FACE, TEXT, radius=0.04, opacity=0, stroke=2))
        features.add(segment(-0.05, 0.22, 0.05, 0.22, width=1.8))
    if adult:
        features.add(segment(-0.37, 0.51, -0.42, 0.40, TEXT), segment(0.36, 0.52, 0.42, 0.41, TEXT))
        features.add(segment(-0.24, -0.18, -0.14, -0.23, color), segment(0.24, -0.18, 0.14, -0.23, color))
    return VGroup(frame, field, shoulders, face, hair, eyes, smile, features).scale(scale).move_to(point(x, y))


def scene_sketch(setting, x, y):
    person = portrait(BLUE, x, y + 0.58, scale=1.12)
    desk = box(3.92, 0.85, x, y - 1.02, COVER, PAPER_EDGE)
    if setting == "Math":
        material = box(1.37, 0.55, x - 0.27, y - 0.98, PAGE, TEXT, stroke=1.5)
        marks = VGroup(segment(x - 0.73, y - 0.89, x + 0.17, y - 0.89, BLUE),
                       segment(x - 0.73, y - 1.06, x - 0.02, y - 1.06, BLUE),
                       segment(x + 0.52, y - 1.22, x + 0.97, y - 0.66, BLUE, 5))
    else:
        material = Ellipse(width=1.42, height=0.49, color=BLUE, stroke_width=2.5).move_to(point(x, y - 1.0))
        marks = VGroup(*(segment(x + dx, y + 1.25, x + dx * 1.24, y + 1.55, TEXT, 2.8)
                         for dx in (1.02, 1.28, 1.54)))
    return VGroup(person, desk, material, marks)


def age_portraits():
    schools = VGroup(portrait(BLUE, -4.42, -0.15), portrait(TEAL, -1.68, -0.15))
    adults = VGroup(portrait(BLUE, 1.68, -0.15, adult=True), portrait(TEAL, 4.42, -0.15, adult=True))
    return schools, adults


def age_headings():
    return VGroup(label("School", LEFT_PAGE, 2.82, 34), label("Adulthood", RIGHT_PAGE, 2.82, 34))


def schematic():
    return scope_tag(size=28, color=TEXT).shift(UP * 0.48 + LEFT * 0.95)


def score_mark(color, x, y, width=1.90):
    return box(width, 0.40, x, y, color, radius=0.14)


def ranked_spread(use_portraits=False):
    """The same two ranks and their arithmetic midpoints on the same page columns."""
    columns, means = [], []
    for index, (x, ys) in enumerate([(LEFT_PAGE, SCHOOL), (RIGHT_PAGE, ADULT)]):
        marks = VGroup()
        for color, y in zip((BLUE, TEAL), ys):
            visual = portrait(color, x, y, adult=index == 1, scale=0.62) if use_portraits else score_mark(color, x, y)
            marks.add(visual)
        columns.append(marks)
        means.append(score_mark(GOLD, x, np.mean(ys), 1.40))
    headings = age_headings()
    tag = schematic()
    return headings, columns[0], columns[1], VGroup(*means), tag


def score_y(score):
    return -2.00 + (score - 2) * 0.96


def score_panel():
    axis = Plot(box=(-5.02, -1.8, score_y(2), score_y(6)), xr=(0, 1), yr=(2, 6),
                yticks=range(2, 7), color=PAPER_EDGE, size=28)
    for tick in axis.tick_labels:
        tick.set_color(TEXT).shift(LEFT * 0.12)
    scale = VGroup(axis.axes[1], axis.ticks, axis.tick_labels, label("Scores", LEFT_PAGE, 2.59, 34))
    blue = score_mark(BLUE, SCORE_X, score_y(3))
    teal = score_mark(TEAL, SCORE_X, score_y(5))
    return scale, blue, teal


def prediction_arrows():
    arrows = []
    for color, value, direction in [(BLUE, 3, -1), (TEAL, 5, 1)]:
        y = score_y(value)
        x = -1.21
        vertices = [(-.28, 0), (.28, 0), (.28, .49), (.67, .49), (0, .88), (-.67, .49), (-.28, .49)]
        arrows.append(Polygon(*(point(x + dx, y + direction * dy) for dx, dy in vertices),
                              stroke_width=0, fill_color=color, fill_opacity=1))
    return VGroup(*arrows)


def prediction_card():
    empty = box(4.74, 2.25, RIGHT_PAGE, -0.23, "#735C32", GOLD, radius=0.20)
    prompt = question_card(QUESTION, y=1.70, color=GOLD, size=32, max_w=5.4)
    prompt.shift(RIGHT * (RIGHT_PAGE + 0.5))
    return empty, prompt


def equation(parts, y):
    row = VGroup(*(M(word, 38, color) for word, color in parts)).arrange(RIGHT, buff=0.19)
    return row.move_to(point(RIGHT_PAGE, y))


def retest_graph():
    return Plot(box=(-5.37, 5.23, -2.12, 1.65), xr=(5, 65), yr=(0, 0.90),
                color=PAPER_EDGE, stroke=2.8)


def rank_consistency(age):
    # Bleidorn et al. (2022), Table 5, model 3, at the paper's 4.24-year interval.
    return (0.069 - 0.011 * 4.24 + 0.029 * min(age, 20)
            + 0.018 * np.clip(age - 20, 0, 5) + 0.001 * max(0, age - 25))


def conscientiousness_increase(age):
    # Bleidorn et al. (2022), pp. 13 and 18. Integrate the schematic linear decline
    # in the reported rate from about 0.20 at 20 to approximately zero by 50.
    years = np.clip(age - 20, 0, 30)
    return 0.20 * (years - years ** 2 / 60) / 4.24


def age_tick(graph, age, words, color=TEXT):
    x, y, _ = graph.pt(age, 0)
    return VGroup(segment(x, y, x, y - 0.16, color, 2.5), label(words, x, y - 0.43, 28, color))


def report_card(color, x, y, width=2.15, height=1.56, folded=False):
    """A report with writing marks and no ratings."""
    body = box(width, height, x, y, INK, color, stroke=2.5)
    lines = VGroup(*(segment(x - width * .30, y + dy * height,
                             x + width * end, y + dy * height, color, 2.5, 0.85)
                     for dy, end in [(0.20, 0.27), (0, 0.17), (-0.20, 0.28)]))
    if not folded:
        return VGroup(body, lines)
    flap = Polygon(point(x + width / 2 - .4, y + height / 2), point(x + width / 2, y + height / 2 - .4),
                   point(x + width / 2 - .4, y + height / 2 - .4), fill_color=color, fill_opacity=.85, stroke_width=0)
    return VGroup(body, lines, flap)


def report_stack(color=BLUE, x=LEFT_PAGE, y=-0.10):
    return VGroup(*(report_card(color, x + dx, y + dy, width=2.80, height=2.00, folded=True)
                    for dx, dy in [(-0.47, 0.44), (-0.18, 0.22), (0.12, 0), (0.42, -0.22)]))


def questionnaire(color=TEXT, x=RIGHT_PAGE):
    pad = box(3.26, 3.24, x, -0.10, INK, color, stroke=2.6)
    points = VGroup()
    for y in (0.76, 0.16, -0.44, -1.04):
        points.add(box(0.24, 0.24, x - 0.97, y, INK, color, radius=0.035, stroke=1.8))
        points.add(segment(x - 0.65, y, x + 0.92, y, color, 2.5, 0.76))
    return VGroup(pad, points)


def questionnaire_tab():
    return tab("Trait questionnaire", RIGHT_PAGE, 2.36)


def questionnaire_checks():
    return VGroup(*(VMobject(color=BLUE, stroke_width=3.6).set_points_as_corners(
        [point(2.00, y), point(2.08, y - .07), point(2.22, y + .10)])
        for y in (.76, .16, -.44, -1.04)))


def report_pair(color, y):
    report = report_card(color, LEFT_PAGE, y, folded=True)
    link = segment(report.get_right()[0] + .12, y, 1.24, y, color, 3.3)
    return report, link


def study_pairs():
    single, single_link = report_pair(TEXT, .91)
    average, average_link = report_pair(GOLD, -1.10)
    average_label = T("Average report", 30, GOLD).next_to(average, DOWN, buff=.14)
    return single, single_link, average, average_link, average_label


def correlation_chart():
    """Fleeson and Gallagher (2009), Table 4, emotional stability."""
    zero = -5.54
    units = 6.6
    rows = []
    for name, value, color, y in [("Single report", 0.31, TEXT, 0.68),
                                   ("Average report", 0.53, GOLD, -1.34)]:
        w = value * units
        bar = score_mark(color, zero + w / 2, y, w).stretch(2.3, 1)
        name_label = T(name, 32, color).move_to(point(zero + .15, y + .87), aligned_edge=LEFT)
        value_label = M(f"{value:.2f}", 35, color).next_to(bar, RIGHT, buff=.28)
        rows.append((bar, name_label, value_label))
    axis = segment(zero, 1.14, zero, -1.89, PAPER_EDGE, 3.4)
    zero_label = label("0", zero, -2.25, 29)
    return axis, zero_label, rows


class S00LinkAndHook(SpokenScene):
    def construct(self):
        math = scene_sketch("Math", LEFT_PAGE, -0.12)
        lunch = scene_sketch("Lunch", RIGHT_PAGE, -0.12)
        math_label = label("Math", LEFT_PAGE, 2.55)
        lunch_label = label("Lunch", RIGHT_PAGE, 2.55)
        self.add(notebook(), math)
        self.at("behavior varies")
        self.play(FadeIn(math_label), run_time=0.36)
        self.play(FadeOut(math, shift=LEFT * 0.52), FadeOut(math_label),
                  FadeIn(lunch, shift=LEFT * 0.62), run_time=1.30)
        self.play(FadeIn(lunch_label), run_time=0.40)

        self.at("averages reveal patterns")
        examples = VGroup(*(score_mark(BLUE, x, y, 0.92) for x, y in
                            [(-4.43, 0.98), (-3.62, -0.75), (-2.78, 0.12), (-1.83, 0.67)]))
        self.play(FadeOut(lunch), FadeOut(lunch_label), FadeIn(examples), run_time=0.67)
        self.play(Transform(examples, VGroup(*(score_mark(BLUE, x, 0.18, 0.92)
                                               for x in (-4.43, -3.62, -2.78, -1.83)))),
                  run_time=1.02)
        average = tab("Average", LEFT_PAGE, -0.70, GOLD)
        self.play(FadeIn(average), run_time=0.43)

        self.at("can those patterns change")
        schools, adults = age_portraits()
        school_head, adult_head = age_headings()
        self.play(FadeOut(examples), FadeOut(average), run_time=0.36)
        self.play(FadeIn(schools), run_time=0.52)
        arrivals = VGroup(*(p.copy() for p in schools))
        self.play(Transform(arrivals, adults.copy()), run_time=1.40)
        self.remove(arrivals)
        self.add(adults)
        self.play(FadeIn(school_head), FadeIn(adult_head), run_time=0.61)

        self.at("usual tendency")
        trait = tab("Trait: usual tendency", LEFT_PAGE, -2.38, TEXT, 33)
        self.play(FadeIn(trait), run_time=0.66)
        self.at("imagine measuring")
        self.play(FadeOut(trait), run_time=0.40)
        blanks = VGroup(*(box(2.06, .63, x, -1.95, INK, PAPER_EDGE, radius=.09)
                          for x in (-4.42, -1.68, 1.68, 4.42)))
        self.play(LaggedStart(*(FadeIn(b, shift=DOWN * .34) for b in blanks), lag_ratio=0.48), run_time=2.65)
        self.at("compare each person")
        pair = ((blanks[0], blanks[2]), (blanks[1], blanks[3]))
        self.play(LaggedStart(*(AnimationGroup(*(b.animate.set_fill(col, opacity=.42).set_stroke(col, 2.5)
                                                 for b in pair[i]))
                                for i, col in enumerate((BLUE, TEAL))), lag_ratio=.55), run_time=1.90)
        self.finish()


class S01Title(TitleCard):
    TITLE = FILM_TITLE
    LESSON = LESSON_TITLE

    def construct(self):
        schools, adults = age_portraits()
        blanks = VGroup(*(box(2.06, .63, x, -1.95, col, col, radius=.09, stroke=2.5, opacity=.42)
                          for x, col in [(-4.42, BLUE), (-1.68, TEAL), (1.68, BLUE), (4.42, TEAL)]))
        self.add(notebook(), schools, adults, blanks)
        title = fit_text(self.TITLE, 10.55, 48, min_size=36, font=TITLE_FONT).move_to(point(0, 2.43))
        lesson = label(self.LESSON, 0, 1.74, 28)
        plate = box(11.40, 1.80, 0, 2.12, BG, GOLD, radius=0.20)
        self.add(plate)
        self.play(FadeIn(title), FadeIn(lesson), run_time=4 / 15)
        self.wait(1)
        self.play(FadeOut(title), FadeOut(lesson), run_time=4 / 15)
        self.play(FadeOut(plate, shift=UP * .14), FadeOut(blanks), run_time=7 / 15)


class S02TwoMeasures(SpokenScene):
    def construct(self):
        headings, school, adult, means, tag = ranked_spread()
        schools, adults = age_portraits()
        self.add(notebook(), schools, adults, headings)
        self.at("who scored higher")
        self.play(FadeOut(schools), FadeOut(adults), run_time=.70)
        self.play(LaggedStart(*(GrowFromCenter(mark) for mark in reversed(school)), lag_ratio=.35),
                  FadeIn(tag), run_time=1.36)
        self.at("check whether")
        traces = VGroup(*(segment(LEFT_PAGE + 0.71, a, RIGHT_PAGE - 0.71, b, color, 9)
                          for a, b, color in zip(SCHOOL, ADULT, (BLUE, TEAL))))
        arrivals = school.copy()
        self.play(Transform(arrivals, adult.copy()), run_time=2.25)
        self.remove(arrivals)
        self.add(adult)
        self.at("how well peers")
        # Reaching the same peer order at the far side highlights the two ranks.
        rank_backs = VGroup(*(box(3.85, .68, RIGHT_PAGE, y, color, opacity=.27)
                             for y, color in zip(ADULT, (BLUE, TEAL))))
        self.add(rank_backs.set_opacity(0))
        self.bring_to_front(adult)
        self.play(LaggedStart(*(Create(t) for t in traces), lag_ratio=0.45),
                  LaggedStart(*(AnimationGroup(back.animate.set_fill(col, opacity=.30))
                                for back, col in zip(reversed(rank_backs), (TEAL, BLUE))), lag_ratio=.60),
                  run_time=2.38)
        rule = tab("Rank-order consistency", LEFT_PAGE, -2.55, TEXT)
        self.at("rank order consistency")
        self.play(FadeIn(rule), run_time=0.60)
        self.play(FadeOut(traces), FadeOut(rank_backs), run_time=0.62)

        self.at("we can separately track")
        self.play(FadeOut(rule), GrowFromCenter(means[0]), run_time=0.80)
        guide = segment(LEFT_PAGE + .72, np.mean(SCHOOL), RIGHT_PAGE - .72, np.mean(ADULT), GOLD, 12)
        self.play(TransformFromCopy(means[0], means[1]), Create(guide), run_time=2.00)
        avg = label("Average", RIGHT_PAGE, np.mean(ADULT) - 0.49, 29, GOLD)
        self.play(FadeIn(avg), FadeOut(guide), run_time=0.79)
        self.at("mean level change")
        self.play(FadeIn(tab("Mean-level change", LEFT_PAGE, -2.55, GOLD)), run_time=1.0)
        self.finish()


class S03Predict(SpokenScene):
    def construct(self):
        heads, school, adult, means, tag = ranked_spread()
        avg = label("Average", RIGHT_PAGE, np.mean(ADULT) - 0.49, 29, GOLD)
        old = VGroup(heads, school, adult, means, avg, tab("Mean-level change", LEFT_PAGE, -2.55, GOLD))
        self.add(notebook(), old, tag)
        self.at("let's try")
        self.play(FadeOut(old), run_time=0.45)
        page_turn(self, side=-1, run_time=1.30)
        scale, blue, teal = score_panel()
        self.play(FadeIn(scale), FadeIn(blue), FadeIn(teal), run_time=1.30)

        down, up = prediction_arrows()
        self.at("score rises")
        teal_focus = box(3.30, .84, SCORE_X, score_y(5), TEAL, opacity=.48)
        blue_focus = box(3.30, .84, SCORE_X, score_y(3), BLUE, opacity=.48)
        self.add(teal_focus.set_fill(opacity=0))
        self.bring_to_front(teal)
        self.play(GrowFromEdge(up, DOWN), teal_focus.animate.set_fill(opacity=.48), run_time=1.14)
        self.at("falls by exactly")
        self.add(blue_focus.set_fill(opacity=0))
        self.bring_to_front(blue)
        self.play(GrowFromEdge(down, UP), blue_focus.animate.set_fill(opacity=.48), FadeOut(teal_focus), run_time=1.31)
        area, prompt = prediction_card()
        self.at("the same amount", lead=0)
        self.play(Write(prompt.question), FadeOut(blue_focus), run_time=.93)
        self.at("what will happen")
        self.play(GrowFromEdge(area, UP, rate_func=linear), run_time=2.32)
        self.finish()


class S04PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(notebook(), schematic(), *score_panel(), prediction_arrows(), *prediction_card())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S05RevealAverage(SpokenScene):
    def construct(self):
        scale, blue, teal = score_panel()
        area, prompt = prediction_card()
        arrows = prediction_arrows()
        self.add(notebook(), schematic(), scale, blue, teal, arrows, area, prompt)

        self.at("add both scores")
        formula = label("Sum ÷ number of scores", RIGHT_PAGE, 2.26, 32, GOLD)
        self.play(FadeOut(prompt), FadeOut(arrows), FadeOut(area, shift=DOWN * .33), run_time=0.36)
        self.play(Write(formula), run_time=1.43)
        first = equation([("3", BLUE), ("+", TEXT), ("5", TEAL), ("=", TEXT), ("8", TEXT)], 0.88)
        second = equation([("2", BLUE), ("+", TEXT), ("6", TEAL), ("=", TEXT), ("8", TEXT)], -0.22)
        result = equation([("8", TEXT), ("÷", TEXT), ("2", TEXT), ("=", TEXT), ("4", GOLD)], -1.65)

        self.at("3 plus 5")
        first_slip = box(4.10, .76, RIGHT_PAGE, .88, "#222A39", PAPER_EDGE, opacity=1)
        second_slip = box(4.10, .76, RIGHT_PAGE, -.22, "#222A39", PAPER_EDGE, opacity=1)
        result_slip = box(4.10, .86, RIGHT_PAGE, -1.65, "#574526", GOLD, opacity=1)
        self.play(FadeIn(first_slip), FadeIn(first[0]), run_time=.25)
        self.at("plus 5", lead=0)
        self.play(FadeIn(first[1]), FadeIn(first[2]), run_time=.42)
        self.at("makes 8", lead=0)
        self.play(FadeIn(first[3:]), run_time=0.48)

        self.at("after the change")
        self.play(blue.animate.set_y(score_y(2)), teal.animate.set_y(score_y(6)), run_time=1.05)
        self.at("2 plus 6")
        self.play(FadeIn(second_slip), FadeIn(second[:3]), run_time=0.73)
        self.at("also makes 8", lead=0)
        self.play(FadeIn(second[3:]), run_time=0.48)

        self.at("8 divided by 2")
        sum_bracket = BraceBetweenPoints(point(RIGHT_PAGE + 2.17, .88),
                                          point(RIGHT_PAGE + 2.17, -.22),
                                          direction=RIGHT, color=GOLD)
        self.play(Create(sum_bracket), FadeIn(result_slip), FadeIn(result[:4]), run_time=0.93)
        self.at("is 4", lead=0)
        self.play(FadeIn(result[4]), run_time=0.44)

        self.at("the average stays")
        mean = score_mark(GOLD, SCORE_X, score_y(4), 1.65)
        guide = DashedLine(point(-4.88, score_y(4)), point(-1.33, score_y(4)),
                           color=GOLD, stroke_width=2.5, stroke_opacity=0.76)
        self.play(Create(guide), GrowFromCenter(mean), run_time=1.25)
        self.at("both people changed")
        self.play(Indicate(blue, color=BLUE, scale_factor=1.12),
                  Indicate(teal, color=TEAL, scale_factor=1.12), run_time=0.95)
        self.finish()


class S06LifespanEvidence(SpokenScene):
    def construct(self):
        self.add(notebook(), schematic())
        schools, adults = age_portraits()
        self.at("researchers retest")
        self.play(FadeIn(schools), run_time=.72)
        self.play(TransformFromCopy(schools, adults), run_time=1.65)
        headings = age_headings()
        self.play(FadeIn(headings), run_time=.55)

        self.at("in studies pooled")
        graph = retest_graph()
        credit = label("Bleidorn and colleagues", RIGHT_PAGE, 2.60, 28)
        rank_title = label("Rank-order consistency", LEFT_PAGE, 2.59, 33)
        self.play(FadeOut(VGroup(schools, adults, headings)), FadeIn(graph), run_time=1.05)
        self.play(FadeIn(credit), FadeIn(rank_title), run_time=.63)
        self.at("rankings grew steadier")
        youth = graph.curve(rank_consistency, x1=25, width=12)
        later = graph.curve(rank_consistency, x0=25, width=12)
        self.play(Create(youth), run_time=2.50)

        self.at("little evidence of")
        self.play(Create(later), run_time=2.72)
        caveat = label("Little evidence of increase", RIGHT_PAGE, 0.13, 29)
        self.play(FadeIn(caveat), run_time=.53)
        self.at("after age 25")
        tick = age_tick(graph, 25, "Age 25")
        self.play(FadeIn(tick), run_time=.63)

        self.at("average conscientiousness")
        gold_title = label("Average conscientiousness", LEFT_PAGE - .10, 2.59, 29, GOLD)
        self.play(FadeOut(VGroup(youth, later, tick, caveat)), swap(rank_title, gold_title), run_time=.80)
        self.at("organization and follow")
        gloss = label("Organization and\nfollow-through", RIGHT_PAGE, 1.40, 30)
        self.play(FadeIn(gloss), run_time=.56)
        self.at("rose until about")
        years = ValueTracker(20.05)

        def area():
            age = years.get_value()
            return Polygon(graph.pt(20, 0),
                           *(graph.pt(t, conscientiousness_increase(t)) for t in np.linspace(20, age, 61)),
                           graph.pt(age, 0), stroke_width=0, fill_color=GOLD, fill_opacity=.27)

        fill = always_redraw(area)
        rise = graph.live_curve(conscientiousness_increase, years, color=GOLD, width=10, x0=20)
        self.add(fill, rise)
        self.play(years.animate.set_value(50), FadeOut(gloss), run_time=1.20, rate_func=linear)
        fill.clear_updaters()
        rise.clear_updaters()
        self.at("age 50", lead=0)
        end = Dot(graph.pt(50, conscientiousness_increase(50)), radius=.10, color=GOLD)
        self.play(FadeIn(end), FadeIn(age_tick(graph, 50, "About 50", GOLD)), run_time=.67)
        self.finish()


class S07GuidingIdea(SpokenScene):
    def construct(self):
        heads, school, adult, means, tag = ranked_spread(use_portraits=True)
        days = report_stack()
        self.add(notebook(), days)
        self.at("typical across days")
        average_days = tab("Average", LEFT_PAGE, -0.14, GOLD)
        self.play(ReplacementTransform(days, average_days), run_time=1.28)
        self.at("changes across years")
        self.play(FadeOut(average_days), run_time=.38)
        self.play(FadeIn(heads), FadeIn(tag), FadeIn(school), run_time=1.16)

        self.at("over years people")
        self.play(TransformFromCopy(school, adult), run_time=2.28)
        self.play(GrowFromCenter(means[0]), run_time=.55)
        self.at("group averages shift")
        self.play(TransformFromCopy(means[0], means[1]), run_time=1.32)

        self.at("over days")
        self.play(FadeOut(VGroup(heads, school, adult, means, tag)), run_time=.47)
        page_turn(self, run_time=1.05)
        reports = report_stack()
        self.play(FadeIn(reports, shift=UP * 0.32), run_time=.54)
        self.at("trait questionnaire")
        self.play(FadeIn(questionnaire_tab(), shift=DOWN * .29), run_time=.70)
        self.finish()


class S08StudyDesign(SpokenScene):
    def construct(self):
        stack, q_title = report_stack(), questionnaire_tab()
        packet = questionnaire()
        study = label("Fleeson and Gallagher", LEFT_PAGE, 2.36, 33)
        self.add(notebook(), stack, q_title)
        self.at("and gallagher pooled")
        self.play(FadeIn(study), run_time=.46)
        sources = VGroup(*(report_card(PAPER_EDGE, x, -.10, 1.66, 2.00)
                           for x in (-4.87, -3.06, -1.25)))
        self.at("pooled 15")
        self.play(ReplacementTransform(stack, sources), run_time=.55)
        fifteen = tab("15 datasets", LEFT_PAGE, -2.22, TEXT)
        self.at("15 sets of data", lead=0)
        self.play(FadeIn(fifteen), run_time=.70)
        stack = report_stack()
        self.play(ReplacementTransform(sources, stack), run_time=1.56)

        self.at("participants filled out")
        self.play(FadeIn(packet, shift=UP * .40), run_time=.65)
        completed = questionnaire_checks()
        self.play(LaggedStart(*(Create(c) for c in completed), lag_ratio=.40), run_time=1.93)

        self.at("they repeatedly rated")
        self.play(FadeOut(fifteen), FadeOut(study), run_time=.41)
        binding = [m.get_center().copy() for m in stack]
        spread = [point(x, y) for x, y in [(-4.39, .94), (-1.71, .94), (-4.39, -1.18), (-1.71, -1.18)]]
        destinations = VGroup(*(report_card(BLUE, x, y, width=2.24, height=1.74, folded=True)
                                for x, y, _ in spread))
        self.play(LaggedStart(*(Transform(m, d) for m, d in zip(stack, destinations)), lag_ratio=.33), run_time=2.84)
        original = report_stack()
        self.play(LaggedStart(*(Transform(m, d.move_to(p)) for m, d, p in zip(stack, original, binding)),
                              lag_ratio=.22), run_time=1.25)

        self.at("researchers paired each")
        pointer = SurroundingRectangle(packet, buff=.13, corner_radius=.16, color=PAPER_EDGE, stroke_width=2.3)
        self.play(Create(pointer), run_time=.92)
        single, single_link, average, average_link, average_label = study_pairs()
        chosen = stack[1]
        stack_shift = DOWN * 1.32
        home = chosen.copy().shift(stack_shift)
        self.at("with one randomly")
        self.play(Transform(chosen, single),
                  *(card.animate.shift(stack_shift) for card in stack if card is not chosen), run_time=.78)
        self.play(Create(single_link), run_time=.48)

        self.at("then with the")
        self.play(FadeOut(single_link), Transform(chosen, home), run_time=.53)
        self.at("person's average across")
        self.play(*(Transform(card, average.copy()) for card in stack), run_time=.70)
        self.remove(stack, *stack)
        self.add(average)
        self.play(FadeIn(average_label), Create(average_link), FadeOut(pointer), run_time=.46)

        # The second classmate repeats the pairing procedure, without a displayed score.
        teal_y = -2.33
        teal = VGroup(report_card(TEAL, 1.70, teal_y, 1.40, .77),
                      score_mark(GOLD, 3.30, teal_y, .92),
                      report_card(TEXT, 4.93, teal_y, 1.40, .77),
                      segment(2.50, teal_y, 2.78, teal_y, TEAL, 2.8),
                      segment(3.84, teal_y, 4.15, teal_y, TEAL, 2.8))
        self.play(FadeIn(teal), run_time=.52)
        self.finish()


class S09ReadCorrelation(SpokenScene):
    def construct(self):
        card_title = questionnaire_tab()
        form = VGroup(questionnaire(), questionnaire_checks())
        single, single_link, average, average_link, average_label = study_pairs()
        self.add(notebook(), card_title, form, average, average_link, average_label)
        self.at("correlation measures")
        self.play(FadeIn(single, shift=LEFT * .24), run_time=.72)
        self.play(Create(single_link), run_time=1.25)
        reports = VGroup(single, average, average_label)
        paths = VGroup(single_link, average_link)
        self.at("a bigger number")
        match = tab("Closer match", LEFT_PAGE, 2.43)
        self.play(FadeIn(match), run_time=.60)
        self.play(Indicate(VGroup(*paths), color=TEXT, scale_factor=1.02), run_time=1.23)

        self.at("emotional stability")
        head = label("Emotional stability", LEFT_PAGE, 2.63, 36)
        gloss = tab("Tendency to stay calm", RIGHT_PAGE, 2.63, TEXT, 29)
        calm = portrait(BLUE, RIGHT_PAGE, -.10, scale=1.25)
        axis, zero, rows = correlation_chart()
        self.play(FadeOut(VGroup(paths, reports, form, match, card_title)), Create(axis), run_time=.72)
        self.play(FadeIn(head), FadeIn(zero), run_time=.84)
        self.play(FadeIn(calm, shift=UP * .34), run_time=.82)
        self.play(FadeIn(gloss), run_time=.51)

        single, single_label, value_single = rows[0]
        mean, mean_label, value_mean = rows[1]
        self.at("questionnaire correlation")
        self.play(FadeOut(gloss), FadeOut(calm), run_time=.69)
        self.at("single reports")
        self.play(FadeIn(single_label), run_time=.72)
        self.at("reports was")
        self.play(LaggedStart(GrowFromEdge(single, LEFT), FadeIn(value_single), lag_ratio=.46), run_time=.78)

        self.at("each person's average")
        self.play(FadeIn(mean_label), run_time=.52)
        self.at("average it rose", lead=.35)
        self.play(LaggedStart(GrowFromEdge(mean, LEFT), FadeIn(value_mean), lag_ratio=.46), run_time=1.0)

        self.at("averaging smooths")
        small_reports = VGroup(*(report_card(TEXT, x, -2.61, 1.28, .83) for x in (-1.77, -.34, 1.09, 2.52)))
        fold = report_card(GOLD, 3.37, -2.61, 1.36, .83, True)
        self.play(LaggedStart(*(FadeIn(r, shift=UP * .12) for r in small_reports),
                              lag_ratio=.16), run_time=1.06)
        self.play(ReplacementTransform(small_reports, fold), run_time=1.25)
        self.finish()


def desk_page():
    school = portrait(BLUE, LEFT_PAGE, .80, scale=1.12)
    table = box(4.62, 1.12, LEFT_PAGE, -1.04, COVER, PAPER_EDGE)
    return VGroup(school, table)


def group_page():
    page = report_card(TEXT, RIGHT_PAGE, -.03, 3.82, 3.12, folded=True)
    heading = tab("Group results", RIGHT_PAGE, 2.16)
    return VGroup(page, heading)


class S10ClassStudy(SpokenScene):
    def construct(self):
        head = label("Emotional stability", LEFT_PAGE, 2.63, 36)
        axis, zero, rows = correlation_chart()
        chart = VGroup(axis, zero, *(item for row in rows for item in row), head)
        prior_fold = report_card(GOLD, 3.37, -2.61, 1.36, .83, True)
        self.add(notebook(), chart, prior_fold)
        self.at("most participants")
        mini = VGroup(
            score_mark(TEXT, 1.55 + .31 * 2.72 / 2, .30, .31 * 2.72),
            score_mark(GOLD, 1.55 + .53 * 2.72 / 2, -.57, .53 * 2.72),
            segment(1.55, .80, 1.55, -1.00, PAPER_EDGE, 2.5),
            label("0.31", 3.02, .30, 29),
            label("0.53", 3.64, -.57, 29, GOLD),
        )
        chart_bars = VGroup(*(row[0] for row in rows))
        chart_labels = VGroup(zero, head, *(item for row in rows for item in row[1:]))
        self.play(FadeOut(chart_labels), FadeOut(prior_fold), run_time=.38)
        self.play(ReplacementTransform(chart_bars, mini[:2]), ReplacementTransform(axis, mini[2]),
                  run_time=.95)
        self.play(FadeIn(mini[3:]), run_time=.37)
        self.at("u .s. undergraduates")
        caveat = tab("Mostly US undergraduates", RIGHT_PAGE - .05, 2.16, TEXT, 29)
        self.play(FadeIn(caveat, shift=DOWN * .15), run_time=.70)
        self.at("across ages and cultures")
        diversity = label("Ages and cultures may differ", RIGHT_PAGE, -1.90, 28)
        note = box(5.34, 1.17, RIGHT_PAGE, -1.90, INK, PAPER_EDGE)
        self.play(FadeIn(note, shift=UP * .36), run_time=.61)
        self.play(FadeIn(diversity), run_time=.66)

        self.at("to study organization")
        self.play(FadeOut(VGroup(mini, caveat, diversity, note)), run_time=.50)
        page_turn(self, side=-1, run_time=1.12)
        desk = desk_page()
        self.play(FadeIn(desk), run_time=.58)
        materials = VGroup(report_card(BLUE, -3.58, -.98, 1.54, .78),
                           segment(-2.37, -1.34, -1.88, -.64, BLUE, 6))
        self.at("whether materials are", lead=.35)
        self.play(FadeIn(materials, shift=UP * .45), run_time=.76)
        readiness = tab("Materials ready", LEFT_PAGE, -2.21, TEXT)
        square = box(.49, .49, -5.47, -2.21, INK, BLUE, radius=.06, stroke=2.6)
        check = VMobject(color=BLUE, stroke_width=4.8).set_points_as_corners(
            [point(-5.60, -2.23), point(-5.48, -2.33), point(-5.33, -2.09)])
        self.play(FadeIn(readiness), FadeIn(square), run_time=.37)
        self.play(Create(check), run_time=.39)

        self.at("participation optional")
        invitation = tab("Participation optional", RIGHT_PAGE, 2.20)
        closed = box(2.89, 2.92, RIGHT_PAGE, -.23, COVER, PAPER_EDGE, radius=.18)
        spine = segment(2.01, -1.47, 2.01, 1.02, PAPER_EDGE, 2.5)
        self.play(FadeIn(closed), Create(spine), FadeIn(invitation), run_time=.90)
        self.at("parent permission")
        permission = label("Parent permission", RIGHT_PAGE, -2.36, 30)
        self.play(FadeIn(permission), run_time=.60)
        self.at("anonymous codes")
        entries = VGroup(*(report_card(TEXT, x, -.20, 1.30, 1.78, folded=True) for x in (1.58, 3.06, 4.54)))
        self.play(FadeOut(VGroup(closed, spine, invitation, permission)), run_time=.41)
        self.play(LaggedStart(*(FadeIn(card, shift=UP * .23) for card in entries), lag_ratio=.26), run_time=.86)
        self.at("group results")
        page, group_heading = group_page()
        self.play(ReplacementTransform(entries, page), run_time=.68)
        self.play(FadeIn(group_heading), run_time=.44)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        page = group_page()
        self.add(notebook(), page)
        self.at("think back to")
        schools, adults = age_portraits()
        self.play(FadeOut(page, shift=LEFT * .60), FadeIn(schools), run_time=1.30)
        self.at("collect many check ins")
        first_stack, second_stack = report_stack(), report_stack(TEAL, RIGHT_PAGE)
        self.play(FadeOut(schools), FadeIn(first_stack, shift=UP * .31),
                  FadeIn(second_stack, shift=UP * .31), run_time=1.33)
        averages = VGroup(tab("Average", LEFT_PAGE, -.11, GOLD), tab("Average", RIGHT_PAGE, -.11, GOLD))
        self.at("see what each usually")
        self.play(ReplacementTransform(first_stack, averages[0].box),
                  ReplacementTransform(second_stack, averages[1].box), run_time=1.00)
        self.play(FadeIn(averages[0].label), FadeIn(averages[1].label), run_time=.48)

        self.at("measure their traits")
        self.play(FadeOut(averages), run_time=.38)
        page_turn(self, run_time=1.14)
        self.play(FadeIn(adults), FadeIn(age_headings()[1]), run_time=.66)
        self.at("which differences lasted")
        heads, school, adult, means, tag = ranked_spread(use_portraits=True)
        self.play(ReplacementTransform(adults, adult), FadeIn(school), FadeIn(heads[0]), FadeIn(tag), run_time=1.19)
        self.at("how the group shifted")
        self.play(GrowFromCenter(means[0]), run_time=.60)
        self.play(TransformFromCopy(means[0], means[1]), run_time=1.06)

        self.at("a familiar pattern")
        bracket = VGroup(*(BraceBetweenPoints(point(x - 1.16, ys[0] - .20), point(x - 1.16, ys[1] + .20),
                                              direction=LEFT, color=PAPER_EDGE)
                           for x, ys in [(LEFT_PAGE, SCHOOL), (RIGHT_PAGE, ADULT)]))
        self.play(LaggedStart(*(GrowFromCenter(b.set_color(TEXT)) for b in bracket), lag_ratio=.26),
                  run_time=1.43)
        self.at("while people change")
        paths = VGroup(*(segment(LEFT_PAGE + .86, a, RIGHT_PAGE - .86, b, color, 10)
                         for a, b, color in zip(SCHOOL, ADULT, (BLUE, TEAL))))
        self.play(LaggedStart(*(Create(p) for p in paths), lag_ratio=.24), run_time=1.24)
        self.finish()


class S12End(EndCard):
    LINE = "People can keep their rank even while the group average shifts."
