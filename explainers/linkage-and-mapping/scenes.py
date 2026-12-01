"""When Four Classes Refuse to Be Equal.

BLUE and YELLOW show the two homologues and the origins of their segments.
GREEN marks parental classes, RED recombinants and candidate crossover sites,
TEAL recombination frequency and the genetic map, and GREY the tester and DNA ruler.
"""
from bp_parts import *
from bp_style import EndCard


CHROM_LEFT, CHROM_RIGHT = -5.72, 5.72
MARK_LEFT, MARK_NEAR, MARK_WIDE, MARK_FAR = -2.75, 1.30, 3.05, 4.30
PAIR_ROWS = (2.69, 1.54)
CHROMATID_ROWS = (2.88, 2.16, 1.43, 0.71)
BIN_X = (-4.65, -1.55, 1.55, 4.65)
BIN_BOTTOM, BIN_TOP, BIN_WIDTH = -2.44, -0.06, 2.62
BIN_TAG_Y = -2.76
BIN_COLORS = (GREEN, GREEN, RED, RED)
ALLELES = (("A", "B"), ("a", "b"), ("A", "b"), ("a", "B"))
ORIGINS = ((BLUE, BLUE), (YELLOW, YELLOW), (BLUE, YELLOW), (YELLOW, BLUE))
HOOK_START = (0.77, 0.77, 0.26, 0.26)
HOOK_END = (1.91, 1.91, 0.65, 0.65)
OBSERVED = (2.04, 2.04, 0.73, 0.73)
REVEALED = (2.04, 2.04, 1.28, 1.28)
WELL = "#29374C"
NUMERATOR = "#63363D"
DENOMINATOR = "#354A60"
MAP_FILL = "#234E58"
SAMPLE_X = (-4.7, -3.0, -1.3, 0.4, 2.1, 3.8, 5.5)
QUESTION = "Which pair of bins gains share?"
QUESTION_STYLE = dict(y=-3.36, size=32, max_w=11.8, left=-5.87)
PAUSE_SECONDS = 4.5


def p(x, y):
    return np.array((x, y, 0.0))


def block(width, height, color, x, y):
    return Rectangle(width=width, height=height, stroke_width=0,
                     fill_color=color, fill_opacity=1).move_to(p(x, y))


def marker(x, y, allele):
    return VGroup(Dot(p(x, y), radius=0.058, color=BG),
                  T(allele, 32, BG, weight=BOLD).move_to(p(x + 0.24, y))).set_z_index(2)


def muted(color, amount=0.44):
    return interpolate_color(ManimColor(color), ManimColor(BG), amount)


def tint_chromosome(row, class_id, amount=0):
    return [segment[0].animate.set_fill(muted(color, amount))
            for segment, color in zip(row, ORIGINS[class_id])]


def chromosome(y, class_id, right_marker=MARK_NEAR, height=0.47):
    """Return the left and right segments, each with its marker attached."""
    segments = VGroup()
    for x0, x1, mx, allele, color in zip(
        (CHROM_LEFT, 0), (0, CHROM_RIGHT), (MARK_LEFT, right_marker),
        ALLELES[class_id], ORIGINS[class_id],
    ):
        segments.add(VGroup(block(x1 - x0, height, color, (x0 + x1) / 2, y),
                            marker(mx, y, allele)))
    return segments


def homologues():
    return VGroup(*[chromosome(y, i, height=0.67) for i, y in enumerate(PAIR_ROWS)])


def chromatids(right_marker=MARK_NEAR, exchanged=False):
    order = (0, 2, 3, 1) if exchanged else (0, 0, 1, 1)
    return VGroup(*[chromosome(y, i, right_marker) for y, i in zip(CHROMATID_ROWS, order)])


def allele_tile(class_id, x, y, width=1.44, height=0.43, tester=False, labeled=True):
    """An allele pair uses the chromosome's origin colors, even after exchange."""
    alleles = ALLELES[1 if tester else class_id]
    colors = (GREY, GREY) if tester else ORIGINS[class_id]
    tile = VGroup()
    for center, allele, color in zip((x - width / 4, x + width / 4), alleles, colors):
        half = VGroup(block(width / 2, height, color, center, y))
        if labeled:
            half.add(T(allele, 30, BG, weight=BOLD).move_to(p(center, y)))
        tile.add(half)
    return tile


def bin_fill(i, height, color=None):
    return block(BIN_WIDTH - 0.30, height, color if color is not None else BIN_COLORS[i],
                 BIN_X[i], BIN_BOTTOM + 0.12 + height / 2)


def offspring_bins(heights, tags=True):
    """The four wells keep their order, footprint, and class colors throughout."""
    wells = VGroup()
    for i, (x, h) in enumerate(zip(BIN_X, heights)):
        panel = Rectangle(width=BIN_WIDTH, height=BIN_TOP - BIN_BOTTOM,
                          stroke_color=BIN_COLORS[i], stroke_width=2.1,
                          fill_color=WELL, fill_opacity=1)
        panel.move_to(p(x, (BIN_BOTTOM + BIN_TOP) / 2))
        fill = bin_fill(i, max(h, 0.003))
        if h == 0:
            fill.set_opacity(0)
        tag = allele_tile(i, x, BIN_TAG_Y)
        if not tags:
            tag.set_opacity(0)
        wells.add(VGroup(panel, fill, tag))
    return wells


def schematic():
    return scope_tag(size=28, color=TEXT).move_to(p(5.20, -3.37))


def supply(scene, wells, indices, heights, seconds, starts=None, stagger=0.14, fill_color=None):
    """Carry origin-color tiles into the wells while their schematic fills rise."""
    animations = []
    for n, (i, h) in enumerate(zip(indices, heights)):
        x = BIN_X[i]
        start_x, start_y = starts[n] if starts else (x, 0.67)
        token = allele_tile(i, start_x, start_y, width=0.74, height=0.25, labeled=False)
        scene.add(token)
        animations.append(Succession(
            token.animate(run_time=0.84, rate_func=smooth).move_to(p(x, BIN_BOTTOM + h + 0.21)),
            FadeOut(token, run_time=0.16),
        ))
        animations.append(Transform(wells[i][1], bin_fill(i, h, fill_color), run_time=1.0))
    scene.play(AnimationGroup(*animations, lag_ratio=stagger), run_time=seconds)


def bracket(x0, x1, y, color, direction=UP):
    return VMobject(stroke_color=color, stroke_width=3).set_points_as_corners([
        p(x0, y) + direction * 0.10, p(x0, y),
        p(x1, y), p(x1, y) + direction * 0.10,
    ])


def row_bracket(x, high, low, color):
    return VMobject(stroke_color=color, stroke_width=4).set_points_as_corners([
        p(x + 0.15, high), p(x, high), p(x, low), p(x + 0.15, low),
    ])


def focus_tile(tile, color=TEXT):
    lift = UP * (tile.height / 2 + 0.12)
    return Line(tile.get_left() + lift, tile.get_right() + lift,
                stroke_color=color, stroke_width=4)


def gamete_row(y, tester=False):
    return VGroup(*[allele_tile(i, x, y, width=2.26, height=0.56 if tester else 0.90, tester=tester)
                    for i, x in enumerate(BIN_X)])


def scored_cross():
    return offspring_bins((0, 0, 0, 0), tags=False), gamete_row(-1.00), gamete_row(-1.78, tester=True)


def site(x, active=False, y=1.795):
    # Candidate sites are equally spaced samples, not a set of events in one meiosis.
    return Star(4, outer_radius=0.145 if active else 0.098, inner_radius=0.040,
                stroke_width=0, fill_color=RED, fill_opacity=1 if active else 0.72).move_to(p(x, y))


def interval_span(right):
    return block(right - MARK_LEFT, 0.20, MAP_FILL, (MARK_LEFT + right) / 2, 1.795)


def interval_board(right_marker, with_sites=False):
    cs = chromatids(right_marker)
    wells = offspring_bins(OBSERVED)
    span = interval_span(right_marker)
    sites = VGroup(*[site(x, active=MARK_LEFT < x < right_marker) for x in SAMPLE_X]) if with_sites else VGroup()
    tag = schematic()
    return cs, wells, span, sites, tag


def interval_highlight():
    left, right = MARK_LEFT - 0.10, MARK_WIDE + 0.47
    return VGroup(*[
        block(right - left, 0.47, interpolate_color(ManimColor(color), ManimColor(TEXT), 0.75),
              (left + right) / 2, y).set_z_index(1)
        for y, color in zip(CHROMATID_ROWS, (BLUE, BLUE, YELLOW, YELLOW))
    ])


def prediction_labels():
    question = question_card(QUESTION, **QUESTION_STYLE)
    mark = T("?", 34, GOLD, weight=BOLD).move_to(p(0, 0.18))
    return question, mark


def recombination_fraction():
    """The same fraction is used for the reveal, the calculation and the recap."""
    x = 0.02
    numerator = VGroup(block(6.75, 1.28, NUMERATOR, x, 0.89),
                       T("Recombinants", 46, TEXT, weight=BOLD).move_to(p(x, 0.89)))
    denominator = VGroup(block(6.75, 1.28, DENOMINATOR, x, -0.86),
                         T("All offspring", 46, TEXT, weight=BOLD).move_to(p(x, -0.86)))
    rule = Line(p(x - 3.38, 0.015), p(x + 3.38, 0.015), stroke_color=TEXT, stroke_width=4)
    rf = M("RF =", 49, TEAL).move_to(p(-4.89, 0.015))
    return VGroup(numerator, denominator, rule, rf)


def map_ruler():
    band = block(11.36, 1.24, MAP_FILL, 0, 1.11)
    axis = Line(p(-5.35, 0.88), p(5.35, 0.88), stroke_color=TEAL, stroke_width=5)
    ticks = VGroup(*[
        Line(p(x, 0.88), p(x, 1.53 if i % 2 == 0 else 1.25),
             stroke_color=TEXT, stroke_width=3)
        for i, x in enumerate(np.linspace(-5.35, 5.35, 11))
    ])
    title = T("Genetic map", 43, TEAL, weight=BOLD).move_to(p(0, 2.26))
    unit = T("centimorgans", 32, TEXT).move_to(p(0, 0.04))
    return VGroup(band, axis, ticks, title, unit)


def dna_bar():
    band = block(11.36, 0.83, WELL, 0, -2.14)
    ends = VGroup(*[Line(p(x, -2.38), p(x, -1.90), stroke_color=GREY, stroke_width=4)
                    for x in (-5.35, 5.35)])
    title = T("DNA length", 36, TEXT, weight=BOLD).move_to(p(0, -2.14))
    return VGroup(band, ends, title)


def recap_brackets():
    parental = VGroup(bracket(-5.98, -0.23, 0.18, GREEN),
                      T("Parental", 34, GREEN, weight=BOLD).move_to(p(-3.10, 0.51)))
    recombinant = VGroup(bracket(0.23, 5.98, 0.18, RED),
                         T("Recombinant", 34, RED, weight=BOLD).move_to(p(3.10, 0.51)))
    return VGroup(parental, recombinant)


class S01Hook(SpokenScene):
    def construct(self):
        hs = homologues()
        wells = offspring_bins(HOOK_START)
        tag = schematic()
        question = question_card("Why are two classes much larger?", y=-3.37, size=35, left=-5.87)
        for i, row in enumerate(hs):
            for part, color in zip(row, ORIGINS[i]):
                part[0].set_fill(muted(color, 0.33))
        self.add(hs, wells, tag)
        self.at("Why do")
        self.play(FadeIn(question), run_time=0.55)
        supply(self, wells, (0, 1), (1.08, 1.08), 2.5)
        self.at("A blue chromosome")
        blue = row_bracket(-6.13, 3.02, 2.35, BLUE)
        self.play(Create(blue), *tint_chromosome(hs[0], 0), run_time=1.40)
        self.at("gold partner")
        gold = row_bracket(-6.13, 1.88, 1.20, YELLOW)
        self.play(Create(gold), *tint_chromosome(hs[1], 1), run_time=1.65)
        self.at("Each carries")
        positions = VGroup(*[
            DashedLine(p(x, 1.90), p(x, 2.33), color=TEXT, stroke_width=3, dash_length=0.095)
            for x in (MARK_LEFT, MARK_NEAR)
        ])
        loci = VGroup(*[
            block(0.85, 0.67, TEXT, x + 0.10, y).set_z_index(1)
            for y in PAIR_ROWS for x in (MARK_LEFT, MARK_NEAR)
        ])
        self.play(Create(positions), LaggedStart(*[FadeIn(m) for m in loci], lag_ratio=0.25),
                  run_time=1.62)
        self.at("Their allele combinations")
        self.play(FadeOut(positions), FadeOut(loci), FadeOut(blue), FadeOut(gold), run_time=0.42)
        supply(self, wells, (0, 1), (1.47, 1.47), 2.0, starts=((-2.1, 1.02), (0.1, 1.02)))
        self.at("offspring bins grow")
        supply(self, wells, (0, 2, 1, 3), (1.76, 0.49, 1.76, 0.49), 2.45)
        self.at("those bins reveal")
        self.play(FadeOut(question), run_time=0.32)
        supply(self, wells, range(4), HOOK_END, 1.75)
        self.finish()


class S02Title(TitleCard):
    LESSON = "Linkage and Recombination Mapping"
    TITLE = "When Four Classes Refuse to Be Equal"

    def construct(self):
        hs = homologues()
        wells = offspring_bins(HOOK_END)
        title = fit_text(self.TITLE, max_w=12, size=54, min_size=34,
                         max_lines=1, font=TITLE_FONT).move_to(p(0, 0.76))
        lesson = T(self.LESSON, 28, TEXT).move_to(p(0, 0.23))
        self.add(hs, wells, schematic())
        self.play(FadeIn(title), FadeIn(lesson), run_time=0.30)
        # Tiles continue into the wells below the title.
        supply(self, wells, (0, 2, 1, 3), (1.91, 0.65, 1.91, 0.65), 1.4,
               starts=tuple((BIN_X[i], -0.25) for i in (0, 2, 1, 3)))
        self.play(FadeOut(title), FadeOut(lesson), run_time=0.30)


class S03Testcross(SpokenScene):
    def construct(self):
        hs, wells, tag = homologues(), offspring_bins(HOOK_END), schematic()
        self.add(hs, wells, tag)
        self.at("With scoreable traits")
        self.play(FadeOut(hs), FadeOut(tag), *[FadeOut(w[1]) for w in wells], run_time=0.85)
        tiles = gamete_row(2.12)
        for i, tile in enumerate(tiles):
            for half, color in zip(tile, ORIGINS[i]):
                half[0].set_fill(muted(color, 0.53))
        self.play(*[ReplacementTransform(w[2], t) for w, t in zip(wells, tiles)], run_time=1.8)
        head = T("Heterozygote’s gametes", 37, BLUE, weight=BOLD).move_to(p(0, 3.12))
        self.at("gametes visible")
        self.play(FadeIn(head), run_time=0.70)
        emphasis = []
        for cue, i in (("big a big B", 0), ("or big a little", 2),
                       ("contribute little a big", 3), ("or little a little", 1)):
            self.at(cue)
            accent = focus_tile(tiles[i])
            self.play(Create(accent), *[half[0].animate.set_fill(color)
                                       for half, color in zip(tiles[i], ORIGINS[i])],
                      run_time=0.75)
            emphasis.append(accent)
        testers = gamete_row(0.70, tester=True)
        tester_label = T("Tester always gives a b", 33, TEXT).move_to(p(0, 1.32))
        self.at("The tester always")
        self.play(*[FadeOut(a) for a in emphasis],
                  LaggedStart(*[FadeIn(t, shift=DOWN * 0.32) for t in testers], lag_ratio=0.22),
                  run_time=1.65)
        self.at("recessive alleles")
        self.play(FadeIn(tester_label), run_time=0.62)
        self.at("Each offspring")
        self.play(FadeOut(head), FadeOut(tester_label), run_time=0.38)
        self.play(LaggedStart(*[
            AnimationGroup(tiles[i].animate.move_to(p(x, -1.00)),
                           testers[i].animate.move_to(p(x, -1.78)))
            for i, x in enumerate(BIN_X)
        ], lag_ratio=0.19), run_time=1.94)
        self.at("readable copy")
        takeaway = caption("Top row reveals the gamete", size=33, color=TEAL, y=-3.28)
        self.play(FadeIn(takeaway), run_time=0.55)
        self.play(LaggedStart(*[Create(focus_tile(t)) for t in tiles], lag_ratio=0.4), run_time=1.55)
        self.finish()


class S03bPattern(SpokenScene):
    def construct(self):
        wells, tiles, testers = scored_cross()
        old_caption = caption("Top row reveals the gamete", size=33, color=TEAL, y=-3.28)
        marks = VGroup(*[focus_tile(t) for t in tiles])
        self.add(wells, tiles, testers, old_caption, marks)
        self.at("Independent assortment")
        self.play(FadeOut(tiles), FadeOut(testers), FadeOut(old_caption), FadeOut(marks),
                  *[w[0].animate.set_stroke(GREY) for w in wells], run_time=0.58)
        for w in wells:
            w[2].set_opacity(1)
        self.play(*[FadeIn(w[2]) for w in wells], run_time=0.38)
        label = T("Independent expectation", 41, TEXT, weight=BOLD).move_to(p(0, 1.60))
        self.play(FadeIn(label), FadeIn(schematic()), run_time=0.55)
        self.at("feed every bin equally")
        supply(self, wells, range(4), (OBSERVED[2],) * 4, 2.25, stagger=0, fill_color=GREY)
        self.at("Instead")
        observed = T("Observed pattern", 40, TEXT, weight=BOLD).move_to(label)
        self.play(swap(label, observed), run_time=0.85)
        self.at("inherited combinations")
        self.play(*[w[0].animate.set_stroke(color) for w, color in zip(wells, BIN_COLORS)],
                  *[w[1].animate.set_fill(color) for w, color in zip(wells, BIN_COLORS)],
                  run_time=0.40)
        supply(self, wells, (0, 1), (1.62, 1.62), 1.35)
        supply(self, wells, (0, 1), OBSERVED[:2], 1.6)
        self.at("That excess")
        brace = bracket(-5.98, -0.24, 0.10, GREEN)
        linkage = T("Linkage pattern", 35, GREEN, weight=BOLD).move_to(p(-3.10, 0.54))
        self.play(Create(brace), FadeIn(linkage), run_time=1.30)
        self.at("the loci share")
        hs = homologues()
        self.play(FadeOut(observed), run_time=0.35)
        self.play(LaggedStart(*[FadeIn(row) for row in hs], lag_ratio=0.5), run_time=1.45)
        self.at("their association")
        supply(self, wells, (0, 1), OBSERVED[:2], 2.15, starts=((-4.65, -0.11), (-1.55, -0.11)))
        self.finish()


class S04Phase(SpokenScene):
    def construct(self):
        hs, wells, tag = homologues(), offspring_bins(OBSERVED), schematic()
        inherited = row_bracket(-6.18, 3.04, 1.19, GREEN)
        old_brace = bracket(-5.98, -0.24, 0.10, GREEN)
        old_label = T("Linkage pattern", 35, GREEN, weight=BOLD).move_to(p(-3.10, 0.54))
        self.add(hs, wells, tag, old_brace, old_label)
        self.at("First read")
        self.play(FadeOut(old_brace), FadeOut(old_label), Create(inherited), run_time=1.15)
        self.at("chromosomes the heterozygote")
        blue = Line(p(-5.72, 2.24), p(5.72, 2.24), color=BLUE, stroke_width=4)
        gold = Line(p(-5.72, 1.09), p(5.72, 1.09), color=YELLOW, stroke_width=4)
        bright_blue = interpolate_color(ManimColor(BLUE), ManimColor(TEXT), 0.59)
        bright_gold = interpolate_color(ManimColor(YELLOW), ManimColor(TEXT), 0.59)
        self.play(Create(blue),
                  *[part[0].animate.set_fill(bright_blue) for part in hs[0]],
                  *tint_chromosome(hs[1], 1, 0.33), run_time=2.76)
        self.at("Big A with")
        a = allele_tile(0, -2.80, 0.48)
        self.play(FadeIn(a, shift=DOWN * 0.35), *tint_chromosome(hs[0], 0), run_time=1.30)
        self.at("inherited combination")
        self.play(a.animate.move_to(p(-4.65, 0.48)), run_time=1.48)
        self.at("Little a with")
        b = allele_tile(1, -1.55, 0.48)
        self.play(FadeOut(blue), Create(gold), FadeIn(b, shift=DOWN * 0.38),
                  *[part[0].animate.set_fill(bright_gold) for part in hs[1]], run_time=1.42)
        self.at("Those are parental")
        self.play(FadeOut(gold), *tint_chromosome(hs[1], 1),
                  a.animate.move_to(p(BIN_X[0], -0.84)),
                  b.animate.move_to(p(BIN_X[1], -0.84)), run_time=1.10)
        parental_brace = bracket(-5.98, -0.24, 0.12, GREEN)
        label = T("Inherited = parental", 34, GREEN, weight=BOLD).move_to(p(-3.10, 0.52))
        self.play(Create(parental_brace), FadeIn(label), run_time=0.68)
        self.play(FadeOut(a), FadeOut(b), run_time=0.38)
        self.at("The mixed combinations")
        mixed = VGroup(*[allele_tile(i, BIN_X[i], 0.50) for i in (2, 3)])
        for tile in mixed:
            tile[0].shift(LEFT * 0.24)
            tile[1].shift(RIGHT * 0.24)
        self.play(FadeOut(label), FadeOut(parental_brace), run_time=0.27)
        self.play(*[FadeIn(t) for t in mixed], run_time=0.48)
        self.play(*[h.animate.shift(v * 0.24) for t in mixed for h, v in zip(t, (RIGHT, LEFT))],
                  run_time=0.90)
        self.play(*[t.animate.move_to(p(x, -1.50)) for t, x in zip(mixed, BIN_X[2:])], run_time=1.12)
        self.at("This inherited arrangement")
        phase = T("Phase = inherited arrangement", 35, TEAL, weight=BOLD).move_to(p(0, 0.54))
        self.play(FadeOut(mixed), FadeIn(phase), run_time=0.73)
        self.at("Class size")
        excess = bracket(-5.98, -0.24, 0.12, GREEN)
        emphasized = interpolate_color(ManimColor(GREEN), ManimColor(TEXT), 0.58)
        self.play(Create(excess), *[wells[i][1].animate.set_fill(emphasized) for i in (0, 1)],
                  run_time=1.52)
        self.at("phase defines")
        self.play(FadeOut(excess), inherited.animate.set_color(TEAL),
                  *[wells[i][1].animate.set_fill(GREEN) for i in (0, 1)], run_time=0.85)
        self.finish()


class S05Crossover(SpokenScene):
    def construct(self):
        cs, wells = chromatids(), offspring_bins(OBSERVED)
        self.add(cs, wells, schematic())
        self.at("Each homologue")
        sister_pairs = VGroup(row_bracket(-6.16, 3.10, 1.95, BLUE),
                              row_bracket(-6.16, 1.64, 0.50, YELLOW))
        self.play(LaggedStart(*[Create(b) for b in sister_pairs], lag_ratio=0.58), run_time=2.30)
        self.at("four chromatids lie")
        four = T("Four chromatids", 31, TEXT, weight=BOLD).move_to(p(0, 3.48))
        self.play(FadeIn(four), run_time=0.65)
        self.at("side by side")
        self.play(*tint_chromosome(cs[0], 0, 0.34),
                  *tint_chromosome(cs[3], 1, 0.34), run_time=1.42)
        self.at("A crossover joins")
        join = site(0, active=True)
        contact = Line(p(0, 1.63), p(0, 1.96), color=RED, stroke_width=4)
        self.play(FadeOut(four), Create(contact), FadeIn(join),
                  *tint_chromosome(cs[0], 0, 0.55),
                  *tint_chromosome(cs[3], 1, 0.55), run_time=1.10)
        self.at("matching positions")
        left_cut = Line(p(-0.08, 1.23), p(-0.08, 2.36), color=BG, stroke_width=3)
        self.play(Create(left_cut), run_time=0.65)
        self.at("non -sister")
        self.play(*tint_chromosome(cs[1], 0, 0.30),
                  *tint_chromosome(cs[2], 1, 0.30), run_time=1.36)
        self.at("between the markers")
        self.play(FadeOut(left_cut), FadeOut(contact),
                  *tint_chromosome(cs[1], 0), *tint_chromosome(cs[2], 1), run_time=0.87)
        self.at("segments trade places", lead=0.45)
        blue_end, gold_end = cs[1][1], cs[2][1]
        self.play(FadeOut(blue_end[1]), FadeOut(gold_end[1]), run_time=0.29)
        self.play(blue_end[0].animate(path_arc=0.9).shift(DOWN * 0.73),
                  gold_end[0].animate(path_arc=0.9).shift(UP * 0.73),
                  FadeOut(join), run_time=1.63)
        blue_end[1].shift(DOWN * 0.73)
        gold_end[1].shift(UP * 0.73)
        self.play(FadeIn(blue_end[1]), FadeIn(gold_end[1]), run_time=0.47)
        self.at("Two chromatids keep")
        unchanged = VGroup(row_bracket(5.99, 3.10, 2.66, GREEN),
                           row_bracket(5.99, 0.93, 0.49, GREEN))
        unchanged.flip(axis=UP, about_point=p(6.07, 0))
        self.play(LaggedStart(*[Create(b) for b in unchanged], lag_ratio=0.64),
                  *tint_chromosome(cs[0], 0), *tint_chromosome(cs[3], 1), run_time=1.35)
        self.at("inherited combinations")
        self.play(cs[1][0][0].animate.set_fill(muted(BLUE, 0.34)),
                  cs[2][0][0].animate.set_fill(muted(YELLOW, 0.34)),
                  blue_end[0].animate.set_fill(muted(BLUE, 0.34)),
                  gold_end[0].animate.set_fill(muted(YELLOW, 0.34)), run_time=1.29)
        self.at("The exchanged chromatids")
        changed = row_bracket(5.99, 2.37, 1.22, RED).flip(axis=UP, about_point=p(6.07, 0))
        self.play(FadeOut(unchanged), Create(changed),
                  cs[1][0][0].animate.set_fill(BLUE), cs[2][0][0].animate.set_fill(YELLOW),
                  blue_end[0].animate.set_fill(BLUE), gold_end[0].animate.set_fill(YELLOW),
                  run_time=0.93)
        self.at("new combinations")
        products = VGroup(*[allele_tile(i, x, 0.21) for i, x in enumerate(BIN_X)])
        self.play(LaggedStart(*[FadeIn(products[i]) for i in (2, 3, 0, 1)], lag_ratio=0.18),
                  run_time=1.28)
        self.at("feed the recombinant bins")
        self.play(*[tile.animate.move_to(p(x, -0.86 if i < 2 else -1.35))
                    for i, (tile, x) in enumerate(zip(products, BIN_X))], run_time=0.98)
        self.play(FadeOut(products), FadeOut(sister_pairs), FadeOut(changed), run_time=0.44)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        carried = chromatids(exchanged=True)
        cs, wells, span, sites, tag = interval_board(MARK_NEAR)
        self.add(*carried, wells, tag)
        self.at("Now slide")
        self.play(FadeOut(carried[1]), FadeOut(carried[2]), run_time=0.24)
        self.remove(*carried)
        self.add(cs, span)
        right_markers = VGroup(*[c[1][1] for c in cs])
        wide = interval_span(MARK_WIDE)
        self.play(right_markers.animate.shift(RIGHT * (MARK_WIDE - MARK_NEAR)),
                  Transform(span, wide), run_time=2.46)
        self.at("crossover positions")
        hits = [site(x, active=MARK_LEFT < x < MARK_WIDE) for x in SAMPLE_X]
        possibles = T("Possible crossover sites", 30, TEXT).move_to(p(0, 3.48))
        self.play(LaggedStart(*[FadeIn(s, scale=0.7) for s in hits], lag_ratio=0.28),
                  FadeIn(possibles), run_time=3.3)
        self.at("Which pair of bins")
        q, mark = prediction_labels()
        self.play(FadeIn(q), FadeIn(mark), run_time=1.3)
        self.at("over a short")
        self.play(FadeOut(possibles), run_time=0.72)
        self.at("Hold the chromosome")
        self.play(span.animate.set_fill(TEAL), FadeIn(interval_highlight()),
                  run_time=3.06, rate_func=linear)
        self.finish()


class S07Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        cs, wells, span, sites, tag = interval_board(MARK_WIDE, with_sites=True)
        span.set_fill(TEAL)
        self.add(cs, wells, span, sites, tag, interval_highlight(), *prediction_labels())
        self.wait(PAUSE_SECONDS)


class S08Reveal(SpokenScene):
    def construct(self):
        cs, wells, span, sites, tag = interval_board(MARK_WIDE, with_sites=True)
        span.set_fill(TEAL)
        q, mark = prediction_labels()
        self.add(cs, wells, span, sites, tag, q, mark)
        self.at("The recombinant pair grows")
        self.play(FadeOut(q), FadeOut(mark), run_time=0.32)
        supply(self, wells, (2, 3), (0.98, 0.98), 2.15, starts=((1.55, 0.26), (4.65, 0.26)))
        self.at("A wider interval")
        far = interval_span(MARK_FAR).set_fill(TEAL)
        right_markers = VGroup(*[c[1][1] for c in cs])
        self.play(right_markers.animate.shift(RIGHT * (MARK_FAR - MARK_WIDE)),
                  Transform(span, far), run_time=2.30)
        self.at("crossover to land")
        self.play(Transform(sites[5], site(SAMPLE_X[5], active=True)), run_time=0.53)
        supply(self, wells, (2, 3), REVEALED[2:], 1.96, starts=((1.55, 0.26), (4.65, 0.26)))
        self.at("Over a short interval")
        # Isolate one possible event before showing the rarer second event.
        self.play(*[FadeOut(s) for i, s in enumerate(sites) if i != 3], run_time=1.16)
        self.at("a second crossover")
        second = site(2.10, active=True)
        rare = T("Second crossover is rare here", 32, TEXT, weight=BOLD).move_to(p(0, 3.48))
        self.play(FadeIn(second), run_time=0.75)
        self.play(FadeIn(rare), run_time=0.84)
        self.at("few exchanges")
        self.play(FadeOut(second), run_time=1.42)
        self.at("The recombinant share")
        fraction = recombination_fraction()
        self.play(FadeOut(cs), FadeOut(span), FadeOut(sites[3]), FadeOut(rare),
                  FadeOut(tag), FadeOut(wells[0]), FadeOut(wells[1]),
                  *[FadeOut(wells[i][0]) for i in (2, 3)],
                  *[FadeOut(wells[i][2]) for i in (2, 3)], run_time=0.63)
        merged = fraction[0][0]
        halves = VGroup(*[block(merged.width / 2, merged.height, NUMERATOR, x, 0.89)
                          for x in (-1.6675, 1.7075)])
        self.play(*[ReplacementTransform(wells[i][1], h) for i, h in zip((2, 3), halves)],
                  run_time=1.00)
        self.remove(halves, *halves)
        self.add(merged)
        self.play(FadeIn(fraction[0][1]), Create(fraction[2]), FadeIn(fraction[3]),
                  run_time=0.65)
        self.at("estimate of genetic map")
        self.play(FadeIn(fraction[1]), run_time=1.18)
        self.finish()


class S09Ruler(SpokenScene):
    def construct(self):
        frac = recombination_fraction()
        self.add(frac)
        self.at("Add both recombinant")
        red_tiles = VGroup(allele_tile(2, -1.25, 2.29), allele_tile(3, 1.25, 2.29))
        plus = M("+", 36, RED).move_to(p(0, 2.29))
        self.play(FadeIn(red_tiles), FadeIn(plus), run_time=0.64)
        self.play(red_tiles[0].animate.shift(RIGHT * 0.49),
                  red_tiles[1].animate.shift(LEFT * 0.49), FadeOut(plus), run_time=0.58)
        self.play(FadeOut(red_tiles, shift=DOWN * 0.36), run_time=0.64)
        self.at("dividing by all offspring")
        all_tiles = VGroup(*[allele_tile(i, x, -2.36)
                             for i, x in enumerate((-2.46, -0.82, 0.82, 2.46))])
        self.play(LaggedStart(*[FadeIn(tile) for tile in all_tiles], lag_ratio=0.24), run_time=0.96)
        self.play(FadeOut(all_tiles, shift=UP * 0.40), run_time=0.86)
        self.at("Write the result")
        percent = M("× 100", 40, TEAL).move_to(p(4.66, 0.015))
        self.play(FadeIn(percent), run_time=0.88)
        self.at("as a percentage")
        percent_unit = M("%", 42, TEAL).move_to(p(5.74, 0.015))
        self.play(FadeIn(percent_unit), run_time=0.67)
        self.at("For a short interval")
        qualification = caption("Short interval", size=36, color=TEAL, y=-2.70)
        self.play(FadeIn(qualification), run_time=0.69)
        self.at("percentage estimates")
        ruler = map_ruler()
        self.play(FadeOut(frac), FadeOut(percent), FadeOut(qualification), run_time=0.41)
        self.play(percent_unit.animate.move_to(p(0, 1.12)), run_time=0.36)
        self.play(FadeOut(percent_unit), run_time=0.24)
        self.play(FadeIn(ruler[0]), Create(ruler[1]), run_time=0.45)
        self.play(LaggedStart(*[Create(t) for t in ruler[2]], lag_ratio=0.11), run_time=0.83)
        self.at("genetic map")
        self.play(FadeIn(ruler[3]), FadeIn(ruler[4]), run_time=0.58)
        self.at("It does not measure")
        neq = T("≠", 57, RED, weight=BOLD).move_to(p(0, -0.88))
        dna = dna_bar()
        self.play(FadeIn(dna), run_time=0.84)
        self.at("fixed length")
        self.play(FadeIn(neq), run_time=0.66)
        self.at("Different chromosome regions")
        map_spans = VGroup()
        for name, left, right in (("Region A", -5.35, -3.21), ("Region B", 1.07, 5.35)):
            center = (left + right) / 2
            band = block(right - left, 0.94, "#328492", center, 1.11).set_z_index(1)
            brace = bracket(left, right, 1.89, TEAL, DOWN)
            label = T(name, 32, TEXT, weight=BOLD).move_to(p(center, 2.26))
            map_spans.add(VGroup(band, brace, label))
        ruler[1:3].set_z_index(2)
        dna_highlight = block(3.50, 0.83, DENOMINATOR, 0, -2.14).set_z_index(1)
        dna[2].set_z_index(2)
        dna_span = VGroup(dna_highlight, bracket(-1.75, 1.75, -2.72, GREY),
                          T("Same DNA span", 32, TEXT).move_to(p(0, -3.10)))
        self.play(FadeIn(dna_span), run_time=0.54)
        self.play(LaggedStart(*[
            AnimationGroup(GrowFromEdge(band, LEFT), Create(brace), FadeIn(label))
            for band, brace, label in map_spans
        ], lag_ratio=0.6), run_time=1.35)
        self.at("differently", lead=0)
        self.play(FadeOut(map_spans), FadeOut(dna_span), FadeOut(dna), FadeOut(neq), run_time=0.72)
        self.finish()


class S10Close(SpokenScene):
    def construct(self):
        ruler = map_ruler()
        self.add(ruler)
        hs, wells, tag = homologues(), offspring_bins(OBSERVED), schematic()
        self.at("The workflow")
        self.play(FadeOut(ruler), run_time=0.6)
        self.play(FadeIn(hs), FadeIn(wells), FadeIn(tag), run_time=1.2)
        self.at("Read the parents")
        sides = row_bracket(-6.15, 3.02, 1.21, TEAL)
        self.play(Create(sides), run_time=1.20)
        self.at("Name the parental")
        parental, recombinant = recap_brackets()
        self.play(Create(parental[0]), FadeIn(parental[1]), run_time=0.92)
        self.at("recombinant classes")
        self.play(Create(recombinant[0]), FadeIn(recombinant[1]), run_time=0.95)
        self.at("from phase")
        self.play(sides.animate.set_color(GREEN), run_time=0.56)
        self.at("Add the recombinant classes")
        frac = recombination_fraction()
        self.play(FadeOut(hs), FadeOut(sides), FadeOut(parental), FadeOut(recombinant),
                  FadeOut(tag), *[FadeOut(w) for w in wells[:2]],
                  *[FadeOut(wells[i][j]) for i in (2, 3) for j in (0, 2)], run_time=0.60)
        self.play(ReplacementTransform(VGroup(wells[2][1], wells[3][1]), frac[0][0]),
                  run_time=0.94)
        self.play(FadeIn(frac[0][1]), run_time=0.35)
        self.at("then divide")
        self.play(Create(frac[2]), FadeIn(frac[1]), FadeIn(frac[3]), run_time=1.20)
        self.at("Only then use")
        self.play(FadeOut(frac), run_time=0.55)
        self.play(FadeIn(ruler[0]), Create(ruler[1]), FadeIn(ruler[2:]), run_time=1.35)
        self.at("The next question")
        question = question_card("When can crossovers hide one another?", y=-2.05, size=36, max_w=11)
        self.play(FadeIn(question), run_time=0.78)
        self.finish()


class S11End(EndCard):
    LINE = "For short intervals, recombination frequency estimates map distance."
