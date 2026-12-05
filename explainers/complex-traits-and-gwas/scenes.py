"""Heritability Is About Variation.

BLUE: genetic differences, including additive, dominance, and interaction variance.
GREY: environment, total variation, and neutral diagram structure.
GOLD: questions and the scope of an estimate.
GREEN and RED retain their series meanings (functional evidence and confounding or
reduced portability). Neither is called for in this film.
"""
from math import comb

from bp_parts import *  # noqa: F403
from bp_style import EndCard

LESSON_TITLE = "Complex Traits, Heritability and GWAS"
FILM_TITLE = "Heritability Is About Variation"
QUESTION = "Will heritability rise, fall, or stay the same?"
PLOT_BOX = (-6.05, 5.75, -2.45, 2.78)
CROWD_X = np.linspace(-5.18, 5.18, 6)
CROWD_COUNTS = (3, 1, 4, 4, 5, 2)
ENV_START, ENV_PAUSE, ENV_HIGH, ENV_RESULT = 0.52, 0.93, 1.52, 1.10

# The lesson's fair-allele binomial example supplies the count classes. For the
# continuous model, sample many independent fair alleles with unequal effects.
# Convolving the resulting empirical scores with Gaussian noise gives the
# expected density across simulated environments, without resampling genotypes.
RNG = np.random.default_rng(184)
EFFECTS = np.linspace(0.65, 1.35, 18)
EFFECTS /= np.linalg.norm(EFFECTS)
GENETIC_VARIANCE = float(np.sum(EFFECTS**2))
SCORES = (2 * RNG.integers(0, 2, size=(90_000, len(EFFECTS)), dtype=np.int8) - 1) @ EFFECTS
EDGES = np.linspace(-7.0, 7.0, 561)
CENTERS = (EDGES[1:] + EDGES[:-1]) / 2
MASS = np.histogram(SCORES, bins=EDGES)[0] / len(SCORES)
DX = EDGES[1] - EDGES[0]


def density(environment_sd):
    # The narrow display kernel smooths the sampled genetic curve. It does
    # not enter the model's variance ratio.
    sd = np.hypot(environment_sd, 0.14)
    offsets = np.arange(-len(CENTERS) // 2, len(CENTERS) // 2 + 1) * DX
    kernel = np.exp(-0.5 * (offsets / sd) ** 2) / (np.sqrt(TAU) * sd)
    mid = len(kernel) // 2
    values = np.convolve(MASS, kernel)[mid:mid + len(MASS)]
    return lambda x: np.interp(x, CENTERS, values)


def silhouette(x, base, height, color=TEXT, opacity=0.77):
    """The same person glyph at the scales needed by the story."""
    p = lambda a, b: [x + height * a, base + height * b, 0]
    body = Polygon(
        *[p(a, b) for a, b in [
            (-0.10, 0.69), (-0.19, 0.64), (-0.25, 0.42), (-0.17, 0.39),
            (-0.12, 0.53), (-0.12, 0.34), (-0.16, 0.00), (-0.05, 0.00),
            (0.00, 0.29), (0.05, 0.00), (0.16, 0.00), (0.12, 0.34),
            (0.12, 0.53), (0.17, 0.39), (0.25, 0.42), (0.19, 0.64), (0.10, 0.69),
        ]],
        color=color, stroke_width=2.4, fill_opacity=opacity,
    )
    head = Circle(radius=0.132 * height, color=color, stroke_width=2.4,
                  fill_opacity=opacity).move_to(p(0, 0.857))
    return VGroup(body, head)


def crowd():
    return VGroup(*[
        silhouette(x, -0.60, 2.50 + 0.22 * count)
        for x, count in zip(CROWD_X, CROWD_COUNTS)
    ])


def allele_tile(x, y, width=0.65, height=0.24):
    return RoundedRectangle(width=width, height=height, corner_radius=height * 0.18,
                            color=BLUE, stroke_width=1.7, fill_opacity=0.83).move_to([x, y, 0])


def stacks(xs=CROWD_X, counts=CROWD_COUNTS, base=-2.26, width=0.65, height=0.24):
    return VGroup(*[
        VGroup(*[allele_tile(x, base + j * height * 1.23, width, height) for j in range(n)])
        for x, n in zip(xs, counts)
    ])


def count_plot():
    return Plot(box=PLOT_BOX, xr=(-4, 4), yr=(0, 0.46), color=GREY, stroke=3)


def trait_label():
    return T("Trait value", 30).move_to([-0.16, -2.94, 0])


def count_classes(plot, loci):
    """Exact binomial probabilities divided by the distance between classes."""
    dx = 2 / np.sqrt(loci)
    width = (plot.pt(dx, 0) - plot.pt(0, 0))[0] * 0.76
    result = VGroup()
    for k in range(loci + 1):
        x = (k - loci / 2) * dx
        if abs(x) > 3.9:
            continue
        frequency = comb(loci, k) / 2**loci
        h = plot.pt(x, frequency / dx)[1] - plot.y0
        bar = Rectangle(width=width, height=h, stroke_width=1, color=BLUE, fill_opacity=0.76)
        result.add(bar.move_to(plot.pt(x, 0) + UP * h / 2))
    return result


def distribution(plot, environment_sd, color, *, mean=0, fill=0.48, width=5, domain=None):
    fn = density(environment_sd)
    left, right = domain if domain else plot.xr
    curve = plot.curve(lambda x: fn(x - mean), x0=left, x1=right, color=color, width=width, n=141)
    area = Polygon(plot.pt(left, 0), *curve.get_anchors(), plot.pt(right, 0),
                   stroke_width=0, fill_color=color, fill_opacity=fill)
    return VGroup(area, curve)


def spread_bracket(left, right, y, color=GOLD, tips=0.15, width=4):
    a, b = np.array([left, y, 0]), np.array([right, y, 0])
    return VGroup(Line(a, b, color=color, stroke_width=width),
                  Line(a, a + UP * tips, color=color, stroke_width=width),
                  Line(b, b + UP * tips, color=color, stroke_width=width))


def allele_examples(unequal=False):
    dimensions = [(0.56, 0.27), (0.68, 0.43), (0.80, 0.62)] if unequal else [(0.62, 0.29)] * 3
    return VGroup(*[
        allele_tile(x, 1.70 + h / 2, width=w, height=h)
        for x, (w, h) in zip((-5.14, -4.31, -3.48), dimensions)
    ])


def effect_label(unequal=False):
    return T("Unequal effects" if unequal else "Discrete alleles", 30, BLUE).move_to([-4.31, 2.58, 0])


def breeze(plot, amount, levels=0.031):
    return VGroup(*[
        Arrow(plot.pt(x, levels), plot.pt(x + direction * amount, levels), buff=0,
              color=GREY, stroke_width=5, tip_length=0.15)
        for x, direction in [(-2.34, -1), (-0.71, -1), (0.71, 1), (2.34, 1)]
    ])


def ratio(environment_sd):
    return GENETIC_VARIANCE / (GENETIC_VARIANCE + environment_sd**2)


def environment_sd(ratio_value):
    return np.sqrt(GENETIC_VARIANCE * (1 / ratio_value - 1))


def prediction_people():
    xs = np.linspace(3.34, 5.99, 6)
    people = VGroup(*[silhouette(x, 2.29, 0.57 + 0.063 * n, opacity=0.64)
                      for x, n in zip(xs, CROWD_COUNTS)])
    return VGroup(people, stacks(xs, CROWD_COUNTS, base=1.95, width=0.22, height=0.055))


def prediction_world(tracker):
    p = count_plot()
    genetic = distribution(p, 0, BLUE, fill=0.39, width=4)
    total = always_redraw(lambda: distribution(p, environment_sd(tracker.get_value()), GREY,
                                               fill=0.58, width=6))
    arrows = always_redraw(lambda: breeze(p, 0.20 + 0.42 * environment_sd(tracker.get_value())))
    return VGroup(total, genetic, p, arrows, trait_label(), prediction_people(),
                  scope_tag("Computed simulation", size=28, color=TEXT))


def prediction_question():
    question = question_card(QUESTION, y=3.24, size=33, max_w=9.2).question.set_x(-1.57)
    plate = SurroundingRectangle(question, buff=0.17, corner_radius=0.12,
                                 color=GOLD, stroke_width=3, fill_color="#3C3940",
                                 fill_opacity=1).set_z_index(-1)
    return VGroup(plate, question)


def heritability_dial(tracker):
    center = np.array([4.64, 0.49, 0])
    gauge = dial(tracker, center=center, radius=1.27, label="Heritability", color=BLUE)
    gauge.remove(gauge[3])  # The film shows the direction of change without a worked value.
    sector = always_redraw(lambda: Sector(radius=1.24, start_angle=PI,
                                         angle=-PI * tracker.get_value(), arc_center=center,
                                         stroke_width=0, fill_color=BLUE, fill_opacity=0.39))
    gauge.add_to_back(sector)
    return gauge


COMPONENTS = (
    ("Additive", -4.56, BLUE, 2.56),
    ("Dominance", -1.52, BLUE, 1.14),
    ("Interaction", 1.52, BLUE, 0.82),
    ("Environment", 4.56, GREY, 1.61),
)


def variance_container(index, extra=0):
    name, x, color, height = COMPONENTS[index]
    w = 2.55 + extra
    x += extra / 2
    floor = -1.51
    frame = RoundedRectangle(width=w, height=3.15, corner_radius=0.14, color=color,
                             stroke_width=3, fill_opacity=0.12).move_to([x, floor + 1.575, 0])
    h = height + 0.79 * extra
    if index == 1:
        fill = Rectangle(width=w - 0.36, height=h, color=color, stroke_width=3, fill_opacity=0.15)
    elif index == 2:
        fill = VGroup(*[Dot(radius=0.092, color=color).move_to(
            [(c - 3) * 0.29, (r - 0.5) * 0.26, 0]) for r in range(2) for c in range(7)])
    else:
        fill = Rectangle(width=w - 0.36, height=h, stroke_width=0, fill_color=color, fill_opacity=0.78)
    fill.move_to([x, floor + 0.16 + h / 2, 0])
    label = place_label(T(name, 30, color), frame, dirs=(DOWN,), buff=0.22)
    return VGroup(frame, fill, label)


def variance_world():
    return VGroup(*[variance_container(i) for i in range(len(COMPONENTS))])


def total_bracket(extra=0):
    return spread_bracket(-5.84, 5.84 + extra, -2.44, GREY, 0.19, width=8)


def variance_note():
    return scope_tag("Simplified model", size=28, color=TEXT)


def ratio_formula(letter, numerator):
    prefix = T(f"{letter}² =", 52)
    if numerator == "A":
        top = MarkupText('V<span rise="-5000" size="smaller">A</span>', font=FONT, font_size=40, color=BLUE)
    else:
        top = MarkupText('V<span rise="-5000" size="smaller">G</span>', font=FONT, font_size=40, color=BLUE)
    bottom = MarkupText('V<span rise="-5000" size="smaller">P</span>', font=FONT, font_size=40, color=TEXT)
    fraction = VGroup(top, Line(LEFT * 0.44, RIGHT * 0.44, color=TEXT, stroke_width=3), bottom)
    fraction.arrange(DOWN, buff=0.085)
    return VGroup(prefix, fraction).arrange(RIGHT, buff=0.28).move_to([0.1, 2.82, 0])


class S01Hook(SpokenScene):
    def construct(self):
        one = silhouette(-3.2, -2.6, 5.53)
        prompt = T("How much of your\nheight came from genes?", 45, GOLD, weight=SEMIBOLD,
                   line_spacing=0.8).move_to([1.98, 0.56, 0])
        self.add(one)
        self.at("If height is highly")
        self.play(FadeIn(prompt, shift=UP * 0.18), run_time=0.9)
        self.at("does that tell")
        proposed = Rectangle(width=0.18, height=5.48, color=GOLD,
                             fill_opacity=0.83, stroke_width=0).move_to([-5.29, 0.14, 0])
        self.play(GrowFromEdge(proposed, DOWN), run_time=2.78)
        # The aligner transcribes the one-word spoken "No" as "Now".
        self.at("Now")
        no = T("No.", 52, GOLD, weight=BOLD).move_to(prompt)
        self.play(swap(prompt, no), FadeOut(proposed), run_time=0.76)
        self.at("heritability describes differences")
        many = crowd()
        self.play(ReplacementTransform(one, many[1]), FadeOut(no), run_time=1.1)
        self.play(LaggedStart(*[
            FadeIn(many[i], shift=(LEFT if i <= 2 else RIGHT) * 1.12)
            for i in (0, 5, 2, 4, 3)
        ], lag_ratio=0.17), run_time=2.55)
        self.at("our picture begins")
        tag = scope_tag(size=28, color=TEXT)
        self.play(FadeIn(tag), run_time=0.70)
        self.finish()


class S02Title(TitleCard):
    TITLE = FILM_TITLE
    LESSON = LESSON_TITLE

    def construct(self):
        self.add(crowd(), scope_tag(size=28, color=TEXT))
        title = T(self.TITLE, 51, font=TITLE_FONT).move_to([-0.20, 3.38, 0])
        self.play(FadeIn(title, shift=UP * 0.10), run_time=0.47)
        self.wait(0.64)
        p = count_plot()
        seed = Line([-0.37, 3.38, 0], [-0.03, 3.38, 0], color=GOLD, stroke_width=4)
        self.play(FadeTransform(title, seed), run_time=0.38)
        self.play(ReplacementTransform(seed, p.axes[0]), run_time=0.45)


class S03Tiles(SpokenScene):
    def construct(self):
        people = crowd()
        p = count_plot()
        tag = scope_tag(size=28, color=TEXT)
        self.add(people, p.axes[0], tag)
        tiles = stacks()
        self.at("Each person inherits")
        # Show one contribution arriving at every individual before naming it.
        self.play(LaggedStart(*[FadeIn(stack[0], shift=DOWN * 0.75) for stack in tiles],
                              lag_ratio=0.19), run_time=2.50)
        self.at("Give each small effect")
        tile_label = T("Small-effect alleles", 33, BLUE).move_to([0, 3.39, 0])
        self.play(FadeIn(tile_label), run_time=0.63)
        self.play(LaggedStart(*[
            FadeIn(tile, shift=DOWN * 0.68) for stack in tiles for tile in list(stack)[1:]
        ], lag_ratio=0.07), run_time=3.05)
        self.at("Few people collect")
        order = np.argsort(CROWD_COUNTS, kind="stable")
        self.play(FadeOut(tile_label),
                  *[people[i].animate.set_x(CROWD_X[j]) for j, i in enumerate(order)],
                  *[tiles[i].animate.set_x(CROWD_X[j]) for j, i in enumerate(order)],
                  run_time=1.57)
        ends = VGroup(tiles[order[0]], tiles[order[-1]])
        self.play(Indicate(ends, color=BLUE, scale_factor=1.10), run_time=1.11)
        self.at("Most gather combinations")
        coarse = count_classes(p, 6)
        icons = VGroup(*[
            silhouette(p.pt((n - 3) * 2 / np.sqrt(6), 0)[0],
                       p.y0 + 0.12 + 0.49 * int(i == 3), 0.47, BLUE)
            for i, n in enumerate(CROWD_COUNTS)
        ])
        self.play(*[ReplacementTransform(person, icon) for person, icon in zip(people, icons)],
                  FadeOut(tiles), Create(p.axes[1]), run_time=1.22)
        self.play(FadeOut(icons), GrowFromEdge(coarse, DOWN), run_time=1.05)
        self.at("With more loci")
        fine = count_classes(p, 18)
        self.play(ReplacementTransform(coarse, fine), run_time=3.32)
        self.at("although every allele")
        examples = allele_examples()
        self.play(LaggedStart(*[FadeIn(tile, shift=DOWN * 0.55) for tile in examples],
                              lag_ratio=0.26), run_time=1.65)
        self.play(FadeIn(effect_label()), run_time=0.79)
        self.finish()


class S04Curve(SpokenScene):
    def construct(self):
        p = count_plot()
        bars = count_classes(p, 18)
        tag = scope_tag(size=28, color=TEXT)
        examples = allele_examples()
        label = effect_label()
        self.add(p, bars, tag, examples, label)
        self.at("environmental differences")
        arrows = breeze(p, 0.69, levels=0.021)
        classes = range(3, 16)
        dx = 2 / np.sqrt(18)
        shifts = np.array([-0.54, 0.39, -0.38, 0.48, 0.40, -0.63, 0.52,
                           -0.50, 0.48, -0.37, 0.60, 0.49, -0.36])
        dots = VGroup(*[Dot(p.pt((k - 9) * dx, comb(18, k) / (2**18 * dx) + 0.020),
                            radius=0.125, color=TEXT) for k in classes])
        self.play(FadeOut(examples), FadeOut(label), FadeIn(dots),
                  LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.11), run_time=1.13)
        self.play(*[d.animate.shift(RIGHT * shift) for d, shift in zip(dots, shifts)],
                  run_time=2.96)
        self.at("The separate allele count")
        genetic = distribution(p, 0, BLUE, fill=0.47, width=4)
        thin_environment = 0.28
        total = distribution(p, thin_environment, GREY, fill=0.58, width=6)
        trait = trait_label()
        self.play(FadeOut(bars), FadeOut(arrows), FadeOut(dots), FadeIn(trait),
                  FadeIn(genetic[0]), Create(genetic[1]), run_time=1.83)
        self.at("blur into a continuous")
        self.play(FadeIn(total[0]), Create(total[1]), run_time=2.63)
        self.bring_to_front(genetic)
        self.at("This curve is computed")
        sim_tag = scope_tag("Computed simulation", size=28, color=TEXT)
        self.play(swap(tag, sim_tag), genetic[0].animate.set_fill(opacity=0.74), run_time=1.10)
        self.at("from many small")
        examples = allele_examples()
        self.play(LaggedStart(*[FadeIn(tile, shift=DOWN * 0.53) for tile in examples],
                              lag_ratio=0.29), run_time=1.96)
        self.at("then widened by")
        self.play(Transform(total, distribution(p, ENV_START, GREY, fill=0.58, width=6)),
                  genetic[0].animate.set_fill(opacity=0.39), run_time=3.32)
        self.at("The picture is a model")
        self.play(Transform(examples, allele_examples(unequal=True)), run_time=2.32)
        self.play(FadeIn(effect_label(unequal=True)), run_time=0.88)
        self.finish()


class S05Variance(SpokenScene):
    def construct(self):
        p = count_plot()
        total = distribution(p, ENV_START, GREY, fill=0.58, width=6)
        genetic = distribution(p, 0, BLUE, fill=0.39, width=4)
        trait = trait_label()
        tag = scope_tag("Computed simulation", size=28, color=TEXT)
        effects = allele_examples(unequal=True)
        label = effect_label(unequal=True)
        self.add(p, trait, total, genetic, tag, effects, label)
        self.at("Variance measures spread")
        mean = DashedLine(p.pt(0, 0), p.pt(0, 0.375), color=TEXT, stroke_width=5)
        spread = spread_bracket(-2.92, 2.62, -1.93, GREY, width=8)
        mean_label = T("Population mean", 29).move_to([-0.15, 2.64, 0])
        reach = ValueTracker(0.075)
        sampled = always_redraw(lambda: distribution(
            p, ENV_START, TEXT, fill=0.20, width=0, domain=(-reach.get_value(), reach.get_value()))[0])
        self.play(FadeOut(effects), FadeOut(label), Create(mean), run_time=0.87)
        self.add(sampled)
        self.play(reach.animate.set_value(1.88), GrowFromCenter(spread), FadeIn(mean_label),
                  run_time=2.34)
        self.at("We can partition")
        boxes = variance_world()
        note = variance_note()
        curves = VGroup(total, genetic)
        overview = curves.copy().stretch_to_fit_height(1.15).stretch_to_fit_width(5.4)
        overview.move_to([0, 2.66, 0])
        sampled.clear_updaters()
        self.play(FadeOut(mean_label), run_time=0.38)
        self.play(FadeOut(p), FadeOut(trait), ReplacementTransform(curves, overview),
                  FadeOut(mean), FadeOut(spread), FadeOut(sampled), swap(tag, note), run_time=0.98)
        for cue, box, duration in zip(("additive dominance", "dominance", "interaction", "environmental components"),
                                      boxes, (0.85, 1.24, 0.52, 1.30)):
            self.at(cue)
            self.play(FadeIn(box[0]), GrowFromEdge(box[1], DOWN), FadeIn(box[2]), run_time=duration)
        self.at("The additive part")
        self.play(FadeOut(overview), *select_variance(boxes, (0,)), run_time=1.65)
        self.at("helps predict resemblance")
        pair = VGroup(silhouette(-5.0, 1.88, 1.43, BLUE),
                      silhouette(-4.1, 1.88, 1.08, BLUE))
        family = T("Parent–offspring resemblance", 30).move_to([-0.6, 2.53, 0])
        self.play(LaggedStart(*[FadeIn(i, shift=UP * 0.25) for i in pair], lag_ratio=0.35),
                  run_time=1.35)
        self.play(FadeIn(family), run_time=0.63)
        self.at("The components add")
        bracket = total_bracket()
        total_label = T("Total phenotypic variance", 30).move_to([0.0, -2.91, 0])
        self.play(FadeOut(family), FadeOut(pair), GrowFromCenter(bracket), run_time=1.35)
        self.at("under the model's stated")
        self.play(FadeIn(total_label),
                  *[box[0].animate.set_fill(opacity=0.28) for box in boxes], run_time=0.96)
        self.play(*[box[0].animate.set_fill(opacity=0.12) for box in boxes], run_time=0.96)
        self.finish()


def select_variance(boxes, indices, opacity=0.38):
    return [box[0].animate.set_fill(opacity=opacity if i in indices else 0.12)
            for i, box in enumerate(boxes)]


class S06Ratios(SpokenScene):
    def construct(self):
        boxes = variance_world()
        total = total_bracket()
        note = variance_note()
        total_label = T("Total phenotypic variance", 30).move_to([0.0, -2.91, 0])
        self.add(boxes, total, total_label, note)
        self.at("Narrow sense heritability")
        numerator = spread_bracket(-5.84, -3.28, 1.99, BLUE, -0.16, width=8)
        narrow = ratio_formula("h", "A")
        self.play(GrowFromCenter(numerator), *select_variance(boxes, (0,)), run_time=1.43)
        self.at("divides additive variants")
        self.play(FadeIn(narrow[0]), FadeIn(narrow[1][0]), run_time=1.40)
        self.at("total phenotypic variants")
        self.play(FadeIn(narrow[1][1:]), *select_variance(boxes, (0, 1, 2, 3)), run_time=1.73)
        self.at("Broad sense heritability")
        broad = ratio_formula("H", "G")
        self.play(Transform(numerator, spread_bracket(-5.84, 2.80, 1.99, BLUE, -0.16, width=8)),
                  *select_variance(boxes, (0, 1, 2)), run_time=1.65)
        self.at("all genetic variants")
        self.play(swap(narrow[0], broad[0]), swap(narrow[1][0], broad[1][0]), run_time=1.40)
        self.at("the same total")
        self.play(*select_variance(boxes, (0, 1, 2, 3)), run_time=1.26)
        self.at("These ratios have")
        self.play(FadeOut(narrow[1][1:]), FadeOut(broad[0]), FadeOut(broad[1][0]),
                  FadeOut(numerator), *select_variance(boxes, ()), run_time=1.44)
        unitless = T("Unitless ratios", 36).move_to([-2.50, 2.65, 0])
        self.play(FadeIn(unitless), run_time=0.86)
        self.at("belong to the population")
        pop = T("Measured population", 34, GOLD).move_to(unitless)
        sample = prediction_people()[0].copy().scale(1.44).move_to([2.59, 2.68, 0])
        self.play(swap(unitless, pop), LaggedStart(*[FadeIn(m, shift=UP * 0.30) for m in sample],
                                                   lag_ratio=0.19), run_time=1.93)
        self.at("Changing the environment")
        self.play(FadeOut(sample), FadeOut(pop), run_time=0.59)
        self.play(Transform(boxes[3], variance_container(3, extra=0.55)),
                  Transform(total, total_bracket(extra=0.55)), run_time=2.32)
        self.at("allele frequencies stay")
        self.play(GrowFromCenter(numerator), *select_variance(boxes, (0, 1, 2)), run_time=1.81)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        h = ValueTracker(ratio(ENV_START))
        world = prediction_world(h)
        self.add(*world[:5], world[6])
        self.at("Keep every genetic tile")
        self.play(FadeIn(world[5][0], shift=LEFT * 0.40), run_time=1.18)
        self.play(FadeIn(world[5][1]), run_time=1.28)
        self.at("Now make the environmental")
        self.play(h.animate.set_value(ratio(ENV_PAUSE)), run_time=2.81)
        self.at("Will heritability rise")
        card = prediction_question()
        self.play(FadeIn(card[1]), run_time=1.23)
        self.at("stay the same", lead=-1.10)
        self.play(FadeIn(card[0]), run_time=0.55, rate_func=linear)
        self.add(card)
        self.finish()


class S08Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        world = prediction_world(ValueTracker(ratio(ENV_PAUSE)))
        self.add(*world, prediction_question())
        self.wait(4.5)


class S09Reveal(SpokenScene):
    def construct(self):
        h = ValueTracker(ratio(ENV_PAUSE))
        world = prediction_world(h)
        q = prediction_question()
        self.add(*world, q)
        self.at("The total spread grows")
        self.play(FadeOut(q), run_time=0.42)
        gauge = heritability_dial(h)
        self.play(FadeIn(gauge), run_time=0.49)
        self.play(h.animate.set_value(ratio(1.27)), run_time=2.90, rate_func=linear)
        self.at("so heritability falls")
        self.play(h.animate.set_value(ratio(ENV_HIGH)), run_time=2.16, rate_func=linear)
        self.at("Reverse the change")
        self.play(h.animate.set_value(ratio(0.39)), run_time=4.14)
        self.at("A ratio changes")
        self.play(h.animate.set_value(ratio(ENV_RESULT)), run_time=2.79)
        self.at("the other does not")
        fixed = T("Fixed genetic variance", 30, BLUE).move_to([-3.63, 2.26, 0])
        self.play(FadeIn(fixed), world[1][0].animate.set_fill(opacity=0.60), run_time=1.42)
        self.finish()


def faded_population():
    people = crowd()
    for i, individual in enumerate(people):
        individual.set_opacity(0.17 if i < 3 else 0.065)
    return people


def population_label():
    return T("Heritability", 36, GOLD).move_to([-3.57, 3.08, 0])


def person_at_height(height):
    return silhouette(0, -2.56, height, opacity=0.90)


def person_height_marker(height):
    y = -2.56 + height * 0.99
    a, b = np.array([1.86, -2.56, 0]), np.array([1.86, y, 0])
    return VGroup(Line(a, b, color=GREY, stroke_width=4),
                  Line(a + LEFT * 0.16, a + RIGHT * 0.16, color=GREY, stroke_width=4),
                  Line(b + LEFT * 0.16, b + RIGHT * 0.16, color=GREY, stroke_width=4))


def environment_label():
    return T("Environment", 34, GREY).move_to([3.95, 0.12, 0])


class S10Person(SpokenScene):
    def construct(self):
        h = ValueTracker(ratio(ENV_RESULT))
        prior = prediction_world(h)
        prior[1][0].set_fill(opacity=0.60)
        gauge = heritability_dial(h)
        fixed = T("Fixed genetic variance", 30, BLUE).move_to([-3.63, 2.26, 0])
        self.add(*prior, gauge, fixed)
        self.at("That is why heritability")
        people = crowd()
        self.play(FadeOut(gauge), FadeOut(fixed), run_time=0.46)
        self.play(FadeOut(prior), FadeIn(people), run_time=0.94)
        lone = person_at_height(4.47)
        ghost = faded_population()
        topic = population_label()
        self.at("divide one person's height")
        self.play(ReplacementTransform(people[2], lone),
                  *[ReplacementTransform(people[i], ghost[i]) for i in (0, 1, 3, 4, 5)],
                  FadeIn(ghost[2]), FadeIn(topic), run_time=1.77)
        self.at("into genetic and environmental")
        bottom = Rectangle(width=0.82, height=1.57, color=GREY, stroke_width=0, fill_opacity=0.86)
        upper = Rectangle(width=0.82, height=2.16, color=BLUE, stroke_width=0, fill_opacity=0.86)
        proposal = VGroup(upper, bottom).arrange(DOWN, buff=0.05).move_to([2.40, -0.20, 0])
        genes = place_label(T("Genetic %", 32, BLUE), upper, dirs=(RIGHT,), buff=0.25)
        env = place_label(T("Environmental %", 32, GREY), bottom, dirs=(RIGHT,), buff=0.25)
        qm = T("?", 48, GOLD).move_to([4.05, 2.08, 0])
        self.play(GrowFromEdge(proposal, DOWN), run_time=1.19)
        self.play(FadeIn(genes), FadeIn(env), FadeIn(qm), run_time=0.91)
        self.at("One person has")
        self.play(FadeOut(proposal), FadeOut(genes), FadeOut(env), FadeOut(qm), run_time=0.95)
        height = person_height_marker(4.47)
        person_label = T("One phenotype", 33).move_to([3.99, -0.20, 0])
        self.play(Create(height), FadeIn(person_label), run_time=1.21)
        self.at("population variance")
        self.play(Indicate(topic, color=GOLD, scale_factor=1.06), run_time=1.32)
        self.at("High heritability also")
        env_label = environment_label()
        self.play(swap(person_label, env_label), run_time=0.9)
        self.play(Transform(lone, person_at_height(5.42)), Transform(height, person_height_marker(5.42)),
                  run_time=2.77)
        self.finish()


def group_trays(shift=0):
    result = VGroup()
    for y, name, mean in [(0.43, "Group A", 0), (-2.55, "Group B", shift)]:
        tray = RoundedRectangle(width=12.32, height=2.38, corner_radius=0.14,
                                stroke_color=GREY, stroke_width=2, fill_opacity=0
                                ).move_to([0, y + 0.98, 0])
        plot = Plot(box=(-3.77, 5.72, y, y + 1.99), xr=(-4.3, 5.0), yr=(0, 0.46),
                    stroke=2)
        curve = distribution(plot, 0.22, BLUE, mean=mean, fill=0.48)
        label = T(name, 30).move_to([-4.94, y + 1.02, 0])
        x = plot.pt(mean, 0)[0]
        mean_line = Line([x, y, 0], [x, y + 1.82, 0], color=TEXT, stroke_width=6.5)
        result.add(VGroup(tray, plot, curve, label, mean_line))
    return result


GROUP_SHIFT = 1.75


def group_comparison(x0, x1):
    gap = spread_bracket(x0, x1, -0.03, GOLD, 0.12, width=6)
    question = T("?", 35, GOLD, weight=BOLD).move_to([x1 + 0.35, -0.015, 0])
    return VGroup(gap, question)


def within_group(tray, mean):
    plot = tray[1]
    shade = distribution(plot, 0.22, BLUE, mean=mean, fill=0.73, width=0,
                         domain=(mean - 1.55, mean + 1.55))[0]
    y = plot.y0 + 0.23
    return VGroup(shade, spread_bracket(plot.pt(mean - 1.55, 0)[0],
                                        plot.pt(mean + 1.55, 0)[0], y, BLUE, width=6))


def group_environment():
    arrow = Arrow([2.17, 3.33, 0], [5.46, 3.33, 0],
                  color=GREY, buff=0, stroke_width=8, tip_length=0.23)
    return VGroup(arrow, T("Environment", 30, GREY).move_to([0.45, 3.33, 0]))


class S11Groups(SpokenScene):
    def construct(self):
        prior = VGroup(faded_population(), person_at_height(5.42), population_label(),
                       person_height_marker(5.42), environment_label())
        self.add(*prior)
        trays = group_trays()
        tag = scope_tag("Schematic analogy", size=28, color=TEXT)
        self.at("The same limit applies")
        self.play(FadeOut(prior[-1]), FadeOut(prior[2]), run_time=0.42)
        self.play(FadeOut(prior[:2]), FadeOut(prior[3]), FadeIn(trays[0][:4]), run_time=0.93)
        self.play(TransformFromCopy(trays[0][2], trays[1][2]),
                  FadeIn(trays[1][:2]), FadeIn(trays[1][3]), FadeIn(tag), run_time=1.55)
        self.at("large genetic share")
        a_width, b_width = (within_group(tray, 0) for tray in trays)
        self.play(LaggedStart(FadeIn(a_width), FadeIn(b_width), lag_ratio=0.37), run_time=2.65)
        self.at("difference between their averages")
        self.play(LaggedStart(*(GrowFromEdge(tray[4], DOWN) for tray in trays), lag_ratio=0.23),
                  run_time=2.20)
        self.at("Different environments")
        arrow, env = group_environment()
        self.play(GrowArrow(arrow), FadeIn(env), run_time=1.17)
        self.at("shift whole distributions")
        shifted = group_trays(GROUP_SHIFT)[1]
        comparison = group_comparison(trays[0][4].get_x(), shifted[4].get_x())
        self.play(Transform(trays[1][2], shifted[2]), Transform(trays[1][4], shifted[4]),
                  Transform(b_width, within_group(shifted, GROUP_SHIFT)), run_time=2.38)
        self.play(Create(comparison[0]), FadeIn(comparison[1]), run_time=0.66)
        self.at("still explain variation")
        self.play(a_width[0].animate.set_fill(opacity=0.89), b_width[0].animate.set_fill(opacity=0.89),
                  trays[0][2][0].animate.set_fill(opacity=0.25),
                  trays[1][2][0].animate.set_fill(opacity=0.25), run_time=2.26)
        self.finish()


def twin_people():
    frames = VGroup()
    for x, label, heights in [(-3.05, "Identical twins", (2.0, 2.0)),
                               (2.83, "Fraternal twins", (2.0, 1.66))]:
        pair = VGroup(*[silhouette(x + dx, 0.33, h, BLUE, 0.76)
                        for dx, h in zip((-0.72, 0.72), heights)])
        frames.add(VGroup(pair, T(label, 32).move_to([x, 2.69, 0])))
    return frames


def twin_population():
    p = Plot(box=(-5.69, 5.69, -2.67, -1.12), xr=(-4, 4), yr=(0, 0.46), stroke=2)
    return distribution(p, ENV_START, GREY, fill=0.44, width=3)


def twin_scope():
    return T("Sampled population + environment", 34, GOLD).move_to([0, -3.27, 0])


def twin_additive_box():
    box = variance_container(0)
    box[0:2].scale(0.45).move_to([4.55, -0.78, 0])
    box[2].move_to([4.55, -1.78, 0])
    return box


def similarity_band(x, y, length, *, track=True):
    active = Rectangle(width=length, height=0.21, stroke_width=0,
                       fill_color=BLUE, fill_opacity=0.81).move_to([x + length / 2, y, 0])
    background = Rectangle(width=3.5, height=0.21, stroke_width=0,
                           fill_color=GREY, fill_opacity=0.29).move_to([x + 1.75, y, 0])
    return VGroup(background, active) if track else active


def difference_band(length, color):
    return Rectangle(width=length, height=0.25, stroke_width=0,
                     fill_color=color, fill_opacity=0.87).move_to([-0.875 + length / 2, -0.44, 0])


class S12Twins(SpokenScene):
    def construct(self):
        pop = twin_population()
        pairs = twin_people()
        tag = scope_tag(size=28, color=TEXT)
        trays = group_trays(GROUP_SHIFT)
        comp = group_comparison(trays[0][4].get_x(), trays[1][4].get_x())
        widths = VGroup(within_group(trays[0], 0), within_group(trays[1], GROUP_SHIFT))
        for tray, width in zip(trays, widths):
            tray[2][0].set_fill(opacity=0.25)
            width[0].set_fill(opacity=0.89)
        old_env = group_environment()
        old_tag = scope_tag("Schematic analogy", size=28, color=TEXT)
        self.add(trays, comp, widths, old_env, old_tag)
        self.at("Twin studies estimate")
        self.play(FadeOut(trays), FadeOut(comp), FadeOut(widths), FadeOut(old_env),
                  swap(old_tag, tag), FadeIn(pop), run_time=1.13)
        self.play(LaggedStart(*[FadeIn(pair[0], shift=UP * 0.31) for pair in pairs],
                              lag_ratio=0.31), run_time=1.20)
        self.play(FadeIn(pairs[0][1]), FadeIn(pairs[1][1]), run_time=0.57)
        self.at("comparing pair similarities")
        bands = VGroup(similarity_band(-4.80, -0.09, 3.49), similarity_band(1.08, -0.09, 3.49))
        self.play(*[Create(b) for b in bands], run_time=1.27)
        self.at("Under their assumptions")
        assumptions = boxed_label("Equal environments · Additive effects · Random mating",
                                  GOLD, size=28, pad=0.115).move_to([-0.26, 3.34, 0])
        self.play(FadeIn(assumptions), run_time=0.82)
        self.at("extra similarity")
        self.play(Transform(bands[0], similarity_band(-4.80, -0.09, 2.45)),
                  Transform(bands[1], similarity_band(1.08, -0.09, 1.575)), run_time=2.31)
        self.at("over fraternal twins")
        # Overlay against the same origin, in two rows, to expose the difference.
        aligned = VGroup(similarity_band(-2.45, -0.13, 2.45, track=False),
                         similarity_band(-2.45, -0.70, 1.575, track=False))
        self.play(FadeOut(bands[0][0]), FadeOut(bands[1][0]),
                  ReplacementTransform(bands[0][1], aligned[0]),
                  ReplacementTransform(bands[1][1], aligned[1]), run_time=1.49)
        gap = difference_band(0.875, GOLD)
        gap_label = T("Extra similarity", 31, GOLD).move_to([1.96, -0.49, 0])
        self.play(GrowFromEdge(gap, LEFT), FadeIn(gap_label), run_time=1.86)
        self.at("Doubling that gap")
        double = difference_band(1.75, BLUE)
        times = T("×2", 39, BLUE).move_to([1.66, -0.44, 0])
        self.play(swap(gap_label, times), Transform(gap, double), run_time=0.70)
        self.wait(1.10)
        additive_box = twin_additive_box()
        self.play(FadeOut(times), FadeOut(aligned), run_time=0.34)
        self.play(FadeIn(additive_box[0]), ReplacementTransform(gap, additive_box[1]),
                  FadeIn(additive_box[2]), run_time=1.06)
        self.at("The estimate still describes")
        self.play(FadeOut(assumptions), FadeOut(tag),
                  Create(spread_bracket(-5.0, 5.0, -2.82, GOLD, 0.09)), run_time=1.33)
        self.at("sampled population and environment")
        self.play(FadeIn(twin_scope()), run_time=1.28)
        self.finish()


class S13Rule(SpokenScene):
    def construct(self):
        pop = twin_population()
        pairs = twin_people()
        scope = twin_scope()
        bracket = spread_bracket(-5.0, 5.0, -2.82, GOLD, 0.09)
        additive_box = twin_additive_box()
        self.add(pop, pairs, scope, bracket, additive_box)
        self.at("Many small Mendelian effects")
        people = crowd()
        self.play(FadeOut(pairs[0][1]), FadeOut(pairs[1][1]), FadeOut(pop), FadeOut(bracket),
                  FadeOut(scope), FadeOut(additive_box), run_time=0.60)
        twins = (*pairs[0][0], *pairs[1][0])
        self.play(*(ReplacementTransform(twin, person) for twin, person in zip(twins, people[1:-1])),
                  FadeIn(people[0]), FadeIn(people[-1]), run_time=1.65)
        self.at("create smooth variation")
        p = count_plot()
        total = distribution(p, ENV_START, GREY, fill=0.58, width=6)
        blue = distribution(p, 0, BLUE, fill=0.39, width=4)
        plot = VGroup(total, blue)
        self.play(FadeOut(people, shift=DOWN * 0.66), FadeIn(p), FadeIn(plot), run_time=1.69)
        self.at("heritability asks only")
        inset = plot.copy().stretch_to_fit_height(1.18).stretch_to_fit_width(5.46).move_to([0, 2.67, 0])
        self.play(Transform(plot, inset), FadeOut(p), run_time=1.80)
        self.at("variation is partitioned")
        boxes = variance_world()
        self.play(LaggedStart(*[FadeIn(box, shift=DOWN * 0.46) for box in boxes], lag_ratio=0.17),
                  run_time=2.02)
        self.at("Keep the scope attached")
        scope_card = boxed_label("Population + environment", GOLD, size=34).move_to([0, -3.16, 0])
        self.play(GrowFromCenter(total_bracket()), FadeIn(scope_card), run_time=1.50)
        self.finish()


class S14End(EndCard):
    LINE = "Heritability describes variation in a population and environment, never a person."
