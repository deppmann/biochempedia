"""Who Is in the Average?  A school roster becomes a set of score plots.

COLOR MAP (as in the series): TEXT is the full roster and neutral scale, TEAL
is the random sample, median and quiet room, GOLD is the mean and playlist,
RED is selection bias, the outlier and the misleading display. Slate grounds
are the plotting surfaces. All illustrative data are fixed and reproducible.
"""

from bp_parts import *


SLATE = "#2C3745"
GRID_X = np.linspace(-5.91, 2.00, 25)
GRID_Y = np.linspace(2.19, -2.22, 16)
SCHOOL_POSITIONS = [(x, y, 0) for y in GRID_Y for x in GRID_X]
BAND = frozenset(r * 25 + c for r in range(5) for c in range(17, 25))
rng = np.random.default_rng(271)
SCHOOL_SCORES = rng.normal(78, 10, len(SCHOOL_POSITIONS))
SCHOOL_SCORES[sorted(BAND)] += 12
SCHOOL_MEAN = float(np.mean(SCHOOL_SCORES))
RANDOM_SAMPLE = frozenset(rng.choice(400, 40, replace=False))
# Fixed illustrative draws: the small estimates span the rail and the large ones sit near its center.
small_rng = np.random.default_rng(2990)
large_rng = np.random.default_rng(11)
SMALL_DRAWS = [frozenset(small_rng.choice(400, 4, replace=False)) for _ in range(3)]
LARGE_DRAWS = [frozenset(large_rng.choice(400, 40, replace=False)) for _ in range(2)]

TIMES = [8, 9, 10, 11, 12]
AFTER_OUTLIER = [*TIMES[:-1], 180]
TIME_MEAN, TIME_MEDIAN = float(np.mean(TIMES)), float(np.median(TIMES))
AFTER_MEAN = float(np.mean(AFTER_OUTLIER))
AXIS_Y = -0.68
DOT_Y = -0.13
NEAR_X0, NEAR_X1, FAR_X0, FAR_X1 = -5.8, -1.8, -1.35, 5.73
QUESTION = "Which moves right?"
OPTIONS = ["mean", "median", "both"]
QUIET = [64, 69, 73, 78, 81, 85, 87, 90, 91, 92]
PLAYLIST = [66, 70, 78, 82, 85, 88, 90, 92, 94, 95]
QUIET_MEAN, PLAYLIST_MEAN = np.mean(QUIET), np.mean(PLAYLIST)


def at_point(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, size=32, color=TEXT):
    return T(text, size, color).move_to(at_point(x, y))


def heading(text):
    return label(text, 0, 3.20, 43)


def surface(width, height, x, y, color=SLATE, layer=-2):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.18,
        stroke_width=0, fill_color=color, fill_opacity=1,
    ).move_to(at_point(x, y)).set_z_index(layer)


def filled_bar(plot, x, value, width, color):
    base, tip = plot.pt(x, plot.yr[0]), plot.pt(x, value)
    return Rectangle(
        width=width, height=tip[1] - base[1], stroke_width=0,
        fill_color=color, fill_opacity=1,
    ).move_to((base + tip) / 2)


TEAL_WELL = "#235C64"
GOLD_WELL = "#66532B"
RED_WELL = "#71393E"
BRIGHT_SLATE = "#45546B"
COUNT_WELL = "#267983"


def sample_well(color=TEAL_WELL):
    return surface(3.65, 1.65, 4.52, 1.50, color, layer=-1)


def sample_count_well():
    return surface(3.31, 0.67, 4.52, 1.19, COUNT_WELL, layer=-1)


def band_well():
    return surface(2.85, 1.51, 0.85, 1.60, RED_WELL, layer=-1)


def opening_world():
    cards = TwoPanel("Quiz scores", "School lunch poll", colors=(TEAL, RED),
                     top=2.55, bottom=-2.65, width=12.55, size=32)
    for frame in (cards.left_frame, cards.right_frame):
        frame.set_fill(SLATE, opacity=1)
        frame.set_stroke(width=0)
    plot = Plot((-5.74, -0.72, -1.87, 1.65), (0, 2), (80, 84.4),
                color=TEXT, stroke=2.5)
    bars = VGroup(filled_bar(plot, 0.58, QUIET_MEAN, 1.40, TEAL),
                  filled_bar(plot, 1.48, PLAYLIST_MEAN, 1.40, GOLD))
    names = VGroup(label("quiet room", bars[0].get_x(), -2.22, 28, TEAL),
                   label("playlist", bars[1].get_x(), -2.22, 28, GOLD))
    replies = VGroup(*[
        Dot(at_point(1.02 + 0.63 * col, 1.02 - 0.54 * row), radius=0.105, color=TEXT)
        for row in range(6) for col in range(8)
    ])
    ticks = VGroup(*[
        VGroup(Line(at_point(-0.09, 0.00), at_point(-0.02, -0.065)),
               Line(at_point(-0.02, -0.065), at_point(0.105, 0.09)))
        .set_stroke(RED, width=4)
        .move_to(replies[i])
        for i in tuple(range(8, 16)) + tuple(range(20, 24)) + tuple(range(32, 48))
    ])
    return cards, plot, bars, names, replies, ticks


def opening_final():
    cards, plot, bars, names, replies, ticks = opening_world()
    replaced = {*range(8, 16), *range(20, 24), *range(32, 48)}
    unanswered = VGroup(*(dot for i, dot in enumerate(replies) if i not in replaced))
    return VGroup(cards, plot, bars, names, ticks, unanswered)


def title_labels():
    title = T(S01Title.TITLE, 58, font=TITLE_FONT).move_to(at_point(0, 3.23))
    lesson = label(S01Title.LESSON, 0, -3.28, 29)
    return VGroup(title, lesson)


def roster(selected=(), color=TEAL, remaining=0.79):
    dots = VGroup(*[
        Dot(pos, radius=0.096 if i in selected else 0.071,
            color=color if i in selected else TEXT).set_opacity(1 if i in selected else remaining)
        for i, pos in enumerate(SCHOOL_POSITIONS)
    ])
    return surface(8.75, 5.15, -1.95, -0.015), dots


def sample_color(dots, before, after, color=TEAL, bias=False):
    changed = range(len(dots)) if bias else sorted(before ^ after)
    return AnimationGroup(*[
        dots[i].animate.set(width=0.192 if i in after else 0.142)
        .set_color(color if i in after else TEXT)
        .set_opacity(1 if i in after else (0.22 if bias else 0.79))
        for i in changed
    ], lag_ratio=0)


def school_estimates():
    rail = Plot((2.94, 5.95, -1.60, -1.60), (72, 88), (0, 1), color=TEXT, stroke=2.8)
    rail.axes.remove(rail.axes[1])
    ref = rail.pt(SCHOOL_MEAN, 0)
    reference = VGroup(
        Line(ref + DOWN * 0.13, ref + UP * 0.18, color=TEXT, stroke_width=3),
        label("school average", 4.45, -2.23, 28),
    )
    return rail, reference


def estimate_pin(rail, sample, color, y=-1.26):
    value = float(np.mean(SCHOOL_SCORES[sorted(sample)]))
    return Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(0.16).rotate(PI).move_to(
        at_point(rail.pt(value, 0)[0], y)
    )


def time_x(minutes):
    return float(np.interp(minutes, [6, 14, 20, 180], [NEAR_X0, NEAR_X1, FAR_X0, FAR_X1]))


def time_world():
    near = Plot((NEAR_X0, NEAR_X1, AXIS_Y, AXIS_Y), (6, 14), (0, 1),
                color=TEXT, xticks=[(10, "10 min")], size=30)
    far = Plot((FAR_X0, FAR_X1, AXIS_Y, AXIS_Y), (20, 180), (0, 1), color=TEXT)
    near.axes.remove(near.axes[1])
    far.axes.remove(far.axes[1])
    slash = VGroup(*[
        Line(at_point(x - 0.04, AXIS_Y - 0.07), at_point(x + 0.04, AXIS_Y + 0.07),
             color=TEXT, stroke_width=2.8)
        for x in (-1.65, -1.50)
    ])
    return VGroup(near, far, slash)


def time_backing():
    return surface(12.48, 4.30, 0, -0.62)


def time_dots(values=TIMES, outlier=False):
    return VGroup(*[
        Dot(at_point(time_x(v), DOT_Y), radius=0.119, color=RED if outlier and v == 180 else TEAL)
        for v in values
    ])


def ordered_time_tiles(values, middle=()):
    tiles = VGroup()
    for i, (x, duration) in enumerate(zip(np.linspace(-4.60, 4.60, len(values)), values)):
        well = surface(1.55, 0.72, x, 2.24, TEAL_WELL if i in middle else BRIGHT_SLATE, layer=-1)
        length = 1.24 * duration / 13
        bar = Line(at_point(x - 0.62, 2.24), at_point(x - 0.62 + length, 2.24),
                   color=TEXT, stroke_width=6)
        tiles.add(VGroup(well, bar))
    return tiles


def bridge_dots():
    # Ten columns give the forty selected students separate positions in a dot plot.
    return VGroup(*[
        Dot(at_point(time_x(v), DOT_Y + 0.23 * row), radius=0.075, color=TEAL)
        for row in range(4) for v in np.linspace(7, 13, 10)
    ])


def endpoint():
    well = surface(2.07, 1.94, 5.02, -0.43, RED_WELL, layer=-1)
    tick = Line(at_point(FAR_X1, AXIS_Y), at_point(FAR_X1, AXIS_Y - 0.10),
                color=TEXT, stroke_width=2.8)
    return VGroup(well, tick, label("3 hours", 5.02, -1.13, 30))


def mean_pointer(x):
    arrow = Triangle(fill_color=GOLD, fill_opacity=1, stroke_width=0).rotate(PI)
    arrow.set(width=0.33).move_to(at_point(x, 0.46))
    return VGroup(arrow, label("mean", x, 0.99, 32, GOLD))


def median_pointer(x, base=-1.72):
    rule = Line(at_point(x, base), at_point(x, base + 0.38), color=TEAL, stroke_width=8)
    return VGroup(rule, label("median", x, base - 0.36, 32, TEAL))


def cluster_focus():
    return surface(3.48, 0.82, time_x(TIME_MEDIAN), DOT_Y - 0.03, "#26727D", layer=-1)


def outlier_trail(start, end):
    return Rectangle(width=max(0.02, end - start), height=0.45, stroke_width=0,
                     fill_color=RED_WELL, fill_opacity=1).move_to(at_point((start + end) / 2, DOT_Y)).set_z_index(-1)


def time_markers(mean=TIME_MEAN, median=TIME_MEDIAN):
    return mean_pointer(time_x(mean)), median_pointer(time_x(median))


def question():
    card = question_card(QUESTION, OPTIONS, y=3.21, color=TEXT, size=42, chip_size=32)
    for chip_group in card.chips:
        chip_group[0].stretch_to_fit_width(2.94).stretch_to_fit_height(0.81)
        chip_group[0].set_fill("#566780", opacity=1)
    card.chips.arrange(RIGHT, buff=0.36).next_to(card.question, DOWN, buff=0.32)
    return card


def predict_picture():
    return VGroup(time_backing(), time_world(), time_dots(AFTER_OUTLIER, outlier=True), endpoint(),
                  *time_markers(), scope_tag(size=28, color=TEXT), cluster_focus())


def income_world():
    plot = Plot((NEAR_X0, FAR_X1, AXIS_Y, AXIS_Y), (0, 420000), (0, 1),
                color=TEXT, stroke=3)
    plot.axes.remove(plot.axes[1])
    values = [29000, 42000, 55000, 66000, 75000, 83730, 96000, 108000, 123000, 140000, 153000]
    dots = VGroup(*[
        Dot(at_point(plot.pt(v, 0)[0], DOT_Y), radius=0.086, color=TEXT) for v in values
    ])
    return plot, values, dots


def score_world():
    plot = Plot((-5.78, 5.78, -2.36, -2.36), (60, 100), (0, 1),
                color=TEXT, xticks=[(v, f"{v}%") for v in (60, 70, 80, 90, 100)],
                size=30)
    plot.axes.remove(plot.axes[1])
    rows = [VGroup(*[
        Dot(at_point(plot.pt(v, 0)[0], y), radius=0.124, color=color) for v in values
    ]) for y, color, values in [(0.94, TEAL, QUIET), (-1.04, GOLD, PLAYLIST)]]
    means = VGroup(*[
        Triangle(fill_color=color, fill_opacity=1, stroke_width=0).rotate(PI).set(width=0.32)
        .move_to(at_point(plot.pt(value, 0)[0], y + 0.46))
        for y, color, value in [(0.94, TEAL, QUIET_MEAN), (-1.04, GOLD, PLAYLIST_MEAN)]
    ])
    names = VGroup(label(f"Quiet room  {QUIET_MEAN:.0f}%", -3.49, 1.73, 34),
                   label(f"Playlist  {PLAYLIST_MEAN:.0f}%", -3.73, -0.25, 34))
    sheets = VGroup(surface(12.48, 1.78, 0, 1.14), surface(12.48, 1.78, 0, -0.84))
    rings = VGroup(Circle(radius=0.167, color=TEAL, stroke_width=4).move_to(rows[0][7]),
                   Circle(radius=0.208, color=GOLD, stroke_width=4).move_to(rows[1][1]))
    for i, (row, score) in enumerate(zip(rows, (90, 70))):
        rings[i] = VGroup(rings[i], label(f"{score}%", rings[i].get_x(), row.get_y() - 0.44, 28))
    return sheets, plot, rows, means, names, rings


class S00Hook(SpokenScene):
    def construct(self):
        cards, plot, bars, names, replies, ticks = opening_world()
        self.at("a classmate")
        self.add(cards.left_frame, plot)
        self.play(GrowFromEdge(bars[0], DOWN), GrowFromEdge(bars[1], DOWN), run_time=1.42)
        self.at("where music seems")
        self.play(FadeIn(cards.left_head), FadeIn(names), FadeIn(scope_tag(size=28, color=TEXT)),
                  run_time=0.70)
        self.at("scores soaring")
        lip = Line(bars[1].get_corner(UL), bars[1].get_corner(UR), color=TEXT, stroke_width=4)
        self.play(Create(lip), run_time=0.65)
        self.at("another post says")
        self.play(FadeIn(cards.right_frame), FadeIn(replies), FadeOut(lip), run_time=0.92)
        self.at("huge online poll")
        targets = [*range(8, 16), *range(20, 24), *range(32, 48)]
        self.play(LaggedStart(*[
            AnimationGroup(FadeOut(replies[i]), Create(tick))
            for i, tick in zip(targets, ticks)
        ], lag_ratio=0.12), run_time=1.72)
        self.at("the best school")
        self.play(FadeIn(cards.right_head), run_time=0.61)
        self.at("how can real")
        self.play(Write(heading("Real numbers, misleading picture?")), run_time=1.82)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Who Is in the Average?"
    LESSON = "Samples, Averages and Misleading Graphs"

    def construct(self):
        self.add(opening_final())
        title, lesson = title_labels()
        self.play(Write(title), FadeIn(lesson), run_time=0.85)
        self.wait(1.15)


class S02SampleRandom(SpokenScene):
    def construct(self):
        panel, dots = roster()
        old_picture = VGroup(opening_final(), title_labels())
        self.add(old_picture)
        self.at("start with who")
        self.play(FadeOut(old_picture), run_time=0.60)
        self.play(FadeIn(panel), run_time=0.42)
        self.play(LaggedStart(*[FadeIn(VGroup(*dots[i:i + 25]))
                                for i in range(0, len(dots), 25)], lag_ratio=0.10),
                  run_time=2.02)
        self.at("measure everyone")
        school_head = label("400 students", -1.95, 3.02, 42)
        tag = scope_tag("schematic school", size=28, color=TEXT)
        self.play(FadeIn(school_head), FadeIn(tag), run_time=0.75)
        self.at("they measure a sample")
        sample_head = label("Sample", 4.52, 1.89, 36)
        well = sample_well()
        self.play(FadeIn(well), FadeIn(sample_head), run_time=0.67)
        preview = frozenset(sorted(RANDOM_SAMPLE)[::10])
        self.play(LaggedStart(*[
            sample_color(dots, frozenset(), frozenset([i])) for i in sorted(preview)
        ], lag_ratio=0.27), run_time=1.22)
        self.at("like 40 students")
        count_well = sample_count_well()
        tally = label("40 students", 4.52, 1.19, 34)
        self.play(sample_color(dots, preview, RANDOM_SAMPLE), GrowFromEdge(count_well, LEFT),
                  FadeIn(tally), run_time=1.58)
        self.at("in a random sample")
        random_label = label("40 random", 4.52, 1.19, 34)
        self.play(swap(tally, random_label), run_time=0.74)
        self.at("every student has", lead=0.47)
        outline = SurroundingRectangle(dots, buff=0.17, corner_radius=0.13, color=TEAL, stroke_width=6)
        self.play(Create(outline), run_time=0.65)
        self.play(FadeOut(outline), run_time=0.22)
        self.at("an equal chance", lead=0.31)
        rail, reference = school_estimates()
        pin = estimate_pin(rail, SMALL_DRAWS[0], GOLD)
        small = label("Small draw", 4.52, 1.19, 34)
        self.play(sample_color(dots, RANDOM_SAMPLE, SMALL_DRAWS[0]), FadeIn(rail), FadeIn(reference),
                  swap(random_label, small), FadeIn(pin), run_time=0.70)
        for before, after in zip(SMALL_DRAWS, SMALL_DRAWS[1:]):
            self.play(sample_color(dots, before, after),
                      Transform(pin, estimate_pin(rail, after, GOLD)), run_time=0.63)
        self.finish()


class S03SizeAndBias(SpokenScene):
    def construct(self):
        panel, dots = roster(SMALL_DRAWS[-1])
        school_head = label("400 students", -1.95, 3.02, 42)
        tag = scope_tag("schematic school", size=28, color=TEXT)
        sample_head = label("Sample", 4.52, 1.89, 36)
        small = label("Small draw", 4.52, 1.19, 34)
        well = sample_well()
        count_well = sample_count_well()
        rail, reference = school_estimates()
        pin = estimate_pin(rail, SMALL_DRAWS[-1], GOLD)
        self.add(panel, dots, school_head, tag, sample_head, small, well, count_well, rail, reference, pin)
        self.at("larger random samples")
        large = label("40 random", 4.52, 1.19, 34)
        self.play(sample_color(dots, SMALL_DRAWS[-1], LARGE_DRAWS[0]),
                  Transform(pin, estimate_pin(rail, LARGE_DRAWS[0], GOLD)),
                  swap(small, large), run_time=0.72)
        self.at("vary less by chance")
        self.play(sample_color(dots, LARGE_DRAWS[0], LARGE_DRAWS[1]),
                  Transform(pin, estimate_pin(rail, LARGE_DRAWS[1], GOLD)), run_time=1.06)
        self.at("usually land closer")
        center = surface(0.85, 1.37, rail.pt(SCHOOL_MEAN, 0)[0], -1.27, "#8A6527", layer=-1)
        self.play(GrowFromEdge(center, DOWN), run_time=0.68)
        self.at("a biased sample")
        corner = band_well()
        self.play(sample_color(dots, LARGE_DRAWS[1], BAND, RED, bias=True),
                  FadeIn(corner), well.animate.set_fill(RED_WELL),
                  FadeOut(pin), FadeOut(center), FadeOut(sample_head), FadeOut(large), FadeOut(count_well),
                  run_time=1.16)
        biased = label("Biased sample", 4.52, 1.85, 35)
        self.play(FadeIn(biased), run_time=0.68)
        self.at("favors certain answers")
        coral_pin = estimate_pin(rail, BAND, RED)
        self.play(GrowFromCenter(coral_pin), panel.animate.set_fill("#1D2734"), run_time=1.03)
        self.at("polling only")
        band = label("Band students", 4.52, 1.19, 32)
        bounds = SurroundingRectangle(VGroup(*(dots[i] for i in sorted(BAND))),
                                      buff=0.14, corner_radius=0.12, stroke_width=3, color=RED)
        self.play(Create(bounds), run_time=0.80)
        self.play(FadeIn(band), run_time=0.58)
        self.at("skips everyone else")
        outside = VGroup(*(dots[i] for i in range(400) if i not in BAND))
        self.play(outside.animate.set_opacity(0.11), run_time=0.90)
        self.finish()


class S04GuidingIdea(SpokenScene):
    def construct(self):
        panel, dots = roster(BAND, RED, remaining=0.11)
        panel.set_fill("#1D2734")
        corner = band_well()
        well = sample_well(RED_WELL)
        school_head = label("400 students", -1.95, 3.02, 42)
        rail, reference = school_estimates()
        biased = label("Biased sample", 4.52, 1.85, 35)
        band = label("Band students", 4.52, 1.19, 32)
        coral_pin = estimate_pin(rail, BAND, RED)
        bounds = SurroundingRectangle(VGroup(*(dots[i] for i in sorted(BAND))),
                                      buff=0.14, corner_radius=0.12, stroke_width=3, color=RED)
        tag = scope_tag("schematic school", size=28, color=TEXT)
        self.add(panel, dots, school_head, rail, reference, biased, band, coral_pin, bounds, tag, corner, well)
        post = VGroup(*[
            Line(at_point(3.20 + 0.24 * c, 0.86 - 0.17 * r),
                 at_point(3.30 + 0.24 * c, 0.96 - 0.17 * r), color=RED, stroke_width=4.3)
            for r in range(5) for c in range(12)
        ])
        self.at("even huge reply")
        self.play(FadeOut(band), well.animate.stretch_to_fit_height(1.02).set_y(1.85), run_time=0.42)
        self.play(LaggedStart(*[Create(VGroup(*post[i:i + 12]), lag_ratio=0.08)
                                for i in range(0, len(post), 12)], lag_ratio=0.24),
                  run_time=2.42)
        self.at("sample is biased")
        many = label("Many replies,\nskewed", 4.52, 1.85, 28)
        self.play(swap(biased, many), run_time=0.80)
        self.at("a smaller random")
        random_label = label("40 random students", -1.95, 3.02, 39, TEAL)
        new_tag = scope_tag(size=28, color=TEXT)
        self.play(FadeOut(bounds), FadeOut(corner), panel.animate.set_fill(SLATE),
                  swap(school_head, random_label), swap(tag, new_tag),
                  Transform(dots, roster(RANDOM_SAMPLE)[1]), run_time=1.22)
        teal_pin = estimate_pin(rail, RANDOM_SAMPLE, TEAL, y=-1.28)
        self.at("can beat a")
        closer = surface(3.60, 0.52, 4.52, -0.55, TEAL_WELL, layer=-1)
        closer_label = label("Closer estimate", 4.52, -0.55, 30)
        self.play(GrowFromCenter(teal_pin), FadeIn(closer), FadeIn(closer_label), run_time=0.96)
        self.at("a single average")
        ref_well = surface(3.60, 0.66, 4.45, -2.23, BRIGHT_SLATE, layer=-1)
        self.play(FadeIn(ref_well), Indicate(reference[0], color=TEXT, scale_factor=1.35), run_time=1.02)
        self.at("the sample leaves")
        picked = sorted(RANDOM_SAMPLE)
        chosen = VGroup(*(dots[i] for i in picked))
        rest = VGroup(*(dots[i] for i in range(400) if i not in RANDOM_SAMPLE))
        self.play(FadeOut(rest), FadeOut(many), FadeOut(post), FadeOut(coral_pin), FadeOut(random_label),
                  FadeOut(rail), FadeOut(reference), FadeOut(teal_pin), FadeOut(well),
                  FadeOut(closer), FadeOut(closer_label), FadeOut(ref_well), run_time=1.27)
        self.at("hides how individual")
        self.play(ReplacementTransform(panel, time_backing()), FadeIn(time_world()),
                  Transform(chosen, bridge_dots()), run_time=2.25)
        self.finish()


class S05MeanMedianOutlier(SpokenScene):
    def construct(self):
        dots = bridge_dots()
        self.add(time_backing(), time_world(), dots, scope_tag(size=28, color=TEXT))
        self.at("even a fair sample")
        title = heading("Warm-up times")
        example = time_dots()
        self.play(FadeIn(title), run_time=0.54)
        self.play(FadeOut(dots), run_time=0.55)
        self.play(LaggedStart(*(GrowFromCenter(d) for d in example), lag_ratio=0.32), run_time=1.48)
        self.at("for the mean")
        sum_label = label("Add every score", 0, 2.24, 37)
        math_well = surface(4.55, 0.72, 0, 2.24, GOLD_WELL, layer=-1)
        self.play(FadeIn(math_well), FadeIn(sum_label), run_time=0.62)
        self.at("add every score")
        self.play(Succession(*(Indicate(dot, color=GOLD, scale_factor=1.42) for dot in example)),
                  run_time=1.46)
        self.at("divide that sum")
        formula = label("mean = sum ÷ count", 0, 2.24, 37)
        self.play(swap(sum_label, formula), math_well.animate.stretch_to_fit_width(6.40).set_fill("#80652E"),
                  run_time=0.90)
        mean, med = time_markers()
        self.play(GrowFromCenter(mean[0]), FadeIn(mean[1]), run_time=0.76)
        self.at("sort scores from")
        self.play(FadeOut(formula), FadeOut(math_well), run_time=0.43)
        odd_tiles = ordered_time_tiles(TIMES)
        self.play(LaggedStart(*(AnimationGroup(FadeIn(well), GrowFromEdge(bar, LEFT))
                                for well, bar in odd_tiles), lag_ratio=0.35),
                  run_time=1.44)
        self.at("the median is")
        center_focus = surface(2.15, 2.10, time_x(TIME_MEDIAN), -1.40, TEAL_WELL, layer=-1)
        self.play(GrowFromEdge(med[0], DOWN), FadeIn(med[1]), odd_tiles[2][0].animate.set_fill(TEAL_WELL),
                  FadeIn(center_focus), run_time=0.87)
        self.at("halfway between two")
        even = time_dots([13])
        even_tiles = ordered_time_tiles([*TIMES, 13], middle=(2, 3))
        self.play(FadeOut(mean), FadeOut(odd_tiles), run_time=0.40)
        midpoint = time_x(np.median([*TIMES, 13]))
        self.play(FadeIn(even_tiles), GrowFromCenter(even),
                  center_focus.animate.set_x(midpoint), Transform(med, median_pointer(midpoint)), run_time=1.06)
        self.at("an outlier sits")
        self.play(FadeOut(even_tiles), FadeOut(center_focus), FadeOut(even),
                  Transform(med, time_markers()[1]), FadeIn(mean), run_time=0.64)
        self.play(FadeIn(endpoint()), run_time=1.30)
        self.finish()


class S06PredictOutlier(SpokenScene):
    def construct(self):
        points = time_dots()
        title = heading("Warm-up times")
        mean, med = time_markers()
        far = endpoint()
        self.add(time_backing(), time_world(), points, far, scope_tag(size=28, color=TEXT),
                 title, mean, med)
        self.at("10 -minute")
        focus = cluster_focus()
        warmup_focus = focus.copy().stretch_to_fit_height(1.18).set_fill("#3A9097")
        self.play(GrowFromEdge(warmup_focus, LEFT),
                  Succession(*[Indicate(d, color=TEAL, scale_factor=1.48, run_time=0.24) for d in points]),
                  run_time=1.25)
        self.at("mean and median")
        focus_band = surface(2.42, 3.90, time_x(TIME_MEAN), -0.52, "#1D2734", layer=-1)
        self.play(swap(warmup_focus, focus_band, run_time=1.10), Indicate(mean[0], color=GOLD, scale_factor=1.21),
                  Indicate(med[0], color=TEAL, scale_factor=1.18), run_time=1.4)
        self.at("now slide just")
        outlier = points[-1]
        start = outlier.get_x()
        trail = outlier_trail(start, time_x(180))
        self.play(outlier.animate.set_color(RED), swap(focus_band, focus, run_time=0.64),
                  far[0].animate.set_fill("#AB5C5E"), run_time=0.64)
        self.play(outlier.animate.move_to(at_point(time_x(180), DOT_Y)),
                  GrowFromEdge(trail, LEFT), run_time=2.44)
        self.at("extreme outlier")
        self.play(Indicate(outlier, scale_factor=1.55, color=RED), FadeOut(trail),
                  far[0].animate.set_fill(RED_WELL), run_time=1.05)
        self.at("which marker moves")
        q = question()
        self.play(swap(title, q.question, run_time=0.82))
        self.at("the mean, the median")
        self.play(LaggedStart(FadeIn(q.chips[0]), FadeIn(q.chips[1]), lag_ratio=0.70), run_time=1.15)
        self.at("or both", lead=0.02)
        self.play(FadeIn(q.chips[2], shift=UP * 0.55), rate_func=linear, run_time=1.55)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(predict_picture(), question())
        self.wait(4.5)


class S08RevealOutlier(SpokenScene):
    def construct(self):
        picture = predict_picture()
        points, mean, med = picture[2], picture[4], picture[5]
        focus = picture[7]
        q = question()
        self.at("only the mean")
        q.chips[0][0].set_stroke(GOLD).set_fill(GOLD, opacity=1)
        q.chips[0][1].set_color(BG)
        self.add(picture, q)
        new_mean = mean_pointer(time_x(AFTER_MEAN))
        outlier_anchor = points[-1].get_center() + UP * 0.15
        tether = Line(outlier_anchor, mean[0].get_bottom() + UP * 0.04,
                      stroke_width=4, color=RED).set_opacity(0.8)
        self.play(Create(tether), run_time=0.42)
        self.play(Transform(mean, new_mean),
                  tether.animate.put_start_and_end_on(outlier_anchor, new_mean[0].get_bottom() + UP * 0.04),
                  run_time=0.94)
        self.at("score raises the sum")
        self.play(FadeOut(q), run_time=0.44)
        formula = label("mean = sum ÷ count", -3.27, 2.24, 34, GOLD)
        sum_cue = VGroup(surface(1.95, 0.66, 0.83, 2.24, GOLD_WELL, layer=-1),
                         label("sum ↑", 0.83, 2.24, 32))
        count_cue = VGroup(surface(3.95, 0.66, 3.97, 2.24, BRIGHT_SLATE, layer=-1),
                           label("count stays fixed", 3.97, 2.24, 32))
        self.play(FadeIn(formula), GrowFromEdge(sum_cue, DOWN), run_time=0.80)
        self.play(Indicate(points[-1], color=RED, scale_factor=1.45), run_time=0.80)
        self.at("the same number")
        self.play(FadeIn(count_cue), run_time=0.88)
        self.at("so the mean rises")
        self.play(Indicate(mean[0], color=GOLD, scale_factor=1.26), run_time=1.05)
        self.at("the median only")
        center = Circle(radius=0.223, color=TEAL, stroke_width=4).move_to(points[2])
        median_focus = surface(2.15, 2.65, time_x(TIME_MEDIAN), -1.16, TEAL_WELL, layer=-1)
        self.play(swap(focus, median_focus), Create(center), run_time=0.80)
        self.at("stayed in the cluster")
        self.play(Indicate(med[0], color=TEAL, scale_factor=1.19), run_time=0.95)
        self.at("comparing mean and")
        self.play(FadeOut(sum_cue), FadeOut(count_cue), FadeOut(formula), FadeOut(tether),
                  FadeOut(center), swap(median_focus, focus), run_time=0.85)
        self.play(Indicate(mean[0], color=GOLD, scale_factor=1.22),
                  Indicate(med[0], color=TEAL, scale_factor=1.22), run_time=1.45)
        self.finish()


class S09CensusMedian(SpokenScene):
    def construct(self):
        pic = predict_picture()
        pic[4].become(mean_pointer(time_x(AFTER_MEAN)))
        self.add(pic)
        plot, initial, households = income_world()
        med_x = plot.pt(np.median(initial), 0)[0]
        med = median_pointer(med_x, base=-1.08)
        title = heading("Median household income")
        source = label("U.S. Census Bureau", 0, 2.38, 31)
        tag = scope_tag("schematic spread", size=28, color=TEXT)
        self.at("that is why")
        self.play(FadeOut(pic[1]), FadeOut(pic[2]), FadeOut(pic[3]), FadeOut(pic[4]), FadeOut(pic[5]),
                  swap(pic[6], tag), FadeOut(pic[7]), FadeIn(plot), run_time=1.22)
        self.at("census bureau")
        self.play(LaggedStart(*(GrowFromCenter(d) for d in households), lag_ratio=0.13),
                  FadeIn(source), run_time=1.72)
        self.at("median household income")
        median_well = surface(4.34, 1.43, med_x, -1.68, TEAL_WELL, layer=-1)
        self.play(FadeIn(title), GrowFromEdge(med[0], DOWN), run_time=1.09)
        self.at("in 2024")
        year = label("2024 dollars", med_x, -2.04, 30)
        self.play(GrowFromEdge(median_well, UP), FadeIn(year), run_time=1.36)
        self.at("that was")
        amount = label("$83,730", med_x, -1.43, 44)
        self.play(Write(amount), run_time=1.60)
        self.at("adjusted for price")
        self.play(median_well.animate.set_fill("#357581"), Indicate(year, color=TEXT, scale_factor=1.10),
                  run_time=1.30)
        self.at("a small share")
        mean = mean_pointer(plot.pt(np.mean(initial), 0)[0])
        self.play(FadeIn(mean), households[-2].animate.set_color(RED),
                  households[-1].animate.set_color(RED), run_time=0.68)
        self.at("high incomes pulls")
        final = [*initial[:-2], 315000, 365000]
        for i in (-2, -1):
            households[i].generate_target()
            households[i].target.set_x(plot.pt(final[i], 0)[0])
        tail = outlier_trail(households[-2].get_x(), households[-1].target.get_x()).set_fill("#9E5054")
        self.play(MoveToTarget(households[-2]), MoveToTarget(households[-1]), GrowFromEdge(tail, LEFT),
                  Transform(mean, mean_pointer(plot.pt(np.mean(final), 0)[0])), run_time=2.33)
        self.at("stays at the middle")
        middle = Circle(radius=0.171, color=TEAL, stroke_width=4).move_to(households[len(final) // 2])
        self.play(Create(middle), FadeOut(tail), run_time=1.0)
        self.finish()


class S10Overlap(SpokenScene):
    def construct(self):
        sheets, plot, rows, means, names, rings = score_world()
        title = heading("Quiz scores")
        tag = scope_tag("schematic spread", size=28, color=TEXT)
        self.at("two means")
        self.add(sheets, plot, tag, title)
        self.play(FadeIn(means), run_time=1.0)
        self.at("scores from both groups")
        self.play(LaggedStart(*[
            AnimationGroup(GrowFromCenter(a), GrowFromCenter(b)) for a, b in zip(*rows)
        ], lag_ratio=0.21), run_time=2.60)
        self.at("suppose the quiz averages")
        self.play(Indicate(means[0], color=TEAL, scale_factor=1.35), run_time=1.0)
        self.at("81 % for")
        self.play(FadeIn(names[0]), sheets[0].animate.set_fill(TEAL_WELL), run_time=0.72)
        self.at("and 84 %")
        self.play(FadeIn(names[1]), sheets[1].animate.set_fill(GOLD_WELL),
                  Indicate(means[1], color=GOLD, scale_factor=1.35), run_time=1.05)
        self.at("both rooms span")
        end_brackets = VGroup(*[
            Line(at_point(row[0].get_x(), row[0].get_y() - 0.32),
                 at_point(row[-1].get_x(), row[-1].get_y() - 0.32),
                 color=col, stroke_width=4).set_opacity(0.72)
            for row, col in zip(rows, (TEAL, GOLD))
        ])
        lo, hi = max(min(QUIET), min(PLAYLIST)), min(max(QUIET), max(PLAYLIST))
        x0, x1 = plot.pt(lo, 0)[0], plot.pt(hi, 0)[0]
        overlap = VGroup(*(surface(x1 - x0 + 0.38, 0.46, (x0 + x1) / 2, row.get_y(),
                                   "#263444", layer=-1) for row in rows))
        self.play(*(GrowFromEdge(band, LEFT) for band in overlap),
                  Create(end_brackets, lag_ratio=0.15), run_time=1.13)
        self.at("some quiet room")
        self.play(FadeOut(end_brackets), run_time=0.35)
        self.play(Create(rings[0][0]), FadeIn(rings[0][1]), run_time=0.67)
        self.at("beat playlist")
        self.play(Create(rings[1][0]), FadeIn(rings[1][1]), FadeOut(overlap), run_time=0.97)
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        sheets, score_axis, rows, means, names, rings = score_world()
        title = heading("Quiz scores")
        tag = scope_tag("schematic spread", size=28, color=TEXT)
        sheets[0].set_fill(TEAL_WELL)
        sheets[1].set_fill(GOLD_WELL)
        self.add(sheets, score_axis, *rows, means, names, rings, title, tag)
        self.at("an average marks")
        mean_wells = VGroup(*(surface(0.78, 0.75, m.get_x(), m.get_y(), BRIGHT_SLATE, layer=-1)
                              for m in means))
        self.play(FadeOut(rings), FadeIn(mean_wells),
                  Indicate(means[0], color=TEAL, scale_factor=1.30),
                  Indicate(means[1], color=GOLD, scale_factor=1.30), run_time=1.26)
        self.at("never every person")
        self.play(LaggedStart(*[
            AnimationGroup(Indicate(a, color=TEAL, scale_factor=1.48),
                           Indicate(b, color=GOLD, scale_factor=1.48))
            for a, b in zip(*rows)
        ], lag_ratio=0.13), sheets[0].animate.set_fill(SLATE), sheets[1].animate.set_fill(SLATE), run_time=1.9)
        self.at("before trusting any")
        bar_axis = Plot((-4.92, 3.72, -2.45, 2.30), (0, 3), (0, 100),
                        yticks=[(0, "0%"), (50, "50%"), (100, "100%")],
                        color=TEXT, size=30, stroke=3)
        bar_axis.tick_labels[0].set_color(TEAL)
        bars = VGroup(filled_bar(bar_axis, 0.94, QUIET_MEAN, 1.82, TEAL),
                      filled_bar(bar_axis, 2.08, PLAYLIST_MEAN, 1.82, GOLD))
        labels = VGroup(*[
            label(f"{value:.0f}%", bar.get_x(), bar.get_top()[1] + 0.37, 37, color)
            for value, bar, color in zip((QUIET_MEAN, PLAYLIST_MEAN), bars, (TEAL, GOLD))
        ])
        groups = VGroup(label("Quiet room", bars[0].get_x(), -2.93, 30, TEAL),
                        label("Playlist", bars[1].get_x(), -2.93, 30, GOLD))
        clusters = [VGroup(*(Dot(at_point(bar.get_x(), bar.get_top()[1] - 0.15), radius=0.124, color=c)
                             for _ in group))
                    for bar, group, c in zip(bars, rows, (TEAL, GOLD))]
        self.play(FadeOut(mean_wells), run_time=0.75)
        self.at("check who got counted")
        self.play(FadeOut(names), FadeOut(means), FadeOut(score_axis), FadeOut(tag), run_time=0.56)
        self.play(ReplacementTransform(sheets, surface(12.48, 5.24, 0, -0.13)),
                  Transform(rows[0], clusters[0]), Transform(rows[1], clusters[1]), run_time=1.06)
        self.at("individual scores spread")
        self.play(FadeIn(bar_axis), FadeOut(rows[0]), FadeOut(rows[1]), GrowFromEdge(bars[0], DOWN),
                  GrowFromEdge(bars[1], DOWN), run_time=1.35)
        self.play(FadeIn(labels), FadeIn(groups), run_time=0.57)
        self.at("graph's axis")
        baseline = Line(bar_axis.pt(0, 0), bar_axis.pt(3, 0), color=RED, stroke_width=6)
        axis_well = surface(8.70, 0.45, -0.57, -2.45, RED_WELL, layer=-1)
        self.play(FadeIn(axis_well), Create(baseline), run_time=0.94)
        self.at("stretch that")
        low, high = [bar.get_top()[1] for bar in bars]
        bracket = VGroup(
            Line(at_point(2.18, low), at_point(3.25, low), color=TEXT, stroke_width=2.4),
            Line(at_point(2.18, high), at_point(3.25, high), color=TEXT, stroke_width=2.4),
            Line(at_point(3.25, low), at_point(3.25, high), color=TEXT, stroke_width=3),
        )
        gap = label("3-point gap", 4.72, (low + high) / 2, 30)
        gap_well = surface(2.60, 0.64, 4.72, (low + high) / 2, BRIGHT_SLATE, layer=-1)
        self.play(Create(bracket), FadeIn(gap_well), FadeIn(gap), run_time=0.55)
        self.finish()


class S12End(EndCard):
    LINE = "Check who was sampled and how scores spread around the average."
