"""Why Energy Pyramids Narrow, a Chesapeake Bay teaching film.

COLOR MAP: GOLD food energy, GREEN producers, TEAL consumers and their new
tissue, BLUE decomposers, RED heat. The Bay cross-section anchors every view.
"""
from types import SimpleNamespace

from bp_parts import *
from bp_style import EndCard


def pt(x, y):
    return np.array([x, y, 0.0])


def habitat():
    """The sky, waterline and Bay floor stay fixed even in the feeding close-up."""
    sky = Polygon(pt(-7.12, 1.42), pt(7.12, 1.42), pt(7.12, 4.01), pt(-7.12, 4.01),
                  stroke_width=0, fill_color="#141D2B", fill_opacity=1)
    water = Polygon(pt(-7.12, 1.42), pt(7.12, 1.42), pt(7.12, -3.0), pt(-7.12, -3.0),
                    stroke_width=0, fill_color="#1C3B50", fill_opacity=1)
    depths = Polygon(pt(-7.12, -0.84), pt(-4.1, -1.04), pt(-0.5, -0.91), pt(3.0, -0.99),
                     pt(7.12, -0.82), pt(7.12, -3.0), pt(-7.12, -3.0),
                     stroke_width=0, fill_color="#183447", fill_opacity=1)
    floor = Polygon(pt(-7.12, -2.72), pt(-4.1, -2.56), pt(-0.6, -2.71), pt(3.25, -2.5),
                    pt(7.12, -2.55), pt(7.12, -4.01), pt(-7.12, -4.01),
                    stroke_width=0, fill_color="#3A5058", fill_opacity=1)
    surface = Line(pt(-6.8, 1.42), pt(6.8, 1.42), stroke_color="#4D8096", stroke_width=2)
    return VGroup(sky, water, depths, floor, surface).set_z_index(-10)


def sunny(center):
    disc = Circle(radius=0.52, color=GOLD, stroke_width=3, fill_opacity=0.72)
    rays = VGroup(*[
        Line(rotate_vector(RIGHT * 0.66, angle), rotate_vector(RIGHT * 0.84, angle),
             color=GOLD, stroke_width=3)
        for angle in np.linspace(0, TAU, 10, endpoint=False)
    ])
    return VGroup(disc, rays).move_to(center)


def phytoplankton(center, scale=1):
    cells = VGroup()
    for x, y, length, tilt in [
        (-0.65, 0.13, 0.48, 0.7), (-0.28, -0.34, 0.46, -0.15), (0, 0.22, 0.53, -0.65),
        (0.43, -0.22, 0.43, 0.35), (0.61, 0.29, 0.35, -0.15), (0.12, -0.1, 0.29, 0.65),
    ]:
        cell = Ellipse(width=length, height=length * 0.6, color=GREEN, stroke_width=2.8,
                       fill_opacity=0.7).rotate(tilt).move_to(pt(x, y))
        cells.add(cell)
    return cells.scale(scale).move_to(center)


def zooplankton(center, scale=1):
    body = Ellipse(width=1.49, height=0.86, color=TEAL, stroke_width=3,
                   fill_color="#254F61", fill_opacity=1)
    segments = VGroup(*[
        ArcBetweenPoints(pt(x + .1, .31), pt(x, -.31), angle=-.46, color=TEAL, stroke_width=1.7,
                         stroke_opacity=.65)
        for x in (-.06, .2, .43)
    ])
    feelers = VGroup(*[
        ArcBetweenPoints(pt(-.53, y), pt(-1.05, y + .30), angle=-.65, color=TEAL, stroke_width=2.5)
        for y in (.05, .25)
    ])
    legs = VGroup(*[
        Line(pt(x, -.29), pt(x + .15, -.56), color=TEAL, stroke_width=2.5)
        for x in (-.25, 0, .25, .46)
    ])
    eye = Dot(pt(-.40, .25), radius=.067, color=TEXT)
    return VGroup(feelers, legs, body, segments, eye).scale(scale).move_to(center)


def fish(center, scale=1, faces_left=False, bass=False):
    body = VMobject(color=TEAL, stroke_width=3.4, fill_color="#235564", fill_opacity=1)
    body.set_points_smoothly([pt(-.87, 0), pt(-.35, .4), pt(.32, .48), pt(.95, .24),
                              pt(1.12, .03), pt(.77, -.26), pt(.15, -.39), pt(-.52, -.25),
                              pt(-.87, 0)])
    tail = Polygon(pt(-.72, 0), pt(-1.39, .42), pt(-1.19, .01), pt(-1.43, -.37),
                   color=TEAL, stroke_width=2.9, fill_color="#235564", fill_opacity=1)
    fin = Polygon(pt(-.1, .37), pt(.15, .7), pt(.39, .42), color=TEAL, stroke_width=2.5,
                  fill_color="#235564", fill_opacity=1)
    eye = Dot(pt(.75, .23), radius=.075, color=TEXT)
    gill = ArcBetweenPoints(pt(.58, .31), pt(.58, -.19), angle=.85, color=TEAL, stroke_width=2)
    detail = VGroup()
    if bass:
        for y in (-.08, .06, .20):
            detail.add(Line(pt(-.6, y * .8), pt(.43, y), color=TEAL, stroke_width=2.3))
    else:
        detail.add(Dot(pt(.34, .1), radius=.055, color=TEAL))
    animal = VGroup(tail, fin, body, detail, gill, eye)
    if faces_left:
        animal.flip(UP)
    return animal.scale(scale).move_to(center)


def osprey(center, scale=1):
    wings = Polygon(pt(-1.48, .56), pt(-.9, .52), pt(-.39, .2), pt(-.20, .14),
                    pt(.2, .14), pt(.45, .25), pt(1.0, .49), pt(1.49, .54),
                    pt(1.03, .25), pt(.77, -.05), pt(.34, -.16), pt(0, -.04),
                    pt(-.3, -.15), pt(-.75, -.04), pt(-1.05, .28),
                    color=TEAL, stroke_width=3, fill_color="#235564", fill_opacity=1)
    body = Ellipse(width=.48, height=.89, color=TEAL, stroke_width=3,
                   fill_color="#235564", fill_opacity=1).shift(DOWN * .10)
    head = Ellipse(width=.39, height=.29, stroke_color=TEXT, stroke_width=2,
                   fill_color=TEXT, fill_opacity=.94).move_to(pt(-.07, .23))
    mask = Line(pt(-.25, .24), pt(-.018, .23), stroke_color="#235564", stroke_width=4)
    return VGroup(wings, body, head, mask).scale(scale).move_to(center)


def decomposers(center, scale=1):
    microbes = VGroup()
    for x, y, angle in [
        (-.72, .03, .45), (-.52, -.22, -.4), (-.34, .17, -.5), (-.11, -.03, .56),
        (.16, -.22, .17), (.35, .14, .72), (.67, -.06, -.5),
    ]:
        microbes.add(Ellipse(width=.24, height=.11, color=BLUE, fill_opacity=.78,
                             stroke_width=1.5).rotate(angle).move_to(pt(x, y)))
    return microbes.scale(scale).move_to(center)


def fragment(color=GOLD):
    return Polygon(pt(-.15, .08), pt(.04, .14), pt(.18, -.02), pt(.07, -.1), pt(-.10, -.12),
                   color=color, stroke_width=1.8, fill_opacity=.82)


def bay_world():
    """Identical landmarks for the hook, roles, web and return."""
    return SimpleNamespace(
        ground=habitat(), sun=sunny(pt(-5.20, 2.53)),
        phy=phytoplankton(pt(-4.38, -.59), 1.34),
        zoo=zooplankton(pt(-1.50, -.58), 1.04),
        men=fish(pt(1.73, -.48), 1.05), bird=osprey(pt(4.84, 2.25), .98),
        bass=fish(pt(4.88, -2.09), .98, faces_left=True, bass=True),
        microbes=decomposers(pt(-.75, -3.11), 1.22),
        debris=VGroup(fragment(BLUE).move_to(pt(-.92, -2.77)),
                      fragment(BLUE).scale(.72).move_to(pt(-.52, -2.77))),
    )


def bay_subjects(w):
    return VGroup(w.sun, w.phy, w.zoo, w.men, w.bird)


def path(*points):
    """A schematic route for a moving packet, defined by its landmarks."""
    return VMobject().set_points_as_corners([pt(*p) for p in points])


def ribbon(route, width, color=GOLD, opacity=1.0):
    """Filled ribbon with an arrowhead, sampled on the same route its packet follows."""
    tip_at = 1 - min(.38, max(.12, .25 / route.get_arc_length()))
    line = [route.point_from_proportion(t) for t in np.linspace(0, tip_at, 25)]
    end = route.get_end()
    offsets = []
    for i, point in enumerate(line):
        forward = line[i + 1] if i + 1 < len(line) else end
        tangent = forward - line[max(0, i - 1)]
        offsets.append(normalize(rotate_vector(tangent, PI / 2)) * width / 2)
    left = [point + offset for point, offset in zip(line, offsets)]
    right = [point - offset for point, offset in zip(line, offsets)]
    shoulder = line[-1]
    flare = offsets[-1] * 1.69
    return Polygon(*left, shoulder + flare, end, shoulder - flare, *reversed(right),
                   stroke_width=0, fill_color=color, fill_opacity=opacity)


def bay_routes():
    return {
        "sun": path((-5.04, 1.77), (-4.53, .03)),
        "graze": path((-3.27, -.56), (-2.49, -.56)),
        "fish": path((-.47, -.57), (.29, -.53)),
        "bird": path((2.61, .14), (4.27, 1.64)),
        "short": ArcBetweenPoints(pt(-3.72, .03), pt(.56, .13), angle=-.78),
        "bass": path((2.78, -.88), (3.61, -1.85)),
    }


CHAIN = ("graze", "fish", "bird")


def emphasis(subject, color=GOLD, margin=.31):
    """A brief outline to locate the organism receiving or transferring the energy."""
    ring = Annulus(inner_radius=.80, outer_radius=1, color=color, stroke_width=0, fill_opacity=.72)
    return ring.stretch_to_fit_width(subject.width + margin * 2).stretch_to_fit_height(
        subject.height + margin * 2).move_to(subject).set_z_index(2)


def mark_subject(scene, subject, duration, color=GOLD):
    ring = emphasis(subject, color)
    scene.play(FadeIn(ring, scale=.74), run_time=duration * .48)
    scene.play(FadeOut(ring, scale=1.13), run_time=duration * .52)


def follow(scene, route, duration, color=GOLD, size=.15, leave=True, eater=None):
    """Move a lit packet down the arrow and highlight the eater as it arrives."""
    bloom = Ellipse(width=.74 + 2 * size, height=.49 + 2 * size,
                    color=color, stroke_width=0, fill_opacity=.48)
    bead = Dot(radius=size, color=color)
    packet = VGroup(bloom, bead).move_to(route.get_start()).set_z_index(4)
    animations = [MoveAlongPath(packet, route, rate_func=linear)]
    if eater is not None:
        ring = emphasis(eater, color)
        animations.append(FadeIn(ring, scale=.74, rate_func=squish_rate_func(smooth, .46, 1)))
    scene.play(*animations, run_time=duration)
    if eater is not None:
        scene.remove(ring)
    if not leave:
        scene.remove(packet)
    return packet


class S00Hook(SpokenScene, TitleCard):
    LESSON = "Energy in Ecosystems"
    TITLE = "Why Energy Pyramids Narrow"

    def construct(self):
        w = bay_world()
        routes = bay_routes()
        self.add(w.ground, w.sun, w.phy, w.zoo, w.men, w.bird)
        self.at("far less of the energy")
        mark_subject(self, w.phy, 2.30, GREEN)
        self.at("reach the osprey")
        questions = VGroup(*[T("?", 42, GOLD, weight=BOLD).move_to(routes[k].get_center())
                             for k in CHAIN])
        self.play(FadeIn(questions, lag_ratio=.14), run_time=.72)
        mark_subject(self, w.bird, 1.42, TEAL)
        self.at("Watch a gold band")
        sun_band = ribbon(routes["sun"], .66)
        self.play(GrowFromPoint(sun_band, routes["sun"].get_start()), run_time=2.50)
        self.at("It enters green phytoplankton")
        packet = follow(self, routes["sun"], 1.55, size=.29, eater=w.phy)
        self.play(FadeOut(packet, target_position=w.phy.get_center()),
                  w.phy.animate.set_fill(GREEN, opacity=.95), run_time=.9)
        self.at("Then teal zooplankton")
        consumer_bands = VGroup()
        for question, name, width, eater in zip(questions, CHAIN, (.43, .34, .25), (w.zoo, w.men, w.bird)):
            route = routes[name]
            band = ribbon(route, width)
            self.play(FadeOut(question), run_time=.22)
            ring = emphasis(eater, margin=.05 if name == "fish" else .31)
            self.play(GrowFromPoint(band, route.get_start()),
                      FadeIn(ring, scale=.77, rate_func=there_and_back), run_time=1.28)
            self.remove(ring)
            consumer_bands.add(band)
        self.at("The band will change")
        self.play(consumer_bands.animate.set_fill(GOLD, opacity=.38),
                  w.phy.animate.set_fill(GREEN, opacity=.7), run_time=1.55)
        self.finish()


class S01Title(TitleCard):
    LESSON = S00Hook.LESSON
    TITLE = S00Hook.TITLE

    def construct(self):
        w = bay_world()
        routes = bay_routes()
        wash = Rectangle(width=14.24, height=8.02, stroke_width=0,
                         fill_color=BG, fill_opacity=.78).set_z_index(5)
        title = fit_text(self.TITLE, max_w=11.5, size=54, min_size=38,
                         font=TITLE_FONT).move_to(pt(0, .45)).set_z_index(6)
        underline = Line(pt(-1.0, -.29), pt(1.0, -.29), color=GOLD, stroke_width=3).set_z_index(6)
        self.add(w.ground, bay_subjects(w), ribbon(routes["sun"], .66),
                 *[ribbon(routes[name], width, opacity=.38) for name, width in zip(CHAIN, (.43, .34, .25))],
                 wash, title, underline)
        self.wait(1.53)
        self.play(FadeOut(underline), title.animate.scale(.60).move_to(pt(-.55, 3.26)), run_time=.46)


class S02Roles(SpokenScene):
    def construct(self):
        w = bay_world()
        routes = bay_routes()
        sun_band = ribbon(routes["sun"], .66, opacity=.55)
        self.add(w.ground, bay_subjects(w), sun_band)
        self.at("Phytoplankton are producers")
        self.play(w.phy.animate.scale(1.24), run_time=.92)
        producer = place_label(T("Producer", 30, GREEN, weight=BOLD), w.phy, dirs=(DOWN,), buff=.28)
        self.play(FadeIn(producer), run_time=.55)
        self.at("capture light energy")
        packet = follow(self, routes["sun"], 1.63, size=.27, eater=w.phy)
        self.play(FadeOut(packet, target_position=w.phy.get_center()),
                  w.phy.animate.set_fill(GREEN, opacity=.94), run_time=.9)
        self.at("Animals are consumers")
        self.play(FadeOut(producer), w.phy.animate.scale(1 / 1.24).set_fill(GREEN, opacity=.7),
                  run_time=.48)
        brace = BraceBetweenPoints(pt(-2.43, -1.43), pt(5.58, -1.43), direction=DOWN, color=TEAL)
        consumers = place_label(T("Consumers", 30, TEAL, weight=BOLD), brace, dirs=(DOWN,), buff=.17)
        self.play(Create(brace), run_time=.9)
        self.play(FadeIn(consumers), run_time=.52)
        self.at("by eating")
        mark_subject(self, w.men, 1.71, TEAL)
        self.at("Blue decomposers")
        self.play(FadeOut(brace), FadeOut(consumers), FadeIn(w.debris),
                  FadeIn(w.microbes, scale=.64), run_time=.9)
        dec_label = place_label(T("Decomposers", 30, BLUE, weight=BOLD), w.microbes, dirs=(RIGHT,), buff=.36)
        self.play(FadeIn(dec_label), run_time=.55)
        self.at("dead matter and wastes")
        self.play(w.debris.animate.shift(pt(.08, -.21)).set_opacity(.3),
                  w.microbes.animate.scale(1.16), run_time=.88)
        mark_subject(self, w.microbes, 1.00, BLUE)
        self.at("Gold arrows point")
        self.play(FadeOut(dec_label), run_time=.33)
        for key, width in zip(CHAIN, (.39, .32, .26)):
            self.play(GrowFromPoint(ribbon(routes[key], width), routes[key].get_start()), run_time=.69)
        self.at("Those arrows follow energy")
        for key, eater in zip(CHAIN, (w.zoo, w.men, w.bird)):
            follow(self, routes[key], 1.10, size=.23, leave=False, eater=eater)
        self.finish()


def heat_waves(start, height, spread, opacity=1):
    """A schematic fan of heat paths, widened as energy disperses."""
    waves = VGroup()
    for i, offset in enumerate((-.48, 0, .48)):
        points = [
            start + pt(.52 * offset + offset * spread * t + .085 * np.sin(3.7 * PI * t + i),
                       height * t * (1 - .09 * abs(i - 1)))
            for t in np.linspace(0, 1, 26)
        ]
        waves.add(VMobject(stroke_color=RED, stroke_width=15, stroke_opacity=opacity)
                  .set_points_smoothly(points))
    return waves


def feeding_step(kind):
    """Magnified geometry shared by the worked split, prediction, reveal and rule."""
    body = (zooplankton(pt(-.20, -.23), 2.3) if kind == "zooplankton"
            else fish(pt(-.16, -.25), 1.76, faces_left=True))
    incoming_route = path((-6.08, .01), (-.62, .01))
    scrap_route = ArcBetweenPoints(pt(-3.96, -.28), pt(-1.86, -2.84), angle=.68)
    waste_route = ArcBetweenPoints(pt(-.56, -.22), pt(-.79, -2.83), angle=-.56)
    tissue_route = path((-.61, .02), (1.28, .02))
    onward_route = ArcBetweenPoints(pt(1.12, .02), pt(4.20, 1.61), angle=.42)
    scraps = VGroup(*[
        fragment().scale(s).rotate(a).move_to(scrap_route.point_from_proportion(t))
        for s, a, t in ((1, .4, .33), (.82, 1.0, .45), (.66, -.6, .55))
    ])
    waste = Ellipse(width=.29, height=.19, color=GOLD, fill_opacity=.85,
                    stroke_width=2).rotate(-.95).move_to(waste_route.point_from_proportion(.51))
    patch = Ellipse(width=2.18, height=.69, color=TEAL, fill_color=TEAL, fill_opacity=.32,
                    stroke_width=2).move_to(pt(.36, .01))
    return SimpleNamespace(
        body=body, ground=habitat(), bird=osprey(pt(4.98, 2.13), .82),
        microbes=decomposers(pt(-1.22, -3.02), 1.33),
        incoming=ribbon(incoming_route, .64), prey=phytoplankton(pt(-5.13, .01), .74),
        incoming_route=incoming_route, heat=heat_waves(pt(-.57, .30), 2.27, 1.52),
        scraps=scraps, scrap_route=scrap_route, scrap_arrow=ribbon(scrap_route, .19, opacity=.74),
        waste=waste, waste_route=waste_route, waste_arrow=ribbon(waste_route, .19, opacity=.74),
        patch=patch, tissue=ribbon(tissue_route, .26), tissue_route=tissue_route,
        onward_route=onward_route, onward=ribbon(onward_route, .26),
    )


def split_branches(s):
    return VGroup(s.heat, s.scrap_arrow, s.waste_arrow, s.scraps, s.waste, s.patch, s.tissue, s.microbes)


def split_question():
    return question_card("Which branch can feed the osprey?", y=3.20, size=38).shift(RIGHT * .50)


def split_labels():
    return SimpleNamespace(
        heat=T("Heat", 30, RED, weight=BOLD).move_to(pt(2.04, 2.35)),
        scrap=T("Uneaten", 30, GOLD).move_to(pt(-4.44, -1.58)),
        waste=T("Undigested", 30, GOLD).move_to(pt(.82, -2.05)),
        tissue=T("New tissue", 30, TEAL, weight=BOLD).move_to(pt(3.36, -.66)),
    )


def let_material_sink(scene, s, duration, *animations):
    ring = emphasis(s.microbes, BLUE)
    scene.play(
        s.scraps.animate(rate_func=linear).scale(.72).move_to(s.scrap_route.get_end()),
        s.waste.animate(rate_func=linear).scale(.85).move_to(s.waste_route.get_end()),
        s.microbes.animate.scale(1.21),
        FadeIn(ring, scale=.70, rate_func=squish_rate_func(there_and_back, .34, 1)),
        *animations,
        run_time=duration,
    )
    scene.remove(ring)


class S03Split(SpokenScene):
    def construct(self):
        w = bay_world()
        s = feeding_step("zooplankton")
        labels = split_labels()
        small = w.zoo
        self.add(w.ground, small)
        self.at("When zooplankton feed")
        self.play(ReplacementTransform(small, s.body), run_time=1.52)
        self.at("incoming gold band")
        self.play(FadeIn(s.prey), GrowFromPoint(s.incoming, s.incoming_route.get_start()), run_time=1.50)
        self.play(FadeOut(s.prey, target_position=pt(-.85, 0)),
                  FadeIn(scope_tag(size=28, color=TEXT)), run_time=1.25)
        self.at("Cellular respiration")
        self.play(Create(s.heat, lag_ratio=.17), run_time=2.12)
        self.play(FadeIn(labels.heat), s.heat.animate.stretch(1.29, 0), run_time=1.55)
        self.at("Uneaten pieces")
        self.play(GrowFromPoint(s.scrap_arrow, s.scrap_route.get_start()),
                  FadeIn(s.scraps, shift=UP * .35), run_time=.78)
        self.play(FadeIn(labels.scrap), run_time=.34)
        self.at("undigested waste")
        self.play(GrowFromPoint(s.waste_arrow, s.waste_route.get_start()),
                  FadeIn(s.waste, shift=UP * .40), run_time=.95)
        self.play(FadeIn(s.microbes, scale=.68), FadeIn(labels.waste), run_time=.50)
        let_material_sink(self, s, 1.77)
        self.at("Only the tissue branch")
        self.play(FadeIn(s.patch), GrowFromPoint(s.tissue, s.tissue_route.get_start()), run_time=1.40)
        self.play(FadeIn(labels.tissue), s.patch.animate.set_fill(TEAL, opacity=.94), run_time=1.55)
        self.at("That branch is available")
        next_fish = fish(pt(5.18, .13), .91, faces_left=True)
        next_route = path((1.32, .02), (3.99, .08))
        self.play(FadeIn(next_fish, shift=LEFT * .28), run_time=.62)
        self.play(GrowFromPoint(ribbon(next_route, .19), next_route.get_start()), run_time=1.5)
        follow(self, next_route, 1.10, size=.22, leave=False, eater=next_fish)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        before = feeding_step("zooplankton")
        s = feeding_step("menhaden")
        prompt = split_question()
        question = prompt.copy().scale(.80).set_color(TEXT)
        self.add(s.ground, before.body, s.incoming)
        self.at("Now follow the same split")
        self.play(ReplacementTransform(before.body, s.body), run_time=1.67)
        self.play(FadeIn(s.bird, shift=LEFT * .45), run_time=1.00)
        self.at("Which outgoing branch")
        self.play(FadeIn(question), run_time=.67)
        mark_subject(self, s.bird, 1.28, TEAL)
        self.at("Watch all branches form", lead=.8)
        self.play(Create(s.heat, lag_ratio=.15), run_time=.93)
        self.play(GrowFromPoint(s.scrap_arrow, s.scrap_route.get_start()),
                  FadeIn(s.scraps, shift=UP * .70), run_time=.74)
        self.play(GrowFromPoint(s.waste_arrow, s.waste_route.get_start()),
                  FadeIn(s.waste, shift=UP * .68), FadeIn(s.microbes), run_time=.72)
        self.at("Choose before the labels")
        self.play(FadeIn(s.patch), GrowFromPoint(s.tissue, s.tissue_route.get_start()),
                  Transform(question, prompt, rate_func=rush_into), run_time=2.55)
        self.finish()


class S05Pause(Scene):
    def construct(self):
        s = feeding_step("menhaden")
        self.add(s.ground, s.body, s.incoming, s.bird, split_branches(s), split_question())
        self.wait(float(os.environ["KX_DURATION"]))


class S06Reveal(SpokenScene):
    def construct(self):
        s = feeding_step("menhaden")
        labels = split_labels()
        q = split_question()
        self.add(s.ground, s.body, s.incoming, s.bird, split_branches(s), q)
        self.at("The branch stored")
        self.play(FadeOut(q), s.patch.animate.set_fill(TEAL, opacity=.94), run_time=.48)
        self.at("new menhaden tissue")
        self.play(FadeIn(labels.tissue), run_time=.56)
        self.at("can feed the osprey")
        self.play(GrowFromPoint(s.onward, s.onward_route.get_start()), run_time=1.36)
        mark_subject(self, s.bird, .95, TEAL)
        self.at("Heat has dispersed")
        self.play(FadeIn(labels.heat),
                  Transform(s.heat, heat_waves(pt(-.57, .38), 2.48, 2.26, opacity=.86)),
                  run_time=.80)
        self.play(s.heat.animate.shift(UP * .16).stretch(1.16, 0).set_stroke(opacity=.22), run_time=1.85)
        self.at("or undigested material")
        self.play(FadeOut(labels.heat), FadeIn(labels.scrap), FadeIn(labels.waste), run_time=.65)
        self.at("feed decomposers", lead=.80)
        decomp_label = place_label(T("Decomposers", 30, BLUE, weight=BOLD), s.microbes.copy().scale(1.21),
                                   dirs=(RIGHT,), buff=.35)
        let_material_sink(self, s, 2.12,
                          FadeIn(decomp_label, rate_func=squish_rate_func(smooth, 0, .26)))
        self.at("It does not become")
        self.play(FadeOut(labels.scrap), FadeOut(labels.waste), FadeOut(decomp_label),
                  s.scrap_arrow.animate.set_opacity(.25), s.waste_arrow.animate.set_opacity(.25),
                  s.body.animate.set_stroke(opacity=.58), run_time=1.50)
        self.at("The gold band reaching")
        packet = follow(self, s.onward_route, 2.62, size=.26, eater=s.bird)
        self.play(FadeOut(packet, target_position=s.bird.get_center()), run_time=.56)
        self.finish()


MODEL_RATIO = .10
MODEL_MIN, MODEL_MAX = .05, .20
MEASURE_LEFT = -1.74
MEASURE_WIDTH = 7.02


def bar(width, height, center, opacity=1):
    return Rectangle(width=width, height=height, stroke_width=0, fill_color=GOLD,
                     fill_opacity=opacity).move_to(center)


def comparison_output(ratio):
    width = MEASURE_WIDTH * ratio
    return bar(width, .59, pt(MEASURE_LEFT + width / 2, .93))


def matching_lock(label, center):
    box = boxed_label(label, TEXT, size=30, pad=.43, fill_opacity=.055, stroke=1.7)
    box.label.shift(RIGHT * .15)
    at = box.box.get_left() + RIGHT * .30
    shackle = Arc(radius=.075, start_angle=0, angle=PI, color=TEAL, stroke_width=3)
    shackle.move_to(at + UP * .072)
    base = RoundedRectangle(width=.22, height=.17, corner_radius=.027,
                            stroke_width=0, fill_color=TEAL, fill_opacity=1).move_to(at + DOWN * .045)
    return VGroup(box, shackle, base).move_to(center)


def comparison():
    """Matched bars and the practice range for the lesson's transfer model."""
    frame = RoundedRectangle(width=12.12, height=2.44, corner_radius=.22,
                             stroke_color="#547689", stroke_width=2.1,
                             fill_color="#152938", fill_opacity=1).move_to(pt(0, 1.43)).set_z_index(-1)
    full = bar(MEASURE_WIDTH, .70, pt(MEASURE_LEFT + MEASURE_WIDTH / 2, 1.94))
    heading = T("Energy transfer efficiency", 40, TEXT, weight=BOLD).move_to(pt(0, 3.13))
    labels = VGroup(T("One level", 30, TEXT).move_to(pt(-4.12, 1.94)),
                    T("Next level", 30, TEXT).move_to(pt(-4.12, .93)))
    locks = VGroup(*[
        matching_lock(label, pt(x, -.63))
        for x, label in ((-3.88, "Same measure"), (0, "Same area"), (3.88, "Same time"))
    ])
    slider_left, slider_right = -5.33, 1.98
    slider_y = -2.02
    track = Line(pt(slider_left, slider_y), pt(slider_right, slider_y),
                 color=GREY, stroke_width=6)
    endpoints = VGroup(
        T("5%", 29, TEXT).move_to(pt(slider_left, -2.46)),
        T("20%", 29, TEXT).move_to(pt(slider_right, -2.46)),
    )
    model = boxed_label("10% model", GOLD, size=32, pad=.25, fill_opacity=.13).move_to(pt(4.18, -1.99))
    tag = scope_tag("Schematic · example range", size=28, color=TEXT)
    return SimpleNamespace(frame=frame, full=full, heading=heading, labels=labels, locks=locks,
                           track=track, endpoints=endpoints, model=model, tag=tag)


class S07Measure(SpokenScene):
    def construct(self):
        s = feeding_step("menhaden")
        c = comparison()
        self.add(s.ground, s.incoming, s.onward)
        self.at("Ecologists compare levels")
        output = comparison_output(MODEL_RATIO)
        self.play(ReplacementTransform(s.incoming, c.full),
                  ReplacementTransform(s.onward, output), run_time=1.72)
        self.play(FadeIn(c.frame), run_time=.63)
        self.play(FadeIn(c.heading), FadeIn(c.labels), run_time=.62)
        self.at("It is the percentage")
        bracket_left = MEASURE_LEFT + MEASURE_WIDTH * MODEL_RATIO
        guide = Line(pt(bracket_left, 1.56), pt(bracket_left, 1.26), color=GOLD,
                     stroke_width=3.5)
        self.play(Create(guide), run_time=1.1)
        self.play(c.full.animate.set_fill(GOLD, opacity=.55),
                  output.animate.set_fill(GOLD, opacity=.84), run_time=1.6)
        self.at("must match in kind")
        self.play(FadeOut(guide), FadeIn(c.locks[0], scale=.84), run_time=.85)
        self.at("area and time")
        self.play(FadeIn(c.locks[1], scale=.84), run_time=.43)
        self.play(FadeIn(c.locks[2], scale=.84), run_time=.56)
        self.at("A familiar percentage")
        ratio = ValueTracker(MODEL_RATIO)
        thumb = always_redraw(lambda: Dot(c.track.point_from_proportion(
            (ratio.get_value() - MODEL_MIN) / (MODEL_MAX - MODEL_MIN)),
            radius=.19, color=GOLD))
        self.play(Create(c.track), FadeIn(c.endpoints), run_time=1.18)
        self.play(FadeIn(thumb), FadeIn(c.model), FadeIn(c.tag), run_time=1.04)
        self.remove(output)
        live_output = always_redraw(lambda: comparison_output(ratio.get_value()).set_fill(
            GOLD, opacity=.65 + .35 * (ratio.get_value() - MODEL_MIN) / (MODEL_MAX - MODEL_MIN)))
        self.add(live_output)
        self.at("can be higher", lead=.35)
        self.play(ratio.animate.set_value(MODEL_MAX), c.full.animate.set_fill(GOLD, opacity=.82),
                  run_time=.78, rate_func=linear)
        self.at("lower", lead=0)
        self.play(ratio.animate.set_value(MODEL_MIN), c.full.animate.set_fill(GOLD, opacity=.55),
                  run_time=.45, rate_func=linear)
        self.play(ratio.animate.set_value(MODEL_RATIO), c.full.animate.set_fill(GOLD, opacity=1),
                  run_time=.65, rate_func=linear)
        self.finish()


def energy_pyramid():
    """Use the lesson's repeated energy ratio without imposing a minimum display width."""
    levels = ("Producers", "Primary consumers", "Secondary consumers", "Top consumers")
    widths = [11.10 * MODEL_RATIO ** level for level in range(len(levels))]
    heights = [-2.58 + i * 1.42 for i in range(4)]
    bars = VGroup(*[bar(width, .96, pt(0, y)) for width, y in zip(widths, heights)])
    labels = VGroup(T(levels[0], 30, TEXT).move_to(pt(0, -3.36)), *[
        T(level, 30, TEXT).move_to(pt(3.12, y), aligned_edge=LEFT).align_to(pt(1.60, y), LEFT)
        for level, y in zip(levels[1:], heights[1:])
    ])
    guides = VGroup(*[
        Line(pt(width / 2 + .11, y), pt(1.37, y), stroke_width=2.4, stroke_color=GREY,
             stroke_opacity=.72)
        for width, y in zip(widths[1:], heights[1:])
    ])
    cartoons = VGroup(phytoplankton(pt(-4.15, -1.47), .80), zooplankton(pt(-2.50, heights[1]), .70),
                     fish(pt(-2.50, heights[2]), .70), osprey(pt(-2.50, heights[3]), .70))
    model = scope_tag("Model", size=28, color=TEXT).move_to(pt(-5.51, 3.14))
    title = T("Energy pyramid", 40, TEXT, weight=BOLD).move_to(pt(0, 3.14))
    return SimpleNamespace(bars=bars, labels=labels, guides=guides, cartoons=cartoons,
                           heights=heights, model=model, title=title)


class S08Pyramid(SpokenScene):
    def construct(self):
        c = comparison()
        p = energy_pyramid()
        output = comparison_output(MODEL_RATIO)
        slider = Dot(c.track.point_from_proportion(
            (MODEL_RATIO - MODEL_MIN) / (MODEL_MAX - MODEL_MIN)), radius=.19, color=GOLD)
        self.add(habitat(), c.frame, c.full, output, c.heading, c.labels, c.locks,
                 c.track, c.endpoints, c.model, c.tag, slider)
        self.at("Stack those matching")
        self.play(FadeOut(VGroup(c.frame, c.heading, c.labels, c.locks, c.track,
                                c.endpoints, c.model, c.tag, slider)), run_time=.65)
        self.play(ReplacementTransform(c.full, p.bars[0]),
                  ReplacementTransform(output, p.bars[1]), run_time=1.62)
        self.at("producers at the bottom", lead=.10)
        self.play(FadeIn(p.labels[0]), Create(p.guides[0]), FadeIn(p.labels[1]), run_time=.70)
        self.at("The result is an energy")
        for i in (2, 3):
            self.play(GrowFromCenter(p.bars[i]), Create(p.guides[i - 1]),
                      FadeIn(p.labels[i]), run_time=.68)
        self.play(FadeIn(p.title), FadeIn(p.model), run_time=.67)
        self.at("Each bar is narrower")
        for i in (1, 2, 3):
            start = pt(0, p.heights[i - 1] + .48)
            end = pt(0, p.heights[i] - .48)
            bead = Dot(start, radius=.12 - .018 * i, color=GOLD)
            self.play(MoveAlongPath(bead, Line(start, end), rate_func=linear),
                      p.bars[i - 1].animate.set_fill(GOLD, opacity=.46), run_time=1.06)
            self.remove(bead)
        self.at("The shape tracks")
        self.play(LaggedStart(*[FadeIn(animal, scale=.62) for animal in p.cartoons[1:]],
                             lag_ratio=.55), p.bars[0].animate.set_fill(GOLD, opacity=.92),
                  run_time=3.04)
        self.at("Many small producers")
        self.play(FadeIn(p.cartoons[0], scale=.65), run_time=.85)
        self.play(FadeIn(emphasis(p.cartoons[0], GREEN), scale=.78, rate_func=there_and_back),
                  FadeIn(emphasis(p.cartoons[3], TEAL), scale=.78, rate_func=there_and_back),
                  run_time=1.90)
        self.finish()


def food_web_labels():
    return SimpleNamespace(
        phy=T("Phytoplankton", 29, GREEN).move_to(pt(-4.37, -1.51)),
        zoo=T("Zooplankton", 29, TEAL).move_to(pt(-1.49, -1.80)),
        men=T("Menhaden", 29, TEAL).move_to(pt(1.73, -1.47)),
        bird=T("Osprey", 29, TEAL).move_to(pt(4.72, 3.39)),
        bass=T("Striped bass", 29, TEAL).move_to(pt(4.82, -3.05)),
    )


class S09Web(SpokenScene):
    def construct(self):
        w = bay_world()
        r = bay_routes()
        labels = food_web_labels()
        p = energy_pyramid()
        self.add(w.ground, p.bars, p.labels, p.guides, p.title, p.model, p.cartoons)
        self.at("A real food web")
        self.play(FadeOut(VGroup(p.bars, p.labels, p.guides, p.title, p.model)), run_time=.42)
        self.play(*[ReplacementTransform(icon, animal) for icon, animal in zip(
            p.cartoons, (w.phy, w.zoo, w.men, w.bird))], run_time=1.50)
        bands = {name: ribbon(r[name], .34, opacity=.68) for name in (*CHAIN, "short", "bass")}
        self.at("Menhaden eat phytoplankton")
        self.play(GrowFromPoint(bands["short"], r["short"].get_start()),
                  FadeIn(labels.phy), FadeIn(labels.men), run_time=1.52)
        self.play(GrowFromPoint(bands["graze"], r["graze"].get_start()),
                  GrowFromPoint(bands["fish"], r["fish"].get_start()),
                  FadeIn(labels.zoo), run_time=1.48)
        self.at("Striped bass also eat")
        self.play(FadeIn(w.bass, shift=RIGHT * .52), run_time=.82)
        self.play(GrowFromPoint(bands["bass"], r["bass"].get_start()),
                  FadeIn(labels.bass), run_time=1.38)
        self.at("An osprey's trophic level")
        self.play(GrowFromPoint(bands["bird"], r["bird"].get_start()),
                  FadeIn(labels.bird), run_time=.69)
        direct = ("short", "bird")
        self.play(*(bands[k].animate.set_fill(GOLD, opacity=.32) for k in ("graze", "fish", "bass")),
                  run_time=.35)
        for key, eater in zip(direct, (w.men, w.bird)):
            follow(self, r[key], 1.38, size=.27, leave=False, eater=eater)
        self.at("The same accounting")
        self.play(bands["short"].animate.set_fill(GOLD, opacity=.32),
                  *(bands[k].animate.set_fill(GOLD, opacity=1) for k in ("graze", "fish")),
                  run_time=.45)
        for key, eater in zip(CHAIN, (w.zoo, w.men, w.bird)):
            follow(self, r[key], .94, size=.25, leave=False, eater=eater)
        self.at("Follow arrows from")
        self.play(*(b.animate.set_fill(GOLD, opacity=.72) for b in bands.values()), run_time=.53)
        follow(self, r["bass"], 1.21, size=.26, leave=False, eater=w.bass)
        self.finish()


def release(scene, w, start, duration, scale=1):
    """Heat is released upwards while bits of food move toward the floor."""
    waves = heat_waves(start, 1.46 * scale, 1.43 * scale, opacity=.95)
    destination = w.microbes.get_center() + pt(-.15, .10)
    scrap_path = ArcBetweenPoints(start + DOWN * .32, destination, angle=.34)
    scrap = fragment().scale(1.34 * scale).move_to(scrap_path.get_start()).set_z_index(3)
    scene.play(Create(waves, lag_ratio=.18), MoveAlongPath(scrap, scrap_path),
               run_time=duration, rate_func=linear)
    scene.play(FadeOut(scrap, scale=.3), waves.animate.stretch(1.22, 0).set_stroke(opacity=.28),
               run_time=.52)
    return waves


class S10Return(SpokenScene):
    def construct(self):
        w = bay_world()
        r = bay_routes()
        self.add(w.ground, bay_subjects(w),
                 *[ribbon(r[key], width, opacity=.36) for key, width in zip(CHAIN, (.30, .23, .16))])
        self.at("Return to the osprey")
        mark_subject(self, w.bird, 1.61, TEAL)
        self.at("Its food energy began")
        sun_band = ribbon(r["sun"], .60, opacity=.76)
        self.play(GrowFromPoint(sun_band, r["sun"].get_start()), run_time=1.25)
        pulse = follow(self, r["sun"], 1.89, size=.29, eater=w.phy)
        self.play(FadeOut(pulse, target_position=w.phy.get_center()),
                  w.phy.animate.set_fill(GREEN, opacity=.96), run_time=.60)
        self.at("Along the path")
        self.play(FadeIn(w.microbes, scale=.65), run_time=.58)
        origins = (pt(-4.45, -.10), pt(-1.49, -.04), pt(1.70, .18))
        for key, origin, size in zip(CHAIN[:2], origins, (.20, .16)):
            follow(self, r[key], .63, size=size + .06, leave=False)
            release(self, w, origin, 1.30)
        self.at("The energy was transformed")
        release(self, w, origins[-1], 1.87, scale=.93)
        self.play(w.microbes.animate.scale(1.13), run_time=.61)
        self.at("But at each feeding step")
        for key, width, eater in zip(CHAIN, (.38, .30, .22), (w.zoo, w.men, w.bird)):
            self.play(GrowFromPoint(ribbon(r[key], width), r[key].get_start()), run_time=.62)
            follow(self, r[key], .82, size=.18 + width * .32, leave=False, eater=eater)
        mark_subject(self, w.bird, 1.02, TEAL)
        self.finish()


class S11Rule(SpokenScene):
    def construct(self):
        s = feeding_step("menhaden")
        labels = split_labels()
        w = bay_world()
        r = bay_routes()
        other_links = VGroup(*(ribbon(r[key], width, opacity=.62)
                               for key, width in zip(("sun", "graze", "bird"), (.60, .38, .22))))
        feed_link = ribbon(r["fish"], .30)
        other_animals = VGroup(w.sun, w.phy, w.zoo, w.bird)
        self.add(w.ground, other_animals, w.men, other_links, feed_link)
        self.at("That is why energy")
        self.play(FadeOut(other_animals), FadeOut(other_links),
                  ReplacementTransform(w.men, s.body), ReplacementTransform(feed_link, s.incoming),
                  run_time=1.35)
        self.play(FadeIn(s.patch), GrowFromPoint(s.tissue, s.tissue_route.get_start()),
                  Create(s.heat), run_time=1.13)
        self.at("even when the exact")
        self.play(GrowFromPoint(s.scrap_arrow, s.scrap_route.get_start()),
                  GrowFromPoint(s.waste_arrow, s.waste_route.get_start()),
                  FadeIn(s.scraps), FadeIn(s.waste), FadeIn(s.microbes), run_time=.97)
        self.play(Transform(s.heat, heat_waves(pt(-.57, .37), 2.45, 2.43, opacity=.80)),
                  run_time=.67)
        let_material_sink(self, s, 1.63)
        self.at("Use the rule before")
        self.play(FadeOut(VGroup(s.heat, s.scrap_arrow, s.waste_arrow, s.scraps, s.waste,
                                s.microbes, s.incoming)), run_time=1.32)
        self.play(FadeIn(labels.tissue), run_time=.62)
        self.at("At each step")
        self.play(FadeOut(s.body), FadeOut(s.patch), run_time=.87)
        self.at("only part becomes tissue")
        self.play(s.tissue.animate.move_to(pt(0, .07)).scale(1.62),
                  labels.tissue.animate.move_to(pt(0, -.77)), run_time=1.65)
        self.finish()


class S12End(EndCard):
    LINE = "At each step, only part becomes tissue the next level can eat."
