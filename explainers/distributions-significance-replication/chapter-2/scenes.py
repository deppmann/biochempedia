"""When a Result Holds Up — the second chapter of the hallway lesson.

Color map from Chapter 1: gold for old-age words and the original study,
teal for the control group, blue for infrared and safeguards, red for chance
tails and bias, slate for the shared hallway and plotting surface.
"""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from bp_parts import *
from bp_style import EndCard


reference = Path(__file__).resolve().parent.parent / "scenes.py"
spec = spec_from_file_location("hallway_chapter_one", reference)
chapter_one = module_from_spec(spec)
spec.loader.exec_module(chapter_one)

SLATE, FLOOR, RAIL = chapter_one.SLATE, chapter_one.FLOOR, chapter_one.RAIL
pos, label, panel = chapter_one.pos, chapter_one.label, chapter_one.panel
hallway, walk_axis = chapter_one.hallway, chapter_one.walk_axis
stopwatch, beams = chapter_one.stopwatch, chapter_one.beams
timing_chart, timing_bar = chapter_one.timing_chart, chapter_one.timing_bar
ORIGINAL, INFRARED = chapter_one.ORIGINAL, chapter_one.INFRARED
normal, growing_area = chapter_one.normal, chapter_one.growing_area

CHAPTER = "Making Sense of Data: Distributions, Significance and Replication"


def board():
    return panel(-6.15, 6.15, -2.74, 3.08)


def schematic():
    return scope_tag("Schematic", size=28, color=TEXT)


def timing_world():
    return VGroup(hallway(), walk_axis())


def hall_chart_surface():
    return panel(-6.15, 6.15, -2.43, 0.86)


def score_dots(y):
    return chapter_one.title_scores(y)


def chip_at(text, x, y, color=BLUE, size=32):
    return boxed_label(text, color, size=size, pad=0.24).move_to(pos(x, y))


def grow_bar(bar):
    collapsed = bar.copy().stretch(0, 0, about_edge=LEFT)
    return ReplacementTransform(collapsed, bar, rate_func=linear)


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        axis, rows, bars, numbers = timing_chart(ORIGINAL)
        watch, hand = stopwatch()
        question = label("Same hallway slowdown?", -0.85, 1.82, 42)
        self.add(hall_chart_surface(), hallway(), axis, watch, question)

        self.at("Could another team")
        self.play(Rotate(hand, -TAU * 0.85, about_point=hand.get_start()), run_time=1.8)
        self.at("We saw a", lead=1.44)
        self.play(FadeOut(question), FadeIn(rows), run_time=0.43)
        self.play(LaggedStart(*[grow_bar(bar) for bar in bars], lag_ratio=0.2), run_time=0.72)
        self.play(FadeIn(numbers), run_time=0.30)

        self.at("infrared timing", lead=0.22)
        sensor = beams()
        blind = label("Blind infrared timing", -0.25, 1.83, 37, BLUE)
        _, _, ir_bars, ir_numbers = timing_chart(INFRARED)
        self.play(FadeOut(numbers), FadeOut(watch), run_time=0.24)
        reveal = squish_rate_func(smooth, 0, 0.38)
        self.play(FadeIn(blind, rate_func=reveal), FadeIn(sensor, rate_func=reveal),
                  *[ReplacementTransform(old, new) for old, new in zip(bars, ir_bars)],
                  run_time=0.73)
        self.play(FadeIn(ir_numbers), run_time=0.46)
        self.at("repeat", lead=-0.55)
        conclusion = label("No slowdown detected", -0.15, 1.83, 39)
        self.play(swap(blind, conclusion, run_time=0.65))

        self.at("meaning its researchers", lead=0)
        concealed = label("Group hidden from researchers", -0.25, 1.83, 34, BLUE)
        self.play(swap(conclusion, concealed, run_time=0.60))
        walker = Dot(pos(-5.20, 1.34), radius=0.13, color=TEXT)
        path = always_redraw(lambda: panel(-5.20, max(-5.199, walker.get_x()),
                                           1.12, 1.56, BLUE).set_fill(opacity=0.50))
        walker.set_z_index(1)
        self.add(path, walker)
        self.play(walker.animate.move_to(pos(5.16, 1.34)), rate_func=linear, run_time=2.05)
        path.clear_updaters()
        self.at("words about old age", lead=0.08)
        self.play(FadeOut(walker), run_time=0.46)
        self.finish()


class S01Title(TitleCard):
    TITLE = "When a Result Holds Up"
    LESSON = CHAPTER

    def construct(self):
        lesson = label(self.LESSON, 0, 0.30, 29)
        title = T(self.TITLE, 49, TEXT, font=TITLE_FONT).move_to(pos(0, -0.75))
        scores = score_dots(1.45)
        self.add(timing_world(), scores, lesson, title)
        # The marks carry the two score groups along the hallway and the timing scale.
        self.play(*[dot.animate.shift((0.78 if i < 2 else -0.78) * RIGHT) for i, dot in enumerate(scores)],
                  rate_func=linear, run_time=1.93)


def study_card(x, color, name, alternate=False):
    face = panel(x - 1.76, x + 1.76, -1.78, 1.68, FLOOR)
    tab = panel(x - 1.76, x + 1.76, 1.51, 1.68, color)
    if alternate:
        task = VGroup(*[panel(x + dx, x + dx + 0.34, -0.92, -0.92 + h, color)
                        for dx, h in ((-0.75, 0.63), (-0.17, 1.30), (0.41, 0.96))])
    else:
        task = VGroup(*[panel(x - 0.79, x + right, y - 0.095, y + 0.095, color)
                        for y, right in ((0.28, 0.81), (-0.22, 0.42), (-0.72, 0.68))])
    return VGroup(face, tab), task, label(name, x, 0.98, 33, color).set_z_index(2)


def osc_tally(total=100, repeats=False):
    cells = VGroup(*[
        panel(-5.52 + col * 0.53, -5.08 + col * 0.53,
              2.45 - row * 0.49, 2.85 - row * 0.49,
              BLUE if repeats and i < 35 else GOLD if i < total else RAIL)
        for i in range(100) for row, col in (divmod(i, 10),)
    ])
    title = (label("100 studies (2015)", 2.76, 0.88, 43) if total == 100
             else label("97 counted as effects", 2.76, 1.91, 40, GOLD))
    return cells, title


def osc_results():
    heading = label("35 repeats", 2.78, 0.55, 44, BLUE)
    criteria = VGroup(label("Same direction", 2.78, -0.46, 33),
                      M("p < 0.05", 33, BLUE).move_to(pos(2.78, -1.40)))
    return heading, criteria


def journals():
    return VGroup(*[study_sheet(RAIL).move_to(pos(x, -1.18)) for x in (1.20, 2.77, 4.34)])


def equation(terms):
    return VGroup(*[M(text, 43, color) for text, color in terms]).arrange(
        RIGHT, buff=0.12
    ).move_to(pos(0, -3.24))


class S02ReplicationTypes(SpokenScene):
    def construct(self):
        hall, axis, scores = hallway(), walk_axis(), score_dots(1.45)
        scores[0:2].shift(RIGHT * 0.78)
        scores[2:4].shift(LEFT * 0.78)
        surface = board()
        floor, fascia = hall[0], hall[1:]
        self.add(floor, fascia, axis, scores)
        original = study_card(-4.04, GOLD, "Original study")
        direct = study_card(0, TEAL, "Direct\nreplication")
        conceptual = study_card(4.04, BLUE, "Conceptual\nreplication", alternate=True)

        self.at("Repeating a study")
        self.play(FadeOut(fascia), FadeOut(axis), FadeOut(scores), run_time=0.29)
        self.play(ReplacementTransform(floor, surface), run_time=0.65)
        self.play(GrowFromEdge(original[0], UP), Create(original[1]), run_time=1.30)
        self.play(FadeIn(original[2]), run_time=0.56)
        self.at("Direct replications", lead=0.72)
        self.play(TransformFromCopy(original[0], direct[0]), run_time=0.87)
        self.play(TransformFromCopy(original[1], direct[1]), run_time=1.15)
        self.play(FadeIn(direct[2]), run_time=0.64)
        self.at("Conceptual replications", lead=0.65)
        self.play(TransformFromCopy(direct[0], conceptual[0]), run_time=0.80)
        self.play(GrowFromEdge(conceptual[1], DOWN), run_time=1.24)
        self.play(FadeIn(conceptual[2]), run_time=0.56)

        self.at("In 2015")
        self.play(FadeOut(VGroup(*original, *direct, *conceptual)), run_time=0.60)
        cells, title = osc_tally()
        self.play(LaggedStart(*[FadeIn(cells[n:n + 10]) for n in range(0, 100, 10)], lag_ratio=0.45),
                  run_time=2.58, rate_func=linear)
        collaboration = label("Open Science\nCollaboration", 2.76, -0.48, 34, BLUE)
        self.at("tried direct replications", lead=0.25)
        self.play(FadeIn(title), FadeIn(collaboration), run_time=0.92)
        self.at("from three psychology")
        self.play(FadeOut(collaboration), run_time=0.42)
        self.play(LaggedStart(*[GrowFromEdge(book, DOWN) for book in journals()], lag_ratio=0.46),
                  run_time=1.79)
        self.finish()


class S03OscNumbers(SpokenScene):
    def construct(self):
        cells, title = osc_tally()
        counted, count = osc_tally(97)
        books = journals()
        self.add(board(), cells, title, books)
        self.at("They counted 97")
        self.play(*[cell.animate.set_fill(RAIL) for cell in cells[97:]],
                  swap(title, count, run_time=0.95), FadeOut(books, run_time=0.85))
        self.at("originals as showing")
        self.play(LaggedStart(*[cell.animate.set_fill(GOLD, opacity=0.72) for cell in cells[:97]],
                              lag_ratio=0.027), run_time=1.7)

        self.at("A p -value", lead=0.47)
        plot = Plot((-5.55, 5.55, -1.60, 2.25), (-3.5, 3.5), (0, 0.42),
                    xticks=(0,), xlabel="Mean difference", size=28, label_size=30)
        body = plot.curve(normal, color=TEXT, width=7)
        shade = chapter_one.area(plot, normal, TEXT, 0.24)
        scope = schematic()
        self.remove(cells, *cells, count)
        self.add(plot, shade)
        null = label("Chance alone", 0, 2.70, 36)
        self.play(Create(body), FadeIn(scope), run_time=1.71)
        self.play(FadeIn(null), run_time=0.40)
        self.at("gaps at least", lead=0.90)
        observed = 1.82
        marker = Line(plot.pt(observed, 0), plot.pt(observed, 0.169), color=RED, stroke_width=5)
        observed_label = place_label(T("Observed gap", 30, RED), marker, dirs=(RIGHT,), buff=0.22)
        p = ValueTracker(0)
        tails = VGroup(growing_area(plot, normal, RED, 0.94, observed, plot.xr[1], p),
                       growing_area(plot, normal, RED, 0.94, -observed, plot.xr[0], p))
        self.play(Create(marker), FadeIn(observed_label), run_time=0.53)
        self.add(tails)
        tail_name = label("p-value", -3.60, -3.22, 34, RED)
        self.play(p.animate.set_value(1), FadeIn(tail_name), rate_func=linear, run_time=0.75)
        for tail in tails:
            tail.clear_updaters()

        self.at("35 repeats match", lead=0.15)
        self.play(FadeOut(VGroup(plot, body, shade, tails, marker, observed_label, null, scope, tail_name)),
                  run_time=0.49)
        self.add(counted, count)
        heading, criteria = osc_results()
        self.play(FadeIn(heading), LaggedStart(*[cell.animate.set_fill(BLUE) for cell in counted[:35]],
                                             lag_ratio=0.09), run_time=0.89)
        self.at("match direction", lead=0.06)
        self.play(FadeIn(criteria[0]), run_time=0.56)
        self.at("p -value below")
        self.play(FadeIn(criteria[1]), counted[35:97].animate.set_fill(opacity=0.34), run_time=1.12)

        terms = equation((("35", BLUE), ("÷ 97", GOLD), ("≈ 36.1%", TEXT)))
        self.at("35 over 97", lead=0.14)
        self.play(FadeIn(terms[0]), run_time=0.45)
        self.at("over 97 is")
        self.play(FadeIn(terms[1]), counted[35:97].animate.set_fill(opacity=1), run_time=0.72)
        self.at("about 36 .1", lead=0.10)
        self.play(FadeIn(terms[2]), run_time=1.26)
        self.finish()


class S03bOscEffectSizes(SpokenScene):
    def construct(self):
        cells, title = osc_tally(97, repeats=True)
        heading, criteria = osc_results()
        old_eq = equation((("35", BLUE), ("÷ 97", GOLD), ("≈ 36.1%", TEXT)))
        self.add(board(), cells, title, heading, criteria, old_eq)
        plot = Plot((-5.40, 5.14, -2.06, 2.17), (0, 0.5), (0, 1),
                    xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), size=28, color=TEXT)
        plot.axes.remove(plot.axes[1])
        names = [label("Replication mean", -3.50, 1.58, 34, BLUE),
                 label("Original mean", -3.74, -0.04, 34, GOLD)]
        track_y = (0.89, -0.74)
        tracks = VGroup(*[panel(plot.x0, plot.x1, y - 0.32, y + 0.32, FLOOR) for y in track_y])
        kind = label("Effect size (mean correlation)", 0, 2.65, 37)
        self.at("Here effect size")
        self.play(FadeOut(VGroup(cells, title, heading, criteria, old_eq)), FadeIn(plot), run_time=0.78)
        self.play(FadeIn(kind), GrowFromEdge(tracks[0], LEFT), run_time=0.96)
        self.at("strength and direction", lead=0.57)
        self.play(GrowFromEdge(tracks[1], LEFT), run_time=1.08)

        self.at("the repeat's average", lead=0.22)
        self.play(FadeIn(names[0]), tracks[0].animate.set_fill(RAIL), run_time=0.90)
        self.at("the original's average", lead=0.22)
        self.play(FadeIn(names[1]), tracks[0].animate.set_fill(FLOOR),
                  tracks[1].animate.set_fill(RAIL), run_time=0.93)
        terms = equation((("0.197", BLUE), ("÷ 0.403", GOLD), ("≈ ½", TEXT)))
        for i, (cue, value, color) in enumerate((("0 .197", 0.197, BLUE), ("0 .403", 0.403, GOLD))):
            bar = timing_bar(plot, value, track_y[i], color)
            value_label = place_label(M(f"{value:.3f}", 32, color), bar, dirs=(RIGHT,), buff=0.23)
            self.at(cue, lead=0.22)
            self.play(GrowFromEdge(bar, LEFT), tracks[i].animate.set_fill(FLOOR), run_time=0.63)
            self.play(FadeIn(value_label), FadeIn(terms[i]), run_time=0.44)
        self.at("roughly half", lead=0.38)
        self.play(FadeIn(terms[2]), run_time=0.74)
        self.finish()


def many_labs_marks():
    return VGroup(*[
        panel(-5.32 + col * 0.83, -4.65 + col * 0.83,
              0.95 - row * 1.40, 1.94 - row * 1.40, RAIL)
        for i in range(13) for row, col in (divmod(i, 5),)
    ])


class S04ManyLabsAndIdea(SpokenScene):
    def construct(self):
        marks = many_labs_marks()
        title = label("Many Labs 1", -3.09, 2.61, 44)
        effects = label("13 effects", 2.42, 2.59, 34)
        samples = label("across 36 samples", 2.42, 1.97, 34)
        counts = Ledger([("10", "consistent", BLUE), ("1", "weak support", GOLD),
                         ("2", "failed to replicate", RED)], top_left=(0.36, 0.91),
                        row_h=1.16, key_w=0.84, width=5.0, size=36)
        self.add(board(), title)
        self.at("Many labs won")
        self.play(LaggedStart(*[GrowFromEdge(mark, LEFT) for mark in marks], lag_ratio=0.23),
                  run_time=2.77)
        self.at("across 36 samples", lead=0.52)
        self.play(FadeIn(effects), run_time=0.43)
        self.play(FadeIn(samples), run_time=0.79)
        for cue, start, stop, color, idx in (("Ten held up", 0, 10, BLUE, 0),
                                             ("one had weak", 10, 11, GOLD, 1),
                                             ("two failed to repeat", 11, 13, RED, 2)):
            self.at(cue)
            self.play(LaggedStart(*[mark.animate.set_fill(color) for mark in marks[start:stop]], lag_ratio=0.2),
                      counts.reveal(idx), run_time=1.06)
        self.at("independent teams see", lead=0.66)
        text = caption("Independent tests", size=38, color=BLUE, y=-3.24)
        outline = SurroundingRectangle(marks[:10], buff=0.14, color=BLUE, stroke_width=3.5)
        self.play(Create(outline), FadeIn(text), run_time=1.66)
        self.finish()


def study_sheet(color=TEXT):
    page = panel(-0.53, 0.53, -0.62, 0.62, color)
    lines = VGroup(*[panel(-0.29, right, y - 0.026, y + 0.026, SLATE)
                    for y, right in ((0.29, 0.29), (0.08, 0.20), (-0.13, 0.29), (-0.34, 0.11))])
    return VGroup(page, lines)


class S05FileDrawer(SpokenScene):
    def construct(self):
        self.add(board().set_z_index(-2), schematic())
        start = pos(-4.82, 0.44)
        case = study_sheet().move_to(start).set_z_index(1)
        incoming = VGroup(*[study_sheet(GREY).move_to(start + LEFT * dx + UP * dy)
                            for dx, dy in ((0.24, 0.20), (0.12, 0.10))])
        question = label("A failed repeat", -3.77, 2.56, 37)
        case.move_to(start + LEFT * 0.64)
        self.add(case)
        self.at("One failed repeat")
        self.play(case.animate.move_to(start), run_time=1.16)
        self.play(FadeIn(question), run_time=0.72)

        self.at("With no real effect")
        null = label("No real effect", -3.77, 2.56, 37)
        stream = panel(-5.92, -2.47, -1.71, 1.67, FLOOR).set_z_index(-1)
        cutoff = DashedLine(pos(-1.36, -1.08), pos(-1.36, 1.59),
                            color=RED, stroke_width=4, dash_length=0.12)
        cutoff_name = label("Cutoff", -1.36, -1.49, 29, RED)
        self.play(swap(question, null, run_time=0.75), Create(cutoff), FadeIn(incoming),
                  GrowFromEdge(stream, LEFT), run_time=1.07)
        self.play(FadeIn(cutoff_name), run_time=0.39)
        self.at("pass the cutoff", lead=0.48)
        hit = study_sheet(RED).move_to(pos(-0.66, 0.44))
        self.play(case.animate.move_to(pos(-2.10, 0.44)), run_time=1.05)
        self.play(ReplacementTransform(case, hit), run_time=1.10)
        false_positive = label("False positive", 1.21, 2.56, 37, RED)
        self.at("a false positive")
        self.play(FadeIn(false_positive), run_time=0.61)

        shelf = panel(1.35, 5.44, 0.17, 0.36, GOLD)
        shelf_name = label("Published", 3.57, 1.90, 37, GOLD)
        self.at("Journals have often")
        self.play(GrowFromEdge(shelf, LEFT), FadeOut(cutoff_name), FadeOut(cutoff),
                  FadeOut(false_positive), run_time=0.81)
        self.play(FadeIn(shelf_name), run_time=0.59)
        published = hit.copy().move_to(pos(3.57, 0.98))
        published[0].set_fill(GOLD)
        self.play(Transform(hit, published), run_time=1.62)

        drawer = panel(1.35, 5.44, -2.33, -0.67, RAIL).set_z_index(1)
        opening = panel(1.55, 5.24, -1.23, -0.91, BG).set_z_index(2)
        drawer_name = label("Unpublished", 3.42, -1.83, 35).set_z_index(3)
        unpublished = study_sheet(GREY).move_to(pos(-4.82, -0.95))
        self.at("Leaving other studies", lead=0.33)
        self.play(FadeIn(VGroup(drawer, opening, drawer_name)), FadeIn(unpublished), run_time=0.75)
        self.play(unpublished.animate.move_to(pos(2.72, -0.60)), run_time=1.66)
        self.play(unpublished.animate.shift(DOWN * 0.95), run_time=0.87)
        self.remove(unpublished)
        bias = caption("Publication bias", y=-3.22, color=RED, size=41)
        self.at("publication bias", lead=0.32)
        self.play(FadeOut(incoming), FadeIn(bias), shelf.animate.set_fill(GOLD, opacity=0.68), run_time=1.34)
        self.finish()


def eye_icon(x, y):
    left, right = pos(x - 0.39, y), pos(x + 0.39, y)
    return VGroup(ArcBetweenPoints(left, right, angle=-1.16, color=BLUE, stroke_width=4.5),
                  ArcBetweenPoints(left, right, angle=1.16, color=BLUE, stroke_width=4.5),
                  Dot(pos(x, y), radius=0.10, color=BLUE))


def prediction_world():
    batches = VGroup()
    eyes = VGroup()
    for x in (-3.83, 0, 3.83):
        stack = VGroup(*[study_sheet(GREY).scale(1.24).move_to(pos(x + dx, 1.35 + dy))
                         for dx, dy in ((-0.22, 0.22), (-0.11, 0.11), (0, 0))])
        batches.add(stack)
        eyes.add(eye_icon(x, 2.50))
    q = question_card("Does checking more often matter?", ("Fewer chances", "More chances"),
                      y=-0.58, size=41, chip_size=35)
    q.chips.next_to(q.question, DOWN, buff=0.48).set_x(q.question.get_x())
    for choice in q.chips:
        choice[0].set_fill(RAIL, opacity=1)
    return board(), batches, eyes, q


class S06PredictFlexibility(SpokenScene):
    def construct(self):
        surface, batches, eyes, q = prediction_world()
        self.add(surface, schematic())
        self.at("checks after each batch", lead=0.65)
        self.play(GrowFromEdge(batches[0], DOWN), run_time=0.51)
        self.play(Create(eyes[0]), run_time=0.52)
        self.play(GrowFromEdge(batches[1], DOWN), run_time=0.56)
        self.play(FadeOut(eyes[0]), Create(eyes[1]), run_time=0.58)
        self.at("stopping once past")
        self.play(GrowFromEdge(batches[2], DOWN), run_time=0.73)
        self.play(FadeOut(eyes[1]), Create(eyes[2]), run_time=0.60)

        self.at("With no real effect")
        self.play(FadeIn(q.question), run_time=1.04)
        self.at("fewer opportunities", lead=0.22)
        self.play(FadeIn(q.chips[0]), run_time=0.66)
        self.at("or more", lead=0.03)
        self.play(FadeIn(q.chips[1], shift=LEFT * 1.52), rate_func=linear, run_time=1.75)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        surface, batches, eyes, q = prediction_world()
        self.add(surface, batches, eyes[2], q, schematic())
        self.wait(4.5)


def flexibility_plot():
    plot = Plot((-5.08, 5.08, -1.40, 1.95), (0, 4), (0, 1),
                xticks=(1, 2, 3), xlabel="Sequential checks", size=28, label_size=32, color=TEXT)
    cutoff = plot.hline(0.65, color=RED)
    name = label("Significance cutoff", -2.73, 1.17, 30, RED)
    checks = VGroup(*[Dot(plot.pt(i, y), radius=0.18, color=BLUE if i < 3 else RED)
                      for i, y in ((1, 0.25), (2, 0.42), (3, 0.92))])
    return plot, cutoff, name, checks


class S08RevealFlexibility(SpokenScene):
    def construct(self):
        surface, batches, eyes, q = prediction_world()
        q.chips[1][0].set_fill(BLUE, opacity=1).set_stroke(BLUE)
        q.chips[1][1].set_color(BG)
        scope = schematic()
        self.add(surface, batches, eyes[2], q, scope)
        self.at("More.")
        answer = SurroundingRectangle(q.chips[1], buff=0.12, color=BLUE, stroke_width=3)
        self.play(Create(answer), run_time=0.63)

        self.at("Each check gives", lead=0.46)
        self.play(FadeOut(VGroup(batches, eyes[2], q, answer)), run_time=0.28)
        plot, cutoff, cutoff_name, checks = flexibility_plot()
        self.play(FadeIn(plot), Create(cutoff), FadeIn(cutoff_name), run_time=0.32)
        self.play(GrowFromCenter(checks[0]), run_time=0.28)
        traces = VGroup()
        for before, after in zip(checks, checks[1:]):
            trace = Line(before.get_center(), after.get_center(), color=BLUE, stroke_width=5)
            self.play(Create(trace), run_time=0.28)
            self.play(GrowFromCenter(after), run_time=0.26)
            traces.add(trace)
        self.play(checks[-1].animate.scale(1.35), run_time=0.28)

        self.at("Picking the lowest", lead=0.10)
        self.play(FadeOut(VGroup(plot, cutoff, cutoff_name, checks, traces)), run_time=0.35)
        title = label("p-values across outcomes", 0, 2.59, 37)
        lanes = (1.12, 0, -1.12)
        outcome_bars = VGroup(*[panel(-3.49, x, y - 0.25, y + 0.25, BLUE)
                                for x, y in zip((2.85, -0.90, 0.93), lanes)])
        self.play(FadeIn(title), LaggedStart(*[grow_bar(bar) for bar in outcome_bars],
                                             lag_ratio=0.24), run_time=0.65)
        smallest = place_label(T("Lowest p-value", 32, RED), outcome_bars[1], dirs=(RIGHT,), buff=0.25)
        self.play(outcome_bars[1].animate.set_fill(RED), FadeIn(smallest), run_time=0.38)

        self.at("One simulation", lead=0.10)
        self.play(FadeOut(VGroup(title, outcome_bars, smallest, scope)), run_time=0.52)
        sim = label("One simulation", 0, 2.54, 44, BLUE)
        choices = label("Four choices combined", 0, 1.68, 36, BLUE)
        options = VGroup(chip_at("Outcomes", -2.70, 0.40), chip_at("Sample size", 2.70, 0.40),
                         chip_at("Statistical adjustments", -2.70, -1.05),
                         chip_at("Selected conditions", 2.70, -1.05))
        self.play(FadeIn(sim), run_time=0.76)
        self.at("four choices about", lead=0.23)
        self.play(FadeIn(choices), run_time=0.56)
        for cue, option in zip(("about outcomes", "sample size", "statistical adjustments",
                                "selected conditions"), options):
            self.at(cue, lead=0.21)
            self.play(FadeIn(option), run_time=0.89)

        self.at("60 .7 percent", lead=1.10)
        track = panel(-5.1, 5.1, -0.90, 0.14, FLOOR)
        fraction = 0.607
        fill = panel(-5.1, -5.1 + 10.2 * fraction, -0.90, 0.14, RED)
        result = label("60.7% false positives", 0, 0.78, 41, RED)
        self.play(FadeOut(options), FadeIn(track), run_time=0.36)
        self.play(grow_bar(fill), FadeIn(result, rate_func=squish_rate_func(smooth, 0.60, 1)),
                  run_time=0.70)
        self.finish()


class S09WeirdSamples(SpokenScene):
    def construct(self):
        scope = schematic()
        surface = board()
        self.add(surface, scope)
        small = label("Small sample", 0, 2.55, 43)
        score_plot = Plot((-5.17, 5.17, -1.73, 2.10), (0, 10), (0, 1),
                          xlabel="Score", label_size=31, color=TEXT)
        score_plot.axes.remove(score_plot.axes[1])
        fixed = (2.3, 3.3, 4.5, 5.3)
        score = ValueTracker(5.9)
        dots = VGroup(*[Dot(score_plot.pt(x, 0.40), radius=0.21, color=BLUE) for x in fixed])
        moving = score_plot.dot(score.get_value, lambda: 0.40, color=GOLD, ring=GOLD, radius=0.21)

        def mean():
            return (sum(fixed) + score.get_value()) / (len(fixed) + 1)

        marker = always_redraw(lambda: Line(score_plot.pt(mean(), 0.02), score_plot.pt(mean(), 0.29),
                                             color=TEXT, stroke_width=7))
        avg = label("Mean", 0, -1.02, 33)
        avg.add_updater(lambda text: text.set_x(score_plot.pt(mean(), 0)[0] + 1.0))
        self.at("Small groups give")
        self.play(FadeIn(small), FadeIn(score_plot), run_time=0.52)
        self.play(LaggedStart(*[GrowFromCenter(p) for p in dots], lag_ratio=0.22),
                  GrowFromCenter(moving), run_time=0.87)
        self.play(FadeIn(marker), FadeIn(avg), run_time=0.52)
        self.at("each person counts", lead=0.68)
        self.play(score.animate.set_value(9.35), rate_func=linear, run_time=2.68)
        moving.clear_updaters()
        marker.clear_updaters()
        avg.clear_updaters()

        self.at("Narrow samples limit")
        narrow = label("Narrow sample", 0, 2.55, 43)
        envelope = panel(score_plot.pt(1.55, 0)[0], score_plot.pt(6.0, 0)[0],
                         -0.72, 0.46, FLOOR)
        envelope.set_z_index(-1)
        surface.set_z_index(-2)
        self.play(swap(small, narrow, run_time=0.81), FadeOut(avg), FadeOut(marker), run_time=0.81)
        self.play(GrowFromEdge(envelope, LEFT), run_time=1.32)
        self.play(moving.animate.set_opacity(0.24), run_time=0.77)

        self.at("a survey of top", lead=0.16)
        percent = Plot((-5.18, 5.18, -2.09, 2.12), (0, 100), (0, 1),
                       xticks=[(i, f"{i}%") for i in range(0, 101, 25)], size=28, color=TEXT)
        percent.axes.remove(percent.axes[1])
        lanes = (0.97, -0.71)
        tracks = VGroup(*[panel(percent.x0, percent.x1, y - 0.40, y + 0.40, FLOOR) for y in lanes])
        heading = label("Western industrialized nations", 0, 2.59, 39)
        self.play(FadeOut(VGroup(narrow, score_plot, moving, envelope, dots, scope)), run_time=0.50)
        self.play(FadeIn(percent), FadeIn(heading), run_time=0.55)
        self.play(LaggedStart(*[grow_bar(track) for track in tracks], lag_ratio=0.23),
                  run_time=0.90)

        self.at("96 % of", lead=0.75)
        first = timing_bar(percent, 96, lanes[0], BLUE).stretch_to_fit_height(0.80)
        first_name = label("96% of study participants", -2.63, 1.74, 34, BLUE)
        self.play(FadeIn(first_name), grow_bar(first), run_time=0.80)
        self.at("Western industrialized nations")
        bar_height = 0.80
        study_outline = SurroundingRectangle(first, buff=0.07, stroke_color=BLUE, stroke_width=4)
        highlighted_blue = interpolate_color(ManimColor(BLUE), ManimColor(TEXT), 0.49)
        self.play(Create(study_outline), first.animate.set_fill(highlighted_blue), run_time=1.03)
        self.at("Those nations then")
        world_name = label("12% of world then", -3.05, 0.07, 34, GOLD)
        second = timing_bar(percent, 12, lanes[1], GOLD).stretch_to_fit_height(bar_height)
        self.play(FadeOut(study_outline), first.animate.set_fill(BLUE),
                  tracks[1].animate.set_fill(RAIL), run_time=1.10)
        self.at("12 % of", lead=0.70)
        self.play(FadeIn(world_name), grow_bar(second), run_time=0.70)
        self.finish()


def person(x, y, color, walking=False):
    center = pos(x, y)

    def limb(a, b):
        return Line(center + pos(*a), center + pos(*b), color=color, stroke_width=7)

    legs = ((-0.19, -0.35), (0.23, -0.34)) if walking else ((-0.13, -0.35), (0.13, -0.35))
    return VGroup(Dot(center + UP * 0.38, radius=0.115, color=color),
                  limb((0, 0.24), (0, -0.10)),
                  limb((-0.16, 0.05), (0.16, 0.10)),
                  limb((0, -0.09), legs[0]), limb((0, -0.09), legs[1]))


def speech_cue(x, y):
    voice = RoundedRectangle(width=0.84, height=0.49, corner_radius=0.15,
                             stroke_width=0, fill_color=RED, fill_opacity=1).move_to(pos(x, y))
    tail = Polygon(pos(x - 0.19, y - 0.19), pos(x - 0.21, y - 0.38), pos(x + 0.01, y - 0.18),
                   stroke_width=0, fill_color=RED, fill_opacity=1)
    dots = VGroup(*[Dot(pos(x + offset, y), color=BG, radius=0.046) for offset in (-0.19, 0, 0.19)])
    return VGroup(tail, voice, dots)


class S10Expectancy(SpokenScene):
    def construct(self):
        hall, surface = hallway(), hall_chart_surface()
        self.add(hall, surface, schematic())
        walker = person(-3.49, 1.63, TEXT, walking=True)
        researcher = person(-4.85, 1.63, BLUE)
        start_box = panel(-5.64, -0.45, -2.11, 0.52, FLOOR)
        finish_box = panel(0.45, 5.64, -2.11, 0.52, FLOOR)
        researcher_name = label("Researcher", -3.05, -0.15, 35)
        groups = VGroup(*[Square(side_length=0.54, stroke_width=0, fill_color=col, fill_opacity=1)
                          .move_to(pos(x, -1.04)) for x, col in ((-3.47, GOLD), (-2.63, TEAL))])
        group_known = label("Group known", -3.05, -1.68, 32)
        self.at("Researchers' expectations")
        self.play(GrowFromEdge(start_box, UP), FadeIn(researcher), run_time=0.90)
        self.play(FadeIn(researcher_name), run_time=0.68)
        self.at("Knowing the group", lead=0.55)
        self.play(FadeIn(walker), GrowFromCenter(groups), start_box.animate.set_fill(RAIL),
                  run_time=0.94)
        self.play(FadeIn(group_known), run_time=0.62)
        tone = speech_cue(-4.24, 2.26).scale(0.72).move_to(pos(-4.24, 2.26))
        speech = speech_cue(-3.05, -0.76).scale(1.63).move_to(pos(-3.05, -0.81))
        self.at("change tone", lead=0.31)
        self.play(FadeOut(VGroup(groups, group_known, researcher_name)), run_time=0.36)
        self.play(GrowFromCenter(tone), GrowFromCenter(speech), start_box.animate.set_fill(FLOOR),
                  run_time=0.64)

        self.at("or stopwatch timing", lead=0.20)
        watch, hand = stopwatch()
        watch.set_color(RED).move_to(pos(5.08, 1.71))
        watch[0].set_fill(BG)
        large_watch = watch.copy().scale(1.55).move_to(pos(3.07, -0.78))
        large_hand = large_watch[3]
        self.play(FadeOut(tone), run_time=0.27)
        self.play(FadeIn(watch), GrowFromEdge(finish_box, UP), FadeIn(large_watch),
                  walker.animate.shift(RIGHT * 7.21), researcher.animate.shift(RIGHT * 7.43),
                  rate_func=linear, run_time=1.55)
        self.play(Rotate(hand, -TAU * 0.57, about_point=hand.get_start()),
                  Rotate(large_hand, -TAU * 0.57, about_point=large_hand.get_start()), run_time=0.82)

        behavior = chip_at("Behavior", -3.05, -0.51, RED, size=35)
        measurement = chip_at("Measurement", 3.07, -0.51, RED, size=35)
        self.at("sway behavior", lead=0.08)
        self.play(FadeOut(speech), FadeOut(start_box), run_time=0.39)
        self.play(FadeIn(behavior), run_time=0.58)
        self.at("or measurements", lead=0.12)
        self.play(FadeOut(large_watch), FadeOut(finish_box), run_time=0.38)
        self.play(FadeIn(measurement), run_time=0.64)
        self.at("expected result")
        linking = Line(behavior.get_right() + RIGHT * 0.28, measurement.get_left() + LEFT * 0.28,
                       color=RED, stroke_width=4)
        self.play(GrowFromCenter(linking), run_time=0.77)
        result = label("Experimenter expectancy", 0, -1.76, 41, RED)
        self.at("experimenter expectancy", lead=0.45)
        self.play(FadeIn(result), run_time=1.20)
        self.finish()


def safeguards_documents():
    spread = TwoPanel("Day 1 · Public plan", "Day 2 · Data collection", colors=(BLUE, TEXT),
                      top=2.70, bottom=-2.43, width=11.05, size=33)
    for frame in (spread.left_frame, spread.right_frame):
        frame.set_fill(FLOOR, opacity=1)
    left_sheet = study_sheet(BLUE).scale(1.72).move_to(pos(-2.88, 0.30))
    right_sheet = study_sheet(TEXT).scale(1.72).move_to(pos(2.88, 0.30))
    return spread, left_sheet, right_sheet


def summary_plot():
    plot = Plot((-5.27, 5.27, -1.83, 2.06), (-1, 1), (0, 4),
                xlabel="Effect size", label_size=32, color=TEXT)
    plot.axes.remove(plot.axes[1])
    estimates = (-0.60, 0.22, 0.55)
    mean = sum(estimates) / len(estimates)
    dots = VGroup(*[Dot(plot.pt(x, y), radius=0.16, color=BLUE)
                    for x, y in zip(estimates, (3.0, 2.2, 1.4))])
    lanes = VGroup(*[panel(plot.x0 + 0.08, plot.x1 - 0.08, y - 0.24, y + 0.24, FLOOR)
                     for y in (dot.get_y() for dot in dots)])
    summary = Square(side_length=0.36, stroke_width=0, fill_color=BLUE, fill_opacity=1)
    summary.rotate(PI / 4).move_to(plot.pt(mean, 0.62))
    summary_lane = panel(plot.x0 + 0.08, plot.x1 - 0.08, summary.get_y() - 0.24,
                         summary.get_y() + 0.24, BLUE).set_fill(opacity=0.25)
    return plot, lanes, dots, summary_lane, summary


class S11SafeguardsHandoff(SpokenScene):
    def construct(self):
        frame, plan, data = safeguards_documents()
        scope = schematic()
        self.add(board(), scope)
        prereg = label("Preregistration", 0, 3.37, 37, BLUE)
        self.at("Preregistration records")
        self.play(FadeIn(frame.left_frame), GrowFromEdge(plan, UP), run_time=1.03)
        self.play(FadeIn(prereg), FadeIn(frame.left_head), run_time=0.71)
        self.at("before anyone sees", lead=0.26)
        self.play(FadeIn(frame.right_frame), GrowFromEdge(data, UP), run_time=1.18)
        self.play(FadeIn(frame.right_head), run_time=0.67)

        self.at("The public plan", lead=0.30)
        report = label("Published report", 2.87, frame.right_head.get_y(), 34)
        baseline = label("Planned analysis", -2.87, -1.53, 31, BLUE)
        changed = label("Changed analysis", 2.87, -1.53, 31, RED)
        self.play(swap(frame.right_head, report, run_time=0.50), FadeIn(baseline), run_time=0.50)
        line = data[1][1]
        changed_panel = interpolate_color(ManimColor(BG), ManimColor(RED), 0.20)
        self.play(line.animate.set_fill(RED).stretch_to_fit_width(1.40),
                  frame.right_frame.animate.set_fill(changed_panel),
                  FadeIn(changed), run_time=0.70)

        self.at("Automated timing removes", lead=0.15)
        hall = hallway()
        watch, _ = stopwatch()
        self.play(FadeOut(VGroup(frame.left_frame, frame.right_frame, frame.left_head, report, plan,
                                 data, prereg, baseline, changed)), run_time=0.46)
        self.play(FadeIn(hall), FadeIn(watch), run_time=0.55)
        sensor = beams()
        auto = label("Automated timing", -0.28, 1.83, 37, BLUE)
        self.play(FadeOut(watch), LaggedStart(*[FadeIn(pair) for pair in sensor], lag_ratio=0.40),
                  run_time=0.83)
        self.play(FadeIn(auto), run_time=0.42)
        walker = Dot(pos(-5.12, 1.35), radius=0.13, color=TEXT)
        self.play(FadeIn(walker), run_time=0.17)
        self.play(walker.animate.move_to(pos(5.12, 1.35)), rate_func=linear, run_time=1.43)

        self.at("Met analysis combines", lead=0.39)
        plot, lanes, dots, summary_lane, combined = summary_plot()
        title = label("Meta-analysis", 0, 2.63, 41, BLUE)
        combined_name = place_label(T("Summary estimate", 30, BLUE), combined,
                                    dirs=(RIGHT,), buff=0.34)
        self.play(FadeOut(VGroup(hall, sensor, auto, walker)), run_time=0.45)
        self.play(FadeIn(plot), FadeIn(title), run_time=0.58)
        self.play(LaggedStart(*[AnimationGroup(GrowFromEdge(lane, LEFT), GrowFromCenter(dot))
                                for lane, dot in zip(lanes, dots)], lag_ratio=0.52), run_time=1.50)
        self.at("into one estimate", lead=0.22)
        merging = [combined.copy() for dot in dots]
        self.add(summary_lane)
        summary_lane.set_fill(opacity=0)
        self.play(LaggedStart(*[TransformFromCopy(dot, target, path_arc=0.16)
                                for dot, target in zip(dots, merging)], lag_ratio=0.16),
                  summary_lane.animate.set_fill(opacity=0.28), run_time=1.24)
        # The flying copies merge. The three study estimates stay where they were.
        self.remove(*merging)
        self.add(combined)
        self.play(FadeIn(combined_name), run_time=0.65)
        self.at("Bias can still", lead=0.50)
        self.play(dots[-1].animate.set_color(RED),
                  lanes[-1].animate.set_fill(interpolate_color(ManimColor(FLOOR), ManimColor(RED), 0.35)),
                  run_time=0.35)
        start, end = dots[-1].get_center(), combined.get_center()
        travel = Dot(start, radius=0.15, color=RED)
        arc = CubicBezier(start, start + LEFT * 0.95 + UP * 0.06, end + UP * 0.86, end)
        self.add(travel)
        self.play(MoveAlongPath(travel, arc), rate_func=linear, run_time=0.50)
        self.remove(travel)
        self.play(combined.animate.set_fill(RED), combined_name.animate.set_color(RED),
                  summary_lane.animate.set_fill(RED, opacity=0.22), run_time=0.40)
        self.finish()


class S11bHallwayReturn(SpokenScene):
    def construct(self):
        hall = hallway()
        surface = hall_chart_surface()
        self.add(hall, surface)
        heading = label("Hallway timing table", -0.35, 1.81, 42)
        rows = (("Stopwatch", GOLD), ("Blind infrared", BLUE), ("Slow expectation", RED),
                ("Fast expectation", RED))
        ledger = Ledger([(name, "—", color) for name, color in rows], top_left=(-5.43, 0.33),
                        row_h=0.77, key_w=4.1, width=10.8, size=33)
        for row in ledger.rows:
            row.remove(row[1])
        rules = VGroup(*[Line(pos(-5.65, y), pos(5.65, y), color=RAIL, stroke_width=2.5)
                         for y in (0.73, -0.06, -0.83, -1.60, -2.37)])
        divider = Line(pos(-0.89, 0.72), pos(-0.89, -2.36), color=RAIL, stroke_width=2.5)
        bands = [panel(-5.65, 5.65, lower.get_y() + 0.02, upper.get_y() - 0.02, FLOOR)
                 for upper, lower in zip(rules, rules[1:])]

        self.at("One result is")
        self.play(FadeIn(heading), Create(rules[0]), run_time=0.84)
        self.play(GrowFromEdge(bands[0], LEFT), ledger.reveal(0), Create(rules[1]), run_time=1.02)
        self.at("See what other", lead=0.33)
        self.play(GrowFromEdge(bands[1], LEFT), ledger.reveal(1), Create(rules[2]), run_time=1.27)
        self.at("hallway timing table", lead=0.86)
        self.play(GrowFromEdge(bands[2], LEFT), ledger.reveal(2), Create(rules[3]), run_time=1.16)
        self.play(GrowFromEdge(bands[3], LEFT), ledger.reveal(3), Create(rules[4]), run_time=0.99)
        self.at("compare the studies", lead=0.15)
        self.play(Create(divider), run_time=1.02)
        self.finish()


class S12End(EndCard):
    LINE = "Independent replication shows which findings hold up."
