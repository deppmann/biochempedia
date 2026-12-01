"""Two Sides of Every Ecosystem.

Color map: GREEN living things, GOLD nonliving conditions, BLUE fresh water,
TEAL estuary water, PURPLE salt water, RED oysters, TEXT type.
"""
from bp_parts import *

PURPLE = "#A98AE8"
BARK = "#8E674C"
SKY = "#132335"
GROUND = -2.12
FOREST_PLANT_X = (-1.16, .02, 2.73)
RICHMOND, LOWER_JAMES, BAY_MOUTH = -1.85, 1.65, 4.20
QUESTION = "What happens below?"


def point(x, y):
    return np.array([x, y, 0.0])


def shape(vertices, color, opacity=1):
    return Polygon(*[point(*p) for p in vertices], stroke_width=0,
                   fill_color=color, fill_opacity=opacity)


def disk(x, y, r, color):
    return Dot(point(x, y), radius=r, color=color, stroke_width=0)


def oval(x, y, width, height, color, angle=0, opacity=1):
    return Ellipse(width=width, height=height, stroke_width=0, fill_color=color,
                   fill_opacity=opacity).rotate(angle).move_to(point(x, y))


def plate(text, color, x, y, size=32):
    label = boxed_label(text, color, size=size, pad=.22, corner_radius=.12)
    label.box.set_fill(BG, opacity=1)
    label.label.set_color(TEXT)
    return label.move_to(point(x, y))


def oak(x, y, scale=1, crown=GREEN):
    trunk = shape([(-.23, 0), (-.17, 1.66), (.12, 1.66), (.23, 0)], BARK)
    limbs = VGroup(
        Line(point(-.08, 1.12), point(-.72, 1.74), color=BARK, stroke_width=7),
        Line(point(.08, 1.24), point(.68, 1.91), color=BARK, stroke_width=7),
    )
    leaves = VGroup(oval(-.68, 1.90, 1.45, .78, crown, .19),
                    oval(.62, 2.02, 1.63, .89, crown, -.23),
                    oval(-.07, 2.32, 1.82, 1.04, crown, .15),
                    oval(-.28, 2.48, 1.02, .49, "#A1D27B", .15))
    return VGroup(trunk, limbs, leaves).scale(scale, about_point=ORIGIN).shift(point(x, y))


def plant(x, y=GROUND, scale=1):
    stem = Line(ORIGIN, UP * .79, color=GREEN, stroke_width=4)
    leaves = VGroup(oval(-.19, .38, .50, .16, GREEN, -.47),
                    oval(.22, .57, .52, .17, GREEN, .48),
                    oval(-.15, .74, .38, .15, GREEN, -.64))
    return VGroup(stem, leaves).scale(scale, about_point=ORIGIN).shift(point(x, y))


def oyster(x, y, scale=1):
    shell = shape([(-.34, -.20), (-.41, -.02), (-.30, .20), (-.05, .33),
                   (.22, .27), (.36, .04), (.25, -.18), (0, -.27)], RED)
    ribs = VGroup(*[Line(point(0, -.19), point(a, b), color="#9C3C45", stroke_width=2)
                    for a, b in [(-.27, .13), (-.09, .25), (.12, .23), (.25, .09)]])
    return VGroup(shell, ribs).scale(scale, about_point=ORIGIN).shift(point(x, y))


def reef():
    return VGroup(oyster(LOWER_JAMES - .50, -1.99, 1.15),
                  oyster(LOWER_JAMES + .05, -2.08, .95),
                  oyster(LOWER_JAMES + .55, -1.99, 1.13),
                  oyster(LOWER_JAMES, -1.66, 1.15))


CHANNEL_X = [-5.50, -4.95, -4.25, -3.30, -2.25, -.65, 6.62]
CHANNEL_Y = [1.07, .61, .15, -.31, -.53, -.60, -.63]
CHANNEL_DEPTH = [.24, .46, .74, 1.00, 1.42, 1.83, 2.27]


def surface(x):
    return float(np.interp(x, CHANNEL_X, CHANNEL_Y))


def water_band(left, right, color):
    xs = [left, *[x for x in CHANNEL_X if left < x < right], right]
    top = [(x, surface(x)) for x in xs]
    bed = [(x, surface(x) - np.interp(x, CHANNEL_X, CHANNEL_DEPTH)) for x in reversed(xs)]
    return shape(top + bed, color)


def virginia_world(boundary=.15, mountain=0):
    """Schematic Virginia transect with fixed landmarks and a variable mixing front."""
    sky = Rectangle(width=13.24, height=6.95, stroke_width=0, fill_color=SKY,
                    fill_opacity=1).move_to(point(0, .03))
    ridge = shape([(-6.62, .30), (-6.62, 1.62), (-5.84, 2.49 + mountain),
                   (-5.24, 1.99 + .5 * mountain), (-4.57, 1.47), (-3.99, 1.55),
                   (-2.86, .66), (-1.70, .58), (-.50, .10), (1.60, -.26),
                   (2.85, -.38), (4.40, -.61), (6.62, -.63), (6.62, -3.42),
                   (-6.62, -3.42)], "#263F46")
    land = shape([(-6.62, .69), (-6.00, 1.40), (-5.50, 1.07), (-4.80, 1.07),
                  (-3.83, .41), (-2.97, .19), (-2.17, .14), (-1.08, -.20),
                  (.20, -.27), (1.65, -.47), (2.97, -.46), (4.59, -.62),
                  (6.62, -.63), (6.62, -3.42), (-6.62, -3.42)], "#426452")
    bed = shape([(-6.62, -.46), (-5.14, -.19), (-3.85, -.67), (-2.52, -1.18),
                 (-.30, -1.61), (2.13, -1.99), (4.28, -2.24), (6.62, -2.68),
                 (6.62, -3.42), (-6.62, -3.42)], "#514339")
    strata = shape([(-6.62, -2.27), (-4.68, -2.10), (-2.18, -2.42),
                    (.56, -2.71), (3.58, -3.15), (6.62, -3.24), (6.62, -3.42),
                    (-6.62, -3.42)], "#352D30")
    water = VGroup(water_band(-5.50, boundary, "#287FA5"),
                   water_band(boundary, BAY_MOUTH, "#247F81"),
                   water_band(BAY_MOUTH, 6.62, "#6C58A2"))
    waterline = VMobject(stroke_color=BLUE, stroke_width=3, stroke_opacity=.76)
    waterline.set_points_as_corners([point(x, y) for x, y in zip(CHANNEL_X, CHANNEL_Y)])
    forest = VGroup(oak(-5.88, 1.13, .48, "#599D69"), oak(-5.45, 1.24, .55),
                    oak(-4.82, 1.08, .48, "#599D69"), oak(-4.31, .73, .37))
    rocks = VGroup(*[shape([(x - .18, y - .06), (x - .08, y + .12),
                           (x + .15, y + .10), (x + .20, y - .09)], "#82918C")
                     for x, y in [(-5.25, .83), (-4.71, .48), (-4.04, .16), (-3.63, -.04)]])
    world = VGroup(sky, ridge, land, bed, strata, water, waterline, forest, rocks)
    world.ridge, world.water, world.forest = ridge, water, forest
    return world


def course(left, right, color, depth=.20):
    """A visible trace following the stream channel, with a directional highlight."""
    xs = [left, *[x for x in CHANNEL_X if min(left, right) < x < max(left, right)], right]
    xs = sorted(xs, reverse=right < left)
    trace = VMobject(stroke_color=color, stroke_width=19)
    trace.set_points_as_corners([point(x, surface(x) - depth) for x in xs])
    return ShowPassingFlash(trace, time_width=.83)


def sampling_boat(x):
    hull = shape([(-.46, .04), (.48, .04), (.31, -.15), (-.30, -.15)], GOLD)
    cabin = shape([(-.23, .04), (-.23, .23), (.07, .23), (.19, .04)], TEXT)
    windshield = shape([(-.07, .07), (-.07, .19), (.05, .19), (.13, .07)], SKY)
    return VGroup(hull, cabin, windshield).shift(point(x, surface(x) + .03))


def lenses():
    return VGroup(*[Ellipse(width=5.20, height=4.10, color=color, stroke_width=5,
                            fill_color=color, fill_opacity=.07).move_to(point(x, .13))
                    for x, color in [(-2.81, GREEN), (2.81, GOLD)]])


def deer(feeding=False):
    body = oval(-3.42, -.94, 1.73, .89, "#83C167", .07)
    legs = VGroup(*[Line(point(x, -1.10), point(x + dx, GROUND), color=GREEN, stroke_width=8)
                    for x, dx in [(-3.99, -.16), (-3.76, .12), (-3.04, -.05), (-2.83, .15)]])
    tail = oval(-4.24, -.79, .38, .20, GREEN, -.65)
    neck = oval(-2.75, -.62, .43, .86, GREEN, -.52)
    face = oval(-2.43, -.34, .67, .38, GREEN, -.17)
    ear = oval(-2.63, -.11, .15, .37, GREEN, .43)
    eye = disk(-2.30, -.29, .035, BG)
    nose = disk(-2.11, -.40, .054, BG)
    head = VGroup(neck, face, ear, eye, nose)
    if feeding:
        head.rotate(-1.54, about_point=point(-2.86, -.95)).shift(point(.07, -.37))
        neck.stretch_to_fit_height(.98).move_to(point(-2.67, -1.45))
    animal = VGroup(legs, tail, body, head)
    animal.head = head
    return animal


def acorns():
    nuts = VGroup(*[VGroup(oval(x, GROUND + .08, .18, .19, "#B2D180", -.37),
                           oval(x - .025, GROUND + .15, .19, .08, "#52733E", -.37))
                    for x in (-2.21, -1.93)])
    return nuts


def fallen_log():
    wood = RoundedRectangle(width=2.23, height=.63, corner_radius=.20, stroke_width=0,
                            fill_color=BARK, fill_opacity=1).move_to(point(4.68, -1.73))
    end = oval(3.59, -1.73, .29, .62, "#AD805A")
    core = oval(3.59, -1.73, .14, .36, "#79513E")
    caps = VGroup(*[VGroup(oval(x, y - .11, .09, .26, "#B9D995"),
                           oval(x, y, width, .16, GREEN))
                    for x, y, width in [(4.08, -1.13, .45), (4.41, -1.26, .34), (5.15, -1.17, .43)]])
    log = VGroup(wood, end, core, caps)
    log.caps = caps
    return log


def fungal_threads():
    paths = [((3.90, -1.78), (4.16, -1.67), (4.63, -1.79), (4.99, -1.65), (5.46, -1.76)),
             ((4.16, -1.67), (4.07, -1.48), (4.08, -1.40)),
             ((4.63, -1.79), (4.41, -1.54), (4.41, -1.42)),
             ((4.99, -1.65), (5.15, -1.54), (5.15, -1.43)),
             ((4.99, -1.65), (5.22, -1.91), (5.52, -1.88))]
    return VGroup(*[VMobject(stroke_color="#B9E19C", stroke_width=3)
                    .set_points_as_corners([point(*p) for p in path]) for path in paths])


def microorganisms():
    return VGroup(*[disk(x, y, r, "#B9E19C") for x, y, r in [
        (.84, -2.50, .063), (1.08, -2.39, .052), (1.20, -2.60, .072),
        (1.42, -2.47, .062), (1.64, -2.41, .045), (1.75, -2.61, .060),
    ]])


def forest_life(feeding=False):
    animal, log = deer(feeding), fallen_log()
    log[0].set_fill("#83995F")
    cast = VGroup(animal, log, fungal_threads(), acorns()[1], microorganisms())
    cast.animal = animal
    return cast


def grass_tuft(x):
    return VGroup(*[Line(point(x, GROUND), point(x + dx, GROUND + dy),
                         color="#749A62", stroke_width=3)
                    for dx, dy in [(-.16, .18), (-.06, .25), (.04, .22), (.14, .15)]])


def forest_world(thick=False, wet=False):
    """A fixed close-up of the forest in the mountain end of the transect."""
    sky = Rectangle(width=13.24, height=6.90, stroke_width=0,
                    fill_color=SKY, fill_opacity=1)
    back_tree = shape([(-.15, .24), (-.01, 1.38), (-.66, 2.34), (-.51, 2.41),
                       (.18, 1.64), (1.44, 2.37), (1.56, 2.27), (.37, 1.40),
                       (.22, .24)], "#6D5448")
    hills = shape([(-6.62, -.38), (-4.55, .48), (-2.62, .22), (-.55, .65),
                   (1.15, .22), (3.65, .47), (6.62, -.49), (6.62, GROUND),
                   (-6.62, GROUND)], "#263F46")
    soil = shape([(-6.62, GROUND), (6.62, GROUND), (6.62, -3.45), (-6.62, -3.45)],
                 "#433332" if wet else "#725443")
    strata = shape([(-6.62, -2.75), (-4.3, -2.97), (-.12, -2.75), (3.35, -2.97),
                    (6.62, -2.67), (6.62, -3.45), (-6.62, -3.45)], "#393033")
    trees = VGroup(oak(-4.65, GROUND, 1.38, "#5A9A66"),
                   oak(4.72, GROUND, 1.31, "#5A9A66"))
    # Draw canopy leaves in front of the light shafts.
    crowns = VGroup(*[oval(x, y, w, h, col, angle) for x, y, w, h, col, angle in [
        (-4.69, 2.15, 3.76, 1.24, "#48805F", .12),
        (-2.38 if thick else -2.90, 2.27, 3.5 if thick else 2.7, 1.10, "#69A870", -.11),
        (-.33 if thick else -.55, 2.43, 2.95 if thick else 1.95, .98, "#508F63", .10),
        (1.20 if thick else 1.44, 2.40, 2.20 if thick else 1.48, 1.02, "#69A870", -.10),
        (4.77, 2.09, 3.57, 1.39, "#48805F", -.12),
        (4.18, 2.52, 1.83, .56, "#69A870", .12),
    ]]).set_z_index(2)
    for tree in trees:
        tree[2].set_z_index(2)
    plants = VGroup(*[plant(x, scale=scale) for x, scale in zip(FOREST_PLANT_X, (1, 1.07, 1.16))])
    grass = VGroup(grass_tuft(-5.72), grass_tuft(5.67))
    world = VGroup(sky, back_tree, hills, soil, strata, trees, crowns, plants, grass)
    world.soil, world.crowns, world.plants, world.grass = soil, crowns, plants, grass
    return world


def forest_light(thick=False, slant=.0):
    rays = VGroup()
    for i, x in enumerate(FOREST_PLANT_X):
        blocked = thick and i < 2
        radius = .14 if blocked else (.36 if thick else .37)
        bottom = 2.15 if blocked else GROUND - .06
        rays.add(shape([(x - radius, 2.39), (x + radius, 2.39),
                        (x + radius * 1.55 + slant, bottom),
                        (x - radius * 1.55 + slant, bottom)], GOLD, 0 if blocked else .26))
    return rays.set_z_index(1)


def prediction_shade():
    return shape([(-6.62, -1.07), (-4.14, -.88), (-1.65, -.96), (.77, -.88),
                  (3.38, -.99), (6.62, -1.08), (6.62, GROUND), (-6.62, GROUND)],
                 "#0B1623", .57)


def question():
    q = question_card(QUESTION, size=44, color=TEXT).move_to(point(0, .74))
    plate = RoundedRectangle(width=q.width + .70, height=1.15, corner_radius=.14,
                             stroke_width=0, fill_color=BG, fill_opacity=1).move_to(q)
    return VGroup(plate, q).set_z_index(5)


def rain_drops(left, right, top, bottom):
    return VGroup(*[Line(point(x, y), point(x - .13, y - .32), color=BLUE, stroke_width=3)
                    for i, x in enumerate(np.linspace(left, right, 17))
                    for y in [top - (top - bottom) * ((i * 7 % 17) / 17)]])


class S01Hook(SpokenScene):
    def construct(self):
        world = virginia_world()
        bed = reef()
        ghost = oyster(RICHMOND, -1.41, 1.18).set_opacity(.37)
        lower = T("Lower James", 30).move_to(point(LOWER_JAMES, .40))
        richmond = T("Richmond", 30).move_to(point(RICHMOND, .80))
        self.add(world, bed[0], ghost)
        self.at("oysters live in", lead=.55)
        self.play(LaggedStart(*[GrowFromCenter(shell) for shell in bed[1:]], lag_ratio=.48), run_time=2.05)
        self.play(FadeIn(lower), run_time=.45)
        self.at("near Richmond", lead=.36)
        self.play(FadeIn(richmond), run_time=.48)
        fresh_reach = water_band(-2.61, -.99, BLUE).set_fill(opacity=.48)
        self.play(FadeOut(ghost), FadeIn(fresh_reach), run_time=1.36)
        boat = sampling_boat(-4.58)
        self.at("Follow one Virginia")
        self.play(FadeOut(richmond), FadeOut(fresh_reach), FadeIn(boat), run_time=.50)
        route_x = ValueTracker(-4.58)
        boat.add_updater(lambda obj: obj.move_to(sampling_boat(route_x.get_value())))
        self.play(route_x.animate.set_value(3.28), course(-4.55, 3.30, BLUE), run_time=3.72,
                  rate_func=linear)
        boat.clear_updaters()
        bay = T("Chesapeake Bay", 31).move_to(point(4.18, .89))
        self.at("look for both")
        self.play(FadeOut(lower), FadeIn(bay), run_time=.65)
        living, surroundings = lenses()
        self.at("Some clues are alive")
        self.play(FadeIn(living), FadeOut(bay), run_time=1.65)
        self.at("Others are parts")
        self.play(FadeIn(surroundings), course(3.95, .32, TEAL, depth=.41), run_time=1.95)
        self.finish()


class S02Title(TitleCard):
    LESSON = "Land and Water Ecosystems"
    TITLE = "Two Sides of Every Ecosystem"

    def construct(self):
        world = virginia_world()
        veil = Rectangle(width=13.24, height=6.96, stroke_width=0,
                         fill_color=BG, fill_opacity=.84)
        title = T(self.TITLE, 51, font=TITLE_FONT).move_to(UP * 2.39)
        fit(title, max_w=11.6)
        self.add(world, reef(), sampling_boat(3.28), veil, title)
        self.play(course(-3.34, 4.58, TEAL), run_time=1.22)
        self.play(FadeOut(title), run_time=.23)
        self.play(FadeIn(lenses()), run_time=.54)


class S03Biotic(SpokenScene):
    def construct(self):
        vista = virginia_world()
        world = forest_world()
        lights = forest_light()
        animal, log, nuts = deer(), fallen_log(), acorns()
        threads = fungal_threads()
        microbes = microorganisms()
        living, nonliving = lenses().set_z_index(3)
        self.add(vista, living, nonliving)
        self.at("ecosystem includes all")
        self.play(FadeOut(vista), FadeIn(world), FadeOut(nonliving), run_time=1.70)
        envelope = Ellipse(width=11.97, height=4.89, color=GREEN, stroke_width=4,
                           fill_color=GREEN, fill_opacity=.10).move_to(point(0, -.15)).set_z_index(3)
        self.at("living things in a place", lead=0)
        self.play(Transform(living, envelope), run_time=1.45)
        self.at("their non living surroundings")
        self.play(FadeIn(lights), run_time=1.75)
        self.at("includes plants")
        self.play(Indicate(world.plants, color="#C1E69E", scale_factor=1.09), run_time=.70)
        self.at("plants animals", lead=-.55)
        self.play(FadeIn(animal, shift=LEFT * .33), FadeIn(nuts), run_time=.60)
        self.at("animals fungi", lead=-.53)
        self.play(FadeIn(log, shift=UP * .17), run_time=.66)
        self.at("fungi microorganisms", lead=-.40)
        self.play(LaggedStart(*[FadeIn(dot) for dot in microbes], lag_ratio=.20), run_time=1.30)
        focus = Ellipse(width=4.19, height=3.21, color=GREEN, stroke_width=4,
                        fill_color=GREEN, fill_opacity=.25).move_to(point(-3.01, -.83)).set_z_index(3)
        self.at("their interactions")
        self.play(Transform(living, focus), run_time=1.23)
        self.at("deer eat acorns", lead=.48)
        self.play(Transform(animal.head, deer(feeding=True).head),
                  living.animate.set_fill(GREEN, opacity=.05), run_time=1.55)
        self.play(FadeOut(nuts[0]), run_time=.36)
        self.at("fungi spread through")
        fungi_lens = Ellipse(width=3.24, height=2.40, color=GREEN, stroke_width=4,
                              fill_color=GREEN, fill_opacity=.17).move_to(point(4.63, -1.38)).set_z_index(3)
        self.play(Transform(living, fungi_lens),
                  LaggedStart(*[Create(thread) for thread in threads], lag_ratio=.39),
                  log[0].animate.set_fill("#83995F"), run_time=2.42)
        self.play(FadeOut(living), run_time=.61)
        biotic = plate("biotic: living", GREEN, 0, 2.92, 34).set_z_index(4)
        self.at("are biotic factors")
        self.play(FadeIn(biotic), run_time=1.05)
        self.finish()


class S04Abiotic(SpokenScene):
    def construct(self):
        world = forest_world()
        lights = forest_light()
        cast = forest_life(feeding=True)
        animal = cast.animal
        biotic = plate("biotic: living", GREEN, 0, 2.92, 34).set_z_index(4)
        abiotic = plate("abiotic: nonliving", GOLD, 2.46, 2.92, 34).set_z_index(4)
        self.add(world, lights, cast, biotic)
        self.at("nonliving side includes")
        self.play(biotic.animate.shift(LEFT * 2.28), run_time=.88)
        self.at("climate sunlight", lead=-.47)
        self.play(Transform(lights, forest_light(slant=.48)), run_time=1.02)
        droplets = rain_drops(-2.81, 3.04, 1.55, -.38).set_z_index(2)
        self.at("water soil air")
        self.play(FadeIn(droplets, shift=DOWN * .26), run_time=1.08)
        self.play(Rotate(world.grass[1], angle=-.20, about_point=world.grass[1].get_bottom()), run_time=.70)
        nutrients = VGroup(*[disk(x, y, .050, GOLD) for x, y in
                             [(-3.53, -2.38), (-2.86, -2.52), (-2.36, -2.42), (-1.49, -2.55)]])
        self.at("and nutrients")
        self.play(FadeIn(nutrients), run_time=.66)
        self.at("are abiotic factors")
        self.play(FadeIn(abiotic), run_time=1.10)
        self.at("Rain darkens the soil")
        self.play(droplets.animate.shift(DOWN * 1.06),
                  world.soil.animate.set_fill("#433332"), run_time=1.54)
        self.at("sunlight shifts under")
        self.play(FadeOut(droplets, shift=DOWN * .73), Transform(lights, forest_light()), run_time=1.86)
        both = VGroup(*[Ellipse(width=6.96, height=4.29, color=color, stroke_width=4,
                                fill_color=color, fill_opacity=.06).move_to(point(x, -.02))
                        for x, color in [(-2.82, GREEN), (2.82, GOLD)]])
        self.at("Both sides share")
        self.play(FadeIn(both), Transform(animal.head, deer().head), run_time=1.06)
        self.play(both[0].animate.shift(RIGHT * 1.48), both[1].animate.shift(LEFT * 1.48), run_time=1.84)
        self.at("either side can matter", lead=-.08)
        self.play(FadeOut(both), FadeOut(biotic), FadeOut(abiotic), FadeOut(nutrients), run_time=1.02)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        world, lights = forest_world(wet=True), forest_light()
        self.add(world, lights, forest_life())
        self.at("forest canopy grows", lead=.70)
        self.play(Transform(world.crowns, forest_world(thick=True, wet=True).crowns), run_time=4.15)
        self.at("Less sunlight reaches", lead=.58)
        filtered = forest_light(thick=True)
        blocked_fade = squish_rate_func(smooth, 0, .60)
        self.play(Transform(lights[0], filtered[0], rate_func=blocked_fade),
                  Transform(lights[1], filtered[1], rate_func=blocked_fade),
                  Transform(lights[2], filtered[2]), run_time=2.00)
        self.at("What do you predict")
        self.play(FadeIn(question()), run_time=1.26)
        self.at("small plants below", lead=.12)
        shade = prediction_shade()
        world.submobjects.insert(world.submobjects.index(world.plants), shade)
        shade.set_fill(opacity=0)
        self.play(shade.animate(rate_func=lambda t: t ** 4).set_fill(opacity=.57),
                  lights[2].animate.set_fill(GOLD, opacity=.39), run_time=2.10)
        self.finish()


class S06Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        lights = forest_light(thick=True)
        lights[2].set_fill(GOLD, opacity=.39)
        world = forest_world(thick=True, wet=True)
        world.submobjects.insert(world.submobjects.index(world.plants), prediction_shade())
        self.add(world, lights, forest_life(), question())
        self.wait(4.5)


def mud_cutaway():
    water = shape([(-6.62, 1.30), (6.62, 1.30), (6.62, -2.78), (3.82, -2.70),
                   (1.45, -2.54), (-.54, -2.29), (-3.30, -1.91), (-6.62, -1.60)], "#245F67")
    dim = shape([(-6.62, .18), (-3.44, .09), (-.24, -.03), (3.45, -.07), (6.62, -.41),
                 (6.62, -2.78), (3.82, -2.70), (1.45, -2.54), (-.54, -2.29),
                 (-3.30, -1.91), (-6.62, -1.60)], "#245F67")
    bed = shape([(-6.62, -1.60), (-3.30, -1.91), (-.54, -2.29), (1.45, -2.54),
                 (3.82, -2.70), (6.62, -2.78), (6.62, -3.45), (-6.62, -3.45)], "#514339")
    mud = VGroup(*[disk(x, .49 - .19 * (i % 4), .047 + .013 * (i % 3), "#B89252")
                   for i, x in enumerate(np.linspace(-2.0, 5.95, 33))])
    plants = VGroup(plant(-4.78, -1.76, 1.18), plant(.02, -2.34, .74), plant(2.73, -2.64, .74))
    return VGroup(water, dim, bed), mud, plants


def water_light(blocked=False):
    return VGroup(*[shape([(x - .27, 2.41), (x + .27, 2.41),
                           (x + .49, end), (x - .63, end)], GOLD, .37)
                    for x, end in [(-4.65, -1.61), (-.32, .29 if blocked else -2.29),
                                   (2.62, .11 if blocked else -2.56)]])


class S07Reveal(SpokenScene):
    def construct(self):
        world, lights = forest_world(thick=True, wet=True), forest_light(thick=True)
        q = question()
        lights[2].set_fill(GOLD, opacity=.39)
        shade = prediction_shade()
        world.submobjects.insert(world.submobjects.index(world.plants), shade)
        cast = forest_life()
        self.add(world, lights, cast, q)
        self.at("The shaded plants")
        self.play(FadeOut(q), run_time=.48)
        self.play(LaggedStart(*[FadeOut(p, scale=.12, target_position=p.get_bottom())
                                for p in world.plants[:2]], lag_ratio=.47),
                  shade.animate.set_fill(opacity=.89), run_time=3.22)
        lit = world.plants[2]
        self.at("Light is one condition")
        self.play(lights[2].animate.set_fill(GOLD, opacity=.67), run_time=1.76)
        self.at("where plants survive")
        self.play(Indicate(lit, color="#C6F39D", scale_factor=1.16),
                  lights[2].animate.set_fill(GOLD, opacity=.35), run_time=1.25)
        water, mud, plants = mud_cutaway()
        rays = water_light()
        tag = scope_tag(size=28, color=TEXT).shift(LEFT * .30 + UP * .12)
        self.at("muddy water can", lead=.72)
        self.play(FadeOut(world), FadeOut(lights), FadeOut(cast), FadeIn(water), FadeIn(plants), FadeIn(rays), run_time=1.10)
        self.play(FadeIn(mud, shift=DOWN * .32), Transform(rays, water_light(blocked=True)),
                  water[1].animate.set_fill("#1D4050"), run_time=2.25)
        self.at("helps explain why")
        self.play(FadeIn(tag), run_time=.55)
        self.at("few plants grow")
        self.play(LaggedStart(*[FadeOut(p, scale=.15, target_position=p.get_bottom()) for p in plants[1:]],
                              lag_ratio=.43), mud.animate.shift(DOWN * .14),
                  water[1].animate.set_fill("#0F2737"), run_time=2.89)
        self.finish()


def tilted_earth(center):
    globe = disk(0, 0, .58, "#378ABB")
    lands = VGroup(shape([(-.42, .04), (-.33, .31), (-.11, .40), (.04, .25),
                          (-.11, .15), (-.15, -.09), (-.30, -.11)], GREEN),
                   shape([(.11, .07), (.42, .20), (.52, .03), (.39, -.21),
                          (.14, -.34), (.17, -.13)], GREEN))
    axis = Line(point(-.31, -.72), point(.31, .72), color=TEXT, stroke_width=3)
    return VGroup(globe, lands, axis).shift(center)


def summer_light():
    return VGroup(*[shape([(x, .64), (x + .21, .64), (x - .47, -.58),
                           (x - .85, -.58)], GOLD, .33) for x in (-2.96, -1.97, -.89, .11, 1.10, 2.09)])


def snow_caps():
    return VGroup(shape([(-6.44, 1.82), (-5.84, 2.49), (-5.38, 2.10), (-5.62, 2.15),
                         (-5.81, 1.98), (-6.07, 2.03)], "#C8DCEA"),
                  shape([(-4.33, 1.48), (-3.99, 1.55), (-3.48, 1.16), (-3.81, 1.25)], "#C8DCEA"))


class S08Climate(SpokenScene):
    def construct(self):
        world = virginia_world()
        weather = rain_drops(-3.21, .79, 1.22, -.33)
        summer, snow = summer_light(), snow_caps()
        title = caption("Climate: temperature and rainfall over many years", 34, TEXT, y=3.02).shift(RIGHT * .90)
        self.add(world)
        self.at("Climate is the usual")
        self.play(FadeIn(title), run_time=.70)
        self.at("temperature and rainfall", lead=.43)
        rain_shadow = shape([(-3.30, 1.37), (1.26, 1.37), (1.02, -.51), (-3.57, -.29)], BLUE, .25)
        self.play(FadeIn(weather, shift=DOWN * .20), FadeIn(rain_shadow), run_time=.63)
        self.play(FadeOut(weather, shift=DOWN * .82), FadeOut(rain_shadow), run_time=.74)
        warm = shape([(-3.51, .73), (2.78, .73), (2.33, -.49), (-4.09, -.49)], GOLD, .32)
        self.play(FadeIn(summer), FadeIn(warm), run_time=.85)
        self.play(FadeOut(summer), FadeOut(warm), FadeIn(snow, shift=DOWN * .16), run_time=1.0)
        sun = disk(-.49, 1.80, .40, GOLD)
        def orbit_point(t):
            return sun.get_center() + point(4.15 * np.cos(t), 1.06 * np.sin(t))

        orbit = ParametricFunction(orbit_point, t_range=[-.78, .98], color=GREY,
                                   stroke_width=3).reverse_points()
        start = orbit.get_start()
        earth = tilted_earth(start)
        light = VGroup(*[Line(sun.get_right() + UP * d, start + point(-.62, d),
                              color=GOLD, stroke_width=3) for d in [-.18, .0, .18]])
        tag = T("schematic", 28).move_to(point(4.87, 3.12))
        self.at("Earth's tilt changes")
        self.play(FadeOut(snow), FadeOut(title), run_time=.40)
        self.play(FadeIn(sun), FadeIn(earth), Create(orbit), FadeIn(tag), run_time=1.24)
        self.at("sunlight angle and day", lead=-.42)
        night_track = Line(point(1.26, .16), point(4.54, .16), color="#47566D", stroke_width=12)
        day_label = T("Daylight", 28).move_to(point(.41, .16))
        angle = ValueTracker(.98)

        def daylight():
            # At a representative latitude, the lit fraction of one full rotation.
            declination = -np.arcsin(np.sin(23.44 * DEGREES) * np.sin(angle.get_value()))
            fraction = np.arccos(-np.tan(37.5 * DEGREES) * np.tan(declination)) / PI
            start = night_track.get_start()
            return Line(start, start + RIGHT * (night_track.width * fraction), color=GOLD, stroke_width=12)

        lit_track = always_redraw(daylight)
        self.play(Create(light), FadeIn(VGroup(night_track, day_label, lit_track)), run_time=.70)
        light.add_updater(lambda rays: rays.become(VGroup(*[
            Line(sun.get_right() + UP * delta, earth[0].get_left() + UP * delta,
                 color=GOLD, stroke_width=3) for delta in [-.18, 0, .18]])))
        self.at("Earth travels around", lead=.72)
        earth.add_updater(lambda globe: globe.move_to(orbit_point(angle.get_value())))
        self.play(angle.animate.set_value(-.78), run_time=2.49)
        earth.clear_updaters()
        light.clear_updaters()
        lit_track.clear_updaters()
        self.play(FadeOut(VGroup(sun, earth, orbit, light, tag, night_track, day_label, lit_track)), run_time=.50)
        drivers = [T(text, 29).move_to(point(x, 2.05)) for text, x in
                   [("Latitude", -2.68), ("Elevation", -.30), ("Land shape", 2.10), ("Human actions", 4.82)]]
        self.at("Latitude elevation")
        self.play(FadeIn(drivers[0]), run_time=.59)
        self.at("elevation land shape")
        self.play(FadeIn(drivers[1]), Transform(world.ridge, virginia_world(mountain=.33).ridge), run_time=.90)
        self.at("land shape and")
        self.play(FadeIn(drivers[2]), run_time=.67)
        self.at("human actions also")
        self.play(FadeIn(drivers[3]), run_time=.76)
        ribbon = shape([(-6.1, .68), (6.1, .68), (6.1, .81), (-6.1, .81)], GOLD, .88)
        self.at("also shape climate")
        self.play(GrowFromCenter(ribbon), run_time=1.43)
        factor = plate("Climate is abiotic", GOLD, 0, 3.03, 34)
        self.at("part of the abiotic")
        self.play(FadeIn(factor), FadeOut(VGroup(*drivers)), run_time=.98)
        self.finish()


def settings():
    return VGroup(plate("terrestrial", GREEN, -4.87, 2.93),
                  plate("freshwater", BLUE, -2.03, 1.01),
                  plate("estuary", TEAL, 1.38, 1.01),
                  plate("marine", PURPLE, 5.05, 1.01))


def salt_dots():
    return VGroup(*[VGroup(*[disk(x + .14 * (j % 3), -1.01 - .18 * (j // 3),
                                   .050, "#CBBBFF") for j in range(n)])
                    for x, n in [(-2.23, 1), (-.39, 2), (.92, 4), (2.46, 6),
                                 (4.33, 9), (5.18, 12), (6.02, 15)]])


class S09Settings(SpokenScene):
    def construct(self):
        world = virginia_world()
        land, fresh, estuary, marine = settings()
        salt = salt_dots()
        self.add(world)
        self.at("same paired view")
        self.play(course(-5.35, 3.56, BLUE), run_time=2.41)
        self.at("A forest is a")
        self.play(Indicate(world.forest, color="#BCE79B", scale_factor=1.035), run_time=.86)
        self.at("terrestrial ecosystem on land")
        self.play(FadeIn(land), run_time=1.04)
        self.at("A mountain stream")
        self.play(course(-5.33, -1.28, BLUE), run_time=1.26)
        self.at("freshwater with very little")
        self.play(FadeIn(fresh), FadeIn(salt[0]),
                  world.water[0].animate.set_fill("#388DB2"), run_time=1.68)
        self.at("Ocean water is marine")
        self.play(course(6.39, 4.38, PURPLE, depth=.54), run_time=1.02)
        self.play(FadeIn(marine), LaggedStart(*[FadeIn(dots) for dots in salt[4:]], lag_ratio=.34),
                  world.water[2].animate.set_fill("#816CB8"), run_time=1.32)
        self.at("Between them an estuary")
        self.play(FadeIn(estuary), run_time=.82)
        self.at("estuary mixes fresh river")
        self.play(course(-2.17, 3.19, BLUE, depth=.26),
                  course(6.42, .75, PURPLE, depth=.69),
                  world.water[1].animate.set_fill("#389B96"),
                  LaggedStart(*[FadeIn(dots) for dots in salt[1:4]], lag_ratio=.55), run_time=3.34)
        self.finish()


def stream_insect():
    x, y = -2.51, -1.16
    legs = VGroup(*[Line(point(x + u, y + v), point(x + u + .13, y + v + sign * .21),
                         color=GREEN, stroke_width=4)
                    for u in (-.17, -.03, .10) for sign in (-1, 1) for v in [sign * .05]])
    return VGroup(legs, oval(x, y, .63, .28, GREEN, .15), disk(x - .32, y, .11, GREEN))


def factor_arrows(tree):
    ends = [(tree.get_x(), tree.get_top()[1] + .17, .27, .32),
            (-2.57, -.80, .78, .05), (1.67, -1.35, .78, .05)]
    conditions = VGroup(*[Arrow(point(x - .70, y + rise), point(x - gap, y), color=GOLD,
                                 buff=.04, stroke_width=5, max_tip_length_to_length_ratio=.20)
                          for x, y, rise, gap in ends])
    interactions = VGroup(*[Arrow(point(x + .72, y + rise - .02), point(x + gap + .03, y), color=GREEN,
                                   buff=.04, stroke_width=5, max_tip_length_to_length_ratio=.20)
                            for x, y, rise, gap in ends])
    return conditions, interactions


class S10Rule(SpokenScene):
    def construct(self):
        world, labels, salt = virginia_world(), settings(), salt_dots()
        world.water[0].set_fill("#388DB2")
        world.water[1].set_fill("#389B96")
        world.water[2].set_fill("#816CB8")
        self.add(world, salt, labels)
        self.at("labels describe surroundings")
        self.play(FadeOut(labels), course(-4.07, 2.98, BLUE),
                  Transform(world.water, virginia_world().water), run_time=3.21)
        tree, insect, bed = oak(-2.88, .18, .59), stream_insect(), reef()
        self.at("Organisms must handle")
        self.play(LaggedStart(GrowFromPoint(tree, tree.get_bottom()), FadeIn(insect, shift=DOWN * .43),
                              FadeIn(bed, shift=DOWN * .51), lag_ratio=.30), FadeOut(salt), run_time=1.37)
        conditions, interactions = factor_arrows(tree)
        condition_light = water_band(.16, 3.86, GOLD).set_fill(opacity=.55)
        self.at("conditions while also", lead=.50)
        self.play(LaggedStart(*[GrowArrow(arrow) for arrow in conditions], lag_ratio=.30),
                  FadeIn(condition_light), run_time=1.50)
        self.at("finding food and meeting")
        self.play(LaggedStart(*[GrowArrow(arrow) for arrow in interactions], lag_ratio=.35),
                  FadeOut(condition_light), run_time=2.78)
        rule = caption("Living interactions and nonliving conditions\nhelp decide what can live where.",
                       34, TEXT, y=2.90).shift(RIGHT * 2.15)
        self.at("Living interactions and")
        self.play(FadeIn(rule), run_time=1.38)
        self.at("conditions help decide")
        self.play(LaggedStart(*[Indicate(icon, color=color, scale_factor=1.21) for icon, color in
                                [(tree, "#B8E08F"), (insect, "#B8E08F"), (bed, "#FFA99D")]], lag_ratio=.58),
                  run_time=3.68)
        self.at("That rule may explain")
        self.play(FadeOut(VGroup(rule, tree, insect, conditions, interactions)), run_time=.86)
        ghost = oyster(RICHMOND, -1.41, 1.18).set_opacity(.37)
        self.at("the oyster puzzle")
        self.play(FadeIn(ghost), run_time=.56)
        outskirts = water_band(-2.63, -.93, BLUE).set_fill(opacity=.38)
        self.play(FadeOut(ghost), FadeIn(outskirts), run_time=1.09)
        self.at("evidence along the river")
        self.play(course(-2.72, 2.88, TEAL), FadeOut(outskirts),
                  world.water[1].animate.set_fill("#389B96"), run_time=2.0)
        self.finish()


class S11Scope(SpokenScene):
    def construct(self):
        world, bed = virginia_world(), reef()
        fits = plate("✓  could fit", GREEN, 1.10, .78, size=43)
        observed = plate("□  counted here?", TEXT, 3.95, 2.14, size=40)
        fits.box.set_fill("#253D37")
        observed.box.set_fill("#26374A")
        world.water[1].set_fill("#389B96")
        self.add(world, bed)
        self.at("No single factor")
        self.play(course(-3.63, 3.44, BLUE), world.water[1].animate.set_fill("#247F81"), run_time=2.64)
        self.at("A suitable condition")
        self.play(Indicate(bed, color=RED, scale_factor=1.16), run_time=.81)
        self.play(FadeIn(fits), run_time=.88)
        self.at("prove an organism was")
        self.play(FadeIn(observed), run_time=1.33)
        self.at("A range match")
        self.play(fits.box.animate.set_fill("#3B634D").set_stroke(GREEN, width=5), run_time=1.45)
        self.at("a complete answer")
        self.play(observed.box.animate.set_fill("#3B5064").set_stroke(TEXT, width=4.5), run_time=1.26)
        self.at("Ecosystems also change")
        flood = virginia_world(boundary=-.84).water
        flood[1].set_fill("#359B97")
        self.play(Transform(world.water, flood), course(5.95, .90, PURPLE, depth=.56), run_time=2.50)
        self.at("populations and species")
        self.play(GrowFromCenter(oyster(2.76, -2.04, .98)),
                  Transform(world.water, virginia_world(boundary=.95).water), run_time=2.78)
        self.at("The next step is")
        self.play(FadeOut(fits), FadeOut(observed), run_time=.81)
        self.at("test one condition along")
        self.play(course(-3.95, 3.48, BLUE, depth=.22),
                  world.water[0].animate.set_fill("#4498BD"), run_time=2.30)
        self.finish()


class S12End(EndCard):
    LINE = "Living interactions and nonliving conditions help decide what can live where."
