"""Meiosis and Variation, chapter one.

Color map: green and orange are chromosomes inherited from the two parents.
Blue outlines and fills are cells. Yellow marks pairing, connections, or the
separation in progress. The chromosomes are schematic rods throughout.
"""
from bp_parts import *


PARENT_A = GREEN
PARENT_B = ORANGE
CELL = BLUE
ACTION = YELLOW
LONG, SHORT = 2.64, 1.60
CELL_CENTER = np.array([0.0, -0.05, 0.0])
CELL_RADII = (4.20, 2.79)
DAUGHTER_RADII = (2.44, 2.49)
PRODUCT_RADII = (2.24, 1.24)
DAUGHTER_X = 3.12
PRODUCT_Y = 1.40
PREDICT = "WHAT SEPARATES NEXT?"
PREDICT_CELL_FILL = 0.14
PREDICT_ROD_FILL = 0.62


def pt(x, y):
    return np.array([x, y, 0.0])


def membrane(center, radii):
    rx, ry = radii
    return Ellipse(
        width=2 * rx, height=2 * ry, stroke_color=CELL, stroke_width=4,
        fill_color=CELL, fill_opacity=0.28,
    ).move_to(center)


def dividing_membrane(center, start, end, distance, fraction, vertical=False):
    """Outline the joined lobes up to contact, then follow the two daughter membranes."""
    rx, ry = interpolate(np.array(start), np.array(end), fraction)
    d = distance * fraction
    axis_radius = ry if vertical else rx
    direction = UP if vertical else RIGHT
    if d >= axis_radius:
        return VGroup(*(membrane(center + sign * d * direction, (rx, ry)) for sign in (-1, 1)))

    turn = np.arccos(-d / axis_radius)
    t = np.linspace(-turn, turn, 49)
    along = d + axis_radius * np.cos(t)
    across = (rx if vertical else ry) * np.sin(t)
    right = np.column_stack((along, across, np.zeros_like(t)))
    points = np.concatenate((right, -right[1:]))
    if vertical:
        points = points[:, [1, 0, 2]]
    outline = VMobject(stroke_color=CELL, stroke_width=4, fill_color=CELL, fill_opacity=0.28)
    return outline.set_points_as_corners(points + center)


def rod(color, length, center, width=0.35, angle=0):
    return RoundedRectangle(
        corner_radius=width / 2, width=width, height=length,
        stroke_color=color, stroke_width=3.5, fill_color=color, fill_opacity=0.83,
    ).rotate(angle).move_to(center)


def copied(color, length, center, width=0.30):
    sisters = VGroup(*(rod(color, length, center, width, angle) for angle in (0.43, -0.43)))
    connection = Dot(center, radius=0.104, color=ACTION)
    c = VGroup(sisters, connection)
    c.sisters, c.connection = sisters, connection
    return c


def cell(boundary, chroms):
    model = VGroup(boundary, chroms)
    model.boundary, model.chroms = boundary, chroms
    return model


def starting_cell(is_copied=False, paired=False):
    """Long green and orange above short orange and green."""
    x = 0.74 if paired else 1.13
    locations = (pt(-x, 0.91), pt(x, 0.91), pt(-x, -1.52), pt(x, -1.52))
    colors = (PARENT_A, PARENT_B, PARENT_B, PARENT_A)
    builder = copied if is_copied else rod
    chroms = VGroup(*(builder(color, length, center) for color, length, center in
                     zip(colors, (LONG, LONG, SHORT, SHORT), locations)))
    return cell(membrane(CELL_CENTER, CELL_RADII), chroms)


def pair_braces(model):
    return VGroup(*(Brace(model.chroms[i:i + 2], LEFT, buff=0.27, color=ACTION) for i in (0, 2)))


def diploid_marks(model):
    brace = Brace(model.chroms, LEFT, buff=0.38, color=ACTION)
    pairs = VGroup(*(focus_outline(model.chroms[i:i + 2], padding=0.15, opacity=0.24)
                     for i in (0, 2))).set_z_index(0.1)
    model.chroms.set_z_index(0.2)
    return VGroup(brace, heading("DIPLOID", ACTION), pairs)


def daughter_cells():
    result = VGroup()
    for x, colors in ((-DAUGHTER_X, (PARENT_A, PARENT_B)), (DAUGHTER_X, (PARENT_B, PARENT_A))):
        center = pt(x, CELL_CENTER[1])
        chroms = VGroup(copied(colors[0], 2.21, center + pt(-0.69, 0.08)),
                        copied(colors[1], 1.39, center + pt(0.77, -0.21)))
        result.add(cell(membrane(center, DAUGHTER_RADII), chroms))
    return result


def haploid_cell(center, colors, radii=PRODUCT_RADII, length_scale=1.0):
    chroms = VGroup(rod(colors[0], 1.58 * length_scale, center + LEFT * 0.69),
                    rod(colors[1], 1.00 * length_scale, center + RIGHT * 0.77))
    return cell(membrane(center, radii), chroms)


def four_cells():
    """Each column contains the two products of the daughter cell above it in the lineage."""
    return VGroup(*(haploid_cell(pt(x, CELL_CENTER[1] + sign * PRODUCT_Y), colors)
                    for x, colors in ((-DAUGHTER_X, (PARENT_A, PARENT_B)),
                                      (DAUGHTER_X, (PARENT_B, PARENT_A)))
                    for sign in (1, -1)))


def heading(text, color=TEXT, size=35):
    return T(text, size, color, weight=BOLD).move_to(pt(0, 3.32))


def question():
    card = question_card(PREDICT, y=-3.26, color=ACTION, size=35).move_to(pt(0, -3.26))
    backing = boxed_label(PREDICT, color=ACTION, size=35, pad=0.22, fill_opacity=0.24).box
    backing.move_to(card)
    return VGroup(backing, card)


def predict_cells():
    daughters = daughter_cells()
    for d in daughters:
        d.boundary.set_fill(opacity=PREDICT_CELL_FILL)
        for c in d.chroms:
            c.sisters.set_fill(opacity=PREDICT_ROD_FILL)
    return daughters


def connection_rings(cells):
    return VGroup(*(Circle(radius=0.41, stroke_color=ACTION, stroke_width=5,
                            fill_color=ACTION, fill_opacity=0.34).move_to(c.connection)
                    for daughter in cells for c in daughter.chroms))


def focus_outline(mob, padding=0.16, opacity=0.25):
    return SurroundingRectangle(mob, color=ACTION, buff=padding, corner_radius=0.18,
                                stroke_width=3.2, fill_color=ACTION, fill_opacity=opacity)


def emphasize(mob, color, run_time=1.5, scale_factor=1.035):
    """A brief highlight on the specific structure being discussed."""
    return Indicate(mob, color=color, scale_factor=scale_factor, run_time=run_time)


class S01Hook(SpokenScene, TitleCard):
    TITLE = "Homologs First, Sister Chromatids Second"
    LESSON = "Meiosis and Variation"

    def construct(self):
        model = starting_cell()
        brackets = pair_braces(model)
        self.add(model)
        hook = question_card("Half the sets. Keep every type?", size=32, y=-3.28, color=ACTION)
        hook.move_to(pt(0, -3.28))
        self.at("How can a cell")
        self.play(Create(brackets[0]), FadeIn(hook), run_time=1.1)
        self.at("without losing any")
        self.play(Create(brackets[1]), run_time=1.15)
        self.at("Watch this cell")
        title = fit_text(self.TITLE, size=37, min_size=32, max_w=11.8, font=TITLE_FONT)
        title.move_to(pt(0, 3.29))
        self.play(FadeOut(hook), FadeIn(title), run_time=0.65)
        self.at("a large pair")
        long_focus = focus_outline(model.chroms[:2])
        short_focus = focus_outline(model.chroms[2:])
        self.bring_to_front(model.chroms)
        long_focus.set_z_index(-0.1)
        short_focus.set_z_index(-0.1)
        self.play(FadeIn(long_focus), run_time=0.64)
        self.at("and a small pair")
        self.play(FadeOut(long_focus), FadeIn(short_focus), run_time=0.82)
        self.at("Green chromosomes came")
        green_label = T("From one\nparent", 31, PARENT_A, line_spacing=0.8).move_to(pt(-5.52, 0))
        self.play(FadeOut(short_focus), FadeIn(green_label),
                  *(model.chroms[i].animate.set_fill(opacity=0.30).set_stroke(opacity=0.54) for i in (1, 2)),
                  run_time=1.15)
        self.at("Orange chromosomes came")
        orange_label = T("Other\nparent", 31, PARENT_B, line_spacing=0.8).move_to(pt(5.45, 0))
        self.play(FadeOut(green_label), FadeIn(orange_label),
                  *(model.chroms[i].animate.set_fill(opacity=0.30).set_stroke(opacity=0.54) for i in (0, 3)),
                  *(model.chroms[i].animate.set_fill(opacity=0.83).set_stroke(opacity=1) for i in (1, 2)),
                  run_time=1.20)
        self.at("Every pair carries")
        self.play(FadeOut(orange_label), FadeOut(title),
                  *(model.chroms[i].animate.set_fill(opacity=0.83).set_stroke(opacity=1) for i in (0, 3)),
                  brackets[0].animate.set_color(TEXT), brackets[1].animate.set_color(TEXT), run_time=1.10)
        self.finish()


class S02Homologs(SpokenScene):
    def construct(self):
        model = starting_cell()
        brackets = pair_braces(model).set_color(TEXT)
        self.add(model, brackets)
        focus = VGroup(rod(PARENT_A, 4.93, pt(-1.97, -0.02), width=0.91),
                       rod(PARENT_B, 4.93, pt(1.97, -0.02), width=0.91))
        self.at("The partners in")
        self.play(Transform(model.chroms[0], focus[0]), Transform(model.chroms[1], focus[1]),
                  FadeOut(model.boundary), FadeOut(model.chroms[2]), FadeOut(model.chroms[3]), FadeOut(brackets),
                  run_time=1.65)
        title = heading("Homologous chromosomes", size=36)
        self.at("homologous chromosomes")
        self.play(FadeIn(title), run_time=0.55)

        bands = VGroup()
        guides = VGroup()
        strips = VGroup()
        for y in (1.33, 0.22, -1.12):
            bands.add(VGroup(*(RoundedRectangle(
                width=0.88, height=0.22, corner_radius=0.05, stroke_width=0,
                fill_opacity=1, fill_color=TEXT,
            ).move_to(pt(x, y)) for x in (-1.97, 1.97))))
            guides.add(DashedLine(pt(-1.47, y), pt(1.47, y), dash_length=0.12,
                                  stroke_width=3, color=BLUE))
            strips.add(RoundedRectangle(width=3.10, height=0.43, corner_radius=0.09,
                                        stroke_width=0, fill_color=BLUE, fill_opacity=0.34).move_to(pt(0, y)))
        self.at("They carry genes")
        self.play(LaggedStart(*(AnimationGroup(*(GrowFromCenter(mark) for mark in b), FadeIn(strip), Create(g))
                                for b, strip, g in zip(bands, strips, guides)),
                              lag_ratio=0.50), run_time=2.18)
        self.at("but their alleles")
        alleles = VGroup(T("A", 54, PARENT_A, weight=BOLD).move_to(pt(-3.26, 0.22)),
                         T("a", 54, PARENT_B, weight=BOLD).move_to(pt(3.26, 0.22)))
        self.play(LaggedStart(*(FadeIn(a) for a in alleles), lag_ratio=0.45),
                  FadeOut(VGroup(strips[0], strips[2], guides[0], guides[2])),
                  strips[1].animate.set_fill(ACTION, opacity=0.40), run_time=1.35)
        self.at("An allele is")
        version = caption("Allele = version of a gene", size=33, y=-3.12).move_to(pt(0, -3.12))
        variants = VGroup(*(
            boxed_label(letter, color=color, size=54, box=(1.24, 1.20), pad=0.18, fill_opacity=0.36).box
            .move_to(label).set_z_index(-0.1)
            for letter, color, label in zip(("A", "a"), (PARENT_A, PARENT_B), alleles)
        ))
        self.play(FadeIn(version), *(FadeIn(mark, scale=0.78) for mark in variants),
                  guides[1].animate.set_color(ACTION), run_time=1.15)
        self.at("Matching does not")
        self.play(FadeOut(VGroup(version, strips[1], guides[1], variants)),
                  *(bands[i].animate.set_opacity(0.25) for i in (0, 2)), run_time=1.0)
        self.at("carry different instructions")
        backgrounds = VGroup(*(
            RoundedRectangle(width=2.65, height=5.22, corner_radius=0.24, stroke_width=0,
                             fill_color=color, fill_opacity=0.25).move_to(pt(sign * 2.53, -0.02))
            for sign, color in ((-1, PARENT_A), (1, PARENT_B))
        )).set_z_index(-1)
        self.play(LaggedStart(*(FadeIn(panel) for panel in backgrounds), lag_ratio=0.62), run_time=1.85)
        self.at("The starting cell", lead=0.55)
        orig = starting_cell()
        self.play(FadeOut(VGroup(title, bands, alleles, backgrounds)), run_time=0.32)
        self.play(Transform(model.chroms[0], orig.chroms[0]), Transform(model.chroms[1], orig.chroms[1]),
                  FadeIn(orig.boundary), FadeIn(orig.chroms[2]), FadeIn(orig.chroms[3]), run_time=0.91)
        self.remove(model.chroms[0], model.chroms[1], orig.boundary, orig.chroms[2], orig.chroms[3])
        self.add(orig)
        self.at("cell is diploid", lead=0)
        marks = diploid_marks(orig)
        self.play(Create(marks[0]), FadeIn(marks[1]), run_time=1.15)
        self.at("has both members")
        self.play(LaggedStart(*(FadeIn(pair) for pair in marks[2]), lag_ratio=0.65), run_time=1.6)
        self.finish()


class S03Copy(SpokenScene):
    def construct(self):
        model = starting_cell()
        marks = diploid_marks(model)
        self.add(model, marks)
        targets = starting_cell(is_copied=True)
        targets.chroms.set_z_index(0.2)
        for c in targets.chroms:
            c.connection.set_z_index(0.3)
        copy_factor = ValueTracker(1)
        chromosome_count = ValueTracker(len(model.chroms))
        self.at("Before meiosis")
        self.play(FadeOut(marks), run_time=0.75)
        self.at("each chromosome copies")
        new_rods = VGroup(*(r.copy() for r in model.chroms))
        self.add(new_rods)
        copy_order = (0, 2, 1, 3)
        self.play(LaggedStart(*(
            AnimationGroup(new_rods[i].animate.shift(RIGHT * 0.33),
                           model.chroms[i].animate.shift(LEFT * 0.14),
                           Flash(model.chroms[i].get_center(), color=ACTION, line_length=0.12,
                                 flash_radius=0.29, num_lines=6, time_width=0.7))
            for i in copy_order), lag_ratio=0.38),
            copy_factor.animate.set_value(2), run_time=2.78)
        self.at("Each rod becomes", lead=0.30)
        self.play(LaggedStart(*(
            AnimationGroup(Transform(old, dest.sisters[0]), Transform(new, dest.sisters[1]),
                           FadeIn(dest.connection, scale=0.65))
            for old, new, dest in zip(model.chroms, new_rods, targets.chroms)
        ), lag_ratio=0.24), run_time=2.48)
        model.remove(model.chroms)
        self.remove(new_rods, *(c.connection for c in targets.chroms))
        self.add(targets.chroms)

        self.at("The DNA amount")
        dna = counter("DNA doubled  ·  {:.0f}×", copy_factor, at=pt(0, 3.29), size=30, color=ACTION, mono=False)
        count = counter("Chromosomes unchanged  ·  {:.0f}", chromosome_count, at=pt(0, -3.33),
                        size=29, mono=False)
        second_copies = [c.sisters[1] for c in targets.chroms]
        self.play(FadeIn(dna), *(r.animate.set_stroke(ACTION, width=9) for r in second_copies),
                  run_time=1.08)
        self.at("but the chromosome count")
        all_marks = VGroup(*(focus_outline(c, padding=0.11, opacity=0.24) for c in targets.chroms))
        all_marks.set_z_index(0.1)
        self.play(FadeIn(count), FadeIn(all_marks),
                  *(r.animate.set_stroke(r.get_fill_color(), width=3.5) for r in second_copies), run_time=1.25)
        self.at("An X shape")
        example = targets.chroms[0]
        single = all_marks[0]
        one_x = heading("One X = one chromosome", ACTION, 32)
        dna.clear_updaters()
        count.clear_updaters()
        self.play(swap(dna, one_x, run_time=0.95), FadeOut(all_marks[1:]), FadeOut(count), run_time=1.05)
        self.at("not a homologous")
        two = Brace(targets.chroms[:2], UP, color=ACTION, buff=0.11)
        pair_label = heading("Homologous pair = 2 chromosomes", ACTION, 32)
        self.play(swap(one_x, pair_label, run_time=0.85), FadeOut(single), FadeIn(two), run_time=0.85)
        self.at("Count join -sister")
        recount = VGroup(*(focus_outline(c, padding=0.11, opacity=0.24) for c in targets.chroms))
        recount.set_z_index(0.1)
        self.play(swap(pair_label, one_x, run_time=0.85), FadeOut(two), run_time=0.85)
        self.play(LaggedStart(*(FadeIn(m) for m in recount), lag_ratio=0.52),
                  run_time=1.50)
        self.at("their connection separates", lead=0.38)
        self.play(FadeOut(one_x), FadeOut(recount),
                  emphasize(example.connection, ACTION, 1.12, 1.75), run_time=1.15)
        self.finish()


class S04FirstDivision(SpokenScene):
    def construct(self):
        model = starting_cell(is_copied=True)
        first_alignment = starting_cell(is_copied=True, paired=True)
        # Relax the alignment as the partners come together, leaving a gap between the two Xs.
        self.add(model)
        self.at("Now the homologous")
        self.play(Transform(model.chroms, first_alignment.chroms), run_time=2.15)
        title = heading("First division")
        arrows = VGroup(*(Arrow(pt(sign * 1.54, -0.32), pt(sign * 3.69, -0.32),
                                buff=0, color=ACTION, stroke_width=5) for sign in (-1, 1)))
        self.at("In the first division")
        self.play(FadeIn(title), *(GrowArrow(a) for a in arrows), run_time=1.05)

        progress = ValueTracker(0)
        skin = always_redraw(lambda: dividing_membrane(CELL_CENTER, CELL_RADII, DAUGHTER_RADII,
                                                       DAUGHTER_X, progress.get_value()))
        self.remove(model.boundary)
        self.add(skin)
        self.bring_to_front(model.chroms)
        daughters = daughter_cells()
        left = (model.chroms[0], model.chroms[2])
        right = (model.chroms[1], model.chroms[3])
        self.at("each homolog moves")
        self.play(FadeOut(arrows), *(c.animate.shift(LEFT * 0.58) for c in left),
                  *(c.animate.shift(RIGHT * 0.58) for c in right),
                  progress.animate.set_value(0.32), run_time=2.85)
        self.at("The green long")
        first_stop = [c.copy().shift(RIGHT * 0.20) for c in daughters[0].chroms]
        self.play(*(Transform(c, t) for c, t in zip(left, first_stop)),
                  progress.animate.set_value(0.65), run_time=3.18)
        self.at("The other homologs", lead=0.38)
        self.play(*(Transform(c, t) for c, t in zip(right, daughters[1].chroms)),
                  *(Transform(c, t) for c, t in zip(left, daughters[0].chroms)),
                  progress.animate.set_value(1), FadeOut(title), run_time=3.03)
        self.remove(skin, model.chroms)
        self.add(daughters)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        daughters = daughter_cells()
        self.add(daughters)
        self.at("Each new cell")
        self.play(daughters[0].boundary.animate.set_fill(opacity=0.52), run_time=0.76)
        self.at("a member of every")
        self.play(daughters[0].boundary.animate.set_fill(opacity=0.28),
                  daughters[1].boundary.animate.set_fill(opacity=0.52), run_time=1.1)
        self.at("still made of joined")
        self.play(daughters[1].boundary.animate.set_fill(opacity=0.28),
                  *(emphasize(c.connection, ACTION, 1.65, 2.3) for d in daughters for c in d.chroms),
                  run_time=1.65)
        self.at("What must separate")
        self.play(FadeIn(question()), run_time=1.0)
        self.at("Follow the yellow")
        rings = connection_rings(daughters)
        self.play(LaggedStart(*(GrowFromCenter(r) for r in rings), lag_ratio=0.36), run_time=2.0)
        self.at("in each X shape", lead=-0.62)
        self.play(*(d.boundary.animate.set_fill(opacity=PREDICT_CELL_FILL) for d in daughters),
                  *(c.sisters.animate.set_fill(opacity=PREDICT_ROD_FILL) for d in daughters for c in d.chroms),
                  run_time=1.36, rate_func=linear)
        self.finish()


class S06Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        daughters = predict_cells()
        self.add(daughters, connection_rings(daughters), question())
        self.wait(4.5)


class S07SecondDivision(SpokenScene):
    def construct(self):
        daughters = predict_cells()
        rings = connection_rings(daughters)
        card = question()
        self.add(daughters, rings, card)
        self.at("The sister chromatids")
        title = heading("Second division")
        finished = four_cells()
        paths = [(sister, finished[2 * i + k].chroms[j])
                 for i, d in enumerate(daughters) for j, c in enumerate(d.chroms)
                 for k, sister in enumerate(reversed(c.sisters))]
        connections = VGroup(*(c.connection for d in daughters for c in d.chroms))
        offsets = (pt(-0.27, 0.50), pt(0.27, -0.39))
        self.play(FadeOut(card), *(d.boundary.animate.set_fill(opacity=0.28) for d in daughters),
                  run_time=0.27, rate_func=linear)
        self.play(FadeOut(rings), FadeIn(title), FadeOut(connections), *(
            Transform(s, t.copy().stretch_to_fit_height(s.height + 0.10).move_to(s.get_center() + offsets[i % 2]))
            for i, (s, t) in enumerate(paths)
        ), run_time=2.28)

        self.at("No DNA copying")
        no_copy = caption("No DNA copied between divisions", size=31, y=-3.26).move_to(pt(0, -3.26))
        self.play(FadeIn(no_copy), run_time=0.68)
        self.at("happens between the divisions")
        self.play(LaggedStart(*(
            emphasize(s, s.get_fill_color(), 0.8, 1.12) for s, _ in paths
        ), lag_ratio=0.19), run_time=1.55)

        progress = ValueTracker(0)
        skins = VGroup(*(always_redraw(lambda x=x: dividing_membrane(
            pt(x, CELL_CENTER[1]), DAUGHTER_RADII, PRODUCT_RADII, PRODUCT_Y, progress.get_value(), vertical=True
        )) for x in (-DAUGHTER_X, DAUGHTER_X)))
        self.remove(*(d.boundary for d in daughters))
        self.add(skins)
        self.bring_to_front(*(s for s, _ in paths))
        self.at("Each cell divides")
        self.play(FadeOut(no_copy), *(Transform(s, t) for s, t in paths),
                  progress.animate.set_value(1), run_time=3.24)
        self.remove(skins, *(s for s, _ in paths))
        self.add(finished)
        self.at("The finished cells")
        result = product_caption()
        self.play(FadeIn(result), FadeOut(title), run_time=0.69)
        self.at("a single chromosome")
        highlights = [VGroup(*(focus_outline(c.chroms[j], padding=0.22, opacity=0.35)
                               for c in finished)) for j in (0, 1)]
        self.play(FadeIn(highlights[0]), run_time=0.73)
        self.at("from every original")
        self.play(FadeOut(highlights[0]), FadeIn(highlights[1]), run_time=0.78)
        self.at("original pair", lead=-0.10)
        self.play(FadeOut(highlights[1]), run_time=0.66)
        self.finish()


def product_caption():
    return caption("One chromosome from each pair", size=31, y=-3.25).move_to(pt(0, -3.25))


def egg_schematic():
    return VGroup(membrane(pt(-3.62, -0.03), (1.8, 2.0)),
                  *(membrane(pt(-0.92, y), (0.31, 0.31)) for y in (0.88, 0, -0.88)))


def spore_schematic():
    center = pt(3.35, -0.03)
    shell = membrane(center, (1.52, 1.78)).rotate(-0.42)
    wall = Ellipse(width=2.70, height=3.17, color=CELL, stroke_width=2.6).rotate(-0.42).move_to(center)
    return VGroup(shell, wall)


class S08Haploid(SpokenScene):
    def construct(self):
        model = four_cells()
        for c in model:
            c.chroms.set_z_index(0.2)
        self.add(model)
        old = product_caption()
        self.add(old)
        self.at("These cells are haploid")
        title = heading("HAPLOID", ACTION)
        self.play(FadeIn(title), *(c.boundary.animate.set_fill(opacity=0.45) for c in model), run_time=0.82)
        self.at("a single chromosome set")
        sets = VGroup(*(focus_outline(c.chroms, padding=0.15, opacity=0.18) for c in model))
        self.play(FadeIn(sets), *(c.boundary.animate.set_fill(opacity=0.28) for c in model), run_time=1.32)
        self.at("the simple animal model")
        animal_scope = scope_tag("Simple animal model", size=29, color=TEXT)
        self.play(swap(old, animal_scope, run_time=0.82), FadeOut(sets), run_time=0.82)
        self.at("the completed divisions")
        self.play(LaggedStart(*(emphasize(c.boundary, ACTION, 1.2, 1) for c in model), lag_ratio=0.55),
                  run_time=3.1)
        self.at("Human egg formation", lead=0.35)
        egg = egg_schematic()
        egg_title = T("Uneven egg formation", 32, TEXT).move_to(pt(-3.20, -2.55))
        egg_tag = scope_tag("SCHEMATIC", size=28, color=TEXT).move_to(pt(-3.20, -3.19))
        self.play(FadeOut(title), FadeOut(animal_scope), *(FadeOut(c.chroms) for c in model), run_time=0.42)
        self.play(*(Transform(c.boundary, t, path_arc=0.25) for c, t in zip(model, egg)), run_time=1.24)
        self.play(FadeIn(egg_title), FadeIn(egg_tag), run_time=0.43)
        self.at("plants make spores", lead=0.30)
        spore = spore_schematic()
        spore_title = T("Plant spore", 32, TEXT).move_to(pt(3.35, -2.55))
        spore_tag = scope_tag("SCHEMATIC", size=28, color=TEXT).move_to(pt(3.35, -3.19))
        self.play(FadeIn(spore[0], scale=0.78), Create(spore[1]), run_time=1.18)
        self.play(FadeIn(spore_title), FadeIn(spore_tag), run_time=0.60)
        self.at("Those refinements")
        self.play(FadeOut(VGroup(egg_title, egg_tag, spore_title, spore_tag)), run_time=0.45)
        back = four_cells()
        self.play(FadeOut(spore), *(Transform(c.boundary, t.boundary, path_arc=-0.25)
                                    for c, t in zip(model, back)), run_time=1.35)
        self.play(*(FadeIn(c.chroms) for c in back), run_time=0.95)
        self.remove(*(c.boundary for c in model), *(c.chroms for c in back))
        self.add(back)
        self.finish()


def rule_stage(center, mode):
    """Two rows of the same cell and chromosome model, reduced to one pair."""
    x, y, _ = center
    outer = (1.88, 0.99)
    inner = (0.87, 0.99)
    if mode == "pair":
        return cell(membrane(center, outer),
                    VGroup(copied(PARENT_A, 1.36, pt(x - 0.51, y)),
                           copied(PARENT_B, 1.36, pt(x + 0.51, y))))
    if mode == "joined":
        return cell(membrane(center, outer), VGroup(copied(PARENT_A, 1.58, center)))
    positions = (pt(x - 1.01, y), pt(x + 1.01, y))
    boundaries = VGroup(*(membrane(p, inner) for p in positions))
    if mode == "homologs":
        return cell(boundaries, VGroup(*(copied(c, 1.36, p)
                    for c, p in zip((PARENT_A, PARENT_B), positions))))
    return cell(boundaries, VGroup(*(rod(PARENT_A, 1.58, p) for p in positions)))


def rule_label(text, stage):
    return place_label(T(text, 31, TEXT), stage, dirs=(DOWN,), buff=0.26)


class S09Rule(SpokenScene):
    def construct(self):
        model = four_cells()
        self.add(model)
        y1, y2 = 1.68, -1.18
        paired = rule_stage(pt(-3.19, y1), "pair")
        joined = rule_stage(pt(-3.19, y2), "joined")
        homologs = rule_stage(pt(3.19, y1), "homologs")
        sisters = rule_stage(pt(3.19, y2), "copies")
        paired_lab = rule_label("Paired homologs", paired)
        joined_lab = rule_label("Joined sisters", joined)
        separated_lab = rule_label("Separated homologs", homologs)
        copies_lab = rule_label("Separated copies", sisters)
        arrows = [Arrow(pt(-0.90, y), pt(0.90, y), buff=0, color=ACTION, stroke_width=6) for y in (y1, y2)]
        self.at("Meiosis separates homologous")
        self.play(FadeOut(model), run_time=0.42)
        self.play(FadeIn(paired, scale=0.85), run_time=0.91)
        self.at("pairs first")
        self.play(FadeIn(paired_lab), run_time=0.58)
        self.at("then sister chromatids")
        self.play(FadeIn(joined, scale=0.85), run_time=0.82)
        self.play(FadeIn(joined_lab), run_time=0.55)

        self.at("The first division")
        traveling = paired.chroms.copy().set_z_index(1)
        self.add(traveling)
        self.play(GrowArrow(arrows[0]), run_time=0.48)
        self.at("division separates homologous")
        self.play(Transform(traveling, homologs.chroms), FadeIn(homologs.boundary), run_time=1.98)
        self.remove(traveling)
        self.add(homologs.chroms.set_z_index(1))
        self.at("halves the chromosome sets")
        self.play(FadeIn(separated_lab), LaggedStart(*(
            emphasize(b, ACTION, 1.15, 1) for b in homologs.boundary
        ), lag_ratio=0.55), run_time=1.45)

        self.at("The second separates")
        self.play(arrows[0].animate.set_color(CELL), GrowArrow(arrows[1]), run_time=0.92)
        self.at("sister chromatids of")
        rods = VGroup(*(r.copy() for r in joined.chroms[0].sisters)).set_z_index(1)
        self.add(rods)
        self.play(Transform(rods, sisters.chroms), FadeIn(sisters.boundary), run_time=2.30)
        self.remove(rods)
        self.add(sisters.chroms.set_z_index(1))
        self.play(FadeIn(copies_lab), run_time=0.62)

        self.at("This is not mitosis")
        left_label = heading("Meiosis I", TEXT, 34).move_to(pt(-3.36, 2.83))
        mit_label = heading("Mitosis", TEXT, 34).move_to(pt(3.30, 2.83))
        unpaired = cell(membrane(pt(3.21, 0.10), (2.47, 2.03)),
                        VGroup(copied(PARENT_A, 1.91, pt(2.22, 0.12)),
                               copied(PARENT_B, 1.91, pt(4.20, 0.12))))
        self.play(FadeOut(VGroup(paired_lab, joined, joined_lab, homologs, separated_lab, sisters, copies_lab, *arrows)),
                  run_time=0.40)
        self.play(paired.animate.move_to(pt(-3.36, 0.10)).scale(1.22), run_time=0.64)
        self.play(FadeIn(unpaired), FadeIn(left_label), FadeIn(mit_label), run_time=0.76)
        self.at("mitosis never separates", lead=0.27)
        left_result = rule_stage(pt(-3.36, 0.10), "homologs")
        mit_result = VGroup(*(cell(membrane(pt(3.21, y), (2.26, 0.92)),
                                   VGroup(rod(PARENT_A, 1.31, pt(2.52, y)),
                                          rod(PARENT_B, 1.31, pt(3.90, y))))
                              for y in (1.13, -1.04)))
        mit_rods = VGroup(*(r for c in unpaired.chroms for r in c.sisters)).set_z_index(1)
        dest_rods = VGroup(*(mit_result[k].chroms[j] for j in (0, 1) for k in (0, 1)))
        self.play(Transform(mit_rods, dest_rods), FadeOut(unpaired.boundary),
                  FadeOut(VGroup(*(c.connection for c in unpaired.chroms))),
                  *(FadeIn(c.boundary) for c in mit_result), Transform(paired, left_result),
                  run_time=1.40)
        self.at("never separates homologous", lead=-2.52)
        self.play(FadeOut(VGroup(mit_rods, mit_label, *(c.boundary for c in mit_result))), run_time=0.48)
        self.finish()


def generation_loop():
    y = -0.25
    left, right = pt(4.03, y), pt(5.83, y)
    a = CurvedArrow(left + UP * 0.42, right + UP * 0.42, angle=-0.83, color=ACTION, stroke_width=4)
    b = CurvedArrow(right + DOWN * 0.42, left + DOWN * 0.42, angle=-0.83, color=ACTION, stroke_width=4)
    labels = VGroup(T("4", 33, TEXT).move_to(left), T("2", 33, TEXT).move_to(right))
    title = T("Same number", 29, TEXT).move_to(pt(4.93, 1.42))
    return VGroup(a, b, labels, title)


class S10Close(SpokenScene):
    def construct(self):
        x = DAUGHTER_X
        radii = (2.21, 1.96)
        egg = haploid_cell(pt(-x, CELL_CENTER[1]), (PARENT_A, PARENT_B), radii=radii, length_scale=1.30)
        sperm = haploid_cell(pt(x, CELL_CENTER[1]), (PARENT_B, PARENT_A), radii=radii, length_scale=1.30)
        names = VGroup(place_label(T("Egg", 32, TEXT), egg, dirs=(DOWN,), buff=0.27),
                       place_label(T("Sperm", 32, TEXT), sperm, dirs=(DOWN,), buff=0.27))
        self.add(egg, sperm, names)
        self.at("later join", lead=0)
        self.play(FadeOut(names), run_time=0.36)
        progress = ValueTracker(1)
        skin = always_redraw(lambda: dividing_membrane(CELL_CENTER, CELL_RADII, radii, x, progress.get_value()))
        self.remove(egg.boundary, sperm.boundary)
        self.add(skin)
        rods = VGroup(egg.chroms[0], sperm.chroms[0], egg.chroms[1], sperm.chroms[1])
        self.bring_to_front(*rods)
        joined = starting_cell()
        self.play(progress.animate.set_value(0), *(
            Transform(s, t, path_arc=turn) for s, t, turn in zip(rods, joined.chroms, (-0.28, 0.28, 0.26, -0.26))
        ), run_time=1.72)
        self.remove(skin, *rods)
        self.add(joined)
        self.at("restore a diploid", lead=0.08)
        main_label = heading("DIPLOID RESTORED", ACTION, 33)
        self.play(FadeIn(main_label), run_time=0.85)

        self.at("keeps chromosome number", lead=0.38)
        cycle = generation_loop()
        self.play(joined.animate.shift(LEFT * 1.35), main_label.animate.shift(LEFT * 1.35),
                  FadeIn(cycle[2]), run_time=0.70)
        self.play(LaggedStart(Create(cycle[0]), Create(cycle[1]), lag_ratio=0.55),
                  FadeIn(cycle[3]), run_time=1.25)
        self.at("The products can")
        result = four_cells()
        final_frame = joined.copy().scale(0.55).move_to(pt(0, -0.05))
        for i, c in enumerate(result):
            c.scale(0.75).move_to(pt((-1 if i < 2 else 1) * 4.39, (1 if i % 2 == 0 else -1) * 1.32))
        self.play(FadeOut(VGroup(main_label, *cycle)), Transform(joined, final_frame), run_time=0.65)
        self.play(LaggedStart(*(FadeIn(c, shift=LEFT * np.sign(c.get_x()) * 0.55) for c in result),
                              lag_ratio=0.48), run_time=2.35)
        self.at("The next film asks")
        q = question_card("What remixes alleles?", size=35, y=-3.20, color=ACTION).move_to(pt(0, -3.20))
        full_products = four_cells()
        self.play(FadeOut(joined), FadeIn(q), *(Transform(c, t) for c, t in zip(result, full_products)),
                  run_time=1.72)
        self.at("carry different allele")
        allele_tags = VGroup(*(T("A" if i < 2 else "a", 37, c.chroms[0].get_color(), weight=BOLD)
                               .next_to(c.chroms[0], LEFT, buff=0.31) for i, c in enumerate(result)))
        self.play(LaggedStart(*(FadeIn(tag) for tag in allele_tags), lag_ratio=0.46), run_time=1.85)
        self.finish()


class S11End(EndCard):
    LINE = "Meiosis separates homologous pairs first, then sister chromatids."
