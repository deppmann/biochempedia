"""How Rocks Put Fossils in Order.

Color map: grey rock, gold fossils, red volcanic ash and starting atoms,
blue inherited information, green anatomy, teal development, white time,
branches and product atoms.
"""
from bp_parts import *


ROCK = ("#4B5666", "#697583", "#525D6B")
GRAIN = "#A1AAB7"
FOSSIL = GOLD
ASH = RED
CLIFF_X = -1.85
CLIFF_W = 8.2
BED_H = 1.8
BED_Y = (-1.6, 0.2, 2.0)
QUESTION = "Which fossil is older after the rocks move?"
QUESTION_STYLE = {"size": 36, "y": -3.39, "left": -6.22}
FOCUS = "#8493A4"
TILT = 10 * DEGREES
FLIP = 148 * DEGREES
SEPARATION = RIGHT * 1.85
FAULT_OFFSET = UP * 0.14


def pt(x, y):
    return np.array([x, y, 0.0])


def bed(width, height, kind, x, y, phase=0):
    """Three repeatable textures make the beds recognizable after rotation."""
    slab = Rectangle(width=width, height=height, stroke_color=GRAIN,
                     stroke_width=1.4, stroke_opacity=0.65,
                     fill_color=ROCK[kind], fill_opacity=1).move_to(pt(x, y))
    marks = VGroup()
    columns = max(2, round(width / 0.52))
    for i, dx in enumerate(np.linspace(-width / 2 + 0.22, width / 2 - 0.22, columns)):
        for row, dy in enumerate((-0.33, 0.0, 0.33)):
            p = pt(x + dx, y + height * (dy + 0.035 * np.sin(i * 2 + row + phase)))
            if kind == 1:
                motif = Dot(p, radius=0.018 + 0.008 * ((i + row) % 3), color=GRAIN)
            else:
                d = pt(0.13 if kind == 0 else 0.10, 0.033 if kind == 0 else -0.045)
                motif = Line(p - d, p + d, color=GRAIN, stroke_width=1.35)
            marks.add(motif.set_opacity(0.4))
    return VGroup(slab.set_z_index(-2), marks.set_z_index(-1))


def shell(width=1.25):
    rim = Ellipse(width=1.3, height=0.92, color=FOSSIL,
                  stroke_width=3, fill_color=FOSSIL, fill_opacity=0.28)
    spiral = ParametricFunction(
        lambda t: pt(0.57 * (1 - t / 12) * np.cos(t),
                     0.40 * (1 - t / 12) * np.sin(t)),
        t_range=[0, 10, 0.08], color=FOSSIL, stroke_width=3,
    )
    return VGroup(rim, spiral).scale_to_fit_width(width)


def whale(kind, width):
    """A schematic silhouette. Separate limb strokes show relative reduction."""
    body = VMobject(stroke_color=FOSSIL, stroke_width=3.5,
                    fill_color=FOSSIL, fill_opacity=0.38)
    outline = {
        "legs": [
            ((-1.80, 0.19), (-1.29, 0.26), (-0.98, 0.11)),
            ((-0.37, 0.54), (0.39, 0.45), (0.76, 0.27)),
            ((0.99, 0.45), (1.24, 0.39), (1.33, 0.14)),
            ((1.44, 0.05), (1.69, 0.02), (1.67, -0.13)),
            ((1.55, -0.26), (1.10, -0.20), (0.85, -0.22)),
            ((0.19, -0.44), (-0.56, -0.36), (-1.02, -0.13)),
            ((-1.35, -0.19), (-1.74, -0.06), (-2.03, 0.16)),
        ],
        "small": [
            ((-1.94, 0.36), (-1.58, 0.37), (-1.41, 0.17)),
            ((-0.96, 0.02), (-0.19, 0.63), (0.65, 0.46)),
            ((1.08, 0.41), (1.39, 0.21), (1.68, 0.12)),
            ((1.90, 0.11), (1.94, -0.04), (1.76, -0.14)),
            ((1.51, -0.27), (1.25, -0.30), (0.98, -0.34)),
            ((0.37, -0.50), (-0.71, -0.40), (-1.43, -0.04)),
            ((-1.58, -0.18), (-1.89, -0.27), (-2.03, -0.21)),
            ((-1.99, -0.08), (-1.93, 0.05), (-1.84, 0.08)),
            ((-1.96, 0.13), (-2.00, 0.23), (-2.03, 0.34)),
        ],
        "open": [
            ((-1.97, 0.27), (-1.72, 0.32), (-1.52, 0.11)),
            ((-1.14, 0.13), (-1.02, 0.31), (-0.88, 0.34)),
            ((-0.88, 0.53), (-0.74, 0.61), (-0.71, 0.42)),
            ((-0.12, 0.69), (0.94, 0.63), (1.49, 0.42)),
            ((1.99, 0.35), (1.99, 0.03), (1.76, -0.18)),
            ((1.48, -0.41), (0.78, -0.55), (0.15, -0.44)),
            ((-0.68, -0.38), (-1.24, -0.19), (-1.52, -0.04)),
            ((-1.72, -0.26), (-1.96, -0.28), (-2.03, -0.23)),
            ((-2.02, -0.09), (-1.92, 0.01), (-1.87, 0.04)),
            ((-1.97, 0.08), (-2.03, 0.16), (-2.03, 0.26)),
        ],
    }
    body.start_new_path(pt(-2.03, {"legs": 0.16, "small": 0.34, "open": 0.26}[kind]))
    for cubic in outline[kind]:
        body.add_cubic_bezier_curve_to(*(pt(*p) for p in cubic))
    body.close_path()
    limbs = {
        "legs": (((-0.58, -0.17), (-0.72, -0.55), (-0.66, -0.86), (-0.38, -0.87)),
                 ((0.56, -0.17), (0.48, -0.57), (0.61, -0.86), (0.88, -0.87))),
        "small": (((-0.76, -0.27), (-0.82, -0.49), (-0.66, -0.55)),
                  ((0.53, -0.21), (0.25, -0.54), (0.10, -0.59))),
        "open": (((0.59, -0.27), (0.29, -0.59), (0.00, -0.65)),),
    }
    strokes = VGroup()
    for points in limbs[kind]:
        limb = VMobject(stroke_color=FOSSIL, stroke_width=5)
        strokes.add(limb.set_points_as_corners([pt(*p) for p in points]))
    return VGroup(body, strokes).scale_to_fit_width(width)


def cliff():
    """Return the beds and fossils separately for burial, dating and faulting."""
    rocks = VGroup(*(bed(CLIFF_W, BED_H, i, CLIFF_X, y) for i, y in enumerate(BED_Y)))
    fossils = VGroup(whale("legs", 2.62).move_to(pt(-3.78, BED_Y[1])),
                     whale("open", 2.62).move_to(pt(0.20, BED_Y[2])))
    return rocks, fossils


def cliff_world():
    return VGroup(*cliff())


def fault_blocks(moved=False):
    _, fossils = cliff()
    blocks = VGroup()
    for i in range(2):
        x = CLIFF_X + CLIFF_W * (2 * i - 1) / 4
        beds = VGroup(*(bed(CLIFF_W / 2, BED_H, j, x, y, phase=i)
                        for j, y in enumerate(BED_Y)))
        blocks.add(VGroup(beds, fossils[i]))
    if moved:
        blocks[0].rotate(TILT).shift(UP * 0.13)
        blocks[1].rotate(TILT + FLIP).shift(SEPARATION + FAULT_OFFSET)
    return blocks


def focus(slab, color=FOCUS):
    """Raise the bed's fill while leaving its edges and texture fixed."""
    return slab[0].animate(rate_func=there_and_back_with_pause).set_fill(color)


def age_arrow():
    x = 2.87
    arrow = Arrow(pt(x, -2.25), pt(x, 2.62), buff=0, color=TEXT,
                  stroke_width=5, tip_length=0.24)
    older = place_label(T("older", 30, FOSSIL), pt(x, -2.18), dirs=(RIGHT,), buff=0.26)
    younger = place_label(T("younger", 30), pt(x, 2.54), dirs=(RIGHT,), buff=0.26)
    return arrow, older, younger


def ash_band(y, x=CLIFF_X, width=CLIFF_W):
    return Rectangle(width=width, height=0.19, stroke_color=ASH, stroke_width=2.5,
                     fill_color=ASH, fill_opacity=0.77).move_to(pt(x, y))


def evidence_lanes():
    return VGroup(*[
        Rectangle(width=3.14, height=0.47, stroke_color=color, stroke_width=2.3,
                  fill_color=color, fill_opacity=0.58).move_to(pt(4.73, y))
        for y, color in ((0.9, GREEN), (0.0, BLUE), (-0.9, TEAL))
    ])


def record_pages():
    """The same large folio for the record and its missing pages."""
    colors = ("#4B5666", "#424D5C", "#4B5666")
    pages = VGroup(*[
        RoundedRectangle(width=3.42, height=5.35, corner_radius=0.12,
                         stroke_color=GRAIN, stroke_width=2.3,
                         fill_color=color, fill_opacity=1).move_to(pt(x, 0.05))
        for x, color in zip((-3.63, 0, 3.63), colors)
    ])
    sheets = VGroup(*[
        RoundedRectangle(width=11.12, height=height, corner_radius=0.16,
                         stroke_color=GREY, stroke_width=2,
                         fill_color="#303947", fill_opacity=1).move_to(pt(0, y))
        for y, height in ((-0.36, 6.23), (-0.20, 5.90))
    ]).set_z_index(-3)
    return sheets, pages


def book_fossils():
    return VGroup(*[
        whale(kind, 2.86).move_to(pt(x, 0.75))
        for x, kind in ((-3.63, "legs"), (0, "small"), (3.63, "open"))
    ])


def matching_cliffs():
    panels = TwoPanel("Local cliff", "Dated rocks elsewhere", colors=(GREY, ASH),
                      top=3.02, bottom=-2.77, gap=0.56, size=30)
    stacks, shells = VGroup(), VGroup()
    for i, side in enumerate(("left", "right")):
        x = panels.area(side)[0][0]
        stack = VGroup(*(bed(5.45, 1.30, j, x, -1.72 + j * 1.30, phase=i)
                         for j in range(3)))
        stacks.add(panels.put(stack, side))
        shells.add(shell(1.58).move_to(stack[1]))
    ash = ash_band(stacks[1][2].get_y() + 0.34, stacks[1].get_x(), stacks[1].width)
    dash = DashedLine(shells[0].get_right() + RIGHT * 0.13,
                      shells[1].get_left() + LEFT * 0.13,
                      color=FOSSIL, stroke_width=4.5, dash_length=0.12)
    return panels, stacks, shells, ash, dash


def whale_tree():
    """The three fossils end different branches of a schematic tree."""
    trunk = Line(pt(-2.87, -2.8), pt(-2.87, 2.19), color=TEXT, stroke_width=5)
    branches, fossils = VGroup(), VGroup()
    for idx, (kind, y) in enumerate((("legs", -1.86), ("small", 0.15), ("open", 2.08))):
        x = -1.22 + idx * 0.26
        branch = VMobject(stroke_color=TEXT, stroke_width=4.5)
        branch.start_new_path(pt(-2.87, y - 0.59))
        branch.add_cubic_bezier_curve_to(pt(-2.1, y - 0.59), pt(-2.18, y), pt(x, y))
        fossil = whale(kind, 3.22)
        fossil.next_to(pt(x, y), RIGHT, buff=0.19)
        branches.add(branch)
        fossils.add(fossil)
    arrow = Arrow(pt(-3.47, -2.80), pt(-3.47, 2.85), buff=0, color=TEXT,
                  stroke_width=4.5, tip_length=0.24)
    return trunk, branches, fossils, arrow


def whale_beds():
    return VGroup(*[
        bed(3.98, 1.44, idx, x, y)
        for idx, (x, y) in enumerate(((0.59, -1.86), (0.85, 0.15), (1.11, 2.08)))
    ])


def limits():
    tilted = VGroup(*(bed(1.38, 0.28, i, 0, (i - 1) * 0.28) for i in range(3)))
    tilted.rotate(23 * DEGREES).move_to(pt(-5.4, 1.77))
    bracket = VGroup(*[
        VMobject(stroke_color=ASH, stroke_width=10).set_points_as_corners(
            [pt(-6.03, y), pt(-4.78, y), pt(-4.78, y + d)])
        for y, d in ((0.43, -0.18), (-0.43, 0.18))
    ])
    missing = DashedVMobject(RoundedRectangle(width=1.22, height=1.45, corner_radius=0.08,
                                             color=GREY, stroke_width=3),
                             num_dashes=14).move_to(pt(-5.4, -1.77))
    fragment = Polygon(pt(-5.98, -2.45), pt(-5.98, -1.08), pt(-5.35, -1.08),
                       pt(-5.52, -1.57), pt(-5.23, -1.75), pt(-5.54, -2.06),
                       pt(-5.31, -2.45), stroke_width=0, fill_color=GREY, fill_opacity=0.68)
    return VGroup(tilted, bracket, VGroup(missing, fragment))


class S00Hook(SpokenScene):
    def construct(self):
        rocks, fossils = cliff()
        self.add(rocks[0])
        self.at("how can a")
        self.play(FadeIn(rocks[1], shift=UP * 0.47), run_time=0.65)
        self.at("a whale with legs", lead=0.11)
        self.play(FadeIn(fossils[0], scale=0.88), run_time=0.85)
        self.at("older than a")
        self.play(FadeIn(rocks[2], shift=UP * 0.35), run_time=0.57)
        self.at("built for open water", lead=0.55)
        self.play(FadeIn(fossils[1], scale=0.88), run_time=1.20)
        self.at("imagine a cliff")
        water = Rectangle(width=8.2, height=0.88, stroke_width=0,
                          fill_color=BLUE, fill_opacity=0.35).move_to(pt(-1.85, -2.96))
        self.play(GrowFromEdge(water, LEFT), run_time=1.32)
        waves = VGroup(*[
            ArcBetweenPoints(pt(x, -2.96), pt(x + 1.35, -2.96),
                             angle=-0.38, color=BLUE, stroke_width=3.6)
            for x in np.arange(-6.05, 1.2, 1.43)
        ])
        self.play(LaggedStart(*(Create(wave) for wave in waves), lag_ratio=0.18),
                  run_time=1.28)
        self.at("read its layers")
        self.play(LaggedStart(*(focus(layer) for layer in rocks), lag_ratio=0.52),
                  FadeOut(waves), FadeOut(water), run_time=2.23)
        self.finish()


class S01Title(TitleCard):
    TITLE = "How Rocks Put Fossils in Order"
    LESSON = "Evidence for Evolution"

    def construct(self):
        world = cliff_world()
        self.add(world)
        veil = Rectangle(width=14.23, height=8, stroke_width=0, fill_color=BG,
                         fill_opacity=0.94)
        lesson = T(self.LESSON.upper(), 25, TEXT)
        title = fit_text(self.TITLE, max_w=12.0, size=52, min_size=36, font=TITLE_FONT)
        rule = Line(LEFT * 1.25, RIGHT * 1.25, color=FOSSIL, stroke_width=4)
        titles = VGroup(lesson, title, rule).arrange(DOWN, buff=0.32)
        self.play(FadeIn(veil), run_time=0.30)
        self.play(FadeIn(titles), run_time=0.27)
        self.wait(1.05)
        self.play(FadeOut(titles), run_time=0.18)
        self.play(FadeOut(veil), run_time=0.20)


class S02Fossil(SpokenScene):
    def construct(self):
        rocks, fossils = cliff()
        self.add(rocks, fossils)
        self.at("a fossil is")
        closeup = whale("legs", 7.42).move_to(pt(-0.35, 0.16))
        self.play(FadeOut(rocks), FadeOut(fossils[1]),
                  Transform(fossils[0], closeup), run_time=0.95)
        self.at("preserved evidence", lead=0.04)
        self.play(Indicate(fossils[0][1], color=FOSSIL, scale_factor=1.035),
                  run_time=1.27)
        self.at("such as a bone")
        example = shell(3.0).move_to(pt(3.70, 0.52))
        self.play(fossils[0].animate.scale(0.72).move_to(pt(-2.85, 0.36)), run_time=0.70)
        self.play(DrawBorderThenFill(example), run_time=1.47)
        self.at("watch sediment bury")
        _, burials = cliff()
        self.play(FadeOut(example), Transform(fossils[0], burials[0]), run_time=0.52)
        self.add(rocks[0])
        self.bring_to_front(fossils[0])
        self.play(GrowFromEdge(rocks[1], LEFT), run_time=1.80)
        self.at("then bury another")
        self.play(FadeIn(fossils[1]), run_time=0.50)
        self.play(GrowFromEdge(rocks[2], LEFT), run_time=1.53)
        self.bring_to_front(fossils[1])
        self.at("the lower layer")
        self.play(Indicate(rocks[1][0], color=TEXT, scale_factor=1),
                  run_time=1.30)
        self.at("the layer above")
        self.play(Indicate(rocks[2][0], color=TEXT, scale_factor=1),
                  FadeIn(scope_tag(size=28, color=TEXT)), run_time=1.16)
        self.finish()


class S03Relative(SpokenScene):
    def construct(self):
        rocks, fossils = cliff()
        schematic = scope_tag(size=28, color=TEXT)
        self.add(rocks, fossils, schematic)
        arrow, older, younger = age_arrow()
        self.at("that order is")
        self.play(GrowArrow(arrow), run_time=1.05)
        name = boxed_label("relative dating", FOSSIL, size=32).move_to(pt(4.58, 0.35))
        self.at("relative dating", lead=0.0)
        self.play(FadeIn(name), run_time=0.83)
        self.at("it tells which")
        self.play(focus(rocks[0]), FadeIn(older, shift=DOWN * 0.22), run_time=1.63)
        self.at("without giving an age")
        self.play(FadeOut(name), run_time=0.73)
        self.at("in an undisturbed")
        # Keep the slabs in their original group so they stay behind the fossils.
        self.play(LaggedStart(*(focus(r) for r in rocks), group=rocks, lag_ratio=0.65),
                  run_time=2.90)
        self.at("the time arrow")
        self.play(focus(rocks[2]), FadeIn(younger, shift=UP * 0.25), run_time=2.21)
        self.play(FadeOut(schematic), run_time=0.3)
        self.finish()


class S04Record(SpokenScene):
    def construct(self):
        rocks, cliff_fossils = cliff()
        arrow = VGroup(*age_arrow())
        sheets, pages = record_pages()
        fossils = book_fossils()
        fossils[0].set_z_index(1)
        self.add(rocks, cliff_fossils, arrow)
        slabs = VGroup(*(layer[0] for layer in rocks))
        marks = VGroup(*(layer[1] for layer in rocks))
        self.at("the fossil record")
        self.play(FadeOut(arrow), FadeOut(marks), ReplacementTransform(slabs, pages[0]),
                  ReplacementTransform(cliff_fossils[0], fossils[0]),
                  FadeOut(cliff_fossils[1]), run_time=1.55)
        self.play(FadeIn(sheets, shift=RIGHT * 0.5), run_time=1.1)
        self.at("arranged by age")
        self.play(LaggedStart(*(FadeIn(page, shift=RIGHT * 0.42) for page in pages[1:]),
                              lag_ratio=0.38), run_time=1.85)
        self.at("kinds of life appearing")
        first_shell = shell(1.20).move_to(pt(-3.63, -1.26))
        next_shell = shell(1.05).move_to(pt(0, -1.26))
        self.play(DrawBorderThenFill(first_shell), run_time=1.2)
        self.at("changing")
        self.play(LaggedStart(FadeIn(fossils[1]), FadeIn(next_shell), FadeIn(fossils[2]),
                              lag_ratio=0.38), run_time=1.05)
        self.at("often going extinct")
        branch = VMobject(stroke_color=TEXT, stroke_width=3.5).set_z_index(1)
        branch.set_points_as_corners([pt(-2.88, -1.26), pt(-1.35, -1.26), pt(-0.65, -1.26)])
        self.play(Create(branch), run_time=1.15)
        self.play(FadeOut(next_shell, scale=0.93), run_time=0.85)
        self.at("one cliff holds")
        self.play(Indicate(pages[0], color=GRAIN, scale_factor=1),
                  pages[1:].animate.set_opacity(0.60),
                  *(fossil[0].animate.fade(0.40) for fossil in fossils[1:]),
                  *(fossil[1].animate.set_stroke(opacity=0.60) for fossil in fossils[1:]),
                  run_time=1.95)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        left, right = fault_blocks()
        q = question_card(QUESTION, **QUESTION_STYLE)
        mark = T("?", 90, FOSSIL, weight=BOLD).move_to(pt(5.52, 0.55))
        self.add(left, right)
        self.at("the cliff tilts", lead=0.47)
        origin = VGroup(left, right).get_center()
        self.play(Rotate(left, TILT, about_point=origin),
                  Rotate(right, TILT, about_point=origin), run_time=1.14)
        self.at("one block turns")
        moved_left, moved_right = fault_blocks(moved=True)
        self.play(left.animate.move_to(moved_left), right.animate.move_to(moved_right),
                  run_time=0.70)
        self.play(Rotate(right, FLIP), run_time=1.75)
        self.at("which fossil is older")
        self.play(FadeIn(mark, scale=0.92), FadeIn(q), run_time=1.08)
        self.at("follow the matching layers")
        for index, seconds in enumerate((1.18, 1.29, 1.51)):
            shade = interpolate_color(ManimColor(ROCK[index]), ManimColor(BG), 0.37)
            self.play(*(
                block[0][index][0].animate(rate_func=there_and_back_with_pause)
                .set_fill(shade).set_stroke(color=TEXT, width=4, opacity=0.90)
                for block in (left, right)
            ), run_time=seconds)
        self.finish()


class S06Pause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_STYLE
    SECONDS = 4.5

    def backdrop(self):
        mark = T("?", 90, FOSSIL, weight=BOLD).move_to(pt(5.52, 0.55))
        return VGroup(fault_blocks(moved=True), mark)

    def construct(self):
        self.add(self.backdrop(), question_card(self.QUESTION, **self.CARD))
        self.wait(self.SECONDS)


class S07Reveal(SpokenScene):
    def construct(self):
        left, right = fault_blocks(moved=True)
        q = question_card(QUESTION, **QUESTION_STYLE)
        mark = T("?", 90, FOSSIL, weight=BOLD).move_to(pt(5.52, 0.55))
        self.add(left, right, q, mark)
        self.at("tilting changes the angle")
        matching_slabs = (left[0][0][0], right[0][0][0])
        self.play(FadeOut(q), FadeOut(mark),
                  *(slab.animate.set_fill(FOCUS) for slab in matching_slabs),
                  run_time=0.56, rate_func=linear)
        guides = VGroup()
        for i in (0, 2):
            for block in (left, right):
                points = block[0][i][0].get_vertices()
                guides.add(Line(points[0], points[1], color=TEXT, stroke_width=5.5))
        self.play(LaggedStart(*(Create(line) for line in guides), lag_ratio=0.24),
                  *(slab.animate.set_fill(ROCK[0]) for slab in matching_slabs), run_time=2.53)
        self.at("folding flipping or faults")
        self.play(FadeOut(guides), run_time=0.50)
        self.at("move old rock above")
        self.play(AnimationGroup(focus(right[0][0]), focus(left[0][0]),
                                 lag_ratio=0.33), run_time=2.28)
        self.at("geologists reconstruct", lead=0.6)
        self.play(Rotate(right, -TILT - FLIP), Rotate(left, -TILT), run_time=1.64)
        self.play(right.animate.shift(-SEPARATION - FAULT_OFFSET),
                  left.animate.shift(DOWN * 0.13), run_time=0.76)
        self.remove(left, right)
        rocks, fossils = cliff()
        self.add(rocks, fossils)
        arrow, older, younger = age_arrow()
        self.at("the lower means")
        self.play(GrowArrow(arrow), run_time=0.64)
        lanes = evidence_lanes().stretch_to_fit_width(1.72).move_to(pt(5.34, 0.0))
        self.play(FadeIn(older), FadeIn(younger), focus(rocks[0]),
                  LaggedStart(*(GrowFromEdge(line, LEFT) for line in lanes), lag_ratio=0.16),
                  run_time=0.99)
        self.finish()


class S08Dating(SpokenScene):
    def construct(self):
        rocks, fossils = cliff()
        arrow = VGroup(*age_arrow())
        lanes = evidence_lanes().stretch_to_fit_width(1.72).move_to(pt(5.34, 0.0))
        self.add(rocks, fossils, arrow, lanes)
        self.at("relative order is")
        self.play(focus(rocks[0]), focus(rocks[2]), run_time=1.45)
        self.play(FadeOut(arrow), FadeOut(lanes), FadeOut(fossils[1]), run_time=0.75)
        self.at("radioactive dating", lead=0.48)
        self.play(GrowFromEdge(ash_band(-0.70), LEFT), run_time=1.86)
        self.at("to certain minerals")
        frame = RoundedRectangle(width=3.62, height=0.92, corner_radius=0.12,
                                 stroke_color=TEXT, stroke_width=2.4).move_to(pt(4.56, 0.0))
        center = frame.get_center()
        span = 3.40
        x0, y = center[0] - span / 2, center[1]
        time = ValueTracker(0)

        def amount_bar():
            remaining = span * 2 ** (-time.get_value())
            start_fill = Rectangle(width=remaining, height=0.69, stroke_width=0,
                                   fill_color=ASH, fill_opacity=1).move_to(pt(x0 + remaining / 2, y))
            product = span - remaining
            end_fill = Rectangle(width=max(0.001, product), height=0.69, stroke_width=0,
                                 fill_color=TEXT, fill_opacity=1).move_to(pt(x0 + remaining + product / 2, y))
            return VGroup(start_fill, end_fill)

        fill = always_redraw(amount_bar)
        self.play(Create(frame), run_time=0.82)
        self.play(FadeIn(fill), run_time=0.56)
        self.at("starting atoms change")
        start = place_label(T("starting atoms", 30, ASH), frame, dirs=(UP,), buff=0.27)
        self.play(FadeIn(start), time.animate.set_value(0.32), run_time=1.30, rate_func=linear)
        self.at("product atoms")
        product = place_label(T("product atoms", 30), frame, dirs=(DOWN,), buff=0.28)
        self.play(FadeIn(product), time.animate.set_value(1.10), run_time=2.55, rate_func=linear)
        self.at("measured amounts")
        self.play(time.animate.set_value(1.55), run_time=1.28, rate_func=linear)
        age = T("age in years", 32).move_to(pt(4.56, 2.08))
        self.at("when the mineral")
        self.play(FadeIn(age, run_time=0.60),
                  Indicate(frame, color=WHITE, scale_factor=1, run_time=1.17))
        self.finish()


class S09Bracket(SpokenScene):
    def construct(self):
        rocks, fossils = cliff()
        lower, upper = ash_band(-0.70), ash_band(1.10)
        self.add(rocks, fossils[0], lower)
        self.at("watch two volcanic")
        self.play(FadeIn(upper, shift=DOWN * 0.72), run_time=1.48)
        self.at("close around one")
        self.play(focus(rocks[1]), Indicate(fossils[0], color=FOSSIL, scale_factor=1.05),
                  run_time=2.0)
        self.at("the lower ash")
        older = boxed_label("older date", ASH, size=30).move_to(pt(5.08, -0.72))
        self.play(lower.animate(rate_func=there_and_back).stretch_to_fit_height(0.38),
                  focus(rocks[0]), run_time=0.90)
        self.play(FadeIn(older), run_time=0.90)
        self.at("the upper ash")
        younger = boxed_label("younger date", ASH, size=30).move_to(pt(5.08, 1.12))
        self.play(upper.animate(rate_func=there_and_back).stretch_to_fit_height(0.38),
                  focus(rocks[2]), run_time=0.90)
        self.play(FadeIn(younger), run_time=0.90)
        self.at("their dates bracket")
        arms = VGroup(*[
            VMobject(stroke_color=ASH, stroke_width=5).set_points_as_corners(
                [pt(2.44, y), pt(3.22, y), pt(3.22, y + dy)])
            for y, dy in ((-0.70, 0.32), (1.10, -0.32))
        ])
        self.play(FadeIn(arms[0], shift=UP * 0.45), FadeIn(arms[1], shift=DOWN * 0.45),
                  run_time=1.53)
        self.at("neither gives its")
        self.play(focus(rocks[1]), Indicate(arms, color=ASH, scale_factor=1.04),
                  run_time=1.44)
        self.finish()


class S10Match(SpokenScene):
    def construct(self):
        panels, stacks, shells, ash, dash = matching_cliffs()
        self.at("more often no")
        self.add(panels.left_frame, stacks[0])
        self.play(FadeIn(panels.left_head), DrawBorderThenFill(shells[0]), run_time=1.12)
        self.at("no volcanic layer", lead=0)
        self.play(LaggedStart(*(focus(r) for r in stacks[0]), lag_ratio=0.44), run_time=2.03)
        self.at("scientists can match")
        self.play(FadeIn(panels.right_frame), FadeIn(stacks[1], shift=LEFT * 0.31),
                  run_time=1.35)
        self.play(DrawBorderThenFill(shells[1]), run_time=0.82)
        self.at("dated rocks elsewhere", lead=0.0)
        self.play(GrowFromEdge(ash, LEFT), FadeIn(panels.right_head), run_time=1.13)
        self.at("index fossils help")
        self.play(Create(dash), focus(stacks[0][1]), focus(stacks[1][1]), run_time=1.84)
        self.at("known span of time")
        self.play(Indicate(shells[0], color=FOSSIL, scale_factor=1.09),
                  Indicate(shells[1], color=FOSSIL, scale_factor=1.09),
                  focus(stacks[0][1]), focus(stacks[1][1]), run_time=1.65)
        self.finish()


class S11Gaps(SpokenScene):
    def construct(self):
        panels, stacks, shells, ash, dash = matching_cliffs()
        sheets, pages = record_pages()
        self.add(panels, stacks, shells, ash, dash)
        slabs = [VGroup(*(layer[0] for layer in stack)) for stack in stacks]
        marks = VGroup(*(layer[1] for stack in stacks for layer in stack))
        self.at("the cliff is")
        self.play(FadeOut(panels), FadeOut(shells), FadeOut(ash), FadeOut(dash),
                  FadeOut(marks), ReplacementTransform(slabs[0], pages[0]),
                  ReplacementTransform(slabs[1], pages[2]), run_time=1.75)
        self.play(FadeIn(sheets), FadeIn(pages[1]), run_time=0.85)
        self.bring_to_front(*pages)
        self.at("most remains rot")
        remains = VGroup(shell(1.48).move_to(pt(-3.62, 0.63)),
                         whale("small", 2.70).move_to(pt(0, 0.53)),
                         shell(1.57).move_to(pt(3.62, -1.18)))
        self.play(FadeIn(remains), run_time=0.46)
        self.play(FadeOut(remains[0], scale=0.72),
                  pages[0].animate.set_fill("#343E4C"), run_time=0.94)
        self.at("are eaten")
        self.play(FadeOut(remains[1], shift=UP * 0.40),
                  pages[1].animate.set_fill("#2D3542"), run_time=1.0)
        self.at("never get buried")
        self.play(pages[1].animate.set_fill(BG, opacity=1).set_stroke(opacity=0.35),
                  run_time=1.27)
        self.at("water and sediment")
        forest = VGroup(*[
            VGroup(Line(pt(x, -1.55), pt(x, 0.38 + h), color=GREEN, stroke_width=6),
                   Polygon(pt(x - 0.46, -0.27), pt(x, 0.96 + h), pt(x + 0.46, -0.27),
                           stroke_color=GREEN, stroke_width=2.6, fill_color=GREEN, fill_opacity=0.45))
            for x, h in ((-4.55, 0.15), (-3.66, 0.43), (-2.74, 0.0))
        ])
        water = Rectangle(width=3.04, height=2.23, stroke_color=BLUE, stroke_width=2,
                          fill_color=BLUE, fill_opacity=0.63).move_to(pt(3.63, 0.73))
        sediment = bed(3.04, 1.57, 1, 3.63, -1.12).set_z_index(1)
        sediment[0].set_fill("#8793A0")
        remains[2].set_z_index(2)
        self.play(FadeIn(forest), GrowFromEdge(water, LEFT), run_time=1.22)
        self.play(GrowFromEdge(sediment, LEFT), run_time=2.49, rate_func=linear)
        self.at("book with many missing")
        self.play(FadeOut(forest), FadeOut(water), FadeOut(sediment),
                  pages[0].animate.set_fill(BG, opacity=1).set_stroke(opacity=0.37),
                  pages[1].animate.shift(DOWN * 0.28), run_time=1.57)
        self.finish()


class S12Sequence(SpokenScene):
    def construct(self):
        trunk, branches, fossils, arrow = whale_tree()
        beds = whale_beds()
        sheets, pages = record_pages()
        for i in (0, 1):
            pages[i].set_fill(BG, opacity=1).set_stroke(opacity=0.36)
        pages[1].shift(DOWN * 0.28)
        last_shell = shell(1.57).move_to(pt(3.62, -1.18))
        self.add(sheets, pages, last_shell)
        self.at("even with gaps")
        self.play(FadeOut(sheets), FadeOut(pages[0]), FadeOut(pages[1]), FadeOut(last_shell),
                  GrowArrow(arrow), Create(trunk), run_time=1.20)
        self.at("ordered sequence")
        self.play(FadeOut(pages[2], shift=LEFT * 0.18),
                  LaggedStart(*(GrowFromEdge(layer, LEFT) for layer in beds), lag_ratio=0.30),
                  LaggedStart(*(Create(b) for b in branches), lag_ratio=0.47), run_time=2.65)
        self.at("older whale fossils")
        self.play(focus(beds[0]), FadeIn(fossils[0], shift=UP * 0.60), run_time=1.36)
        self.at("legs and feet")
        self.play(focus(beds[0]), Indicate(fossils[0][1], color=YELLOW, scale_factor=1.065), run_time=1.54)
        self.at("later forms have")
        self.play(focus(beds[1]), FadeIn(fossils[1], shift=UP * 0.60), run_time=1.03)
        self.at("smaller hind limbs", lead=0.05)
        self.play(focus(beds[1]), Indicate(fossils[1][1][0], color=YELLOW, scale_factor=1.10), run_time=1.31)
        self.at("the sequence shows")
        self.play(focus(beds[2]), FadeIn(fossils[2], shift=UP * 0.60), run_time=1.34)
        self.at("one named fossil")
        self.play(LaggedStart(*(
            AnimationGroup(Indicate(branch, color=WHITE, scale_factor=1), focus(bed))
            for branch, bed in zip(branches, beds)
        ), lag_ratio=0.52), run_time=2.95)
        self.finish()


class S13Rule(SpokenScene):
    def construct(self):
        trunk, branches, fossils, arrow = whale_tree()
        icons = limits()
        beds = whale_beds()
        self.add(beds, trunk, branches, fossils, arrow)
        self.at("one line of evidence")
        self.play(focus(beds[0]), Indicate(branches[0], color=FOSSIL, scale_factor=1), run_time=2.21)
        self.at("rocks may be disturbed")
        self.play(FadeIn(icons[0], shift=UP * 0.16), run_time=1.09)
        self.at("dates may only bracket")
        self.play(Create(icons[1]), focus(beds[1]), run_time=1.12)
        self.at("fossils may be missing")
        self.play(Create(icons[2][0]), FadeIn(icons[2][1]), run_time=1.71)
        lanes = evidence_lanes()
        dna = lanes[1]
        self.at("a different method")
        self.play(GrowFromEdge(dna, RIGHT), run_time=1.23)
        chip_dna = place_label(T("DNA", 32, BLUE), dna, dirs=(UP,), buff=0.25)
        self.at("check the same history", lead=0.08)
        self.play(FadeIn(chip_dna), run_time=0.76)
        self.at("independent evidence that agrees")
        self.play(Indicate(dna, color=BLUE, scale_factor=1),
                  LaggedStart(*(focus(bed) for bed in beds), lag_ratio=0.4), run_time=2.66)
        self.at("common descent")
        self.play(focus(beds[2]), Indicate(trunk, color=WHITE, scale_factor=1), FadeOut(chip_dna),
                  run_time=1.10)
        self.finish()


class S14Handoff(SpokenScene):
    def construct(self):
        trunk, branches, fossils, arrow = whale_tree()
        icons = limits()
        lanes = evidence_lanes()
        beds = whale_beds()
        self.add(beds, trunk, branches, fossils, arrow, icons, lanes[1])
        self.at("this film built")
        rocks, _ = cliff()
        rocks.stretch_to_fit_width(2.58).move_to(pt(-5.10, 0.20))
        self.play(FadeOut(icons), FadeIn(rocks), run_time=0.60)
        self.play(rocks.animate.stretch_to_fit_width(1.23).move_to(pt(-5.10, 0.20)),
                  run_time=1.95)
        self.at("bodies and inherited")
        self.play(LaggedStart(GrowFromEdge(lanes[0], LEFT),
                              GrowFromEdge(lanes[2], LEFT), lag_ratio=0.46),
                  run_time=2.03)
        self.at("the same branching")
        self.play(LaggedStart(*(focus(bed) for bed in beds), lag_ratio=0.38), run_time=1.85)
        self.finish()


class S15End(EndCard):
    LINE = "Independent evidence that agrees strengthens an explanation of common descent."
