"""Where the Bay's Oxygen Goes.

Color map from the reference film: orange nutrients, green algae, blue
dissolved oxygen, cyan surface water, navy bottom water, gold sunlight
and grass, purple bacteria, red hypoxia, and gray dead algae.
"""
from bp_parts import *


NUTRIENT = "#F29E4C"
ALGAE = GREEN
OXYGEN = BLUE
SURFACE = "#39C6D4"
BOTTOM = "#173B68"
HABITAT = GOLD
BACTERIA = "#B58CD9"
HYPOXIA = RED
DEAD_ALGAE = "#B7B7AE"
SOIL = "#493D35"
SEDIMENT = "#51494A"
QUESTION = "Which gauge falls first?"
QUESTION_STYLE = {"y": -1.03, "left": -5.94, "size": 42}
SHORE_X, BAY_X = -2.75, 6.43
SURFACE_Y, MIX_Y, BASE_Y = 1.40, -0.65, -3.22
SURFACE_DIAL = (4.78, 0.21, 0)
BOTTOM_DIAL = (4.78, -2.14, 0)
BED = [(SHORE_X, -1.39), (-1.7, -1.76), (-0.75, -2.02), (0.32, -2.70),
       (1.65, -3.02), (3.55, -3.04), (4.55, -3.03), (BAY_X, -2.90)]
RIVER = [(-5.83, 1.63), (-4.97, 1.49), (-4.45, 1.59), (-3.66, 1.40),
         (SHORE_X, SURFACE_Y), (-1.31, 1.16), (0.70, 0.97)]


def p(x, y):
    return np.array([x, y, 0.0])


def fill(points, color, opacity=1):
    return Polygon(*(p(x, y) for x, y in points), fill_color=color,
                   fill_opacity=opacity, stroke_width=0)


def path(points, color, width=5):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [p(x, y) for x, y in points]
    )


def arrow(start, end, color, width=6):
    return Arrow(p(*start), p(*end), buff=0, color=color,
                 stroke_width=width, tip_length=0.21)


def label(text, x, y, color=TEXT, size=30):
    return T(text, size, color, weight=BOLD).move_to(p(x, y))


def bay_world(layered=False, closeup=False):
    """Reuse the shoreline and channel; the close-up crops into the channel bed."""
    if closeup:
        # Spread the channel floor across the frame and reserve the water above it.
        floor = [(2.9 * (x - 2), 2.75 * (y + 3.04) - 2.88) for x, y in BED[3:7]]
        bed = [(-6.43, -2.11), *floor[:1], *floor[1:3], (6.43, -2.87)]
        water = fill([(-6.43, -2.94), (6.43, -2.94), (6.43, 3.15),
                      (-6.43, 3.15)], BOTTOM, 0.82)
        return VGroup(water, fill([(-6.43, BASE_Y), *bed, (6.43, BASE_Y)], SEDIMENT),
                      path(bed, "#988B88", 3)).set_z_index(-5)

    land = [(-6.43, BASE_Y), (-6.43, 1.85), (-5.72, 1.95), (-4.72, 1.69),
            (-4.10, 1.77), (-3.38, 1.46), (SHORE_X, SURFACE_Y), (SHORE_X, BASE_Y)]
    soil = fill(land, SOIL)
    topsoil = fill([*land[1:-1], (SHORE_X, 1.18), (-4.10, 1.52),
                    (-4.72, 1.44), (-5.72, 1.70), (-6.43, 1.60)], "#746149")
    strata = fill([(-6.43, -1.73), (-5.36, -1.42), (-4.07, -1.71),
                   (SHORE_X, -1.46), (SHORE_X, BASE_Y), (-6.43, BASE_Y)], "#343137")
    water = fill([(SHORE_X, BASE_Y), (BAY_X, BASE_Y), (BAY_X, SURFACE_Y),
                  (SHORE_X, SURFACE_Y)], BOTTOM, 0.82)
    surface = fill([(SHORE_X, MIX_Y), (BAY_X, MIX_Y), (BAY_X, SURFACE_Y),
                    (SHORE_X, SURFACE_Y)], SURFACE, 0.37 if layered else 0)
    bed = fill([(SHORE_X, BASE_Y), *BED, (BAY_X, BASE_Y)], SEDIMENT)
    shoreline = path([(SHORE_X, SURFACE_Y), (BAY_X, SURFACE_Y)], SURFACE, 3)
    river = path(RIVER[:5], SURFACE, 6)
    world = VGroup(soil, strata, topsoil, water, surface, bed,
                   path(BED, "#988B88", 3), shoreline, river)
    for x in (-6.1, -5.78, -5.46, -5.14):
        world.add(path([(x, 0.91), (x + 0.74, 0.58), (x + 1.21, 0.59)], "#987856", 4))
    if layered:
        world.add(layer_boundary())
    return world.set_z_index(-5)


def layer_boundary():
    return DashedLine(p(SHORE_X, MIX_Y), p(BAY_X, MIX_Y), color=SURFACE,
                      stroke_opacity=0.67, stroke_width=3, dash_length=0.17)


def oxygen_gauge(value, center, name, radius=1.04):
    gauge = dial(value, center, radius=radius, label=name, color=OXYGEN)
    # The arc shows a relative amount; no numerical measurements are implied.
    gauge.remove(gauge[3])
    if name:
        gauge[-1].move_to(np.array(center) + DOWN * 0.46)
    gauge.add_to_back(always_redraw(lambda: Sector(
        radius=radius, arc_center=np.array(center), start_angle=PI,
        angle=-PI * value.get_value(), fill_color=OXYGEN, fill_opacity=0.88,
        stroke_width=0,
    )))
    return gauge


def schematic():
    return scope_tag(size=28, color=TEXT)


def fertilizer_bag():
    bag = Polygon(p(-0.44, -0.47), p(0.44, -0.47), p(0.36, 0.31), p(0.25, 0.48),
                  p(-0.25, 0.48), p(-0.36, 0.31), stroke_color=NUTRIENT,
                  stroke_width=4, fill_color=SOIL, fill_opacity=1)
    seam = path([(-0.34, 0.28), (0.34, 0.28)], NUTRIENT, 3)
    return VGroup(bag, seam).scale(1.30).move_to(p(-4.63, 2.25))


def markers(points, color, radius=0.11):
    return VGroup(*(Dot(p(x, y), radius=radius, color=color, stroke_width=0) for x, y in points))


def bloom(thick=True):
    """Algae in the surface water, with a clear window around the surface dial."""
    centers = [(-1.52, 1.04), (-0.83, 1.08), (-0.12, 1.04), (0.58, 1.12),
               (1.35, 1.02), (2.10, 1.08), (2.82, 0.99)]
    if thick:
        centers += [(-1.73, 0.66), (-1.09, 0.67), (-0.37, 0.68), (0.34, 0.71),
                    (1.09, 0.69), (1.81, 0.66), (2.48, 0.67), (3.11, 0.76)]
    return VGroup(*(Ellipse(width=0.58 + 0.11 * (i % 3), height=0.30 + 0.04 * (i % 2),
                            color=ALGAE, stroke_width=0, fill_opacity=0.88).move_to(p(x, y))
                    for i, (x, y) in enumerate(centers)))


def grasses(algae=False, dim=False):
    blades = VGroup()
    for i in range(9):
        x = -1.46 + 0.123 * i
        y = -1.80 - 0.032 * i
        tip = p(x + 0.16 * ((i % 3) - 1), y + 0.88 + 0.12 * (i % 4))
        blade = ArcBetweenPoints(p(x, y), tip, angle=0.30 * (-1) ** i,
                                 color=HABITAT, stroke_width=10 if not dim else 6)
        blades.add(blade)
    if dim:
        blades.set_opacity(0.37)
    coating = VGroup(*(Ellipse(width=0.45, height=0.29,
                               color=ALGAE, stroke_width=0, fill_opacity=0.97)
                       .rotate(0.52)
                       .move_to(blades[i].point_from_proportion(0.58))
                       for i in (1, 3, 5, 7)))
    return VGroup(blades, coating if algae else VGroup())


def sun():
    disk = Dot(radius=0.29, color=HABITAT, stroke_width=0)
    rays = VGroup(*(Line(0.39 * rotate_vector(RIGHT, a), 0.52 * rotate_vector(RIGHT, a),
                        color=HABITAT, stroke_width=3) for a in np.arange(8) * TAU / 8))
    return VGroup(disk, rays).move_to(p(-1.02, 2.60))


def sunbeams(short=False):
    start = -1.02
    end_y = 1.21 if short else -1.13
    spread = 0.27 if short else 0.82
    cone = fill([(start - 0.21, 1.99), (start + 0.21, 1.99),
                 (start + spread, end_y), (start - spread, end_y)], HABITAT, 0.67)
    return VGroup(cone, *(Line(p(start + dx * 0.15, 1.99), p(start + dx * spread, end_y),
                             color=HABITAT, stroke_width=7, stroke_opacity=0.85)
                         for dx in (-1, 0, 1)))


def low_water():
    """Shading locates oxygen-poor water in the deep channel."""
    return fill([*BED[3:], (BAY_X, -1.85), (4.9, -1.78), (2.45, -1.83),
                 (1.45, -2.1), (0.32, -2.70)], HYPOXIA, 0.29).set_z_index(-4)


def detritus(points, radius=0.13):
    return VGroup(*(Ellipse(width=radius * 2.6, height=radius * 1.6,
                           color=DEAD_ALGAE, stroke_width=0, fill_opacity=0.95)
                    .rotate((-1)**i * 0.4).move_to(p(x, y))
                    for i, (x, y) in enumerate(points)))


def bacteria(points, scale=1):
    cells = VGroup()
    for i, (x, y) in enumerate(points):
        body = RoundedRectangle(width=0.74, height=0.34, corner_radius=0.16,
                                stroke_color=BACTERIA, stroke_width=3,
                                fill_color=BACTERIA, fill_opacity=0.46)
        cells.add(body.scale(scale).rotate((i % 3 - 1) * 0.5).move_to(p(x, y)))
    return cells


def fish(at, scale=1):
    body = Ellipse(width=0.94, height=0.46, color=TEXT, stroke_width=3,
                   fill_color=OXYGEN, fill_opacity=0.71)
    tail = Polygon(p(-0.40, 0), p(-0.71, 0.20), p(-0.71, -0.20),
                   stroke_color=TEXT, stroke_width=3, fill_color=OXYGEN, fill_opacity=0.71)
    eye = Dot(p(0.24, 0.075), radius=0.045, color=TEXT, stroke_width=0)
    return VGroup(body, tail, eye).scale(scale).move_to(at)


def crab(at, scale=1):
    body = Ellipse(width=0.69, height=0.42, color=TEXT, stroke_width=3,
                   fill_color=OXYGEN, fill_opacity=0.18)
    legs = VGroup(*(path([(s * 0.21, -0.08), (s * 0.43, -0.12), (s * 0.53, -0.25)],
                         TEXT, 3) for s in (-1, 1)))
    claws = VGroup(*(path([(s * 0.28, 0.06), (s * 0.45, 0.14), (s * 0.55, 0.32),
                           (s * 0.41, 0.26)], TEXT, 3) for s in (-1, 1)))
    return VGroup(legs, claws, body).scale(scale).move_to(at)


def oyster(at, scale=1):
    shell = ArcPolygon(p(-0.55, 0.02), p(-0.33, 0.25), p(0.04, 0.32), p(0.39, 0.21),
                       p(0.52, -0.01), p(0.10, -0.29), angle=0.32, color=TEXT,
                       stroke_width=3, fill_color=OXYGEN, fill_opacity=0.62)
    ribs = VGroup(*(ArcBetweenPoints(p(x, y), p(0.09, -0.19), angle=0.20,
                                    color=TEXT, stroke_width=2)
                    for x, y in [(-0.31, 0.14), (-0.06, 0.21), (0.20, 0.16), (0.36, 0.06)]))
    return VGroup(shell, ribs).scale(scale).move_to(at)


def prediction_state():
    world = bay_world(layered=True)
    upper, lower = ValueTracker(0.78), ValueTracker(0.78)
    top = oxygen_gauge(upper, SURFACE_DIAL, "surface oxygen")
    bottom = oxygen_gauge(lower, BOTTOM_DIAL, "bottom oxygen")
    pattern = [(1.16, 0.83), (1.63, 0.46), (2.14, 1.10), (2.62, 0.69), (3.13, 0.38)]
    upper_dots = markers(pattern, OXYGEN, 0.21)
    lower_dots = markers([(x, y - 2.33) for x, y in pattern], OXYGEN, 0.21)
    return world, upper, lower, top, bottom, upper_dots, lower_dots


def season_strip(entries):
    """Ordinal season strip with evenly spaced stops, not a data axis."""
    line = Line(p(-5.75, 2.49), p(5.30, 2.49), color=GREY, stroke_width=4)
    ticks = VGroup(*(Line(p(x, 2.40), p(x, 2.58), color=TEXT, stroke_width=3) for x, _ in entries))
    labels = VGroup(*(label(name, x, 3.03, size=28) for x, name in entries))
    return VGroup(line, ticks, labels)


class S00Hook(SpokenScene):
    def construct(self):
        world = bay_world()
        bag = fertilizer_bag()
        bag_name = label("fertilizer", -4.63, 3.25, NUTRIENT)
        value = ValueTracker(0.26)
        gauge = oxygen_gauge(value, BOTTOM_DIAL, "bottom oxygen")
        trace = DashedVMobject(path([(-3.88, 2.11), (-1.11, 2.11), (2.0, 1.91),
                                     (3.52, 0.49), (3.52, -1.18)], TEXT, 12), num_dashes=18)
        question = label("?", 0.36, 2.80, size=98)
        self.add(world, bag, gauge, schematic())
        self.at("how can")
        self.play(Create(trace), run_time=3.3)
        self.at("bottom short")
        self.play(FadeIn(question), FadeIn(bag_name), run_time=0.65)
        self.at("the fertilizer never")
        self.play(Uncreate(trace), FadeOut(question), run_time=3.10)
        self.at("follow this")
        route = path(RIVER, SURFACE, 23)
        bay_name = label("Chesapeake Bay", 2.58, 2.09, size=42)
        self.play(Create(route), run_time=1.85)
        self.play(FadeIn(bay_name), run_time=0.55)
        self.at("deep channel")
        channel = path(BED[2:7], TEXT, 15)
        self.play(Create(channel), run_time=1.4)
        self.at("living chain")
        self.play(FadeOut(channel), FadeOut(route), FadeOut(bag_name), FadeOut(bay_name), run_time=1.15)
        self.at("summer water")
        self.play(FadeIn(bay_world(layered=True)[4]), Create(layer_boundary()), run_time=1.04)
        self.finish()


class S01Title(TitleCard):
    LESSON = "The Chesapeake Under Pressure"
    TITLE = "Where the Bay's Oxygen Goes"

    def construct(self):
        self.add(bay_world(layered=True).fade(0.68))
        lesson = label(self.LESSON, 0, 0.91, TEAL, 30)
        title = T(self.TITLE, 53, TEXT, font=TITLE_FONT).move_to(p(0, 0.07))
        rule = Line(p(-1.20, -0.67), p(1.20, -0.67), color=GOLD, stroke_width=4)
        self.play(FadeIn(lesson), FadeIn(title), GrowFromCenter(rule), run_time=0.51)
        self.wait(1.11)
        self.play(FadeOut(VGroup(lesson, title, rule)), run_time=0.32)


class S02Watershed(SpokenScene):
    def construct(self):
        value = ValueTracker(0.78)
        self.add(bay_world(), oxygen_gauge(value, BOTTOM_DIAL, "bottom oxygen"), schematic())
        watershed_edge = [(-6.48, -2.73), (-6.48, 2.0), (-5.76, 2.80), (-3.63, 2.80),
                          (-2.54, 1.58), (-2.49, 0.57), (-3.29, -0.84), (-4.61, -2.52)]
        outline = path([*watershed_edge, watershed_edge[0]], NUTRIENT, 10)
        ground = fill(watershed_edge, NUTRIENT, 0.31).set_z_index(-4)
        watershed = label("watershed", -4.61, 2.32, NUTRIENT)
        self.at("a watershed is")
        self.play(Create(outline), FadeIn(ground), run_time=2.7)
        self.at("river lake or bay")
        self.play(FadeIn(watershed), run_time=0.60)
        drops = VGroup(*(Line(p(x, y), p(x - 0.18, y - 0.40), color=SURFACE,
                              stroke_width=9) for x, y in [(-5.96, 3.38), (-5.65, 2.85), (-5.31, 3.14),
                                                           (-4.96, 3.42), (-4.60, 2.98), (-4.28, 3.33),
                                                           (-3.97, 2.83), (-3.62, 3.33)]))
        self.at("rain becomes runoff")
        self.play(FadeOut(outline), FadeOut(watershed), FadeOut(ground), run_time=0.32)
        self.play(FadeIn(drops), run_time=0.30)
        runoff = path(RIVER, SURFACE, 23)
        self.play(drops.animate.shift(DOWN * 1.19), Create(runoff), run_time=2.10)
        self.play(FadeOut(drops), run_time=0.45)

        field, lawn = label("fields", -5.70, 0.09), label("lawns", -3.69, 0.09)
        waste, air = label("wastewater", -4.72, -1.44), label("air", -3.24, 3.18)
        field_dots = markers([(-6.03, 0.61), (-5.43, 0.69)], NUTRIENT, 0.27)
        lawn_dots = markers([(-4.28, 0.65), (-3.68, 0.57)], NUTRIENT, 0.27)
        waste_dots = markers([(-4.27, -0.86), (-3.90, -0.80)], NUTRIENT, 0.17)
        air_dots = markers([(-3.16, 2.47), (-2.79, 2.34)], NUTRIENT, 0.17)
        self.at("orange nutrient markers")
        self.play(FadeIn(field_dots), FadeIn(lawn_dots), run_time=0.55)
        self.at("fields")
        self.play(FadeIn(field), field_dots.animate.shift(p(0.44, 0.97)), run_time=0.92)
        self.at("lawns")
        self.play(FadeIn(lawn), lawn_dots.animate.shift(p(0.53, 0.91)), run_time=0.50)
        self.at("wastewater")
        self.play(FadeIn(waste), FadeIn(waste_dots, shift=RIGHT * 0.42), run_time=0.63)
        self.at("the air")
        self.play(FadeIn(air), FadeIn(air_dots, shift=DOWN * 0.36), run_time=0.55)
        arrivals = VGroup(field_dots, lawn_dots, waste_dots, air_dots)
        mouth = markers([(-2.26, 1.18), (-2.03, 1.11), (-1.85, 1.20), (-1.57, 1.14),
                         (-1.30, 1.16), (-1.02, 1.11), (-0.80, 1.16), (-0.54, 1.04)], NUTRIENT)
        self.at("here nutrients mean")
        self.play(FadeOut(VGroup(field, lawn, waste, air)), run_time=0.33)
        self.play(ReplacementTransform(arrivals, mouth), run_time=0.92)
        self.at("nitrogen and phosphorus")
        self.play(FadeIn(label("nitrogen + phosphorus", 1.62, 2.21, NUTRIENT)), run_time=0.65)
        self.finish()


class S03Bloom(SpokenScene):
    def construct(self):
        value = ValueTracker(0.78)
        grass, solar, rays = grasses(), sun(), sunbeams()
        nutrients = markers([(-2.26, 1.18), (-2.03, 1.11), (-1.85, 1.20), (-1.57, 1.14),
                             (-1.30, 1.16), (-1.02, 1.11), (-0.80, 1.16), (-0.54, 1.04)], NUTRIENT)
        thin, thick = bloom(False), bloom()
        self.add(bay_world(), oxygen_gauge(value, BOTTOM_DIAL, "bottom oxygen"), schematic(),
                 grass, solar, nutrients)
        self.at("the orange markers")
        self.play(nutrients.animate.shift(RIGHT * 1.05), Create(rays), run_time=2.6)
        self.at("green algae multiply")
        self.play(ReplacementTransform(nutrients, thin), run_time=1.22)
        self.at("thin layer")
        self.play(FadeIn(thick[7:], shift=RIGHT * 0.25), run_time=1.08)
        self.at("thick bloom")
        bloom_name = label("algal bloom", 1.97, 2.10, ALGAE, 40)
        self.play(FadeIn(bloom_name), run_time=0.55)
        self.at("the bloom shades")
        self.play(Transform(rays, sunbeams(True)), grass[0].animate.set_opacity(0.46), run_time=1.9)
        self.at("some algae also")
        coating = grasses(algae=True)[1]
        coating_name = label("algae on grass", -4.42, -0.99, ALGAE, 42)
        self.play(LaggedStart(*(GrowFromCenter(dot) for dot in coating), lag_ratio=0.50),
                  FadeIn(coating_name), run_time=2.65)
        self.at("less light reaches")
        self.play(grass[0].animate.set_opacity(0.29), FadeOut(bloom_name), FadeOut(coating_name), run_time=1.25)
        self.at("dead algae begin")
        fragments = detritus([(1.00, 0.42), (1.56, 0.23), (2.15, 0.48), (2.75, 0.30)], 0.23)
        self.play(FadeIn(fragments), run_time=0.38)
        self.play(LaggedStart(*(m.animate.shift(p(0.18, -1.74 - 0.10 * i))
                                for i, m in enumerate(fragments)), lag_ratio=0.17), run_time=1.38)
        self.finish()


class S04Decomposition(SpokenScene):
    def construct(self):
        value = ValueTracker(0.78)
        gauge = oxygen_gauge(value, (3.91, -0.61, 0), "dissolved oxygen", radius=1.49)
        fragments = detritus([(-4.94, -1.12), (-3.67, -1.49), (-2.60, -1.36), (-1.45, -1.64)], 0.42)
        cells = bacteria([(-5.48, 0.58), (-3.96, 0.57), (-2.61, 0.21), (-1.21, 0.55)], 1.53)
        self.add(bay_world(closeup=True), fragments, cells)
        self.at("at the bottom")
        self.play(LaggedStart(*(cell.animate.move_to(crumb.get_center() + UP * 0.48)
                                for cell, crumb in zip(cells, fragments)), lag_ratio=0.16), run_time=2.8)
        self.at("bacteria are decomposers")
        name = label("bacteria", -3.24, 1.96, BACTERIA, 46)
        self.play(FadeIn(name), run_time=0.52)
        self.at("living things that break")
        self.play(LaggedStart(*(crumb.animate.scale(0.48) for crumb in fragments),
                              lag_ratio=0.23), run_time=2.13)
        oxygen = markers([(-5.04, 0.90), (-3.62, 0.94), (-2.41, 0.80), (-1.06, 0.93),
                          (-3.65, 0.07), (-1.82, 1.29)], OXYGEN, 0.24)
        self.at("they use blue")
        self.play(FadeIn(gauge), FadeIn(oxygen), FadeIn(schematic()), run_time=0.63)
        self.at("while they work")
        self.play(LaggedStart(*(FadeOut(dot, target_position=cells[i].get_center())
                                for i, dot in enumerate(oxygen[:3])), lag_ratio=0.25),
                  value.animate.set_value(0.58), run_time=1.45)
        self.at("dissolved oxygen is")
        gas = markers([(0.13, 1.55), (0.72, 1.86), (1.39, 1.49), (1.94, 1.91)], OXYGEN, 0.20)
        self.play(FadeIn(gas), run_time=0.52)
        self.at("mixed into water")
        self.play(LaggedStart(*(dot.animate.shift(p(-0.24 * i, -1.81 + 0.22 * i))
                                for i, dot in enumerate(gas)), lag_ratio=0.24), run_time=2.54)
        self.at("fish crabs and oysters")
        animals = VGroup(fish(p(1.61, -1.98)), crab(p(3.37, -1.98)), oyster(p(5.06, -1.98)))
        names = VGroup(label("fish", 1.61, -2.63), label("crab", 3.37, -2.63),
                       label("oyster", 5.06, -2.63))
        self.play(LaggedStart(*(FadeIn(x, shift=UP * 0.12) for x in animals), lag_ratio=0.24), run_time=0.92)
        self.play(FadeIn(names), run_time=0.44)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        world, upper, lower, top, bottom, upper_dots, lower_dots = prediction_state()
        upper.set_value(0.14)
        lower.set_value(0.14)
        self.add(bay_world(), schematic())
        self.at("now split the bay")
        self.play(FadeIn(world), run_time=1.44)
        self.at("surface layer")
        self.play(FadeIn(top), run_time=0.70)
        self.at("navy bottom layer")
        self.play(FadeIn(bottom), run_time=0.70)
        self.at("both begin with oxygen")
        self.play(upper.animate.set_value(0.78), lower.animate.set_value(0.78),
                  FadeIn(upper_dots), FadeIn(lower_dots), run_time=2.05)
        self.at("if the layers barely")
        divider = path([(SHORE_X, MIX_Y), (BAY_X, MIX_Y)], SURFACE, 22)
        self.play(ShowPassingFlash(divider, time_width=0.70), run_time=1.87)
        self.at("which oxygen gauge")
        self.play(FadeIn(question_card(QUESTION, **QUESTION_STYLE)), run_time=0.61)
        self.finish()


class S06Pause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_STYLE
    SECONDS = 4.5
    RING_AT = (-5.50, -2.23, 0)

    def backdrop(self):
        world, _, _, top, bottom, upper_dots, lower_dots = prediction_state()
        return VGroup(world, top, bottom, upper_dots, lower_dots, schematic())

    def construct(self):
        self.add(self.backdrop(), question_card(self.QUESTION, **self.CARD))
        ring, run = countdown(self.SECONDS, center=self.RING_AT, radius=0.72)
        ring[0].set_fill(opacity=0)
        remaining = ValueTracker(1)
        disk = always_redraw(lambda: Sector(radius=0.65, arc_center=np.array(self.RING_AT),
                                            start_angle=PI / 2, angle=max(0.001, remaining.get_value()) * TAU,
                                            fill_color=HABITAT, fill_opacity=0.75, stroke_width=0))
        self.add(disk, ring)
        self.play(run, remaining.animate.set_value(0), run_time=self.SECONDS, rate_func=linear)


class S07Layers(SpokenScene):
    def construct(self):
        world, _, lower, top, bottom, upper_dots, oxygen = prediction_state()
        self.add(world, top, bottom, upper_dots, oxygen, schematic(), question_card(QUESTION, **QUESTION_STYLE))
        question = self.mobjects[-1]
        self.at("the bottom gauge falls")
        self.play(FadeOut(question), FadeOut(oxygen[-1], shift=DOWN * 0.38),
                  lower.animate.set_value(0.54), run_time=2.02)
        fresh = path(RIVER, SURFACE, 24)
        self.at("fresh river water")
        self.play(Create(fresh), run_time=1.58)
        fresh_name = label("fresh river water", 0.42, 2.15, SURFACE, 42)
        salty_name = label("saltier seawater", -0.95, -1.12, TEXT, 34)
        self.at("saltier heavier seawater")
        self.play(FadeIn(fresh_name), FadeIn(salty_name), run_time=0.65)
        self.at("the boundary slows")
        self.play(ShowPassingFlash(path([(SHORE_X, MIX_Y), (BAY_X, MIX_Y)], SURFACE, 17), time_width=0.68),
                  FadeOut(fresh), run_time=2.05)
        self.at("surface water still exchanges")
        exchange_points = [p(0.05, 3.15), p(0.05, -0.07), p(0.31, -0.36), p(2.70, -0.36)]
        exchange = TipableVMobject(stroke_color=OXYGEN, stroke_width=19, tip_length=0.38)
        exchange.set_points_as_corners(exchange_points)
        tip = exchange.create_tip()
        exchange.set_points_as_corners([*exchange_points[:-1], tip.base])
        self.play(FadeOut(fresh_name), FadeOut(salty_name), run_time=0.37)
        self.play(Create(exchange), run_time=2.48)
        self.play(GrowFromPoint(tip, tip.base), run_time=0.29)
        cells = bacteria([(1.25, -2.47), (2.10, -2.55), (2.91, -2.49)], 0.73)
        settled = detritus([(1.53, -2.62), (2.46, -2.69), (3.18, -2.71)])
        self.at("below decomposition")
        self.play(FadeOut(exchange), FadeOut(tip), FadeIn(cells), FadeIn(settled), run_time=0.59)
        self.play(LaggedStart(*(FadeOut(dot, target_position=cells[i % 3].get_center())
                                for i, dot in enumerate(oxygen[:-1])), lag_ratio=0.24),
                  lower.animate.set_value(0.26), run_time=3.45)
        self.at("water this low")
        swimmer = fish(p(-0.04, -1.93), 1.25)
        self.play(FadeIn(swimmer), FadeIn(low_water()), run_time=0.40)
        self.play(swimmer.animate.move_to(p(1.86, 0.36)), run_time=1.0)
        self.at("is hypoxia")
        self.play(FadeIn(label("hypoxia", -0.19, -1.17, HYPOXIA, 36)), run_time=0.6)
        self.finish()


class S08Season(SpokenScene):
    def construct(self):
        value = ValueTracker(0.26)
        gauge = oxygen_gauge(value, BOTTOM_DIAL, "bottom oxygen")
        season = season_strip([(-4.50, "spring runoff"), (3.68, "summer warmth")])
        pointer = Dot(p(-4.50, 2.49), radius=0.19, color=HABITAT, stroke_width=0)
        settled = detritus([(0.97, -2.56), (1.96, -2.61), (2.99, -2.64)], 0.24)
        cells = bacteria([(0.78, -1.35), (1.85, -1.29), (2.99, -1.34)], 1.24)
        self.add(bay_world(layered=True), season, pointer, settled, cells, gauge, schematic())
        self.at("warm water holds less")
        heat = VGroup(*(CubicBezier(p(x, 1.62), p(x - 0.24, 1.83), p(x + 0.24, 2.04), p(x, 2.20),
                                    color=HABITAT, stroke_width=10) for x in (3.18, 3.68, 4.18)))
        warmer_surface = fill([(SHORE_X, MIX_Y + 0.04), (BAY_X, MIX_Y + 0.04),
                               (BAY_X, SURFACE_Y - 0.04), (SHORE_X, SURFACE_Y - 0.04)],
                              HABITAT, 0.27).set_z_index(-4)
        self.play(pointer.animate.move_to(p(3.68, 2.49)), Create(heat),
                  FadeIn(warmer_surface), value.animate.set_value(0.21), run_time=2.64)
        self.at("bacteria decompose faster")
        self.play(LaggedStart(*(cell.animate.move_to(crumb.get_center() + UP * 0.39)
                                for cell, crumb in zip(cells, settled)), lag_ratio=0.24), run_time=1.35)
        self.play(LaggedStart(*(crumb.animate.scale(0.45) for crumb in settled), lag_ratio=0.23),
                  run_time=1.52)
        self.at("that strengthens the summer")
        self.play(value.animate.set_value(0.12), FadeOut(settled), FadeIn(low_water()), run_time=2.47)
        self.at("the deep channel")
        low = path(BED[3:7], HYPOXIA, 15)
        self.play(Create(low), run_time=1.95)
        self.at("in summer not winter")
        self.play(FadeIn(label("summer shortage", 0.75, -1.18, HYPOXIA, 38)), run_time=0.64)
        self.finish()


class S09Timing(SpokenScene):
    def construct(self):
        value = ValueTracker(0.78)
        gauge = oxygen_gauge(value, BOTTOM_DIAL, "bottom oxygen")
        entries = [(-5.14, "late winter"), (-1.92, "spring"), (4.49, "summer")]
        calendar = season_strip(entries)
        cursor = Dot(p(entries[0][0], 2.49), radius=0.21, color=HABITAT, stroke_width=0)
        span = arrow((-5.14, 2.03), (4.49, 2.03), HABITAT, 20)
        self.add(bay_world(layered=True), gauge, schematic(), calendar, cursor)
        self.at("the chain also has")
        self.play(GrowArrow(span), run_time=1.9)
        self.at("much nitrogen arrives")
        self.play(FadeOut(span), run_time=0.38)
        stream = path(RIVER, SURFACE, 23)
        incoming = markers([(-5.67, 1.62), (-5.20, 1.52), (-4.71, 1.55), (-4.26, 1.57)], NUTRIENT, 0.22)
        nitrogen = label("nitrogen", -4.72, 2.04, NUTRIENT, 34)
        self.play(FadeIn(incoming), FadeIn(nitrogen), run_time=0.55)
        self.at("high river flow")
        mouths = [(-1.04, 0.91), (-0.48, 1.02), (0.17, 0.93), (0.78, 0.97)]
        self.play(Create(stream), cursor.animate.move_to(p(-1.92, 2.49)),
                  *(MoveAlongPath(dot, path([tuple(dot.get_center()[:2]), *RIVER[3:6], end], SURFACE))
                    for dot, end in zip(incoming, mouths)), run_time=3.05)
        self.at("algae grow die and sink")
        growth = bloom(False)
        self.play(ReplacementTransform(incoming, growth), FadeOut(nitrogen), FadeOut(stream), run_time=0.79)
        dead = detritus([(0.78, 0.63), (1.36, 0.47), (1.94, 0.60), (2.52, 0.46)], 0.22)
        self.play(FadeIn(dead), run_time=0.44)
        self.play(LaggedStart(*(d.animate.shift(p(0.23, -2.94 + i * 0.07)) for i, d in enumerate(dead)),
                              lag_ratio=0.12), run_time=1.62)
        self.at("decomposition can continue")
        cells = bacteria([(1.25, -1.83), (2.10, -1.80), (2.85, -1.95)], 1.02)
        self.play(FadeIn(cells), run_time=0.44)
        self.play(cursor.animate.move_to(p(4.49, 2.49)), value.animate.set_value(0.18),
                  dead.animate.set_opacity(0.34), run_time=2.26)
        self.at("spring nutrient inputs")
        forecast = arrow((-1.92, 1.97), (4.49, 1.97), NUTRIENT, 19)
        self.play(GrowArrow(forecast), run_time=1.36)
        self.at("summer hypoxia")
        self.play(FadeIn(label("summer hypoxia", 1.10, -1.27, HYPOXIA, 38)),
                  FadeIn(low_water()), run_time=0.60)
        self.finish()


def chain_symbols():
    value = ValueTracker(0.78)
    pictures = VGroup(
        markers([(-5.53, 0.49), (-5.20, 0.84), (-4.90, 0.48), (-5.20, 0.35)], NUTRIENT, 0.15),
        bloom().stretch_to_fit_width(1.45).stretch_to_fit_height(0.70).move_to(p(-2.68, 0.62)),
        detritus([(-0.89, 0.90), (-0.56, 0.66), (-0.31, 0.40), (-0.62, 0.30)], 0.15),
        bacteria([(1.78, 0.76), (2.03, 0.43), (2.35, 0.80)], 0.91),
        oxygen_gauge(value, (4.78, 0.27, 0), "", radius=0.84),
    )
    names = VGroup(label("nutrients", -5.20, -0.25, NUTRIENT),
                   label("algal bloom", -2.68, -0.25, ALGAE),
                   label("dead algae", -0.23, -0.25, DEAD_ALGAE),
                   label("bacteria", 2.04, -0.25, "#DDC8F0"),
                   label("oxygen loss", 4.78, -0.25, OXYGEN))
    connections = VGroup(*(arrow((a, 0.56), (b, 0.56), TEXT)
                           for a, b in [(-4.60, -3.49), (-1.88, -1.20), (-0.09, 1.22), (2.87, 3.72)]))
    return value, pictures, names, connections


class S10Chain(SpokenScene):
    def construct(self):
        value, pictures, names, connections = chain_symbols()
        world = bay_world(layered=True)
        self.add(world, pictures[0], schematic())
        self.at("this process is")
        self.play(FadeIn(label("eutrophication", 0.12, 2.54, HABITAT, 46)), run_time=0.72)
        self.at("nutrient enrichment")
        self.play(FadeIn(names[0]), GrowArrow(connections[0]), run_time=0.72)
        self.at("feeds too much algae")
        self.play(FadeIn(pictures[1]), FadeIn(names[1]), run_time=0.56)
        self.play(GrowArrow(connections[1]), FadeIn(pictures[2], shift=DOWN * 0.36), FadeIn(names[2]), run_time=0.78)
        self.play(GrowArrow(connections[2]), FadeIn(pictures[3]), FadeIn(names[3]), run_time=0.67)
        self.at("oxygen loss")
        self.play(GrowArrow(connections[3]), FadeIn(pictures[4]), FadeIn(names[4]), run_time=0.57)
        poor_water = low_water()
        self.play(value.animate.set_value(0.20), FadeIn(poor_water), run_time=1.45)
        animal = fish(p(2.29, -1.76), 1.54)
        shell = oyster(p(2.70, -2.57), 1.24)
        self.at("animals that can leave")
        self.play(FadeIn(animal), FadeIn(shell), run_time=0.48)
        self.play(animal.animate.move_to(p(5.54, -1.20)), run_time=2.06)
        self.at("others may sicken")
        self.play(shell.animate.set_opacity(0.22), run_time=1.71)
        self.at("follow the cause carefully")
        self.play(FadeOut(animal), FadeOut(shell), FadeOut(poor_water), run_time=0.56)
        self.play(LaggedStart(*(GrowArrow(link.copy().set_color(HABITAT).set_stroke(width=12))
                               for link in connections), lag_ratio=0.35, remover=True), run_time=1.70)
        self.at("nutrients start the chain")
        source = RoundedRectangle(width=2.16, height=1.70, corner_radius=0.18,
                                  fill_color=NUTRIENT, fill_opacity=0.36, stroke_width=0)
        source.move_to(p(-5.20, 0.25)).set_z_index(-2)
        self.play(FadeIn(source), run_time=1.04)
        self.at("living things use")
        consumer = source.copy().stretch_to_fit_width(2.05).move_to(p(2.04, 0.25)).set_fill(BACTERIA, 0.42)
        self.play(FadeOut(source), FadeIn(consumer), value.animate.set_value(0.11), run_time=1.54)
        self.finish()


class S11Refine(SpokenScene):
    def construct(self):
        value = ValueTracker(0.26)
        gauge = oxygen_gauge(value, BOTTOM_DIAL, "bottom oxygen")
        grass, coating = grasses(algae=True)
        solar, light = sun(), sunbeams()
        self.add(bay_world(layered=True), bloom(), grass, gauge, schematic())
        self.at("low oxygen is")
        self.play(FadeIn(solar), Create(light), run_time=2.18)
        self.at("algae on grass blades")
        coating_name = label("algae on grass", -4.42, -0.99, ALGAE, 42)
        self.play(LaggedStart(*(GrowFromCenter(dot) for dot in coating), lag_ratio=0.39),
                  FadeIn(coating_name), run_time=1.08)
        self.at("block sunlight")
        self.play(Transform(light, sunbeams(True)), run_time=1.46)
        self.at("weaken underwater grass")
        wilted = grass.copy().stretch(0.66, 1, about_edge=DOWN).set_opacity(0.35)
        self.play(Transform(grass, wilted), FadeOut(coating), FadeOut(coating_name), run_time=1.54)
        habitat = label("weaker grass habitat", -4.06, -2.52, HABITAT, 34)
        self.play(FadeIn(habitat), run_time=0.65)
        self.at("a second harm")
        fragments = detritus([(1.22, 0.39), (1.79, 0.46), (2.37, 0.30), (2.96, 0.40)], 0.22)
        cells = bacteria([(1.40, -2.36), (2.14, -2.52), (3.11, -2.34)], 0.91)
        self.play(FadeIn(fragments), FadeIn(cells), run_time=0.58)
        self.play(LaggedStart(*(d.animate.shift(p(0.10, -2.86)) for d in fragments), lag_ratio=0.15),
                  run_time=1.95)
        self.play(value.animate.set_value(0.15), FadeIn(low_water()), run_time=1.13)
        self.at("weather changes")
        wind = VGroup(*(CubicBezier(p(-6.02, y), p(-5.49, y), p(-4.57, y - 0.12), p(-4.68, y + 0.24),
                                    color=TEXT, stroke_width=10) for y in (2.58, 2.99, 3.30)))
        rain = VGroup(*(Line(p(x, 2.92), p(x - 0.15, 2.61), color=SURFACE,
                             stroke_width=9) for x in (-3.82, -3.42, -3.02)))
        self.play(Create(wind), Create(rain), run_time=1.34)
        self.at("human nutrient inputs")
        self.play(FadeOut(wind), FadeOut(rain), FadeOut(habitat), run_time=0.45)
        route = path(RIVER[:5], NUTRIENT, 17)
        extra = markers([(-5.72, 1.62), (-5.25, 1.57), (-4.76, 1.55), (-4.27, 1.54)], NUTRIENT, 0.19)
        self.play(Create(route), FadeIn(extra), run_time=0.82)
        self.at("people can reduce")
        self.play(FadeOut(extra[1:]), FadeOut(route), FadeIn(label("fewer nutrient inputs", -4.52, 2.46, NUTRIENT)),
                  run_time=0.89)
        self.finish()


class S12End(EndCard):
    LINE = "Extra nutrients feed algae; bacteria use oxygen while poor mixing limits replacement."
