"""Nitrogen for Life, chapter one. All farm and close-up views are schematic."""
from bp_parts import *


# Color map from the earlier film: grey gas, gold clasp, green usable nitrogen,
# blue soil water, orange sugar and bacterial food. Foliage keeps its own green.
SOIL = "#8A684B"
SOIL_DARK = "#493927"
WATER = "#58A6C7"
LEAF = "#83C167"
ORANGE = "#F29E4C"
N2 = GREY
USABLE = GREEN
SKY = "#293A4B"
GROUND = "#5D493A"
ROOT = "#CB9F73"
BACTERIA = "#C9A1CB"
NODULE = "#E1B78B"
LEAF_DARK = "#386C43"
SOY_X, CORN_X, FIELD_Y = -3.25, 1.65, 0.1
POOL_AT = (0.1, -2.2, 0)
PAUSE_RING = (-4.95, -1.80, 0)
RING_RADIUS = .55


def point(x, y):
    return np.array([x, y, 0.0])


def panel(width, height, at, color):
    return Rectangle(width=width, height=height, stroke_width=0,
                     fill_color=color, fill_opacity=1).move_to(at)


def leaf(at, width, angle, color=LEAF):
    shape = VMobject(stroke_color=color, stroke_width=2.5,
                     fill_color=color, fill_opacity=0.65)
    shape.set_points([
        [-1, 0, 0], [-.49, .50, 0], [.46, .49, 0], [1, 0, 0],
        [1, 0, 0], [.43, -.31, 0], [-.46, -.34, 0], [-1, 0, 0],
    ])
    shape.scale_to_fit_width(width).rotate(angle).move_to(at)
    return shape


def plant(kind, x, ground, height, nodules=True):
    """Build shoots and roots about the same fixed crown for each view."""
    crown = point(x, ground)
    top = crown + UP * height
    soy = kind == "soybean"
    stem = Line(crown, top, color=LEAF, stroke_width=7)
    foliage = VGroup()
    heights = (.4, .67, .91) if soy else (.27, .45, .63, .8)
    for index, level in enumerate(heights):
        node = crown + UP * height * level
        for side in ((-1, 1) if soy else ((-1) ** index,)):
            tip = node + point(side * height * .29, height * .11)
            foliage.add(Line(node, tip, color=LEAF, stroke_width=3))
            foliage.add(leaf(tip, height * (.37 if soy else .61),
                             side * (.50 if soy else .56)))
    if soy:
        foliage.add(leaf(top + UP * .12, height * .36, PI / 2))
    else:
        foliage.add(VGroup(*[
            Line(top, top + point(dx * height, height * .16), color="#E3CB88", stroke_width=2.5)
            for dx in (-.12, 0, .12)
        ]))

    roots, bumps = VGroup(), VGroup()
    for index, spread in enumerate((-.53, -.29, 0, .3, .55)):
        end = crown + point(height * spread, -height * (.72 - .28 * abs(spread)))
        branch = CubicBezier(crown, crown + point(spread * height * .22, -height * .27),
                             end + point(-spread * height * .25, height * .12), end)
        branch.set_stroke(ROOT, 3.4 if index == 2 else 2.6)
        roots.add(branch)
        if index != 2:
            fork = branch.point_from_proportion(.63)
            roots.add(Line(fork, fork + point(np.sign(spread) * height * .14, -height * .16),
                           color=ROOT, stroke_width=2))
            if soy and nodules:
                bumps.add(Dot(branch.point_from_proportion(.78), radius=height * .061,
                              color=NODULE))
    picture = VGroup(roots, VGroup(stem, foliage), bumps)
    picture.roots = roots
    picture.shoot = picture[1]
    picture.bumps = bumps
    return picture


def deer(at):
    coat = "#C39A6B"
    body = Ellipse(width=.9, height=.38, color=coat, fill_opacity=1)
    neck = Polygon(point(.24, .02), point(.38, .35), point(.53, .35), point(.43, -.12),
                   color=coat, fill_opacity=1)
    head = Ellipse(width=.37, height=.22, color=coat, fill_opacity=1).move_to(point(.52, .35))
    ear = leaf(point(.41, .48), .23, 1.25, coat)
    tail = leaf(point(-.48, .13), .24, -.65, TEXT)
    legs = VGroup(*[Line(point(x, -.13), point(x - .04, -.47),
                         color=coat, stroke_width=3) for x in (-.31, -.15, .21, .33)])
    return VGroup(legs, body, neck, head, ear, tail).move_to(at)


def gas_pair(at, factor=1.0):
    """Schematic gas token. Its clasp is part of the token, wherever it goes."""
    beads = VGroup(Dot(LEFT * .29, radius=.16, color=N2), Dot(RIGHT * .29, radius=.16, color=N2))
    crossbar = Line(LEFT * .3, RIGHT * .3, color=N2, stroke_width=5)
    clasp = RoundedRectangle(width=.21, height=.28, corner_radius=.04,
                             stroke_color=GOLD, stroke_width=3.5,
                             fill_color=BG, fill_opacity=1)
    marker = VGroup(crossbar, beads, clasp).scale(factor).move_to(at)
    marker.clasp = clasp
    return marker


def particle(at, radius=.095):
    return Dot(at, radius=radius, color=USABLE)


def split_pair(scene, marker, targets, run_time=1.45, radius=.11):
    """Open the clasp first, then move the two usable-nitrogen tokens apart."""
    at = marker.clasp.get_center()
    open_clasp = Arc(radius=marker.clasp.height * .48, start_angle=.2, angle=PI * 1.48,
                     arc_center=at + UP * marker.clasp.height * .35,
                     color=GOLD, stroke_width=3.5)
    dots = [particle(target, radius) for target in targets]
    scene.play(Transform(marker.clasp, open_clasp), run_time=run_time * .28)
    scene.play(FadeOut(marker[0]), FadeOut(marker.clasp),
               *[ReplacementTransform(bead, dot) for bead, dot in zip(marker[1], dots)],
               run_time=run_time * .72)
    scene.remove(marker)
    scene.add(*dots)
    return VGroup(*dots)


def sky_pairs():
    locations = [(-5.6, 2.57), (-4.23, 2.96), (-2.6, 2.56), (-1.18, 2.95),
                 (.32, 2.5), (2.16, 2.89), (3.48, 2.37), (5.11, 2.92)]
    return VGroup(*[gas_pair(point(x, y), .71) for x, y in locations])


def pool(center=POOL_AT, height=.68, width=4.65):
    return Ellipse(width=width, height=height, color=WATER, stroke_width=2.6,
                   fill_color=WATER, fill_opacity=.38).move_to(center)


def soil_particles(center=POOL_AT):
    return VGroup(*[particle(np.array(center) + point(x, y)) for x, y in
                    ((-1.8, .02), (-1.21, -.09), (-.66, .1), (-.20, -.04),
                     (.26, .12), (.73, -.09), (1.28, .11), (1.77, .01))])


def schematic():
    return scope_tag(size=24, color=TEXT).move_to(point(5.61, -3.4))


def farm():
    """The common Virginia cutaway, with the same crowns, stream and skyline."""
    sky = panel(12.96, 3.22, point(0, 1.71), SKY)
    soil = panel(12.96, 2.97, point(0, -1.385), GROUND)
    lower_soil = panel(12.96, .39, point(0, -2.675), SOIL_DARK)
    grass = panel(12.96, .13, point(0, .14), LEAF_DARK)
    woods = VGroup()
    for x, height in ((3.33, .76), (3.81, 1.02), (4.33, .82), (4.78, 1.19), (5.36, .92)):
        tree = Triangle(stroke_width=0, fill_color="#436D60", fill_opacity=1)
        woods.add(tree.stretch_to_fit_width(.75).stretch_to_fit_height(height)
                  .move_to(point(x, .27 + height / 2)))
    stream = CubicBezier(point(5.18, .17), point(4.65, -.55),
                         point(6.2, -.9), point(6.05, -2.55))
    stream.set_stroke(WATER, 12, opacity=.75)
    scenery = VGroup(sky, soil, lower_soil, woods, grass, stream, deer(point(4.35, .57)))
    soy = plant("soybean", SOY_X, FIELD_Y, 1.64, nodules=False)
    corn = plant("corn", CORN_X, FIELD_Y, 1.91)
    return scenery, soy, corn


def sack(at):
    bag = Polygon(point(-.70, -.51), point(.70, -.51), point(.60, .30),
                  point(.46, .51), point(-.48, .51), point(-.66, .30),
                  color="#E9C780", fill_color="#544431", fill_opacity=1, stroke_width=3)
    bag.stretch_to_fit_width(1.89).stretch_to_fit_height(1.16)
    label = T("nitrogen", 28, TEXT).move_to(bag)
    return VGroup(bag, label).move_to(at)


def farmer(at):
    coat = "#8EC9C8"
    return VGroup(
        Line(point(0, -.05), point(0, -.60), color=coat, stroke_width=12),
        Line(point(0, -.51), point(-.21, -.94), color=coat, stroke_width=5),
        Line(point(0, -.51), point(.19, -.94), color=coat, stroke_width=5),
        Line(point(0, -.13), point(.37, -.36), color=coat, stroke_width=5),
        Dot(point(0, .18), radius=.19, color="#DDB483"),
        Line(point(-.27, .28), point(.25, .28), color=GOLD, stroke_width=5),
    ).move_to(at)


def root_view(kind="soybean", nodules=True, x=-2.96):
    """Reusable pulled plant at a large scale for the nodule and corn sequences."""
    return plant(kind, x, .48, 2.26, nodules)


def detail_soil():
    return panel(12.96, 5.95, point(0, .12), GROUND)


def cell_view():
    membrane = RoundedRectangle(width=6.25, height=4.66, corner_radius=.78,
                                color="#A5C7A5", stroke_width=4,
                                fill_color="#263D38", fill_opacity=1).move_to(point(-2.15, .4))
    corn_leaf = leaf(point(3.85, .42), 4.6, .88)
    vein = CubicBezier(point(2.5, -1.35), point(3.17, -.5), point(4.58, .99), point(5.24, 2.01))
    vein.set_stroke("#B1D79B", 3)
    return membrane, corn_leaf, vein


def cell_contents(dna=True):
    protein = boxed_label("protein", color=TEXT, size=36, pad=.34, fill_opacity=.15)
    protein.move_to(point(-2.15, 1.14))
    blocks = VGroup(protein)
    if dna:
        instructions = boxed_label("DNA", color=TEXT, size=39, pad=.43, fill_opacity=.15)
        instructions.move_to(point(-2.15, -.72))
        instructions[0].stretch_to_fit_width(3.06).set_fill("#5A717E", 1)
        blocks.add(instructions)
    marks = VGroup(*[particle(point(b.get_center()[0] + x, b.get_bottom()[1] - .22), .096)
                     for b in blocks for x in (-.35, 0, .35)])
    bud = leaf(point(4.7, 1.48), 1.45, .29, "#B1D79B")
    return blocks, marks, bud


def lightning(at, scale=1):
    bolt = Polygon(*[point(x, y) for x, y in
                     ((.15, 1), (-.49, -.05), (-.04, -.05), (-.24, -.98),
                      (.59, .21), (.13, .21), (.44, 1))],
                   color=GOLD, fill_color=GOLD, fill_opacity=1, stroke_width=1)
    return bolt.scale(scale).move_to(at)


def factory(at, scale=1):
    outline = Polygon(*[point(x, y) for x, y in
                        ((-1.05, -.72), (1.05, -.72), (1.05, .35), (.38, .04),
                         (.38, .49), (-.22, .17), (-.22, .93), (-.63, .93), (-.63, .06),
                         (-1.05, -.14))],
                      color=N2, stroke_width=3, fill_color="#536879", fill_opacity=1)
    windows = VGroup(*[panel(.23, .23, point(x, -.33), "#B4CDD5") for x in (-.65, 0, .65)])
    return VGroup(outline, windows).scale(scale).move_to(at)


def bacterium(at, width, angle=0):
    body = RoundedRectangle(width=width, height=width * .39, corner_radius=width * .18,
                            stroke_width=3, color=BACTERIA,
                            fill_color=BACTERIA, fill_opacity=.35)
    return body.rotate(angle).move_to(at)


def nodule_view():
    center = point(2.4, -.53)
    wall = Ellipse(width=4.2, height=3.02, color=NODULE, stroke_width=4,
                   fill_color="#745843", fill_opacity=1).move_to(center)
    rods = VGroup(*[bacterium(center + point(x, y), .70, angle) for x, y, angle in
                    ((-1.05, .57, .48), (-.38, .83, -.20), (.57, .90, .30),
                     (1.24, .48, -.55), (-1.28, -.24, -.55), (0, 0, .22),
                     (.97, -.31, .38), (-.43, -.75, .50), (.40, -.79, -.26))])
    return wall, rods


def uptake_arrow():
    route = CubicBezier(point(.35, -.68), point(-2.05, -1.18),
                        point(-2.88, -.70), point(-2.96, 2.48)).set_stroke(USABLE, 9)
    tip = arrow_tip(route, USABLE)
    return VGroup(route, tip)


def arrow_tip(route, color):
    tip = ArrowTriangleFilledTip(length=.28, color=color)
    tangent = route.get_end() - route.get_points()[-2]
    tip.rotate(angle_of_vector(tangent) + PI).shift(route.get_end() - tip.tip_point)
    return tip


def predict_backdrop():
    base, soy, corn = farm()
    return VGroup(base, soy, corn, sky_pairs(), pool(), particle(point(.52, -2.19)),
                  schematic(), T("same air", 29, TEXT).move_to(point(0, 1.78)))


def prediction_timer():
    ring, run = countdown(center=PAUSE_RING, radius=RING_RADIUS)
    ring[0].set_fill(BG, opacity=1)
    # Keep the diminishing arc legible at draft size with a broad inner band.
    progress = run.mobject
    band = always_redraw(lambda: AnnularSector(
        inner_radius=RING_RADIUS * .30, outer_radius=RING_RADIUS * .96, start_angle=PI / 2,
        angle=max(progress.get_value(), .001) * TAU,
        arc_center=PAUSE_RING, stroke_width=0, fill_color="#FFE19A", fill_opacity=1,
    ))
    return VGroup(ring, band), run


def prediction_card():
    return question_card(S10Pause.QUESTION, S10Pause.OPTIONS,
                         chips_at=S10Pause.CHIPS_AT, **S10Pause.CARD)


class S00Title(TitleCard):
    LESSON = "Nitrogen for Life"
    TITLE = "Nitrogen Everywhere, and Not a Bit to Use"

    def construct(self):
        base, soy, corn = farm()
        dawn = panel(12.96, 3.22, point(0, 1.71), "#54455B")
        dawn.set_opacity(.53)
        pairs = VGroup(*[gas_pair(point(x, y), .52) for x, y in
                         ((-5.75, 2.89), (-5.31, .74), (-2.28, .55),
                          (.54, .54), (3.1, 2.87), (5.52, 2.66))])
        lesson = T(self.LESSON, 27, GOLD).move_to(point(0, 2.91))
        title = T(self.TITLE.replace(", ", ",\n"), 43, TEXT, font=TITLE_FONT,
                  line_spacing=.73).move_to(point(0, 1.89))
        # The title occupies the quiet central sky. The cutaway remains visible below it.
        self.add(base, dawn, soy.scale(.56, about_point=point(SOY_X, FIELD_Y)),
                 corn.scale(.47, about_point=point(CORN_X, FIELD_Y)), pairs, schematic())
        self.play(FadeIn(lesson), FadeIn(title), run_time=.52)
        # A slight shift of the gas glyphs in the dawn shot, as specified for the title.
        self.play(pairs.animate.shift(RIGHT * .07), run_time=1.10, rate_func=linear)
        self.play(FadeOut(lesson), FadeOut(title), FadeOut(dawn), run_time=.37)
        self.finish()


class S01Hook(SpokenScene):
    def construct(self):
        base, soy, corn = farm()
        sky = sky_pairs()
        self.add(base, soy, corn, sky, schematic())
        air = T("air: about\n78% nitrogen", 34, TEXT).move_to(point(-.98, 1.80))
        self.at("the air around you", lead=.08)
        self.play(FadeIn(air), run_time=.40)
        bag = sack(point(-.50, -.64))
        grower = farmer(point(-.55, .83)).scale(.96)
        harvest = panel(4.5, 1.45, point(2.45, -.68), "#69533D")
        self.at("so why does this")
        self.play(FadeOut(air), run_time=.29)
        self.remove(corn)
        self.play(FadeIn(harvest), FadeIn(grower), FadeIn(bag), FadeIn(corn), run_time=.61)
        seeds = VGroup(*[particle(point(2.32 + .17 * i, -1.06 + .06 * i), .094) for i in range(5)])
        self.at("need nitrogen added", lead=.07)
        self.play(LaggedStart(*[GrowFromPoint(d, point(.43, -.70)) for d in seeds],
                              lag_ratio=.19), run_time=1.05)
        self.at("while the soybeans")
        soy_patch = panel(4.30, 1.45, point(-3.25, -.68), "#69533D")
        self.play(FadeOut(grower), FadeOut(bag), FadeOut(seeds), FadeOut(harvest), run_time=.35)
        self.remove(soy)
        self.play(FadeIn(soy_patch), FadeIn(soy), run_time=.56)
        card = question_card("Why does corn need nitrogen added,\nand soybeans often not?",
                             y=-3.29, size=29)
        self.play(FadeIn(card), run_time=.65)
        self.finish()


class S02Need(SpokenScene):
    def construct(self):
        membrane, corn_leaf, vein = cell_view()
        blocks, dots, bud = cell_contents()
        base, soy, corn = farm()
        close_leaf = VGroup(corn_leaf.copy().scale(.37).move_to(point(1.65, 1.08)))
        leaf_parts = VGroup(corn_leaf, vein)
        self.add(base, soy, corn, close_leaf, schematic())
        self.at("first why does")
        self.play(FadeOut(base), FadeOut(soy), FadeOut(corn),
                  ReplacementTransform(close_leaf, leaf_parts), FadeIn(membrane), run_time=2.05)
        self.at("a protein is", lead=.47)
        self.play(FadeIn(blocks[0], shift=UP * .19), run_time=.59)
        self.at("builds cells")
        self.play(membrane.animate.set_fill("#365846", 1).set_stroke("#C2DDB5", 5),
                  run_time=2.22)
        self.at("proteins contain")
        self.play(LaggedStart(*[FadeIn(d, shift=DOWN * .24) for d in dots[:3]], lag_ratio=.48),
                  blocks[0][0].animate.set_fill("#386950", .95), run_time=1.26)
        tag = T("nitrogen", 29, USABLE).move_to(point(.03, .54))
        self.play(FadeIn(tag), run_time=.40)
        self.at("dna", lead=.43)
        self.play(FadeIn(blocks[1], shift=UP * .19), run_time=.60)
        self.at("carries the plant's instructions")
        self.play(blocks[1][0].animate.set_fill("#546F69", .98), run_time=.67)
        self.at("contains nitrogen too")
        self.play(LaggedStart(*[FadeIn(d, shift=DOWN * .24) for d in dots[3:]], lag_ratio=.36),
                  GrowFromPoint(bud, point(4.37, 1.17)),
                  blocks[1][0].animate.set_fill("#386950", .95), run_time=1.42)
        self.play(FadeOut(tag), run_time=.34)
        self.finish()


class S03Nogrow(SpokenScene):
    def construct(self):
        membrane, corn_leaf, vein = cell_view()
        blocks, dots, bud = cell_contents()
        for block in blocks:
            block[0].set_fill("#386950", .95)
        membrane.set_fill("#365846", 1).set_stroke("#C2DDB5", 5)
        self.add(membrane, corn_leaf, vein, blocks, dots, bud, schematic())
        self.at("without nitrogen")
        incoming = VGroup(*[Circle(radius=.098, color=USABLE, stroke_width=2.5)
                            .move_to(point(x, -2.46)) for x in (-2.5, -2.15, -1.8)])
        self.play(FadeIn(incoming), membrane.animate.set_fill("#34483C", 1), run_time=.52)
        self.at("cannot build")
        self.play(FadeOut(incoming), run_time=.72)
        self.at("or grow new leaves")
        self.play(corn_leaf.animate.set_fill("#B7A05D", .84).set_stroke("#B7A05D", 3),
                  bud.animate.set_fill("#B7A660", .72),
                  FadeIn(caption("no nitrogen, no new leaves", size=30)), run_time=1.31)
        self.finish()


class S04Tank(SpokenScene):
    def construct(self):
        base, soy, corn = farm()
        self.add(base, soy, corn, schematic())
        air_center = point(-2.58, .78)
        plot_base = panel(9.4, .35, point(-.3, -2.02), LEAF_DARK)
        tile = Polygon(point(-4.7, -2.01), point(-3.94, -1.53), point(.1, -1.53),
                       point(-.66, -2.01), color=LEAF, stroke_width=2,
                       fill_color=LEAF_DARK, fill_opacity=1)
        area = T("1 hectare", 29).move_to(point(-2.3, -2.52))
        self.at("pull back to")
        self.play(FadeOut(base), FadeOut(soy), FadeOut(corn), FadeIn(plot_base), FadeIn(tile),
                  run_time=1.62)
        self.play(FadeIn(area), run_time=.44)
        column = RoundedRectangle(width=4.0, height=4.54, corner_radius=.14,
                                  stroke_width=3, color=N2, fill_color="#465866",
                                  fill_opacity=1).move_to(air_center)
        gas = VGroup(*[gas_pair(point(x, y), .55) for x, y in
                       ((-3.83, 2.47), (-2.68, 2.34), (-1.49, 2.55), (-3.58, 1.76),
                        (-2.32, 1.64), (-1.40, 1.89), (-3.75, -.69), (-2.50, -.78), (-1.35, -.62))])
        self.at("it holds a huge", lead=1.22)
        self.play(GrowFromEdge(column, DOWN), run_time=1.09)
        self.play(FadeIn(gas), run_time=.32)
        tonnes = ValueTracker(0)
        number = counter("about {:,.0f}", tonnes, point(-2.58, .7), size=36)
        units = T("tonnes of nitrogen", 30, TEXT).move_to(point(-2.58, .11))
        self.add(number)
        self.play(tonnes.animate.set_value(78000), FadeIn(units), run_time=1.90, rate_func=linear)
        self.at("the soybeans growing")
        # The measured amount is below pixel scale. The short stack is a schematic marker.
        stack = VGroup(*[panel(.24, .034, point(2.63, -1.77 + .037 * i), USABLE) for i in range(3)])
        small_crop = plant("soybean", 2.64, .18, 1.30, nodules=False).shoot
        self.play(GrowFromEdge(stack, DOWN), FadeIn(small_crop), run_time=.72)
        label = T("Soybeans above ground\nOne Michigan study", 28, TEXT,
                  line_spacing=.94).move_to(point(3.17, -.38))
        amount = T("about 0.19 tonnes", 30, USABLE).move_to(point(3.17, -1.10))
        self.play(FadeIn(label), FadeIn(amount), run_time=.66)
        self.finish()


def corn_in_soil():
    """One close-up of the corn and the water around the same bare roots."""
    base, _, _ = farm()
    return base[:6], plant("corn", 2.02, .12, 2.46)


class S05Locked(SpokenScene):
    def construct(self):
        base, soy, corn = farm()
        sky = sky_pairs()
        self.add(base, soy, corn, sky, schematic())
        self.at("but corn cannot")
        marker = gas_pair(point(-.31, 1.15), 1.9).set_z_index(2)
        self.play(FadeIn(marker), run_time=.68)
        self.play(marker.animate.move_to(point(.32, .38)), run_time=1.63)
        self.at("neither can a deer")
        animal = deer(point(4.55, 1.15)).scale(1.82)
        self.play(Transform(base[-1], animal), run_time=.76)
        self.play(marker.animate.move_to(point(2.63, 1.33)), run_time=1.12)
        self.at("gray pairs drift")
        soil, crop = corn_in_soil()
        self.play(FadeOut(base), FadeOut(soy), FadeOut(corn), FadeOut(sky),
                  FadeIn(soil), FadeIn(crop),
                  marker.animate.move_to(point(-.12, 1.28)), run_time=.72)
        other = gas_pair(point(4.1, 2.11), 1.37)
        self.play(FadeIn(other), run_time=.25)
        paths = [
            CubicBezier(marker.get_center(), point(-.24, .64), point(.19, -.41), point(.30, -1.52)),
            CubicBezier(other.get_center(), point(4.08, .56), point(3.44, -.51), point(3.77, -1.80)),
        ]
        self.play(MoveAlongPath(marker, paths[0]), MoveAlongPath(other, paths[1]), run_time=2.9)
        emblem = gas_pair(point(-3.87, -1.28), 2.72)
        self.at("each pair stays")
        self.play(TransformFromCopy(marker, emblem), run_time=1.19)
        lock = VGroup(Arc(radius=.19, start_angle=0, angle=PI, color=GOLD, stroke_width=5)
                      .move_to(point(-3.87, -.25)),
                      RoundedRectangle(width=.56, height=.39, corner_radius=.057, color=GOLD,
                                       stroke_width=3, fill_color=SKY, fill_opacity=1)
                      .move_to(point(-3.87, -.48)))
        self.at("the gate is locked")
        self.play(FadeIn(lock, shift=UP * .35),
                  FadeIn(caption("nitrogen gas: locked shut", size=31)), run_time=.72)
        self.finish()


class S06Usable(SpokenScene):
    def construct(self):
        soil, crop = corn_in_soil()
        water = pool(center=point(-.68, -1.77), width=6.93, height=1.7)
        water.set_fill(WATER, .60)
        closed = VGroup(gas_pair(point(.30, -1.52), 1.9), gas_pair(point(3.77, -1.80), 1.37))
        usable = VGroup(*[particle(point(x, y), r) for x, y, r in
                         ((-3.25, -1.84, .18), (-2.58, -1.47, .15), (-1.88, -2.11, .19),
                          (-1.65, -1.51, .18), (-.28, -2.37, .16), (.70, -2.10, .17),
                          (1.16, -2.08, .18), (1.85, -1.83, .20))])
        self.add(soil, crop, closed, schematic())
        self.at("plants can use")
        self.play(GrowFromCenter(water), run_time=.77)
        self.remove(closed)
        self.add(closed)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in usable], lag_ratio=.13), run_time=.87)
        label = T("usable nitrogen", 33, USABLE).move_to(point(-3.71, -.52))
        self.play(FadeIn(label), run_time=.40)
        self.at("changed out of the gas")
        self.play(closed[0].animate.shift(point(-.83, -.10)),
                  closed[1].animate.shift(point(.68, .12)), run_time=1.23, rate_func=linear)
        intake = usable[4:]
        self.at("that plants can take in")
        self.play(*[d.animate.shift(point(.54, .28)) for d in intake], run_time=1.03)
        self.at("roots take most")
        self.play(LaggedStart(*[MoveAlongPath(d, CubicBezier(d.get_center(), point(1.98, -1.55),
                                                            point(2.03, -.49), point(2.03, .37 + i * .29)))
                                for i, d in enumerate(intake)], lag_ratio=.28),
                  water.animate.set_fill(WATER, .43), run_time=2.38)
        self.at("next to the sky")
        base, soy, corn = farm()
        wide_water = pool()
        wide_sky = sky_pairs()
        self.play(FadeOut(label), run_time=.23)
        self.play(FadeOut(soil), FadeOut(crop), FadeOut(closed),
                  FadeOut(usable), FadeIn(base), FadeIn(soy), FadeIn(corn), FadeIn(wide_sky),
                  Transform(water, wide_water), run_time=.83)
        self.remove(water)
        self.add(wide_water, *soil_particles()[:4])
        sky_outline = Rectangle(width=12.44, height=2.82, color=N2, stroke_width=3).move_to(point(0, 1.76))
        self.play(Create(sky_outline), Indicate(wide_water, color=WATER, scale_factor=1.035), run_time=1.22)
        self.finish()


class S07Changers(SpokenScene):
    def construct(self):
        base, soy, corn = farm()
        water = pool()
        self.add(base, soy, corn, sky_pairs(), water, schematic())
        pair = gas_pair(point(-.65, 1.48), 3.29)
        self.at("who opens the gate")
        self.play(GrowFromCenter(pair), run_time=.88)
        bolt = lightning(point(-1.90, 1.44), 1.05)
        self.at("lightning opens it", lead=.22)
        self.play(FadeIn(bolt), run_time=.28)
        fixed = split_pair(self, pair, (point(-.78, -1.67), point(-.31, -1.76)), run_time=1.18)
        lightning_label = T("lightning: a little", 30, GOLD).move_to(point(.7, -3.30))
        self.play(FadeIn(lightning_label), run_time=.45)
        works = factory(point(-.65, 1.25), .85)
        factory_label = T("fertilizer factory: a lot", 31, TEXT).move_to(point(.7, -3.3))
        self.at("factories that make")
        self.play(FadeOut(lightning_label), FadeOut(bolt), FadeIn(works), run_time=.64)
        feed = VGroup(*[gas_pair(point(x, 2.18), .65) for x in (-1.65, -.89, -.13)])
        self.play(LaggedStart(*[FadeIn(p) for p in feed], lag_ratio=.24), run_time=.49)
        intake_at = point(-.89, 1.55)
        self.play(LaggedStart(FadeOut(feed[0], shift=intake_at - feed[0].get_center()),
                              FadeOut(feed[1], shift=intake_at - feed[1].get_center()),
                              feed[2].animate.move_to(intake_at), lag_ratio=.38),
                  FadeIn(factory_label), run_time=1.39)
        factory_output = split_pair(self, feed[-1], (point(-.88, .33), point(-.40, .33)),
                                    run_time=.84)
        bag = sack(point(3.71, -.67))
        self.at("fertilizer is material")
        self.play(FadeOut(works), FadeOut(factory_output), FadeIn(bag), run_time=.56)
        fertilized = soil_particles()
        self.at("farmers add to soil", lead=.08)
        self.play(LaggedStart(*[GrowFromPoint(d, point(3.0, -.95)) for d in fertilized],
                              lag_ratio=.15), run_time=2.03)
        self.play(FadeOut(fixed), run_time=.29)
        self.finish()


class S08Bacteria(SpokenScene):
    def construct(self):
        ground = detail_soil()
        lead_cell = bacterium(point(-1.04, .32), 3.9, .10)
        lead_cell.set_fill("#B582B6", .80)
        neighbors = VGroup(bacterium(point(3.94, 1.52), 2.70, -.46),
                           bacterium(point(3.59, -.89), 2.38, .38),
                           bacterium(point(-4.43, -1.59), 2.36, -.36))
        neighbors.set_fill("#9B719E", .82)
        marker = gas_pair(point(-4.79, .59), 1.55)
        self.add(ground, schematic())
        self.at("some bacteria")
        self.play(FadeIn(lead_cell), FadeIn(marker), run_time=.76)
        self.play(marker.animate.move_to(lead_cell.get_center()), run_time=1.17)
        one_cell = T("bacterium • one cell", 32, TEXT).move_to(point(-.85, 1.71))
        self.at("bacteria are tiny")
        self.play(FadeIn(one_cell), lead_cell.animate.set_fill("#7C506E", .86), run_time=.72)
        self.at("made of one cell")
        self.play(lead_cell.animate.set_fill("#C49DC5", .84), run_time=1.16)
        self.at("some kinds live free")
        self.play(LaggedStart(*[FadeIn(c) for c in neighbors], lag_ratio=.29), run_time=.89)
        fixed = split_pair(self, marker, (point(1.47, .64), point(1.38, -.15)), run_time=1.36)
        self.at("each changer turns")
        self.play(FadeOut(VGroup(lead_cell, neighbors, fixed, one_cell)), run_time=.31)
        icons = VGroup(lightning(point(-4.18, 1.00), .77),
                       factory(point(0, 1.00), .90),
                       bacterium(point(4.18, 1.00), 2.26, .13))
        names = VGroup(*[T(n, 29, c).move_to(point(x, -.16)) for x, n, c in
                         ((-4.18, "lightning", GOLD), (0, "factory", TEXT),
                          (4.18, "bacterium", BACTERIA))])
        diagrams = VGroup()
        for x in (-4.18, 0, 4.18):
            diagrams.add(VGroup(gas_pair(point(x - .87, -1.32), .72),
                                Arrow(point(x - .38, -1.32), point(x + .3, -1.32), buff=0,
                                      stroke_width=3, color=TEXT),
                                particle(point(x + .60, -1.32)), particle(point(x + .91, -1.32))))
        self.play(FadeIn(icons), FadeIn(names), run_time=.48)
        self.play(LaggedStart(*[FadeIn(diagram, shift=RIGHT * .15) for diagram in diagrams],
                              lag_ratio=.29), run_time=1.22)
        self.finish()


class S09Predict(SpokenScene):
    def construct(self):
        base, soy, corn = farm()
        water = pool()
        spare = particle(point(.52, -2.19))
        excess = soil_particles()
        for dot in excess:
            dot.scale(1.6)
        sky = sky_pairs()
        water.set_fill(WATER, .67)
        self.add(base, soy, corn, sky, water, schematic(), spare, excess)
        self.at("almost no usable")
        self.play(LaggedStart(*[FadeOut(d, shift=DOWN * .34) for d in excess], lag_ratio=.20),
                  water.animate.set_fill(WATER, .38), run_time=1.88)
        self.at("corn and soybeans")
        self.play(Indicate(soy.shoot, color="#C0EB90", scale_factor=1.1),
                  Indicate(corn.shoot, color="#C0EB90", scale_factor=1.1), run_time=1.18)
        same_air = T("same air", 29, TEXT).move_to(point(0, 1.78))
        self.at("in the same air")
        self.play(FadeIn(same_air), run_time=.53)
        card = prediction_card()
        self.at("which one could")
        self.play(FadeIn(card.question), run_time=.70)
        self.at("pause and decide")
        ring, _ = prediction_timer()
        self.play(FadeIn(card.chips), FadeIn(ring), run_time=.52)
        self.finish()


class S10Pause(PredictPause):
    QUESTION = "Almost no usable nitrogen in the soil.\nWhich could still grow well?"
    OPTIONS = ("soybean", "corn")
    CHIPS_AT = point(3.85, -.94)
    CARD = dict(y=-3.32, size=29, chip_size=28, max_w=8.65)
    RING_AT = PAUSE_RING

    def backdrop(self):
        return predict_backdrop()

    def construct(self):
        self.add(self.backdrop(), prediction_card())
        ring, run = prediction_timer()
        self.add(ring)
        self.play(run)


class S11Reveal(SpokenScene):
    def construct(self):
        base, soy, corn = farm()
        sky = sky_pairs()
        self.add(base, soy, corn, sky, schematic())
        self.at("the soybean")
        self.play(Indicate(soy.shoot, color=LEAF, scale_factor=1.055), run_time=.93)
        lifted = root_view().set_z_index(2)
        soy.set_z_index(2)
        overburden = VGroup(*[Dot(point(x, y), radius=.08 + .03 * (i % 2), color=SOIL)
                              for i, (x, y) in enumerate(
                                  ((-4.14, -.59), (-3.89, -.86), (-3.63, -.48),
                                   (-3.17, -.97), (-2.91, -.61), (-2.46, -.98),
                                   (-2.20, -.67), (-1.98, -.83)))])
        # A single stylized hand pulls near the stem; loose soil drops away.
        hand = RoundedRectangle(width=.85, height=.34, corner_radius=.15,
                                stroke_width=0, fill_color="#DCB490", fill_opacity=1)
        hand.move_to(point(-2.65, .53))
        thumb = leaf(point(-2.96, .39), .32, 1.1, "#DCB490")
        grip = VGroup(hand, thumb)
        self.at("dig it up")
        grip.set_z_index(3)
        overburden.set_z_index(3)
        self.play(FadeOut(base), FadeOut(corn), FadeOut(sky),
                  FadeIn(detail_soil().set_z_index(-1)), ReplacementTransform(soy, lifted),
                  FadeIn(grip, shift=UP * .28), FadeIn(overburden), run_time=1.17)
        self.play(FadeOut(grip, shift=UP * .52),
                  LaggedStart(*[FadeOut(d, shift=point(.12 * (-1) ** i, -.76))
                                for i, d in enumerate(overburden)], lag_ratio=.17), run_time=1.28)
        halo = Circle(radius=.28, color=GOLD, stroke_width=3).move_to(lifted.bumps[-1]).set_z_index(3)
        inset = Circle(radius=.82, color=GOLD, stroke_width=4, fill_color=NODULE,
                       fill_opacity=1).move_to(point(.11, -.53))
        self.at("see the small round")
        self.play(LaggedStart(*[Indicate(bump, color=GOLD, scale_factor=1.36)
                                for bump in lifted.bumps[:-1]], lag_ratio=.38),
                  Create(halo), TransformFromCopy(lifted.bumps[-1], inset), run_time=1.86)
        label = T("root nodule", 31, NODULE).move_to(point(-3.82, -2.2))
        wall, colony = nodule_view()
        self.at("each one is a root")
        self.play(FadeIn(label), ReplacementTransform(inset, wall), run_time=1.26)
        self.at("packed with bacteria")
        self.play(LaggedStart(*[GrowFromCenter(rod) for rod in colony], lag_ratio=.20),
                  run_time=1.18)
        self.play(FadeOut(halo), run_time=.28)
        self.finish()


class S12Nodule(SpokenScene):
    def construct(self):
        soy = root_view()
        wall, colony = nodule_view()
        label = T("root nodule", 31, NODULE).move_to(point(-3.82, -2.2))
        self.add(detail_soil(), soy, wall, colony, label, schematic())
        feed = gas_pair(point(5.16, -.41), 2.08)
        self.at("inside the nodule")
        self.play(FadeIn(feed), run_time=.59)
        self.at("the bacteria take in")
        self.play(feed.animate.move_to(point(2.64, -.39)),
                  wall.animate.set_fill("#997355", 1), run_time=1.79)
        self.at("and pass usable")
        green = split_pair(self, feed, (point(.77, -.34), point(.61, -.89)),
                           run_time=1.16, radius=.23)
        arrow = uptake_arrow()
        self.play(Create(arrow[0]), run_time=.71)
        self.play(FadeIn(arrow[1]), run_time=.23)
        self.at("the soybean carries")
        tracks = [CubicBezier(d.get_center(), point(-2.05, -1.20), point(-2.88, -.70),
                              point(-2.96, 1.93 + i * .47)) for i, d in enumerate(green)]
        self.play(LaggedStart(*[MoveAlongPath(d, p) for d, p in zip(green, tracks)], lag_ratio=.26),
                  wall.animate.set_fill("#745843", 1), run_time=2.08)
        self.at("right on its roots")
        self.play(swap(label, caption("a private gate opener", size=36), run_time=.76),
                  FadeOut(green), wall.animate.set_stroke(USABLE, width=7).set_fill("#587653", 1), run_time=.76)
        self.play(wall.animate.set_stroke(NODULE, width=4).set_fill("#745843", 1), run_time=.61)
        self.finish()


class S13Sugar(SpokenScene):
    def construct(self):
        soy = root_view()
        wall, colony = nodule_view()
        green = uptake_arrow()
        self.add(detail_soil(), soy, wall, colony, green, schematic())
        sugar_route = CubicBezier(point(-1.96, 2.26), point(-1.18, 1.74),
                                  point(-.87, .29), point(.67, -.26))
        sugar_route.set_stroke(ORANGE, 10)
        head = arrow_tip(sugar_route, ORANGE)
        sugar_label = T("sugar", 34, ORANGE).move_to(point(.70, 1.58))
        parcel = Dot(sugar_route.get_start(), radius=.55, color=ORANGE)
        self.at("the plant sends")
        source_leaf = soy.shoot[1][-2]
        self.play(FadeIn(parcel), source_leaf.animate.set_fill("#C6D988", 1), run_time=.41)
        self.play(Create(sugar_route), MoveAlongPath(parcel, sugar_route.copy()),
                  FadeIn(sugar_label), run_time=2.21, rate_func=linear)
        self.play(FadeIn(head), source_leaf.animate.set_fill(LEAF, .65), run_time=.48)
        self.at("root cells there")
        crumbs = VGroup(*[Dot(point(x, y), radius=.095, color=ORANGE) for x, y in
                          ((1.13, -.41), (1.60, -.35), (1.87, -.57), (2.14, -.39),
                           (2.48, -.58), (2.8, -.43), (3.15, -.26))])
        self.play(LaggedStart(*[GrowFromPoint(d, head.get_center()) for d in crumbs],
                              lag_ratio=.16),
                  FadeOut(parcel), wall.animate.set_fill("#A47349", 1), run_time=1.89)
        food = T("food for bacteria", 30, ORANGE).move_to(point(2.5, -2.42))
        partners = T("partners", 30, TEXT).move_to(point(-3.04, -2.41))
        self.at("food the bacteria can use")
        self.play(FadeIn(food), run_time=.46)
        self.play(FadeIn(partners), run_time=.43)
        self.finish()


class S14Corn(SpokenScene):
    def construct(self):
        soy = root_view()
        corn = root_view("corn", x=1.65)
        self.add(detail_soil(), soy, schematic())
        self.at("corn has no")
        self.play(FadeOut(soy), FadeIn(corn, shift=LEFT * .32), run_time=1.05)
        annotation = T("no root nodules", 31, TEXT).move_to(point(4.46, -.94))
        self.play(Create(corn.roots.copy().set_stroke("#E2BE95", 2.7)),
                  FadeIn(annotation), run_time=.83)
        water = pool(center=point(.15, -2.31), height=.82)
        reserves = VGroup(*[particle(point(x, y)) for x, y in
                            ((-.60, -2.34), (.39, -2.32), (1.15, -2.24))])
        self.at("it can draw only")
        self.play(FadeIn(water), FadeIn(reserves), run_time=.63)
        routes = [CubicBezier(d.get_center(), point(1.89, -1.53), point(1.67, -.66),
                              point(1.66, .54 + .22 * i)) for i, d in enumerate(reserves)]
        self.play(LaggedStart(*[MoveAlongPath(d, p) for d, p in zip(reserves, routes)], lag_ratio=.24),
                  run_time=2.58)
        self.at("that is why corn")
        bag = sack(point(-3.31, -.79))
        self.play(FadeIn(bag), FadeOut(annotation), FadeOut(reserves), run_time=.55)
        addition = soil_particles(point(.15, -2.31))
        self.at("usually add nitrogen")
        self.play(LaggedStart(*[GrowFromPoint(d, point(-2.54, -1.07)) for d in addition],
                              lag_ratio=.15), run_time=1.94)
        self.finish()


class S15Rule(SpokenScene):
    def construct(self):
        base, soy, corn = farm()
        sky = sky_pairs()
        sky[2].shift(UP * .38)
        sky[4].shift(UP * .40)
        self.add(base, soy, corn, sky, schematic())
        water = pool(height=.62)
        contents = soil_particles()
        self.at("the air's nitrogen")
        first = gas_pair(point(-.62, .94), 2.48)
        self.play(TransformFromCopy(sky[3], first), run_time=1.05)
        self.at("the gate is")
        focus = RoundedRectangle(width=.82, height=1.04, corner_radius=.14,
                                 color=GOLD, stroke_width=4, fill_color=GOLD, fill_opacity=.75)
        focus.move_to(first.clasp)
        self.play(first.clasp.animate.set_fill(GOLD, .76), FadeIn(focus), run_time=.81)
        self.at("need usable nitrogen")
        water.set_fill(WATER, .62)
        self.play(FadeIn(water), FadeOut(first), FadeOut(focus), run_time=.60)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in contents[:3]], lag_ratio=.24),
                  run_time=.90)
        usable_label = T("usable nitrogen", 30, USABLE).move_to(point(-4.05, -2.13))
        self.play(FadeIn(usable_label), run_time=.42)
        self.at("not the nitrogen gas")
        locked_label = T("nitrogen gas", 30, TEXT).move_to(point(-.90, 1.95))
        self.play(FadeIn(locked_label), run_time=.57)
        self.at("where nitrogen runs short")
        condition = caption("where nitrogen runs short", color=GOLD, size=31, y=-3.30)
        scarce = pool(center=point(.1, -2.29), height=.44)
        self.play(FadeIn(condition), Transform(water, scarce), run_time=.67)
        deeper = pool(center=point(.1, -1.87), height=1.34)
        deeper.set_fill(WATER, .63)
        bigger_soy = plant("soybean", SOY_X, FIELD_Y, 2.13)
        bigger_corn = plant("corn", CORN_X, FIELD_Y, 2.22)
        self.at("usable nitrogen sets")
        self.play(Transform(water, deeper),
                  LaggedStart(*[GrowFromCenter(d) for d in contents[3:]], lag_ratio=.13),
                  Transform(soy.shoot, bigger_soy.shoot),
                  Transform(corn.shoot, bigger_corn.shoot), run_time=2.49)
        self.finish()


class S16Tease(SpokenScene):
    def construct(self):
        view = TwoPanel("With nodules", "Without nodules", colors=(NODULE, TEXT),
                        top=3.15, bottom=-2.48, width=12.8, size=31)
        with_nodules = root_view()
        without_nodules = root_view(nodules=False)
        # Hide neither set of roots. Both grow from the same crown in their respective panels.
        view.put(with_nodules, "left")
        view.put(without_nodules, "right")
        question = T("?", 67, GOLD).move_to(point(-1.40, -.49))
        other_question = question.copy().move_to(point(5.20, -.49))
        line = caption("Do the bumps really add nitrogen?", size=30, y=-3.29)
        self.add(view, schematic())
        self.at("do the bumps really")
        self.play(FadeIn(with_nodules), FadeIn(without_nodules), run_time=.74)
        self.play(LaggedStart(*[Indicate(b, color=GOLD, scale_factor=1.30)
                                for b in with_nodules.bumps], lag_ratio=.25), run_time=1.18)
        self.play(FadeIn(question), FadeIn(other_question), FadeIn(line), run_time=.61)
        self.at("the lesson tests that")
        self.play(Indicate(view.left_frame, color=GOLD, scale_factor=1.0),
                  Indicate(view.right_frame, color=GOLD, scale_factor=1.0),
                  question.animate.scale(1.36), other_question.animate.scale(1.36), run_time=1.18)
        self.finish()


class S17End(EndCard):
    LINE = "Plants need usable nitrogen, not the nitrogen gas in air."
