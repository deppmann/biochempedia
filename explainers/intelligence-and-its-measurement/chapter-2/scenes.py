"""An overhead archive desk for What Shapes Intelligence Scores.

Colour map: BLUE tasks and abilities; GOLD observed scores; TEAL comparison
groups; PURPLE uncertainty; ORANGE irrelevant barriers; GREY desk details.
"""

from bp_parts import *
from bp_style import EndCard

PURPLE = "#A888E0"
ORANGE = "#F4A075"
DESK = "#171C27"
PAPER = "#234458"
FOLDER = "#214648"
RULE = "#547183"

LEFT_PAGE, RIGHT_PAGE = -3.55, 3.55
QUESTION = "What happens to the order?"
START_SCORES = (-3.85, -1.45, 1.05)
SCORE_SHIFT = 2.65
SYMBOLS = ("circle", "square", "triangle")


def desk():
    return RoundedRectangle(
        width=13.15, height=7.18, corner_radius=0.22,
        fill_color=DESK, fill_opacity=1, stroke_color="#353F50", stroke_width=1.5,
    ).set_z_index(-5)


def plate(w, h, x=0, y=0, color=BLUE, fill=PAPER, stroke=2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.17,
        stroke_color=color, stroke_width=stroke,
        fill_color=fill, fill_opacity=1,
    ).move_to([x, y, 0])


def heading(text, x, y, color=TEXT, size=31):
    return T(text, size=size, color=color, weight=BOLD).move_to([x, y, 0])


def tag(text, x, y, color=TEXT, size=28):
    return boxed_label(text, color=color, size=size, min_size=28, pad=0.17).move_to([x, y, 0])


def schematic():
    return scope_tag(size=28, color=TEXT).shift(LEFT * 0.26 + UP * 0.20)


def rule(x1, x2, y, color=RULE, width=3):
    return Line([x1, y, 0], [x2, y, 0], color=color, stroke_width=width)


def folder(x=0, y=-0.2, w=10.9, h=5.5, color=TEAL):
    body = plate(w, h, x, y, color=color, fill=FOLDER)
    tab = plate(w * 0.31, 0.66, x - w * 0.26, y + h / 2 - 0.03,
                color=color, fill=FOLDER, stroke=0)
    tab.set_z_index(-1)
    return VGroup(tab, body)


def task_glyph(x, y, scale=1):
    """A sample geometric test item, printed identically when reused."""
    dot = Circle(radius=0.23, color=BLUE, stroke_width=3)
    square = Square(side_length=0.43, color=BLUE, stroke_width=3)
    triangle = Triangle(color=BLUE, stroke_width=3).set_height(0.46)
    return VGroup(dot, square, triangle).arrange(RIGHT, buff=0.32).scale(scale).move_to([x, y, 0])


def test_page(x, label=""):
    paper = plate(4.55, 5.12, x)
    marks = VGroup(
        task_glyph(x, 0.18, scale=1.36),
        rule(x - 1.59, x + 1.59, -0.55),
        rule(x - 1.59, x + 0.75, -0.86),
    )
    title = heading(label, x, 1.83, BLUE) if label else VGroup()
    return paper, marks, title


def archive_desk(question=False, adult_score=False):
    """Rebuild the opening records in the same positions for the return."""
    file = folder(-3.68, -0.24, 5.04, 5.6)
    origin = heading("Scottish archive", -4.61, 3.23, TEAL, 28)
    left = VGroup(*test_page(LEFT_PAGE, "Childhood test"))
    right = VGroup(*test_page(RIGHT_PAGE, "Old-age test"))
    peers = VGroup(*[tag("Age peers", x, 1.04, TEAL) for x in (LEFT_PAGE, RIGHT_PAGE)])
    def score_tab(x):
        score = boxed_label("Score", color=GOLD, box=(2.15, 0.82), size=29, min_size=28)
        score.box.set_fill("#795F28", opacity=1)
        score.label.set_color(TEXT)
        return score.move_to([x, -1.72, 0])

    left_score = score_tab(LEFT_PAGE)
    right_slot = RoundedRectangle(
        width=2.15, height=0.82, corner_radius=0.15,
        stroke_color=GOLD, stroke_width=2.5, fill_color=GOLD, fill_opacity=0.16,
    ).move_to([RIGHT_PAGE, -1.72, 0])
    mark = heading("?", RIGHT_PAGE, -1.72, PURPLE, 38)
    right_score = score_tab(RIGHT_PAGE) if adult_score else VGroup(right_slot)
    if question:
        right_score.add(mark)
    years = VGroup(
        rule(-3.4, 3.4, -3.16, GREY, 2),
        Line([-3.4, -3.27, 0], [-3.4, -3.05, 0], color=GREY, stroke_width=2),
        Line([3.4, -3.27, 0], [3.4, -3.05, 0], color=GREY, stroke_width=2),
    )
    interval = heading("Decades apart", 0.47, -2.83, TEXT, 28)
    return file, origin, left, right, peers, left_score, right_score, mark, years, interval


def archive_lists(labels=True):
    pages = VGroup(*[plate(4.55, 5.12, x) for x in (LEFT_PAGE, RIGHT_PAGE)])
    guides = VGroup(*[
        plate(3.36, 0.28, x, y, color=RULE, fill="#395D72", stroke=0)
        for x in (LEFT_PAGE, RIGHT_PAGE) for y in (0.81, -0.32, -1.45)
    ])
    ages = VGroup(
        heading("Age 11", LEFT_PAGE, 1.84, TEAL, 35),
        heading("Age 90", RIGHT_PAGE, 1.84, TEAL, 35),
    ) if labels else VGroup()
    return pages, guides, ages


def score_shape(x, y, symbol):
    slip = plate(1.42, 1.16, x, y, color=GOLD, fill="#564421", stroke=3)
    glyph = {
        "circle": lambda: Circle(radius=0.2),
        "square": lambda: Square(side_length=0.38),
        "triangle": lambda: Triangle().set_height(0.42),
    }[symbol]()
    glyph.set_fill(GOLD, opacity=1).set_stroke(width=0).move_to(slip)
    return VGroup(slip, glyph)


def score_ruler():
    paper = plate(12.2, 4.65, y=-0.25)
    rail = plate(10.5, 0.68, y=-0.39, color=RULE, fill="#264B5C")
    label = heading("Score", 0, -1.73, GOLD)
    slips = VGroup(*(score_shape(x, 0.46, s) for x, s in zip(START_SCORES, SYMBOLS)))
    question = question_card(QUESTION, y=2.92, size=38).shift(RIGHT * 0.5)
    return paper, rail, label, slips, question, schematic()


def age_strip():
    paper = plate(12.2, 5.55)
    title = heading("Abilities peak at different ages", 0, 2.14, BLUE, 34)
    labels = VGroup(
        heading("Processing speed", -3.87, 0.96, BLUE),
        heading("Working memory", -3.87, -0.58, BLUE),
    )
    lanes = VGroup(*[plate(6.7, 0.88, x=2.11, y=y, color=RULE, fill="#274B5D")
                     for y in (0.96, -0.58)])
    axis = VGroup(
        Arrow([-1.23, -1.64, 0], [5.48, -1.64, 0], buff=0, color=TEAL, stroke_width=3),
        heading("Age", 2.11, -2.12, TEAL, 28),
    )
    peaks = VGroup(*[Triangle(color=BLUE, fill_color=BLUE, fill_opacity=1)
                     .set_height(0.51).move_to([x, y, 0])
                     for x, y in ((0.42, 0.96), (3.64, -0.58))])
    return paper, title, labels, lanes, axis, peaks, schematic()


def brain_inset():
    paper = plate(11.9, 5.52)
    title = heading("Reasoning task", -3.65, 2.14, BLUE, 34)
    outline = VMobject(color=BLUE, stroke_width=3.5, fill_color="#235268", fill_opacity=1)
    # A side-view outline, anterior at screen left. The two dots are schematic.
    outline.start_new_path([-3.4, -0.52, 0])
    for c1, c2, end in [
        ((-4.32, 0.04), (-3.45, 1.35), (-2.35, 1.45)),
        ((-1.78, 1.91), (-0.31, 1.90), (0.45, 1.56)),
        ((1.64, 1.75), (2.67, 1.09), (3.05, 0.31)),
        ((3.54, -0.62), (2.43, -1.24), (1.37, -1.10)),
        ((0.95, -1.37), (0.89, -1.80), (0.99, -1.97)),
        ((0.69, -2.09), (0.49, -1.89), (0.30, -1.55)),
        ((-0.49, -1.71), (-1.50, -1.28), (-1.87, -1.08)),
        ((-2.41, -1.21), (-3.08, -1.04), (-3.40, -0.52)),
    ]:
        outline.add_cubic_bezier_curve_to([*c1, 0], [*c2, 0], [*end, 0])
    points = VGroup(Dot([-2.35, 0.35, 0], radius=0.17, color=BLUE),
                    Dot([0.9, 0.83, 0], radius=0.17, color=BLUE))
    labels = VGroup(
        place_label(heading("Frontal", 0, 0, TEXT), points[0], dirs=(DOWN,), buff=0.54),
        place_label(heading("Parietal", 0, 0, TEXT), points[1], dirs=(DOWN,), buff=0.54),
    )
    trace = ArcBetweenPoints(points[0].get_center(), points[1].get_center(), angle=-0.32,
                            color=BLUE, stroke_width=7)
    return paper, title, outline, points, labels, trace


def twin_records():
    file = folder(y=-0.14, w=11.5, h=5.42)
    records = VGroup(*[plate(4.25, 3.08, x, -0.58) for x in (-2.52, 2.52)])
    scores = VGroup(*[
        VGroup(rule(x - 1.25, x + 1.25, -0.65, RULE, 4),
               plate(0.79, 0.5, x + dx, -0.65, color=GOLD, fill="#6C5328"))
        for x, dx in ((-2.52, -0.48), (2.52, 0.45))
    ]).set_z_index(2)
    genetics = tag("Genetic differences", 0, 1.37, PURPLE)
    population = heading("Studied population", 0, 2.19, TEAL, 33)
    bracket = VGroup(rule(-3.9, 3.9, -1.92, TEAL),
                     *[Line([x, -1.92, 0], [x, -1.59, 0], color=TEAL, stroke_width=3)
                       for x in (-3.9, 3.9)])
    heritability = heading("Heritability", 0, -2.49, TEXT, 34)
    return file, records, scores, genetics, population, bracket, heritability


def cohort_trend():
    """Segment slopes are the lesson's selection-corrected annual changes.

    Give each series its own schematic vertical offset for legibility. The
    unnumbered vertical dimension carries the direction and slope comparison.
    """
    paper = plate(8.22, 5.87, x=-2.15)
    title = heading("Norwegian male conscripts", -2.15, 2.29, BLUE, 34)
    graph = Plot(box=(-5.72, 0.93, -1.94, 1.42), xr=(1962, 1991), yr=(-5.5, 3.9))
    axis = graph.axes[0]
    tick_x = graph.pt(1975, 0)[0]
    tick = Line([tick_x, -1.94, 0], [tick_x, -2.06, 0], color=GREY, stroke_width=2)
    year = heading("1975", tick_x, -2.29, TEAL, 28)
    birth = heading("Birth year", -4.81, -2.29, TEAL, 28)
    scheme = heading("schematic", 0.58, -2.64, TEXT, 28)

    def segments(offset, rising, falling, color):
        initial = offset
        peak = initial + rising * (1975 - 1962)
        final = peak + falling * (1991 - 1975)
        points = [graph.pt(year, score) for year, score in zip((1962, 1975, 1991), (initial, peak, final))]
        return VGroup(*[Line(a, b, color=color, stroke_width=10) for a, b in zip(points, points[1:])])

    across = segments(0.45, 0.18, -0.34, GOLD)
    within = segments(-1.12, 0.20, -0.33, TEAL)
    across_label = heading("Across families", 0.09, 0.88, GOLD, 29)
    within_label = heading("Within families", -3.59, -0.93, TEAL, 29)
    return paper, title, VGroup(axis, tick, year, birth, scheme), across, within, across_label, within_label


def family_inset():
    file = folder(x=4.41, y=-0.07, w=4.03, h=4.86)
    same = heading("Same parents", 4.41, 1.61, TEAL, 30)
    bracket = VGroup(
        Line([4.41, 1.29, 0], [4.41, 0.96, 0], color=TEAL, stroke_width=3),
        rule(3.51, 5.31, 0.96, TEAL),
        *[Line([x, 0.96, 0], [x, 0.56, 0], color=TEAL, stroke_width=3) for x in (3.51, 5.31)],
    )
    brothers = VGroup(*[
        VGroup(plate(1.32, 1.02, x, -0.08, color=GOLD, fill="#564421"),
               heading(label, x, -0.89, TEXT, 28))
        for x, label in ((3.51, "Older"), (5.31, "Younger"))
    ])
    return file, same, bracket, brothers


def reasoning_rows():
    paper = plate(12.2, 5.65)
    rows = VGroup(*[plate(10.7, 1.47, y=y, color=RULE, fill="#244657") for y in (0.91, -0.91)])
    tasks = VGroup(*[task_glyph(0.78, y, scale=1.03) for y in (0.91, -0.91)])
    rails = VGroup(*[rule(1.98, 4.55, y, GREY, 4) for y in (0.91, -0.91)])
    scores = VGroup(*[plate(1.12, 0.66, 3.78, y, color=GOLD, fill="#795F28")
                      for y in (0.91, -0.91)])
    equal = heading("Equal skill", -3.92, 2.22, TEAL)
    bracket = VGroup(
        Line([-4.90, -0.91, 0], [-4.90, 0.91, 0], color=TEAL, stroke_width=3),
        *[rule(-4.90, -4.49, y, TEAL) for y in (0.91, -0.91)],
    )
    return paper, rows, tasks, rails, scores, equal, bracket, schematic()


class S00Hook(SpokenScene):
    def construct(self):
        file, origin, left, right, peers, score, slot, mark, years, interval = archive_desk()
        self.add(desk(), file, left[0].shift(DOWN * 0.44))
        self.at("Intelligence tests")
        self.play(left[0].animate.shift(UP * 0.44), run_time=0.84)
        self.play(FadeIn(left[1]), FadeIn(left[2]), run_time=0.38)
        self.at("compare performance")
        self.play(FadeIn(score, shift=LEFT * 0.22), run_time=0.70)
        self.at("with age peers")
        self.play(FadeIn(peers[0]), run_time=0.48)
        self.at("Can that standing")
        self.play(FadeIn(right, shift=LEFT * 0.75), run_time=0.74)
        self.play(FadeIn(slot), FadeIn(mark), run_time=0.55)
        self.play(FadeIn(peers[1]), run_time=0.45)
        self.at("Each test session")
        self.play(right[0].animate.set_fill("#244D61"), run_time=1.10)
        self.play(right[0].animate.set_fill(PAPER), run_time=1.16)
        self.at("To see what lasts")
        self.play(Create(years), FadeIn(interval), run_time=1.15)
        self.at("researchers in Scotland")
        self.play(FadeIn(origin), run_time=0.70)
        self.at("the same people")
        self.play(Indicate(VGroup(left[1], right[1]), color=BLUE, scale_factor=1.09), run_time=1.36)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Intelligence and Its Measurement"
    TITLE = "What Shapes Intelligence Scores"

    def construct(self):
        file, _, left, right, *_ = archive_desk()
        backdrop = VGroup(file, left[0], right[0]).set_opacity(0.50).set_stroke(width=0)
        title = fit_text(self.TITLE, max_w=11.4, size=53, min_size=42, font=TITLE_FONT)
        self.add(desk(), backdrop)
        self.play(FadeIn(title), file.animate.shift(RIGHT * 0.12), run_time=0.67)
        self.wait(0.93)
        self.play(FadeOut(title), run_time=0.40)


class S02Archive(SpokenScene):
    def construct(self):
        pages, guides, ages = archive_lists()
        file = folder(-3.68, -0.24, 5.04, 5.6)
        scheme = schematic()
        self.add(desk(), file, pages)
        self.at("Researchers retested")
        self.play(FadeIn(VGroup(*guides[:3]), shift=UP * 0.48), run_time=1.35)
        self.play(FadeIn(VGroup(*guides[3:]), shift=UP * 0.48), run_time=1.35)
        self.at("nearly the same test")
        self.play(FadeIn(ages[0]), pages[0].animate.set_fill("#30586C"), run_time=1.32)
        self.at("taken at 11")
        self.play(FadeIn(ages[1]), FadeIn(scheme), pages[1].animate.set_fill("#30586C"), run_time=1.24)

        # The tabs are illustrative pairings, with no recorded values.
        left_ys, right_ys = (1.03, -0.10, -1.23), (0.95, -1.09, -0.46)
        pairs = []
        self.at("Higher scores at 11")
        for i, (y_left, y_right) in enumerate(zip(left_ys, right_ys)):
            original = plate(1.02, 0.42, LEFT_PAGE, y_left, color=GOLD, fill="#9A7631", stroke=0)
            paired = original.copy().move_to([RIGHT_PAGE, y_right, 0])
            self.play(FadeIn(original), run_time=0.28)
            self.play(TransformFromCopy(original, paired, path_arc=(-1 if i == 1 else 1) * 0.13),
                      run_time=1.13)
            pairs.append(VGroup(original, paired))
        self.at("a positive correlation")
        relation = heading("Positive correlation", 0, -3.30, GOLD, 32)
        self.play(FadeIn(relation), run_time=0.53)
        self.at("the two sets")
        self.play(LaggedStart(*[Indicate(pair, color=GOLD, scale_factor=1.04) for pair in pairs],
                              lag_ratio=0.36), run_time=1.43)
        self.play(FadeOut(ages, shift=UP * 0.22), run_time=0.24)
        self.play(FadeOut(VGroup(file, relation, *pairs)), run_time=0.28)
        self.finish()


class S03Predict(SpokenScene):
    def construct(self):
        pages, guides, _ = archive_lists(labels=False)
        paper, rail, label, slips, question, scheme = score_ruler()
        pages.set_fill("#30586C")
        self.add(desk(), pages, guides, scheme)
        self.at("Now imagine")
        self.play(ReplacementTransform(pages, paper), FadeOut(guides), run_time=0.82)
        self.play(FadeIn(rail), FadeIn(label), run_time=0.62)
        slips.shift(UP * 0.88)
        self.at("take the same test")
        self.play(LaggedStart(*[FadeIn(slip, shift=DOWN * 0.38) for slip in slips], lag_ratio=0.42),
                  run_time=3.37)
        self.at("What happens to their order")
        self.play(FadeIn(question), run_time=0.68)
        self.at("their new scores")
        self.play(slips.animate.shift(DOWN * 0.88), run_time=2.05, rate_func=linear)
        self.finish()


class S04Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(desk(), *score_ruler())
        self.wait(4.5)


class S05Rank(SpokenScene):
    def construct(self):
        paper, rail, label, slips, question, scheme = score_ruler()
        self.add(desk(), paper, rail, label, slips, question, scheme)
        self.at("Their order stays")
        self.remove(question)
        self.play(slips.animate.shift(RIGHT * SCORE_SHIFT), run_time=2.0, rate_func=linear)
        same = heading("Same order", 0, 2.91, GOLD, 38)
        self.play(FadeIn(same), run_time=0.55)
        self.at("standing can stay similar")
        self.play(LaggedStart(*[Indicate(s, color=GOLD, scale_factor=1.07) for s in slips], lag_ratio=0.33),
                  run_time=1.78)
        self.at("Abilities also peak")
        age_paper, title, labels, lanes, axis, peaks, _ = age_strip()
        self.play(FadeOut(VGroup(rail, label, slips, same)), Transform(paper, age_paper), run_time=0.68)
        self.play(FadeIn(lanes, shift=RIGHT * 0.34), FadeIn(title), run_time=0.76)
        self.play(Create(axis), run_time=0.72)
        self.at("Processing speed")
        self.play(FadeIn(labels[0]), GrowFromCenter(peaks[0]), run_time=0.82)
        self.at("before working memory")
        self.play(FadeIn(labels[1]), GrowFromCenter(peaks[1]), run_time=0.88)
        self.finish()


class S06Biology(SpokenScene):
    def construct(self):
        age_paper, age_title, age_labels, lanes, axis, peaks, scheme = age_strip()
        self.add(desk(), age_paper, age_title, age_labels, lanes, axis, peaks, scheme)
        paper, title, outline, points, labels, trace = brain_inset()
        task = task_glyph(0, 0.03, scale=2.55).set_fill(BLUE, opacity=0.46)
        self.at("Scores reflect the abilities")
        self.play(Transform(age_paper, paper),
                  FadeOut(VGroup(age_title, age_labels, lanes, axis, peaks)), run_time=0.71)
        self.play(FadeIn(task, shift=UP * 0.23), run_time=1.35)
        self.play(FadeIn(title), run_time=0.62)
        self.at("conditions that shape performance")
        result = tag("Score", 0, -1.66, GOLD, 38)
        result.box.set_fill("#795F28", opacity=1)
        result.label.set_color(TEXT)
        self.play(FadeIn(result, shift=UP * 0.59), run_time=1.80)
        self.at("Biology is part")
        self.play(FadeOut(VGroup(task, result)), run_time=0.47)
        self.play(DrawBorderThenFill(outline), run_time=1.93)
        self.at("Reasoning draws on")
        self.play(FadeIn(points), run_time=0.33)
        self.play(Create(trace), run_time=1.05)
        self.at("frontal and parietal")
        self.play(points[0].animate.scale(3.2), FadeIn(labels[0]), run_time=0.66)
        self.at("parietal brain regions")
        self.play(points[1].animate.scale(3.2), FadeIn(labels[1]), run_time=0.66)
        self.at("brain regions")
        self.play(FadeOut(trace), run_time=0.38)
        self.at("Brain volume has")
        self.play(FadeOut(VGroup(outline, points, labels, title)), run_time=0.40)
        volume = tag("Brain volume", -3.29, -0.08, BLUE, 35)
        score = tag("Score", 3.44, -0.08, GOLD, 35)
        link = Line(volume.get_right() + RIGHT * 0.16, score.get_left() + LEFT * 0.16,
                    color=PURPLE, stroke_width=4)
        modest = place_label(heading("Modest link", 0, 0, PURPLE), link, dirs=(UP,), buff=0.26)
        self.play(FadeIn(volume, shift=RIGHT * 0.47), FadeIn(score), run_time=0.68)
        self.at("a modest link")
        self.play(Create(link), run_time=0.53)
        self.play(FadeIn(modest), run_time=0.52)
        self.finish()


class S07Heritability(SpokenScene):
    def construct(self):
        file, records, scores, genetics, population, bracket, heritability = twin_records()
        scheme = schematic()
        self.add(desk(), file)
        self.at("Twin studies examine")
        self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.57) for r in records], lag_ratio=0.45),
                  run_time=1.72)
        self.at("genetic differences track")
        self.play(FadeIn(genetics, shift=DOWN * 0.22), run_time=0.87)
        self.at("differences in scores")
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.32) for s in scores], lag_ratio=0.50),
                  FadeIn(scheme), run_time=1.35)
        self.at("The share of score variation")
        self.play(Create(bracket), *[record.animate.set_fill("#345B70") for record in records], run_time=2.55)
        self.at("within a studied population")
        self.play(FadeIn(population, shift=DOWN * 0.22), run_time=1.24)
        self.at("is called heritability")
        self.play(FadeIn(heritability), run_time=0.73)
        self.at("Explaining an individual's score")
        lid = plate(11.5, 0.18, 0, 2.55, color=TEAL, fill=FOLDER, stroke=0)
        closed = plate(11.5, 5.42, 0, -0.14, color=TEAL, fill=FOLDER)
        self.play(FadeOut(VGroup(genetics, heritability, bracket)), run_time=0.59)
        self.add(lid)
        self.play(Transform(lid, closed), FadeOut(VGroup(records, scores, population, scheme)),
                  run_time=1.07, rate_func=smooth)
        self.at("or a gap between groups")
        evidence = tag("Other evidence needed", 0, 0.1, PURPLE, 30)
        evidence.box.set_fill("#382D4B", opacity=1)
        self.play(FadeIn(evidence), run_time=0.45)
        self.finish()


class S08Cohorts(SpokenScene):
    def construct(self):
        file = folder(y=-0.14, w=11.5, h=5.42)
        lid = plate(11.5, 5.42, 0, -0.14, color=TEAL, fill=FOLDER)
        self.add(desk(), file, lid)
        sheets = VGroup(*[plate(3.15, 3.65, x, 0.04) for x in (-3.75, 0, 3.75)])
        slips = VGroup(*[plate(1.18, 0.59, x, -0.55, color=GOLD, fill="#846728")
                         for x in (-3.75, 0, 3.75)])
        birth_groups = tag("Birth groups", 0, -2.39, TEAL, 30)
        flynn = heading("Flynn effect", 0, 2.19, GOLD, 37)
        scheme = schematic()
        self.at("Group averages can shift")
        self.play(FadeOut(lid), LaggedStart(*[FadeIn(s, shift=UP * 0.26) for s in sheets], lag_ratio=0.33),
                  run_time=1.42)
        self.at("across generations")
        self.play(FadeIn(birth_groups), FadeIn(slips), FadeIn(scheme), run_time=1.32)
        self.at("The 20th century rise")
        self.play(slips[1].animate.shift(UP * 0.71), slips[2].animate.shift(UP * 1.42), run_time=2.66)
        self.at("called the Flynn Effect")
        self.play(FadeIn(flynn), run_time=0.67)

        paper, title, axes, across, _, _, _ = cohort_trend()
        self.at("Among Norwegian male conscripts")
        self.play(FadeOut(VGroup(file, sheets, slips, birth_groups, flynn, scheme)), run_time=0.57)
        self.play(FadeIn(paper, shift=UP * 0.28), run_time=0.51)
        self.play(FadeIn(title), FadeIn(axes), run_time=0.60)
        self.at("scores rose through")
        marker = plate(0.94, 0.52, *across[0].get_start()[:2], color=GOLD, fill=GOLD)
        self.add(marker)
        self.play(Create(across[0]), MoveAlongPath(marker, across[0].copy()), run_time=2.63, rate_func=linear)
        self.at("then generally fell")
        self.play(Create(across[1]), MoveAlongPath(marker, across[1].copy()), run_time=1.29, rate_func=linear)
        self.play(FadeOut(marker), run_time=0.36)
        self.finish()


class S09Brothers(SpokenScene):
    def construct(self):
        paper, title, axes, across, within, across_label, within_label = cohort_trend()
        family, same, bracket, brothers = family_inset()
        self.add(desk(), paper, title, axes, across)
        self.at("Researchers compared")
        self.play(FadeIn(family, shift=DOWN * 0.64), run_time=1.05)
        self.at("older and younger brothers")
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.21) for b in brothers], lag_ratio=0.36),
                  run_time=1.76)
        self.at("the same parents")
        self.play(FadeIn(same), Create(bracket), run_time=0.97)
        self.at("adjusted for who took")
        adjusted = heading("Adjusted for\nwho tested", 4.41, -1.65, TEXT, 28)
        self.play(FadeIn(adjusted, shift=UP * 0.15), family[1].animate.set_fill("#305960"), run_time=1.34)
        self.at("The rise and fall")
        self.play(Create(within[0]), run_time=1.56, rate_func=linear)
        self.play(Create(within[1]), FadeIn(within_label), run_time=1.46, rate_func=linear)
        self.at("the trends across families")
        self.play(FadeIn(across_label), run_time=0.71)
        self.at("Comparing brothers holds")
        self.play(bracket.animate.set_stroke(width=7), family[1].animate.set_fill(FOLDER), run_time=1.55)
        self.at("gene pool steady")
        self.play(bracket.animate.set_stroke(width=3), FadeOut(adjusted), run_time=0.56)
        self.at("the pattern points")
        environment = heading("Environmental\nshifts", 4.41, -1.65, TEAL, 29)
        self.play(FadeIn(environment), family[1].animate.set_fill("#356066"), run_time=1.34)
        self.finish()


class S10History(SpokenScene):
    def construct(self):
        paper, title, axes, across, within, across_label, within_label = cohort_trend()
        family, same, bracket, brothers = family_inset()
        family[1].set_fill("#356066")
        environment = heading("Environmental\nshifts", 4.41, -1.65, TEAL, 29)
        trends = VGroup(paper, title, axes, across, within, across_label, within_label)
        inset = VGroup(family, same, bracket, brothers, environment)
        self.add(desk(), trends, inset)
        self.at("The exact causes")
        uncertainty_page = plate(4.03, 4.86, 4.41, -0.07, color=PURPLE, fill="#382D4B")
        limits = heading("Causes\nunresolved", 4.41, 1.03, PURPLE, 30)
        self.play(FadeOut(inset), run_time=0.46)
        self.play(FadeIn(uncertainty_page, shift=UP * 0.46), run_time=0.66)
        self.play(FadeIn(limits), run_time=0.72)
        self.at("awaits independent replication")
        replication = heading("Replication\npending", 4.41, -0.77, PURPLE, 30)
        replication_slip = plate(3.37, 1.35, 4.41, -0.77, color=PURPLE, fill="#514067")
        self.play(FadeIn(replication_slip, shift=UP * 0.64), run_time=1.06)
        self.play(FadeIn(replication), run_time=0.65)

        self.at("Testing conditions can shape")
        booklet = plate(7.68, 5.56, x=-1.1)
        history_file = VGroup(uncertainty_page, limits, replication_slip, replication)
        self.play(FadeOut(history_file, shift=DOWN * 0.47), FadeOut(trends, shift=LEFT * 0.52),
                  run_time=0.62)
        self.play(FadeIn(booklet, shift=UP * 0.45), run_time=0.86)
        print_rules = VGroup(rule(-3.83, 1.63, y) for y in (-0.72, -1.08, -1.44))
        self.play(Create(print_rules), run_time=1.08)
        imprint = heading("World War I", -1.1, 2.03, TEXT, 28)
        self.at("During World War")
        self.play(FadeIn(imprint), run_time=0.62)
        army = heading("Army Alpha", -1.1, 1.28, BLUE, 39)
        self.at("Army Alpha required")
        self.play(FadeIn(army), run_time=0.58)
        literacy = tag("English literacy", -1.1, 0.26, ORANGE, 32)
        schooling = tag("Schooling", -1.1, -0.76, ORANGE, 30)
        self.at("English literacy")
        self.play(FadeOut(print_rules), FadeIn(literacy, shift=RIGHT * 0.65), run_time=0.77)
        self.at("and schooling")
        self.play(FadeIn(schooling, shift=RIGHT * 0.42), run_time=0.76)
        self.at("Eugenicists used")
        claim_paper = plate(5.37, 5.56, x=3.32, color=PURPLE, fill="#332A43")
        self.play(booklet.animate.stretch_to_fit_width(5.52).set_x(-3.41),
                  VGroup(imprint, army, literacy, schooling).animate.shift(LEFT * 2.31), run_time=0.57)
        self.play(FadeIn(claim_paper, shift=LEFT * 0.35), run_time=0.41)
        score = tag("Score", -3.41, -1.78, GOLD, 30)
        score.box.set_fill("#564421", opacity=1)
        self.at("military test scores")
        self.play(FadeIn(score), run_time=0.48)
        claim = heading("Eugenic claims", 3.32, 1.62, PURPLE, 35)
        self.at("to promote racial hierarchies")
        self.play(FadeOut(score.label), run_time=0.24)
        self.play(score.box.animate.move_to([3.32, -1.0, 0]), run_time=1.21, rate_func=smooth)
        self.play(FadeIn(claim), FadeIn(score.label.move_to(score.box)), run_time=0.62)
        self.at("supposed inherited worth")
        attributed = heading("Supposed\ninherited worth", 3.32, 0.47, TEXT, 29)
        self.play(FadeIn(attributed), run_time=0.71)
        self.finish()


class S11Bias(SpokenScene):
    def construct(self):
        paper, rows, tasks, rails, scores, equal, bracket, scheme = reasoning_rows()
        self.add(desk(), paper, scheme)
        self.at("Start with two groups")
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.29) for r in rows], lag_ratio=0.35),
                  run_time=1.50)
        self.at("equal skill")
        self.play(Create(bracket), FadeIn(equal), run_time=0.82)
        self.play(LaggedStart(*[FadeIn(t) for t in tasks], lag_ratio=0.45),
                  FadeIn(rails), FadeIn(scores), run_time=1.65)
        self.at("an unrelated barrier")
        wording = tag("Unneeded wording", -2.33, -0.89, ORANGE, 28)
        self.play(FadeIn(wording), run_time=0.94)
        self.at("systematically lowers one group's scores")
        bias_shift = LEFT * 1.18
        self.play(scores[1].animate.shift(bias_shift), run_time=2.02, rate_func=linear)
        self.at("that's measurement bias")
        bias = heading("Measurement bias", 2.98, 2.22, ORANGE, 33)
        self.play(FadeIn(bias), run_time=0.60)
        self.at("Unequal schooling")
        self.play(FadeOut(wording), FadeOut(bias), FadeOut(equal), FadeOut(bracket),
                  scores[1].animate.shift(-bias_shift), run_time=0.64)
        schooling = heading("Schooling differs", -3.67, 2.22, TEAL)
        self.play(FadeIn(schooling), run_time=0.78)
        self.at("shift group averages")
        self.play(scores[0].animate.shift(RIGHT * 0.42), scores[1].animate.shift(LEFT * 0.94),
                  run_time=2.28, rate_func=linear)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        file, origin, left, right, peers, childhood, adult, _, years, interval = archive_desk(adult_score=True)
        self.add(desk(), file, origin, left, right, peers, childhood, years, interval)
        self.at("Childhood scores")
        childhood.box.set_z_index(1)
        childhood.label.set_z_index(2)
        score_outline = adult.box.get_stroke_width()
        slip = childhood.box.copy().set_stroke(width=0)
        adult.box.set_stroke(width=0)
        self.play(TransformFromCopy(slip, adult.box, path_arc=-0.15), run_time=2.92, rate_func=linear)
        self.play(adult.box.animate.set_stroke(width=score_outline), FadeIn(adult.label), run_time=0.55)
        self.at("stand decades later")
        self.play(Indicate(peers, color=TEAL, scale_factor=1.045), run_time=1.34)
        self.at("To explain a test score")
        final_sheet = plate(7.9, 5.72)
        final_task = task_glyph(0, 0.42, scale=2.22)
        glyph, *rules = right[1]
        self.play(FadeOut(VGroup(file, origin, left, right[2], childhood, years, interval, peers[0], *rules)),
                  run_time=0.36)
        self.play(Transform(right[0], final_sheet), Transform(glyph, final_task),
                  peers[1].animate.move_to([0, 1.82, 0]), adult.animate.move_to([0, -1.56, 0]),
                  run_time=1.09)
        self.at("which abilities the task sampled")
        self.play(Indicate(glyph, color=BLUE, scale_factor=1.08), right[0].animate.set_fill("#2D5468"),
                  run_time=1.49)
        self.at("what shaped performance")
        simple_peers = plate(1.9, 0.58, 0, 1.82, TEAL, FOLDER)
        simple_score = plate(1.26, 0.62, 0, -1.48, GOLD, "#795F28")
        self.play(ReplacementTransform(peers[1], simple_peers), ReplacementTransform(adult, simple_score),
                  right[0].animate.set_fill(PAPER), run_time=1.46)
        self.finish()


class S13End(EndCard):
    LINE = "Intelligence scores reflect abilities, environments, and the demands of the test."
