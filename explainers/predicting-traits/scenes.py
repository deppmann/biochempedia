"""Where Can White Flowers Hide?

Purple: P and purple flowers. Cream: p and white flowers. Teal: sex-cell
paths and the Punnett square. Gold: the prediction and its probabilities.
Green: foliage. Grey: neutral structures.
"""

from bp_parts import *
from bp_style import EndCard


PURPLE = "#B07CFF"
CREAM = "#FFF1D0"
PARENT_POSITIONS = [(-5.2, 2.04, 0), (5.25, 2.04, 0)]
QUESTION = "What genotype and flower color go in the last box?"


def bloom(letter, at, width):
    """A pea flower with a broad banner and two smaller wing petals."""
    color = PURPLE if letter == "P" else CREAM
    shade = interpolate_color(ManimColor(color), ManimColor(BG), 0.28)
    banner = Ellipse(width=1.55, height=1.32, fill_color=color, fill_opacity=0.94,
                     stroke_color=color, stroke_width=2).shift(UP * 0.22)
    wings = VGroup(*[
        Ellipse(width=1.02, height=0.63, fill_color=shade, fill_opacity=1,
                stroke_color=color, stroke_width=2).rotate(sign * 0.52)
        .shift([sign * 0.34, -0.20, 0])
        for sign in (-1, 1)
    ])
    keel = Ellipse(width=0.64, height=0.34, fill_color=color, fill_opacity=1,
                   stroke_color=shade, stroke_width=2).shift(DOWN * 0.39)
    return VGroup(banner, wings, keel).scale_to_fit_width(width).move_to(at)


def plant(letter, at, height):
    stem = ArcBetweenPoints([0, -2.0, 0], [0, 1.56, 0], angle=-0.30,
                            color=GREEN, stroke_width=6)
    leaves = VGroup()
    for x, y, angle, width in [
        (-0.72, -1.31, -0.46, 1.75), (0.82, -0.85, 0.47, 1.88),
        (-0.79, -0.30, -0.53, 1.72), (0.76, 0.23, 0.53, 1.60),
        (-0.63, 0.72, -0.53, 1.34),
    ]:
        leaf = Ellipse(width=width, height=width * 0.42, stroke_color=GREEN, stroke_width=2,
                       fill_color=GREEN, fill_opacity=0.43).rotate(angle).move_to([x, y, 0])
        vein = Line(LEFT * width * 0.36, RIGHT * width * 0.36,
                    color=GREEN, stroke_width=1.7, stroke_opacity=0.8).rotate(angle).move_to(leaf)
        leaves.add(VGroup(leaf, vein))
    flower = bloom(letter, [0.08, 1.74, 0], 2.03)
    picture = VGroup(VGroup(stem, leaves), flower).scale_to_fit_height(height).move_to(at)
    return picture


def hook_world():
    parents = VGroup(plant("P", [-4.64, -0.04, 0], 6.05),
                     plant("P", [4.64, -0.04, 0], 6.05))
    child = plant("p", [0, -1.13, 0], 3.35)
    return parents, child


def halo(subject, color, width, height):
    """Put a tint behind the part of the plant currently being discussed."""
    return Ellipse(width=width, height=height, stroke_width=0, fill_color=color,
                   fill_opacity=0.36).move_to(subject).set_z_index(-1)


def light_tile(tile, opacity):
    """Animate the fill without separating the letter from its block."""
    target = tile.copy()
    target[0].set_fill(opacity=opacity)
    return Transform(tile, target)


def allele(letter, at, box=(1.22, 1.10), size=46):
    color = PURPLE if letter == "P" else CREAM
    return boxed_label(letter, color=color, size=size, min_size=size, box=box,
                       pad=0.13, fill_opacity=0.20).move_to(at)


def pair_tiles(at, *, small=False):
    w, h, size, spacing = (0.61, 0.62, 30, 0.39) if small else (1.22, 1.10, 46, 0.72)
    return VGroup(allele("P", np.array(at) + LEFT * spacing, (w, h), size),
                  allele("p", np.array(at) + RIGHT * spacing, (w, h), size))


def parent_corners():
    return VGroup(*[plant("P", at, 1.78) for at in PARENT_POSITIONS])


def parent_pairs():
    return VGroup(*[pair_tiles(np.array(at) + DOWN * 1.49, small=True)
                    for at in PARENT_POSITIONS])


def connector(*points, color=TEAL, width=5):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(points)


def sex_cell(letter, at, radius=0.41, size=36):
    ring = Circle(radius=radius, stroke_color=TEAL, stroke_width=3,
                  fill_color=BG, fill_opacity=1).move_to(at)
    text = T(letter, size, PURPLE if letter == "P" else CREAM, weight=BOLD).move_to(at)
    return VGroup(ring, text)


def carried_cells():
    return (
        VGroup(sex_cell("P", [-1.72, -1.38, 0], radius=0.56, size=42),
               sex_cell("p", [-1.72, -2.77, 0], radius=0.56, size=42)),
        VGroup(sex_cell("P", [1.72, -1.38, 0], radius=0.56, size=42),
               sex_cell("p", [1.72, -2.77, 0], radius=0.56, size=42)),
    )


def genotype(pair, at):
    return T(pair, 43, CREAM, weight=BOLD, t2c={"P": PURPLE, "p": CREAM}).move_to(at)


def cross():
    """The same grid, headers and results from setup through the final reading."""
    left, right, bottom, top = -3.12, 3.92, -3.04, 1.98
    mid_x, mid_y = (left + right) / 2, (bottom + top) / 2
    cols = [(left + mid_x) / 2, (mid_x + right) / 2]
    rows = [(top + mid_y) / 2, (bottom + mid_y) / 2]
    centers = [[x, y, 0] for y in rows for x in cols]
    field = VGroup(*[Rectangle(width=right - mid_x, height=top - mid_y, stroke_width=0,
                              fill_color=TEAL, fill_opacity=0.31).move_to(at) for at in centers]).set_z_index(-2)
    lines = VGroup(Rectangle(width=right - left, height=top - bottom, stroke_color=TEAL,
                             stroke_width=3.5).move_to([mid_x, mid_y, 0]),
                   Line([mid_x, bottom, 0], [mid_x, top, 0], color=TEAL, stroke_width=3.5),
                   Line([left, mid_y, 0], [right, mid_y, 0], color=TEAL, stroke_width=3.5))
    top_cells = VGroup(*[sex_cell(ltr, [x - 0.78, 2.60, 0]) for ltr, x in zip("Pp", cols)])
    side_cells = VGroup(*[sex_cell(ltr, [-3.77, y + 0.86, 0]) for ltr, y in zip("Pp", rows)])
    pairs, flowers = VGroup(), VGroup()
    for pair, (x, y, _) in zip(("PP", "Pp", "Pp", "pp"), centers):
        pairs.add(genotype(pair, [x + 0.36, y + 0.36, 0]))
        flowers.add(bloom("P" if "P" in pair else "p", [x + 0.36, y - 0.50, 0], 1.16))
    grid = VGroup(field, lines)
    return grid, top_cells, side_cells, pairs, flowers


def meeting_paths(top_cell, side_cell, pair):
    """Separate lanes for the top allele and the side allele."""
    x, y, _ = pair.get_center()
    top_x = top_cell.get_x()
    side_y = side_cell.get_y()
    return (
        connector(top_cell.get_bottom() + DOWN * 0.08, [top_x, y + 0.17, 0],
                  [x - 0.48, y + 0.17, 0]),
        connector(side_cell.get_right() + RIGHT * 0.08, [x + 0.44, side_y, 0],
                  [x + 0.44, y + 0.20, 0]),
    )


def prediction():
    """All visible elements in the final spoken prediction and silent hold."""
    grid, top, side, pairs, flowers = cross()
    target = pairs[3]
    wait_top = np.array([top[1].get_x(), 0.34, 0])
    wait_side = np.array([-0.38, side[1].get_y(), 0])
    tokens = VGroup(sex_cell("p", wait_top, radius=0.33, size=30),
                    sex_cell("p", wait_side, radius=0.33, size=30))
    question = question_card(QUESTION, y=3.43, size=34, max_w=11.8).shift(RIGHT * 0.50)
    return parent_corners(), grid, top, side, pairs, flowers, target, tokens, question


def waiting_paths(top, side, tokens, width=5):
    return VGroup(
        connector(top[1].get_bottom() + DOWN * 0.08, tokens[0].get_top() + UP * 0.08, width=width),
        connector(side[1].get_right() + RIGHT * 0.08, tokens[1].get_left() + LEFT * 0.08, width=width),
    )


def predicted_hold(grid, tokens):
    """The last movement of each allele stops just outside the empty cell."""
    grid[0][3].set_fill(opacity=0.69)
    tokens[0].shift(DOWN * 0.44)
    tokens[1].shift(RIGHT * 0.34)


class S00Hook(SpokenScene):
    def construct(self):
        parents, child = hook_world()
        mark = T("?", 144, CREAM, weight=BOLD).move_to([0, 2.04, 0])
        seedlings = VGroup(*[parent.copy().scale(0.56, about_point=parent.get_bottom())
                             for parent in parents])
        self.add(*seedlings)
        self.at("How can two")
        self.play(LaggedStart(*(ReplacementTransform(seed, parent) for seed, parent in zip(seedlings, parents)),
                              lag_ratio=0.20),
                  run_time=2.42)
        self.at("a white")
        self.play(GrowFromPoint(child[0], child.get_bottom()), run_time=0.70)
        self.play(GrowFromCenter(child[1]), GrowFromCenter(mark), run_time=1.32)

        self.at("Picture two purple")
        purple_focus = VGroup(*[halo(p[1], PURPLE, 3.24, 2.68) for p in parents])
        self.play(LaggedStart(*(FadeIn(glow) for glow in purple_focus), lag_ratio=0.46), run_time=2.16)
        self.at("one offspring")
        white_focus = halo(child[1], CREAM, 2.48, 2.12)
        self.play(FadeOut(purple_focus), FadeIn(white_focus), run_time=1.49)

        self.at("parent's visible color")
        self.play(FadeOut(white_focus), FadeIn(purple_focus), run_time=1.03)
        self.at("seems to explain")
        self.play(FadeOut(purple_focus), run_time=0.78)
        self.at("answer is hidden")
        carriers = VGroup(*[halo(p[0], GREEN, 3.66, 3.40) for p in parents])
        self.play(LaggedStart(*(FadeIn(glow) for glow in carriers), lag_ratio=0.55), run_time=1.65)
        self.play(FadeOut(carriers), run_time=1.30)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Predicting Traits with Punnett Squares"
    TITLE = "Where Can White Flowers Hide?"

    def construct(self):
        parents, child = hook_world()
        title = T(self.TITLE, 48, TEXT, font=TITLE_FONT).move_to([0, 1.56, 0])
        lesson = T(self.LESSON, 28, TEXT).move_to([0, 2.46, 0])
        rule = Line(LEFT * 0.70, RIGHT * 0.70, color=GOLD, stroke_width=3).move_to([0, 0.95, 0])
        self.add(parents, child)
        bright_parents, bright_child = parents.copy(), child.copy()
        self.play(parents.animate.fade(0.78), child.animate.fade(0.78), run_time=0.27)
        self.play(FadeIn(VGroup(title, lesson)), GrowFromCenter(rule), run_time=0.42)
        self.wait(0.80)
        self.play(FadeOut(VGroup(title, lesson, rule)), Transform(parents, bright_parents),
                  Transform(child, bright_child), run_time=0.40)
        self.finish()


def focus_parent():
    return plant("P", [-3.71, -0.04, 0], 5.86)


def version_tiles():
    return VGroup(allele("P", [0.55, -0.10, 0], (2.02, 2.09), 75),
                  allele("p", [3.01, -0.10, 0], (2.02, 2.09), 75))


class S02Alleles(SpokenScene):
    def construct(self):
        parents, child = hook_world()
        parent = focus_parent()
        tiles = version_tiles()
        self.add(parents, child)
        self.at("Look inside")
        self.play(Transform(parents[0], parent), FadeOut(VGroup(parents[1], child)), run_time=1.75)
        self.remove(parents[0])
        self.add(parent)

        self.at("flower -colored gene")
        self.play(LaggedStart(FadeIn(tiles[0], shift=LEFT * 2.10), FadeIn(tiles[1], shift=LEFT * 1.57),
                              lag_ratio=0.64),
                  run_time=2.20)
        self.at("called alleles")
        label = T("alleles", 36, TEAL, weight=BOLD).move_to([1.72, 1.72, 0])
        self.play(FadeIn(label), run_time=0.83)

        self.at("a purple allele")
        self.play(light_tile(tiles[0], 0.47), run_time=0.93)
        self.at("a white allele")
        self.play(light_tile(tiles[0], 0.20), light_tile(tiles[1], 0.43), run_time=1.14)

        self.at("version is dominant")
        dominant = place_label(T("dominant", 30, PURPLE), tiles[0], dirs=(DOWN,), buff=0.28)
        self.play(FadeIn(dominant), light_tile(tiles[0], 0.47), light_tile(tiles[1], 0.20), run_time=0.83)
        self.at("so purple shows")
        purple_focus = halo(parent[1], PURPLE, 3.37, 2.82)
        self.play(FadeIn(purple_focus), run_time=1.60)

        self.at("version is recessive")
        recessive = place_label(T("recessive", 30, CREAM), tiles[1], dirs=(DOWN,), buff=0.28)
        self.play(FadeIn(recessive), FadeOut(purple_focus), light_tile(tiles[0], 0.20),
                  light_tile(tiles[1], 0.43), run_time=1.48)

        self.at("hidden from view")
        carried = caption("still carried", size=32, color=CREAM, y=-2.43).shift(RIGHT * 3.91)
        self.play(GrowFromCenter(carried), light_tile(tiles[1], 0.30), run_time=0.95)
        self.at("not damaged or erased")
        self.play(light_tile(tiles[1], 0.20), run_time=1.30)
        self.finish()


def genotype_world():
    plants = VGroup(plant("P", [-3.50, 0.45, 0], 4.56), plant("P", [3.50, 0.45, 0], 4.56))
    known = pair_tiles([-3.50, -2.49, 0])
    unknown = boxed_label("?", color=GOLD, size=42, box=(2.66, 1.10), fill_opacity=0.12)
    unknown.move_to([3.50, -2.49, 0])
    return plants, known, unknown


class S03Genotype(SpokenScene):
    def construct(self):
        plants, known, unknown = genotype_world()
        parent, tiles = focus_parent(), version_tiles()
        self.add(parent, tiles)
        self.at("The allele pair")
        self.play(Transform(parent, plants[0]), Transform(tiles, known), run_time=1.55)
        self.remove(parent, tiles)
        self.add(plants[0], known)
        self.at("is its genotype")
        geno = T("genotype: Pp", 32, TEXT, weight=BOLD, t2c={"P": PURPLE}).move_to([-3.50, -3.38, 0])
        self.play(FadeIn(geno), run_time=0.81)

        self.at("flower color that shows")
        purple_focus = halo(plants[0][1], PURPLE, 2.67, 2.22)
        self.play(FadeIn(purple_focus), run_time=1.23)
        self.at("its phenotype")
        pheno = T("phenotype: purple", 32, PURPLE, weight=BOLD).move_to([-3.50, 3.12, 0])
        self.play(FadeIn(pheno), run_time=0.83)

        self.at("one of each")
        carried_focus = halo(known, TEAL, 3.72, 1.89)
        self.play(FadeOut(purple_focus), FadeIn(carried_focus), run_time=1.46)
        self.at("phenotype is purple")
        self.play(FadeOut(carried_focus), FadeIn(purple_focus), run_time=1.44)

        self.at("A purple plant")
        self.play(FadeIn(plants[1], shift=RIGHT * 0.72), FadeOut(purple_focus), run_time=1.30)
        self.at("hidden white allele")
        self.play(light_tile(known[1], 0.43), run_time=1.04)
        self.at("appearance alone")
        unknown_focus = halo(unknown, GOLD, 3.72, 1.89)
        self.play(GrowFromCenter(unknown), FadeIn(unknown_focus), run_time=1.19)
        possibilities = T("PP or Pp?", 32, GOLD).move_to([3.50, -3.38, 0])
        self.play(FadeIn(possibilities), run_time=1.22)

        self.at("Carried information")
        self.play(FadeOut(unknown_focus), FadeIn(carried_focus), run_time=1.00)
        self.at("the visible trait")
        self.play(FadeOut(carried_focus), FadeIn(purple_focus), light_tile(known[1], 0.20), run_time=1.11)
        self.play(FadeOut(purple_focus), run_time=0.55)
        self.finish()


class S04SexCells(SpokenScene):
    def construct(self):
        parents, known, unknown = genotype_world()
        corners, pairs = parent_corners(), parent_pairs()
        endings = carried_cells()
        self.add(parents, known, unknown)
        self.at("Before offspring form")
        large_parents = VGroup(*[plant("P", [x, 1.60, 0], 3.19) for x, _, _ in PARENT_POSITIONS])
        for pair in pairs:
            pair.shift(DOWN * 0.99)
        self.play(ReplacementTransform(parents, large_parents), ReplacementTransform(known, pairs[0]),
                  FadeOut(unknown), run_time=1.12)
        self.play(FadeIn(pairs[1]), run_time=0.56)

        self.at("pair separates")
        left = endings[0].copy().set_x(PARENT_POSITIONS[0][0])
        self.play(LaggedStart(*(FadeIn(cell) for cell in left), lag_ratio=0.52), run_time=1.55)
        self.at("sex cell carries")
        one = boxed_label("one allele per sex cell", TEAL, size=37, pad=0.26, fill_opacity=0.25)
        one.move_to([0, 1.19, 0])
        self.play(FadeIn(one), run_time=0.84)
        self.at("from the parent")
        from_parent = halo(pairs[0], TEAL, 2.47, 1.18)
        self.play(FadeIn(from_parent), run_time=1.20)

        rails = VGroup()
        for phrase, idx in (("purple block enter", 0), ("white block enter", 1)):
            self.at(phrase)
            start, end = left[idx].get_center(), endings[0][idx].get_center()
            rail = transport_rail(start, end)
            rails.add(rail)
            self.play(GrowFromPoint(rail, start), left[idx].animate.move_to(end), run_time=1.72)

        self.at("other parent does")
        right = endings[1].copy().set_x(PARENT_POSITIONS[1][0])
        self.play(FadeOut(from_parent), LaggedStart(*(FadeIn(cell) for cell in right),
                                                    lag_ratio=0.52), run_time=1.25)
        start, end = right[0].get_center(), endings[1][0].get_center()
        rail = transport_rail(start, end)
        rails.add(rail)
        self.play(GrowFromPoint(rail, start), right[0].animate.move_to(end), run_time=1.35)
        self.at("can pass the hidden")
        start, end = right[1].get_center(), endings[1][1].get_center()
        rail = transport_rail(start, end)
        rails.add(rail)
        self.play(GrowFromPoint(rail, start), right[1].animate.move_to(end), run_time=1.29)
        self.at("version onward")
        self.play(FadeOut(rails), FadeOut(one), ReplacementTransform(large_parents, corners),
                  *(pair.animate.shift(UP * 0.99) for pair in pairs), run_time=1.23)
        self.finish()


def transport_rail(start, end):
    width = abs(start[0] - end[0])
    return RoundedRectangle(width=width, height=0.43, corner_radius=0.20, stroke_width=0,
                            fill_color=TEAL, fill_opacity=0.53).move_to((start + end) / 2).set_z_index(-1)


class S05Square(SpokenScene):
    def construct(self):
        corners, old_pairs = parent_corners(), parent_pairs()
        left_cells, right_cells = carried_cells()
        grid, top, side, pairs, _ = cross()
        self.add(corners, old_pairs, *left_cells, *right_cells)
        # The ascending rings fit in the aisle between the grid and the right parent.
        aisle_x = 4.28
        ascending_cells = VGroup(*[sex_cell(letter, [aisle_x, cell.get_y(), 0], radius=0.28, size=28)
                                   for letter, cell in zip("Pp", right_cells)])
        self.at("Punnett square")
        self.play(FadeOut(old_pairs), *(cell.animate.shift(LEFT * 3.10) for cell in left_cells),
                  *(ReplacementTransform(cell, staged) for cell, staged in zip(right_cells, ascending_cells)),
                  run_time=0.80)
        self.play(FadeIn(grid[0]), Create(grid[1]), run_time=1.78)
        heading = T("Punnett square", 36, TEAL, weight=BOLD).move_to([0, 3.40, 0])
        self.play(FadeIn(heading), run_time=0.57)

        self.at("One parent's sex")
        for cell, target in zip(ascending_cells, top):
            way = connector(cell.get_center(), [aisle_x, target.get_y(), 0], target.get_center())
            self.play(MoveAlongPath(cell, way), run_time=0.90)
        self.at("the top")
        self.play(*(ReplacementTransform(cell, target) for cell, target in zip(ascending_cells, top)),
                  grid[0][0].animate.set_fill(opacity=0.46), grid[0][1].animate.set_fill(opacity=0.46),
                  run_time=1.17)
        self.at("others settle")
        self.play(LaggedStart(*(ReplacementTransform(cell, target) for cell, target in zip(left_cells, side)),
                              lag_ratio=0.49), grid[0][1].animate.set_fill(opacity=0.31),
                  grid[0][2].animate.set_fill(opacity=0.46), run_time=1.92)
        self.at("Follow a teal path")
        paths = meeting_paths(top[0], side[0], pairs[0])
        self.play(Create(paths[0]), grid[0][2].animate.set_fill(opacity=0.31), run_time=1.44)
        self.play(Create(paths[1]), grid[0][0].animate.set_fill(opacity=0.45), run_time=1.55)
        self.at("two arriving alleles")
        pair = pairs[0]
        arriving = VGroup(genotype("P", paths[0].get_end() + DOWN * 0.24),
                          genotype("P", paths[1].get_end() + DOWN * 0.27))
        travelers = VGroup(*[Dot(path.get_start(), radius=0.095, color=PURPLE) for path in paths])
        self.add(*travelers)
        self.play(*(MoveAlongPath(dot, path) for dot, path in zip(travelers, paths)),
                  run_time=0.67, rate_func=linear)
        self.play(FadeOut(VGroup(*paths, *travelers)), run_time=0.21)
        self.play(LaggedStart(*(FadeIn(letter, shift=DOWN * 0.13) for letter in arriving),
                              lag_ratio=0.52), run_time=0.62)
        self.at("one possible genotype")
        self.play(swap(arriving, pair, run_time=1.16), grid[0][0].animate.set_fill(opacity=0.25))

        self.at("parents' contributions")
        self.play(grid[0][2].animate.set_fill(opacity=0.45), run_time=1.41)
        self.play(grid[0][2].animate.set_fill(opacity=0.31), grid[0][1].animate.set_fill(opacity=0.45),
                  FadeOut(heading), run_time=1.26)
        self.play(grid[0][0].animate.set_fill(opacity=0.31), grid[0][1].animate.set_fill(opacity=0.31),
                  run_time=0.88)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        corners, grid, top, side, pairs, flowers, _, tokens, question = prediction()
        paths = waiting_paths(top, side, tokens)
        self.add(corners, grid, top, side, pairs[0])
        self.at("Three boxes now")
        for i in range(3):
            new_pair = FadeIn(pairs[i]) if i else Wait(0.22)
            self.play(Succession(new_pair, GrowFromCenter(flowers[i])), run_time=0.96)

        self.at("last box receives")
        self.play(Create(paths[0]), grid[0][3].animate.set_fill(opacity=0.44), run_time=1.00)
        self.play(Create(paths[1]), run_time=1.00)
        self.at("from each parent")
        self.play(FadeIn(tokens), run_time=1.05)

        self.at("What genotype")
        self.play(FadeIn(question), grid[0][3].animate.set_fill(opacity=0.31), run_time=1.35)
        self.at("should appear there")
        self.play(grid[0][3].animate.set_fill(opacity=0.46), run_time=1.13)
        self.at("while the paths move")
        final_grid, final_tokens = grid.copy(), tokens.copy()
        predicted_hold(final_grid, final_tokens)
        end_paths = waiting_paths(top, side, final_tokens, width=9)
        self.play(Transform(tokens, final_tokens, run_time=2.30, rate_func=linear),
                  Transform(paths, end_paths, run_time=2.30, rate_func=linear),
                  Succession(Wait(1.78), Transform(grid[0][3], final_grid[0][3],
                                                   run_time=0.52, rate_func=linear)))
        self.finish()


class S07Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        corners, grid, top, side, pairs, flowers, _, tokens, question = prediction()
        predicted_hold(grid, tokens)
        paths = waiting_paths(top, side, tokens, width=9)
        self.add(corners, grid, top, side, pairs[:3], flowers[:3], paths, tokens, question)
        self.wait(4.5)


class S08Reveal(SpokenScene):
    def construct(self):
        corners, grid, top, side, pairs, flowers, target, tokens, question = prediction()
        predicted_hold(grid, tokens)
        paths = waiting_paths(top, side, tokens, width=9)
        prior = VGroup(pairs[:3], flowers[:3])
        self.add(corners, grid, top, side, prior, paths, tokens, question)
        self.at("Both white alleles")
        self.play(FadeOut(question), FadeOut(paths), prior.animate.fade(0.41),
                  grid[0][3].animate.set_fill(CREAM, opacity=0.20),
                  tokens[0].animate.move_to(target.get_center() + LEFT * 0.53),
                  tokens[1].animate.move_to(target.get_center() + RIGHT * 0.53),
                  run_time=1.43, rate_func=rush_from)
        self.play(swap(tokens, target, run_time=0.92))

        self.at("two recessive alleles")
        self.play(grid[0][3].animate.set_fill(CREAM, opacity=0.34), run_time=1.43)
        self.at("the white phenotype")
        self.play(GrowFromCenter(flowers[3]), run_time=1.55)

        self.at("white color never showed")
        parent_focus = VGroup(*[halo(parent, PURPLE, 2.18, 2.29) for parent in corners])
        self.play(LaggedStart(*(FadeIn(glow) for glow in parent_focus), lag_ratio=0.55),
                  grid[0][3].animate.set_fill(CREAM, opacity=0.20), run_time=2.35)

        self.at("It was carried")
        hidden = VGroup(*[allele("p", np.array(at) + DOWN * 1.49, (0.61, 0.62), 30)
                          for at in PARENT_POSITIONS])
        self.play(FadeOut(parent_focus), FadeIn(hidden), run_time=0.63)
        x, y, _ = target.get_center()
        lane_x = top[1].get_x()
        lane_y = side[1].get_y()
        from_child_top = connector([x - 0.48, y + 0.05, 0], [lane_x, y + 0.05, 0],
                                   top[1].get_bottom() + DOWN * 0.08, color=CREAM, width=4.2)
        from_child_side = connector([x + 0.44, y + 0.24, 0], [x + 0.44, lane_y, 0],
                                    side[1].get_right() + RIGHT * 0.08, color=CREAM, width=4.2)
        to_right = connector(top[1].get_right() + RIGHT * 0.08, [4.26, 2.60, 0],
                             [4.26, hidden[1].get_y(), 0], hidden[1].get_left() + LEFT * 0.08,
                             color=CREAM, width=4.2)
        to_left = connector(side[1].get_left() + LEFT * 0.08, [-4.46, lane_y, 0],
                            [-4.46, hidden[0].get_y(), 0], hidden[0].get_right() + RIGHT * 0.08,
                            color=CREAM, width=4.2)
        trail = VGroup(from_child_top, from_child_side, to_right, to_left)
        self.play(Create(from_child_top), Create(from_child_side), run_time=0.70)
        self.play(Create(to_right), Create(to_left), run_time=0.55)

        self.at("this offspring", lead=-0.35)
        self.play(FadeOut(trail), FadeOut(hidden), grid[0][3].animate.set_fill(TEAL, opacity=0.31),
                  run_time=0.75)
        self.finish()


def odds_brackets():
    # A single L-shaped bracket encloses the three purple outcomes.
    purple = connector([-2.97, 1.81, 0], [3.76, 1.81, 0], [3.76, -0.36, 0],
                       [0.23, -0.36, 0], [0.23, -2.88, 0], [-2.97, -2.88, 0],
                       [-2.97, 1.81, 0], color=GOLD, width=3)
    white = Rectangle(width=3.21, height=2.17, color=GOLD, stroke_width=3).move_to([2.16, -1.78, 0])
    return purple, white


def calendar():
    frame = RoundedRectangle(width=1.96, height=1.62, corner_radius=0.17,
                             stroke_color=GREY, stroke_width=4).move_to([5.33, -1.35, 0])
    divider = Line([4.37, -1.02, 0], [6.29, -1.02, 0], color=GREY, stroke_width=3)
    dates = VGroup(*[Dot([x, y, 0], radius=0.064, color=GREY)
                     for x in (4.83, 5.33, 5.83) for y in (-1.37, -1.73)])
    rings = VGroup(*[Line([x, -0.68, 0], [x, -0.38, 0], color=GREY, stroke_width=5)
                     for x in (4.79, 5.87)])
    return VGroup(frame, divider, dates, rings)


class S09Read(SpokenScene):
    def construct(self):
        corners = parent_corners()
        grid, top, side, pairs, flowers = cross()
        restored = VGroup(pairs[:3], flowers[:3])
        prior = restored.copy().fade(0.41)
        self.add(corners, grid, top, side, prior, pairs[3], flowers[3])
        self.at("Now read")
        self.play(ReplacementTransform(prior, restored), run_time=1.38)

        self.at("allele pairs predict")
        field = grid[0]
        self.play(field[0].animate.set_fill(opacity=0.45), run_time=0.62)
        for previous, current in zip(field, field[1:]):
            self.play(previous.animate.set_fill(opacity=0.31),
                      current.animate.set_fill(opacity=0.45), run_time=0.63)
        self.at("flowers translate")
        self.play(field[3].animate.set_fill(opacity=0.31), run_time=0.43)
        self.play(LaggedStart(*(Indicate(f, color=PURPLE if i < 3 else CREAM, scale_factor=1.19)
                                for i, f in enumerate(flowers)), lag_ratio=0.62), run_time=2.65)

        purple, white = odds_brackets()
        purple_odds = T("3/4 purple", 33, PURPLE, weight=BOLD).move_to([-5.35, -1.65, 0])
        white_odds = T("1/4 white", 33, CREAM, weight=BOLD).move_to([5.31, -1.66, 0])
        self.at("Most boxes")
        self.play(Create(purple), FadeIn(purple_odds),
                  *(cell.animate.set_fill(PURPLE, opacity=0.30) for cell in field[:3]), run_time=1.41)
        self.at("while one shows white")
        self.play(Create(white), FadeIn(white_odds),
                  field[3].animate.set_fill(CREAM, opacity=0.27), run_time=1.36)

        self.at("Each box describes")
        chance = caption("chance for each offspring", size=33, color=GOLD, y=-3.52).shift(RIGHT * 1.3)
        self.play(FadeIn(chance), run_time=1.12)
        self.at("possible outcome")
        self.play(FadeOut(VGroup(purple, white, purple_odds, white_odds)),
                  *(cell.animate.set_fill(TEAL, opacity=0.31) for cell in field), run_time=1.34)
        self.at("does not schedule")
        cal = calendar()
        crossout = VGroup(Line([4.47, -2.11, 0], [6.18, -0.54, 0], color=GOLD, stroke_width=6),
                          Line([4.47, -0.54, 0], [6.18, -2.11, 0], color=GOLD, stroke_width=6))
        VGroup(cal, crossout).shift(RIGHT * 0.15)
        self.play(FadeIn(cal), run_time=0.40)
        self.play(Create(crossout), run_time=0.45)
        self.play(FadeIn(T("not a schedule", 28, TEXT).move_to([5.48, -2.57, 0])), run_time=0.50)
        self.finish()


class S10Scope(SpokenScene):
    def construct(self):
        grid, top, side, pairs, flowers = cross()
        corners = parent_corners()
        board = VGroup(grid, top, side, pairs, flowers)
        self.add(board, corners)
        self.at("model has a boundary")
        self.play(board.animate.scale(0.83).move_to([-2.18, 0.31, 0]),
                  FadeOut(corners), run_time=1.56)
        frame = SurroundingRectangle(board, color=TEAL, buff=0.22, stroke_width=2.1, corner_radius=0.16)
        self.play(Create(frame), run_time=0.80)
        self.at("one gene")
        heading = T("one-gene model", 34, TEAL, weight=BOLD).move_to([-2.16, 3.33, 0])
        self.play(FadeIn(heading), run_time=0.74)

        self.at("two alleles")
        scope = T("two alleles,\none dominant", 31, TEXT, line_spacing=0.72).move_to([3.70, 1.75, 0])
        self.play(FadeIn(scope), run_time=1.11)
        self.at("known parent genotypes")
        known = T("known parent genotypes", 30, TEXT).move_to([4.13, 0.72, 0])
        pp_cross = genotype("Pp × Pp", [3.70, -0.05, 0])
        self.play(FadeIn(known), run_time=0.82)
        self.play(GrowFromCenter(pp_cross), run_time=0.98)

        self.at("what parents carry")
        self.play(LaggedStart(*(Indicate(cell, color=None, scale_factor=1.12)
                                for cell in (top[0], side[0], top[1], side[1])), lag_ratio=0.54),
                  run_time=1.34)
        self.at("offspring may inherit")
        chance = T("chance for each offspring", 30, GOLD).move_to([4.13, -0.95, 0])
        self.play(FadeIn(chance), grid[0][3].animate.set_fill(opacity=0.57), run_time=1.4)

        self.at("Real groups")
        sample = VGroup(*[bloom(letter, [x, -3.25, 0], 0.83)
                          for x, letter in zip((-2.55, -1.35, -0.15, 1.05, 2.25), "PPpPP")])
        self.play(grid[0][3].animate.set_fill(opacity=0.31),
                  LaggedStart(*(GrowFromCenter(flower) for flower in sample), lag_ratio=0.58),
                  run_time=2.36)
        self.at("For one gene crosses")
        self.play(Indicate(frame, color=TEAL, scale_factor=1.013), run_time=1.41)
        self.at("predict chances")
        self.play(Indicate(chance, color=GOLD, scale_factor=1.055), run_time=1.34)
        self.at("exact offspring counts")
        self.play(Indicate(sample, color=None, scale_factor=1.085), run_time=1.12)
        self.finish()


class S11End(EndCard):
    LINE = "For one-gene crosses, Punnett squares predict chances, not exact offspring counts."
