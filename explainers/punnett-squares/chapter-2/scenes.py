"""Two Genes, Sixteen Chances.

Chapter 1 color map: purple dominant alleles, white recessive alleles,
green squares, yellow probability markers, and pale blue teaching labels.
Seed fills use the colors of the actual phenotypes.
"""

from bp_parts import *  # noqa: F401,F403
from bp_style import EndCard


PURPLE = "#B58CD9"
WHITE = "#FFFFFF"
PALE_BLUE = BLUE
LEAF = "#4A835B"
GRID_FILL = "#263F34"
GRID_LIT = "#3E563A"
GAMETES = ("RY", "Ry", "rY", "ry")
PHENOTYPES = (("round", "yellow"), ("round", "green"),
              ("wrinkled", "yellow"), ("wrinkled", "green"))


def point(x, y):
    return np.array([x, y, 0.0])


def allele(letter, size=0.68, font_size=30):
    color = PURPLE if letter.isupper() else WHITE
    card = RoundedRectangle(width=size, height=size, corner_radius=0.12,
                            color=color, stroke_width=3, fill_opacity=1,
                            fill_color="#392C4C" if letter.isupper() else "#303744")
    return VGroup(card, M(letter, font_size, color, weight=BOLD).move_to(card))


def allele_row(letters, at, size=0.68, gap=0.10, font_size=30):
    return VGroup(*(allele(letter, size, font_size) for letter in letters)
                  ).arrange(RIGHT, buff=gap).move_to(at)


def label(text, at, size=32, color=PALE_BLUE):
    return T(text, size, color, weight=BOLD).move_to(at)


def pea(shape="round", color="yellow", height=1.0):
    fill = YELLOW if color == "yellow" else GREEN
    if color == "neutral":
        fill = PALE_BLUE
    if color == "intermediate":
        fill = "#B9BA64"
    if shape == "round":
        body = Circle(radius=0.5, color=fill)
    else:
        outline = [
            (0.5 + 0.055 * np.cos(7 * a)) * np.array([np.cos(a), np.sin(a), 0])
            for a in np.linspace(0, TAU, 42, endpoint=False)
        ]
        body = VMobject(color=fill).set_points_smoothly([*outline, outline[0]])
    body.set_height(height).set_fill(fill, 0.78).set_stroke(width=3)
    shine = Ellipse(width=0.22 * height, height=0.10 * height, color=WHITE,
                    stroke_width=0, fill_opacity=0.56).rotate(0.58)
    shine.move_to(body.get_center() + UL * height * 0.19)
    return VGroup(body, shine)


def genotype(row, column):
    pairs = zip(row, column)
    return "".join("".join(sorted(pair, key=str.islower)) for pair in pairs)


def phenotype(genes):
    return ("round" if "R" in genes[:2] else "wrinkled",
            "yellow" if "Y" in genes[2:] else "green")


CROSSES = tuple(genotype(row, col) for row in GAMETES for col in GAMETES)
GROUPS = tuple(
    tuple(i for i, genes in enumerate(CROSSES) if phenotype(genes) == traits)
    for traits in PHENOTYPES
)
COUNTS = np.array([len(group) for group in GROUPS])
CHANCES = COUNTS / len(CROSSES)
OBSERVED = np.array([315, 108, 101, 32])
EXPECTED = np.rint(OBSERVED.sum() * CHANCES).astype(int)


class SquareDiagram(VGroup):
    """A Punnett square with independently revealable headers and boxes."""

    def __init__(self, gametes=GAMETES, center=(2.68, -0.48), cell=1.35, content="genes",
                 tile_fill=GRID_FILL, tile_opacity=1):
        n = len(gametes)
        x, y = center
        step = (np.arange(n) - (n - 1) / 2) * cell
        self.centers = [point(x + dx, y - dy) for dy in step for dx in step]
        self.tiles = VGroup(*(
            Square(cell - 0.085, color=GREEN, stroke_width=3.2,
                   fill_color=tile_fill, fill_opacity=tile_opacity).move_to(pos)
            for pos in self.centers
        )).set_z_index(-1)
        self.top = VGroup(*(
            allele_row(g, point(x + dx, y + n * cell / 2 + 0.53), size=0.48, gap=0.10,
                       font_size=28)
            for dx, g in zip(step, gametes)
        ))
        self.side = VGroup(*(
            allele_row(g, point(x - n * cell / 2 - 0.70, y - dy), size=0.48, gap=0.10,
                       font_size=28)
            for dy, g in zip(step, gametes)
        ))
        self.genes = VGroup(*(
            M(genotype(row, col), 28 if n == 4 else 38, TEXT, weight=BOLD).move_to(pos)
            for (row, col), pos in zip(((r, c) for r in gametes for c in gametes), self.centers)
        ))
        self.seeds = VGroup(*(
            pea(*phenotype(genes), height=0.73).move_to(pos)
            for genes, pos in zip(CROSSES, self.centers)
        )) if n == 4 else VGroup()
        super().__init__(self.tiles, self.top, self.side)
        if content == "genes":
            self.add(self.genes)
        elif content == "seeds":
            self.add(self.seeds)
        elif content == "both":
            for genes, seed, center in zip(self.genes, self.seeds, self.centers):
                genes.move_to(center + DOWN * 0.35).set_opacity(0.68)
                seed.set_height(0.61).move_to(center + UP * 0.24)
            self.add(self.genes, self.seeds)


def hook_square(expanded=False):
    """Chapter 1's Pp board, with room for a second allele pair to enter."""
    unit = 2.62 if expanded else 2.43
    x, y = (-1.55, -0.12) if expanded else (-1.65, 0.02)
    centers = [point(x + dx * unit / 2, y + dy * unit / 2)
               for dy in (1, -1) for dx in (-1, 1)]
    tiles = VGroup(*(Square(unit - 0.085, color=GREEN, stroke_width=3.2,
                            fill_color=GRID_FILL, fill_opacity=1).move_to(at)
                     for at in centers)).set_z_index(-1)
    headers = VGroup()
    for letter, positions in zip("Pp", ((point(centers[0][0], 3.02), point(-4.74, centers[0][1])),
                                          (point(centers[1][0], 3.02), point(-4.74, centers[2][1])))):
        color = PURPLE if letter == "P" else WHITE
        fill = "#392C4C" if letter == "P" else "#303744"
        for at in positions:
            shell = Circle(radius=0.48, color=color, stroke_width=3,
                           fill_color=fill, fill_opacity=1).move_to(at)
            headers.add(VGroup(shell, M(letter, 35, color, weight=BOLD).move_to(at)))
    cards = VGroup(*(allele_row(g, at, size=0.69, gap=0.17, font_size=32)
                     for g, at in zip(("PP", "Pp", "Pp", "pp"), centers)))
    return VGroup(tiles, headers, cards)


def second_pairs():
    return VGroup(allele_row("Yy", point(-5.89, 0.03), size=0.70),
                  allele_row("Yy", point(2.07, 2.74), size=0.70))


def blossom(at):
    """Use the same pea-flower silhouette as chapter 1."""
    banner = Ellipse(width=1.65, height=1.18, color=PURPLE, stroke_width=2,
                     fill_opacity=0.87).move_to(UP * 0.33)
    wings = VGroup(*(Ellipse(width=0.99, height=0.66, color=PURPLE, stroke_width=2,
                             fill_opacity=0.98).rotate(sign * 0.42)
                     .move_to(point(sign * 0.38, -0.15)) for sign in (-1, 1)))
    keel = Ellipse(width=0.62, height=0.44, fill_color="#775596", stroke_width=0,
                   fill_opacity=1).move_to(DOWN * 0.24)
    return VGroup(banner, wings, keel).scale_to_fit_width(1.79).move_to(at)


def parent_plant(x):
    stem = Line(point(x, 1.98), point(x, -1.48), color=LEAF, stroke_width=8)
    leaves, twigs = VGroup(), VGroup()
    for side, y in [(-1, 0.38), (1, 0.37), (-1, -1.10)]:
        twig = Line(point(x, y), point(x + side * 1.26, y), color=LEAF, stroke_width=5)
        leaf = Ellipse(width=1.26, height=0.51, stroke_color=GREEN, stroke_width=1.5,
                       fill_color=LEAF, fill_opacity=1).rotate(side * 0.26)
        leaves.add(leaf.move_to(point(x + side * 1.55, y + 0.09)))
        twigs.add(twig)
    return VGroup(stem, twigs, leaves, blossom(point(x, 2.38)))


def sex_cell(at, radius_x=0.97, radius_y=0.50):
    return Ellipse(width=2 * radius_x, height=2 * radius_y, color=PALE_BLUE,
                   stroke_width=3, fill_opacity=0.15).move_to(at)


def gamete_cell(letters, at, size=0.59):
    return VGroup(sex_cell(at), allele_row(letters, at, size=size))


def segment(a, b, start=0.0, end=0.0, color=YELLOW, width=4):
    direction = (b - a) / np.linalg.norm(b - a)
    return Line(a + start * direction, b - end * direction, color=color, stroke_width=width)


class ChoiceTree(VGroup):
    """The same six choices and four sex-cell slots across the predict sequence."""

    def __init__(self):
        self.root = Dot(point(-5.55, 0), radius=0.19, color=PALE_BLUE)
        ys = (2.13, 0.72, -0.72, -2.13)
        shapes = [point(-2.87, 1.40), point(-2.87, -1.40)]
        colors = [point(0.19, y) for y in ys]
        leaves = [point(4.45, y) for y in ys]
        self.first = VGroup(*(segment(self.root.get_center(), p, 0.24, 0.59) for p in shapes))
        self.second = VGroup(*(segment(shapes[i // 2], p, 0.59, 0.56)
                               for i, p in enumerate(colors)))
        self.last = VGroup(*(segment(p, q, 0.59, 1.05) for p, q in zip(colors, leaves)))
        self.shapes = VGroup(*(allele(letter, 0.93, 39).move_to(p) for letter, p in zip("Rr", shapes)))
        self.colors = VGroup(*(allele(letter, 0.88, 38).move_to(p) for letter, p in zip("YyYy", colors)))
        self.cells = VGroup(*(sex_cell(p) for p in leaves))
        self.tag = scope_tag("schematic", size=28, color=PALE_BLUE)
        super().__init__(self.root, self.first, self.second, self.last, self.shapes,
                         self.colors, self.cells, self.tag)

    def hidden(self):
        cards = VGroup(*(chip("?", PALE_BLUE, size=32, pad=0.13).move_to(cell)
                         for cell in self.cells))
        for card in cards:
            card[0].set_fill("#203949", opacity=1)
        return cards

    def markers(self, at_end=False):
        return VGroup(*(Dot((path.get_end() if at_end else self.first[i // 2].get_start()),
                            radius=0.10, color=YELLOW)
                        for i, path in enumerate(self.last)))

    def answers(self):
        return VGroup(*(allele_row(g, cell.get_center(), size=0.56)
                        for g, cell in zip(GAMETES, self.cells)))


def path_traces(tree):
    groups = (tree.first, tree.second, tree.last)
    return tuple(VGroup(*(path.copy().set_stroke(YELLOW, width=15) for path in branches))
                 for branches in groups)


def lit_leaves(tree):
    return tree.cells.animate.set_stroke(YELLOW, width=4).set_fill(YELLOW, 0.47)


def solved_paths(tree):
    for cell in tree.cells:
        cell.set_stroke(YELLOW, width=4).set_fill(YELLOW, 0.47)
    return VGroup(*path_traces(tree))


QUESTION = "How many sex-cell types can this parent make?"


def predict_question():
    return question_card(QUESTION, size=34, y=-3.05, left=-5.70, max_w=10.1)


def inspection_cells():
    return VGroup(*(gamete_cell(g, point(-4.65 + 3.10 * i, 0.68))
                    for i, g in enumerate(GAMETES)))


def staging_cells():
    return VGroup(*(gamete_cell(g, point(-4.11, 1.85 - 1.38 * i), size=0.56)
                    for i, g in enumerate(GAMETES)))


def revealed_types():
    cards = VGroup(*(allele_row(g, point(-4.43, 2.09 - 1.22 * i), size=0.56)
                     for i, g in enumerate(GAMETES)))
    share = M("1/4 each", 35, YELLOW).move_to(point(-4.43, -2.69))
    return cards, share


def growing_square():
    """The outline of the same grid that will receive the two parents' types."""
    board = SquareDiagram(content=None)
    corners = (0, 3, 12, 15)
    partial = VGroup(*(board.tiles[i] for i in corners))
    return board, partial


def top_header_path(start, end, alpha):
    # Spread the rows across the columns before they converge at the top edge.
    return start + (end - start) * np.array([alpha, alpha**4, alpha])


def moving_cards(scene, sources, targets, **kwargs):
    # Restore each source only after the traveling copy has cleared it.
    scene.remove(*sources)
    return AnimationGroup(*(
        ReplacementTransform(source.copy(), target, **kwargs)
        for source, target in zip(sources, targets)
    ), Succession(Wait(0.58), FadeIn(VGroup(*sources), run_time=0.42)))


class S00Hook(SpokenScene):
    def construct(self):
        old = hook_square()
        pairs = second_pairs()
        self.add(old)
        self.at("followed one gene")
        self.play(old[0].animate.set_fill(GRID_LIT, 1), run_time=1.25)
        self.at("what changes")
        self.play(FadeIn(pairs[0], shift=RIGHT * 0.78), run_time=1.55)
        self.at("same cross")
        self.play(FadeIn(pairs[1], shift=LEFT * 0.78), run_time=1.35)
        self.at("the grid must track")
        self.play(Transform(old, hook_square(True)), run_time=1.95)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Mendel and Punnett Squares"
    TITLE = "Two Genes, Sixteen Chances"

    def construct(self):
        grid, pairs = hook_square(True), second_pairs()
        title = T(self.TITLE.replace(", ", ",\n"), 46, TEXT, font=TITLE_FONT).move_to(point(3.80, 0.53))
        self.add(grid, pairs)
        self.play(FadeIn(title), run_time=0.55)
        self.wait(max(0.10, self.narration_s - self.elapsed()))


class S02Traits(SpokenScene):
    def construct(self):
        shapes = VGroup(pea("round", "neutral", 2.05), pea("wrinkled", "neutral", 2.05))
        colors = VGroup(pea("round", "yellow", 2.05), pea("round", "green", 2.05))
        xs = (-4.81, -2.00, 2.0, 4.81)
        for drawing, x in zip([*shapes, *colors], xs):
            drawing.move_to(point(x, 0.31))
        left = label("Seed shape", point(-3.40, 2.45), 38)
        right = label("Seed color", point(3.40, 2.45), 38)
        deck = [VGroup(allele(letter, 0.96, 44), label(name, ORIGIN, 32))
                .arrange(DOWN, buff=0.23).move_to(point(x, -1.89))
                for letter, name, x in zip("RrYy", ("Round", "Wrinkled", "Yellow", "Green"), xs)]
        self.add(shapes)
        self.at("seed shape")
        self.play(FadeIn(left), run_time=0.60)
        self.at("and seed color")
        self.play(FadeIn(colors), FadeIn(right), run_time=1.22)
        self.at("capital r and")
        self.play(shapes[0].animate.scale(1.08), FadeIn(deck[0], shift=UP * 0.16), run_time=1.13)
        self.at("small r for shape")
        self.play(shapes[1].animate.scale(1.08), FadeIn(deck[1], shift=UP * 0.16), run_time=1.30)
        self.at("capital y and")
        self.play(colors[0].animate.scale(1.08), FadeIn(deck[2], shift=UP * 0.16), run_time=0.73)
        self.at("small y track color")
        self.play(colors[1].animate.scale(1.08), FadeIn(deck[3], shift=UP * 0.16), run_time=1.05)
        self.finish()


class S03Parent(SpokenScene):
    def construct(self):
        xs = (-3.18, 3.18)
        plants = VGroup(*(parent_plant(x) for x in xs))
        rows = [VGroup(allele_row("Rr", point(x, 0.96), 0.77, 0.19, 36),
                       allele_row("Yy", point(x, -0.35), 0.77, 0.19, 36)) for x in xs]
        cells = VGroup(*(sex_cell(point(x, -2.43), 1.23, 0.59) for x in xs))
        picks = ("RY", "ry")
        selected = [allele_row(g, cell.get_center(), size=0.68, gap=0.20)
                    for g, cell in zip(picks, cells)]
        self.add(plants)
        self.at("each parent is")
        self.play(LaggedStart(*(FadeIn(row) for pair in rows for row in pair), lag_ratio=0.18),
                  run_time=2.55)
        self.at("every sex cell")
        self.play(FadeIn(cells), run_time=0.72)
        self.at("one shape allele")
        sources = [rows[i][0][i] for i in range(2)]
        self.play(*(ReplacementTransform(source, example[0], path_arc=arc)
                    for source, example, arc in zip(sources, selected, (-1.65, 1.65))),
                  run_time=1.12)
        self.at("one color allele")
        sources = [rows[i][1][i] for i in range(2)]
        # Route the shape card outside the color row's footprint, then take the
        # color allele into the open half of the same cell.
        self.play(*(ReplacementTransform(source, example[1]) for source, example in zip(sources, selected)),
                  run_time=0.99)
        self.finish()


class S04Independent(SpokenScene):
    def construct(self):
        tree = ChoiceTree()
        pair = VGroup(allele("R", 1.24, 46).move_to(point(-4.78, 0.90)),
                      allele("r", 1.24, 46).move_to(point(-4.78, -0.90)))
        self.add(tree.root, pair)
        self.at("in this model")
        self.play(FadeIn(tree.tag), run_time=0.55)
        self.at("the genes assort")
        self.play(*(ReplacementTransform(card, target) for card, target in zip(pair, tree.shapes)),
                  run_time=1.65)
        self.play(*(Create(path) for path in tree.first), run_time=0.78)
        self.at("receiving either shape")
        self.play(LaggedStart(*(Create(path) for path in tree.second), lag_ratio=0.42),
                  run_time=2.48)
        self.at("which color allele")
        self.play(LaggedStart(*(FadeIn(card) for card in tree.colors), lag_ratio=0.34),
                  run_time=1.35)
        self.at("that creates every pairing")
        self.play(LaggedStart(*(Create(path) for path in tree.last), lag_ratio=0.22),
                  run_time=0.90)
        self.play(FadeIn(tree.cells), run_time=0.95)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        tree = ChoiceTree()
        hidden, dots = tree.hidden(), tree.markers()
        first, second, last = path_traces(tree)
        self.add(tree)
        self.at("predict how many")
        self.play(FadeIn(predict_question()), run_time=0.63)
        self.play(LaggedStart(*(FadeIn(card) for card in hidden), lag_ratio=0.41),
                  tree.cells.animate.set_fill(PALE_BLUE, 0.39), run_time=1.98)
        self.at("can make")
        self.play(FadeIn(dots), run_time=0.48)
        self.at("follow every path")
        self.play(*(MoveAlongPath(dot, tree.first[i // 2]) for i, dot in enumerate(dots)),
                  *(Create(path) for path in first), run_time=0.65, rate_func=linear)
        self.play(*(dot.animate.move_to(path.get_start()) for dot, path in zip(dots, tree.second)),
                  run_time=0.20)
        self.play(*(MoveAlongPath(dot, path) for dot, path in zip(dots, tree.second)),
                  *(Create(path) for path in second), run_time=0.80, rate_func=linear)
        self.play(*(dot.animate.move_to(path.get_start()) for dot, path in zip(dots, tree.last)),
                  run_time=0.20)
        self.play(*(MoveAlongPath(dot, path) for dot, path in zip(dots, tree.last)),
                  *(Create(path) for path in last), run_time=1.55, rate_func=linear)
        self.play(lit_leaves(tree), run_time=0.88)
        self.finish()


class S06Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        tree = ChoiceTree()
        trails = solved_paths(tree)
        self.add(tree, trails, tree.hidden(), tree.markers(at_end=True), predict_question())
        self.wait(4.5)


class S07Reveal(SpokenScene):
    def construct(self):
        tree = ChoiceTree()
        hidden, dots, answers = tree.hidden(), tree.markers(at_end=True), tree.answers()
        question = predict_question()
        trails = solved_paths(tree)
        self.add(tree, trails, hidden, dots, question)
        self.at("the paths make")
        self.play(FadeOut(question), FadeOut(trails),
                  tree.cells.animate.set_stroke(PALE_BLUE, width=3).set_fill(PALE_BLUE, 0.15),
                  run_time=0.30)
        cues = ("capital r capital y", "capital r small y",
                "small r capital y", "and small r small y")
        for cue, cell, question_mark, answer in zip(cues, tree.cells, hidden, answers):
            self.at(cue)
            self.play(swap(question_mark, answer, run_time=0.86),
                      cell.animate.set_stroke(YELLOW, width=4).set_fill(YELLOW, 0.47),
                      run_time=0.86)
        self.play(FadeOut(tree), FadeOut(dots), run_time=0.40)
        grid, corners = growing_square()
        # Move the revealed cards to the crossing's staging area before
        # sending a copy of each type to the second parent axis.
        staged, shares = revealed_types()
        self.play(*(ReplacementTransform(a, b) for a, b in zip(answers, staged)),
                  FadeIn(corners), run_time=1.08)
        self.at("each type is equally")
        self.play(moving_cards(self, staged, grid.top, path_func=top_header_path), run_time=1.15)
        self.play(moving_cards(self, staged, grid.side), FadeIn(shares), run_time=0.95)
        self.finish()


class S07Complete(SpokenScene):
    def construct(self):
        cells = inspection_cells()
        grid, corners = growing_square()
        staged, shares = revealed_types()
        self.add(corners, grid.top, grid.side, *staged, shares)
        self.at("each sex cell carries")
        self.play(FadeOut(VGroup(corners, grid.top, grid.side, shares)), run_time=0.38)
        self.play(*(ReplacementTransform(a, b[1]) for a, b in zip(staged, cells)),
                  FadeIn(VGroup(*(cell[0] for cell in cells))), run_time=0.85)
        self.play(*(cell[0].animate.stretch(1.40, 1) for cell in cells), run_time=0.42)
        self.play(*(AnimationGroup(
            cell[1][0].animate.shift(LEFT * 0.16), cell[1][1].animate.shift(RIGHT * 0.16))
            for cell in cells), run_time=1.2)
        cell_rule = label("One shape allele + one color allele", point(0, 2.02), 34)
        self.play(FadeIn(cell_rule), run_time=0.85)
        self.at("no path carries")
        wrong_shape = gamete_cell("RR", point(-2.0, -1.64))
        self.play(FadeIn(wrong_shape), run_time=0.63)
        no_shape = label("×", point(-0.67, -1.64), 52, RED)
        self.at("both shape alleles")
        self.play(FadeIn(no_shape, scale=1.35), run_time=0.65)
        self.at("or both color")
        wrong_color = gamete_cell("Yy", point(1.51, -1.64))
        no_color = label("×", point(2.85, -1.64), 52, RED)
        self.play(FadeIn(wrong_color), run_time=0.50)
        self.at("color alleles")
        self.play(FadeIn(no_color, scale=1.35), run_time=0.45)
        self.wait(1.0)
        self.at("one parent", lead=-0.55)
        self.play(FadeOut(VGroup(wrong_shape, wrong_color, no_shape, no_color, cell_rule)),
                  run_time=0.20)
        self.play(*(ReplacementTransform(old, new) for old, new in zip(cells, staging_cells())),
                  run_time=0.80)
        self.finish()


class S08Expand(SpokenScene):
    def construct(self):
        grid = SquareDiagram(content=None)
        types = staging_cells()
        cards = [cell[1] for cell in types]
        self.add(types)
        self.at("place those sex cell types")
        self.play(moving_cards(self, cards, grid.top, path_func=top_header_path), run_time=1.37)
        self.at("along both sides")
        self.play(moving_cards(self, cards, grid.side), run_time=1.78)
        self.at("the square expands")
        self.play(LaggedStart(*(GrowFromPoint(tile, grid.centers[0]) for tile in grid.tiles),
                              lag_ratio=0.12), run_time=2.30)
        self.at("each box receives")
        diagonals = [[grid.genes[4 * r + c] for r in range(4) for c in range(4) if r + c == k]
                     for k in range(7)]
        self.play(FadeOut(types),
                  LaggedStart(*(FadeIn(VGroup(*texts)) for texts in diagonals), lag_ratio=0.56),
                  run_time=2.88)
        self.finish()


def meeting_example():
    """Magnified off-grid work area for the RY × ry square."""
    center = point(-3.92, -0.72)
    box = RoundedRectangle(width=4.72, height=3.76, corner_radius=0.24,
                           color=GREEN, stroke_width=3, fill_opacity=0.26).move_to(center)
    cards = {
        "R": allele("R", 0.84, 40).move_to(center + point(-1.62, 0.70)),
        "Y": allele("Y", 0.84, 40).move_to(center + point(-0.57, 0.70)),
        "r": allele("r", 0.84, 40).move_to(center + point(0.57, 0.70)),
        "y": allele("y", 0.84, 40).move_to(center + point(1.62, 0.70)),
    }
    return center, box, cards


class S08Read(SpokenScene):
    def construct(self):
        grid = SquareDiagram()
        self.add(grid)
        center, box, cards = meeting_example()
        detail_index = 3
        self.at("read each box")
        involved = [*grid.side[0], *grid.top[-1]]
        self.play(grid.tiles[detail_index].animate.set_stroke(YELLOW, width=6).set_fill(YELLOW, 0.32),
                  *(card[0].animate.set_stroke(YELLOW, width=4) for card in involved), run_time=0.62)
        self.play(FadeIn(box), run_time=0.65)
        self.play(FadeIn(VGroup(cards["R"], cards["Y"]), shift=DOWN * 0.12),
                  FadeIn(VGroup(cards["r"], cards["y"]), shift=DOWN * 0.12), run_time=1.03)
        self.at("combine the shape")
        self.play(cards["R"].animate.move_to(center + point(-1.61, -0.62)),
                  cards["r"].animate.move_to(center + point(-0.57, -0.62)),
                  run_time=1.28)
        self.at("then the color")
        self.play(cards["Y"].animate.move_to(center + point(0.57, -0.62)),
                  cards["y"].animate.move_to(center + point(1.61, -0.62)),
                  run_time=1.62)
        self.at("the finished genotype")
        result = M("RrYy", 47, TEXT, weight=BOLD).move_to(center + point(-1.13, -0.15))
        seed = pea("round", "neutral", 1.81).move_to(center + point(1.21, 0.05))
        self.play(FadeOut(VGroup(*cards.values())), run_time=0.37)
        self.play(FadeIn(result), GrowFromCenter(seed), run_time=0.89)
        self.at("both visible traits")
        self.play(Transform(seed, pea("round", "yellow", 1.81).move_to(seed)), run_time=1.19)
        self.finish()


class S09Group(SpokenScene):
    def construct(self):
        grid = SquareDiagram()
        target = SquareDiagram(content="both")
        self.add(grid)
        self.at("now group boxes")
        self.play(LaggedStart(*(gene.animate.move_to(new).set_opacity(0.68)
                                for gene, new in zip(grid.genes, target.genes)),
                              lag_ratio=0.04), run_time=1.20)
        outlines = VGroup(*(pea("round", "neutral", 0.61).move_to(seed) for seed in target.seeds))
        self.play(LaggedStart(*(GrowFromCenter(seed) for seed in outlines), lag_ratio=0.04),
                  run_time=1.45)
        self.at("a dominant shape allele")
        shape_title = label("Seed shape", point(-3.42, 1.24), 37)
        shape_examples = VGroup(pea("round", "neutral", 1.44), pea("wrinkled", "neutral", 1.44))
        shape_examples.arrange(RIGHT, buff=0.56).move_to(point(-3.42, 0.02))
        wrinkles = [i for i, genes in enumerate(CROSSES) if phenotype(genes)[0] == "wrinkled"]
        self.play(FadeIn(shape_title), FadeIn(shape_examples[0]),
                  LaggedStart(*(grid.tiles[i].animate.set_fill(YELLOW, 0.30) for i in range(16)
                                if i not in wrinkles), lag_ratio=0.10), run_time=1.30)
        self.play(FadeIn(shape_examples[1]),
                  LaggedStart(*(Transform(outlines[i], pea("wrinkled", "neutral", 0.61).move_to(outlines[i]))
                                for i in wrinkles), lag_ratio=0.24), run_time=1.25)
        self.at("a dominant color allele")
        color_title = label("Seed color", point(-3.42, 1.24), 37)
        self.play(swap(shape_title, color_title, run_time=0.69), run_time=0.69)
        example_targets = (pea("round", "yellow", 1.44), pea("wrinkled", "green", 1.44))
        self.play(*(Transform(seed, visual.move_to(seed)) for seed, visual in zip(shape_examples, example_targets)),
                  LaggedStart(*(Transform(seed, new) for seed, new in zip(outlines, target.seeds)),
                              lag_ratio=0.10),
                  grid.tiles.animate.set_fill(GRID_FILL, 1),
                  run_time=2.45)
        self.finish()


class PhenotypeBins(VGroup):
    """Four tally trays in the same category order used by the bar charts."""

    def __init__(self):
        self.frames, self.names, self.fractions, self.seeds = (VGroup() for _ in range(4))
        for i, (traits, count) in enumerate(zip(PHENOTYPES, COUNTS)):
            y = 2.11 - 1.35 * i
            accents = YELLOW if traits[1] == "yellow" else GREEN
            panel = RoundedRectangle(width=5.22, height=1.20, corner_radius=0.15,
                                     color=accents, stroke_width=2.5, fill_opacity=0.15)
            panel.move_to(point(-3.92, y))
            name = label(" ".join(traits).capitalize(), ORIGIN, 29)
            name.align_to(panel, LEFT).shift(RIGHT * 0.23).set_y(y + 0.25)
            fraction = M(f"{count}/16", 29, YELLOW).move_to(point(-2.32, y - 0.24))
            fraction.align_to(panel, RIGHT).shift(LEFT * 0.23)
            seeds = VGroup(*(pea(*traits, height=0.29).move_to(point(-6.12 + 0.34 * j, y - 0.25))
                             for j in range(count)))
            self.frames.add(panel)
            self.names.add(name)
            self.fractions.add(fraction)
            self.seeds.add(seeds)
        super().__init__(self.frames, self.names, self.fractions, self.seeds)


def ratio_label():
    ratio = " : ".join(str(n) for n in COUNTS)
    return M(f"{ratio} of {len(CROSSES)}", 33, YELLOW, weight=BOLD).move_to(point(-3.96, -3.00))


class S10Ratio(SpokenScene):
    def construct(self):
        grid = SquareDiagram(content="both")
        bins = PhenotypeBins()
        self.add(grid)
        self.at("count the boxes")
        self.play(FadeIn(bins.frames), FadeIn(bins.names), FadeOut(grid.genes), run_time=0.65)
        for i, cue in enumerate(("9 round yellow", "3 round green", "3 wrinkled yellow", "1 wrinkled green")):
            self.at(cue)
            visual = [grid.seeds[j] for j in GROUPS[i]]
            self.play(LaggedStart(*(ReplacementTransform(old, new, path_arc=0.12)
                                    for old, new in zip(visual, bins.seeds[i])),
                                  lag_ratio=0.14),
                      FadeIn(bins.fractions[i]), run_time=0.95 if i < 3 else 0.85)
        self.at("that is 9")
        self.play(grid.tiles.animate.set_fill(GRID_FILL, 0.82),
                  FadeIn(ratio_label(), shift=UP * 0.16), run_time=1.48)
        self.finish()


class S10Rare(SpokenScene):
    def construct(self):
        grid = SquareDiagram(content=None, tile_opacity=0.82)
        bins, ratio = PhenotypeBins(), ratio_label()
        self.add(grid, bins, ratio)
        rare_index = GROUPS[-1][0]
        self.at("the smallest group")
        ordinary = VGroup(*(group[i] for group in (bins.names, bins.fractions, bins.seeds)
                            for i in range(3)))
        self.play(ordinary.animate.set_opacity(0.26), FadeOut(ratio),
                  *(panel.animate.set_fill(opacity=0.06).set_stroke(opacity=0.29)
                    for panel in bins.frames[:3]),
                  bins.frames[-1].animate.set_stroke(YELLOW, width=4).set_fill(GREEN, 0.34),
                  run_time=1.05)
        rr_yy = grid.genes[rare_index]
        self.at("recessive alleles")
        self.play(FadeIn(rr_yy, scale=0.80), run_time=0.65)
        row_cards, col_cards = grid.side[-1], grid.top[-1]
        row_y = grid.centers[rare_index][1]
        col_x = grid.centers[rare_index][0]
        row_trace = VGroup(*(grid.tiles[i] for i in range(12, 15)))
        column_trace = VGroup(*(grid.tiles[i] for i in (3, 7, 11)))
        self.at("that combination occupies")
        self.play(*(card[0].animate.set_stroke(YELLOW, width=4)
                    for card in [*row_cards, *col_cards]), run_time=0.58)
        self.play(LaggedStart(*(box.animate.set_fill("#6C5E2E", 1)
                                for box in [*row_trace, *column_trace]), lag_ratio=0.24),
                  run_time=1.85)
        self.at("bottom corner")
        corner = grid.tiles[rare_index]
        marker = pea("wrinkled", "green", 0.64).move_to(point(col_x, row_y + 0.23))
        self.play(rr_yy.animate.shift(DOWN * 0.33),
                  corner.animate.set_stroke(YELLOW, width=6).set_fill(GREEN, 0.46),
                  run_time=0.67)
        self.play(GrowFromCenter(marker), run_time=0.88)
        self.finish()


SAMPLE_SIZE = int(OBSERVED.sum())
DRAWS = np.random.default_rng(34).choice(len(PHENOTYPES), size=SAMPLE_SIZE, p=CHANCES)
CUMULATIVE = np.vstack([np.zeros(4, dtype=int), np.cumsum(np.eye(4, dtype=int)[DRAWS], axis=0)])


class OutcomeChart(VGroup):
    """Horizontal bars on a shared 0–100% scale with separate end readouts."""

    def __init__(self):
        self.x = -2.12
        self.track_width = 6.88
        self.ys = (2.05, 0.63, -0.79, -2.21)
        self.colors = [YELLOW if color == "yellow" else GREEN for _, color in PHENOTYPES]
        self.tracks, self.markers, types = VGroup(), VGroup(), VGroup()
        for y, traits, chance, color in zip(self.ys, PHENOTYPES, CHANCES, self.colors):
            icon = pea(*traits, height=0.72).move_to(point(-6.03, y))
            name = label("\n".join(traits).capitalize(), point(-4.41, y), 31)
            name.align_to(icon.get_right() + RIGHT * 0.24, LEFT)
            track = RoundedRectangle(width=self.track_width, height=0.76, corner_radius=0.11,
                                     color=PALE_BLUE, stroke_width=1.5, fill_opacity=0.10)
            track.move_to(point(self.x + self.track_width / 2, y))
            x = self.bar_x(chance)
            marker = DashedLine(point(x, y - 0.53), point(x, y + 0.53), color=WHITE,
                                stroke_width=3, dash_length=0.08, dashed_ratio=0.62)
            types.add(VGroup(icon, name))
            self.tracks.add(track)
            self.markers.add(marker)
        super().__init__(self.tracks, types)

    def bar_x(self, fraction):
        return self.x + 0.10 + float(fraction) * (self.track_width - 0.20)

    def bar(self, row, share):
        left = self.x + 0.10
        width = max(0.001, self.bar_x(share) - left)
        return Rectangle(width=width, height=0.58, color=self.colors[row], stroke_width=0,
                         fill_opacity=0.73 if share > 0 else 0).move_to(point(left + width / 2, self.ys[row]))

    def readout(self, row, count, color=TEXT):
        return M(str(count), 34, color, weight=BOLD).move_to(point(5.63, self.ys[row]))

    def filled(self, counts):
        total = max(1, sum(counts))
        return VGroup(*(self.bar(i, count / total) for i, count in enumerate(counts)))

    def expected_key(self):
        dash = DashedLine(LEFT * 0.32, RIGHT * 0.32, color=WHITE,
                          stroke_width=3, dash_length=0.12)
        return VGroup(dash, T("Predicted share", 28, TEXT)).arrange(RIGHT, buff=0.18).move_to(point(3.55, -3.16))


class S11Samples(SpokenScene):
    def construct(self):
        chart = OutcomeChart()
        sample = ValueTracker(0)
        def sampled_bar(row):
            n = round(sample.get_value())
            return chart.bar(row, CUMULATIVE[n, row] / max(1, n))

        bars = VGroup(*(always_redraw(lambda i=i: sampled_bar(i)) for i in range(4)))
        numbers = VGroup(*(always_redraw(
            lambda i=i: chart.readout(i, CUMULATIVE[round(sample.get_value()), i]))
                           for i in range(4)))
        total = counter("{:.0f} seeds", sample, at=point(-3.75, 3.13), size=32, color=PALE_BLUE)
        self.add(chart)
        self.at("the ratio describes")
        self.play(LaggedStart(*(Create(mark) for mark in chart.markers), lag_ratio=0.36),
                  FadeIn(chart.expected_key()), run_time=1.82)
        self.play(FadeIn(scope_tag("Computed sample", size=28, color=PALE_BLUE).move_to(point(-4.9, -3.16))),
                  run_time=0.70)
        self.at("not a promised batch")
        self.add(bars, numbers, total)
        self.bring_to_front(chart.markers)
        self.play(sample.animate.set_value(3), run_time=1.85, rate_func=linear)
        self.at("random offspring")
        self.play(sample.animate.set_value(9), run_time=2.87, rate_func=linear)
        self.at("larger samples")
        self.play(sample.animate.set_value(SAMPLE_SIZE), run_time=3.70,
                  rate_func=lambda alpha: (30 ** alpha - 1) / 29)
        self.finish()


class S12Mendel(SpokenScene):
    def construct(self):
        chart = OutcomeChart()
        simulated = CUMULATIVE[-1]
        bars = chart.filled(simulated)
        numbers = VGroup(*(chart.readout(i, n) for i, n in enumerate(simulated)))
        title = M(f"{SAMPLE_SIZE} seeds", 32, PALE_BLUE).move_to(point(-3.75, 3.13))
        sample_tag = scope_tag("Computed sample", size=28, color=PALE_BLUE).move_to(point(-4.9, -3.16))
        self.add(chart, bars, chart.markers, numbers, title, sample_tag, chart.expected_key())
        self.at("mendel's pea counts")
        self.play(FadeOut(sample_tag), swap(title, label("Mendel’s pea counts", point(-3.75, 3.13))),
                  FadeOut(numbers), run_time=0.73)
        self.play(Transform(bars, chart.filled(OBSERVED)),
                  LaggedStart(*(FadeIn(chart.readout(i, n)) for i, n in enumerate(OBSERVED)),
                              lag_ratio=0.38), run_time=1.90)
        self.at("but not exactly")
        expected = VGroup(*(M(str(n), 28, YELLOW).move_to(point(chart.bar_x(p), y - 0.68))
                            for n, p, y in zip(EXPECTED, CHANCES, chart.ys)))
        self.play(LaggedStart(*(FadeIn(n) for n in expected), lag_ratio=0.37), run_time=2.00)
        self.at("that is what")
        comparisons = VGroup(*(chart.bar(i, share).stretch_to_fit_height(0.24)
                               .shift(DOWN * 0.17).set_fill(PALE_BLUE, 0.68)
                               for i, share in enumerate(CHANCES)))
        prediction_fill = Rectangle(width=0.32, height=0.19, stroke_width=0,
                                    fill_color=PALE_BLUE, fill_opacity=0.68)
        prediction_legend = VGroup(prediction_fill, T("Predicted", 28, TEXT))
        prediction_legend.arrange(RIGHT, buff=0.19).move_to(point(-4.80, -3.16))
        self.bring_to_front(chart.markers)
        self.play(LaggedStart(*(
            AnimationGroup(bar.animate.stretch_to_fit_height(0.24).shift(UP * 0.17),
                           GrowFromEdge(predicted, LEFT))
            for bar, predicted in zip(bars, comparisons)
        ), lag_ratio=0.38, run_time=2.15), FadeIn(prediction_legend, run_time=0.52))
        self.finish()


class S13Scope(SpokenScene):
    def construct(self):
        grid = SquareDiagram(content="seeds")
        self.add(grid)
        frame = SurroundingRectangle(grid, buff=0.20, corner_radius=0.18, color=GREEN, stroke_width=3)
        model = label("This model", point(3.10, 3.52), 29)
        independent = label("Independent assortment", point(-4.04, 1.94), 29)
        dominance = label("Complete dominance", point(-3.84, 1.37), 29)
        self.at("this pattern needs")
        self.play(Create(frame), FadeIn(model), run_time=1.0)
        self.at("independent assortment")
        self.play(FadeIn(independent, shift=UP * 0.13), run_time=1.14)
        self.at("complete dominance")
        self.play(FadeIn(dominance, shift=UP * 0.13), run_time=1.16)
        self.at("linked genes")
        other = label("Other cases", point(-3.84, 2.72), 37)
        self.play(FadeOut(VGroup(independent, dominance)), FadeIn(other), run_time=0.66)
        chrom = RoundedRectangle(width=2.65, height=0.43, corner_radius=0.18, color=PALE_BLUE,
                                 stroke_width=2.5, fill_opacity=0.30).move_to(point(-4.59, 0.91))
        linked = allele_row("RY", chrom.get_center() + UP * 0.57, size=0.68, gap=0.18)
        connector = VGroup(*(Line(
            point(card.get_x(), chrom.get_top()[1] + 0.02),
            point(card.get_x(), card.get_bottom()[1] - 0.03), color=PALE_BLUE, stroke_width=3)
                             for card in linked))
        chromosome = VGroup(chrom, linked, connector)
        self.play(FadeIn(chromosome), run_time=1.05)
        self.at("can depart from it")
        self.play(chromosome.animate.shift(RIGHT * 1.33), run_time=1.42)
        self.play(FadeIn(label("Linked genes", point(-3.26, 0.20), 29)), run_time=0.47)
        self.at("other allele relationships")
        mid = pea("round", "neutral", 1.44).move_to(point(-3.83, -1.39))
        self.play(GrowFromCenter(mid), run_time=0.75)
        self.play(Transform(mid, pea("round", "intermediate", 1.44).move_to(mid)),
                  FadeIn(label("Intermediate trait", point(-3.83, -2.62), 29)),
                  run_time=1.66)
        self.finish()


def count_tiles(tiles, tracker):
    """Light the boxes in the same order as the running count."""
    start, lit = ManimColor(GRID_FILL), ManimColor(GRID_LIT)

    def update(board, alpha):
        count = len(board) * alpha
        tracker.set_value(count)
        for i, tile in enumerate(board):
            progress = float(np.clip(count - i, 0, 1))
            tile.set_fill(interpolate_color(start, lit, progress), opacity=1)

    return UpdateFromAlphaFunc(tiles, update)


class S14Rule(SpokenScene):
    def construct(self):
        left = SquareDiagram(("P", "p"), center=(-3.36, 0.43), cell=1.67)
        right = SquareDiagram(center=(3.13, 0.43), cell=0.93, content=None)
        # The recapped two-gene square has the same outcomes, compacted to
        # leave space for the one-gene square and the shared sequence below.
        compact = VGroup(right.tiles)
        seeds = VGroup(*(pea(*phenotype(g), height=0.50).move_to(p)
                        for g, p in zip(CROSSES, right.centers)))
        compact.add(seeds)
        full = SquareDiagram(content="seeds")
        self.add(full)
        self.at("one gene or two")
        self.play(FadeOut(VGroup(full.top, full.side)), run_time=0.44)
        self.play(Transform(full.tiles, compact[0]), Transform(full.seeds, compact[1]),
                  FadeIn(left), run_time=1.75)
        labels = VGroup(label("One gene", point(-3.36, 3.26), 35),
                        label("Two genes", point(3.13, 3.26), 35))
        self.play(FadeIn(labels), run_time=0.66)
        steps = VGroup(*(chip(word, color, size=31, fill_opacity=0.21)
                         for word, color in zip(("Separate", "Combine", "Organize"),
                                                (PURPLE, YELLOW, GREEN))))
        steps.arrange(RIGHT, buff=0.71).move_to(point(0, -2.91))
        arrows = [Arrow(a.get_right(), b.get_left(), buff=0.10, color=PALE_BLUE,
                        stroke_width=3, max_tip_length_to_length_ratio=0.31)
                  for a, b in zip(steps[:-1], steps[1:])]
        self.at("alleles separate")
        self.play(FadeIn(steps[0]), left.top.animate.shift(UP * 0.10),
                  left.side.animate.shift(LEFT * 0.13), run_time=0.79)
        self.at("sex cells combine")
        self.play(GrowArrow(arrows[0]), FadeIn(steps[1]),
                  left.tiles.animate.set_fill(GRID_LIT, 1), run_time=0.88)
        self.at("the square organizes")
        self.play(GrowArrow(arrows[1]), FadeIn(steps[2]),
                  full.tiles.animate.set_fill(GRID_LIT, 1), run_time=1.35)
        self.at("two independent genes")
        one_type_count, two_type_count = ValueTracker(0), ValueTracker(0)
        one_chances, two_chances = ValueTracker(0), ValueTracker(0)
        type_counts = VGroup(counter("{:.0f} types", one_type_count, point(-4.53, -1.91), 30, PALE_BLUE),
                             counter("{:.0f} types", two_type_count, point(1.82, -1.91), 30, PALE_BLUE))
        chance_counts = VGroup(counter("{:.0f} chances", one_chances, point(-2.02, -1.91), 30, YELLOW),
                               counter("{:.0f} chances", two_chances, point(4.48, -1.91), 30, YELLOW))
        right_types = VGroup(*(M(g, 28, PALE_BLUE, weight=BOLD).move_to(point(pos[0], 2.65))
                               for g, pos in zip(GAMETES, right.centers[:4])))
        self.play(LaggedStart(*(FadeIn(g, shift=DOWN * 0.12) for g in right_types),
                              lag_ratio=0.42),
                  left.tiles.animate.set_fill(GRID_FILL, 1), full.tiles.animate.set_fill(GRID_FILL, 1),
                  run_time=1.0)
        self.add(type_counts)
        self.play(one_type_count.animate.set_value(2), two_type_count.animate.set_value(len(GAMETES)),
                  run_time=1.0, rate_func=linear)
        self.at("four sex cell types")
        self.at("16 equal chances", lead=1.10)
        self.add(chance_counts)
        self.play(count_tiles(left.tiles, one_chances), count_tiles(full.tiles, two_chances),
                  run_time=0.90, rate_func=linear)
        self.finish()


class S15End(EndCard):
    LINE = "Genes that sort independently turn four sex-cell types into 9:3:3:1 chances."
