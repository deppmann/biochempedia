"""One watershed, from the farm to the Chesapeake Bay."""

from bp_parts import *
from bp_style import EndCard

# Colour map shared with chapter 2: water BLUE, carbon ORANGE, nitrogen GREEN,
# sunlight GOLD, human-added flow RED outlines (unused in this film).
WATER, CARBON, NITROGEN, SUN = BLUE, ORANGE, GREEN, GOLD
SKY, BAY, DEEP = "#233B4D", "#215569", "#194457"
SOIL, SUBSOIL, FIELD = "#806249", "#57453C", "#51774F"
LEAF, ALGA, SHELL = "#8AAA69", "#75AC92", "#70ABC1"
CRAB = (4.65, -2.05)
ALGAE = (0.85, -2.33)
PLANT = (-4.65, 0.91)
RUNOFF = [(-5.34, 0.71), (-4.45, 0.32), (-3.48, 0.12), (-2.82, -0.20),
          (-2.01, -0.21), (-1.20, -0.69), (-0.03, -0.95), (1.18, -1.26)]
MUD = (3.6, -2.07)


def p(x, y):
    return np.array([x, y, 0.0])


def slab(color, left, right, bottom, top):
    return Rectangle(width=right - left, height=top - bottom, stroke_width=0,
                     fill_color=color, fill_opacity=1).move_to(p((left + right) / 2, (bottom + top) / 2))


def patch(color, vertices):
    return Polygon(*(p(*v) for v in vertices), stroke_width=0, fill_color=color, fill_opacity=1)


def trail(vertices, color=WATER, width=5):
    path = VMobject(stroke_color=color, stroke_width=width)
    return path.set_points_smoothly([p(*v) for v in vertices])


def oval(x, y, width, height, color, angle=0):
    return Ellipse(width=width, height=height, stroke_width=0, fill_color=color,
                   fill_opacity=1).rotate(angle).move_to(p(x, y))


def cloud():
    return VGroup(
        oval(-4.58, 2.55, 2.52, 0.52, "#A9C4CB"),
        oval(-5.24, 2.66, 1.20, 0.68, "#B5CFD4"),
        oval(-4.75, 2.87, 1.09, 0.83, "#C9DFDE"),
        oval(-4.17, 2.73, 1.22, 0.74, "#C0D9D9"),
        oval(-3.73, 2.58, 0.90, 0.48, "#A9C4CB"),
    )


def crop():
    return VGroup(
        trail([(0, -0.57), (-0.01, -0.12), (0.05, 0.49)], LEAF, 5),
        oval(-0.21, 0.10, 0.56, 0.21, LEAF, -0.53),
        oval(0.21, 0.31, 0.54, 0.21, LEAF, 0.5),
        oval(0.02, 0.51, 0.23, 0.30, "#B2BD79", 0.18),
    )


def algae():
    fronds = VGroup()
    for x, h, bend in [(-0.40, 0.64, -0.25), (-0.16, 0.97, -0.21), (0.13, 1.11, 0.12),
                       (0.37, 0.80, 0.31), (0.56, 0.52, 0.29)]:
        fronds.add(trail([(x * 0.6, -0.43), (x, -0.1), (x + bend, h - 0.46)], ALGA, 8))
    return fronds


def crab(scale=1):
    """A crab silhouette with a clear center for matter temporarily inside it."""
    legs = VGroup()
    for sign in (-1, 1):
        for y, x in [(-0.02, 0.97), (-0.13, 0.84), (-0.23, 0.68)]:
            legs.add(trail([(sign * 0.37, y), (sign * (x - 0.16), y - 0.13),
                            (sign * x, y - 0.37)], SHELL, 5))
        legs.add(trail([(sign * 0.48, 0.08), (sign * 0.77, 0.36),
                        (sign * 0.99, 0.42)], SHELL, 8))
        legs.add(oval(sign * 1.02, 0.42, 0.37, 0.29, SHELL, sign * 0.25))
        for prong in (0, 0.24):
            legs.add(trail([(sign * 1.03, 0.39), (sign * 1.17, 0.42 + prong),
                            (sign * 1.29, 0.48 + prong)], SHELL, 5))
    shell = oval(0, 0, 1.38, 0.65, SHELL)
    cap = oval(0, 0.09, 1.10, 0.37, "#477D96")
    eyes = VGroup(*[Dot(p(x, 0.33), radius=0.07, color=TEXT) for x in (-0.29, 0.29)])
    return VGroup(legs, shell, cap, eyes).scale(scale, about_point=ORIGIN)


def microbe(color="#93A89A", scale=1):
    body = oval(0, 0, 0.70, 0.33, color, -0.32)
    interior = VGroup(*[Dot(p(x, y), radius=0.035, color="#324447")
                        for x, y in [(-0.19, 0.03), (0, 0.03), (0.17, -0.06)]])
    tail = trail([(0.26, -0.08), (0.42, -0.23), (0.54, -0.13)], color, 3)
    return VGroup(tail, body, interior).scale(scale)


def leaf():
    return VGroup(oval(0, 0, 0.79, 0.34, "#B39B59", -0.35),
                  trail([(-0.33, 0.12), (-0.06, 0.03), (0.31, -0.10)], "#6F5E43", 3))


def heading(text, x, y, color=TEXT, size=30):
    return T(text, size, color, weight=BOLD).move_to(p(x, y))


def tag():
    return scope_tag("schematic", size=24, color=TEXT).move_to(p(5.53, -3.55))


def badge(text, color, xy, size=29):
    label = boxed_label(text, color=color, size=size, min_size=size)
    label.box.set_fill(BG, opacity=.92)
    return label.move_to(p(*xy))


def token(color, xy, radius=0.17):
    if color is WATER:
        return patch(color, [(0, radius * 1.45), (-radius * .76, 0), (-radius * .55, -radius * .66),
                             (0, -radius), (radius * .55, -radius * .66),
                             (radius * .76, 0)]).move_to(p(*xy))
    return Dot(p(*xy), radius=radius, color=color, stroke_color=BG, stroke_width=2)


def block(color, xy, size=.32):
    return RoundedRectangle(width=size, height=size, corner_radius=.055,
                            stroke_color=BG, stroke_width=2, fill_color=color,
                            fill_opacity=1).move_to(p(*xy))


def follow(mob, *points):
    start = mob.get_center()[:2]
    return MoveAlongPath(mob, trail([start, *points]), rate_func=linear)


def drift_pack(color, origins, destinations, radius=.16):
    """Build a finite procession: each mark represents matter in transit."""
    dots = VGroup(*[token(color, xy, radius) for xy in origins])
    moves = LaggedStart(*(follow(dot, *path) for dot, path in zip(dots, destinations)), lag_ratio=.16)
    return dots, moves


def watershed(show_crab=True):
    """Full view, with each landform and organism anchored across scene cuts."""
    sky = slab(SKY, -6.55, 6.55, -1.24, 3.43)
    soil = patch(SOIL, [(-6.55, .78), (-5.75, 1.36), (-4.63, 1.22), (-3.50, .76),
                        (-2.28, .05), (-1.05, -.56), (.52, -1.27), (6.55, -1.46),
                        (6.55, -3.27), (-6.55, -3.27)])
    strata = patch(SUBSOIL, [(-6.55, -.63), (-5.43, -.45), (-4.20, -.73), (-2.74, -1.25),
                             (-1.51, -1.50), (.30, -1.99), (6.55, -2.16), (6.55, -3.27),
                             (-6.55, -3.27)])
    field = patch(FIELD, [(-6.55, .78), (-5.75, 1.36), (-4.63, 1.22), (-3.50, .76),
                          (-2.28, .05), (-3.38, -.07), (-4.50, .27), (-5.69, .52), (-6.55, .28)])
    rows = VGroup(*[trail([(-6.38, .56 - .14 * i), (-5.82, .83 - .16 * i),
                           (-5.07, .75 - .18 * i)], "#9AAB72", 2) for i in range(3)])
    sea = patch(BAY, [(-.30, -1.05), (.32, -.90), (6.55, -.90), (6.55, -3.27),
                      (-.55, -3.27), (-.24, -2.27)])
    seabed = patch(DEEP, [(-.48, -2.89), (1.13, -2.74), (2.43, -3.02),
                          (4.28, -2.95), (6.55, -2.51), (6.55, -3.27), (-.55, -3.27)])
    river = trail(RUNOFF[2:], WATER, 18)
    surface = Line(p(.30, -.90), p(6.55, -.90), stroke_color="#73ACB9", stroke_width=3)
    farm = VGroup(slab("#916C54", -6.09, -5.48, .87, 1.31),
                  patch("#C3A477", [(-6.22, 1.31), (-5.80, 1.71), (-5.35, 1.31)]),
                  slab("#513F3B", -5.87, -5.67, .87, 1.15))
    plant = crop().shift(p(*PLANT))
    alga = algae().shift(p(*ALGAE))
    animal = crab().shift(p(*CRAB))
    world = VGroup(sky, soil, strata, field, rows, sea, seabed, river, surface,
                   cloud(), farm, plant, alga)
    if show_crab:
        world.add(animal)
    world.plant, world.alga, world.crab = plant, alga, animal
    return world


def bay_detail(with_crab=True, with_algae=True):
    """The enlarged Bay shoreline, with the same surface and shell for the Bay detail scenes."""
    sky = slab(SKY, -6.55, 6.55, .85, 3.43)
    water = slab(BAY, -6.55, 6.55, -3.27, .85)
    bed = patch(DEEP, [(-6.55, -2.64), (-3.95, -2.88), (-1.38, -3.05),
                       (1.90, -2.93), (4.34, -2.73), (6.55, -2.40), (6.55, -3.27), (-6.55, -3.27)])
    rim = Line(p(-6.55, .85), p(6.55, .85), color="#73ACB9", stroke_width=4)
    scene = VGroup(sky, water, bed, rim)
    animal = crab(1.9).shift(p(-.98, -1.18))
    alga = algae().scale(1.25).shift(p(-4.56, -1.97))
    if with_crab:
        scene.add(animal)
    if with_algae:
        scene.add(alga)
    scene.crab, scene.alga = animal, alga
    return scene


def soil_detail():
    """An enlarged view under the same field, from the legume root to wet mud."""
    sky = slab(SKY, -6.55, 6.55, 1.29, 3.43)
    soil = slab(SOIL, -6.55, 6.55, -3.27, 1.29)
    stratum = patch(SUBSOIL, [(-6.55, -1.07), (-3.95, -1.61), (-1.22, -1.19),
                              (1.35, -1.53), (4.0, -1.12), (6.55, -.64),
                              (6.55, -3.27), (-6.55, -3.27)])
    grass = patch(FIELD, [(-6.55, 1.14), (-4.25, 1.39), (-.17, 1.15), (2.72, 1.19),
                          (6.55, .87), (6.55, .61), (2.72, .87), (-.17, .80), (-6.55, .87)])
    plant = crop().scale(1.55).shift(p(-3.98, 1.77))
    root = VGroup(trail([(-3.99, 1.10), (-4.02, .34), (-4.28, -.47), (-4.11, -1.32)], "#CEC19A", 6),
                  trail([(-4.04, .36), (-3.50, -.05), (-3.06, -.54)], "#CEC19A", 4),
                  trail([(-4.17, -.54), (-4.67, -.78), (-5.03, -1.25)], "#CEC19A", 4),
                  oval(-3.17, -.47, .49, .34, "#C6AA9D", -.40))
    wet = patch("#405459", [(1.10, -3.27), (1.41, -1.86), (2.25, -1.42), (3.97, -1.55),
                            (5.43, -1.25), (6.55, -1.48), (6.55, -3.27)])
    return VGroup(sky, soil, stratum, grass, root, wet, plant)


def food_arrow(start, end):
    return Arrow(p(*start), p(*end), buff=0, color=TEXT, stroke_width=6,
                 max_tip_length_to_length_ratio=.20)


def algae_to_crab():
    return food_arrow((1.62, -2.18), (3.65, -2.02))


def bay_food_arrow():
    arrow = food_arrow((-3.74, -1.72), (-1.74, -1.21))
    return arrow.set_stroke(width=13)


def predict_overlay():
    return question_card("After respiration, where does the crab’s carbon go next?",
                         ["AIR", "WATER", "SOIL"], y=2.78, chips_at=p(4.56, -1.07),
                         max_w=11.3, size=33, chip_size=31)


class S00Hook(SpokenScene):
    def construct(self):
        w = watershed(show_crab=False)
        self.add(w, tag())
        rain, fall = drift_pack(WATER, [(-5.37, 2.30), (-4.92, 2.31), (-4.47, 2.31), (-4.07, 2.35)],
                                [[(-5.34, .79)], [(-4.80, .84)], [(-4.44, .59)], [(-3.96, .47)]], .11)
        self.at("rain falling", lead=.55)
        self.play(fall, run_time=1.48)
        van = trail(RUNOFF, "#A6E9F4", 13)
        flow = VGroup(*[token(WATER, xy, .21) for xy in RUNOFF[1:4]])
        for drop in flow:
            drop.set_color("#D1F3FC")
        question = heading("?", 5.62, .12, SUN, size=82)
        self.at("help build a crab", lead=.18)
        self.play(FadeOut(rain), FadeIn(flow), FadeIn(w.crab, shift=UP * .61),
                  FadeIn(question), run_time=1.12)
        self.at("in the Chesapeake", lead=.08)
        self.play(Create(van), LaggedStart(*(follow(drop, *RUNOFF[i + 2:]) for i, drop in enumerate(flow)),
                                           lag_ratio=.20), run_time=1.78)
        self.at("Keep your eyes")
        self.play(FadeOut(question), FadeOut(flow), FadeOut(van), run_time=.52)
        link = trail(RUNOFF + [(2.04, -1.41), (3.30, -1.32)], "#A6E9F4", 12)
        self.at("one watershed")
        self.play(Create(link), run_time=1.16)
        farm = heading("Farm", -5.55, -.42)
        river = heading("River", -2.12, -1.11)
        bay = heading("Chesapeake Bay", 4.11, .12)
        self.at("where land", lead=.48)
        self.play(FadeOut(link), LaggedStart(FadeIn(farm), FadeIn(river), FadeIn(bay), lag_ratio=.55),
                  run_time=2.57)
        self.finish()


class S01Title(TitleCard):
    TITLE = "One Crab, Three Connected Cycles"
    LESSON = "Matter Cycles"

    def construct(self):
        self.add(watershed().fade(.77))
        title = fit_text(self.TITLE, max_w=11.3, size=52, min_size=43,
                         color=TEXT, font=TITLE_FONT).move_to(p(0, 1.25))
        lesson = heading(self.LESSON.upper(), 0, 2.15, TEAL, 28)
        rule = Line(p(-1.65, .50), p(1.65, .50), color=SUN, stroke_width=4)
        flow, moving = drift_pack(WATER, RUNOFF[2:5], [RUNOFF[3:7], RUNOFF[4:8],
                                                      RUNOFF[5:8] + [(2.55, -1.24)]], .10)
        self.add(flow)
        moving.set_run_time(self.narration_s)
        self.play(moving, FadeIn(lesson, run_time=.44), FadeIn(title, run_time=.62),
                  GrowFromCenter(rule, run_time=.67))


class S02Map(SpokenScene):
    def construct(self):
        self.add(watershed(), tag())
        water = token(WATER, (-2.53, .35), .23)
        carbon = token(CARBON, (1.30, 2.15), .24)
        nitrogen = token(NITROGEN, (-4.97, -.79), .24)
        water_name = badge("Water", WATER, (-2.55, 1.08))
        carbon_name = badge("Carbon", CARBON, (1.30, 2.86))
        nitrogen_name = badge("Nitrogen", NITROGEN, (-5.05, -1.59))
        self.at("Blue will track")
        self.play(GrowFromCenter(water), run_time=.6)
        self.at("track water")
        self.play(FadeIn(water_name), run_time=.65)
        self.at("orange will track")
        self.play(GrowFromCenter(carbon), run_time=.4)
        self.play(FadeIn(carbon_name), run_time=.54)
        self.at("green will track")
        self.play(GrowFromCenter(nitrogen), run_time=.48)
        self.play(FadeIn(nitrogen_name), run_time=.60)
        self.at("Each colored token")
        self.play(FadeOut(water_name), FadeOut(carbon_name), FadeOut(nitrogen_name), run_time=.45)
        self.play(follow(water, (-1.59, -.36), (-.24, -.90), (2.98, -1.67)),
                  follow(carbon, (1.65, 2.04), (2.20, 1.98)),
                  follow(nitrogen, (-4.54, -1.20), (-4.05, -1.85)), run_time=2.00)
        self.at("A reservoir is")
        reservoir = caption("Reservoirs hold matter", color=SUN, y=-3.53)
        self.play(FadeIn(reservoir), run_time=.85)
        self.at("such as air")
        air = heading("Air", 2.19, 2.62)
        river = heading("River and Bay", 2.28, -.35)
        soil = heading("Soil", -4.11, -2.54)
        lives = heading("Living things", 4.78, -2.96)
        self.play(LaggedStart(*[FadeIn(x) for x in (air, river, soil, lives)], lag_ratio=.62), run_time=2.7)
        self.finish()


class S03CarbonIn(SpokenScene):
    def construct(self):
        w = watershed()
        self.add(w, tag())
        air = token(CARBON, (-2.09, 2.05), .22)
        bay = token(CARBON, (2.95, -1.68), .22)
        dioxide = badge("Carbon dioxide", CARBON, (.40, 2.62))
        self.at("Start with orange")
        self.play(FadeIn(air), FadeIn(bay), run_time=.60)
        self.at("carbon dioxide in")
        self.play(FadeIn(dioxide), follow(air, (-2.61, 1.97), (-3.23, 1.91)),
                  follow(bay, (2.37, -1.69), (1.82, -1.69)), run_time=2.04)
        self.at("Algae and plants")
        rays = VGroup(Arrow(p(-3.26, 2.57), p(-4.30, 1.57), buff=0, color=SUN, stroke_width=5),
                      Arrow(p(.67, 2.28), p(.81, -1.04), buff=0, color=SUN, stroke_width=5))
        self.play(FadeOut(dioxide), LaggedStart(*(GrowArrow(ray) for ray in rays), lag_ratio=.25), run_time=1.01)
        self.at("photosynthesis")
        drops = VGroup(token(WATER, (-5.17, .28)), token(WATER, (.24, -1.90)))
        self.add(drops)
        self.play(follow(air, (-3.87, 1.63), (-4.61, 1.09)),
                  follow(bay, (1.37, -1.73), (.85, -2.24)),
                  follow(drops[0], (-4.91, .57), (-4.66, 1.02)),
                  follow(drops[1], (.48, -2.06), (.85, -2.24)), run_time=1.25)
        self.at("to build sugars", lead=.04)
        sugar_land, sugar_bay = block(CARBON, (-4.61, 1.09)), block(CARBON, (.85, -2.24))
        sugar_label = badge("Sugar", CARBON, (2.60, .22))
        self.play(ReplacementTransform(air, sugar_land), ReplacementTransform(bay, sugar_bay),
                  FadeOut(drops), FadeOut(rays), FadeIn(sugar_label), run_time=.72)
        self.at("from carbon dioxide", lead=.03)
        self.play(sugar_land.animate.scale(1.65), sugar_bay.animate.scale(1.65),
                  w.plant.animate.scale(1.30, about_point=p(*PLANT)),
                  w.alga.animate.scale(1.32, about_point=p(*ALGAE)), run_time=1.62)
        self.at("Food moves")
        animal = VGroup(oval(2.64, -1.61, .61, .28, "#CBC9AD"),
                        patch("#CBC9AD", [(2.40, -1.62), (2.12, -1.48), (2.12, -1.78)]),
                        Dot(p(2.82, -1.59), radius=.033, color=BG)).scale(1.52, about_point=p(2.64, -1.61))
        first = food_arrow((1.29, -2.32), (2.23, -1.92))
        second = food_arrow((2.95, -1.93), (3.98, -2.10))
        self.play(FadeOut(sugar_label), FadeIn(animal), GrowArrow(first), run_time=.63)
        self.play(follow(sugar_bay, (1.56, -2.13), (2.63, -1.62)), run_time=1.39)
        self.at("until some reaches")
        self.play(GrowArrow(second), follow(sugar_bay, (3.58, -1.74), CRAB), run_time=1.50)
        self.play(sugar_bay.animate.scale(1 / 1.65), run_time=.31)
        self.finish()


class S04CarbonOut(SpokenScene):
    def construct(self):
        w = watershed()
        sugar = block(CARBON, CRAB)
        self.add(w, sugar, tag())
        ring = Ellipse(width=1.59, height=.84, stroke_color=CARBON, stroke_width=3).move_to(p(*CRAB))
        self.at("cells use respiration", lead=.48)
        self.play(Create(ring), w.crab.animate.scale(1.18, about_point=p(*CRAB)), run_time=1.46)
        self.at("releasing carbon dioxide")
        released, motion = drift_pack(CARBON, [CRAB] * 3,
                                     [[(4.07, -1.65), (3.73, -1.23)], [(4.64, -1.53), (4.72, -1.19)],
                                      [(5.28, -2.18), (5.90, -2.28)]], .27)
        self.play(FadeOut(sugar), FadeOut(ring), motion, run_time=2.15)
        dioxide = badge("Carbon dioxide", CARBON, (3.87, .06))
        self.play(FadeIn(dioxide), run_time=.45)
        self.at("Plants and microbes")
        soil_microbe = microbe(scale=1.72).move_to(p(-2.35, -1.52))
        carbon_plants, spread = drift_pack(CARBON, [PLANT, (-2.35, -1.52)],
                                           [[(-4.17, 1.43), (-3.66, 1.69)],
                                            [(-1.88, -1.38), (-1.40, -1.04)]], .26)
        self.play(FadeOut(dioxide), FadeOut(released), FadeIn(soil_microbe), run_time=.55)
        self.at("microbes respire", lead=.01)
        self.play(spread, w.plant.animate.scale(1.24, about_point=p(*PLANT)), run_time=1.52)
        self.at("When organisms die")
        fallen = leaf().move_to(p(-4.2, .76))
        self.add(fallen)
        self.play(FadeOut(carbon_plants), follow(fallen, (-3.66, -.10), (-3.10, -.80)),
                  run_time=1.44)
        self.at("decomposers break down")
        partners = VGroup(soil_microbe, microbe(scale=1.05).move_to(p(-3.16, -1.66)))
        label = place_label(heading("Decomposers", 0, 0), partners, dirs=(DOWN,), buff=.28)
        self.play(FadeIn(partners[1]), FadeIn(label),
                  fallen.animate.scale(.58).move_to(p(-2.82, -1.42)), run_time=1.10)
        self.play(FadeOut(fallen), run_time=.52)
        self.at("Microbial respiration returns")
        routes = [[(-2.83, -1.43), (-2.55, -.60), (-1.96, .53), (-1.55, 1.68)],
                  [(-2.35, -1.47), (-1.50, -1.45), (-.20, -1.59), (1.22, -1.65)]]
        _, travel = drift_pack(CARBON, [xy[0] for xy in routes], [xy[1:] for xy in routes], .28)
        paths = [Create(trail(xy, CARBON, 11)) for xy in routes]
        self.play(travel, LaggedStart(*paths, lag_ratio=.3), run_time=3.63)
        self.finish()


class S05Water(SpokenScene):
    def construct(self):
        self.add(watershed(), tag())
        streams = [[(1.18 + .66 * i, -.77), (1.02 + .64 * i, .45),
                    (.35 + .54 * i, 1.35), (-.82 + .62 * i, 2.12)] for i in range(7)]
        vapor = VGroup(*(oval(*row[0], .55, .29, WATER, -.16) for row in streams))
        rise = LaggedStart(*(follow(mark, *row[1:]) for mark, row in zip(vapor, streams)),
                           lag_ratio=.16)
        self.at("Water has its own route", lead=.12)
        self.play(rise, run_time=2.98)
        self.at("clouds", lead=.28)
        self.play(*(follow(d, (-1.19, 2.53), (-2.60, 2.87), (-3.65 - i * .26, 2.71))
                    for i, d in enumerate(vapor)), run_time=1.07)
        self.remove(*vapor)
        self.at("precipitation", lead=.14)
        starts = [(-5.65 + .33 * i, 2.24) for i in range(7)]
        rain, fall = drift_pack(WATER, starts,
                                [[(x + .06, .80 - .092 * i)] for i, (x, _) in enumerate(starts)], .18)
        self.play(fall, run_time=.83)
        self.at("flow across land", lead=.02)
        water_track = trail(RUNOFF, "#A1E3F2", 16)
        self.play(Create(water_track),
                  *(follow(d, *RUNOFF[min(i // 2 + 1, 4):7]) for i, d in enumerate(rain)),
                  run_time=1.56)
        self.play(FadeOut(rain), FadeOut(water_track), run_time=.34)
        self.at("It also carries")
        green = VGroup(*[token(NITROGEN, xy, .14) for xy in [(-4.40, .06), (-4.06, .04), (-3.74, -.05)]])
        self.play(LaggedStart(*(GrowFromCenter(g) for g in green), lag_ratio=.31), run_time=1.12)
        self.at("Blue runoff can")
        sheet = oval(-5.08, .55, 1.93, .72, WATER, -.25)
        sheet.set_stroke("#D1F3FC", width=5)
        self.play(FadeIn(sheet), run_time=.24)
        self.play(follow(sheet, (-4.65, .39), (-4.08, .05)), run_time=.86)
        self.at("pick up green", lead=-.12)
        passengers = VGroup(sheet, *green)
        self.add(passengers)
        self.play(follow(passengers, (-3.16, -.12), (-2.22, -.28), (-1.33, -.65)),
                  run_time=1.55)
        self.at("move it into", lead=-.05)
        current = trail(RUNOFF[4:7] + [(.79, -1.11)], "#A7E7F6", 18)
        passengers.set_z_index(2)
        self.play(Create(current), follow(passengers, (-.36, -.82), (.72, -1.08)), run_time=1.27)
        self.finish()


class S06Nitrogen(SpokenScene):
    def construct(self):
        w = watershed()
        self.add(w, tag())
        gas = token(NITROGEN, (-2.78, 2.46), .29)
        name = badge("Nitrogen gas", NITROGEN, (-.54, 2.76))
        bar = Line(p(-3.87, 1.35), p(-4.26, 1.84), stroke_color=TEXT, stroke_width=5)
        self.at("Most organisms")
        self.play(FadeIn(gas), run_time=.28)
        self.play(follow(gas, (-3.02, 2.17), (-3.37, 1.98)), run_time=1.04)
        self.at("use nitrogen gas")
        self.play(FadeIn(name), follow(gas, (-3.66, 1.85), (-3.83, 1.75)), run_time=.78)
        self.play(Create(bar), run_time=.42)
        self.at("Certain microbes", lead=.40)
        land = soil_detail()
        self.remove(w, gas, name, bar)
        self.add(land)
        gas = token(NITROGEN, (-2.48, 1.77), .35)
        name = badge("Nitrogen gas", NITROGEN, (.15, 2.67))
        root_microbe = microbe("#AED49F", 2.14).move_to(p(-2.79, -.85))
        self.add(name, gas)
        self.play(FadeIn(root_microbe), follow(gas, (-2.58, .41), (-2.83, -.81)), run_time=1.44)
        ammonia = badge("Ammonia", NITROGEN, (.15, 2.67))
        self.at("into ammonia")
        ammonia_token = block(NITROGEN, (-1.83, -.96), .72)
        self.play(swap(name, ammonia, run_time=.70), ReplacementTransform(gas, ammonia_token),
                  run_time=.70)
        gas = ammonia_token
        other = microbe("#B5CBB4", 2.15).move_to(p(-.21, -1.06)).rotate(.48)
        self.at("other microbes")
        self.play(FadeIn(other), follow(gas, (-1.02, -1.06), (-.25, -1.05)), run_time=.94)
        nitrate = badge("Nitrate", NITROGEN, (.15, 2.67))
        self.at("make nitrate")
        nitrate_token = token(NITROGEN, (.88, -.44), .40)
        self.play(swap(ammonia, nitrate, run_time=.83), ReplacementTransform(gas, nitrate_token),
                  run_time=1.24)
        gas = nitrate_token
        self.at("Plants and algae")
        uptake = trail([(.88, -.44), (-1.15, -.33), (-2.76, .03), (-3.98, .45), (-3.91, 1.81)],
                       NITROGEN, 10)
        self.play(Create(uptake), follow(gas, (-1.15, -.33), (-2.76, .03), (-3.98, .45), (-3.91, 1.81)),
                  run_time=1.63)
        self.at("or nitrate", lead=-.12)
        self.remove(land, gas, root_microbe, other, nitrate, uptake)
        bay = bay_detail()
        alga_nitrogen = token(NITROGEN, (-3.82, -.75), .35)
        self.add(bay, alga_nitrogen)
        self.play(follow(alga_nitrogen, (-4.02, -1.38), (-4.53, -1.92)),
                  bay.alga.animate.scale(1.26, about_point=p(-4.56, -1.97)), run_time=1.34)

        self.at("Food can then")
        parcel = block(NITROGEN, (-4.53, -1.92), .67)
        arrow = bay_food_arrow()
        self.play(ReplacementTransform(alga_nitrogen, parcel), run_time=.32)
        self.play(GrowArrow(arrow), follow(parcel, (-3.26, -1.38), (-2.16, -1.02), (-.98, -1.18)),
                  run_time=2.52)
        self.finish()


class S06Return(SpokenScene):
    def construct(self):
        land = soil_detail()
        self.add(land, tag())
        waste = VGroup(oval(-1.27, .43, .53, .23, "#AD825B"), oval(-1.44, .53, .34, .22, "#AD825B"))
        waste.scale(2.23).move_to(p(-.95, .40))
        dead = leaf().scale(2.28).move_to(p(-3.11, .53))
        caster = microbe("#C6DAB0", 2.78).move_to(p(-3.11, -.82))
        partner = microbe("#B9CEBD", 2.40).rotate(.48).move_to(p(-1.49, -1.23))
        matter = token(NITROGEN, (-1.23, .50), .28)
        self.at("Waste and dead bodies")
        self.play(FadeIn(waste), FadeIn(dead), GrowFromCenter(matter), run_time=.57)
        self.play(follow(waste, (-1.70, .11), (-2.08, -.53)),
                  follow(dead, (-2.20, .08), (-2.32, -.54)),
                  follow(matter, (-1.49, .13), (-2.18, -.56)), run_time=2.01)
        self.at("Decomposers return")
        self.play(GrowFromCenter(caster), GrowFromCenter(partner), FadeOut(waste), FadeOut(dead),
                  follow(matter, (-2.39, -.79), (-2.44, -1.02)), run_time=1.27)
        ammonium = badge("Ammonium", NITROGEN, (-3.03, -2.58))
        self.at("to ammonium")
        self.play(follow(matter, (-2.87, -1.43), (-3.02, -1.90)), FadeIn(ammonium), run_time=.93)
        self.at("In wet soil")
        wet = heading("Low oxygen", 4.58, -2.78)
        bacteria = microbe("#ADCBB8", 2.24).move_to(p(*MUD))
        nitrate = token(NITROGEN, (1.30, -.21), .33)
        form = badge("Nitrate", NITROGEN, (1.32, .46))
        self.play(FadeOut(caster), FadeOut(partner), FadeIn(nitrate), FadeIn(form), run_time=.52)
        puddle = oval(4.24, -1.49, 3.38, .37, "#64838A", .05)
        self.play(follow(nitrate, (1.99, -.65), (2.74, -1.16), (3.09, -1.76)),
                  GrowFromCenter(puddle), FadeIn(wet), run_time=1.84)
        self.at("bacteria can change")
        self.play(FadeIn(bacteria), follow(nitrate, (3.39, -1.92), MUD), run_time=1.56)
        self.at("nitrogen gas")
        gas_label = badge("Nitrogen gas", NITROGEN, (2.60, 2.55))
        self.play(swap(form, gas_label, run_time=.85),
                  follow(nitrate, (3.88, -1.86), (4.11, -1.54)), run_time=1.15)
        self.at("That gas returns")
        rise = trail([(4.11, -1.54), (4.29, -.82), (4.55, .20), (4.44, 1.38), (4.67, 2.58)],
                     NITROGEN, 8)
        self.play(Create(rise), follow(nitrate, (4.29, -.82), (4.55, .20), (4.44, 1.38), (4.67, 2.58)),
                  run_time=1.98)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        bay = bay_detail()
        inside = token(CARBON, (-.98, -1.18), .36)
        card = predict_overlay()
        self.add(bay, tag())
        self.at("Now follow an orange")
        self.play(GrowFromCenter(inside), run_time=1.20)
        self.at("inside the crab")
        self.play(inside.animate.scale(1.20), rate_func=there_and_back, run_time=1.38)
        self.at("When the crab respires")
        self.play(FadeIn(card.question), run_time=.78)
        self.at("which reservoir receives")
        self.play(LaggedStart(*(FadeIn(choice) for choice in card.chips), lag_ratio=.6), run_time=2.10)
        self.at("Hold your answer")
        halo = Circle(radius=.88, stroke_color=CARBON, stroke_width=10,
                      fill_color=CARBON, fill_opacity=.65).move_to(inside)
        halo.set_z_index(1)
        inside.set_z_index(2)
        shell, inset = bay.crab[1], bay.crab[2]
        self.play(GrowFromCenter(halo),
                  shell.animate.set_fill("#B0D4DF"), inset.animate.set_fill("#8BB5C7"), run_time=2.56)
        self.play(FadeOut(halo), shell.animate.set_fill(SHELL), inset.animate.set_fill("#477D96"),
                  run_time=.55, rate_func=linear)
        self.finish()


class S08Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(bay_detail(), tag(), token(CARBON, (-.98, -1.18), .36), predict_overlay())
        self.wait(4.5)


def path_tip(path, color, size):
    end = path.get_end()
    direction = end - path.point_from_proportion(.97)
    tip = ArrowTriangleFilledTip(length=size, width=size, color=color)
    tip.rotate(angle_of_vector(direction) - tip.tip_angle)
    return tip.shift(end - tip.tip_point)


def possible_route(vertices):
    path = trail(vertices, CARBON, 7)
    dashes = DashedVMobject(path, num_dashes=round(path.get_arc_length() / .25), dashed_ratio=.57)
    return VGroup(dashes, path_tip(path, CARBON, .19))


class S09Reveal(SpokenScene):
    def construct(self):
        bay = bay_detail()
        inside = token(CARBON, (-.98, -1.18), .36)
        card = predict_overlay()
        air, water, soil = card.chips
        self.add(bay, tag(), inside, card)
        self.at("The surrounding water")
        key = badge("WATER", WATER, (water.get_x(), water.get_y()), size=31)
        self.play(FadeOut(card.question), FadeOut(air), FadeOut(soil),
                  bay[1].animate.set_fill("#327286"), swap(water, key, run_time=.76),
                  rate_func=linear, run_time=.76)
        self.at("receives carbon dioxide")
        small = block(CARBON, (2.17, -.27), .70)
        dioxide = badge("Carbon dioxide", CARBON, (4.17, 1.70))
        self.play(follow(inside, (.21, -.93), (1.13, -.62), (2.17, -.27)), run_time=1.09)
        self.play(ReplacementTransform(inside, small), FadeIn(dioxide), FadeOut(key), run_time=.57)
        self.at("from the crab's respiration")
        self.play(bay[1].animate.set_fill(BAY), run_time=1.27)

        left = possible_route([(1.91, -.60), (1.18, -2.41), (-1.10, -2.64), (-3.70, -2.10)])
        up = possible_route([(2.03, .15), (1.49, 1.00), (.53, 1.95)])
        right = possible_route([(2.58, -.43), (3.61, -.88), (4.55, -1.54)])
        self.at("may later enter algae", lead=.24)
        self.play(Create(left), FadeIn(heading("Algae", -4.89, -3.03, size=28)),
                  bay.alga.animate.scale(1.23, about_point=p(-4.56, -1.97)), run_time=1.17)
        self.at("leave the water")
        self.play(Create(up), FadeIn(heading("Surface air", .50, 2.42, size=28)), run_time=1.01)
        self.at("travel elsewhere")
        self.play(Create(right), FadeIn(heading("Downstream water", 4.65, -2.20, size=28)), run_time=1.20)
        self.at("A cycle is")
        labels = [heading("possible", -2.00, -2.91, CARBON, 28),
                  heading("possible", .03, 1.33, CARBON, 28),
                  heading("possible", 4.49, -.53, CARBON, 28)]
        self.play(LaggedStart(*(FadeIn(x) for x in labels), lag_ratio=.45),
                  small.animate.set_fill("#FFB46B"), run_time=2.13)
        self.at("not one track")
        summary = caption("A network of routes", color=SUN, y=-3.53)
        self.play(FadeIn(summary), run_time=1.0)
        self.finish()


class S10Connections(SpokenScene):
    def construct(self):
        w = watershed()
        scope = tag()
        self.add(w, scope)
        runoff = trail(RUNOFF, "#A8E5F3", 24)
        self.at("paths share")
        self.play(Create(runoff), run_time=1.94)
        self.at("Blue water carries")
        water = oval(-4.7, .36, 1.82, .83, WATER, -.32)
        cargo = VGroup(water, token(NITROGEN, (-5.08, .42), .22), token(NITROGEN, (-4.34, .27), .22))
        self.play(FadeIn(cargo), run_time=.37)
        self.play(follow(cargo, (-3.56, .04), (-2.19, -.23), (-.70, -.72), (.50, -1.20)),
                  run_time=2.36)
        self.at("Algae can hold")
        self.remove(w, cargo, runoff)
        bay = bay_detail()
        self.add(bay)
        carbon = block(CARBON, (-4.94, -1.93), .73)
        nitrogen = block(NITROGEN, (-4.08, -1.93), .73)
        self.at("orange carbon")
        self.play(GrowFromCenter(carbon), run_time=.67)
        self.at("and green nitrogen")
        self.play(GrowFromCenter(nitrogen), run_time=.67)
        self.at("together")
        self.play(bay.alga.animate.scale(1.56, about_point=p(-4.56, -1.97)).set_stroke("#A5CBB0", width=13),
                  carbon.animate.shift(UP * .18), nitrogen.animate.shift(UP * .18), run_time=1.16)
        self.at("Animals receive both")
        pair = VGroup(carbon, nitrogen)
        self.add(pair)
        arrow = bay_food_arrow()
        self.play(GrowArrow(arrow), follow(pair, (-3.39, -1.48), (-2.18, -1.08), (-.98, -1.19)),
                  run_time=2.02)
        self.at("while decomposers")
        body = oval(3.25, -1.88, 1.03, .60, "#9BAC9F", -.32)
        decomposer = microbe(scale=2.19).move_to(p(3.24, -2.49))
        c_piece = block(CARBON, (3.01, -1.79), .43)
        n_piece = block(NITROGEN, (3.54, -1.85), .43)
        self.play(FadeOut(pair), FadeOut(arrow), FadeIn(body), FadeIn(decomposer),
                  FadeIn(c_piece), FadeIn(n_piece), run_time=.57)
        self.play(follow(c_piece, (2.98, -2.21), (3.08, -2.42)),
                  follow(n_piece, (3.52, -2.23), (3.46, -2.55)), FadeOut(body), run_time=.63)
        self.at("both onward again")
        self.play(follow(c_piece, (3.70, -1.86), (4.46, -1.25)),
                  follow(n_piece, (3.98, -2.75), (4.77, -2.92)), run_time=1.13)
        self.finish()


def exchange_arrow(x, start, end):
    return Arrow(p(x, start), p(x, end), color=CARBON, stroke_width=7, buff=0,
                 max_tip_length_to_length_ratio=.11)


class S10Surface(SpokenScene):
    def construct(self):
        self.add(bay_detail(with_crab=False, with_algae=False), tag())
        self.at("At the Bay's surface")
        air = heading("Air", -4.91, 2.15)
        water = heading("Seawater", -4.90, -1.45)
        self.play(FadeIn(air), FadeIn(water), run_time=.90)
        self.at("orange carbon dioxide")
        down = exchange_arrow(-2.12, 2.28, -2.26)
        particle = token(CARBON, (-1.52, 2.45), .23)
        dioxide = badge("Carbon dioxide", CARBON, (1.45, 2.63))
        self.play(GrowArrow(down), GrowFromCenter(particle), FadeIn(dioxide), run_time=1.19)
        self.at("dissolve into seawater")
        self.play(follow(particle, (-1.52, 1.41), (-1.52, .16), (-1.52, -1.84)), run_time=1.89)
        self.at("Carbon dioxide also")
        up = exchange_arrow(1.06, -2.29, 1.99)
        escaping = token(CARBON, (1.74, -2.00), .23)
        self.play(GrowArrow(up), GrowFromCenter(escaping), run_time=.86)
        self.at("comes back out")
        self.play(follow(escaping, (1.74, -.97), (1.74, .51), (1.74, 1.93)), run_time=1.72)
        self.at("Ocean absorption")
        label = heading("Ocean absorption", -3.81, -2.70, CARBON, 29)
        self.play(FadeIn(label), down.animate.set_stroke(width=12), run_time=1.08)
        self.at("two way exchange", lead=.36)
        message = caption("Direction can change", color=SUN, y=-3.53)
        next_in, next_out = token(CARBON, (-1.52, 2.18), .18), token(CARBON, (1.74, -2.18), .18)
        self.add(next_in, next_out)
        self.play(FadeIn(message), down.animate.set_stroke(width=7), up.animate.set_stroke(width=10),
                  follow(next_in, (-1.52, .64), (-1.52, -1.51)),
                  follow(next_out, (1.74, -.75), (1.74, 1.30)), run_time=2.46)
        self.finish()


class S11Rule(SpokenScene):
    def construct(self):
        w = watershed()
        self.add(w, tag())
        loop = RoundedRectangle(corner_radius=1.25, width=12.4, height=5.65, color=SUN, stroke_width=5)
        self.at("atoms move between reservoirs", lead=.72)
        self.play(Create(loop), run_time=1.83)
        self.at("processes connect")
        routes = [
            (WATER, RUNOFF[1:] + [(2.10, -1.60)]),
            (NITROGEN, [(-3.28, -2.17), (-1.31, -1.82), (.32, -1.67), (.85, -2.21)]),
            (CARBON, [CRAB, (2.75, -2.28), (1.45, -2.02), (.21, -1.16), (1.77, 2.08)]),
        ]
        curves = [trail(xy, color, 12) for color, xy in routes]
        paths = VGroup(*(VGroup(path, path_tip(path, color, .24))
                         for path, (color, _) in zip(curves, routes)))
        moving = VGroup(*(token(color, xy[0], .29) for color, xy in routes))
        self.play(FadeOut(loop), LaggedStart(*(Create(path) for path in paths), lag_ratio=.22),
                  run_time=1.34)
        self.at("connect their cycles", lead=-.38)
        self.play(*(follow(dot, *xy[1:]) for dot, (_, xy) in zip(moving, routes)), run_time=1.51)
        self.at("The crab is not")
        bay = bay_detail()
        self.remove(w, paths, moving)
        outbound = token(CARBON, (-.98, -1.18), .36)
        self.add(bay, outbound)
        exit_route = [(.12, -.91), (1.42, -.60), (2.15, -.45)]
        open_path = trail([(-.98, -1.18), *exit_route], CARBON, 11)
        self.play(Create(open_path), follow(outbound, *exit_route), run_time=2.14)
        self.at("one temporary reservoir", lead=.72)
        focus = Ellipse(width=3.08, height=1.67, stroke_color=SUN, stroke_width=5).move_to(p(-.98, -1.17))
        label = heading("Temporary reservoir", -.98, 1.82, SUN, 31)
        self.play(Create(focus), FadeIn(label), run_time=.60)
        self.at("moving watershed")
        self.remove(bay, focus, label, outbound, open_path)
        self.add(w)
        places = VGroup(heading("Air", -.14, 2.50), heading("Land", -5.44, -.34),
                        heading("Water", 4.25, -.35, WATER), heading("Microbes", -3.02, -2.64),
                        heading("Food", 2.30, -2.91))
        root_microbe = microbe(scale=1.32).move_to(p(-3.02, -1.97))
        arrow = algae_to_crab()
        self.play(LaggedStart(FadeIn(places[0]), FadeIn(places[1]), FadeIn(places[2]),
                              AnimationGroup(FadeIn(root_microbe), FadeIn(places[3])),
                              AnimationGroup(GrowArrow(arrow), FadeIn(places[4])), lag_ratio=.66),
                  run_time=3.69)
        self.finish()


class S12End(EndCard):
    LINE = "In ecosystems, atoms move between reservoirs, and processes connect their cycles."
