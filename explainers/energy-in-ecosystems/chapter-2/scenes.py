"""Energy Flows, Matter Returns · Chesapeake Bay, Chapter 2.

COLOR MAP (shared with Chapter 1)
GOLD energy · GREEN carbon and producer tissue · TEAL consumers
BLUE decomposers · RED heat · GREY supporting structure
"""
from types import SimpleNamespace

from bp_parts import *
from bp_style import EndCard


def pt(x, y):
    return np.array([x, y, 0.0])


def route(a, b, color=GOLD, width=9):
    return Arrow(a, b, buff=0, color=color, stroke_width=width, tip_length=0.23,
                 max_stroke_width_to_length_ratio=14)


def band(a, b, thickness, color=GOLD, opacity=.82):
    direction = normalize(b - a)
    normal = rotate_vector(direction, PI / 2)
    head = b - direction * .33
    half = normal * thickness / 2
    return Polygon(a + half, head + half, head + half * 1.48, b,
                   head - half * 1.48, head - half, a - half,
                   color=color, stroke_width=0, fill_opacity=opacity)


def bend(a, b, angle, color, width=17):
    return ArcBetweenPoints(a, b, angle=angle, color=color, stroke_width=width)


def bead(color, pos, radius=0.2):
    return Dot(pos, radius=radius, color=color)


def fish(center, scale=1.0):
    s = scale
    body = Ellipse(width=2.05 * s, height=0.82 * s, color=TEAL,
                   fill_opacity=0.26, stroke_width=4)
    tail = Polygon(pt(-s, 0), pt(-1.65 * s, .55 * s), pt(-1.65 * s, -.55 * s),
                   color=TEAL, fill_opacity=0.23, stroke_width=4)
    fin = Line(pt(.12 * s, -.02 * s), pt(-.28 * s, -.30 * s), color=TEAL, stroke_width=4)
    eye = Dot(pt(.62 * s, .12 * s), radius=.065 * s, color=TEXT)
    return VGroup(tail, body, fin, eye).move_to(center)


def producers(center):
    offsets = [(-.55, .16), (-.22, -.20), (.08, .20), (.42, -.13), (.61, .22),
               (-.48, -.34), (.22, -.38)]
    return VGroup(*(Circle(radius=.13, color=GREEN, fill_opacity=.50, stroke_width=3)
                    .move_to(center + pt(x, y)) for x, y in offsets))


def zooplankton(center):
    shell = Ellipse(width=1.15, height=.72, color=TEAL, fill_opacity=.28, stroke_width=4)
    legs = VGroup(*(Line(pt(x, -.22), pt(x + .12, -.58), color=TEAL, stroke_width=3.5)
                    for x in (-.35, -.1, .15, .4)))
    return VGroup(shell, legs).move_to(center)


def osprey(center):
    wings = VMobject(color=TEAL, stroke_width=6)
    wings.set_points_smoothly(list(map(lambda xy: pt(*xy),
                                      [(-1.2, -.2), (-.52, .28), (0, 0), (.52, .28), (1.2, -.2)])))
    body = Ellipse(width=.38, height=.9, color=TEAL, fill_opacity=.25)
    head = Circle(radius=.18, color=TEXT, fill_opacity=.22, stroke_width=3).shift(UP * .47)
    return VGroup(wings, body, head).move_to(center)


def decomposers(center, scale=1):
    return VGroup(*(Dot(center + pt((i % 4 - 1.5) * .29 * scale, (i // 4 - .5) * .26 * scale),
                         radius=.092 * scale, color=BLUE) for i in range(8)))


def bay():
    """Chapter 1 silhouettes and landmarks against its sky, magnified water and bed colors."""
    sky = Rectangle(width=13.4, height=2.2, stroke_width=0, fill_color="#18212E",
                    fill_opacity=1).move_to(pt(0, 2.65))
    water = Rectangle(width=13.4, height=4.42, stroke_width=0, fill_color="#20384A",
                      fill_opacity=1).move_to(pt(0, -.66))
    bed = Polygon(pt(-6.7, -2.64), pt(6.7, -2.42), pt(6.7, -3.75), pt(-6.7, -3.75),
                  stroke_width=0, fill_color="#29343B", fill_opacity=1)
    surface = Line(pt(-6.7, 1.55), pt(6.7, 1.55), stroke_color=BLUE,
                   stroke_width=3, stroke_opacity=.50)
    ripples = VGroup(*(Line(pt(-6.4 + 2.22 * i, 1.41 - .08 * (i % 2)),
                            pt(-5.12 + 2.22 * i, 1.41 - .08 * (i % 2)),
                            color=BLUE, stroke_width=2, stroke_opacity=.34) for i in range(6)))
    habitat = VGroup(sky, water, bed, surface, ripples)
    sun = VGroup(Circle(radius=.5, color=GOLD, fill_opacity=.32, stroke_width=5),
                 *(Line(RIGHT * .62, RIGHT * .88, color=GOLD, stroke_width=3).rotate(a, about_point=ORIGIN)
                   for a in np.linspace(0, TAU, 8, endpoint=False))).move_to(pt(-5.4, 2.75))
    return SimpleNamespace(habitat=habitat, sun=sun, phy=producers(pt(-4.15, -.52)),
                           zoo=zooplankton(pt(-1.45, -.43)), men=fish(pt(1.55, -.24), .92))


def loop_shape(center, radius, width):
    return Arc(radius=radius, arc_center=center, start_angle=.12, angle=TAU - .34,
               color=GREEN, stroke_width=width)


def heading_loop(center, radius, width, tip_size):
    ring = loop_shape(center, radius, width)
    tangent = ring.get_end() - ring.point_from_proportion(.96)
    tip = ArrowTriangleFilledTip(length=tip_size, width=tip_size)
    tip.rotate(angle_of_vector(tangent) - PI)
    tip.shift(ring.get_end() - tip.tip_point)
    tip.set_color(GREEN)
    return VGroup(ring, tip)


def trackers():
    energy = route(pt(-3.85, 3.15), pt(-2.1, 3.15), width=6)
    carbon = heading_loop(pt(-1.33, 3.15), .29, 5, .16)
    return VGroup(energy, carbon)


def wavefront(origin, direction=0, strength=1.0):
    """Open heat fronts. Their changing size and opacity show dispersion."""
    arcs = VGroup(*(Arc(radius=(.66 + i * .42) * strength, arc_center=origin,
                        start_angle=direction - .86, angle=1.72, color=RED,
                        stroke_width=27 - 5 * i, stroke_opacity=.93 - .15 * i)
                    for i in range(3)))
    return arcs


def spread(waves, origin, scale, opacity):
    return waves.animate.scale(scale, about_point=origin).set_stroke(opacity=opacity)


def question_marker(color, center):
    disk = Circle(radius=.53, color=color, stroke_width=4,
                  fill_color=BG, fill_opacity=1).move_to(center)
    mark = T("?", 64, color, weight=BOLD).move_to(disk)
    return VGroup(disk, mark)


def patch(center, color=TEAL, width=.64):
    return Ellipse(width=width, height=width * .5, color=color, stroke_width=3,
                   fill_opacity=.74).move_to(center)


def predict_card():
    card = question_card("Can both return to phytoplankton?", y=2.12, color=TEXT,
                         size=42, max_w=9.2).shift(RIGHT * 1.05)
    backing = RoundedRectangle(width=card.width + .58, height=card.height + .34,
                               corner_radius=.14, color=TEXT, stroke_width=2.5,
                               fill_color=BG, fill_opacity=1).move_to(card)
    card.add_to_back(backing)
    return card


def return_world():
    """The exact prediction frame also opens the pause and answer."""
    w = bay()
    carcass = fish(pt(1.55, -1.95), .92).rotate(-.12)
    dec = decomposers(pt(1.50, -2.76), 1.44)
    carbon = bead(GREEN, pt(1.22, -1.98), .17)
    energy = bead(GOLD, pt(1.82, -1.98), .17)
    green_route = bend(pt(.91, -1.98), pt(-3.37, -1.61), -.43, GREEN, 34)
    gold_route = bend(pt(2.12, -1.83), pt(-2.58, .40), .68, GOLD, 34)
    green_dots = DashedVMobject(green_route, num_dashes=14)
    gold_dots = DashedVMobject(gold_route, num_dashes=17)
    q_c = question_marker(GREEN, pt(-4.21, -1.72))
    q_e = question_marker(GOLD, pt(-3.42, .48))
    return SimpleNamespace(w=w, carcass=carcass, dec=dec, carbon=carbon, energy=energy,
                           green=green_dots, gold=gold_dots, q_c=q_c, q_e=q_e,
                           card=predict_card(), reminders=trackers())


def compare_map():
    """The same loop and forward path used for comparison, scope and the closing rule."""
    center = pt(-3.53, -.22)
    cycle = heading_loop(center, 1.64, 24, .38)
    flow = band(pt(.10, -.22), pt(5.03, -.22), .39, opacity=.66)
    heat_origin = pt(4.35, -.22)
    heat = wavefront(heat_origin, strength=1.12)
    return SimpleNamespace(cycle=cycle, flow=flow, heat=heat, heat_origin=heat_origin,
                           start=pt(.10, -.22))


def budget_pictures():
    """Matching frame sizes encode the shared comparison, with no implied measured values."""
    panels = TwoPanel("Feeding level 1", "Feeding level 2", colors=(TEAL, TEAL),
                      top=2.54, bottom=-2.36, gap=.74, width=12.3, size=33)
    blocks = VGroup(*(RoundedRectangle(width=4.25, height=1.57, corner_radius=.16,
                                       color=GOLD, stroke_width=3, fill_opacity=.34) for _ in range(2)))
    for bar, side in zip(blocks, ("left", "right")):
        panels.put(bar, side).shift(DOWN * .45)
    return panels, blocks


def measure_rulers(name, color, bars):
    rulers = VGroup()
    for bar in bars:
        rect = RoundedRectangle(width=4.60, height=2.28, corner_radius=.15, color=color,
                                stroke_width=5).move_to(bar.get_center() + UP * .16)
        ticks = VGroup(*(Line(rect.get_bottom() + pt(x, 0), rect.get_bottom() + pt(x, .16),
                               color=color, stroke_width=3) for x in np.linspace(-1.8, 1.8, 9)))
        label = T(name, 31, color, weight=BOLD).next_to(rect, UP, buff=.14)
        rulers.add(VGroup(rect, ticks, label))
    return rulers


class S00Hook(SpokenScene):
    def construct(self):
        w = bay()
        self.add(w.habitat, w.phy, w.men)
        self.at("The energy pyramid")
        levels = VGroup(*(Rectangle(width=width, height=.43, color=GOLD, stroke_width=3,
                                    fill_opacity=opacity).move_to(pt(-.65, y))
                          for width, y, opacity in [(3.66, -2.14, .37), (2.77, -1.68, .25),
                                                    (1.87, -1.22, .18)]))
        tissue = T("tissue branch", 31, GOLD).move_to(pt(-.65, -2.85))
        self.play(LaggedStart(*(GrowFromCenter(level) for level in levels), lag_ratio=.36),
                  run_time=1.7)
        self.at("only the tissue")
        self.play(FadeIn(tissue), levels[2].animate.set_fill(GOLD, .5), run_time=1.15)
        self.at("What happens")
        split_at = pt(2.78, -.03)
        gold_exit = bend(split_at, pt(4.93, .72), .38, GOLD, 24)
        green_exit = bend(split_at, pt(4.86, -1.52), -.46, GREEN, 24)
        question_gold = T("?", 82, GOLD, weight=BOLD).move_to(pt(5.83, .71))
        question_green = T("?", 82, GREEN, weight=BOLD).move_to(pt(5.58, -1.80))
        self.play(FadeOut(levels), FadeOut(tissue), run_time=.55)
        self.play(Create(gold_exit), run_time=1.55)
        self.play(FadeIn(question_gold), run_time=.65)
        self.at("Return to the same")
        first = Line(pt(-3.70, -.05), pt(2.70, -.02))
        second = Line(pt(-3.78, -.87), pt(2.64, -.66))
        gold_track = band(first.get_start(), first.get_end(), .20, opacity=.44)
        green_track = band(second.get_start(), second.get_end(), .20, GREEN, .44)
        self.play(GrowFromEdge(gold_track, LEFT), GrowFromEdge(green_track, LEFT),
                  Rotate(w.men[2], angle=.32, about_point=w.men[2].get_start()),
                  run_time=2.30)
        self.at("Gold energy and")
        gold = bead(GOLD, first.get_start(), .39)
        carbon = bead(GREEN, second.get_start(), .34)
        self.play(MoveAlongPath(gold, first), MoveAlongPath(carbon, second),
                  run_time=2.55, rate_func=linear)
        self.at("then separate")
        green_travel = bend(carbon.get_center(), green_exit.get_end(), -.40, GREEN)
        self.play(Create(green_exit), MoveAlongPath(gold, gold_exit),
                  FadeOut(gold_track), FadeOut(green_track), MoveAlongPath(carbon, green_travel), run_time=1.15)
        self.play(FadeIn(question_green), run_time=.37)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Energy in Ecosystems"
    TITLE = "Energy Flows, Matter Returns"

    def construct(self):
        w = bay()
        self.add(w.habitat, w.phy, w.men)
        title = fit_text(self.TITLE, max_w=11.8, size=55, min_size=44,
                         font=TITLE_FONT).move_to(pt(0, 2.39))
        lesson = T(self.LESSON, 28, TEXT).move_to(pt(0, 3.23))
        rule = Line(pt(-1.35, 1.91), pt(1.35, 1.91), color=GOLD, stroke_width=5)
        reminders = trackers()
        self.play(FadeIn(title), FadeIn(lesson), GrowFromCenter(rule), run_time=.32)
        self.wait(.81)
        self.play(FadeOut(title), FadeOut(lesson), run_time=.27)
        self.play(ReplacementTransform(rule, reminders), run_time=.47)


class S02Forms(SpokenScene):
    def construct(self):
        w = bay()
        tr = trackers()
        self.add(w.habitat, w.sun, w.phy, w.zoo, w.men, tr)
        light_start, light_end = pt(-5.26, 1.73), pt(-4.43, -.39)
        sunlight = band(light_start, light_end, .49, opacity=.53)
        packet = bead(GOLD, light_start, .40)
        self.at("Sunlight enters")
        self.play(GrowFromEdge(sunlight, UP), run_time=.74)
        self.play(MoveAlongPath(packet, Line(light_start, light_end)),
                  run_time=1.80, rate_func=linear)
        light_label = T("radiant energy", 32, GOLD).move_to(pt(-2.81, .84))
        self.play(FadeIn(light_label), w.phy.animate.set_fill(GREEN, .80), run_time=.85)
        self.at("Phytoplankton change")
        food = band(pt(-3.45, -.47), pt(-2.05, -.47), .45)
        self.play(FadeOut(light_label), FadeOut(sunlight), run_time=.43)
        self.play(ReplacementTransform(packet, food), run_time=1.55)
        chemical = T("chemical energy in food", 31, GOLD).move_to(pt(-3.05, .72))
        self.play(FadeIn(chemical), run_time=.60)
        food_next = band(pt(-.81, -.43), pt(.36, -.35), .43)
        self.play(GrowFromEdge(food_next, LEFT), run_time=1.18)
        self.at("Consumers change food")
        self.play(FadeOut(chemical), run_time=.46)
        self.at("into movement")
        self.play(Rotate(w.zoo[1], angle=.36, about_point=w.zoo[0].get_center()),
                  Rotate(w.men[2], angle=.66, about_point=w.men[2].get_start()),
                  w.men[1].animate.set_fill(TEAL, .64), run_time=.90)
        self.at("new tissue")
        new_tissue = VGroup(patch(pt(-1.45, -.28), width=.62), patch(pt(1.55, -.23), width=1.18))
        self.play(GrowFromCenter(new_tissue[0]), GrowFromCenter(new_tissue[1]), run_time=.82)
        self.at("red heat")
        h1, h2 = pt(-1.21, .04), pt(2.22, .01)
        zoo_heat, fish_heat = wavefront(h1, 1.34, .40), wavefront(h2, .95, .51)
        self.play(Create(zoo_heat), Create(fish_heat), run_time=.60)
        self.play(spread(zoo_heat, h1, 1.51, .48), spread(fish_heat, h2, 1.63, .66), run_time=1.25)
        self.at("Energy is never")
        self.play(spread(zoo_heat, h1, 1.24, .39), spread(fish_heat, h2, 1.35, .58),
                  FadeOut(food), FadeOut(food_next), run_time=2.28)
        self.at("It changes form")
        direct = Line(tr[0].get_start(), tr[0].get_end())
        corner = bead(GOLD, direct.get_start(), .13)
        self.play(MoveAlongPath(corner, direct),
                  spread(fish_heat, h2, 1.23, .38), FadeOut(zoo_heat),
                  run_time=1.55, rate_func=linear)
        self.play(FadeOut(corner), run_time=.45)
        self.finish()


class S03Heat(SpokenScene):
    def construct(self):
        w = bay()
        tr = trackers()
        origin = pt(2.22, .01)
        heat = wavefront(origin, .95, .51).scale(1.63 * 1.35 * 1.23, about_point=origin)
        heat.set_stroke(opacity=.38)
        self.add(w.habitat, w.sun, w.phy, w.men, tr, heat)
        self.at("Heat spreads through")
        above = wavefront(origin, 1.16, .52)
        below = wavefront(origin, -.38, .64)
        self.play(FadeOut(heat), Create(above), Create(below), run_time=.62)
        self.play(spread(above, origin, 2.15, .53), spread(below, origin, 2.15, .48),
                  run_time=2.22, rate_func=linear)
        self.at("No living thing")
        new_origin = pt(.92, .20)
        missed = bend(pt(1.42, .37), pt(-1.72, .23), -.64, RED, 26)
        self.play(Create(missed), spread(above, origin, 1.20, .25),
                  spread(below, origin, 1.15, .25), run_time=2.21, rate_func=linear)
        label = T("dispersed heat", 34, RED).move_to(pt(3.50, -2.98))
        escape = wavefront(new_origin, 1.19, .52)
        self.play(ReplacementTransform(missed, escape), FadeIn(label), run_time=.80)
        self.play(spread(escape, new_origin, 1.48, .38), run_time=1.20)
        self.at("The gold path moves")
        outward = Line(pt(1.62, -.25), pt(2.48, -.05))
        one = bead(GOLD, outward.get_start(), .40)
        self.play(MoveAlongPath(one, outward), run_time=1.55)
        more = wavefront(origin, .35, .66)
        self.play(ReplacementTransform(one, more), FadeOut(above), FadeOut(below), FadeOut(escape),
                  run_time=1.0)
        self.play(spread(more, origin, 1.80, .37), run_time=1.94, rate_func=linear)
        self.at("Nearly every ecosystem")
        beam_start, beam_end = pt(-5.25, 1.83), pt(-4.25, -.39)
        beam = band(beam_start, beam_end, .72, opacity=.32)
        self.play(FadeOut(label), FadeOut(more), GrowFromEdge(beam, UP), run_time=1.35)
        self.at("continuing energy supply")
        supply = T("new energy supply", 34, GOLD).move_to(pt(-2.12, .77))
        self.play(FadeIn(supply), beam.animate.set_fill(GOLD, .60), run_time=1.55)
        self.at("In the bay")
        fresh = bead(GOLD, beam_start, .53)
        self.play(MoveAlongPath(fresh, Line(beam_start, beam_end)),
                  beam.animate.set_fill(GOLD, .27), run_time=1.62, rate_func=linear)
        self.play(w.phy.animate.set_fill(GREEN, .85), FadeOut(fresh), run_time=.65)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        p = return_world()
        w = p.w
        self.add(w.habitat, w.phy, w.men, p.reminders)
        self.at("A menhaden dies")
        self.play(ReplacementTransform(w.men, p.carcass), run_time=1.4)
        self.at("blue decomposers")
        self.play(LaggedStart(*(FadeIn(d, shift=DOWN * .27) for d in p.dec), lag_ratio=.15),
                  run_time=2.25)
        self.at("Can they return")
        self.play(FadeIn(p.card), run_time=.83)
        self.at("its carbon and")
        p.green.set_stroke(width=17)
        p.gold.set_stroke(width=17)
        self.play(FadeIn(p.carbon), run_time=.48)
        self.play(Create(p.green), run_time=1.07)
        self.at("usable food energy")
        self.play(FadeIn(p.energy), FadeIn(p.q_c), run_time=.64)
        self.play(Create(p.gold), run_time=1.73)
        self.at("Hold both paths")
        self.play(FadeIn(p.q_e, scale=.5), run_time=1.73)
        self.play(p.green.animate.set_stroke(width=34), p.gold.animate.set_stroke(width=34),
                  run_time=.93, rate_func=linear)
        self.finish()


class S05Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        p = return_world()
        self.add(p.w.habitat, p.w.phy, p.carcass, p.dec, p.carbon, p.energy,
                 p.green, p.gold, p.q_c, p.q_e, p.card, p.reminders)
        self.wait(4.5)


class S06Reveal(SpokenScene):
    def construct(self):
        p = return_world()
        w = p.w
        self.add(w.habitat, w.phy, p.carcass, p.dec, p.carbon, p.energy,
                 p.green, p.gold, p.reminders)
        self.at("Decomposers release")
        self.play(FadeOut(p.green), run_time=.53)
        released = bend(p.carbon.get_center(), pt(-1.23, -1.03), -.46, GREEN, 27)
        released_carbon = bead(GREEN, p.carbon.get_center(), .40)
        self.play(ReplacementTransform(p.carbon, released_carbon), run_time=.44)
        self.play(MoveAlongPath(released_carbon, released), Create(released), run_time=2.1)
        self.at("as carbon dioxide")
        co2 = boxed_label("carbon dioxide", GREEN, size=35, pad=.24,
                          fill_opacity=.35).move_to(pt(-2.62, -2.20))
        self.play(FadeIn(co2), released_carbon.animate.scale(1.49), run_time=.84)
        self.at("Phytoplankton can take")
        return_path = bend(released_carbon.get_center(), pt(-3.94, -.56), .32, GREEN, 29)
        self.play(FadeOut(co2, run_time=.41), Create(return_path, run_time=2.40, rate_func=linear),
                  MoveAlongPath(released_carbon, return_path, run_time=2.40, rate_func=linear))
        self.play(w.phy.animate.set_fill(GREEN, .78), FadeOut(released_carbon), run_time=.65)
        self.at("The green path closes")
        downstream = CurvedArrow(pt(-3.42, -.27), pt(1.60, -1.52), angle=-.79,
                                 color=GREEN, stroke_width=35, tip_length=.31)
        recycling = bead(GREEN, downstream.get_start(), .44)
        self.play(Create(downstream), MoveAlongPath(recycling, downstream),
                  run_time=2.78, rate_func=linear)
        self.at("Energy does not")
        pieces = VGroup(*(d for d in reversed(p.gold.submobjects)))
        stop = T("Energy does not return", 35, GOLD, weight=BOLD).move_to(pt(2.65, 2.43))
        self.play(LaggedStart(*(FadeOut(d) for d in pieces), lag_ratio=.13),
                  FadeIn(stop), run_time=1.58)
        self.at("Decomposers also respire")
        retained = bead(GOLD, p.energy.get_center(), .13)
        self.add(retained)
        self.play(retained.animate.move_to(pt(1.50, -2.73)), FadeOut(p.carcass),
                  FadeOut(recycling), FadeOut(stop), run_time=.94)
        growth = patch(pt(1.53, -2.60), BLUE, 2.13)
        growth_label = T("decomposer growth", 32, BLUE).move_to(pt(1.52, -3.32))
        self.play(ReplacementTransform(retained, growth), run_time=.8)
        self.at("chemical energy becomes")
        origin = pt(2.38, -2.31)
        packet_path = Line(p.energy.get_center(), origin)
        heat = wavefront(origin, .64, .49)
        self.play(MoveAlongPath(p.energy, packet_path), FadeIn(growth_label), run_time=.96)
        self.play(ReplacementTransform(p.energy, heat), run_time=.65)
        self.at("and leaves")
        self.play(spread(heat, origin, 2.35, .29), run_time=2.26, rate_func=linear)
        self.finish()


class S07Compare(SpokenScene):
    def construct(self):
        w = bay()
        m = compare_map()
        self.add(w.habitat, trackers())
        schematic = scope_tag("schematic", 28, TEXT)
        self.at("Compare the maps")
        m.cycle[0].set_stroke(opacity=.45)
        self.play(Create(m.cycle[0]), GrowFromEdge(m.flow, LEFT), run_time=1.49)
        self.play(FadeIn(m.cycle[1]), Create(m.heat), FadeIn(schematic), run_time=.89)
        self.at("Carbon atoms pass")
        carbon = bead(GREEN, m.cycle[0].get_start(), .44)
        legs = (
            (0, .28, "organisms", pt(-3.53, -.18), 1.64),
            (.28, .59, "air", pt(-3.53, -.18), 1.29),
            (.59, 1, "water", pt(-3.53, -.18), 1.88),
        )
        previous = None
        illuminated = VGroup()
        for start, end, word, location, seconds in legs:
            label = T(word, 34, GREEN).move_to(location)
            path = m.cycle[0].copy().pointwise_become_partial(m.cycle[0], start, end)
            lit = path.copy().set_stroke(width=38, opacity=1)
            label_in = FadeIn(label, run_time=.42) if previous is None else swap(previous, label, run_time=.55)
            self.play(MoveAlongPath(carbon, path, run_time=seconds, rate_func=linear),
                      Create(lit, run_time=seconds, rate_func=linear), label_in)
            illuminated.add(lit)
            previous = label
        self.at("Some may be buried")
        buried = T("buried", 30, GREEN).move_to(pt(-3.45, -3.26))
        away = T("carried away", 30, GREEN).move_to(pt(-2.65, 2.18))
        bottom = bend(pt(-3.8, -1.83), pt(-3.74, -2.52), -.32, GREEN, 15)
        upper = bend(pt(-3.75, 1.40), pt(-4.65, 1.99), .60, GREEN, 15)
        loss_a = bead(GREEN, bottom.get_start(), .22)
        loss_b = bead(GREEN, upper.get_start(), .22)
        self.play(FadeOut(previous), run_time=.29)
        self.play(Create(bottom), MoveAlongPath(loss_a, bottom), FadeIn(buried), run_time=.90)
        self.play(Create(upper), MoveAlongPath(loss_b, upper), FadeIn(away), run_time=1.14)
        self.at("Energy enters")
        initial = bead(GOLD, m.start, .44)
        travel = Line(m.start, m.heat_origin)
        self.play(FadeOut(buried), FadeOut(away), FadeOut(loss_a), FadeOut(loss_b),
                  FadeOut(bottom), FadeOut(upper), illuminated.animate.set_stroke(width=24),
                  MoveAlongPath(initial, travel), run_time=2.05, rate_func=linear)
        outgoing = wavefront(m.heat_origin, .29, .59)
        self.play(ReplacementTransform(initial, outgoing), run_time=.59)
        self.play(spread(outgoing, m.heat_origin, 1.85, .32), run_time=2.01)
        self.at("Matter mostly cycles")
        self.play(FadeOut(outgoing), MoveAlongPath(carbon, m.cycle[0]),
                  run_time=2.1, rate_func=linear)
        self.at("Energy moves forward")
        fresh = bead(GOLD, m.start, .44)
        self.play(MoveAlongPath(fresh, travel), run_time=1.62, rate_func=linear)
        end = wavefront(m.heat_origin, -.20, .61)
        self.play(ReplacementTransform(fresh, end), run_time=.67)
        self.play(spread(end, m.heat_origin, 1.87, .28), run_time=.81)
        self.finish()


class S08Exception(SpokenScene):
    def construct(self):
        w = bay()
        m = compare_map()
        tr = trackers()
        entrance = pt(-3.53, -.22)
        source = chip("sunlight", GOLD, size=39).move_to(entrance)
        vent = boxed_label("chemical energy\nat a deep-sea vent", GOLD, size=35,
                           pad=.28, fill_opacity=.20).move_to(entrance)
        connector = route(pt(-1.15, -.22), pt(-.10, -.22), width=12)
        self.add(w.habitat, m.flow, m.heat, tr)
        self.at("Not every ecosystem")
        miniature_sun = w.sun.copy().move_to(entrance)
        self.play(FadeIn(miniature_sun), run_time=.67)
        self.play(ReplacementTransform(miniature_sun, source), run_time=.76)
        self.play(GrowArrow(connector), run_time=.81)
        self.at("Some deep sea vent")
        self.play(swap(source, vent, run_time=1.15))
        drive = Line(pt(-.54, -.22), pt(2.45, -.22))
        pulse_in = bead(GOLD, drive.get_start(), .62)
        self.play(MoveAlongPath(pulse_in, drive),
                  m.flow.animate.set_fill(GOLD, .92), run_time=2.5, rate_func=linear)
        self.at("That changes the entrance")
        exhaust = Line(pulse_in.get_center(), m.heat_origin)
        self.play(MoveAlongPath(pulse_in, exhaust), run_time=1.79, rate_func=linear)
        self.at("still disperses as")
        outward = wavefront(m.heat_origin, .30, .70)
        self.play(ReplacementTransform(pulse_in, outward), FadeOut(m.heat), run_time=.68)
        self.play(spread(outward, m.heat_origin, 2.08, .46), run_time=1.48)
        self.at("The bay picture")
        sunlight = chip("sunlight", GOLD, size=39).move_to(entrance)
        self.play(swap(vent, sunlight, run_time=.88), FadeOut(outward), FadeIn(m.heat))
        self.play(FadeIn(scope_tag("sunlit ecosystem", 30, TEXT)), run_time=.7)
        bay_packet = bead(GOLD, drive.get_start(), .45)
        self.play(MoveAlongPath(bay_packet, Line(drive.get_start(), m.heat_origin)),
                  run_time=2.25, rate_func=linear)
        self.play(FadeOut(bay_packet), run_time=.50)
        self.finish()


class S09Budgets(SpokenScene):
    def construct(self):
        w = bay()
        panels, bars = budget_pictures()
        self.add(w.habitat, trackers())
        self.at("Ecologists test the")
        self.play(LaggedStart(*(GrowFromCenter(bar) for bar in bars), lag_ratio=.32),
                  run_time=1.68)
        self.play(Create(panels.left_frame), Create(panels.right_frame), run_time=1.08)
        self.play(FadeIn(panels.left_head), FadeIn(panels.right_head), run_time=.82)
        self.at("They compare neighboring")
        rulers = measure_rulers("matching measurements", TEXT, bars)
        self.play(FadeIn(rulers[0], shift=RIGHT * .36), run_time=.8)
        self.play(FadeIn(rulers[1], shift=LEFT * .36), run_time=.8)
        self.at("matching measurements over")
        self.play(rulers[0].animate.shift(RIGHT * .20), rulers[1].animate.shift(LEFT * .20),
                  run_time=.63)
        self.play(rulers[0].animate.shift(LEFT * .20), rulers[1].animate.shift(RIGHT * .20),
                  bars.animate.set_fill(GOLD, .63), run_time=.70)
        self.at("the same area")
        common = caption("Same area and time", 34, TEXT, y=-3.08).set_x(0)
        self.play(FadeIn(common), run_time=.70)
        self.at("Intake")
        intake = measure_rulers("intake", GOLD, bars)
        self.play(swap(rulers, intake, run_time=.58))
        self.at("new tissue production")
        tissue = measure_rulers("new tissue per year", GREEN, bars)
        self.play(swap(intake, tissue, run_time=.91), bars.animate.set_fill(GOLD, .32))
        self.at("standing biomass")
        biomass = measure_rulers("biomass now", BLUE, bars)
        self.play(swap(tissue, biomass, run_time=.80))
        self.play(biomass[0].animate.shift(DOWN * .23), biomass[1].animate.shift(DOWN * .23),
                  run_time=.97)
        self.at("Mixing them makes")
        mismatch = measure_rulers("intake", GOLD, bars)[0]
        self.play(swap(biomass[0], mismatch, run_time=.77), FadeOut(common))
        self.play(mismatch.animate.shift(LEFT * .18), biomass[1].animate.shift(RIGHT * .18),
                  run_time=.70)
        self.play(FadeIn(caption("Do not divide", 36, RED, y=-3.08).set_x(0)), run_time=.65)
        self.finish()


def partition(value):
    """Schematic branch widths share one slider. They represent no measured transfer percentages; the share that goes on
    into tissue is always a small part of the .61-wide band that came in (about 6% to 20% over the slider's run)."""
    junction = pt(1.22, .05)
    tissue = band(junction, pt(5.58, .05), .03 + .13 * value)
    waste = band(junction + pt(.04, -.28), pt(3.59, -2.48), .16 + .22 * (1 - value), opacity=.6)      # gold: undigested food still holds energy, for the decomposers
    heat = wavefront(junction + pt(.17, .19), .59, .77 + .62 * (1 - value))
    return VGroup(tissue, waste, heat)


class S10Variation(SpokenScene):
    def construct(self):
        w = bay()
        tr = trackers()
        _, bars = budget_pictures()
        self.add(w.habitat, tr, bars)
        self.at("Transfer percentages vary")
        incoming = band(pt(-4.90, .05), pt(1.12, .05), .61, opacity=.62)
        fish_mark = fish(pt(-1.80, .04), 1.23)
        self.play(FadeOut(bars), GrowFromEdge(incoming, LEFT), run_time=1.10)
        self.play(FadeIn(fish_mark), run_time=.44)
        value = ValueTracker(.32)
        branches = always_redraw(lambda: partition(value.get_value()))
        slider = Line(pt(-3.95, 2.06), pt(3.38, 2.06), color=GREY, stroke_width=8)
        knob = always_redraw(lambda: bead(TEXT, slider.point_from_proportion(value.get_value()), .20))
        lab = T("conditions", 31, TEXT).move_to(pt(.14, 2.64))
        self.play(Create(slider), run_time=.60)
        self.add(knob, branches)
        self.play(FadeIn(lab), value.animate.set_value(.61), run_time=2.6)
        self.at("Temperature")
        temperature = T("temperature", 30, TEXT).move_to(pt(-2.86, -1.08))
        eaten = T("what gets eaten", 30, TEXT).move_to(pt(-2.86, -1.08))
        digestion = T("digestion", 30, TEXT).move_to(pt(-2.86, -1.08))
        respiration = T("respiration", 30, TEXT).move_to(pt(-2.86, -1.08))
        self.play(FadeIn(temperature), value.animate.set_value(.43), run_time=.30)
        self.at("what gets eaten")
        self.play(swap(temperature, eaten, run_time=.70), value.animate.set_value(.55))
        self.at("digestion and")
        self.play(swap(eaten, digestion, run_time=.70), value.animate.set_value(.39))
        self.at("respiration can")
        self.play(swap(digestion, respiration, run_time=.79), value.animate.set_value(.51))
        self.at("share reaching new tissue")
        self.play(value.animate.set_value(.69), run_time=1.59)
        self.play(FadeOut(respiration), run_time=.40)
        self.at("That variation")
        bound = decomposers(pt(3.64, -2.76), 1.37)
        self.play(FadeIn(bound), run_time=.55)
        tr_ring = tr[1][0]
        carbon = bead(GREEN, tr_ring.get_start(), .13)
        travel = Line(pt(-4.80, .05), pt(5.39, .05))
        energy = bead(GOLD, travel.get_start(), .42)
        self.play(MoveAlongPath(energy, travel), MoveAlongPath(carbon, tr_ring), run_time=3.3,
                  rate_func=linear)
        self.at("It changes how wide")
        note = scope_tag("schematic", 28, TEXT)
        self.play(FadeOut(energy), FadeIn(note), value.animate.set_value(.21), run_time=1.65)
        self.play(value.animate.set_value(.72), run_time=1.65)
        self.at("the remaining energy")
        origin = pt(1.40, .25)
        disperse = wavefront(origin, .59, .90)
        self.play(FadeOut(carbon), Create(disperse), run_time=.48)
        self.play(spread(disperse, origin, 2.17, .26),
                  value.animate.set_value(.45), run_time=2.0, rate_func=linear)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        w = bay()
        f = fish(pt(.15, -.23), 1.31)
        bird = osprey(pt(2.26, 2.56))
        self.add(w.habitat, f)
        self.at("Return to the osprey's")
        self.play(FadeIn(bird, shift=RIGHT * .4),
                  Rotate(f[2], angle=.38, about_point=f[2].get_start(),
                         rate_func=there_and_back_with_pause), run_time=1.25)
        self.at("osprey's fish", lead=-.80)
        self.play(FadeOut(bird), run_time=.60)
        self.at("Its carbon may")
        dec = decomposers(pt(-3.69, -2.38), 1.52)
        phy = producers(pt(-4.72, .76)).scale(1.22)
        to_dec = bend(pt(-.70, -.66), pt(-3.49, -2.26), -.71, GREEN)
        to_co2 = bend(to_dec.get_end(), pt(-5.18, -1.15), -.81, GREEN)
        to_phy = bend(to_co2.get_end(), pt(-4.72, .76), -.58, GREEN)
        to_fish = CurvedArrow(pt(-3.83, .82), pt(-1.65, .03), angle=-.68,
                              color=GREEN, stroke_width=20, tip_length=.30)
        carbon = bead(GREEN, to_dec.get_start(), .42)
        self.play(Create(to_dec), MoveAlongPath(carbon, to_dec), run_time=1.54)
        self.play(FadeIn(dec), run_time=.60)
        self.at("carbon dioxide and")
        self.play(Create(to_co2), MoveAlongPath(carbon, to_co2), run_time=.89)
        carbon_dioxide = T("carbon dioxide", 29, GREEN).move_to(pt(-3.33, -.77))
        self.play(FadeIn(carbon_dioxide), run_time=.33)
        self.at("and phytoplankton")
        self.play(FadeIn(phy), Create(to_phy), MoveAlongPath(carbon, to_phy), run_time=1.34)
        self.play(Create(to_fish), run_time=.66)
        self.at("Its energy can")
        energy = bead(GOLD, pt(.25, -.28), .41)
        heat_start = pt(3.50, -.11)
        energy_route = band(pt(1.57, -.24), heat_start, .45)
        motion = T("movement", 32, TEAL).move_to(pt(2.88, 1.06))
        growth_label = T("growth", 30, TEAL).move_to(pt(2.42, -1.47))
        self.play(FadeIn(energy), FadeOut(carbon_dioxide), run_time=.55)
        self.at("power movement")
        self.play(Rotate(f[2], angle=.45, about_point=f[2].get_start()),
                  FadeIn(motion), run_time=.86)
        self.at("or growth")
        self.play(GrowFromCenter(patch(pt(.57, -.35), width=.56)),
                  FadeIn(growth_label), run_time=.77)
        self.at("before becoming")
        heat = wavefront(heat_start, .11, .60)
        self.play(GrowFromEdge(energy_route, LEFT), MoveAlongPath(energy, Line(energy.get_center(), heat_start)),
                  run_time=1.32)
        self.play(ReplacementTransform(energy, heat), run_time=.65)
        self.at("The same organism")
        self.play(FadeOut(motion), FadeOut(growth_label),
                  spread(heat, heat_start, 1.25, .60), run_time=.99)
        self.at("a matter loop")
        self.play(MoveAlongPath(carbon, to_fish), run_time=1.15, rate_func=linear)
        self.at("a forward energy")
        self.play(spread(heat, heat_start, 1.43, .32), run_time=1.65, rate_func=linear)
        self.finish()


class S12Rule(SpokenScene):
    def construct(self):
        w = bay()
        m = compare_map()
        m.cycle.scale(.67)
        m.flow.scale(.70)
        m.heat.scale(.73, about_point=m.heat_origin)
        self.add(w.habitat, m.cycle, m.flow, m.heat)
        self.at("Keep paths separate")
        self.play(FadeOut(w.habitat), m.cycle.animate.scale(1.50), m.flow.animate.scale(1.43),
                  m.heat.animate.scale(1.37, about_point=m.heat_origin), run_time=2.06)
        matter = T("Matter cycles", 38, GREEN, weight=BOLD).move_to(pt(-3.53, 2.19))
        energy_label = T("Energy flows", 38, GOLD, weight=BOLD).move_to(pt(2.80, 2.19))
        self.play(FadeIn(matter), FadeIn(energy_label), run_time=.78)
        self.at("Energy flows through")
        start = m.start
        pulse = bead(GOLD, start, .45)
        self.play(MoveAlongPath(pulse, Line(start, m.heat_origin)),
                  run_time=1.62, rate_func=linear)
        warm = wavefront(m.heat_origin, .08, .66)
        self.play(ReplacementTransform(pulse, warm), run_time=.57)
        self.at("while matter cycles")
        carbon = bead(GREEN, m.cycle[0].get_start(), .42)
        self.play(MoveAlongPath(carbon, m.cycle[0]),
                  spread(warm, m.heat_origin, 1.76, .26), run_time=2.17, rate_func=linear)
        self.finish()


class S13End(EndCard):
    LINE = "Energy flows through ecosystems, while matter cycles and can be reused."
