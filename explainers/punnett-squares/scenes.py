"""Where the White Was Hiding, a Mendel and Punnett squares film.

Color map: purple for P and purple flowers, white for p and white flowers,
green for the Punnett square, yellow for chance, and pale blue for labels.
"""
from bp_parts import *

PURPLE = "#B58CD9"
WHITE = "#FFFFFF"
PALE_BLUE = BLUE
LEAF = "#4A835B"
GRID_FILL = "#263F34"
GRID_LIT = "#3E563A"
GENOTYPES = ("PP", "Pp", "Pp", "pp")
QUESTION = "Which pairing can make a white plant?"


def point(x, y):
    return np.array([x, y, 0.0])


def label(text, at, color=PALE_BLUE, size=34):
    return T(text, size, color, weight=BOLD).move_to(at)


def allele(letter, at, width=0.86, font_size=36):
    color = PURPLE if letter == "P" else WHITE
    plate = RoundedRectangle(
        width=width, height=width, corner_radius=0.13, color=color,
        stroke_width=3, fill_color="#392C4C" if letter == "P" else "#303744",
        fill_opacity=1,
    ).move_to(at)
    return VGroup(plate, M(letter, font_size, color, weight=BOLD).move_to(plate))


def pair(genotype, at, width=0.86, font_size=36):
    return VGroup(*[allele(letter, ORIGIN, width, font_size) for letter in genotype]
                  ).arrange(RIGHT, buff=0.17).move_to(at)


def flower(color, at, width):
    """The same stylized pea bloom at each stage and in each grid outcome."""
    banner = Ellipse(width=1.65, height=1.18, color=color, stroke_width=2,
                     fill_color=color, fill_opacity=0.87).move_to(UP * 0.33)
    wings = VGroup(*[
        Ellipse(width=0.99, height=0.66, stroke_color=color, stroke_width=2,
                fill_color=color, fill_opacity=0.98).rotate(sign * 0.42)
        .move_to(point(sign * 0.38, -0.15))
        for sign in (-1, 1)
    ])
    keel = Ellipse(width=0.62, height=0.44, stroke_width=0,
                   fill_color="#775596" if color == PURPLE else "#BCC6D5",
                   fill_opacity=1).move_to(DOWN * 0.24)
    return VGroup(banner, wings, keel).scale_to_fit_width(width).move_to(at)


def pea_plant(color, base, height):
    x, y, _ = base
    stem = Line(base, point(x, y + 0.78 * height), color=LEAF, stroke_width=8)
    leaves = VGroup()
    for side, rise in [(-1, 0.26), (1, 0.39), (-1, 0.54)]:
        leaf = Ellipse(width=height * 0.43, height=height * 0.19,
                       stroke_color=GREEN, stroke_width=1.5,
                       fill_color=LEAF, fill_opacity=1).rotate(-side * 0.50)
        leaf.move_to(point(x + side * height * 0.19, y + rise * height))
        leaves.add(leaf)
    bloom = flower(color, point(x, y + 0.83 * height), height * 0.56)
    plant = VGroup(stem, leaves, bloom)
    plant.bloom = bloom
    return plant


def family():
    parents = VGroup(
        pea_plant(PURPLE, point(-4.96, -2.37), 4.30),
        pea_plant(WHITE, point(-2.78, -2.37), 4.03),
    )
    offspring = VGroup(*[pea_plant(PURPLE, point(x, -2.37), height)
                         for x, height in [(0.18, 4.43), (2.19, 3.46)]])
    white = pea_plant(WHITE, point(5.16, -2.37), 4.3)
    arrows = VGroup(*[Arrow(point(x, -1.91), point(x + 0.68, -1.91),
                            buff=0, color=PALE_BLUE, stroke_width=4)
                      for x in (-1.77, 3.53)])
    breeding = label("true-breeding", point(-5.08, -2.98), size=30)
    question = label("?", point(5.45, 2.83), YELLOW, 61)
    return parents, offspring, white, arrows, breeding, question


def focal_plant():
    plant = pea_plant(PURPLE, point(0, -3.18), 5.47)
    cards = pair("Pp", point(3.65, -0.76), 1.06, 44)
    return plant, cards


def grow_plant(plant):
    return Succession(
        AnimationGroup(Create(plant[0]), GrowFromPoint(plant[1], plant[0].get_start())),
        GrowFromCenter(plant.bloom),
    )


def cell_badge(letter, at, radius=0.48, font_size=35):
    color = PURPLE if letter == "P" else WHITE
    shell = Circle(radius=radius, color=color, stroke_width=3,
                   fill_color="#392C4C" if letter == "P" else "#303744",
                   fill_opacity=1).move_to(at)
    return VGroup(shell, M(letter, font_size, color, weight=BOLD).move_to(at))


def punnett():
    """One square, in place from fertilization through the repeated trials."""
    x, y, side = -1.65, 0.02, 2.43
    centers = [point(x + dx * side / 2, y + dy * side / 2)
               for dy in (1, -1) for dx in (-1, 1)]
    tiles = VGroup(*[
        Square(side_length=side - 0.075, stroke_color=GREEN, stroke_width=3.2,
               fill_color=GRID_FILL, fill_opacity=1).move_to(at)
        for at in centers
    ]).set_z_index(-1)
    top = VGroup(*[cell_badge(letter, point(at[0], 3.02))
                   for letter, at in zip("Pp", centers[:2])])
    left = VGroup(*[cell_badge(letter, point(-4.74, at[1]))
                    for letter, at in zip("Pp", centers[::2])])
    cards = VGroup(*[pair(genotype, at + UP * 0.50, 0.69, 32)
                     for genotype, at in zip(GENOTYPES, centers)])
    blooms = VGroup(*[flower(WHITE if genotype == "pp" else PURPLE,
                             at + DOWN * 0.51, 1.27)
                      for genotype, at in zip(GENOTYPES, centers)])
    marks = VGroup(*[label("?", at, YELLOW, 52) for at in centers])
    return tiles, top, left, cards, blooms, marks


def prediction():
    tiles, top, left, _, _, marks = punnett()
    return tiles, top, left, marks, question_card(QUESTION, y=-3.21, size=36)


def ratios():
    geno = VGroup(*[M(text, 36, PALE_BLUE, weight=BOLD)
                    for text in ("1 PP", ":", "2 Pp", ":", "1 pp")]
                  ).arrange(RIGHT, buff=0.21).move_to(point(-1.65, -3.13))
    widths = (3.18, 1.06)
    bar = VGroup(*[Rectangle(width=w, height=0.49, stroke_width=0,
                             fill_color=c, fill_opacity=1)
                   for w, c in zip(widths, (PURPLE, WHITE))]
                 ).arrange(RIGHT, buff=0.045).move_to(point(3.88, -2.64))
    text = label("3 purple : 1 white", point(3.88, -3.29), TEXT, 34)
    return geno, bar, text


def tint(tile, color=GRID_LIT):
    return tile.animate.set_fill(color, opacity=1)


def emphasis(obj, color=YELLOW, buff=0.10):
    return SurroundingRectangle(obj, color=color, buff=buff,
                                corner_radius=0.13, stroke_width=4)


def trace(obj, color=YELLOW):
    return ShowPassingFlash(emphasis(obj, color), time_width=0.70)


def arrivals(genes, index):
    """Trace the row and column alleles into their slots in the printed pair."""
    first, second = [gene.get_center() for gene in genes]
    row_letter, column_letter = "Pp"[index // 2], "Pp"[index % 2]
    # In the lower-left box, the uppercase allele comes from the column.
    row_target, column_target = (second, first) if index == 2 else (first, second)
    row_start = first + LEFT * 0.44
    if index == 2:
        row_start += DOWN * 0.30
    dots = [Dot(at, radius=0.10, color=PURPLE if letter == "P" else WHITE)
            for at, letter in [(row_start, row_letter),
                               (column_target + UP * 0.46, column_letter)]]
    return Succession(
        AnimationGroup(*[FadeIn(dot) for dot in dots], run_time=0.10),
        AnimationGroup(*[dot.animate.move_to(at)
                         for dot, at in zip(dots, (row_target, column_target))],
                       run_time=0.38),
        AnimationGroup(*[FadeOut(dot) for dot in dots], run_time=0.10),
        FadeIn(genes, run_time=0.30),
    )


class S00Hook(SpokenScene):
    def construct(self):
        parents, kids, white, arrows, breeding, question = family()
        preview = white.bloom.copy()
        parents[0].shift(LEFT * 0.10)
        parents[1].shift(RIGHT * 0.27)
        self.add(parents, preview)
        self.at("white flowers disappear")
        self.play(FadeOut(preview), run_time=0.85)
        self.at("return in the next")
        self.play(GrowFromCenter(question), run_time=0.95)
        self.at("crossing a true")
        self.play(FadeIn(breeding), parents[0].animate.shift(RIGHT * 0.10),
                  run_time=0.95)
        self.at("with a white")
        self.play(parents[1].animate.shift(LEFT * 0.27),
                  GrowArrow(arrows[0]), run_time=0.75)
        self.at("only purple offspring")
        self.play(LaggedStart(*[grow_plant(plant) for plant in kids],
                              lag_ratio=0.37), run_time=1.95)
        self.at("later white flowers")
        self.play(GrowArrow(arrows[1]), run_time=0.55)
        self.play(grow_plant(white), run_time=1.55)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Mendel and Punnett Squares"
    TITLE = "Where the White Was Hiding"

    def construct(self):
        self.add(*family())
        title = T(self.TITLE, 49, font=TITLE_FONT).move_to(point(-0.68, 3.09))
        self.play(FadeIn(title), run_time=0.5)
        self.wait(self.narration_s - self.elapsed())


class S02Alleles(SpokenScene):
    def construct(self):
        _, offspring, _, _, _, _ = family()
        plant, cards = focal_plant()
        focus = offspring[0]
        self.add(focus)
        self.play(ReplacementTransform(focus, plant), run_time=0.9)
        gene = label("flower-color gene", point(3.68, 1.49))
        self.play(FadeIn(gene), run_time=0.68)
        self.at("different versions")
        self.play(LaggedStart(FadeIn(cards[0], shift=RIGHT * 0.36),
                              FadeIn(cards[1], shift=RIGHT * 0.36),
                              lag_ratio=0.34), run_time=1.15)
        alleles = label("alleles", point(3.65, 0.30))
        self.at("called alleles")
        self.play(FadeIn(alleles), run_time=0.7)
        purple = label("purple allele", gene.get_center(), PURPLE, 38)
        white = label("white allele", gene.get_center(), WHITE, 38)
        self.at("track a purple")
        self.play(swap(gene, purple), cards[0].animate.shift(DOWN * 0.42), run_time=0.82)
        self.at("and a white")
        self.play(swap(purple, white), cards[0].animate.shift(UP * 0.42),
                  cards[1].animate.shift(DOWN * 0.42), run_time=0.95)
        self.at("each plant carries")
        self.play(cards[1].animate.shift(UP * 0.42), FadeOut(white), run_time=0.53)
        frame = emphasis(cards, PALE_BLUE, 0.21)
        self.play(swap(alleles, label("pair", point(3.65, 0.40))),
                  Create(frame), run_time=0.65)
        self.finish()


class S02Parents(SpokenScene):
    def construct(self):
        left = pea_plant(PURPLE, point(-4.68, -2.32), 4.90)
        right = pea_plant(WHITE, point(4.68, -2.32), 4.90)
        child = pea_plant(PURPLE, point(0, -2.32), 4.34)
        pp_up = pair("PP", point(-4.68, -2.97))
        pp_low = pair("pp", point(4.68, -2.97))
        self.add(left, right)
        self.at("original purple parent")
        self.play(LaggedStart(*[FadeIn(card, shift=DOWN * 0.22) for card in pp_up],
                              lag_ratio=0.38), run_time=1.25)
        self.at("only purple alleles")
        self.play(trace(pp_up, PURPLE), run_time=1.12)
        self.at("white parent")
        self.play(LaggedStart(*[FadeIn(card, shift=DOWN * 0.22) for card in pp_low],
                              lag_ratio=0.38), run_time=0.81)
        self.at("only white alleles")
        self.play(trace(pp_low, WHITE), run_time=1.08)
        self.at("their offspring")
        self.play(grow_plant(child), run_time=0.75)
        self.at("received one allele")
        inherited = VGroup(allele("P", point(-3.10, -2.97)),
                           allele("p", point(3.10, -2.97)))
        self.play(FadeIn(inherited), run_time=0.24)
        self.play(inherited[0].animate.move_to(point(-0.53, -2.97)),
                  inherited[1].animate.move_to(point(0.53, -2.97)), run_time=1.29)
        self.finish()


class S03Genotype(SpokenScene):
    def construct(self):
        plant, cards = focal_plant()
        self.add(plant, cards)
        self.at("allele pair")
        frame = emphasis(cards, PALE_BLUE, 0.18)
        self.play(Create(frame), run_time=0.78)
        self.at("the genotype")
        self.play(FadeIn(label("genotype: Pp", point(3.65, 0.43))), run_time=0.68)
        self.at("visible flower color")
        self.play(Indicate(plant.bloom, color=PURPLE, scale_factor=1.08), run_time=1.45)
        self.at("the phenotype")
        self.play(FadeIn(label("phenotype: purple", point(3.58, 2.18), PURPLE)),
                  run_time=0.85)
        self.at("plant looks purple")
        self.play(Flash(plant.bloom.get_top(), color=PURPLE, flash_radius=0.32,
                        line_length=0.14, num_lines=6), run_time=0.8)
        self.at("still carries white")
        self.play(trace(cards[1], WHITE), run_time=1.05)
        self.finish()


class S03Terms(SpokenScene):
    def construct(self):
        matching = VGroup(pair("PP", point(-4.58, 0.58), 1.02, 44),
                          pair("pp", point(-1.65, 0.58), 1.02, 44))
        mixed = pair("Pp", point(3.72, 0.58), 1.02, 44)
        self.add(matching, mixed)
        self.at("matching allele pairs")
        brace = Brace(matching, UP, color=PALE_BLUE, buff=0.23)
        self.play(GrowFromCenter(brace), run_time=1.22)
        self.at("are homozygous")
        homo = label("homozygous", point(-3.11, 2.15), size=42)
        self.play(FadeIn(homo), run_time=0.72)
        self.at("a mixed pair")
        self.play(mixed.animate.shift(UP * 0.32), run_time=0.76)
        self.at("is heterozygous")
        hetero = label("heterozygous", point(3.72, 2.15), size=42)
        self.play(FadeIn(hetero), run_time=0.85)
        self.at("first generation plants")
        plant, cards = focal_plant()
        self.play(FadeOut(matching), FadeOut(brace), FadeOut(homo), run_time=0.38)
        self.play(grow_plant(plant), run_time=1.16)
        self.play(ReplacementTransform(mixed, cards), run_time=1.25)
        self.at("white allele stays")
        self.play(trace(cards[1], WHITE), run_time=1.18)
        self.finish()


class S04Dominance(SpokenScene):
    def construct(self):
        plant, mixed_cards = focal_plant()
        self.add(plant, mixed_cards)
        panels = VGroup(*[
            RoundedRectangle(width=3.62, height=5.16, corner_radius=0.23,
                             color=GREEN, stroke_width=2.2, fill_color=GRID_FILL,
                             fill_opacity=1).move_to(point(x, 0.09))
            for x in (-4.15, 0, 4.15)
        ])
        genotypes = [pair(g, panel.get_center() + DOWN * 1.30, 0.91, 39)
                     for g, panel in zip(("PP", "Pp", "pp"), panels)]
        blooms = [flower(c, panel.get_center() + UP * 0.73, 2.45)
                  for c, panel in zip((PURPLE, PURPLE, WHITE), panels)]
        self.play(FadeOut(plant), FadeOut(mixed_cards), run_time=0.36)
        self.play(FadeIn(panels), FadeIn(VGroup(*genotypes)), run_time=0.79)
        self.at("is dominant")
        self.play(GrowFromCenter(blooms[0]), run_time=0.72)
        self.at("one copy makes")
        overlay = Line(LEFT * 0.27, RIGHT * 0.27, color=PURPLE,
                       stroke_width=6).move_to(genotypes[1][1].get_bottom() + UP * 0.12)
        self.play(Create(overlay), GrowFromCenter(blooms[1]), run_time=1.58)
        self.at("white allele is recessive")
        self.play(trace(genotypes[2], WHITE), run_time=1.12)
        self.at("white appears only")
        self.play(GrowFromCenter(blooms[2]), run_time=1.18)
        self.at("no purple allele")
        self.play(FadeIn(caption("Complete dominance in this pea model", size=34,
                                 color=PALE_BLUE, y=-3.18).set_x(0)), run_time=0.95)
        self.finish()


class S04Common(SpokenScene):
    def construct(self):
        plant, cards = focal_plant()
        self.add(plant, cards)
        myths = [label(text, point(-4.42, y), size=38)
                 for text, y in zip(("common", "stronger", "passed on more"), (1.65, 0.55, -0.55))]
        strikes = []
        for cue, myth in zip(("mean common", "stronger", "more likely"), myths):
            self.at(cue)
            stroke = Line(myth.get_left() + LEFT * 0.16, myth.get_right() + RIGHT * 0.16,
                          color=RED, stroke_width=4.5)
            stroke.layout_ok = "covered"  # Intentional strike-through of the misconception.
            strikes.append(stroke)
            self.play(FadeIn(myth, shift=RIGHT * 0.08), run_time=0.26)
            self.play(Create(stroke), run_time=0.47)
        self.at("it describes which")
        self.play(FadeOut(VGroup(*myths, *strikes)), run_time=0.58)
        answer = label("phenotype with\na mixed pair", point(4.55, 1.72), PURPLE, 38)
        arrow = Arrow(answer.get_left() + LEFT * 0.14, point(1.54, 1.45), buff=0.04,
                      color=PURPLE, stroke_width=4)
        self.play(FadeIn(answer), GrowArrow(arrow), run_time=1.15)
        self.at("two alleles differ")
        self.play(Indicate(cards, color=PALE_BLUE, scale_factor=1.06), run_time=1.10)
        self.finish()


class S05Separate(SpokenScene):
    def construct(self):
        plant, cards = focal_plant()
        self.add(plant, cards)
        start = pair("Pp", point(3.88, 1.72), 0.88, 39)
        self.at("makes sex cells")
        self.play(ReplacementTransform(cards, start), run_time=1.28)
        types = VGroup(cell_badge("P", point(2.67, -0.04)),
                       cell_badge("p", point(5.03, -0.04)))
        self.at("pair separates")
        self.play(*[ReplacementTransform(a, b, path_arc=arc)
                    for a, b, arc in zip(start, types, (-0.38, 0.38))], run_time=1.02)
        self.at("during meiosis")
        self.play(FadeIn(label("segregation", point(3.85, 2.10))), run_time=0.75)
        first = VGroup(cell_badge("P", point(2.67, -1.23)),
                       cell_badge("p", point(5.03, -1.23)))
        second = VGroup(cell_badge("P", point(2.67, -2.42)),
                        cell_badge("p", point(5.03, -2.42)))
        self.at("heterozygous plant")
        self.play(FadeIn(first, shift=DOWN * 0.14), run_time=1.44)
        self.at("both kinds")
        self.play(FadeIn(second, shift=DOWN * 0.14), run_time=1.06)
        self.at("about equal numbers")
        self.play(FadeIn(label("about half", point(2.67, -3.27), PURPLE, 30)),
                  FadeIn(label("about half", point(5.03, -3.27), WHITE, 30)), run_time=0.83)
        self.finish()


class S06Pairing(SpokenScene):
    def construct(self):
        tiles, top, left, cards, _, _ = punnett()
        incoming = VGroup(cell_badge("P", point(-3.52, 0.24), 0.91, 56),
                          cell_badge("p", point(5.11, 2.54), 0.91, 56))
        self.add(incoming)
        self.at("fertilization brings")
        self.play(incoming[0].animate.move_to(point(3.12, 0.24)),
                  incoming[1].animate.move_to(point(5.11, 0.24)), run_time=2.55)
        self.at("each parent together")
        joined = emphasis(incoming)
        self.play(Create(joined), run_time=0.92)
        self.at("which sex cells meet")
        alternatives = VGroup(cell_badge("P", point(-3.95, 2.09)),
                              cell_badge("p", point(-2.05, 2.73)),
                              cell_badge("P", point(-5.73, 0.80)),
                              cell_badge("p", point(-5.73, -1.51)))
        self.play(LaggedStart(*[FadeIn(a, shift=RIGHT * 0.34) for a in alternatives],
                              lag_ratio=0.17), run_time=1.6)
        self.at("matter of chance")
        self.play(*[ReplacementTransform(a, b) for a, b in
                    zip(alternatives, [*top, *left])], run_time=1.08)
        self.at("a grid can organize")
        self.play(LaggedStart(*[DrawBorderThenFill(tile) for tile in tiles],
                              lag_ratio=0.19), run_time=1.03)
        self.at("every possible pairing")
        self.play(FadeOut(VGroup(incoming, joined)),
                  LaggedStart(*[arrivals(g, i) for i, g in enumerate(cards)],
                              lag_ratio=0.44), run_time=1.95)
        self.finish()


class S06Probability(SpokenScene):
    def construct(self):
        tiles, top, left, cards, _, _ = punnett()
        self.add(tiles, top, left, cards)
        half_positions = [*[m.get_center() + RIGHT * 1.08 for m in top],
                          *[m.get_center() + LEFT * 1.18 for m in left]]
        halves = VGroup(*[M("1/2", 33, YELLOW, weight=BOLD).move_to(at)
                          for at in half_positions])
        self.at("each parent makes")
        self.play(LaggedStart(*[FadeIn(mark, shift=RIGHT * 0.10) for mark in halves],
                              lag_ratio=0.40), run_time=2.38)
        self.at("equally often")
        self.play(FadeOut(cards), run_time=0.78)
        self.at("every box")
        quarters = VGroup(*[M("1/4", 55, YELLOW, weight=BOLD).move_to(tile)
                            for tile in tiles]).set_z_index(2)
        self.play(LaggedStart(*[AnimationGroup(tint(tile), FadeIn(mark))
                                for tile, mark in zip(tiles, quarters)],
                              lag_ratio=0.35), run_time=2.13)
        self.at("grids area")
        title = label("probability map", point(3.68, 0.10), YELLOW, 45)
        self.play(FadeIn(title), run_time=0.75)
        self.play(LaggedStart(*[tint(tile, "#364B33") for tile in tiles],
                              lag_ratio=0.33), run_time=1.34)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        tiles, top, left, marks, question = prediction()
        self.add(tiles, top, left)
        self.at("both parents can send")
        self.play(LaggedStart(*[trace(cell) for cell in (*top, *left)],
                              lag_ratio=0.44), run_time=2.75)
        self.at("predict which pairing")
        self.play(FadeIn(question), run_time=0.72)
        self.play(LaggedStart(*[FadeIn(mark, shift=UP * 0.15) for mark in marks],
                              lag_ratio=0.34), run_time=1.65)
        self.at("watch the allele cards")
        bright = "#50684B"
        for cell, indices in [(top[0], (0, 2)), (top[1], (1, 3)),
                              (left[0], (0, 1)), (left[1], (2, 3))]:
            self.play(trace(cell), *[tint(tile, bright if j in indices else GRID_FILL)
                                    for j, tile in enumerate(tiles)], run_time=0.72)
        self.play(*[tint(tiles[j], GRID_FILL) for j in (2, 3)], run_time=0.79)
        self.finish()


class S08Pause(NarratedScene):
    def construct(self):
        self.add(*prediction())
        self.wait(self.narration_s)


class S09Reveal(SpokenScene):
    def construct(self):
        tiles, top, left, marks, question = prediction()
        _, _, _, cards, blooms, _ = punnett()
        self.add(tiles, top, left, marks, question)
        self.at("white appears only")
        self.play(FadeOut(question), *[tint(tile, "#425D49") for tile in tiles],
                  run_time=0.31)
        # The audio transcript spells the spoken lowercase p as “pea”.
        self.at("small pea arrives")
        self.play(trace(top[1]), trace(left[1]), run_time=0.74)
        self.at("from both parents")
        self.play(FadeOut(marks[3]), tint(tiles[3]), run_time=0.23)
        self.play(arrivals(cards[3], 3), run_time=0.65)
        ring = SurroundingRectangle(tiles[3], color=YELLOW, buff=-0.10,
                                    corner_radius=0.11, stroke_width=3.5)
        self.play(GrowFromCenter(blooms[3]), Create(ring), run_time=1.22)
        self.at("other pairings carry")
        self.play(FadeOut(marks[:3]), FadeOut(ring),
                  *[tint(tile, GRID_FILL) for tile in tiles], run_time=0.25)
        self.play(LaggedStart(*[arrivals(genes, i)
                                for i, genes in enumerate(cards[:3])],
                              lag_ratio=0.36), run_time=1.37)
        self.at("their flowers are")
        self.play(LaggedStart(*[GrowFromCenter(bloom) for bloom in blooms[:3]],
                              lag_ratio=0.30), run_time=1.66)
        self.finish()


class S10Read(SpokenScene):
    def construct(self):
        tiles, top, left, cards, blooms, _ = punnett()
        self.add(tiles, top, left, cards, blooms)
        genotype, bar, phenotype = ratios()
        self.at("read genotype before")
        self.play(LaggedStart(*[Indicate(p, color=YELLOW, scale_factor=1.06)
                                for p in cards], lag_ratio=0.29), run_time=2.42)
        self.at("genotype pattern has")
        self.play(LaggedStart(*[FadeIn(item, shift=UP * 0.10) for item in genotype],
                              lag_ratio=0.30), run_time=2.12)
        self.at("complete dominance combines")
        self.play(LaggedStart(*[Indicate(b, color=PURPLE, scale_factor=1.13)
                                for b in blooms[:3]], lag_ratio=0.4), run_time=1.77)
        self.at("into the same")
        self.play(GrowFromEdge(bar[0], LEFT), run_time=0.73)
        self.play(GrowFromEdge(bar[1], LEFT), run_time=0.50)
        self.play(FadeIn(phenotype), run_time=0.62)
        self.finish()


class S10Count(SpokenScene):
    def construct(self):
        tiles, top, left, cards, blooms, _ = punnett()
        genotype, bar, phenotype = ratios()
        self.add(tiles, top, left, cards, blooms, genotype, bar, phenotype)
        self.at("grid predicts the genotype")
        lit = "#50684B"
        for group, answer in zip(((0,), (1, 2), (3,)), genotype[::2]):
            self.play(trace(answer, PALE_BLUE),
                      *[tint(tile, lit if k in group else GRID_FILL)
                        for k, tile in enumerate(tiles)], run_time=0.69)
        self.at("shown below it")
        self.play(Create(Underline(genotype, color=PALE_BLUE, buff=0.12),
                         remover=True), run_time=1.03)
        self.at("grouping by visible color")
        self.play(LaggedStart(*[tint(tile, "#574568") for tile in tiles[:3]],
                              lag_ratio=0.42), tint(tiles[3], GRID_FILL), run_time=1.28)
        self.play(tint(tiles[3], "#4D5A68"), run_time=0.58)
        self.at("phenotype pattern")
        self.play(trace(bar), run_time=1.12)
        # Each index is one draw from the four equally likely boxes.
        trials = (0, 3, 2, 3, 1, 0, 2, 0, 1, 3, 1, 2)
        samples = ValueTracker(0)
        count = lambda: int(round(samples.get_value()))
        whites = lambda: trials[:count()].count(3)
        readout = Readout(
            [("offspring", count, "{:2d}", PALE_BLUE),
             ("white", whites, "{:2d}", WHITE),
             ("white share", lambda: f"{whites() / count():4.0%}" if count() else "   —",
              "{}", YELLOW)],
            at=point(3.91, 1.70), widest=[12, 12, "100%"], size=29,
        )
        self.at("both describe chances")
        self.play(FadeIn(readout), *[tint(tile, GRID_FILL) for tile in tiles], run_time=0.57)
        previous = None
        for i in range(0, len(trials), 3):
            batch = VGroup(*[flower(WHITE if j == 3 else PURPLE, ORIGIN, 0.83)
                             for j in trials[i:i + 3]]
                           ).arrange(RIGHT, buff=0.25).move_to(point(3.53, -0.53))
            if previous is not None:
                self.play(FadeOut(previous, shift=RIGHT * 0.57), run_time=0.12)
            self.play(FadeIn(batch, shift=RIGHT * 0.63), samples.animate.set_value(i + 3),
                      run_time=0.32, rate_func=linear)
            previous = batch
        self.finish()


class S11Chance(SpokenScene):
    def construct(self):
        tiles, top, left, cards, blooms, _ = punnett()
        genotype, bar, phenotype = ratios()
        self.add(tiles, top, left, cards, blooms, genotype, bar, phenotype)
        center = point(-1.65, 0.23)
        quarters = VGroup(*[AnnularSector(
            inner_radius=1.10, outer_radius=2.26, angle=PI / 2 - 0.044,
            start_angle=k * PI / 2 + 0.022, arc_center=center,
            stroke_color=YELLOW, stroke_width=2.6, fill_color=GRID_LIT, fill_opacity=1,
        ) for k in range(4)])
        wheel_blooms = VGroup(*[
            flower(c, center + 1.72 * point(np.cos(a), np.sin(a)), 0.93)
            for a, c in zip(np.arange(4) * PI / 2 + PI / 4, (PURPLE, PURPLE, PURPLE, WHITE))
        ])
        self.at("these four boxes")
        self.play(FadeOut(top), FadeOut(left), FadeOut(cards), FadeOut(genotype),
                  FadeOut(bar), FadeOut(phenotype), FadeOut(blooms), run_time=0.5)
        self.play(ReplacementTransform(tiles, quarters), run_time=0.9)
        self.at("equally likely outcomes")
        self.play(FadeIn(wheel_blooms), FadeIn(label("25%\nper box", center, YELLOW, 32)),
                  run_time=0.9)
        self.at("four promised offspring")
        heading = label("Possible batches", point(4.00, 2.50), size=38)
        self.play(FadeIn(heading), FadeIn(scope_tag("schematic", 28, PALE_BLUE)), run_time=0.80)
        for cue, y, colors in [("small batch", 0.85, (PURPLE,) * 4),
                               ("another batch", -1.43, (PURPLE, WHITE, WHITE, PURPLE))]:
            self.at(cue)
            batch = VGroup(*[flower(color, ORIGIN, 0.98) for color in colors]
                           ).arrange(RIGHT, buff=0.26).move_to(point(4.00, y))
            seeds = VGroup(*[Ellipse(width=0.25, height=0.34, color=LEAF,
                                     fill_opacity=1).move_to(bloom)
                             for bloom in batch])
            self.play(FadeIn(seeds), run_time=0.41)
            self.play(LaggedStart(*[ReplacementTransform(s, b) for s, b in zip(seeds, batch)],
                                  lag_ratio=0.27), run_time=1.62)
        self.finish()


class S12Rule(SpokenScene):
    def construct(self):
        tiles, top, left, cards, _, _ = punnett()
        paired = pair("Pp", point(3.93, 2.51), 0.95, 39)
        tokens = VGroup(cell_badge("P", point(2.35, 1.33)),
                        cell_badge("p", point(5.21, 1.33)))
        joined = pair("Pp", point(3.85, 0.31), 0.95, 39)
        self.add(tiles, paired)
        self.at("aleals separate")
        self.play(*[ReplacementTransform(a, b, path_arc=arc)
                    for a, b, arc in zip(paired, tokens, (-0.42, -0.26))], run_time=1.42)
        self.at("sex cells meet by chance")
        # Bring a cell from each parent together on separate converging paths.
        other_parent = cell_badge("p", point(5.78, 2.33))
        self.play(FadeIn(other_parent), FadeOut(tokens[1]), run_time=0.34)
        self.play(tokens[0].animate.move_to(joined[0]),
                  other_parent.animate.move_to(joined[1]), run_time=1.25)
        self.play(swap(tokens[0], joined[0]), swap(other_parent, joined[1]), run_time=0.48)
        self.at("square organizes")
        self.play(FadeIn(top), FadeIn(left), run_time=0.62)
        self.play(LaggedStart(*[arrivals(genes, i)
                                for i, genes in enumerate(cards)],
                              lag_ratio=0.41), run_time=1.70)
        self.at("which offspring will arrive")
        next_plant = label("?", point(5.15, -2.22), YELLOW, 60)
        loop = CubicBezier(point(3.18, -0.35), point(1.29, -0.93),
                           point(2.14, -2.22), point(4.45, -2.22),
                           color=YELLOW, stroke_width=3.0)
        marker = Dot(loop.get_start(), radius=0.125, color=YELLOW)
        self.play(FadeIn(next_plant), Create(loop), run_time=0.48)
        self.play(MoveAlongPath(marker, loop), run_time=1.32)
        self.finish()


class S13End(EndCard):
    LINE = "Allele separation creates inheritance chances;\nPunnett squares organize, not guarantee, outcomes."
