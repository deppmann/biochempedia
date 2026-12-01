"""Nitrogen for Life, chapter 2. The white halo follows one nitrogen atom."""

from bp_parts import *
from bp_style import EndCard


# Chapter 1 palette: soil ochre, blue water, green plants and usable nitrogen,
# grey nitrogen gas, gold clasps, orange nodules and bacteria.
SOIL = "#8A684B"
SOIL_DARK = "#493927"
WATER = "#58A6C7"
LEAF = "#83C167"
ORANGE = "#F29E4C"
LOW_OXYGEN_BACTERIA = "#C9A1CB"
DEER = "#C39A6B"

GROUND = .2
SOY_X = -3.2
CORN_X = 1.0
SKY_AT = (-4.65, 2.72)
NODULE = (-3.75, -.92)
SOY_LEAF = (-2.48, 1.52)
CORN_LEAF = (.52, 1.48)
FOREST_ATOM = (-.65, .28)
SOIL_ATOM = (-.65, -2.47)
FORM_2 = (2.15, -2.11)
FORM_1_OTHER = (-3.8, -2.12)
AIR_RETURN = (2.30, 2.65)
RING_AT = (5.40, -1.84, 0)
QUESTION = "Is the deer's nitrogen gone for good?"
OPTIONS = ("gone", "not gone")
QUESTION_STYLE = dict(y=-2.97, size=32, chip_size=28)


def p(x, y):
    return np.array([x, y, 0.0])


def path(*points, color=WHITE, width=4):
    return VMobject(stroke_color=color, stroke_width=width).set_points_smoothly([p(*q) for q in points])


def direction_tip(route, color, position=1, size=.28):
    point = route.point_from_proportion(position)
    before = route.point_from_proportion(position - .015)
    heading = (point - before) / np.linalg.norm(point - before)
    cross = p(-heading[1], heading[0])
    return Polygon(point, point - size * heading + size * .44 * cross,
                   point - size * heading - size * .44 * cross,
                   color=color, fill_opacity=1, stroke_width=0)


def shape(points, color, opacity=1, stroke=0):
    return Polygon(*[p(*q) for q in points], color=color, stroke_width=stroke, fill_opacity=opacity)


def slab(w, h, x, y, color, opacity=1):
    return Rectangle(width=w, height=h, stroke_width=0, fill_color=color,
                     fill_opacity=opacity).move_to(p(x, y))


def atom(at, color=GREEN, radius=.12, halo=True):
    center = p(*at)
    dot = Dot(center, radius=radius, color=color)
    if not halo:
        return dot
    ring = Circle(radius=radius * 1.72, color=TEXT, stroke_width=3).move_to(center)
    return VGroup(dot, ring)


def gas_pair(at, scale=1, tracked=False):
    """Chapter 1's clasped-pair symbol, centred on the left dot when tracked."""
    a = p(*at) if tracked else p(at[0] - .18 * scale, at[1])
    b = a + RIGHT * .36 * scale
    bar = Line(a, b, color=GREY, stroke_width=5)
    clasp = RoundedRectangle(width=.15 * scale, height=.18 * scale, corner_radius=.035 * scale,
                             stroke_color=GOLD, stroke_width=4).move_to((a + b) / 2)
    left = atom(tuple(a[:2]), GREY, .13 * scale, halo=tracked)
    right = Dot(b, radius=.13 * scale, color=GREY)
    return VGroup(bar, clasp, left, right)


def open_pair(scene, pair):
    """The clasp lifts and the two green dots separate inside the nodule."""
    bar, clasp, left, right = pair
    scene.remove(pair)
    scene.add(bar, clasp, left, right)
    scene.play(clasp.animate.shift(UP * max(.23, clasp.height * .80)).rotate(-.85), run_time=.42)
    scene.play(FadeOut(bar), FadeOut(clasp), left[0].animate.set_color(GREEN),
               right.animate.set_color(GREEN).shift(RIGHT * .24), run_time=.65)
    return left, right


def nodule_detail():
    ground = slab(12.8, 6.08, 0, .32, SOIL_DARK)
    root = path((-4.55, 3.36), (-3.34, 2.21), (-2.50, .73), (-1.42, -.95), (.99, -2.39),
                color=SOIL, width=23)
    nodule = Ellipse(width=5.36, height=3.10, color=ORANGE, stroke_width=5, fill_opacity=.29
                     ).rotate(-.40).move_to(p(-.27, .10))
    return VGroup(ground, root, nodule)


def blade(at, width=.9, angle=0, opacity=.48, height=None, color=LEAF):
    return Ellipse(width=width, height=height or width * .34, stroke_width=3,
                   color=color, fill_opacity=opacity).rotate(angle).move_to(p(*at))


def root_curve(x, dx, drop):
    return CubicBezier(p(x, GROUND), p(x + dx * .20, -.16), p(x + dx * .72, -.65),
                       p(x + dx, GROUND - drop)).set_stroke(SOIL, 4)


def soybean():
    height = 1.65
    stem = Line(p(SOY_X, GROUND), p(SOY_X, GROUND + height), color=LEAF, stroke_width=8)
    branches, leaves = VGroup(), VGroup()
    for fraction in (.40, .63, .84):
        y = GROUND + height * fraction
        for side in (-1, 1):
            branches.add(Line(p(SOY_X, y), p(SOY_X + side * .55, y + .22), color=LEAF, stroke_width=5))
            leaves.add(blade((SOY_X + side * .72, y + .28), .8, side * .28))
    leaves.add(blade((SOY_X, GROUND + height + .18), .8, PI / 2))
    offsets = (-.9, -.55, 0, .55, .9)
    roots = VGroup(*[root_curve(SOY_X, dx, 1.35 - .18 * abs(dx)) for dx in offsets])
    nodules = VGroup(*[Circle(radius=.15, color=ORANGE, stroke_width=3, fill_opacity=.55)
                       .move_to(p(SOY_X + dx, GROUND - 1.22 + .18 * abs(dx)))
                       for dx in offsets if dx])
    return VGroup(roots, nodules, stem, branches, leaves)


def corn():
    height = 2.0
    stem = Line(p(CORN_X, GROUND), p(CORN_X, GROUND + height), color=LEAF, stroke_width=8)
    leaves = VGroup(*[blade((CORN_X + side * .48, GROUND + height * f), 1.15, side * .43)
                      for f, side in zip((.30, .48, .64, .83), (1, -1, -1, 1))])
    tassel = VGroup(*[Line(p(CORN_X, GROUND + height), p(CORN_X + dx, GROUND + height + .32),
                           color=GOLD, stroke_width=3) for dx in (-.24, 0, .24)])
    roots = VGroup(*[root_curve(CORN_X, dx, 1.2) for dx in (-.8, -.42, .42, .8)])
    return VGroup(VGroup(stem, leaves, tassel), roots)


def stream_path():
    return path((4.55, .15), (4.96, -.42), (5.42, -1.19), (6.10, -2.55),
                color=WATER, width=21)


def farm():
    """The same landmarks in every wide shot."""
    sky = slab(12.8, 3.25, 0, 1.85, GREY, .44)
    earth = slab(12.8, 3.24, 0, -1.42, SOIL_DARK, .96)
    surface = Line(p(-6.4, GROUND), p(6.4, GROUND), color=SOIL, stroke_width=4)
    woods = VGroup(*[Triangle(color=LEAF, fill_color=LEAF, fill_opacity=.24, stroke_width=2)
                     .scale(.46 + .08 * (i % 2)).move_to(p(3.1 + i * .48, .74)) for i in range(5)])
    pairs = VGroup(*[gas_pair(q, .70) for q in [(-5.65, 2.95), (-3.85, 2.46), (-1.9, 3.04),
                                               (-.26, 2.53), (1.61, 3.02), (3.61, 2.25), (5.2, 2.99),
                                               (-5.36, .99), (-5.24, -.78)]])
    stream = stream_path().set_stroke(opacity=.75)
    pool = soil_pool()
    return VGroup(sky, earth, surface, stream, woods, pairs, pool)


def soil_pool():
    return shape([(-2.65, -2.15), (1.98, -2.15), (2.43, -2.45), (1.77, -2.83),
                  (-2.49, -2.83), (-2.92, -2.54)], WATER, .42)


def small_pool_dots():
    return VGroup(*[atom(q, halo=False, radius=.085) for q in [(-2.35, -2.49), (-1.75, -2.63),
                                                              (.28, -2.43), (.82, -2.62), (1.61, -2.46)]])


def deer(center, scale=1, resting=False):
    """White-tailed deer facing the soybean, with a distinct head for browsing."""
    body = Ellipse(width=2.46, height=.99, color=DEER, fill_opacity=.78, stroke_width=3)
    neck = shape([(-1.62, .55), (-1.27, .61), (-.61, .22), (-.91, -.36),
                  (-1.30, -.10)], DEER, .92)
    head = VGroup(
        blade((-1.61, .53), .72, .14, .96, .38, DEER),
        blade((-1.46, .83), .50, .9, .90, .18, DEER),
        Dot(p(-1.75, .56), radius=.042, color=BG),
    )
    tail = shape([(1.05, .19), (1.55, .58), (1.42, .25), (1.15, -.03)], TEXT)
    legs = VGroup()
    for x in (-.70, -.45, .55, .80):
        if resting:
            legs.add(shape([(x - .13, -.26), (x + .12, -.32), (x + .27, -.58),
                            (x + .54, -.65), (x + .54, -.76), (x + .08, -.69)], DEER, .82))
        else:
            legs.add(shape([(x - .14, -.22), (x + .16, -.26), (x + .06, -.66),
                            (x + .04, -1.12), (x - .10, -1.12), (x - .15, -.65)], DEER, .81))
    g = VGroup(legs, neck, body, tail, head).scale(scale).shift(p(*center))
    return g


def protein(at, size=30):
    return boxed_label("protein", color=BLUE, size=size, pad=.23, fill_opacity=.24).move_to(p(*at))


def leaf_detail(kind="soy"):
    angle = .05 if kind == "soy" else .24
    leaf = blade((0, .55), 10.1, angle, .29, 3.82 if kind == "soy" else 3.23)
    vein = path((-4.40, .35), (-2.95, .46), (-1.55, .51), color=LEAF, width=5)
    branches = VGroup(*[path((x, .43), (x + .43, .82), (x + .57, 1.19), color=LEAF, width=2.75)
                        for x in (-3.44, -2.60)])
    far_veins = VGroup(path((1.36, .65), (3.07, .73), (4.36, .77), color=LEAF, width=5),
                       path((2.21, .67), (2.76, 1.22), (3.03, 1.54), color=LEAF, width=2.7))
    veins = VGroup(vein, branches, far_veins).rotate(angle - .05, about_point=p(0, .55))
    return VGroup(leaf, veins)


LEAF_TILE = (0, .6)
LEAF_DOCK = (0, -.035)


def leaf_block():
    block = protein(LEAF_TILE, 34)
    block[0].stretch_to_fit_height(1.51).shift(DOWN * .30)
    return block


def leaf_protein(kind):
    return VGroup(leaf_detail(kind), leaf_block(), atom(LEAF_DOCK, radius=.16))


def forest():
    """The same forest floor for prediction, breakdown and return to soil."""
    recess = slab(12.8, 3.55, 0, 1.47, LEAF, .105)
    ground = slab(12.8, 2.56, 0, -1.60, SOIL_DARK)
    canopy = VGroup()
    for i, x in enumerate((-5.63, -3.76, 3.28, 5.33)):
        height = (3.27, 2.97, 3.52, 2.91)[i]
        canopy.add(slab(.23, height, x, -.30 + height / 2, SOIL, .8))
        canopy.add(Triangle(color=LEAF, fill_opacity=.25, stroke_width=0)
                   .stretch_to_fit_width(2.32).stretch_to_fit_height(2.32)
                   .move_to(p(x, 2.03 + .09 * (i % 2))))
    return VGroup(recess, ground, canopy)


def litter(color=SOIL):
    return VGroup(*[blade(q, w, a, .67, color=color) for q, w, a in [
        ((-4.25, -.64), .75, .21), ((-3.03, -.88), .62, -.26), ((-1.83, -.79), .62, .21),
        ((1.43, -.82), .60, .27), ((2.53, -.71), .79, -.24), ((3.63, -.93), .73, .18),
        ((4.31, -.64), .53, -.29)]])


def forest_deer():
    body = deer((-.22, .29), 1.78, resting=True)
    body[4].rotate(.25).shift(p(.07, -.51))
    body[3].rotate(-.63).shift(p(.05, -.13))
    return body


def predict_backdrop():
    return VGroup(forest(), litter(), forest_deer(), atom(FOREST_ATOM, radius=.145), scope_tag(size=28))


def question_backing():
    return slab(10.35, 1.97, -.875, -2.45, BG, .94)


def predict_timer():
    ring, advance = countdown(center=RING_AT, radius=.96)
    progress = advance.mobject
    face = always_redraw(lambda: AnnularSector(
        inner_radius=.25, outer_radius=.88, angle=TAU * max(progress.get_value(), .001),
        start_angle=PI / 2, arc_center=np.array(RING_AT), color=GOLD,
        fill_opacity=.62, stroke_width=0,
    ))
    return VGroup(face, ring), advance


def threads(cx, cy, width=1.0):
    strands = []
    for i in (-2, -1, 0, 1, 2):
        x = cx + i * .40 * width
        top = (x - .25 * width, cy + .40 - .08 * abs(i))
        fork = (x + .08 * width, cy - .03 - .08 * abs(i))
        strands.append(path(top, fork, (x + .42 * width, cy - .75), color=TEXT, width=2.7))
        strands.append(path(fork, (x - .15 * width, cy - .47), (x - .27 * width, cy - .65),
                            color=TEXT, width=2.1))
    return VGroup(*strands)


def rod(at, angle=0, color=ORANGE, length=.62):
    return RoundedRectangle(width=length, height=length * .39, corner_radius=length * .19,
                            color=color, fill_opacity=.46, stroke_width=3).rotate(angle).move_to(p(*at))


def forest_microbes():
    fungi = threads(-2.40, -1.18, 1.55)
    fungi.add(*threads(-3.80, -1.73, .95), *threads(-.75, -1.72, 1.22))
    bacteria = VGroup(*[rod(q, a) for q, a in [((1.86, -1.62), -.50), ((2.41, -1.83), .35),
                                               ((2.78, -1.35), .60), ((3.38, -1.51), -.27),
                                               ((3.80, -1.22), .24)]])
    bacteria.scale(1.25).shift(p(.26, -.32))
    return fungi, bacteria


def air_pockets(wet=False):
    points = [(-3.8, -1.0), (-3.12, -1.32), (-2.54, -.94), (-1.81, -1.11),
              (-1.12, -1.31), (-.58, -.88), (1.9, -1.0), (3.20, -1.15)]
    return VGroup(*[Ellipse(width=.50 + .13 * (i % 3), height=.24 + .06 * (i % 2),
                            stroke_width=0, fill_color=WATER if wet else TEXT,
                            fill_opacity=.75 if wet else .41).rotate((i % 3 - 1) * .24)
                    .move_to(p(*q)) for i, q in enumerate(points)])


def soil_texture():
    coords = [(-5.4, -1.83), (-4.8, -.85), (-4.5, -2.46), (-3.36, -.78), (-2.7, -1.55),
              (-2.08, -2.52), (-1.7, -.63), (-.78, -1.73), (.42, -1.08), (.58, -2.51),
              (1.48, -1.28), (2.0, -.78), (2.68, -2.54), (3.4, -.53), (3.8, -1.86),
              (4.38, -2.08), (4.8, -.82), (5.61, -1.45), (5.7, -2.68)]
    return VGroup(*[shape([(-.19, -.08), (.10, -.12), (.24, .05), (-.08, .13)], SOIL, .54)
                    .rotate(i * .68).shift(p(*q)) for i, q in enumerate(coords)])


def soil_bed(wet=False):
    sky = slab(12.8, 3.07, 0, 1.91, GREY, .39)
    earth = slab(12.8, 3.25, 0, -1.25, SOIL_DARK)
    water = slab(12.8, 2.45, 0, -1.65, WATER, .34) if wet else soil_pool()
    return VGroup(sky, earth, water, soil_texture())


def rain_bands():
    bands = []
    for row in range(3):
        bands.append(VGroup(*[Line(p(x, 3.23 - .19 * (i % 2)), p(x - .20, 2.57 - .19 * (i % 2)),
                                   color=WATER, stroke_width=4)
                              for i, x in enumerate(np.linspace(-5.70 + row * .15, 4.77 + row * .18, 11))]))
    return bands


def rain_fall(band, surface_y, runtime):
    distance = band.get_bottom()[1] - surface_y - .04
    return Succession(FadeIn(band, run_time=.22),
                      band.animate(run_time=runtime - .45, rate_func=linear).shift(DOWN * distance),
                      FadeOut(band, run_time=.23))


def spill_curve():
    return path((2.10, -2.33), (2.85, -2.72), (3.72, -2.67), (4.35, -2.34),
                color=WATER, width=17)


EXCESS = [(-2.30, -2.41), (-1.90, -2.59), (-1.57, -2.34), (-1.21, -2.61), (-.86, -2.37),
          (-.49, -2.62), (-.14, -2.35), (.19, -2.59), (.59, -2.40), (.98, -2.60), (1.34, -2.36),
          (1.69, -2.59), (2.08, -2.42), (2.54, -2.58), (2.99, -2.69), (3.43, -2.67)]


def field_after_fertilizer():
    return VGroup(farm(), soybean(), corn(), spill_curve(),
                  VGroup(*[atom(q, halo=False, radius=.095) for q in EXCESS]))


def bay_water():
    body = slab(12.8, 4.80, 0, -.31, WATER, .44)
    surface = path((-6.40, 2.09), (-3.19, 2.11), (.26, 2.06), (3.30, 2.12), (6.40, 2.09),
                   color=WATER, width=5)
    return VGroup(body, surface)


class S00Title(TitleCard):
    LESSON = "Nitrogen for Life"
    TITLE = "Around the Loop, and Out of It"

    def construct(self):
        world = VGroup(farm(), soybean(), corn(), deer((3.89, .72), .43), small_pool_dots()).set_opacity(.25)
        # A solid title backing keeps the farm drawing clear of the chapter type.
        backing = slab(11.65, 2.17, 0, .04, BG).set_z_index(1)
        tracked = atom((-3.41, 1.91), radius=.14).set_z_index(2)
        self.add(world, backing, tracked, scope_tag(size=28).set_z_index(2))
        lesson = T(self.LESSON.upper(), 28, GOLD).move_to(p(0, .70)).set_z_index(2)
        title = T(self.TITLE, 49, TEXT, font=TITLE_FONT).move_to(p(0, -.03)).set_z_index(2)
        rule = Line(p(-1.10, -.74), p(1.10, -.74), color=GOLD, stroke_width=4).set_z_index(2)
        self.play(FadeIn(lesson), run_time=.40)
        self.play(FadeIn(title), Create(rule), run_time=.70)
        self.finish()


class S01Hook(SpokenScene):
    def construct(self):
        self.at("Follow one nitrogen atom")
        leaf = leaf_detail()
        tracked = atom(LEAF_DOCK, radius=.16)
        self.add(tracked, scope_tag(size=28))
        self.play(GrowFromCenter(leaf[0]), run_time=1.49)
        self.bring_to_front(tracked)
        self.at("Once it is part")
        self.play(LaggedStart(*[Create(vein) for vein in leaf[1]], lag_ratio=.22),
                  leaf[0].animate.set_fill(LEAF, .43), run_time=1.48)
        self.at("is it there")
        question = question_card("Once it is in a leaf, is it there for good?", size=32)
        question_base = slab(10.3, .92, -.42, -2.94, SOIL, .37)
        self.play(FadeIn(question_base), run_time=.55)
        self.play(FadeIn(question), run_time=.54)
        self.at("keep on moving")
        self.play(leaf[0].animate.set_fill(LEAF, .29), run_time=1.01)
        self.finish()


class S02Link(SpokenScene):
    def construct(self):
        self.add(farm(), soybean(), corn(), small_pool_dots(), scope_tag(size=28))
        pair = gas_pair(SKY_AT, 1.18, tracked=True)
        self.at("nitrogen gas stayed")
        self.play(FadeIn(pair), run_time=.50)
        self.at("locked until")
        route = path(SKY_AT, (-5.27, 1.51), (-4.61, .04), NODULE)
        # Move by the tracked dot so it aligns with the nodule, even with the halo.
        route.shift(pair.get_center() - p(*SKY_AT))
        self.play(MoveAlongPath(pair, route, rate_func=linear), run_time=1.50)
        self.at("opened it")
        self.clear()
        pair = gas_pair((-.98, .14), 3.45, tracked=True)
        self.add(nodule_detail(), pair, scope_tag(size=28))
        tracked, partner = open_pair(self, pair)
        self.at("Now follow one atom")
        self.play(partner.animate.shift(RIGHT * .77 + DOWN * .49),
                  tracked.animate.shift(LEFT * .36 + UP * .34), run_time=1.65)
        self.finish()


class S03Leaf(SpokenScene):
    def construct(self):
        base, soy, corn_crop = farm(), soybean(), corn()
        tag = scope_tag(size=28)
        self.add(base, soy, corn_crop, small_pool_dots(), tag)
        pair = gas_pair(SKY_AT, 1.18, tracked=True)
        self.at("Here is our atom")
        self.add(pair)
        self.at("one half")
        route = path(SKY_AT, (-5.18, 1.64), (-4.63, .12), NODULE)
        route.shift(pair.get_center() - p(*SKY_AT))
        self.play(MoveAlongPath(pair, route, rate_func=linear), run_time=2.56)
        self.at("A nodule changes it")
        self.clear()
        pair = gas_pair((-.98, .14), 3.45, tracked=True)
        self.add(nodule_detail(), pair, tag)
        tracked, partner = open_pair(self, pair)
        self.at("usable nitrogen")
        nodule_label = T("Nodule", 32, TEXT).move_to(p(3.24, .90))
        self.play(FadeIn(nodule_label), tracked.animate.shift(LEFT * .67 + UP * .61), run_time=.89)
        self.clear()
        tracked = atom(NODULE, radius=.15)
        partner = atom((-3.16, -.98), radius=.12, halo=False)
        self.add(base, soy, corn_crop, small_pool_dots(), tracked, partner, tag)
        through_stem = path(tuple(tracked[0].get_center()[:2]), (-3.40, -.41), (SOY_X, .19))
        self.play(MoveAlongPath(tracked, through_stem), run_time=.96)
        self.at("The plant builds")
        stem_route = path((SOY_X, .19), (SOY_X, .84), (-2.97, 1.39), SOY_LEAF)
        self.play(MoveAlongPath(tracked, stem_route), run_time=1.00)
        self.clear()
        detail = leaf_detail()
        tile = leaf_block()
        tracked = atom((-1.12, -.58), radius=.16)
        self.add(detail, tag)
        self.play(tracked.animate.move_to(p(*LEAF_DOCK)), run_time=.69)
        self.play(FadeIn(tile), run_time=.50)
        self.bring_to_front(tracked)
        self.finish()


class S04Deer(SpokenScene):
    def construct(self):
        tag = scope_tag(size=28)
        browse_step = LEFT * .25
        self.add(leaf_protein("soy"), tag)
        self.at("deer wanders over")
        self.clear()
        animal = deer((3.90, 1.06), .86)
        tracked = atom(SOY_LEAF, radius=.105)
        self.add(farm(), soybean(), corn(), animal, tracked, tag)
        self.play(animal.animate.shift(LEFT * 4.51), run_time=.94, rate_func=linear)
        self.at("eats the leaf")
        bite = animal[4][0].get_center() + browse_step
        self.play(animal.animate.shift(browse_step), tracked.animate.move_to(bite), run_time=.54)
        self.at("The deer digests")
        self.clear()
        cutaway = deer((.17, .48), 2.72)
        cutaway[2].set_fill(DEER, .25)
        cutaway[1].set_fill(DEER, .35)
        abdomen = (-.95, .67)
        tile = protein(abdomen, 34)
        tracked = atom((-.95, -.13), radius=.15)
        self.add(cutaway, tile, tracked, tag)
        pieces = VGroup(*[RoundedRectangle(width=.33, height=.34, corner_radius=.05, color=BLUE,
                                           fill_opacity=.48, stroke_width=2).rotate(i * .32)
                          .move_to(p(-1.80 + i * .44, .74 + .16 * (i % 2))) for i in range(5)])
        self.play(FadeOut(tile), cutaway[2].animate.set_fill(DEER, .47), run_time=.48)
        self.play(LaggedStart(*[GrowFromCenter(piece) for piece in pieces], lag_ratio=.12),
                  run_time=1.27)
        self.at("Our atom becomes")
        leg_dock = (1.86, -.93)
        leg_tile = RoundedRectangle(width=.70, height=.70, corner_radius=.12,
                                    color=BLUE, fill_opacity=.37, stroke_width=3).move_to(p(*leg_dock))
        leg_label = T("Protein", 31, TEXT).move_to(p(3.72, -1.12))
        route = path((-.95, -.13), (.01, .13), (1.23, -.05), leg_dock)
        self.play(MoveAlongPath(tracked, route),
                  LaggedStart(*[FadeOut(piece, shift=p(.35, -.18)) for piece in pieces], lag_ratio=.13),
                  cutaway[2].animate.set_fill(DEER, .28), run_time=1.95)
        self.play(FadeIn(leg_tile), FadeIn(leg_label), run_time=.61)
        self.bring_to_front(tracked)
        self.at("Animals get nitrogen")
        self.clear()
        animal = deer((-.61, 1.06), .86)
        soy = soybean()
        self.add(farm(), soy, corn(), animal, tag)
        rule = caption("Animals get nitrogen by eating.", size=32, y=-3.38)
        self.play(FadeIn(rule), run_time=.92)
        self.at("eating plants")
        eaten_leaf = soy[4][3]
        bite = animal[4][0].get_center() + browse_step
        self.play(eaten_leaf.animate.move_to(bite).set_opacity(0),
                  animal.animate.shift(browse_step), run_time=1.20)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        woods, leaves, body, tracked, tag = predict_backdrop()
        standing = deer((-.22, .74), 1.78)
        canopy_leaves = litter(LEAF).shift(UP * 1.36)
        card = question_card(QUESTION, OPTIONS, **QUESTION_STYLE)
        self.add(woods, canopy_leaves, standing, tag)
        self.at("Later")
        self.play(ReplacementTransform(canopy_leaves, leaves),
                  ReplacementTransform(standing, body), run_time=1.82)
        self.play(FadeIn(tracked), run_time=.55)
        self.at("Is its nitrogen gone")
        self.play(FadeIn(question_backing()), FadeIn(card.question), run_time=.74)
        self.at("or not")
        self.play(LaggedStart(*[FadeIn(option) for option in card.chips], lag_ratio=.26), run_time=.84)
        self.at("Pause and decide")
        ring, _ = predict_timer()
        self.play(FadeIn(ring), run_time=.63)
        self.finish()


class S06Pause(PredictPause):
    QUESTION = QUESTION
    OPTIONS = OPTIONS
    CARD = QUESTION_STYLE
    RING_AT = RING_AT

    def backdrop(self):
        return VGroup(predict_backdrop(), question_backing())

    def construct(self):
        self.add(self.backdrop(), question_card(self.QUESTION, self.OPTIONS, **self.CARD))
        ring, run = predict_timer()
        self.add(ring)
        self.play(run)


class S07Reveal(SpokenScene):
    def construct(self):
        self.add(predict_backdrop())
        answer = T("Not gone", 38, GREEN, weight=BOLD).move_to(p(0, 2.67)).set_z_index(2)
        answer_back = slab(7.34, 1.11, 0, 2.61, LEAF, .25).set_z_index(1)
        self.at("No it is")
        self.play(FadeIn(answer_back), FadeIn(answer), run_time=.70)
        self.at("Decomposers go to work")
        fungi, bacteria = forest_microbes()
        self.play(LaggedStart(*[Create(s) for s in fungi], lag_ratio=.10), run_time=2.08)
        self.at("A decomposer")
        self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * 1.17 + UP * .42) for b in bacteria],
                              lag_ratio=.20), run_time=1.57)
        self.at("such as a fungus")
        names = T("Decomposers: fungi and bacteria", 34, TEXT).move_to(p(0, 2.67)).set_z_index(2)
        names_back = slab(names.width + .70, .85, 0, 2.67, BG).set_z_index(1)
        self.play(swap(answer, names, run_time=1.18), Transform(answer_back, names_back, run_time=.53))
        self.at("breaks down dead")
        definition = caption("A decomposer breaks down dead things and wastes.", size=30, y=-3.22)
        self.play(FadeIn(definition), run_time=.95)
        self.finish()


class S08Soil(SpokenScene):
    def construct(self):
        woods, leaves, body, tracked, tag = predict_backdrop()
        fungi, bacteria = forest_microbes()
        droppings = VGroup(*[Dot(p(2.6 + dx, -.45 + dy), radius=.10, color=SOIL)
                             for dx, dy in [(-.15, -.09), (0, .04), (.16, -.08), (.27, .11)]])
        self.add(woods, leaves, fungi, bacteria, body, droppings, tracked, tag)
        self.at("break down the deer's body")
        self.play(body.animate.set_opacity(.23),
                  Create(threads(-.45, -1.17)), run_time=1.67)
        self.at("its droppings")
        self.play(FadeOut(droppings), FadeOut(body), run_time=1.62)
        self.at("Our atom returns")
        water = soil_pool()
        route = path(FOREST_ATOM, (-.53, -.48), (-.88, -1.49), SOIL_ATOM)
        self.play(FadeIn(water), MoveAlongPath(tracked, route, rate_func=linear), run_time=2.69)
        self.at("one green dot")
        self.play(Indicate(tracked, color=GREEN, scale_factor=1.34), run_time=1.38)
        self.finish()


class S09Corn(SpokenScene):
    def construct(self):
        tag = scope_tag(size=28)
        tracked = atom(SOIL_ATOM, radius=.145)
        self.add(farm(), soybean(), corn(), tracked, tag)
        self.at("A corn root")
        self.wait(.52)
        self.clear()
        bed = soil_bed()
        pivot = p(CORN_X, GROUND)
        crop = corn().scale(1.42, about_point=pivot)
        crop[1].set_stroke(width=8)
        root_tip = path((-.13, -1.50), (-.38, -1.93), SOIL_ATOM, color=SOIL, width=9)
        self.add(bed, crop, tracked, tag)
        self.play(Create(root_tip), run_time=.88)
        self.at("takes it up")
        root_route = path(SOIL_ATOM, (-.13, -1.50), (.28, -.71), (CORN_X, GROUND))
        self.play(MoveAlongPath(tracked, root_route), run_time=1.66)
        self.at("Same atom")
        same = T("Same atom, second plant", 34, TEXT).move_to(p(-3.04, 2.63))
        self.play(FadeIn(same), tracked.animate.move_to(p(CORN_X, 1.06)),
                  crop[0][1].animate.set_fill(LEAF, .75), run_time=1.63)
        self.at("The corn builds")
        leaf_route = path((CORN_X, 1.06), (CORN_X, 1.88), (.32, 2.02))
        self.play(MoveAlongPath(tracked, leaf_route), FadeOut(same), run_time=1.32)
        self.at("brand new protein")
        self.clear()
        detail = leaf_detail("corn")
        tile = leaf_block()
        tracked = atom((-1.17, -.74), radius=.16)
        self.add(detail, tag)
        self.play(tracked.animate.move_to(p(*LEAF_DOCK)), run_time=.72)
        self.play(FadeIn(tile), run_time=.64)
        self.bring_to_front(tracked)
        self.finish()


def form_label(form, at):
    return T(f"usable form {form}", 28, GREEN).move_to(p(*at))


def oxygen_label():
    return T("oxygen", 30, TEXT).move_to(p(-3.10, -.40))


def oxygen_bacteria():
    return VGroup(rod((.10, -1.75), .18, length=1.26),
                  rod((.75, -2.42), -.34, length=.88))


def oxygen_badge():
    return T("Bacteria that need oxygen", 30, TEXT).move_to(p(.35, .90))


def soil_forms():
    return (atom(FORM_1_OTHER, halo=False), atom(FORM_2, radius=.145),
            form_label(1, (-4.16, -2.68)), form_label(2, (2.55, -2.67)))


FORM_2_OTHER = (2.66, -2.13)


class S10Back(SpokenScene):
    def construct(self):
        tag = scope_tag(size=28)
        self.add(leaf_protein("corn"), tag)
        self.at("the corn plant dies")
        self.clear()
        crop = corn()
        tracked = atom(CORN_LEAF, radius=.14)
        self.add(farm(), soybean(), crop, tracked, tag)
        pivot = p(CORN_X, GROUND)
        self.play(crop[0].animate.rotate(1.16, about_point=pivot).set_color(SOIL),
                  tracked.animate.rotate(1.16, about_point=pivot), run_time=1.62)
        self.at("Decomposers return")
        fungi = threads(-.50, -.23, .90)
        detritus = VGroup(rod((-.96, -.73), .22), rod((.38, -.58), -.40))
        self.play(LaggedStart(*[Create(fragment) for fragment in fungi], lag_ratio=.08),
                  FadeIn(detritus), FadeOut(crop[0]), run_time=1.62)
        route = path(tuple(tracked.get_center()[:2]), (-.65, -.37), (-.75, -1.34), (-1.6, -2.10))
        self.play(MoveAlongPath(tracked, route, rate_func=linear), run_time=1.44)
        self.at("usable form")
        self.clear()
        bed = soil_bed()
        still_form_1, _, form_1_label, form_2_label = soil_forms()
        tracked.move_to(p(-1.6, -2.10))
        self.add(bed, tag, still_form_1, form_1_label, tracked)
        temporary = form_label(1, (-1.32, -2.67))
        self.play(FadeIn(temporary), run_time=.45)
        self.at("soil with oxygen")
        pockets = air_pockets()
        self.play(LaggedStart(*[GrowFromCenter(hole) for hole in pockets], lag_ratio=.10), run_time=.68)
        self.play(FadeIn(oxygen_label()), run_time=.48)
        self.at("other bacteria change")
        self.play(FadeIn(oxygen_bacteria()), FadeIn(oxygen_badge()), run_time=.48)
        route = path((-1.6, -2.10), (-.72, -1.83), (.10, -1.75))
        self.play(MoveAlongPath(tracked, route), FadeOut(temporary), run_time=.93)
        self.at("a second usable form")
        release = path((.10, -1.75), (.81, -1.79), FORM_2)
        extra = atom(FORM_2_OTHER, halo=False)
        self.play(MoveAlongPath(tracked, release), FadeIn(extra, shift=p(1.15, .14)), run_time=.87)
        self.play(FadeIn(form_2_label), run_time=.48)
        self.finish()


class S10bGas(SpokenScene):
    def construct(self):
        bed = soil_bed()
        pockets = air_pockets()
        oxygen, oxygen_users, oxygen_title = oxygen_label(), oxygen_bacteria(), oxygen_badge()
        form_1, tracked, form_1_label, form_2_label = soil_forms()
        extra = atom(FORM_2_OTHER, halo=False)
        tag = scope_tag(size=28)
        self.add(bed, pockets, oxygen, oxygen_users, oxygen_title, form_1, tracked,
                 extra, form_1_label, form_2_label, tag)
        self.at("heavy rain soaks")
        rain = rain_bands()
        self.play(FadeOut(oxygen), FadeOut(oxygen_users), FadeOut(oxygen_title), run_time=.38)
        surface_y = bed[1].get_top()[1]
        self.play(LaggedStart(*[rain_fall(band, surface_y, 1.95) for band in rain], lag_ratio=.20),
                  Transform(pockets, air_pockets(wet=True)), run_time=1.61)
        self.at("little oxygen")
        soaked = slab(12.8, 2.52, 0, -1.63, WATER, .33).set_z_index(-1)
        puddle = shape([(-5.70, .41), (-4.19, .41), (-3.51, .28), (-2.42, .21), (-1.29, .24),
                        (.01, .39), (2.76, .41), (3.87, .53), (5.14, .51), (6.18, .36),
                        (5.28, .13), (1.62, .10), (-2.41, .06), (-5.78, .19)], WATER, .74)
        bed[1].set_z_index(-2)
        self.play(FadeIn(soaked), FadeIn(puddle), run_time=.88)
        low = T("Soggy soil: little oxygen", 34, TEXT).move_to(p(-1.6, 1.85))
        self.play(FadeIn(low), run_time=.56)
        self.at("Different bacteria")
        changer = VGroup(rod((3.64, -1.82), -.25, LOW_OXYGEN_BACTERIA, 1.71),
                         rod((4.78, -2.43), .46, LOW_OXYGEN_BACTERIA, 1.28))
        name = T("Other soil bacteria", 30, TEXT).move_to(p(3.88, .95))
        self.play(FadeIn(changer), run_time=.62)
        self.play(FadeIn(name), run_time=.46)
        self.at("that second form")
        route = path(FORM_2, (2.79, -1.96), (3.64, -1.82))
        next_route = path(FORM_2_OTHER, (3.52, -2.36), (4.72, -2.40))
        self.play(MoveAlongPath(tracked, route), MoveAlongPath(extra, next_route),
                  FadeOut(form_2_label), run_time=.78)
        self.at("nitrogen gas")
        pair = gas_pair((3.43, -1.52), 1.64, tracked=True)
        other_pair = gas_pair((4.72, -2.18), 1.18)
        self.play(ReplacementTransform(tracked, pair), ReplacementTransform(extra, other_pair),
                  changer[0].animate.set_fill(LOW_OXYGEN_BACTERIA, .71), run_time=.89)
        self.at("Our atom rises")
        self.play(pair.animate.shift(p(-.59, 1.19)), other_pair.animate.shift(p(.20, 1.10)),
                  FadeOut(name), FadeOut(low), run_time=.68)
        self.clear()
        air = VGroup(farm(), soybean(), corn(), small_pool_dots())
        pair = gas_pair((4.09, .28), 2.40, tracked=True)
        other_pair = gas_pair((4.92, -.30), 1.1)
        self.add(air, pair, other_pair, tag)
        ascent = path((4.09, .28), (3.99, .88), (3.71, 1.91), AIR_RETURN)
        ascent.shift(pair.get_center() - p(4.09, .28))
        self.play(MoveAlongPath(pair, ascent, rate_func=linear),
                  MoveAlongPath(other_pair, path((4.92, -.30), (5.21, 1.16), (4.94, 2.64)),
                                rate_func=linear), run_time=1.49)
        self.finish()


# A route through the stages, rather than a plot or a time scale.
CYCLE_STOPS = [
    ("Air", GREY), ("Nodule", ORANGE), ("Soybean leaf", GREEN), ("Deer", DEER),
    ("Decomposers", ORANGE), ("Soil", WATER), ("Corn", GREEN), ("Decomposers", ORANGE),
    ("Usable form 1", GREEN), ("Soil with oxygen", TEXT), ("Usable form 2", GREEN),
    ("Soggy soil", WATER), ("Air", GREY),
]


def cycle_pos(index):
    angle = PI / 2 + TAU * index / (len(CYCLE_STOPS) - 1)
    return p(5.31 * np.cos(angle), .22 + 2.25 * np.sin(angle))


def cycle_segment(start, end, color=GREEN, width=6):
    points = [cycle_pos(x) for x in np.linspace(start, end, 21)]
    return VMobject(stroke_color=color, stroke_width=width).set_points_smoothly(points)


def cycle_snapshot():
    panel = slab(12.8, 5.40, 0, .06, "#1B2835").set_z_index(-2)
    track = cycle_segment(0, 12, SOIL, 5)
    stops = VGroup(*[Dot(cycle_pos(i), radius=.083, color=col)
                     for i, (_, col) in enumerate(CYCLE_STOPS[:-1])])
    return VGroup(panel, track, stops)


def cycle_names(start, end):
    names = []
    for name, color in CYCLE_STOPS[start:end]:
        if names:
            names.append(T("→", 28, GREY))
        names.append(T(name, 28, color if color != GREY else TEXT))
    return VGroup(*names).arrange(RIGHT, buff=.23).move_to(p(0, -.42))


def follow_cycle(tracked, route, start_color, end_color, change=.0, return_at=None):
    route = route.copy()

    def travel(glyph, progress):
        glyph.move_to(route.point_from_proportion(progress))
        color_progress = np.clip((progress - change) * 6, 0, 1)
        if return_at is not None:
            color_progress *= 1 - np.clip((progress - return_at) * 6, 0, 1)
        glyph[0].set_color(interpolate_color(ManimColor(start_color), ManimColor(end_color), color_progress))

    return UpdateFromAlphaFunc(tracked, travel, rate_func=linear)


class S11Cycle(SpokenScene):
    def construct(self):
        base = cycle_snapshot()
        segment_1 = cycle_segment(0, 4)
        segment_2 = cycle_segment(4, 8)
        segment_3 = cycle_segment(8, 11)
        segment_4 = cycle_segment(11, 12)
        self.add(base, scope_tag(size=28))
        tracked = atom(tuple(cycle_pos(0)[:2]), GREY, .13)
        note = T("1 atom", 33, TEXT, weight=BOLD).move_to(p(-5.26, 3.18))
        self.add(tracked, note)
        self.at("from the air")
        names = cycle_names(0, 4)
        self.play(Create(segment_1), follow_cycle(tracked, segment_1, GREY, GREEN, .26),
                  FadeIn(names), run_time=1.06)
        self.at("through the soil")
        next_names = cycle_names(4, 8)
        self.play(Create(segment_2), follow_cycle(tracked, segment_2, GREEN, GREEN),
                  swap(names, next_names, run_time=1.38), run_time=1.58)
        self.at("back to the air")
        next_form = cycle_names(8, 11)
        soggy = cycle_names(11, 13)
        self.remove(next_names)
        self.add(next_form)
        self.play(Create(segment_3), follow_cycle(tracked, segment_3, GREEN, GREEN), run_time=1.33)
        self.remove(next_form)
        self.add(soggy)
        self.play(Create(segment_4), follow_cycle(tracked, segment_4, GREEN, GREY, .30), run_time=1.10)
        title = T("Nitrogen cycle", 42, TEXT, weight=BOLD).move_to(p(0, 1.02))
        tips = VGroup(direction_tip(segment_1, GREEN, .71), direction_tip(segment_2, GREEN, .66),
                      direction_tip(segment_3, GREEN, .73))
        self.play(FadeIn(title), FadeIn(tips), run_time=.67)
        self.at("At every step")
        form_change = T("Changed form", 29, GREEN).move_to(p(-2.74, 3.18))
        gas = gas_pair((-.63, -.54), 3.64, tracked=True)
        usable = atom((0, -.54), GREEN, radius=.40)
        self.play(FadeOut(soggy), FadeOut(tracked), FadeIn(form_change), run_time=.36)
        self.play(GrowFromCenter(gas), run_time=.71)
        self.play(ReplacementTransform(gas, usable), run_time=1.19)
        self.at("never made")
        conservation = T("Never made, never destroyed", 29, TEXT).move_to(p(1.85, 3.18))
        emphasis = slab(11.38, .59, -.43, 3.18, WATER, .24)
        emphasis.set_z_index(-1)
        self.play(FadeIn(emphasis), FadeIn(conservation), run_time=.99)
        self.finish()


def fertilizer():
    sack = shape([(-.93, -.73), (.72, -.67), (.94, .49), (.61, .76), (-.69, .74), (-.88, .48)],
                 SOIL, .98, 3).rotate(-.25).move_to(p(-1.10, 1.84))
    lip = Line(p(-.39, 2.19), p(-.14, 2.08), color=TEXT, stroke_width=6)
    return VGroup(sack, lip)


class S12Leak(SpokenScene):
    def construct(self):
        field, soy, crop = farm(), soybean(), corn()
        tag = scope_tag(size=28)
        self.add(field, soy, crop, tag)
        self.at("Now a second case")
        bag = fertilizer()
        self.play(FadeIn(bag, shift=RIGHT * .5), run_time=1.19)
        self.at("far more fertilizer")
        label = T("Fertilizer", 30, TEXT).move_to(bag[0])
        self.play(FadeIn(label), run_time=.45)
        positions = [(-1.77 + i * .20, .56 - .24 * (i % 3)) for i in range(len(EXCESS))]
        dots = [atom(q, halo=False, radius=.095) for q in positions]
        spill_from_bag = LaggedStart(*[FadeIn(dot, shift=p(.54, -.65)) for dot in dots],
                                    lag_ratio=.10)
        self.play(spill_from_bag, run_time=1.26)
        self.at("corn can take up")
        excess_caption = caption("More than the corn can take up", size=31, y=-3.43)
        captured = VGroup(*[atom(q, halo=False, radius=.095) for q in [(.5, -.76), (1.43, -.83)]])
        self.add(captured)
        self.play(*[dot.animate.move_to(p(CORN_X, .97 + .25 * i)) for i, dot in enumerate(captured)],
                  FadeOut(label), FadeOut(bag), FadeIn(excess_caption), run_time=1.05)
        self.play(FadeOut(captured), run_time=.39)
        self.at("The pool")
        self.play(LaggedStart(*[dot.animate.move_to(p(*q)) for dot, q in zip(dots[:13], EXCESS[:13])],
                              lag_ratio=.05), run_time=1.63)
        self.at("then overflows")
        self.play(Create(spill_curve()), *[dot.animate.move_to(p(*q)) for dot, q in zip(dots[13:], EXCESS[13:])],
                  run_time=.84)
        self.finish()


def watershed():
    land = slab(12.8, 5.6, 0, .2, SOIL_DARK)
    shore = shape([(2.65, 3.0), (3.34, 2.27), (3.01, 1.57), (3.61, .82), (3.19, .12),
                   (3.76, -.59), (3.48, -1.18), (4.02, -1.78), (4.03, -2.60), (6.4, -2.60),
                   (6.4, 3.0)], WATER, .56)
    stream = path((-5.46, 1.57), (-4.33, 1.02), (-3.47, .94), (-2.48, .14), (-1.65, .21),
                  (-.57, .59), (.76, .17), (1.79, -.73), (3.49, -.39), color=WATER, width=18)
    return VGroup(land, shore, stream)


class S13Rain(SpokenScene):
    def construct(self):
        field, soy, crop, overflow, extras = field_after_fertilizer()
        tag = scope_tag(size=28)
        self.add(field, soy, crop, overflow, extras, tag)
        self.at("heavy rain falls")
        self.play(LaggedStart(*[rain_fall(band, GROUND, 2.13) for band in rain_bands()], lag_ratio=.16),
                  run_time=2.36)
        self.at("Water moving over")
        over = Arrow(p(-1.06, .48), p(4.46, .48), buff=0, stroke_width=5, color=WATER)
        through = Arrow(p(.15, -.18), p(2.43, -1.79), buff=0, stroke_width=5, color=WATER)
        self.play(LaggedStart(GrowArrow(over), GrowArrow(through), lag_ratio=.40), run_time=1.39)
        self.at("carries the extra")
        stream = field[3]
        landings = [stream.point_from_proportion(.04 + .94 * i / (len(EXCESS) - 1))[:2]
                    for i in range(len(EXCESS))]
        routes = [path(q, (max(q[0] + .6, 1.56), -2.31 + .07 * (i % 3)),
                       (3.45, -1.87 + .12 * (i % 3)), landing)
                  for i, (q, landing) in enumerate(zip(EXCESS, landings))]
        self.play(LaggedStart(*[MoveAlongPath(dot, route, rate_func=linear)
                               for dot, route in zip(extras, routes)], lag_ratio=.018), run_time=2.91)
        self.at("The stream flows")
        self.clear()
        chart = watershed()
        self.add(chart, tag)
        label = T("Chesapeake Bay", 34, TEXT).move_to(p(3.77, 1.67))
        directions = Arrow(p(.77, .18), p(3.94, -.38), buff=0,
                           stroke_width=5, max_tip_length_to_length_ratio=.095, color=TEXT)
        marker = atom((-5.46, 1.57), radius=.14, halo=False)
        self.add(marker)
        self.play(MoveAlongPath(marker, chart[2], rate_func=linear), run_time=1.63)
        self.play(GrowArrow(directions), FadeIn(label), run_time=.66)
        self.finish()


def alga(q, size=.13, angle=0):
    return Ellipse(width=1.65 * size, height=size, color=GREEN,
                   stroke_width=1.5, fill_opacity=.75).rotate(angle).move_to(p(*q))


class S14Bloom(SpokenScene):
    def construct(self):
        water = bay_water()
        label = T("Algal bloom", 39, TEXT, weight=BOLD).move_to(p(0, -.86))
        tag = scope_tag(size=28)
        coords = [(-5.80 + i * .46, .87 - .135 * (i % 2)) for i in range(7)]
        nutrients = VGroup(*[atom(q, radius=.10, halo=False) for q in coords])
        initial_algae = VGroup(*[alga(q, .28, a) for q, a in [((-2.20, 1.56), -.25), ((-.57, 1.44), .47),
                                                              ((1.43, 1.59), -.55)]])
        self.add(water, nutrients, initial_algae, tag)
        self.at("extra nitrogen feeds")
        self.play(nutrients.animate.shift(p(2.18, .40)), run_time=1.04)
        bloom = [alga((-5.5 + .48 * (i % 24), 1.77 - .23 * (i // 24) + .06 * (i % 3)),
                      .19 + .04 * (i % 4), i * 1.88) for i in range(72)]
        self.at("an algal bloom")
        self.play(LaggedStart(*[GrowFromCenter(a) for a in bloom[16:40:4]], lag_ratio=.20),
                  FadeOut(nutrients), run_time=.92)
        self.at("fast growth")
        next_algae = bloom[:16] + bloom[17:40] + bloom[40:58]
        next_algae = [a for a in next_algae if a not in bloom[16:40:4]]
        self.play(LaggedStart(*[GrowFromCenter(a) for a in next_algae], lag_ratio=.048), run_time=2.53)
        self.play(FadeIn(label), run_time=.51)
        self.at("near the surface")
        mat = shape([(-6.4, 2.06), (6.4, 2.06), (6.4, 1.15), (4.75, 1.04), (2.8, 1.24),
                     (.76, 1.00), (-1.49, 1.16), (-3.67, .96), (-6.4, 1.10)], GREEN, .53)
        self.play(FadeIn(mat), LaggedStart(*[GrowFromCenter(a) for a in bloom[58:]], lag_ratio=.12),
                  run_time=1.65)
        self.finish()


def farm_loop():
    points = [(-4.73, 2.77), (-5.22, 1.52), (-4.64, -.62), (-3.79, -1.60),
              (-.25, -2.43), (2.81, -1.86), (3.47, -.91), (3.64, 1.12),
              (1.98, 2.31), (-.96, 2.38), (-4.73, 2.77)]
    loop = path(*points, color=GREEN, width=7)
    # Create advances by curve index, so give each short segment the same length.
    samples = np.array([curve(t) for curve in loop.get_curve_functions()
                        for t in np.linspace(0, 1, 64, endpoint=False)] + [loop.get_end()])
    distances = np.r_[0, np.cumsum(np.linalg.norm(np.diff(samples, axis=0), axis=1))]
    spaced = np.linspace(0, distances[-1], 241)
    return loop.set_points_as_corners(np.column_stack([np.interp(spaced, distances, axis)
                                                      for axis in samples.T]))


class S15Rule(SpokenScene):
    def construct(self):
        loop = farm_loop()
        tag = scope_tag(size=28)
        tracked = atom(tuple(loop.get_start()[:2]), GREY, .14).set_z_index(1)
        self.add(farm(), soybean(), corn(), deer((3.82, .78), .51), small_pool_dots(), tag, tracked)
        self.at("nitrogen goes around")
        self.play(Create(loop, rate_func=linear),
                  follow_cycle(tracked, loop, GREY, GREEN, .12, return_at=.55), run_time=3.26)
        self.at("never used up")
        takeaway = caption("Never used up, but it can leave a field", size=31, y=-3.34)
        first_line = caption("Nitrogen is never used up", size=31, y=-3.34)
        self.play(FadeIn(first_line), FadeIn(direction_tip(loop, GREEN, .89)), run_time=.75)
        self.at("water can carry")
        stream_branch = path((.85, -2.46), (2.82, -2.90), (4.06, -2.66), (5.05, -1.17),
                             (5.44, -1.30), (6.17, -2.62), color=WATER, width=9)
        dot = atom((.85, -2.46), radius=.11, halo=False)
        self.play(Create(stream_branch, run_time=2.18),
                  MoveAlongPath(dot, stream_branch.copy(), rate_func=linear, run_time=2.18),
                  swap(first_line, takeaway, run_time=.84))
        self.at("into the bay")
        self.play(FadeIn(direction_tip(stream_branch, WATER)), run_time=.84)
        self.finish()


class S16End(EndCard):
    LINE = "Nitrogen changes form around the loop but is never used up."
