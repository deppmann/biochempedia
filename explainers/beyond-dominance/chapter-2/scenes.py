"""From Families to Chromosomes.

COLOR MAP
  R_RED / W_PALE  Chapter-one R/W copies, then the generic D/d model
  PINK            The chapter-one snapdragon phenotype
  MARKER_BLUE     Chapter-one B marker blue, used for chromosomes
  TEAL            The phenotype lens and the scale of a tool
  GOLD            The active question and the chromosome count under inspection
  TRAIT           Shading for the chosen trait in this schematic family
  GREY            Pedigree connections and supporting geometry
"""
from bp_parts import *


R_RED = "#E85D5D"
W_PALE = "#F4E7C5"
PINK = "#F29BB5"
MARKER_BLUE = "#58C4DD"
TRAIT = "#B58CD9"
TRAIT_HIGHLIGHT = "#E8D5F4"
PLATE = "#29313D"
ACTIVE_PLATE = "#304B56"
DIM_PLATE = "#192029"
QUESTION = "Which simple model fits this clue?"
TAKEAWAY = "Each genetic tool reveals a different scale."
DAD = np.array([-1.62, 1.39, 0])
MOM = np.array([1.62, 1.39, 0])
CHILD = np.array([-0.6, -0.45, 0])
PARTNER = np.array([1.85, -0.45, 0])
GRANDCHILD = np.array([0.90, -2.23, 0])
PERSON_SIZE = 1.34


def panel(width, height, at=ORIGIN, color=GREY, fill=PLATE):
    return RoundedRectangle(
        corner_radius=0.24, width=width, height=height, stroke_color=color,
        stroke_width=2, fill_color=fill, fill_opacity=1,
    ).move_to(at)


def allele_tile(letter, size=0.66):
    color = R_RED if letter in ("R", "D") else W_PALE
    box = RoundedRectangle(
        corner_radius=0.13, width=size, height=size, stroke_color=color,
        stroke_width=3, fill_color=color, fill_opacity=0.92,
    )
    return VGroup(box, T(letter, 30 if size >= 0.6 else 28, BG, weight=BOLD).move_to(box))


def allele_pair(letters, at=ORIGIN, size=0.66):
    return VGroup(*(allele_tile(letter, size) for letter in letters)).arrange(RIGHT, buff=0.13).move_to(at)


def phenotype():
    """The chapter-one snapdragon and its teal lens."""
    stem = Line(DOWN * 1.05, UP * 0.35, color=GREEN, stroke_width=8)
    leaves = VGroup(
        Ellipse(width=0.52, height=0.24, color=GREEN, fill_opacity=0.75).rotate(0.45).move_to([-0.28, -0.45, 0]),
        Ellipse(width=0.52, height=0.24, color=GREEN, fill_opacity=0.75).rotate(PI - 0.9).move_to([0.28, -0.15, 0]),
    )
    petals = VGroup(*(
        Circle(radius=0.31, color=PINK, fill_opacity=0.92)
        .move_to([0.36 * np.cos(angle), 0.58 + 0.36 * np.sin(angle), 0])
        for angle in np.arange(5) * TAU / 5
    ))
    center = Circle(radius=0.23, color=PINK, fill_opacity=1).move_to(UP * 0.58)
    flower = VGroup(stem, leaves, petals, center).set_height(2.65).move_to([0, 0.6, 0])
    lens = panel(5.7, 5.35, [0, 0.1, 0], color=TEAL)
    return lens, flower, allele_pair("RW", [0, -1.53, 0])


def roan_coat(at):
    strips = VGroup(*(
        Rectangle(width=0.19, height=2.1, stroke_width=0, fill_color=color, fill_opacity=1)
        for color in [R_RED, W_PALE] * 7
    )).arrange(RIGHT, buff=0)
    border = RoundedRectangle(corner_radius=0.12, width=strips.width + 0.16, height=2.26,
                              stroke_color=TEXT, stroke_width=3)
    return VGroup(strips, border).move_to(at)


def symbol(kind, at, size=PERSON_SIZE, shaded=False):
    shape = Square(side_length=size) if kind == "square" else Circle(radius=size / 2)
    return shape.set_stroke(GREY, 4).set_fill(TRAIT if shaded else BG, 1).move_to(at)


def portrait(kind, at):
    shape = symbol(kind, at).set_fill(BG, 1)
    head = Circle(radius=0.18, stroke_width=0, fill_color=TEXT, fill_opacity=0.9).move_to(at + UP * 0.19)
    shoulders = Arc(radius=0.31, start_angle=0, angle=PI, color=TEXT, stroke_width=5).move_to(at + DOWN * 0.23)
    return VGroup(shape, head.set_z_index(1), shoulders.set_z_index(1))


def connection(*points, color=GREY, width=4):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(points)


def pedigree(portraits=False, child_shaded=True, dad_shaded=False, expanded=False):
    """Place each recurring person and connection at the same coordinates."""
    f = VGroup()
    f.plate = panel(6.7, 5.85, [0, -0.17, 0])
    f.parents_line = connection(DAD + RIGHT * PERSON_SIZE / 2, MOM + LEFT * PERSON_SIZE / 2)
    f.child_line = connection([0, DAD[1], 0], [0, 0.47, 0], [CHILD[0], 0.47, 0], CHILD + UP * PERSON_SIZE / 2)
    f.partner_line = connection(CHILD + RIGHT * PERSON_SIZE / 2, PARTNER + LEFT * PERSON_SIZE / 2)
    f.lower_line = connection([0.625, CHILD[1], 0], [0.625, -1.43, 0], [GRANDCHILD[0], -1.43, 0],
                              GRANDCHILD + UP * 0.54)
    f.dad = portrait("square", DAD) if portraits else symbol("square", DAD, shaded=dad_shaded)
    f.mom = portrait("circle", MOM) if portraits else symbol("circle", MOM)
    f.child = portrait("circle", CHILD) if portraits else symbol("circle", CHILD, shaded=child_shaded)
    f.partner = symbol("square", PARTNER, size=1.15)
    f.grandchild = symbol("square", GRANDCHILD, size=1.08, shaded=True)
    f.add(f.parents_line, f.child_line, f.dad, f.mom, f.child)
    if expanded:
        f.add(f.partner_line, f.lower_line, f.partner, f.grandchild)
    return f


def model_option(text, x, color=TEXT):
    return boxed_label(text, color, size=28, box=(2.85, 1.01), pad=0.18, fill_opacity=0.22).move_to([x, 0.46, 0])


def prediction():
    f = pedigree()
    card = question_card(QUESTION, y=-3.44, size=34)
    card.question.set_x(0)
    options = VGroup(model_option("Dominant?", -5), model_option("Recessive?", 5))
    hints = VGroup(*(allele_tile(letter, 0.54).set_opacity(0.46).move_to([x, -0.55, 0])
                     for letter, x in (("D", -2.48), ("d", 2.48))))
    return f, card, options, hints


def gene_hints():
    """Two separate, generic possibilities without assigning a genotype to a person."""
    return allele_pair("Dd", [0, -1.65, 0], 0.54)


def family_model():
    tiles = allele_pair("Dd", [0, -1.63, 0])
    model = boxed_label("New family model", TEAL, size=28, fill_opacity=0.12).move_to([0, -2.52, 0])
    return tiles, model


def traced(line):
    return line.copy().set_stroke(GOLD, 7)


def check_mark(at):
    return connection(at + [-0.10, 0, 0], at + [-0.025, -0.09, 0], at + [0.14, 0.095, 0],
                      color=TEAL, width=5)


def family_bracket():
    return VGroup(*(
        connection([sign * 2.67, 2.31, 0], [sign * 3.06, 2.31, 0],
                   [sign * 3.06, -2.87, 0], [sign * 2.67, -2.87, 0], color=TEAL, width=5)
        for sign in (-1, 1)
    ))


class S01Hook(SpokenScene):
    def construct(self):
        lens, flower, tiles = phenotype()
        scope = scope_tag(size=28, color=TEXT)
        lens_name = T("Phenotype lens", 32, TEAL).move_to([0, 3.23, 0])
        self.add(lens, flower, tiles, lens_name, scope)
        self.at("allele tiles separate")
        self.play(
            tiles[0].animate.shift(LEFT * 0.56), tiles[1].animate.shift(RIGHT * 0.56),
            run_time=1.05,
        )
        self.at("the phenotype changed")
        coat = roan_coat([0, 0.6, 0])
        self.play(
            FadeOut(flower), FadeIn(coat, scale=0.84),
            lens.animate.set_stroke(TEAL, 4), run_time=1.15,
        )
        family = pedigree(portraits=True)
        self.at("how can we follow")
        self.play(FadeOut(coat), FadeOut(lens_name), Transform(lens, family.plate),
                  tiles.animate.move_to([0, -1.63, 0]), run_time=1.2)
        self.at("people cannot be crossed", lead=0.70)
        self.play(LaggedStart(*(FadeIn(p, scale=0.75) for p in (family.dad, family.mom, family.child)),
                              lag_ratio=0.35), run_time=1.95)
        self.at("use evidence that already")
        new_tiles, model = family_model()
        self.play(Transform(tiles, new_tiles), run_time=1.25)
        self.at("match each question")
        portraits = (family.dad, family.mom, family.child)
        self.play(FadeIn(model), LaggedStart(*(p[0].animate.set_fill(ACTIVE_PLATE, 1) for p in portraits),
                                             lag_ratio=0.34), run_time=1.65)
        self.at("each view can answer")
        self.play(tiles[0].animate.shift(LEFT * 0.30), tiles[1].animate.shift(RIGHT * 0.30),
                  *(p[0].animate.set_fill(BG, 1) for p in portraits), run_time=1.65)
        self.finish()


class S02Title(TitleCard):
    LESSON = "Beyond Dominant and Recessive"
    TITLE = "From Families to Chromosomes"

    def construct(self):
        family = pedigree(portraits=True)
        tiles, model = family_model()
        tiles[0].shift(LEFT * 0.30)
        tiles[1].shift(RIGHT * 0.30)
        self.add(family.plate, family.dad, family.mom, family.child, tiles, model, scope_tag(size=28, color=TEXT))
        title = fit_text(self.TITLE, max_w=10.8, size=43, min_size=34, font=TITLE_FONT).move_to([0, 3.24, 0])
        self.play(Write(title), Create(family.parents_line), run_time=0.75)
        self.play(Create(family.child_line), run_time=0.50)
        self.wait(0.20)
        self.play(title.animate.scale(0.73), run_time=0.48)
        self.finish()


class S03Pedigree(SpokenScene):
    def construct(self):
        portraits = pedigree(portraits=True)
        f = pedigree(child_shaded=False)
        scope = scope_tag(size=28, color=TEXT)
        title = fit_text(S02Title.TITLE, max_w=10.8, size=43, min_size=34, font=TITLE_FONT).move_to([0, 3.24, 0]).scale(0.73)
        tiles, model = family_model()
        tiles[0].shift(LEFT * 0.30)
        tiles[1].shift(RIGHT * 0.30)
        self.add(portraits.plate, portraits, title, tiles, model, scope)
        self.at("a pedigree turns")
        self.play(
            FadeOut(tiles), FadeOut(model), FadeOut(portraits.parents_line), FadeOut(portraits.child_line),
            LaggedStart(*(ReplacementTransform(a, b) for a, b in (
                (portraits.dad, f.dad), (portraits.mom, f.mom), (portraits.child, f.child),
            )), lag_ratio=0.32), run_time=2.1,
        )
        header = T("Pedigree", 34, TEAL, weight=BOLD).move_to(title)
        self.at("squares and circles")
        self.play(swap(title, header, 0.85), f.dad.animate.set_stroke(TEXT, 5),
                  f.mom.animate.set_stroke(TEXT, 5), f.child.animate.set_stroke(TEXT, 5))
        legend = boxed_label("Shaded = shows trait", TRAIT, size=28, fill_opacity=0.12).move_to([0, -2.55, 0])
        self.at("shading marks")
        self.play(FadeIn(legend), run_time=0.55)
        self.play(f.child.animate.set_fill(TRAIT, 1), run_time=1.12)
        self.at("lines connect partners")
        self.play(Create(f.parents_line), f.dad.animate.set_stroke(GREY, 4),
                  f.mom.animate.set_stroke(GREY, 4), f.child.animate.set_stroke(GREY, 4), run_time=0.68)
        self.play(Create(f.child_line), run_time=1.62)
        self.at("generations stack downward")
        small = pedigree(expanded=True)
        self.play(FadeOut(legend), Create(small.partner_line), FadeIn(small.partner), run_time=1.1)
        self.play(Create(small.lower_line), run_time=1.1)
        self.play(FadeIn(small.grandchild, scale=0.6), run_time=0.92)
        self.at("the shape is a symbol")
        label = T("Person symbol", 28, TEXT).move_to([-1.69, -1.59, 0])
        self.play(FadeIn(label), f.child.animate.set_fill(TRAIT_HIGHLIGHT, 1).set_stroke(TEXT, 6), run_time=1.36)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        f, card, options, hints = prediction()
        extended = pedigree(expanded=True)
        label = T("Person symbol", 28, TEXT).move_to([-1.69, -1.59, 0])
        header = T("Pedigree", 34, TEAL, weight=BOLD).move_to([0, 3.24, 0])
        scope = scope_tag(size=28, color=TEXT)
        f.child.set_fill(TRAIT_HIGHLIGHT, 1).set_stroke(TEXT, 6)
        self.add(f.plate, f, extended.partner, extended.partner_line, extended.lower_line, extended.grandchild,
                 label, header, scope)
        self.at("the parents do")
        self.play(FadeOut(VGroup(extended.partner, extended.partner_line, extended.lower_line, extended.grandchild,
                                label, header, scope)),
                  f.dad.animate.set_stroke(TEXT, 5), f.mom.animate.set_stroke(TEXT, 5),
                  f.child.animate.set_stroke(GREY, 4), run_time=1.05)
        self.at("yet their child does")
        line = traced(f.child_line)
        self.play(Create(line), f.child.animate.set_fill(TRAIT, 1).set_stroke(TEXT, 5), run_time=1.2)
        self.at("which simple model")
        self.play(FadeOut(line), FadeIn(card.question), run_time=0.98)
        self.at("dominant or recessive")
        options.shift(UP * 1.06)
        self.play(FadeIn(options, scale=0.90), run_time=1.24)
        self.at("hold both possibilities")
        self.play(f.dad.animate.set_stroke(GREY, 4), f.mom.animate.set_stroke(GREY, 4),
                  f.child.animate.set_stroke(GREY, 4), FadeIn(hints, scale=0.8), run_time=1.15)
        self.at("beside the family")
        self.play(options.animate.shift(DOWN * 1.06), run_time=3.57, rate_func=linear)
        self.finish()


class S05Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        f, card, options, hints = prediction()
        self.add(f.plate, f, card, options, hints)
        self.wait(4.5)


class S06Reveal(SpokenScene):
    def construct(self):
        f, card, options, hints = prediction()
        self.add(f.plate, f, card.question, *options, hints)
        fit_model = model_option("Recessive\ncan fit", 5, TEAL)
        self.at("a recessive model")
        self.play(FadeOut(card.question), FadeOut(hints), swap(options[1], fit_model, 1.3))
        may_carry = T("May carry d", 28, W_PALE).move_to([0, 2.43, 0])
        parent_tiles = VGroup(*(allele_tile("d", 0.54).move_to(p) for p in (DAD, MOM)))
        self.at("each unshaded parent")
        self.play(LaggedStart(*(FadeIn(t, scale=0.6) for t in parent_tiles), lag_ratio=0.35), run_time=1.45)
        self.play(FadeIn(may_carry), run_time=0.68)
        self.at("the child may receive")
        child_tiles = VGroup(*(allele_tile("d", 0.54).move_to(CHILD + RIGHT * x) for x in (-0.34, 0.34)))
        self.play(*(FadeOut(tile[1]) for tile in parent_tiles), run_time=0.32)
        self.play(
            MoveAlongPath(parent_tiles[0][0], connection(DAD, [-1.32, 0.46, 0], child_tiles[0].get_center())),
            MoveAlongPath(parent_tiles[1][0], connection(MOM, [1.21, 0.36, 0], child_tiles[1].get_center())),
            run_time=1.48,
        )
        self.remove(*(tile[0] for tile in parent_tiles))
        self.add(*(tile[0] for tile in child_tiles))
        self.play(*(FadeIn(tile[1]) for tile in child_tiles), run_time=0.38)
        self.at("this pattern points toward")
        route = traced(f.child_line)
        self.play(Create(route), f.plate.animate.set_fill(ACTIVE_PLATE, 1), run_time=1.55)
        clue = caption("Clue, not proof", size=33, color=GOLD, y=-2.42).set_x(0)
        self.at("a small family does")
        self.play(FadeIn(clue), FadeOut(route), f.plate.animate.set_fill(PLATE, 1), run_time=1.5)
        self.at("the parents are carriers")
        carriers = T("Carriers in this model", 28, W_PALE).move_to(may_carry)
        self.play(swap(may_carry, carriers, 1.25),
                  *(FadeIn(allele_tile("d", 0.54).move_to(p)) for p in (DAD, MOM)), run_time=1.25)
        self.finish()


class S07Test(SpokenScene):
    def construct(self):
        f = pedigree(expanded=True)
        clue = caption("Clue, not proof", size=33, color=GOLD, y=-2.42).set_x(0)
        carriers = T("Carriers in this model", 28, W_PALE).move_to([0, 2.43, 0])
        options = VGroup(model_option("Dominant?", -5), model_option("Recessive\ncan fit", 5, TEAL))
        copies = VGroup(
            *(allele_tile("d", 0.54).move_to(p) for p in (DAD, MOM, CHILD + LEFT * 0.34, CHILD + RIGHT * 0.34)),
        )
        self.add(f.plate, f.parents_line, f.child_line, f.dad, f.mom, f.child, carriers, clue, options, copies)
        self.at("geneticists test a model")
        self.play(FadeOut(VGroup(carriers, clue, options, copies)), Create(f.partner_line),
                  FadeIn(f.partner), run_time=1.12)
        self.play(Create(f.lower_line), FadeIn(f.grandchild, scale=0.75), run_time=0.92)
        audit = T("Check each person", 30, TEAL).move_to([0, 3.26, 0])
        self.play(FadeIn(audit), run_time=0.45)
        people = (f.dad, f.mom, f.child, f.partner, f.grandchild)
        checks = VGroup(*(check_mark(p.get_corner(UR) + [0.22, 0.22, 0]) for p in people))
        self.play(LaggedStart(*(Create(mark) for mark in checks), lag_ratio=0.4), run_time=2.35)
        self.at("a dominant trait usually")
        header = T("Dominant pattern", 34, TEAL).move_to(audit)
        usually = boxed_label("Usually in each\ngeneration", TEXT, size=28, fill_opacity=0.12).move_to([-5, 0.47, 0])
        self.play(FadeOut(checks), swap(audit, header, 0.95), f.dad.animate.set_fill(TRAIT, 1), run_time=0.95)
        self.play(FadeIn(usually), run_time=0.63)
        shaded_people = VGroup(f.dad, f.child, f.grandchild)
        self.play(LaggedStart(*(p.animate.set_stroke(TRAIT, 6) for p in shaded_people),
                              lag_ratio=0.45), run_time=1.4)
        self.at("a shaded child usually")
        routes = VGroup(traced(f.child_line), traced(f.lower_line))
        link = boxed_label("Usually a\nshaded parent", TEXT, size=28, fill_opacity=0.12).move_to([5, 0.47, 0])
        self.play(Create(routes), run_time=1.45)
        self.play(FadeIn(link), run_time=0.7)
        self.at("a new dna change")
        badge = boxed_label("?   Possible\nnew change", GOLD, size=28, fill_opacity=0.12).move_to([-5, 0.47, 0])
        exception = T("Possible exception", 34, TEAL).move_to(header)
        self.play(FadeOut(link), FadeOut(routes), swap(header, exception, 1.1), swap(usually, badge, 1.1),
                  f.dad.animate.set_fill(BG, 1).set_stroke(GREY, 4), run_time=1.1)
        self.play(f.child.animate.set_fill(TRAIT_HIGHLIGHT, 1).set_stroke(GOLD, 6), run_time=1.15)
        self.at("a small family can still")
        open_model = T("Several explanations can fit", 33, TEXT).move_to(exception)
        self.play(swap(exception, open_model, 1.2), f.child.animate.set_fill(TRAIT, 1).set_stroke(GREY, 4),
                  f.grandchild.animate.set_stroke(GREY, 4), FadeOut(badge), run_time=1.2)
        self.finish()


class S08Rule(SpokenScene):
    def construct(self):
        f = pedigree(expanded=True)
        old = T("Several explanations can fit", 33, TEXT).move_to([0, 3.26, 0])
        self.add(f.plate, f, old)
        tiles = gene_hints().move_to([-5, 0.55, 0])
        self.at("alleles remain separate")
        self.play(LaggedStart(*(FadeIn(tile, scale=0.65) for tile in tiles), lag_ratio=0.5), run_time=1.4)
        self.at("each genetic tool reveals")
        rule = T(TAKEAWAY, 34, TEAL).move_to(old)
        self.play(swap(old, rule, 1.25), run_time=1.25)
        self.at("a pedigree works at")
        brackets = family_bracket()
        self.play(Create(brackets), run_time=1.05)
        family = T("Family scale", 34, TEAL).move_to(rule)
        self.play(swap(rule, family, 0.88), run_time=0.88)
        self.at("test inheritance models")
        lines = VGroup(traced(f.child_line), traced(f.lower_line))
        self.play(Create(lines), f.plate.animate.set_fill(ACTIVE_PLATE, 1), run_time=1.25)
        self.at("it cannot show")
        inferred = VGroup(*(DashedVMobject(tile[0].copy().set_fill(opacity=0), num_dashes=15) for tile in tiles))
        note = T("Copies inferred", 28, TEXT).move_to([-5, -0.29, 0])
        self.play(*(FadeOut(tile[1]) for tile in tiles), run_time=0.32)
        self.play(
            *(ReplacementTransform(tiles[i][0], inferred[i]) for i in range(2)),
            FadeOut(lines), f.plate.animate.set_fill(PLATE, 1), run_time=1.25,
        )
        self.play(FadeIn(note), run_time=0.65)
        self.finish()


def chromosome(length, waist, at):
    """A condensed chromosome silhouette; lengths and waist positions are schematic."""
    half = length / 2
    neck = half - waist * length
    return Polygon(
        [-0.075, half, 0], [0.075, half, 0], [0.09, neck + 0.08, 0],
        [0.045, neck, 0], [0.09, neck - 0.08, 0], [0.075, -half, 0],
        [-0.075, -half, 0], [-0.09, neck - 0.08, 0], [-0.045, neck, 0], [-0.09, neck + 0.08, 0],
        stroke_width=1.2, stroke_color=MARKER_BLUE, fill_color=MARKER_BLUE, fill_opacity=0.94,
    ).move_to(at)


def pair_center(index):
    row, col = divmod(index, 6)
    return np.array([(col - 2.5) * 2.03, 1.92 - row * 1.195, 0])


def chromosome_set(labels=True):
    """Build the sorted teaching karyotype. Each of the 22 autosomes has two copies."""
    k = VGroup()
    k.plate = panel(12.55, 5.31, [0, 0.005, 0], color=MARKER_BLUE).set_z_index(-2)
    k.pairs = VGroup()
    k.labels = VGroup()
    for index in range(23):
        center = pair_center(index)
        length = 0.82 - min(index, 21) * 0.021
        waist = (0.30, 0.46, 0.57, 0.38)[index % 4]
        offsets = (-0.30, 0.0) if index == 20 else (-0.16, 0.16)
        right_length = length
        if index == 22:
            length, waist, right_length = 0.67, 0.43, 0.37
        k.pairs.add(VGroup(chromosome(length, waist, center + RIGHT * offsets[0]),
                           chromosome(right_length, waist, center + RIGHT * offsets[1])))
        if labels:
            name = "XX or XY" if index == 22 else str(index + 1)
            k.labels.add(T(name, 28, TEXT).move_to(center + DOWN * 0.61))
    k.add(k.pairs, k.labels)
    k.extra = k.pairs[20][0].copy().move_to(pair_center(20) + RIGHT * 0.30).set_color(GOLD)
    return k


def chromosome_focus(index=20):
    at = pair_center(index) + DOWN * 0.28
    return RoundedRectangle(corner_radius=0.13, width=1.23, height=1.15,
                            stroke_color=GOLD, stroke_width=4).move_to(at)


def last_row_highlight():
    return RoundedRectangle(
        corner_radius=0.12, width=10.71, height=1.30,
        stroke_width=0, fill_color=GOLD, fill_opacity=0.26,
    ).move_to([-0.86, -1.925, 0]).set_z_index(-1)


def karyotype_scope():
    return scope_tag(size=28, color=TEXT).move_to([0, -3.12, 0])


def chromosome_total(tracker):
    return counter("{:.0f} total", tracker, at=[4.75, -3.12, 0], size=32)


def chromosome_header(text="Whole-chromosome scale"):
    return T(text, 34, TEAL).move_to([0, 3.25, 0])


def cell_shell(at=ORIGIN, width=4.0, height=4.8):
    return Ellipse(width=width, height=height, stroke_color=TEAL, stroke_width=4,
                   fill_color="#204452", fill_opacity=1).move_to(at).set_z_index(-2)


def nucleus(at=ORIGIN, width=2.65, height=3.15):
    return Ellipse(width=width, height=height, stroke_color=MARKER_BLUE, stroke_width=3,
                   fill_color=PLATE, fill_opacity=1).move_to(at)


def spread_chromosomes(pairs, center):
    """Position all 46 condensed chromosome copies in the nucleus before sorting."""
    bars = VGroup(*(bar for pair in pairs for bar in pair)).copy()
    start = 0
    for count, xr, yr, stagger in ((6, 0.39, 0.50, 0), (16, 0.82, 1.04, 0.5), (24, 1.28, 1.66, 0)):
        for i, bar in enumerate(bars[start:start + count]):
            angle = (i + stagger) * TAU / count
            bar.scale(0.53).rotate(angle + PI / 6).move_to(center + [xr * np.cos(angle), yr * np.sin(angle), 0])
        start += count
    return bars


class S09Karyotype(SpokenScene):
    def construct(self):
        f = pedigree(expanded=True)
        outlines = VGroup(*(
            DashedVMobject(tile[0].copy().set_fill(opacity=0), num_dashes=15)
            for tile in gene_hints().move_to([-5, 0.55, 0])
        ))
        prior = VGroup(f.plate, f.parents_line, f.child_line, f.dad, f.mom, f.partner, f.partner_line, f.lower_line,
                       f.grandchild, family_bracket(), outlines, T("Copies inferred", 28).move_to([-5, -0.29, 0]),
                       chromosome_header("Family scale"))
        self.add(prior, f.child)
        cell = cell_shell([0, -0.07, 0], width=8.9, height=5.8)
        core = nucleus([0, -0.07, 0], width=3.64, height=4.2)
        self.at("now zoom from")
        self.play(FadeOut(prior), ReplacementTransform(f.child, cell), run_time=1.72)
        self.at("a cell with a nucleus")
        self.play(GrowFromCenter(core), run_time=1.16)
        k = chromosome_set()
        sorted_bars = VGroup(*(bar for pair in k.pairs for bar in pair))
        chromosomes = spread_chromosomes(k.pairs, core.get_center())
        scope = scope_tag(size=28, color=TEXT)
        self.at("a karyotype sorts")
        self.play(LaggedStart(*(FadeIn(c, scale=0.63) for c in chromosomes), lag_ratio=0.03),
                  FadeIn(scope), run_time=1.48)
        self.at("into matched pairs")
        self.play(FadeOut(core), Transform(cell, k.plate), Transform(chromosomes, sorted_bars),
                  FadeOut(scope), run_time=2.3)
        self.remove(chromosomes, cell)
        self.add(k.plate, k.pairs)
        self.play(LaggedStart(*(FadeIn(label) for label in k.labels), lag_ratio=0.055), run_time=1.04)
        self.at("questions about whole chromosomes")
        count = chromosome_total(ValueTracker(46))
        header = chromosome_header()
        self.play(FadeIn(header), k.plate.animate.set_fill(ACTIVE_PLATE, 1), run_time=1.38)
        self.at("and large changes")
        self.play(FadeIn(count), FadeIn(karyotype_scope()), k.plate.animate.set_fill(PLATE, 1), run_time=1.38)
        self.at("matched partners make")
        focus = chromosome_focus()
        self.play(Create(focus), k.pairs[20].animate.set_color(GOLD), FadeIn(last_row_highlight()), run_time=1.7)
        self.finish()


class S10Limits(SpokenScene):
    def construct(self):
        k = chromosome_set()
        header = chromosome_header()
        focus = chromosome_focus()
        k.pairs[20].set_color(GOLD)
        band = last_row_highlight()
        tally = ValueTracker(46)
        readout = chromosome_total(tally)
        extra = always_redraw(lambda: k.extra.copy().scale(max(0.001, tally.get_value() - 46))
                              .set_opacity(tally.get_value() - 46))
        self.add(k.plate, band, k, focus, header, readout, karyotype_scope())
        trisomy = T("Trisomy 21", 32, GOLD, weight=BOLD).move_to([-4.65, -3.12, 0])
        self.at("an extra chromosome")
        self.add(extra)
        self.play(tally.animate.set_value(47), FadeOut(band), run_time=1.30)
        self.play(FadeIn(trisomy), run_time=0.9)
        self.at("a single gene")
        label = T("ABO gene", 34, TEXT).move_to([0.48, 3.23, 0])
        dot = Dot([-1.02, 3.23, 0], radius=0.22, color=TEAL)
        self.play(FadeOut(header), k.plate.animate.set_fill(DIM_PLATE, 1), run_time=0.68)
        self.play(GrowFromCenter(dot), run_time=0.62)
        self.at("such as the abo")
        self.play(FadeIn(label), run_time=0.57)
        self.at("far too small")
        self.play(dot.animate.scale(0.035).set_opacity(0), k.plate.animate.set_fill(PLATE, 1), run_time=1.65)
        self.remove(dot)
        limit = T("ABO gene not visible on a karyotype", 33, TEAL).move_to([0, 3.23, 0])
        self.play(swap(label, limit, 0.8), run_time=0.8)
        self.at("the picture can reveal")
        visible = T("Reveals whole-chromosome changes", 33, TEAL).move_to(limit)
        self.play(swap(limit, visible, 0.52))
        self.play(FadeIn(band), run_time=1.33)
        self.at("not every inherited detail")
        self.play(FadeOut(band), run_time=1.65)
        self.at("cannot identify a person's")
        abo_limit = T("ABO alleles cannot be identified here", 33, TEAL).move_to(visible)
        self.play(swap(visible, abo_limit, 1.35), run_time=1.35)
        self.finish()


def body_cell(x, width=3.65):
    at = np.array([x, 0.11, 0])
    shell = cell_shell(at, width=width)
    core = nucleus(at, width=2.63, height=3.44)
    dna = chromosome_set(labels=False).pairs.set_width(1.82).move_to(at + UP * 0.46)
    genes = VGroup(*(
        RoundedRectangle(width=0.43, height=0.28, corner_radius=0.1,
                         stroke_color=GREY, stroke_width=2, fill_color=BG, fill_opacity=1)
        .move_to(at + [(i % 3 - 1) * 0.59, -0.43 - (i // 3) * 0.48, 0])
        for i in range(6)
    ))
    return shell, core, dna, genes


def red_blood_cell(at):
    outer = Ellipse(width=3.67, height=2.92, stroke_color=R_RED, stroke_width=5,
                    fill_color=R_RED, fill_opacity=0.81).move_to(at)
    dimple = Ellipse(width=2.29, height=1.23, stroke_color=PINK, stroke_width=3,
                     fill_color="#7C343B", fill_opacity=1).move_to(at + UP * 0.1)
    return outer, dimple


def cell_name(name, x):
    return T(name, 32, TEXT).move_to([x, -2.83, 0])


class S11Cells(SpokenScene):
    def construct(self):
        k = chromosome_set()
        focus = chromosome_focus()
        k.pairs[20].set_color(GOLD)
        previous_text = T("ABO alleles cannot be identified here", 33, TEAL).move_to([0, 3.23, 0])
        count = chromosome_total(ValueTracker(47))
        trisomy = T("Trisomy 21", 32, GOLD, weight=BOLD).move_to([-4.65, -3.12, 0])
        scope = karyotype_scope()
        self.add(k.plate, k.pairs, k.labels, k.extra, focus, previous_text, count, trisomy, scope)
        skin, skin_core, skin_dna, skin_genes = body_cell(-4.3)
        muscle, muscle_core, muscle_dna, muscle_genes = body_cell(0, width=3.38)
        skin_dna.set_z_index(2)
        muscle_dna.set_z_index(2)
        self.at("nearly every body cell")
        self.play(FadeOut(VGroup(k.labels, focus, previous_text, count, trisomy, scope, k.extra)), run_time=0.38)
        self.play(ReplacementTransform(k.plate, skin),
                  ReplacementTransform(k.pairs, skin_dna), run_time=1.10)
        self.at("with a nucleus")
        self.play(FadeIn(skin_core), FadeIn(muscle), FadeIn(muscle_core), run_time=1.05)
        self.at("the same dna")
        self.play(TransformFromCopy(skin_dna, muscle_dna), run_time=1.22)
        genes_label = chromosome_header("Same DNA and genes")
        self.play(FadeIn(skin_genes), FadeIn(muscle_genes), FadeIn(genes_label), run_time=1.1)
        self.at("skin and muscle cells")
        self.play(FadeIn(cell_name("Skin cell", -4.3)), FadeIn(cell_name("Muscle cell", 0)), run_time=1)
        self.at("they use different")
        different = chromosome_header("Different genes in use")
        self.play(swap(genes_label, different, 0.85),
                  LaggedStart(*(skin_genes[i].animate.set_fill(TEAL, 1).set_stroke(TEAL, 3) for i in (0, 1, 4)),
                              lag_ratio=0.35),
                  LaggedStart(*(muscle_genes[i].animate.set_fill(TEAL, 1).set_stroke(TEAL, 3) for i in (1, 3, 5)),
                              lag_ratio=0.35), run_time=1.67)
        red, red_core, red_dna, red_genes = body_cell(4.3)
        self.at("mature red blood cells")
        self.play(FadeIn(VGroup(red, red_core, red_dna, red_genes), scale=0.72), run_time=1.26)
        self.at("lose their nuclei", lead=0)
        disc, dimple = red_blood_cell(red.get_center())
        self.play(FadeOut(VGroup(red_core, red_dna, red_genes)), ReplacementTransform(red, disc), run_time=1.28)
        self.at("leaving no chromosomes")
        self.play(FadeIn(dimple), FadeIn(cell_name("Red blood cell", 4.3)), FadeOut(different), run_time=1.16)
        self.finish()


def cross_grid():
    """Compute the four pairings from the same copies used in chapter one."""
    copies = "RW"
    return VGroup(*(
        VGroup(
            Square(side_length=1.44, stroke_color=GREY, stroke_width=3),
            allele_pair("".join(sorted(left + top)), size=0.57),
        ).move_to([(col - 0.5) * 1.49, (0.5 - row) * 1.49, 0])
        for row, left in enumerate(copies)
        for col, top in enumerate(copies)
    ))


def tool_panel(name, figure, x):
    body = panel(4.04, 5.15, [x, -0.12, 0], color=GREY)
    heading = fit_text(name, max_w=3.45, size=34, min_size=30, color=TEAL).move_to([x, 1.80, 0])
    return VGroup(body, heading, figure.move_to([x, -0.27, 0]))


def question_marker(x):
    return boxed_label("?", GOLD, size=40, box=(0.72, 0.72), pad=0.13,
                       fill_opacity=0.13).move_to([x, -3.25, 0])


class S12Close(SpokenScene):
    def construct(self):
        family = pedigree()
        cross = tool_panel("Cross", cross_grid(), -4.29)
        ped = tool_panel("Pedigree", family.scale(0.76), 0)
        chr_pairs = chromosome_set(labels=False).pairs.set_width(3.3)
        karyotype = tool_panel("Karyotype", chr_pairs, 4.29)
        cards = VGroup(cross, ped, karyotype)
        self.at("start with the question")
        question = question_card("What are you trying to find?", y=3.20, size=36).question.set_x(0)
        self.play(FadeIn(question), FadeIn(cross[0]), FadeIn(ped[0]), FadeIn(karyotype[0]), run_time=1.18)
        self.at("choose the view")
        connectors = VGroup(*(
            Line([x - 0.13, 0, 0], [x + 0.13, 0, 0], stroke_color=GREY, stroke_width=4)
            for x in (-2.145, 2.145)
        ))
        self.play(Create(connectors), FadeIn(VGroup(cross[2], ped[2], karyotype[2])), run_time=1.32)
        self.at("use a cross")
        active = question_marker(-4.29)
        self.play(FadeIn(cross[1]), FadeIn(active), cross[0].animate.set_stroke(GOLD, 4), run_time=1.03)
        self.at("possible allele combinations")
        self.play(LaggedStart(*(cell[0].animate.set_stroke(TEAL, 5).set_fill(TEAL, 0.19) for cell in cross[2]),
                              lag_ratio=0.33), run_time=1.65)
        self.at("a pedigree for family")
        self.play(active.animate.set_x(0), FadeIn(ped[1]), cross[0].animate.set_stroke(GREY, 2),
                  ped[0].animate.set_stroke(GOLD, 4), run_time=1.37)
        self.at("and a karyotype")
        self.play(active.animate.set_x(4.29), FadeIn(karyotype[1]), ped[0].animate.set_stroke(GREY, 2),
                  karyotype[0].animate.set_stroke(GOLD, 4), run_time=1.48)
        scale = caption("Match the tool to the scale of evidence", size=32, color=TEXT, y=-3.23).set_x(0)
        self.at("no view can answer")
        self.play(FadeOut(active), karyotype[0].animate.set_stroke(GREY, 2),
                  *(cell[0].animate.set_stroke(GREY, 3).set_fill(TEAL, 0) for cell in cross[2]),
                  run_time=1.65)
        self.at("match the tool")
        self.play(FadeIn(scale), FadeOut(question), *(card[0].animate.set_fill(DIM_PLATE, 1) for card in cards),
                  run_time=1.65)
        self.finish()


class S13End(EndCard):
    LINE = "Each genetic tool reveals a different scale."
