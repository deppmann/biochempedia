"""One Cross, Three Patterns.

R_RED: R allele, red flowers/coats, A marker
W_PALE: W allele, white flowers/coats
PINK: intermediate snapdragon phenotype
BLUE: B marker
TEAL: phenotype key; GOLD: predictions and active comparisons
SLATE: Punnett square
"""
from types import SimpleNamespace

from bp_parts import *


R_RED = "#E85D5D"
W_PALE = "#F4E7C5"
PINK = "#F29BB5"
SLATE = "#34465B"
SELECTED = "#4B627D"
KEY_FILL = "#3C6673"
DARK_SLATE = "#283746"
COAT_BG = "#212E40"
ALLELE_COLOR = {"R": R_RED, "W": W_PALE}
FLOWER_COLOR = {"RR": R_RED, "RW": PINK, "WW": W_PALE}
COAT_COLOR = {"RR": (R_RED,), "RW": (R_RED, W_PALE), "WW": (W_PALE,)}
WIDTH, HEIGHT = 3.12, 2.16
GRID_Y = 0.17
LEFT_SHIFT = LEFT * 1.77
QUESTION = "Which pairing repeats? Which pairings appear at the corners?"
QUESTION_STYLE = {"size": 34, "y": -3.08}


def point(x, y):
    return np.array([x, y, 0.0])


def tile(letter):
    color = ALLELE_COLOR[letter]
    block = RoundedRectangle(corner_radius=0.11, width=0.66, height=0.64,
                             stroke_width=0, fill_color=color, fill_opacity=1)
    return VGroup(block, T(letter, 31, BG, weight=BOLD).move_to(block))


def allele_pair(code, center):
    return VGroup(*(tile(letter) for letter in code)).arrange(RIGHT, buff=0.12).move_to(center)


def snapdragon(color, height, center):
    """A schematic upright flower spike with clustered blooms."""
    stem = Line(point(0, -1.45), point(0, 1.04), color=GREEN, stroke_width=7)
    leaves = VGroup(
        Ellipse(width=0.79, height=0.24, color=GREEN, fill_opacity=0.95, stroke_width=0)
        .rotate(-0.52).move_to(point(-0.29, -0.69)),
        Ellipse(width=0.71, height=0.22, color=GREEN, fill_opacity=0.95, stroke_width=0)
        .rotate(0.57).move_to(point(0.25, -0.35)),
    )
    blooms = VGroup()
    for x, y, scale in [(-0.25, 0.04, 1), (0.26, 0.32, 1),
                        (-0.19, 0.58, 0.89), (0.18, 0.82, 0.79),
                        (-0.06, 1.11, 0.69), (0, 1.36, 0.47)]:
        bloom = VGroup(
            Ellipse(width=0.87, height=0.42, color=color, fill_opacity=1, stroke_width=0),
            Ellipse(width=0.52, height=0.29, color=color, fill_opacity=1, stroke_width=0)
            .shift(DOWN * 0.14 + RIGHT * 0.07),
            Ellipse(width=0.19, height=0.075, color=BG, fill_opacity=0.34, stroke_width=0)
            .shift(DOWN * 0.025 + RIGHT * 0.10),
        ).scale(scale).rotate(-0.25 if x > 0 else 0.25).move_to(point(x, y))
        blooms.add(bloom)
    flower = VGroup(stem, leaves, blooms).set_height(height).move_to(center)
    flower.base, flower.blooms = VGroup(stem, leaves), blooms
    return flower


def coat_patch(code, center, width=1.72, height=0.86, hairs=12):
    """Flat coat swatches. Each stroke in a roan swatch is red or pale."""
    colors = COAT_COLOR[code]
    backing = COAT_BG if code == "RW" else colors[0]
    base = RoundedRectangle(corner_radius=min(0.13, height / 4), width=width, height=height,
                            stroke_width=2, stroke_color=GREY, fill_color=backing,
                            fill_opacity=1).move_to(center)
    strands = VGroup()
    for i, x in enumerate(np.linspace(-0.37 * width, 0.37 * width, hairs)):
        start = center + point(x - 0.06 * width, -height * 0.26)
        end = center + point(x + 0.05 * width, height * 0.27)
        color = colors[i % len(colors)]
        if code != "RW":
            color = interpolate_color(ManimColor(color), ManimColor(COAT_BG), 0.27)
        strands.add(CubicBezier(start, start + UP * height * 0.23, end - UP * height * 0.20, end,
                                color=color, stroke_width=5 if width > 2 else 3))
    patch = VGroup(base, strands)
    patch.base, patch.strands = base, strands
    return patch


def cross_world(offset=ORIGIN):
    """Build one RW × RW cross. Derive each square and strip entry from its headers."""
    centers = [point((col - 0.5) * WIDTH, GRID_Y + (0.5 - row) * HEIGHT) + offset
               for row in range(2) for col in range(2)]
    columns, rows = "RW", "RW"
    codes = ["".join(sorted(a + b)) for a in rows for b in columns]
    grid = VGroup(*(Rectangle(width=WIDTH - 0.07, height=HEIGHT - 0.07, stroke_width=0,
                              fill_color=SLATE, fill_opacity=1).move_to(p) for p in centers)).set_z_index(-1)
    top = VGroup(*(tile(a).move_to(point(centers[i][0], 2.92 + offset[1]))
                   for i, a in enumerate(columns)))
    left = VGroup(*(tile(a).move_to(point(-3.78 + offset[0], centers[i * 2][1]))
                    for i, a in enumerate(rows)))
    targets = VGroup(*(Circle(radius=0.17, color=GREY, stroke_width=2).move_to(p) for p in centers))
    pairs = VGroup(*(allele_pair(code, p + UP * 0.42) for p, code in zip(centers, codes)))
    flowers = VGroup(*(snapdragon(FLOWER_COLOR[code], 0.96, p + DOWN * 0.48)
                       for p, code in zip(centers, codes)))
    coats = VGroup(*(coat_patch(code, p + DOWN * 0.45) for p, code in zip(centers, codes)))
    return SimpleNamespace(centers=centers, codes=codes, grid=grid, top=top, left=left,
                           targets=targets, pairs=pairs, flowers=flowers, coats=coats, offset=offset)


def cross_strip(world, kind):
    slots = [point(x, -2.62) + world.offset for x in (-2.79, -0.93, 0.93, 2.79)]
    if kind == "genotype":
        return VGroup(*(allele_pair(code, p) for code, p in zip(world.codes, slots)))
    if kind == "flowers":
        return VGroup(*(snapdragon(FLOWER_COLOR[code], 0.83, p) for code, p in zip(world.codes, slots)))
    return VGroup(*(coat_patch(code, p, width=1.34, height=0.63)
                    for code, p in zip(world.codes, slots)))


def parent_flowers():
    return VGroup(snapdragon(PINK, 2.70, point(-5.33, -0.42)),
                  snapdragon(PINK, 2.70, point(5.04, -0.42)))


def title_header():
    return T("One Cross,\nThree Patterns", 29, TEXT, font=TITLE_FONT).move_to(point(4.81, 1.73))


def scope():
    return scope_tag(size=28, color=TEXT)


def lens(world):
    x, y = world.offset[:2]
    # A key surrounds the phenotype-bearing grid and leaves the headers outside.
    return RoundedRectangle(corner_radius=0.18, width=6.51, height=4.55, stroke_width=4,
                            color=TEAL).move_to(point(x, GRID_Y + y))


def lens_label(label, center=point(4.96, 0.95)):
    return T(label, 32, TEAL, weight=BOLD).move_to(center)


def cell_focus(world, indices, color=GOLD):
    return VGroup(*(RoundedRectangle(corner_radius=0.11, width=WIDTH - 0.23,
                                     height=HEIGHT - 0.23, color=color, stroke_width=4)
                    .move_to(world.centers[i]) for i in indices))


def predicted_copies(world):
    """Only column copies enter now. No cell contains a pairing before the answer."""
    positions = [p + point(-0.92 if i % 2 == 0 else 0.92, 0.22)
                 for i, p in enumerate(world.centers)]
    return VGroup(*(tile(letter).move_to(p) for letter, p in zip("RWRW", positions)))


def prediction_paths(world):
    """Two diagonal comparisons, drawn as corner marks so they miss the tiles."""
    sets = []
    for indices in ((0, 3), (1, 2)):
        marks = VGroup()
        for i in indices:
            p = world.centers[i]
            for side in (LEFT, RIGHT):
                corner = p + side * 1.36 + DOWN * 0.86
                marks.add(VMobject(stroke_color=GREY, stroke_width=5)
                          .set_points_as_corners([corner + UP * 0.26, corner, corner - side * 0.36]))
        sets.append(marks)
    return sets


def layer_bracket():
    x = 3.78
    stem = Line(point(x, -2.62), point(x, 2.92), color=TEAL, stroke_width=4)
    ticks = VGroup(*(Line(point(x, y), point(x + 0.32, y), color=TEAL, stroke_width=4)
                     for y in (2.92, GRID_Y, -2.62)))
    labels = VGroup(*(T(name, 31, TEXT).move_to(point(x + 0.5, y), aligned_edge=LEFT)
                      for name, y in zip(("alleles", "genotypes", "phenotypes"),
                                         (2.92, GRID_Y, -2.62))))
    return SimpleNamespace(stem=stem, ticks=ticks, labels=labels)


def red_cell(center, width=4.16, height=3.04, compact=False):
    body = Ellipse(width=width, height=height, stroke_color=R_RED, stroke_width=5,
                   fill_color="#7D303D", fill_opacity=1).move_to(center)
    inner = Ellipse(width=width * 0.62, height=height * 0.51, stroke_color=R_RED,
                    stroke_width=3, fill_color="#431D2A", fill_opacity=1).move_to(center)
    markers = []
    for sign, letter, color in ((-1, "A", R_RED), (1, "B", BLUE)):
        angle = 50 * DEGREES
        copies = VGroup()
        for direction in ((1,) if compact else (1, -1)):
            edge = center + point(sign * width * 0.5 * np.cos(angle),
                                  direction * height * 0.5 * np.sin(angle))
            block = boxed_label(letter, color, size=28 if compact else 32, pad=0.15, fill_opacity=1)
            block.label.set_color(BG)
            block.move_to(edge + UP * direction * (block.height / 2 + 0.18))
            inner_edge = block.get_bottom() if direction == 1 else block.get_top()
            link = Line(edge, inner_edge, stroke_width=5, color=color)
            copies.add(VGroup(link, block))
        markers.append(copies)
    return SimpleNamespace(body=VGroup(body, inner), markers=VGroup(*markers))


def abo_alleles():
    # A and B are superscripts in the lesson's notation.
    blocks = VGroup()
    for letter, color in (("Iᴬ", R_RED), ("Iᴮ", BLUE), ("i", W_PALE)):
        block = boxed_label(letter, color, size=36, box=(1.04, 0.78), pad=0.12, fill_opacity=1)
        block.label.set_color(BG)
        blocks.add(block)
    return blocks.arrange(RIGHT, buff=0.23).move_to(point(4.29, 0.52))


class S01Hook(SpokenScene):
    def construct(self):
        world = cross_world()
        plants = [snapdragon(PINK, 5.00, point(x, -0.17)) for x in (-3.52, 3.52)]
        small = parent_flowers()
        self.add(*(part for plant in plants for part in (plant.base, plant.blooms[0])), scope())
        self.at("How can the same")
        self.play(LaggedStart(*(GrowFromCenter(bloom)
                                for plant in plants for bloom in plant.blooms[1:]),
                              lag_ratio=0.17), run_time=2.65)
        plant_group = VGroup(*plants)
        self.remove(*(part for plant in plants for part in (plant.base, *plant.blooms)))
        self.add(plant_group)
        question = question_card("Same genotypes, different-looking groups?", y=3.13, size=39)
        self.play(FadeIn(question), run_time=0.62)
        self.at("Watch pink snapdragons")
        self.play(Transform(plant_group, small), FadeOut(question),
                  LaggedStart(*(FadeIn(square) for square in world.grid), lag_ratio=0.22), run_time=1.35)
        copies = VGroup(allele_pair("RW", point(-5.33, 1.71)), allele_pair("RW", point(5.04, 1.71)))
        self.at("send their allele copies")
        self.play(GrowFromCenter(copies[0]), GrowFromCenter(copies[1]), run_time=0.70)
        self.at("empty grid")
        self.play(copies[0][1].animate.move_to(world.left[1]), copies[1][0].animate.move_to(world.top[0]),
                  run_time=1.42)
        self.play(copies[0][0].animate.move_to(world.left[0]), copies[1][1].animate.move_to(world.top[1]),
                  run_time=1.44)
        self.at("phenotype rule changes")
        outline = lens(world)
        self.play(Create(outline), run_time=2.10)
        self.play(world.grid.animate.set_fill(KEY_FILL), run_time=1.25)
        summary = caption("Inherited copies   •   Visible traits", 33, y=-2.92).move_to(point(0, -2.96))
        self.at("track inherited copies")
        self.play(world.grid.animate.set_fill(SLATE), Circumscribe(copies[1][0], color=GOLD, buff=0.10),
                  Circumscribe(copies[1][1], color=GOLD, buff=0.10), run_time=1.21)
        self.at("visible traits")
        self.play(FadeIn(summary), run_time=0.70)
        self.finish()


class S02Title(TitleCard):
    LESSON = "Beyond Dominant and Recessive"
    TITLE = "One Cross, Three Patterns"

    def construct(self):
        world = cross_world()
        plants = parent_flowers()
        outline = lens(world)
        summary = caption("Inherited copies   •   Visible traits", 33).move_to(point(0, -2.96))
        stage = VGroup(world.grid, world.left, world.top, plants)
        self.add(stage, outline, summary, scope())
        title = T(self.TITLE, 49, TEXT, font=TITLE_FONT).move_to(point(0, 3.42))
        restored = stage.copy()
        self.play(stage.animate.scale(0.93).shift(DOWN * 0.62), FadeOut(outline),
                  FadeOut(summary), run_time=0.43)
        self.play(FadeIn(title), run_time=0.33)
        self.wait(0.38)
        self.play(swap(title, title_header(), 0.78), Transform(stage, restored), run_time=0.78)
        self.finish()


class S03Setup(SpokenScene):
    def construct(self):
        world = cross_world()
        header = title_header()
        plants = parent_flowers()
        tag = scope()
        self.add(world.grid, world.top, world.left, plants, tag, header)
        self.at("An allele")
        definition = caption("Allele = version of a gene", 33).move_to(point(0, -3.04))
        self.play(FadeIn(definition), run_time=0.67)
        self.at("version of a gene")
        self.play(Circumscribe(world.top[0], color=R_RED, buff=0.09),
                  Circumscribe(world.top[1], color=W_PALE, buff=0.09), run_time=1.42)
        self.at("Each parent can pass")
        self.play(LaggedStart(*(AnimationGroup(*(Circumscribe(tile, color=GOLD, buff=0.09)
                                               for tile in headers))
                                for headers in (world.left, world.top)), lag_ratio=0.65),
                  FadeOut(header), FadeOut(plants), run_time=2.47)
        self.at("grid tracks every pairing")
        pairing_label = caption("Allele pairings", 34).move_to(point(0, -3.04))
        self.play(swap(definition, pairing_label),
                  LaggedStart(*(AnimationGroup(square.animate.set_fill(SELECTED), Create(target))
                                for square, target in zip(world.grid, world.targets)),
                              lag_ratio=0.50), run_time=2.10)
        self.at("what each pairing looks like")
        self.play(world.grid.animate.set_fill(DARK_SLATE), run_time=1.52)
        self.at("Keeping those jobs separate")
        self.play(LaggedStart(*(square.animate.set_fill(SLATE) for square in world.grid),
                              lag_ratio=0.35), run_time=2.05)
        self.play(FadeOut(tag), run_time=0.45)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        world = cross_world()
        self.add(world.grid, world.top, world.left, world.targets)
        caption_label = caption("Allele pairings", 34).move_to(point(0, -3.04))
        self.add(caption_label)
        q = question_card(QUESTION, **QUESTION_STYLE)
        self.at("Before the tiles land")
        self.play(swap(caption_label, q, 0.84))
        copies = predicted_copies(world)
        starts = copies.copy().shift(DOWN * 0.56)
        self.at("predict the combinations")
        self.play(LaggedStart(*(FadeIn(c, shift=DOWN * 0.18) for c in starts),
                              lag_ratio=0.25), run_time=1.65)
        paths = prediction_paths(world)
        self.at("Which pairing repeats", lead=0.90)
        self.play(LaggedStart(*(Create(path) for path in paths), lag_ratio=1), run_time=0.90)
        self.play(*(c.animate.shift(UP * 0.37) for c in starts), run_time=3.02)
        self.at("while the tiles keep moving")
        self.play(*(FadeOut(path) for path in paths),
                  *(c.animate.move_to(end) for c, end in zip(starts, copies)),
                  run_time=2.75, rate_func=linear)
        self.at("repeated paths rather")
        self.play(*(Circumscribe(tile, color=GOLD, buff=0.09, time_width=1.5)
                    for tile in (*world.top, *world.left)), run_time=3.12)
        self.finish()


class S05Pause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_STYLE
    SECONDS = 4.5

    def backdrop(self):
        world = cross_world()
        return VGroup(world.grid, world.top, world.left, world.targets, predicted_copies(world))

    def construct(self):
        self.add(self.backdrop(), question_card(self.QUESTION, **self.CARD))
        ring, run = countdown(self.SECONDS, center=point(5.04, 0.10), radius=1.41)
        ring[0].set_fill(DARK_SLATE, opacity=1)
        self.add(ring)
        self.play(run)
        self.finish()


class S06Reveal(SpokenScene):
    def construct(self):
        world = cross_world()
        copies = predicted_copies(world)
        self.add(world.grid, world.top, world.left, world.targets, copies)
        self.at("The tiles land")
        # The entering column copy always keeps its identity, even in the lower-left RW cell.
        for i, (incoming, pair) in enumerate(zip(copies, world.pairs)):
            col_slot = 0 if i in (0, 2) else 1
            row_copy = pair[1 - col_slot]
            self.play(incoming.animate.move_to(pair[col_slot]),
                      FadeIn(row_copy, shift=UP * 0.27), FadeOut(world.targets[i]),
                      run_time=0.59 if i != 0 else 0.68)
        self.remove(copies, *(pair[1 if i in (0, 2) else 0] for i, pair in enumerate(world.pairs)))
        self.add(world.pairs)
        self.at("mixed pairing appears twice")
        mixed = cell_focus(world, (1, 2))
        self.play(Create(mixed), *(world.grid[i].animate.set_fill(SELECTED) for i in (1, 2)), run_time=1.20)
        strip = cross_strip(world, "genotype")
        self.at("This genotype pattern")
        # Read the computed cells in grid order. A short highlight connects each to its copy below.
        for i, block in enumerate(strip):
            self.play(world.grid[i].animate.set_fill(SELECTED), FadeIn(block, shift=UP * 0.12),
                      run_time=0.64)
            self.play(world.grid[i].animate.set_fill(SLATE), run_time=0.27)
        self.at("phenotype rule cannot change")
        fixed = caption("Genotypes stay fixed", 34).move_to(point(0, -3.31))
        self.play(FadeIn(fixed), FadeOut(mixed), run_time=0.92)
        self.at("parent's pink phenotype")
        plant = snapdragon(PINK, 3.09, point(4.99, -0.15))
        self.play(GrowFromPoint(plant, plant.get_bottom()), run_time=1.42)
        self.at("their red and white")
        self.play(FadeIn(allele_pair("RW", point(4.99, 1.98)), shift=DOWN * 0.2), run_time=1.10)
        self.finish()


class S07Incomplete(SpokenScene):
    def construct(self):
        world = cross_world()
        strip = cross_strip(world, "genotype")
        fixed = caption("Genotypes stay fixed", 34).move_to(point(0, -3.31))
        plant = snapdragon(PINK, 3.09, point(4.99, -0.15))
        parents = allele_pair("RW", point(4.99, 1.98))
        self.add(world.grid, world.top, world.left, world.pairs, strip, fixed, plant, parents)
        self.at("Now place an")
        frame = lens(world)
        self.play(Create(frame), FadeOut(plant), FadeOut(parents), run_time=1.25)
        incomplete = lens_label("Incomplete\ndominance")
        self.at("lens over the grid")
        self.play(FadeIn(incomplete), run_time=0.75)
        self.at("Red -red becomes")
        red = world.flowers[0]
        self.play(GrowFromPoint(red, red.get_bottom()), world.grid[0].animate.set_fill(KEY_FILL), run_time=1.05)
        self.at("white -white becomes")
        white = world.flowers[3]
        self.play(GrowFromPoint(white, white.get_bottom()), world.grid[3].animate.set_fill(KEY_FILL), run_time=1.00)
        self.at("becomes pink")
        self.play(*(GrowFromPoint(world.flowers[i], world.flowers[i].get_bottom()) for i in (1, 2)),
                  *(world.grid[i].animate.set_fill(KEY_FILL) for i in (1, 2)), run_time=1.29)
        self.at("Every genotype has")
        shown = cross_strip(world, "flowers")
        phenotype = caption("Phenotypes", 34).move_to(point(0, -3.46))
        self.play(swap(fixed, phenotype), world.grid.animate.set_fill(SLATE),
                  LaggedStart(*(swap(old, new, 0.76)
                                                       for old, new in zip(strip, shown)),
                                                     lag_ratio=0.55), run_time=2.63)
        self.at("pattern matches the genotype")
        for i in (0, 1, 2, 3):
            self.play(world.grid[i].animate.set_fill(SELECTED),
                      *(world.grid[j].animate.set_fill(SLATE) for j in (i - 1,) if i > 0),
                      run_time=0.52)
        self.play(world.grid[3].animate.set_fill(SLATE), run_time=0.35)
        self.at("The color looks blended")
        example = snapdragon(PINK, 2.05, point(4.96, -0.77))
        self.play(TransformFromCopy(world.flowers[1], example), run_time=1.47)
        self.at("inherited copies remain")
        example_pair = allele_pair("RW", point(4.96, -2.32))
        self.play(FadeIn(example_pair, shift=UP * 0.22), run_time=1.30)
        self.finish()


class S08Codom(SpokenScene):
    def construct(self):
        world = cross_world()
        frame, flowers = lens(world), cross_strip(world, "flowers")
        phenotype = caption("Phenotypes", 34).move_to(point(0, -3.46))
        incomplete = lens_label("Incomplete\ndominance")
        example = snapdragon(PINK, 2.05, point(4.96, -0.77))
        example_pair = allele_pair("RW", point(4.96, -2.32))
        self.add(world.grid, world.top, world.left, world.pairs, frame, world.flowers,
                 flowers, phenotype, incomplete, example, example_pair)
        self.at("needs a different gene")
        codom = lens_label("Codominance")
        cattle = T("Shorthorn coat\ncolor", 31, TEXT).move_to(point(4.96, 1.93))
        self.play(FadeOut(world.flowers), FadeOut(flowers), FadeOut(phenotype),
                  FadeOut(example), FadeOut(example_pair), FadeOut(incomplete), run_time=1.15)
        self.at("switch to short horn")
        self.play(FadeIn(cattle), run_time=0.75)
        self.play(FadeIn(codom), run_time=0.66)
        self.at("give red")
        self.play(FadeIn(world.coats[0]), run_time=0.43)
        self.at("roan and")
        self.play(FadeIn(world.coats[1]), FadeIn(world.coats[2]), run_time=0.43)
        self.at("white coats")
        self.play(FadeIn(world.coats[3]), run_time=0.43)
        self.at("A roan red -white")
        zoom = coat_patch("RW", point(4.96, -0.71), width=2.91, height=1.82, hairs=16)
        self.play(TransformFromCopy(world.coats[1].base, zoom.base), run_time=0.82)
        self.at("grows red hairs")
        self.play(LaggedStart(*(Create(stroke) for stroke in zoom.strands[::2]), lag_ratio=0.18),
                  run_time=0.91)
        self.at("white hairs side")
        self.play(LaggedStart(*(Create(stroke) for stroke in zoom.strands[1::2]), lag_ratio=0.18),
                  run_time=1.37)
        self.at("mixed genotype shows")
        strip = cross_strip(world, "coats")
        self.play(LaggedStart(*(FadeIn(patch, shift=UP * 0.13) for patch in strip),
                              lag_ratio=0.45), FadeIn(phenotype), run_time=2.48)
        self.at("allele pairings still")
        self.play(FadeOut(zoom.base), FadeOut(zoom.strands), FadeOut(cattle), FadeOut(codom),
                  *(cell.animate.set_fill(SELECTED) for cell in world.grid), run_time=1.33)
        self.finish()


class S09Rule(SpokenScene):
    def construct(self):
        world = cross_world()
        world.grid.set_fill(SELECTED)
        frame, strip = lens(world), cross_strip(world, "coats")
        phenotype = caption("Phenotypes", 34).move_to(point(0, -3.46))
        self.add(world.grid, world.top, world.left, world.pairs, world.coats, frame, strip, phenotype)
        layers = layer_bracket()
        self.at("Alleles remain separate")
        self.play(FadeOut(frame), FadeOut(phenotype), FadeOut(world.coats),
                  world.grid.animate.set_fill(SLATE), Create(layers.stem), run_time=1.65)
        self.at("each genetic tool")
        self.play(Create(layers.ticks[0]), FadeIn(layers.labels[0]),
                  world.grid.animate.set_fill(DARK_SLATE), run_time=1.38)
        self.at("grid reveals allele")
        self.play(Create(layers.ticks[1]), FadeIn(layers.labels[1]),
                  LaggedStart(*(square.animate.set_fill(SELECTED) for square in world.grid),
                              lag_ratio=0.33), run_time=1.92)
        self.at("A phenotype key")
        self.play(Create(layers.ticks[2]), FadeIn(layers.labels[2]),
                  world.grid.animate.set_fill(SLATE), run_time=1.10)
        key = Line(point(-3.48, -3.16), point(3.48, -3.16), color=TEAL, stroke_width=5)
        self.play(Create(key), run_time=1.64)
        self.at("makes pink look")
        flowers = cross_strip(world, "flowers")
        self.play(FadeOut(key), FadeOut(strip), run_time=0.50)
        self.play(LaggedStart(*(GrowFromPoint(flower, flower.get_bottom()) for flower in flowers),
                              lag_ratio=0.26), run_time=1.60)
        self.at("tool must match")
        focus = cell_focus(world, (1, 2), TEAL)
        self.play(Create(focus), run_time=1.18)
        self.play(FadeOut(focus), run_time=0.60)
        self.finish()


class S10Abo(SpokenScene):
    def construct(self):
        world = cross_world()
        layers = layer_bracket()
        flowers = cross_strip(world, "flowers")
        self.add(world.grid, world.top, world.left, world.pairs, flowers,
                 layers.stem, layers.ticks, layers.labels)
        self.at("The same separation")
        cross = VGroup(world.grid, world.top, world.left, world.pairs, flowers)
        self.play(cross.animate.shift(LEFT_SHIFT), FadeOut(layers.stem),
                  FadeOut(layers.ticks), FadeOut(layers.labels), run_time=1.80)
        self.at("A population has")
        variants = abo_alleles()
        self.play(LaggedStart(*(FadeIn(block, shift=UP * 0.13) for block in variants),
                              lag_ratio=0.58), run_time=2.32)
        self.at("each person carries a pair")
        i_a, i_b, i = variants
        inherited_pair = VGroup(i_a, i_b)
        to_cell = point(0.64, 2.28)
        pair_outline = SurroundingRectangle(inherited_pair.copy().shift(to_cell),
                                            buff=0.15, corner_radius=0.11,
                                            color=TEAL, stroke_width=3)
        self.play(FadeOut(i), run_time=0.40)
        self.play(inherited_pair.animate.shift(to_cell), run_time=0.80)
        self.play(Create(pair_outline), run_time=0.56)
        cell = red_cell(point(4.18, -0.13))
        self.at("red blood cells display")
        self.play(DrawBorderThenFill(cell.body), run_time=1.32)
        self.at("both A and B")
        self.play(LaggedStart(*(FadeIn(marker) for marker in cell.markers), lag_ratio=0.40),
                  run_time=1.46)
        self.at("a codominant phenotype")
        ab = T("Type AB: both marker types", 31, TEXT).move_to(point(4.08, -2.93))
        self.play(FadeIn(ab), run_time=0.65)
        self.at("Type O cells")
        group_o = T("Type O: neither marker", 31).move_to(ab)
        self.play(FadeOut(ab), FadeOut(cell.markers), FadeOut(pair_outline),
                  FadeOut(inherited_pair), run_time=0.40)
        self.play(FadeIn(group_o), run_time=0.49)
        self.at("while type A", lead=0.38)
        a = T("Type A: A marker", 31).move_to(ab)
        b = T("Type B: B marker", 31).move_to(ab)
        self.play(swap(group_o, a, 0.30), FadeIn(cell.markers[0]), run_time=0.30)
        self.at("displays its matching", lead=0)
        self.play(swap(a, b, 0.55),
                  Succession(FadeOut(cell.markers[0]), FadeIn(cell.markers[1])), run_time=0.55)
        self.finish()


class S11Close(SpokenScene):
    def construct(self):
        world = cross_world(LEFT_SHIFT)
        strip = cross_strip(world, "flowers")
        cross = VGroup(world.grid, world.top, world.left, world.pairs, strip)
        cell = red_cell(point(4.18, -0.13))
        previous = T("Type B: B marker", 31).move_to(point(4.08, -2.93))
        self.add(cross, cell.body, cell.markers[1], previous)
        self.at("So do not ask")
        small = red_cell(point(4.98, -0.12), width=1.66, height=1.17, compact=True)
        ex = boxed_label("Type AB", color=TEXT, size=30, fill_opacity=0.05).move_to(point(4.98, -1.31))
        panel = RoundedRectangle(corner_radius=0.20, width=2.62, height=3.35,
                                 color=GREY, stroke_width=2, fill_color=COAT_BG,
                                 fill_opacity=1).move_to(point(4.98, -0.22)).set_z_index(-1)
        self.play(cross.animate.shift(-LEFT_SHIFT), Transform(cell.body, small.body),
                  FadeOut(previous), FadeOut(cell.markers[1]), run_time=1.72)
        self.play(FadeIn(panel), FadeIn(small.markers), FadeIn(ex), run_time=0.87)
        self.at("Ask which alleles were")
        which_alleles = T("Which alleles?", 32, GOLD).move_to(point(4.80, 2.91))
        first = Arrow(point(3.28, 2.92), point(1.98, 2.92), buff=0, color=GOLD, stroke_width=4)
        self.play(GrowArrow(first), FadeIn(which_alleles), run_time=1.56)
        self.at("then ask what")
        which_phenotype = T("Which\nphenotype?", 30, TEAL, line_spacing=0.8).move_to(point(5.06, -2.62))
        second = Arrow(point(3.85, -2.62), point(3.36, -2.62), buff=0, color=TEAL, stroke_width=4)
        key = RoundedRectangle(width=6.61, height=1.08, corner_radius=0.15,
                               stroke_width=4, color=TEAL).move_to(point(0, -2.63))
        self.play(Create(key), run_time=1.08)
        self.play(FadeIn(which_phenotype), GrowArrow(second), run_time=0.88)
        self.at("The first answer")
        self.play(LaggedStart(*(square.animate.set_fill(SELECTED) for square in world.grid),
                              lag_ratio=0.46), run_time=2.20)
        self.at("The second comes")
        self.play(key.animate.set_fill(KEY_FILL, opacity=0.80).set_z_index(-1),
                  world.grid.animate.set_fill(SLATE), run_time=2.16)
        self.at("That order keeps")
        focus = cell_focus(cross_world(), (1, 2), TEAL)
        self.play(Create(focus), *(world.grid[i].animate.set_fill(SELECTED) for i in (1, 2)),
                  run_time=1.55)
        self.at("the way a trait")
        self.play(FadeOut(focus), world.grid.animate.set_fill(SLATE),
                  key.animate.set_fill(KEY_FILL, opacity=1), run_time=1.35)
        self.finish()


class S12End(EndCard):
    LINE = "Alleles remain separate; the pattern sets only how each pair shows."
