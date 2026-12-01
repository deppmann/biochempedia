"""Two Jobs in One Green Cell.

Color map: chloroplast, photosynthesis and sugar GREEN; mitochondrion and
respiration RED; oxygen and water BLUE; light, usable energy and heat YELLOW;
carbon dioxide and neutral labels GREY. The cell and its routes are schematic.
"""

from bp_parts import *  # noqa: F403
from bp_style import EndCard


QUESTION = "Which arrows stop in darkness?"
QUESTION_STYLE = {"y": -3.34, "size": 36}
RING_AT = (6.12, -3.12, 0)
RING_RADIUS = 0.61

CHL = np.array([-3.38, 0.03, 0])
MIT = np.array([3.28, 0.03, 0])
SUN_UP = np.array([-5.58, 3.34, 0])
SUN_DOWN = np.array([-0.9, 3.13, 0])
CELL_DAY = "#264335"
CELL_NIGHT = "#243147"
CHL_FILL = "#3E704C"
MIT_FILL = "#853D43"

MATERIAL = {"carbon dioxide": GREY, "water": BLUE, "sugar": GREEN, "oxygen": BLUE}
PRODUCTS = ("sugar", "oxygen")
RETURNS = ("carbon dioxide", "water")


def xy(x, y):
    return np.array([x, y, 0.0])


def route(*points):
    return VMobject().set_points_smoothly([xy(*point) for point in points])


def arrow(track, color, width=5, opacity=1):
    tip = Triangle(fill_color=color, fill_opacity=opacity, stroke_width=0).scale(0.13)
    end = track.get_end()
    angle = angle_of_vector(end - track.point_from_proportion(0.95))
    tip.rotate(angle - PI / 2).move_to(end)
    shaft = track.copy()
    shaft.pointwise_become_partial(track, 0, 0.965)
    shaft.set_stroke(color, width, opacity=opacity)
    return VGroup(shaft, tip)


def draw_arrow(mark, run_time=1):
    return LaggedStart(Create(mark[0]), FadeIn(mark[1]), lag_ratio=0.72, run_time=run_time)


def cell_wall(color=CELL_DAY):
    # The right-hand gap is a schematic exchange point with the surroundings.
    plate = RoundedRectangle(width=11.6, height=5.6, corner_radius=0.9,
                             stroke_width=0, fill_color=color, fill_opacity=1)
    corner = 0.9
    boundary = VGroup(
        Line(xy(5.8, -0.57), xy(5.8, 1.9)),
        Arc(radius=corner, start_angle=0, angle=PI / 2, arc_center=xy(4.9, 1.9)),
        Line(xy(4.9, 2.8), xy(-4.9, 2.8)),
        Arc(radius=corner, start_angle=PI / 2, angle=PI / 2, arc_center=xy(-4.9, 1.9)),
        Line(xy(-5.8, 1.9), xy(-5.8, -1.9)),
        Arc(radius=corner, start_angle=PI, angle=PI / 2, arc_center=xy(-4.9, -1.9)),
        Line(xy(-4.9, -2.8), xy(4.9, -2.8)),
        Arc(radius=corner, start_angle=-PI / 2, angle=PI / 2, arc_center=xy(4.9, -1.9)),
        Line(xy(5.8, -1.9), xy(5.8, -1.61)),
    ).set_stroke("#507D62", width=5)
    return VGroup(plate, boundary)


def organelle(chloroplast):
    color, fill, center = (GREEN, CHL_FILL, CHL) if chloroplast else (RED, MIT_FILL, MIT)
    body = Ellipse(width=4.05, height=2.57, fill_color=fill, fill_opacity=1,
                   stroke_width=0).move_to(center)
    membrane = Ellipse(width=3.76, height=2.30, color=color, stroke_width=3,
                       stroke_opacity=0.68).move_to(center)
    if chloroplast:
        folds = VGroup(*[
            VGroup(*[
                RoundedRectangle(width=0.70, height=0.095, corner_radius=0.04,
                                 fill_color=GREEN, fill_opacity=0.76, stroke_width=0)
                for _ in range(count)
            ]).arrange(UP, buff=0.075).move_to(center + xy(x, y))
            for x, y, count in [(-1.08, 0.08, 4), (0, -0.12, 5), (1.08, 0.14, 4)]
        ])
    else:
        folds = VGroup(*[
            route((x - 0.3, 0.6), (x - 0.30, 0.10), (x - 0.12, -0.58),
                  (x + 0.15, -0.43), (x + 0.29, 0.52)).shift(center)
            for x in (-0.91, 0, 0.91)
        ]).set_stroke(RED, width=5, opacity=0.78)
    return VGroup(body, membrane, folds)


def cell_world(night=False):
    return VGroup(cell_wall(CELL_NIGHT if night else CELL_DAY), organelle(True), organelle(False))


def sun(center=SUN_UP):
    disc = Circle(radius=0.22, color=YELLOW, stroke_width=2,
                  fill_color=YELLOW, fill_opacity=0.85)
    rays = VGroup(*[Line(RIGHT * 0.28, RIGHT * 0.36).rotate(n * TAU / 8, about_point=ORIGIN) for n in range(8)])
    rays.set_stroke(YELLOW, width=2)
    return VGroup(disc, rays).move_to(center)


def sun_route():
    return route((-5.58, 3.34), (-3.9, 3.37), (-2.25, 3.30), (-0.9, 3.13))


def light_route(center=SUN_UP):
    target = xy(-4.28, 0.98)
    start = center + normalize(target - center) * 0.43
    return route(tuple(start[:2]), tuple(target[:2]))


def material_routes():
    return (
        route((-3.37, 1.17), (-2.38, 1.72), (0, 1.86), (2.42, 1.74), (3.27, 1.17)),
        route((3.22, -1.10), (2.30, -1.76), (0, -1.94), (-2.37, -1.76), (-3.39, -1.12)),
    )


def material_arrows():
    top, bottom = material_routes()
    return VGroup(arrow(top, GREEN, 4, 0.84), arrow(bottom, BLUE, 4, 0.84))


def energy_route():
    return route((4.38, 0.57), (5.00, 0.92), (5.19, 1.58))


def energy_arrow():
    return arrow(energy_route(), YELLOW, 6)


def energy_label():
    return T("usable energy", 29, YELLOW).move_to(xy(3.86, 2.46))


def work_icon():
    housing = RoundedRectangle(width=0.77, height=0.59, corner_radius=0.15,
                               color=YELLOW, stroke_width=2, fill_color=BG, fill_opacity=1)
    axle = Circle(radius=0.13, color=YELLOW, stroke_width=3)
    spokes = VGroup(*[Line(RIGHT * 0.12, RIGHT * 0.23).rotate(n * TAU / 6, about_point=ORIGIN) for n in range(6)])
    spokes.set_stroke(YELLOW, width=3)
    return VGroup(housing, VGroup(axle, spokes)).move_to(xy(5.18, 1.91))


def token(name):
    color = MATERIAL[name]
    if name == "oxygen":
        return VGroup(*[
            Circle(radius=r, color=color, stroke_width=3.5, fill_color=color, fill_opacity=0.32)
            .move_to(xy(x, y))
            for r, x, y in [(0.19, -0.11, -0.09), (0.12, 0.16, 0.14), (0.075, -0.15, 0.22)]
        ])
    return RoundedRectangle(width=0.63, height=0.45 if name == "sugar" else 0.32,
                            corner_radius=0.09, color=color, stroke_width=2,
                            fill_color=color, fill_opacity=0.87)


def badge(name, point):
    label = boxed_label(name, MATERIAL[name], size=28, pad=0.16)
    label.box.set_fill(BG, opacity=1)
    return label.move_to(point)


def material_pair(names, center, gap=0.24):
    return VGroup(*(badge(name, ORIGIN) for name in names)).arrange(RIGHT, buff=gap).move_to(center)


def stream(names, track, phase=0):
    return VGroup(*(token(name).move_to(track.point_from_proportion((phase - 0.36 * i) % 1))
                    for i, name in enumerate(names)))


def travel(packets, track, start, end):
    """Move a succession of packets from the source to the destination of one route."""
    def place(group, alpha):
        phase = interpolate(start, end, alpha)
        for i, packet in enumerate(group):
            packet.move_to(track.point_from_proportion((phase - 0.36 * i) % 1))

    return UpdateFromAlphaFunc(packets, place, rate_func=linear)


def energy_packet(track, phase):
    return Dot(track.point_from_proportion(phase), radius=0.17, color=YELLOW)


def active_folds(organelle_group, color):
    """A single processing pass travels across the organelle's internal membranes."""
    highlights = [fold.copy().set_color(color) for fold in organelle_group[2]]
    for highlight in highlights:
        if isinstance(highlight, VGroup):
            highlight.set_fill(opacity=1)
        else:
            highlight.set_stroke(width=9, opacity=1)
    return LaggedStart(*[
        FadeIn(highlight, rate_func=there_and_back, remover=True) for highlight in highlights
    ], lag_ratio=0.64)


def labelled_organelle(name, obj, color, avoid=()):
    return place_label(T(name, 32, color, weight=BOLD), obj, avoid=avoid, dirs=(DOWN,), buff=0.19)


def hook_arrows():
    top, bottom = material_routes()
    return VGroup(*[
        arrow(track.get_subcurve(0.04, 0.65), color, width=6, opacity=0.82)
        for track, color in ((top, GREEN), (bottom, BLUE))
    ])


class S00Hook(SpokenScene):
    def construct(self):
        world = cell_world()
        cell, chl, mit = world
        chl.fade(0.54)
        mit.fade(0.54)
        q = T("?", 100, YELLOW, font=TITLE_FONT).move_to(xy(0, 0.04))
        self.add(cell, chl, mit)
        self.at("How can one")
        self.play(GrowFromCenter(q), run_time=0.95)
        self.at("build sugar")
        self.play(chl[0].animate.set_fill("#608551", 1), run_time=0.95)
        self.at("release energy")
        self.play(mit[0].animate.set_fill("#AC534F", 1), run_time=1.25)
        self.at("Watch one large")
        self.play(chl.animate.become(organelle(True)), mit.animate.become(organelle(False)),
                  run_time=2.35)
        paths = hook_arrows()
        self.at("parts begin working")
        self.play(draw_arrow(paths[0], 2.04), chl[0].animate.set_fill("#608551"),
                  active_folds(chl, "#CEE6A8"), run_time=2.04)
        self.at("two jobs use")
        self.play(draw_arrow(paths[1], 2.15), chl[0].animate.set_fill(CHL_FILL),
                  mit[0].animate.set_fill("#AC534F"), active_folds(mit, "#FFA593"), run_time=2.15)
        self.at("their materials connect")
        self.play(FadeOut(q), mit[0].animate.set_fill(MIT_FILL), run_time=1.30)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Two Jobs in One Green Cell"
    LESSON = "Partners in Energy"

    def construct(self):
        self.add(cell_world(), hook_arrows())
        title = T(self.TITLE, 44, TEXT, font=TITLE_FONT)
        lesson = T(self.LESSON, 30, GREY)
        lettering = VGroup(title, lesson).arrange(DOWN, buff=0.19)
        # The card occupies the cleared middle band and leaves the cell visible.
        plate = RoundedRectangle(width=lettering.width + 0.65, height=lettering.height + 0.39,
                                 corner_radius=0.21, fill_color=BG, fill_opacity=1, stroke_width=0)
        card = VGroup(plate, lettering)
        self.play(FadeIn(plate), run_time=0.20)
        self.play(FadeIn(lettering), run_time=0.22)
        self.wait(0.51)
        self.play(card.animate.scale(0.78).move_to(xy(-2.84, 2.19)), run_time=0.66)
        self.play(FadeOut(lettering), run_time=0.20)
        self.play(FadeOut(plate), run_time=0.14)


class S02Photosynthesis(SpokenScene):
    def construct(self):
        cell, chl, mit = cell_world()
        chl.fade(0.38)
        mit.fade(0.60)
        sunlight = arrow(light_route(), YELLOW, 7)
        self.add(cell, mit, chl, sun())
        self.at("Sunlight reaches")
        self.play(draw_arrow(sunlight, 1.75))
        self.at("a green chloroplast")
        self.play(chl.animate.become(organelle(True)).scale(1.14), run_time=1.7)
        label = labelled_organelle("chloroplast", chl, GREEN)
        self.at("A chloroplast is")
        self.play(FadeIn(label), chl[0].animate.set_fill("#5F8550"), run_time=0.91)
        self.at("takes in light")
        light_pulse = energy_packet(light_route(), 0)
        rays = VGroup(*[
            route(tuple((SUN_UP + xy(dx, -0.37))[:2]), (x, y))
            .set_stroke(YELLOW, width=width, opacity=0.76)
            for dx, x, y, width in [(-0.16, -4.60, 0.75, 6), (0.22, -3.84, 1.09, 8)]
        ])
        self.play(LaggedStart(*(Create(ray) for ray in rays), lag_ratio=0.36),
                  MoveAlongPath(light_pulse, light_route(), rate_func=linear),
                  active_folds(chl, "#CEE6A8"), chl[0].animate.set_fill(CHL_FILL), run_time=2.1)
        self.play(FadeOut(light_pulse), FadeOut(label), FadeOut(rays), run_time=0.30)

        inputs = material_pair(RETURNS, xy(-1.06, -2.16))
        raw_co2 = token("carbon dioxide").move_to(xy(-2.01, -1.42))
        raw_water = token("water").move_to(xy(-0.85, -1.42))
        self.at("Carbon dioxide and water")
        self.play(FadeIn(raw_co2), FadeIn(raw_water), FadeIn(inputs), run_time=0.50)
        self.at("move inside")
        self.play(raw_co2.animate.move_to(CHL + xy(0.64, -0.50)),
                  raw_water.animate.move_to(CHL + xy(1.10, -0.28)), run_time=1.5)
        self.play(FadeOut(inputs), run_time=0.35)

        sugar = token("sugar").move_to(xy(-1.08, 1.44))
        oxygen = token("oxygen").move_to(xy(-1.95, 1.83))
        self.at("Sugar called glucose")
        self.play(ReplacementTransform(raw_co2, sugar), ReplacementTransform(raw_water, oxygen),
                  chl.animate.become(organelle(True)), run_time=1.15)
        outputs = material_pair(PRODUCTS, xy(1.27, 2.22))
        self.at("oxygen move out")
        self.play(FadeIn(outputs), oxygen.animate.move_to(xy(0.43, 1.34)),
                  sugar.animate.move_to(xy(-0.44, 1.30)), mit.animate.become(organelle(False)),
                  run_time=1.15)
        self.finish()


def arriving_products():
    return (token("sugar").move_to(xy(-0.44, 1.30)),
            token("oxygen").move_to(xy(0.43, 1.34)))


def split_sugar(point):
    return VGroup(*[Square(side_length=0.21, fill_color=GREEN, fill_opacity=1, stroke_width=0)
                    for _ in range(3)]).arrange(RIGHT, buff=0.11).move_to(point)


class S03Respiration(SpokenScene):
    def construct(self):
        cell, chl, mit = cell_world()
        sugar, oxygen = arriving_products()
        outputs = material_pair(PRODUCTS, xy(1.27, 2.22))
        light = arrow(light_route(), YELLOW, 7)
        self.add(cell, chl, mit, sun(), light, sugar, oxygen, outputs)

        self.at("The sugar does")
        self.play(sugar.animate.move_to(xy(0.85, 0.87)), FadeOut(outputs), run_time=1.8)
        self.at("moves toward a red")
        self.play(sugar.animate.move_to(xy(1.56, 1.03)),
                  mit[1].animate.set_stroke(RED, width=6, opacity=1), run_time=1.8)
        label = labelled_organelle("mitochondrion", mit, RED)
        self.at("another cell part")
        self.play(FadeIn(label), mit[0].animate.set_fill("#AC534F"), run_time=0.92)
        respiration = labelled_organelle("cellular respiration", mit, RED)
        self.at("Most cellular respiration")
        self.play(swap(label, respiration, 1.25), mit[0].animate.set_fill(MIT_FILL),
                  active_folds(mit, "#FFA593"), run_time=2.2)
        self.play(oxygen.animate.move_to(xy(2.06, 1.65)).scale(1.15), run_time=1.6)

        pieces = split_sugar(sugar.get_center())
        self.at("Respiration breaks down")
        self.play(ReplacementTransform(sugar, pieces), run_time=1.50)
        self.at("with oxygen")
        self.play(pieces.animate.move_to(MIT + xy(-0.44, 0.08)),
                  oxygen.animate.move_to(MIT + xy(0.58, 0.34)), run_time=1.12)
        self.play(FadeOut(pieces), FadeOut(oxygen), FadeOut(respiration), run_time=0.34)

        energy = energy_arrow()
        work = work_icon()
        self.at("usable energy comes")
        self.play(draw_arrow(energy, 1.22), active_folds(mit, "#FFA593"),
                  FadeIn(work), run_time=1.35)
        usable = energy_label()
        self.play(FadeIn(usable), Rotate(work[1], angle=PI / 3), run_time=1.1)

        co2 = token("carbon dioxide").move_to(xy(2.82, -0.8))
        water = token("water").move_to(xy(3.68, -0.81))
        waste = material_pair(RETURNS, xy(-1.0, -2.17))
        self.at("Carbon dioxide and water")
        self.add(co2, water)
        self.play(co2.animate.move_to(xy(0.14, -1.34)), water.animate.move_to(xy(1.05, -1.57)),
                  FadeIn(waste), run_time=1.72)
        self.finish()



def material_tab(name, color, point):
    tab = boxed_label(name, color, size=28, pad=0.16).move_to(point)
    tab.box.set_fill(BG, opacity=1)
    return tab


class S04ReactantsProducts(SpokenScene):
    def construct(self):
        cell, chl, mit = cell_world()
        self.add(cell, chl, mit)
        incoming = material_pair(PRODUCTS, xy(-0.40, 2.32))
        outgoing = material_pair(RETURNS, xy(0.36, -2.10))
        sugar = token("sugar").move_to(xy(-0.96, 1.28))
        oxygen = token("oxygen").move_to(xy(-0.30, 1.30))
        co2, water = stream(RETURNS, material_routes()[1], 0.16)
        reactant = T("reactant", 32, GREY, weight=BOLD).move_to(xy(0, 0.12))
        product = T("product", 32, GREEN, weight=BOLD).move_to(xy(0, 0.12))

        self.at("What went in")
        self.add(sugar, oxygen)
        self.play(FadeIn(incoming), sugar.animate.move_to(xy(0.9, 0.92)),
                  oxygen.animate.move_to(xy(0.10, 1.34)), run_time=1.6)
        self.at("A reactant is")
        self.play(FadeIn(reactant), mit[0].animate.set_fill("#A34B4A"), run_time=0.78)
        self.at("substance entering a process")
        self.play(sugar.animate.move_to(MIT + xy(-0.63, 0.14)),
                  oxygen.animate.move_to(MIT + xy(0.28, 0.44)), mit[0].animate.set_fill(MIT_FILL),
                  run_time=1.8)
        self.play(FadeOut(sugar), FadeOut(oxygen), FadeOut(incoming), FadeOut(reactant), run_time=0.40)

        self.at("What came out")
        self.add(co2, water)
        self.play(co2.animate.move_to(xy(1.2, -1.25)), water.animate.move_to(xy(1.98, -1.46)),
                  FadeIn(outgoing), active_folds(mit, "#FFA593"), run_time=1.8)
        self.at("A product is")
        self.play(FadeIn(product), run_time=0.50)
        self.at("substance leaving a process")
        self.play(co2.animate.move_to(xy(0.56, -1.21)), water.animate.move_to(xy(1.44, -1.31)),
                  run_time=1.65)
        self.play(FadeOut(co2), FadeOut(water), run_time=0.3)

        top_tab = material_tab("product", GREEN, xy(-2.45, 2.03))
        bottom_tab = material_tab("product", GREEN, xy(2.45, -2.13))
        top_blocks = VGroup(token("sugar"), token("oxygen")).arrange(RIGHT, buff=0.16)
        bottom_blocks = VGroup(token("carbon dioxide"), token("water")).arrange(RIGHT, buff=0.16)
        top_blocks.move_to(xy(-2.45, 1.33))
        bottom_blocks.move_to(xy(2.45, -1.45))
        self.at("Watch each product badge")
        self.play(FadeOut(outgoing), FadeOut(product), run_time=0.42)
        self.play(FadeIn(top_tab), FadeIn(bottom_tab), FadeIn(top_blocks), FadeIn(bottom_blocks),
                  run_time=0.54)
        top_target = xy(0.10, 2.03)
        bottom_target = xy(-0.10, -2.13)
        self.at("move to the other")
        self.play(top_tab.animate.move_to(top_target), bottom_tab.animate.move_to(bottom_target),
                  top_blocks.animate.shift(RIGHT * 2.55), bottom_blocks.animate.shift(LEFT * 2.55),
                  run_time=1.7)
        new_top = material_tab("reactant", GREY, top_target)
        new_bottom = material_tab("reactant", GREY, bottom_target)
        self.at("becomes a reactant")
        self.play(swap(top_tab, new_top), swap(bottom_tab, new_bottom), run_time=0.85)
        self.play(new_top.animate.shift(RIGHT * 2.75), new_bottom.animate.shift(LEFT * 2.75),
                  top_blocks.animate.shift(RIGHT * 2.75), bottom_blocks.animate.shift(LEFT * 2.75),
                  run_time=1.3)
        self.at("products of either process")
        self.play(FadeOut(new_top), FadeOut(new_bottom), FadeOut(top_blocks), FadeOut(bottom_blocks),
                  run_time=0.32)
        tracks = material_routes()
        paths = material_arrows()
        top = stream(PRODUCTS, tracks[0], 0.07)
        bottom = stream(RETURNS, tracks[1], 0.07)
        self.add(paths, top, bottom)
        self.play(travel(top, tracks[0], 0.07, 0.95), travel(bottom, tracks[1], 0.07, 0.95),
                  run_time=2.85)
        self.finish()


def prediction_countdown(seconds):
    ring, run = countdown(seconds, center=RING_AT, radius=RING_RADIUS)
    ring[0].set_fill(opacity=0)
    ring[1].add_updater(lambda arc: arc.set_stroke(width=15))
    ring.update(0)
    return ring, run


def prediction_picture():
    top, bottom = material_routes()
    useful = energy_route()
    packets = VGroup(stream(PRODUCTS, top, 0.72), stream(RETURNS, bottom, 0.72),
                     energy_packet(useful, 0.66))
    return VGroup(cell_world(), sun(SUN_DOWN), arrow(light_route(SUN_DOWN), YELLOW, 6),
                  material_arrows(), energy_arrow(), packets)


class S05PredictDark(SpokenScene):
    def construct(self):
        world, sun_mark, light, materials, useful, packets = prediction_picture()
        sun_mark.move_to(SUN_UP)
        light.become(arrow(light_route(), YELLOW, 6))
        top, bottom = material_routes()
        horizon = sun_route().copy().shift(DOWN * 0.27).set_stroke(GREY, 2, opacity=0.7)
        useful_route = energy_route()
        self.add(world, sun_mark, light, materials, useful, packets)

        def follow_sun(beam):
            beam.become(arrow(light_route(sun_mark.get_center()), YELLOW, 6))

        light.add_updater(follow_sun)
        self.at("Now the sun moves")
        self.play(Create(horizon), MoveAlongPath(sun_mark, sun_route(), rate_func=linear),
                  travel(packets[0], top, 0.72, 1.27), travel(packets[1], bottom, 0.72, 1.27),
                  run_time=2.35)
        light.clear_updaters()
        self.at("still needs usable energy")
        self.play(FadeOut(horizon), travel(packets[0], top, 1.27, 1.72),
                  travel(packets[1], bottom, 1.27, 1.72),
                  MoveAlongPath(packets[2], useful_route.get_subcurve(0.66, 1), rate_func=linear),
                  run_time=2.25)
        self.play(MoveAlongPath(packets[2], useful_route.get_subcurve(0.08, 0.66), rate_func=linear),
                  run_time=0.58)
        q = question_card(QUESTION, **QUESTION_STYLE)
        ring, _ = prediction_countdown(4.5)
        self.at("Which moving arrows")
        self.play(FadeIn(q), FadeIn(ring), run_time=0.62)
        self.at("Keep the chloroplast")
        labels = VGroup(labelled_organelle("chloroplast", world[1], GREEN),
                        labelled_organelle("mitochondrion", world[2], RED))
        labels[0].move_to(xy(-3.20, -2.34))
        labels[1].move_to(xy(3.23, -2.34))
        self.play(FadeIn(labels[0]), world[1][0].animate.set_fill("#608551"), run_time=1.16)
        self.at("mitochondrion and every")
        self.play(FadeIn(labels[1]), world[2][0].animate.set_fill("#A8504D"), run_time=1.17)
        self.at("material in mind")
        self.play(FadeOut(labels), world[1][0].animate.set_fill(CHL_FILL),
                  world[2][0].animate.set_fill(MIT_FILL), run_time=1.96)
        self.finish()


class S06Pause(PredictPause):
    QUESTION = QUESTION
    SECONDS = 4.5
    CARD = QUESTION_STYLE
    RING_AT = RING_AT

    def backdrop(self):
        return prediction_picture()

    def construct(self):
        # The supplied silent scene is 4.5 s, including its countdown.
        ring, run = prediction_countdown(self.SECONDS)
        self.add(self.backdrop(), question_card(self.QUESTION, **self.CARD), ring)
        self.play(run)


def outward_routes():
    return (route((4.03, -0.52), (4.94, -0.81), (6.31, -0.86)),
            route((4.12, -0.84), (5.03, -1.33), (6.34, -1.28)))


class S07DarkReveal(SpokenScene):
    def construct(self):
        world, sun_mark, light, materials, useful, packets = prediction_picture()
        q = question_card(QUESTION, **QUESTION_STYLE)
        self.add(world, sun_mark, light, materials, useful, packets, q)
        self.at("Darkness removes")
        self.play(FadeOut(light), FadeOut(q), FadeOut(sun_mark, shift=DOWN * 0.15),
                  world[0][0].animate.set_fill(CELL_NIGHT), run_time=1.71)
        self.at("chloroplast stops making")
        self.play(FadeOut(materials), FadeOut(packets[0]), FadeOut(packets[1]),
                  world[1].animate.fade(0.68), run_time=2.55)

        sugar = token("sugar").move_to(xy(0.62, 0.76))
        oxygen = token("oxygen").move_to(xy(0.51, 1.61))
        storage = boxed_label(
            "stored sugar", GREEN, size=28, pad=0.17).move_to(xy(0, -1.82))
        oxy_label = badge("oxygen", xy(0.32, 2.38))
        self.at("Respiration keeps using")
        self.play(FadeIn(sugar), FadeIn(oxygen), FadeIn(storage), FadeIn(oxy_label), run_time=0.63)
        self.play(sugar.animate.move_to(xy(1.55, 0.95)), run_time=0.65)
        self.at("stored sugar and oxygen")
        pieces = split_sugar(sugar.get_center())
        self.play(ReplacementTransform(sugar, pieces), oxygen.animate.move_to(xy(2.14, 1.48)),
                  run_time=1.0)
        self.play(pieces.animate.move_to(MIT + xy(-0.53, 0)),
                  oxygen.animate.move_to(MIT + xy(0.24, 0.33)),
                  FadeOut(storage), FadeOut(oxy_label), run_time=0.97)
        self.play(FadeOut(pieces), FadeOut(oxygen), run_time=0.28)

        work = work_icon()
        usable = energy_label()
        self.at("keeps releasing usable")
        self.play(FadeIn(work), FadeIn(usable), active_folds(world[2], "#FFA593"),
                  MoveAlongPath(packets[2], energy_route().get_subcurve(0.66, 1)), run_time=1.75)
        self.play(Rotate(work[1], angle=PI / 3), FadeOut(packets[2]), run_time=0.55)

        discharges = outward_routes()
        co2 = token("carbon dioxide").move_to(discharges[0].get_start())
        water = token("water").move_to(discharges[1].get_start())
        labels = material_pair(RETURNS, xy(2.99, -2.22))
        self.at("carbon dioxide and water")
        self.add(co2, water)
        self.play(FadeIn(labels), MoveAlongPath(co2, discharges[0], rate_func=linear),
                  MoveAlongPath(water, discharges[1], rate_func=linear), run_time=2.48)
        self.at("still respiring")
        self.play(FadeOut(co2), FadeOut(water), FadeOut(labels), run_time=0.36)
        packet = energy_packet(energy_route(), 0)
        self.add(packet)
        self.play(MoveAlongPath(packet, energy_route(), rate_func=linear),
                  Rotate(work[1], angle=PI / 3), run_time=1.2)
        self.finish()


class S08LightReturns(SpokenScene):
    def construct(self):
        world = cell_world(night=True)
        world[1].fade(0.68)
        work = work_icon()
        usable = energy_label()
        useful = energy_route()
        packet = energy_packet(useful, 0.96)
        self.add(world, energy_arrow(), work, usable, packet)

        dawn = sun(SUN_DOWN)
        beam = arrow(light_route(), YELLOW, 7)
        self.add(dawn)
        self.at("Light returns")
        self.play(MoveAlongPath(dawn, sun_route().copy().reverse_direction(), rate_func=linear),
                  Rotate(work[1], angle=PI / 3), world[0][0].animate.set_fill(CELL_DAY),
                  FadeOut(packet), run_time=1.65)
        self.at("photosynthesis starts")
        self.play(draw_arrow(beam), world[1].animate.become(organelle(True)),
                  active_folds(world[2], "#FFA593"), run_time=1.4)

        top, bottom = material_routes()
        paths = material_arrows()
        products = stream(PRODUCTS, top, 0.05)
        returns = stream(RETURNS, bottom, 0.05)
        self.at("new sugar and oxygen")
        self.add(products)
        self.play(draw_arrow(paths[0], 2.5), travel(products, top, 0.05, 0.65), run_time=2.5)

        self.at("Respiration continues")
        self.add(returns)
        packet = energy_packet(useful, 0)
        self.play(draw_arrow(paths[1], 2.9), travel(products, top, 0.65, 1.25),
                  travel(returns, bottom, 0.05, 0.74), MoveAlongPath(packet, useful, rate_func=linear),
                  Rotate(work[1], angle=PI / 3), run_time=2.95)
        self.play(FadeOut(packet), FadeOut(usable), FadeOut(work), run_time=0.28)

        chl_name = T("chloroplast", 32, GREEN, weight=BOLD).move_to(xy(-3.28, -2.33))
        mit_name = T("mitochondrion", 32, RED, weight=BOLD).move_to(xy(3.25, -2.36))
        self.at("does not switch")
        self.play(FadeIn(chl_name), FadeIn(mit_name), travel(products, top, 1.25, 1.72),
                  travel(returns, bottom, 0.74, 1.23), run_time=2.15)

        self.at("can photosynthesize")
        self.play(active_folds(world[1], "#CEE6A8"), active_folds(world[2], "#FFA593"),
                  travel(products, top, 1.72, 2.74), travel(returns, bottom, 1.23, 2.25),
                  run_time=4.65)
        add = T("Adds oxygen in light", 31, GREEN).move_to(chl_name)
        use = T("Uses oxygen day and night", 31, RED).move_to(xy(2.76, -2.36))
        self.at("Photosynthesis adds oxygen")
        self.play(swap(chl_name, add, 0.88), travel(products, top, 2.74, 3.20),
                  travel(returns, bottom, 2.25, 2.71), run_time=2.3)
        self.at("Respiration uses oxygen")
        self.play(swap(mit_name, use, 0.88), travel(products, top, 3.20, 3.79),
                  travel(returns, bottom, 2.71, 3.3), run_time=2.88)
        self.finish()


class S09Matter(SpokenScene):
    def construct(self):
        world = cell_world()
        top, bottom = material_routes()
        paths = material_arrows()
        sugar_oxy = stream(PRODUCTS, top, 0.79)
        waste = stream(RETURNS, bottom, 0.30)
        useful = energy_arrow().fade(0.76)
        self.add(world, sun(), arrow(light_route(), YELLOW, 7), paths, useful, sugar_oxy, waste)

        self.at("Follow the material")
        self.play(travel(sugar_oxy, top, 0.79, 1.22), travel(waste, bottom, 0.30, 0.89),
                  run_time=3.55)
        returns = material_pair(RETURNS, xy(0, -3.25))
        self.at("Carbon dioxide and water")
        self.play(FadeIn(returns), travel(waste, bottom, 0.89, 1.30),
                  active_folds(world[1], "#CEE6A8"), run_time=2.28)
        products = material_pair(PRODUCTS, xy(0, 3.25))
        self.at("build sugar and oxygen")
        self.play(FadeOut(returns), FadeIn(products), travel(sugar_oxy, top, 1.22, 1.72),
                  travel(waste, bottom, 1.30, 1.78), run_time=2.55)
        self.at("Sugar and oxygen can")
        self.play(travel(sugar_oxy, top, 1.72, 2.36), travel(waste, bottom, 1.78, 2.14),
                  active_folds(world[2], "#FFA593"), FadeOut(products), run_time=3.4)

        self.at("Matter can be used")
        exit_track = outward_routes()[0].get_subcurve(0.52, 1)
        exchange = arrow(exit_track, GREY, 4)
        spill = token("carbon dioxide").move_to(exit_track.get_start())
        self.play(draw_arrow(exchange), travel(sugar_oxy, top, 2.36, 2.87),
                  travel(waste, bottom, 2.14, 2.67), MoveAlongPath(spill, exit_track, rate_func=linear),
                  run_time=2.15)
        self.at("Energy takes a different")
        packet = energy_packet(energy_route(), 0)
        self.play(FadeOut(exchange), FadeOut(spill), useful.animate.become(energy_arrow()),
                  MoveAlongPath(packet, energy_route(), rate_func=linear),
                  travel(sugar_oxy, top, 2.87, 3.35), travel(waste, bottom, 2.67, 3.12),
                  run_time=2.45)
        self.finish()


def energy_ribbon():
    light = light_route()
    return (
        light,
        route((-4.28, 0.98), (-3.42, 1.16), (-2.34, 1.73), (0, 1.86), (2.43, 1.74),
              (3.27, 1.17), (3.85, 0.61), (4.38, 0.57)),
        energy_route(),
    )


def heat_waves():
    return VGroup(*[
        route((4.86 + i * 0.18, 0.06 - i * 0.30), (5.29 + i * 0.18, 0.18 - i * 0.30),
              (5.61 + i * 0.18, 0.06 - i * 0.30), (5.94 + i * 0.18, 0.16 - i * 0.30))
        .set_stroke(YELLOW, width=4.4 - i, opacity=1 - i * 0.16)
        for i in range(3)
    ])


class S10Energy(SpokenScene):
    def construct(self):
        world = cell_world()
        top, bottom = material_routes()
        back_routes = material_arrows().fade(0.58)
        rx = stream(RETURNS, bottom, 0.12)
        px = stream(PRODUCTS, top, 0.35)
        self.add(world, sun(), back_routes, rx, px)
        incoming, chemical, useful = energy_ribbon()
        first = incoming.copy().set_stroke(YELLOW, width=10)
        middle = chemical.copy().set_stroke(YELLOW, width=8)
        outgoing = arrow(useful, YELLOW, 7)
        self.at("Yellow light enters")
        self.play(Create(first, rate_func=linear), travel(rx, bottom, 0.12, 0.56),
                  travel(px, top, 0.35, 0.75), run_time=2.24)

        sugar = token("sugar").move_to(chemical.get_start())
        self.at("Chemical energy travels")
        self.add(sugar)
        self.play(Create(middle, rate_func=linear),
                  MoveAlongPath(sugar, chemical.get_subcurve(0, 0.77), rate_func=linear),
                  travel(rx, bottom, 0.56, 1.11), travel(px, top, 0.75, 1.17),
                  run_time=2.24)
        self.play(MoveAlongPath(sugar, chemical.get_subcurve(0.77, 1), rate_func=linear),
                  run_time=0.47)
        self.at("becomes energy the")
        work = work_icon()
        self.play(draw_arrow(outgoing), FadeIn(work), FadeOut(sugar), FadeIn(energy_label()),
                  travel(rx, bottom, 1.11, 1.65), travel(px, top, 1.17, 1.63), run_time=2.55)

        heat = heat_waves()
        heat_label = T("heat", 29, YELLOW).move_to(xy(4.86, -1.25))
        self.at("Some energy leaves")
        self.play(LaggedStart(*(Create(line) for line in heat), lag_ratio=0.6),
                  Rotate(work[1], angle=PI / 3), travel(rx, bottom, 1.65, 2.16),
                  travel(px, top, 1.63, 2.07), run_time=1.65)
        self.play(FadeIn(heat_label), heat.animate.shift(RIGHT * 0.34), run_time=0.72)

        self.at("matter arrows loop")
        self.play(back_routes[1].animate.become(arrow(bottom, BLUE, 4, 0.84)), travel(rx, bottom, 2.16, 2.52),
                  travel(px, top, 2.07, 2.41), run_time=1.4)
        self.at("energy flows one way")
        one_way = T("Energy flows one way", 31, YELLOW, weight=BOLD).move_to(xy(0, -3.27))
        self.play(FadeIn(one_way), travel(rx, bottom, 2.52, 3.03),
                  travel(px, top, 2.41, 2.92), run_time=2.08)
        self.finish()


def leaf_picture():
    leaf = route((-4.38, -1.75), (-4.05, 0.72), (-2.31, 2.24), (0.39, 2.65), (3.98, 2.0),
                 (3.11, 0.48), (1.96, -1.27), (-0.03, -2.36), (-2.47, -2.45), (-4.38, -1.75))
    leaf.set_fill("#366148", opacity=1).set_stroke(GREEN, width=4)
    rib = route((-4.53, -2.42), (-2.35, -0.86), (0.02, 0.43), (2.66, 1.51))
    veins = VGroup(
        rib, route((-2.23, -0.79), (-2.35, 0.31), (-1.96, 1.53)),
        route((-0.58, 0.13), (0.61, -0.11), (2.13, 0.11)),
        route((0.56, 0.70), (0.92, 1.42), (1.68, 1.88)),
        route((-3.11, -1.42), (-1.72, -1.57), (-0.30, -1.40)),
    ).set_stroke(GREEN, width=3, opacity=0.73)
    return VGroup(leaf, veins)


WATER = "#244A60"


def creek_world(night=False):
    sky_tone = "#1A283D" if night else "#294557"
    sky = RoundedRectangle(width=12.55, height=5.52, corner_radius=0.36,
                            fill_color=sky_tone, fill_opacity=1, stroke_width=0).move_to(xy(0, -0.13))
    hills = Polygon(xy(-6.26, 0.33), xy(-6.26, 1.12), xy(-4.50, 1.82), xy(-3.29, 1.36),
                    xy(-1.86, 0.77), xy(-0.07, 1.38), xy(1.58, 1.62), xy(3.61, 1.14),
                    xy(4.89, 1.51), xy(6.26, 1.18), xy(6.26, 0.33),
                    fill_color="#2A554B", fill_opacity=1, stroke_width=0)
    bed = Polygon(xy(-6.27, -2.15), xy(-4.22, -1.94), xy(-1.8, -2.14), xy(1.4, -2.34),
                  xy(4.26, -2.12), xy(6.27, -1.69), xy(6.27, -2.86), xy(-6.27, -2.86),
                  fill_color="#263C44", fill_opacity=1, stroke_width=0)
    water = Rectangle(width=12.54, height=2.83, fill_color=WATER, fill_opacity=1,
                      stroke_width=0).move_to(xy(0, -0.92))
    bank = Polygon(xy(-6.27, 0.93), xy(-4.55, 0.81), xy(-3.53, 0.35), xy(-3.94, 0.15),
                   xy(-6.27, -0.03), fill_color="#497657", fill_opacity=1, stroke_width=0)
    far_bank = Polygon(xy(4.12, 0.18), xy(4.58, 0.28), xy(6.27, 0.48), xy(6.27, -0.01),
                       xy(4.53, -0.02), fill_color="#497657", fill_opacity=1, stroke_width=0)
    shore = route((-3.50, 0.35), (-0.7, 0.40), (2.50, 0.36), (6.24, 0.45)).set_stroke(BLUE, width=3, opacity=0.48)
    return VGroup(sky, hills, water, bank, bed, shore, far_bank)


def creek_life():
    grass = VGroup(*[
        Polygon(xy(x - 0.08, 0.75), xy(x + dx, y), xy(x + 0.07, 0.72),
                fill_color=GREEN, fill_opacity=0.92, stroke_width=0)
        for x, dx, y in [(-5.47, -0.46, 1.61), (-5.25, -0.31, 1.92), (-5.14, 0.10, 1.92),
                         (-4.96, 0.45, 1.67), (-4.56, 0.28, 1.30), (-4.68, -0.08, 1.49)]
    ])
    algae = VGroup(*[
        route((x, -1.93), (x + dx, -1.65), (x - dx, -1.33), (x + dx * 1.5, -1.03))
        for x, dx in [(-2.99, -0.24), (-2.64, -0.12), (-2.38, 0.10), (-2.13, 0.21)]
    ]).set_stroke(GREEN, width=6)
    animal = VGroup(
        Polygon(xy(0.94, -0.86), xy(0.39, -0.51), xy(0.39, -1.18),
                color=RED, stroke_width=2, fill_color=RED, fill_opacity=0.72),
        Ellipse(width=1.16, height=0.57, color=RED, stroke_width=2,
                fill_color=RED, fill_opacity=0.72).move_to(xy(1.49, -0.85)),
        Dot(xy(1.83, -0.79), radius=0.055, color=BG),
    )
    fungus = VGroup(
        RoundedRectangle(width=0.14, height=0.54, corner_radius=0.05, color=RED, stroke_width=0,
                         fill_color=RED, fill_opacity=0.8).move_to(xy(4.63, 0.53)),
        Polygon(xy(4.16, 0.71), xy(4.30, 0.92), xy(4.53, 1.07), xy(4.75, 1.07), xy(4.99, 0.89),
                xy(5.10, 0.71), fill_color=RED, fill_opacity=0.8, stroke_width=0),
    )
    microbes = VGroup(*[
        RoundedRectangle(width=0.37, height=0.17, corner_radius=0.077, fill_color=RED,
                         fill_opacity=0.9, stroke_width=0).rotate(a).move_to(xy(x, y))
        for x, y, a in [(4.16, -1.44, 0.2), (4.48, -1.75, -0.35), (4.93, -1.51, 0.48)]
    ])
    return grass.set_z_index(1), algae, animal, fungus, microbes


class S11OutsideLeaf(SpokenScene):
    def construct(self):
        world = cell_world()
        oxygen = token("oxygen").move_to(xy(0.18, 1.54))
        self.add(world, oxygen)
        leaf = leaf_picture().set_z_index(1)
        world.set_z_index(2)
        oxygen.set_z_index(3)
        self.at("Move back outside")
        self.play(FadeIn(leaf), world.animate.scale(0.17).move_to(xy(-1.16, -0.18)),
                  oxygen.animate.move_to(xy(-0.49, 0.13)), run_time=2.25)
        self.play(FadeOut(world), run_time=0.36)

        creek = creek_world()
        grass, algae, animal, fungus, microbes = creek_life()
        self.at("The same two jobs")
        self.play(FadeIn(creek), leaf.animate.scale(0.47).move_to(xy(-3.4, 0.92)),
                  oxygen.animate.move_to(xy(-0.05, -0.51)), run_time=2.24)
        self.at("pond or creek")
        self.play(ReplacementTransform(leaf, grass), FadeIn(algae), run_time=1.52)

        solar = sun(xy(-3.68, 2.13))
        photosynthesis = T("Oxygen added in light", 33, GREEN, weight=BOLD).move_to(xy(-0.64, 2.03))
        rises = route((-2.51, -1.28), (-2.11, -0.85), (-1.66, -0.34), (-1.04, -0.15))
        additions = stream(("oxygen", "oxygen"), rises, 0.12)
        self.at("Photosynthetic organisms")
        self.play(FadeIn(solar), FadeIn(photosynthesis), travel(additions, rises, 0.12, 0.50),
                  run_time=1.22)
        self.at("add oxygen only")
        light_on_water = Polygon(xy(-3.67, 1.83), xy(-3.41, 1.87), xy(-1.87, -1.72), xy(-3.55, -1.69),
                                 fill_color=YELLOW, fill_opacity=0.38, stroke_width=0)
        algae.set_z_index(2)
        additions.set_z_index(2)
        self.play(GrowFromPoint(light_on_water, xy(-3.54, 1.85)),
                  travel(additions, rises, 0.50, 1.38), run_time=3.10)

        self.at("Plants animals fungi")
        self.play(LaggedStart(FadeIn(animal), FadeIn(fungus), FadeIn(microbes), lag_ratio=0.55),
                  FadeOut(photosynthesis), run_time=1.62)
        consumers = [
            route((-0.05, -0.51), (0.52, -0.65), (1.28, -0.81)),
            route((2.40, 0.05), (3.43, 0.31), (4.42, 0.64)),
            route((2.82, -0.68), (3.51, -1.04), (4.31, -1.51)),
            route((-1.84, -0.30), (-2.31, -0.58), (-2.67, -1.07)),
        ]
        consumed = [oxygen] + [token("oxygen").move_to(path.get_start()) for path in consumers[1:]]
        usage = T("Oxygen used in respiration", 33, RED, weight=BOLD).move_to(xy(1.76, 2.03))
        self.at("use oxygen through")
        self.add(*consumed[1:])
        self.play(FadeIn(usage), FadeOut(additions),
                  *(MoveAlongPath(bubble, path, rate_func=linear) for bubble, path in zip(consumed, consumers)),
                  run_time=2.6)
        self.play(*(FadeOut(bubble) for bubble in consumed), run_time=0.28)
        self.at("continues in darkness", lead=0.45)
        self.play(FadeOut(light_on_water), run_time=0.25)
        night = creek_world(night=True)
        replacement = token("oxygen").move_to(consumers[0].get_start())
        sunset = route((-3.68, 2.13), (-2.90, 2.18), (-2.30, 1.74), (-1.94, 1.34))
        self.play(MoveAlongPath(solar, sunset, rate_func=linear),
                  creek[0].animate.set_fill(night[0].get_fill_color()),
                  MoveAlongPath(replacement, consumers[0], rate_func=linear), run_time=1.63)
        self.play(FadeOut(solar), FadeOut(replacement), run_time=0.37)
        self.finish()


def day_night_bar():
    left = RoundedRectangle(width=5.14, height=0.61, corner_radius=0.17,
                            stroke_width=0, fill_color="#725E28", fill_opacity=1).move_to(xy(-2.66, 1.92))
    right = RoundedRectangle(width=5.14, height=0.61, corner_radius=0.17,
                             stroke_width=0, fill_color="#354666", fill_opacity=1).move_to(xy(2.66, 1.92))
    day = T("Light", 31, YELLOW, weight=BOLD).move_to(left)
    night = T("Darkness", 31, TEXT, weight=BOLD).move_to(right)
    return VGroup(left, right, day, night)


class S12Rule(SpokenScene):
    def construct(self):
        creek = creek_world(night=True)
        self.add(creek)
        bar = day_night_bar()
        daylight = sun(xy(-4.87, 1.92))
        short_track = route((-5.12, 0.58), (-0.22, 0.58))
        long_track = route((-5.12, -1.23), (5.13, -1.23))
        adds = arrow(short_track, GREEN, 11)
        uses = arrow(long_track, RED, 11)
        add_label = T("Oxygen added", 33, GREEN, weight=BOLD).move_to(xy(-2.69, 1.08))
        use_label = T("Oxygen used", 33, RED, weight=BOLD).move_to(xy(0, -0.72))
        self.at("In light oxygen")
        self.play(FadeIn(bar), FadeIn(daylight), run_time=0.58)
        self.play(draw_arrow(adds), run_time=0.86)
        self.at("can be added")
        self.play(FadeIn(add_label), run_time=0.62)
        self.at("Through day and night")
        self.play(draw_arrow(uses, 1.45), run_time=1.45)
        self.at("respiration keeps using")
        self.play(FadeIn(use_label), run_time=0.55)
        addition = token("oxygen").move_to(short_track.get_start())
        use = token("oxygen").move_to(long_track.get_start())
        self.play(MoveAlongPath(addition, short_track, rate_func=linear),
                  MoveAlongPath(use, long_track, rate_func=linear), run_time=1.84)
        self.at("Carry that pattern")
        takeaway = T(S13End.LINE.replace("; ", ";\n"), 39, TEXT, font=TITLE_FONT).move_to(xy(0, 0))
        self.play(FadeOut(VGroup(bar, daylight, adds, uses, add_label, use_label, addition, use)),
                  FadeOut(creek), run_time=0.75)
        self.play(FadeIn(takeaway), run_time=0.60)
        self.finish()


class S13End(EndCard):
    LINE = "Photosynthesis adds oxygen in light; respiration uses oxygen day and night."
