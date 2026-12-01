"""One Change, Many Ripples — a schematic Virginia river.

BLUE introduced blue catfish; GOLD native white catfish; TEAL shared prey,
crabs and small fish; GREEN shoreline habitat; RED human pressures; TEXT labels.
"""
from bp_parts import *
from bp_style import EndCard


WATER = "#193849"
SHALLOWS = "#28576A"
BED = "#4C4038"
POOL_AT_PREDICTION = "#295A65"
WHITE_AT_PREDICTION_X = 4.02
BANK = "#344F43"
PALE_WATER = "#5C8C9D"
PREDICTION = "If blue catfish increase, what food remains for white catfish?"
PREDICTION_CARD = dict(y=3.14, color=TEXT, size=33, max_w=11.7)


def point(x, y):
    return np.array([x, y, 0.0])


def silhouette(points, color, edge=None, width=2):
    return Polygon(
        *[point(x, y) for x, y in points],
        fill_color=color, fill_opacity=1,
        stroke_color=edge or color, stroke_width=width if edge else 0,
    )


def line(a, b, color, width=3):
    return Line(point(*a), point(*b), color=color, stroke_width=width)


def path(points, color, width=4):
    return VMobject(stroke_color=color, stroke_width=width).set_points_smoothly(
        [point(x, y) for x, y in points]
    )


def fish(color, x, y, size=1, left=False):
    body = Ellipse(width=1.58, height=0.69, fill_color=color, fill_opacity=0.86,
                   stroke_color=color, stroke_width=2)
    tail = silhouette([(-0.62, 0), (-1.15, 0.34), (-1.06, 0), (-1.15, -0.34)], color)
    fin = silhouette([(-0.48, 0.25), (-0.12, 0.56), (0.19, 0.31)], color)
    eye = Dot(point(0.48, 0.095), radius=0.066, color=BG)
    marks = VGroup(tail, fin, body, eye)
    if color != TEAL:
        marks.add(
            path([(0.66, -0.08), (0.87, -0.14), (1.06, -0.30)], color, 3),
            path([(0.63, -0.14), (0.77, -0.29), (0.83, -0.40)], color, 3),
        )
    if left:
        marks.flip(UP)
    return marks.scale(size).move_to(point(x, y))


def crab(x, y, size=1):
    legs = VGroup(*[
        line((side * 0.22, h), (side * 0.53, h - 0.18), TEAL, 3)
        for side in (-1, 1) for h in (0.06, -0.09, -0.22)
    ])
    body = Ellipse(width=0.85, height=0.49, fill_color=TEAL, fill_opacity=1, stroke_width=0)
    claws = VGroup(
        path([(-0.31, 0.04), (-0.54, 0.23), (-0.55, 0.42), (-0.44, 0.48)], TEAL, 5),
        path([(0.31, 0.04), (0.54, 0.23), (0.55, 0.42), (0.44, 0.48)], TEAL, 5),
    )
    eyes = VGroup(*[Dot(point(x0, 0.09), radius=0.035, color=BG) for x0 in (-0.18, 0.18)])
    return VGroup(legs, claws, body, eyes).scale(size).move_to(point(x, y))


def grass(x, y, size=1):
    blades = VGroup(*[
        silhouette([(0, 0), (0.56 * lean, 0.47 * h), (lean, h),
                    (0.17 * lean, 0.49 * h), (-0.035, 0)], GREEN)
        for lean, h in [(-0.39, 0.62), (-0.21, 0.77), (0.12, 0.86), (0.36, 0.65)]
    ])
    return blades.scale(size, about_point=ORIGIN).shift(point(x, y))


def roots(x, y):
    return VGroup(
        path([(x, y), (x + 0.07, y - 0.48), (x - 0.09, y - 0.98)], GREEN, 4),
        path([(x + 0.04, y - 0.28), (x - 0.23, y - 0.57), (x - 0.36, y - 0.83)], GREEN, 3),
        path([(x + 0.06, y - 0.46), (x + 0.29, y - 0.66), (x + 0.33, y - 0.84)], GREEN, 3),
    )


def person(x, y, size=1):
    head = Circle(radius=0.155, fill_color=TEXT, fill_opacity=1, stroke_width=0).shift(UP * 0.57)
    body = silhouette([(-0.16, 0.39), (0.14, 0.38), (0.21, -0.12), (-0.18, -0.14)], TEXT)
    limbs = VGroup(
        line((0.10, 0.27), (0.52, 0.11), TEXT, 5),
        line((-0.10, 0.26), (-0.34, 0.05), TEXT, 5),
        line((-0.10, -0.09), (-0.24, -0.57), TEXT, 6),
        line((0.11, -0.09), (0.28, -0.57), TEXT, 6),
    )
    return VGroup(head, body, limbs).scale(size, about_point=ORIGIN).shift(point(x, y))


def house(x, y):
    walls = silhouette([(-0.51, -0.44), (0.51, -0.44), (0.51, 0.16), (-0.51, 0.16)],
                       "#793D41", RED)
    roof = silhouette([(-0.65, 0.16), (0, 0.57), (0.65, 0.16)], RED)
    window = Square(0.22, stroke_width=0, fill_color="#563038", fill_opacity=1).shift(DOWN * 0.12)
    building = VGroup(walls, roof, window).shift(point(x, y))
    return building, window


def vessel(x, y, color, width=0.68, height=0.43):
    return silhouette([(-width / 2, height / 2), (width / 2, height / 2),
                       (width * 0.36, -height / 2), (-width * 0.36, -height / 2)],
                      "#35414B", color, 4).shift(point(x, y))


def boat(x, y):
    return VGroup(
        vessel(x, y, TEXT, width=2.05, height=0.43),
        line((x - 0.1, y + 0.8), (x + 0.45, y + 0.22), TEXT, 4),
        line((x - 0.1, y + 0.8), (x - 0.39, y + 0.22), TEXT, 4),
    )


def river(close=False):
    """The two views of the river, shared by all scenes in each view."""
    surface = 2.24 if close else 1.14
    water = silhouette([(-6.55, surface), (6.55, surface), (6.55, -3.3), (-6.55, -3.3)], WATER)
    shallow = silhouette([(-6.55, surface), (6.55, surface), (6.55, surface - 0.47),
                          (2.5, surface - 0.68), (-1.8, surface - 0.52), (-6.55, surface - 0.72)],
                         SHALLOWS)
    bed = silhouette([(-6.55, -3.43), (6.55, -3.43), (6.55, -2.82), (3.2, -2.95),
                      (0.4, -2.82), (-3.0, -2.95), (-6.55, -2.64)], BED)
    waterline = VGroup(
        line((-6.5 if close else -2.02, surface), (6.55, surface), PALE_WATER, 3),
        line((1.55, surface - 0.24), (3.0, surface - 0.24), PALE_WATER, 2),
        line((4.08, surface - 0.31), (5.48, surface - 0.31), PALE_WATER, 2),
    )
    landscape = VGroup(water, shallow, bed, waterline)
    if not close:
        bank = silhouette([(-6.55, 1.14), (-6.55, 1.94), (-4.15, 1.94),
                           (-2.77, 1.67), (-2.02, 1.14)], BANK)
        landscape.add(bank)
    return landscape


def marsh():
    stems = VGroup(*[
        grass(x, y, scale)
        for x, y, scale in [(-6.05, 1.92, 1.13), (-5.53, 1.86, 0.85),
                            (-4.94, 1.92, 1.2), (-4.41, 1.91, 0.94),
                            (-3.82, 1.84, 0.97), (-3.29, 1.73, 0.73)]
    ])
    root_beds = VGroup(*[roots(x, 1.18) for x in (-6.05, -5.42, -4.92, -4.38, -3.82, -3.30)])
    return stems, root_beds


def native_school():
    return VGroup(fish(GOLD, -1.35, -0.34, 0.79),
                  fish(GOLD, 0.46, -1.4, 0.76),
                  fish(GOLD, 2.11, -0.47, 0.72))


def river_prey():
    return VGroup(crab(-5.18, -0.58, 0.79), crab(-4.48, -1.56, 0.7),
                  fish(TEAL, -3.85, -0.79, 0.38),
                  fish(TEAL, -3.18, -1.45, 0.33))


def invaders():
    return VGroup(fish(BLUE, -1.70, 0.45, 0.76), fish(BLUE, 1.45, 0.31, 0.74),
                  fish(BLUE, 2.67, -1.58, 0.68))


def release_person():
    return person(-2.87, 2.13, 0.87)


def arrow(a, b, color=TEXT, angle=0):
    if angle:
        return CurvedArrow(point(*a), point(*b), angle=angle, color=color, stroke_width=5, tip_length=0.22)
    return Arrow(point(*a), point(*b), buff=0, color=color, stroke_width=5, tip_length=0.22)


def draw_flow(scene, item, points, run_time):
    """Follow the same route as the water, feeding or food-web effect shown."""
    scene.play(MoveAlongPath(item, path(points, TEAL)), run_time=run_time, rate_func=linear)


def bar_fill(frame, color, level, vertical):
    inset = 0.12
    width = frame.width - 2 * inset
    height = frame.height - 2 * inset
    if vertical:
        height *= level
    else:
        width *= level
    fill = Rectangle(width=width, height=height, stroke_width=0, fill_color=color, fill_opacity=0.91)
    if vertical:
        return fill.move_to(point(frame.get_x(), frame.get_bottom()[1] + inset + height / 2))
    return fill.move_to(point(frame.get_left()[0] + inset + width / 2, frame.get_y()))


def population_bar(name, color, level, x, y=-0.59, vertical=True, tag=True):
    width, height = (1.60, 2.85) if vertical else (2.87, 0.61)
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.11, color=GREY,
                             stroke_width=2.7, fill_color=BG, fill_opacity=0.98).move_to(point(x, y))
    fill = bar_fill(frame, color, level, vertical)
    side = DOWN if vertical else UP
    label = place_label(T(name, 28, color, weight=BOLD), frame, dirs=(side,), buff=0.18)
    bar = VGroup(frame, fill, label)
    if tag:
        bar.add(T("schematic", 28, TEXT).next_to(label, DOWN, buff=0.14))
    bar.frame, bar.fill, bar.concept_color, bar.vertical = frame, fill, color, vertical
    return bar


def change_bar(bar, new_level):
    return Transform(bar.fill, bar_fill(bar.frame, bar.concept_color, new_level, bar.vertical))


def response_bars(levels):
    return VGroup(*[
        population_bar(name, color, level, x)
        for (name, color, x), level in zip(
            [("Blue catfish", BLUE, -5.03), ("Shared prey", TEAL, -2.53), ("Crabs", TEAL, 0),
             ("Small fish", TEAL, 2.53), ("White catfish", GOLD, 5.03)], levels
        )
    ])


def food_pool(count=6, emphasized=False):
    color = POOL_AT_PREDICTION if emphasized else "#204A56"
    pool = RoundedRectangle(width=4.54, height=3.35, corner_radius=0.46,
                            color=TEAL, stroke_width=4.5, fill_color=color, fill_opacity=1)
    pool.move_to(point(0, -0.32))
    items = VGroup(
        fish(TEAL, -1.22, 0.48, 0.48), crab(0, 0.49, 0.81),
        fish(TEAL, 1.22, 0.39, 0.44, left=True), crab(-0.98, -0.91, 0.75),
        fish(TEAL, 0.14, -0.90, 0.50), fish(TEAL, 1.14, -0.93, 0.43, left=True),
    )
    return pool, items[:count]


def feeding_scene(count=6, emphasized=False):
    landscape = river(close=True)
    pool, items = food_pool(count, emphasized)
    blue = fish(BLUE, -4.78, -0.65, 1.23)
    white_x = WHITE_AT_PREDICTION_X if emphasized else 4.78
    white = fish(GOLD, white_x, -0.65, 1.23, left=True)
    pool_label = T("Shared prey", 31, TEAL, weight=BOLD).move_to(point(0, 1.72))
    scope = scope_tag(size=28, color=TEXT).shift(LEFT * 0.17 + UP * 0.16)
    return landscape, pool, items, blue, white, pool_label, scope


def feeding_arrows():
    return VGroup(arrow((-2.98, -0.55), (-2.43, -0.66), BLUE, 0.26),
                  arrow((2.98, -0.55), (2.43, -0.66), GOLD, -0.26))


def prediction_question():
    card = question_card(PREDICTION, **PREDICTION_CARD)
    backing = SurroundingRectangle(card.question, buff=0.18, corner_radius=0.13,
                                   fill_color="#234250", fill_opacity=1,
                                   stroke_color=PALE_WATER, stroke_width=2.3)
    card.add_to_back(backing)
    return card


def prediction_bar(level):
    return population_bar("Blue catfish", BLUE, level, -4.85, 1.0, vertical=False, tag=False)


def paused_scene():
    """The exact settled frame used on both sides of the silent cut."""
    return VGroup(*feeding_scene(4, emphasized=True)), prediction_bar(0.52), prediction_question()


class S00Hook(SpokenScene):
    def construct(self):
        stems, root_beds = marsh()
        people = release_person()
        blue, white = invaders()[0], native_school()[0]
        a = population_bar("Blue catfish", BLUE, 0.24, 2.64)
        b = population_bar("White catfish", GOLD, 0.74, 5.14)
        question = question_card("How can one choice send\npopulations in opposite directions?",
                                 y=2.94, color=TEXT, size=30, left=-2.50, max_w=7.8)
        release = arrow((-2.34, 2.21), (-1.58, 1.03), BLUE, -0.35)
        self.add(river(), stems, root_beds)
        self.at("how can one")
        self.play(FadeIn(question), FadeIn(people), run_time=0.80)
        self.at("human choice")
        self.play(Create(release), run_time=0.86)
        self.at("river population")
        self.play(FadeIn(a), FadeIn(b), run_time=0.67)
        self.at("rise while another", lead=0.08)
        self.play(change_bar(a, 0.81), change_bar(b, 0.34), run_time=2.22)
        self.at("watch one virginia")
        self.play(FadeOut(question), FadeOut(release), run_time=0.66)
        self.play(FadeIn(blue, shift=DOWN * 0.28), run_time=0.94)
        self.at("change who lives")
        self.play(FadeOut(a), FadeOut(b), FadeOut(people), FadeIn(white), run_time=0.82)
        self.at("each population can use", lead=0.46)
        fry = river_prey()[2]
        self.play(FadeIn(fry), run_time=0.42)
        draw_flow(self, fry, [(-3.85, -0.79), (-3.0, -0.79), (-2.14, -0.79)], 1.45)
        self.finish()


class S01Title(TitleCard):
    LESSON = "People Change Habitats"
    TITLE = "One Change, Many Ripples"

    def construct(self):
        stems, root_beds = marsh()
        blue, white = invaders()[0], native_school()[0]
        fry = river_prey()[2].move_to(point(-2.14, -0.79))
        title = T(self.TITLE, 54, TEXT, font=TITLE_FONT).move_to(point(1.58, 2.72))
        self.add(river(), stems, root_beds, blue, white, fry)
        self.play(FadeIn(title), fry.animate.shift(RIGHT * 0.34 + DOWN * 0.22), run_time=7 / 15)
        self.play(fry.animate.shift(RIGHT * 0.53), run_time=1, rate_func=linear)
        self.play(FadeOut(title), fry.animate.shift(RIGHT * 0.30), run_time=8 / 15)


class S02World(SpokenScene):
    def construct(self):
        stems, root_beds = marsh()
        prey = river_prey()
        crabs, fry = prey[:2], prey[2:].shift(LEFT * 2.22 + DOWN * 1.05)
        school = native_school()
        edge = line((-6.52, 1.96), (-4.18, 1.96), GREEN, 5)
        self.add(river().set_z_index(-2), stems)
        self.at("start with one")
        self.play(Create(edge), run_time=1.38)
        self.at("green marsh plants")
        shelter = SurroundingRectangle(root_beds, corner_radius=0.17, buff=0.15,
                                       stroke_width=0, fill_color=GREEN, fill_opacity=0.29)
        self.play(FadeOut(edge), GrowFromEdge(shelter, UP), run_time=1.2)
        self.play(LaggedStart(*[Create(r) for r in root_beds], lag_ratio=0.15),
                  run_time=1.51)
        self.at("teal crabs and")
        self.play(FadeIn(crabs, shift=UP * 0.24), FadeOut(shelter), run_time=0.7)
        self.play(FadeIn(fry, shift=RIGHT * 0.20), run_time=0.66)
        self.play(fry.animate.shift(RIGHT * 0.73), run_time=1.25)
        self.at("gold white catfish")
        self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.64) for f in school], lag_ratio=0.29),
                  run_time=2.36)
        self.at("all the white")
        bracket = VGroup(line((-2.14, -1.94), (2.95, -1.94), GOLD, 4),
                         line((-2.14, -1.94), (-2.14, -1.71), GOLD, 4),
                         line((2.95, -1.94), (2.95, -1.71), GOLD, 4))
        label = place_label(T("One population: white catfish", 31, GOLD), bracket, dirs=(DOWN,), buff=0.15)
        population = SurroundingRectangle(school, corner_radius=0.18, buff=0.14, stroke_width=0,
                                          fill_color=GOLD, fill_opacity=0.23).set_z_index(-1)
        self.play(GrowFromEdge(population, LEFT), Create(bracket), run_time=1.3)
        self.at("one population")
        self.play(FadeIn(label), run_time=0.74)
        self.at("the shoreline shelters")
        self.play(FadeOut(label), FadeOut(bracket), FadeOut(population),
                  crabs.animate.shift(UP * 0.46 + LEFT * 0.37),
                  run_time=1.45)
        self.at("moving water carries")
        fry_x, fry_y, _ = fry.get_center()
        draw_flow(self, fry, [(fry_x, fry_y), (fry_x + 1.13, fry_y + 0.07),
                              (fry_x + 1.49, fry_y + 1.05)], 1.8)
        self.finish()


class S03People(SpokenScene):
    def construct(self):
        stems, root_beds = marsh()
        school = native_school()
        gather, draw = person(-4.24, 2.50, 0.93), release_person()
        building, window = house(-5.87, 2.39)
        catch = VGroup(vessel(-3.65, 2.54, GOLD), fish(GOLD, -3.65, 2.66, 0.21))
        bucket = vessel(-2.2, 0.89, PALE_WATER, width=0.48)
        food = arrow((-3.57, -0.59), (-3.66, 2.12), TEAL, 0.35)
        water = arrow((-2.65, -0.44), (-2.20, 0.57), PALE_WATER, -0.24)
        energy = arrow((-5.69, 0.58), (-5.92, 1.86), TEXT, 0.30)
        labels = VGroup(
            boxed_label("Food", TEXT, size=30).move_to(point(0.30, 2.67)),
            boxed_label("Water", TEXT, size=30).move_to(point(2.48, 2.67)),
            boxed_label("Energy", TEXT, size=30).move_to(point(4.69, 2.67)),
        )
        prey = river_prey()
        prey[:2].shift(UP * 0.46 + LEFT * 0.37)
        self.add(river(), stems, root_beds, prey, school)
        self.at("people belong inside")
        self.play(LaggedStart(FadeIn(gather), FadeIn(draw), FadeIn(building), lag_ratio=0.30), run_time=2.8)
        self.at("depend on it", lead=0.32)
        self.play(Create(food), FadeIn(catch), FadeIn(labels[0]), run_time=0.85)
        self.at("water energy", lead=0.18)
        self.play(Create(water), FadeIn(bucket), FadeIn(labels[1]), run_time=0.69)
        self.at("energy and other", lead=0.05)
        self.play(Create(energy), window.animate.set_fill(YELLOW), FadeIn(labels[2]),
                  FadeOut(water, rate_func=squish_rate_func(smooth, 0, 0.26)),
                  bucket.animate.move_to(point(-2.20, 1.61)),
                  run_time=1.76)
        self.at("their choices can")
        self.play(FadeOut(food), FadeOut(energy), FadeOut(labels),
                  bucket.animate.move_to(point(-2.20, 2.12)), run_time=1.05)
        self.at("habitat available resources", lead=0.1)
        habitat = SurroundingRectangle(VGroup(root_beds, prey), color=GREEN,
                                       stroke_width=4, corner_radius=0.22, buff=0.21)
        self.play(Create(habitat), run_time=1.5)
        self.at("which species are present")
        newcomer_preview = fish(BLUE, 3.90, 0.24, 0.76)
        self.play(FadeIn(newcomer_preview, shift=RIGHT * 0.55), run_time=1.28)
        self.at("a habitat is")
        definition = boxed_label("Habitat = needs met here", GREEN, size=34).move_to(point(1.76, 2.68))
        self.play(FadeOut(newcomer_preview), FadeIn(definition), run_time=0.79)
        self.at("finds the food")
        sheltering = prey[0]
        draw_flow(self, sheltering, [(-5.55, -0.12), (-5.68, -0.03), (-5.83, 0.10)], 2.05)
        self.finish()


class S04Release(SpokenScene):
    def construct(self):
        stems, root_beds = marsh()
        newcomer, second, third = invaders()
        p = release_person()
        bucket = vessel(-2.2, 2.12, TEXT, width=0.53)
        bar = population_bar("Blue catfish", BLUE, 0.21, 4.93)
        steps = VGroup(*[
            boxed_label(text, color, size=30, pad=0.19)
            for text, color in [("Brought here", BLUE), ("Spreads", BLUE), ("Causes harm", RED)]
        ]).arrange(RIGHT, buff=0.30).move_to(point(2.29, 2.73))
        title = T("Invasive", 47, TEXT, weight=BOLD).move_to(point(1.88, -2.49))
        self.add(river(), stems, root_beds, p, bucket, river_prey(), native_school())
        self.at("now people release")
        self.play(Rotate(bucket, -1.22), run_time=0.76)
        newcomer.move_to(point(-2.19, 1.72)).set_opacity(0)
        self.add(newcomer)
        self.play(newcomer.animate.move_to(point(-1.70, 0.45)).set_opacity(1), run_time=1.42)
        self.at("these fish came")
        self.play(FadeIn(steps[0]), FadeIn(bar), run_time=0.92)
        self.play(newcomer.animate.move_to(point(-0.86, 0.52)), run_time=2.0)
        self.at("here they spread", lead=0.40)
        self.play(FadeIn(steps[1]), FadeIn(second, shift=RIGHT * 0.44),
                  change_bar(bar, 0.69), run_time=0.92)
        self.at("cause harm", lead=0.05)
        self.play(FadeIn(steps[2]), run_time=0.65)
        self.at("they are invasive", lead=0.02)
        self.play(FadeIn(title), run_time=0.76)
        self.at("being new is")
        self.play(LaggedStart(*[Indicate(step.box, color=step.box.get_color(), scale_factor=1.05)
                                for step in steps], lag_ratio=0.34),
                  FadeIn(third, shift=RIGHT * 0.60), change_bar(bar, 0.83), run_time=1.65)
        self.finish()


class S05Share(SpokenScene):
    def construct(self):
        landscape, pool, items, blue, white, pool_label, scope = feeding_scene()
        top_fish_start = items[0].get_center()
        crab_start = items[1].get_center()
        pool.set_fill("#193C46")
        incoming_blue, incoming_white = feeding_arrows()
        plant = grass(-5.12, -2.90, 0.90)
        self.add(landscape, pool, blue, plant, items)
        self.at("blue catfish eat")
        self.play(blue.animate.shift(RIGHT * 0.27), run_time=1.12)
        self.at("plants and animals")
        self.play(Create(incoming_blue), run_time=1.02)
        self.at("including fish and")
        self.play(items[0].animate.shift(LEFT * 0.28 + DOWN * 0.20),
                  items[1].animate.shift(DOWN * 0.25), run_time=1.69)
        self.play(blue.animate.shift(LEFT * 0.27), run_time=0.72)
        self.at("scientists report")
        self.play(FadeIn(white, shift=LEFT * 0.48), run_time=0.85)
        self.at("eat similar prey")
        self.play(Create(incoming_white), run_time=1.0)
        self.at("the same limited resource")
        self.play(pool.animate.set_fill("#265966"), FadeIn(pool_label), FadeIn(scope), run_time=1.48)
        self.at("they may compete")
        competition = caption("Same limited food → possible competition", size=32, y=-2.66).set_x(0)
        self.play(FadeIn(competition), run_time=0.68)
        self.at("without a fight", lead=0.33)
        self.play(blue.animate.shift(RIGHT * 0.36), white.animate.shift(LEFT * 0.36),
                  FadeOut(items[5], shift=RIGHT * 1.90), FadeOut(incoming_blue),
                  FadeOut(incoming_white), run_time=1.70)
        self.at("one fish can")
        refill = items[5].copy().move_to(point(1.14, -0.93))
        self.play(FadeIn(refill, shift=LEFT * 0.40), run_time=0.60)
        self.play(FadeOut(refill, shift=LEFT * 0.25), FadeOut(items[4], shift=LEFT * 0.16),
                  blue.animate.shift(LEFT * 0.36), white.animate.shift(RIGHT * 0.36), run_time=1.78)
        self.play(FadeOut(competition), FadeOut(plant),
                  items[0].animate.move_to(top_fish_start),
                  items[1].animate.move_to(crab_start),
                  pool.animate.set_fill("#204A56"), run_time=0.55)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        landscape, pool, items, blue, white, pool_label, scope = feeding_scene(4)
        self.add(landscape, pool, items, blue, white, pool_label, scope)
        blue_arrow, white_arrow = feeding_arrows()
        bar = prediction_bar(0.26)
        self.at("both catfish now")
        self.play(LaggedStart(Create(blue_arrow), Create(white_arrow), lag_ratio=0.30),
                  run_time=1.42)
        self.at("teal prey pool")
        self.play(pool.animate.set_fill(POOL_AT_PREDICTION), FadeIn(bar), run_time=1.31)
        self.at("if the blue")
        self.play(change_bar(bar, 0.52), run_time=2.05)
        self.at("what do you predict", lead=0.12)
        self.play(FadeOut(blue_arrow), FadeOut(white_arrow), run_time=0.43)
        self.play(FadeIn(prediction_question()), run_time=1.05)
        self.at("white catfish", lead=0.08)
        self.play(white.animate.set_x(WHITE_AT_PREDICTION_X), run_time=1.80,
                  rate_func=rate_functions.ease_in_cubic)
        self.finish()


class S07Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*paused_scene())
        self.wait(4.5)


class S08Reveal(SpokenScene):
    def construct(self):
        landscape, pool, items, blue, white, pool_label, scope = feeding_scene(4, emphasized=True)
        bar = prediction_bar(0.52)
        more = VGroup(fish(BLUE, -4.16, -1.76, 0.57), fish(BLUE, -5.47, -1.68, 0.52))
        self.add(landscape, pool, items, blue, white, pool_label, scope, bar)
        self.at("more blue catfish")
        self.play(change_bar(bar, 0.88), FadeIn(more, shift=RIGHT * 0.72), run_time=1.65)
        self.at("the shared prey pool")
        down = arrow((0, -2.11), (0, -2.68), TEAL)
        may = T("may shrink", 30, TEAL, weight=BOLD).move_to(point(1.35, -2.42))
        narrower = pool.copy().stretch_to_fit_width(3.70)
        self.play(
            Transform(pool, narrower), Create(down), FadeIn(may),
            FadeOut(items[3], shift=LEFT * 2.47),
            more.animate.shift(RIGHT * 0.52),
            run_time=2.05,
        )
        self.at("less food may")
        self.play(white.animate.shift(LEFT * 0.55), run_time=1.66)
        self.at("a possible competition")
        possible = T("Possible pathway", 33, TEXT, weight=BOLD).move_to(point(0, 2.75))
        dotted = DashedLine(LEFT * 1.35, ORIGIN, color=TEXT, stroke_width=3)
        dotted.next_to(possible, LEFT, buff=0.24)
        dotted_right = DashedLine(ORIGIN, RIGHT * 1.05, color=TEXT, stroke_width=3)
        dotted_right.next_to(possible, RIGHT, buff=0.24)
        self.play(Create(dotted), Create(dotted_right), FadeIn(possible), run_time=1.92)
        self.at("not proof of")
        evidence = caption("Real population change needs evidence", size=30, y=-3.13).set_x(-0.75)
        self.play(FadeOut(down), FadeOut(may), FadeIn(evidence), run_time=1.10)
        self.play(white.animate.shift(RIGHT * 0.49), run_time=1.04)
        self.at("other habitat changes")
        shore = silhouette([(3.20, 3.13), (6.43, 3.13), (6.43, 2.22),
                            (3.67, 2.22)], "#623A3F")
        pressure = VGroup(arrow((4.08, 2.75), (3.55, 1.68), RED, 0.22),
                          arrow((5.83, 2.76), (5.37, 1.61), RED, -0.28))
        unknown = T("?", 40, RED, weight=BOLD).move_to(point(4.95, 2.72))
        self.play(FadeIn(shore), run_time=0.54)
        self.play(LaggedStart(*[Create(a) for a in pressure], lag_ratio=0.33),
                  FadeIn(unknown), run_time=1.72)
        self.finish()


def development():
    pad = silhouette([(-4.28, 1.12), (-4.28, 1.88), (-2.46, 1.88), (-1.76, 1.12)],
                     "#844443", RED, 3)
    building, _ = house(-3.44, 2.32)
    return VGroup(pad, building)


class S09Shore(SpokenScene):
    def construct(self):
        stems, root_beds = marsh()
        fill = development()
        prey = river_prey()
        self.add(river(), stems, root_beds, prey, native_school(), invaders())
        self.at("people also fill")
        self.play(FadeIn(fill, shift=LEFT * 1.12),
                  FadeOut(stems[4:]), FadeOut(root_beds[4:]), run_time=2.19)
        self.at("habitat disappears")
        lost = VGroup(line((-4.26, 0.87), (-4.26, 0.32), RED, 4),
                      line((-4.26, 0.32), (-2.92, 0.32), RED, 4),
                      line((-2.92, 0.32), (-2.92, 0.78), RED, 4))
        self.play(Create(lost), run_time=1.13)
        self.at("animals must move")
        self.play(prey[1].animate.shift(LEFT * 0.97 + DOWN * 0.46),
                  prey[2].animate.shift(RIGHT * 0.95 + DOWN * 0.77),
                  prey[3].animate.shift(RIGHT * 1.72 + DOWN * 0.54),
                  FadeOut(lost), run_time=2.17)
        self.at("runoff enters the water")
        runoff = path([(-2.22, 1.60), (-1.80, 1.14), (-0.88, 0.91),
                       (0.05, 0.81), (1.35, 0.77)], RED, 13)
        runoff.set_stroke(opacity=0.73)
        self.play(Create(runoff), run_time=1.60)
        self.at("extra fertilizer can")
        oxygen = ValueTracker(0.81)
        gauge = dial(oxygen, [4.76, -1.53, 0], 1.27, color=PALE_WATER)[:3]
        label = T("Oxygen", 31, TEXT, weight=BOLD).move_to(point(4.75, 0.09))
        schematic = T("schematic", 28, TEXT).move_to(point(4.75, -2.07))
        self.play(FadeIn(gauge), FadeIn(label), FadeIn(schematic), run_time=1.05)
        self.at("later lower oxygen")
        self.play(oxygen.animate.set_value(0.47), run_time=2.13)
        self.at("both changes may affect")
        self.play(Indicate(fill[0], scale_factor=1.025, color=RED),
                  oxygen.animate.set_value(0.43),
                  FadeOut(runoff), run_time=2.44)
        self.finish()


LEVELS_BEFORE = (0.36, 0.68, 0.60, 0.73, 0.63)
LEVELS_AFTER = (0.83, 0.46, 0.39, 0.64, 0.48)


def food_web():
    pool = RoundedRectangle(width=1.84, height=2.03, corner_radius=0.25,
                            color=TEAL, stroke_width=4, fill_color=POOL_AT_PREDICTION, fill_opacity=1)
    pool.move_to(point(-2.78, -0.99))
    shared = VGroup(pool, crab(-2.78, -0.53, 0.77), fish(TEAL, -2.72, -1.43, 0.52))
    consumers = VGroup(fish(BLUE, -0.1, -0.2, 0.78),
                       fish(GOLD, 0.02, -1.78, 0.80))
    connections = VGroup(arrow((-1.76, -0.67), (-0.90, -0.31), TEAL, 0.29),
                         arrow((-1.76, -1.45), (-0.90, -1.67), TEAL, -0.28))
    return shared, consumers, connections


def trace_flow(route, color):
    """A ripple marks the direction of an effect along a food-web arrow."""
    signal = Circle(radius=0.13, color=color, stroke_width=4).move_to(route.get_start())
    return Succession(
        Create(signal, run_time=0.18),
        MoveAlongPath(signal, route, rate_func=linear, run_time=0.63),
        FadeOut(signal, run_time=0.19),
    )


class S10Ripples(SpokenScene):
    def construct(self):
        stems, root_beds = marsh()
        bars = response_bars(LEVELS_BEFORE)
        fill = development()
        self.add(river(), fill, stems[:4], root_beds[:4])
        uncertainty = T("Local populations may change", 34, TEXT, weight=BOLD).move_to(point(1.76, 2.96))
        self.at("watch the whole river")
        self.play(LaggedStart(*[FadeIn(b) for b in bars], lag_ratio=0.26), run_time=2.82)
        self.at("blue catfish rise")
        self.play(change_bar(bars[0], LEVELS_AFTER[0]), run_time=1.85)
        self.at("shared prey and shoreline")
        self.play(change_bar(bars[1], LEVELS_AFTER[1]),
                  Indicate(fill[0], color=RED, scale_factor=1.025), run_time=1.86)
        self.at("crabs small fish")
        self.play(FadeIn(uncertainty),
                  LaggedStart(*[change_bar(b, l) for b, l in zip(bars[2:], LEVELS_AFTER[2:])],
                              lag_ratio=0.55), run_time=2.78)
        self.at("food web effects spread", lead=0.32)
        pool, consumers, connections = food_web()
        self.play(FadeOut(bars), run_time=0.45)
        self.play(FadeIn(pool), FadeIn(consumers), run_time=0.40)
        self.play(LaggedStart(*[Create(a) for a in connections], lag_ratio=0.34), run_time=0.76)
        self.play(*[trace_flow(route, TEAL) for route in connections], run_time=1.0)
        self.at("a change can reach")
        fisher = VGroup(vessel(4.27, 1.26, TEXT, width=2.22), person(3.92, 1.88, 0.79))
        catch = VGroup(vessel(4.65, 2.04, GOLD), fish(GOLD, 4.65, 2.18, 0.22))
        to_people = arrow((0.95, -1.59), (4.31, 1.69), GOLD, 0.39)
        self.play(FadeOut(uncertainty), FadeIn(fisher), FadeIn(catch), run_time=0.82)
        self.play(Create(to_people), run_time=0.94)
        self.play(trace_flow(to_people, GOLD), run_time=0.93)
        self.finish()


class S11Help(SpokenScene):
    def construct(self):
        stems, root_beds = marsh()
        pad = development()
        blues = invaders()
        self.add(river(), stems[:4], root_beds[:4], pad, blues)
        self.at("human actions can help")
        self.play(FadeOut(pad), run_time=2.27)
        self.at("restore habitat")
        restored_stems, restored_roots = stems[4:], root_beds[4:]
        self.play(LaggedStart(
            *[GrowFromEdge(g, DOWN) for g in restored_stems],
            *[Create(r) for r in restored_roots],
            lag_ratio=0.21,
        ), run_time=1.39)
        self.at("remove some invasive")
        fishing = boat(2.6, 1.28)
        self.play(FadeIn(fishing), run_time=0.55)
        draw_flow(self, blues[2], [(2.67, -1.58), (3.14, -0.38),
                                  (3.14, 0.43), (2.55, 1.28)], 1.75)
        self.play(FadeOut(blues[2]), FadeOut(fishing), run_time=0.43)
        self.at("how far each population")
        bars = response_bars(LEVELS_AFTER)
        self.play(FadeOut(blues[:2]), FadeIn(bars), run_time=0.70)
        self.play(change_bar(bars[0], 0.76), change_bar(bars[2], 0.44),
                  change_bar(bars[4], 0.53), run_time=1.08)
        self.at("a question to test")
        unknown = boxed_label("?", TEXT, size=92, pad=0.26).move_to(point(0, -0.52))
        self.play(FadeOut(bars), run_time=0.48)
        self.play(FadeIn(unknown), run_time=0.57)
        self.at("a model lets us")
        loop = Arc(radius=1.52, start_angle=-58 * DEGREES, angle=310 * DEGREES,
                   arc_center=point(0, -0.52), color=TEXT, stroke_width=5.5)
        loop.add_tip(tip_length=0.26)
        test = caption("Test a model", size=33, y=-2.79).set_x(0)
        self.play(Create(loop), FadeIn(test), run_time=2.11)
        self.finish()


class S12Rule(SpokenScene):
    def construct(self):
        stems, root_beds = marsh()
        bars = VGroup(population_bar("Blue catfish", BLUE, 0.46, -0.18),
                      population_bar("White catfish", GOLD, 0.62, 2.47),
                      population_bar("Shared prey", TEAL, 0.61, 5.06))
        self.add(river(), stems, root_beds, river_prey(), release_person())
        self.at("the rule to carry")
        self.play(LaggedStart(*[FadeIn(b) for b in bars], lag_ratio=0.27), run_time=2.18)
        self.at("when people change")
        rule = fit_text("Populations may rise or fall", max_w=8.8, size=38, min_size=30)
        rule.move_to(point(1.66, 2.80))
        self.play(FadeIn(rule), run_time=0.84)
        self.at("populations may rise", lead=0.28)
        self.play(change_bar(bars[0], 0.79), change_bar(bars[1], 0.40),
                  change_bar(bars[2], 0.52), run_time=2.42)
        self.at("the rule guides")
        self.play(FadeOut(rule), run_time=0.61)
        self.at("but evidence must show")
        lens = Circle(radius=0.40, color=TEXT, stroke_width=5).move_to(point(-4.56, -2.26))
        handle = line((-4.28, -2.54), (-3.97, -2.78), TEXT, 6)
        label = T("Real river evidence", 30, TEXT, weight=BOLD).move_to(point(-4.56, -3.12))
        self.play(Create(lens), Create(handle), run_time=1.12)
        self.play(FadeIn(label), run_time=1.04)
        self.finish()


class S13End(EndCard):
    LINE = "When people change an ecosystem, populations may rise or fall."
