"""Power, Bias and What Replicates, on one carried study board.

TEAL and GOLD: the two score groups. WHITE: true means, distances and
calculations. VIOLET: evidence and test decisions. RED: errors.
GREY: rulers and the study board. Score and sampling traces are schematic
normal models. The replication tiles and effect bars use the lesson data.
"""

from bp_parts import *
from bp_style import EndCard
from kx_manim import TAIL

VIOLET = "#A888E0"
BOARD_FILL = "#222A37"
PAGE_FILL = "#2D3748"
FRAME_LINE = "#65718A"

SCORE_BOX = (-5.65, 1.65, -2.02, 1.65)
GAP_BOX = (-5.65, 2.00, -2.02, 1.65)
HOOK_GAP = 0.48
REAL_GAP = 0.86
PLAN_GAP = 0.20
TRUE_ESTIMATE = -2.65
ESTIMATES = (-5.10, -4.42, -3.74, -3.00, -2.15, -1.40, -0.50, 0.85, 1.65)
ESTIMATE_HEIGHTS = (0.35, 0.9, 1.54, 0.67, 1.4, 0.54, 1.63, 1.23, 0.70)
ESTIMATE_CUTOFF = 0.55
QUESTION = "Which estimates get printed?"
FALSE_POSITIVE_RATE = 0.05
TEST_COUNT = 20
ANY_FALSE_POSITIVE = 1 - (1 - FALSE_POSITIVE_RATE) ** TEST_COUNT


def point(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, size=32, color=TEXT, bold=False):
    return T(text, size, color, weight=BOLD if bold else NORMAL).move_to(point(x, y))


def surface(width, height, x=0, y=0, fill=PAGE_FILL, line=FRAME_LINE):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.19, stroke_color=line,
        stroke_width=1.9, fill_color=fill, fill_opacity=1,
    ).move_to(point(x, y))


def board():
    return surface(12.9, 6.72, fill=BOARD_FILL, line=FRAME_LINE).set_z_index(-3)


def tab(text, x, y, color=VIOLET, size=31):
    return boxed_label(text, color, size=size, pad=0.27, fill_opacity=0.15).move_to(point(x, y))


def schematic():
    return scope_tag("schematic", size=28, color=TEXT).move_to(point(4.72, -2.86))


def normal(x, mean):
    return np.exp(-0.5 * (x - mean) ** 2)


def area(plot, fn, start, end, color, opacity):
    vertices = [plot.pt(start, 0)]
    vertices.extend(plot.pt(x, fn(x)) for x in np.linspace(start, end, 85))
    vertices.append(plot.pt(end, 0))
    return Polygon(*vertices, stroke_width=0, fill_color=color, fill_opacity=opacity)


def score_ruler():
    return Plot(SCORE_BOX, (-3.8, 3.8), (0, 1.03), xlabel="Scores", label_size=30)


def score_traces(plot, gap):
    traces = VGroup()
    for mean, color in ((-gap / 2, TEAL), (gap / 2, GOLD)):
        def density(x):
            return normal(x, mean)

        traces.add(area(plot, density, *plot.xr, color, 0.33))
        traces.add(plot.curve(density, color=color, width=5.5))
    return traces


def mean_marks(plot, gap, y):
    x0 = plot.pt(-gap / 2, 0)[0]
    x1 = plot.pt(gap / 2, 0)[0]
    marks = VGroup(Line(point(x0, y), point(x1, y), color=TEXT, stroke_width=3))
    for x in (x0, x1):
        marks.add(Line(point(x, y - 0.11), point(x, y + 0.11), color=TEXT, stroke_width=4))
    return marks


def score_world(gap):
    plot = score_ruler()
    return plot, score_traces(plot, gap), mean_marks(plot, gap, -1.78)


def decision_slots():
    result = surface(3.50, 1.48, 4.06, 0.88)
    repeat = VGroup(surface(3.50, 1.48, 4.06, -1.26),
                    label("Repeat study", 4.06, -1.26, 31))
    return result, repeat


def power_plan_world():
    plot = Plot((-5.50, -1.30, 0.48, 2.35), (-3.8, 3.8), (0, 1.03))
    traces = score_traces(plot, PLAN_GAP)
    gap = mean_marks(plot, PLAN_GAP, 0.74)
    target = tab("80% power", 3.28, 0.98, TEXT)
    return VGroup(plot, traces, gap), target


def null_plot():
    plot = Plot(SCORE_BOX, (-3.8, 3.8), (0, 1.03), xlabel="Test statistic", label_size=30,
                xticks=())
    zero = label("0", plot.pt(0, 0)[0], -1.77, 28)
    fn = lambda x: normal(x, 0)
    profile = VGroup(area(plot, fn, *plot.xr, TEXT, 0.17), plot.curve(fn, color=TEXT, width=5))
    tails = VGroup(*(area(plot, fn, a, b, VIOLET, 0.91)
                     for a, b in ((-3.8, -1.72), (1.72, 3.8))))
    return plot, zero, profile, tails


def probability(p, color, y=-0.18, divisions=1, width=10.90, height=1.95):
    """One stripe on a fixed zero-to-one scale, with optional equal compartments."""
    x0 = -width / 2
    base = Rectangle(width=width, height=height, stroke_width=0,
                     fill_color=PAGE_FILL, fill_opacity=1).move_to(point(0, y))
    fill = Rectangle(width=max(width * p, 0.001), height=height, stroke_width=0,
                     fill_color=color, fill_opacity=1 if p else 0)
    fill.move_to(point(x0 + width * p / 2, y))
    edge = Rectangle(width=width, height=height, stroke_color=FRAME_LINE, stroke_width=2.5,
                     fill_opacity=0).move_to(base)
    dividers = VGroup(*(Line(point(x0 + width * i / divisions, y - height / 2),
                              point(x0 + width * i / divisions, y + height / 2),
                              stroke_color=BOARD_FILL, stroke_width=4)
                        for i in range(1, divisions)))
    return VGroup(base, fill, edge, dividers)


def fill_from_left(fill):
    """Reveal probability by width while keeping its height and origin fixed."""
    target = fill.copy()
    fill.stretch_to_fit_width(0.001).align_to(target, LEFT)
    return Transform(fill, target)


def probability_split(p):
    stripe = probability(1, TEXT, y=-0.34)
    error = probability(p, RED, y=-0.34)[1]
    stripe.insert(2, error)
    return stripe


def published_folio():
    pages = VGroup(surface(3.25, 3.58, 4.12, -0.20),
                   surface(3.25, 3.58, 4.30, -0.38))
    heading = label("Published\nstudies", 4.30, 0.62, 33, bold=True)
    mount = Line(point(2.92, -1.30), point(5.67, -1.30), color=FRAME_LINE, stroke_width=2.5)
    return VGroup(pages, heading, mount)


def estimate_world():
    plot = Plot(GAP_BOX, (-5.65, 2.0), (0, 2.6), xlabel="Estimated gap", label_size=30)
    tick = Line(plot.pt(TRUE_ESTIMATE, 0), plot.pt(TRUE_ESTIMATE, 2.30), color=TEXT, stroke_width=7)
    truth = place_label(T("True gap", 37, TEXT), tick, dirs=(UP,), buff=0.17)
    dots = VGroup(*(Dot(plot.pt(x, y), color=VIOLET, radius=0.228)
                    for x, y in zip(ESTIMATES, ESTIMATE_HEIGHTS)))
    stems = VGroup(*(Line(plot.pt(x, 0), dot.get_center(), color=VIOLET,
                          stroke_width=4.2, stroke_opacity=0.74)
                     for x, dot in zip(ESTIMATES, dots)))
    return plot, tick, truth, dots, stems


def print_question():
    head = question_card(QUESTION, y=2.64, color=TEXT, size=42).question.set_z_index(1)
    card = surface(9.0, 1.15, -0.5, 2.62, fill="#534775", line=VIOLET)
    return VGroup(card, head)


def study_sheet(x, title=None, active=True):
    page = surface(5.42, 4.88, x, -0.15, fill=PAGE_FILL if active else BOARD_FILL)
    rule = Line(point(x - 2.31, 1.35), point(x + 2.31, 1.35), color=FRAME_LINE, stroke_width=2)
    sheet = VGroup(page, rule)
    if title:
        sheet.add(label(title, x, 1.83, 32))
    return sheet


def null_heading():
    return label("No real effect", 0, 2.61, 36, bold=True)


def test_tabs(count, rows, y, filled=False):
    tabs = VGroup()
    columns = (count + rows - 1) // rows
    step = min(1.04, 10.6 / columns)
    for i in range(count):
        row, col = divmod(i, columns)
        x = step * (col - (columns - 1) / 2)
        tile = RoundedRectangle(width=step - 0.12, height=0.60, corner_radius=0.09,
                                stroke_color=FRAME_LINE, stroke_width=2.4, fill_color=PAGE_FILL,
                                fill_opacity=1).move_to(point(x, y - row * 0.75))
        if filled:
            tile.set_fill(TEXT, 0.84)
        tabs.add(tile)
    return tabs


def formula(text, y=0.03, size=55):
    return M(text, size=size, color=TEXT).move_to(point(0, y))


def replication_tiles(x, total, marked, fill=False):
    tiles = VGroup()
    for i in range(total):
        row, col = divmod(i, 10)
        chosen = i < marked
        tiles.add(RoundedRectangle(
            width=0.374, height=0.305, corner_radius=0.045,
            stroke_color=VIOLET if chosen else FRAME_LINE, stroke_width=2.2,
            fill_color=VIOLET if chosen else PAGE_FILL,
            fill_opacity=(0.95 if fill else 0.18) if chosen else 0.74,
        ).move_to(point(x + (col - 4.5) * 0.445, 1.53 - row * 0.385)))
    return tiles


def effect_bars():
    base_y = -2.11
    baseline = Line(point(-5.42, base_y), point(5.42, base_y), color=FRAME_LINE, stroke_width=3)
    bars = VGroup(*(Rectangle(width=2.86, height=r / 0.45 * 3.72, stroke_width=0,
                              fill_color=TEXT, fill_opacity=0.92).move_to(
                                  point(x, base_y + r / 0.45 * 1.86))
                    for x, r in ((-3.02, 0.403), (3.02, 0.197))))
    y0, y1 = bars[1].get_top()[1], bars[0].get_top()[1]
    difference = VGroup(Line(point(0, y0), point(0, y1), color=TEXT, stroke_width=3),
                        *(Line(point(-0.17, y), point(0.17, y), color=TEXT, stroke_width=3)
                          for y in (y0, y1)))
    return baseline, bars, difference


class S00Hook(SpokenScene):
    def construct(self):
        plot, traces, means = score_world(HOOK_GAP)
        result, repeat = decision_slots()
        scope = schematic()
        self.add(board(), plot, traces, scope)
        self.at("tiny effect")
        self.play(Create(means), run_time=0.72)
        self.at("can be significant")
        significant = tab("Significant", 4.06, 0.88)
        self.play(FadeIn(result), FadeIn(significant, shift=DOWN * 0.20), run_time=0.9)
        self.at("will it hold up")
        self.play(DrawBorderThenFill(repeat[0]), run_time=0.8)
        self.play(FadeIn(repeat[1]), run_time=0.42)
        self.at("p value", lead=0.66)
        inset, zero, profile, tails = null_plot()
        self.play(FadeOut(VGroup(plot, traces, means)), run_time=0.26)
        self.add(inset)
        self.play(Create(profile[1]), FadeIn(profile[0]), FadeIn(zero), run_time=1.26)
        self.at("how surprising")
        self.play(FadeIn(tails[0]), FadeIn(tails[1]), run_time=1.08)
        self.at("under a model")
        assumption = label("Assume zero true gap", -2.0, 2.54, 40)
        self.play(FadeIn(assumption), run_time=0.65)
        self.at("statistically significant")
        self.play(FadeOut(VGroup(inset, zero, profile, tails, assumption), shift=RIGHT * 0.62),
                  run_time=0.58)
        self.play(FadeIn(VGroup(plot, traces, means)), run_time=0.65)
        self.at("fell below", lead=0.52)
        self.play(swap(significant, tab("p < cutoff", 4.06, 0.88), run_time=0.66))
        self.finish()


class S01Title(TitleCard):
    LESSON = "Quantitative Reasoning in Psychology: Distributions, Effect Sizes and Replication"
    TITLE = "Power, Bias and What Replicates"

    def construct(self):
        plot, traces, means = score_world(HOOK_GAP)
        VGroup(plot, traces, means).shift(DOWN * 0.30)
        self.add(board(), plot, traces, means, schematic())
        lesson = T(self.LESSON.replace(": ", ":\n"), 28, TEXT).move_to(point(0, 2.06))
        title = fit_text(self.TITLE, max_w=11.55, size=46, min_size=44, font=TITLE_FONT)
        title.move_to(point(0, 2.88))
        self.add(title, lesson)
        self.finish()


class S02Errors(SpokenScene):
    def construct(self):
        plot, _, _ = score_world(HOOK_GAP)
        observed_gap = ValueTracker(HOOK_GAP)
        true_gap = ValueTracker(HOOK_GAP)
        traces = always_redraw(lambda: score_traces(plot, observed_gap.get_value()))
        measured = always_redraw(lambda: mean_marks(plot, observed_gap.get_value(), -1.78))
        true = always_redraw(lambda: mean_marks(plot, true_gap.get_value(), 2.08))
        result, repeat = decision_slots()
        self.add(board(), plot, traces, measured, true, result, repeat, schematic())
        self.at("can make two")
        self.play(true_gap.animate.set_value(0), run_time=1.0)
        truth = label("True gap = 0", -2.0, 2.67, 34)
        self.play(FadeIn(truth), run_time=0.44)
        significant = tab("Significant", 4.06, 0.88)
        self.play(FadeIn(significant, shift=LEFT * 0.3), run_time=0.45)
        self.at("false positive", lead=0.38)
        self.play(FadeOut(significant), run_time=0.20)
        positive = tab("False positive", 4.06, 0.88, RED)
        self.play(FadeIn(positive, run_time=0.42), observed_gap.animate(run_time=1.75).set_value(1.75))
        self.at("false negative", lead=1.18)
        self.play(FadeOut(positive), FadeOut(truth), run_time=0.29)
        self.play(true_gap.animate.set_value(REAL_GAP), observed_gap.animate.set_value(0.18), run_time=0.89)
        self.play(FadeIn(label("Real gap", -2.0, 2.67, 34)), run_time=0.47)
        self.at("misses a real")
        self.play(FadeIn(tab("False negative", 4.06, 0.88, RED), shift=LEFT * 0.30), run_time=0.8)
        self.finish()


class S03Power(SpokenScene):
    def construct(self):
        plot, traces, measured = score_world(0.18)
        true = mean_marks(plot, REAL_GAP, 2.08)
        truth = label("Real gap", -2.0, 2.67, 34)
        result, repeat = decision_slots()
        missed = tab("False negative", 4.06, 0.88, RED)
        scope = schematic()
        self.add(board(), plot, traces, measured, true, truth, result, repeat, missed, scope)
        self.at("statistical power")
        self.play(FadeOut(missed), FadeOut(repeat), run_time=0.6)
        cards = VGroup(*(surface(0.85, 0.66, 3.55 + 1.13 * col, 1.23 - 0.92 * row)
                         for row in range(3) for col in range(2)))
        self.play(FadeOut(result), LaggedStartMap(FadeIn, cards, lag_ratio=0.27), run_time=1.65)
        self.at("detecting a real")
        studies = label("Repeated tests", 4.12, 2.20, 31)
        detections = [cards[i].animate.set_stroke(VIOLET, 3.5).set_fill(VIOLET, 0.80) for i in (0, 3, 4)]
        self.play(FadeIn(studies, run_time=0.55), LaggedStart(*detections, lag_ratio=0.35, run_time=1.47))
        self.at("specified size")
        self.play(true.animate.set_stroke(width=6), run_time=0.7)
        self.at("researchers often aim", lead=1.02)
        self.play(FadeOut(VGroup(plot, traces, measured, true, truth, studies, scope)),
                  FadeOut(cards, shift=RIGHT * 0.45), run_time=0.45)
        stripe = probability(0, VIOLET)
        target = label("80% power", 0, 2.18, 48, bold=True)
        self.play(FadeIn(stripe[0]), Create(stripe[2]), FadeIn(target), run_time=0.50)
        self.at("80 percent")
        full = probability(0.8, TEXT)[1]
        self.play(fill_from_left(full), run_time=0.93)
        self.at("4 in 5")
        divided = probability(0.8, VIOLET, divisions=5)
        self.play(Transform(full, divided[1]), LaggedStartMap(Create, divided[3], lag_ratio=0.24),
                  run_time=1.06)
        chance = label("Chance to detect", 0, -2.15, 32)
        self.play(FadeIn(chance), run_time=0.43)
        self.at("detecting that effect")
        miniature, power_tab = power_plan_world()
        self.play(FadeOut(VGroup(stripe[0], stripe[2], full, divided[3]),
                          target_position=point(3.28, 0.98)),
                  FadeOut(target), FadeOut(chance), run_time=0.70)
        self.play(FadeIn(power_tab), FadeIn(miniature), FadeIn(schematic()), run_time=0.66)
        self.finish()


class S04SizePlan(SpokenScene):
    def construct(self):
        miniature, target = power_plan_world()
        self.add(board(), miniature, schematic(), target)
        self.at("equal group sizes")
        equal = label("Equal sizes and spreads", 0, -1.66, 34)
        self.play(FadeIn(equal), run_time=0.88)
        self.at("either direction")
        sides = label("Two-sided", 3.28, 2.42, 33)
        self.play(FadeIn(sides), run_time=0.64)
        self.at("at 0")
        cutoff = label("Cutoff = 0.05", 3.28, 1.87, 32, VIOLET)
        self.play(FadeIn(cutoff), run_time=0.58)
        self.at("80 % power")
        self.play(FadeOut(equal), target.box.animate.set_stroke(width=4.1), run_time=0.77)
        equation_y = -1.05
        self.at("divide 15")
        expression = formula("n per group ≈ 15.68 ÷ d²", y=equation_y, size=54)
        self.play(Write(expression), run_time=1.4)
        self.at("gap in spread")
        definition = label("d = gap in spread units", -3.38, -0.03, 29)
        self.play(FadeIn(definition), run_time=0.60)
        self.at("0 .2 squared")
        d = label("d = 0.20", -3.38, -0.03, 33)
        self.play(swap(definition, d, run_time=0.61))
        squared = formula("n per group ≈ 15.68 ÷ 0.20²", y=equation_y, size=50)
        self.play(swap(expression, squared, run_time=0.79))
        self.at("0 .04")
        simplified = formula("n per group ≈ 15.68 ÷ 0.04", y=equation_y, size=50)
        self.play(swap(squared, simplified, run_time=0.85))
        self.at("giving about 392")
        outcome = formula("≈ 392 per group", y=equation_y, size=69)
        self.play(swap(simplified, outcome, run_time=1.03))
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        plot, tick, truth, dots, stems = estimate_world()
        folio = published_folio()
        self.add(board(), plot, schematic())
        self.at("small studies")
        opening = VGroup(surface(6.50, 1.15, -0.5, 2.62, fill="#424D65"),
                         label("Small studies", -0.5, 2.64, 40))
        self.play(FadeIn(opening), Create(tick), run_time=0.95)
        self.play(FadeIn(truth), run_time=0.54)
        self.at("same modest effect")
        arrivals = [AnimationGroup(FadeIn(dot, shift=DOWN * 0.83), Create(stem))
                    for dot, stem in zip(dots, stems)]
        self.play(LaggedStart(*arrivals[:4], lag_ratio=0.36), run_time=1.75)
        self.at("estimates bounce")
        self.play(LaggedStart(*arrivals[4:], lag_ratio=0.30), run_time=2.57)
        self.at("a journal prints")
        self.play(FadeIn(folio[0], shift=LEFT * 0.40), run_time=0.98)
        self.play(FadeIn(folio[1]), Create(folio[2]), run_time=0.62)
        decision = tab("Significant", 4.30, 2.02)
        self.at("statistically significant")
        self.play(FadeIn(decision, shift=DOWN * 0.23), run_time=1.04)
        self.at("which estimates")
        self.play(FadeOut(VGroup(opening, decision)), run_time=0.34)
        question = print_question()
        self.play(FadeIn(question[1]), run_time=0.83)
        self.at("into print", lead=0.05)
        self.play(FadeIn(question[0]), run_time=1.72, rate_func=lambda t: t ** 2)
        self.finish()


class S06Think(PredictPause):
    SECONDS = 4.5

    def construct(self):
        self.add(board(), *estimate_world(), published_folio(), schematic(), print_question())
        self.wait(self.SECONDS)


class S07Selection(SpokenScene):
    def construct(self):
        plot, tick, truth, dots, stems = estimate_world()
        folio, scope, question = published_folio(), schematic(), print_question()
        self.add(board(), plot, tick, truth, stems, dots, folio, scope, question)
        winners = [i for i, x in enumerate(ESTIMATES) if x > ESTIMATE_CUTOFF]
        self.at("especially large ones", lead=0.49)
        self.play(FadeOut(question), *(dots[i].animate.scale(1.43) for i in winners), run_time=0.90)
        self.at("in small studies")
        left, right = plot.pt(ESTIMATE_CUTOFF, 0), plot.pt(plot.xr[1], 2.30)
        threshold = DashedLine(left, plot.pt(ESTIMATE_CUTOFF, 2.30), color=VIOLET,
                               stroke_width=4.3, dash_length=0.14)
        tail = Rectangle(width=right[0] - left[0], height=right[1] - left[1], stroke_width=0,
                         fill_color=VIOLET, fill_opacity=0.32).move_to((left + right) / 2).set_z_index(-1)
        self.play(Create(threshold), GrowFromEdge(tail, DOWN),
                  *(stems[i].animate.set_stroke(opacity=1, width=5) for i in winners),
                  run_time=1.34)
        self.at("well above the truth")
        self.play(tail.animate.set_fill(opacity=0.68), run_time=1.22)
        self.at("clear the cutoff")
        cutoff = place_label(T("Cutoff", 35, VIOLET), threshold, dirs=(UP,), buff=0.16)
        self.play(FadeIn(cutoff), run_time=0.61)
        self.at("favor those hits")
        landing = [(3.78, -0.83), (4.78, -0.83)]
        motions = [AnimationGroup(
            dots[i].animate(path_arc=-0.27).move_to(point(*destination)),
            FadeOut(stems[i])) for i, destination in zip(winners, landing)]
        self.play(LaggedStart(*motions, lag_ratio=0.39), FadeOut(VGroup(threshold, cutoff, tail)),
                  folio[0][1].animate.set_fill("#42395B"), run_time=2.16)
        self.at("publication bias")
        filter_name = label("Publication bias", -0.20, 2.70, 39, bold=True)
        self.play(FadeIn(filter_name), run_time=0.79)
        self.at("to judge a finding")
        remaining = VGroup(*(VGroup(dot, stems[i]) for i, dot in enumerate(dots) if i not in winners))
        self.play(FadeOut(VGroup(plot, tick, truth, remaining, scope, filter_name)), run_time=0.62)
        self.at("how it was tested")
        original = study_sheet(-3.05, "Original study")
        decision = tab("Significant", -3.05, -0.27)
        self.play(FadeOut(VGroup(folio, *(dots[i] for i in winners)), shift=LEFT * 0.45),
                  run_time=0.46)
        self.play(FadeIn(original, shift=LEFT * 0.45), FadeIn(decision), run_time=0.86)
        self.at("independent teams")
        self.play(FadeIn(study_sheet(3.05, "Repeat study", active=False), shift=LEFT * 0.42),
                  run_time=1.12)
        self.finish()


class S08ManyTests(SpokenScene):
    def construct(self):
        original = study_sheet(-3.05, "Original study")
        decision = tab("Significant", -3.05, -0.27)
        repeat = study_sheet(3.05, "Repeat study", active=False)
        heading = null_heading()
        strip = test_tabs(6, 1, 1.42)
        self.add(board(), original, repeat, decision)
        self.at("even with no")
        self.play(FadeOut(VGroup(original, repeat, decision)), run_time=0.45)
        self.play(FadeIn(heading), FadeIn(strip[0]), run_time=0.69)
        self.at("more tests")
        self.play(LaggedStart(*(FadeIn(t, shift=RIGHT * 0.19) for t in strip[1:]),
                               lag_ratio=0.28), run_time=1.68)
        self.at("false positive")
        stripe = probability_split(FALSE_POSITIVE_RATE)
        self.play(DrawBorderThenFill(stripe[0]), Create(stripe[3]), run_time=1.14)
        self.at("5 % cutoff")
        self.play(fill_from_left(stripe[1]), fill_from_left(stripe[2]), run_time=0.76)
        error = label("5%", -5.13, -1.77, 38, RED, bold=True)
        no_error = label("95%", 0.18, -1.77, 38, bold=True)
        self.play(FadeIn(error), run_time=0.44)
        self.at("95 % chance")
        self.play(FadeIn(no_error), run_time=0.65)
        self.at("avoiding that error")
        self.play(FadeOut(error), FadeOut(strip), FadeOut(stripe, shift=DOWN * 0.26),
                  run_time=0.48)
        self.play(swap(no_error, formula("0.95", y=-0.81, size=54), run_time=0.60))
        self.finish()


class S09NoFalsePositives(SpokenScene):
    def construct(self):
        heading = null_heading()
        one = formula("0.95", y=-0.81, size=54)
        self.add(board(), heading, one)
        self.at("20 independent tests")
        strip = test_tabs(TEST_COUNT, 2, 0.98)
        self.play(LaggedStartMap(FadeIn, strip, lag_ratio=0.07), run_time=1.66)
        self.at("multiply 20 copies")
        stocked = test_tabs(TEST_COUNT, 2, 0.98, filled=True)
        self.play(LaggedStart(*(Transform(old, new) for old, new in zip(strip, stocked)),
                               lag_ratio=0.07), run_time=2.20)
        self.at("zero false positives", lead=0.87)
        result = formula("0.95²⁰", y=-0.81, size=61)
        self.play(FadeOut(strip, target_position=point(1.15, -0.66)), run_time=0.60)
        self.play(swap(one, result, run_time=0.56))
        name = label("No false positives", 0, 0.55, 37)
        self.play(FadeIn(name), run_time=0.56)
        self.at("subtract it from")
        complement = formula("P(at least one) = 1 − 0.95²⁰", y=1.59, size=51)
        self.play(FadeOut(name), swap(result, complement, run_time=1.07))
        stripe = probability(1, TEXT, y=-0.10)
        self.at("the chance of at least")
        self.play(FadeIn(stripe[0]), FadeIn(stripe[1]), Create(stripe[2]), run_time=0.60)
        self.at("at least one false positive")
        red = probability(ANY_FALSE_POSITIVE, RED, y=-0.10)[1]
        self.play(fill_from_left(red), run_time=1.38)
        self.at("about 64")
        self.play(FadeIn(label("≈ 64%", -1.95, -1.85, 41, RED, bold=True)), run_time=0.36)
        self.wait(self.narration_s + TAIL + 1.5 - self.elapsed())
        self.finish()


class S10Plan(SpokenScene):
    def construct(self):
        heading = null_heading()
        complement = formula("P(at least one) = 1 − 0.95²⁰", y=1.59, size=51)
        stripe = probability(1, TEXT, y=-0.10)
        red = probability(ANY_FALSE_POSITIVE, RED, y=-0.10)[1]
        percent = label("≈ 64%", -1.95, -1.85, 41, RED, bold=True)
        self.add(board(), heading, complement, stripe, red, percent)
        self.at("so pre register")
        self.play(FadeOut(VGroup(heading, complement, stripe, red, percent)), run_time=0.31)
        plan = study_sheet(-3.05, "Dated plan")
        self.play(FadeIn(plan, shift=RIGHT * 0.29), run_time=0.55)
        entries = Ledger([("Hypothesis", "✓", TEXT), ("Sample size", "✓", TEXT),
                          ("Exclusion rules", "✓", TEXT), ("Main outcome", "✓", TEXT)],
                         top_left=(-5.31, 0.84), row_h=0.72, key_w=3.30, width=4.61, size=32)
        self.at("the hypothesis")
        self.play(entries.reveal(0), run_time=0.65)
        self.at("sample size")
        self.play(entries.reveal(1), run_time=0.60)
        self.at("exclusion rules")
        self.play(entries.reveal(2), run_time=0.60)
        self.at("main outcome")
        self.play(entries.reveal(3), run_time=0.60)
        self.at("before analysis")
        registered = study_sheet(-3.05, "Preregistration")
        self.play(FadeOut(VGroup(plan, entries.everything())), run_time=0.48)
        self.play(FadeIn(registered, shift=RIGHT * 0.26), run_time=0.71)
        self.at("distinguishes plan")
        main = tab("Main outcome", -3.05, 0.48, TEXT)
        self.play(FadeIn(main, shift=DOWN * 0.29), run_time=0.76)
        self.at("exploratory ones")
        extras = test_tabs(5, 1, -0.21).shift(RIGHT * 3.05)
        exploratory = tab("Exploratory", 3.05, -0.21, TEXT)
        self.play(LaggedStartMap(FadeIn, extras, lag_ratio=0.12), run_time=0.68)
        self.play(FadeOut(extras, target_position=point(3.05, -0.21)), run_time=0.36)
        self.play(FadeIn(exploratory), run_time=0.45)
        self.at("explain any changes")
        changes = tab("Changes", -3.05, -1.27, TEXT)
        self.play(FadeOut(exploratory), FadeIn(changes, shift=UP * 0.37), run_time=0.94)
        self.at("independent teams")
        repeat = study_sheet(3.05, "Repeat study")
        self.play(FadeIn(repeat, shift=LEFT * 0.58), run_time=1.34)
        self.finish()


class S11Benchmark(SpokenScene):
    def construct(self):
        registered = study_sheet(-3.05, "Preregistration")
        main = tab("Main outcome", -3.05, 0.48, TEXT)
        changes = tab("Changes", -3.05, -1.27, TEXT)
        repeat_sheet = study_sheet(3.05, "Repeat study")
        self.add(board(), registered, main, changes, repeat_sheet)
        self.at("open science collaboration")
        self.play(FadeOut(VGroup(registered, main, changes, repeat_sheet)), run_time=0.31)
        project = label("Open Science Collaboration", 0, 2.68, 38, bold=True)
        self.play(FadeIn(project), run_time=0.70)
        self.at("repeated a hundred")
        original = replication_tiles(-3.02, 100, 0)
        count = label("100 original studies", -3.02, 2.10, 33)
        rows = [VGroup(*original[i:i + 10]) for i in range(0, 100, 10)]
        self.play(LaggedStartMap(FadeIn, VGroup(*rows), lag_ratio=0.13), run_time=2.05)
        self.play(FadeIn(count), run_time=0.62)
        self.at("originals counted as")
        positive = label("97 treated as positive", -3.02, 2.10, 33, VIOLET)
        self.play(swap(count, positive, run_time=0.68),
                  *(tile.animate.set_stroke(VIOLET, 2.2).set_fill(VIOLET, 0.39)
                    for tile in original[:97]), run_time=1.05)
        self.at("four of them")
        borderline = tab("Just above cutoff", -3.02, -2.73, TEXT, 32)
        self.play(FadeIn(borderline), *(tile.animate.set_stroke(TEXT, 3.8).set_fill(TEXT, 0.72)
                                       for tile in original[93:97]), run_time=0.88)
        self.at("of those ninety")
        self.play(FadeOut(borderline), FadeOut(original[97:]),
                  *(tile.animate.set_stroke(VIOLET, 2.2).set_fill(VIOLET, 0.39) for tile in original[93:97]),
                  run_time=0.64)
        repeats = replication_tiles(3.02, 97, 0)
        self.play(LaggedStartMap(FadeIn, repeats, lag_ratio=0.012), run_time=1.0)
        self.at("repeats reached")
        passed = label("35 repeats passed cutoff", 3.02, 2.10, 31, VIOLET)
        self.play(FadeIn(passed), LaggedStart(*(tile.animate.set_stroke(VIOLET, 2.2)
                                              .set_fill(VIOLET, 0.95) for tile in repeats[:35]),
                                            lag_ratio=0.04), run_time=1.25)
        self.at("original direction")
        direction = label("Same direction", 3.02, -2.53, 31)
        self.play(FadeIn(direction), run_time=0.58)
        self.at("average effects shrank")
        baseline, bars, difference = effect_bars()
        self.play(FadeOut(VGroup(project, positive, passed, direction)),
                  FadeOut(original[:97]), FadeOut(repeats), run_time=0.49)
        self.play(Create(baseline), GrowFromEdge(bars[0], DOWN), GrowFromEdge(bars[1], DOWN),
                  FadeIn(label("Average effect", 0, 2.68, 39, bold=True)),
                  FadeIn(label("Original studies", -3.02, -2.65, 32)),
                  FadeIn(label("Repeat studies", 3.02, -2.65, 32)), run_time=0.85)
        self.at("chance inflating")
        self.play(Create(difference), run_time=1.55)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        baseline, bars, difference = effect_bars()
        summary = VGroup(label("Average effect", 0, 2.68, 39, bold=True),
                         label("Original studies", -3.02, -2.65, 32),
                         label("Repeat studies", 3.02, -2.65, 32), baseline, bars, difference)
        self.add(board(), summary)
        self.at("some results do")
        self.play(FadeOut(summary), run_time=0.45)
        stack = VGroup(surface(7.30, 4.32, 0.35, -0.13),
                       surface(7.30, 4.32, 0.18, -0.32),
                       surface(7.30, 4.32, 0.0, -0.50))
        self.play(LaggedStartMap(FadeIn, stack, shift=LEFT * 0.38, lag_ratio=0.29), run_time=1.46)
        self.at("in many labs")
        project = label("Many Labs", 0, 2.64, 41, bold=True)
        scope = schematic()
        aggregate = label("Across samples", 0, 1.10, 32)
        self.play(FadeIn(project), FadeIn(aggregate), FadeIn(scope), run_time=0.84)
        self.at("choices as gains")
        card = surface(3.76, 1.18, 0, 0.02, fill=TEXT, line=TEXT)
        gains = label("Gains", 0, 0.02, 42, BOARD_FILL, bold=True)
        track = Line(point(-2.72, -1.46), point(2.72, -1.46), color=GREY, stroke_width=4)
        choice = Dot(point(-0.98, -1.46), color=VIOLET, radius=0.37)
        self.play(FadeIn(card), FadeIn(gains), Create(track), FadeIn(choice), run_time=0.66)
        self.at("or losses")
        losses = label("Losses", 0, 0.02, 42, BOARD_FILL, bold=True)
        self.play(swap(gains, losses, run_time=0.68))
        self.at("affected decisions")
        self.play(choice.animate.move_to(point(0.98, -1.46)), run_time=1.68)
        self.at("who took part")
        self.play(FadeOut(VGroup(stack, project, scope, aggregate, card, losses, track, choice)),
                  run_time=0.33)
        participants = study_sheet(-3.05, "Original study")
        field = label("Participants", -3.05, 0.52, 34)
        self.play(FadeIn(participants), FadeIn(field, shift=RIGHT * 0.25), run_time=0.9)
        self.at("could detect")
        plan = study_sheet(-3.05, "Dated plan")
        power = label("Power", -3.05, 0.52, 35)
        self.play(FadeOut(VGroup(participants, field), shift=LEFT * 0.21), run_time=0.43)
        self.play(FadeIn(plan), FadeIn(power), run_time=0.64)
        self.at("independent teams")
        self.play(FadeIn(study_sheet(3.05, "Repeat study"), shift=LEFT * 0.60),
                  run_time=1.26)
        self.finish()


class S13End(EndCard):
    LINE = "Trust grows with well-planned tests and independent replications."
