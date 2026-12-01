"""One Door for Two Cycles, chapter 2 of The Carbon and Water Cycles.

Chapter 1 palette: teal for the air-tub level, green for photosynthesis,
orange for respiration, brown for decomposition and soil, red for burning,
dark blue for ocean exchange, and light blue for water. Gold marks
sunlight and sugar. Carbon dioxide entering a leaf uses the green of the
air-to-oak photosynthesis arrow. Heat leaving the oak is red-orange.
"""
from bp_parts import *


ORANGE = "#F29E4C"
BROWN = "#A8825A"
OCEAN_BLUE = "#356C9A"
WATER_BLUE = "#65C7E8"
HEAT_RED = "#E05A47"

GROUND = -1.67
OAK_X = -0.6
START_PPM = 430.51  # May and August, rounded only for display in the replay.
SUMMER_PPM = 425.48
QUESTION = "Green arrow: thicker, thinner or the same?"
QUESTION_CARD = {"y": -3.3, "size": 34}
PORE_X = 0.25
PORE_Y = 0.3


def pt(x, y):
    return np.array([x, y, 0.0])


def path(points, color, width, smooth=False):
    line = VMobject(stroke_color=color, stroke_width=width)
    coords = [pt(x, y) for x, y in points]
    if smooth:
        return line.set_points_smoothly(coords)
    return line.set_points_as_corners(coords)


def flow_arrow(start, end, color, width=8, tip=0.25):
    return Arrow(pt(*start), pt(*end), buff=0.035, color=color, stroke_width=width,
                 tip_length=tip, max_tip_length_to_length_ratio=0.32,
                 max_stroke_width_to_length_ratio=12)


def label(text, x, y, color=TEXT, size=32):
    return T(text, size, color, weight=BOLD).move_to(pt(x, y))


def schematic(left=False):
    tag = scope_tag("schematic", size=28, color=TEXT)
    return tag.move_to(pt(-5.45, -3.13)) if left else tag


def oak():
    """Chapter 1's oak, enlarged around its base for the water-cycle cutaway."""
    trunk = Polygon(pt(-0.35, -2.35), pt(0.36, -2.35), pt(0.22, -0.45), pt(-0.18, -0.45),
                    stroke_color=BROWN, stroke_width=4, fill_color=BROWN, fill_opacity=0.55)
    branches = VGroup(Line(pt(0, -0.65), pt(-0.8, 0.4), color=BROWN, stroke_width=6),
                      Line(pt(0, -0.5), pt(0.8, 0.5), color=BROWN, stroke_width=6))
    crowns = VGroup(*[Ellipse(width=1.75, height=1.35, stroke_color=GREEN, stroke_width=3,
                             fill_color=GREEN, fill_opacity=0.30).move_to(pt(dx, 0.55 + dy))
                      for dx, dy in [(-0.75, 0), (0, 0.45), (0.78, 0), (0, -0.12)]])
    return (VGroup(trunk, branches, crowns)
            .scale(1.12, about_point=pt(0, -2.35)).shift(pt(OAK_X, GROUND + 2.35)))


def deer():
    body = Ellipse(width=1.25, height=0.62, stroke_color=GOLD, stroke_width=3,
                   fill_color=GOLD, fill_opacity=0.22).move_to(pt(0, -1.76))
    neck = Line(pt(0.42, -1.58), pt(0.62, -0.92), color=GOLD, stroke_width=7)
    head = Ellipse(width=0.55, height=0.38, stroke_color=GOLD, stroke_width=3,
                   fill_color=GOLD, fill_opacity=0.22).move_to(pt(0.72, -0.78))
    legs = VGroup(*[Line(pt(dx, -1.96), pt(dx - 0.08, -2.38), color=GOLD, stroke_width=4)
                    for dx in (-0.37, 0.33)])
    return VGroup(body, neck, head, legs).shift(pt(1.9, GROUND + 2.38))


def rotting_log():
    log = RoundedRectangle(width=1.35, height=0.55, corner_radius=0.2, stroke_color=BROWN,
                           stroke_width=4, fill_color=BROWN, fill_opacity=0.35).move_to(pt(0, -2.08))
    fungi = VGroup(*[Dot(pt(dx, -1.73 + dy), radius=0.08, color=BROWN)
                    for dx, dy in [(-0.38, 0.04), (-0.05, 0.12), (0.31, 0.03)]])
    return VGroup(log, fungi).shift(pt(3.38, GROUND + 2.355))


def yard():
    soil = Polygon(pt(-6.5, GROUND), pt(3.4, GROUND), pt(5.05, -2.28), pt(6.5, -2.28),
                   pt(6.5, -3.52), pt(-6.5, -3.52), stroke_width=0,
                   fill_color=BROWN, fill_opacity=0.40)
    roots = VGroup(*[path([(OAK_X, GROUND + 0.06), (OAK_X + dx * 0.42, -2.11),
                           (OAK_X + dx, -2.56)], BROWN, 5)
                     for dx in (-1.35, -0.75, 0.75, 1.35)])
    return VGroup(soil, roots, oak(), deer(), rotting_log())


def dry_weather():
    sun = VGroup(
        Circle(radius=0.49, stroke_color=GOLD, stroke_width=4, fill_color=GOLD,
               fill_opacity=0.48).move_to(pt(3.63, 2.28)),
        *[Line(pt(3.63, 2.28) + 0.64 * rotate_vector(RIGHT, a),
               pt(3.63, 2.28) + 0.82 * rotate_vector(RIGHT, a), color=GOLD, stroke_width=4)
          for a in np.arange(8) * TAU / 8],
    )
    cracks = VGroup(*[path([(x - 0.15, -1.82), (x + 0.12, -2.03), (x - 0.04, -2.32),
                            (x + 0.26, -2.58)], TEXT, 3)
                      for x in (-4.7, -3.55, -2.43, 1.55, 2.8)])
    return sun, cracks


def air_tub(ppm, compact=False):
    """Glass, marker and ppm readout share the chapter 1 concentration scale."""
    x, y, w, h = (-5.36, 2.62, 2.65, 1.75) if compact else (-4.86, 0.64, 2.65, 3.7)
    glass = RoundedRectangle(width=w, height=h, corner_radius=0.18, stroke_color=TEXT,
                             stroke_width=4, fill_color=GREY, fill_opacity=0.08).move_to(pt(x, y))
    bottom = y - h / 2 + 0.10
    scale = 0.29 if compact else 1.85
    start = y - 0.14 if compact else y - 0.91

    def level_y():
        return start + scale * np.clip((ppm.get_value() - 423.0) / 9.0, 0, 1)

    fill = always_redraw(lambda: Rectangle(
        width=w - 0.18, height=level_y() - bottom, stroke_width=0,
        fill_color=TEAL, fill_opacity=0.17).move_to(pt(x, (level_y() + bottom) / 2)))
    marker = always_redraw(lambda: Line(pt(x - w / 2 + 0.13, level_y()),
                                        pt(x + w / 2 - 0.13, level_y()),
                                        color=TEAL, stroke_width=6))
    read = counter("{:.1f} ppm", ppm, pt(x, y - h / 2 + 0.34), size=28, color=TEAL)
    return VGroup(glass, fill, marker, label("air", x, y + h / 2 - 0.37, size=30), read)


def corner_tub():
    return air_tub(ValueTracker(SUMMER_PPM), compact=True)


def tub_arrow(thin=False):
    return flow_arrow((-4.55, 1.61), (-3.14, 0.74), GREEN,
                      width=2.7 if thin else 11, tip=0.14 if thin else 0.29)


def drop(at, radius=0.085):
    return Dot(at, radius=radius, color=WATER_BLUE)


def soil_water():
    return VGroup(*[drop(pt(x, y), r) for x, y, r in [
        (-3.05, -2.20, 0.09), (-2.48, -2.34, 0.09), (-2.06, -2.76, 0.09),
        (-1.63, -2.62, 0.10), (-0.95, -2.96, 0.09), (0.51, -2.71, 0.10),
    ]])


def cloud(x, y, scale=1.0):
    return VGroup(*[
        Ellipse(width=w, height=h, stroke_color=GREY, stroke_width=2.8,
                fill_color=GREY, fill_opacity=0.52).move_to(pt(x + dx, y + dy))
        for w, h, dx, dy in [(1.65, 0.86, -0.49, 0), (1.39, 1.03, 0.09, 0.31),
                             (1.63, 0.82, 0.59, -0.03)]
    ]).scale(scale, about_point=pt(x, y))


def water_body(points, color):
    return Polygon(*[pt(x, y) for x, y in points], stroke_width=0,
                   fill_color=color, fill_opacity=0.68)


def stream():
    return water_body([(4.93, -2.24), (6.46, -2.24), (6.46, -2.62), (5.58, -2.75),
                       (4.48, -2.69)], WATER_BLUE)


def water_travel(scene, routes, seconds, radius=0.09, color=WATER_BLUE):
    """A packet travels along each narrated route, then yields to the next beat."""
    particles = [Dot(route.get_start(), radius=radius, color=color) for route in routes]
    for particle in particles:
        particle.set_z_index(1)
    scene.play(LaggedStart(*[MoveAlongPath(p, r, rate_func=linear)
                            for p, r in zip(particles, routes)], lag_ratio=0.18),
               run_time=seconds)
    scene.play(*[FadeOut(p) for p in particles], run_time=0.22)


def leaf_blade(center=(0.3, 0.0), scale=1.0, veins=False):
    """A lobed oak leaf, reused at yard, whole-leaf and pore scales."""
    outline = VMobject(stroke_color=GREEN, stroke_width=4, fill_color=GREEN, fill_opacity=0.32)
    contour = [(-4.9, -0.25), (-3.67, 0.37), (-4.12, 1.17), (-2.53, 1.59),
               (-2.32, 2.23), (-0.92, 1.83), (0.07, 2.68), (1.35, 1.93),
               (2.68, 2.28), (3.24, 1.42), (4.51, 1.11), (4.98, 0.16),
               (4.40, -0.83), (3.29, -1.08), (2.72, -1.97), (1.40, -1.64),
               (0.18, -2.54), (-0.89, -1.88), (-2.48, -2.19), (-2.66, -1.39),
               (-4.03, -1.08), (-3.75, -0.64), (-4.9, -0.25)]
    outline.set_points_smoothly([pt(x, y) for x, y in contour])
    outline.close_path()
    if not veins:
        return VGroup(outline).scale(scale, about_point=ORIGIN).shift(pt(*center))
    ribs = VGroup(path([(-4.87, -0.25), (-2.0, -0.12), (0.8, 0.06), (4.85, 0.16)], GREEN, 3, True),
                  *[Line(pt(x, 0), pt(x + dx, y), color=GREEN, stroke_width=2)
                    for x, dx, y in [(-2.5, -0.52, 1.25), (-2.48, -0.41, -1.27),
                                     (-0.7, 0.35, 1.79), (-0.65, 0.4, -1.79),
                                     (1.22, 0.72, 1.67), (1.24, 0.66, -1.53)]])
    return VGroup(outline, ribs).scale(scale, about_point=ORIGIN).shift(pt(*center))


def lip(side, gap):
    x = PORE_X + side * gap / 2
    y = PORE_Y
    obj = VMobject(stroke_color=GREEN, stroke_width=4, fill_color=GREEN, fill_opacity=0.48)
    pairs = [(0.40, -1.39), (1.30, -0.99), (1.51, -0.10), (1.35, 0.93),
             (0.42, 1.39), (0.15, 0.88), (0.0, 0.0), (0.13, -0.89), (0.40, -1.39)]
    obj.set_points_smoothly([pt(x + side * dx, y + dy) for dx, dy in pairs])
    obj.close_path()
    return obj


def pore(gap=1.20):
    return VGroup(lip(-1, gap), lip(1, gap))


def pore_surface():
    surface = leaf_blade((0.58, -0.03), 1.14)
    surface[0].set_stroke(width=0)
    return surface


def pore_arrows(thin=False):
    carbon_x = PORE_X - (0.085 if thin else 0.24)
    water_x = PORE_X + (0.085 if thin else 0.24)
    width, tip = (2.7, 0.11) if thin else (8, 0.22)
    return (
        flow_arrow((carbon_x, 1.97), (carbon_x, -1.46), GREEN, width, tip),
        flow_arrow((water_x, -1.46), (water_x, 1.97), WATER_BLUE, width, tip),
    )


def pore_legend():
    return label("tiny opening · schematic", 0.10, -3.42, size=28)


def prediction_scope():
    return schematic().move_to(pt(-5.44, -2.61))


def predict_backdrop():
    return VGroup(pore_surface(), pore(0.36), corner_tub(), tub_arrow(),
                  pore_arrows(thin=True)[1], label("?", -3.54, 1.62, GOLD, 43),
                  prediction_scope())


def arc_arrow(x, y, radius, start, sweep, color, width=8):
    arc = Arc(radius=radius, start_angle=start, angle=sweep, arc_center=pt(x, y),
              stroke_color=color, stroke_width=width)
    return arc.add_tip(tip_length=0.23)


class S00Title(TitleCard):
    LESSON = "The Carbon and Water Cycles"
    TITLE = "One Door for Two Cycles"

    def construct(self):
        leaf = leaf_blade((1.25, -1.15), 0.72, veins=True)
        tiny = VGroup(lip(-1, 1.2), lip(1, 1.2)).scale(0.13).move_to(pt(1.45, -0.80))
        title = T(self.TITLE, 56, font=TITLE_FONT).move_to(pt(0, 2.29))
        lesson = label(self.LESSON, 0, 3.02, size=28)
        self.add(leaf, tiny)
        self.play(FadeIn(lesson), FadeIn(title), run_time=0.60)
        self.finish()


class S01Hook(SpokenScene):
    def construct(self):
        scene = yard()
        sun, cracks = dry_weather()
        ppm = ValueTracker(START_PPM)
        tub = air_tub(ppm)
        question = question_card("Can a dry summer change the air’s carbon dioxide?",
                                 y=3.39, size=35, max_w=11.2)
        self.add(scene, sun, schematic(left=True))
        self.at("Can a dry summer")
        self.play(LaggedStart(*[Create(c) for c in cracks], lag_ratio=0.25), run_time=1.22)
        self.at("the carbon dioxide")
        self.play(FadeIn(tub), run_time=0.74)
        self.play(FadeIn(question), run_time=0.45)
        self.at("we have to follow")
        self.play(scene[0].animate.set_fill(BROWN, opacity=0.57),
                  cracks.animate.set_stroke(GOLD), run_time=1.05)
        self.finish()


class S02Link(SpokenScene):
    def construct(self):
        ppm = ValueTracker(START_PPM)
        tub = air_tub(ppm)
        sun, cracks = dry_weather()
        self.add(yard(), sun, cracks, tub, schematic(left=True))
        self.at("first film showed")
        self.play(tub[0].animate.set_fill(TEAL, opacity=0.31), run_time=0.84)
        self.at("the air as a tub")
        self.play(tub[0].animate.set_fill(GREY, opacity=0.08), run_time=1.13)
        self.at("oak's green arrow")
        arrow = flow_arrow((-3.47, 0.83), (-1.72, 0.68), GREEN, 12, 0.30)
        photo = label("photosynthesis", -2.33, 3.04, GREEN, 29)
        self.play(GrowArrow(arrow), run_time=0.62)
        self.play(ppm.animate.set_value(SUMMER_PPM), FadeIn(photo), run_time=1.92)
        self.at("Now follow the oak's")
        tub.clear_updaters(recursive=True)
        self.play(FadeOut(photo), FadeOut(arrow), run_time=0.25)
        self.play(FadeOut(sun), FadeOut(cracks), ReplacementTransform(tub, corner_tub()),
                  run_time=1.03)
        self.play(FadeIn(soil_water(), shift=DOWN * 0.20), run_time=0.77)
        self.finish()


def falling_rain(scene, xs, source, floor, seconds):
    rain = VGroup(*[Line(pt(x, source + 0.10 * (i % 3)),
                         pt(x + 0.13, source + 0.83 + 0.10 * (i % 3)),
                         color=WATER_BLUE, stroke_width=9)
                     for i, x in enumerate(xs)])
    displacement = pt(-0.32, floor - source)
    scene.play(LaggedStart(*[FadeIn(streak, shift=DOWN * 0.12) for streak in rain],
                           lag_ratio=0.11), run_time=0.47)
    scene.play(rain.animate.shift(displacement), run_time=seconds, rate_func=linear)
    scene.play(FadeOut(rain), run_time=0.24)


class S03Ground(SpokenScene):
    def construct(self):
        rain_cloud = cloud(-3.65, 0.85, 0.96)
        self.add(yard(), corner_tub(), soil_water(), schematic(left=True), rain_cloud)
        self.at("Rain falls")
        falling_rain(self, np.linspace(-4.77, -2.74, 10), -0.06, GROUND + 0.12, 1.60)
        self.at("is precipitation")
        rain_label = label("precipitation", -4.19, -0.84, WATER_BLUE)
        wet_surface = water_body([(-5.12, GROUND + 0.04), (-2.50, GROUND + 0.04),
                                  (-2.73, -1.90), (-4.66, -1.96)], WATER_BLUE)
        self.play(FadeIn(rain_label), GrowFromEdge(wet_surface, LEFT), run_time=0.72)
        self.at("Some of it soaks")
        self.play(FadeOut(rain_label), FadeOut(wet_surface), run_time=0.24)
        seepage = VGroup(*[path([(x, GROUND + 0.01), (x + 0.05, -2.18),
                                 (x - 0.06, -2.59 + 0.08 * (i % 3))],
                                WATER_BLUE, 13, True)
                           for i, x in enumerate(np.linspace(-4.49, -2.48, 6))])
        wet_front = water_body([(-5.11, GROUND), (-2.35, GROUND), (-2.51, -2.34),
                                (-3.09, -2.70), (-4.22, -2.63), (-4.89, -2.40)], WATER_BLUE)
        wet_front.set_fill(opacity=0.48)
        self.play(GrowFromEdge(wet_front, UP),
                  LaggedStart(*[Create(chute) for chute in seepage], lag_ratio=0.18),
                  run_time=1.55)
        self.at("is infiltration")
        infiltration = label("infiltration", -3.24, -2.97, WATER_BLUE)
        self.play(FadeIn(infiltration), run_time=0.40)
        self.at("flows downhill")
        self.play(FadeOut(infiltration), FadeOut(seepage), FadeOut(wet_front), run_time=0.30)
        runoff = water_body([(3.68, -1.74), (5.27, -2.26), (5.90, -2.37),
                             (5.69, -2.60), (4.93, -2.53), (3.58, -1.91)], WATER_BLUE)
        self.play(GrowFromEdge(runoff, LEFT), run_time=0.85, rate_func=linear)
        self.play(GrowFromEdge(stream(), LEFT), run_time=0.74)
        self.at("is runoff")
        self.play(FadeIn(label("runoff", 5.14, -1.37, WATER_BLUE)), run_time=0.49)
        self.finish()


def trace_water(track):
    droplet = drop(track.get_start(), radius=0.15)
    return AnimationGroup(Create(track, rate_func=linear),
                          MoveAlongPath(droplet, track.copy(), rate_func=linear),
                          lag_ratio=0), droplet


class S04Up(SpokenScene):
    def construct(self):
        self.add(yard(), stream(), corner_tub(), soil_water(), schematic(left=True))
        self.at("oak's roots take")
        roots = VGroup(*[path([(OAK_X + dx, -2.56), (OAK_X + dx * 0.42, -2.11),
                               (OAK_X, -1.61)], WATER_BLUE, 13)
                         for dx in (-1.35, -0.75, 0.75, 1.35)])
        root_traces, root_drops = zip(*(trace_water(root) for root in roots))
        self.play(LaggedStart(*root_traces, lag_ratio=0.17), run_time=2.32)
        self.at("It moves up the stem")
        stem = path([(OAK_X, -1.61), (OAK_X, 0.16), (OAK_X + 0.09, 1.95)],
                    WATER_BLUE, 16, True)
        branches = VGroup(*[path([(OAK_X, -0.04), (OAK_X + dx * 0.54, 0.96),
                                  (OAK_X + dx, 1.77)], WATER_BLUE, 12, True)
                            for dx in (-1.05, 1.07)])
        stem_trace, stem_drop = trace_water(stem)
        branch_traces, branch_drops = zip(*(trace_water(branch) for branch in branches))
        self.play(stem_trace, *[FadeOut(dot) for dot in root_drops], run_time=1.19)
        self.play(*branch_traces, run_time=1.46)
        self.at("leaves through tiny openings")
        wisps = VGroup(*[path([(x, y), (x + 0.18, y + 0.38), (x + 0.07, y + 0.75),
                              (x + 0.33, y + 1.22)], WATER_BLUE, 13, True)
                         for x, y in [(-2.05, 1.66), (-1.54, 1.85), (-0.97, 2.05),
                                      (-0.38, 2.26), (0.28, 1.92)]])
        self.play(roots.animate.set_stroke(opacity=0.34), stem.animate.set_stroke(opacity=0.52),
                  branches.animate.set_stroke(opacity=0.52),
                  *[FadeOut(dot) for dot in (stem_drop, *branch_drops)],
                  LaggedStart(*[Create(w) for w in wisps], lag_ratio=0.42), run_time=4.08)
        self.at("is transpiration")
        transpiration = label("transpiration", 3.12, 2.58, WATER_BLUE)
        pointer = flow_arrow((1.61, 2.58), (0.92, 2.43), WATER_BLUE, 4, 0.15)
        self.play(GrowArrow(pointer), FadeIn(transpiration), run_time=0.68)
        self.finish()


def water_cycle():
    items = [("condensation", 0.50, 3.25), ("precipitation", 4.16, 1.73),
             ("infiltration", 1.42, 0.10), ("runoff", 4.22, -0.72),
             ("transpiration", 0.40, -2.26), ("evaporation", -3.64, -0.91)]
    labels = VGroup(*[label(word, x, y, WATER_BLUE) for word, x, y in items])
    segments = [
        [(1.85, 2.96), (2.66, 2.64), (3.20, 2.08)],
        [(5.18, 1.45), (5.54, 0.43), (4.99, -0.46)],
        [(3.60, 1.43), (3.01, 1.00), (2.40, 0.44)],
        [(1.49, -0.29), (1.50, -1.09), (0.98, -1.90)],
        [(4.14, -1.10), (3.10, -2.75), (0.18, -3.00), (-2.25, -2.63), (-3.47, -1.24)],
        [(-3.66, -0.47), (-2.97, 1.42), (-0.85, 2.83)],
        [(-1.10, -1.95), (-2.03, -0.48), (-1.04, 1.46), (-0.31, 2.86)],
    ]
    arcs = VGroup(*[curved_pointer(points, WATER_BLUE, 5) for points in segments])
    return labels, arcs


def curved_pointer(points, color, width):
    curve = path(points, color, width, True)
    end = curve.get_end()
    direction = end - curve.point_from_proportion(0.98)
    tip = ArrowTriangleFilledTip(length=0.20, width=0.17, color=color, stroke_width=0)
    tip.rotate(angle_of_vector(direction) - angle_of_vector(tip.tip_point - tip.base))
    tip.shift(end - tip.tip_point)
    return VGroup(curve, tip)


class S05Sky(SpokenScene):
    def construct(self):
        ground = yard()
        tag = schematic(left=True)
        pond = water_body([(-5.65, -1.69), (-2.79, -1.69), (-3.10, -2.04),
                           (-4.92, -2.13), (-5.45, -1.98)], WATER_BLUE)
        sea = water_body([(4.72, -2.25), (6.50, -2.25), (6.50, -3.25),
                          (4.55, -3.25), (4.37, -2.86)], OCEAN_BLUE)
        self.add(ground, corner_tub(), tag, pond, sea)
        self.at("evaporates from the pond", lead=0.56)
        pond_vapor = VGroup(*[path([(x, -1.64), (x - 0.15, -0.79), (x + 0.25, 0.16)],
                                   WATER_BLUE, 5, True) for x in (-4.91, -4.28, -3.69)])
        self.play(LaggedStart(*[Create(w) for w in pond_vapor], lag_ratio=0.3), run_time=1.64)
        self.at("most of all from the ocean")
        sea_vapor = VGroup(*[path([(x, -2.2), (x - 0.28, -0.98), (x + 0.11, 0.14),
                                  (x - 0.34, 1.20)], WATER_BLUE, 9, True)
                             for x in (4.82, 5.32, 5.81, 6.13)])
        evaporation = label("evaporation", 3.37, 0.41, WATER_BLUE)
        self.play(LaggedStart(*[Create(w) for w in sea_vapor], lag_ratio=0.18, run_time=1.86),
                  FadeIn(evaporation, run_time=0.40))
        self.at("High up the vapor")
        self.play(FadeOut(evaporation), FadeOut(pond_vapor), FadeOut(sea_vapor), run_time=0.35)
        beads = VGroup(*[drop(pt(2.92 + 0.31 * (i % 5), 2.12 + 0.20 * (i // 5)), 0.088)
                         for i in range(10)])
        self.play(LaggedStart(*[FadeIn(bead, shift=UP * 0.45) for bead in beads], lag_ratio=0.18),
                  run_time=2.05)
        self.at("that form clouds")
        rain_cloud = cloud(3.52, 2.38, 0.97)
        self.play(FadeOut(beads), FadeIn(rain_cloud), run_time=1.20)
        self.at("is condensation")
        condensation = label("condensation", 3.55, 1.47, WATER_BLUE)
        self.play(FadeIn(condensation), run_time=0.44)
        self.at("Then rain falls", lead=1.46)
        self.play(FadeOut(condensation), run_time=0.14)
        falling_rain(self, np.linspace(2.86, 4.22, 7), 1.44, -1.41, 0.45)
        terms, arcs = water_cycle()
        self.remove(ground, tag, pond, sea, rain_cloud)
        self.add(terms, arcs, schematic())
        self.finish()


class S06Share(SpokenScene):
    def construct(self):
        self.add(corner_tub(), schematic())
        share = ValueTracker(0.001)
        left, width, y = -4.95, 10.65, -0.13
        bar = RoundedRectangle(corner_radius=0.16, width=width + 0.18, height=2.28,
                               stroke_color=WATER_BLUE, stroke_width=4,
                               fill_color=WATER_BLUE, fill_opacity=0.14)
        bar.move_to(pt(left + width / 2, y))
        fill = always_redraw(lambda: Rectangle(
            width=width * share.get_value(), height=2.08, stroke_width=0,
            fill_color=GREEN, fill_opacity=0.60).move_to(pt(left + width * share.get_value() / 2, y)))
        heading = label("water moving from land into the air", 0.68, 1.56, WATER_BLUE, 36)
        self.at("Plants move a lot")
        self.play(DrawBorderThenFill(bar), run_time=1.25)
        self.play(FadeIn(heading), run_time=0.64)
        self.at("One study estimated")
        self.add(fill)
        self.play(share.animate.set_value(0.65), run_time=2.56, rate_func=smooth)
        leaves = VGroup(*[leaf_blade((x, yy), 0.089, veins=True)
                          for x in (-4.31, -3.26, -2.21, -1.16, -0.11, 0.94)
                          for yy in (-0.61, 0.32)])
        self.play(LaggedStart(*[FadeIn(leaf) for leaf in leaves], lag_ratio=0.13), run_time=1.30)
        self.at("through plants")
        plants = label("through plants", -1.49, -1.66, GREEN, 34)
        estimate = T("one study’s estimate", 28, TEXT).move_to(pt(-1.49, -2.14))
        self.play(FadeIn(plants), FadeIn(estimate), run_time=0.58)
        self.at("The estimate has", lead=0.3)
        bracket = path([(0.65, -1.47), (0.65, -1.70), (4.74, -1.70),
                        (4.74, -1.47)], GOLD, 5)
        self.play(Create(bracket), FadeIn(label("wide range", 2.77, -2.23, GOLD)),
                  run_time=0.60)
        self.finish()


class S07Door(SpokenScene):
    def construct(self):
        tree = yard()
        twig_leaf = leaf_blade((-0.33, 2.02), 0.107, veins=True)
        detail_leaf = leaf_blade((0.58, -0.03), 1.14, veins=True)
        leaves = pore()
        self.add(tree, corner_tub(), twig_leaf)
        self.at("Now zoom into")
        self.play(FadeOut(tree), ReplacementTransform(twig_leaf, detail_leaf), run_time=1.24)
        self.at("one leaf", lead=0.0)
        self.play(FadeOut(detail_leaf[1]), detail_leaf[0].animate.set_stroke(width=0), run_time=0.29)
        self.play(FadeIn(leaves, scale=0.48), run_time=0.84)
        self.play(FadeIn(pore_legend()), run_time=0.35)
        self.at("Carbon dioxide comes")
        carbon, water = pore_arrows()
        carbon_label = label("carbon dioxide in", -2.68, -1.60, GREEN, 32)
        water_label = label("water vapor out", 2.49, 2.10, WATER_BLUE, 32)
        self.play(GrowArrow(carbon), run_time=1.34)
        self.play(FadeIn(carbon_label), run_time=0.43)
        self.at("water vapor goes out")
        self.play(GrowArrow(water), run_time=1.05)
        self.play(FadeIn(water_label), run_time=0.46)
        self.at("One door serves")
        one_door = label("one door", 0.25, 2.74, size=35)
        self.play(FadeIn(one_door), leaves.animate.set_stroke(width=6), run_time=0.65)
        self.finish()


def photosynthesis_paths():
    water_points = [(-4.10, -1.33), (-3.17, -1.76), (-1.95, -2.03)]
    carbon_points = [(0.01, 1.96), (0.01, -1.48)]
    return (curved_pointer(water_points, WATER_BLUE, 14),
            flow_arrow(carbon_points[0], carbon_points[1], GREEN, 15),
            water_points, carbon_points)


class S08Sugar(SpokenScene):
    def construct(self):
        self.add(pore_surface(), pore(), corner_tub(), schematic())
        box = chip("photosynthesis", GREEN, size=33, pad=0.30).move_to(pt(0.02, -2.04))
        box[0].set_fill(BG, opacity=0.95)
        box[1].set_color(TEXT)
        water, carbon, water_points, carbon_points = photosynthesis_paths()
        self.at("Inside the leaf")
        self.play(Create(box[0]), run_time=0.78)
        self.at("photosynthesis", lead=0.25)
        self.play(FadeIn(box[1]), run_time=0.43)
        self.at("uses water")
        self.play(Create(water), run_time=1.03)
        self.at("carbon dioxide together", lead=0.35)
        self.play(GrowArrow(carbon), run_time=0.96)
        self.at("make sugar")
        output = flow_arrow((1.89, -2.04), (2.91, -2.04), GOLD, 8)
        sugar = VGroup(*[Square(side_length=0.49, stroke_color=GOLD, stroke_width=3,
                                 fill_color=GOLD, fill_opacity=0.45)
                         for _ in range(3)]).arrange(RIGHT, buff=0.10).move_to(pt(3.94, -2.04))
        self.play(GrowArrow(output), run_time=0.47)
        self.play(LaggedStart(*[FadeIn(cube, shift=RIGHT * 0.24) for cube in sugar], lag_ratio=0.22),
                  run_time=0.68)
        self.play(FadeIn(label("sugar", 3.94, -2.66, GOLD)), run_time=0.42)
        self.at("water came up from")
        roots = label("from the roots", -3.79, -2.72, WATER_BLUE, 31)
        self.play(FadeIn(roots), water[0].animate.set_stroke(width=25), run_time=0.44)
        water_travel(self, [path(water_points, WATER_BLUE, 0, True)], 1.13, radius=0.23)
        self.at("carbon dioxide came in")
        door = label("through the door", 2.28, 2.10, GREEN, 31)
        self.play(FadeIn(door), carbon.animate.set_stroke(width=24), run_time=0.43)
        water_travel(self, [path(carbon_points, GREEN, 0)], 1.18, radius=0.25, color=GREEN)
        self.finish()


class S09Predict(SpokenScene):
    def construct(self):
        ground, damp = yard(), soil_water()
        sun, cracks = dry_weather()
        tag = schematic(left=True)
        tub = corner_tub()
        self.add(ground, damp, tub, tag)
        self.at("hot dry summer")
        self.play(GrowFromCenter(sun[0]), FadeIn(sun[1:]), run_time=1.24)
        self.at("soil dries out")
        self.play(LaggedStart(*[Create(c) for c in cracks], lag_ratio=0.23),
                  LaggedStart(*[FadeOut(d) for d in damp], lag_ratio=0.18), run_time=1.39)
        self.at("closes its tiny openings")
        surface, opening = pore_surface(), pore()
        self.play(FadeOut(ground), FadeOut(sun), FadeOut(cracks), FadeOut(tag), run_time=0.28)
        self.play(FadeIn(surface), FadeIn(opening), FadeIn(prediction_scope()), run_time=0.32)
        self.play(Transform(opening, pore(0.36)), run_time=1.12)
        thin_water = pore_arrows(thin=True)[1]
        self.at("to save water")
        self.play(GrowArrow(thin_water), run_time=0.84)
        self.at("What happens to the")
        arrow = tub_arrow()
        self.play(GrowArrow(arrow), run_time=0.65)
        mark = label("?", -3.54, 1.62, GOLD, 43)
        self.play(FadeIn(mark), run_time=0.43)
        card = question_card(QUESTION, **QUESTION_CARD)
        self.play(FadeIn(card), run_time=0.66)
        self.at("Pause and predict")
        glass = tub[0]
        self.play(glass.animate.set_fill(TEAL, opacity=0.34),
                  Indicate(arrow, color=YELLOW, scale_factor=1.0), run_time=0.43)
        self.play(glass.animate.set_fill(GREY, opacity=0.08), run_time=0.41)
        self.finish()


class S10Pause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_CARD
    RING_AT = (5.91, -2.97, 0)

    def backdrop(self):
        return predict_backdrop()

    def construct(self):
        self.add(self.backdrop(), question_card(self.QUESTION, **self.CARD))
        ring, run = countdown(self.SECONDS, center=self.RING_AT, radius=0.67)
        ring[1].add_updater(lambda arc: arc.set_stroke(width=16))
        progress = run.mobject
        numeral = always_redraw(lambda: M(str(max(1, int(np.ceil(self.SECONDS * progress.get_value())))),
                                          57, GOLD).move_to(self.RING_AT))
        self.add(ring, numeral)
        self.play(run)


class S11Reveal(SpokenScene):
    def construct(self):
        surface, opening, tub, arrow, water, mark, scope = predict_backdrop()
        self.add(surface, opening, tub, arrow, water, mark, scope)
        self.at("It gets thinner")
        self.play(Transform(arrow, tub_arrow(thin=True)), FadeOut(mark), run_time=1.22)
        answer = label("thinner", -3.70, 0.20, GOLD, 37)
        self.play(FadeIn(answer), run_time=0.42)
        self.at("openings nearly closed")
        self.play(opening.animate.set_fill(GREEN, opacity=0.75), run_time=0.83)
        self.at("less carbon dioxide gets in")
        carbon = pore_arrows(thin=True)[0]
        self.play(GrowArrow(carbon), run_time=1.30)
        self.play(FadeIn(label("less carbon dioxide in", 2.88, -1.63, GREEN, 30)), run_time=0.53)
        self.at("takes less carbon out")
        self.play(swap(answer, label("less carbon out of air", -3.70, 0.20, GREEN, 31)),
                  run_time=0.80)
        self.finish()


def europe_map():
    """Simplified coastline of Europe, without borders."""
    coast = [(-10, 36), (-10, 43), (-5, 44), (-2, 47), (-5, 49), (0, 49),
             (4, 52), (8, 54), (8, 57), (11, 58), (6, 62), (12, 67), (18, 70),
             (27, 71), (31, 70), (27, 65), (26, 61), (34, 64), (40, 66),
             (40, 46), (34, 46), (30, 42), (25, 41), (24, 37), (21, 36),
             (20, 41), (15, 45), (13, 45), (16, 41), (18, 40), (16, 38),
             (12, 42), (9, 44), (5, 43), (3, 42), (0, 39), (-2, 36), (-7, 36)]
    britain = [(-6, 50), (-4, 53), (-5, 56), (-6, 59), (-2, 59), (-1, 55),
               (1, 53), (2, 51), (-2, 50)]
    ireland = [(-10, 52), (-10, 55), (-7, 56), (-6, 54), (-7, 52)]
    iceland = [(-23, 64), (-23, 66), (-18, 67), (-14, 65), (-17, 64)]
    return VGroup(*[Polygon(*[pt(-2.92 + (lon - 10) * 0.086, -0.90 + (lat - 49) * 0.113)
                               for lon, lat in points],
                             stroke_color=ORANGE, stroke_width=3,
                             fill_color=ORANGE, fill_opacity=0.55)
                    for points in (coast, britain, ireland, iceland)])


class S12Europe(SpokenScene):
    def construct(self):
        self.add(corner_tub(), schematic())
        europe = europe_map()
        self.at("This happens in")
        self.play(DrawBorderThenFill(europe), run_time=2.03)
        self.at("2003 Europe had")
        year = label("Europe, 2003", -2.25, 1.97, ORANGE, 34)
        self.play(FadeIn(year), run_time=0.53)
        self.at("very hot dry summer")
        climate = label("very hot, dry summer", -3.04, -2.95, ORANGE, 30)
        self.play(europe.animate.set_fill(ORANGE, opacity=0.82), run_time=0.75)
        self.play(FadeIn(climate), run_time=0.59)
        self.at("One study estimated")
        bottom, height = -1.90, 4.07
        usual = Rectangle(width=1.86, height=height, stroke_color=GREEN, stroke_width=4,
                          fill_color=GREEN, fill_opacity=0.52).move_to(pt(1.42, bottom + height / 2))
        hot = Rectangle(width=1.86, height=height * 0.70, stroke_color=GREEN, stroke_width=4,
                        fill_color=GREEN, fill_opacity=0.38).move_to(pt(4.70, bottom + height * 0.35))
        self.play(GrowFromEdge(usual, DOWN), run_time=1.00)
        self.play(FadeIn(label("usual carbon", 1.42, -2.30, size=30)),
                  FadeIn(label("taken in", 1.42, -2.68, size=30)), run_time=0.48)
        self.at("about 30")
        self.play(GrowFromEdge(hot, DOWN), run_time=1.00)
        self.play(FadeIn(label("about 30% less", 4.70, 1.60, GOLD, 32)),
                  FadeIn(label("one study’s estimate", 3.17, 2.67, size=28)),
                  FadeIn(label("hot, dry summer", 4.70, -2.30, size=30)), run_time=0.62)
        self.finish()


def carbon_loop(x, y, radius, *, clockwise=False):
    # In the recap, the green tip points down near the bottom of the pore overlap.
    start = PI - 0.60 if clockwise else 0.07
    opposite_start = start + PI if clockwise else PI + 0.08
    sweep = -(PI - 0.15) if clockwise else PI - 0.15
    return VGroup(arc_arrow(x, y, radius, start, sweep, GREEN),
                  arc_arrow(x, y, radius, opposite_start, sweep, ORANGE))


def water_loop(x, y, radius, *, clockwise=False):
    start = PI - 0.60 if clockwise else 0.08
    sweep = -(PI - 0.15) if clockwise else PI - 0.15
    return VGroup(arc_arrow(x, y, radius, start, sweep, WATER_BLUE),
                  arc_arrow(x, y, radius, start + PI, sweep, WATER_BLUE))


class S13Energy(SpokenScene):
    def construct(self):
        tree = oak()
        tree.scale(0.78, about_point=pt(OAK_X, 0)).shift(RIGHT * 0.60)
        carbon = carbon_loop(-3.95, -0.37, 1.90)
        water = water_loop(3.95, -0.37, 1.90)
        self.add(corner_tub(), schematic(), tree)
        self.at("One thing in this picture")
        self.play(FadeIn(carbon, scale=0.94), FadeIn(water, scale=0.94), run_time=1.45)
        self.at("Carbon and water go")
        carbon_label = label("carbon", -3.95, -0.17, GREEN, 37)
        water_label = label("water", 3.95, -0.17, WATER_BLUE, 37)
        self.play(FadeIn(carbon_label), FadeIn(water_label), run_time=0.52)
        self.play(Rotate(carbon, TAU, about_point=pt(-3.95, -0.37), rate_func=linear),
                  Rotate(water, TAU, about_point=pt(3.95, -0.37), rate_func=linear),
                  run_time=2.57)
        self.at("Energy does not")
        self.play(carbon.animate.set_stroke(opacity=0.48), water.animate.set_stroke(opacity=0.48),
                  run_time=0.51)
        self.at("comes in as sunlight")
        sunshine = flow_arrow((-3.32, 2.38), (-0.95, 1.49), YELLOW, 9, 0.26)
        self.play(GrowArrow(sunshine), run_time=0.62)
        self.play(FadeIn(label("sunlight", -2.60, 2.78, YELLOW)), run_time=0.45)
        self.at("leaves as heat")
        heat = curved_pointer([(1.09, 1.64), (1.80, 2.14), (2.48, 1.92),
                               (3.18, 2.38), (3.76, 2.18), (4.54, 2.55)], HEAT_RED, 8)
        self.play(Create(heat), run_time=0.70)
        self.play(FadeIn(label("heat", 3.74, 2.99, HEAT_RED)), run_time=0.40)
        self.at("need new sunlight")
        headline = caption("Matter cycles · Energy flows through", size=36, y=-2.83)
        self.play(FadeIn(headline), run_time=0.72)
        self.finish()


class S14Recap(SpokenScene):
    def construct(self):
        narrow = pore(0.36)
        self.add(pore_surface(), narrow, corner_tub(), pore_legend())
        self.at("two cycles are linked")
        rain_routes = [path([(x, 3.44), (x - 0.10, 2.64)], WATER_BLUE, 0)
                       for x in (1.63, 2.02, 2.44, 2.86)]
        water_travel(self, rain_routes, 0.78, radius=0.079)
        self.play(Transform(narrow, pore()), run_time=1.40)
        carbon, water = pore_arrows()
        water_label = label("water vapor out", 2.49, 2.10, WATER_BLUE)
        carbon_label = label("carbon dioxide in", -2.76, -1.70, GREEN)
        self.at("Water going out")
        self.play(GrowArrow(water), run_time=0.98)
        self.play(FadeIn(water_label), run_time=0.39)
        self.at("carbon dioxide coming in")
        self.play(GrowArrow(carbon), run_time=1.04)
        self.play(FadeIn(carbon_label), run_time=0.45)
        self.at("through the same tiny")
        aperture = SurroundingRectangle(VGroup(carbon, water), buff=0.12, corner_radius=0.18,
                                         color=GOLD, stroke_width=3)
        self.play(Succession(Create(aperture), FadeOut(aperture)), run_time=1.25)
        self.at("a change in one cycle")
        self.play(FadeOut(water_label), FadeOut(carbon_label), run_time=0.26)
        carbon_circle = carbon_loop(0.25 - 2.04, 0.27, 2.36, clockwise=True)
        water_circle = water_loop(0.25 + 2.04, 0.27, 2.36, clockwise=True)
        carbon_circle.set_z_index(1)
        water_circle.set_z_index(1)
        link = Ellipse(width=0.55, height=2.12, stroke_width=0,
                       fill_color=GOLD, fill_opacity=0.30).move_to(pt(0.25, 0.27))
        self.play(Create(carbon_circle, run_time=1.19), Create(water_circle, run_time=1.19),
                  FadeOut(carbon, run_time=0.30), FadeOut(water, run_time=0.30))
        self.play(FadeIn(link), run_time=0.58)
        self.finish()


class S15End(EndCard):
    LINE = "Water out and carbon in use the same door."
