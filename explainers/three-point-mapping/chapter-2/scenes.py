"""Do Crossovers Act Independently? — Three-point mapping, chapter 2.

BLUE and GOLD identify the parental chromosomes, GREEN the middle marker C,
RED crossover events and double-crossover counts, GREY secondary structure,
and TEXT neutral labels. The same schematic bars and rulers carry across scenes.
"""
from pathlib import Path
from runpy import run_path

from bp_parts import *


# Keep the allele blocks and crossover glyphs from Chapter 1.
chapter_one = run_path(str(Path(__file__).resolve().parents[1] / "scenes.py"))
marker_block = chapter_one["marker_block"]
crossover_mark = chapter_one["crossover_mark"]

HOOK = "As often as independence predicts?"
PREDICT = "Positive or negative interference?"
LOCATION = "Where along the DNA do crossovers fall?"
SHORT = 1.17
EXPECTED = 2.05
EXCESS = 2.62
NEAR = 2.06
BASE = -2.77
BAR_WIDTH = 2.75
BAR_X = (-2.15, 2.15)
GENETIC_Y, DNA_Y = 1.58, -1.54
DNA_TICKS = (-5.7, -2.85, 0, 2.85, 5.7)
GENETIC_TICKS = (-5.7, -3.85, -2.20, 2.45, 5.7)
FEMALE_TICKS = (-5.7, -4.30, -2.1, 2.90, 5.7)
MALE_TICKS = (-5.7, -2.75, 0.35, 1.70, 5.7)
SUPPRESSED_TICKS = (-5.7, -2.45, 0.85, 3.80, 5.7)
SPARKS = (-4.3, -1.6, 0.40, 0.83, 1.26, 1.69, 3.75)


def label(words, x, y, size=32, color=TEXT):
    return T(words, size, color).move_to([x, y, 0])


def schematic():
    return scope_tag("schematic", size=28, color=TEXT)


def question(words, y, color=GOLD, size=39):
    return question_card(words, y=y, color=color, size=size, max_w=11.6).question.set_x(0)


def chromosome(rows=(2.83, 1.08), spread=1.0):
    """Two parental ribbons with Chapter 1's A–C–B marker blocks and red crosses."""
    xs = [-4.8 * spread, 0, 4.8 * spread]
    left, right = -5.7 * spread, 5.7 * spread
    ribbons, marks = VGroup(), VGroup()
    for color, y in zip((BLUE, GOLD), rows):
        blocks = VGroup(*(marker_block(letter, color, x, y, middle=i == 1)
                          for i, (letter, x) in enumerate(zip("ACB", xs))))
        for block in blocks:
            block[1].set_z_index(2)
        starts = [left, *(b.get_right()[0] + 0.035 for b in blocks)]
        ends = [*(b.get_left()[0] - 0.035 for b in blocks), right]
        segments = VGroup(*(
            Rectangle(width=b - a, height=0.94, stroke_width=0, fill_color=color, fill_opacity=0.55)
            .move_to([(a + b) / 2, y, 0]) for a, b in zip(starts, ends)
        ))
        ribbons.add(VGroup(segments, blocks))
        marks.add(blocks[1][0])
    crosses = VGroup(*(crossover_mark(x * spread).stretch_to_fit_height(0.53)
                       .move_to([x * spread, sum(rows) / 2, 0]) for x in (-2.4, 2.4)))
    world = VGroup(ribbons, crosses)
    world.ribbons, world.middle, world.crosses = ribbons, marks, crosses
    return world


def interval_segments(chrom, index):
    return VGroup(*(row[0][index] for row in chrom.ribbons))


def bar(x, height, solid=False, width=BAR_WIDTH, base=BASE):
    """A fixed-baseline bar. Solid red always means observed doubles."""
    height = max(height, 0.024)
    return RoundedRectangle(
        width=width, height=height, corner_radius=min(0.10, height / 3),
        stroke_color=RED, stroke_width=3.5 if solid else 5,
        fill_color=RED, fill_opacity=0.84 if solid else 0,
    ).move_to([x, base + height / 2, 0])


def bars(height=SHORT, observed_words="observed doubles"):
    expected = bar(BAR_X[0], EXPECTED)
    observed = bar(BAR_X[1], height, solid=True)
    names = VGroup(label("expected doubles", BAR_X[0], -3.13, 30),
                   label(observed_words, BAR_X[1], -3.13, 30))
    world = VGroup(expected, observed, names)
    world.expected, world.observed, world.names = expected, observed, names
    return world


def predict_frame():
    return chromosome(), bars(), question(PREDICT, 0.08), schematic()


def event_tile():
    return RoundedRectangle(width=0.66, height=0.66, corner_radius=0.12,
                            stroke_color=RED, stroke_width=3, fill_color=RED, fill_opacity=0.75)


def double_beads():
    pair = VGroup(Dot(radius=0.095, color=RED), Dot(radius=0.095, color=RED)).arrange(RIGHT, buff=0.07)
    return VGroup(*(pair.copy() for _ in range(6))).arrange_in_grid(3, 2, buff=(0.53, 0.26))


def interval_brackets(spread):
    return VGroup(*(
        BraceBetweenPoints([(x - 0.82) * spread, 0.42, 0], [(x + 0.82) * spread, 0.42, 0],
                           direction=DOWN, color=GREEN, sharpness=1)
        for x in (-2.4, 2.4)
    ))


def ratio_world(value):
    """The observed share and its complement are both driven by one tracker."""
    w = 4.75
    left, right = -3.2, 3.2
    expected = bar(left, 0.68, width=w, base=-1.48)
    observed = always_redraw(
        lambda: bar(0, 0.68, solid=True, width=w * value.get_value(), base=0.20)
        .align_to(expected, LEFT)
    )
    fraction = Line([left - 2.55, -0.27, 0], [left + 2.55, -0.27, 0], color=TEXT, stroke_width=5)
    names = VGroup(label("observed doubles", left, 1.28, 30),
                   label("expected doubles", left, -1.88, 30))
    track = RoundedRectangle(width=w, height=1.36, corner_radius=0.12,
                             stroke_color=GREEN, stroke_width=4).move_to([right, -0.27, 0])
    fill = always_redraw(lambda: RoundedRectangle(
        width=(w - 0.24) * (1 - value.get_value()), height=1.12, corner_radius=0.08,
        stroke_width=0, fill_color=GREEN, fill_opacity=0.84,
    ).move_to(track).align_to(track, LEFT).shift(RIGHT * 0.12))
    headings = VGroup(label("Coincidence", left, 2.49, 46), label("Interference", right, 2.49, 46))
    formula = label("1 − coincidence", right, 1.28, 33, GREEN)
    brace = BraceBetweenPoints([-5.62, -2.35, 0], [5.62, -2.35, 0], direction=DOWN,
                               color=GREY, sharpness=1)
    return expected, observed, fraction, names, track, fill, headings, formula, brace


def ruler(y, ticks, color):
    """A broad ruler, with a fixed boundary and one visible segment per interval."""
    bands = VGroup()
    for i, (left, right) in enumerate(zip(ticks, ticks[1:])):
        bands.add(Rectangle(width=right - left - 0.06, height=0.92, stroke_width=0,
                            fill_color=color, fill_opacity=(0.39, 0.69, 0.41, 0.69)[i])
                  .move_to([(left + right) / 2, y, 0]))
    marks = VGroup(*(Line([x, y - 0.46, 0], [x, y + 0.46, 0], color=color, stroke_width=5)
                     for x in ticks))
    return VGroup(bands, marks)


def ruler_brackets(ticks, y, direction, color):
    return VGroup(*(BraceBetweenPoints([a + 0.08, y, 0], [b - 0.08, y, 0], direction=direction,
                                       color=color, sharpness=0.8) for a, b in zip(ticks, ticks[1:])))


def rulers(genetic_ticks=GENETIC_TICKS):
    return ruler(GENETIC_Y, genetic_ticks, BLUE), ruler(DNA_Y, DNA_TICKS, GREY)


def ruler_labels():
    return (label("Genetic map: crossover frequency", 0, 3.06, 36),
            label("DNA sequence: physical length", 0, -3.15, 35))


def ruler_comparison():
    return (ruler_brackets(GENETIC_TICKS, 2.14, UP, BLUE),
            ruler_brackets(DNA_TICKS, -2.09, DOWN, GREY))


def spark(x, y):
    return VGroup(Line(UL * 0.115, DR * 0.115, color=RED, stroke_width=6),
                  Line(DL * 0.115, UR * 0.115, color=RED, stroke_width=6)).move_to([x, y, 0])


def sparks():
    return VGroup(*(spark(x, -0.12 + 0.05 * (i % 2)) for i, x in enumerate(SPARKS)))


def hotspot():
    return label("hotspot", 1.1, 0.55, 31, RED)


def hotspot_scope():
    species = boxed_label("humans and mice", size=31, pad=0.14, fill_opacity=0.10)
    species.move_to([-3.68, 0.67, 0])
    hotspot_band = Rectangle(width=1.8, height=0.92, stroke_width=0, fill_color=GREY,
                             fill_opacity=0.70).move_to([1.07, DNA_Y, 0])
    hotspot_brace = Brace(hotspot_band, direction=UP, buff=0.10, color=RED, sharpness=1)
    hotspot_brace.set_z_index(2)
    enriched = VGroup(spark(0.62, -0.52), spark(1.48, -0.52))
    return species, hotspot_brace, hotspot_band, enriched


def map_spark_positions(genetic_ticks):
    """Sample crossover counts from genetic interval widths on the fixed DNA ruler."""
    offsets = (0, -0.54, 0.54, 1.08)
    positions = set()
    for left, right, dna_left, dna_right in zip(genetic_ticks, genetic_ticks[1:], DNA_TICKS, DNA_TICKS[1:]):
        count = round(0.75 * (right - left))
        center = (dna_left + dna_right) / 2
        positions.update(center + offset for offset in offsets[:count])
    return positions


def suppressed_band(ticks):
    left, right = ticks[-2:]
    return Rectangle(width=right - left - 0.06, height=0.92, stroke_width=0,
                     fill_color=BG, fill_opacity=0.68).move_to([(left + right) / 2, GENETIC_Y, 0])


def handoff():
    q = question("What chooses the positions?", -3.0, color=TEXT, size=35)
    arrow = Arrow([0, -3.30, 0], [0, -3.68, 0], buff=0, stroke_width=5, color=GREY)
    return q, arrow


def sample_tray():
    tray = RoundedRectangle(width=6.4, height=2.22, corner_radius=0.14,
                            stroke_color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=0.17)
    tray.move_to([2.25, 1.49, 0])
    cells = VGroup(*(RoundedRectangle(width=0.71, height=0.49, corner_radius=0.09,
                                     stroke_color=BLUE, stroke_width=2.5,
                                     fill_color=BLUE, fill_opacity=0.60) for _ in range(18)))
    cells.arrange_in_grid(3, 6, buff=(0.25, 0.13)).move_to(tray)
    checks = Ledger([("✓  Survival", "", GREEN), ("✓  Scoring", "", GREEN)],
                    top_left=(-5.35, 1.98), row_h=0.85, key_w=3.55, width=4.6, size=34)
    return tray, cells, checks


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        chrom = chromosome(rows=(1.91, -1.94))
        q = question(HOOK, 3.10, color=TEXT)
        self.add(chrom.ribbons, schematic())
        self.at("middle marker")
        self.play(Indicate(chrom.middle, color=GREEN, scale_factor=1.08), run_time=1.05)
        self.at("double crossovers")
        self.play(LaggedStart(*(Create(c) for c in chrom.crosses), lag_ratio=0.5), run_time=1.60)
        self.at("Do those doubles")
        self.play(FadeIn(q), run_time=0.95)
        self.at("independent intervals")
        self.play(LaggedStart(*(interval_segments(chrom, i).animate(rate_func=there_and_back)
                               .set_fill(opacity=0.98) for i in (1, 2)), lag_ratio=0.55), run_time=2.45)
        self.at("same blue and gold")
        self.play(LaggedStart(*(r[0].animate(rate_func=there_and_back).set_fill(opacity=0.96)
                               for r in chrom.ribbons), lag_ratio=0.5), run_time=1.92)
        self.at("green middle marker")
        self.play(Indicate(chrom.middle, color=GREEN, scale_factor=1.06), run_time=0.93)
        self.at("red crossover points")
        self.play(Indicate(chrom.crosses, color=RED, scale_factor=1.10), run_time=1.1)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Three-Point Crosses: Gene Order and Double Crossovers"
    TITLE = "Do Crossovers Act Independently?"

    def construct(self):
        chrom = chromosome(rows=(1.91, -1.94))
        q = question(HOOK, 3.10, color=TEXT)
        title = fit_text(self.TITLE, max_w=11.7, size=52, font=TITLE_FONT).move_to([0, 3.10, 0])
        self.add(chrom, q, schematic())
        self.play(swap(q, title, run_time=0.85), run_time=0.85)
        self.play(Indicate(chrom.crosses, color=RED, scale_factor=1.10),
                  Indicate(chrom.middle, color=GREEN, scale_factor=1.05), run_time=0.65)
        self.wait(0.50)


class S02Independence(SpokenScene):
    def construct(self):
        chrom = chromosome(rows=(1.91, -1.94))
        title = fit_text(S01Title.TITLE, max_w=11.7, size=52, font=TITLE_FONT).move_to([0, 3.10, 0])
        self.add(chrom, title, schematic())
        self.at("Treat a crossover")
        self.play(FadeOut(title), run_time=0.32)
        self.play(Transform(chrom, chromosome()), run_time=0.65)
        tiles = VGroup(*(event_tile().move_to([x, -0.1, 0]) for x in (-2.4, 2.4)))
        self.at("each interval")
        self.play(LaggedStart(*(FadeIn(t, shift=DOWN * 1.05) for t in tiles), lag_ratio=0.56), run_time=1.85)
        multiply = label("×", 0, -0.10, 62)
        self.at("Under independence")
        self.play(FadeIn(multiply), run_time=0.6)
        self.at("multiply the two")
        self.play(tiles[0].animate.set_x(-0.72), tiles[1].animate.set_x(0.72), run_time=1.7)
        beads = double_beads().move_to([0, -1.25, 0])
        self.at("predict double crossovers")
        self.play(FadeOut(multiply), run_time=0.32)
        self.play(ReplacementTransform(tiles, beads), run_time=1.22)
        pair = bars()
        self.at("The product fills")
        self.play(Create(pair.expected), beads.animate.move_to(pair.expected), run_time=1.22)
        self.play(FadeIn(pair.names[0]), run_time=0.65)
        self.finish()


class S03Predict(SpokenScene):
    def construct(self):
        chrom, pair, q, tag = predict_frame()
        beads = double_beads().move_to(pair.expected)
        self.add(chrom, pair.expected, pair.names[0], beads, tag)
        self.at("compare an observed bar")
        self.play(FadeOut(beads), GrowFromEdge(pair.observed, DOWN), run_time=1.35)
        self.at("from the offspring")
        self.play(FadeIn(pair.names[1]), run_time=0.55)
        self.at("Suppose the observed")
        self.play(pair.observed.animate(rate_func=there_and_back).set_fill(color="#FFB5AC", opacity=1),
                  run_time=2.3)
        self.at("Does that mean")
        self.play(FadeIn(q), run_time=1.10)
        self.at("or negative interference")
        self.play(ShowPassingFlash(pair.expected.copy().set_stroke(width=16), time_width=0.55),
                  pair.observed.animate.set_fill(opacity=0.22), run_time=2.38)
        self.play(pair.observed.animate(rate_func=linear).set_fill(opacity=0.84), run_time=0.27)
        self.finish()


class S04PredictPause(NarratedScene):
    def construct(self):
        self.add(*predict_frame())
        self.wait(4.5)


class S05Positive(SpokenScene):
    def construct(self):
        chrom, pair, q, tag = predict_frame()
        self.add(chrom, pair, q, tag)
        self.at("Fewer doubles")
        self.play(pair.observed.animate(rate_func=linear).set_fill(color="#FFB5AC", opacity=1), run_time=0.20)
        self.play(pair.observed.animate.set_fill(color=RED, opacity=0.84), run_time=1.30)
        answer = label("positive interference", 0, 0.08, 40, GREEN)
        self.at("That is positive")
        self.play(swap(q, answer, run_time=1.1))
        self.at("crossover in one")
        self.play(Indicate(chrom.crosses[0], color="#FF9C93", scale_factor=1.20),
                  interval_segments(chrom, 1).animate(rate_func=there_and_back).set_fill(opacity=1),
                  run_time=2.25)
        arrow = Arrow([3.15, 2.24, 0], [3.15, 1.66, 0], buff=0, color=GREEN,
                      stroke_width=6).set_opacity(0.7)
        fewer = place_label(T("fewer nearby", 29, TEXT), arrow, dirs=(RIGHT,), buff=0.17)
        self.at("fewer in its neighbor")
        self.play(GrowArrow(arrow),
                  interval_segments(chrom, 2).animate(rate_func=there_and_back).set_fill(opacity=0.16),
                  run_time=1.55)
        self.play(FadeIn(fewer), run_time=0.55)
        note = caption("association, not mechanism", y=-3.54, size=28).set_x(0)
        self.at("picture shows association")
        self.play(FadeIn(note), pair.observed.animate(rate_func=there_and_back).set_fill(opacity=0.24),
                  run_time=2.0)
        self.finish()


class S06Measures(SpokenScene):
    def construct(self):
        chrom, pair, _, tag = predict_frame()
        self.add(chrom, pair, tag)
        share = ValueTracker(SHORT / EXPECTED)
        expected, observed, fraction, names, track, fill, heads, formula, brace = ratio_world(share)
        self.at("The coefficient of coincidence")
        self.play(FadeOut(chrom), FadeOut(pair.names), run_time=0.55)
        self.play(ReplacementTransform(pair.observed, observed), run_time=0.90)
        self.play(FadeIn(heads[0]), FadeIn(names[0]), run_time=0.55)
        self.at("doubles divided by")
        self.play(Create(fraction), ReplacementTransform(pair.expected, expected), run_time=1.0)
        self.play(FadeIn(names[1]), run_time=0.65)
        self.at("Interference is the complement")
        self.play(Create(track), run_time=0.7)
        self.play(GrowFromEdge(fill, LEFT), FadeIn(heads[1]), run_time=1.05)
        self.play(FadeIn(formula), run_time=0.65)
        self.at("Keep the pair together")
        self.play(Create(brace), run_time=0.9)
        self.at("measures what appeared")
        self.play(share.animate.set_value(0.79), run_time=1.65)
        self.at("measures the departure")
        self.play(share.animate.set_value(SHORT / EXPECTED), run_time=2.16)
        self.finish()


class S07ThreeCases(SpokenScene):
    def construct(self):
        share = ValueTracker(SHORT / EXPECTED)
        expected, observed, fraction, names, track, fill, heads, formula, brace = ratio_world(share)
        chrom, pair, _, tag = predict_frame()
        self.add(expected, observed, fraction, names, track, fill, heads, formula, brace, tag)
        observed.clear_updaters()
        self.at("Three comparisons")
        self.play(FadeOut(VGroup(fraction, names, track, fill, heads, formula, brace)), run_time=0.65)
        self.play(ReplacementTransform(expected, pair.expected), ReplacementTransform(observed, pair.observed),
                  FadeIn(chrom), run_time=1.25)
        self.play(FadeIn(pair.names), run_time=0.65)
        positive = label("positive", 0, 0.15, 41, GREEN)
        self.at("Observed below expected")
        self.play(Indicate(pair.observed, color="#FF8E83", scale_factor=1.03), run_time=1.0)
        self.at("gives positive interference")
        self.play(FadeIn(positive), run_time=0.78)
        none = label("none", 0, 0.15, 41)
        self.at("Equal bars")
        self.play(FadeOut(positive), run_time=0.27)
        self.play(Transform(pair.observed, bar(BAR_X[1], EXPECTED, solid=True)), run_time=0.85)
        self.play(FadeIn(none), run_time=0.65)
        negative = label("negative: excess", 0, 0.15, 40, RED)
        self.at("Observed above expected")
        self.play(FadeOut(none), run_time=0.25)
        self.play(Transform(pair.observed, bar(BAR_X[1], EXCESS, solid=True)), run_time=1.2)
        self.at("negative interference")
        self.play(FadeIn(negative), run_time=0.9)
        self.at("excess of doubles")
        self.play(Indicate(pair.observed, color="#FF8E83", scale_factor=1.025), run_time=1.35)
        reported = caption("Reported in some fungal and phage crosses", y=-3.57, size=28).set_x(0)
        self.at("reported in some fungal")
        self.play(FadeIn(reported), pair.observed.animate(rate_func=there_and_back).set_fill(opacity=0.29),
                  run_time=1.96)
        pin = VGroup(Dot(radius=0.11, color=TEXT),
                     Triangle(stroke_width=0, fill_color=TEXT, fill_opacity=1)
                     .move_to(ORIGIN).scale(0.10).shift(UP * 0.12)).move_to([-4.25, 0.23, 0])
        self.at("No single value")
        self.play(FadeOut(negative), FadeOut(reported), FadeIn(pin), run_time=0.5)
        self.play(pin.animate.set_x(4.25),
                  LaggedStart(*(interval_segments(chrom, i).animate(rate_func=there_and_back)
                               .set_fill(opacity=0.96) for i in (1, 2)), lag_ratio=0.75), run_time=1.52)
        self.play(FadeOut(pin), run_time=0.35)
        self.finish()


class S08IntervalScope(SpokenScene):
    def construct(self):
        chrom, pair = chromosome(), bars(EXCESS)
        self.add(chrom, pair, schematic())
        near_brackets = interval_brackets(1)
        self.at("Interference usually weakens")
        self.play(Create(near_brackets), run_time=0.9)
        wide_brackets = interval_brackets(1.12)
        self.at("intervals lie farther apart")
        self.play(Transform(chrom, chromosome(spread=1.12)), Transform(near_brackets, wide_brackets),
                  run_time=2.6)
        self.at("Observed doubles then approach")
        self.play(Transform(pair.observed, bar(BAR_X[1], NEAR, solid=True)), run_time=2.7)
        scope = label("this interval pair", 0, 0.01, 32, GREEN)
        self.at("belongs to one pair")
        self.play(FadeIn(scope),
                  LaggedStart(*(interval_segments(chrom, i).animate(rate_func=there_and_back)
                               .set_fill(opacity=0.98) for i in (1, 2)), lag_ratio=0.45), run_time=1.5)
        organism = label("one organism", 0, 1.95, 32)
        self.at("in one organism")
        self.play(FadeIn(organism), run_time=0.8)
        self.at("whole species")
        self.play(ShowPassingFlash(near_brackets[0].copy().set_stroke(width=9), time_width=0.55),
                  ShowPassingFlash(near_brackets[1].copy().set_stroke(width=9), time_width=0.55), run_time=1.05)
        self.finish()


class S09Sampling(SpokenScene):
    def construct(self):
        chrom, pair = chromosome(spread=1.12), bars(NEAR)
        intervals = interval_brackets(1.12)
        scope = label("this interval pair", 0, 0.01, 32, GREEN)
        organism = label("one organism", 0, 1.95, 32)
        self.add(chrom, pair, intervals, scope, organism, schematic())
        heading = label("One cross gives an estimate", 0, 2.90, 43)
        self.at("One cross gives")
        self.play(FadeOut(VGroup(chrom, intervals, scope, organism)), run_time=0.65)
        self.play(FadeIn(heading), run_time=1.0)
        zero = label("zero observed?", BAR_X[1], -3.13, 30)
        self.at("zero observed bar")
        self.play(Transform(pair.observed, bar(BAR_X[1], 0, solid=True)),
                  swap(pair.names[1], zero, run_time=1.4), run_time=1.4)
        cards = VGroup(*(boxed_label(words, color=TEXT, size=29, pad=0.23, fill_opacity=0.10)
                         for words in ("strong interference", "small sample", "missing classes")))
        cards.arrange(RIGHT, buff=0.39).move_to([0, 1.30, 0])
        for phrase, card in zip(("strong interference", "small sample", "missing classes"), cards):
            self.at(phrase)
            self.play(FadeIn(card, shift=UP * 0.16), run_time=0.64)
        tray, cells, checks = sample_tray()
        self.at("Check survival")
        self.play(FadeOut(cards), FadeOut(heading), run_time=0.34)
        self.play(checks.reveal(0), run_time=0.41)
        self.at("and scoring")
        self.play(checks.reveal(1), Create(tray), run_time=0.96)
        self.at("collect more offspring")
        self.play(LaggedStart(*(FadeIn(c, shift=DOWN * 0.16) for c in cells), lag_ratio=0.18),
                  run_time=2.97)
        self.finish()


class S10GeneticDistance(SpokenScene):
    def construct(self):
        pair = bars(0, "zero observed?")
        tray, cells, checks = sample_tray()
        tag = schematic()
        self.add(pair, tray, cells, *checks.rows, tag)
        chrom = chromosome(rows=(1.75, -0.57))
        self.at("Doubles have answered")
        self.play(FadeOut(VGroup(tray, cells, *checks.rows, pair.names)), run_time=0.54)
        strips = VGroup(*(Rectangle(width=11.4, height=0.94, stroke_width=0, fill_color=color,
                                    fill_opacity=0.55).move_to([0, y, 0])
                          for color, y in zip((BLUE, GOLD), (1.75, -0.57))))
        self.play(ReplacementTransform(pair.expected, strips[0]),
                  ReplacementTransform(pair.observed, strips[1]), run_time=0.96)
        self.play(FadeOut(strips), FadeIn(chrom), run_time=0.46)
        spacing = BraceBetweenPoints([-2.4, -1.28, 0], [2.4, -1.28, 0],
                                     color=RED, direction=DOWN, sharpness=1)
        words = place_label(T("spacing between crossovers", 33, TEXT), spacing, dirs=(DOWN,), buff=0.15)
        self.at("how crossovers are spaced")
        self.play(Create(spacing), run_time=1.25)
        self.play(FadeIn(words), run_time=0.75)
        genetic, dna = rulers()
        dna.shift(RIGHT * 0.65)
        q = question(LOCATION, 3.02, color=TEXT)
        self.at("A second question")
        self.play(FadeOut(VGroup(spacing, words, chrom.crosses, chrom.ribbons[0][1], chrom.ribbons[1])),
                  run_time=0.6)
        self.play(ReplacementTransform(chrom.ribbons[0][0], genetic[0]), run_time=0.74)
        self.at("where along the DNA")
        self.play(FadeIn(q), run_time=0.70)
        self.play(Create(genetic[1]), run_time=0.38)
        self.at("needs a second ruler")
        self.play(FadeIn(dna, shift=UP * 0.85), run_time=1.55)
        self.finish()


class S11TwoRulers(SpokenScene):
    def construct(self):
        genetic, dna = rulers()
        dna.shift(RIGHT * 0.65)
        q = question(LOCATION, 3.02, color=TEXT)
        g_title, d_title = ruler_labels()
        self.add(genetic, dna, q, schematic())
        self.at("genetic map records")
        self.play(swap(q, g_title, run_time=1.20))
        self.play(LaggedStart(*(band.animate(rate_func=there_and_back).set_fill(opacity=0.97) for band in genetic[0]),
                              lag_ratio=0.3), run_time=1.58)
        self.at("DNA ruler records")
        self.play(FadeIn(d_title), run_time=0.78)
        self.play(LaggedStart(*(band.animate(rate_func=there_and_back).set_fill(opacity=0.98) for band in dna[0]),
                              lag_ratio=0.3), run_time=1.65)
        guides = VGroup(*(DashedLine([x, DNA_Y + 0.57, 0], [x, GENETIC_Y - 0.57, 0],
                                     color=GREY, stroke_width=2.5, dash_length=0.12) for x in (-5.7, 5.7)))
        self.at("Align them")
        self.play(dna.animate.shift(LEFT * 0.65), run_time=1.23)
        self.play(Create(guides), run_time=0.62)
        marks = sparks()
        self.at("not spread evenly")
        self.play(FadeOut(guides), LaggedStart(*(Create(m) for m in marks), lag_ratio=0.25),
                  dna[0][2].animate(rate_func=there_and_back).set_fill(opacity=1), run_time=1.52)
        top, bottom = ruler_comparison()
        self.at("equal DNA lengths")
        self.play(LaggedStart(*(Create(b) for b in bottom), lag_ratio=0.17), run_time=1.45)
        self.at("different genetic distances")
        self.play(LaggedStart(*(Create(b) for b in top), lag_ratio=0.15),
                  genetic[0][2].animate(rate_func=there_and_back).set_fill(opacity=0.98), run_time=1.38)
        self.finish()


class S12HotspotScope(SpokenScene):
    def construct(self):
        genetic, dna = rulers()
        titles = ruler_labels()
        top, bottom = ruler_comparison()
        marks = sparks()
        name = hotspot()
        self.add(genetic, dna, *titles, top, bottom, marks, schematic())
        scope, hot_brace, hot_band, expanded = hotspot_scope()
        self.at("humans and mice")
        self.play(FadeIn(scope), run_time=1.0)
        self.at("crossovers cluster")
        self.play(FadeIn(name), LaggedStart(*(Create(m) for m in expanded), lag_ratio=0.48), run_time=0.72)
        self.play(dna[0][2].animate(rate_func=there_and_back).set_fill(opacity=1), run_time=1.18)
        self.at("short DNA stretch")
        self.play(Create(hot_brace), GrowFromEdge(hot_band, LEFT), run_time=1.28)
        self.at("more recombination")
        self.play(LaggedStart(*(Indicate(m, scale_factor=1.28, color="#FF9C93")
                                for m in (marks[2], expanded[0], marks[3], expanded[1], marks[4], marks[5])),
                              lag_ratio=0.22),
                  dna[0][1].animate(rate_func=there_and_back).set_fill(opacity=0.10),
                  dna[0][3].animate(rate_func=there_and_back).set_fill(opacity=0.10), run_time=2.35)
        q, arrow = handoff()
        self.at("The text below")
        self.play(swap(titles[1], q, run_time=1.10))
        self.play(GrowArrow(arrow), run_time=0.78)
        self.at("scope is not universal")
        self.play(Indicate(scope, color=TEXT, scale_factor=1.03),
                  genetic[0].animate.set_fill(opacity=0.26), dna[0].animate.set_fill(opacity=0.26),
                  hot_band.animate.set_fill(opacity=0.34), run_time=1.82)
        self.finish()


class S13Variation(SpokenScene):
    def construct(self):
        genetic, dna = rulers()
        g_title, d_title = ruler_labels()
        top, bottom = ruler_comparison()
        marks = sparks()
        scope, hot_brace, hot_band, expanded = hotspot_scope()
        q, arrow = handoff()
        hotspot_name = hotspot()
        genetic[0].set_fill(opacity=0.26)
        dna[0].set_fill(opacity=0.26)
        hot_band.set_fill(opacity=0.34)
        self.add(genetic, dna, g_title, top, bottom, marks, expanded, hot_brace, hot_band,
                 scope, hotspot_name, q, arrow, schematic())
        self.at("Maps also change")
        self.play(FadeOut(VGroup(top, bottom, marks, expanded, hot_brace, hot_band, scope, hotspot_name, q, arrow)),
                  run_time=0.57)
        original_genetic, original_dna = rulers()
        self.play(FadeIn(d_title), Transform(genetic[0], original_genetic[0]),
                  Transform(dna[0], original_dna[0]), run_time=0.75)
        female_positions = map_spark_positions(FEMALE_TICKS)
        male_positions = map_spark_positions(MALE_TICKS)
        suppressed_positions = map_spark_positions(SUPPRESSED_TICKS)
        map_marks = {x: spark(x, -0.35) for x in sorted(female_positions | male_positions | suppressed_positions)}
        female = label("female", 0, 3.06, 42)
        self.at("gamete maker")
        self.play(swap(g_title, female, run_time=0.85), Transform(genetic, rulers(FEMALE_TICKS)[0]),
                  *(FadeIn(map_marks[x]) for x in sorted(female_positions)),
                  run_time=1.65)
        male = label("male", 0, 3.06, 42)
        self.at("Female and male maps")
        self.play(swap(female, male, run_time=1.0), Transform(genetic, rulers(MALE_TICKS)[0]),
                  *(FadeOut(map_marks[x]) for x in sorted(female_positions - male_positions)),
                  *(FadeIn(map_marks[x]) for x in sorted(male_positions - female_positions)),
                  run_time=1.9)
        muted = suppressed_band(MALE_TICKS)
        note = label("suppressed here", 4.02, 0.34, 31)
        self.at("regions suppress crossovers")
        self.play(swap(male, g_title, run_time=1.1), FadeIn(muted),
                  *(FadeOut(map_marks[x]) for x in sorted(male_positions - suppressed_positions)), run_time=1.1)
        self.play(FadeIn(note), run_time=0.6)
        self.at("move the genetic marks")
        self.play(Transform(genetic, rulers(SUPPRESSED_TICKS)[0]),
                  Transform(muted, suppressed_band(SUPPRESSED_TICKS)),
                  *(FadeIn(map_marks[x]) for x in sorted(suppressed_positions - male_positions)), run_time=1.85)
        self.at("underlying DNA sequence")
        self.play(dna[0].animate(rate_func=there_and_back).set_fill(opacity=0.97), run_time=1.65)
        self.finish()


class S14Rule(SpokenScene):
    def construct(self):
        genetic, dna = rulers(SUPPRESSED_TICKS)
        marks = VGroup(*(spark(x, -0.35) for x in sorted(map_spark_positions(SUPPRESSED_TICKS))))
        g_title, d_title = ruler_labels()
        muted = suppressed_band(SUPPRESSED_TICKS)
        note = label("suppressed here", 4.02, 0.34, 31)
        self.add(genetic, dna, g_title, d_title, marks, muted, note, schematic())
        chrom = chromosome()
        pair = bars()
        self.at("Return to the two bars")
        self.play(FadeOut(VGroup(g_title, d_title, marks, muted, note, genetic[1], dna[1])), run_time=0.33)
        self.play(ReplacementTransform(genetic[0], chrom.ribbons[0][0]),
                  ReplacementTransform(dna[0], chrom.ribbons[1][0]), run_time=0.60)
        self.play(FadeIn(VGroup(*(row[1] for row in chrom.ribbons))), Create(chrom.crosses), run_time=0.40)
        self.play(TransformFromCopy(chrom.crosses[0], pair.expected),
                  TransformFromCopy(chrom.crosses[1], pair.observed), FadeIn(pair.names), run_time=0.80)
        self.at("Their comparison turns")
        self.play(pair.expected.animate(rate_func=there_and_back).set_stroke(width=11),
                  pair.observed.animate(rate_func=there_and_back).set_stroke(width=11), run_time=2.0)
        bracket = BraceBetweenPoints([-3.51, -0.53, 0], [3.51, -0.53, 0],
                                     color=GREEN, direction=UP, sharpness=1)
        pair_scope = label("this interval pair", 0, 0.14, 32, GREEN)
        self.at("scope limited to this")
        self.play(Create(bracket), run_time=1.0)
        self.play(FadeIn(pair_scope), run_time=0.75)
        self.at("Comparing observed and expected")
        self.play(ShowPassingFlash(pair.observed.copy().set_fill(opacity=0).set_stroke(width=11), time_width=0.57),
                  ShowPassingFlash(pair.expected.copy().set_stroke(width=11), time_width=0.57), run_time=1.8)
        self.at("crossover spacing")
        self.play(Indicate(chrom.middle, color=GREEN, scale_factor=1.065),
                  Indicate(chrom.crosses, color=RED, scale_factor=1.105), run_time=1.25)
        self.finish()


class S15End(EndCard):
    LINE = "Comparing observed and expected doubles reveals crossover spacing."
