"""Controlled genetic crosses, shown on one breeding workbench.

Green/yellow: seed colour; round/wrinkled: seed texture. Blue: observed
counts and A. Purple: a. Gold: expected counts and probabilities.
Slate: structure. Red: exclusion, doubt, and red fly eyes.
"""

from base64 import b85decode
from functools import lru_cache
from io import BytesIO
from itertools import product
from math import erf, exp, pi, sqrt

from PIL import Image

from bp_parts import *
from bp_style import EndCard

PURPLE = "#B58CD9"
TABLE = "#29303C"
EDGE = "#496377"
CELL = "#34495C"
OBSERVED = (315, 108, 101, 32)
MENDEL = (5474, 1850)
RATIO = (9, 3, 3, 1)
EXPECTED = tuple(sum(OBSERVED) * part / sum(RATIO) for part in RATIO)
TERMS = tuple((o - e) ** 2 / e for o, e in zip(OBSERVED, EXPECTED))
QUESTION = "Break the ratio, or fit chance?"
GRID_X, GRID_Y, GRID_SIDE = 2.13, 0.02, 4.52
GAMETES = ("AB", "Ab", "aB", "ab")


def p(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, size=32, color=TEXT):
    return T(text, size, color).move_to(p(x, y))


def num(text, x, y, size=34, color=TEXT):
    return M(str(text), size, color).move_to(p(x, y))


def tile(width, height, x, y, fill=CELL, edge=EDGE, opacity=1, radius=0.18):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        fill_color=fill, fill_opacity=opacity, stroke_color=edge, stroke_width=2,
    ).move_to(p(x, y))


def bench():
    panel = tile(13.18, 7.18, 0, 0, TABLE, "#3A4B5D", radius=0.28).set_z_index(-10)
    # 2026-12-09: a background-coloured notch keeps the top-right Hex stamp rectangle clear, so make_web
    # stamps the brand mark (the full-frame panel there made it skip the stamp for the whole film).
    notch = RoundedRectangle(width=1.2, height=1.2, corner_radius=0.2, fill_color=BG, fill_opacity=1,
                             stroke_width=0).move_to(p(6.75, 3.62)).set_z_index(-9)
    notch.layout_ok = "edge"   # invisible (background colour); it meets the frame corner on purpose
    return VGroup(panel, notch)


def seed(x=0, y=0, radius=0.5, wrinkled=False, color=GREEN):
    """Pea texture, maintained in silhouettes and the phenotype key."""
    if wrinkled:
        points = [
            radius * (1 + 0.11 * np.cos(7 * a)) * p(np.cos(a), np.sin(a))
            for a in np.linspace(0, TAU, 57)
        ]
        shell = VMobject().set_points_smoothly(points).set_stroke(color, 2)
    else:
        shell = Circle(radius, color=color, stroke_width=2)
    shell.set_fill(color, 0.88)
    shine = Arc(radius=radius * 0.66, start_angle=1.0, angle=1.35,
                stroke_color=TEXT, stroke_width=2.2, stroke_opacity=0.56)
    return VGroup(shell, shine).move_to(p(x, y))


def link(x1, y1, x2, y2, color=EDGE):
    return Line(p(x1, y1), p(x2, y2), color=color, stroke_width=3.2)


def arrow(x1, y1, x2, y2, color=GOLD):
    return Arrow(p(x1, y1), p(x2, y2), buff=0, color=color,
                 stroke_width=4, max_tip_length_to_length_ratio=0.22)


def pea_flower(x, y, scale=1, opened=False, petal_color=BLUE):
    """Schematic flower, with the enclosed anthers and stigma visible in cutaway."""
    stem = VMobject(stroke_color=GREEN, stroke_width=12).set_points_smoothly(
        [p(-0.2, -2.0), p(0, -1.26), p(0, -0.38)]
    )
    leaves = VGroup(*(
        Ellipse(width=1.21, height=0.45, fill_color=GREEN, fill_opacity=0.65, stroke_width=0)
        .rotate(side * 0.47).move_to(p(side * 0.58, -1.35 + max(0, side) * 0.46))
        for side in (-1, 1)
    ))
    petals = VGroup(*(
        Ellipse(width=1.43, height=2.55, color=petal_color, stroke_width=3,
                fill_color=petal_color, fill_opacity=0.29)
        .rotate(side * (1.04 if opened else 0.36))
        .move_to(p(side * (1.04 if opened else 0.49), 0.56))
        for side in (-1, 1)
    ))
    stigma = VGroup(link(0, -0.43, 0, 0.70, GREEN).set_stroke(width=8),
                    Dot(p(0, 0.70), radius=0.13, color=GREEN))
    anthers = VGroup(*(Dot(p(s * 0.39, 0.32), radius=0.15, color=YELLOW) for s in (-1, 1)))
    return VGroup(stem, leaves, petals, stigma, anthers).scale(scale, about_point=ORIGIN).shift(p(x, y))


def transfer(scene, path, seconds, count=9):
    """Pollen moves along the transfer path, then settles at its destination."""
    grains = (Dot(path.get_start(), radius=0.062, color=YELLOW) for _ in range(count))
    stream = LaggedStart(*(
        Succession(FadeIn(g, run_time=0.10), MoveAlongPath(g, path, rate_func=linear),
                   FadeOut(g, run_time=0.15))
        for g in grains
    ), lag_ratio=0.18)
    scene.play(stream, run_time=seconds)


def allele_color(allele):
    return BLUE if allele.isupper() else PURPLE


def genotype(egg, pollen):
    return "".join("".join(sorted(pair)) for pair in zip(egg, pollen))


def cross_grid(gametes=("A", "a")):
    """Fixed grid and separate egg/pollen edges, shared across generations."""
    n = len(gametes)
    step = GRID_SIDE / n
    x0, y0 = GRID_X - GRID_SIDE / 2, GRID_Y + GRID_SIDE / 2
    cells, tops, sides = VGroup(), VGroup(), VGroup()
    for i, allele in enumerate(gametes):
        x = x0 + (i + 0.5) * step
        y = y0 - (i + 0.5) * step
        color = allele_color(allele) if n == 2 else TEXT
        tops.add(num(allele, x, 2.68, 36 if n == 2 else 30, color))
        sides.add(num(allele, -0.90, y, 36 if n == 2 else 30, color))
    for row, col in product(range(n), repeat=2):
        x = x0 + (col + 0.5) * step
        y = y0 - (row + 0.5) * step
        cells.add(tile(step - 0.10, step - 0.10, x, y, radius=0.16 if n == 2 else 0.10).set_z_index(-1))
    eggs = label("Eggs", GRID_X, 3.27, 29, TEXT)
    pollen = label("Pollen", -1.15, 2.83, 29, TEXT)
    return cells, tops, sides, eggs, pollen


def gamete_parts(top, side):
    targets = [*top, *side]
    wells = VGroup(*(
        tile(1.25, 0.65, t.get_x() + 0.23, t.get_y(),
             "#3D5770" if a.isupper() else "#553E60", allele_color(a)).set_z_index(-1)
        for a, t in zip(("A", "a", "A", "a"), targets)
    ))
    halves = VGroup(*(num("½", t.get_x() + 0.52, t.get_y(), 28, GOLD) for t in targets))
    return wells, halves


def pea_cells_shown(cells):
    for i, cell in enumerate(cells):
        cell.set_fill("#604957" if i == 3 else "#415D75")
    return cells


def pea_genotypes(cells, yshift=0.33):
    return VGroup(*(
        num(genotype(egg, grain), cell.get_x(), cell.get_y() + yshift, 40,
            PURPLE if egg == grain == "a" else BLUE)
        for cell, (egg, grain) in zip(cells, product(("A", "a"), repeat=2))
    ))


def pea_outcomes(cells):
    return VGroup(*(
        VGroup(seed(cell.get_x(), cell.get_y() - 0.26, 0.31, i == 3),
               label("Wrinkled" if i == 3 else "Round", cell.get_x(), cell.get_y() - 0.82, 28))
        for i, cell in enumerate(cells)
    ))


def pea_reference():
    return num("3:1", GRID_X, -2.91, 44, GOLD)


def dihybrid_outcomes(cells):
    classes = [2 * ("A" not in g) + ("B" not in g)
               for g in (genotype(egg, grain) for egg, grain in product(GAMETES, repeat=2))]
    return VGroup(*(seed(cell.get_x(), cell.get_y(), 0.32, kind >= 2,
                          GREEN if kind % 2 else YELLOW)
                    for cell, kind in zip(cells, classes))), classes


class S01Hook(SpokenScene):
    def construct(self):
        parent_left = seed(-2.43, 1.83, 0.91)
        parent_right = seed(2.43, 1.83, 0.91, True)
        times = label("×", 0, 1.83, 60, GOLD)
        cross = VGroup(link(-2.43, 0.79, -2.43, 0.53), link(2.43, 0.79, 2.43, 0.53),
                       link(-2.43, 0.53, 2.43, 0.53), arrow(0, 0.53, 0, -0.08))
        hybrids = VGroup(*(seed(x, -0.85, 0.55) for x in (-1.72, 0, 1.72)))
        self.add(bench(), parent_left, parent_right)
        self.at("Cross round")
        self.play(FadeIn(times), Create(cross), run_time=1.75)
        self.at("wrinkled vanishes")
        self.play(LaggedStart(*(GrowFromCenter(s) for s in hybrids), lag_ratio=0.36), run_time=1.65)
        self.at("Where did it go")
        well = tile(1.41, 1.30, 3.32, -0.85, "#495A6C")
        unknown = VGroup(well, label("?", 3.32, -0.85, 66, GOLD))
        hybrid_tag = label("F1 hybrids", -3.78, -0.85, 33, BLUE)
        self.play(GrowFromCenter(well), FadeIn(unknown[1]), FadeIn(hybrid_tag), run_time=1.05)
        self.at("Self pollinate")
        self_loop = CurvedArrow(p(0.61, -0.71), p(0.32, -1.45), angle=2.75, color=GOLD)
        self.play(Create(self_loop), FadeOut(hybrids[0]), FadeOut(hybrids[2]), run_time=1.10)
        tray_y = -2.35
        offspring_tray = tile(9.85, 1.13, 0, tray_y, fill="#314457")
        offspring = VGroup(*(seed(x, tray_y, 0.43, i == 3)
                             for i, x in enumerate((-3.55, -1.18, 1.18, 3.55))))
        schematic = scope_tag(size=28, color=TEXT).move_to(p(5.12, -3.33))
        self.play(FadeIn(offspring_tray), FadeIn(schematic), run_time=0.36)
        self.play(LaggedStart(*(GrowFromCenter(s) for s in offspring[:3]), lag_ratio=0.34),
                  run_time=0.60)
        self.at("wrinkled returns")
        self.play(FadeOut(unknown), GrowFromCenter(offspring[-1]), run_time=0.66)
        self.at("near one in four")
        ratio = num("≈ 1 in 4", 4.19, -1.47, 37, GOLD)
        highlight = tile(2.17, 1.02, 3.55, tray_y, "#626151", GOLD, radius=0.15).set_z_index(1)
        offspring[-1].set_z_index(2)
        self.play(GrowFromCenter(highlight), run_time=0.95)
        self.play(FadeIn(ratio), run_time=0.63)
        self.at("How do controlled")
        self.play(FadeOut(highlight), run_time=0.56)
        self.at("tell chance from")
        prompt = question_card("Chance or a broken rule?", y=-3.30, size=33)
        self.play(FadeIn(prompt), run_time=0.62)
        self.finish()


class S02Title(TitleCard):
    TITLE = "Controlled Genetic Crosses"
    LESSON = "Controlled Genetic Crosses"

    def construct(self):
        title = fit_text(self.TITLE, max_w=11.8, size=56, min_size=46, font=TITLE_FONT)
        self.add(bench(), seed(-1.0, 1.27, 0.46), seed(1.0, 1.27, 0.46, True),
                 title.move_to(p(0, -0.15)), link(-1.3, -0.98, 1.3, -0.98, GOLD))
        self.wait(2.0)


class S03CrossGametes(SpokenScene):
    def construct(self):
        flower = pea_flower(-3.39, 0.29, 1.37)
        self.add(bench(), flower)
        self.at("encloses its pollen")
        self.play(Indicate(flower[2], color=BLUE, scale_factor=1.04), run_time=1.15)
        self.at("left alone")
        loop = ArcBetweenPoints(p(-3.92, 0.73), p(-3.39, 1.25), angle=-2.6)
        transfer(self, loop, 1.40)
        self.at("line stays pure")
        selfed = label("Self-pollination", 2.10, 0.93, 40, GOLD)
        copies = VGroup(*(seed(x, -0.39, 0.48) for x in (0.64, 2.10, 3.56)))
        self.play(LaggedStart(*(GrowFromCenter(s) for s in copies), lag_ratio=0.26),
                  FadeIn(selfed), run_time=1.29)
        self.at("Open by hand")
        donor = pea_flower(3.13, 0.29, 1.37, opened=True, petal_color=PURPLE)
        self.play(FadeOut(selfed), FadeOut(copies), run_time=0.34)
        self.play(Transform(flower, pea_flower(-3.39, 0.29, 1.37, opened=True)),
                  FadeIn(donor), run_time=0.74)
        self.at("pure lines cross")
        path = ArcBetweenPoints(donor[4][0].get_center(), flower[3][1].get_center(), angle=-0.71)
        transfer(self, path, 1.64)
        self.at("Each plant carries")
        holder = tile(4.60, 2.38, 2.37, -0.13)
        self.play(FadeOut(donor), FadeIn(holder), run_time=0.63)
        pair = VGroup(num("A", 1.62, -0.13, 73, BLUE), num("a", 3.12, -0.13, 73, PURPLE))
        self.at("two copies")
        self.play(LaggedStart(*(FadeIn(a, shift=DOWN * 0.40) for a in pair), lag_ratio=0.45), run_time=1.25)
        self.at("versions are called")
        alleles = label("Alleles", 2.37, 1.64, 35, GOLD)
        self.play(FadeIn(alleles), run_time=0.59)
        self.play(Indicate(pair, color=TEXT, scale_factor=1.11), run_time=1.12)
        self.at("first generation hybrid")
        hybrid = seed(-3.80, 0.17, 1.36)
        self.play(FadeOut(flower), run_time=0.43)
        self.play(GrowFromCenter(hybrid), run_time=0.81)
        self.at("F1 is")
        f1 = label("F1 hybrid", -3.80, 2.03, 37, BLUE)
        self.play(FadeIn(f1), run_time=0.60)
        self.at("heterozygous big")
        het = label("Heterozygous", 2.37, 1.64, 35, GOLD)
        self.play(swap(alleles, het, run_time=0.78))
        self.play(pair[0].animate.shift(RIGHT * 0.45), pair[1].animate.shift(LEFT * 0.45),
                  run_time=0.81)
        self.at("Segregation deals")
        _, top, side, eggs, pollen = cross_grid()
        self.play(FadeOut(holder), FadeOut(het), run_time=0.39)
        wells, halves = gamete_parts(top, side)
        pollen_alleles = pair.copy()
        self.play(*(ReplacementTransform(old, new) for old, new in zip(pair, top)), run_time=0.91)
        self.play(FadeIn(wells[0]), FadeIn(wells[1]), FadeIn(eggs), run_time=0.46)
        self.at("egg or pollen")
        self.play(*(ReplacementTransform(old, new) for old, new in zip(pollen_alleles, side)),
                  run_time=0.81)
        self.play(FadeIn(wells[2]), FadeIn(wells[3]), FadeIn(pollen), run_time=0.39)
        self.play(FadeIn(halves), run_time=0.52)
        self.finish()


class S04PunnettBoxes(SpokenScene):
    def construct(self):
        cells, top, side, eggs, pollen = cross_grid()
        hybrid = seed(-3.8, 0.17, 1.36)
        f1 = label("F1 hybrid", -3.80, 2.03, 37, BLUE)
        wells, halves = gamete_parts(top, side)
        self.add(bench(), wells, halves, top, side, eggs, pollen, hybrid, f1)
        self.at("Punnett square pairs")
        self.play(FadeOut(hybrid), FadeOut(f1), FadeOut(wells), FadeOut(halves), run_time=0.64)
        self.play(LaggedStart(*(FadeIn(c) for c in cells), lag_ratio=0.22), run_time=1.56)
        self.at("Half times half")
        eq = num("½ × ½ = ¼", -3.73, -0.10, 39, GOLD)
        quarters = VGroup(*(num("¼", c.get_x(), c.get_y() - 0.35, 35, GOLD) for c in cells))
        self.play(Write(eq), run_time=1.02)
        reveals = [AnimationGroup(FadeIn(q, shift=DOWN * 0.12), cell.animate.set_fill("#5B5E49"))
                   for cell, q in zip(cells, quarters)]
        self.play(LaggedStart(*reveals, lag_ratio=0.42), run_time=2.25)
        genes = pea_genotypes(cells)
        self.at("One is big")
        self.play(FadeIn(genes[0]), cells[0].animate.set_fill("#415D75"), run_time=0.75)
        self.at("two are heterozygous")
        self.play(LaggedStart(*(AnimationGroup(FadeIn(genes[i]), cells[i].animate.set_fill("#415D75"))
                               for i in (1, 2)), lag_ratio=0.45), run_time=1.15)
        self.at("One is little")
        self.play(FadeIn(genes[3]), cells[3].animate.set_fill("#604957"), run_time=0.81)
        self.at("Complete dominance")
        self.play(FadeOut(quarters), FadeOut(eq), run_time=0.40)
        outcomes = pea_outcomes(cells)
        self.play(LaggedStart(*(FadeIn(r, shift=DOWN * 0.12) for r in outcomes), lag_ratio=0.38),
                  run_time=1.59)
        self.at("giving three")
        self.play(GrowFromCenter(pea_reference()), run_time=0.82)
        self.finish()


def bar(plot, x, value, width, color=BLUE):
    foot = plot.pt(x, 0)
    height = plot.pt(x, value)[1] - foot[1]
    return Rectangle(width=width, height=height, stroke_width=0,
                     fill_color=color, fill_opacity=0.87).move_to(foot + UP * height / 2)


class S05MendelCounts(SpokenScene):
    def construct(self):
        cells, top, side, eggs, pollen = cross_grid()
        genes, outcomes, ref = pea_genotypes(cells), pea_outcomes(cells), pea_reference()
        self.add(bench(), pea_cells_shown(cells), top, side, eggs, pollen, genes, outcomes, ref)
        plot = Plot(box=(-6.10, -2.51, -1.64, 2.23), xr=(0, 2), yr=(0, 6100),
                    color=GREY, stroke=2.7)
        two_seeds = VGroup(*(seed(plot.pt(i, 0)[0], -2.08, 0.27, j == 1)
                            for j, i in enumerate((0.52, 1.48))))
        heading = label("Mendel’s F2 seeds", -4.58, 3.20, 29)
        tally = num(f"{sum(MENDEL):,}", -4.58, 2.68, 40, BLUE)
        self.at("Mendel counted")
        self.play(Create(plot), FadeIn(heading), run_time=1.03)
        self.at("7 ,324")
        self.play(Write(tally), run_time=1.24)
        self.at("seeds from self")
        self.play(LaggedStart(*(GrowFromCenter(s) for s in two_seeds), lag_ratio=0.4),
                  run_time=1.4)
        bars = VGroup(*(bar(plot, x, v, 1.13) for x, v in zip((0.52, 1.48), MENDEL)))
        counts = VGroup(*(num(f"{v:,}", b.get_x(), b.get_top()[1] + 0.27, 29, TEXT)
                           for v, b in zip(MENDEL, bars)))
        self.at("pollinated F1 hybrids")
        source_label = label("From self-pollinated F1", -3.79, 0.07, 28)
        source = VGroup(tile(source_label.width + 0.36, 0.84, -3.79, 0.07, "#46627D", BLUE),
                        source_label)
        self.play(FadeIn(source), run_time=0.82)
        self.at("5 ,474")
        self.play(FadeOut(source), run_time=0.33)
        self.play(GrowFromEdge(bars[0], DOWN), run_time=1.13)
        self.play(FadeIn(counts[0]), run_time=0.56)
        self.at("1 ,850")
        self.play(GrowFromEdge(bars[1], DOWN), run_time=1.27)
        self.play(FadeIn(counts[1]), run_time=0.56)
        self.at("Dividing gives")
        expression = f"{MENDEL[0]:,} ÷ {MENDEL[1]:,}"
        division = num(expression, -3.24, -2.98, 31)
        divide_tile = tile(5.38, 0.82, -3.24, -2.98, "#4E5662", EDGE)
        self.play(FadeIn(divide_tile), Write(division), run_time=0.84)
        result = num(f"{expression} = {MENDEL[0] / MENDEL[1]:.2f}", -3.24, -2.98, 31, GOLD)
        self.play(swap(division, result, run_time=0.65))
        self.at("near 3 to 1")
        self.play(Indicate(ref, color=GOLD, scale_factor=1.20), run_time=1.05)
        self.at("Two unlinked genes")
        grid4, top4, side4, _, _ = cross_grid(GAMETES)
        self.play(FadeOut(VGroup(plot, two_seeds, heading, tally, bars, counts, divide_tile, result)),
                  FadeOut(VGroup(genes, outcomes, top, side, ref)), run_time=0.57)
        self.play(ReplacementTransform(cells, grid4), FadeIn(top4), FadeIn(side4), run_time=1.18)
        quarter_top = num("¼ each", 4.94, 3.31, 28, GOLD)
        quarter_side = num("¼ each", -2.19, 2.20, 28, GOLD)
        self.at("16 boxes")
        self.play(FadeIn(quarter_top), FadeIn(quarter_side), run_time=0.49)
        tokens, kinds = dihybrid_outcomes(grid4)
        grouped = [VGroup(*(token for token, k in zip(tokens, kinds) if k == i)) for i in range(4)]
        self.play(LaggedStart(*(FadeIn(g) for g in grouped[:-1]), lag_ratio=0.43),
                  run_time=0.90)
        self.at("9 to 3 to 3")
        ratio = num("9:3:3:1", GRID_X, -2.91, 44, GOLD)
        self.play(FadeIn(grouped[-1]), FadeIn(ratio), run_time=0.55)
        self.finish()


def offspring_plot():
    """Mendel's four measured classes and predictions at fixed table coordinates."""
    ax = Plot(box=(-5.99, 5.92, -1.54, 2.53), xr=(0, 4), yr=(0, 368),
              color=GREY, stroke=2.6)
    xs = (0.48, 1.48, 2.48, 3.48)
    bars = VGroup(*(bar(ax, x, v, 1.22) for x, v in zip(xs, OBSERVED)))
    ticks, observed_labels, expected_labels, classes = (VGroup() for _ in range(4))
    for i, (x, obs, expect) in enumerate(zip(xs, OBSERVED, EXPECTED)):
        at = ax.pt(x, expect)
        ticks.add(Line(at + LEFT * 0.66, at + RIGHT * 0.68, color=GOLD, stroke_width=4.4))
        observed_label = num(obs, at[0], ax.pt(x, obs)[1] + 0.31, 33, BLUE)
        expected_label = num(f"{expect:.2f}", at[0], at[1] + 0.03, 28, GOLD)
        if i == 1:
            expected_label.next_to(ticks[-1], RIGHT, buff=0.16)
        elif i == 2:
            expected_label.next_to(observed_label, UP, buff=0.17)
        else:
            expected_label.align_to(at + RIGHT * 0.77, LEFT)
        observed_labels.add(observed_label)
        expected_labels.add(expected_label)
        classes.add(VGroup(seed(at[0], -1.88, 0.19, i >= 2, GREEN if i % 2 else YELLOW),
                           label(("Round" if i < 2 else "Wrinkled") +
                                 (" green" if i % 2 else " yellow"), at[0], -2.34, 28)))
    return ax, bars, ticks, observed_labels, expected_labels, classes


def mendel_heading():
    return label("556 F2 offspring seeds", -2.99, 3.10, 36)


def mendel_key():
    return VGroup(label("Observed", 2.05, 3.10, 28, BLUE),
                  label("Expected", 4.37, 3.10, 28, GOLD))


def prediction_card():
    q = question_card(QUESTION, y=-3.06, size=39, color=TEXT)
    ground = tile(9.80, 0.82, -0.50, -3.06, "#6E5C43", GOLD).set_z_index(-1)
    return VGroup(ground, q)


class S06Predict(SpokenScene):
    def construct(self):
        cells, top, side, eggs, pollen = cross_grid(GAMETES)
        tokens, kinds = dihybrid_outcomes(cells)
        quarters = VGroup(num("¼ each", 4.94, 3.31, 28, GOLD),
                          num("¼ each", -2.19, 2.20, 28, GOLD))
        ratio = num("9:3:3:1", GRID_X, -2.91, 44, GOLD)
        self.add(bench(), cells, top, side, eggs, pollen, quarters, ratio, tokens)
        ax, bars, ticks, obs, exp_labels, classes = offspring_plot()
        heading = mendel_heading()
        key = mendel_key()
        self.at("Mendel counted")
        self.play(FadeOut(VGroup(top, side, eggs, pollen, quarters, ratio)), run_time=0.43)
        self.play(FadeIn(heading), FadeOut(cells), run_time=0.46)
        self.at("offspring seeds")
        targets = [c[0] for c in classes]
        # One sample seed from each group becomes the corresponding chart key.
        exemplar_indices = [kinds.index(i) for i in range(4)]
        self.play(*(ReplacementTransform(tokens[j], target)
                    for j, target in zip(exemplar_indices, targets)),
                  FadeOut(VGroup(*(t for i, t in enumerate(tokens) if i not in exemplar_indices))),
                  run_time=0.95)
        self.at("from self pollinated")
        origin = label("From self-pollinated F1 hybrids", -0.5, -3.04, 32, TEXT)
        plaque = tile(origin.width + 0.63, 0.79, -0.5, -3.04, "#3E536A", EDGE)
        provenance = VGroup(plaque, origin)
        self.play(Create(ax), FadeIn(VGroup(*(c[1] for c in classes)), shift=DOWN * 0.11),
                  FadeIn(provenance), run_time=0.92)
        self.at("He got")
        self.play(FadeOut(provenance), FadeIn(key[0]), run_time=0.37)
        for cue, i in (("315 round", 0), ("108 round", 1), ("101 yellow", 2), ("32 green", 3)):
            self.at(cue)
            self.play(GrowFromEdge(bars[i], DOWN), run_time=1.12)
            self.play(FadeIn(obs[i]), run_time=0.43)
        self.at("9 sixteenths")
        lhs = num(f"9/16 × {sum(OBSERVED)}", -2.02, -3.02, 36, GOLD)
        rhs = num(f"= {EXPECTED[0]:.2f}", 1.35, -3.02, 36, GOLD)
        math_plate = tile(7.95, 0.80, -0.48, -3.02, "#464A4F", EDGE)
        self.play(FadeIn(math_plate), Write(lhs), FadeIn(key[1]), run_time=1.55)
        self.at("312 .75")
        self.play(FadeIn(rhs), Create(ticks[0]), FadeIn(exp_labels[0]), run_time=1.18)
        self.at("None matches", lead=0.88)
        self.play(*(Create(tick) for tick in ticks[1:]), FadeIn(exp_labels[1:]), run_time=0.38)
        self.at("Do those misses")
        ground, q = prediction_card()
        self.play(swap(VGroup(math_plate, lhs, rhs), q, run_time=0.92))
        self.at("chance", lead=-0.10)
        self.play(FadeIn(ground, rate_func=linear), run_time=1.34)
        self.finish()


class S07Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(bench(), mendel_heading(), mendel_key(), *offspring_plot(), prediction_card())
        self.wait(4.5)


def chi_density(statistic):
    """Chi-square density for four phenotype classes and one fixed total."""
    return sqrt(statistic / (2 * pi)) * exp(-statistic / 2)


def chi_tail_start():
    """Find the 95th percentile for the reference distribution (three degrees of freedom)."""
    low, high = 0, 14
    for _ in range(32):
        mid = (low + high) / 2
        cdf = erf(sqrt(mid / 2)) - sqrt(2 * mid / pi) * exp(-mid / 2)
        if cdf < 0.95:
            low = mid
        else:
            high = mid
    return (low + high) / 2


def area_under(plot, start, end, color):
    points = [plot.pt(v, chi_density(v)) for v in np.linspace(start, end, 100)]
    return Polygon(plot.pt(start, 0), *points, plot.pt(end, 0), stroke_width=0,
                   fill_color=color, fill_opacity=0.52)


class S08Chisquare(SpokenScene):
    def construct(self):
        chart = offspring_plot()
        ax, bars, ticks, obs, exp_labels, classes = chart
        heading, key = mendel_heading(), mendel_key()
        self.add(bench(), heading, key, *chart)
        self.at("They fit chance")
        answer = VGroup(tile(5.50, 0.82, -0.50, -3.06, "#3D614F", GREEN),
                        label("Fits chance", -0.50, -3.06, 40, TEXT))
        self.add(answer)
        self.at("predicts a spread")
        # Trace the actual difference at each bar's end, once, with its true vertical size.
        for b, line in zip(bars, ticks):
            actual, theory = b.get_top()[1], line.get_y()
            gap = Rectangle(width=b.width, height=abs(actual - theory), stroke_width=0,
                            fill_color=TEXT, fill_opacity=1).move_to(p(b.get_x(), (actual + theory) / 2))
            self.play(FadeIn(gap), b.animate.set_fill("#39778F"), run_time=0.35)
            self.play(FadeOut(gap), b.animate.set_fill(BLUE), run_time=0.43)
        self.at("Chi square scores")
        scoring = boxed_label("Chi-square scores the gaps", GOLD, size=30).move_to(answer)
        self.play(swap(answer, scoring, run_time=0.83))
        self.at("For each class")
        self.play(FadeOut(VGroup(heading, key, *chart, scoring)), run_time=0.41)
        chi = num("χ² =", -4.93, 2.63, 44, GOLD)
        example_plate = tile(8.20, 2.29, 0, 0.20, "#3C5067", EDGE)
        example_title = label("Round yellow", 0, 0.93, 33, YELLOW)
        self.play(FadeIn(chi), GrowFromCenter(example_plate), run_time=0.44)
        self.play(FadeIn(example_title), run_time=0.28)
        self.at("square observed minus")
        numerator = num("(observed − expected)²", 0.09, 2.72, 37)
        example_numerator = num(f"({OBSERVED[0]} − {EXPECTED[0]:.2f})²", -1.74, 0.14, 34)
        self.play(Write(numerator), Write(example_numerator), run_time=1.33)
        self.at("divide by expected")
        denominator = num("÷ expected", 0.09, 2.05, 37)
        example_denominator = num(f"÷ {EXPECTED[0]:.2f}", -1.74, -0.45, 34, GOLD)
        self.play(FadeIn(denominator, shift=DOWN * 0.20), FadeIn(example_denominator), run_time=0.79)
        self.at("then add")
        sigma = num("Σ", -3.73, 2.63, 47, GOLD)
        example_term = num(f"≈ {TERMS[0]:.3f}", 2.16, -0.15, 36, BLUE)
        self.play(Write(sigma), Write(example_term), run_time=0.62)
        self.at("When a ratio holds")
        self.play(FadeOut(VGroup(example_plate, example_title, example_numerator,
                                 example_denominator, example_term)), run_time=0.31)
        ax2 = Plot(box=(-5.55, 5.68, -2.04, 0.76), xr=(0, 12), yr=(0, 0.29),
                   color=GREY, stroke=2.5)
        cut = chi_tail_start()
        chance_area = area_under(ax2, 0, cut, TEAL)
        trace = ax2.curve(chi_density, color=TEAL, width=5)
        self.play(Create(ax2), run_time=0.46)
        self.play(Create(trace), FadeIn(chance_area), run_time=0.92)
        self.at("score averages classes")
        avg = ax2.vline(3, color=GOLD, dashed=True)
        avg_label = label("Average = 3", -2.74, 1.30, 29, GOLD)
        self.play(Create(avg), run_time=0.78)
        self.at("Four minus one")
        why = num("4 − 1 = 3", 1.10, 1.30, 39, GOLD)
        why_plate = tile(3.90, 0.78, 1.10, 1.30, "#675843", GOLD)
        self.play(FadeIn(avg_label), GrowFromCenter(why_plate), run_time=0.65)
        self.play(Write(why), run_time=0.69)
        self.at("Mendel's four terms")
        terms = VGroup(*(num(f"{value:.3f}", x, -3.12, 32, BLUE)
                         for value, x in zip(TERMS, (-4.71, -2.55, -0.39, 1.77))))
        plus = VGroup(*(num("+", x, -3.12, 29) for x in (-3.63, -1.47, 0.69)))
        sum_plate = tile(11.34, 0.76, -0.48, -3.12, "#40536B", EDGE)
        self.play(FadeIn(sum_plate), FadeIn(plus),
                  LaggedStart(*(FadeIn(term) for term in terms), lag_ratio=0.37), run_time=1.57)
        statistic = sum(TERMS)
        result = num(f"≈ {statistic:.2f}", 4.22, -3.12, 33, GREEN)
        foot = ax2.pt(statistic, 0)
        peak = ax2.pt(statistic, chi_density(statistic))
        marker = Line(foot, peak, color=GREEN, stroke_width=4)
        tick = Line(foot + LEFT * 0.11, foot + RIGHT * 0.11, color=GREEN, stroke_width=4)
        point = Dot(peak, radius=0.10, color=GREEN).set_stroke(TEXT, width=2)
        axis_label = M(f"{statistic:.2f}", 29, GREEN).next_to(tick, DOWN, buff=0.13)
        self.at("zero point four seven")
        self.play(Write(result), FadeIn(axis_label), FadeIn(tick), run_time=0.38)
        self.play(Create(marker), FadeIn(point), run_time=0.57)
        self.at("well inside chance")
        fit_note = boxed_label("Fits chance", GREEN, size=30).move_to(p(4.75, 1.30))
        self.play(FadeIn(fit_note), run_time=0.64)
        self.at("Scores far above three")
        tail = area_under(ax2, cut, 12, RED)
        tail_curve = ax2.curve(chi_density, x0=cut, color=RED, width=5)
        bound = ax2.pt(cut, 0)[0]
        width = ax2.x1 - bound
        tail_zone = Rectangle(width=width, height=ax2.y1 - ax2.y0, stroke_width=0,
                              fill_color="#65414A", fill_opacity=1).move_to(
                                  p(bound + width / 2, (ax2.y0 + ax2.y1) / 2)
                              ).set_z_index(-1)
        doubt = label("Doubt ratio", 3.58, -1.17, 32, RED)
        self.play(FadeIn(tail_zone), FadeIn(tail), Create(tail_curve), run_time=0.87)
        self.play(FadeIn(doubt), run_time=0.74)
        self.finish()


def check_panel(title, color=TEXT):
    panel = tile(4.60, 4.44, -3.68, -0.04, "#314457")
    heading = fit_text(title, max_w=4.17, size=38, min_size=32, color=color,
                       max_lines=2).move_to(p(-3.68, 1.47))
    return panel, heading


def linkage_pair():
    rods, sites = VGroup(), VGroup()
    for y in (0.15, -0.96):
        rods.add(tile(3.10, 0.61, -3.89, y, "#486185", "#69839D", radius=0.17))
        for x, color in ((-4.35, GOLD), (-3.83, PURPLE)):
            sites.add(Dot(p(x, y), radius=0.115, color=color))
    return VGroup(rods, sites)


class S09Limits(SpokenScene):
    def construct(self):
        cells, top, side, eggs, pollen = cross_grid()
        ref = pea_reference()
        contents = pea_outcomes(cells)
        self.add(bench(), pea_cells_shown(cells), top, side, eggs, pollen, pea_genotypes(cells), contents, ref)
        panel, plan = check_panel("Fix ratio before counting", GOLD)
        self.at("Fix the ratio")
        self.play(FadeIn(panel), run_time=0.65)
        self.play(FadeIn(plan), Indicate(ref, color=GOLD, scale_factor=1.15), run_time=1.05)
        self.at("expecting about five")
        min_count = num("≥ 5", -3.68, 0.00, 64, GOLD)
        each = label("Expected per class", -3.68, -0.97, 33)
        self.play(GrowFromCenter(min_count), run_time=0.83)
        self.play(FadeIn(each), run_time=0.69)
        self.at("Check independence")
        linked = label("Linked genes", -3.68, 1.47, 39, GOLD)
        chrom = linkage_pair()
        self.play(FadeOut(VGroup(plan, min_count, each)), run_time=0.42)
        self.play(FadeIn(chrom), run_time=0.70)
        self.at("Genes close on one")
        self.play(FadeIn(linked), run_time=0.56)
        self.play(chrom[0][0].animate.shift(RIGHT * 0.82).set_fill("#89A9C6"),
                  chrom[1][0].animate.shift(RIGHT * 0.82),
                  chrom[1][1].animate.shift(RIGHT * 0.82), run_time=1.55)
        self.at("The boxes also assume")
        self.play(FadeOut(VGroup(linked, chrom)), run_time=0.52)
        survive = label("Equal survival", -3.68, 1.50, 37, GOLD)
        autosomes = label("Non-sex chromosomes", -3.68, -1.39, 29)
        equal = VGroup(seed(-4.67, 0.53, 0.37), label("=", -3.68, 0.53, 42),
                       seed(-2.69, 0.53, 0.37, True))
        pair_of_autosomes = VGroup(*(tile(0.30, 0.83, x, -0.56, "#6983A7", "#93A9CB")
                                    for x in (-4.01, -3.35)))
        self.at("equal survival")
        self.play(FadeIn(survive), FadeIn(equal), run_time=0.91)
        self.at("non sex chromosomes")
        self.play(FadeIn(autosomes), FadeIn(pair_of_autosomes), run_time=0.95)
        self.at("controlled ratio still")
        self.play(panel.animate.set_fill("#436178"), run_time=0.76)
        self.at("new biology")
        self.play(FadeOut(VGroup(panel, survive, equal, autosomes, pair_of_autosomes)), run_time=0.74)
        self.finish()


@lru_cache(maxsize=4)
def illustration_pixels(kind):
    return np.array(Image.open(BytesIO(b85decode(ILLUSTRATIONS[kind]))).convert("RGBA"))


def animal(kind, width, x, y):
    return ImageMobject(illustration_pixels(kind).copy()).scale_to_fit_width(width).move_to(p(x, y))


class S10UnlockedCuenot(SpokenScene):
    def construct(self):
        cells, top, side, eggs, pollen = cross_grid()
        geno, peas, reference = pea_genotypes(cells), pea_outcomes(cells), pea_reference()
        self.add(bench(), pea_cells_shown(cells), top, side, eggs, pollen, geno, peas, reference)
        mice = Group(animal("yellow_mouse", 2.05, -4.86, 0.19),
                     animal("yellow_mouse", 2.05, -2.45, 0.19))
        self.at("mouse crosses broke")
        self.play(LaggedStart(*(FadeIn(m) for m in mice), lag_ratio=0.34), run_time=1.12)
        self.play(FadeIn(label("×", -3.64, 0.20, 46, GOLD)), run_time=0.53)
        self.at("3 to 1 ratio")
        self.play(Indicate(reference, color=GOLD, scale_factor=1.13), run_time=0.81)
        mouse_genes = VGroup(*(num(g, cell.get_x(), cell.get_y() + 0.68, 35, color)
                              for cell, g, color in zip(cells, ("AʸAʸ", "Aʸa", "Aʸa", "aa"),
                                                        (YELLOW, YELLOW, YELLOW, GREY))))
        alleles = VGroup(*(num(g, old.get_x(), old.get_y(), 34, c)
                          for headers in (top, side) for old, g, c in
                          zip(headers, ("Aʸ", "a"), (YELLOW, GREY))))
        self.at("Lucian")
        sperm = label("Sperm", pollen.get_x(), pollen.get_y(), 29)
        name = label("Lucien Cuénot", -3.65, 2.00, 37)
        self.play(FadeOut(VGroup(geno, peas, top, side, reference, pollen)), FadeIn(name), run_time=0.43)
        self.play(FadeIn(VGroup(sperm, alleles, mouse_genes)), run_time=0.54)
        absent = label("Never\nappears", cells[0].get_x(), cells[0].get_y() - 0.22, 28, TEXT)
        self.at("class missing")
        self.play(cells[0].animate.set_fill("#3B3F49").set_stroke(GREY),
                  mouse_genes[0].animate.set_color(GREY), FadeIn(absent), run_time=0.50)
        self.at("He thought")
        self.play(FadeOut(VGroup(cells[0], mouse_genes[0], absent), shift=DOWN * 0.08), run_time=0.42)
        aside = tile(5.12, 1.46, -3.78, -1.50, "#343D4A", GOLD)
        hypothesis = label("Cuénot 1905:\ngametes never paired", -3.78, -1.50, 30)
        later_work = label("later work: the\ntwo-yellow embryos die", -3.78, -1.50, 30)
        self.play(FadeIn(aside), FadeIn(hypothesis), run_time=0.40)
        self.at("Later work")
        self.play(swap(hypothesis, later_work, run_time=0.50),
                  aside.animate.set_fill("#4B6980").set_stroke(BLUE), run_time=0.50)
        self.at("Either way")
        self.play(FadeOut(VGroup(aside, later_work)), run_time=0.40)
        survivors = Group(*(animal("yellow_mouse" if i < 3 else "gray_mouse", 1.64,
                                   cells[i].get_x(), cells[i].get_y() - 0.21)
                            for i in range(1, 4)))
        result = num("2 yellow : 1 non-yellow", GRID_X, -2.92, 34, GOLD)
        self.at("box drops out")
        self.play(LaggedStart(*(FadeIn(m) for m in survivors), lag_ratio=0.40), run_time=1.08)
        self.at("leaving 2 yellow")
        self.play(FadeIn(result), run_time=0.62)
        self.at("every live yellow")
        outlines = VGroup(*(SurroundingRectangle(mouse_genes[i], color=YELLOW, buff=0.15,
                                                  corner_radius=0.12) for i in (1, 2)))
        self.play(LaggedStart(*(Create(o) for o in outlines), lag_ratio=0.48),
                  cells[1].animate.set_fill("#626151"), cells[2].animate.set_fill("#626151"),
                  run_time=1.32)
        self.play(FadeOut(outlines), run_time=0.67)
        self.finish()


def fly_specimen(kind, sex, x, y):
    picture = animal(kind, 1.70, x, y + 0.16)
    text = label(sex, x, y - 0.50, 28)
    return Group(picture, text)


class S11UnlockedMorgan(SpokenScene):
    def construct(self):
        title = label("Morgan lab, Columbia University", -0.50, 3.08, 38)
        self.add(bench(), title)
        rows = VGroup(*(tile(9.20, 1.68, 1.14, y, "#324558").set_z_index(-1) for y in (1.79, -0.03, -1.85)))
        parents = Group(fly_specimen("white_fly", "Male", -2.05, 1.79),
                        fly_specimen("red_fly", "Females", 2.91, 1.79))
        parent_tag = label("Parents", -4.95, 1.79, 35, TEXT)
        pair_cross = label("×", 0.43, 1.97, 41, GOLD)
        self.at("Morgan's Columbia")
        self.play(FadeIn(rows[0]), FadeIn(parent_tag), run_time=0.96)
        self.at("white eyed drosophila")
        self.play(FadeIn(parents[0]), run_time=0.79)
        self.at("red eyed females")
        self.play(FadeIn(parents[1]), FadeIn(pair_cross), run_time=0.96)
        self.at("Both sexes had")
        f1 = Group(fly_specimen("red_fly", "Male", -2.05, -0.03),
                   fly_specimen("red_fly", "Female", 2.91, -0.03))
        tag1 = label("F1", -4.95, -0.03, 35, BLUE)
        schematic = scope_tag(size=28, color=TEXT).move_to(p(5.15, -3.07))
        self.play(FadeIn(rows[1]), FadeIn(tag1), run_time=0.47)
        self.play(LaggedStart(*(FadeIn(f) for f in f1), lag_ratio=0.35), FadeIn(schematic),
                  run_time=1.25)
        self.at("white is recessive")
        recessive = label("White is recessive", 0.32, 0.14, 28, GOLD)
        self.play(FadeIn(recessive), run_time=0.68)
        self.at("Mated together")
        second_cross = label("×", 0.43, 0.15, 41, GOLD)
        self.play(swap(recessive, second_cross, run_time=0.81))
        tag2 = label("F2", -4.95, -1.85, 35, BLUE)
        self.play(FadeIn(rows[2]), FadeIn(tag2), run_time=0.77)
        f2 = Group(fly_specimen("red_fly", "Female", -2.24, -1.85),
                   fly_specimen("red_fly", "Female", 0.00, -1.85),
                   fly_specimen("red_fly", "Male", 2.24, -1.85),
                   fly_specimen("white_fly", "Male", 4.48, -1.85))
        self.at("brought white back")
        self.play(LaggedStart(*(FadeIn(f) for f in f2), lag_ratio=0.40), run_time=1.48)
        self.at("Morgan's science paper")
        journal = label("Morgan lab, Columbia University — Science", -0.50, 3.08, 35)
        self.play(swap(title, journal, run_time=0.89))
        inset = tile(2.09, 1.50, f2[-1].get_x(), -1.85, "#435D72", TEAL, radius=0.15)
        inset.set_z_index(1)
        f2[-1].set_z_index(2)
        self.play(FadeIn(inset), run_time=0.70)
        self.at("the X chromosome")
        sex_linked = VGroup(tile(7.50, 0.60, -0.50, -3.17, "#3E5967", TEAL),
                            label("Sex-linked: white rides on the X", -0.50, -3.17, 34))
        self.play(FadeIn(sex_linked), run_time=0.60)
        self.at("Control the parents")
        self.play(rows[0].animate.set_stroke(GOLD, width=4), FadeOut(schematic), run_time=0.67)
        self.at("hidden rules emerge")
        self.play(rows[0].animate.set_stroke(EDGE, width=2),
                  rows[2].animate.set_stroke(TEAL, width=4), run_time=0.63)
        self.finish()


class S12End(EndCard):
    LINE = "Controlled crosses reveal hidden alleles by testing offspring ratios against chance."


# Embedded ImageGen illustrations keep this film source self-contained.
ILLUSTRATIONS = {
    "yellow_mouse": (
        b"Qb|TeZe{=gS4BclR!}%t3IG5A5C8xGH30yw002QuP)JHB00061CnQMl|9ERer0x?CBgqZh@csdT2$cQ{CgmC;`ac0k%1nEod"
        b"}~g+yN9*bA*C%zhB)4TVDHWJS!?;CZiJ7``8=7Kz@<vx56}>NKDXW7!0@3P=p!Ov?Xd(aLL=+SPt?Vh)J?={ADKDFcUA1Yp3"
        b"!<Pl17r?r>>gVTGx445w;~+*uVx0Y9>PW8K7;?NFqwAhAMV+M;+esSGQEmha_cYUiRKOu>ALDx}&5jMb-Qe@eg}vw%q``XP%"
        b"srN_=Giteu&yZfbAMJWrRT%hN>Udq9vmKy69-0i*^pFA))GPO0kX8w}WW+dIN^L$^UxNL*W{jz&_%-n+q_sDYPHJ2Ml&{puW"
        b"E+t}u6@Vl^c0NVyhuvVHrB=dT$#gFy^xIF*wYqO-ub^h{qq%PkQ9Q^FXV9>Uaq?kYK+3yZPL`*<y^hX*{@T|;&!n4pRE>y-n"
        b"7oNq5WskY(`G1`C;f25Sg-zD4vW*IF?AyMpg-wbpnnwgHvuM3TN=~B}%QP3XHW$&*LFKSxbZXh6520gEwrxq0Y&+6gdXu031"
        b"|V$+`h!lPF=;7l22eunqxKTr1v+%-5Q*M;L`;A$Y}*#cjkfJL@4HG;lbhUTiZO{DrpYi*9%g1{W@ct)=3&n8WHK0Ljv;2p)O"
        b"Mp(Rrk4|lDgf=_AE!l1c01IAOI2}+?CR*Z}{>Z%}@T~vmvqU#u#o&FkslrVE9a9ga{Di%^1T?IhL&nfOkUTi@*Cd+orzs)}P"
        b"#HEnn#sz;O5}lCyx3G7$2FthoT5tPu$iuCKlA+Ssnt=}dn9JTI;zkXr(h69kA00mzU&g4~sl-nNfLMJbQv`l=INRB(y$rHis"
        b"ge$XYJh^XG1T7v^1K{ojyeo^ULgsup_6Nx+=cbSr#$+cFi5RyO&Uh`~<D@h>l42me=l0`BkK%mkG!am%MWFW}xGnGxBRpaEL"
        b";Af=H$804SBmj;W2wNds5Bu;Fo5!EaYy*-IWcjC9snX4-q}T_HlrgPSc{>j{U~<Lr+*82@1O$|>*lxWcROc5GxMVR>MnH~(y"
        b"BA$7^hPY!99%CyRt4EKRgT@rijYKdmm(G`S6%K0Art^HfDF1mB?5#{is(@@_)_5G&*e!tJIUO_3RI|oI5iQ<^JgkZVF~6!z4"
        b"{O!3mC43<Lm+<CkRBa1v>P$bnxyBA-Wc~v?^z8gbMb&>Xlp9tx}pf{K)<HMwbCeOQepAkpW>4SX~GKq8<A2MDS=YAokFJv;|"
        b"a#C4@W@)87`6puUXCeb+LCN<c_Vea#o$G71<3O#kIK<T$Y80x&2cO8`y^A|MHb3=JyT2`N%2N?TC|1#t#Me1y3V=ZPf>RRcF"
        b"I8z3o|&;PkSq!J0Rt!(Ty-}VYne*#KICZx1l7aM8OvEi&0X3L;%>O2yfhHeOu9)wIF$ZR;x1%+yT5xkVzTgZrj5bXW@J#H%m"
        b">Wy4=c<F6|WG72VEw_i$OzX0Br{?C{`Pdlc{B$QY=#-YU1hSAzeQ5>(G(DN0^608&zbZ@As<;t1ton8WP%<~ahK>TLN4Mmn("
        b"EyW%-@pIX-aI$EJ}>sYa@#XQac<8<m|NWc4DHm&#+zj<7XP9U$ZK7h&6J>?g-I`j^y=4q3#g#fHs$MB4ug^7&M6ZBIaD;wOr"
        b"n?4!05R>L&I;}l<m0epZ$}+1Nr_YKrz2~;O-|MIul})>G{GqO(m6TOGHo)AR#%pDDyRWQSWfo{N?2_w&NIuBt~UUm7yj$j82"
        b"blE^obN;|(Lj(d9Q^K!8M0Qm7V>ez?(06z<ZCgOEkaa4tmBk^s?X()w2?0#@Csac?83m+B;t8zWd|i9)(?=#V6lMQsV=uf6H"
        b"A?TuFHWCa8ygr*d$EqnLw%I6k})P-Jf5(U_d8ivEGftPJ90CI-;LTBm*5S9R}Yy^oV$|?b*{OYq1^0oVJ*|O`}O)WY`0<j8V"
        b"E4q`ikqvvM&L3HHv;kB<31rQUK`lrlK*nTV9lexp1lZY6zHZH67DBK<F;+1I5iS-aa9?t|vE3fqdHw7EY1e2gm6n9)Es#R`t"
        b"g4D3ozGjV%C_m&50a1Ev_qJ$nm2$A3(;+E_=$Z}u{jc&o!DF)UGxCCLOOtu=vUf;6xQ*bzwmee_T#0I07Sh^OR^POhYwe?i%"
        b"8*<5Qu(QB+Li4Z!ZJKbtJvw%hpWnOcU+ShQ(%4G=_$nt;R{jQV%dN`2~OXvtP2aDTEB7US@>=p=^Au7uxM2sq(P`1oDVGJQ1"
        b"9exPGb>f-Tf#XuNdK%hs&F?ATt$i#8W-yy5bfU7QK@FUJOJ+m2>gN%Sq2ZXIB{Re3O;ICP-{^3hTB2?Z<!5FvqZeTxj?SO_?"
        b"E?tE-^8?CLatlcQui-YO>%~O>g;9I0EqaCt9a-6;EJ$I#y0<S!Gpa5Qyeh>iy1i%}K%K+TCt8L2JfmVhA8*r=~Xv%n~C5x0o"
        b"E@6{Rf8xSIalW*KR@Pp_>WCQw1cQJJan4~qVod_LcCez85!e`zq#6O44M1=?6d-`)Bs6Vh!zh(=6{=l%AgDplwgx$ry@C+Lx"
        b"oom40SL7_jEtx^^>wH`EvM;(Lp!e8Se-7_kpM}rNvWcXb|e7iC=fvQ0vRI=((TgBZaFRL<z^}&i_6u@9Z;s?{L$yrctn8oEg"
        b";lE6$J|;!!j70Lp8@93HMmB0p!^MBMl9oeKZUf)IKM*N&plDq#av;M>1~8#eQs@*T^gB?Jz=OptB_ftH#G5Kv-P>i`aQFQ&7"
        b"(Jb5$4tei4&X$@wpQVHT-<!eE1h(qvHpc|42<4&xqP0a>rbPYA2A6#!GEEMf$BC7?EH(M1w4H{wx<V+x#LxosKQ=F)i}FUYt"
        b"&uxo2dPAfu?;K91A%G+Y51kCo(6Kv7WQzRS*us5x&i5=TFtsV%hNC6QHHUvmm9ZJW5D!?Iuc&rE@avm_B2c#9sCm@TQJU%?0"
        b"gI53uh{#@=fee){raM5ENr3?C-XobA4c!CsT7QF2)K)?<c36P|0&*Bg0eB-)Yan3ZQ4j*;{OFw_fdl;?2;TwJoNOHHU|lLe#"
        b"3PUgCA7oVo*+_dcv}%=Fh5hM<!Omkuf1|H5zuRjXh%xHD-x?1+hSgBWbRVp$pd*DI6NUUal{`1D4B3ZN|0MY>8Fb1(rSQ46C"
        b"?GqBTzK}o9ys6-;;%pG;Xp04y-o9rzoZQ#Z?ncacPxsY$f82tpHlX0nx8m0jgRt1j4Wm{_6fnK4P^XS7aZy@{#S~)x-9saJe"
        b"emtPn^->~zbi5$RXjN*YkCnv=8bdn?Q9W&<{44fd3MsAW9h4L7D%4K@UlAOj$iY3#!qK+Z*XVfT|r+(2rDaAC*P`L)=*Zs@v"
        b"^4Yt}F84p*C)joIlXosE|kjapw6K;1280aHFXvQ)N>B!Aj4ac-hwmf2I5D2Tq)qI$wO*fCtl$Sy~SrSgoC3RsK$PkbOz=p&?"
        b"Tvfe%typ>jB$dnU07l*n@~IN4@?GP>HDR<PtDFl0j!`cLT#9h6m}Qf<T)(E2aDNFTVH>~)<PTD5=F>--m%vUL_Ss!lKQ!j(9"
        b"UF11754pfBLxuHIaCId&x#*~8&ALaLMtvCy&(NG+_;kgf#}n$S|rr<srLEFuxVT?{p19|U5eVy&u&KqRZq`QRxG=nLBV2`ew"
        b"L?2B>Hx1qK)e8E=h|A2DfcSUjViym94Y`{vq@QOgS*znOh-g1X+bh%#rfpygFYd^&xrGG1P(Sj_qUlph1;(T3XNm;_i=F5Mb"
        b"favtB;HDs&@#Iai`FwR$GU>V+8JhI-UzCqLJzSYjZdomAjX{(#&GU~qi$z30*;3w^O6)26X`d_!<Q&TeikA#u;UW%m~n?kl6"
        b"gpR8FRF#FGT(sF5a9JJ#MvX9Pe+)Pp(sy5w(`jC9vEeIsteRRM-0$k|Q=;gVV3Be2~d&7KC`?$6Y(gS$KM%0II-RuMg7DYfm"
        b"hDaU2AJ0H>WrhF^te%C=Rawj)4r{S$r139`bwcjkS{Y;41VI7)lzn(9#>b@TuzPF{)s9StM{Nh5*M`gzm~j65ZVMz3-?;kwR"
        b"|JBx6~Hrf%qiIhZxP>W259b`j6u9Ot9@)_3~bA~Z*2wwaNOrFWY~?BfDXm8Ak6??2!Qc35IneJR0;w=%MrxcG(c@wIKADXwm"
        b"Bpobdfbf*PnnVQrRLXjIJ9_h))kzMtxY!HHT`f1KS(!^6=n1_XT9@hnO1y<az+XVsLP7ekAhQ0&b#{dv!atFc23mY(;>$aq*"
        b"J42pFvPE_vqiom634coGO>$IoT{An7a1W2lN?OI=o3EFefcu@>9J@~T%BUxhe;>`hO~pCPPHk>a|lk)flh_@KTJh_R86jt!E"
        b"GkmSk$ak?5aa(LBOtx6Wis9K04Knj1BV57`|1CU0i7b?h4fB*v*JCj@2%90R`MynAJi#v#96JK^yC$P$+Nr4CQY8;bp*tk0#"
        b"5YU*L8Tc)JhzAKF$pMY-+%>L*1TktfhHCZJM;gQFj<Xpr`0#e7+5vDO;E_z)PCD|rFvJT|<#597vZ_E?1_N7nO@$<axtIn}x"
        b"b?nr^4P&FK|a9_<f*|hD}>sEi+*x?U?m9%DCeVtF_kIJ4FXXNbXE^p0a_`hRNQp-NOf;1y0goTr1hzJs4FiTJD$38uuEDQpo"
        b"n4cAc}cobo8Y+>|Px~3m1l_l!PYAYO&Zn@ZduS^Mv?A3>dcd$Sou<K=PeUA%XOs2q2>oV?$WA^@?kEk7DK)Rt+SPjm;Hj^4%"
        b"wnRxCL`RXDWwV>&;!Z8)&(Zmh!A3DYeC(A;{%_3Hw~=`<jDWA0<T{P}rmvoQxrFF#lO2@E!`%38}8EVk}OyMzfL1i_Rq+mvy"
        b"!7!EYnB=}|Fns%~FAnDlibHt<YNonE6tG5+F>ar)QxKU*~AiX6i#K`Fbv+Gt-GL*-4Yu4X(Fu2AW0UCp<yQ?8!73_&6{c!9R"
        b"PjCam+4dcyIY{)Cy$~4>vqCDF+%kKt7~NGq)xPqU0eEY*@J^W`(ib@nt3|-&rksYR$X_R47FviU2P=^WgZcx3leSErcq-d_@"
        b"ssODTqrj@dfm8jK~BTDLssg6*Z_o=Z!B^z&9DYy$Vgg{`cn`gOGP!dd-Kt?d(Mm)h0s)`=`t+70wl#MISHpKtE49)D)+tp`k"
        b"W;T77|dV?W|XVyn#~LUR*5fMr&}OJnM-a)8WddS(j8m3*uP<$Yt#q$Zkz5oY4$mr3%Q4Y52NPX(`R102z^Xwpb;yJY<c5tf8"
        b"VafAL}!$0vC<49tvH5+Y!-yDm?r6Z!&q1tK5l{MwBH0cnI(TbZ?WgnqNw8XOr3orUA=jU$UERyQP&Rhf+gLA(~aHl&m*2*kL"
        b"|h7=jY>voL?mTVD8fB+#!{ZJz$$(11=9^N!GefHs_Cq@vW4#P62$ZQ&+OwrZ_J7gy=LI5da&VZ0Wa+XDD&7O%-EhRt_h=9v&"
        b"0|F!DM2s=e7+F8L`py%1lBne;w*i72W+#0s&cns9+WCe7g{6=LAtVH{Njmnxpb)b>N03#iGF6ey9!QZF!+@KN9SR;iY|-~*A"
        b"J>j%ENj?GQ?i7dSXq`ehE!E@Xj-ilvIgzq_(zdn4CtJuqn+W{u(GlR#ur4G8X5|osKpi_g!8eODwkEV36O|M&B2i{$kR!@Xj"
        b"-|GV>^050E=^FP^P_lG>d>^fE@t`igpP|2muNT&A~<)pM56y#iLaE_HKu2)XlI<JW{oJHv?Q%4wHd7B<h6-A>a_mKYB;t|An"
        b"D;D!Ysz2v}qTVaH&mD^CjgkdtHH7#eBBf#*MN@UmnRLXwe?M94|p#7zcr6841(3T{Fzj>xQF{qRTtET6JLFFBEouMWA2PC@q"
        b"In+wb`rm@WgVKk&LTnr><G16C#Lq-56kauq&W3LZ^rl(|9jg9K!xw(qgs=?O&U%fv|cu8{h1KSBe0PNiqJ(yKBwzCtn1ARxj"
        b"Ldp5qa5*>Ifox>s)^%fzM_>DEd9{4$IFTV8a6rIDKO-5C7o6h%yywik`gr-k9$Y;#cV?bI7#bZL1g*RJ_OCC*(q)ya35TK!c"
        b"qF5C(us_^GaFF7WT))$cORSQh3d}vhJop`MHEVEWYF04vRh8Rf8^b<!eFb`CE!HB0|ZdO6C6Q+EVYp}6QxQhrMw2_6OWzMC3"
        b"0>R@Z|W#(+&ZQ6&SeYb=Qt+*5CExN_5*$mpU>SAdrp#O6h_8n6kCF?5=qH*)tMIb^4scWd3{^WDrn=-EX*Qn3y+qJ+<ZkV%d"
        b"eetwm{C0SNCJoJ!A4&XUbufZ!bjq;UAI3kiwd7HQlRAPiOW1nO0-ddXD-kZGXt{Mm24{ByAY1h5nO*@f90*n2-mrI1t-UbU#"
        b"UPlS*KthRXpfxJkfTVQV=pFlA(@bc3gI$yEt)A{!|AX@>M4X18S^NMx^Qk*750)i;d8bG^WvMUuOUkBs`ARUX|VPATTsL1d&"
        b"qxizak+0bNum9?IlE31O0O8nl(g6bA>q<LmZ55FqKGQ9#i8p=qn>M82FTWt<DUhw>+_@BtVKk8!1M>^b4}JMpebeQG;3B9CW"
        b"Wa!WK>}*aAf&=x?Z#wCt9_P30hLnaF|aZ^$3FXxdrr225N#Xq3JH5HoCicGiX2zOc2!N^!_=+254_?_##0d_>P@|R)Y<_dro"
        b"uC`0f#_)uj{RVzzz{k?tkXVN1r}W0U_XI<Q3qqOcgTFp3X6g&9Z|R=5nhj^tx}kZ8cQ|LYBc`A*n-8R!M=4AV@8kA~~D26+N"
        b"*b*HCJmlmk3}-)A3w_T)JOQKq_ddzS$VL?;5NYPbWbKys+k#5K2l{*D2<jgc&Xl4gQfNf04y1sCO5Al%O)%|!5^EsqL=ZIp@"
        b"f?DIz+zW<@;+JIt`R)WNgZgYBEMzbNg2=sJ}9k1Ja<KC&sRRfJYv}b1XBhTgod#=vEcU@VtjK-cJ3Bd`)o^+LdV((d*o~|5X"
        b"1kN3L^zo-2Jyb%BL6^$>62L&5D+ZF#v=XJjHQ=CR23yVHxb@5q4jkV(_U?77^EdqX*F@WmR>D^x9Vw-m-Jx<btfIcvzp=5h0"
        b"GxgJLmwLj<yk<ImMxLG>in>QY93Qb^sOKd7NOk!RJ!@#X}#{?!HMzei~nx1XA4kJHiD7tZrcHGSRj0kske=CF>~MFzG)RG3x"
        b"Jl%{PI_W?JzqS06Gp}mMCxtd3ojZp}plZ8olmQ<;42*>#s;xh=9Rr6|5jgR}it2)}w)R{IqV99PQ3MzyAtR#lUjsH~%6)Dn@"
        b"1#*zm=mfT_q<J)fpdh51C$E?Y+w+*eZ|cG>}VtH@v;NdUy6o6qXD9dZ^v@^_z}CUdnc^8FXOpwl`NY<hZvlp|+~sTqfvfp%O"
        b"-bBw1xTr4iz38&eNW}=qCT(PW6*PR^l^2v|=`+daZWq=@nid<lT&NArY!MS3j(+&k$;dVZ^5TrVhj}I3knL;Ainm2MtR7eQ*"
        b"GRy3w2GjrhdxwZx4pXo&(vj&-Np?w6m5%KyY9UYz%~Qpb(_399K)^;k$i`mM3VRcB0O0~+dYOVmCvRi`RWb<CZBP&OgPrnt^"
        b"e_MQR23u%5riOHr6MLSZ3HMQJ6jAYvZ`>JJGDv4T|h!N5PN&U2BgysghSD}AWsTX_Nfo=XZ4ny>qo}M8i1>0KnS!X3{W+6@Z"
        b"Z)EB@m_3>@*85VW>rAl((_V*beRX;>388Dmjl6?|Lwr&AWo^@Fzyn+^NH?8XViaYtxSH8z&n8E)$j{MBheMN=?4<GLlTsbi5"
        b"EMEg_BAun<|tri=xO1Lw9tk3$0ijJrJcyeFAS@nd6a1|3L=+M%^m+qZ7qym9rK0fEazkou{&E5>#z^#N{_D$~<0h*oV`paO7"
        b"6C1HN%x<Lb^a@XzXghS$U<Ek5o=RY*nP%wZ5uBaUvTf1Y&_AOVeYd}>g2=@o7*6!9a(GVa2k|RK<x}=iM{Mma{bJq$17aKAv"
        b"$Y%ySDFD(XQp<NPlmbGnd_lewK-{o<@5`^<5pYT9t6NpRCa4b(BJv$lNCXHNhLUYiVSDDTi*hQ*z#>YiyS^JEAM6PdRzn&-_"
        b"e6&!3up-^18c5(^=qzaK}VrKNX(Xft<n{wjzG?ko)sz0KYcP9APG1I2w`(qk#}`tHn@b*_R)t<aVdr53Yu5G>ho?Mqi|3!fn"
        b"YFrIV@x_E@^D#1db=~ElgO$Re^>sVv%GCpuCy_w18}e1=igkIyev3vehb30=vK9>u;n;?olhUEcA!Gn3kzE<fq>}6GE2Ta;~"
        b"i5BLxJ==CW`$^Ntf|lBl<lj;NKA8NBT~-;m+{%uGk_3(;HQ(15YibS}cMXYQ<61CaLs5%3XH+<DL3ytu>y(;ZY1zUb#^B=;~"
        b"Rm7k_Rf!6?IYawhF;-Z~!UbraxP)qWhJnj7B51yZAB`YM4{?}3Ax^Cwu?^9pM?J%B3Qv(@}IoU=m0!fju`qaAt<mcbjnM*4Q"
        b"$jS>JdX%7k9Nzz2a6_=lP`Fs62)5E#vO6IK(scRI+yYWF-*L8y@)#lK(EWrugMxRROaVK%$a5+(i&cwoUq;R6gxj{geq^d`#"
        b"Ord>;svXwTWK&q9u!<qE@#MCYJ?gA!ixgfQ9uy<3<8oni&JH0^8z#u%q=8bM+jRUPXx$PdLhg!ofm?%4H&dcwL7Ur`DDqANl"
        b"r)RMx$RCV2iO<0#J7~eCj+v*vm(_+?gko(h8C?jI8DBT0NY_v&k$FJEsq|LJ&Yc0OY}!WvPqqSltJRizrt!B$OsDj~vHj?Xz"
        b"lD){1yEfE59G#n#N>qvr>0u=z}>x^^Avqj?v#E0?E0#4$`#rT7lq@$t8uoSMuqXeoX~C@sPxAweonTs%7$#S2&xg9Ax*O8En"
        b"%crjcYoI*gB0EFM>@A<PspFDK@Osm-<8DnQUxe+G47m}}P=E>tMEGP)QfQaS%74CtXkAjy{go_U6-`SQaL$?FZ-f`zW!$+BD"
        b"e&P1lZ5}37RqD%`yUT<6ag7@R8#{2}$b<j$crgp%qm}f~;T%z?UA!3NN__so!DNI`Yxd|z_MbWH=){JRE&Hy&W^ydY?j>b@0"
        b"{4JG*apCf;`|+Nxp?ohokD)0+2QQdm|Da5J%Mof88<3WDb2+Pr_ao_!GZ*hkzE73|7Xs255Vxam!;bXFc3<WRlze4JbwGT(m"
        b"7;P>otkaKq#N<B{6vKzEz!CO>JQ`f9gc1V^b@z8)^KP9?#8k`ifab%k&*qrT&&KKJ?Js`EyCE;Dt%iJx9Oc2MC8AT$Kc2+c~"
        b"ciOrL_#oSkP`<sk#IdKiNZ!32^hWfgGoKy_e77JcWIlzL>qG-{--^7G*2L`0%AES|bRh57<14NiJlu$Lht+mH~*AcRd&NP&f"
        b"zcW9OZlv?xah6g4W5-Z&-vrgJj0|Mr+<yz3pt=p<V?_X3dEC$RHrE1kwS^=b!#VkoNP@fzDN`s5}Q*+Z#mP6^x<TW>D(huKx"
        b"Y`D~lyQws^3mE}|legj}#nSusRRQ(-opugl8McmBTDCOEl8{h-hmb-0#1nT+Z(BXEexiA?YJ{^{I$loSbw=sn%w)9?TO0o7i"
        b"tht?TRX7Se3q`<QApH^{ddBAtg9IOSAIdLJ@o8<_b)U9?!wW(`)1GxB>>?rsvv4@gL0TZbnnNWe(qESYHge-s-*dekyEqtXA"
        b"CGerMLa;H|K(lP+j}j=A{0@2b&b{zBo`(?|AX?8{t^p7($|c^=;onK<X4b_Yu|<`;cz^_urn`03nu12pOlWK_>u-7=iYoC-3"
        b"^?6K4TMV;hhaDj)<D=$Q52@coxnlx|dPeCtF%;p44;-UJ5MJm|3`j7t??edYW@)w=A}`v?TUMw+_6v^ta<Kl2ZN)f1EK5N3|"
        b"AZ^dXJrGZnQX}t=p1~bQ=*?;hn$4>z<IAK5t5SA@O32Sb7<L7Uu6PFS?H~uJr+VJTDXV3ooWGS0&>pcvIiwY%I{J|Gc--ZpS"
        b"8p=<HaBK+GZLj_YJaI)h^W0|+|H7KZPE$@A{NSIp{`k8WW2<`i+YUT?8XyMSrcV)sQe}YFOTO}TyCMaFrHC)xoO*n;M8M`9h"
        b"XDbW<H8-wbu(1#{g!WAy;!GElN4Nj++wr}ZyNX(a#CsbzE6DO;IDn@|J{E1@3ym6`yW2a>i6FS5B>3fmk<Lc0jA$b36O>14Z"
        b"B|Yvg=xuDatIxY}k;3y7W;}Tl@Ft74=Sy4+Xs@PyYP3jaNm6yMVAygF8>NoFe$Lm-?I21mW!8JoLcffnWZ}hxzuuDckq{Tg<"
        b"Ytf4;pqar^UGa56pn38CQfYbGXkZyXz+8iA?`fo|7<q}1fh2%=8G0ewNXT096r0^3shd*WmA*#EtvD5L0eClz}J9pzc~H|{O"
        b"OUW)2G@Sp#uX{2_m_}QIrU5sR*vvBq8MtMpY5McTY6*vCq8>gsERSE&Igl|I5%)1`K^o+=dxjX?#)RqIESXB9zm0teUv$+Iv"
        b"ukx>drOdY;F-(N&Wj{zz)^sV6A3pt=H$Oa!jDx*x29$Tocr@jZ3}zW)x#b7GZOVl~NCHHE-~2}L*uVYPX^iWHOv;m$+-w#CQ"
        b"LE7YGh%uR>+pBA1Oj0rx?QQ62UhR0mO(f?eI!Q!p|mre_)q`xKmJ8S9exP`^qc8mHh$?;RR+;5x_bdmYVz=VZyAIbB=$oJxg"
        b"tcjU}9H}M7>gTAK+vnWAgAduS`K*q|{U)?9^;5zVG%kcTCg06hS=wQEHXa=*)fh{hzNteT6zm0J*48v11jTAZkUO0Rt(;CU^"
        b"hEejo+_A;qM!O6Ej;tk|~^n|^Q3EWiYkbi%NZzvJZ#jSvN@^46)jElIWx{N0~@#g2b^l4TX*k+uv1F4p4lM~|mqC_~pG60ir"
        b"?eEHfch<ef622#qi;=})N3StmTbijZ_kW3*E!5)9*P9s3-64!4?0*Laes<E#QZdIKK)$p;meDDXpXh9YC{r-oUxg&)dEhPpn"
        b"w1cT%9IAI8XqY-&b|bPcdX-85)hyM`aN@o1NDx!W3Y2~1f<q{|;+3NvVSpO4^@yGUeS*F7zw?Iu3*QWB=&_$?_?t^b%4zbbA"
        b"TLb>D#i))R#aT~SS5Pr5>~PL@rh0f2KQl9mjZ|W>31MxRmloB7lI0Qe(^pf8QWcgMgvJTfyk5Q?9bjgGV|5{2R!s^#JsUMa{"
        b"lR(RN2WaA;<~X^&>;3U-NbNuJsEx#wENFs*z7bjOo)3u|!~Jy!$Wrlc_Al3J>E7PHgzLZ<y#P2(WD#7TN%HAfyNh=$M`)cl8"
        b"fn_nxVH|A5BAz%zfEKi<LgElD6M$jA46{TEMF0{6l1Pd_6t-996Q-}(`EW2+{`Fne)I;K-pTPLa8=#7dWpNUC7R*M7;SDg}B"
        b"wiHo!J7Z3sjAvgp<rP80?|L;IpWct@xAkyt#fI>`M{Uz6KT(hx}3W4aIKmUKCM7^xJVTxFO_g@rcWv7%<m#W76|K9mEw{?Pb"
        b"@ekijNXbIH06kMG7=8KIynZib463yuWq#lSeM>t58JD%u7QuAKEUN4Uk|GR$%});lMGB(dP;A+ZVP8SULK)KF`}e6?%6160o"
        b"jCn=UUITMzp&u{2)}?J&#Irkg`_IM&`n?Z#yx>T!gNbc3jgmv|6kI=U5wPuY-Q>LqF+~ze(9~lMMV$-P!G}kIt-qXji?<`#P"
        b"XK!|4ZNcGm*x?Y%qp+8hz{B?A(lhn_s_pTr8s`IVI5g>)!Z^eK{S6K&=5%&RzeTukR!$ku^vNcV(7eK-~VVuW%It^`f_U$+o"
        b"1C0D>|sPZSrqYI1())IY!enkpq?gBCxuIKAM%<V)TbJ%zdiP6im>u;=<4uh`t6Z3T%wlER7GpTN+UG6q8;;+0D(Xgu&_HV0O"
        b"ZK2>bEBFPC&i%<x7kP0Pb;mga%Klj#af4-v0#YolQXR6Nh&&TkJz<`iIT_&0Oe0=R?`}XeKye8sK3KF7^N=<+CLrI}8bqw18"
        b"=tp$lek6kXaaq|mZoC|^RDn>9rb40IIQ;{UNB*#UWcJ_(p2cO(-+kySUV?&pO-Km2n?6Hpbk+FKrmY*N)=aJ)2dc_QboWZm8"
        b"^x#Jv!BR(Oc6d=X)&iv*r-Qn=5%}0U<ym>HnJ0`1s?e^XnFS^y#K5J;24Q23%BisEa;Aqz=_^rXw|Cm;i0LKvC*;7@ijw(0|"
        b"RuIl|>Mker#o&d)u$Qi)d>m$QqEX_yNq{H|JP6*$Q1%w)mbm&*4%<$t6yun?t2T(F^g{#WAAo<N$e8H+`!RBv;h71}3MbCf2"
        b"MT9-UY}(rPxE4eFCqGO{EPwXU<3<9q)1_K&nfFf5mBMJvSTLMng%<zMnI3#qDFY6qxVXMX)Ff1RQVuUnV29Hw!c15gR+UKCO"
        b"SV}&3gPA!xqARC?9v19Y*O=~6wn}OPtY-}Nr00W3x;V#>1!jreZ?^A7JsLZlm%wzEPAK<w?H!Q}+!`0Qe8ancmu(v(a^nbt!"
        b"V<#Jn;V-!@DUcGdZpT$u?peQaGy-<A?Jl7pOSdtIKAcR*#qm$P^CRaVbHX|moC)uT$QOjgnRoy9_kYDKBgcM<frSgL;r1^w-"
        b"RgUi&Ha$Y3c|KM*IjqjrXg^Vk_aLI1_Oc&7z~6cm^t#$hd+84B8eAfcwVt~{M+q!9^f`&>%dQwFK}kz&G+!FPsN_RsSttHFS"
        b"+UFE7mos3L_x^Au!k=$YNR8*g#N-0L7`pPuzR|{<Dyg%nLCXJ^%>scpAbe@0oh?&17wH@E;*0L;aAA@_xvG@h|z?SMAIw3lk"
        b")aahEJ5fp8&668&}-XHFbFy#JXe&ddUtlFbV-eCWb4WmNv>JI+AX2@dxk&L{{E#zH<Y1Q>YDA3svKDl3645ke;VEz1g`B*}M"
        b"57fy8MFU(w=zHt7;@#Cj2EC7TkJDEQ7hY>KEd#4oX2uPtc?}kqd0k;3-owH60bHap}19WC)re|l)pE@<uDaxWV-!2H*Z+w4$"
        b"|Mfdnr_(8_&SJY`dd2`Y2GiR#ePPWfAUz#Sh3GabHXz_GPe>Wu_!mcA&CkxxE@T-jo_zl3i8Id~IeqTJY~qqj62@Sb(d>=-1"
        b"_AUPrB;opm09UwAD&bOyZ+*g7iTWcEZEiQryhFpfrA(4=^2n}3<iNI4DJF`uO+yvx5$er1bJ9~!Vs50cr!%CfB8Ajo{x<t7o"
        b"WJ}vyVPk0>m#!LVy%c+6jk-OvQ${)IK8k6M*dVM1(K6H_e`#vrj(o@sB><21RU4Hwfeftiq&Y#0ZgXP~KJf8IwhbkZX}Of4S"
        b"H`JD1M9^PQi5){x0gEb|*+n3ma4%Rch3KS!jFlxcYsx#clmZ2P(2zZM8F*<8X`p5Nh4>i7aE`VpRhRX0dx0+%1E+UcR6y$nL"
        b"IP2VZ}@gPTgc~X?mI5xZ+wDwb;`Q$f`K#XFkW@{CH5__bW%mYf{=ZWtq^0H?>_O%VjgLG*kgpYMbR!}$~{yhKyP^<u*0V*~D"
        b"uK+$t9E(Gup`jRSb{r@KgtZO;rN2t9AP?XJG7*1kdA<2>$ZyI&noA4!&%|Hazi7IWEKfJSYyVaK=l47Ox6I%5AMyXie!6_H{"
        b"X_pp+!OTM{7?3u-CytD7@yO9vHxrTlla~63;Cb)kM`f(|9ie=|KfhSd#(QO{=3)%`JeP(`u^6R@O_6r!vEFw0RCD25B|5aul"
        b"wKoU+F)8{)s<nzx02d{r~y}{!jf&{<r7X{12cH`<|d5@_mZGfPU`x5q~KBUHxM5<NIghZ<+pGeueILu_g}s_tgjI-;h6@>qG"
        b"gj^L|Qd3+(UrzKOqe`$OEBw12Sl1@}|yfAYV{e)D^ueovVmAYacvuYbbz*Zzltx8%RudjS78{>}d*{Ac+u+i#}t^MCYzxctu"
        b"czx9v)U-th1zs*0af64y+{(s+Z{@=SF+t2)d=bx?L>_0u73cH6TuiwS<DZL(!-jaleQQnt|s}r*gZq)amN#hRw_T%Vb`-akz"
        b"Cru+W%Ag_C5iU*0Fzk*G`Cvl&z26}?UeYR|!|!q_{H!4Vqd$G3yVMHWoTPAOWy2jG)Yyp*?XI-fl+ask$}`1rm=e;jm1C*bI"
        b"WL&ZP~N&wkD<O3bhsaDlJ6jGBAq(k4R|G~G0i`i)f|Ze^NPob)B|EETpxtWQ(~?UlQr1rGnH2zp`W+4IU(?x#rpt>rKec|DA"
        b"-jkw(4Y7oSEfmHPB9#cYN8%CLB1JK2@Hq=t||^O8TS@@hnxzU5~z^S$84*qqLnqewX~|GLn;9>LoV85wwJ1e&3nL7+dc?=e-"
        b"IJO*@2pe)M?C0`@(okI8w%u*Kg06($4CYndQ1*v*i&2P1S)q|XMHZ*bOOS0sK#qP16PpA5KzV(6w3Go=k(e6O6?WPB_SrHOS"
        b"UX1>URk2ZvmMOv^3FHnUZo(HG#=NeBI)<@*K<zE`#=op}ham?U|zw!6yQ(4=bpI}YnXJ+?zH-u(BS=g^78;V2BTZ~)<4kds4"
        b"X68mPkZrSfM<s3qsuhfZ6*{}yF8NRQWW=5Aad<LJdD}$$%G>?U>smSzylvh?Fwon^{5JfWAm4YWbBJYO7t6vG@80?bx8zz7T"
        b"JS&A7m?(=XBJgJiY!qKYgQzUT^B3shd&O-Vo>n_b5+}viugN4s&j=gEY{(TC_y4l;`QcXG#g<)Hq5?DPq^5TCG@fB)vqcf2q"
        b"<kugsf5>rH@n*+qSXHaWnXh+5_V><!*YQZuL4pLX>8f(?FQQ-O$SW0`Y+stZ#81-M&<FEx)hj1cJVs1y4{7qI-jmGmf-q!b@"
        b"T3;{Cm3g^36AW9uJ)m(5-r_j5I174T41p(3n`&bVwk9$vlx9t+}brkQ*YH0tdik2a^bMW=5=_uFdQ#APgSCJ-SUr*MSJ{Wj5"
        b"h1N6qWT>|junG&$*PZUR=*aye)9+y8&Ep+Q?y3HMl>m|T_X>Z-Q9I^WB^Q9RJmdDI%Z2h;j;eykj1=ar9>*QRYuAu_hK=a=r"
        b"jKK-%Xx{e8J!u>ZLw^=e33({BY*)=70R$;du1#&Be03I`&>hB)F_|w8d>EBQV<4<fPyqUv(lNoY&jy?Pah0;`VuDCN#1t`4S"
        b"gxo`V>_r5PyGp<?CQ2Q=)2(wY;cSOR0-d8TTKKb>E}nlFdWXeNc~d)BeAh($44CGJ~L~Q5@e^f)qYb&Q^qpo>i_w4v?~l_m}"
        b"1Toy&Sx9>B^74{LC{D1@`0mz3$lQd+kLH`iCm{r+-6p-KYy#AHrM{?Ws;_zLR4}|5D<zPyEk124(d6F}uPyFI~NkWHNvN{<t"
        b"_81D=Dr>$X7ll$|W3+Y3iBJoUJfp$34TpaoPjp0@XvnZh{>4&9xtixjtq`~DcBXQX1thTC*KB9|S$f18iQW(gOQzQ>(K2~ol"
        b"6B)~&QR!y1Y&O+e9@HqeIgklOVINx^VvMSv5h;MxO-Fy+1C6Th6x?I6P8x)iG0P56i5LP*+&(fE(heBWN`t`@Bz}d%Mc8&x("
        b"KuZN7@A=$`TvRyLOeIpm!V8VaU@reQgpRYVPL)paXuNSp$J13jDB+o(@N2u+l%513|EB|ne0$&UCxbB&2_!R`hm$PMutu1K_"
        b"7c9WDeM_<i_UO>ERHfA5YVV>`$Z5Z`*;uyaV3f0^2m4N3WUG9ds59<4EF7}r8-;SWggGTqY)DQa*MEmQ`X!dDdnaIkMo@@ER"
        b"{(VgSO`(^jzMdWaJPS0~L?6{%g+}5=SJx=dRchYcEc9*^aybVTyJbAwBz_f5=(mjH(!h5@}`LZ&CknN&rWX2fBOM2U{2zM|d"
        b"Ar|Hw{v?2yU>ZYL?9?B|iY&L&E+Bq&KTez<cT@DsjZHY{_TI<lSWsOS5aLAY9p)hPZ&eWjq(l9+%j&tTZ{&9xmlMCqCG(m2_"
        b"V?Oz2wX^}>yb)Cp%3DGIrNGCMRer^RGEQ1#41!FC50y`at)*%(bYhu(BCpGyqahzyyqtk)@Kx2KuSfQ$fz~;Y}y@ED9Rl;?n"
        b"q<yb_Vtf=i&5VDqdIma!=MNR<>rudG=o3a{jkP9#@PKq%>@~4Ih%cV~7hoyN%PP)Q3HS-OZ3}qg#gtAfOMNPhUJYz7CVZDCi"
        b"XWIDMeoFm!>DN2{T!DB2zXX&qVutKjZd<yRVPD0iEaMFH;d$un8%-eF|TxhlH@b$7876MOhz+)F#W;btVSyk7FLA31+UGvmg"
        b"3ZICv&81|DwyF6Q5ZQjC~S6^o7%s@SEmemxiZ%IAApb#rXmq4$r@GrdI!4rm0MKCoj{xx5W3)kPA>H5-GBlhYTMvO{w#sS`E"
        b"3O<--ru4@pG~6otCMrXWAOayQINAZu{U;rwH+1E#va^*M>ky|z1%d|DD;9czGg2r+N(^N%6OttbyhBOjtT^<kp^($yEi7)|D"
        b"fD@6xQnG9>oTfFV}6|}FqB$3RDU=JQe>%*Vxp!XBz7Y>W|k6WE-LFd6}iUE1u%MxE0+*Y?;;34{H)2uTD*l^CFsvCdLmF>n3"
        b"rDSGz)nsk(EjgwGoLD}+q8*-&;p6N+XV{de0001}tm3Z%jBa9xRXI$4%r&o0L5%~<65>jO-#&M4VoOY_cMy$Oiw3}|J8_1-d"
        b"%K|ykIYwt%%E6w^-VuYV`@e3$I1Q`Mx-xe7cRtdS!=vcl?&v*K8Djbwwast42mB<3hwNph}E4A(zr?9U=yd@nPBd*hkKvU(p"
        b"v{-!U@LhT{ktl2l#lc5A%taFp0J%e2#U%qkChI9{iB)7Z(v)lrfJaS}G9dtu-%Ep>_ZEM`MzbLRvHNkSK7A8qgHX;zoRHdRh"
        b"KpQcK!2{7sIKYGZCqxfyXUatPqVqlbw}5{g%tgu0J{-`7wP(*s6~rqK-yar)iyDDJ1AlRGyNtG{W-k{c}Dvx237n_*!1AAVU"
        b"a2$xEsgg<{wnb{RK<-|3*s!|ng6tATw{Yd$f*_a`HHwxthL3g*Vw-wpSta(<XVr?^`VQOte&+p?~!AP;L;nza8!f(<3=}lgD"
        b"G1Boe5@3PUO`KBNW_Zf=gUrUgKhsTFf3m@QF2I*60s9|>h4yH@3m8%(UWh1Zfftc_N4Llu{{)OsALeCO7K7f;3`3~byN$1B2"
        b"aY}$m!Y`1AihoT_?;{jWU%EHb0luF!a<R%<fkXpTqGzEA@BCj;kb(aK&M2d+0hyaaHT?Tgw1jvBf%5r1G#_GyrK&jH2zffD6"
        b"prB6~v)pnHrcKY8e&@yJ<kZ$eRPgHuI!?U%`NdJjznv$(?XU+)th|xgQf?GWUCqbTi6}ax5Vk6=Chk#JES_lj_PYC?yhvokl"
        b"?+T7nLaeV)xal1Rj4Bu9diwD9qLOq{m(j+4HT?3RRK4~!@W+weyfcOMv32%*um5$aI^m1?M%Wr>AVAA~w6m|8NJX0U-UHn6K"
        b"(QS>s$_<VviKHV4A$SZdl{*ci`>au60alPoVVc?GWdd9E3BL@zEof!L9Hi8{zI#B|yCY8^qJUB2@zno53y2<Y;kg>BFDKnyc"
        b"x5s=ynN?YMR?kVG8C~)GuWr?c$Fex=EzFU2^kGV`&~=$4tAbj4qz@d6gB83Wd@OUUlS(4{%$Wlq(x;o^`93gxQvf?CHtkEdl"
        b"D^m8fP?X)L?*v-kyxQ4a+-B|H}xB~UvRJx!{jN;{nx}>C*9rJ-J4X;oCg|t$s_;(xD3E~DPFQ0G$zG)lTmu?ASUFrr8mpA2D"
        b"-yn9k9tq46v@xjp`yeNMih{^w|T<wk`*Hg*{_=;Y*xOT&qcka998&*sy-rtwJRJP6!yY`1<roV4axrysm?^wl_UoN)q}gl<g"
        b"Z3jo+a!9AO#)8mlGBx=yYqsyxE9p;!0r4AjKF7atuZjP?JUjm|*x{C0EBe{J5db(bdGki#2f+1SQyoc4^sg|qZ-x7knsPG^B"
        b"*%E73cYo3@{kKVn1(~%`~C<{+*?mPW~_!bd8`)O@o`(MSebN1#kQeVl*a&3$AlZ=*3C6~v=MwR+E#z3=N|NjVjFkbJ{S?mGi"
        b"IslZt?x1Dfs_E33fO2aQ+Q3;os@L{UgoS02%mB|VOc)##pqYP|%XliAg3{Twz>1<YSb1(tlo)Kh&-`Nd^fWU5PEsN1mE#{A!"
        b"}oGJa>(DwimZjrV`Gh}xBz@B!4kheRQ&J}HKB_$vdsbrO9*+(t3K>nXj1ExHL<m>%f_4CGJO#rDC`qcsCAWMk3J8sjLs{Q&h"
        b"ymeX$05`h>KI*QPRqRTcU#;miUsDnr<I7&o&DCCma}Bu!<;ih3g>g%o$UMWWU`XIZ;t^xLf|o@Ah35cmS`nVEdtptEim=4Hd"
        b"-F!a}7<S7M)DwZy-skk4ngEt|7vdO{tXtBNb<apy(g&G?xY5`sJoChHt3R?MZDwzpE@MdofJ8@Q%U9a)5{gtgvyVt~^Z9qK!"
        b"9%%usQmHhl-fSGF6cY(O$?oZ_u4LPRj{M8%|g<%pisw~x3lE44x0NkgtI8fjfyNm+-N=I(Nyf_^OgzT$r@WYQ6$0n$*Byd6("
        b"I{<R<_>~CBj4oBg>mNN@f}X4a<Ry4JFx<T+HfsntnplrES~PX?mIDKTi4^OEXYj?m5<zKvobVVTwjpe=eT*e@$)1z<L0YFmD"
        b"pl?lxis=j#l<TI`|JKd#`c-}1Pu$BWC-U}Fj(+53vwh3a*!K$!v~Wqd7~epa{Z~?zNGa8$ORQ>9j<#-AF(Y59)9NQ>b94);}"
        b"^j0W}VV}VIIA-bsknFBb!#$@1>xUE7lJ^75XAB(|kP08%JE~zeOBVicx}Kt~!k8-#3SQN(7a~WC{@E^~T4tR~V4MZG!Cilli"
        b"HUIP*m;viQqx<z6dKn!Pd-fc&b5GEy7q6~!R>_BzK|*ls?gJO+g8XC5sm1!IABwMEaMu&HA;sf^e5`z^=#A2xp$M16cr>BLf"
        b";j*J|8af7QJU~f7;O;TWLC$AlKuA=N2aGsK0dSrSXIYzg%-j?5W6IuxA%xZ@we@t3xrs-3L>mrmMC(r;r&a?&KS+$n+UOzxO"
        b"y@npUJ#npiT{N}6HQ+%I(Al1`)tjSvG+`!7(n-=)7p<>3xwx#Hm-Sl>G8(vnS$d`%m|i3=Ie5-!11|M0NB1p^EbH+H_lL`nd"
        b"gb^_q6hy3U?o)u50c<A{~g9|KIq%+D<)G9^7T7=xAq{pzsQAWAm-P}l1rFY{vpM0z0ZHkz0=oa{gv5Prcd$TE(ABB?FD)sT_"
        b"$f!Lz6IpI5nHg$Ee=b+wdZ5lG+W{U5=prCC+$i2QKDR{Y^*O=s;z<E<}Aq1IZD9k*&fSdd&6YSIWIzG*9NoiCc!rUB+4Nurw"
        b"k2&U2)!mE?c6M(CvdO)2A9KpVqnTyU?IujZiBV(ojJw=;%Im^U0VR)0xwlW!3hU-~`JxfvRa_OYD*6Vs?o`Q1soJ3qgeB4^$"
        b"_D|e=&kUxcjZOXM^`x9_66mNF-$6N{_)lJ9{D7UguO@d?1Us+d^YGi1U`&4H;_x~Ku*9zO8X{1K*Yh@<blsvp!GBI%?pFhSg"
        b"%l0x^<SKJLHC~wWfOKjPZW^?y+A*QVK{Elc;44cD<lid2*zhx3hhNHP{uYY6FyNG-F`X%yZh=|LIq6+<c7HV`H5owdH|pwkB"
        b"_WLwY~f#;dSW^&=#j!`4WsSZIRPCg;r_M_CBO7%9`;X_AL1$)25`UCdS+a#J-9k2J$&*xkUGJ`4IH~Sd!YI6vioWMc-<u?OD"
        b"}l<UPugvg@XdK07N^dQuYq;UX>rqH35tSVF0UuueKQlz%tVGemOS`XPQmH2#7Bhjqeq}rbRZ;$=~(|#~{S&4Iq+NJ0~-jx4O"
        b"c?DypFEVq`sCy0r9A4`Q*_O&1OTvD4oSYln|}J1TF}bY{_C{p+cZo9)28r!Q;S$sYhgGrB!1^E+=>#d}=kUPtUI$??qU1bAl"
        b"ReCjN9H7|VDIzm6_=jQ>zB?avCRNL@$pJBmIj;TlQVhH7qhlg;acyAxS3YZ)OBhl>z25RVW9^<dJP+b+q;y&1P!$#RR`c38A"
        b"fb9Fue9@$fU1R2ccu)nayP3~MttUH?pj2#HqMcH_Lxo1n>jp~@bC$JvH!tuYGCdY_oGvW~w%PbFKyd#g35>#mmZI;?BO`UH6"
        b"WZ9!p7$3tZdyC>CcuVR6NuxNW}@0K_SJ=!IE(Jk)f7RrGxf(pr>?w>BE&?&qz4R*VjOI8(Um@nFaalfNPXXLZAuuA*RnrmLE"
        b"iMK{aK23;kO@y%kPyICt(yW90;3uDK)o@j||`SLWR^)Wh=Cjf3YuGxInTn=gonHIZ`y3KQ-Ktqs-@H1EGcBOd>Pd7`OkXsVG"
        b"|LfSh=6q|-pIS@2_Ayz@#%r&1f)k@PB2f+)?+;HHkL1xSh`ngsWd3<6k^eRqaXpQamGSYwx*$;2F|N-y7?jM=wWfe;;BP0)8"
        b"Fq4Bvtp7N2_-5egsm>Y_iaD*)c8Qk#N$}~Ip+GP0HezsD&9Q^HA4HLz|X7PmKDejaP<_O(OfkS`ac=nqY%_~6bKp8<xX8P&D"
        b"Qz2{egHlw02<0+Wgoo}+SF}|GdPDOC=fV2kA*s0F#8SC6^b;bi#^BI#!@NBr&{H;+R<4*wTNSo7B2u!IIAzf=4nz(XfUPMp@"
        b"hGED<%R6AeW(xvRY0spco#yh2%Q~DBR-%UP5c^DN*vfITBG|(ir!<$I$rP{Uoe_9F`P33)xzk!buy3&y#cLs7z3gUlCeoPGg"
        b"gRvEJ>#BfFc-4h~;t-52SyV<Pg{*XQ#rdij6x$58sGkLNTB2k*d|9aE0+6@Vv_^$=c^9y7;z>PeaT5{K&MuP&rQiDBacQ8Xc"
        b"Pe6tJX8{dGZ;@RpsWlWb0}_P{-uASno%-$4PjF!~x!5q)J%?*yPg0yl{8VYlE*Us!&j#Rgvu0<gPooat?;GAx=5vRm<9KW6}"
        b"K+H1R~$w8LbvenF15G!5l?khQTzA%UP#Iam`fdq?yKWRv&Zlx8waYCooN&j&EZ9oZGvfI&WjC@|QG()A8r&px`41#d2B0S#m"
        b"=CRIm4IQAg2;@z`<yMD;d-sgP8bQcRAUw%&{hU;11KhSGfxZ85h?6UfINZfTM_h-7Y{M=~N%G<j1AcKM2aDr^*GAqyI_<x?y"
        b"xmFE{Bz^Pl)4s8z)B{fGh@lnsIZnWj%;Y+tfY1edh@Zty-02}R_`uQ?Ho!UDe8@MF5TC_G8fYN%Kr@bhkEf;g2ziM65a^EZB"
        b"aw>8}^Jv;NHNY=B1=;Rj|j!iY9yrcV7j;Z_k1al9HdbSo5?1kHNmdXpQmvJxy{@BZ$V#3+i+>_+ENEe?hm;HNL3LPFYHC(Jq"
        b"hXjKrdKrASo1A=0L_Ma?h9j<3Dufh05_7JnL{8{Z9(=%paVxk5h@9zGov*lG9MzLpGZcfh-@MKwz{$*f}z$4e>tLwP%SMs4q"
        b"?7Uxdi>MMHcA>%5K9C11@fW{=%a~NAk;OVD{<y|>_m6vF@*^oyuP&kSS;vB;hP3w-6X-B>+A?@>4lLXeL-8_ldm?bf#H_4j2"
        b"o#XiEMk}jZq&#_`Mh98#B1~TUV;wrpSKd1jon3B)K~rfd04Eyuv4O++xzVa}nu8Ba%BE-|>Yw{`WF`~!>m`Gglp!&H^uZ~N_"
        b"k1Qxx|p_IEGmAvgZkkPQox+0XBTr(A))k1wI|6cN{MMv%guwy(uj;<Y?!oSS4Z>#mDtI5%KxcUb&ga`kodmqsc<tFY4^Z!PV"
        b"9ld#2}8?`CoOU370$mtQ!F#&dG;Xy1f{zfCLoN`a1zJ4PJ0l_8~W_*$w=_EB<zZOF<q_fp_E6xDSqS%H%nr`N754BZijXHXE"
        b">h!aL<h0(rom>?u<gmCKH^Uj_V__+k5(S7A*<1>)iN#!KI*RNJNp1f`avl$IjYpaA){A;3XEBoRl;Pm9bj&#~z%ES!6IbmKi"
        b"=6c7>{*P)X;Y>2p>=D7n%)tq+C(g;}$h-JX4L&6GONM}g9Yd1n55MG3f=<oLGXTywXm=Pf96dscK;lVI;G<D!5++oE>9=P&-"
        b"*BIb%+xh|*Wsp8_Wqz7u>A_!+4qk78L7e&E<I>pmIngY5y4NVQshALuY^CiJdVLt;PNJ+>^maZvO{zf9jn?!pq}r*@fDS5JT"
        b"(}U#T{AR*HYueQDzl9Q*H;dZiV7-j|8*=})2*HkqU^}o3lU>lqN|(3&wU8q;k_R8!ui0g3~BCRMp<XQps?Ajz4t!@ZcSm@k~"
        b"re;Wc8%z^M1ht`xLu?2*VYo5Mk(>{CrBsqy6CWnGlG)-MvTr2^(GJC&?|n^x~?#<#woInENw^ScDbHRN=wD%y2r$GmnG$TOn"
        b"r>PAK=#>NuKz3b20$qS%<)U<W_@qGLWPBX*J^-SG^c=Kobuv7PH(pV9X}q!r=ot01*uh^>DkWEmF&AwXy6nx<UL{IZf4R>jA"
        b"H|H!B-&G8k@%mFh**Yb`=bm=p(*cYb~qR*acEl>h>y&VpIhDa9?+--G{wYb+e-s<H!1EQ93Tl{gG*Iwv1E7Co%i*6?%HRyK)"
        b"MvjssWRbq7?Tb`JqwG`Av>E26zl?06Et3F(26QT8w(P3z^EUyh;3-O)DoGWzPyhI;HfM44(=OA0+~c>2e8Dmb#@C!(hH2ktS"
        b"Y<{TLzTRRouP&+BbVLZBy+|FpK1pa2-22<g5iiZ>w7|pwer`c9@e+7)hFEF?rJ3YR3@Y>6drZ7<Y~EX_CxDfZgZdtTfe>oOm"
        b"ug`{4HX9zn{Of)#EDGB_U}-tHiBlEB-+kPIrqfFhebG`IU5bO#rij)Bvu#aIDfuoxZZS<Cr|K_Z8u~Fbu7lxRg5+L3T&GolF"
        b"7g$w`R#(}8P&Ypxe~u75y~vu0?`dn36f3*3~1?bq>TY!r_IDw}&S&IRW8&%4nf7jX+y7%WGnB|*k&Pa?cK4iQ`P&OYjjpZh%"
        b";LZ!4O;NYC(WT=8-+&c^t-M%&oz)JA~WfX`c@GF9<Ogbi+O6_a{>R=otU>KtL#6D5@0?`6d6w?Xh_P~n>d3Wx!g+NOSVHE*g"
        b"57aguiy4G?pA)4_G<&dOk(}(w@X9i(l0#RGw<C}UAxl)Y<CKn3N%w;YTHqL@XozX!L3!+bHQsB9wFj$EpKQd(`n|GP$OPtz="
        b"V8u4I<?zxvhE*Hs!Kq(PG+BFIzjt_f=sGSF_St%pL##n=eHv#N7qhGa=IZB+Zrebc5lITsDPxE+R(m>7v*}kN18P9fk>5YuB"
        b"p2LI#E)uGW$;tNdM{BCHKXUski73NZ-@^hkB*{ON}A(<tTWHto~UiF@IApw>=GUYRhr<MgJw>iN~)NgB6~RfaiXwFwpwd<cP"
        b"E<m{FZD`|w8nqAG#UMokv~>8LDC2FU#mx%i6)I7{jAKa;Qk-MR4~QO0D-SaFyde?INocF;U9geyLtfq-%B7+qlMB}GD-kCs@"
        b"=c)YAlP2Kv>2?YKOj;n4Rp#aEYJZ`xZJDpQ3?U+hk&q50VZDwS3A@3z|BxqlK8^ULW7KtD^>0iY25Grj!mF)B)rj!w*RFgM{"
        b"??N>q*(5PxEz8%~TF0QcEtBd8xOTD2^-h5gIh#=3*19WE5g>C5k?lt;ouO=o6CTIZX?~*`mjC?3Q7KUbQ0I&kuXDtW2xv?uC"
        b"wk`N;|6%QfX()<K}LrSa<}RyO9cO^R$!*ih4XZzGCm)8S|@$o{am3b7N{h)X=R8-!(K}$_%WdC3YW;T9vSi=)!UX?Ds}<LRB"
        b"a1pbI}j4ge;1gR`?o;H|6~N|IKDjc8=fZJ-#Y<7R#PcKJwkf*Is-W(1E*rmeU1ZcV7fYD~&Q-nRs}kh^8rT_y?tlXfSJ3!{l"
        b"j`{=tg?jabRm&j`zE-+1wAu{bEckNqGVlRBgzQvOH@c+S#p7<;%L%On8o?YcS1YN!}FQ%JA1uSwl>`#i;l6O+TPKij-(+XaV"
        b"ffV*wS{roOKfCU~Rs9JY-WqtyPn&p8<Vt~a~kIxt5&j2m5k``YxZ4(~r!ueDxC{jVvY+GYxDkMD*1|wYct1g(XSD20)lv7kE"
        b"piCLAanFrr-PiRNl2#IN{Qp1mjs1qs$BPl)Sf&FZ&$mM?Q$Qh?FUJ?dzSB#+&yJjd+R7+DpG+C^f<VusQosek1VZhJJu=y-X"
        b"^>!o6icQq>NWVBjek~PupuWay1O&$0>|io6%Q}lpcO6`ntxK^J-{FS2W8{(Su{8&d$oLM#N^q4=jJh#!QWbCEH)gV-PYJPfA"
        b"0tO^)#?|&r_%W_3&MHMTt=ytU6d-T<{TBpi|*N<pWT2)HBkf(O>_rny7ec>JyxBI&u^EV#RpfyED=G{WX#av{9rHyw)<Y_^B"
        b"lI;j5G}moD&DyZojf&>i{^U~{Uq*}K>d{gPp!qI&$+#``Cb#24G^n@|}s$t{+HUIRcndPHCL>gpljbW6eTgU5muipi5y*k;m"
        b"ZIuXT1i&+7FlSP@oE2YKGS`ikmHg<URd)G?%`0fl{T=gE?Xzty_{nj1yO3M-cMt8=^ub>uSK=@{I4)dOVtB7f!{U8Cckvji="
        b"hYOfBwMQ)g;N<$56QF$A-A&x81BwJVafl<Mx%uEIdQu@<_Wb7t3uWXuF-G}<aqwH3YbY$v>QQe(b2OOoLbhkb$!S?gNkHsrT"
        b"tdDTrad>lZ;eoWSs2`I7TS052wlY{A{Ng7encCA{8)M+gf_NyJrqge)af+?BmpyB159)}Q8+3}?BRD;6ZZTdY6!-~JFI!8G^"
        b"lDVL-(_Vm40a2I$oPx?c$;MSrB#kc5@ADs*Z(ghvYGG;g&R^ZS!zF!E5}`MqhBmR6E>h20BS!{@+XI!1C#|KFe_`d$+Z-c`F"
        b"*?IdXdUn6+mF%~LUGxoDlV^uLFeUq81mGO0{Yc%gR@9`R6%F@f{-1)js@&<VA`?ag&2b8Q!`DzRq1sRb;m4)g%24ACYSg?Vk"
        b"ae+PqVJ^4z6DB@{_7#Dqd&4;`fQ7mYfV!rI(jb8Mv|9&~(bCN#16_O_7))J?*$dEbMfoy2M)}a{>yV7XB3>|&KOi*<Xr!^*g"
        b"3t-NuoVBx()N9ilEfQdYWxegk`kUjd8H~i*sa7CFG`>5)w&UQvMFa4U5i%3l?7Yx~9S2GCvJ#4x#|+;=)Y3vBMpWvvrOSeOG"
        b"ZFO7Nf@PARCiMcuTUicD0^)_E-!olUYzH76Ezw=6t=~r$%w~R0N*NJ15Sr`LGwy#m<th6sFcMWPNo418gfl-&f`;GDcOl{PI"
        b"H<%TZva~S=G6Thy7D1$)et?O3341cb`9Og}`pa+kvU?(>qBygK-aWPDo{Br?4yn9+D=Dqt<DY=I+ps<On0Zs{K2}*jtvIarz"
        b"pdJdudx2DzKmoayq=^AV6!=%a%RasuFFua}ZUx)4rS=VkD!_H;CO47p>TkJ_x%eTX!+J!v}R_F0)#<K_-HhM?(NqRp^m=G27"
        b"!O=q?jR6ykQ*h!VCK@Q>8Z)LWc*012ForxJ&03rdf0JYgsv4gHLw14~bFVQ_}opBtB9{%fxu>#vIUD-1x_P%7Zu@zRrg<lEm"
        b"`LEp*UKQCUoFa;<vZ+ZV$U_!)RB?FnOD25Hi*G1^m!=%Mxb9(PE9z8FLxIlUT(Q=^FDL3+dVXG!o2%lsUeW|L&ZF0pZJ`bkh"
        b"4&FC+owmr4}j@`w!x5+TOE?q;9}NwJL>~t*W{DY>;rgmDeB~ANv&IWPUHA|!ynjCckE!@B~?HYkO{DymgbD64oG4Yt31~ccH"
        b"Lpv+IxFhZZOlQH<leUsDN1xoS)40U>0}h2lbH?%+Y|82_#Kb$wCEjB7X*C-pNnC92sFEy0&yY^@cj<5{t6S#-D`r?$#fqKk9"
        b"ce<KbLNe*aX=LoytxAXQw&8&90i?q&^U>;vU_Z)&ir^`O|qL%e<3p*K=j=+ZQL@DHtndf5<|;%BoS%aE0pztq!;VK>Bq9J;l"
        b"}`6Cg0FafGoHUkJ^QZekUbH4zOvy*}xI;Wu5_=dR)Nkk>9f@p2s1-z0N;T5oM&!ulPX^$X_hi?hT3TW$4B-7~^X@V1G$`S!}"
        b"-gUeBK;t2t?Lp0BeFGDZeGWjx?{kq7w=@^fid~Gh9`>R>U{=^q$yrf=L#t?8Kh4^Ls38wA-&lrX+54H`FH05v0$I{>KT{gA#"
        b"Dtc4i9)X@az<A5NxsqBt*C-2xJC&CCypc??^m@r*vgNm)A+PW#pC25c6AU~9+pK}t_#wP^riRJewk!%*dyQz5Dr#%&_#kCWm"
        b"|Ddx#Dhnw*p?)Y$wjUX(~nVu?neH>3x|qudyj%=fT7^`r0OGDV5e=!r2`(O4mA7#0ZDspM#`{?ArAV^A_o{@hOs%9s1R%vPo"
        b"Q_irPq>6=z+Ysx}K9RM#B}nZdWYV-GFRm1={-$T#~Bka>tt=S3<Izk{v74q5k1BReCL8!;7ghhLp|x-C<VsolyC9Z(-HE$sp"
        b"&c6~UN%BHD;?zW*yNZs9pbS7<-M(8B_kIZ1|yL%O=|F-`MfFOjwSJ13YFM5Dc9?8$MqP2E*olcQws1uvp32uki_45Cld84gP"
        b"b5kiKd;<@3r6@iQlF1S{g~hH%v}8J?TTR#_^9;`0AGzY*{=xKtdX;}~t^4=!JLtl9;&O!-ey~PlDz1GT9Seq%5x%VlxR@wMa"
        b"--A4A$KELzHn~8fw%7VcbOg{H%G-b{D^saywv(^c4_9wK;t;mtnc#Zw6Wavj;`V<es%DutH)s6cl_ytLagmk!w2xMe_}wo-b"
        b"*oPwAq0EZ<7W7%bn!?akSc^kPwZiC%J_6nR9M8kh!PvjxtE#pO*S9B4)sdu=mvCM_V&k0GF|3;3euhWi~U(^=rQ^I1;X@C6z"
        b"`}-+}lWw-7a5U<?#4CZ9`pz5g)qu^!_z-(D@C=6o-6Od9AKS8Ga=BP6vk-YY8jb%blobb49y(e_}%!?VUW>cxu{!prn$l#Qh"
        b"^WYbv1>`XrpEL?mx=G6w2w*TsL76rCYs|ofa7#4;bM6<#j{4oKEJqIW=Ik+iFnnrk?mS`S6xpU1S<f)%C3{i}-CAQUjFMKnz"
        b";CStV-+$UPSy{tpP?$b05nfaoCwkc5F&jsjpH4c(vvrQ&i#(2MwY3~P^ueG3Hp+B}>nu?9EXq$#XK+1M@qmWM$`0;8bTTUVc"
        b"}nt#rNqBM5-__02PJ`sW^tE_cu4!7?yB%cQ3+%;=5N}=ftTU+JCPX1=^O+;q`)?F^w9|XaS!PB{|~<}Rm6(R>n{vVN#Y<71~"
        b"OK(CohHc&nDy?2G%$^#F<SN&(F^s$dbs-cnGxbWZUdw`(X3t?Dd<4+U4GdyG=^6u22RHk>ERJiO6+R8S~KhR9ihp--XvWWE7"
        b"sRnyyksBs%UXZ7?>`m5A*P`8-P$wNaQn>(h;`&-O4oYX#UoO}wCIv*k)32G%=%D=N|AfuXOp6S(2WNaS<@z#o_zfA!w)@$Eu"
        b"?q~d+ML<i|VtOKZvq6)yT+=|0Vt71&p<%&`~{8}#7dEGES3Xe?i<)L3=OtQ6yRdQwPu~@pM+_D_y7QrAMnc4o1?9!|-v4k}o"
        b"H($fWk^jchuF`3guo*lJ2c-rQDTD6EtKrpwP3a+R4Wi9-AAZ{t1Wx=rG-u~RWc5X7k`h-96IByd3HDvE0!3kLb}9Z7b42r(b"
        b"<ws4zY-aVYS?jXrm#Af+FCDHFhgh^z^TN6%39u6XAT1Df=qKGX@|I%s*Ul0U<NberMv*ybCofZ1wK=!&AwgA2=?F+35fq>QO"
        b"$hmp4NNf;wiM#YvLsKkU8E*s!D62hisH^9-uIBQS4M)cJ`p^?}45P^wJ^XB0BDn1PG(*bj}G^Tbcc_=Vgz9MC=ZSscrihDf-"
        b"cc(KnZkO}I(0+)s2!E(7{Ma=eUQJR1jh9+9~nnt1)t!i2=T_+?hjqf9ylss(HJKh`^hIOAL)r!d=g0cHl`!iqZl%nt&jxs?+"
        b"I0rw|JDoEGlhRB2_E!bFZ_27~#_tOBHQV5;7dA3;FCh4iu&R#(qbnCJYk?<Sn{fB-!H`gY5T<u8%?E*GPNf$)2&CN5@2vvvh"
        b"$?vn{aqlI{L0i+P3AM60=;_W`O5JW?JrjNpuAe|Kx|EKmK@S*bRL}wKX*-*hM$X%iZjs2xAD==A#d^=)q$c)jE`V8G4-+L(z"
        b"O~#5bW9dv#B*)Ffk(;BH94?ELkfc(HDjP*yEi`VI17R1o(%ASd>*cdndgG5+F?8Olu5CQ=%FsRP_#LfTGW(``*UfoQqro$g|"
        b"o>JR5r2;tLWH`LbKUMsBLJgdQ}yqTY*MuX)oGQZe+Yr=8Z;AjR<Z*GEaLw)u0$tvS}|mSm^YwkuJcr={NG_@^CBoPK?F9?D^"
        b"yJJvz8ay=H1-PRA#N3@;h6KT)QhIYI&4M?FvQ+A1#wt8`cyH-mqJy1{vv5a1MUXi|+`t7WDw2Vl64GX3=6`<a>>`g1GtjbfY"
        b"&5xG4u49eRqq%ZCZC2fPP_o^q+(`tGM60%gl#O~7fw9Ku;+eIs+l`j?OkSiS&RD#>g<<9W;H>r4giGu2Hs|`<J#spz^i{%OK"
        b"-;Mra8B;=Vt7OA=)bHQ#hsoLcXwFY-g;o*36L^gKMeWhAK7WqGwx`IX^gy((DlI@OTf=1SdvF*%hc30C443CXqvNm^o7QIAL"
        b"B}N<P99=nX(uprI$mr&0}t}v|Jab@zyEIr^ZaoTGid1O85Cc6y)d3L94E48z^_R-08B7Igw<=yY6Rn&e1*`;d@+a1HkiZxF="
        b"yrY@D@AMyCwt{NFO*t0tayDTL2k5@<bkFJ!4(^k{s8yXlfhdj8wEzE3uXvg6<YKdD!SX6yn2VO^0S#y++1*bUZPjRbeSIxWO"
        b"yM^iI#}11rQ{+10$FaWPVY9Yic7p!(ErWn%aw>>rA~8;eg8sKAih>KDn=p?(8*k+~<b@s1^R>Ek+W>oCuzm^rd--Oc}dcBWn"
        b"6(Hfzqwic`Lwg2*SVnUKzK0w~%Wi`vw_Mu}pBxKcktbRxw1YMn#wLerE3;aSRBb+X1SQM2jAwJ|K&XuJ0+8kn#zhK+b+kPL^"
        b"fS40Yu~PgRHDn}ro2P{7(?z#ah_oDX0LEcN+vSL7B?-qpQ)gts<?w~T+%>S=K*dJsSi-C|99-bC{%Ui(e}Q~#V|R`44G?w**"
        b"0XwRbr7w#(YG~KgzT3nW#OzC=&16&K(GLc1OWb+ZW<P4ro2~|?pNqnwzzT^FWaN>L@*4*if+Q68MvB&putAGPXK0ZB3dMJAr"
        b"h9(YV^2OaQ&sN@LvOJbVj^y{Qu#ymPiBfO$?dD06lpIMFkK0Gu~YwaD1t}bEm8yOM3h_)4(yWH=Xp=-IcSg=>F3!DBur;b^L"
        b"qspr#@G)3lOmEW~hHyYf=M@DRl#R|l&U>j*-%=a~347Ms*Ac|xyK_?g`{m>b11LzB{Y`*j-2-v&!kC_eSDF?>V&@=7vGEetI"
        b"&x`lf}ZgB}69&&8^^aHtWQf$F+I-X8>)g?}(WJ-RVC1@tj8dAzr=lkQIlFTla4&`!r@nLz;{?Fhl{+bQjENJa`#bGd98s-@X"
        b"{dJnFhiWdxt`l!|$!enre~f+cR=kOymCeA$L6_V?MHq1kCD4Q__PjaQ&AH@hHET7o<q<%qb~+BMWwsmTr|J)Qi@cL6m}=fU5"
        b"R9NOY}F^e=lT24l{0eBIwM(IK~R^e%4bY8em~<kvH((yk{Av(WJQ(d3@eEVUsksm1D;UD2Nj>6TggD8`BukCJNxcEl$`74z_"
        b"+VLHGE-(r?Ovql1)Mm&8Q5@CEezzcL`xMRppVq2FX(QQOt|#)T9XzG~+#B+V}{LdWQ)WDiDkLn_;oJtq(flPDywd(m{xI7}Z"
        b";=zcD<?q-(O;nKX$)UqagYZ=|<wv$Dc#_g~Y^2=AK3j~m7_=ilE>@BaX}t`nga2=Fwvxd6ijf3DLMLO~kMIE1}V|K$QQVgh|"
        b"@39RLtPF^r~tP9xt2MIg=pnA9@y7i|L5=F}4(-VK;`~}~{Xa^Qsv)Z;do6a9fa`YN^{v$yZ|JUC}Kav4h{lX|FAjq#}c6DvP"
        b"Z`c8^^$e8%;fQLH2rupGhWc2@!@QtC*aMDd`<FyzaQJE3u4=*t^}M0-b$d{sZt^e(Cv2JFM>6(&PnbH=7@~cKp1&~fBM4`F`"
        b"dfBMeFh)OYSn^C%TINKh+4Ln?_U8nwkIsyuZ7>L??lMIgvDb7YN+j46W=q6VvmSQ{BFjvomXhQcdbLBm63d+Y^C4>O8RK(Q&"
        b"R@&*eUmmtoD+~L+*s*5jtgbqc@y<v;Eb8LULb{aGzf(5b1A$HJnw@0D&ZLXzyf+On*S{)Wh5BZ?pwE1SY6LvcQE4g0w|WS~)"
        b"<T7)g`Av&n-rss{za4qz;|T5c#v99w4W>x5AikF&)yJ(R?Tg00Cj-TygQ7wiQ0Wx!bYbaBe#oL*#1CN+nzFxISO;%>dafO(^"
        b"mnC?|?a(|aflayTTfd#yJA~-MRp2Rcu#bm?Ehv6XCYUH9-VIRZZLD|GjPj%6Lv*$bDI80-k_?oyqIh!oJZbh9Xz#9*6@Jn!y"
        b"Rucbj-c%regmnVi)%!y~kahK|UD;dVGLHsjWb5e-e~#x9JpeA8&HoF%sopI2-Xy9yOx{}IObr??RsN@mv7}i}W0)XS5YY4-<"
        b"v$!!4&`txPN^2#cA%w37VP$oOmU9TxQ37`yMPkn(OPgZ+r$Rdn-TT`jo1d<W*4pn#$R%8mSrSY^kdRYR-D<;vTxu8k0PYQMv"
        b"}Q80eG+Lo(3OS2L@5fp#Pk<F4e6%YFAf1@kYPpHl0ciAG8QLQux&osu{Z?^PNISqGs?VlJ&>wDaHHucZ1wO8<0#^<9xhuMcF"
        b"pPL;>r1?01b?qs31fM4+juT^(ism8UldYln}v)x}EB*>&(!F%FpkRK?Vkn?ryZhgSP8U0_)#VK8~UQ)E=o>fjQ%2(Rz5T@;C"
        b"Btnc~i`wqXIaG|!Q2Cg_%ZK8ATm~-v%8h}tdo;2^ofj;rx2&>GQ{kVQR5lkCf*x^E6PZ?hNudQ~-f;HO;z&TPeZApwDz9;~V"
        b"DM>XR;;?K+Lw<qg*o_U`=Y}I4y$;P>Q9`T{4;=GY%o+X8uj5w+7H0wLe(pU|)a8x`#pOw=0uzO6bhC<Ks0s%dA-(1TGibUJC"
        b"QmJmgNQ}U&OZ<8@m;bnduJ|tMPpfAu{6(yJR2U?s&-2Z>fg~syegq*jkd~dfz6)?F7yu`RF-Jj&K|W#ad=Z?e1+~6`HWx&Ex"
        b"6d)b3%TU+XBt%7j2TD^g^x!oLzxbhO@O|D|6TccLX^)?*!=;i7T<w+%F8cXd*GA9Z^dC*1|}yY2?C`TZR#u=@_ZulAq`3-Mo"
        b"*xgYc%j{9Jl|FYDUNUnYJ)`g95}9qvc-r7;%kW(FIenp&ouvE>*YwU^k)Hf-Y1P6u`RLMsk1z7SiIn^`B2ly~MYnljycg7az"
        b"3?b5}Sn%TE1G~edNvM>wy<q2J8lhSg)a=@25!Ht5g*eS*${w&B!05S~_U=d1qgTGHyltQ$B`%D`prihOcf^amBJrkaF*oa(N"
        b"`60q~HHjGN+lg6OwK0!_<bzzn^4cENYroR4p_`S`IZjjDH`~7kN3e|!3Y|22Qfh&>vpBq0=rR%jv$YW|L}#Xn216io7pVp_e"
        b"1#lA_FM>6p0wQQhcgW5k5t25lsXa*sJ8=sm2*?2abexT^HA6@xo{b>p_=D7QftD)=$79lGFin_=TK#hNT!+dHO{~*4L6jZp<"
        b"XZ)nG^sL%yqXF0CVy0wglv+DEa38ik$vo0cEuc;lCe=QbYU<-hdQA3mEZ<^#%rDD@bce{g#F5I;W-?$Xw3|4MJ)#*g%f&Vh?"
        b"y$CAmQd+D_kt0_i3wm|}&Y|C8|?a8Rl~vrg@TBKk4Bt2`2HZueH*q31q-=V$vg$M;=6ALP1hvut|&_sZP64N+4=epcmQgBFH"
        b"pqy6_%9uZnq#w>8!uxx=D#)`RohriFMsjC+o*x$tycN$W|C>V6zT}41CSV-0)iwFz5cdWR*h3i<jeA=6gRwds1{?{MPoIBL!"
        b"jh2!&dc})Z9%3}5LIVQRm}3{K>>qpM3-J={Y_zc<Nh*?xBOV}UNN1y9e1DFWJFdA%6A`^#PxzfnmMWctT+_;RtYU2owqxzU)"
        b"!*2Vye+8*%$2DTwbm>IjX6AL8}x@c(X3qsLYKqa1{-uk@~NKUs{Y=u#*OXUHUFXsaM@B3EDcav!C_uqrUHQ0k@^clyxR`4zw"
        b"aUph%YDF&&%V%t*`3z1GHv@-0~z$VCul>vW`~7d(Y#Lkqw}{ZjGy?L(XdTdxmBqD#dqlbfed?>*}d*DO;Y8LOMW!gZK%_A?C"
        b"lV1vlH<J`g7zEA_kAynC|`p&EXwB;fUoJeo{k#D2!N)iyy29>JDf?FS^^W)>;ZRvJ#v9YFnGtpv<qe8Jh^x-sh|G{+jWnG=5"
        b"B)0iUg3YROstn%$RY20<7LW^>6#_1B4u!%K*&*G87(j-*&5flHpW6gjyTAZ7h2K|qc@kcN|zk~s2Cl>))luCZgZkSh^m6+LV"
        b"Ra4IhvfW8mMp&+CzOY>c3U#Z_sdsZa;Mw158+8v}HP`^GCid#x2c4_eT)&$7Qb1jR<X=<NFFaGh`l<&`U%~(XbMo{#XwN?%#"
        b"P5j5`dkiwGl8FP`|?@2R!H@ol0Y4cpM1F=|GiFn(8Ik}kwIvMw+Fxg?gjHq5Faa9NYra?rNZuNv|ZvG`ZLZ$mjk${)Q-`P^T"
        b"1uaxMeoY<}o!jUZyP)9)XN*nBVv8TlXIpYvRK+cK<%|LZk|dDVi<I;LL(>WQO=17%LTiMK#uZe*FEAs!S%@>CtKDO0#cMT?f"
        b"o(<2wa;t+{*S@_ealhB)qm>eILg??Bgo*~aV*l;PCZr(kDYhp!h@0AY2Ek6$DM)B&sYc(t|*_^bi}vTWpTfIyKsHoXissyHJ"
        b"4g({;hhSuWYkl}!4@f_c~&&i8ORV-axbsjMH?_?=hJ@82Iri5p>4WYX8|NSWc{*EjE`amny)`S^d!kQ8y4Qp$mSM9$;Zu~NL"
        b"gG!EpA-;K%f9qZXltiJVr}~uAvDO}mZ{LT4)j2XC8AA0CVmrR1bN$G~Lj@0f#>CWVK+Ao|`COp{8b=%J!1abj&s^k2YI>E;D"
        b"344|M9}jin@!J(;eQW{<oi`iW@^m@cxjEJWcrLG@$7r3GakCxCQtyRM<J?sXhFVK%i~IB{Z=8Z<Fj!4^14-Cg>b*;b1En;1d"
        b"lPAj->YQWut}C3Fbm;Zm_>K@%=SbBfs%|N$V06yYgmfk+&SY|7*Zp_yFtP{;9|nRUR78^mqu1akI83x#~&oS{T*|)5nS5q4s"
        b"_9G3sCD@E3(g&G(<T3cw5cIncPCa||#CqZ?-kH&82!_<ehUcuWMAvQ*UikJ#S7WOp&S$2g*zQ2Wdpy!ww2m1!HHxA2{s$dl0"
        b"~!Ml%9g-A;Jj~FM#z?Uht3w9im*&tQ(<k-gSl}H#mZz2Nsys?iySuLzsI`bIuz}6@pFr#7Ar3~$}0s-r_GE*(cVJxu(8;krr"
        b"h1&n(SlfTv3zHkO1D0MSfhZbicX{2Ok-9$HJA+zKh+NkXQ*#D`D1T@nMfLmRR=0dvtDUqf08}4wOwb{{)I?pFR#S#x>6KpAj"
        b"5z$)WGwCB5{rKsKitt!4EJUQC-l!{@H$5Ag5#Nb`U5<}*m5mGIpO4D{g3F1jd0dDa`aj1JcV}m%*87*t?~?j3UV}ti1<s-%l"
        b"<S=@U(RgJSx9rirz*JU(BnDGeoM6gu1Un@R7o)Y?X4Vd$h9rt6f`TheI}yo}ranZjCOP!Ng2hr2aYOhkA>$KhaGStV0(5Ho6"
        b"HTRHxPgCVp)ihd~Ewr6jA~`#5EIKU2n_U~Kkg1_^P`vdmZZ3QdMCoocAatT|J{=OuXbPJJ(QnA2)@5s#90h@C+XY=S?zws*X"
        b"<=+sgeyZeQcO`7m|<QGcnqN?4$a}@G`f87RVkV{oPAYV;E#i)Rl4!3_d`aew>&<F=A(52+BDQ%&_PHVF6cuMoP`|l`P^eeGE"
        b"`K2!rCQJWjGm0uXBipTxS)d05+<?yW+#Y-Nq#LAtf=z?c*ExB0(;iYF9U<{A<Ef=!7v0XyBRSxffMG6Bs`s~fDBwtJ#vi@5i"
        b"p0c#H$lHvbdVMc*B^lY1XW&FB9+1l@r&6YH5+0+*_msiq*4F?000"
    ),
    "gray_mouse": (
        b"Qb|Te0$~6ES4BclR!}%t3IG5A5C8xGH30yw002QuP)JxN00061CnQMl|9ERer0x?ABS{LBn_b{IPxBA>c}yXq{}W)_nQ7}dn"
        b"Af^2EUDa&fH8pI@AtN(`KXel($cc~1Z(N?N?OnsuWPN(n~-YnJm?Q#T}Ud%C|R1~x`B1^5o3(9t^VV<x1<r>J$sBH+0rSi>a"
        b"k(*kTPSy7;fi(&wWxx0#$W$J@uGUN`P$pVzUJjbhpk^CSuv1FX}8Az}?-!t6cy?l1`abhrJsh7Sx;tKkbvG{irJ5SOd*T)Gz"
        b"hYI%YO&mk(o%y}Khq(wsTa0MySp?U%hPlZXh(AkN*;Y3E}g3GIq9E=yJB`{mfS9T7CHFP5U)wz18#+|ZF}fVOR{85t3M=nW8"
        b"#=;qSak%)k=U31P!L<HC7q`1^nMEFfm0E0o>Mv`Lwuy=R%9s&_D0qxNjX@P>r%39X&SZHc|vfR_$V=;mBuyvxxb$-jN7ysc6"
        b"v-P2@yXrXzogboXM_kc%V!yF1x`HCZ=*lsw2--tOE!skvHbzt9UWCS8Y-@LI+qJDy`jD59goMoA0oc?<aYxFAW5bO$@@|d~)"
        b"LQ@g*V_6RI3gy%8@Bz6q{jbu-S2l*%eW72fe;As-MFs1??+cY?(XjH?(S~u?k)-02nlf{1Q`Yy>F%oc{h+IxVIbe{(}<V=rg"
        b"AWbgMv`9<xMZ&!rOl4a7;kBTI%7jkuio{V+@A{LeYTXv`j<M@CFTH;LTrm{mjJVH~!z|6mWR!6M1OZR`gV7sOCvr_JXZ+fTi"
        b"nx51X~uSP;*FJUO+<je+b`BPVkP*tC;&5Ge1w?A8?e0PhKguQ8=*nk+QxN*+BqVs!&4dlTx%T=JC%NDsIW$jm{OhLbsG%Fs*"
        b"c`O~FV;rp4LkkD<M2q>UrAdCH^BFE3BlnfwAq1<v6VdXdEYC#}uhbs@++<zw6^j3;5;QyID1)`Kiz_yUe;S?XgH#34W!*f-Z"
        b"JRt<w&t5s=FbV=eMiJ5yyvHoQmvaqi=T@v>mx5f<9YWHx)Ja*&JW`c;N&&2S=Iuu^yDzDjy`0x7(i~I*`P!xzPb@(S;r}tR2"
        b"un#wNPsN1Bjo^2)Sd9?-MNDVE+A#MlSOC_BpT1X>x%W8>TVt1_r*^QQc8f}n8BG5;C`fMfiV!40SMa?l0u_60M=shPl(DO1W"
        b"@44=H~)J_LRZS*S`AN8ejpm|LDgrp%fCOS2jq10909_Zz>q-(ip}ZNLZ%EJMPPqBoPSnkS^cNYem>q6g$7=jqB+c39t#ZE8h"
        b"CL5rWvYLRRcBn(Cg<2O6E)WLz*35+LtWEH!48!i8oCb%&+j7N*;<R?)l>3){+Q{NTa$ogzfhr<c9%O<Oo;k%?*#>CE`nPJ8)"
        b"uZDx32!_d+K5meZE0qEP<c5oJ|*^4c*mel;{=dxsX?cPEF(LLp?eV2<)kVM}hwiu1)VtyKGMVU4Yl(*mVc-d}k+PZ7^<x?RW"
        b"%a)49KrOagpCI6S*p*S%sdT0#0)ixzgWvG`AJUj=kBlWr2+%ngCf3r4KcO***uniMjSOiZG;h5jzidxh((=H72;s+%|2uu`="
        b")pse?SH&%L|K3?K0p9h$Fs;H5T;=_<zM!b&p?2bu<lS~WzEnC2yk%7tb6X6U_gjktsLFbxOCgh#_MY}+60smAZR3a78g$L9U"
        b"97N%Ow&Q-w-0#%3K#R4g1l%pM%m_)?VpUp>rZ+fW)?{_}noJR=IBD+3jx}Tfc57kA+ddAc%~yQ3y&i>o=^gcb1oJ>0(2G+>|"
        b"8TC~?Q+4*&sc&R()J)}){ws)o}6(c210Kq&u>AWiPsc~!Rk&S~giBtU@a76L{F;>hMJHY_hLl#%kH^T=e+Em4L$$uOpd*Z=Z"
        b"uqho;>2q+Lk2m%(*(AT!1%>VEGn%?%(Z+^wPiJ`K9AP_4U00E?wRG%E}xLJ0L#;>d~*+QP)V*rQk&P!guWsPSBQzO;$a)erl"
        b"b?d|&eY*uXF8uMOU-v72^Vefw0^MRo4We6;oekBWKIGG9#pu`L0ok^=d}E=^U8%zLSG{!hs!eIU99*y2tTWo29UAxJxUWWo<"
        b"7dA0y?^wk>r+5<i}Nc17&iyPsrl3Ga`-kXWKUvuqXe96ht8Up?s@&t)kF0go0pCaO<%Wr+hx0t66luHV*nL*yn2RGRElbyOA"
        b"7Q(je({8N0&*y4}iFZ*^MZ=VbbD#$IhnXYu7hDxX?Z^(n^!pcPc`EfFv)#3E;4wnXCn>&EG$#rVIJv<vDj+6Po~BY?~yq6pa"
        b"xH1?U7$5g>pRuMxPOr-jbxc`jmyRoN7AL-N=LL{(QZHKy8NL<A|O1;X|bsY{8`siC~4P76KjNMjO6Y651aQ-7ciE_$0jrK^y"
        b"41ITe~M#mOTE=hWp!My-sQxMI%fmB9SrtSq+m7oCjkiklKKsx2JSbFU4lVwxr*+t#zFKy(c`&e1&9^}R}NOZ@>;{M0#v3M2{"
        b"q*1_hv^oJGefXTzA9fLWq$JTTTx%?j*?v}V=nQ}m-7@nF6{HVve;3c#(Nln|p|@OF$9fiMcL-B=bmAZ$j>o*6;~~-f!w()`m"
        b"ZWE=Vj{arhafl1^R<9AaQvQUN{}vUmI5J#Odu$dkkl18Na9|<8VLFPqbHq%E@mk~0FnS<DS&|JeGf{m`BG=t%ZE<y850+-7h"
        b"EX&=JQ80zQ%x0kkLaM_Kctl#ayR@>Pm1CLXYf`PsC5aF9B~N2EY!*t0ty$F4PF#q~HK#QC7_r1m2mDukb!V0))Q)ci*}ppbJ"
        b"3_GP)2DyVRe7D1^>b&$@(p;K)xuzbjzCv^IVB*KZ#NZ<7FmC@Kmnqz!)hbBw?%<eI^x?4Iv<=tXDDn+eYub^6^;(?Y8Z1ObE"
        b"qf)G^fLGqiiyn<dgk%+Om_dn)7g=~#^C*cucDdOBC$6JHe>I&<CEJF}!BXKy#KDPj(lLtc4EcMir{E&AamfjVr4z;<bZ@)xZ"
        b"RaGelm}r-zJkfV11guWX$(A;h&FNq{nfn6v$%E|9=hNVzwQ?RwAuLtw0YcrlkF`NbwUnK@bZo3N`#O_n2EZP<JJdk&`?m*>)"
        b"O0Xl!G*NSGIo+y02J&-Z8+{oHn>&y0YGFo$k~8<q=bMwfAS@{S@HC>t7u88`KeAnnJ6rgt=X}@nFI!~?MvUlkT$&N&QZKl{V"
        b"`;ftP~&>sfxx@KY$82Hp}eBDLH`H_j}Skx;7tMSI27{2%%Fp#W`BTt-fT`awpcO8y~7{hLG=z!saPDp+u_%q?(O-*6^Z{q+U"
        b"vm(Pj0KS?B1$#JHHME)qh(NxI^fLH5YD>>STqtWE)0hW%I&_2GIt1_D(9<6&9u;RHW6mlC5Kv?+XHC^aq{9v@Gu1C+B_2uwD"
        b"+c3U$M>>gs|iPUQ<o&Ca`Sa}!C0q`r50C;rkSr@B9?llNgJ3X;BFHJ9J<HyyP9S(oc5|9=-9LbkK3bITaw}qmkRX~nqRVk(R"
        b"6Lae~QmTj2MwW1wfHuG5jUlk20&>Au8q5SIBKWdBYY18ew+o`$M{DZ`=>c5+82x@u&6J7mY@zb43_=P5ByHYU7OX<=5<m)^+"
        b"}D}Fs!+L>qcRA5e7;iKUa9ZtL?Q+e7<|r1lFpa%NC%$j%mk|oxcnZ2=+;-fkPA}_cuC$?{j)i9wnS2sQ!rcJfT1`(HbI5b#K"
        b"Ixbt#W+V=Zh<|gLh05GE4FX_Kn8p&LCD;fUqqJ_Nf;*usAwIrM&J5tHL8gapEFr3Dq#(^xg&BoF2}-QUoA?rBS9XES>X0y$%"
        b"AUfw5=0<k6Z$LFRH{I^wAWd`B`c8m0zNPXLrwCu_xpVoKl&AyK3u04eQyED0$!x6i!*<&d=}ilBJPEF^ab5X!u9DjQfKNH{I"
        b"%!hskgMUE{AA$ef|Bo))0!xGdwcWnDVdEc%CP(34CAr}PjWIRr-3y*<-2p9z&#Vj8fn;aqmh)^!HCFHRAkpwhvfB9(iNS;;9"
        b"FwcSN0`LsZQXHI1ZM)V2wka6G+#S5Ipbgt*ln6q^G%ySy?U{2317okceEG%EkcmD-2eCqKC`xODlq5#xvw_&+kN^Sc5)o7|A"
        b"PJH+F`eeKL=eQ0=476w^`m7raOQ1?^F(iE0Wv(;$=Lw5We^BpW*}q$6reeKd~nPwAwrNaw`D3a4n$gIGAL3oFg-q-l|ahdZl"
        b"uuIRy(`?@%<67BR~KF@~o*@XhXOm?8>e@(>Ohpt;AFkP=WLT4)wv|*eOU0r<Wm1>B!RTumLxh$|cf{wNH)QTMFd3&r=r&z84"
        b"3HeCTx4iiBkdqX#75yp?5PV02`-IDPC`NobvIj8NK)E|rU(+4;y9k7S5mE6T&AuCkpY%Yw5_0ZP-2$(1ldGKdi5tPqfKf_!p"
        b"zJj^{sV&QBvm=s4(7AFU8i2La2-ZYapsHNv-B4q~!5YE?JIwqY{Oqd5i$Qi&Ox|3mK?d)Y60<C#+D{YP=bM;Pf#(-$e00i>9"
        b"H}1exN`u$c>K5v6H-vDppoD$p?p=|S8X^r{K07+PP)`PPK5rrKX&Owo^DDQF3ZWe*Lc+dVg5X{T!O?w-o2O`psl2gm%jRz<m"
        b"=#Nnyn`=L4zp7;qZU{S0TltVg<Fa_SE*#puH*anueqxD#Nny!OzoMQOvv+s@5u^s*$b#giG2Z-PE%6=^=A-}w0%0<o!@fs<M"
        b"lcY%_4w&Zv(0elHaz$!Dw&Z)0_H35)l`ky>{aRYd0N69F?m0g_*9fuU@;MUN`3+C+BrGJ7@>$0WU8vw^{|%8Uyvk6ZcH5KiY"
        b"iWpgl4T4v{ZgXq#rD6ZG(<wFWEgF=aW?UMj6TgqURvHhuQkd^?S7Zgf7=%8m^rfv1-8ZP`@vt7c-hQa3+H-=Q%y)(CV?9h=="
        b"X^3=htf&c#u-n4aS$QN7?AV3JaG_}UWhQ`4IowIWd2k9vV)o+X&;PI=QL%~n5WK?CaK?;KDjT>8^pU)HLUAa970el|;>{HpR"
        b"%}%$YbDdxXWTTMhA;v6bWvA#E>(Mx|0iC}G-VxkNTbQS>HPuJz^^zwVhd?mO^ZLMG-tGiqQ*NeUd2wu^G43kg%Jf)kx?HpxY"
        b"*M^ryk5T$M1nw|*~slwlx1lvBr8i<b6_BEPG2=<0Qm-nqXKpyV*n=t0m<vv2K0bs2&7rG+J=B6fDp4-%ThSr**=iO>dgB)Ep"
        b"oR<_S7?c%zO?>MgRh09zs3OXvTIl&#r-Vc?j7I7Sf`)adyx=TmS+Dl1t}}#_&kYX6mO{wZ01o+kpURPcqvMfI|SRWajnL6Im"
        b"WstuCb$$Jf;ci{+x7PA(iv@+x_|Rv_FTrm`QVl4o|f$(xW9gX3!&Cyt&fsErP!&fSm1XP0bb@x;a2!df2KJW;*{Q<9AhdHL)"
        b"D<U{K(*|K4JX!b8st0?p=5vmhA(h%&Z29QoSrlv<P3W>(d(87tcDC7gfBZCpm-uC=oap&R}lc6j?%vR)nL$6?GZ0KST*G`;x"
        b"rcK0TwG8T)+;ZC$<Gc2yc6o6N(l`OK$PkhPu?uTip<?r`zaas-utwtXr;8v1gg|Y_^*e`QVD~S&U7(8_NJ2=VU2*^mskKY-d"
        b"2bjEL6R;Uhq!RGP%zy>>#w`CNetsJf9baW^Kzh4Z%c$QwJU&JJERg<sUYuu*;NoEi9ExUi)~~qK;_8gm(&O~P2IVTc=cYFQr"
        b"CIUxd288;4BQtT&C_3ZZAzUYzChH_SZ})&!Q;is@PgUwgF^s-ZKO-W9pVM!nX09AKz30=)6G=g{ficgiNwH8$vFTx)8PnU_b"
        b"n;yFnRAW<c)AO>d=eX(56FQ`a}q#Lh6j>H1xHX<N0BBm|Px>BV|MWZ#wm;a05$>29aimwxfiDZmetWPse#qPL0pvIS6%QpEP"
        b"q(sKT`+AF^P$~w>qGU_tbGJP9J(iJwP?gn;@5|SJ00V%43K!8Nf;$xqD-{%jvfe^3_c$K(IU1a4FGFGe8AeLn9_USY3%-(+0"
        b"@vX02Q<Ndl+aSQ;9+5Fkp23a7xhssi00e<BO%53xeR%)=2lhQ$03ndNyb5{>by7jM7ME(6RxK4FEyYkK!yVuA{9%d&Lbfmnk"
        b"_6Z`cW+J29T$grFbieh$srSP^xn_yeelo;fG9hyqO>5?#mOd+imWUJAS|a1SG?-3?UCw4pwexF={tKN$qo2cLQ!x5=mr>Ll!"
        b"@~Ak;nFa?!LnXpkS?%R0OJ?nGjZ+L>X+Vv(RGgmDlf>9;px3@+_TMjQb7^Hnv?;(leQm)Dl3pVncAqo2aTRhkln1F+w`>==~"
        b"2rc>e()M(O-<rX(2%XHL{gp>`-qfj%8n!U&Dd$n?TC_MO;ua^J=^`I`u~yC9Rz0FhlI<xDWczJfkR!ghpoV6btB0XY1{k9=Y"
        b"jltp!)$dCY&&WwOm7ST@hG$4W;nxSlOez>{)p>}@L-i6uWJVkT9%@$zEOhUJUu5yEgC}1hHo9bi;IV{}stG5k7$T&Ncxk6_K"
        b"A`se+$Q7nifQVVv+I8^c&SP`lyzyiCropw_f`zKI1wkPtaFwvDJB&K>hN^7G!JMdcBHCv^^Gnyj=f@G10#F*E6+nJ{AV63S2"
        b"&KyLQ)w(^PY!SH9Czzjf?l9na!6#F(mL!*UFHfX7pBr{v9jj?COKxDeAoXRTTBtJj8ZD;IdCe_g|p%WkXwVT&S)@q@5s&^Z5"
        b"=zboN*q7u<kj(LY4CgjoAQWofn7E$yxN3qX*_v^h$`7s8nhcZ2|a40IcA|rW09iW+{96^rkddJM;7tbxG+$suhp8aOZs*LYa"
        b"gFS`l0TDJh$}#9vxWaRvHy8d(5?(~m?#-2o_5EXfRyjfT>kS=?1iOfznTdRE13IP4a3mjUc@DhKFJ$$)yP2e<;$i6gU154Dn"
        b"3PQ=jWd^&RxC`F1VIzuivldZ265SCdb0W6W3g}QPC(v+;6I2>(%=nMC^b`Pw*baryM2DnT%QkM*_gaM>ZHnn*UM@cJ`n(d@j"
        b"pd@UJj}N0x5eL?$fU9~0v;YC5SDKxKlj(_zY$QAI@1H)n0My4P)@|N&<<8lW3?QY_NGb?$7ow9*zj!SxF2}Z51(gZRe8_@pj"
        b"=Ln91>|O%!ZLdqb{EndKK<a?R&HEUIlg9m{nWaxo7T*X0%iHBih!yxK!+=?#R9TtDRDjpqADjq?N)AwLQ_quu2edMC3n!h&1"
        b"_Ab=>(8!W=V#)_|c=M5|u)vL}hJqX8X=9J9baK;QxQ{dePf}5p3U%SHvW&vn6XICP6>dEG?Y6udRZd4p^C50X;$jNlJnf(lb"
        b"o}8(jb18Hw&NRbG(K1W@0&>#FBowy_Bv2la<Sr@kQ=P*uo`&&vJ~2V|{^(nlXZ9Wqm%s*B@-kVytyRb6DURyp%+W5%{A3y1)"
        b"PftkymbKA9>piL0C3rPf1qf%YqWF0#Mr09%byEt>WV`tBFD0@Vfp(s@|;B4*84&}9t#CeoNO2CF&-+1c`Wf?Glgd`=#Ls#!q"
        b"!mZ9Qo#No<osCR#Luj>6S%wZ-28^YtAsyH|7N|@?h!{krL^5o>^<}RZ>LdUO1W259>?0Bc!sUXyAN_2H06IxbLdXSU-0GLPY"
        b")hmbn52Yb=Y7X&2HTugaDtnE<Rv)?L~n7V#2663NxN-`4ed^z7{f9^c(7eZWe=<g%#i~UW|b;9@zU?5p8B#DKZk7)BnZ~bpn"
        b"#k}rcF~5vUvB|Q(7=o<m|}Nvn|Bxm2Ca>mk9KevO`~#fdB}|26H`v7^u-ZA-OL=uE;EGs*C|=p;Kh7N9dT<EQqB)@FmpCCh5"
        b"PQQ33@Jca|a-YFU}>>wIN0ca@48#Nmm;$_A&)(S$dRMvmT#dH~X;hY>|%k2i#N4ZEtfa`i<hn~h#Cuu&>UMw><CLUiCv>T*>"
        b"%lphO#kU`c~xWEvjXmyo9D`rKeq1z@2%K&LJX?bI<D7g@Y12rcbkc7g92h12maaHyLIkrzWDyeh>IuB(t83PtnK$a=U=pt<D"
        b"!r+AGm$nAs3!!>TOdtUYY4q6X2?C*6E-aUy8{;gj?N}>IkPy0{8b%j@vJCg?3}K&{JIJ`XfYa#p84{Ha#TRBsFbhj^IN(sO-"
        b"EKC6Qp`_17D57nXxC#hIt#al7&QOX;iFmLLRQ*2)`w#4<1;}4BvRKy7{SbRa+Vo!?Wy;?=Qj?vhBI3_4}k7Tq&1v$mQsKyrh"
        b"3_W{0vAJjuAu6)GG}=FdH+Ib>!M@BfZwIaNvV~a?iUy`0j&gBnJ!oS|f8yVH%q{C7+>eJ#nbxc?1^_ie>vshbmI-;mTBYbA_"
        b"30n*JTnyzLYBJW(u9jMT2X=Jv5QnNvDX*;tEyO}D}7L+1yOTTjd_9V%>|Es{U;MD8B2X-A%sUtP2MkkQf;f1Mp@Nme$SF2D4"
        b"u>!yN|eO}BVQ)vKKh<=3yQV2G5j(zqcA1ek<gZ(UUn7f+<QpG41Y?*t+O50wPMBhF+*E!L$u!QZQi4ALh<1rGeGED||f$1$|"
        b"Q~`u)0G!(UKJ>A7er}P1i(&917=b|K0M1ahGm*2_t2T5(A5xlM9&VXR0XTZ%FaEMEdo_?2gQ+xNkh>6lS^}bC?#SmJIR4<VQ"
        b"rIR>gGEHQ00FXYn4iKs=vPkV>1+rLh-x`Ma0t^gF5)Eya0RA2(PfY-L|sVz(9!lnYAsn3m^av<-=#sFfjx%<SHGwTJ&dyE;w"
        b"k%_2<`DY>M;#dS8)i<P8J4ikdYyTprmEh?1*ca*X~2b@kJpUNvvvntR1}s$C)Y)0<q>XDgE%~LOn=fWKC;1stVN0>!Vo_kPH"
        b"WHhYXe!Lq{RlQjvo3!io9Cr<Y@DjcmW7zCnKa4U2<ImZ@AthUQRCU4g2Aqcf1DQVxd|DZlA8?Tl)tESnn$QXi;FaSP`d3gKW"
        b"fA%k>u-$y<>w0>Y<)0&W)<;i;InX){%uZRcFOtenM$&EjG<^R2E@b<OF^gIWfBmjavT(!APwN*Yj7$FN%!zRV5lG^4F46cCT"
        b"|NZCBg#A!HHZAp6Z3F5nIjG7u3Xyd9q4$6B$)}b8Ca0V?TgMwyCzqEOmz+bEaC`cje`rw3N;98$VG68Jv&;}|D6;o2*HaJT$"
        b";T#)I;)0eDWtM$_|BVa2C!}9{7F8u;R@F$hRc33v2hZCB&)*IRh9x<F+g!-|Ggjn{6T;SmJ@(N2~rRtlx^~teD_^Suhba$yG"
        b"u*;3T44AA<}5Des2v1ccu6cvxuP{LVF0#UcaMNl(o&bTtiY<rDOWUXP9Pzfl%JG(VVlusSKUd`G9g6T-JH$(W^F=lzF~9e`N"
        b"pOFFo|s5)i=#5b6S3NG`}OyYba8tQQ38p|j@af>_<sZ&G~dpT|o8gVDPxkVd7^G0@?rZ~MhSWn1*AwBhOEl}xIJl)r8;of}|"
        b"UPe1&juev%cqygJQM}GQCm;RcF%`<=gzfT=I1rSLF(NjngE^T1@OJ08M3>`<bLAq;C8847X+=72UW_4i{m)~C@k%%ivTBap8"
        b"e${is5<*xJ)ZLZx4F{w&hP3B3qGuK|icfs-gO5%A%R}$@@Xy{*)Z^!V5$;Is#^V3|IY1O7V-USVC`@;l+VR|5Z(2tx2;v+~7"
        b"~6xiQUW#z5eQ-1X8$93qGwrqXNU*^5mFGaM>f3WO~Y-X=oZ+fQst(BPNdcP%8jKk7@3<8S__|j_`&vzU-9!thd#ViKK!qHX)"
        b"bSm|NDkM136A+1+xwVTgQer?^v^D+qwpB69nhrlyTJbux^bFB4ZdcbC3w_N9CX%q5a21S%<pznC7iRts-Cqi0&S6!<odW8}i"
        b"u8Y|b%+)~DX}z_Hq*8fAwazxCboZOE4R<i9gVrj{}1F4EXr-gsFfuLCX;L4fEpiEFX=z$d{}8tu4LmP=<5lGIh!|2u>Z>sXR"
        b"*IpkIVM5THq(;k|g4;5@k{)U~M0P2<GCp`YpJ&&JSb|6WqF$!d<gFZtBZHtu*C13H~H&P^HA&JU<KJ!y~`hWi6N%{?~o|Cmw"
        b"oKF&>QgQLmh+auq4B(Ey0|!p$w&kvrjKQf?Efd$RD_6wuSSJ|5Qnrr$?PvBq-cE=Z2p=Q>5}Flg-f;u}?aL3UqS_?aIq=c1*"
        b"Z?6)t471kK}>B6Qjk<p{_1b&4}fF`iO$A61wfEeEhcQIdVcnkhuU`sdP{u>KJjE`ut4U=KlM@O5Y+)gUC3Y|6wI#EvVOvDm7"
        b"P@M{=fRSgAk)sk)}J<B`GAfZzIuX;xAsY4KT>2Kz{4Zi+MENwQ}zv*%lx9$sfAn`hR(Xe*1Ae{z(j}gcJLpoDYTQ8IHP29)9"
        b"6YCz)N*?K0Mj&;RW|%@LxwcuHmMsx5Xhk^~Z0{4P?}l1$wIm218-Yt%bkjt~9WUGL3HCqD6~pK9-Y2T?1Mxj0FsBq277cb73"
        b"?FbKk7S9tfEx0gVdK>90VJoS!${?Gz3nTw_s+FbLJ@j|i<NCZYUgu?=E`L>0>-t)yRuWX0J=?^^l!%w*ggeB!ML?zBeNR(Pk"
        b"GB^kU9OsV2WO|3=hM<A9u_e1pssa-E>HqrU&q9_;E}lUh*1q!ASVo`%0m9VWYqYGRKmL)i`QOf(B3t5tH!Q^X%$$^xQ)&8Fa"
        b"00k?cc8aGba1j*7JY^r9ZwuiN!auZb~J#=`R8A|hfJyD0+nnjx@6-wzHz)DfcwaDkOS#~q>m8i2X1`i(Wwu%sD1todw=L>-("
        b"j0`S16%2w&sSHJs$)J93<UaM$yx(*3{aXC4_B<gq&qXu(JDq=P$@eT#yc9CJqv1!R255mP=hmB!O*g7E8oY3)XPJG>`n+r)w"
        b"=b;bX7;;2%FgU<D=eH@tq+)Z_?>eg*#Z!BeKsRU*&}CflXK7y_Rke*E)yU6Ew_$N%hXP+}EZDo22qE@9x#uYJKKw1cQNE(1q"
        b"TWBSjIEOiHvpZpg12q1{@1y%%7D7oaTUIC=SQGJE-mSH|{5|*A4vG|^!Yj+lwTdn2gwr$|lzYSdWWM{dx=)Z*zQ6N`{l@~#&"
        b"gvqO3`hqJ%DuOTq1F3BO??3$u<w)4gs$Hd9ffY1(`enOWQV^nlmE*4f0ubgZhXsUR*|+bT_qP@nl9z2e)ekN5lKG{jv;ON}{"
        b"N%;OVudB)5@6#^FS&VZjW$8_Hf0v?{=0v(1}j(l?#NN2-EZDjkReuZCyDC?&L@v>-HDdH|L*0KO4lc8>h(*f7yOO^UR<iKO7"
        b"#-}+XiT^-@WIWYqmt%DFo4{lk&rV`g{BYTSVJ#w#?p=Wm&!4&o#qVhv!hL7vJCqKlJ09{@k5VD<|mWd{wglc9;(@5tV{~z}S"
        b"hN`ONgzJ-fDTnGv*85TXw!YUwY3=?RQm5V_DRAk4qFCE2J~D%~Y6zcz{Oa9ki1I^X{fYwB!z=$WwevAwvg@m){+?3*Hi8w8="
        b"kPV^3;K0G=$xNg(T<mUAgV?Zhs5(0Xa&LW@v)&C+-Kq-JLv5>t>1CJ*c7||<c(S~wy1E$-O9zy`~_8DsNCGUUETYvR~;3Dew"
        b"S3?Yvqe8-oKI=o1Gb1Bo6QiSJ!xNLuMstwvA^{TJ230sI=hO%P@!bm<iBOiwsKXS{XN2<ohZnLuImrru9nXH|fD&nViR!TJ4"
        b"c#%Yc^B_1z)l3H<w5jIvP!yRV`#&gv5BeC(ebt8gY{aiPIXGjMg&BkRmsX>-+%o3y^xn!><N+MdWZP=zr6X)|LIiHEQ<gI_y"
        b"6FY|I5oFe}jbWP&Naesa6P*AjFVtI}w5;R#HH~37|f@e%rQ7w#`gV)FaiYw2cr*7Tu!KT?XTj!-0?f@B2>@LNY-1LS#QXa;s"
        b"w};SaucxtZNPa!H~X{M2vI*wkU<FaPl4CG8fp3lw}&RvIOV0+?8T$*%32*3XVcz-1x{1RzU*0NfvjWGm#9`#<@<j~|50pWGZ"
        b"8bBm+L-@B`Q?C<{SZ*OmTc<-;0wHHSQkNtUI&s9-y<<6CoQ~=XEuD$+>brTt>C~XA^iJk^lz<^08MmY26hu-&@IfzQ;i&QGN"
        b"|IWXiy6@3VpIn==Pkc35yC|M{&pV-GZN-9IFNFf~o!8%T-Ih^km&xiz2tZhts{|OpmQj!bKyl=W`@eY4zS9t8oAYXiQES0lP"
        b"#T}z2fFnS?%(|3-<-=@f&cjrDqDg&Q(@5IdIcv2uYb|4J12wN35jG30tI(TfK_2BsH?hD6bnxuKk&rfy+@Zokz~#>*^(5JWW"
        b"WGc?iIip6uY**x4uAZ%ldO-S2!x7f+AiQVhMX*_wp;6ZWjc)C1)9ZI~hnt0y!0(4(=??9XoMi{`k>T^CwPqT0qEfvN`9lsh}"
        b"&sAqXPiL~;oNLIQ9gBnt=>T{j9~n0S!_jJ)KHcTCeN4TP8rSU53vW_e-Z$f5aG8B)2_E(swP?UaI4EG;dy%d)fFqNhTTZ3E^"
        b"4mAME4371N50jAQ3Tp*xau0j#E{Loij5n2TbF^BevXC8a<;FAYW%%5p-{(}S<gIUd~1jtYn3{`;~DGIQxF3gI$H7Z`EhCH(I"
        b"=bv=3Y-J6KxySC^f6v1w&rmI){^VZ96&KemdcEUP_d<h5Ksn8CyFV?T4D~v5_kQpT4;^d)1R;TNJjp76kV$gNj$p}(L)o{(j"
        b">t&^iEH29S(;n0pSk-(?|L8s86+I;PUy^;{RDv&${A95e2diOj9up6bEGr3;G_TbwomLgWX1-wnjM~<$uuG9nEFoKatrVPX8"
        b"4xQ=>;GB^(z5ICyc<XW_h0po9?{zP#5qBr^y!m=r3%85S+kVfWeTi^rZ(EA;Z2{5#I^uLXJD=8PXTOdlq64-4_HP_ji#=2xA"
        b"bnfanUucM>k{{P5ep@JAyM0~frQy8u>DI3R>N001zm0G$CUHUX~yK1m#lL!zOf7>f2ZC<KJE2T%<F0gp=-{oA$+<M@BbZ^uu"
        b"W3j_A=#J{}X?7FGy?=?PT|2O^v_bdFr%@6ed^8d7Zul*1IE8GwCtNYLPFY#aQzq$Ya`M~{2_kI0){%8AtU|-EYp?|mj`R^P4"
        b"&;5t@Pjr9S{XjpMe@^@K`L6$s>=phe{hzQ0@{jJ{`2Cyz;(yZrTl@d?NBdv@fBfI?x6m*0f9ikpKR&)dKk#~hdXWDB>@NO)_"
        b">=nQ<FEE_$Pe7VRQ#9x^Y`D}pJf~|_FJj<&i^g{56vF&{$*+f?JxE|j=xvfueg7q^a%HB?f>*X=Y9x3AO5$YKWn{!f1v+a|A"
        b"*@*{I3PC%Kz5(0sejczy0_4U-I9we@*}7|Lp&N`K|4L>p%Q{;J?hjt$)M*`TOPmcmMzY|GocZpSC~wz0iMF{`l4qCkRa5z2>"
        b"!jq#uu#7|6==5<Y7JFap){@h_^k+Q6V_0x-vRDWoue#xE`MUmHBf=vub*q{)(G$ueNI@UTZ)g_Q`6hT$nEeQBAQOAn_%vt9q"
        b")V2jDQGofyq3&gKJ(U9lJ^KVzn|6+eL;vERrgAIW`NEuQk{5<z|<3G!RYmL|`az3b)vcOKMT&C=5YkgC<RPkZMW35wcVqCSq"
        b"W`xf?CR!-11YZTh0rr9@7}sfiS8)-Lru$0v;5j$^^CNAY_YH5w`Bkg<c_L5#%CT-0089H$Y-NY=0FcZnjQUS|#hC+d9WahBn"
        b"yg>Tn026cwys=hx(T!VyD8Yqm&rp*{=K$5!hJ#7={J>;@gVsRQb_%3H%6z>*!n3*rt)2QJ-Hj-l^2<7G;8}am>x+FV2Mm1>P"
        b"9=Qg}tgj_0EI^BuG9b-!03TSbuZCsO;=a7wvQu*6Flg-V1>XZ)CY8i(8c|DOewyr_Cseo8qh1r!;A7cA0OM>BQ~%gEU6LvQi"
        b"C?jyK`SQmE!6j9r0}p{_zv#z)Fbm~Ud{Z-fb9QN}DXDRBeFWkP;U$3+R;Zm8)_fqeAV8TPI!pIIvT58}U|4sTzwb^kiMc+Im"
        b"sMs{}HO|?Gd^w_Q!F&_)H<qB!DYp0zZK9g8Jj@y}DZq83?;L$A;t3-EO3$SEdWakhyk*dKBQ@!EwSv>WpVv-dCes;Q1?w7O`"
        b"4j8u-ltHWTyiW56+^C62mJ4*r&ONSzq>y-vT^{px)28N=C+c_NiU05j4qPsw<Xek6)v~wh*3n?h6~a;T6tB#Ig)BQbx%fqL1"
        b"i14TPtYiZ!i+u63A>EFrZ>^_w=}pDwwlgpj&VBw!UU{+y8Dv8u)-;k+ni9oo1t`=)l7Ll#cCxrlHVV<69(((iK@*_8xj@j(q"
        b"_CPaxT)nUB3bpeB5&+(+#LSVvg;ve{O^tQ~xcRxN??&R7WOX*<w8>u~46Jo{)pR;l8kjw!qbFYxjnR`e9>?%9NY!Z|#sg78&"
        b"7VRMX~Q8<#oZFm%|rphr?)DZTbR=0f2vUX$I_r-)vZ>G1qX(-@;sFD*F`ORKKkg#1@nhEG=($bjFw?qFBfGvE4oovTT4BxC9"
        b"`Zglxu4nUdIkLV;p^$y(-JL)olNlN&rHVX3^<Mk>j+r0*R@6v5XOs|cK>lGJ2KoEb9CE@gX1St-z;zeMS5IbnN|DAWc?FvEM"
        b"oZtW2a+WV_!PX1CT2c}6ix#6Cu4e}sK$MXXW`?+!8i@ac>v{<-lf(ws=dR0YEaG{;#0!0<O6j%<&+M;w2Y#XP!GmW0msf%R("
        b"_xGda_;&g=TEU0q13zncn9DB0RHSj!)ppNw`;R-ezx7ba#JhCB2aMQ33r!K&vGJO{YRwxtmu48L?(I?(@zJo{t~X|EMMTAA}"
        b"06`{(S$QNqoj!Gk4tjOHTU(q_d*qtPml4BI2LyYv%*_GY-j5B%(Q#iF<x-7x^C<8}({4leNqAX+M;6Jf{&^)EuQBL1I^9h;;"
        b"D5(441qNoT{nRL-rTe#F%gGxDV>pGJA*myIzK6Vv_--BKp-XWMWJ3bbb*pr7ppOHZu5=+dFcMgd%I;#8>Loa>K%h}q?h63!c"
        b"?EWxb`P@B>yr2>AAX8axqZc{#c-ZSbvlaM0OLMtLQQY^&vYkzT>?ZPJ(PP+APLJn#F{lT~RCqQ4U`+|>~oXGnSbWUQL9lsjE"
        b"UvT(3-69|UN-rW$CjZ4#a-;3A-SF5R5*j{wZd-9MOb;uY)ooC2FXh|3?w|rI)!^q^754hS9?mA&$q;ShkFkGstH+U?2Vo{oy"
        b"g--)`<CPh=jbP8hx+yr@@p#m=`F3-&2*=7M%S3>#Z<+-`<UIsoypNJ6oVid{Hyu6IBUsdizgr7%?sbmpc=6rxT;&mVKU5tg-"
        b"gMX3U`QPdT#oR3Oo>{afdy$aUOwQ!r6<(Gd6%}A3z`2`p3u)@g2|3^*5B)WkHkbAf+kt>Xd%C2Ykgbp!I2fCYY}AuZ8sTVXI"
        b"0f)(_EJ<MCgq3gLt3!>W~HT>okNbIs7gwdW6Pb8zZode!|#8|niFjxc<^OUXPk!P17P*T{cFW{qr{TWkD$@hevLgpZ0JXScG"
        b"ihr)InSa*rUWlG*PtUQaEtMi9scmhl%B>lPkQ9BpJS5Qm$JJ>SE7=M22a5ttMwNm3K>JI)Fn-rGzC7xUX;+5IR#ibG2cz~Fe"
        b"S5~)w>}E?UX^G-Y(g810Do^D0?$g2~A(-aIpE?j1EQ;rNj`l>h(%RIKku5p|s>1y?f!d9L$N&K#-*5lYkN@c^zyG4`4Fcl*&"
        b"&3#CYc;Oz+Wdet;=?1X!Q{h%cKB*od>Wdb%I1@x2>k+Z_cRCx10L}tnJs$?Y;d`?zBahnUwscg(zVj6=C`mCxTULZO*vDbu1"
        b"wYeUdwls%TYnCvi;oKHXlggU@3DTe`*SF89cwW<aisEk3DvR^9Ei$-^5!s(DzB>*<=KnnZHk~mA|oK;b7)NI^i6b@?^%`tLv"
        b"R~Tk+N=6xGnIptF%9C@O?i<14r?#6~L2V`o}d!MHIm4~QawCw#GD){&_#gqKkW!anEShJT6=Df&$oQ3Qq$dQ!`J!ge*9c~B7"
        b"P14e=0XCtNjhq}_2)LTgRdaEu6APf)TG<`WENdTY`I#pKr69#$SV6j2?Z=(at955=T3V^dw(9v4Px3`0|8YMgrU{<gu1%a<*"
        b";0r*^jL++^P|eq5A%CCZPeIgdPziKLe**oe7sb|@zoi%9Bzc@CsKu4=31-IzCyEd!4*m6}x%2H(5oQ!aZg(`*9r)vF2;l%Ls"
        b"vcMA0)ZBkfK0}?_Oogq0|iwSfC$bcrh<w+P^yZ`O64M{Y1{5e;@Y-QU>O7mv{@2=A2oYXkRzgNt0a~8FK`>uPW}v<<1TkQNT"
        b"1uX;D&tN8xE$vQ$6>m;vW@#>yL(4GUpxE&v!sLUU7~s{#NtX?8<v9Wu5@F;44=A0&gUMbVtDh0d*Nav4ZeU2BqC(7U!g4wpK"
        b"g8aHrLj=r;R9oTjC@UOJH!2GUtL#EASs5mXYRD?vA6>9S!a-(DX-S=qcwfPE?OKWyY{!G9S4BwsmVJ%!OjbUHFx7TlnXZefH"
        b"Z%$>J6MR`rAU~|GM#VY(s44EA4T9I^C&Mln_JxFnJ6D6Wy9b<GRx_|!Zi2Gx^y#iH!#l@T>cjeiHVJ?I6=V1OD{b@Wkv{b&g"
        b"0j~7QJ9Nw>VVb$r?Y$OrmZG9RF0f=&bf&$k|0bXM&EzrF<Da|yGM{1z7kye|P$g8=95o|wPx%=RdxYV5^9@qxv-TG_ZY)}+)"
        b"v)dO?~kOUrx7v|0KN_wUeRIeK^&^-uM)@C%$;y*DU3y~2j|~CJ8K*;+x`7rMP76UIr?5KQsbZ{ICWqFVap6Vnw}tQH$p-Rl7"
        b"&rnba@V<GCig`2<1<B^`;0zij-ml25!Gt_`**G(W_%Dc!r9k_9i_*<x}e%9%<}ZYgTIa;kVEw)w@j=?6`Gpx*B-9ajNZC!0F"
        b"k8Xr$Pq?O{gvt3?h_1Xsqb{^&n9?}m9sQ`3b~#qKI623aVxnP1C3PCWpl{7o*f<c#Ln%1UR<adI9g(ll6Cn<lI?X1-@R_)_6"
        b"lAt|wz<_#SI2N2p_smWaHV{i-JAE6r>Kl%1GTo>gbP>ov(gg!vR4~JH2cjM|mI7Vh7EaE^ia@njc6UO3MPMDZne7xV6fJx`#"
        b"cM7MUcU4yedDp7K7g^t(!IF@ou~%+?Dc#@W51I`luM$k@tzA~dTq9{8fpM#~(5x3(M~qWtNV0nWYd%eE7>RqTN~+BAuVFA4>"
        b"v}9PaGm4&3VQV1XcS+e5-7DlC{gsq?LuEEAh)_Aip|b4Ah#oe+%DLqUSH5GOnSV|W}5o=l@t%<V^$V<y+H#{MYkYa4X>3o97"
        b"V+Oim_UskYHwjuV2q3CbP28cEn}r*Xp9NAzvyZbhH)YDdWr8ajq9^F(pH4iToCZN>I6yf&j(#q|Ubl`58X!l5tuwM|BH2Sl)"
        b"NqnHg}9=S<iRXU<rQ@2HnJORpDCVpeM|{e)Er4#7yDqo))SWkcd+CA@TPEdE6LIcZT^b3hhN5Dc=a1XyB%TvNh44B|FTT_F%"
        b"Ux!YEaM^n@^T{Qr=Mg`sMKBvI8mhbmSL_$W;m<K#AFFNTHR9e>Y-cVc-JJpSJ2)(l4nnB~FbJZ*dH)3&vDI=%@%lWgV1E@dS"
        b"50{hyEz!9?tT~*Q5z~9$SK>9Y4<E@ytrt!Z=UMttdg)`t#%(wr35`p&g*+nu(;9T;x<xlndoE2Nm1$K9o%W?7T|cP*0!t{Oi"
        b"kl>?RJO3u;)e(LfeOO5#}pYXZnU0e@Mtk>OFPT{;CMoIS8sR=g3b?@kImD{@Ompz4Yaen*9`vaiC$FvlVBj>^HhG%7V1#b(E"
        b"l7>7AnBJmj_{1Yzud=6lA4k!gz&_by46l<O2it9TG|Av#SUC_wobts4bikupuntIPi_OPDv|%krp*#_5cM4yl_pqs1w+VpF}"
        b"Y?vpEOlSZfKyP#a4;R!65rV&U7n>H~N*Er@?BVcaD%pbHZ~{MLbnfa~3VRPj-{A94dK<T@-7F&+Ra8(n`@*8(K3q6)4KrAD!"
        b"iy8Snpovtf3+XlPf)1GAs$V<4IYG|2i?U0rCeGht0AwKZ!Q}dM%9P~`pfmCo<5=w4ct1%<BPsKuUR%NMz6$2jK&;=84p6;G+"
        b"#tX-&uDCChIf%Ar%|n>NV-Pl0$&*AGW6%KwdX$gjEJ<@TR+J@#QcA_TqxfN|s@)aT4C1^AtwrYyMU^FRe^56hi~|v}`vra;T"
        b"c#q}zL}6uUr?$G2X7mVD$bbZZ2axf5%&ZfOhB^0vEE&$F<d!lR7=Wri8(cx4YT#fTF-^4chO%m9W1eIhQbR`#Lzc@XlzBT!^"
        b"2WfRfW`S@=-6HQ{n#K;XhLJZN=D`30;LNbM52HzY(UUUB>#n#9@NNAcy<TK1Ox%%0lleS$}3tNnjbLfS35^M%C0fI0=7L&mn"
        b"Uk%-zLc0g@I|<G1j{ErpvmLP4g;cYM%;-9GAo&-A}>&t@|{-*R`&H>gbpqZ+}I_$YN{q0r%)sBBf8(oxG<MZ+jd8{sdt!(E)"
        b"35vW&}poSj3n^{24=E}0O>^jk#6du|kyetHtt1|v0Hqr{S7k;K4s^2Rn#uR06?Ynvhdc}2Ru0_B|Xbh=aZ9L=ExqTbO<3hY8"
        b"!l+pBFBRC$;sF<i>u63iM4_C?DTa>dBMuGuwi77n<Q@s`aXw|Q9ERp-2IdsG_TCk7ON^6$w2YuSw<V`w@)JEQTLSyLxaM_Q9"
        b"GRdwI<BA7NS<(M1k+0Qnliyf;(!pY9+XO5v@`z4r`Y!#J~^>XvORxqSLo@3Q=-N0=M63dK&QwdDEd%^G8^Ud6{rmt1M>Cx3`"
        b"R-HR8PQfrmh}2;Gm!YVUlJr7^y$$l)a;^d&c3JGK=JLEt$I7PhYVzzje`ywPaxL@?eB9E)l5N_;~UH7irZ+hrC-u#QgKPp@e"
        b"=C(n=J#ROXdcHtl&h-=5U@YBH3~chu_43D(X>U~&I1nElaIQB2kMV^Snv0U?+O?(W>$X&*MZ5zYty0pIAW55zhXC@;;oU8(N"
        b"|_x@@``z^$tHhX(^;6DbB_yRBWD{86A5|bWFCu|~e4ew<*>PzgvitmON(j_*UP&+1)3hccwk1{SAnR8zLdb;iK$D^I1!g0PE"
        b"d*Y#{CUKR5{#0-<<2{mn$hD?C!ZKTM!4aCx+hB5uK7lOyh9Xo)=U6`Ek;+swbfx@I_!G)KIxV97-0l7!8{!5*@Q}5;i2N*M$"
        b"TEb;d}GJhrgPWnzLwWz*__-lRu=vCA=7{fyx&STrMOm|Ay44YYh4E75`^8EXmGcln<33|7#$G%tYjD5g1%_2M+c=98cfe-dN"
        b"E-=fars_;)NA+qLLCAW8D9wk6+4Fkx9u8nFYlj?2S9N04<Wu=10GrwS#1qZ8L!^DCHcg#_N0O!h<I=_&b$Nc1M|~%kDR1uY&"
        b"^w?MbI)z@Iz6-0>_V`|8@l8h{cpeIqK$ZC;H{f;P}x4%v2Y?2$jwUURu?H(+2+7?OGnSu-(_s<D@(<4vq3h%g!*nE(UbY0@4"
        b";;+SB^Uw$0oh11^WLE3Wr+PVJUIS`pPuhX07c)oY84!pT~WaN19I}MhsBFL(7x{?ZUIhuammNFN|{O<OamS0+8VEN8xuBYc2"
        b"gjXWG{drR|<%xQ~cenf^uZ#5%`f?n|H&gw!L*(d}*#VgBQtBW8lw_7(V1M_yC!yymH2-2of+9e9or-Nr?m_`TWi#wuzyq?oy"
        b"H#u8ss%g9m?uJ;?3>!(TMIqGBcBzw{U(D;q%+%E;-bE90=c<o5dLzBi!6WWNdF38zhg#=DDZX024}=gLKeY8Re~-nsp3dx?H"
        b"}0&A|&<0EMW;6BY}9sAg)}%eLkZ<{JJl!6B~>BjU1M5c^jN%%WI>t&(!Q7d^VK#)JfQYsC7tri1SfaxyIrD!Z`u74JT?_`b5"
        b"w%bFt44*=+N>=}it$7K6m{#1s5~9}2}BldTI$^$qlVKw&vugBygl9f#@~gE*Xh7OHJn`YzrXGP-I#ZxZu^*lotvNR-)R-lwT"
        b"!wWAaadrfd!sIo?AYCF}9amCz{+#l_h|22W_5h4G$L*|t8yZ+E%J=Sdo|0~bwf}RaO(+)k-jM<^f+$t1_sF-X<?s7qR5T*Bw"
        b"U2TFC{c(!yr~X<CY+Ip6ow(1Y*z?g9k*7Uu`Lhm=)qD3dVDs2~)t_Kn|Fa_3;Yv9*H;ndK0-1ILbXE6<EHLxG<DKf=@Egf2X"
        b"WwWK3tuFe<!3}=pTXn=1QV31w7)3*9&^<;JMzLrnkMmTdLNBHqby4u60#`~u)};H99BD@?a)?z_y|p;yY)Agq9KA)QQy8m-b"
        b"!-jS&Zfm^3BO9gA<clODI0=HuSK#@WD$M^fZid^5SDD{5zaJ9`gsndV{q1Pt{|EG}v*t!ZUe6IXzy~+_2u(o8!m5c6MqgA@u"
        b"Z8o!PCo%NXBQP&uA6V#yq{k```v+!>D|nWbhG>K2)G1f-C1`}TAn7<5<?M>@F<#8MLD)7Ij;x1);#L>_LHNwY(Hz0&-jq6pF"
        b"Xv^>DGVUJCS5+yzF@U!@Z1C%bUqslJGB0=YzqawC>c5z^})KEOcTN=nw{eVyO#_iYD^7`oleSBFcg>H<!&v0#^u1<JO{T}6j"
        b"vJ3C+S4QdJMOfR;Xy?n~S29UK_^rPX|Lpmehno^(oMR(RSGI-T!vEa76rv7(p{lvD356%A5qjA4#Ru}XPvm(#g;~KZ)6Sc1i"
        b"O1!SEC8V2g@<~@2-9|Yi15-g0(~09xEg@3hgDkEE|&Ucs7HRUGu^BP#sd#bFn?_YsCPBexjltEak%`NCO883Rb+M21(6ZQP("
        b"fq=FbS}?T;B}FEvzRVCZllZvf6Olf1}maeakJuQ0EvOY(r9|%YS<aGJ5uZGOXibVjOwtbDePEv#1T23dloO+*DspbgKUgZnm"
        b"-tzg<_b%w~u6e2>`r7}3ebRVtj2Zy)*nG4umH0lau<c6UHLPvPmDhyTUV_S>7;Jv>|1bI{^&4ng(eOKY!QEqLECwH_WZPm)*"
        b"y8~^h^%KBwetc0um09UbTZN!>48aCe(j&7Hp*-CNw_#PTsg+H<h-fdT!c2`BlHh4Si3t0>XVH0tu*~C<Mx0s-#EqhgnPD)cf"
        b"XjebTy4$++bhAJCL>pQ*mhhe8?L;ut3xZ^TLi6I_8E8On%Fy9Q?S(n?W=#OSyzgtCQaow5p%u-<$x}o@1}x~qq}N);p%84<7"
        b"{7O9dn<+eL6t)Nj8urS!1-w5r8)qN^x8~#*$dKkZl-P-K|7|9^OD%QpbS#9wX`eHFUlK*1DvM!VnPR_Z#u01mq2iY#lJ>%!c"
        b"@t&r*;C~)f-B11oS?gIfJgo)-jk&@8;2h(e(?=Y_T^Ito*osp0Fx~jBGJ627E-xUJg<LW{dwH)Fo=aRVSpd8KZ_pnH0fo((0"
        b"S+LQ%$tw-cZ!Nr}01ml{!utzt6X4wB+|)d!)sW6Ecwx?%o#A-x0S&!WeKsthS<1J^(1r@!Hcet!2A6I+%V!PJko<Vt7-xFFH"
        b"O0vn*vcvw%n*dE|$#52sXfW+TV5`F34gk6pfq8AhV$6k~n8+~>U^j&t%<o>#uGhLQ%=)piM#rM^j%rXlhfg4$Gc$^KEHtUN?"
        b"%HxSb!!QOpYnbv?l7pCq8)oak_gAToH9Mi3CV%@Y%maV?8;<p93f>!ddvyriRHGdgHq44Z1jm)p?h-(VbVTo;ct)e0$~+o@d"
        b"WZ2K5t;X|7onX1ZvV)Vf0utNkQqLCISdnOjVD~(Q73MZeO;C>L5+7ij4D_~rl)wbmvY>lALzp$7k7c?f1u=~E{CVW*E?M^i4"
        b"AT9^u^t1xNjaYFBN?k1aW+W@n(3z=6R9r-qzT9rkM0P?ntWcB6X$Tn~h^7MifMVZJMYbF=Y=zS{Pl0H-f$N!$2J66L~~QAYR"
        b"+3L_zkc2T`~_m3^BK2jhhcB_dzf0jhFfT4mSy6n}K35D_(FVt;CII7vdPf7sw+l=n||_gz9zf^S=ND}FAZFSMuts~EZ^mCEQ"
        b"l@M(EfXxGYStC?uk?Qt>>_=Y%Q03tPzH<cKTN~!$^i;r_9rK#Mm;Z8Fz&?ojnnc_L+6NtkU2vKh&&i=<~;cn(1Q`y<x*nh?>"
        b"u^;rhTJcyER__I2!MNWC<g^%5odHqH>f!IuOh$<=^MVSHd5$4dPJ3D#fW-&~3G40sDq8l`ZctG(KrC4sQuxc|0UA&a-}U0&a"
        b"r$9!b-RJ=TZ+NwJS&wbY``8E&|>N<9C`Le`prv<Z??AB(EL2WNE~TnxlnMV33-N(>Xmww52h=4Jw=Z8Cm6v;#-+!!DxZGTnz"
        b"u%4%0Bb1uO@Mxf%SBl<aNNBLF9!z*(X2MQnax!^_r*VYn)4N--jK7<!L?sEtekNMs!ZqEf(+=op|KOnSkRah)s94j}xZ}&&x"
        b"Pq)oxpxv8}Qv+$j*iFW58so9b}#7)(C9f{nQ0e3w`7*cdN=qc(r)jY{NObz-X+-o*L><$o;(((~t;jtJ_qRcNgZQVfIx1DeG"
        b"F=D=&;VFapv;#-qvf#MEiBv}ShK?k0#a0`-pZ1MX`+JR3s8{d_GIs&=k*|1?3oKQ7+x{4vCl>9xRWV1Qc&+t#)cx7&^DE-R{"
        b"?5k@Ec;bZ)ewMs7j?+K8#Tktc{Lql#8~ME*rp~Uv5^b>d#+pS!_6ywM@n^J_FE!yt5mhyOF-zwxArE8d>!<CcgM@ZLOn6wpd"
        b"^V83+_)3h8dm=OzOBv=bed&zCF$W-Kg`gM|A|*r9{OS#Kj7;i_0xEtsnP-t#oJ!+uQ4?@@+EO}Mqv<9D{pKyP2=J`*clV4gw"
        b"@I3=$UT*mY_JiNRGh+aVvX*phu^=^Qh_AT@YD`{sBw(OF5N)IYj}YqEoCFfoO?{2^VZ!X?=I4EfBu-`G+bajse&u;Q!o<JHc"
        b"kB3rN#^?jo*2zYnK1(nhC-N*(VSiWI6ahm~(q(62n>x2oY^UJTzn<%swMbw!znYzNn%y_Q$v*{TVqUq!RIRa0ukVsaX9tmHk"
        b"@VTcWnj5>?-{Nj@#<2OWitL7e(EAe~0GW;TVpnga*J209x%_taJGQJG2?SK&nv1S3ITIG_5BOm<4OGlg@%M!fWCoii(y0t>j"
        b"XzpN`!@pEAChM2Uzj2m5l-HQ(WP7rlnV?5Qn?$rKyCCSz(TKQFkb{#i5>^+kr}em$Z^s1(wsq8*Rq(eGf1yV9ttZz9>L<A}w"
        b"_L8`-(*L4c%JBvuyaK?Oo4@&-+KP90EU1;Kt{WHe)CNDCy)bjpi)bc80mz-C1s7I(qF#!e^qoRHgDk1Oxg7)>3hK6Ah;rWT;"
        b"HL{APt&exm)!EF=Po7hNOg9a?Zx>Pd5f@4gFtl@qKN^k@;|G@LR(>fJIrLb&$1wu7}HBRR{6g&dTALs*4@R2|aRr&fD8Emz3"
        b"P%B99b{2@TXhz*XSJ9ca`+Pal~n8ZN58OmvNpIye#GD5yh6^FUaSfITd$OH6kQiOkS$Ux>163h`z2iK}T*31t-rh%*Hh*7=R"
        b"w$Mee;`nFrLz60mL%RQFAV{u{)yqM%M8HU7LO9hvy!qS%PhR33e_Yh?SK|FwY!MA|#c<`WWzR@-9HK>fL6fG;rRq|{GLA_TN"
        b"#$hD50>0Lv)kD1}t{62j*TZXS2g$xhn{|e^;QU<79@Ki+p6<H)OU+iFG1M(BR4-2YNePKLIap?^K(|NK#8?A_jNiFW#IXFHV"
        b")m|ivfXX5-s<8^?en`!kky5d24bJIgeQ}_5j|y+BG6dNGf{IU@XVZsR6DtJyoC~GZnwg%96)+$XZTj?g&?wk$Y;3CG6axhsN"
        b"2dz!Z7FsNV+E{xejVJgSypv)7$)lL?rU5`UK6C*UBdA<M@&)>8_Ti7hG!zF9BZaNo!@+=d;vQLRDM{fF2%1URUh`<0zOTQx1"
        b"UstGmj5lgBNiC|Ur*2O+*-L4YpLdm+y1cqN+0C`Z;L${g?`L;Acgk^Sk)=6xdO7lSl?WTQz9Vz;v|+im8C0+anx-WCH}=wE-"
        b"+5cBO|zZAq-2(m^O^$OYGb-P^pc*=WD6Ak;BVGYmOIwc>v86Bg~7x=D7Hx=h+O#L{^NKy})wGA05=YkV}!2iU?iLfv@l#8Y*"
        b"5N&aZeJetxr=zNZldg8Gg+kj(vndTPd?(!DDcg)A=~ed??Q1?L7FlaC36IdVDf=f!?>no;j6m%71&Pw)^qAfDi0F!{(Mtevk"
        b"-Z*ahfzBeNksDunEG3$LrCy!`H}7pjhXuy`GTiYyIK*>ymbs`!YWEl^RbA@t~(|Fp3E9=2Tx$gSF>p6l07oL!z-}?2hJ6ZvM"
        b"ZhC167By)M=RyRijSQ6xa7S&$6C)r8VW4n5F$Qa;s~nnOLK#{<(~Bhk+b-(!JxGT8Pw9c-cY*h>T}+1Uq|xlLbG-B5VM;3lt"
        b"dAzYh3(!hz~|^^y!r(qbPug-NFs@b(1M@a%?Zo}G6{CzoO4rRT4Ogomy;01UFfoh1ubEFY-yY5qOH9B?bOU{v&<>p?S=>feB"
        b"bf9cp@ouYv#|6S+TXAlD+pOG+~awlW3PY}WALr@1z4puA!(d_n}jMya8hM-*?iYL5&H|-5=J?;W-BE(0cckwH@7#xslp`!J6"
        b"tTO{2T~1+&7oIGxZ?gJNG}FS%Js{ziqVbq_$R}r?c?DR#ktB0WU(aa8oO#$42MC^%SeZF~>ws4ASznof7~ys|ADf%v;TC*2t"
        b"=ur_{Z%L(INm(-e%*7wfcQ2n<|dJhQ!qqIFYVvfprRFdp#E*XhmWL51OWBh*oi8`Nxbd<|NUOrR`|rp%}x;Q2@pXr-Vi?CH!"
        b"aIG{BZaG+u!K({-zzz8`T<&^#Li4dpnKw?McnJs{i!*kPis~<<pkBT#h#wsIAGa&Sr<<DqFzK0F8k!x}wyFK0z;0$WXb4z-M"
        b"V8S5;ioD7ot8ah8ND%4bNM0z^mYxc8}1PEO{zow00Wfj3^cECI|Wt8*WN4QGx4ml~uJ8xx~?u7)Mq%O9~g_03Ik=zN#T`uT$"
        b"z^6O{?h?_e3ST?+@-zB9U90S$hSf|uuc>mef4g(p1{-HgUdbP!?o!#*b$)G3_25Mv0wC<uwo0}|emq)3TR&abJD;p(cN}EIE"
        b"z3WD{y?{C|*%MeYDM2NWD-TB|W*TIjsYonXK^izXX(h;PdD|u_TYi+J%Y6SazIyfoo=xg5K*GqT>b~^L^R*FSvUQm(p8TguO"
        b"CpCTzyvMu89hb`DzKp=yS0d<VWrjQvN+0Ozb$ly6d1=RUhuKW0Ts*Z(qUN)oohX$ytZ(X_Y%7DTXBr=4N(SO)vHXekmLC|(*"
        b"Nmkx4*e}sY^c6sH8K(bMK3chf<NJTtb$^Py5acDwN)P313rWRmKftmz;Xs)jnf&QY|-m$q8-i!f9#Ku)9*N{~tm*a_K!*1i$"
        b"gdk+L<D0Ra^pStSy?Ux$-jm(q0cae1vnYO{&K=S{Eo{ZRv=AXv_OYHS|p6QjLIfuA1oT^P5x`Iu_7X53oShi6{_MxO{y9J*M"
        b"SkgR3{CtM@{(0f0y^F=`z)9w<QA*8ERNN3kM8=?aspH324O+ny~v&;4ca-dr}(cG?_>kGe@RMGC(YN(yB`j;Pa68Vn;YFSfW"
        b"zI<VXwLE7n)z5hPKHqb0AcFY0=7wPt=>O~mWnx6hTZ!2CigcO@=3;UDn*#jX*r8IP-+Fp_F%rhD{_Co+C4tc4JpF4)w1+n(-"
        b"scb|Cx!c)&>@VHI}udJ)a!jQ)GiYO+1ay|6lj)+H%MxPj^Kh~`+%{qA7iDCbN}YnJCwp&ysd<M=FN9MBN1Adv+66|O#+w>p@"
        b"sh!>K8TKYUls}xxo&ED><|UY!8wqsrBiP*i1AQPMq(NMBg+hqn@#@>~l!m4V6u$(>>+lpL&TA{9ZY|)LP8cDCacg>2A7hu&H"
        b"nA3Ks9!O>j{Ng`Q~7T}+A2?DHK?5z!jzZO$V{e`*LPMjJ7jf$Z=9j(N+(ruhV&st&^hy!Db|V7rxPx!+x`reyZbWYdE2m+QZ"
        b">;R8{+<sQN;c_CUUF_rwULi*Nc*%~L5g5PEsw;jc65G;5UGkV=ODANw`D=5GaZ;`aLAh481Btv;x0TgD(CsqAy6DI6rnT2gw"
        b"ezonQht0>hFcv!0sSqC<HY=UG{xhi74Nr$1uc9xxmQk~mpFGeqnU<US+gdMH`eF(VvzmRJ4*ytFm_v8gpsH9)W8|I_VsPdqj"
        b"_)jJJJ^=w`2M+s?nE#6=Lo_&cP8!dHc{UZw03Y>NSxWXEiuh4qvpx3s#%#O@dsUs%jcaDcn?6SLp2Qcmh$kIpe>WoddV#I_+"
        b"k74MJJbcFuQzK6-L|wwHtQHEgk7K1lv8^ppJEy1umOo8E0=ySm5q$<BocS_DcG_Wy6&2XXWVJS2tLSlTFSHEzjRN_tbO~h(R"
        b"?7_<6Ol$ejKN%EUt=bte?iUgk73rEYG%?3J8dQ5KBq7b9##T`UBzuhoDoC9%1fqO0G!k|4PQ2=^xp){Uwh3?Z6V;>Rvgu&H}"
        b"pqv$6JI&BoH%a{e|!2j~%cxnBnRX*9RF~rZHHRof~)It-n_YKB082ruMNO}9c=pVF^csIm8YwRoV(;84-!x`fK2#jAaplX%`"
        b"H-m7-Ode8Ruen`!hF*AZHlW}28Cuc;Q6*EW`>N+zWH6#@KKKY45b&rxryJ!p!D?x&)Zcwx3E1qyLgVBZ6&eHRP@z7#8n;6z*"
        b"%zU@IDvz))v$Q0-%+8@&<^b*s!vV|q9}%|z*;Zc>x+1GM{P)>7ZkEA|HsLPnVdjBLrvbH%_?wAJDO(uU88sCw_8h1foAChq$"
        b"YV8>ZRZ&bOuP{x(@n@=`OT=`n^h-TrXY!S7UPSWVpu{1rZi+VaR`1adI{Pj|Y^Pr}#;9Bz2#53)&`#PHpjm^?wyHe~B4BxrX"
        b"fu6d+IL5;?LFVwX}pS_LzX^soqLa}00qdU-L=K_XhCZd&iVt0M8^_`UfKgtsg?ZOToJpf{t_`8`)HU-~3m?u(Ikj_K^SF(`^"
        b"^@1nS_xXegWSRowOG6ZVrpNr*I%5jSwv3GaVe{!JjX7Ea&cwJX)h=u?~5-Pspsl7d`s<U$c>(GWf_a{e6bzI2(K00LSmo6H2"
        b"MEW>c`aZVd%);Q{Sy_g+-)(Pwp2n3~*7J~UY)8|krw+>NI}X*bW?o>NQd$#T^WJmqRV{_m{o+Zlj>`?=<tQT%q=D;~DzG-iX"
        b"^Oju?oGq}$riwz>72Ewp<(+vj2?gfYcrU|@tHILGq+`_Pu{SW9~}ff3@2|k69j#8!Y9$R#{;wqOH?Hf%;=>jg(`DVATXBgU!"
        b"T0I^g8P%&Q(J5hQD<6rKwesax99)_R4=up!=8;r>)-?9_=>*8=g;rm?-W_b8@s|L#m)HJ|=$o-y}oy<y~ywaJjCnxqZc7Rjt"
        b"&H^;Hr}NHV*FJ^c2)@K8Ydo!I@2h)-qXNi`>ine;jxT&KKp-c_ddBzC?&RqLIhrf=7cIkMK!1xQoNmIw$kK2_YB126HZm!M4"
        b"SWe<m|{;Y>i8F0!`F7|cK`E9QeDKSg>yeWfkT@o8Q&g-{LjDN@GbCk}TpXA$BjHl=uZ2YJ#U4NC0zK8lReAf{Zq-xtS0N{%e"
        b"#t2wXQFj>rS)0a9kMNnQZiJ!&2ax7W`3aH{_?uw!+d?%9KmBEWEJ>5zrcMx0oq4%ZsasD$hhJYwO=*pAo^tRqvf8C#Ngf|wh"
        b"`v@*_zZ$DLR?D@6~8P3H$jWP`q8FxfIe7BOc@xVjhsf}Z;)B{gq8xAXp{=V<_!HyiaA<f9?$ZPAHUD`(hwfb4ct6F-!Fi>!x"
        b";9hfh9SyVDN&ZTQ}RB$+Aa-QC0z_Zw#>5=ats$F!ixhhq;Nr!tgQ(BCZUGA=bIFcZig5eVtBW6CAe|{u04_%()#9;e7lhFmW"
        b"16NZ~eTO1C<AX-we<JxOs$LcRE0h0z*S<8*gD@{<m(NM2#tG^ghqTz6^z(!OGt!pX{s4%N#*PvLmmZA!nw%w6p^LH=e=-T@Q"
        b"7ps~C(!39@q(Ykgo38Crejt}<br!HIwmN789P~I?)v|s_z*bzQgdO#j;)^kLm-7ATrYYZfL6;O9mKeV}t(pIEJ-NEme9%RS3"
        b"`HIkGLn5+n!C2`#`4QvbTnqhrQ9HwQRh>4_T8xiuA0VUMM%KJJIv@kM>YrUEtqIt+9!k8H1gJ*s3UYqK0Oj#IBy@2}!^w4+Q"
        b"8s=fNRPy5eTsVlAS!i3FO|b+_{AUaQmI#44N8Y!{O?3#17Zd1>f)$_OE60R5y$*ZYsJD@WbELM3y5N`#y6z(1N+nAW(@1iH#"
        b"=idqiVP;pP;mw@ExTN2;vsCxxDAqb8iXibs68zBlvLReXEqoLgj122d2lHE`YVdUHtK+3YLQ2X%iabvUPcWVEPZ#$Chu+9b5"
        b"1A3`PFDlx{Lhw04*Og-Zxon(j~cGuESZN2B{7X34=LM>gdwQXgCVpCgt%;)vdww-Xik>~$7Fvy@Hn<(z|~wk-}Q6Z&0Xk8Ba"
        b"m>SOKA0}jzhb8vOk#~<7^@qo}xR|loYHLVyf6&|rdJ{U@AZNY$QrlGWCZLl3SImgV1-}p4UAaCCVxz+wT0!PY^E(0G{$Wt{7"
        b"lfNcVtjhB1>;Y2&#7mbCGm8l`P7WFah?Y$%D(O>uCJKkcI>}I!qDzGxGbR1mQi_l3YS1l;8q+*2zSLy%*!q4O!oFlz)c|aV@"
        b"(;$u%K|7_3HQ*?V48p-b^<<QKzNd>iRpJ_>V_s$1v`S^o#ZzRz$f=Tc!`eLKM{Ixor8OqhK=`>zgK%R!57mZM50Q<ty4;dT~"
        b"4FwQ`IMi-~_nV>1hIRt_lLDr7|*#%VKqKgFK<?E&nKuj7x1R#_g{i%Ii={7T}PS?0}gOHZ&a>uDm-F<`??sMaGa!^y+5gkXz"
        b"9M*#+A!d`XFo*z*4Qp59vGtn=mPL7MZG3-qj@WF+2Om{b#eWU$uLZ<liAF~EMc-oytW8xQ=3oh!F2?9_fE@nerg0Y6WXHPkt"
        b"QSiiZ{ENkat<C1PMr^t!;dmPd6YJlWdfm*ph<B8>AB#iNaB&^MPcY_q;4V^*AM{CW`mBB+TPkmpWQ{6yvLXUv16jQ>8DbZX;"
        b"?4^|`fT>rO);zrG1Vx9m<H&bILboef2+@1uz7}AFt;9Le&695T?qb{FRxSm?RHZ=p*x1mIYlCmEgMg*T^fW8d8!Ls5q<-i`K"
        b"c&S_XI@n_zVJGeu|7aWHP{)C+OJwYDuejldHzav`vYi=yC?^BOFn;k|7|$|YbKOVHbZIsl2hV-Ff1^kAq^V3gE9g-Wyx9Siw"
        b"!@w12;b^?Nz^(XnAm0i|gNaQp;Dj$uzifmhLR0jd~nAp_88vmbexKW0{-d8iV1{@z2pI{zwSlxEl#kxL8EQNxwfw!>~)%_OP"
        b"72aGb2IQ>X`!WCgSl{BUM^A|T2L%eq=4&R^LK+7#{mOgYJ018g=9K0>>>*bMUB=U55So0J;zF^iy&o&9O+rb6#$4cMt<zR};"
        b"|J-TUrkCfT%7}LN1_00x(=mp|SKn!tT6EQelV^d-rx3vb5x}mA-h0tYiSbMMFHQPa~4UXb(>oYlilID{D4Nls&ma_GO?fc+?"
        b"Tg~Lu;s5M#acuRMd;RS>eo4hMC4n{iayn$vS(2LS0k;yX>a+!|rXqVNCo~Cc&e~70_{^lPLPtZkYk(QMK(yBqM79iZe%lCEO"
        b";Q%`KgRBLMV=1g@i|a)lVVD>UZnRYQp!$BRw6otSd4A<+Ms3}$8)guRvA^{^!aueCP(y?-0O1}qtI(1tN|-F$OvXNf}g3o_4"
        b"L$MKZf?2;jWSI8(4KgNpC)`M5C7yp}-(0kW5{1FuMbOGYeU3=!PfnHvYN_7QScOVhZPqXGX>~;+R<Z(}fKQdZQBf2t|AT-{l"
        b"+50eD(5^@GqKvy03wgJG8ES=vT)dJIkCq{Fb_>j$>%Q#N5#zMGye(d~JeKeYVz(7{G<+E;^_kxFk4Q@WM_pqvDNVtf8z8JN-"
        b"XH^D!hJbGZGLD4s~=T*orWKNvgdYVFGHsZYOZZ-n<MYl3r!cYAYu)WY;_37TGDX*@VC-rEa0BD04d{~9NR;#JQ3_#92;Vd`?"
        b"F>Rvlmmpc)d>mQbj6=q+gxF|CCE@ZTl8;jbUDpnfhU>1DAozV!x872<J=<onL`W&Dt-*;)d<O;UrQI{xH81KV&_}>>fjVoQ)"
        b"y1BxIQRRc5)(6rZ1%7H$@<CCLK4dIv`!4pXrLB+hX;__|Ae%2Tvu<WABeFu((Hgq6hb{G<L<CbT$?T>mOS0K#!pponDUNvNm"
        b"alL$WGJ%*7o|lu0w|}S&=tB1g7_&ZlU3HR<$KY(fv984t68T-to{dq*AKcTPi+<);CjW^KSK~&wePm0ClvKt-~X;M20x!UCs"
        b"HSZUU3KtSqWs1=ke&tIXXz3<lv{gNn8eS{}H(gzVPGuPz9ik%&2UXn#hmFZEp0KR=#JZD8E#!vGTR&AoVok<QC4#KPT?_33P"
        b"=V5zvQyiZFw5fae%`Vd1w4)uqK@SazMo@IJp@nv8T)vWxtzh}qY3aG&BT+m6mOR~}MF%a$<xOxk@B9DuFt=udsbc-M+js|B9"
        b"c~;y``sM?#<RyP`2P{ps*;N-~_34ochxvl?w>i&C0Fg}+z`cP=Qp=kiMnu4y(kUk8D;Y<LgsWInR1TGA9=C?1V_2_Wi<zCvC"
        b")d{6SdM4%z=u674A}X-y|@;TbPpWmY=4+gE~1@jk{Kd<!Ho|x64Rj}NYr7Hn8*+maBDhaG0gyGAQGIYyd*C{n#4S}J-C^-ec"
        b"0qu&`sHu@L2Z{GUH*;$qn_qG2cmW0#3)AT(XZJ2ia5coz1UU6|fGKE|TVud<h2}R*1E#sb%%c()C{M%>$?300UP`$5yQk6++"
        b"q6ms~u-#sTl98H;awm6=wkI?N}9zIoojPx7}(HK2%cKaIm|PH>9}xIc9J$jA7SQ*CPJ=4C0bC3TRFI`{`jo=g^)I1e8*<19^"
        b"|1`A-`w8k!R+Zvh9T&-Ny{Ixn^SSLD>-`~N;QD>#emo)NnoI`q+QoP)66sfxrTMrIeK4k$x%VpJr5_*b)ODMZ4<a=5@a<(xO"
        b"GMWfY?3h6hOwD8$L(k|v&6sBxFmq*>uh_*cny~c@2!d~S&k&*3Ld|oO_sT25jrH6oaCXLw(__{B{a<ti(GT#ct#rZfaWlK*5"
        b"Gi}H&*+h6tg*G}^{6sf(CYNMZ+=v&Om2<UehZo2qvi%!;F#=pL`abA9~qZ7S_U~g0+YSb<Bs6z#mnz+aNsh!2iKx^5|d)bXr"
        b"l6)!Uux($<e^l-<$PrxFa6;nzAN5Y{x={e%+1|6nyNHRyc}Gx;9@EzU1UT*(-3n2N9<aX$!r+r)Ud}+%WK!4@HuaPVc3<dGS"
        b"RFR<}X+&6R&b(z0qoz|yPS*Mj^#Kun&qWK4f;YoaoZcYa<(<OlMBCx?+NOB4EW0At%#d(EY4;PSvZc(DW1R4U|`fabCK>zb`"
        b"%7v&rjzlVRrPTPG+47xL1ss%<+A5^*4<=+Uv_Kc?lT%BNqJ=FS`)M5$Y7nQJ)f&deLjadI)=f+Sqv!M5txXnV*NSiq2H^))~"
        b"!LF5Lk`!;QB5MFVx-`HqVyvcC1Rkm05?IFhzlftd?IchKiUzEYZC$MfV_WedND-YLo^nUCh^tJcZ2$jUM*tM7$|Z>EC#wXHh"
        b"*E-heup2t_W`dPrwct}XhqU5dS6+J{G{q5ki}535KPKYdf-N)&9b3kXJ}X*!`_SEp1*!0jVffDyl;J`=3f^4vzKl=;+jn+*m"
        b"JHlsnQBiL^t1&=(9M}<5EY(lkQcDHJ80JzpJKQ8OSJ-2hf58)V$bm4p2A<zMOC2VsGzNoXWNOB)UyZsx>+Q=Q`E|;1A<pF73"
        b"uE*p=lP7A&N!i8PD;%7_E(-0#TtS;ygZi+<6o)4TsYo-D~n=qJ9psLDV_FP9M9fP+i=u|a90I&ZX<EZGM@qksxX!}hqG!Ppk"
        b"Kn|sY78<h<MX)6!gY}~eLJ2eE6KS&K>Lj7=BT=ffTuzNapWtLFt^-CTDMF!@w+$<hH$OBAjcnUS%3cmmWja(;+#iD%x9%pWs"
        b"&U`lX7*M2U4@?sTFQ}1f>9!FrjcJU^yQbt2!XcE_VqWgO?13*A_}xcN6^-*!i#x+1UmKigjI>p&Kz%H@E*d>XZXVyvYJ6be_"
        b"e-Rdgpm1WEW#j5MhJX)f#n1U_tgRlh|>XOjZEn^>nXA#JtDr$4Y3>yKLUSfkh>}Anp2-DjPrZ4+1RaIyc_ZhTCcjqK+U3OA`"
        b"kd-hJl_L$*z!^b%1!(TB1f6zB@lp$q?_-vA%-LI|G*76&r$p|859DvN0y0=Qau_?I;m$NqSnB<kFBkVSn;+Tzyy6ZAJ1&9*h"
        b"cCd!lt~a|+d_7N1-=;;Z5(WPXSQaeY6laJ6MUVJvfi000"
    ),
    "red_fly": (
        b"Qb|Te<bD7ES4BclR!}%t3IG5A5C8xGH30z4002QuP)JfX00061CnQMl|9ERer0x?C8%Yk^aPR-f|Iq5cU{Xp85&fTl7<vWPT"
        b"4Ur|OWJ&_8YAFky^J9~T1i%ozA+^tVh?f8hP^E<i4Q@X=Cv|kW@xAZNf8lz-_krRAdBuM6+2=Bf&@uOBD8J9Oxv5>J8nP~aA"
        b"Oh?xz=Nw0FHe~0wQixb9(*4>5c%1__FuyyQJe?V*8T6-<RkX=w?9L-Ipq$>UcsDP*t(kF7B4JFBAf(+#5nw>!bi(se*1O$V&"
        b"Tpo>Z;eQbeZdZk=H}P~m!r2Y4iDPU@LXb$d=p-kwsm{h$VjrVdR~bK7<S9A!%q4Fn)n6{`v$fnv^CwJ(x5t*%$QZMW1%neLk"
        b"{eSx;O-iSE*Ww|P=GEKLeaoZ8G4k<#{%HcfQ-9vf{sT)agakq13=41CzL{tIvT^bij&V)I~7(<f&Q8lWh0!adRLjofHZubC="
        b"VklB$3?u=3k^<>~A?aWs2w*tYzc&6XK}0AFfF{9iU|u1dUQOFfWr2v784fP)60{hQWROAkWGzz;Xg6F><D<>?3H^f2iX)H1`"
        b"*IdW<d8`C-;qhGV3YMGf*KK<seB0z3dr}Aci_$!>pUd(-w(j-B8jJb5e45aS+IT8FZpSO^w_qoYTLGqalh~P;gUHqF~xw&Qv"
        b"lE1^?mLUY(3|`e&UFj0RR90uW}Rr|K4u*=Q(5Xq-oNmsRgG+io>Gotjo*g?e6aG?|r$uyCUm`E$$Rrph8`f#${&CInVnKGcl"
        b"Hkm;l}?uMXrm9yBu~mNHGo0GTIafIKaNaip!Pn>Y3Kbk+t3yF1h1g51uhrzYoSrY7eWnzV-Ch}mc%+4li^*JaPdi6VlW%UX7"
        b"W0C`jaa)7jZ)7Gt9hle%~4tJK*kOToX5`eRqXN$AvPM<t>{KVNgAcSZzNYeTsob0P83Ml?O!6Okxm18IKbQKf?(19$243dZu"
        b"=-hJEb(d`4x~Z>3+vsS6L0~|rHPD*PpE>aStFK;!M6rccdT`a1fFLNZ?HNE1zyRcWAPFqux@ff|91WFSyRW$Pim~AeP{aZxg"
        b"fQ(52m}~Rv_g`=(&2sIe)Kq`(X6B3hFdb1pXp<l6>rG^=mK!?3=mQ*fX>m&ufKiorV8ZIRzMc3bxT{ZTFWLnltMi5*u&qRBh"
        b"@;vC3+_Ags*vCya9@LMgvf$BFfdESO8<!@7*)LwYP(;FhN4BtQNDP5ui4vtpPhyN*k~J-fu6&WG#Y%PJo?dY|F<KyM#P!I0*"
        b"qk#g!C_oMh|ny*J%BnnF<&3V;x;GNSz|T18v4n${Sp=+R&4ipd%fmCFwD|C=IHCvzG7k_)I^bJrc$kJKo#s36f^fLNmexs6!"
        b"S?Z9m?F;=sm*b}ve(*##bKUF^kxgAs(`mVa`!#DQv>;I)9qnUsl2^{T;%zsrGAHf??8VY1cA1pqlT7+VxdgU#*-89}wR-k|Y"
        b"vXqNqc5PoC>|i5HAR#0J`OyjCm7m+501-lwlU(_sPu$QC&8WayrVbCrRG<zV3<)$(x2RW0lFgsD^dS35v?CxSG+i0L?PGV0l"
        b"IIQqK@*wE!?85LJ&>h!=*?gS?;scZ07*{5_>>|9XK>vI@7ud2<hdlE1p=AMI|Mlv*)$JNi_tUL&j5c;(BeZYxPYO(pZ(MbMU"
        b"F(PShYNyj42?1ZK&)zrpNz?xr(|mwlPieR?ig0ClAVD?E3rf9`DGrpnzK}Rx4L+3uovISIWML>94-?H31ZK>v}i57sO`|ijn"
        b"F^zVF6u9Yy945bG*=VLK+FC`%`DXj4?a{smgZTfOlKwF=>N65tlOod}8%F8R>+-c|bb$G2a?i8%pzJQIOf$|&v`3}c<SfTWd"
        b"rZNE3T=SphdPBN&CFjTU5Cbz6!Ax4rNcYo^6&D8mlQASszlb6b-0IKZ9+$_{t#&O+h%d;ltMtjE+NWt{&=$Am4-fg8b6CBHG"
        b"1(uY<_?;hp-*$>j0cL<4%DlSQ%mkgt#h4rG&Bkv{;xy%QE($s+mO@S*mB1k~cI$XoMGC=;UanK;7T8DuK^biRz$fn*ON)#k5"
        b"SvFp1JJd#JQ%xH{!Qd=gqLJm5YXPXfKXQy)h5#4VOMV5a_)2;g@TcrdGRy^ub)7{In^7#=cAV;MeZQPs^!PZm<a08rma|h?d"
        b"$rUbacI##x$ZWS7KaOq%)OehIef#v-ir0Lq(bd(fj_*Z@)!?&3X%h3mE_G=WeJ{M*$G4l%+#Yg)3RBB2Nk{|GA4vle^u(8BM"
        b"0O(FzCegrYK%UjT<;P1U)ocVC{$A#%$tGlxltth*qPv-9Q;ePEod2m-NM*`3fvHv*i=zH-$CDk=~EK@u6ea~dWs_T4y?Z3Pq"
        b"&cMct$0D4AdW(dPGX9$L(a%1E9JR#Cn7o-@Hp8hL8b?>%v9wo7&EU!sk_Rfu>JoP_vdGg8tfuQze-Hsef0*H*)<_KbF_aZ7?"
        b"+#eGl&^dPO1i=83R^v7bj&zS+^TFFL?aXtBAl3o|a^Y0;=R|u8dTwRK_ME8)gdlQU5K!!iJJMFvb|eiD>DCe<R4<YkLGRQN5"
        b"*t8(SYx2z%J<)~d%P#+mOw1!t~t2nz=^!qi6Ph2JYHd6L=-xRVQj+zh~jupBq@k$Wq|~PJ5cB<A!8V>A0tEr$S&28Wwo(FVQ"
        b"%`-kB-%pMFrYRl3X=pYzyS@NT3H0FfJ<Zyu-Rm%+sBWAt*MR1<;<r76M4_o<)YG+9DxuCb$)@Spu+-oeYg61uIJARPOx#k8O"
        b"#zB-)GX2C@`r<LTsKgH8FdvuLGuKoXJIAAYO}*r9nbMS{5t-MCn2k_gO&=?c+p(2nhzT9yn#p(xmO{}0^Q(JX=_+KY8IWZvY"
        b"nwiJth^f3bKD%U5z%N2q#%V`N9)N4JILfT1Et_4Bdic?97Ty-NSE;@kapp4r4KKId`YQ!KRKwz<fciixbEqY9L@+%*EAX6IF"
        b"1Hq!BnAc0BbS8iu+!zHMmQHU%&6B$*x<<CtlKxtWksJCgGkRV6=1EeJL@8a~{IMUtwU#%P01}9emCe8wYn?f1khh=9HeFXL9"
        b"D>#bjMI3#{4T02ZBFh+G91}V<kZf=ygATUDHc03I)-}6A%<%QkDjk5S<>0lQC+O<zU=0Ec85j`0t7;=RmfJdCx{0C(u@FnlY"
        b"zAF(xcz{H`f-?;p=1?{;XjB)?ek&ytR2SDhbWY|Hl7o)NlBkfAQ_U%d&c{^Iy(Av~9;zU!>UfBmByQlFeiNizoBm?$6%8tH("
        b"{gSYLvbB#^U^+d>kPd=Ek2Bq@{M{PXWjpd=bldmsSaqgR<^=ig#i63O(y%|%ihJ|DjDz!Rm>fAr%1o9@|G>Ko`SH)^g=?|Xh"
        b"?&l3+cx^`bzK6SR|sv9o9bTe60P_qz_+(PCt3dtBtai<v}b9r|FjxHtH(Qp3Ib2$l-mE}B%_eu)MaAz(gfMogX-41cn$nk%+"
        b"`9BR^^Fw>IeIT`P5raW#EKYy(kB{H8cQG5<b<MDdITDDmWbHi(z&*eXH`asD6K)Yx7b=Ch=l<*~r%4G?o25JOCSx^A9mrGwV"
        b"ZObmFKg5W+5Xk9YUkdeQW7H)2w@x}X=!1qnCThrBIZakAm(8UydxP?<Js7jhn3?1j0=_Hk%xbO9};WOjeL&)OGB&>fGPT3pS"
        b">YxskU|JzxjYF6a`3tXm5;TC^--dD_E>!Hpr%I-1My3sX$NQ9Wb$QDLwzkzeX11)ojL_1#@apLPZ%B%iVu^Grq9>{(pM=K!%"
        b"ZIT2^Vm073?_E==#xjoX=fNZgkTxD7VZPRpnM+GS)~hj_h?hR!HJM#<^S@LN4&MZDvmeqx{~5>_j#jRDgt)~d{A63F}9sF2f"
        b"mQ1mQ$B`osN*bjVPuO)Er;V&<!zHoUAEo(Kc{BsO$-IF%+AXb*e$_5OGwJ|mT$+qlvA)KuZkQWQwky|hzJIl7ef1F(4P7g>#"
        b"K&z4nI&>SW6d0Yn?5W#t|EK?i|Hp4k1(NNIyE5;&>r$&}FOu5^U=XHMluAclF9c|%O;4oUo7TFgP9TKZ1MHu_DwEm?(t*lEX"
        b"LjWO{^&o7FPX~io><@O+SsDuGs>7TRiv-<3W)Z(b1_JzvF+Qg#j;pY#bb910|*HD<|~S~dJkW575`URyjboF$%pklvK*wfC{"
        b"_2Y0z$80fMMT}SgWD_fjqFvFgWyPso4k(8Sj^8KCrLZPXw0ftjH^5+)98@aek^2<P}tGx~3cf1W5UoQvUju`NU$^ht!EY`*9"
        b"S&1D|kXDkR4g+mrE@fB>aT&J=3rz^xyP0Wb($9zXq7RxZTqUMe?R$$j-_pt3Fa$mL|=b=oF@cL32gP@RivQ**j~JQor|h^<{"
        b"Gztd^4vf^7Fe&Pp;!&P<R3k*1YZGRXbkcWiX{SFAcwLCmrLPQi~)G>O7qbV2z3i3+9hwu@77qQvFT3)O8JN4OpfdGV1c2(_-"
        b"fK>EVwl8OuBJb>;3!&VR%<Z`0Ra8E$2RUgXH&vg&jcscYK9WENnDov+enub%WLhnK_UR&xkdIz6jq<Tw=WD+DmTIx|>D&3@F"
        b"U|l2+*6(va?uW~h|3DZrXjy_f}Q}R5Ob8^?tvuxO!72JJ#*>EF~Vh+oH(1`T1xge9yv=yy_W9?Jkxu`X^gtz!MNHDd7<nksO"
        b"TDt2L&M+*jz5=W~LoFMmA;FefYOel}nr5+q0<QD_%T5a^H!Qywvrr>A<`TA@7W-L#xZPQ56V~i+Zaapp$O2WdNGzz5t{o4Yj"
        b"__mD5S)YI)Cp{Qakjh5AtcjWfRD!tBsLeCG6^zjN{BwD9b1lF!AK8*bzxMv2V;XYGJn22P%pn{LhhwR@s9=0J2hcISt;lO_Z"
        b"I>MLAv!;aFmmw$ABa$@-hmR}j%mVM)`Io!re1o)b{H+CC<HXxd93gFK8P{a!ZoJ{`3z4j46ftYIVC4<@af4lR~ZXXUIZ~pr@"
        b"@zVaCzu4>?nf~HrhyZdse!%9HxEi~H$kkP65y)G!jz2qm&%&s?r?ZkY>y3rzg>(Hs{P^$Q)mdaFq&Y*MV&>of;gP|o9*wqn@"
        b"@=|zy}>QoL8Gn!CV7TLy(H^>`wO~<NPD*Qs9fpadF==9y1Hlg=dT+g_xG0xU^_|u*5CMvqZRYs?TuVq7f>FQyMo|jmZ3J{<c"
        b"Xx)c|Cvbxn~}KaQ{dD-4)v^F()7dAi$>d!t`RI4e4zTwK@%%cOtrwF{tQ<(pG~2ig?4Tv0~&*9q9=X2~sFJF1_jQOI<_>aU5"
        b"^%GVhH#Iqu*=*=&euJRZcUM`lGC$FklyiP=ces=P7w!yoQ$HiJN{XKprFddcT>aQ1YVxEFv2fLjbjsr2?wUSxyYrCfejZ__~"
        b"_)-1q58%4a@pC>@QA`s(Ta6`agtfEvs{@afej5aRGn?pDeh&9T}(nh_!i9cy7cf&mtIgW7$FqR|b^!y)w8A`A*0!Z@fmXO4X"
        b"g3dPHUL%|SwC)7B6<mme23$C)_|1nNfsz|~7btG}Dh8>IXbq4zhrQ&}$4MXv-2fb@Z@XMd&OY)Jhajb)zy<+Qde>H2%1@P#9"
        b"eB%I@+!<4g=N|s0T@R@8fct&_L1+rV}9p5radBs#`Ra{t$wsm1rFkc@GL-xSDRL`qFJL%d$++vg(QLb<8SYK>7{cJ!gow#Ur"
        b"1UViq+i~Q-9dgvDu;xz@zQFCEyJ}ZE%a*2*7fiRw+s4#>L}@UVi!Q2_TUpNyBMr0L!ZoxOh!RT;Y?)u3Ywkhdq-40S41516a"
        b"l_A%p;4m_B~+(EdZG7J(3m2F&F!yt|9l>SXaizs1;J80e%80oiWibFy#N?lyLmL?9>tH0Nf|zH{uzkuwtufKsAO`*kDIKeP&"
        b"o;g~9s_r91rxhaPMvNZ3Zv@o^|mfOf6K#2rUWc9|()Y<csXO5j&IKK!GLcorg70q2CFw?!Ioq~$PJJ5SY<~8VsJIBLP9(SR@"
        b"+GCOD#q#Xr^wjjs^30iwGjntEv`r)o2Jl8HAXv_FzCgg_!a`>uwaEKBdAbWvZUH_tH;WUEB55|ro6Wqrywq4;oS&LnXk_*In"
        b"Yn@$l?d6!mIWYV+MBgY7GRJZzyH)zNd!SG-$W3g(7R%EEAR;dIdtI}4lW*dh~dyr|IJT);$GQ_So4=cK#+_v6$og!Y1#)F(B"
        b"FRHrNjuu;VUiL$BSdvA^Erh_zDE<h3`B+Iej5fnxqIqh#&}gG_H5|m86)>&qadlu7CI^M@xo;t%GqTeV>7lVSa`XFsAZeo0;"
        b"#tHeC<K#w2mkjRt3N-@UbJrMpkn=_7|tQtbNluVkQ<vF-vu-W{WXFp&I6XYDMV;hUoJqL^DwLA-l~j0YD@+n#GiJNEBu!d+c"
        b"o?WT|h<d)YrAoJv7wphOjEb^XWGUvTC6r|mo`+B=e`RIqv9$CIPd&QqjZYg$p00i{2ezIp4NDF+RgSLL>sHzLgaTRvUNiQfy"
        b"E*;Dlrk9(#YIOhkO5di@O=AxpJ@KPk1?Jr!9|I??h`Eaw8$f6OZ|rxmitF;4+q<VvUd&+o`23L>S}S*bwENLhpSz0h&IWlre"
        b"D0zI$O}CI45WV^V^b@23n5?e){F@u*;P9^sl-x+C;rvHJo2~h`e*+b=?4JG3j=)06A5DN6Z=lEKkY8<8XrmBE`I!UkfD<Wr#"
        b"6tsvflb@e>nUPR0w+C<?sxA21Pe^1>~hN73m$CY%DBAIeb9L2*rSDjn&aBZ`!_?{UIMUzzg85WR%My?{xr+moz7*=L+#r#fo"
        b"0Icy3|WP+^(tP*2ng!rrx8i?-xuw`c;SJI*&7CZKot3agEsyQ4b+(;#C&_kwzi<TNLEC36uplNQz$x`m5kizjmPY1=5Ng=D-"
        b"2HV`t(2fV-|KT@6-x~$>MexgvTF4VDvq2C1}K41s|Zs2=*#n?e@G@#f!(mk5g2P$=zkAMJw^Xp&y58|yoML5Al%wO?JhnsB~"
        b"Y0H7mZGY#l_)!p{GFZ8JDM12a`e%RlV1svK68MzFTp(jA&$p2FJQ+O*VjiQUqI2%(WMgy9dJhP2ku391Q-cUpzWPs}|8_%Od"
        b"2hd4g6zthH?pVN3jrs)p>vWm=jXEbf^p%T`)*W=6;J=Gspi41f)?+L>m6+R1_+R8XKg_{5I`sHom<G<EO@UJ1WE@l-%{9yIQ"
        b"-w<D%EaHqn-H<&`WgbtpOfgc5mu|VyWw7jI!S=5TRJ>x~eC$qs`cFm6Prfv7)?&iw)=vSKSD3LtY_=QjE3$cb;1e2I;%Z4Mc"
        b"5MF?X}9a=E?`N-B~bqy~9s+>PY@v9sMX#~}>})F#%t&O7p5>Ln^Y7f)9_)m%FEm1C)eD}6cN{V_&f@QIlEF82h8b1|~G9PN!"
        b"V0X@NuO@W2^%IQD6=Oh34zdqcEv9Ly~g-zgVD(C<x<DzT^xN0B}@QAL7Ty@cc*j1kl1siKJihHs&Tp=MD;8&1Tx8BqjB?R6m"
        b"uaM-K!S)*ND(3<*I*Rt|0NoMU4VuU_=E3)$k^>bCdH@3y99snj!WJNj5Fo0Qx(8R-@D_u<^Pi6>0@!Wp9$U@80Bk}LgVzn{!"
        b"hR7rHlrZ}=-GF&9s#{1%C-;^5@0+iC{bj66-%`084M6_KJkOU95E}$gR&X>;q=9m_jDDpWxWTt+zTMN8+=z54&^zm9yuTfKr"
        b"&{S6Yt;<=Z_vblc%)zF}q{;%+KAqFSS>CQl5<dzYl-lM|TE;(E30JZN(^K&fJh+A$fT@v^h4D0uREFWe%4GaEuGj{IA~twRz"
        b"YSPMJJ+@Dsm@Y4vM5b8`MaJ(zyaN8Ty~>j!OZ$F?k80C}LxMWHrsnat&SGS_>OP;H>Nr4vaTMv-QrT+gTe)At-NMH}!LTwRR"
        b"iXa4<5^`4&p{hB4c``p`g11H6`AKYXCvM*yow_-&*b^y3k;j-N_D+johfaRim@nm$y#czJ_IRggzG2vJL|Cz$P^2O67#0I+8"
        b">a-Q^ln(yJ<gHgYPR)hv=L%?Xd1zHWJzd>$sahJQ0Rpj%N-zAI7-A9Y$Nudrhtk3}Pj5B2N@xGwBNs?(o#mbpK=%Mw(xuBGy"
        b"!7Z_p6vfC&>li8D<T3p?1`xW+;??Pal}M6&`Pr>eu@5i0;axWcB~0#<#k%w#2BOP73|SFYkie1*L0R9PZqYlA+$g*xzQ?$uC"
        b"amUzOy4etW|KKfC9*m^g#KI=l<v`PTFZrCaSdb%x}Ha*I5q&sli(}CAn53@cIZaI0REfR*cCf$Ld=+dHby&xTItoYeP0;?nD"
        b"=N<!VQ+FmtR(*0Qe?fsVunoXIge)f3-2b3Q}_pjFvW(KCPcSkj*e(W)elZVN$bhzw|5OsjR^(St`8Y`3wKzgk-8yZYvTes3u"
        b"QjPbi-Ud($!imrY_lotza1e=RoJUcVw`P}%K<>vllU4Q_s5F;unJMvrK>MWI90$~A(+`lzR#I$TyZEUw`AJaehNB{3D2TfZ$"
        b"%-p+JzxfAl>dmY+t$tTTZ2AO9R}~V7jns{~tb4*)YhJ$bY-M<N&+$?Tw3<>Hng`x^^Oq*8E>j|Lk<<#8r6Ppwn;n26Qd+$V3"
        b"|`4$rYC#o_a2(VHb8pj_G|9j<pv3@?ZEGX!=53G4#YsK)^FE>*i7--cI<xNMD6lRZYc%@2-GHCIQsQBzM<FXTQ15S%US29WI"
        b"Al0Y;4<HwrV3)D2V@krf5NJimYe|qZML#-@Yx`fd^hrBiN|e`jfYZB1mX;>lpaN!}8cJ7olYX-2h@g=$<Rlecwdi`>y^cx27"
        b"Nvt+BN4fyXWsgC`-~9C}Bt-rhHI>!ozvQY5$Be9cWaUUFm4H>3aQUtTOl(JF_f2M_(?U)GaVz_};q0>>U)#<aS#)U<?X+r~v"
        b"CdM|mZqi`0e7`)>HLq!mvm3$y*E1r}Mckf*;?YZyAQwI<Tqx8T7Gg+lJJbvem<F~wT@9xX4yK;Ni<+p6#cF(q-`T3vzy+8e>"
        b"KlqeG{`$g&P0e;d_8VXOxj#9hh>a|uD^5n`54~6_+(NWit&I!Pa*?Fp?aZBc=UkeJM0IZR<2M#Duxj_j4WMWiLV#D)6<R(Nl"
        b"Ac>SVj_Vs(aW#Avsml+EC1-m8@Fx&91BArDp~=V#JLoKWMcAn4pySw;v$`X`t>uv`Dhw#j4?g`V0JEs;{LytNXP~Rs2!lv?4"
        b"KU4U%aBnQ7cGV&AEd|#BNNt9R2g&Pj4%<szetiZUN3@(<4FJP*8gA^6gnF5RTE=<bjE0ZvQXDEYB<?B-%%?u>=B_zcF?Ax0Y"
        b"<$7UiLQdGge+T_D<qXyV_TY*b?`{oUIN39|yYeKEW5&%b@LvG2K|UDap-673i6sq(mz?#lcl`|h}nRuuwvu1*58iJU6)76wh"
        b"+6=EvnSg_paY((GmPZ~=hNPt+$V2o+&SibOc1%LRL*lvMAD4I`vxdlVWcK^x6Zq4N${rsNX1`r_Z7;)6upZaF8Q*Sp;sn|Xy"
        b"TL4-eZUK)Os~nUZ{gcL?1c^;~HjvRF5D%OP0f^;d`0(TpivSL3V=^tvOaGJQU^%P-Y%myHB&FH^8d6>Owbv43o6wjAnETU{v"
        b">Lg;Yy9vtu_uIqd&kp~Vzdw<B$cu;`J?liPAV~BL7TUBg^2hrY)dF+WjW}TGgZ^-44gH1GzP?F!C_M><|;?u_XDH3VmSTug-"
        b"M5Sev##BDIgah326lk*p5^uPX7MEG79IuGK~#L6M)0h-zp(mgJb9zsnxPty-9PS-c?Q^%3eP9)B)_Ga`Cx}@|YNhrJ{SVC%4"
        b"zsj^sw*5c>w^mV-^0TvQtzl>I9SidRJ0m*gzumyX{%?2fm-en>?ug%d1wo&Tf$N~zYFIFE>+)!3GbKlqi&sWMV$?bHOVMg>5"
        b"e`~Ce1tun&p-tvPd^2NDRj~^+{m3pXNte<)Pzy9<e_eNY9c)S@Rt%2t7;`RZB2x{YGJ7j-|^LTOrNd(q-5U-X~MS?ir*nGC@"
        b"#*S^@I#&Yf51lV1>7V?@%dbuj40T_#wOpdG+ZhFgV&dCxe5JaORuYBU-cJu10b%}Z3+bUheg*?ZLebU5Ll-+s^`)iB*K5W6l"
        b"|4%nhrayu{7s2r<oGe#T8h1mQ%B!)N8;$=zJSBUz@gr-S)=M++zcn>jc^MP;9|yf^!6-H#E6R{kB6e`_%BeOyYO1M7#qInuI"
        b"f;4HEDq&uP;p<esuCwr8|~2ded!x=Re=y6EMz`=TED}i!c4!(KNSdA0nN}{^dBImX@mNvWFcO>lb}ZSA_nlV_C$2Fxkc5efS"
        b"q1nN6!{ziQHrxE_F(vQitb0#crDa;_vN0tiUK@5<rIPk%5E{gv~<*~Q}_QElsm<z2UQZ|WZp^Gj1FvI}L-9b24j2Hnt8{i}a"
        b"{M*svWMmh@x=->G|Igque1;<#K{^prlsh&9o3ZcdFLhqJ5(Eq-qB-#rUor;%SbJOkhl47)N)={8K5V4j{H1n2~Lx^3wlR#(-"
        b"1px*0Y$>9B$>?4Ev2;}_$}tuwCWXUrdXnCu`Pe<X+~4TUC-Txjz1h9@pIkYRH?6iVcWo_M0Dot0v-4<#XzR3k^e|IR(`v<Hw"
        b"sKWW#GRK%+zvz$(W#DKdwepaHmkB)1c<9L7TxikW^7TLc(;HH;--Kc4z<{QOM~QwP9xe&iJDR=#NMnK3sZ_AbndwO`!4IuX*"
        b"Cey$myitUlae>a_rSmSfZ^Vif0Z_FB#L;&B2??5V!8=Eo(K%kcQ^Dhkx^1?^xh=1|c?9L@3W()>ujax5V2kwmniXZ|M7bqcv"
        b"J9d8JlavP41=Yt>Cf$KLPzV5u1uFo1CB(#1154*09`_JebX)c_p_pPS5CS;M#WMiu>Amn&WgX|KS{(Vuus2Dg~jjRRuR{hLR"
        b"BXww|+&C*^_0NU2EAb<@{1e5fx`<A8pd|onbtrieSA#`RPwVA;m`K#O1a4=xE3CX!l%NEO}(--!CE0!@@K_t^Zxv#O3O9Pv?"
        b"MxkpPMOd9htJQrV{e&WbO^hG}N%u@A@x)^<-#hHkW@UjM6G#AWY3#40WApcR;`H=X(^>(v3iXW+l*X>O;}+!v07DC*a_C_Yf"
        b"q=0w+x^6YCtW7m7y+^LYY&`N1OXv*dKUq%99z~ZKr1<!-S&gSfQ|D~8X}e;u8Vw^>tB029(`u}NJOiVJQ6yIb+^tZqUp-(a}"
        b"ka^($=&UfKczYbm#*gxh!o4R%zR%{STd=SrY99E06gz&;Gi4tEmvS?CM|qm&wAkRYW_xA}-y!CD&?@Wm-dVUH^wm5peR@bM>"
        b"sFk_7tx>T3vGG>Fh|XMX?rWs=3W7fY<xOrVEG3wiAz$e;W7_T_@tEWl=Efl%1oeb;Ai=_*Kq+u4pqLh~11%Cd;sAz0IgPn`b"
        b"J(~}32dfsqVmMahZorQw-CiYkQOi>PdQm?ALK>4j_zh5?v%KrSdZyi`#NXma1`r{kFx%&Oh6Mx!JH1&%!i>r`z8zxiT5D<FL"
        b"T)1cCCd<@c_+M1)8o<l*f9D?$<}paLbxSBuKJ@$l=GX7vYzp8v{H111<K6vP^FJI{G&G|*sPk04S`?LMPF{%XfPnt#rE3hJ+"
        b"QG#m5B%hR`ltV6^VrQD!&Pw1S5P}kNqFmLfAVO_g>3>C+u?$x9Dw;I0aW^ST#?Jk<O$-Y82j<AMgr|@JEURy)n9sZ_TT*hZG"
        b"cR_Wp&jSS^WS1bSaq7{EoFWb+E@pr(c?G=uSxUlVjBaQ}oZgJlAL(fBG*sWqq55uiLz1=g?p<B1U5%4dka^dhYSxK1?WR+gX"
        b"AOgyd9`z!!l~Z+`XW9Flit?wF(LXO~hiSdb_!W)8iu@6_`>XOUAUSf-LGB+arRk8H}BPiH-O+%-9saYy!SWjqsDgRe|4W)4n"
        b"5vnR}TSFYT&?dHwp#W37cp`4OTPEWq_=2w?_Vfnyp#4S&oEZYHjaRY>+a$k_pmrnorN?dw2T;3$2G6`gJ3s29z{^#@C>yvpC"
        b"JOKwlfQtJ%qPdW}lF0J&hsF!KhK|{nqKafMt@$QR=S>?dcjVL>J&iCL`<pXEqto4kv2kuOzLgX+T27dslim%;MH_n0C?LP#s"
        b"v=P+UZ0gy0Xm-zHYo+NlN_7j596jME`9kze`P8+cU?)@wV#SWWK$5b<~xJkE{0C!$pwULcaL{k5Evic77Nj8S;SgBsTDohWR"
        b";>{Q<*|20AaFo`35xcq?!Cg<5Kr6eNiNH4SsEeOcf_~DJ#AC_Qcb*Q%~(VIC=f4{^VeaTb~eu?Vlenf^cU7q6FB@sY?sG;z`"
        b"{=2u3G61Blq|>aYMTOj{X;PzVWZ0~pNYo4$vlA|!+mKU+z%7jQUNVs~f4eR+BM{+HCd<@lh^^u(od!(d>eif!9Zl`V0s{O1G"
        b"=Yy*>H6|3uPf_LO?r#lA<Awv4nVwPhWa68s+j4{i_EO5w`AR#d~ezK78`>xCaDxRI7jj71pePhl$|L8|jIZtAd6beynurm#p"
        b"KNgJQMD5Q31*SFBrv{z(&o6>!2)Xyd@@09D6#JJ?O)bd)W<7;j(H3I{$TTMiA{iL3_C{;(-jCLd)3Z-p)DfcR>f1)6<0Fy0P"
        b"!XfhGuWnJ`;87LUTFT6WIsK3t`bA%iKda(fi!z~dkIODDw9P$0L0bU4iIG001<=$84y2Tv3q2>vutAW;u|^Va_`KRY7DdcFx"
        b"b4)5F%Dehr5i`oSBkYBS7|MukwM}8L@IyF%O<91}&l3bzsI^Y+`K2u@gZQKt5>FakjW3V%UGCu@3I84cwlQPE3N$ySRn^V@r"
        b"J*QhnYyn~K)LXn$Vy@hDK6T|p|&Z>u02yW@dIvC(4PB5pc>tOFnMQg<}HaPx2!#KRYxbRd*x?jO%xe)>cjdABAAawv}OmF>{"
        b"17zSsfvVrkXY?)hN#heMCieh?jD8~{z3g;Uy78#XgXnaaHx~}Ok4s&PnjPuYKxnB~Ch5W8arbEn@OSf6XaG=y(Yzq#JqBAcK"
        b"cUFShtOuniijHv!iH`Ggz4}Zy6ja$25b&C>lGvJnOJ|z$S_Hy%mp7&Cot~(71p&?|da}!+Fi#yA{uXcrh{X$I4mzCU^#Dh0?"
        b"(K>Qr`e<Y-WT2~?uwAmY7A`93-}%rb<2<i;pO>cO<?G~rlYWy7fQT4V<i<`3zIkHGCnfD@Wr{Z$<9jA_x9nObyVSG>$w3TP~"
        b"VHw|N9s5Zj}IZ78D>4zKGcIp(`ukF!%7B)*^my+I2HfI)Anj-vu$BfV<A_-X3jbv&;#d*v)#LR7Xx^wg6WG7((^cW^Vy<M|R"
        b"<F|5Y4Z`4|GSE6LQE7hdeN_u&6KP>Mxu{BQ%UPRQK@<;%0+^yH(9+K?v4!B_4sAco0EF6UOv4-RA_)p?s%kJLPOY6}vuLxhY"
        b"~w&<BLa27zbW<NT+cx?YucHzOX*__o2pkt=CsQ?{aSeDl<t_srLbRgO;z0uf`-N142z|NX3>1op5MF4`Vu~4oVh}|9aMkB5i"
        b"3&<y8Yz720_yL;p^?2i8!P(dqgIa3VHlMj8wcvsx>zXNg5`a87Um1u39XvGZD-b7pwlur9lyDoIfXuVLrCMrmC|;av8nuG}f"
        b"#kuM+G;AFF{-}zvL@BvIoBC!0|lrhEbY9v5GodIugm;w>Wa^e^#b_#@mS6)p_tn#!kn!MI$6ijx<(4&qINXzVAVZm%=6$wO3"
        b"m@>^H}w7_xD*Xv1?bi4MmYG9`A?%UQ6bHH}F(xZwWy$RUA#YgXe0MVsQ3_25SeM$b*fu*F@Paoz~SoT1AW!_j3|JfZzzx&nr"
        b"dUAZg&>v(=Kt+EY3Q3P>-$-VI>Z7^47sCg<D7gp@QgmKt(Z%FFY?yQlN8LbfZ71O2rk5_#^Sx2Nh}3*fz_NC2@metd|<?Y)J"
        b"{hfW<kld+zqsa;(b$%W%fV$HEsISrr~=&B{)^g>UiFt=mJ8;!K<vdOqHb)wK*n4U@kc5&G~)u~2YhgZgFyxB9gq}Sa#oKZdY"
        b"vKD5dR^cM4kKK=gIXB+`(CWqjxtd+=jhif-yjb58b<NXH9T-_2AFru<nbz2BEFAxeV-ae1|AVU<l7QYNXy77t^|_l8)w#Eqq"
        b"nnrPD&UJv0Sqbzwh?T3%G?q`JQH`#6kPy%`;`$^AK=1bX@6HW-gska4PyXBU;oI<Qjp8zy%Yiov5sCF0}v5tho4|Vee&U#Lo"
        b"=D|=#Fg4W~>e^4O)cdX6N^vP(m)|kWH4lA}Bk2W?tTiaRo^u>uQvGzdRl6mR57+S1i1W1ClGXBm@bewJ7KA#J)R$uLDm_%qK"
        b"2x&9ahcwe7x{I1ojcJ<y+AO|C1>X18}0ILy2=aXPW9xzG$|j(;N=Y}RS-jvz%x<wY*eV-ZWETN5PKQP6|#treBGn^+o{Xpr?"
        b"^vJ4WNIuR}vXLj~SS+n1$d;wk{^%5b!^xoIN;p8xrQC!%ZJNzq)QROOb*`6rrey7Ql%E4m!!bG|*@o)==7C`Ly4kP8QuOBF7"
        b"gEtYix@cnLi{+~;#+p7m_2-E5kVLP*XI^>8j_I>~<8x-MfCB1FQ~Td46~!`PP0M6<K`b3FY$erO64v950Z!Qz5JZueQ2)*sp"
        b"DaT2gF^+Yt%#|R)1f3Wgn7@&-2~xIKGgf=iw!~Vk=vtIF&84Hl8VXMi@|YIv<?J;@=S0h2r2&ikGbLR5)s){bU+Y%$^^W4<S"
        b"5DVE7u!)6{9mC_Rppmvht?9OC%sS#mIxN%`HV`duMw_q9(aO#wNhh<ZI^xL&GZg&4X6cdh1MHvNrwbXR3wT81_K46Qke;2xJ"
        b"<7JtCtPs+e9M?<vG89B|>1>f4MxKXol%w@~D2Os3y1E}oN`W25`7hlcG2q^*5^;)POL+4lZD{rdh|xxj{e^Qk{<28V$k{HqH"
        b"KA;et3JNq${sephe@0EnAQ%%Ktv*Ne!Sj$)oJhQzTadPHMeRS=15Kq^WGk;mwwOjTt)uKoHLGe(fXPNSc|M+`5(Mn8X>W(K*"
        b"Hf6_hwUWdrwE?wTt+oR~P>^>ktxg{=)vx^cLXho-O=X)q4`nfyUU+_5ocGKaqt8Bgwk++5M*_E-0NM;Z^irPBUwGtuP#ak{s"
        b"W$Sg84Mo0_2%xd613sL^HDD{((zXdl8+A*VjdXFX0d1Boe&C7pFDGziw@lju$zYu2F0reE;Q7oU1Og8jc*(}J^SPT>vM#)Oi"
        b"h@fJ|)GX`Q$ebHiB2$z2glL2;{9s_QHub7t;Ka-9_Ng*}8V3^InKwYh=gQW9cmnkTl*5D#mYYitDv#RW|Y9C!hS8(hqbYMt2"
        b"NQFPJ(<sR#?N9G%LI*LGJgKmpQQv>h94uH}CF)^b!!t+oYWcKYt?o9WD7OeA&P67doS%xhVo{ArBi4RFUQrCjpkwMvOqwrFp"
        b"$9M6Z441DU71IcQ71idj@yw*rtws$z~d30A11aV!&^8K|~dH%`sHuvRG^VIP&*?rgMfl+Vl8WgIvv9cts&dr_|9)g(MeA{qf"
        b"#jZ8sM)GC>yp+zx#$fqK8UcAQWS8C22+hBoe7lKv0@}zY?DY84a=z*Q;0bsnII)coX^O(S8LZf``S(u*QLhaz<Y@9>4d?P^0"
        b"nA{w36;J)3awic`Hs;nIsdee<*a{k-+<zg7@ce#l{54JHDVM%P*Ce$&A^Ca=#9f}24bbsD2i`aUYUAEVDAt}ArxCby0?<doG"
        b"MFoZ|>4<iTiKMY_wi+sNx33QRmJkF$~oD(g~=p<TxHT4$H3>M<*&cBv)MClcE;IJDrIM^3ov4xcScQA!$6ir2-Jog#6lDV`-"
        b"os(R!5~0OAHv)Q&z;a&cvme}OY%GxFd`XKg174oygL=JbWRTy5ShLa&gDwAOLOr#`F(uYU2Vol#z>AKKNZb{-L4uXBMot-k$"
        b"4LgT6{=Y9j6*@l1%cl0SNE-Ws^#&T!x#1gojmplsyeNG}?@^|)jZ|!z*;o$50-$_{Ly^wGJcnltBB(Pr6!RVf$dG2CH?AT)g"
        b"oZw2()jHsYJEHwdzq?S|bpQ8VLAFA7;xtBiV{q@sKXvow#PQ(oPE<tDN?a01_{=3m?R=vE%)8hvp+@t}oQRiq{vqcwR|FRl>"
        b"5<?Hw;2ENx6-0M`r!}n>Pj@cH{M#h=Fso`Mtbt}^S}5fy<o5AzT&3u4b&c;6z1LO4ZvJDkrc&i+y72`0^&+#Q-!m+Gce$C?;"
        b"DBJ*tqPfP`7|D5d&W!G_~|M5C7Z?6Z1L~W3*Y>JA#UzxVD}w{b3>V?zACJg%+N==opXv_1_U(fHD;sodpHpLtt<?zNB*`jfI"
        b"(z!*9IQ2+$YEjgI&u#~`tyTUXk2rGonU&m~32D^HnsYm6QN+0%dI;*Rv+eE~EJSt@`wn~I7z4vp)}y!G-jmGWo*#XtYI|J|="
        b"I@hL?S;)TWUfBIj)MeMdRb_F23^w=|%ykn;M^_qDdMcDW7Qsa*MW-V4MZn_nt-f?64TdZHQlx>LvJF4d=Gut5vk~V+<0WY~X"
        b"HCe}XX`h|>HtFI*W`4Yuk4`KUJs%s)Rto6CX#)>CQIY;<>X&sD>DIB);kX1LY=9us@Xoo!(B!((Du@evw^rk+vc2bpj)YKsc"
        b"{!7=yRnP*@vJj?0U!wO$e){0N44C$?e?2*_`;_W!baF6d8-ibRWlh|+L653Wb6)}LGF#=Fuzb@=e7}{mZ{gw*;@q!`D}jvt-"
        b"g9uOBp!$mH*JKbrWPN^bUEEfb-?ldz=Y~n{idl4JUvWkE9;h-Aq|+*N{WsfP|IA+SE7BhTe|FKmXAmO4e<(;eI#by<uT#L|r"
        b">B0thrT3sCd|1<s_I9h#39`1)GDDgwIldTB2QWv9;_c>VR?ICtkgThY1+4%MZfEQkvu-TCN3BZzr`5h;XRO=T?(fqDK+sX2a"
        b"i|LQ1i`!hfgA)n;`{f~hj)?H*OpH@O)I4NZv<EITcAwWb31Kbc0kXlGKV4JgVXL)CTXNQ3nnBBow;Ywf|rHtMWS}&1;;<Lu+"
        b"#{L(oOPh!532Qe*0C75qOm>yckT1=p;i}navr0j|5<gY~_+8~ek@UmN<An>CRVR)#qCh8riUU;>Zrad9xn~9|w~aK#T4NrP3"
        b"(z03R30uqvj`vT=*ga(HR~b8sG<y;ZpdM6@~Y(8tK!-&%U^_jqGE1*M|Mf`RMfh}R2lUEJQGk@IC)#r`MDUt9tbosaG>zRiK"
        b"rh&BYU>Fvhzgr`YZ#L_iFK$Q2)gHvxKz@#I_K|hYuk99D*7rmeaU(Xfe>bZba0X7gS4#;}o6$=(0lK7T^J*(1#;HKBWre=jV"
        b"Eo`j#1Mg8)TO=58%xI#tTLHdms+J>xWrm)eW;K&E~I1^k^&-}Axp;!m8K!0mh>1h3$pTb%yNDXxx10-&zsVt}s@pm#XmnZ}2"
        b"dLgJyF9rbekw=c7S&;?xpqPXRh)3CpBa9@AN&;_-;S5815leK%IA3zKliuFd;zi?3Iwuazrx;MtT^nKy{we{VVrrtwv0zRT_"
        b"H#kGyZ)am1{k|K@m268j2I*R$fD-}59YMX|_tNC`9pSQ>s5V;3S9$AE<9Z7Em;$b@+FsZ?Ms?xY>!a8J6vqh=u`Qz~fXU*e+"
        b"m`zmmjYsqzC#7{EP4hzGX)&LCqzN$8TE80A)SBc*{Xr{llcaqXB~;kyF)V_o6J+B6&&8H&`~^|X9+R-jJ$Q?*zY`&A2>l_yn"
        b"Yf5?a>YtaRC*5&pww9?3gJ8Ai(K+E*euGk#hkdo(_D2jjvDs=--=NV#Re5P(Tm%1-XKk-u#QM#&w?=i9rHEM&HqupBdAbdr3"
        b"g1J@)7`H~-}W{X}~M9C=*1DVXKCLr43Xd;i((kyc&!3ZTK4c>yP)py)Lqz@8D;(uLmABtKss%!_@;I~R8U`ri{`Gu1(|4G&~"
        b"0Aibv>yNYrtiJ;;s8JTyjkMsceiLb^+|BwH($SQ>rOkhKflOQnO+yf5CO#=bqaY2ALL^pbd%eIjp`-0wh@t@of!wL`?6Tk`R"
        b"R!|m((0d*XQMoLE_zKX*$foE6PmAAs?mvC>TYFfo01c;suBM61drRIExi27qPQ*)c+y&Z^wHL%Ysts{@YO?+dXK^b)b_GEKX"
        b"iy|X*74fvRy-&mB!G;)BD|p+;2?PCS$Xu)Lt)>enA)J7QQ40%z+U%$R!}$~Y)AkA(6<1c0V*~D&Hz3|9E(Gup`jS<t$Zj1M7"
        b"B46DV=}}!I5W(9iOt#oc}HP9s7a)o8?oG`$Y7o;6F-!^?#!K-~Ja>KNbI9%$uD*(Eo@1<o@mRul}F>Z)QK$f7<`m_XGV+|1t"
        b"fW_jCI%(O>-EtbXwSb^SsAO#aFL1N=|#|IGjVzuZ4}zu3Rpf4TPn{$2e~{ui#VvDf%t`o6$l%)h*U;PuP@$NvBK|Npny*Y(f"
        b"#ANs$|e*gUhe>wi!|7-LA<OBZSs0aQZV}IZsgTKvxA3O&B;rS8ff8-xN{+Ii2?zgbU6#Yy3FZ|wx|1tba{U7gse*fYBGvbft"
        b"|G0nE^#%O5`RDsz?jD`r9sggo<6Zwh|DXMTut&5%T>qo~5Bx{%SHM5g`IGj0{~x#y^Z)C=^ZjK1i~AGgefb~vf3)8KKhXcS|"
        b"JwgA`G@qy{kQ(V_FwG(bbYISnf{CaKl)#QU*<p8zvlmg|4I92^Rxfg-FNNp{=alj*FX1vpKdn0bs#Sk6ux_lZTR}dFWUaQ_K"
        b"~l##q*V|GwSp=>@m-MUjTpMpFis%`ne(8Q*=xsE)l|Z20n4X!?k5mQy0ZoxAp&bylKR<cMOTX<gjPp9!1ySyg;)U!2R3t1t;"
        b"0(4Gent;a1y`ulkYYd9gq<o*ke6vS;_Ys^YgFvJ6zD`Kp+r^kw==VP#mf8-Zk=EPOcEGBuI^9y~Av8c<l%8Nlu(rlenAJ$lr"
        b"teb=&z4>>xS(aD{#CPvVixrsKUWeDa^LXF%+X6j9@4g7f|m?H8wc)BxMD1v<S59z<UZ}!_%duU{$R&bogcL#&BV0DW3VqoxJ"
        b"+?fv7Vmu$_<Hg~Hq5uEY6mebn)Cn*|_lgjoSvwA#<{jUTW=}XV7DJEp=K#9mH@fsRxLg64Z1O9@fz8jDKsNWC`haHPXR!DlK"
        b"8IOP9TxMMCxQ{?tQnkdw3jW$wwJ}e^<~7xu2%GC+O8oQM9Mf^3IIg4>Vq$|V6W`y&HMb^d>_ns!}h`*og%n3=IDWZur9B9$t"
        b"pw;L7p@*7%{r&Ne%N4?H)C1VIJ2tpE{7{?Nym?-!lDX!?qJ$Tr9HMb4T%%A#O5&;?lLV7&-{U!qVHTJO$@=62(@(Xg<KEIzp"
        b"TM0~pFJTsQ1E-xWr*@8sU7h4al;{tw0D-2*7v#$F$m;p3>loUc2}3&HXM)G4?q-P42WMwGvGBfEI+y_82TeCCSb%hYqxNQo8"
        b"5EWAEhrNcVJ^eOsR8IS!yrjH`%xg8XNv76?yYv$#)TVTuxH=AEHtX2zRD&3NK<LaS9*OK#RQ!pWC1H)opapm|T##|5&to`wM"
        b"*Udaf*t|!P0&=YX>UHJ@{!N>JnhLtgdE>=F`xrRW59{)te%>DMtsg<Ax9alg9FC!TCm-D$!_Qif-DHSZzv8g(_ixf7B(%Dwy"
        b"&E{N!VddcKgb>rs=p#TW6Qo~Zw-_<=2ZmO*z9<re<s&Hg~s3F_I8P*lE2H3>+Sp-2KSXbA?7V}Fy)!ov>U0~ZT`%CY#_^b$^"
        b"<-?p_#@yw1@!hZPm{VwS;~Kqwlj8Es5J}ho@UY=TR*a&jWa%ls}k0j;PK=m5Huz7yB}lOzydNrSI&VdM2PMeQ5SQ@miqv>Oc"
        b"RxrqKAju4dba*#VQbu=Yxd!E==Ts-KJqb-RVodEln9xC1+*>&UWes!A_ar1a1WZio|Kvi9&1<BsCw5LNPl47RpCoH_3g#dCG"
        b"Zv@s2><UAeBUX1QU0%)OycjN)4bfBV=>an!PYhIvM17HTUU4H){C>z^B;+hE0y|DSdv`&Zm*tNa`nW`utGe#B|JQRXu*TpM+"
        b"I%chf3s(Wc+Rk14<fjG#ms%HA91zVVv!`sooKX<jYW$YBUb?uxP$9LHr5#OdT@vlzcB>n=k@E{0BXsgLhRTG)DhvPs{`Qfeg"
        b"q}m`;Lsz$$sR`^inTx5g(c>wn^bPp3{Huj;Yo&Hk(_fb@rw`3RhmK_j*db`^tZPfPeg&e1zI`L(Syr@Z(4Sljw$l_UB}hk|C"
        b"9YUya~kAxx4|}6zh?|7t!^)`FEeqaR(+C=gmk?K`3M$eydg(f6(Djh|*)UTT7Dv#r-sBvE0f;Pe;=iOR{h=3Rw1~M#ok6st_"
        b"IuVCDs9`-dm@x>Ud|SR6h0KfrEnkun6L!s{Amt-?bT>RR=2Z}wiH*WY6fOz5w8WhrPvGd_CgQt^#4sqL#~jD?BN@=9TRR2<a"
        b"_G}b}Pp9hNu^mC`F8mV<3Q$DaV={m_6)KLac#6Rp#*1CZ|u&oFeF7MGim9VEvx9H&1NqQ6?`gP0)@_iqMl(y9Tql`*U9uFIZ"
        b"{~ZUwP#1f1a`cPvYb;dh9(nvuqCH&hplM|>og44Q{E@(Bq+@mo8`{Y-Ze5kIn%)s96}INDy`R?Lha6mhr_3SYvZZL6o#z!>C"
        b"zi9lupnb-tH!~&IA4&LqGFMof$gs}kpHx?)qC$Kx&(@3P1!Kug6%4f)6v~A1sNPTA;#U#aANg;PFaHK1#<RqZ(h)}v)OX%{V"
        b"bcXMjzp^bmQRw0I4W#G*pAbn28yY&p=eg5*zkCprYs35l5nhTZfUwO~>%M75o{)uz%fHr7~1~64rc<K}Lu@s~{XA(VbcO4Yz"
        b"VVw=-tFQ#k$Y&d9yLEbn)@oL38B(8YfS18hh^?Dh-%p5Qjf!1@@=c^JT!4VZQ7mwav702kw`s>z@16d*VLvj_NKylA^0vYU3"
        b"L_>`Df*~E}c+BQFc$kgms^R*dvpRPqB7fdT9IZ4Yyp|XOWnz)BlJ)X1U)KRcZW4qnWgB_bf8S0oBK&j#k7_O8Zm1-{OJXEH9"
        b"&OMpj>)VfnAIp8vxH@$r){I2|Fo;_1I+8gS77)A}Y*^>n!w8F_`SCGE01d-HLBDZTn}y4(rmRAYW>*#(wTy{pxr1K14A$bx-"
        b"tYA<lgu(1;pNSMj)(Ej(^%Ueq=JCJD_;m!>*q{ph1+-Ci@}sgbnQV!B3B;}xz$=rtO-HvPsbXnBJ4O_>I_S=tpsI?)SxkPhP"
        b"3cl1k2*jlLy(zq;xJLT}%3?8A`b(5tR%6`pOY{F+8Nu@W5=@`@Y-(`y>6Tc1X@1%6v)ZnTA_k>2N84c#;FqJ$smFj&k0vv2-"
        b"0jMG(sC&)n{rT{Rc}<MvfYqlsJjndb#dG46nKQ58NHU=dLFb^aB$#e>4ef~+k{c|<z3J8yxmJ|fY+??t!;wa{`I@!&`Oq(jP"
        b"Y4`Xl?g0s+t?{k0Gi?k0%q4lVb@VBcpSKuT=N)+y^xTmhLZ!a}*P@F*PL970mIIgt{<bhf}kLk*UGUPn82!Dd8`dYE61TofL"
        b"tLZK&;xB6(w$x7EFbM={e#j9i<MY7LT~RG-!Qq&J4$KRDlH`;Pz8Y5?`DP(<J`1Lib1+?{W5WxBP`n4?LY3?{^5+dKi6!ZLS"
        b"x=&<D5|Tgw7CxyVNs=YaZgllj{Vcm-$Dx?h1BMKe{7=rW(VXxov|)$TNVD^d6<(G))z<;%r%#W3lW252xCV+!P}bvy?*4-R#"
        b"}2Sr_{IX!>PTVeSrGRt(mD|R)XpKV|LC|$D#$P4Uv+HVofU8MH_SykM3HCbUeQ>Zt4HS9?GJkj4h(Gxh>c2yXFIY>yxVMhyY"
        b"9dx4B5@jx2E|@>GpUkM<}$g@c8|nNZV6!bE($LmeJ)$Ax(%@acT@@HX^XpL>RAnIAP#*I}N4$&4`mj+VQp7i|=GCh!u2B+5M"
        b"Q5L)hYIe>BnqmK}TBNMM}!?thl&#g!|o*c`rcNHDZu2sGV5uGuk{r!dc*!)&sPZ1fB7vGqIA5mM9;+B=aaoy>FaPxrZIO(nv"
        b"Z;t1q%_`ge4H2J)fp2=qeinh?S$A*v9$1Xz<v4|@e{(Ccpg<KodVL8SDUt?w8**-H%ns**m~)%pYirFTS3;iM*lntr*tz&sP"
        b"iq}2E28Alv=)a$cb4}?h;MnC+|po%JHJib%ZCBTtl<c(<GxCCTb`PiJ8JRYQLizf@MgFSw=+<}LN@5T*{N9$h$)3824>5e3~"
        b"a|o*|5DM*Dqfy_w%c5>J@9;9`5PeF-4<kp;C0M!AihJdRq7gq+K)$n3AsYY+)j(P_lMUWQSl$Ft>>qYk|*F@8p`9hB6S)i=B"
        b"*ex&ikSv@OZq?^P@8T0G*@#0$qgot&5_yxO2olyv)lN}(xl8o{w_*|sH;PXW>LC6&M;fXsEVG2TVaQ2&~Qx5Gz=Br_I#9f(2"
        b"$eLG@Qr_Y8EY5xM`nRhZ}(Iz0j@{vCPb|)wo$fY~+uS}7C$c|J7*b-Mdv9_|E`q{1%?qgQ!C0}`bBTugP5QG50I(3RlPC%++"
        b"uF^Q3K%Xo%#@QM(^uOtw>cc1SuLaq8C8G3k2dM|W&`G(f{=<^oQgx|0xH|!~w)(>k<8)ISfDk3?A;2hM?Y=n`798L>G0F4c0"
        b"_swET7N5CQ4r8jWi(lNdY}jO85*R4y%?qFR3x3%n9{k5{>)@Uj30jlZ5@oRgx9{sU$D`H_nxd49?M_XSJ1qWmz^l`hFG>hd("
        b"~tvi`hrzUE^mC*p+;mkKN0?YqGPaeP;?JM*Shi)Ke*vM3K5dAdm{CpTSTR_t|fP@t)wauuPS)3uv6HrmB?NF4Xitowh5-=xO"
        b"X-IJ&S=7g&IflxhWq6NENe@Y%&0o^^tF>0?>4?{Zl5SFh-NY-zh9Kf@#_#)(U-*6&`P-=*(%t~=BeT#Mk>9lT?ZUS*LMbf15"
        b"hE3)XbC>+zlqEV|7;%9@RX;@o+{qY`e8Jgtblo_OSH;td<BjB`8qGCt`Fro@=!5HN*Lsb=LUaB@z>4C{W1xxAMn^hL_P-)Qj"
        b"az+N&`fXHfui&(_4}5IM$q)sr<ve?+TaS!QkKlVQ)zn_<7_7wr{-s)BGRtu52V`|TJc^N&ol+11k+sl*yB<?5jWjI8;G?A&x"
        b"zc`bva?ru^lth<VDf<bjIE6{rZW`npg=sal>bx$OaUZxG6;$l9=$dIHFu=2=SEAk^1dAHLt=Goy{MnUk&m|=Cn^eXCwA!~e)"
        b"H^}uSAevx35;-o6EIDy3o=yHrIGL{%~=*FZaHTg|V|z5&7I%G1=&F!)gKjRXB^$NgqL5Kb#619^pcL1xERi-)%)wYe%Itff+"
        b"Y<f4+BgtK8!Bp0L7^?Fv0*Q`nY%u@5k~-w?&Ea~UQ1@{KAMmnjCPa?Gp47GJbwLTSn}4gF9+5V~7QJhZQzHpH6vgbr>d+?9B"
        b"fbE_6?Dlm8J7WMwL;7@(AGyEK8y$bw~*RI>p8%k7`h-L@_wjX8-t2^<OqM31<{5#=Vj`MAy>VN9x5Di<``NT~eNI!a#F#Evz"
        b"&ITGawZ^?+E)Fwr0tmSZbj`%_e)6r@V}iE^HvuK(G%*uf%57a1TW+mDQM9QykI|mgXQ5ckJ<$vuET-qFDm~RqK`xxL>^O<j{"
        b"qF+F_LALPR|51FYlN$jG4(LDeR?XKK3_;XeNlC8Flv+%RUOgLBj-ZAuSksek)ZN|D}e}Oli#YVBmmIPw`^zcDWkiImaE(0o>"
        b"}z}_428$(00N!cd7g)aV2Rk_f%U=T*D|+W#V;Nh(nwzNl;lI`%((dBYG9b*)U3h*OxSNfF84#Sg}f_JYZ!`gjYK%5IJu<GRn"
        b"K!8DnJeRDAC%GD)QN%INwN=3HQJ&Y~l)<w{3sH|=6G3KS1*FuH7Sj%O4XGtJNQ=Cl08CQ5DGY30X}a(})zE=Q<`yS6l6@B6U"
        b"Zu$WSl*}O~_{kFaG$|dt%<!C*2sz^D7`87>+5xZGxk(4$`M!|XncWm$K8W--PztQopjm=i-s&Gx7)DLpSRbenl91LnZ9q0Ep"
        b"G`XpVq4CZr%h6L2#0=(UBZ8mx7dnocClABYgrTI2Z}wM*QFtcyDM%2Yy<#(-CS%Q8%B|whRu<dAnV#|`aF(DD4N`{|eispbV"
        b"ee5-=tR4Z9FEJCZXO>`SjA_n)OOBLraX}WHZCb4K55pN-;jXD+@_lzmS{3}{>HFSU@V2vzyW|5S7qF%WFi*V9480nW1<xZSU"
        b"ZvbAVQX2Y9}&H?Pv|=>c~_(lW2G86v!$Q4dz45QvQ``Ecm&Qim0i-yW&g+9xqvg<%|ftih`xN2lWczNHJhvZj;X*SibJJnQj"
        b"Dr0bIFfeF#|Ly2&#+i%x07_#yYE@5q9-O49A`;L2pIQ_|v`NuNo=U=heRFU7P|8gIYUrAG*>2Bwm({!9u|WK!~pbxeOV>~AL"
        b"WYvcjLH6zd(r0Hbbfw1{p_?lOo_~cD0&S%%m!qDz_xAss$_(VLSAp}l*FUcZzE0&&{Dfnk?bh+tgcTS81(3_E|KHx@=gltAj"
        b"-3q<>+fGM>%p#E&1jNxNT!E&>ZwEfxE>u5f!~<BHEV!<NZ{oD}ZOcJBtp~f$w0Ss}V6y(;8}H?JZk2s5s0=32QLTNOAKi1q1"
        b"+yA0(J)d{0TwI2hf_OmS|v2|fq5nb17b5wH<wL=%cL=KM8@OU!>dlKT8XU{!BBvvu53YqnrpuO0W0OGGMEldI{PsVzF3pLcZ"
        b"+L~;Z=rmKigtx{1od85W;N3=Z=mOx=eKgoW1$Sh5Jw=r5#X@IFzec8E;J_TJurB`zfZAJdA1P-hb9UsW1r*%4IMT%*uhz5-3"
        b"2IWI!1<(4u*cc2hdIrrMBt@(^FL*x)(?77w5j>k~AWzZ63_kE|2Kl#aSxp&nMdD8ouPtMDEgpX=dy$iReV|IDAI2hXvuspSQ"
        b"UO^K<jTC-TQJ;T$W{G7UbDDcWl0eoiWnL&=a6J3_1g+Mr<TvFS*aGmc~CV-7=fa_T1f<imI-2h$SUF?s|s(-H9(9`123kQn6"
        b"1Biqwq&9d8g2-FLmi|Pl@@7d+#VQ$x^&kF$Ed$w{PiR;P_%z|cYgDRu$d1@^h)b@p{~YRdpNnfT?tJxhdfO_AQ`O;?q=ddux"
        b"pp5W(%rG|L%g36EF_v~uXsjbC$4S&;mC891qm)O<MbW9N(_8bV9B(TwRt68sZle|hYmUY`9^F4fvl9qX_HdsiX`h!h}(5GWy"
        b"kIEjP4r3Ih=NcCngja5#AzIcm|~$^h5$FAJp*>P!2a@tL;O+(-qQHbS6E!NDr#(-B4jk%t#H0fWeuF8oil=r^1~Vr_-UeAL&"
        b"lwJ9QUAU{sD|5gd5&fF?83*z|2?d{iKo>iTmgm0aq>pJF?2T>-`FRHoQSjWm$-(P8cjuIOqdLy|&8vaBFhuz4UUkVZBuj60-"
        b"j=(6m7ZHp0?L#=#TsYu~aMgM0))ui(f_zW)VsGr3J+N2PJ0+9cx&xpM(>Q$THUih@6Z^20^cAy-#_jg^#aRBEG2!b#;{h}`6"
        b"K~r85lz%^^oL97S*vpki1-nQ13C|7-!_qu@9_>(&ni%B5zYSb@0lTUsW|sBu07uz#IMS%(jM~A+p+(!J>~s{<i%PE6WU_Jwu"
        b"5lxLk=K1kVHbJQIJRKwXp+iY%AWfR))y9^Y)jI;KIhGhoVfT^$G=~L;<VAogs#*ARbxFv2rN(9G*FnBVdkcJZ`9iaU4%EwlT"
        b"ck|P1%=dN@}n5I3r(2gQ7?O56PO_=n<~Zw+l1Kkwj69?PA5n_IO5?TB$WC&sG;5W_1^k%)f8LFJFAwNXhuY$$+umlxL9n4EG"
        b"Cf!t6a&I$SSE8WU}wHnu0rQ*+#*G@)=OzXsHkSzUqAj>W#%u-nAb>h<{fWjyxg8+W$A&u^BEf!$x(MStdAMH6fL$;l2^P`|H"
        b"$&2ebm111^To#l{~dtwj9`WW8pY`uJT_^1j3rz$y{ZSoR12NYc;WGd}&?Bi0XCwUiXrF9T)^cayHUk_RlNu%N51Bj_ojYVfm"
        b"j3TKpa5MVTpOyRgRFGTIF`%c!J7Jg~)0D;Id!E2-HX4XQj{g@wM@lB#k5rfMGNp_eMSCR%e>r);I$CS6U}rh&pm$RQPP=~6<"
        b"&z9?6xY$RE<LyY?$!-V^ud{$bdQ<Te%Xqio6MZ^aewSNL>+!d*{a>CVB62;;fKZO6>Y5JX!o<LQd8%<A}j}Gg9TZHV$1(iaD"
        b"~S@t&k&Ec=F#aY67|~ywj=G-?^)jv-QrGTBXD@O!*$JuH(<4gZ%csI0FgO1v`R$1(k)9F=1^&p+<z8GENYSH&UlBN{Mwb?2V"
        b"h^M)ut;U_1Qj$p$H{w=d}&!&F9>3MhIGNZ(1#{SrZ+iIUs>XLs9HVeensLjeJDH$3ynG}KuG5MZQ8kX(KM_t#k-2zt1>A}&<"
        b"!{T?GoYB$46zPq47agdrt4HaM0L<?qBkBD+ld84?&t-(J6E-TY{V2E%aS|$He!a~_Eq$wJjrQ(@Yp++-TcL^B>^_8usKl9ww"
        b"SyNs-r!w_{&wm2ojn8RS?^#XHb>#m5n5PfR(@(-br_+3<wXo`E=@QpZErA+MU6Y!oY!u0H77s-&9TS&_aJ+*3*7&5u78<aK$"
        b"GQ>wbto^2-gdky7P^$0L^tt9yBQ~T2t5p4>DI8T@ke~IRWdR=-nRz^GY=^xy_KNdOtMPxtVrHbXk+K+Oue8W!O%>mueTMJ0#"
        b"0)Qd-*|f?}D*#e3H0jMS)a-eV6T-dQ*g4G@=hW7%9%kw6i@G9v!oqOde<R3ZW=TEDLi-b|v&#;g|^xII?0~(78mj9`$<gunc"
        b"Hk@V$GXilG5?oB(hiC89ZtZKJ;SM4VWXoo<uCxU>;@0)^&@Ok8`LecGNkAI0-aQeSk<V8kb+Sc3sg^JG*uhi0c%sgq(^ogu`"
        b";8pwk=TLe7aP?6K<!ef1eE6`|hx{fZDxV?YWuYevSdi$B;#TeHRJF>79b~b;IU@&hv=3xms@bKSDWd_CD3*t|#c<4%ao!UOl"
        b"AIGHSwDQY73<A7xBq++3<3$1%nZMp`^wL;lP|f8}nXz{lz5o)7fuJI^5VOJdDx~x!^3`*|$iBM6#1Ce@oj(*u>~N9v#z8`!3"
        b"Q~z;8CxMaM{j)<aZ&6gfQ;%Psw!BkW(Y4!D5zq&+zG>q0F>}cRjb{VyYXK}k5>c(>o3<=Uxk^US6!=CgfJq*#wm2~PtTKIF-"
        b"Aey4Y>Zf&DU6y=<s;(qKxw}gTCx|9d_r~A4g+rjY?M&EZUolEs9*f^tE;BPgNU&kQ_qCM^1;PK!I63kamlNdL%4a3?Wcg9WC"
        b">Z&T{1gam|YBAMVanRqaJ{`LT~y2PL|Wmv)n=zbG3>24DQ9DW}w6%)z8C_L9X3tkwt`saMjVvxLnx3_7BkEhvWif?x!4Ey0x"
        b"`<7|O35tieVu6}=62nwr+_|HggLXx>laT@^O33#zO=_lT*tYYc^rs<ieB<CUT(a!Ew8c|GA2W=!36c>bA@~x#23)~T26MkZ?"
        b"BtOR|=d$0(`ev^R7!blkABjkJBsWLCD*mUBtJE|df|}T5zxfL%m}wxpu3WHPJ9ng7#IHu}fGt^X2z+rHO6@B7k`TA1!mMC|k"
        b"CeDUFd`KcKLmDx!o~`*e!(Gmsg@=>y=nr4+994nsFLxYs=-|xu~r%e!a}X!k>akzx(qm*==qYhpTnoM!^@PCBa)eW!_eQF3T"
        b"w{27N<LtA@@DO-fs%l+noucL7Jd?CzVH#Ts5S8#Zyc7a9j^GRXZ)H6ZEH*p-fU%kes3kP!zAItr#<lyh;;3kd5dKHw!%gnd#"
        b"IWxR1&oBA|OE(g`LJij=<RFa0G#L&=NTu{u5-GfGAF&%<dg1YzdnjGw_O-DMX+Q3r7rvx2X;F0-jvOz82_yQ(>NWD!DhFU<*"
        b"v)TNa~f|iAV;s+Du74H9eH{$_Tk!MgpUsi3H4B7G5%j^HKIwa!db6=_075je}L%?8DNTs&hmsLIk+`R&0mqc)i%u~*2+fqa{"
        b"Z=ixOU2o3&#Zyu**1Q~}rPePG7sBf2Re19<eu<e~zP53mJyzz=%vl$Id1?!>y30#W6EPTsUgk&XPqvg7EPfe$LKg)<Er<D93"
        b"|?)W(9?11($(<n(y2xpl9e8-dnU<Z{yLPQBdMjF-Qz>Rg>DfWN?mSArUvQxm`nb(XuS;O_!S<k?-XUQ%w~-#F8}bhKSM1&7Z"
        b"~7to?T!rghIXuRT9rvtkxP+rLODRKk!qK!Xz0QS?ro5fw_*EKaR|9$yp1MLFyoZ(t%cP9!ipJ$NWX18HbTf@>vQqKd4L=bd}"
        b"Krh9v`~+w*w2869CKvt?OhR4k=<(}qx5H^!7^`pnRgZ9|1E43BHcVDBBhW=)cij2?|f_ozsHqZ1nubmB^X?6LAF$SbwAp6N3"
        b"jq~o@tP*37u3;%PMgPYQiScMZK9oL%#&Uf$f?xaKGNzEcvJQmnwy-s6Y6DazaP=As~rhG;olXJoK7I=Nia7!==7hV(xE_ri|"
        b"3cy|fjHj1P<^yd)7G(4W)^HSTmx4FFWz?sg_uU#Q8Bdgv6no<}nWG+U(OmuRE|TiP1JlS=w?K=L7S=KBEb788QP%WP&O~UdG"
        b"7lig95Ka${Nz6vb$f8?St7j0TGyiXW-pKRYSH}ThdPa^9F^&@77R4aNRO+)4%{=%g2_b-(=c>)B*{V$O&b!o6q~UY-|+6WZf"
        b"atL>$}%_zEVn==qVgRTk%P7d@Y145Lk;IK)8~ZuhD5Wg(t_-R)txkbj!sgL_7omPa8DQ7v(GJhxwYRAHT(x$qd!0?_e$=g!y"
        b"u8f5C}kc{85W*j2C}$8({Dl96(?^C6DyiYAi~0LC&CgI2`lAV=EArg+GK(^M!ltF!^AG7{3eG#GSL1i5@xtVTMIB&RJ#&^}*"
        b"aWWgJ|eW3S#GFb@2+V+3UB~t)6AMHQLEY~6^A1#dTT$LSYJb{jk89jZE9=j=~pgxRQ0A}oL#LRL!Lq`I|!F~(!A$f0T8wZlo"
        b"C%UK0;T*Gy!-?nE;*~FqI?XmW&*&iFy?T#0ovyy!E$C8>xKg4apyy<2J9+h@aA;Hi0PoITgO|H1zWI@F=u)Om-MOBQlvf$E)"
        b"!EQ$qw``*N29()hIV8OY+_2g8~L0W;c>W3Z*#m?rZyg==-<NSG*Js_DL*$SCga`6;~K?7wis~VuKb9T8l3W0)2<a>49Xf^J}"
        b"-dJMt42^tZh<g@KW$%Vh{9XlHii)JhN!>TG1elc(8cUNa5lX?Q+lX0Bf@ho>&6!<Dbq%KmhIN{q!5O5zA_{aiHMJ1v*OItq<"
        b"NIZ*TdrI9RUON|+9Gu4=?}8$~m$|LrvKi7s5G^M3;7Phl%MNQ7<E+w&#2H<+eg4bc`Y2Oj=Bodj2qkoSGVpMCpeIo*nv*onk"
        b"=fRX+66lGsu6-w{G+9OMB%e_lCo-ut!kE%pPk=Z<cVF15kpwKXsLtlFAIhGTwKC3b&#9`_6j|S010aO>T-~55_Ct<1)=n;1J"
        b"5P$)&#bnKhgM{3KiLwq=A>)pPP5)<u|Nr%JTja5l2)f?@oe9`9I2u}5Tc(BLbY{9Q#tJTAH&mh83^zn00F)D5aq}#r7{VsS5"
        b"lN~@qaQpldPjq}J%tO{`Fvqp&XGjs2a|{}5Mld*to&&E3~1MfAd(_U#~!$g8D&sGzt+@>fWe4j54C+d_XM1Tm#mW<L5C%+qb"
        b"KsXez*87g%<Ura|4vl;`5NGz-L%}O`4Q$<kDr=NEFYQHuhf8klnhb*zgwqlF_4>X6IvB{O;s+8FToR$Fw8;#dtkP8Vh3Eiq;"
        b"|cmhW%DS|7xNAMTrPz??{-+8gDp4?xbA!A%d$8k*L(L8XFZJax6xIVP9SKI8U}C6OPn{7Qum+RJ+H02{!PAy|%2c=Lzt5J%F"
        b"QoXI^)lrQ5JU!u>zL}yfX2Vjps$<|;pJ3eL8OgY68Stgv;c<ZnOgJ7<3M5r;XRN8C;doL7y7j5M)c(3GBSyC!Z^$&Yjcx<Ua"
        b"`&&t3xb_MStQ4jmtf|4tW?x~5DiF^s8CQCb^8`gnwIcco4c?tFESZG;4iG^Ido->Y?&2Ar(_$4S3$%bJYbHq9FU<b5;zFgmC"
        b"RYq6Wbe!aT9=<SHNP#R{h&mi-quyj!5J6Lbrp3r;0#8iL55t+wz7M44WDiQd7ai_{T=TC{A7`vAH8TArdT=;L0rHe){S-fQE"
        b"5E0s8tj~cJ>}sgET1b*XZ#0dju4?ad3%D+&^^JB>bfd8aAI&;C#FK9p5UF&=PFtW1LIqhm~X;^@cb#dc!kAowbKBz|TmDd#W"
        b"&qR!xk^-^Htn@>)uGn4_z2pj;=!fs~gHi$kUea%Z#HE&BcE<c&@lnfb3rpi*k+P{14vStG^tPz5Ex^8!jnKW5-%;Cdb7joYd"
        b"j8x0njq-1JRDHRmLBV=PI%nK%9#@M~Wn)JSG%;-`oT6YXy0~;D=_4`;GMV$9nWkcCX(a@qN9>acuoKq<IC+|+UKRW*g|M}u*"
        b"8ZBR?RHDc6rh5VQOF^N8crDN?DJn=qb;Jb1A6ccTu(4KD)`3-xcb1@}Y?zGa6BJ)iogwjqg0=ZX18x)FZB~A2!+YQ2gpzZj*"
        b"?L?#x27gC6p%vIl6Hu9AZl_?DjRu!7PV-5U{4QjSw?YTtpAMQ6Yh4>H~rD{ojJzmjGw#%{7-;TMMstVrRj4=8Fk<nK_~~sM+"
        b"E;{T-m$N05v53jog!;Cb8_@@zbF_#z_tM3GWm|6|*>ZV&x25E$P`@+Zl}VJNenlYqMT{pZG!kVgycMd>T<VFW(a@@1~brr7T"
        b"HDew~B7;Sqm}7Oi+SDPfHXVo^=oCj$yoVh`J^Dbv}nfrSCc38qZubM#^-yLm~OH7q<lwZS_|^n@`BeOGE=9s!K=IlkRQFlr>"
        b"Xn+#GyVxNpMRTzyF44KfUi~^-uww0L*gvo60J)^~Zesx_`ajg42U?ljVm_Lw7n8%S?T8z5QJikH%RNyF!VPqUw=mjoE8U>bK"
        b"?jeWIp7hzGNS{5=`!xEqXO;RF;3Z4Y=#VcOod&25+K+RnCq6&BD%VYNkR@$+*(Ann?gsu3C&*+W=!dp-SqDCJ*32XAaBqmA+"
        b"LuYolpgB3=FRU){KHBhlDqp=7V0TVlXvdwVqr}c6CkVgPKH%eJJK>@08U>iP7YyDk=ntUcWL#K$1AYZ+<1}MtI)vh0se=DG-"
        b"HP~{X7(kZv<;9T^q&N4`uZZ{fsEF6$zr^*g0t{<-mP($GJ<aw2BG(*ZsP2co#a)=DGgKtk!HJJyE^Q6k1z(67U%|8IfFc82G"
        b"S5WFMax%^vg_0wi_Hf)^np{%wT*jZ&IzC)4Uk?M7Y2(%UK6OZxBUj1;|RaI(iuc_3*yEx$<bI0I|>w*UXD?f?A@bN~HW>J5|"
        b"hKCK%{RMUwXjG~}PiK`UqONS3;*E}%<9~-m+G{}G`%1=bfbKAZ1N_uOU`3mFNw&=o=p15yAtRquPpbDm3(v0111Z{LR-+3||"
        b"Bn^stQVREWcj7lE=*KWTOg`{=oWHy#^Y6Ae1Pq8)$x2FP-U5RvsEV8!oXd(7MLg7v%yqx++N*H)B2T5#<mM$AkQA9^E+E2u-"
        b"q-?A1lcZeEPhN=aE`Roy*lAg`^U<5515A19gFzR8wScv*9qxDZ4dqwNp5{F!{gdn$Zc>NZgvzroNZAVz|rW=s=8if-p!*2pc"
        b"Ign!CK|0<Q50yj>p<|Agsx=TZHl50>NqaZu<VF3gnNVcXkTe<w&8B3{p4AjfFy<CQlXasEs0)Mrk^NObzQhQBzd>COI=kwog"
        b"!-6IT$%X+IJen8#?L5x@Nw8R3JWCXupjkqa=<TJg1yPYvRT1B6}$1Y8TVWB0jRQPQ3)*^0C1(%?fGG)9BPAd9<NUZ_x6D0&t"
        b"&!Bh?LIaXSt<JQL1nP@*tXI4rIY1eym1P7OF3x427BTd3U0U7k4qKmq@1o?X)n#o}r_`k{m^gGs?U#4_T4Ls&0$tzyE&QI5K"
        b"ToyUo=x;G&YTOO}4x&CGB90!qqCm$5h^5%OSp&48zh#=@wL=&^x0w@^d)!9J3UQHmn$@fO986U*F{o9?x`lk}5pVK!&(A^)#"
        b"1T2RWdi5Rn)MrxmX&-RA_JNTX4d{OJ~f-yy9<$547b+}-KZ8-FdKbe_M}R{{r%I;*5NE6+q^zA3ZfyCJa3xJ4I0m+Wxs)F-h"
        b")O~a6F;~XYh^vt0qnbU6a0ToU=IQB-g$4PragVRzjzcamuxjRwawYQOVz5x+D#~GfODh01%v4QR;43<HV!q6Y8na+s|mSwdB"
        b"`}zJUG7EPeN<6oN$iD7xcU6{obAfi7SLAdR2+^*~Q^BQ-JnB5MsEPPxIhuM)B05cxJh;7H{lKItjbV)kN2sG~XtukKi9)5xN"
        b"O7U%^TS~lFtXKBpfZWR}JRA*iZc{3PA_dXZ0ZP6X|F@!L?VjyRnol5F#FCJ+XK2g%8)`?B~`SjhU8sTt;ER7gp&#Mu%UlE~`"
        b")O*UK%#9BPX-MVOGAEpFw+E1(UkV}%GTSi)-{%Hgt%S@itbGFnVv-wQg>{jr;|+`34(rJDKv>BuqTY_-@mvZ_q<m~K{m+nEl"
        b"r}_)`o%w?#L`$#98s*9Vl49ln}@Dok6AK|?Slmi)7}Z7+mQrByCartN(dPiZ4KZq6nd7x0eq`^fH4n*|5Jv>MbnWbkSIz{qs"
        b"T3XK8JV)2hrQ4hwSP|@h%$uPmQE=w<HR|V1NDMB9t6G7o3;U0lQ`pvq1bZvNAikFbU!9#GW@{%sqt^@!=yBz4xc`fU8=#Uwl"
        b"Y-x&g!W^J}p4m+pc1PhGs3WED>ubLKy0;X7=aSd;NNKChgU=;q!S&iA7Kz9e>%j+3%yDghH%_AaT_fLN(a4`7gB8E;}79R#a"
        b"&d@bY~Tv-$}l&i;PrHg^TOezDym7;*6`s)d?_e9S_2!>PjZM{>;Jy3X)OjnUL3p#T67xk|*GNnnGH0T|VV;323FO<esN@@3M"
        b"kf$&<1;yBC|AyUi5fn#e7P7nl9npjV&E4_hGqqEHh>gHN8Y)nGq`zsc>+*&ea2seC14C@e0nM>Z=G4`KS;42M*_v|>LkzLAH"
        b"g5(ZwU#9`@CDMYYK#PJnP8A1fvqhzH^UQ2#A)=nyBeY$O^d8BKc%RB-iA*BSM}^@Ltw!>aDDl*P7rQ_yXk$wRWqVhh3sDq{D"
        b"{;txjyA}jOkffiW&1k#|X93c$YJky>DRGDoJ{sQGGY0$UfJlJ?Uw2`NJX4ByhLxs%}-x?i>ZSvD75DXfUn-0G_ZUdU=uO+6t"
        b"+M!na%!I0w>%I=<ozbC%)}(F^w-B&a6wwBt2|`W~5$b8w;|DKo6H9eZE6u<-TUJLRi8g~$-bH!<ce0M4Hvnh2B_sMl@<>wGv"
        b";Ir@s(1{h!HIu%9&Uxr`n*pEwzHTj4TI+ymkDjy=YZ3=(y<+Cui_`vxYk%Pt+`%a?){$qSDyh%`m>4mC|0a8nU_zhjT&{A&3"
        b"%t6}*!f*ziXQfQHAXSmmPhG`sjWFTj9%>n680zAflSIS-xW2+sKYy^pe-eQHO*A0NM#w<w*V8d<C_Gs&A+a(M-3@)nvGzIGs"
        b"&T~{hh1H+p&{7gq4w{<z#H$m-M}TEJ_``GLL96z@xF3f+nXy{yp_L#Ja@6+pqm2e^Hfolb4#qNLWU58FnzvfiijhQT$1cmJc"
        b"*N1!xtBaC%kGYF}WB(SIl)LsuXs<+D50R!pI$AWvv{UCFSpb?eeZ!s#Bka&7iTdS1LeBFR+I8-G%u8%7Fh;f1WoAY4i{Z)1W"
        b"nvAi^bjNl3XN&~(0%$#WYLFw*P{+3vdNNUlBl?2rU#=5dnc2f<0`-i_Z))g9s0)iu<dQ3o(1wf*z|j<qMkruS)y)D==tc!v*"
        b"<Uc^*>9%&y{+QK10fDiKxo7)NH`Uh1n$%z~9i_J!D0xr}qowSJi?U3W*Wf?RH;dYEVXVyg|qL;PAaw-0OCN7-G#(F917zDPH"
        b"0_yo0mE3bN$$?Q`naUr!F=*On?V$5OvU~Qj7UC8;{@#3k%Y(qILt!DuOH>SMxjU!(hv>Kd>wHLhwweCZ=vIP+@7`!4-R_D~u"
        b"rmOqz~y_lr23f<RGQl69$(75Uqx*Jg}Jo9E=@v>6+1cY(tyRkvcts|$9>wz@QcvBPg_Pw@(O0V@9*~t7&h7bzo@<#+!{DU0%"
        b"QiTCM8Z_*!>YVDG{k`^Wi6r+LPclVXqsl^8Kn(DMhMWyc!klB$;CX2HUVnYB6GzpVs0`SF3z78cgm2+Rq!7$3hsvPK2o@J8L"
        b"J$;?Z7EXAIL7FT%SP|8Ip%O{orQv%)-D$J)qIZVTTGo~7VoaXD4!S>ca>rS_@yx-tD@@K8~5hAs?-T8TNxcNy{w0>S{|FU3|"
        b"R<fk$mce;&Ta_s7*Hi{@P?Xp@lSpZF1te!R*QTxZo(n@h=M3v`z`>24xR6Rr;KAT&sp?&5nu?xr{h%3{1VNKrWR;7jffL$8Q"
        b"x(g+;S2&nas8JEoWyuMC!%(-AV9nUwz>{7^MK(`%$qg^-rmrA(lYqTNg+XRsl091lOQ?0uswV8lX>=^hNM|bu-h`&tvu4{Ie"
        b"Yb&wnW%{bW0_Y!u(B4&LsM_Ppp=(db1P7lbCb6ejFH9KNNW4*IhY?bYg=F_3^?bTAmy)I1Cmx2eh_bwORYQClh!I@E*Iet3+"
        b"XCjfA$C`JR^eZh&;=qdXO!Yg+K3mn#WpYDi==#063N{C96vYt(9uUK};qH(NW$&IsAM~qKHPjSTMn-KeaGT_TT*)pfHSCJ1#"
        b"(etB^a~WpSNra`779dIx9uz1kTLd|~q}fZfLTwsG8jTATY$8X9RsWn)+0t*0@ne^W{p{wVf#+oh1V(Dqiow%qk2>?gx_h!Zf"
        b"GV)q<?tV!axf2!1sI_#ViZlOJ5{Oxf*^$T$l7)yl>*@zCW9Cfa_TFeJ*ZGF)%;)0gVN(#EwJn*8mkT6_2<>QbLu580$Vwvs7"
        b"u+}8oJRW1;%m@b<b2JE%^KBNjNo4u#H&w_XncfLWEp|tr(n^uxka9_>oV{b|d?{fC`Q3b-g`jaic?C)4G>yk!7H|d!W7wE|I"
        b"%#;SMUa9Z)MB_&p+x@{&XuzxiOqAmTdom-{~)Lwt$8_+?LUMEKF>>qi+bSYz}YU^XGp;3e^4Cy4}R_Q8}y#lYhQ?BXSKL_OA"
        b"XH$t5e4@iTZfw_DnT(IoSBfzTzk~V?T|7)bOVO0;0wxLYPJ#6-6?erJ>^2cTR$>XGjUyA{GpA{`f=q01AKr!q^}o9-KwmaA0"
        b"iEc;;5w^5J6m8O0W>4+m*Xea&ir5+GP!)=KMv5V&vhuddkQ6WVs4(-^=-A0!~9XknrpP?IaTW)XY>PbKG0AD2}T4c=OHcRrP"
        b"oe(NkuI|Q^V@(_<+l~rRq3lFVugy&zY%%aawbg4hrnz;qv`G6v8U;Nl{wV#xR9qA=v4(;go+ph26x+G_|FGU4mm#ez!TxT0b"
        b"EQw9DC^fAp3OG0lv6qjei2tH}!AFJ6?ER4?H{+VmY6z*`dkUZzW;vu`pH>UBqp~c4Za5x$-D%R>9C5u~xwd@h@15YOh5QCuE"
        b"H&aI(W~Y7-S-x8Ka%%(DEm4i(vezyBA6E|NJXK>G2!<hV|>Fse;cn9yuBqIn16YkMv54~YyRqy89Ge{?bsL~r6Pv2c?z|*cY"
        b"j0`Hte>&fHbrwxFJ`W4-y$}`zg_GI&D1!Oyk;0=sCqq0h#>A_8jVpIy@o74vvKf@93l*+ePnhQ%}mf<UlxD{>EeSweGYYs(5"
        b")hye#{A<06Cpp)yH!G+iBAz#1lanG2tdGgmvVwNaAyX&6wZ*TZurh_kdP7*$eu3x}o1B5HVUfd8=Uh3br3kfRfJm`4v7Inlr"
        b"ODvRS(c3ySlB?5yEXhlCQ9yz$ltHfJWs2frAsWq@w99TNyXN5v~<R2t8#=#kJH~NQJCwvO>jbBOYTLleP%0%y>)-1JcY@zgx"
        b"sGOyAsj!I2e;X;`YacUj>HY@)m#O58ZHuG^kd)E+>N%(X?Whs(()U96Dlq=@nKX!(@8p$#%HGmI1QQhpuF7%e=;v<C{Qo$9K"
        b"qCWD#z}_SmLJ633-ep%9m4{lZ+^dDSOI@uT&M8o%P9RKVxthzt<|R``1K@uO9EywM^mKXXG||_8On;8AtDom2O^E+?~{<nA+"
        b"eSy`AVoyKg?Tq!|}Cj6+HISq@SEiAeTvaK%+-`0a(klHKgeub~oQ&$f(bP2W5+U3Y$J4QQP2yergVBGNa`y%}!n3JxQy-r|%"
        b"^u;|T(^0*>l7-&>-%W~Lj<7s1{c(xNj$j*OmrS$ECXy_4*h*5A<yT4b?f%EXwP9dODout2E3$!wrt*kZAyrG9!llRZS$v${!"
        b"5mXrZ~Ol;B_wO~Zn7gON|6HM^wbjdg9u5>1k22G0xW+*;axQpFogdH-psvz(!eLuaK@#@!Pbdp)0=`;hyyU?kL`v{##+xCyN"
        b">@zrmvbm|7o`u4HB$z8S4*nel#0AILK)(JLB)cpQ^xgh27DI*i3ze9ty{h2_dJ(UQg>&7%?skmJ2_}DwR<3wD5RCoDVEwi-^"
        b"tZ?5g@#?{ebvjIBT|1%GXzeYWMFk>&dV(c^yfoZgH@!e2j|V~>!)K@i?$`Mf7<O`rUEI<O7-_a%ex6yD>J$6Pl6Oy-&sYs!L"
        b"!$Rpum8riC<L2fV!XCaN~^`w}hnrmVqwDMJ7-%Wyc9(+>1j@H<D-1Oz27H!dVLY*B(}x+EznX1;sVKGLE0NQ)7o=!S?x^R{$"
        b"{C>FuZn3QKNs>;mWo*H&UqA}J=&ZyxYOf0LM4-Y3em>&2iERRff~^w$*=J)ew(+z4E2{Uy$6GgRA2VLU;-UI^}d8r6wF=QY&"
        b"4OJZlRH(ap=5};LnSJ+Fe@D?EwXFL|wJ}+ibw}C%w;Pg)_rKDx<&s0nO0RH62y;tVS?85lvj4C%ku%!-<W4ywl>$QeMpG&2D"
        b"0DJ;sm46S@(j?BJmQ)sxa|_p&8aQ555GX(=-dXwQS1%Ok$n^5naK35oa9j(~))?$*P6>Sazh}#j*F0h8B?9#XQrZhP4Hzpg`"
        b"=pt5AtF0u0Dc$<2f&U(DV2jAnlS}&q6$S<nXH&gv6k*f|KwxZT;jfS!3R+$Ls1~c?#@rQ;avLPZJ$8HKS*X3OhC@Ttebj$??"
        b"`tRckk+4Da*RU)<M_MSv2oysFMmXz8GQm&9rXq00GOsSjpSWP1n3Ox}cJ?Uf>2Zo;A*<;i~QTPFsjEhJL?Dv(K2DTM<mY0)s"
        b"K5B^KLrKMl+t1*<`@vo<>Y-R#1}Id#(XC&uE7T~*}h_0s7jh@j&!U$fs+)*{R_{^d6KDa5Ok2@vF8?mpNnxq55A&<XC`^m>}"
        b"D>%8DBdC<1Nn8k%`V>y+i@$5@Zj6_b@eW%KkepH5`*KnVW$`{EA?AibF8TV)g=5yT-*mn)LGQVWoT+9>bBheB|y$44;UJZb#"
        b"S2*;PIjb=J-#}_GIk`-Mr_$63a7-Bxl^KU&ZQ32N$^dxxKBRw#gpsrJ;eW(#6k#kK_r*IzE`3VO^L5HvZ7oE#=p`5A=ah@<7"
        b"m(3O%lBr+4G6Y~ycX}}`z!7_UBoQ$j(}iTP-@VE5&qD8YSf4Pb$Y8l)nJsJPj+psk$IAW{@tPNn(=5zK2Vv15`Ya{J?9x3kA"
        b";SEC3|iuV?^A7D0aQ2=YO2aI)sFcNS|e^U=6yrXzr0ei?)IoS-_bTH_UZNoFNOQeMc>o|2}2&j|&)n9}j-D!@KPpE-_sC+Vh"
        b"9LnH_WsEQndCt9Vm7K5enNEcP8~JWD}^rznrHlFt9e?Z~*ci2No+nuO0X%)?m^29KbMokOU#p8&w^mw(ZQq=0KZl?or@+J0&"
        b"*&gZ=Ky)PGb_G9@DUpCO@XpUGU$1<K4UxaE0Jc1VHqxHP5TI(x}EA?c}V}2_sZX3a<2g)1@uSDL0wkiysNl)oRomJCtv!1Hc"
        b"js#lTfuu5QW0c5bUN626Z(JlI>4+_Ach$SR1WT~LOLED8^`o~PEvO%R2%(xJP)y9Z)_=2h&X7i{u>8JZ$}Qo-PMV(k=|v%uP"
        b"f)d(+tF@1jipUXT*t37ZevWbUC-dBl<89BkX!9={~aY{C89LCWF}!VzOs~Cji!5CMzv5Js!}~rughMZ@-q))Lt-Hz<?8(*s~"
        b"GBzRsqZr5&A1(j8!&5)nmF&7k1sBhU}M(JTcq67hh6xGi^i^>ILcYuk?DpYBEM;E2m3F`V&L1a&3k~dva@QW4P9DKDd<YJO_"
        b"ae+6u3@j41h%FJX1muaA&=bMane{g0n^TA&Az|G+mn5mA6x;`=wZi+ZR6&hLj@f#CXbTxToRwdZl%->;+Ol(3l{n3(!d*KIR"
        b"@l+Qr(>w}VHs5!w995wo5zcn<ir8x@L*U*Mh$AFt2hp?nKTk!?};0Dr+7n9;bo}>|YnVp>4VB6mjpBD)L%p`}Aw{c0PfiC@b"
        b"<@^N;3LP0xX8PXLz_aglFZ`hdK1Z+M9z=(oW<PPc`70vA;~`6*sNTt8oYB})0Md$@hP^LrbjAgq+N3Eat{945)x$K;M8Nq8n"
        b"9)!2pZNy1`&pkY2=&6`ltHP+$IP8>{9tsb3zzAvJo~BoV!`KYIpfZoj1<qz^UbLa9)KZ9=La^c!PiBB1K@#OC<O#3$Ybdb?3"
        b"S@fTY6*0ei4&0W!&X&{XJ=bb2_t^053{TP8ea7@jZm0!0Ye<;{^QwOm5I&%po0?ff#%j4qsxf0XcT!vr?H%4#0a{%ex`|I*5"
        b"0cTNgBz=_<cP9kQuK-3y4|+9`zZJ;_P!d_)x<+!SVgSY#C&HuqptTJvjt@g^jVIqxPkq8b0WjC@S_J2r!Dl~JsIo<#}6<7L2"
        b"c9d%new?OysY*DGRlhGnT1fWiWi#tReA|INs?rW+){2Lxw<EuYE=l}o)fagMkrX?&UzRK!n^(8r0#URpv72S9eKzvj}D*W+f"
        b"ZLeHXlfsU4k^J`b$#PUb?W?o6&^tFdJVB&cdd#FN_$eG~zRFbAA=ozwdwP)#2!#IPun87{)-0t3f3mZ%hr;Ft7=6#TjE?`m6"
        b"63y34u+`NK&I2t-eFP(Lb`DWJ*y7+k@v*dvMSJv(T!g8^d?kwnV6Q3ghg~WYRtLEmU@A>%-*8st%nzg5??`-PdrybIwm^bp1"
        b"(P5bzMsYF&7zT;y)KAR!(9ottbqnnDJBPr?jSQE7-B!-_<(r1D0)i2F=Om6A=0A?v0I5wvxHVc@Uj_@|aLgCm<f?X4q&tfYS"
        b"^V!{Et^W>&aNil<Dj*bxJ^lc>pqU6>S!c`F}*${qykj#kufZ~Nn)p;vKYp#w3vkGFsMbHWVSacZ?@vYKv8#8i`B!A|jw9t#Z"
        b"LzGOt`BbF2k?AXRc?WbvFaO+})cxaw7Rs$%Askrnj<Orq5LM~Rp>8R@PZJ%1>ChXMcF|2Fs8A#JWV?$-x-0>5{a_syAvWRm%"
        b"v{+1TXA^QYDBVRBO2gVBX{5k|qFi1S=oorV>&g{L>%iinHk(O9FuaFhvFclo^8jJZI*hli&go=*#wLF6iRi9wI@gZ?SuhIAz"
        b"{G%-a51Fs6TI@a|N4)3-;ZYy@Ay$Z8hJOFrMfcNC!7m>M_Ikff`-AqeZnqvMXPhZg{lhn44naLK{?t&6C#FBgJ}}+Lz$BF`l"
        b"4tk$c(fa9<&zdcJAjvd?T?hD@C{7%HExoB|b%>^~iFznI!s!NuHYV^Bq)EzGuk$C+P%P1>{QMF^jCsb;ukl2C#1>Wor6s*Z{"
        b"rmCphnRvVlyAsmLqD7ML4_*id1vyC;SeEvw1@T@b&SO5LT;)-tC?nX*ZLUYbDk5dI=`={2UJ_&BnMqKvIR3!kT(tJ}S)g4Qr"
        b"55B58%8vYM~JlkXSE`TQG4-R1VfJD`>{_{M{d#cls#jTN4*Y*s#HDyW`V!K949!agT#c<B^ylRZF;sjJX`kj`wTk!V2e?AzI"
        b"eu$OywQUQXro=!iej$HMq5gNUi62ubE8>-<H+Q}wL)gUI?zPTYXfpgLAqd0A`m(d{#mL!d*I4Ow6c~oJa($6xnBv<r(JxvaX"
        b"yaE>jOH83=Y3~W2F{gtjLp`n5uRlX{<TYJj@=ZLZBw`le8b=r!FiFLMv1ld)d{&ZWl`f3$)e>=`{B!Mq|Ur_S;*hx4+I7oJs"
        b"xvIx!N)A_ed^>Cio2Pc`J0GV6ftzf4JyjZ&)>kNoLXZ%I2|py4Km={f{ek)Xh2ovK7lj6$*}#!zpX{D0FYmHDd1mWYOR*D|B"
        b"~Qs5SN_jrnZSvvnsS$Dz?_2YZx0tUm$}zc?cr{mJpC#I5y86GNcrwgSGA$-C@hH%$XGPBjX^UW#DDX)u&UE3#qL20&eCW&af"
        b"(Hui#mlUAAHEU5Mxd&BZ1z&&t$!qfJHD!c_W<jkWLb^d9U<mOPS$_mBMBlVX_5<mMKF*p{$2Ijx7BLvPQjx2)!r(&Br7qvUE"
        b"(xzx|zJ$OFGynz`rny;70J~uq>$ewzX>y<RxtE1~Iw)zd1&#8yum^@lg=q`<MBx^X%k&z@s+%2H7W;nWVnK$-h)n%&a22yC@"
        b"B3-1u3hgh>lp$X{MFT%TTPA0(u5gVnVSPq+t$^FpQ=;pzwi`8*(v1JMdW0fEuX0oMFWs%*4CA0k0oYEBleO!n#ZF7KtPhI&4"
        b"1ksQ}+1aMC6}|p7+(aqE$?enZ98|t<h+G>2in%h1@9K9eY7v<zw^tHPts9*MLat5Z`L0(K+`*+xw@`pjc6qK%FUS{QlLgd%#"
        b"P>Vc6k#5udH~oERo?Bn?e}Gh0fAqQxz}%Avmcaa`C-SOV_p{BbI*4+5XgS5s&S!t!>`!5wDRY?+N(bZs9YzmejzAg&Xk4YVn"
        b"LqK#W4g}8BnhyUB(<|w(^racp{@^*cEz8C-j>g(6TjLj>VB#VhH_4-O*GTbPakw&kFD)@?O4CbXqBXfK-CSQFy)aEW_oB#yj"
        b"hU+Z6Yt!VR9a`?w`72_JtnhF*(N^Eea@k+O4spw~-bHju4^Q=Obt7On2vj5q*x(e8Z{yiwMy%N^r^120c~0Rlg%s*y1?LmsI"
        b"Ee&8h0DD}2Fs#GuNzUo^C4t@534I$Q-fsM#^Br8*KGk}09;vJdjj?4i^wi+^C0sf$xZNjy%EBruf>-Fx)LVIyqV1NL<7t?8W"
        b"j0d6?fhOpC>@>3jhb#dW(fCVShMqOSuRzg@QPcvb-lO>N7ad3ups0=dWHV)ZnzQ5Y)uoezb|LAnQ0}(P>vgJ}ssM_Sq7AaIW"
        b"toe1)JUHG)D+ZV22FtA*M{faZg7C-%=7)VJ1OJVkLZ+IIn-NRz~*%E|dS_?|f0-|levz|iTb9=ES*{9*>1LX+O`7#{(w6Lkq"
        b"=FZ!scJ-t1b_6BOd5JEfC3>9fAs2aw0xu&R}LJ2(@Awbz8?NSJYE43+VtPDv1C*ya*z5#~Qm`ygyCr>&TI?vw&6dayxhhBWL"
        b"NbJE~Kms$kW2ka41Ovy!O^I)o890wd*%x)C?JQ7NQ1>nd5KF;%DP|ALEA?k5vg~nn{POrri#^K)0#U#qlOaBYqeNc2bRQUBa"
        b"G(54gEM5N@)!>HF~Tt{G2{-S#Ew7X&}B`XXE>0Y-b!$-9Y!CyI9RkbrV8K`R(JfHOEw(1Sli3L3;KRM(e2R3N6!IM26TzDyC"
        b"xM3;D$59Pz``<`Oww?00B~Cx)YNFba_~v;tsbIN>Pi+b7ns#_M7;^0iSURq!0j%fDwJ@u<aJNQu;h;TxvuJDxg4|BgTN!=`<"
        b"X25(fcOtLpY9whvEFYdhoRSS{ef_Q{CYQG%V~h|ArZ#?@>d?LKNqxBA;gJvdRJy*mb6CKpyE`gb~r&7`M^JJ~JL$a~q7Y<)<"
        b"-(<nH0$1<1UBnSWp7`BMY{gqHFO51TT_+CO?ih^Fi3w=9te_j?%c*e&UPq)V&G1BfqoL_yFs`(h~{+cO@)_G&b{52f2C(%ID"
        b"^z)2veJ1+b;?sjjJ8HrA&mlWb%fINuzE9nT?ucj_#i6SOvg{sLmEpr-=lw)ocTy-t0)~1!4JIIt-1ZRGn7{xRT%YPjAA8aLx"
        b"{0NTc&mR85I*TG5BI9sV^Ok~pO_ne>%GR+&$hn}7GrkQ?al7{o;kW_B&Oks){vWW-0JVWaPMEqKC1*M>0$30nRkw-FV}(aR<"
        b"MNh^~c!(evrDY9(^M@C(fFq3i)9!C#MJN<68J0d+3f^eFNnS?^erm{H&z~HtrDY#!hj+Prl~7%a#JarS!}!T5qX@M8Ie)5Dt"
        b"I<00000"
    ),
    "white_fly": (
        b"Qb|Te27LekS4BclR!}%t3IG5A5C8xGH30z4002QuP)H^=00061CnQMl|9ERer0x?AW7`HJ_kMgovi%oKwuXrQPk>$dUY`-cz"
        b"iWl4J<;QP^I6~@vbGp^{w{!54d?2>B(6X18pb?+p*He}AcCtkJ?csVy|>n&TNQtJ)N?a4nKy|Fsy=kish2#Tbp$|=l|bcXYe"
        b"HoL`9^E4B1AW1xv1{B71;0la_)xT0~Y5PZnU%cGwMq|)lu44W_s}r)iFjY1t^($(@dZ>VXe%JShxKf8o3KyYt^-h{>FG;mfA"
        b"Jn(NithsaD~wk9dKft~Dq7H)o&cVWm~J%wiNk)a<`mI$7%&$GtI2ivns+G}Yf)0A1_WTdVSf%<7tJ=~|0x!C`Ausg+QrX0Fp"
        b"CGb3(0BKMKtt+&;C@4%D&2wFw(#qyl39UY#hs>-58gjQ8%F7`3!yj@F=)|&MZdo8V;F;5!nLjF-15wTPg@<KsX3D}Ig&-3i&"
        b"ImSmpRRN@oF~;8e=&kv^z8DPJwh@$sKkMD?{uxBX1n_xkRvFt`rN%W^fD=;LTPyGJsBt&X@t%4x&G@l^oct@GQomG~oO^4Ug"
        b"=(h{Ev{*No(t6P&;=Qgow5ZhvQ(R9ZEArtXCCV!>ohepQ?!C?r=ePD33;vuP^N~Ccuvhm%0PWnP>ur)^&#a6g>;p&%DAd6s6"
        b"e^u4b;W#t9Rv|^<8X}FMUgrWJ!`_TSQg!G*9#YpL$#Lpm+0F?-4Np-uVAt<hI$i@Av<onMKhGEm@W+l9?R`>o&}3llEX{W@b"
        b"K)^I&F%a+5NIN+E~AjIwOWmSy2eOEdrf_rb1Y+3oo}A|?Q@wry)9NqU}N5gAzw!^|_w%#0>_bL|1_0gSz5qs7e3%)HhxV>5G"
        b"iW>sQ@{@2hig(ADhkBA9iZH$rt0m$=Y9)Nr`wq+j1q47<bC^RMj5TsOTrwXn4TrS=A@~f9u%RLtz{poX0K7050=!Itv?gpR~"
        b"5&;kZq?yFI8-$E93dn~(?uGzORB-RBGFbotfTSD%m}|G*@VZyO@)fV>=xwrrvB82wkmkCt_3ZG;$Derc!TTP5W(`_-)Y}Ti="
        b"-ygTP}a(y8tt4r6mr)`vNcIM4<Oe*xbwQ+*T3@iil&D=lt|NoN=NhXsZV_D6Cb=khB5M>Isl!3H$cGJApejIsAhRWf!L)_8&"
        b"D2FuwrQQ#tnVlO#pqL03-oQGTLZ{3Y4x;pZL_%PaLWskN{iUQ<m<?Uo3H1P=2r-8Y%&hT{*OU*N&bHP=g0Wnnc44WTF58l8W"
        b"5|a|gcg$rFf*v=_1K3>u7f{?-<t-~|Eth<Zce0Q79$x@FU<LI%!xu^#O}T(QAOa{wWU4<ZbI{7=T#odW@ftD%hYC+F7GGc>*"
        b"_ur+F_J!sjq@A};<vq0hmL)6!0Fl2*Z0GZx`0OVz(*Z=(uJu-VUpvl$1z~71EBJhOxu&%<w27KF>@7uqz2|o592@-$^5W`HG"
        b"J78LX<RbGc-&X;0XH)NihLD6`i@#d{Xyk$P(Ei(Yb*(tBSeVLO<^l3XwnO@sZ-1W!h0zDS*#A@*e>si!z`(9sZ`#xZp9BS4f"
        b"WwE=!CBMa_OK&}dgcZX!=1JNpK?F|hDv}H`yaZcA8-jtrpxuDJEMTcK_ruXgCZ0<`fx|j6CnO%f)+J!;QHJ555Xs%hFILz!?"
        b"+)(G}PXz2;h&{FT`JM3}Rq#|GTd5k5nZ|03aYByYHSy0DQiG0`b-tg&g~e_@fIBDC~at!BtQVB+-z#X5%nd0UiiU2B!VL_Z*"
        b"JfQ}E<@{K>`I)4ub*+Xgc(CP^%QZMn6XYzhPb^jV#<Yk0#g<YAvbEU9$g{O+5s%leuuK{RCDGMgc7#d%Jkl?($yvix$~>_(I"
        b"JmR-5-11^EQhG^u0^|!tI);$0H|5TXBQ<F?WAOrH`v@L*eU7nfE4xD%e2zLU#b)6JIkN_bdZLbOe5fDiS4BYm>O+Bbd83p96"
        b"jA2ZOhe@&>4Ov<y8FTA(x*=aAz=i;5gmibo05lW|J9qX5ykn!Wp%dC}e(!Dla4`+Dg?u55FThCvP_l<j31q8)WV@4&Mu&#{0"
        b"8vkn1e$lQ3_}pcqkm`jY|&#mWGapKNbPy>o=u^z$&y&|Gh~cKe0c(ZPoi)k^TdM;naf-2NC^Pwk<Y;4rfrz4LMB1?_O?TZXF"
        b"RSBjU2G~o(Fd}D+U2zX>x1_0>s?kP&oW1>W-Sp)7Uk@2i19Gn+XDi!TvP5w((4C2q1O$=40nz43<TPLO7u3UGIHo0ab4d0TD"
        b"}<wSho9kgw6~KVSoyp+!I(2kil^V(cCOVfs2F$>X}VnJNZ*j!c07F|=>y6fA@~kA_MW`fs{(|9T_|3_)C>Y|F9(-1$+Te)G%"
        b"5vC9}eDaeC34XSHsUl+tMh`K5h4nsJF6k!~COD~rQq47yz>BFU4+aA56-})FN0D>Y^XL5Q?jtuZaGVXT}T!l~|F3R!Q+#95@"
        b"x_QbG2-lUo<@D)k0LIGn9Y2UbSRxxPLejymy5Su+yz5e3rxa+AG325^4Vw*9!PWGZ3A7RbPrCzGTb0{x#a+P*LZ6#~A=2G|Q"
        b"PbFh@t|RIZmdRu1V9K^YUr@`j=OgBM_AV)6K5|4TFI`=#R=+}ESm@boGHyfyebjkt>bQt?yzB)nXeH7v#lVMz(`&yWG7%HfV"
        b"7a!23&*yjT|<9&%>)jAIlWLMj$T(jJWLz1O##AWOE`wN-}4UKtg?Hleb0W5cl1vH_Fbz2q=YwK|;WL2`#IpKmh=q54u-%Skx"
        b"0FnE)HV>l+4=gros-F%=-96Hfq5AX&>50P@-AhGB43g=lCI60Js=enm`XEDU7)Sr3nzg&`zNu?<4KWH+z3HDd{opoK%rJHPR"
        b"^?l>_7!7CH86A6;yVyuNGqaaJWCi%zy6y((bnY)<Eek4HOAmR)Ju)2^zh}k9>8(AR9t_C9m&|~xF)OZor8qm`^AMC#SfgNF-"
        b"7=i#nwiVzkfOxHPi}MMg;P3tkvA6cBRL=J0vYk0`OPFZ_2&1tK9LDomm+kC`OeSnb*UoMjpmQV6&KOG@MHbo2eCyr6cuU^bU"
        b"_jI_!Lez!aA5Lznaj-y0Kfg-`Q1SxShEy$CnyML*6>;3KLBOBxWbSCM*87#G1DDu<%+=1)Dq-Zr2;w(=8uhlF4fW1UMRP1?!"
        b"W&VccA8s!J<S1Bh8$_LjI<h6RWn}I{eIU?4uL95dk;0oqbxut*gjn@oamyXlX`Pt@pvg_aFc4ijAp@wU+O1{Y3ZX=RP)PI`2"
        b";&pN_)zzOKsga`d_%{<hcO<h=faLW9hewF?JX_X}SPNyS8%dHpj_zX4eIMWAItpoO0x%*yM?M2cq4Y;s|)J3U=}k9<5oaA5t"
        b"rdTg$#Emh93QXG40wB?2WLCd<WO=rg{D|hevrk7KDFa!t$9Oezs1W9%S(GRuJS+hVOK;A}}eer`|xBx?sYg7=Q5P&hcRA{pf"
        b"u*sQSw5GMg9lW(Gvw7_|<y+J60Gzj8h5<15`S+h)xxG9U4es60g={E5n5TfO!`ba1z==B1d$QZnGC*ib-bOg{nfJdaYYa(1S"
        b"4Wumgg{aau_ftV-q0GC!tVA1D}VckfBjq6b-{ZO4GBQ-Hb|zYrjr#bvhWUyVKn9~;&~u|fPe$gq=t5$<|IZ10D?ngXP^F;rx"
        b"F-KR|`axw*=ZiClO86>fQ<#f{wz;@A}pEtU}@p8VVp93Lcgu5)T@HK(<-R2V*WW3W5ePmoBvzlb9|*aNb7qpZ`0?pm5b4!D|"
        b"9xsy`%D$bj%|x$E{Bx3KE^@7aWGQj3kjvI+t~P#}<CkO0~-`~c37bp!+;2r_L$Kxpf>AP90uPkzT9#JHLQvh0N!jhY+*Edns"
        b">rha^Nob3ClZ`))EYYBi2v@`%B7L@^T;nZu#vEL95GIu(BQGftJ4s8#9_W;1f^jZ;fJrH1Jdb8{z5W>WpM;~cMcmKw8wI<Y)"
        b"SX5WCRGAtd419AO>sSUM$6W#h2#}zp^X5%R3^<?%$CQBwV8bQ=0{g}&)G6S_i49-bb@O+8-D+c}ll{ITf`jT#GmxthUYW;!5"
        b"Dsm`(=3X$te*PlF>QHen^P^VlP9ssqMXdx#1f>v*Or>@O}+V>-}pM{EP$Rs(t%tIQI-iJG7lucBS8LU2_OoZYd1dzf+$PxfH"
        b"dh<L!DnjWFp<g?H463+V$5r>HPZFdUx`?F#nlcRhEJ1p0RY#;kEciaN)r;0hGGD`F0Fjd!upB!B;Lb#h`0PYypX3xqGSqXgV"
        b"mTs*s(=S{^DO^4P5}s&{I!trx}sSd%qdDOU*?CQm$dbuq<-Yc6<z1fZ;Mmd~xO5Cje~*BHoi0XzxlXXJhhbr89(4C9Jy!%YG"
        b"J!6kQ~q#>i7tLF>=62!ABi|6xsPl_~m@<}0%m10wNy`#DT=-}CI10Y^%CvHB)wjRlp04-cSJ#nCPfbA()2Ph`5yz@kp3=I~2"
        b"u>nE{qj!|+x(XV6GFM&(LYDV_s2rTik{}em^d10+{#<s&yhsIsA#mPZe}2>oUr*(#fSs}OY&#j_VY8`kjDPUlJsBrJ5P<pA9"
        b"eGdDZ<%QNwvg~)YZNv0wx)Akt2ZH|f5mlWF3v)lp<B_`Q-S!VOv!blx7;B?3ZPQMv$rVl(jZoDtp%y3zILv-abwt)+Vm~^{z"
        b"a9|`Zci&Q&B)50CA8XmJF|iLx6w|uE0wwO(h`F(qvkMH?Oxwf$v@08z$MdTx4gm^Ow$N&qr%Lr$Ijkcnc)JjZJs_RLng~S;{"
        b"yFY`+AH(ls{)rn)feL)SKdku`mzQL1BV|K_7Hva{v(w#hS^Y)iWF|8uw6xn5U*+;bsg!(1SMlPkStBOA5!grl|ie7M*7_0Iq"
        b"Uxas@;_*mF)iaQHkog8Oxv-^6~qd;(ADiH6L>jN$h<5=MffDV8cgrY~(zxRDj)f3z~vE>6hw)SCY+ZR^tUq3$cu<cJ_EGT#^"
        b"bNx{9Hm0HrD88sq<ck8l`*i?Oj%@^hwAM$p@9B?DZol*Ua{VFTs;NJD{-q5!ZJy~%mu9;oXqlj&iBF1b%XPQz%Yj?&3B;Kvz"
        b"jHWrhJ<qYMr+1ai}PiD^2Pn%^vB<~btsGlk%~4vaPx=$@4j6fV^NzYmcL*5U^gCqWA5r{lA3tr0|x@QvZ?mwbX*Jix81OF%Z"
        b"l9(Y{__MVrflT@W`+K|1Z3K)8Uyj|13l~>>iM}JdoXX1R{}Oxbz0P13;EU#w&4eyz$bDUpaI0FYahU;tg?_x;%a4bxURby;i"
        b"<R=o=uXdMV_-OjU>D7DL0Zrh5+bL^cTs#t?D#`n$I_IS&#`76PI4GLMtn-imD}y?E$G%)PcuF1G`i)D`dj9I(|kQO~5(b>A("
        b"mwZs@)p#T9QGxw<+WWR|&(Z>22*B}Q%FnziF;7>isZit2!9eY};BEc(=sR6v8gLDN?)^7csayNI9+sQP6^yTVfzxywgxD&9>"
        b"xKb-b0*i1+4l@tQw9m+6^-_RC4T|E-2UCZX+X*00lfC8oZ+-(73A;0{_cBBPAnJ*EZX*|yV}I;}GKL^Jj871d`vI8L+O6sX|"
        b"NrNOWzHDxh~oP}HmE1AX#poK@GQ5UcO&-@RF)3PCp`-=pu%FYc;cUb<{s!4XF3S?3DAZ&4zU|Qn1L%??Iw`mGrB-CXCR01G>"
        b"(`U7mJ}O2{Zvb`GJ4@mwRAA4M1$Oen|is5A0K_vw8I{Tr_viWiyUFqcZ_yQ!X}-378SIn#D*Ufq?~*>9g<spZDDlrKAF3Yho"
        b"F^-yp@h*#~1^MsNLk$p<q-AT-S&AZ<yh*ewc`%Ok_XZy!7R9CW2thGBct7QkEqrUpAbIrrUu&;fs-4?w>$HB5{E(3$}1>A{o"
        b"tee$(K7v}(QL277*8QHqM9hOTFlS5rFTDh9`%GJ=}yXxYL;s>G`K!~km5D2K0t`LBmn;U!h(R)Aj=+jU4fH4MA0<AC$()+e!"
        b"NoKs*<cXUC9_XIzd*I9myM6#!=cNEb0uV5bSdfmQKt1bE4-O|TPK_L&@xeh4uqcoOq2VCRY+&yHW^fF8vtY42$VInKb>YzLi"
        b"`o~q>s}Vjcyf4tc6xkxa&&NbaB}#};c>8NXi9-301z4n2y>If`@RvSrLCN36TwOC{ef<{a^_5l&v);+r;d)!&(pD4pP%=AHb"
        b"+l?^06aIcLkYf0uX{v3=>rcgl)M5z~IqG9y6)~uq)+>#Zx_quC?VPkekxhk9q?Tj{p15e)9wOL&Dao&=3s*0Ybwv&ee#9pus"
        b"oIelG9;sMLNCTx?j^h;KR^yZ9@my#NT~FI_765QtPGAwU>kjGMV^L~C8q0yL!gi5Cu}9ALC!l}KD^*KP;C`*Y=79(w7i;py4"
        b"{YJdg^&`M}xwsV;#O0~7vdv5LpU`)r4{ObiP7_IGf#1;Fg7}E{>wN~B}Is(DkaHP9HfG`ZdK99z&TW@|~cLZSHzQ0RLX>_JN"
        b"zQ&_4T*=SoWY=pL7X>?csrBUf^Fertq`*v1TkC`0_H94(4}bT=-|a@WzxHNU+X_t<SGk^z0SF==Zx1|>b0-OIx$wGp`3atXp"
        b"(eaks<ppcwc`1KmAk%i|E8_`+S?184!m{v-VFkvs}WyS6y)P^Xzt<J?IwV{rr+~aIXo%krD99I^!8)|v|NAZdZIqH=h5ujhi"
        b"<vv5m!~{O$!v2Z^yaZ3kfeR1%N;Q%jLNj&H(a~@aXek;da-;Xly~I_{y*R)?4@8{6k+Fws#BUW$ahqigW2;H;}Q2c8YdVhHA"
        b">SL;?u-qI+IRmir}VApnU&bMzPgA@>RpGEMfy7gJYXj~j72ZWqLUZiD<pF(x1c@WgLPn-uDkpm*E;bu-BZ0%YscBDUybac&a"
        b"mMyu;_(e-xD#T8#Sx+mhNM#ZAD=MG;OTy0Tg=t}(*AUKI%ld0V7+IfI}FrKbpQ8`scKQ|;GRSWCda-JZKEaYw7AetcfCAtN8"
        b"cJ9I}%B&c7S_II&0O=<HhG8vUN0ESp;7r~IbwPkglwXpmd{FKOK-U)+J#>t<i1AIkVxr9WWr=7&HGDG0&erkuTVqFkXGldoN"
        b"l&!Kf$R<leL(0+COkm^AkqK)hd!BgtA=GqP2%%$D0dt3<gI{F=gGKh<r)Du%z*f!Ija^#x)U2_f;zwjpZev;-VS{es%`+{0^"
        b"BM#`_`%4H_lyk0g{T66Vtvck1Lh8($0P}fD8DpKp;Sbul@Y+c+KOrgDcEMjLwL_pO6=v%WJaNw@#j`HfZC%$+R7J<`gQt$y("
        b"GIKl_`f%YLxNtxjYVbc5B@9FiE#Ngq0O56|AyXQSCLNhn;alf2>30KgU!FM$M`{^W^tytT=LTDcQzIXqa$e)6;z@v0Y!hAlH"
        b"0;u<!AxHzGS&n|Q<I6*?3`fG#y4QYzq78R{Pw*YrUISu(M^@vuUEtRu9&1~Q|0OHVLKWeJH-WMbagYvmbVtn^{5kL*<Lf*R="
        b"J$c=e&cKshFA?lmA4jVDs5g#<%=E?bTSaT84vYyD!e&nd5c3+2#k23{Bwxg_y!8&?+uob^Y~Uvj^$IXwist|JmWO`j|9u7W9"
        b"zF{%tQ{br9ocU16P^SJu`Y;;Hjb6oUV`1eF$dP+*97#S0f^=zkzsmkyQ8Ao2rzc##3!EZyC64q1p!jR<O0Nn06oGhTJ9J^HN"
        b"bl+f^MmTxV5W<AVHVvb`S&_=YmtjlYcux-0Gq{2_O?Do+JbZ5rBw@vZ+IZ=-%xz<423NMtI`FaAYM4C~}yS00ac!D(z`W*+O"
        b">^9HU=z{*nJtnCQf_^Vkhic<j`Wbv1<1*px$okN`RLiWxgRTV<omBBvrRJ(0UKGHVu$Ix%)-o4z;x<$I4T>V(hk0pvgUA8u="
        b"V+4KPkaEC6)w;8>57R#d>&UCh`AmA3b0U*_0`^$fMwv3DlZpcyvc7C$-+(ZBLimENIbrOa^1`$iIoc~fO`+-##RKT`Qg%0wD"
        b";D*vGGcMtBpo7S{vjPOc0}g2nKAECph#Uk2E!CQjIrf|Pze3r0?F7g=;G<WMBYEqMU;Mz8<p`>HCV&axq?mewqBCLD@#s29p"
        b"bZ5kKnq<g)m2+^Y_ody(PhuL97;4&oPhD1`_e5pu2ma8fDUj42+y7{rZV@w-+S=3Bcoh&V5!J*;Y_AZfSvxkSJ&@OCAa~^Tw"
        b"S!$1dy8-G&i&N*>^2#(z@M4xx&CZ=O=!eYlUXLSO$=Qt7^`?)-ng?Z$9zx%}b)q?h25TXagKhbEfq1Cq8hn`M-kpTm%&$AP7"
        b"Qg9I8Tc8erAoUfa^`L~tungdn8im;bws^9}%6I+2nD1u{scWm<qpUVzj}wV$wEsZ8M5|K3-lfRmyv1S|r%YR+O)QFoU)bm(Q"
        b"T?U*i`A|yZvAX6727h4e0T^c!XFm*>h5pa?~PXS6*Uie6@Ih!P?^9!$@gaaTrn4UN$%|s-;$D--ZKZ8}xl`OvhJ?}z6xqxv?"
        b"=CMneF3MCsduJIZ?FQluLI4qYnk&L{#`GR|tnzS2kAM^E1%!I(z;Js@XgwOh&mNfyJrKxtlSgp$$u~w9Ac2tVeI^QReDl7|K"
        b"XhYVL}YS6dqPa_;A|}*+4i*c@Xo232~cD%$@2uERk>SgHWfZ~;r?Y1a71|pkuRP7<me48DTeX}o*>|gZ`DGOK-!aP(i-g-pZ"
        b"f8i{m><Pw9DaFk=pXZWw;t;yO;3|fmDAKfD~{xQRab+>VZ2M5H5g<?GXEhFVwPNf?xtWb7K6=%jtqmg@I3T!R9MT06?Q}CIJ"
        b"~OkTD}BjU<@GvttX-|H)^BhDrB1zx&ZvSE+<512Uz-J8@Tz1%OQ%84%_-P6LX4qeaLV)e59K!d<IJxat50&@Y_-!llx>e7bG"
        b"QHb+IY^v6eC@5M@g&Lx!#V;&)atPd+BE$YGX8Dua_x=%jWY%c%XvA|1!dihWDs#Q|-7y%h(5LcbuzGQsITIUTzXAqIYlAG!z"
        b"<|(^Mw-r0vI`+PyU@KBrAN$IwuA#NVK(41`I)`kvFo-vUu0!_r_q_AQUGYK|Ao2L;p6CK;xcRf+|H=1vkQPu*#Y!FdNEM@de"
        b"Mu!{y`VA-)E+87xw45OpliAJUEL0uTlZpGXX{yvZZK)@ux;!5svynE@^gRQoz0~Bw`}e$=ljEIF;%tB2Hqh4`+xfP_kZwTeq"
        b"y}<Vf~+fVg&*uJoxv&_Q|K8pOTxIVgS7VCH8`l#D)?8X{V-JLic|G{z_~M;f0A?ueX-DHZ!Ck<Y5LzOdA5rW21xLxK|)RK$1"
        b"_+oSkiN`u4kwi$#de3y=UBlCnMl0l=Oc{`*sr2OtPOntS%p$VcA{J&+`%=KIf<61x50oCVRC04OvR7*s#~<;ls`-Y_8nVj~m"
        b"u0nQF7QyBe9^vF85e9pE*FC`=dP9gv@ScAUr8gL})z4ztH$%`fXjz<tzsxjCQgslm<@R^Ile_WCWAi#&+#re6(BO!%m!Ve#a"
        b"A@HHwELcZ?03m>ad~xLQ$IEkvKb_ss>O?{i!md4O3sise#Iw(CyfF~CEKb_9R448M$u!7-7;QKgyknyr2?8Fq$wKVh;3Jj!b"
        b"V!gOh=wsPA^`M3<zJnB?4y7L079p=NXF-z#D>{>|1*W!yi?)sTf7$tiUc4CMhZ{=%`<*bBULdPT5AL%ZKrf1p2WTw<!LT{`r"
        b"=>;pn4)ooGP{O1V}k1YDq_?&}uvdDJ)-1GBEK^p%gfP1i?j`R3ix%e|yfL`0p>#Hy|7dXs#!O0*GlIe{-QV$_D$k<g9T5L4Y"
        b"tR)PT6<scB3hk~KbT?P)b$ZB2~}EFA(toQSBnK-Qia%?ryK;SnGpz+MhhLEHgT3oBo0%6r40`u4F)i8YhcD79F4=Oq{t93vW"
        b"d&#*f2xlfV8=w~MZHAp-NGnMaLtSD&eFSN`6MFh2Svxz_vsLY-$-3<9c_A@?6U_@XVD>_;#fIC7qVpK#%K`hPzf}Nc<%Y%S>"
        b"0wVLR1Oh>T7@L8qRj;0fn{y|>e75YpjV`!y%j5_8R~9;=&?a7_wjcl!L;v)DU3fhTW!q8*&rlK|)JOuAseIBgDukU)pE!it^"
        b"zgF>n@Xj8Ei*FbUNye>$Gt*)(^t-fUIGaE?sDoK#nj@IxHyYVSqA`fB~L&G%P+V!D$c+~LI5V)EdspqH-GW?N5A^puckz~XG"
        b"bCgpZ>z^<!J4mo{n|RDWXq>AdE3UTzuxhmy5-0&Ss3?^l+aCAqf|qA;8+gtJM+G$F_KIG*k_xnNeJx8)`dc&&{tGxL`!ro_S"
        b"6X>Zz<f_az6bYfEb@%zObC0T5O10Z@%P67V2mQ)Hd7Zf6t(9}gdS{e>?-bNB+O+S^aUHDCTH;`zx_D{Jxk8#Xp~zxwJ*09EJ"
        b"bt7G%epDg*D&muFl<J~|1ZC#)wADua7tOO)eFFv!{5P$?I6ZymQDyD3uRWn>Y>&pJ@xgtb_>67z`08s$k^#0Mu?^)ft)TOTh"
        b"atDX~Nz7{%0}@wLlw;k|nF@#q2rgu)m9RuM+dpudary3X16D^W`?oGXe)PIMO_}Dda25+k=i_W);#fF4Yt-A{`R*V6@?|9eN"
        b"Sec{Aplp;r+3y+Z-j2M%DCsoP2k-N$9eXlXAjSvz4Q`jEH@R5g#;kvQ>p6eUAy+X(8y!S!QeKkJD@;zYAO_xkN}-1Ag56+Fx"
        b"DY36XFa+QheCuHmy(mn${Y<cOF8|>SjD;^HHhRQZBWk)t|SiuC%WW{qPO1;S5Oxk8nlc7+O;Owp<MY5TM|L@Wr=OtrTOCcsK"
        b"t-(aQKWdyKGD3MR;^>32SV0fCkf+784<0uB3I7^zx}$7x^yZXHIeZDYF)K=hQq-6GiDNkH-drXbQf=HrA;NM&M$n;yKYKb!O"
        b"xKwy%t)8#JT4KPi6V*-Q>#YlYlj4y|AKXWb+kRRyIXel6oNbXC&{c|5aCN2^oIMOzb;vhM(qd%d55Ux7h51B?Q0l|%Z!6Y>I"
        b"3?#~LYKlM*!+-!lz!=E~>HLb$?GNn;5^oAX1PHs5v5F}HA<g+y-7e4~Lm@Z(dNG0xGxa<HW!6+vSULewtetq_=N=1u3j!dx3"
        b"mN+0iGRHH(F7sPY4X`bL;yv0?Vu>P?Uuy)LR7LseHe~eWW$u5N`2Qabf6{z4ggua62gH1n4mgy-RpBH+baY>!o+{^ijanE@u"
        b"^uOVpFPOmIhFONPl`}E1JPt0|lqtcJ^3t^zW*7mB_3j4;9r(v2Pr=5K5xXy&W>>oSQ}C7GNEj?(1ys9=QGvB_tL%v9*KGlth"
        b"F!U1j@;lb5QO*z`C6eCm_`9;Hdm9z79?zGr=zyn@E8&KFWqNJ5U6%PtJvQMJiqUr5<cpZ&&FoI@UpAP_Q7aUtlAIujHdZHo+"
        b"|o_qq;g>eEzraRxY@9r&4H5x#GfFyJ;y#I2!A}p1zXKE_*UsvDts%1&^pb#DWsmjD^?Nm%C**KIe3&~_)xTO%Ni$D0s^E>-j"
        b"77IvlyG((^`9J;7nMA>{2j11Oy|&ZQrT`7&Oh9&JDIklaf6y7<6hnX{00GBxtv5Y#OPhl=Xq2SZWnKTrsILiJERyHc(WWo{%"
        b"_9f5_b-zm@&?i2_r-<;WnVoNdM6BK{IY<4U_89Jfm#=j{@y+R__2fasf)d?tF?vzp<xW9>SuoYWDI%x&||9#nI`d2T<i;iCQ"
        b"}z{0w9p-+G_~nOGk^)j7>6*f9eNYy*DHQ0g^ldd+sBT-G6qH3ZykO{rc30nVfAl_IsW)Uhrkw5nQbg-(})fUTBuN0!Mjozn1"
        b"{tc7eqM|NV#G^8*7LZtdtw8F)F>5u!**q75eg_UGPiLE<H!I$}npl?QS+L{xSKHyVdc{cD_|T{zK0Lc*p1<NN+BN(@O5lH?W"
        b"Hc;v-@Kj#kbh8Y!#1r}rXp`V|z04iw-7MG6@)>8Lel$BS?(f-GCO$h|wTzs`$P0k&BE)}$Puh`YJVJKfn5rFps=ot{n#iL(+"
        b"?RVZRQXW8NlzkV1JXLlQJW{T@x;>GC;qzfm>G;C8mjVz11Y;OfM~*)Edi6wpB4J(u`Y5qBh(ZbFiY-7a$H!B)a`U~D7R_pfP"
        b"+3>k)<G+d&Xuc922?7nrS0~W9YZVnOxTtYXj3|WVf6K}*G~tZ$B9{7O?Lo?xY<HMzyoTBFbQtAr026ImYD;!XZ?;UJ#A<JEL"
        b"@&@`trf2DywiQi3M;bfUwD)Rws<kl}zdD$s?~tFyGe^!x_|uNvUp0fk4ulFQV)v07%J1)izu0EfoBGThDYhij$Gc@o5*7{5%"
        b"lPyJb<3LlZ&qXf23>i%|kv0H(Bemm`34#lno@40}r^Ww0<_K0of?AGg17-Lc6`b}sf}?h(f89`XPZY`Nj!17c;%T{2AqTp-j"
        b"g7;1L_j9=Zi(t82`MaU?G%PQ|DTVmIi%$AL%^MrxmM@yU`0NoOiZ<>%mGL7w~8=IX0m4S26U%rmD)K_1-^m2akVCVS4)`>!8"
        b"#0c;b0cTK(ApF3s*NFg{V<QfzeDZik;kyIx<WL~_R8t^=K1;1JXiO0VAunS+=?x$O5C8%5Z&o2BlK=&&#aw$PU`QCp1WmNtN"
        b"V1n}S0+eKX4+g(y8C5>?ZqZdrURiQ0FWRFa|#gj?foOo9>VGHQW`@c-Q=gp%Dx++gFq`pnoFkBu|E6C!a_pT0U!WSpa23wy("
        b"mc#;{*uXCs(CMOSvn$)UDf{0qm2XG}#VFHT8R!`|KkyN{k!@0ssMF`CIC$eM7SYa5;UYItB<obTn1zez+i4g(gl7CC1RG#Y~"
        b")Az%?o`VOv3U(!s^HRKUSIP)mE9afF?C;*2<rNN>HV;60wJF>!DZve`8nps;#_0AO~ml92>33zwS`HjUQA<$#j%M^<EwC1F!"
        b"jN{s3SAg;>Gf)>%vb1KbGo(?5%UppLJnLzhMko71Zgd`!>66*#}07U)Gtsv;e=gta1!c@TFuCUhTru`CXBLtkf+(QG<x11O@"
        b"lDRv$D?JFxSsb_Wf|Mkq&xHVlx5qusm2<p3mYuo)0a(&*%snC6qOSe~FqJ8+0m7)z%yxDrQFho9Y;;IpyRa_p0VvaSsFE<Xy"
        b")TBhVk*<v7vy#Td~tT{NFWLro{X1)Zu|!ZW7*eE*gEl2b^`#Lzx*?WgfP_r6$ldrT=PbgbO&?7GAGHx>OMyRuIq9fAUKF0?3"
        b"M^ZljDGJ;nq}6$A%*TtX*8F@q*rQ3uuDbnh}I$4FON4fm)veDKnYR^nlYylWBIQClhiR0+86+Pe|~o$>F9b!}wbj<FhUTfc}"
        b"}`$V0(}1$dmQ+D$je_-NKcSkBlqlbR7k%brgQ^5(_2dwZEKfbx+R8azLT<t37+a53irASfJ4s0xIi^j6HBc%_4VDm6E01aF_"
        b"aV0A^5u5=B=Fr|rREN^TI$|j*qVf7~+0USA7>oP-f)@74I`BdT;Ya@V<Iu5jj0_d7g&964Rh`Z%Xeo`%ir_KkGDLp=MWkS&P"
        b"Xeb1eBcTB3s(|d0FkSeb7aT=5hAHM$&4&@T*5*7Hq0$Hd4Bkq55`s$c_^V&N^u=SBepzIiFaGnVLg$0sm#V~)RakUnH^xT6$"
        b"R{EQ(BLc%+W`;+tM*wzW@;X_D-iS!pYL-9pbnb?@C(y3Yb-&7K7R>Kx>me^e~px<M~*+6(7Dc`I02U;V7=}-R>qV$d$5rJ#N"
        b"0TSL$-u{9)P`ITa%$9Br~^VT~DU$0C3@e043EVo%bYsCf$3vY_ARF8=ZyUx-^~KGEhTlyx@qX%Ao93?nsN&<sRf>Q>_c8TY&"
        b"7D<0~|r(_hYY$5BTN0&qq{L*H6%ibxXKR9q9U0h7FdXBUl6!Pc(d?0n{_FZU;gT*A<F6t;<A;sM>22eKINEjR)=aWoZn1xik"
        b"JMLst<;|btwlj@k8=}8RXa@TkCM!5PW$VGb>-<EFm?$`wSuc>}dT!Bz%S?j2v_~t7k7d8!G&fS>zgfLSXv3nr`K$v1;l5FN+"
        b"++foglrO!$l>mHdZM3pKtP{F7%0<z(yaD2e7OL(d(R%X8MBs5H;NqaSFEO-pFJ14@fw$Zt4OZ7|1q1?^PuL9*jg+1=$za!ln"
        b"YdUIsExMd9pKS<`K3t!WNc*@upJj)40@-7P-=Nki&Jjm^z2B9#Fgh{f8;4UJ+l@X-wc3BVKpeilsdABcSqKQn#amHx3%K`88"
        b")3UDV3*Mto6Qn|6i=00<ma|=K=!eGa<eLe9`SaiK6KPzE)1KjAi`=TWA1`EmR0iztFVnN*O^uJUX?}vue=>fZ4ZR>8<9rx1d"
        b"{_atjOpG-nc<`sT;Ju}WSOZWs>2(35WpAjw?ioD$VqHhBF%xyYm|U4}r-#PNCGK0lq8B=g$Gdnm3a^KX=Mwcbq^0WFWT{c|s"
        b";9N{&Pm(#Vdt+MTl=)fz0NY;v<c+1x0lbpyhaHUj!x*Y^-Naw1r7@dooJRyJlv`_gh_h2<;N@)Msw5`*GW^i46wap4-;?WX<"
        b"*A_eRG;VrF#HCABYirwk7XmCAYt=OsqaII~%BhwezrxwMn^(sKld;nI0Gk~_wUeK+DO7MJ5Tk78LBwSvfhyz;!D~lE7hey$<"
        b"bg?m`MsgY25}mgiJneJnDP_Rzo?T<p9my9-*`G9f=hXGu?ku!`y|VkKCocmEUpL#DmOZV%kvQd%$}P_2wh78{={{!sQ;DWFt"
        b"%$0Pt?W5DeTR_$jlGV|7V~l>ODYr@7SL^qwsk<H0g*7KwL=xv!_P8M4yFp1q6UtE&`WMRwbI|!A^7Shyt?qTKNe9#V>vIKgx"
        b"mMv&sPtmhL#)UV{V{lNkhNu88~5W!L@lsW}2|XKwYxW)hnMATgelgFtCGvxQPmC*WKXSwQ*C?S|J7WAC(gGB2MzST^$qw}ry"
        b";5}*nTB?|Jk#m6F9%l&{~`Kbe?IkC27f~y=SMH~(g$|Hvk#IC6)0~StVlel4cG$kf3)0`HrQ9%HoeNjdc;C*i9V9pa-k~0A)"
        b"a7n>ISU9->|3Hj_&cJIR&c3Dj^NvYj;OUJ9P(fUQFm~}{BPrYd;GGL7j%_n(J^i78pl9m*tl$S^G;Ah6&3c2`*wo&Yl>aU6`"
        b"}tl}SmT9%tw#TkuM6{Y4l_MeaKnjn1urinIE!!W$@<=}{M>3R52-iqxw95tR#|v~hF1v?K=~5@(u9>0wzl@YRa~zwDdb)+df"
        b"DTL&zRiG4*&$>^MfJ$VEVKty#N8VW;VAGwdD05vgC5W{`&m%2p&}TEjP7TLtVY8{FP+Hm*=SadOWWQ(C1r@H>YZxK2e->?8#"
        b"?~Lx3CXuNILnWF)7K<vK6AfBS>)#BvCf=Q*2`p=w889Iipvi2RkJt9H!=wG~^vY1D<0>2vmdS(s-P%z3vGKS3DRE4o!T3IMM"
        b"-)C2^QQ#X9(lhLCEaK{NCCmR-uq-T8e<X8+qdL*c>ypw)Ih;`?~z=8EykH!@qR9Bq6^__80{p@5m23zt`f*zMbr0xzpxgNV@"
        b"K(zdIZ<NB~x<de{xtg+3^SyU90Ro>XY_!!%J}DTqJ#rhvzOVFp!#de^HWK!pf})d8pNoL_O-{WK!ripf)#-&Gq!~!0qMj_4Y"
        b"C8!C>=^y5rN`j5-Vgw)4+Oa@)1V8kY|PNtwym$3{`4s$EXOwERr_P$sk5(6Q~V@h;xBo+o;!>fJp(By)`2hqXt)HD?EoJQ{P"
        b"jsd72jE@z_4i-0CB5X;pDc?02{@teeWiixL@^Xptt;8>s(NI%AcNH4!`2ZYCyDetsL;ISh5Zv4Y?!^Kyck>UylIqGF?XQ|C|"
        b"WWmABrKO_DS=<m&Huq%B<>50PEnh!)~OpZ1wsed0ZFQGGY8&IDjbz9kNJ>tx#2-RFv@ra~#zzyG#wOA?JQf`cwD%eDyu1K@@"
        b"Y>r&~;7y81u@50oMWsU1xQx&i*#G!X;x%6ZNcb!$ioq<Cfdt+?gy?Gu~T)li`+G6pGKtU|KgIg9s+loEE`BtqIKlkC!tP#_?"
        b"u{IY`sM*x8$2F;3x;*(=&v@mw*)F)dQ(qVmqq9jUm&;Dp1gOD96&JVL!iL}e@*8I+7fRzN-#Bp!9D>F@H}pm(sB~$}F4iJ}j"
        b"<~EdQ#A@Zf#3yuO_+;MR8!%$hqoej*OKA*V*B!UJTW#`DHlKe$J1$JOryuPbfHyRdr8nDKru?}%U!|s)WjU2>zdDH=pCPR1w"
        b"!yY@2{D1>ZaS*wWUle7Xamb+3<_sb?>3dYmfh8>j&E;3Cr(FW;mNo3VoL$G!){tpf`rW)Ok97vHdmG!MyT=1fVeb^2IX!Li@"
        b"(df-hx&ANZn3YlTOie5lic<MLN$w>r_P<hrUixCV{;!NThk@;bA>S9jwpYnB>70K6HVE1oI`RiA{l^;#MFClCiDc%%=YC9%A"
        b"oDU*@UuN#9J`2=*&Eta1DShae0^W%lt1>~|TVj4@7<f{u9d15-rMECsc54@U<T~Y9jj|4$RfwH7i<`z7ffA$MuCA?JohiQB{"
        b"HbY_Q=^hpQg7;i56u=9D3J4$qg0rcr(lRr;*5npm{Opq_0l*q^`Q&-BYwTFg{nRriRUEsFX}tCTS`j!ierq~JQ6RWXOdiTyk"
        b"cI#!qYsYG3=}MJ{J^Q#PBsDds`$#iPj-UR#`R6XWJ;5dhit2y+}my4Xo#!pg(65=fX1c^(&SE_n|=4*d_FeC3m^QkPS~Znqk"
        b"PeCol<T?WgSPrUm*5L|E|?)eq%NfwQTZ}&OoS?lv}=c^U4j)fgOGN-*<vb+LjOMFX#djsR%nNRb2B*vK?UD_D!yB`i%vT<pa"
        b"GEEqnqJ3Tmyr<9pw;w?F>ygTL8DE=jL-<+pA1@_=a_xQuJnl_2dw&_|mQ1aFo-0bRQqUvvNgP-GGeto`frH|@C*W@#+t)I0t"
        b"R2|u1|iPy{~2JjP06_PrDpB%~{HJ%oPue-B`gp54!o4;oAShDPT&?N=wQvnFFmAN?AH!3W%w-gkRQ&YXJtCD)-lF>4$_%pbK"
        b"hBWMY2bL(PE|l%!azcDO08nz~^M1akDYgKQ)Jw|JfDU}A;*t#&BWPIw0ddbhaxBo!ancYVFT;-wiQ?#W&7<d>=W+ycGu90Pt"
        b"q5Nl&xZTfI4rMBL;gr<<w*vC9(ds=1@itCEu{ks!g8v3V^fGxc9e4Kf}!0>upHV<!5!&m9tIMzD=2@Yul5gCHq4DU0=%+N-Y"
        b"P)s64dBc%SR2C(Qr0Z%pswlvqerM!yUmC{{pt{+N|uFGZL1C;%2Lu$|);*Sh@be#9kS4D*H|JjW4(v7v(QB@oAHGE4!)&%XG"
        b"C#fZQdF@2EgOxXqa>iia6fc`A5KT;#^IgS&l5LEZFx&epmoz-wqK5ZB<#W9eFMMOs%x0o_Pg;0sNjHrW?sTLsVjiVE7*&hNc"
        b"1Rr`liQ&Izd2ZAm^komv~uFaPXQMVxQ#=JqEn%xt<z`{j{fPfpckc4gt0MeknD;;O6kFS<Y^%D)E?ijcr)V)7mn}2>Sjet%f"
        b"?#t8{!iyrhL7b|CdSn854M5OgV#-zGj^ePv$BXMW;J9V?XfgQ{Smvy2Uo_sz)i@RuAWlrixGzw-`-e()x-IL7#r?=*0oNw=8"
        b"8?4sC(0ZTz2MPv(GM7-;?A*`Lh$kWP1aPNTqB5I3*xP2BK)$Sss3?<7wPv!Zl1^})9y|62t3;QtqCrkI}`%K*Py%(aL<8>g;"
        b"RU`g}PmT6>>2y3aIi_=AM}1^gn;0@|6<+h_A(XZn5<z{-#`feE+=T^ZS)j-iv@7T6!Y*p1+9aAPGzKL-;C0ZvEOX7K^|2*0o"
        b"-QuJ||51)zF{fJc4)LxX?*`f5P<dQH+|@7b9j{QDoVcN=e9^{@EtCgRGNn^zxY-8G>D>5)0Kzx0(e3$uUN46`)*2;f)j6aK_"
        b"hHpLKW#?xe5;-Y)VG70+^X3PFxGF%$?1&0qh$X_O)tL?b!Os?9Id+UTEKQ{N$=VrbE_TZDb&^JP?eGxya*p>I~HN?Kie$G%O"
        b"_qm7oXTN;~(ODN{*LyN%vzPJ9@>h$36OsMk-|oWdd%&%maa|y}tV|^VFD1m!dzL>zL;z9N319|(rriX@*J8scb3Ksd%xgRbR"
        b"!}$~x<&v1P`Ut}0V*~D&Hz419E(Gup`jRkMUW^2gta$#n%K}S6=Qa#0R91z7~l{fKL9^KJU~8xKY%$vzh<}rHosrfA2s?H_5"
        b"Y6lk{>JFkJ^{7yg~cZ{$KDX_PtGful#Q@E_DAv{qy%H`=|f^|Nne{?f<*{nfY1$d;Pz#7wTX6&+eb$|K)#U`W5))?<f2B{oh"
        b"c3(Z8~P(*FDJNB=+m2lx+pAJzXR|HgcPe=q)>|5Nk-<5Sre{CE4$U=QQp<-hIv>3`z?Vf*LwdHrwwpZ@>!fA4?){RDq9{@4F"
        b"Y^Z(=n&;$N&v2XAW!LR5aioN}Ri~OPUKk^@=e?$G}_kY)y3;lBHLGzEqzs3I}=kNWm%kMLOFMpr@KiCWMf9W6Yf3|v!{WoLA"
        b"tNw5P@A+?FUuOQb|3~}R<!`{>(tgf*mG-;-*SH7tZ|mRnKfwEG|0ls~@xShWYW@I!oBwYAfBpykAMGd8KleZTKh*wc`(OPp{"
        b"Wt!v^xpuV%>S)_%KrWSbN0jk|NsBJ&t$*2zQ*6KKk|P++)_F0E?ix2pzqzyOT>n9KOcW1yk(ILq_G2~Wp|AZ;;f8K`7Su^&W"
        b"XY__1QjTi3boHzJ?InqAO6%{{D|L#+;Ij_{_)SW#9k7(EBiy#AQs5OiCrr%cF9JzX0yi|NmciLZ#B@Ms}Uu{C)vdBl&9Z=_r"
        b"5dOU>-73;s533wc-6WJR70{^cFZM8B)rwrDexXP*rX5$IT6Vx{d9=ohYD#+)P7Y&g!q^rnrvA=6ST`_5LS)z+wqVk4a=?SH8"
        b"voE-PhXpI|(1UG+9dc=@65LHg{;;!#i&lOOg&YZRQf@Xiwo&iTh&bpvwfH2v^cvODj-h8+7tT>yD$zP`4eqU2mwS4M+H~n4~"
        b"C28u(UOjyUsBZ$8>+O=C-R`EF2sU&>0ae&Bfb^7vA0WE&4-1E*Q1t|(R%BWVW4>UC(PHW@)o<LU@7;CnbrrMTH|}IHw}vCOy"
        b"Kc5+9RxPr1#B*Wxb&=Jr#ada@_qEu0F+uKV0)wy+DYBd@b6px-b3s9X-;Q|s0=)1=&Bhc94WFaO%}%0A@H{{7NKd5e;AVtU6"
        b"DW;dv#1R{Vo=b?|mH7kAqH+abC`1F9_QmZ%mWvNZ9Ze-JG0igW`9`Hv|2nk;a;WP8)iTiYCrFw|nC0@oS{5;4cZm{`6otkP7"
        b"8cMQzO)^tZj~V%jnoS$@sGqcjL8?<Gnl3K(*pm8|uk7%&h&@}V)o;5IU;8R2(D5@q-+O_5)VmW>qVwLm=bY059Wz+eRs0=5|"
        b"k94(1R8DG}NX#E2k=6?d_t>!_f@gd|`On%{IPZteA1(g4l?G-}l5}cx6bT6lrene>m%F%Z9DW2pSoNn8<_u`t~r|K*+AB0ni"
        b"xhB^Gg=k=M5!Fn^pi=Ha8H3Nj!Ukgf>Y)FWUEKq&{n5KfxcXVUjl8j{M(ETE#P#5pQDC1^9CT-ff9H&?%?FZsaxiHQ1p{Jyb"
        b"w}s{6+J#N8k$}4pJu9NiJ%sml!Dl&BDX9Fe1Q(5QB1XfOPjk!zo5D(TJAKawoimA;G-%cY8%s*M%Xg${P4*#UV(YoKBZFMFG"
        b"TKJ+QPKmKQ#s3G3(3-X~rJug$NnDf*dnKtTelIOB`_sGbV(P$-|7a=x(1t7Yh_)Tc-Y#?cfcmoPt^_y@kGMPBL-Ey*Ah%Vvo"
        b"HEHJ8QHBT_2btQEy9I??Z?tT;L1nGteEoJER%Nx3<&vBSt@zxWH^BKLrhxHO^MYj$PdE3<9)OU$`MK>AS7+j+BY%^y63E-L)"
        b"lTGEBa<Fqujn<~8Mj4^#3U=h7z6@t)M<bz-|#}w<P$0<`7_co*NjgD0cyyGrDN}OatPmB(|w)=E*kFq<SVx4%~$WO7~*55Va"
        b"YE`8@XR(U!t;X&newF=oR6C4}=FBaxW|=$JWnDXy3qvb;Iikt2kvUZ>ars~X{<t^-BcEyi{*Eis3i%pY2|*5%vA;|oGuUk$d"
        b"ZJV=B&pNUPW>7K1p9#pnM!in57%XDb+><oZO{f{(zW2E!2XobNCsKLXf`XUg|9Wbn$q!Z961k<aO;;%EpoIDoan%?ZRl*SWZ"
        b"CW?z3F|@T9;)(;|VgZ2JMTkG0Bx^{Kns!6vYCiwZ148oMp2e+jvrc^h)P?zxGv#LPI&A@#|qjJ2y0Zh$za<R*_qM_B)%=S}Z"
        b"movLK;HwM<Vi2!LS!25JKm%XKZ=a2R_)6zZK#UD9@}0==c(H~MOgwBtNO_9YAmgjRMEAu9K4^sTZ_B=UTLXQA2dQOgldMKZ~"
        b"f$%`T&<Pz69&-YoP$=^=*ErXPZYBSYV_cU$rsEH`Hj<%DuF$I$%jaI!H(PORc^A|c}pj3J$4MM?6=&4G$dHsGr`qI+S@OB~%"
        b"wlJ}`kJ$qpg|tT0mt8l4R56nUrjbZ!z*A%HOAyGpY~8PzN!#)bK<~!%_Ym#pRVowc&9VkS8%fZ;8JTS=HPq~5AkGut$%|_Z{"
        b"DZzmS5sYKh~(7dL%71XqJ+pgi{?-7egO#fFL8(Ii?ud}FWc5d)uJ2@r5)b90O=rNB9=6#nOO7oetnwo53pwhyGf?kchA-j|I"
        b"+8~44eGp4xzN=8b*t)SoOMI<{#Nau14>?-udL(xpKeF9?o5|9O|0}tB0u(d`|UkJO*XMvYbMZ@xW2w5$BiccYjA|uO^$Nzgm"
        b"ws59y04jCVLqvJ5e#YGs|)JXsDFi5m^;6GAE==RGtQQaCte+D5DKg3(zamI7%}J<&WF7T~aeL6!ms#&BE0ZQLpaooLjZ{^;T"
        b"tmSU`Hw`a#EC2REn%z6lXwmbo4y!qIM_ECqkxmwAXZ+uB(V(8*jW>@Nt(B;=cd8;Jtg5(LgIW5z2CVCAD7~%^{!rs-i-SC+x"
        b"fjQSv%u!>emz!^sBcl`wEeH;7fwky~B9&a=$sjPUeu=!Mo)-rVFYHIKN$>>98n!i`52)RfH<TwRv_4~qH0KUz7_$+_R8^<&l"
        b">~Q)Z9o6;b`s}M&zACo;a)@wW3b0laJ3=vzXh-VkA`2y6gu&Es&>!C>S)L(y+NOlY6$#X`M*#AfKG{!Gd@@axy3Ua>mT3C$x"
        b"g0I5FlcL3<wngIfl#g^&~XU{%BF>G1e=vPmawZHg~p=C3!^ONWEUc{``i5Uy3DLKD@QVS0k}Dw;=pI-)D(jD<Uo=e)Xdzej1"
        b"78OCx$#Qh$b6{IYSzHhGzWayV4+6+FuUkSA@M%G(Os0$Oy;nXCo5_v{WX?(r*GGp<}bdh7v$Y9AoxSfs36uON#jcmeDb$+Q$"
        b"}sDQn{t%Yo$(118pk;}<d^i}>@1j#;WDvMM=q47J$Eq*Umr{|bStSWHqrSZUS(!`G(+XZ(XL5?Gu@qU|e&t3S`gKMuG%}m#~"
        b"=V)TKEI3F7O5;XdD8$JvIlo4EqdZF}%?%q!^;=y_9Cx=l;BD35SNa=I#n<8IwxtUoqSEZGYjhVI+82Xji55sOsNpB9DEG*!*"
        b"#Ab8D*RoG&y~HdO_Xm_EusjrVygI}i4w%P|NJ71BiG%Z9K1~Q2rd~TMn!v97rlhQE_%)$it_g%meJ{+aD3p7B0~AwCI%MS8L"
        b"BR2*PBlYjsLZjJNHptVa_>G-Qf9{WZuNeo+-=H*@jC_(*_0iPkh^3I~p7cXdFmg_-Eq_&kMP0b(G-LYMU|oN2vZ^Qaa|K4*P"
        b"47>-KImkcIV(8^upfCU`VF@Rv^Wg7`bxE%8ON4Keo&D?qIV$3B>C#^M*3`2$Jlm<~Hu=)xr3jh!e>2eU>oYd(z+Jqsopt~%i"
        b"qwiif|vscM&FeNwg{){>tqu^~p`I+=Sh!ZzyO+D*ywC%~{K$N<^Y5TeHpw}gn_I%OSRu+$&1o#Hy=Z^WsDH{Vtgzg0x+dGnZ"
        b"A@Y^SCizQMEkF0DFNw0P1&h6iomTyUUHVIZwy%zLW*iLog0~*1(^F=jLwC09xVs6ZCA?EmesjTEp(zRzL2M2FMTl2eD?yHU&"
        b"zA;k#ARs{qBxmy^2J!`q@`CF3ll566T9mkh}>2_(j}d{y9We-vY-xrdUeF;h%(-1(GFMx@7yGWh+m$@iXL^^$<HU5a+3b(0#"
        b"I8-OU8__l1`h*kmkD63I{-@VD4*B1*dIk1e#g?0_GvT$0bTZZ;+f&($_B8fV#F&_14p=LK%HNjGX;oVFpz}MhuU+U*7;AeKP"
        b"hgHY#j1b+?13AwJz0QSB%HKuqd?|HOiFe5^=U1NdbNmT{4w(rFCG2c%{NNAu<%?6|L}sNo3%NwN%H>0MoSzwK1ft%SEW6X@M"
        b"2MINltmjsnI;J9Bf`s3;Op^GQt!do$;%!^54Nhk~1m^I2(cI`NTQZGp!MWK^$6L@yUBnV`zIg%Az{$Ns7u{`#*QxOKdg&R<j"
        b"83dr=D-dx@-NAiT$aUVURVQPtn>8mHX!d~20yr{bo^QP<8;=1y9W=xZZL;GA%n-RBax6FlfPad#;zukcJJ>o&kPIoq#D9Tn8"
        b"7_@|sQ*~)5L3>X&g}|1s=ce?7-jMA5W2Qtfi33!`iWs^`e^5TvM-oeKt4k70G*`P>s0Mbq<(GcI%M*8UB=0(=Bc_N9#o8=Jz"
        b"Xyk=c5p9OXXRi>#_;#g9p)UM~-}vPeG|NLHi)%(LU#Qm0Q%;)a0*b2iWBzH{u(R(g|uo{m^}M*Fmd<5BCt-$)?5O@i}s((%-"
        b"cav*cG>m;lMHQ_@ut!!cA><M+DPnGhGh#Qd29OqVlv#D{O&k5ngt?@w-wI$6oS{Bo}ExHJfn$S<0cJ&>Gx1t`rqwd|@_rU8k"
        b"t$g_(O9k#Jhp)hXjkhM_L7{VjyZ3Qp9ZvAspqHH5l8F+Z%PJOX#w$zR;dH|BA&(h0T5d5C8t@}p-eZbmq*y=LnNxdhjFKk#<"
        b"?kPGI6#-y9XWTkd(vD3&K6$$OP}cMe*OqkoQvI~27ycGPZI2tne6oSRZs6Sste*<WBmY7Iz2*vwH!;hbEi}x1hdBe+Wi!s}+"
        b"y5TcS>MFX-9xG$V&H3NMi+VQJsznUydFqHQB<&N^xv-8n66Q)1T3Lzwvu-p3@n-pgPUz=G}K+!IS<&RVLXqy+Hf=fsSP;%(Z"
        b"Bi!yq%NnKie8F$>i><v$&72)zES=%x^~qBPuP2eQ~UT9)t0d7}r#ao%WucDJ_j>y2(vj%20syy<|;-p+>y~qrJOe!u?V8X6{"
        b"s!7vnI%W{J9R*IIPQ^T?2seD2lWp{OTbcn99L5N1=?v?m|5+e5<mIQi9V<l%mMR{;<YqX?9p+Q-*V@=|OUkLd+;cz3{fRrOA"
        b"T@!uu~9+pmtBonYlq)n%Lvnwx6Mzs{|TCHPz?C$s%X*_mqc+k|3x`dKnkQ3uyt%NG%RSn0mH&Ri^Z);S;&>%sNyN|%{w!B4K"
        b"BG7U&AKV*4KVsp_F`t?2k}y~!>*ofgx)y2Ds(e;RfWxGkAuBLZ%zhYd?apN$2Jju!F3Z;ijVP-`Zs*3XGbE(NXO3mTj_1C-j"
        b"-g3)?nH@OoRMT;auqjJup?YOms+>)B-HV+=+I!JO{~NOY2Z;@^8fFpbG6U?SPs2j7q>e})kw$wef_5{;JSQ}muoQP#b&K=qf"
        b"Y?vHPCAo%=@#rKaq?ZV0aYAQURPYno~niitYLb1W<ii){P>guh$RA2{3a!Y~K!mO>sL;Aa*@2lHzZ*#qT9>b&x!aZ<#ayCb_"
        b"X;j-_7%Hl~(NHDE2gQbw$J8qA>M9u$n<ypx3dE-N0TR2|_AEBG&rj@wY1ODwZfL+J5JH*kk$o7~ciPgU1@g#HxCcSZ$h{x|#"
        b"iwM2zMu^H0pDBrI*D7Ssf+Q|1w3*$`3ez?TLNuj(2-O9;XQFGxur01y1tf!o}AVI|ksy8kA{<#MYO|;*QOsfA#JZ<M_6ptBw"
        b"iRJZj+vlh1-1)=D!YY<GY*8lA#c=shKEkK^qBr`zpwmSTPf&)xX{kWY_RKTp4{@8z!nE&e#yubAUp-dVeYd%Nxf2iRUT55f@"
        b"*d%N8-=xo{~a=25mPCC&Zh&$bK{WxVjXgY=Lxb*hQQ%fYpr6j5Qg<lj0ho7Tt4^qLJn^re$(dUh$wn5!f>uoMrLT4x}og7D9"
        b"060v&zV(5iyZPd~}FdnYf$hW+Hb+0Ck=i@_eQ*ig6DEgowIuyQy?ub<W(XIc<Ez+8c0%>WYG`UOl-F(YGa?cE2)Q=RtEk@T~"
        b"Z4NE1w!tbdS4!VK%Yz>%!Eo2C=Cd1dsg8Ye_kIJ|r6JYpeJMmbSJm#|(A@fx8E`^Lo|4SrmBF`=kC!JwRhZxAzhDR#@Sd5Y4"
        b"G6Db1MRooGzD-JV>Hf^=s51TCba>{Yd{UlnJ_fo!hEpsNXT+{{_%SX!_!TE|AW^k2Fbi;EoE}TlZU>j{ZKk%Q??NG62-Do+P"
        b"$|Jf?k`}W%#t*R!V%=5X+?6s9N4$&ez=T-6LN-9{r)wk`3jKoE{Pn7jzv*a2AzUgI9?z+Qe~DZCRXx@JG<ZtA-#TH|_bF394"
        b"L+>^@QMqu3rXq3`2mRjxG-W!lvPhaL<cl(ESUE|E9ARg?zKc0FK}e6Wpe20P%TmFcU#anIfzT3eTb~Q1wW`UDk514h?nNstx"
        b"q10?a2w9uAck<)G`E+j3ol-m0w_d9arO6^lSzyQuTK*pjbX&Enl8^)S&_`kpodu!IIKKyoSX#6aG@gZM=U*8wO6PzhbK_a~L"
        b"YDCFPgb6M)IJ-uHsT+iy$evAx2r{M3OtO*z>Ez_@(!24R7f={hymm(a46{2=aZ5EK5^Re6`qPl`0OmTMvuK39J%YUgYPrCsM"
        b"(dEA!2VvLu<{1`u*Gl?uO4mW}k`BcLAiWxb)_)_f&(6wry_1PTa!r{4_{ozC*{Z6uPH|`@H7^HR1(_09@kC+E;SEfH5?_!xF"
        b"(i^RDm*tJJT@Ew1(=b5yqcro&r$O=XwpGs7G#POi#Y-l!3|<pehmB-?->vUEd%)8e{}z7O#@POUtwdMm4*tFcwq)PPr6u_80"
        b"PM)PIni`oAg<h;a+SyAp?NVwk#g_@@jc=JIYWLi&J&Y+ZG%`(w`kQZWYp-pmb_@=`uMWbjF-KKV69pu1C)bElG2Y|m858D`x"
        b"MkKS)TeD0AI$qiQ}mW*E$a*ye|2ad>xwZC|Ge7LG0fFqAfNB&@Vg$q7J!4Iwc&@w9wBs`0rewCVBXCMvU*+lCGurb(=|mEb{"
        b"4|!f7LAK5A=roC*9QgAXK@7->f)tX8~Zt|0J^ksDj6y9KW|bJ0=n4?Sr%5T5Npg{wrKtyO87H>^f#I3&5lOMr*tvE~9n62x*"
        b"t`Y2jQh;XhlFCC~HH0j#fC4<PN61A5G@Y3;q?QR2Xck`76x`0PL>p8t6g=CjkETX~DhaexXT1ZV?TUZF{(3XRU@U02Ku4z(+"
        b"%Ip3|#3K|HM<zTWXhRJ)*dL&I`Qx^or5AJWze`g}U>3Cw;nR6OC`L&|K*XTW^C2#G#<(C^_ST{?0?lV*OYbGOhxbD|E;p(iX"
        b"=<3DN0iGnK$tPm$Ow0~&0BEyGYF%3YzAkwFG{B26d<_|8ym2xMH-qH9P_LeE$r)UNqF^{+t`9@)_ub8|LsYcxw@<C41(;YHL"
        b"QS_9U3CBr%UoE@B=v)TEF~6l(;KOEI)NF<{-D@a)uNh110{SNCWl_1cEXlau?#uCs#_`@-hxj4H8YV5v;c20s<c|nLk|D=ur"
        b"L!BQ;>@-5*@?Psh^TIo?jCyWpok6Hfd$<FsUm4gjgFkx}9=hw!o|qE9jmu>`;RoVzt3Z$6B%5M9ZCn}h<~l=(!ztJ`O2&h$x"
        b"PjscRo+UG)zozt?Y+CqR-dAk+EavNfaI#fOCP>eZSKr|ZpxJi(Hz!K=(hO2|Qm-tVBO5E2%Qj_Lnz}9MTr|O5upNDY~&`iMF"
        b"lg@tXui*P})Ps1`@c?C|jogs@OES;&CH`dj#{q;D`OX@qP3U9HQ^zY<=*mWv*>#bB$nU^<EG^1~^P#4&hw89UCqRkBYM}9A3"
        b"M2bBULn9o>TNNYudhjIJBsBhmZx-8w!BmA0N~)1<)ODvz3gM-9&}WJHJ+Nb&e$uDc5!BZJ|1vi!7L;jo$kZe1=p|fgo?>-&t"
        b"cNiT;I*qw`HOMjFK@d2yM>|wq?gDCt49_FYhPwvF4oFG;**B?0=(E27ug)=0M-2!i>fPE50qI7)pfw;`PlLHkg*e3m=A`%Jq"
        b"<8tN9>;hD>csB&&My`aYdL&EQcoLPCWJLvd8WNty#zn@B|~PA8BWE^VUlHik}md-5ehX$7jPgi3u6&|bIwg7b=^h_;YEBS<p"
        b"aQnwCc)fW3vZ!F;22EHgHp_x!y=FD&Qc6FGahC;%sAyF=_2&YH#F%GpB)5+&_Fj4vjDVEPKq^`E5Kw6AVBJNeIG#5^h#AbZH"
        b"m5_BQZq#%frBR~Am^Q(gVI%NJ83FMP`sMC-vv)srFLHD&?F!=Xxb+Y{ANc=V9`7c40h++&I<|0m1H0Ko>RVGPW!6BY7aF;JY"
        b"EqS9H6&#bQ}@=9ONyg7>TDCvS>669JIz3z4&pN|DJ!6hRC!-4BqHFv+@-~eO|M4pOdin}E8D7zE(wP*2&S2MU-BDA>AVU6i-"
        b"RX31%6%kzs*DeL_$$lcbd29mpt##-maj55OM<F;`N$>q4!$48dIN>v#k8&be!OTG5UTW3E5Bk#|C~!N(~`k><3UUNtvMi(8F"
        b"C*>uk^+mPMfnxh0jcLl`(pJ5g(Ne!|GPgBV=@S{w4sG!GHpB$7kCMCokj+?V`!K1E`_6F)tHva>DHykgUMZ*$`FTV&oty8~j"
        b"tUCEqmy~@5L<=C9?{A}DxxUT@(gkNWLT>@H5X}AHT^C7E$FI;rH{U1wCM4Js0x{*eF`7)D4M>%%+1EIzzS_AR<^{i7ps*=4)"
        b"<5z%hB#5%=R*4dgoF>BtA<#-6=Ph0lwJtW6U+XSw2E~7UaJSF=a6O_K&b=!<gZI5eD_c_3T$hUAfn5qg8ByDWrXvj56t;9*v"
        b"e8pP*kT@?(tfjcbsMdcdsWG{p@$T6!3THHmYfWQ!O99$z%PxnUH&T?@cTYmaLeBachH52L%OU8q(5C7=o76c&kr*J@nq-P0z"
        b"<x)Cw4Sbe6D$!@14KkV>%ksy2GA{BoJ(aCVTINqk?kx{@Z?Ed`BkfMllzXTNuYa?MJMNFrFW=Dj?7OYF6A^MdhDq(-$IPM)+"
        b"UCdMA1I@XB}exn0dA(&M@4mulOfD#xbz(fy8YYps~*$e1B*uUJ}zSh+TE#VyHysE{i?8x1;i{sRKw{=1lwf-;o0xSjVdfC<)"
        b"X(pj`t`Z|m<&(2i_010<Bd2q;-^g<|V-F=`4y8ixUaM*pkB=1;Hn|mv<vx*FP=7}p>g!3(DZIpDQOR#>+pq=;$v&cAta-c0k"
        b"x`nvo9n?vU3TR1ME5kbJ{C)aX2Zm?W@iHCCu(=&2A$&4>(xiInHkp01=hYd!ve*nnF<UxQVry#T&UGpoGu9OM(`%#m?m)#=E"
        b"yl;AJs3>q1f@e8JgmpzcDunp;}BOU^s|SZ2_SLWy}s{Cm+9&AheOB$>s>@oXWG(bg;w;$f}0RCfc)VwaUzd}^$UV!Igkeufq"
        b"@9pE@du4vkzv<8atQzOCXga-dx&P>39c&9M9n})4{>3h7AaI<^{acgIJJLJ)_b0zQYk*jJ{%%5uhauxS}RP2i>w=y_sf^PO="
        b"(AS+^_h-doK1MS-Ht_s(%aR&Xkno-1Pr1kSa!gQ56~sL>~4UhB=T`%XMGWS@CSVh7pf@|>YndLe?+^+*F|F&WD9A*Ji*Qr{B"
        b"nFha$nMF7d$u!?@`gOgB(*LA^4d|jgO*G$^NY&rE$RzdPZJQGOpn1%u)VPaXWz+5?x!-y>-LR^%-0$36*&gtGxT+Qty6UgoY"
        b"CnGdz%I==Vm}@trmh)Xsc>dU!4MXd^f{?AhY8kOeonI7z`!3?$M6l#b&Bqy@XDSdwno=cPO=#{$+ms8AvYYF)!T@Z{m1bhvp"
        b"N9QmBaLAjZ4Ti1mSJJ$OnOs_5$qnhyhgsA^rC#0vm~}LbfzNu1bfccGcjpMa&(y%E<2rS{YKqk6Nevj6aKiJ7|4GbDo*6x_+"
        b"S~EMx6mDLuzED+S0ynbnf7Y{pFopEt&O9mnZ~(;_+;JCrEL8*@|29+9>Yv*a3&-xTtvV29&sQ7+C1&0xfmB$tJ(tS1b|dvEE"
        b"eaP9`HpYM*`D8tatj>6L5Z*5*lk6|MCQU(8HW!d&U-sFf@c6Wz?Q1e#{MSO`zmeB_s^6r)U>JocBv_b_f&=d_LlI-q)I;kqC"
        b"YU7vTLRp5YtT;894HVGv!4DltTEO`XP*l%6P<hF;kdh>c<{!V9I<g_kmc1uxxK56oxUF65Kv~o{=jD;7RZCKd<PushIAT)|Q"
        b"2TxSP#DmEb6~YZZMd>R)m6hf|C&(K@K+4fWCZLTmgJ}bVkthdID~S_0F;CFC6rOdXkb?*`4&w1KST)fq=~)0yql?M6EovO;5"
        b"c^?x+cNCoT|i2~3^#xF{r4K(DN|#DJ$EnUb@TiUmo07!Q$EdS-tL?&oO$pqY5RydkhF|m@jncVXuepLXPOT#Vaut}P<Bo4&B"
        b"`{HJ1r7t!&O`cLjl>A;%lVH_Gv0O7u$lZOzFTQAqb4N-u}2{l(`*d77BfeV&1FZ2;RvTcp+15mB@%}wtgHYsHTG{J6hN-WEy"
        b"RqoXeqTm}=wXVXL&}Osx`p1flU+`ctp=x_i{{fy}V=!I2DE75H5cO|x_sQQ6!0hT{D@kh~=UYE7uo%JN~#eBemfao5E8mjYR"
        b"f;Wp*be<L$Kvj#@e5Xo|?cOtFK?kb<a9C3M!*cbhcHaO*%ykB>i-s~rFlssewV6`vpeI6sid5-US{prI0H0og7zB0~Znk$f("
        b"3_)!+?PhoxehVtF3@U?cAnrrHD9E2kThbZ_juP#l-o>GBQveiaN;1CRb!gt)PsJ^nNQOWj@zEp&LQ>?kA!8yzK;<y-I4+XO7"
        b"G+(M2P@>?LEwzl6EFV2upNpa*S`Az=$C#)HDgI8Y(U%mEur&KVul&bOarO+FXQKEdHs*8XElw|6EB(1+PDq>%ZkBwK7sbg00"
        b"FmLC_c9t`K)*{+|2a4T3)~{p$L6pTqS?-f6jMnzfUvpXLw(!7d|MDCkkYGLJTk7NHp<EhuGqei;5bjBA`dM?MOt=(vNtpnq|"
        b"CtnPV-B^>^xUW#`9^MmKdbf>>cxtG<RPJe_TN)Fh&~7CvfBmgSLtdof)9HTTRZtM8BIDI;3TPkn3U(FJLsP~iRJwk&CKA{RR"
        b"P)9SMfxwYWFUmpd{lK?5q4k^uIUL-QsJjndgBLqlbw=cozt=xA-6d-->QyJyOHLJ;mlOJF!#j7C6LzL{}nRUG}y8=XOkzE{j"
        b");rX7KuKXA|EI#%q!}1!7%b)epE78!aE}Q1ty@`Goa!#GU_E0C47OvjqpRm5<{&d(ygEY~A29z=)_8&3Ivn4zD0iewu(B&QI"
        b"d)k%1EoCbuxn3*IFX3=E%`1}>N8wrGUV5qjh{!M5M$SQoEzp)CBuYqEJ`?$s^1=Iz}fvIvwwSJ#kyjWho>Aec@m;Y=_xit4e"
        b"!MWkwd4|mnSsSZzI7HwGEG3?**wk4a!9q<UcD$RKF(Kby)d_XPtQaLSGG==LIiATGhT-j69Lz#VjS8?PdT)NLmrdSzAy8AN}"
        b"2i(n&^BZfRJxL!*}x+HtW_A;BuES<`p>2s?xw!1x7>q2U!Mut5kwM$Bt6bA>AthN!%d@1GOmI!=`!UyOpfcSM)pCx%2-Wlv^"
        b"fRoE9^a-(bZ?W=W!%%zVgD!;0c_rx1W9t<-?PiLzyrgSXx^pKPD4=)=4)lV{TDmxJrFmlk>T`G}-iXE=(m^l+jvc!wkfu8OX"
        b"t|xPIJisogb8tN0U31RAJ~jx(S^z;kCX@n&5O@X~T&=qrd@v#D*Y%BVE(WZ<Ke$7gTdIsT$^%-LJWyS(kJf`Y@8J6&;ww_Z;"
        b"A*+@Iu-S8x>~2N@$<qf0<N<{Z6|L9yLAD~r(Z!3TE}f*(q4mN#ozW|!Zf{mn=9Cm?y;I2D`E)}bvCzPd^Hx$y>nIxow%U7T7"
        b"76G(|9tBLms&tgjMrSa4ccD&MY~3$8iz^d8&6O%{|M&(L2V}s&xhvMk4`x;H8r}9g@O;^;IK>J?aE!CLJpQOOV)2GC|C5R`J"
        b"&qs=Sh4nqcDi8UH3@9We*5e1>=ZG;rMZ`4!JE`Cj4c<8IJ!uSvXRA&R#`<-Nh)+bWGR>}8X(=&|%aaXtTMe0ZYMwQqyXgi4q"
        b"fa_}7toii%G1k^rag^*T{4?Y1tAeO2=zJwG+<#jr+DL0u<Fep~ivEmvnpR4RXT_QceG~eAX7ja7yN{EnNs+J^q>4?CYTal78"
        b"9ru6z;o>|`F^KPt`mE0K6dA0QLKKQc1F%!zx+7QIIBQ-mg50xguni1ws4+U#n~(!^tExfjjH%1bM7W|e!#{JD$3f;wr3lP2f"
        b"<ecD&(%&TX}0l5i`ABfjkg3Sy*1nk>Z2A;&+j-nW@~F#K=OS5liMs~)_e^Q9n(1Xq1W)&0gP5l!eczkxsdsw0EMf?J)=z2!O"
        b"t3>!dvPqxNLqxNn07auOE-!HhK;xjh+0vy6@-Xvxh-)=E4IWBXO+k2|(CA%CDH2MtLN#Qzh)O1NRcn{^p`lRf4<^^}~*%!Ya"
        b"OhnjobmGu5owoQLZ5=_<bz`2Qn(2xQ9#d)9fjE~XA$pJ9cLSF9`LQgGy80BZiO468c8uk#gT?^@_9uZR06)BxR*H>|?RL!%|"
        b"}?leRoZl!q@epiMC7xMlTsR2lfMXdmhsCM*_d^|?@<^Ur4$xmaQ@-f<nAnL>JW$aL%$F-(~7K5z14A)N$n>stL)_cOQamO|_"
        b"R~*}o8C&@flssr;LD3EG&AE+oEIAw|`;nt(o2~pnwH|`;!c5=qAK+#_Rtat-kbRt5HS=J*#JO3=8FQcFJk^?aZUM$ntU3*Qm"
        b"qqy+Pnb4}xE|>mY@&6Rq<6X(xeaDn^Dz=Dj8Xl<((VWn*}wn-7{3ntTs|we9s}EuX*ai)_lgfdHSmn@4EeDrJjfbWjIm(_C`"
        b"Jq@)zuj88u+W++eP+dZ5nI>yFmlYXY%EhBa@eGNh-je`-Chdj^IY(rCSK@&x8*QacQ{`Xh~5GRN1bgkT_Fp1BNm_LnWF%WfD"
        b"1LOf$2pklbFe{p4?lw#FrX7;I$daqKRkEP)hzM?23$GZ8bZ<Er%^tSRLk0?dbK^*@9u4`F$KMX12Odhx-mEvB8Aa?}C5?Jol"
        b"UU{o`o)QVHOU+z)dK%h)Giy-Z155(~4d;%!SWDI5g9TDDHn@Rk-t>YPWiS_E-=g1NWMK#2o52}(A8AbUPl+-mx%53p8I1>CA"
        b")qD1=!Z}S(#*oltoExZju?jrlAwj%^v;DmqO{&M3*143p02`w5H?xv4M*bap+VY5p*{&n{?K3XTL$V^2>et;fK#K+VWO6MDy"
        b"!I$b%DYghz8!^ZHNgapgjam5!{8maYnTe%>dbH<h8!5WM(W^axB*~G4`4$nXIn+p0gM^!XUndySBBNUaqveya4n|WT+GOVHM"
        b"QPGrDofd&DIh35Y#}Gech)ejbX8oXAHHvl*LNt-o5@7XJ<|t5-dq4=@Y9?oaM9H88?PRM~P)c^SQs3zBfp6Q7v3<byMD+mxa"
        b"zO_(X4MzCvQ4SF9sKG~$D7)<>-dNe{R0NyJMMuD?^blPK)#yZayv7AWTXJ}S2}*wEM#3KjZ3KJ#aDHGHBt6m(B(f@#_dqn&g"
        b"fvRH|T3Ao2yP;lEVJ_tq+`831;`eh3NA)ZDAU3yH5f>j4}P*S`RyipUy1#WT%o}r)Z7;ey#AoKX->(O(M+11)_i&l_ui3|H)"
        b"Z4!PBXrM+b_EpsYkIT#W7!Up7*b+uj_7!}|Z^r}FyD5?Ivn2lzVQ*3Q&2(5eu1;of%#f+fE_#7_7xqVav-+`5?odXqsqE+>M"
        b"r9(!a~7yVpcYg^@PG>R5KhQwN|x`BP}<aXn~JoI#rH15FX)8-zs3Fgbl>RY6hXcQyagYSJIEwD%gn9IRGRNhFKgMg9&X(Ldt"
        b"tejJfz*jdD6L01uZ`wSFjc&o$?d=udtN072n6Ew%*vqib1H+_7w)cG2EPY2P->JzTLwCg<bKX%(B0l(tw5Apg>$z=j(j=$l<"
        b"ckDh}Pe?tlfxs&)D<?C6MY(D`oF$?wn?MmuW~2VhWDZ5I*Nq)}l}F*>0G`BxS5Z!pn2zC~;N5<~s2VxL-_92Lp0bz`sxUMZm"
        b"JRTsN>@9Zn>=Aq4Ru&}ZmUl(b_6kOz9F6s9L;Fy`sV(}y!PXPZqsqkKr-&Jem_91|=v=!JBHk_W<75#d0Q|!tBRg=ndyH5Ev"
        b"^?EqBv4}s5N#vOVoo5*^Q#<Vc!BZg_ZJtIQ81(-Wc0iy7b3_6iFo!YraKMAFp$P;n8WU<*){~Yor`^Ec)-lVGT6D*cm7rJ;0"
        b">?kU$f*v7zuumNSi7@A4vG<j$HUzY6MAE=ie3%#U$~7&`$nT#WM=@cZ+6fVEovlz?8G}a+W#URW@DKhnrhgqEi$qq?t^!Ak}"
        b"JGP?k|38mJ@>=LjHTLni^>*8>`-X0a~I}T*00fX^H+p2SI|+Vr=H0YG5R8gKvZiZs{&y#Jijd!pLlakIAd$Zm$Kcih_&0kB1"
        b"GVv9;Bl)9{^e)S82W$SGLc0d18UoT+e5Uu={t4v+~Zj!;?!P~E!g!70ysPjizCz#9QmJOCYk#RIz*Fb9l<-lCZN?O^C1UB+$"
        b"W3uao|-@-uMRG#(f(lu%=$q=ysDb!ZtpS|8fgH(C=$gT%qHxSsYM6?a~@-%ev3km2~L3{Z-k<@0Fft(CQD?3BQe;{2O>%<i;"
        b"000B4jymk#!{Nu=GLA+dLzpV79s<8I+oYTWtqIysI_2}LW!kA`XVGyy3bI&1dQMy@h4#+oln+wq8cOH1-^n2#lp{bN!ZrIr{"
        b"n`|Lr*CCEo{$B32jHYJo~}D(Mw|iM()<2ljXp6HACzYwjlb7mgI;8?AobWD9ByQ>c*1gXBP=+MRD1zjy}bZh2|vX4wUO<jX3"
        b"#e)3jD9=A6aSMwW<B=JHn^3KI;2e;}j$b9pUlj*e(#E(NJkw&_{rbN&HVdGg8_`|AvU2q}sx3&Et5vt?Z=}p%7wy{-WCga>;"
        b"aDyx0+zR0b|8&FIql)MZax^dZLBZMMtRS<UU(_X@V+!=hrZTp8A|40B8mgHI7>nx$+$`P-;QDcPAsbzATuW5bDm9Y68lP+_b"
        b"du2jD6%2a6|fQFU>JM|X0`+Vgbo2)gC$LdSmUVnJe5Z>FdKcBN|@}aEY=G<`ux2$v+u#w}XD}y1VyiF4hb6OFCk4t5%Uw>Vr"
        b"_~o&G%gDT^g{C9u@l#c7{S_!dJ8c6`wqpb^P-#cIWcwa@F!AqgFh=>XvA}~no_I!vOi2fK*_^fk*W(Tfmbo{pVox*)=;V;m="
        b"fzj+x0S^1LV$mAJD(imbm=9TpN3?1AGVTVRf)u=eo$bR698ngOv_Ku&%yTs?;lH6!a^VTbJC5~pgcH8qu=j;y<_UQBOXLTV3"
        b"<%iUbVt}`Wc1D4G3wvu}cO{jzE8bPIz~m!OMBlB2?nPoV(obQLmk-u)@qt@DqV~n24xt%j3hj=Oh8C7FXSu`*CL#jxh`qSwv"
        b"X4U8v*YxyqVpeIQx7uq9D~NJ{okddZx2r{PD;w5ujv(Fv*B+m3su7qAX;{Ox6=C_V(3=3qu2Dz-e0%#k@gc45&eb9!@gzkF1"
        b"pWan2y^>~DEuImyrKY)g)rEQxDvAqj@lDL8q;cc7Omwv^z_xSW_BWRn_c~7b*?zWiO@1I6uSr`P%fCa)hl|c-tiacMOFZbVH"
        b"`vru6z`R4dM8t=*0M#Ut3vBFbzT$xL<!F9N?Y&!lFv~_TFBU4sT|`U8sthkxI;1L05&4m>v17z_5Qv|?0u|ggb|ODC{*8MZu"
        b"V8rZc~2*px-yletC~3^lcPe%<s*YcscYKqZP(!0U^iZFj-Bq8A2Tm|;4m%J8DSJpEzCc*HJaD^C!<X`EEKTLh|>QA#<#}gGy"
        b")zQUBG2{ODhVqL~NQ~)KqHK%D~};V}(@xFMhD5#jHLFwAe-?2sr@<2_L2Wnii<RWCiWtSi6*)^dUINBvy#JelGfIm`WvZI#v"
        b"o%Ta+{=?`|-d7Z0z*vS&Y;TOUhq3JyVlbvuaD$wM2O+cNJhKeAw_J|!$wbN3McjiyWqo@a}7r16^icAjc)aa+V;m?lH-@gf("
        b"x5Qz%YHM@w9yNqQt^1}ol2Sl`Jm^M8)vol=6r~mWJg3TIF?{XRly%ZDH%ruHRxf$9})B&DhsjuyYng@<!hA|Z|t&jG%=w1iJ"
        b"2v*zPsI|_gCh`=jq>}EiKUwTcpMKra^N13r&^rLZIeXK1s=PHCHqCS&j4pSS>L7zirH8_3K>5|H<}QhM3{}^_uP*Pb$g5Cs4"
        b"2f~OLp7s0@|B|tGQvcpM~scp-h-y!tH4T^?O1S8`OW0TCF1{&o3oAxX-7()a9MI|zvO|<@N|flk|~nkWd1lTndmi_f`qmK^i"
        b"l($LCYq8dzL6*u}Tk1d~F&WF4?B68p>RB*TmHz8W0z|2vX^RZx!wo0K053+i1C@P5uL+1X)vZJBL@0dE(ZtAnyk~?ZD~OL>J"
        b"Vndz}6Mc)BLc80LG2B~@8-JCLTig~mBSv32#lB2+HG6!en`DDDf(VamLsq&3>@AaSbd4dM>*vTBR}8)yVk6MM4)@i@n=Tl{`"
        b"KCIGE^%20b6@AT%__TVMKUTP$0lr2t5BT0x2hJY5cqg~|CzH2$+QE|)TMr}=jY#&p~Dr8y{D`*TXR_yAyWu_%-us`pdg`2B@"
        b"3(4{Y89y0}tcH|TL=cJ@a44SJ%%)F2Jbx0j4GpNBA^Jai!Z0mcmcP(IU9z1`n@U{|VwFF6xKrcl6GrRu4%--nT(am@Ja%W%+"
        b"^7O9i~r>=NumE{YLT--xAJRmy6oVE?w*@~`!4LlPk~n)C}mTGg>&-#yrn(zWY|H5J55QhyLJ6?X0|*Yp!mbjOtLWPx>1$XV="
        b"*6d!mw2k3$<mty{?oci~eRRmOjP)?%(jbzOZI7e3vkq+<QDcYvb~*a9tGs2}z8{9v=&e%kB`y)Rjc_zS4BEix3@=!~C<!Lyf"
        b"_mY781!eb)>=^6{uyTw`ExRBH_d9MICPTEhB|?{H3uk<B&cnqbZi5~HgKD(Bwe#tFav5#qL)R3<X)FDzOi($iH@46ZsGjMy+"
        b"yPh1{3!!nECb8ouCi$6as>U3s}?QCtqo#k`{GN&+<xPt4T&?8Tbgz&iFAH)<L3uU6dskZ=8t+&amA^b9<S8%L4^ZXyD8U+e*"
        b"p`rVC&-tstV<&-FYgY$g?bQb!lUIoQlH3Mwm>81WDCTY#%W)>k`*867`?ZYX)43X;JKYju!no03$mz^VQ*ERWV-1gDh5xU4L"
        b"y^{Y@5;;e5-1|;E(jRaPOa=5i_*h+00O~@cD#5O5L@02ut+&Rpvj;>KT8YoaP8A-$?e!Fk~s6HRJd3OFUJv;XSPa%11!Iz!T"
        b"4(x;6s_Nq1u#I@$b?j$nM@B2BZV}+?7rsf_4Mu#SS<UV6{iC$F$FAhXdO>v`EK1g@!DT&!QCA?ZxOM@LI>@tXhiikB-bcc7t"
        b"GFmkL<N;U~_}|0soV->C@5Gg<8V#F=Qj>fQumP1dhv*6)x&LuW6{?Zx>aBe*J`)w7~+&n!FrO8<7V#ZlOEsH7-XGM2t<R2Ei"
        b"fJ$yw{hfwtNPI>91GujxL17sHt$E@Y~ZUr&vq7o*$H<lOp!}s?p=5v{oZ1#Abkh7$F8WKquJTf7EoQJ^C1Uaf6Ps=367T1!?"
        b"-~Ad)j3$y8+t$j8iF5LRZdlH@PG~3i&d~fgpe)VlmBHiaL%W+X!aVU~wQ;xn*-R`F)?wQQ+`RndQ!`NE)z@CMvH25=mP{=?#"
        b"-b7a4J(j-CBnF8Z!k(b8wD!uLw0-JYH!wAJ<PK?-@BFG%HI%p&{ETHUF9)PRz0`F+3W|%Egh{oGiWELgwg*mJ2q?5eu?m18;"
        b"f8OJc|79QAQnk#NQqJ0&n;&=26~4z(4o#M9z5zlpQP7hmWD1HuWU_fv-7Y*cm{ysCv_~BnN^M5WXJr<#W10WQuyV+Fd9@U1<"
        b"*CUVbl7|JiP)1P1A|zgOpopVzMQn0zc9;Le?*0_ffk2^er5<a2B$(QMjdB!yZ|P7V)nrfyxVIC?2P8hpflSF3gk)rKD0?NLR"
        b"q-4D(iAL`b^bC&nh7Qg;OO*;psiiZY9R{7DNuzqbuHf-NBJX(sh)yR(+JtuNYB}xGSj&)2|!l}jcH;xJvcb{u!$>f5>d;SeW"
        b"qoszNGuomRsMhwi#Q&%ZR+c!0s3+;i{ca9^LEsu{(u9>UU?#-@vbat~r*Gy}RZ5*g>W?E!CDe87kN&lyhzd!c7~ia@vPvQzh"
        b"l7YC`LpQ;r#|s?+X}n7a~SPZ_)0jO$}Wp5Krf=y+fD$M`Vuk)K%LUZ1?>{|`>am*LKdedz1}zz2LjDIwt`SMZ$o1l&Ewr>cL"
        b"LA{2k#iPWEXF<wgVt*#J!xjUH$`8b4Nm|m5GHxhsMfI<kr-@qaTjd4*n=L)!a-co%wVC*A4L7f$V^=&K@|%XGwI>t?K9Qw!i"
        b"cen|qmkz5ojKbMN#{{!S448*Y2wg;X2|cse7})8(?kk0+a9Of12+6_WNPIE%uJs@QuztQPyJ^1_BEa~CX@!-hbbuq<ibdvOw"
        b"c?XMINP1*}~`i2dDB>)2$PZb)8ir2|4+Kn!W;DgNQK2P$iJ+cc}F&SBTqU>m{dp$i3F?TI({&){}X$-g8{%`fPIj;vc2<&Eu"
        b"+s_=~mTWn>v-YT2xTP*o+p7fvYGytHEfW66>SYUydmq^Gg#AJKhA6Dm?{j9`$>I*VKL@N406hG(b%J=?sJ;0;|K6fIYzQnuw"
        b"x*lx<z#FK{=FgDityF`H1grC@S7vMp2LbbXx8o{eGKuhm1X2J)rh$)F=Ld+&R5oB`HcNmPPL4FW$2%JPW+L%TnjMm)@`z&RR"
        b"_RkEIMivip-U0a!S2HFo0#E)lV`-1Z=ko+F?wuUp=_Sweo(&n)ZWt9O=F@ixR+eBl~rh+RpXv_XZT2b)c0$b37reZ{*ljfpl"
        b"H^3LBl`X3p)Oa>H;eX-%?eXWGp~<oX*v<?7P-am?~a=UD>dw9V=R+k!y*ri8?mKGW|!_%gN#ks<_7c&395ioHX=%kc}c%?^I"
        b"a?AZ}~fm>(+0KO6RiNkGhbY8roqOd|t!L0SDaQ%pdaZ%&Ba`i)o*AjDa*d3!21CiX5=8Xd8l8)+5{W~FI44lwV0K+(k_N&;x"
        b"`o}~bdEZ)EO8{rAio`7~C6f{sKZI<g%Yo8~?m%<00gD<AF>*sxnf7AxXzEA>1J|95jDnEsHw5kY6{{<vXiXNX8lMvHpnJsL+"
        b"}HiRj(3|VFL5*T8yWcYFx})xF6%@;|MM<=S=@V$ZuUSw{yp`MH<mN--XhxolD|v~Pbw=ERbcQuZvswLzo&S9U{u_f^_FUa8="
        b"RT`34nArAy`$Px%u~oem=2ht9khm02rCbg=rb#toA%ouH?8Y2a|DAP#1u~n6YHP^y+%{eQ_m`;?eZ$WQ9SErMgUby&8LhHfm"
        b"#{N_uF!&upio9+{^5ijArJ58dLE3#Mbx;ls=T=dQCFlf{ZmL(RnNh8GZsVZRIA<5+ShMWPDUg=y9yq;Y_PM%#1eev|l_W4(5"
        b"L%CvUuMx+1~;8x^wmw0!()@*ay6f-DDnw|*WEK4|$Y2~3pG8G_at&J3ADqcI>aNLei|Hx1J=Ou>Z+sXLagmzWve9?=e+oNLo"
        b";^-{$7ri>AdRHl~EA|mIB4dVxFA>;<>FTXl&O0<ZFFd}nqf*eD5N8lkIV&x{{aQ2BD8Nr)0z2ZU!*Fs=d_{6q-Ox(h+2mCM%"
        b"F$iEkB9VMm)Ut`FDNixbMtwrdE+$5P1pbUl@y#ehgQ%D#RR2jj3dcDg~Pj&givHyuIT8bLoV5IF<ID?4?dDL4B{vNSk9aw;#"
        b"m2M19O9TuUzhDL6WZAKYm<^J%+R>yCBRA>^Uc12Xr%zU+b)$r3PJQW9rmlNEEFpMOSGgTTg^!u|6V+<-WC?S(E{B+HQY8v)+"
        b"@!+Wg6<ojBsfeCJ1{jCp-ed%}PzGMms;Q@4-cR~3>W8&s2(3^JS9y4y{nN%c4VY65E(qOy@gFO9Ww8Y9amUi)eEW8T};iQ5O"
        b"=7}PUiqX~L%Xo48kZTYJfkc8uj<K6nrHDHPU8<JLWP@2_($bvO?hxd?4ssg$E!7Y|lDjw|!^+jlPAT0v-+)PbW!zyYqYV{bL"
        b"u1Ms~YrPr_*p(C#riEwQ|L@pZI~Ft|I!6*#k*D>Oh8ee`UtCid%@_BO!(Jq>f5Kv3oPwA{k8B&Il_?-tF<YY-lxX=v{#p;r`"
        b"b+h^2mverCOkEW(@TB&Bg(%$RC84yz8Z>ykBc%8001yvpWnwX_WAMK^~Z@_{~en7Qsjud1@!hl{}wwwuEuT9EKV1*{-^Uw+d"
        b"v+K?@^E0o_hSc*xssU;b2sU*WSyUhSVS3#Y|FY?g0B!NV0rk%9?>^4x~;-GFa|dvE}4{f@M8jX#AubJn4*E`vx_IW;CHu>vY"
        b"}kC77+;zyvA{?sJS%SO4#xH!M81!%ejBq!w~|dBmt!HxV9Jy8yUtb*z!}mGD&`Feh&Pbr3GCJCd(&x)R^9qSVcr2z$yLSs8U"
        b"w6XP67HCg$ZJ1)Ydn84hAc_Pz?TxS%?&wSFXG8bl|^rWAv9y*%gqgR+DgDl~7UVjYppO9cmas~Q`K;a?`y!-KYCFRsj#gn(-"
        b"_J$_cLAnA*^+T~&4XQiBkWk41tnyGyKf*|sdqbHZNANg@mPtiqSx@QO{~KyM#dE{^B>7Gr2_->+7oX56zn^7#=i`7|VnDMh#"
        b"By@ND5UhhU9k6+3eD~%5PGQ;7;x8LLo3XB^O3NF5!V<;)*@`{l6iifG5BMVBU#EGCsAumnfSKpfYxr3v0<dr`%6ae^09=`su"
        b"GTT9Azp0d~?U)iffAnQHx+;@KSCAj+1Fdg~}FDOt)ooBI*25UQ_r>D*)PD9CQ~Amc>Xjq9G$?h(HX>F7&hvZ*<8itKKKiH>("
        b"5=WtidieFpp@*75Ggzb+Yc1#!+&u|Z}%5|WJaE5@My$?77092q36)mc$}X)A(-+(7BDw-#qN4zO15IEY2{0%UiSUj9<<HY)@"
        b"6ox};?zmzs~Tm%qNv&Dkn?zZbWj^Wr<-2kqg@8OsU6A5FSf~oHv$H$aRgrJySfWzj?oarf4WT>z>JvVi?kqG6D0xQW%U;PG0"
        b"k$IE&xmcGv)?=u?lRE?AEGb)5VA^i!l-r1);IIUH?X6V^9+4y{Sv{5lcqO}L0Kdy!vSu7>2xmWlJQELbdDI;l2?mY&YAn<8-"
        b"nbRy|DXTvVh@iiYc9u}a_VGY_I;%)BlhmAzFcr;f~9<n35`(08<sgJK`b0GKstY%WhMSnmJkZ&D?naiCO`X!xeB<amjxsWQ<"
        b"^GveZ!stG0z@?kDLL(P3@(#2BLj2lCHLjwpOmM%3-*3L63H-K85h`h#9`v+e$1?dJNFBe<uQV?xHeIcJh{P{%rHbp-y51cY_"
        b"GhKM2Vhz<8RdfnjzF^L^YugsD*iCF%5%Gpl!HH40tBpZ*p}>t5^JAZzI33yV!0rwG5DCn9|;14GU?V$L7(ry&v`77ZLG1Z%~"
        b"LOQWt(QngKElW)p*(k!!?rB!?hMJ+rTC$~KYljshMhT__X4P4xjTEYc6m1l%^NO%{)V2dE|o?Pq&+yHVP!`>EujqI6%%;0Tg"
        b"@Ky<!7I!V2#ju0Q1X{87qIngvKnJ_vby>hb$6TXQetis}Bpw-VUU)SQ)S`lrC)9l2)2-zcZ-7CYQB$2RH^Y>(=jt()Ubs?#0"
        b"<~|%Y-kXT+-M!6JfczwUU*gsZAi|*2g^d@`-Ruq#R?c$<HkTGhmrQu2a_gCEW#9n^lNRnHGQtnG<9O227k7ga;?r`@+{v<Z8"
        b"PQmHrGpX^wAVHG!ax}y?lb7jlCbg!BAmPH+yZ(Ry7fj81Be|a$fj%?P^4bREy1YX!LMx_RsiNB}tBu1)0n~8KZnjgg0DcW(2"
        b"A10PlTL`IgnzD$k24OL=^C3=;JFEI_Fp;;9R?o+1d<a{q}iYwch_vN+v{??WIcfrLKD@){!m5xeAtj9uN67_hEa=7@Seydw!"
        b"~3v#f8ynq!=Q~Zc-@jn4=u{w>3y$n$m<E44Ys>8g1NL9c92RRbK+<*g(<(~{WH<i>0dRZl)$L4=OQLycI8NMadChv~0vCAsL"
        b"M3J&sXbT<q_Xh5g_|ZR#%EthFzDGbx%fHAK#S1X=^s<upRS&W}*Q-iChP@e{VY!_8i|l8hh<C=^9>{uJnz&grOncR|=)nHV$"
        b"9&ouNadLhkEa&!I@&77m;K=Lk2_;ScVXJGHSVyLkpO{Ng%nn=Y%y5c?Csf-7NmDw$#B|rxX3lSO(A8V4pA2A%n@4&Er^&W40"
        b"M*1r;}}(p+{=6@yLDL?LiitH48pn<LIg^nY)ESon9LvN`BH4_(m5y%mk=S@gV5o6#ap3d=p_I^<1^s_`QX^FEZnZ4a_kD?cW"
        b"AiAh+R!YGUFb|Ew$aq|@||X`IOR@f|y`Y}7#7f>oEYzomg_IHXL<GT5fDX=h2icq+(!7^Ar?leT_tl0}5UH<M2`B`4&rfF?k"
        b"lSy0eFdWR=+m3AajpKzaUoHLusGT1yn_J$v0f<poPTmxh~6n&M0ts?@(4XVkasamaoH7cyeC?3lxoL_@p{1^lk4u2A#d-~%D"
        b"@2nhvy@XeBgDcnC_^pu>Awn{2fm8)tUhJ2D`JF_ca+8ETlF_}Y$p&7b(P;I*`<Z5{lhIfJ008Q;r|JH};6p-eb-U*ihbQu9Q"
        b"^an5Wa=*p`LF3EEgxYiBa-O^onF;bKgX%LNNRN5Kbo?VhTRgTZjH9iOj+?6#}YhY`&yLI7HNx;ytigKP@a3w85tA@iTD<MmN"
        b"Y$NWUHvd$zj`9g(MUF{&i$75@C#t24i<v)v86MKGLhNYzMzl&?f5%)o)b?2A<b?b$$x?M*k<k00|K52V(W3L2Qt-*BsPGf!8"
        b"J6%hDwuP-uwom6Ex{XC2YJ=dR?7V!|TslJNaMFCC+OAjEB$F>o3bdg<??qo~`*4Za#;K<u5Jji^!w-qI@QHQ!bPKmm=FiZ7f"
        b"iYT=G$f0IbgU{Tf@(-oPHZd)Wj9o{@Ic=GzWWOt)VD%4k|bIIE;l!f2`3FQ{y{u1Z(p;a@vkTja*HCS3GQ~Cfg@r$t!6gxww"
        b"QT*i~?omVHY1+Zuqpszj3gBSOTdJ%dJvrDQyjoX@t|+rXHgf4eW8!Yk#j3#G=J{9X;efu)vwYZaj>g^F@jDcPfWsOI4|vBPj"
        b"l^~SyCl#;xC2r)uTx1yaJ^L|u<t|LE8BnYj|qjIIMpLGn{nafaJ+F;)>{y8d>Ug}O-wwq=Rbx+FIWHo000"
    ),
}
