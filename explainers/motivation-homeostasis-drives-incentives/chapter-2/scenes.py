"""A graphite tabletop and an open workbook carry the lesson's examples between scenes."""

from bp_parts import *
from bp_style import EndCard

# Color map: cyan for body state and alertness, amber for rewards and their cues,
# violet for goals and enjoyment, mint for actions and measured performance.
CYAN = BLUE
AMBER = GOLD
VIOLET = "#A888E0"
MINT = "#9AE5C4"
WHITE_INK = "#F8F8FC"
PAPER = "#E3D2AD"
PAPER_EDGE = "#AC956F"
PAPER_DARK = "#CCBC9A"
PRINT = "#2F3B4C"
SLATE = "#293538"
SLATE_EDGE = "#5C706A"
HAND = "#AD7761"
TABLE = "#232730"
CUED_BRAIN_FILL = "#98769E"

TITLE = "Motivation, Effort, and Self-Control"
LESSON = "Motivation: Homeostasis, Drives, Arousal and Incentives"
QUESTION = "Who picks up another?"
BOOK_Y = -0.28
LEFT_PAGE, RIGHT_PAGE = -2.61, 2.61
SNACK_AT = np.array([3.82, 0.0, 0.0])
BITE_AT = SNACK_AT + LEFT * 0.48
TRACE_POINTS = [(-1.5, -0.92), (-1.5, 1.05), (1.5, 1.05),
                (1.5, -0.92), (-1.5, -0.92), (1.5, 1.05), (-1.5, 1.05)]


def xy(x, y):
    return np.array([x, y, 0.0])


def card(w, h, at, fill, edge, radius=0.12, stroke=2):
    return RoundedRectangle(width=w, height=h, corner_radius=radius, fill_color=fill,
                            fill_opacity=1, stroke_color=edge, stroke_width=stroke).move_to(at)


def label(words, at, color=WHITE_INK, size=32):
    return T(words, size=size, color=color).move_to(at)


def schematic(at):
    return scope_tag(size=28, color=WHITE_INK).move_to(at)


def tabletop():
    return card(13.48, 7.46, ORIGIN, TABLE, "#363D48", radius=0.3, stroke=1.5).set_z_index(-3)


def workbook():
    backing = card(10.65, 5.62, xy(0, BOOK_Y - 0.08), "#61606C", "#827A73", stroke=3)
    leaves = card(10.35, 5.42, xy(0, BOOK_Y), PAPER, PAPER_EDGE, stroke=2.6)
    gutter = Line(xy(0, BOOK_Y - 2.6), xy(0, BOOK_Y + 2.6), color=PAPER_EDGE, stroke_width=3)
    return VGroup(backing, leaves, gutter)


def fold_page(x=RIGHT_PAGE):
    """A paper turn follows the gutter, with the crease moving to the bound edge."""
    direction = np.sign(x)
    edge = 5.05 * direction
    return Polygon(xy(edge, -2.85), xy(edge, 2.26), xy(edge - direction * 0.34, 1.95),
                   xy(edge - direction * 0.54, -2.5), stroke_color=PAPER_EDGE, stroke_width=2,
                   fill_color=PAPER_DARK, fill_opacity=1)


def turn_animation(fold, inward=2.48):
    return Succession(
        FadeIn(fold, run_time=0.2),
        ApplyMethod(fold.shift, LEFT * inward, run_time=0.66),
        FadeOut(fold, run_time=0.23),
    )


def crossword(x=LEFT_PAGE, fresh=False):
    """Both solvers have the same filled squares and the same unfinished entry."""
    cell = 0.55
    pattern = ("..#..", ".....", "#...#", ".....", "..#..")
    center = xy(x, 0.54)
    cells, letters, clues = VGroup(), VGroup(), VGroup()
    for offset in (-2.5, -1.5, -0.5, 0.5, 1.5, 2.5):
        n, edge = offset * cell, 2.5 * cell
        cells.add(Line(center + xy(n, -edge), center + xy(n, edge), color=PRINT, stroke_width=2),
                  Line(center + xy(-edge, n), center + xy(edge, n), color=PRINT, stroke_width=2))
    solved = {(0, 0): "S", (1, 0): "T", (2, 0): "A", (1, 1): "O", (1, 2): "N"}
    for row, pattern_row in enumerate(pattern):
        for col, code in enumerate(pattern_row):
            p = center + xy((col - 2) * cell, (2 - row) * cell)
            if code == "#":
                cells.add(Square(side_length=cell, color=PRINT, stroke_width=0,
                                 fill_color=PRINT, fill_opacity=1).move_to(p))
            if not fresh and (row, col) in solved:
                letters.add(T(solved[row, col], size=28, color=PRINT, weight=SEMIBOLD).move_to(p))
    for j, width in enumerate((2.46, 1.94, 2.26)):
        y = -1.04 - j * 0.29
        clues.add(Line(xy(x - 1.28, y), xy(x - 1.28 + width, y), color=PRINT,
                       stroke_width=3, stroke_opacity=0.64))
    return VGroup(cells, letters, clues)


def clue_mark(x=LEFT_PAGE):
    highlight = card(2.86, 0.55, xy(x, -1.21), "#725988", VIOLET, stroke=1.8)
    ink = Line(xy(x - 1.21, -1.21), xy(x + 1.15, -1.21), color="#E9D7F4", stroke_width=4)
    return VGroup(highlight, ink)


def pencil(tip, angle=-0.58):
    point = Polygon(ORIGIN, xy(0.34, 0.125), xy(0.34, -0.125), color="#B89772",
                    stroke_width=1, fill_color="#E2BC84", fill_opacity=1)
    shaft = Rectangle(width=1.55, height=0.25, stroke_color="#1B6655", stroke_width=1.7,
                      fill_color=MINT, fill_opacity=1).move_to(xy(1.115, 0))
    ferrule = Rectangle(width=0.11, height=0.25, stroke_width=0, fill_color="#A0B1AB",
                        fill_opacity=1).move_to(xy(1.89, 0))
    eraser = card(0.23, 0.25, xy(2.05, 0), "#CFA5A3", "#906D73", radius=0.065)
    ridge = Line(xy(0.44, 0.035), xy(1.81, 0.035), color="#DAF7E9", stroke_width=2)
    lead = Line(ORIGIN, xy(0.081, 0), color=PRINT, stroke_width=4)
    return VGroup(point, shaft, ridge, ferrule, eraser, lead).rotate(angle, about_point=ORIGIN).shift(tip)


def hand(at, angle=0, scale=1):
    """Overhead silhouette with a separate thumb and forefinger."""
    palm = Ellipse(width=1.17, height=0.79, stroke_color="#E1A58A", stroke_width=2,
                   fill_color=HAND, fill_opacity=1).move_to(xy(0.22, -0.19))
    wrist = card(1.03, 0.55, xy(0.81, -0.48), HAND, "#CA8D75", radius=0.24)
    fingers = VGroup(*(card(length, 0.22, xy(x, y), HAND, "#D49B80", radius=0.098)
                       for length, x, y in ((0.74, -0.37, 0.14), (0.69, -0.48, -0.04),
                                            (0.61, -0.43, -0.23))))
    thumb = card(0.62, 0.25, xy(-0.09, -0.49), HAND, "#D49B80", radius=0.112).rotate(-0.31)
    return VGroup(wrist, palm, fingers, thumb).scale(scale, about_point=ORIGIN).rotate(
        angle, about_point=ORIGIN).shift(at)


def glass(at, radius=0.64):
    return VGroup(Circle(radius, color="#8CB4BA", stroke_width=3, fill_color="#2B464F",
                         fill_opacity=0.65),
                  Circle(radius * 0.78, color=CYAN, stroke_width=2, stroke_opacity=0.62),
                  Arc(radius=radius * 0.82, start_angle=0.64, angle=1.34,
                      stroke_color=WHITE_INK, stroke_width=3)).move_to(at)


def plate(at=SNACK_AT, radius=1.75):
    return VGroup(Circle(radius, color="#8B9AA0", stroke_width=3, fill_color="#D8E0E0",
                         fill_opacity=1),
                  Circle(radius * 0.82, color="#9BAEB4", stroke_width=2, fill_color="#CCD6D7",
                         fill_opacity=1)).move_to(at)


def sweet(at, radius=0.39):
    base = Circle(radius, color="#7E4C28", stroke_width=3, fill_color=AMBER, fill_opacity=1).move_to(at)
    chips = VGroup(*(Dot(at + xy(x, y) * radius, radius=radius * 0.115, color="#84532E")
                     for x, y in ((-0.41, 0.29), (0.43, 0.38), (-0.29, -0.43), (0.35, -0.3), (0.03, 0.07))))
    return VGroup(base, chips)


def radish(at):
    root = Circle(0.37, color="#8B4653", stroke_width=2, fill_color="#D8798E", fill_opacity=1).move_to(at)
    leaves = VGroup(*(Ellipse(width=0.24, height=0.52, color="#386655", fill_opacity=1)
                      .rotate(a).move_to(at + xy(x, 0.42)) for a, x in ((-0.55, 0.17), (0.53, -0.12))))
    return VGroup(root, leaves)


def payment(at):
    ticket = card(1.64, 0.7, at, "#704E2D", AMBER, stroke=2.6)
    bars = VGroup(*(Line(at + xy(-0.52, y), at + xy(x, y), color=AMBER, stroke_width=3)
                    for y, x in ((0.11, 0.42), (-0.1, 0.14))))
    return VGroup(ticket, bars)


def single_puzzle():
    return VGroup(workbook(), crossword(), pencil(xy(-1.95, -0.03)), clue_mark())


def comparison():
    pages = VGroup(workbook(), crossword(LEFT_PAGE), crossword(RIGHT_PAGE))
    pencils = VGroup(*(pencil(xy(x - 0.55, -0.02)).scale(1.14, about_point=xy(x - 0.55, -0.02))
                       for x in (LEFT_PAGE, RIGHT_PAGE)))
    return pages, pencils


def poised_hands():
    return VGroup(*(hand(xy(x + 1.03, -0.62), -0.23) for x in (LEFT_PAGE, RIGHT_PAGE)))


def prediction_question():
    question = question_card(QUESTION, y=3.18, color=WHITE_INK, size=40).shift(RIGHT * 0.5)
    backing = card(6.55, 0.86, xy(0, 3.18), "#41384E", VIOLET, stroke=1.8)
    return VGroup(backing, question)


def chart_mount():
    return card(10.75, 5.56, xy(0, BOOK_Y), SLATE, SLATE_EDGE, radius=0.18, stroke=3)


def arousal_plot():
    mount = chart_mount()
    axes = Plot(box=(-4.62, 4.55, -1.97, 1.88), xr=(0, 1), yr=(0, 1),
                xlabel="Alertness", ylabel="Performance", color=WHITE_INK,
                label_size=30, stroke=3)
    axes.xlabel.set_color(CYAN)
    axes.ylabel.set_color(MINT)
    return mount, axes, schematic(xy(4.23, 2.18))


def performance(alertness, peak=0.5, curvature=2.66):
    # A quadratic schematic of the lesson's inverted-U model, with no numeric scale.
    return 0.84 - curvature * (alertness - peak) ** 2


def attention_page():
    panel = chart_mount()
    initial_window = card(5.36, 3.04, xy(-1.55, -0.27), "#324A4F", CYAN, stroke=3)
    narrow_window = card(2.72, 3.04, xy(-1.55, -0.27), "#324A4F", CYAN, stroke=3)
    clues = VGroup(*(Line(xy(-2.56, y), xy(x, y), stroke_width=5, color=WHITE_INK)
                     for y, x in ((0.55, -0.62), (0.02, -1.06), (-0.51, -0.77), (-1.04, -1.22))))
    memory = card(2.45, 2.76, xy(2.61, -0.27), "#3C3C54", VIOLET, stroke=3)
    return panel, initial_window, narrow_window, clues, memory


def snack_page():
    page = card(5.37, 5.45, xy(-3.19, BOOK_Y), PAPER, PAPER_EDGE, stroke=3)
    return VGroup(page, crossword(-3.19))


def reward_world():
    return VGroup(*snack_page(), plate(), sweet(BITE_AT, 0.43),
                  sweet(SNACK_AT + xy(0.48, 0.33), 0.47))


def reward_caption(words, at, color):
    return boxed_label(words, size=34, color=color, fill_opacity=0.17).move_to(at)


def pull_arrow():
    return Arrow(xy(0.66, -1.61), xy(3.13, -0.53), buff=0, color=AMBER,
                 stroke_width=8, max_tip_length_to_length_ratio=0.17)


def pleasure_ribbon():
    return ArcBetweenPoints(xy(3.83, -1.71), xy(5.35, -1.15), angle=0.79,
                            color=VIOLET, stroke_width=10)


def reward_hand():
    return hand(xy(2.59, -1.35), -0.82, 1.12)


def brain():
    # Broad outline and two paths represent the cartoon's reward circuit.
    lobes = [(-1.33, -0.7), (-2.0, -0.46), (-2.22, 0.17), (-2.03, 0.72),
             (-1.63, 1.24), (-1.04, 1.39), (-0.63, 1.65), (0.04, 1.57),
             (0.53, 1.63), (1.14, 1.31), (1.63, 0.99), (1.82, 0.5),
             (1.7, -0.13), (1.15, -0.55), (0.54, -0.68), (0.34, -1.34),
             (-0.18, -1.32), (-0.45, -0.72)]
    shape = VMobject(stroke_color=VIOLET, stroke_width=4, fill_color="#454059", fill_opacity=1)
    shape.set_points_smoothly([xy(x, y) for x, y in lobes + lobes[:1]])
    paths = VGroup(ArcBetweenPoints(xy(-1.36, 0.01), xy(0.81, 0.55), angle=-1.28,
                                    color=AMBER, stroke_width=5),
                   ArcBetweenPoints(xy(-0.51, 0.19), xy(0.33, -0.45), angle=-0.86,
                                    color=AMBER, stroke_width=5))
    return shape, paths


def simple_task(at=xy(2.62, -0.18)):
    frame = card(3.14, 3.05, at, "#F6E9CB", PRINT, stroke=2.7)
    rails = VGroup(*(Line(at + xy(-1.12, y), at + xy(0.91, y), color=PRINT, stroke_width=3)
                     for y in (0.79, 0.02, -0.74)))
    return VGroup(frame, rails)


def trace_task(at=xy(-1.65, -0.12)):
    outline = card(5.26, 4.26, at, "#F6E9CB", PAPER_EDGE, stroke=2)
    corners = [at + xy(x, y) for x, y in TRACE_POINTS]
    diagonals = VGroup(Line(corners[0], corners[2]), Line(corners[1], corners[3]))
    outline_lines = VGroup(*(Line(a, b) for a, b in zip(corners[:4], corners[1:5])))
    geometry = VGroup(outline_lines, diagonals).set_stroke(PRINT, width=3)
    return VGroup(outline, geometry), corners


def timer(at, value):
    """Use the dial component's track and tracker-driven needle, without a numeric readout."""
    radius = 1.06
    face = card(2.83, 1.81, at + UP * 0.34, SLATE, SLATE_EDGE, stroke=2.5)
    gauge = dial(value, at, radius=radius, color=MINT, fmt="", label="")
    return VGroup(face, *gauge[:3])


def tank(level):
    center = xy(2.65, -0.08)
    housing = card(2.64, 3.22, center, "#233B46", CYAN, radius=0.15, stroke=4)
    floor = center[1] - 1.45

    def liquid():
        height = 2.9 * level.get_value()
        return Rectangle(width=2.34, height=height, stroke_width=0, fill_color=CYAN,
                         fill_opacity=0.83).move_to(xy(center[0], floor + height / 2))

    name = label("Proposed resource", center + UP * 2.03, CYAN, 29)
    tag = schematic(center + DOWN * 2.07)
    return VGroup(housing, always_redraw(liquid)), name, tag


def interval_plot():
    """Exact values from the lesson's confirmatory 36-lab result, on one linear axis."""
    mount = chart_mount()
    axes = Plot(box=(-4.45, 4.45, -0.93, 0.65), xr=(-0.055, 0.175), yr=(0, 1), stroke=3)
    axis = axes.axes[0]
    base = lambda x: axes.pt(x, 0)
    point = lambda x: axes.pt(x, 0.88)
    lo, estimate, hi = -0.02, 0.06, 0.14
    line = Line(point(lo), point(hi), color=WHITE_INK, stroke_width=13)
    caps = VGroup(*(Line(point(x) + DOWN * 0.19, point(x) + UP * 0.19,
                         color=WHITE_INK, stroke_width=4) for x in (lo, hi)))
    dot = Dot(point(estimate), radius=0.24, color=MINT).set_z_index(2)
    marker = M("0.06", size=34, color=MINT).next_to(dot, UP, buff=0.25)
    endpoints = VGroup(*(M(s, size=31, color=WHITE_INK).move_to(base(x) + DOWN * 0.57)
                         for x, s in ((lo, "−0.02"), (hi, "+0.14"))))
    zero = Line(base(0) + DOWN * 0.23, point(0) + UP * 1.16,
                color=WHITE_INK, stroke_width=14)
    zero_label = M("0", size=33, color=WHITE_INK).move_to(base(0) + DOWN * 1.08)
    heading = boxed_label("95% confidence interval", color=WHITE_INK, size=35, pad=0.25,
                          fill_opacity=0.2).move_to(xy(0, 3.12))
    return mount, axis, line, caps, dot, marker, endpoints, zero, zero_label, heading


def interval_focus(interval, zero):
    fill = card(interval.width, 0.81, interval.get_center(), "#425A58", "#425A58", stroke=0)
    ring = Circle(radius=0.32, color=WHITE_INK, stroke_width=6).move_to(
        xy(zero.get_x(), interval.get_y()))
    return fill.set_z_index(1), ring.set_z_index(3)


class S00Hook(SpokenScene):
    def construct(self):
        book = workbook()
        grid = crossword()
        tip = xy(-1.95, 0.19)
        pen = pencil(tip)
        grip = hand(tip + xy(1.36, -0.6), -0.22)
        self.add(tabletop(), book, grid, pen, grip)
        self.at("needs and rewards")
        self.play(VGroup(pen, grip).animate.shift(xy(-0.67, 0.3)), run_time=1.72)
        self.at("why quit a puzzle")
        self.play(VGroup(pen, grip).animate.shift(xy(0.77, -0.54)), run_time=1.19)
        water = glass(xy(-5.83, 1.95), 0.58)
        snack = VGroup(plate(xy(5.65, 0.1), 0.96), sweet(xy(5.62, 0.12), 0.47))
        self.play(FadeIn(water), FadeIn(snack), VGroup(book, grid, pen, grip).animate.scale(
            0.9, about_point=xy(-1.3, -0.24)), run_time=0.74)
        self.at("studying hard")
        self.play(turn_animation(fold_page()), run_time=1.58)
        self.at("want to finish")
        self.play(VGroup(pen, grip).animate.shift(xy(-0.72, 0.47)), run_time=1.2)
        self.at("effort already feels tiring")
        self.play(grip.animate.shift(xy(0.74, -0.42)), pen.animate.rotate(-0.09), run_time=1.46)
        self.finish()


class S01Title(TitleCard):
    TITLE = TITLE
    LESSON = LESSON

    def construct(self):
        book = workbook()
        book.scale(0.89, about_point=xy(0, -2.84))
        grid = crossword().scale(0.85).move_to(xy(-2.3, -0.52))
        pen = pencil(xy(0.56, -0.63))
        title = fit_text(self.TITLE, max_w=11.45, size=49, min_size=34, font=TITLE_FONT).move_to(xy(0, 3.03))
        fold = fold_page()
        self.add(tabletop(), book, grid, pen)
        self.play(FadeIn(title), pen.animate.rotate(0.08).shift(UP * 0.14), run_time=0.65)
        self.play(turn_animation(fold), run_time=1.1)
        self.play(FadeOut(title), run_time=0.22)
        self.finish()


class S02ArousalCurve(SpokenScene):
    def construct(self):
        mount, axes, tag = arousal_plot()
        grid = crossword()
        self.add(tabletop(), workbook(), grid)
        self.at("arousal is how alert")
        self.play(FadeOut(grid), run_time=0.34)
        self.play(FadeIn(mount, scale=0.71), Create(axes.axes), run_time=1.25)
        self.play(FadeIn(axes.xlabel), FadeIn(axes.ylabel), FadeIn(tag), run_time=0.55)
        self.at("a classic model says")
        travel = ValueTracker(0.025)
        trace = axes.live_curve(performance, travel, color=MINT, width=8)
        dot = axes.dot(travel.get_value, lambda: performance(travel.get_value()), color=MINT, radius=0.12)
        self.add(trace, dot)
        self.at("performance rises")
        self.play(travel.animate.set_value(0.5), rate_func=linear, run_time=2.84)
        self.at("then falls")
        self.play(travel.animate.set_value(1), rate_func=linear, run_time=2.24)
        self.at("high alertness")
        small_plot = VGroup(axes.axes, axes.curve(performance, color=MINT, width=5))
        self.remove(trace, dot, axes.axes)
        self.add(small_plot)
        panel, window, narrow, clues, memory = attention_page()
        self.play(FadeOut(axes.xlabel), FadeOut(axes.ylabel), FadeOut(tag), ReplacementTransform(mount, panel),
                  small_plot.animate.scale(0.19).move_to(xy(3.68, 1.77)),
                  FadeIn(window), FadeIn(clues), run_time=0.85)
        self.at("narrow attention")
        self.play(Transform(window, narrow), run_time=1.15)
        self.at("crowd working memory")
        self.play(FadeIn(memory), run_time=0.4)
        memory_label = place_label(T("Working memory", 31, WHITE_INK), memory, dirs=(DOWN,), buff=0.18)
        self.play(FadeIn(memory_label), run_time=0.38)
        for j, clue in enumerate(clues):
            piece = clue.copy().set_color(VIOLET).scale(0.68)
            piece.move_to(memory.get_center() + xy(0.05 + 0.15 * (j % 2), 0.75 - j * 0.51))
            self.play(Create(piece), run_time=0.49)
        self.finish()


class S03TaskDifficulty(SpokenScene):
    def construct(self):
        mount, axes, tag = arousal_plot()
        curve = axes.curve(performance, color=MINT, width=8)
        simple = axes.curve(lambda a: performance(a, peak=0.72, curvature=1.4), color=MINT, width=8)
        peak = Dot(axes.pt(0.5, performance(0.5)), radius=0.124, color=MINT)
        complex_name = label("Complex, unfamiliar task", xy(0, 3.12), MINT, 34)
        simple_name = label("Simple, practiced task", xy(0, 3.12), MINT, 34)
        small = VGroup(axes.axes.copy(), curve.copy()).scale(0.19).move_to(xy(3.68, 1.77))
        self.add(tabletop(), workbook(), mount, small)
        self.at("that model puts")
        self.play(ReplacementTransform(small, VGroup(axes.axes, curve)), FadeIn(axes.xlabel),
                  FadeIn(axes.ylabel), FadeIn(tag), run_time=1.18)
        self.at("peak for complex")
        self.play(GrowFromCenter(peak), run_time=0.62)
        self.play(FadeIn(complex_name), run_time=0.51)
        self.at("moderate alertness")
        guide = DashedLine(peak.get_bottom() + DOWN * 0.1, axes.pt(0.5, 0) + UP * 0.04,
                           color=CYAN, dash_length=0.13, stroke_width=3)
        self.play(Create(guide), run_time=1.62)
        self.at("simple practice tasks")
        self.play(FadeOut(guide), Transform(curve, simple),
                  peak.animate.move_to(axes.pt(0.72, performance(0.72, 0.72, 1.4))),
                  swap(complex_name, simple_name, run_time=1.6), run_time=2.52)
        self.at("human evidence is mixed")
        note = label("Human evidence is mixed", xy(0, 3.16), WHITE_INK, 34)
        self.play(FadeOut(simple_name), FadeOut(peak), run_time=0.25)
        self.play(FadeIn(note), curve.animate.set_stroke(opacity=0.38), run_time=0.75)
        self.at("goal itself matters")
        self.play(FadeOut(VGroup(note, axes.xlabel, axes.ylabel, tag)), run_time=0.35)
        self.play(FadeOut(VGroup(mount, axes.axes, curve), scale=0.75), run_time=0.54)
        self.play(FadeIn(crossword()), FadeIn(pencil(xy(-1.49, -0.45)), shift=LEFT * 1.2), run_time=0.88)
        self.finish()


class S04Goals(SpokenScene):
    def construct(self):
        self.add(tabletop(), workbook(), crossword())
        pen = pencil(xy(-1.49, -0.45))
        self.add(pen)
        left = card(1.48, 1.16, xy(-3.72, -2.25), "#695486", VIOLET, stroke=3)
        right = card(1.48, 1.16, xy(3.72, -2.25), "#695486", VIOLET, stroke=3)
        left.add(Arrow(xy(-3.22, -2.25), xy(-4.22, -2.25), color=WHITE_INK, buff=0, stroke_width=5))
        right.add(Arrow(xy(3.22, -2.25), xy(4.22, -2.25), color=WHITE_INK, buff=0, stroke_width=5))
        belonging = label("Belonging", xy(-3.18, 3.13), VIOLET)
        capable = label("Feeling capable", xy(2.74, 3.13), VIOLET)
        self.at("needs such as")
        self.play(FadeIn(left, scale=0.28), run_time=0.84)
        self.play(FadeIn(belonging), FadeIn(right, scale=0.28), run_time=0.86)
        self.at("feeling capable")
        self.play(FadeIn(capable), run_time=0.44)
        self.at("can compete")
        self.play(left.animate.shift(LEFT * 0.62), right.animate.shift(RIGHT * 0.62), run_time=1.05)
        self.play(FadeOut(VGroup(left, right, belonging, capable)), run_time=0.52)
        self.at("enjoying the puzzle")
        ink = clue_mark()
        intrinsic = label("Intrinsic motivation", xy(-2.74, 3.11), VIOLET)
        self.play(FadeIn(ink, scale=0.32), run_time=1.52)
        self.at("intrinsic motivation")
        self.play(FadeIn(intrinsic), pen.animate.shift(xy(-1.12, 0.47)), run_time=1.65)
        self.at("getting paid")
        pay = payment(xy(3.02, 0.48)).scale(1.43)
        extrinsic = label("Extrinsic motivation", xy(2.92, 3.11), AMBER)
        self.play(FadeIn(pay, shift=LEFT * 1.1), run_time=1.32)
        self.at("extrinsic motivation")
        self.play(FadeIn(extrinsic), run_time=0.61)
        self.at("both can keep you going")
        tip = xy(-2.61, 0.02)
        self.play(pen.animate.shift(xy(0.28, 0.02)), run_time=0.35)
        written = Line(tip + RIGHT * 0.28, tip + xy(0.28, 0.3), stroke_width=7, color="#329671")
        self.play(Create(written), pen.animate.shift(UP * 0.3), run_time=1.20)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        pages, pens = comparison()
        mark = clue_mark()
        self.add(tabletop(), pages, pens)
        self.at("two people work")
        for index in (0, 1):
            self.play(pens[index].animate.shift(xy(0.71, 0.52)), run_time=0.87)
        self.at("one enjoys")
        self.play(FadeIn(mark, scale=0.3), run_time=0.76)
        self.at("teasing apart the clues")
        self.play(pens[0].animate.shift(xy(0.22, -0.65)), run_time=1.76)
        self.at("the other does it")
        pay = payment(xy(3.83, -1.98)).scale(1.33)
        self.play(FadeIn(pay, shift=LEFT * 0.96), pens[1].animate.shift(xy(0.22, -0.65)), run_time=1.68)
        self.at("if payment stops", lead=0.86)
        self.play(FadeOut(mark), FadeOut(pay, shift=RIGHT * 0.8), run_time=0.5)
        self.at("payment stops", lead=0.45)
        self.play(FadeIn(prediction_question()), run_time=0.59)
        self.at("reason to pick up")
        self.play(pens.animate.shift(xy(-0.17, 0.13)), run_time=0.57)
        self.at("another")
        grips = poised_hands()
        self.play(pens.animate.shift(LEFT * 0.76), FadeIn(grips, shift=UP * 0.81),
                  run_time=1.37, rate_func=rate_functions.ease_in_quad)
        self.finish()


class S06Think(NarratedScene):
    def construct(self):
        self.add(tabletop(), *comparison(), poised_hands(), prediction_question())
        self.wait(self.narration_s)


class S07WantingAndLiking(SpokenScene):
    def construct(self):
        pages, pens = comparison()
        question = prediction_question()
        grips = poised_hands()
        self.add(tabletop(), pages, pens, grips, question)
        self.at("enjoying the clues")
        mark = clue_mark()
        fresh = crossword(fresh=True)
        self.play(FadeOut(question), FadeIn(mark), run_time=0.64)
        self.play(FadeOut(pages[1]), FadeOut(mark), FadeOut(grips), run_time=0.32)
        self.play(turn_animation(fold_page(LEFT_PAGE), inward=-2.48), run_time=0.86)
        self.play(FadeIn(fresh), run_time=0.38)
        self.at("reason to return")
        self.play(pens[0].animate.shift(xy(-0.36, 0.57)), run_time=1.3)
        self.at("yet a strong pull")
        world = reward_world()
        self.play(FadeOut(VGroup(pages[0], pages[2], pens, fresh)), run_time=0.35)
        self.play(FadeIn(VGroup(*world), shift=LEFT * 0.27), run_time=0.68)
        arm = reward_hand().shift(xy(-1.22, -0.84))
        pull = pull_arrow()
        self.play(FadeIn(arm), GrowArrow(pull), run_time=1.42)
        self.at("wanting is the urge")
        wanting = reward_caption("Wanting", xy(0.89, 0.12), AMBER)
        self.play(FadeIn(wanting), arm.animate.shift(xy(1.22, 0.84)), run_time=2.26)
        self.at("liking is the pleasure")
        bite = sweet(BITE_AT, 0.43)
        self.remove(world[3])
        self.add(bite)
        self.play(bite.animate.shift(xy(-0.7, -1.24)).scale(0.72),
                  arm.animate.shift(xy(-0.38, -0.6)), FadeOut(wanting), run_time=1.01)
        ribbon = pleasure_ribbon()
        liking = reward_caption("Liking", xy(4.97, -2.4), VIOLET)
        self.play(Create(ribbon), run_time=0.64)
        self.play(FadeIn(liking), FadeOut(bite), run_time=0.8)
        self.finish()


class S08WhenPleasureFades(SpokenScene):
    def construct(self):
        world = reward_world()
        world.remove(world[3])
        arm = reward_hand().shift(xy(-0.38, -0.6))
        pull, ribbon = pull_arrow(), pleasure_ribbon()
        liking = reward_caption("Liking", xy(4.97, -2.4), VIOLET)
        self.add(tabletop(), world, arm, pull, ribbon, liking)
        self.at("you can crave")
        self.play(arm.animate.shift(xy(0.64, 0.51)), run_time=1.57)
        self.at("stops tasting good")
        self.play(FadeOut(ribbon), FadeOut(liking), arm.animate.shift(xy(0.57, 0.38)), run_time=1.48)
        self.at("in substance addiction")
        mount = chart_mount()
        shape, circuits = brain()
        self.play(FadeOut(VGroup(world, arm, pull)), run_time=0.35)
        self.play(FadeIn(workbook()), FadeIn(mount, scale=0.62), run_time=0.57)
        self.play(DrawBorderThenFill(shape), run_time=0.65)
        self.at("repeated drug exposure")
        exposure = Square(side_length=0.55, color=WHITE_INK, stroke_width=2,
                          fill_color="#C7C8CE", fill_opacity=1).move_to(xy(-4.13, 0.32))
        exposure_text = label("Drug exposure", xy(-3.55, -1.77), size=30)
        self.play(FadeIn(exposure), FadeIn(exposure_text), run_time=0.48)
        for j in range(3):
            if j:
                exposure.move_to(xy(-4.13, 0.32)).set_opacity(1)
                self.add(exposure)
            self.play(exposure.animate.move_to(xy(-1.66, 0.32)).set_opacity(0.18),
                      run_time=0.45)
            self.remove(exposure)
        self.at("reward circuits more reactive")
        self.play(Create(circuits), shape.animate.set_fill("#63516C"), run_time=1.58)
        self.at("susceptible people")
        people = label("Susceptible people", xy(0.01, 2.14), size=31)
        self.play(FadeOut(exposure_text), FadeIn(people), run_time=0.83)
        self.at("queues can trigger")
        cue = Dot(xy(-4.18, 0.32), radius=0.18, color=AMBER)
        self.play(FadeIn(cue), run_time=0.18)
        self.play(cue.animate.move_to(xy(-1.76, 0.32)), run_time=0.53)
        self.at("stronger wanting")
        response = Arrow(xy(1.96, 0.32), xy(4.7, 0.32), buff=0, color=AMBER, stroke_width=10)
        wanting = label("Wanting", xy(3.32, -0.44), AMBER, 31)
        self.play(GrowArrow(response), FadeOut(cue), shape.animate.set_fill(CUED_BRAIN_FILL),
                  circuits.animate.set_stroke(width=8), run_time=0.68)
        self.play(FadeIn(wanting), run_time=0.42)
        self.finish()


class S09EgoDepletion(SpokenScene):
    def construct(self):
        mount = chart_mount()
        shape, circuits = brain()
        shape.set_fill(CUED_BRAIN_FILL)
        circuits.set_stroke(width=8)
        people = label("Susceptible people", xy(0.01, 2.14), size=31)
        response = Arrow(xy(1.96, 0.32), xy(4.7, 0.32), buff=0, color=AMBER, stroke_width=10)
        wanting = label("Wanting", xy(3.32, -0.44), AMBER, 31)
        book, grid, pen, mark = single_puzzle()
        self.add(tabletop(), book, mount, shape, circuits, people, response, wanting)
        self.at("to explain why")
        self.play(FadeOut(people), FadeOut(wanting), run_time=0.32)
        self.play(FadeOut(VGroup(shape, circuits, response, mount), scale=0.62), run_time=0.67)
        self.play(FadeIn(grid), run_time=0.38)
        self.at("separate your reasons")
        self.play(FadeIn(mark, scale=0.3), FadeIn(pen, shift=UP * 0.42), run_time=1.23)
        self.at("from your ability")
        grip = hand(xy(-0.88, -0.67), -0.25, 1.04)
        self.play(FadeIn(grip), run_time=0.54)
        self.play(VGroup(pen, grip).animate.shift(xy(-0.89, 0.38)), run_time=1.0)
        self.at("do so")
        self.play(FadeOut(grip, shift=xy(0.73, -0.59)), run_time=0.8)
        self.at("ego depletion hypothesis")
        level = ValueTracker(0.85)
        housing, name, tag = tank(level)
        inset = card(4.93, 5.19, xy(RIGHT_PAGE, BOOK_Y), SLATE, SLATE_EDGE, stroke=2.5)
        self.play(FadeIn(inset, scale=0.75), FadeIn(housing, scale=0.75), run_time=0.79)
        self.play(FadeIn(name), FadeIn(tag), run_time=0.5)
        self.at("using self")
        ink = Line(xy(-2.32, 0.21), xy(-2.32, 0.68), color=MINT, stroke_width=6)
        self.play(level.animate.set_value(0.22), pen.animate.shift(UP * 0.47), Create(ink),
                  run_time=2.7, rate_func=linear)
        self.at("leaving less for")
        task = simple_task(xy(-2.56, -0.09))
        self.play(FadeOut(VGroup(grid, mark, ink)), run_time=0.35)
        self.play(FadeIn(task, shift=UP * 0.36), pen.animate.shift(xy(-0.74, -0.34)), run_time=1.99)
        self.finish()


class S10RadishesAndPuzzles(SpokenScene):
    def construct(self):
        food_page = snack_page()
        tray = plate()
        treats = VGroup(sweet(SNACK_AT + xy(0.57, 0.44)), sweet(SNACK_AT + xy(0.34, -0.44)))
        root = radish(SNACK_AT + xy(-0.66, 0.42))
        arm = hand(xy(2.57, -1.8), -0.78, 1.1)
        condition_at = SNACK_AT + UP * 2.58
        radish_label = boxed_label("Radishes", size=34, color=WHITE_INK).move_to(condition_at)
        other_label = boxed_label("Sweets / no food", size=34, color=WHITE_INK).move_to(condition_at)
        self.add(tabletop(), food_page, tray)
        self.at("researchers tested")
        self.play(FadeIn(VGroup(root, treats), scale=0.78), run_time=1.03)
        self.at("hungry students")
        self.play(FadeIn(arm, shift=UP * 0.5), run_time=0.99)
        self.at("one group ate radishes", lead=0.38)
        reach = xy(0.47, 1.16)
        self.play(FadeIn(radish_label, run_time=0.42), arm.animate(run_time=0.9).shift(reach))
        self.play(VGroup(arm, root).animate.shift(-reach + xy(-0.34, 0.15)), run_time=1.71)
        self.remove(root)
        self.at("the others ate sweets", lead=0.35)
        self.play(swap(radish_label, other_label, run_time=0.48),
                  arm.animate.shift(xy(0.34, -0.15)), run_time=0.48)
        self.play(arm.animate.shift(xy(1.15, 1.12)), run_time=0.65)
        self.play(VGroup(arm, treats[1]).animate.shift(xy(-0.81, -1.25)), run_time=0.56)
        self.at("skipped food")
        self.play(FadeOut(treats), FadeOut(arm), run_time=0.41)
        self.at("then everyone worked")
        task, nodes = trace_task()
        self.play(FadeOut(food_page), FadeOut(tray), FadeOut(other_label), run_time=0.36)
        self.play(FadeIn(workbook()), turn_animation(fold_page()), FadeIn(task, scale=0.82), run_time=1.05)
        pen = pencil(nodes[0]).scale(0.86, about_point=nodes[0])
        self.play(FadeIn(pen, shift=DOWN * 0.4), run_time=0.62)
        self.at("no solution")
        self.play(pen.animate.shift((nodes[1] - nodes[0]) * 0.25), run_time=1.69)
        self.at("differences in persistence")
        clock = ValueTracker(0.13)
        face = timer(xy(2.57, -0.48), clock)
        tag = schematic(xy(2.57, -1.52)).set_color(PRINT)
        self.play(FadeIn(face), FadeIn(tag), run_time=0.51)
        start = nodes[0] + (nodes[1] - nodes[0]) * 0.25
        path = VMobject(stroke_color="#329671", stroke_width=9).set_points_as_corners([start, *nodes[1:]])
        progress = ValueTracker(0.0)
        trace = always_redraw(lambda: path.copy().pointwise_become_partial(path, 0, progress.get_value()))
        pen_offset = pen.get_center() - start
        pen.add_updater(lambda item: item.move_to(trace.get_end() + pen_offset))
        self.remove(pen)
        self.add(trace, pen)
        self.play(progress.animate.set_value(0.88), clock.animate.set_value(0.9),
                  run_time=3.44, rate_func=linear)
        pen.clear_updaters()
        self.finish()


def score_diagram():
    data = ([-2.0, -1.7, -1.4, -1.4, -1.1, -0.8],
            [0.45, 0.75, 1.05, 1.05, 1.35, 1.65])
    stacks, centers, spreads, bands = VGroup(), VGroup(), VGroup(), VGroup()
    for row, values in enumerate(data):
        y, color = ((0.75, CYAN), (-0.52, VIOLET))[row]
        x = lambda v: 1.51 * v
        counts = {}
        marks = VGroup()
        for v in values:
            height = counts.get(v, 0)
            marks.add(Dot(xy(x(v), y + 0.35 * height), radius=0.158, color=color).set_z_index(2))
            counts[v] = height + 1
        stacks.add(marks)
        c = x(np.mean(values))
        centers.add(Line(xy(c, y - 0.35), xy(c, y - 0.09), color=color, stroke_width=4))
        standard_deviation = x(np.std(values, ddof=1))
        bands.add(card(standard_deviation * 2, 0.74, xy(c, y + 0.11),
                       ("#3D6472", "#625078")[row], color, stroke=1.8).set_z_index(1))
        spreads.add(DoubleArrow(xy(c - standard_deviation, y + 0.64),
                                xy(c + standard_deviation, y + 0.64),
                                buff=0, color=color, stroke_width=8, tip_length=0.15))
    diff = DoubleArrow(xy(1.51 * np.mean(data[0]), -1.36), xy(1.51 * np.mean(data[1]), -1.36),
                       buff=0, color=MINT, stroke_width=13, tip_length=0.21)
    return stacks, centers, spreads, bands, diff


class S11MultilabTests(SpokenScene):
    def construct(self):
        book = workbook()
        left, right = simple_task(xy(LEFT_PAGE, -0.63)), simple_task(xy(RIGHT_PAGE, -0.63))
        right[1].rotate(PI / 2)
        self.add(tabletop(), book)
        self.at("larger teams")
        self.play(FadeIn(left, shift=UP * 0.31), turn_animation(fold_page()), run_time=1.22)
        self.play(FadeIn(right, shift=UP * 0.31), run_time=0.92)
        self.at("posting their plans")
        plan = card(3.9, 1.16, xy(-2.61, 1.88), "#34404A", CYAN, stroke=2.5)
        name = label("Preregistered plan", xy(-2.61, 1.88), size=29)
        self.play(FadeIn(plan, shift=DOWN * 0.37), run_time=0.65)
        self.play(FadeIn(name), run_time=0.45)
        pen = pencil(xy(2.1, 0.13))
        self.play(FadeIn(pen, shift=LEFT * 0.52), run_time=0.9)
        self.at("the data")
        self.play(FadeOut(name), FadeOut(plan), run_time=0.54)
        self.at("standardized effect size")
        mount = chart_mount()
        tag = schematic(xy(4.05, -2.34))
        stacks, averages, spreads, bands, gap = score_diagram()
        title = label("Standardized effect size", xy(0, 1.92), size=34)
        self.play(FadeOut(VGroup(left, right, pen)), FadeIn(mount, scale=0.72),
                  LaggedStart(*(GrowFromCenter(mark) for mark in stacks), lag_ratio=0.33), run_time=1.55)
        self.play(FadeIn(title), FadeIn(tag), run_time=0.49)
        self.at("average gap")
        self.play(Create(averages), GrowFromCenter(gap), run_time=0.95)
        self.at("standard deviations")
        self.play(LaggedStart(*(AnimationGroup(GrowFromCenter(arrow), GrowFromCenter(band))
                                 for arrow, band in zip(spreads, bands)), lag_ratio=0.55), run_time=2.47)
        self.at("spread out scores")
        self.play(stacks[0].animate.set_color(WHITE_INK), stacks[1].animate.set_color(WHITE_INK),
                  run_time=1.37)
        self.at("a confidence interval")
        line = Line(xy(-3.04, 0.28), xy(3.04, 0.28), color=WHITE_INK, stroke_width=6)
        caps = VGroup(*(Line(xy(x, -0.03), xy(x, 0.59), color=WHITE_INK, stroke_width=5)
                        for x in (-3.04, 3.04)))
        interval = label("Confidence interval", xy(0, 1.92), size=34)
        self.play(FadeOut(VGroup(stacks, averages, spreads, bands, gap)), FadeOut(title), run_time=0.56)
        self.play(GrowFromCenter(line), run_time=1.05)
        self.play(Create(caps), FadeIn(interval), run_time=0.72)
        self.finish()


class S12Interval(SpokenScene):
    def construct(self):
        mount, axis, interval, caps, dot, estimate, endpoints, zero, zero_label, heading = interval_plot()
        self.add(tabletop(), workbook())
        self.at("one test across")
        self.play(FadeIn(mount, scale=0.72), Create(axis), run_time=1.36)
        labs = boxed_label("36 labs", size=38, color=WHITE_INK, box=(3.2, 0.72),
                           fill_opacity=0.21).move_to(xy(0, 3.12))
        self.at("36 labs")
        self.play(FadeIn(labs), run_time=0.75)
        self.at("effect of 0 .06")
        self.play(GrowFromCenter(dot), run_time=0.76)
        self.play(FadeIn(estimate), run_time=0.67)
        self.at("95 % confidence interval")
        self.play(swap(labs, heading, run_time=0.48))
        endpoint_ticks = VGroup(*(Line(xy(tag.get_x(), axis.get_y() - 0.14),
                                      xy(tag.get_x(), axis.get_y() + 0.14),
                                      color=WHITE_INK, stroke_width=5) for tag in endpoints))
        guides = VGroup(*(DashedLine(cap.get_bottom(), tick.get_top(), stroke_width=2,
                                     color=WHITE_INK, dash_length=0.09, stroke_opacity=0.55)
                          for cap, tick in zip(caps, endpoint_ticks)))
        range_fill, ring = interval_focus(interval, zero)
        settled_range_color = range_fill.get_fill_color()
        range_fill.set_fill("#5F7C74")
        for item in (interval, *caps, zero):
            item.set_z_index(2)
        dot.set_z_index(4)
        self.at("confidence interval", lead=0.96)
        self.play(FadeIn(endpoints), Create(interval), Create(caps[0]), run_time=1.22)
        self.play(Create(caps[1]), run_time=0.23)
        self.at("minus 0 .02")
        self.play(Create(guides[0]), Create(endpoint_ticks[0]), run_time=0.76)
        self.at("to plus 0 .14")
        self.play(Create(guides[1]), Create(endpoint_ticks[1]), GrowFromEdge(range_fill, LEFT),
                  run_time=1.16)
        self.at("zero lies inside", lead=0.58)
        self.play(Create(zero), FadeIn(zero_label), FadeOut(guides), run_time=0.5)
        self.at("inside that range")
        self.play(GrowFromCenter(ring), range_fill.animate.set_fill(settled_range_color), run_time=0.85)
        self.finish()


class S13Return(SpokenScene):
    def construct(self):
        mount, axis, line, caps, dot, marker, endpoints, zero, zero_label, heading = interval_plot()
        range_fill, ring = interval_focus(line, zero)
        for item in (line, *caps, zero):
            item.set_z_index(2)
        dot.set_z_index(4)
        chart = VGroup(mount, axis, line, caps, dot, marker, endpoints, zero, zero_label,
                       heading, range_fill, ring)
        book, grid, pen, mark = single_puzzle()
        self.add(tabletop(), book, chart)
        self.at("feeling tired")
        symbols = VGroup(axis, line, caps, dot, zero)
        words = VGroup(marker, endpoints, zero_label, heading)
        self.play(FadeOut(words), FadeOut(ring), FadeOut(range_fill), run_time=0.32)
        thumbnail = VGroup(mount, symbols)
        self.play(thumbnail.animate.scale(0.45).move_to(xy(2.64, 0.63)), run_time=0.8)
        self.play(FadeIn(grid), FadeIn(mark), FadeIn(pen), run_time=0.45)
        grip = hand(xy(-0.58, -0.7), -0.23)
        self.add(grip)
        self.at("break appealing")
        self.play(grip.animate.shift(xy(0.82, -0.95)), pen.animate.rotate(-0.19).shift(DOWN * 0.15),
                  FadeOut(mark), run_time=1.22)
        self.play(FadeOut(grip), run_time=0.52)
        self.at("large tests left room")
        self.play(mount.animate.set_fill("#415253"), run_time=1.06)
        self.at("small or task")
        self.play(line.animate.set_stroke(width=7), zero.animate.set_stroke(width=4.6), run_time=1.72)
        self.at("a shared tank")
        self.play(turn_animation(fold_page()), FadeOut(thumbnail, shift=LEFT * 0.71),
                  run_time=2.32)
        self.at("to test what changed")
        task = simple_task()
        self.play(FadeOut(grid), run_time=0.32)
        self.play(FadeIn(task, shift=UP * 0.49),
                  turn_animation(fold_page(LEFT_PAGE), inward=-2.48), run_time=1.08)
        self.at("measure what people")
        start = xy(2.03, -0.15)
        finish = start + RIGHT * 1.06
        clock = ValueTracker(0.13)
        face = timer(xy(-2.5, -0.25), clock)
        tag = schematic(xy(-2.5, -1.27)).set_color(PRINT)
        pen.set_z_index(5)
        self.play(Transform(pen, pencil(start).set_z_index(5)), FadeIn(face), FadeIn(tag), run_time=0.72)
        self.play(Create(Line(start, finish, color="#329671", stroke_width=6)),
                  pen.animate.shift(finish - start), clock.animate.set_value(0.52),
                  run_time=1.91, rate_func=linear)
        self.finish()


class S14End(EndCard):
    LINE = "Feeling tired after effort does not show a willpower tank ran dry."
