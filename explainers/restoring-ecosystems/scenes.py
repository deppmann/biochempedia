"""What Let the Eagles Return?

Color map from the reference film:
GOLD eagles, nests, eggs and counts; RED pressures; TEAL protections;
GREEN forest and recovery; BLUE water; GREY survey outlines and time.
"""
from bp_parts import *


SURVEY = [(1977, 33), (2003, 435), (2004, 428), (2005, 453),
          (2007, 560), (2008, 584), (2010, 684), (2011, 726), (2016, 1070)]
QUESTION = "Jump now—or rise over time?"
RULE = "Remove the harm, protect what remains, and help ecosystems recover over time."

WATER = "#28566B"
LAND = "#254237"
FOREST = "#40694A"
CANOPY = "#74AA61"
SHORE = [(-6.4, 0.15), (-5.4, 0.3), (-4.8, -0.15), (-4.0, -0.26),
         (-3.2, 0.32), (-2.5, 0.55), (-1.66, 0.08), (-0.74, -0.16),
         (0.22, 0.37), (0.93, 0.27), (1.43, -0.45), (2.45, -0.66),
         (3.18, -0.19), (3.73, 0.43), (4.83, 0.65), (5.61, 0.21), (6.4, 0.37)]
FOREST_EDGE = [(-6.34, .44), (-4.93, .36), (-4.22, .25), (-3.37, .66),
               (-2.52, .89), (-1.61, .46), (-.57, .21), (.16, .65),
               (1.08, .62), (1.83, .04), (2.5, -.20), (3.27, .28),
               (4.21, .89), (5.11, .96), (6.34, .64)]
FOREST_EAST = FOREST_EDGE[-1][0]
DAMAGED_FOREST_EAST = .76
SITES = [(-4.72, 1.0), (-3.48, 0.85), (-2.42, 1.25), (-5.52, 1.86),
         (-3.98, 1.73), (-2.92, 2.17), (-1.22, 1.62), (-0.32, 0.63),
         (0.18, 2.02), (1.15, 1.02), (1.74, 2.11), (2.35, 0.48),
         (2.97, 1.4), (3.83, 2.03), (4.62, 1.23), (5.38, 1.89)]


def point(x, y):
    return np.array([x, y, 0.0])


def area(coords, fill, edge=None, width=0):
    return Polygon(*(point(x, y) for x, y in coords), stroke_color=edge or fill,
                   stroke_width=width, fill_color=fill, fill_opacity=1)


def heading(words, color=TEXT, size=38):
    return fit_text(words, 11.3, size, color, min_size=28).move_to(UP * 3.13)


def schematic(words="schematic"):
    return scope_tag(words, size=28, color=TEXT)


def tree(x, y, size):
    return VGroup(
        Line(DOWN * .22, UP * .08, color=CANOPY, stroke_width=4),
        area([(-.25, -.05), (0, .38), (.25, -.05)], CANOPY),
    ).scale(size).move_to(point(x, y))


def nest(size=1):
    bowl = Arc(radius=.27, start_angle=PI, angle=PI, color=GOLD, stroke_width=5)
    base = Line(LEFT * .29, RIGHT * .29, color=GOLD, stroke_width=4)
    egg = Ellipse(width=.18, height=.25, color=GOLD, fill_color=GOLD,
                  fill_opacity=.9, stroke_width=2).shift(UP * .075)
    return VGroup(bowl, base, egg).scale(size)


def eagle(size=1):
    wings = area([(-1.44, .39), (-1.02, .29), (-.63, .08), (-.17, .04),
                  (0, -.04), (.19, .08), (.65, .16), (1.07, .39),
                  (1.44, .53), (1.24, .02), (.94, -.24), (.34, -.33),
                  (.12, -.54), (-.24, -.49), (-.32, -.3), (-.92, -.26),
                  (-1.23, -.06)], GOLD)
    head = Ellipse(width=.40, height=.24, stroke_width=0, fill_color=TEXT,
                   fill_opacity=1).move_to(point(.13, -.06))
    return VGroup(wings, head).scale(size)


def pair(size=1):
    return VGroup(eagle(.44), eagle(.44).flip(UP)).arrange(RIGHT, buff=.18).scale(size)


def chick(size=1):
    body = Ellipse(width=.54, height=.36, stroke_width=0, fill_color=GOLD, fill_opacity=1)
    head = Circle(radius=.16, stroke_width=0, fill_color=GOLD, fill_opacity=1)
    head.move_to(point(.17, .18))
    beak = area([(.28, .22), (.44, .15), (.28, .10)], TEXT)
    return VGroup(body, head, beak).scale(size)


def forest_cover(east):
    # Clip the forest's landward edge so its western vertices stay aligned with SHORE.
    edge = [(x, y) for x, y in FOREST_EDGE if x < east]
    cut_y = np.interp(east, *zip(*FOREST_EDGE))
    return area([*edge, (east, cut_y), (east, 2.50), (FOREST_EDGE[0][0], 2.50)], FOREST)


def change_forest_cover(forest, start, end):
    return UpdateFromAlphaFunc(
        forest, lambda shape, alpha: shape.become(forest_cover(interpolate(start, end, alpha))))


def shoreline(site_ids=(), damaged=False):
    """A schematic Virginia shore. Habitat and nest coordinates survive every cut."""
    water = area([(-6.4, -2.64), (6.4, -2.64), *reversed(SHORE)], WATER)
    mainland = area([*SHORE, (6.4, 2.58), (-6.4, 2.58)], LAND)
    forest = forest_cover(DAMAGED_FOREST_EAST if damaged else FOREST_EAST)
    edge = VMobject(stroke_color=BLUE, stroke_width=4).set_points_as_corners(
        [point(x, y) for x, y in SHORE])
    grove = VGroup(*[tree(x, y, size) for x, y, size in [
        (-5.93, .84, .84), (-5.39, 1.18, 1), (-5.87, 2.11, .9),
        (-4.57, 1.68, .82), (-3.85, 1.17, 1), (-3.52, 2.23, .8),
        (-2.72, 1.73, .9), (-2.02, 2.27, .75), (-1.69, .90, .89),
        (-.95, 2.19, 1), (-.55, 1.31, .82), (.59, 1.51, 1),
        (1.42, 1.62, .83), (2.03, .86, .76), (2.49, 2.16, 1),
        (3.52, 1.52, .85), (4.41, 2.02, .90), (4.94, 1.63, .83),
        (5.81, 1.15, 1), (5.92, 2.20, .81)]])
    if damaged:
        grove = VGroup(*grove[:11])
    markers = VGroup(*(nest(.82).move_to(point(*SITES[i])) for i in site_ids))
    return VGroup(water, mainland, forest, edge, grove, markers)


def search_shape(wide):
    return [(-6.11, .51), (-5.97, 2.37), (5.99 if wide else -2.08, 2.37),
            (6.09 if wide else -1.90, .44), (5.31 if wide else -2.45, -.06),
            (-5.59, -.12)]


def search_bounds(wide, color=TEXT):
    coords = search_shape(wide)
    path = VMobject(stroke_color=color, stroke_width=5).set_points_as_corners(
        [point(x, y) for x, y in [*coords, coords[0]]])
    return DashedVMobject(path, num_dashes=42 if wide else 22, dashed_ratio=.67)


def egg_section(thickness, size=1, at=ORIGIN):
    """A filled shell cross-section and the space inside it."""
    egg = Ellipse(width=2.96, height=4.4, stroke_width=0, fill_color=GOLD, fill_opacity=1)
    inside = Ellipse(width=2.96 - 2 * thickness, height=4.4 - 2 * thickness,
                     stroke_width=0, fill_color="#65502F", fill_opacity=1)
    return VGroup(egg, inside).scale(size).move_to(at)


def crack(at, size=1):
    path = [(-1.37, .84), (-.68, .62), (-.77, .19), (.05, .06),
            (-.12, -.41), (.76, -.55), (1.42, -.61)]
    return VMobject(stroke_color=RED, stroke_width=8).set_points_as_corners(
        [at + size * point(x, y) for x, y in path])


def adult_territory():
    mark = nest(1.13).move_to(point(*SITES[0]))
    birds = pair(.76).next_to(mark, UP, buff=.12)
    return VGroup(mark, birds)


def protection_ring(territory):
    return Ellipse(width=3.03, height=1.91, stroke_width=6, color=TEAL,
                   fill_color=TEAL, fill_opacity=.28).move_to(territory)


def later_territory():
    return VGroup(nest(.95), pair(.83)).arrange(UP, buff=.13).move_to(point(3.04, 1.01))


def barrier():
    return VMobject(color=TEAL, stroke_width=9).set_points_as_corners(
        [point(x, y) for x, y in [(-5.98, 2.54), (-3.82, 2.54), (-2.86, 2.48),
                                  (.18, 2.54), (2.96, 2.48), (5.97, 2.54)]])


def season_track(cursor):
    base = RoundedRectangle(width=9.72, height=.58, corner_radius=.13,
                            fill_color="#748C9A", fill_opacity=1, stroke_width=0)
    base.move_to(point(-1.32, -3.13))
    ticks = VGroup(*[Line(point(x, -3.35), point(x, -2.91), color=TEXT, stroke_width=3)
                     for x in np.linspace(-5.94, 3.30, 7)])
    elapsed = always_redraw(lambda: area(
        [(-5.94, -3.37), (max(-5.939, cursor.get_value()), -3.37),
         (max(-5.939, cursor.get_value()), -2.89), (-5.94, -2.89)], "#42D0C9"))
    dot = always_redraw(lambda: Dot(point(cursor.get_value(), -3.13), radius=.215,
                                    color=TEAL, stroke_color=TEXT, stroke_width=3))
    return VGroup(base, elapsed, ticks, dot)


def population_dial(tracker):
    center = point(4.29, -1.71)
    radius = 1.73
    gauge = dial(tracker, center, radius=radius, color=GOLD)
    gauge.remove(gauge[3])  # A schematic trend has no percent or numeric scale.
    track = Sector(radius=radius, start_angle=0, angle=PI, arc_center=center,
                   fill_color=BG, fill_opacity=1, stroke_width=0)
    fill = always_redraw(lambda: Sector(
        radius=radius, start_angle=PI * (1 - tracker.get_value()),
        angle=PI * tracker.get_value(), arc_center=center, fill_color=GOLD,
        fill_opacity=.80, stroke_width=0))
    name = T("Nesting pairs", 30, TEXT).move_to(point(4.29, -2.25))
    return VGroup(track, fill, gauge, name)


def pressure_arrow(start, end):
    return Arrow(start, end, buff=0, color=RED, stroke_width=7, max_tip_length_to_length_ratio=.24)


def filled_arrow(start, end, color, half_width):
    run = end - start
    side = normalize(np.cross(run, OUT)) * half_width
    shoulder = start + .68 * run
    return Polygon(start - side, shoulder - side, shoulder - 2 * side, end,
                   shoulder + 2 * side, shoulder + side, start + side,
                   stroke_width=0, fill_color=color, fill_opacity=1)


def question():
    return question_card(QUESTION, y=3.16, size=40).question.shift(RIGHT * .5)


def prediction_frame(cursor):
    return VGroup(shoreline(), adult_territory(), barrier(), season_track(cursor),
                  schematic("schematic map"))


def young_flight(start, end, angle=-.65):
    return ArcBetweenPoints(start, end, angle=angle)


def rest_on_shore():
    return area([(-6.4, -1.22), (-4.8, -1.31), (-3.28, -1.16), (-2.24, -1.43),
                 (-.3, -1.58), (1.1, -1.46), (3.1, -1.73), (5.0, -1.55),
                 (6.4, -1.72), (6.4, -2.64), (-6.4, -2.64)], "#3E4F52")


class S01Hook(SpokenScene, TitleCard):
    TITLE = "What Let the Eagles Return?"
    LESSON = "Helping Ecosystems Recover"

    def construct(self):
        world = shoreline(range(len(SITES)))
        early_search = search_bounds(False)
        wide_search = search_bounds(True)
        covered = area(search_shape(False), "#547653").set_fill(opacity=.82)
        wider_coverage = area(search_shape(True), "#547653").set_fill(opacity=.82)
        # Keep the coverage tint behind the trees and nests.
        world[3:].set_z_index(2)
        early_search.set_z_index(3)
        wide_search.set_z_index(3)
        first = M("1977: 33 pairs", 36, GOLD).move_to(point(-3.24, -1.52))
        last = VGroup(M("2016: 1,070 pairs", 36, GOLD), T("larger search", 28, TEXT))
        last.arrange(DOWN, buff=.20).move_to(point(3.22, -1.57))
        title = T(self.TITLE, 42, font=TITLE_FONT).move_to(UP * 3.26)
        map_tag = schematic("schematic map")
        self.add(*world[:5], title, map_tag)
        self.at("why did")
        self.play(Create(early_search), run_time=1.57)
        self.play(FadeOut(title), run_time=.34)
        self.at("one survey map", lead=.65)
        self.play(FadeIn(covered), LaggedStart(*(GrowFromCenter(mark) for mark in world[5][:3]),
                              lag_ratio=.62), run_time=2.03)
        self.at("gold nest markers")
        self.play(FadeIn(first, shift=UP * .14), run_time=.66)
        self.at("a later larger search", lead=.60)
        self.play(Transform(early_search, wide_search), Transform(covered, wider_coverage), run_time=1.16)
        self.play(FadeIn(last), LaggedStart(*(GrowFromCenter(mark) for mark in world[5][3:]),
                                           lag_ratio=.11), run_time=2.20)
        self.at("the searches were", lead=.1)
        small_compare = search_bounds(False, TEAL).set_z_index(3)
        earlier_area = area(search_shape(False), "#2C5860").set_fill(opacity=.90).set_z_index(1)
        self.play(Create(small_compare), FadeIn(earlier_area), run_time=2.05)
        self.at("needs a careful")
        self.play(early_search.animate.set_stroke(opacity=.35), run_time=1.15)
        self.at("the difference asks", lead=.46)
        self.play(FadeOut(small_compare), FadeOut(first), FadeOut(last),
                  FadeOut(early_search), FadeOut(world[5][1:]), FadeOut(covered),
                  FadeOut(earlier_area), run_time=1.85)
        self.finish()


class S02Harm(SpokenScene):
    def construct(self):
        world = shoreline([0])
        self.add(world, schematic("schematic pathway"))
        mark = world[5][0]
        stage = RoundedRectangle(width=12.8, height=5.83, corner_radius=.38,
                                 fill_color="#152432", fill_opacity=1, stroke_width=0)
        stage.move_to(UP * .14).set_z_index(1)
        target = point(2.72, .43)
        egg = egg_section(.38, size=1.07, at=target).set_z_index(2)
        ddt = boxed_label("DDT", RED, 48, box=(2.72, 1.22), pad=.25).move_to(point(-4.12, .53)).set_z_index(2)
        dde = boxed_label("DDE", RED, 48, box=(2.72, 1.22), pad=.25).move_to(ddt).set_z_index(2)
        ddt.box.set_fill("#5A3034", opacity=1)
        dde.box.set_fill("#5A3034", opacity=1)
        self.at("start with")
        self.play(FadeIn(stage, scale=.15, target_position=mark), FadeOut(world),
                  FadeIn(egg, scale=.12, target_position=mark), run_time=2.62)
        self.at("DDT was")
        self.play(FadeIn(ddt, shift=RIGHT * .20), run_time=.86)
        use = T("Pesticide", 34, TEXT).next_to(ddt, DOWN, buff=.33).set_z_index(2)
        self.at("a pesticide")
        self.play(FadeIn(use), run_time=.8)
        self.at("breaks down into")
        self.play(swap(ddt, dde, 1.02), FadeOut(use))
        self.at("that related chemical")
        self.play(dde.animate.move_to(point(-.65, .53)), run_time=1.26)
        self.at("make bird egg")
        thin = egg_section(.075, size=1.07, at=target).set_z_index(2)
        self.play(Transform(egg, thin), run_time=1.42)
        self.at("thin shells often")
        fissure = crack(target, 1.07).set_z_index(3)
        self.play(Create(fissure), run_time=1.10)
        self.at("the parents sat")
        adult = eagle(.93).move_to(point(2.72, 2.81)).set_z_index(3)
        self.play(FadeIn(adult, shift=UP * .50), run_time=1.05)
        self.at("other eggs failed")
        self.play(FadeOut(dde), FadeOut(adult), run_time=.46)
        comparison = VGroup(*(egg_section(.075, size=.36, at=point(x, -.65))
                              for x in (-4.15, -2.46, -.77))).set_z_index(2)
        self.play(LaggedStart(*(FadeIn(item, scale=.7) for item in comparison),
                              lag_ratio=.31), run_time=1.18)
        self.at("fewer chicks joined")
        survivor = chick(1.58).move_to(comparison[0]).set_z_index(2)
        self.play(ReplacementTransform(comparison[0], survivor),
                  comparison[1:].animate.set_opacity(.40), run_time=1.78)
        self.finish()


class S03MoreHarm(SpokenScene):
    def construct(self):
        world = shoreline([0, 1, 2])
        self.add(world, schematic())
        lab_dde = boxed_label("DDE", RED, 32).move_to(point(-4.78, 3.15))
        egg = egg_section(.077, size=.19, at=point(-4.72, 1.77))
        egg_arrow = pressure_arrow(point(-4.78, 2.66), point(-4.73, 2.28))
        self.at("DDT was not")
        self.play(FadeIn(egg, scale=.65), run_time=.60)
        self.play(FadeIn(lab_dde), GrowArrow(egg_arrow), run_time=.91)
        habitat = T("Nesting habitat lost", 30, RED).move_to(point(.15, 3.15))
        habitat_arrow = pressure_arrow(point(-.92, 1.84), point(-2.14, 1.48))
        self.at("destroyed nesting habitat", lead=.35)
        self.play(change_forest_cover(world[2], FOREST_EAST, DAMAGED_FOREST_EAST),
                  FadeOut(world[4][11:]),
                  FadeIn(habitat), run_time=1.62)
        self.at("shot eagles illegally")
        illegal = T("Illegal shooting", 30, RED).move_to(point(4.18, 3.15))
        lone = eagle(.64).move_to(point(4.27, 1.29))
        self.play(FadeIn(lone, shift=LEFT * .28), run_time=.43)
        self.play(FadeIn(illegal), lone.animate.set_opacity(.24), run_time=1.13)
        value = ValueTracker(.86)
        gauge = population_dial(value)
        self.at("the causes differed")
        self.play(GrowArrow(habitat_arrow), FadeIn(gauge), run_time=1.12)
        self.at("same population downward", lead=.5)
        self.play(value.animate.set_value(.61), world[5][2].animate.set_opacity(.54),
                  run_time=2.66, rate_func=linear)
        self.at("fewer young survived")
        self.play(value.animate.set_value(.43), egg.animate.set_opacity(.45),
                  run_time=1.02, rate_func=linear)
        self.at("fewer safe places")
        self.play(value.animate.set_value(.22), world[5][2].animate.set_opacity(.22),
                  run_time=2.35, rate_func=linear)
        self.at("several pressures")
        self.play(FadeOut(lone), FadeOut(gauge), FadeOut(illegal), FadeOut(egg),
                  FadeOut(egg_arrow), FadeOut(habitat_arrow), FadeOut(world[5][1:]),
                  run_time=1.78)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        world = shoreline(damaged=True)
        protected = shoreline()
        territory = adult_territory()
        tag = schematic("schematic map")
        ddt = boxed_label("DDE", RED, 32).move_to(point(-4.78, 3.15))
        habitat = T("Nesting habitat lost", 30, RED).move_to(point(.15, 3.15))
        incoming = pressure_arrow(point(-4.78, 2.68), point(-4.78, 1.85))
        shield = barrier()
        self.add(world, territory, tag, ddt, incoming, habitat)
        self.at("now remove")
        self.play(FadeIn(shield, shift=UP * .52), FadeOut(incoming, shift=UP * .43),
                  run_time=1.28)
        self.play(FadeOut(ddt, shift=UP * .32), run_time=.52)
        self.at("protect nesting forest")
        self.play(change_forest_cover(world[2], DAMAGED_FOREST_EAST, FOREST_EAST),
                  FadeIn(protected[4][11:]),
                  FadeOut(habitat), run_time=1.92)
        self.at("what should happen next")
        self.play(FadeIn(question(), shift=UP * .15), run_time=.89)
        jump = filled_arrow(point(-3.0, -2.12), point(-3.0, -.46), GOLD, .25)
        gradual = filled_arrow(point(.33, -2.0), point(3.95, -.90), GOLD, .21)
        self.at("will occupied nests", lead=.45)
        self.play(GrowFromEdge(jump, DOWN), run_time=1.56)
        self.at("rise over many")
        self.play(GrowFromEdge(gradual, LEFT), run_time=1.87)
        self.at("hold your answer")
        self.play(FadeOut(jump), FadeOut(gradual), run_time=1.32)
        self.at("picture the time", lead=.70)
        cursor = ValueTracker(-5.94)
        track = season_track(cursor)
        track[0].set_fill("#253541")
        self.play(GrowFromEdge(track[0], LEFT), LaggedStart(*(Create(tick) for tick in track[2]),
                                                          lag_ratio=.52), run_time=1.29)
        self.add(track[1])
        self.play(GrowFromCenter(track[3]), run_time=.31)
        self.play(track[0].animate.set_fill("#748C9A"), run_time=1.03, rate_func=linear)
        self.finish()


class S05Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(prediction_frame(ValueTracker(-5.94)), question())
        self.wait(4.5)


class S06Actions(SpokenScene):
    def construct(self):
        cursor = ValueTracker(-5.94)
        world, territory, shield, track, tag = prediction_frame(cursor)
        self.add(world, territory, shield, track, tag)
        answer = heading("Rise over time", TEAL, 41)
        self.at("the count should")
        self.add(answer)
        ddt = boxed_label("DDT", RED, 43, box=(2.32, .92)).move_to(point(0, -1.48))
        ddt.box.set_fill("#482A2B", opacity=1)
        self.at("jump at once")
        self.play(FadeIn(ddt, shift=UP * .20), run_time=1.08)
        ban = heading("1972: U.S. bans most DDT uses", TEAL, 37)
        self.at("united states banned")
        self.play(swap(answer, ban, 1.13), ddt.animate.shift(LEFT * 2.5),
                  run_time=1.13)
        self.at("most uses of")
        self.play(FadeOut(ddt, shift=LEFT * .85), run_time=1.31)
        ring = protection_ring(territory)
        territory.set_z_index(2)
        laws = heading("Eagles and nests protected", TEAL)
        self.at("laws protected eagles")
        self.play(Create(ring), swap(ban, laws, 1.67), run_time=1.67)
        lock = VGroup(Arc(radius=.42, start_angle=0, angle=PI, color=TEAL,
                          stroke_width=10).shift(UP * .35),
                      RoundedRectangle(width=1.23, height=.79, corner_radius=.12,
                                       stroke_width=8, color=TEAL, fill_color=LAND, fill_opacity=1))
        lock.move_to(point(4.85, 1.41))
        habitat = heading("Nesting places protected", TEAL)
        self.at("people also protected")
        self.play(DrawBorderThenFill(lock), swap(laws, habitat, 1.72),
                  world[2].animate.set_fill("#547B50"), run_time=1.72)
        self.at("those actions reduced")
        self.play(FadeOut(habitat), world[2].animate.set_fill("#426748"),
                  shield.animate.set_stroke(width=12),
                  run_time=1.78)
        self.at("instead of creating")
        focus = VGroup(ring, territory)
        focus_scale = 1.45
        # Enlarge the same pair while the timeline and shoreline stay anchored.
        self.play(focus.animate.scale(focus_scale).move_to(point(-1.65, -.55)), run_time=1.55)
        self.at("protection changed")
        self.play(FadeOut(lock),
                  world[2].animate.set_fill(FOREST),
                  focus.animate.scale(1 / focus_scale).move_to(protection_ring(adult_territory())),
                  shield.animate.set_stroke(width=9), run_time=1.73)
        self.finish()


class S07Delay(SpokenScene):
    def construct(self):
        cursor = ValueTracker(-5.94)
        world, territory, shield, track, tag = prediction_frame(cursor)
        ring = protection_ring(territory)
        self.add(world, shield, ring, territory, track, tag)
        young = chick(1.44).move_to(point(-3.73, -.83))
        recovery = heading("Recovery takes time", TEXT, 43)
        self.at("recovery still takes")
        self.play(FadeIn(recovery, run_time=.65),
                  cursor.animate(run_time=2.31, rate_func=linear).set_value(-4.4))
        self.at("a pair may raise")
        self.play(FadeOut(recovery), TransformFromCopy(territory[0], young), run_time=1.19)
        juvenile = eagle(.79).move_to(point(-.97, -.91))
        self.at("young eagles need")
        self.play(FadeOut(young), FadeIn(juvenile), cursor.animate.set_value(-1.32),
                  run_time=2.78, rate_func=linear)
        danger = heading("Death and new dangers", RED)
        eaglets = VGroup(eagle(.53).move_to(point(-3.39, -1.94)),
                         eagle(.53).move_to(point(-1.54, -1.94)))
        self.at("some eagles also")
        self.play(FadeIn(eaglets, shift=RIGHT * .24), run_time=.69)
        self.at("die or meet")
        self.play(FadeIn(danger), eaglets.animate.set_opacity(.13), run_time=1.71)
        self.at("the pathway is possible")
        self.play(FadeOut(danger), FadeOut(eaglets),
                  MoveAlongPath(juvenile, young_flight(juvenile.get_center(), point(1.10, -.64))),
                  cursor.animate.set_value(.22), run_time=1.57)
        new_pair = later_territory()
        self.at("loop from nest")
        self.play(MoveAlongPath(juvenile, young_flight(juvenile.get_center(), point(2.94, 1.18))),
                  cursor.animate.set_value(2.06), run_time=1.78)
        self.play(ReplacementTransform(juvenile, new_pair), run_time=.84)
        self.at("that delay shapes")
        self.play(cursor.animate.set_value(3.30), run_time=1.63, rate_func=linear)
        self.finish()


class S08Rule(SpokenScene):
    def construct(self):
        cursor = ValueTracker(-5.94)
        world, territory, shield, track, tag = prediction_frame(cursor)
        self.add(world, shield, protection_ring(territory), territory, later_territory(), track, tag)
        pressures = VGroup(*[filled_arrow(point(x, 3.50), point(x, 2.70), RED, .26)
                             for x in (-4.97, 4.97)])
        title = T(RULE.replace(", and", ",\nand"),
                  32, TEXT, line_spacing=.62).move_to(UP * 3.14)
        self.at("here is the rule")
        self.play(LaggedStart(*(GrowFromEdge(a, UP) for a in pressures), lag_ratio=.42), run_time=1.73)
        self.at("remove the harm")
        self.play(pressures.animate.set_stroke(RED, width=4, opacity=.55).set_fill(opacity=.08),
                  run_time=.73)
        self.at("protect what remains")
        self.play(shield.animate.set_stroke(width=12),
                  world[2].animate.set_fill("#588450"), run_time=1.03)
        self.at("help ecosystems recover")
        self.play(FadeIn(title), run_time=1.24)
        value = ValueTracker(.29)
        gauge = population_dial(value)
        self.at("in this case", lead=.45)
        self.play(FadeOut(title), FadeIn(gauge), run_time=1.12)
        self.at("pesticide pressure was")
        self.play(FadeOut(pressures, shift=UP * .22), world[2].animate.set_fill(FOREST), run_time=1.43)
        first_nest = nest(1.12).move_to(point(-1.10, 1.38))
        second_nest = nest(1.12).move_to(point(1.49, 1.45))
        self.at("nesting places had")
        self.play(GrowFromCenter(first_nest), GrowFromCenter(second_nest),
                  shield.animate.set_stroke(width=9), run_time=1.65)
        self.at("the population could")
        first_young = chick(1.24).move_to(point(-3.57, -.61))
        first_flight = eagle(.74).move_to(point(-2.26, -.96))
        self.play(TransformFromCopy(territory[0], first_young), cursor.animate.set_value(-4.40),
                  run_time=1.00)
        self.play(FadeOut(first_young), FadeIn(first_flight),
                  cursor.animate.set_value(-2.86), run_time=1.10)
        self.play(MoveAlongPath(first_flight, young_flight(first_flight.get_center(),
                                                           point(-1.14, 2.04), .50)),
                  cursor.animate.set_value(-1.32), value.animate.set_value(.52), run_time=1.62)
        parent = pair(.71).move_to(point(-1.14, 2.04))
        self.play(ReplacementTransform(first_flight, parent), run_time=.51)
        self.at("recovery depended on")
        next_young = chick(1.24).move_to(point(.22, -.47))
        next_flight = eagle(.74).move_to(point(1.16, -.83))
        self.play(TransformFromCopy(first_nest, next_young), cursor.animate.set_value(.22),
                  run_time=.76)
        self.play(FadeOut(next_young), FadeIn(next_flight),
                  cursor.animate.set_value(1.76), run_time=.82)
        self.play(MoveAlongPath(next_flight, young_flight(next_flight.get_center(),
                                                         point(1.49, 2.03), .5)),
                  value.animate.set_value(.76), cursor.animate.set_value(3.30), run_time=1.19)
        self.play(ReplacementTransform(next_flight, pair(.71).move_to(point(1.49, 2.03))),
                  run_time=.49)
        self.finish()


def survey_count(year):
    return float(np.interp(year, *zip(*SURVEY)))


def survey_plot():
    plot = Plot(box=(-5.45, 5.92, -2.42, 2.66), xr=(1977, 2016), yr=(0, 1150),
                xticks=[1977, 2004, 2016], yticks=[(0, "0"), (500, "500"), (1000, "1,000")],
                xlabel="Breeding year", ylabel="Eagle pairs", color=TEXT, size=28, label_size=29)
    plot.tick_labels[0].shift(DOWN * .12)
    plot.tick_labels[3].shift(LEFT * .26)
    return plot


def coverage_inset():
    map_shape = shoreline()
    map_shape.scale(.28).move_to(point(-2.82, 1.48))
    outlines = [search_bounds(wide) for wide in (False, True)]
    for outline in outlines:
        outline.scale(.28, about_point=ORIGIN).shift(point(-2.82, 1.49))
    return map_shape, outlines


def dip_inset():
    card = RoundedRectangle(width=4.94, height=2.35, corner_radius=.18,
                            stroke_width=0, fill_color="#294250", fill_opacity=1)
    card.move_to(point(-2.38, 1.43))
    plot = Plot(box=(-4.28, -.54, .81, 2.10), xr=(2003, 2004), yr=(420, 442),
                xticks=[2003, 2004], size=28, stroke=2, color=TEXT)
    path = plot.curve(survey_count, 2003, 2004, color=RED, width=8, n=2)
    labeled_points = VGroup()
    for year in (2003, 2004):
        count = survey_count(year)
        dot = Dot(plot.pt(year, count), color=GOLD, radius=.095)
        label = place_label(M(f"{count:g}", 31, TEXT), dot,
                            dirs=(UR,) if year == 2003 else (UP,), buff=.15)
        labeled_points.add(VGroup(dot, label))
    return VGroup(card, plot), path, labeled_points


class S09Evidence(SpokenScene):
    def construct(self):
        plot = survey_plot()
        title = heading("Selected survey years", GOLD, 37)
        start = ValueTracker(1977)
        dot = plot.dot(start.get_value, lambda: survey_count(start.get_value()), color=GOLD,
                       ring=GOLD, radius=.145)
        line = plot.live_curve(survey_count, start, color=GOLD, width=11)
        self.add(plot, title, line, dot)
        self.at("survey counts rose")
        self.play(start.animate.set_value(2003), run_time=2.14, rate_func=linear)
        self.at("small dip along", lead=.35)
        inset, segment, pair_labels = dip_inset()
        dip = plot.curve(survey_count, 2003, 2004, color=RED, width=12, n=2)
        self.play(FadeIn(inset), FadeIn(pair_labels[0]), run_time=.62)
        self.play(start.animate.set_value(2004), Create(dip), Create(segment),
                  FadeIn(pair_labels[1]), run_time=.92, rate_func=linear)
        self.play(start.animate.set_value(2005), run_time=.62, rate_func=linear)
        self.at("that pattern fits")
        self.play(start.animate.set_value(2016), FadeOut(VGroup(inset, segment, pair_labels)),
                  run_time=2.69, rate_func=linear)
        points = VGroup(*[Dot(plot.pt(y, p), radius=.063, color=GOLD) for y, p in SURVEY])
        self.at("one action caused")
        claim = boxed_label("Causes need more evidence", TEXT, 33,
                            pad=.25, fill_opacity=1)
        claim.box.set_fill("#294250")
        claim.move_to(point(-1.75, 1.40))
        self.play(FadeIn(claim), LaggedStart(*(GrowFromCenter(p) for p in points),
                                          lag_ratio=.35), run_time=2.23)
        self.remove(line, dot, dip)
        # The final path includes every measured vertex, including both sides of the dip.
        exact = VMobject(stroke_color=GOLD, stroke_width=11).set_points_as_corners(
            [plot.pt(year, count) for year, count in SURVEY])
        self.add(exact, points, dip)
        map_shape, (early, wide) = coverage_inset()
        coverage = T("Coverage", 28, TEXT).move_to(point(-3.78, .22))
        weather = T("Weather", 28, BLUE).move_to(point(-1.73, .22))
        habitat = T("Habitat", 28, GREEN).move_to(point(-3.78, -.37))
        protection = T("Protections", 28, TEAL).move_to(point(-1.73, -.37))
        self.at("search coverage", lead=.62)
        self.play(FadeOut(claim), run_time=.34)
        self.play(FadeIn(map_shape), FadeIn(early), FadeIn(coverage), run_time=.71)
        self.play(Transform(early, wide), run_time=.55)
        self.at("weather habitat", lead=.04)
        self.play(FadeIn(weather), FadeIn(habitat), run_time=.65)
        self.at("several protections")
        self.play(FadeIn(protection), run_time=.58)
        self.at("scientists interpret counts")
        dimmed_map = map_shape.copy()
        dimmed_map[:3].set_fill(opacity=.64)
        dimmed_map[3].set_stroke(opacity=.64)
        dimmed_map[4].set_opacity(.64)
        self.play(Transform(map_shape, dimmed_map), early.animate.set_stroke(opacity=.64),
                  run_time=1.43)
        self.at("a count is evidence")
        self.play(FadeOut(VGroup(map_shape, early, coverage, weather, habitat, protection)),
                  exact.animate.set_stroke(width=9), run_time=1.74)
        self.finish()


class S10Handoff(SpokenScene):
    def construct(self):
        land = shoreline([0, 2, 7, 10, 12, 14])
        self.add(land, schematic("schematic map"))
        bird = eagle(1.10).move_to(point(-4.66, 1.45)).set_z_index(2)
        self.at("the eagle story")
        self.play(FadeIn(bird, shift=RIGHT * .45), run_time=1.00)
        additions = VGroup(*(nest(1.05).move_to(point(*SITES[i])) for i in (6, 11, 15)))
        self.at("population responding")
        self.play(MoveAlongPath(bird, young_flight(bird.get_center(), point(-1.42, 1.36), .30)),
                  LaggedStart(*(GrowFromCenter(n) for n in additions), lag_ratio=.33),
                  run_time=2.63)
        bay_water = area([(-6.4, -2.64), (6.4, -2.64),
                          *((x, 1.65) for x, _ in reversed(SHORE))], WATER)
        bed = rest_on_shore()
        self.at("an entire habitat")
        self.play(FadeOut(VGroup(*land[1:], additions), shift=UP * 1.05),
                  Transform(land[0], bay_water),
                  bird.animate.scale(.73).move_to(point(1.94, 2.29)), run_time=2.77)
        self.play(FadeIn(bed, shift=DOWN * .54), run_time=1.07)
        self.at("when conditions improve")
        self.play(land[0].animate.set_fill("#376C7B"), run_time=1.94)
        absence = T("Starter organisms may be missing", 32, TEXT).move_to(point(.16, -.36))
        self.at("the organisms needed")
        self.play(FadeIn(absence), run_time=1.05)
        self.play(bed.animate.set_fill("#4D604F"), run_time=1.92)
        entry = heading("Restoration", TEAL, 43)
        self.at("restoration enters")
        self.play(FadeOut(absence), FadeIn(entry), run_time=1.29)
        self.at("the next film")
        self.play(bird.animate.move_to(point(4.95, 2.24)),
                  run_time=1.94)
        self.finish()


class S11End(EndCard):
    LINE = "Remove the harm, protect what remains, and help ecosystems recover over time."
