"""Reading the River's Record, chapter 2 of People Change Habitats.

Chapter 1 palette: BLUE introduced blue catfish, GOLD native white catfish,
TEAL shared prey, GREEN shoreline habitat, RED human pressures, TEXT labels.
"""

import numpy as np
from bp_parts import *


# James River VIMS survey indexes, in the order printed in the lesson table.
YEARS = (1988, 1990, 1995, 2000, 2005, 2010, 2015, 2019, 2020, 2022)
BLUE_INDEX = (0.00, 0.00, 8.97, 17.44, 47.07, 16.45, 58.84, 317.77, 47.74, 54.42)
WHITE_INDEX = (0.20, 1.83, 1.31, 0.05, 0.15, 0.41, 0.20, 0.23, 0.32, 0.16)
BLUE_FIELD = "#203E50"
GOLD_FIELD = "#4B3B23"
TEAL_FIELD = "#173C42"
RED_FIELD = "#562C34"
QUESTION = "One point, or the full series?"
QUESTION_STYLE = dict(y=0.04, size=32, color=TEXT, left=0.28, max_w=5.8)
SOURCE_NOTE = "computed from lesson table"
TOW_START_X = -2.0
SORT_TALLY_Y = -1.76
OPENING_CURRENT_SHIFT = 1.4


def fish(color, scale=1, facing=RIGHT):
    """Chapter 1's catfish silhouette."""
    body = Ellipse(width=1.55, height=0.72, color=color, stroke_width=4,
                   fill_color=color, fill_opacity=0.30)
    tail = Polygon([-0.68, 0, 0], [-1.18, 0.42, 0], [-1.18, -0.42, 0],
                   color=color, stroke_width=4, fill_color=color, fill_opacity=0.24)
    eye = Dot([0.44, 0.12, 0], radius=0.055, color=TEXT)
    whiskers = VGroup(
        ArcBetweenPoints([0.67, -0.05, 0], [1.02, -0.24, 0], angle=-0.35,
                         color=color, stroke_width=2.5),
        ArcBetweenPoints([0.65, -0.10, 0], [0.96, -0.38, 0], angle=-0.35,
                         color=color, stroke_width=2.5),
    )
    cartoon = VGroup(tail, body, eye, whiskers).scale(scale)
    if facing[0] < 0:
        cartoon.flip(UP)
    return cartoon


def river():
    """Use the Chapter 1 cross-section at its original scale and position."""
    water = Rectangle(width=13.2, height=4.65, stroke_width=0, fill_color="#18384A",
                      fill_opacity=1).move_to([0, -0.55, 0])
    bed = Polygon([-6.6, -2.88, 0], [6.6, -2.88, 0], [6.6, -2.18, 0],
                  [3.6, -2.35, 0], [0.4, -2.08, 0], [-3.2, -2.32, 0], [-6.6, -2.08, 0],
                  color=GOLD, stroke_width=3, fill_color="#5A4930", fill_opacity=0.9)
    bank = Polygon([-6.6, 3.0, 0], [-3.85, 3.0, 0], [-3.25, 1.75, 0], [-6.6, 1.75, 0],
                   color=GREEN, stroke_width=3, fill_color="#26472E", fill_opacity=1)
    reeds = VGroup(*[
        Line([x, 1.78, 0], [x + 0.12 * (-1) ** i, 2.72 - 0.10 * (i % 3), 0],
             color=GREEN, stroke_width=6)
        for i, x in enumerate(np.linspace(-6.2, -3.7, 10))
    ])
    roots = VGroup(*[
        Line([x, 1.78, 0], [x + 0.16 * (-1) ** i, 0.20 - 0.12 * (i % 3), 0],
             color=GREEN, stroke_width=4)
        for i, x in enumerate(np.linspace(-6.0, -3.8, 8))
    ])
    world = VGroup(water, bed, bank, roots, reeds)
    world.bed, world.bank, world.roots, world.reeds = bed, bank, roots, reeds
    return world


def river_fish():
    blue = fish(BLUE, 0.78, LEFT).move_to([2.9, -0.45, 0])
    gold = fish(GOLD, 0.72).move_to([-1.8, 0.45, 0])
    return VGroup(blue, gold)


def river_currents():
    return VGroup(*[
        Line([x, y, 0], [x + 1.05, y, 0], color=TEAL, stroke_width=4).set_opacity(0.55)
        for x, y in ((-4.1, -1.55), (-3.0, -0.72), (-2.0, 0.10), (-1.0, 0.88))
    ])


def vessel(x):
    hull = Polygon([-1.05, 0, 0], [1.05, 0, 0], [0.64, -0.41, 0], [-0.70, -0.41, 0],
                   color=TEXT, stroke_width=4, fill_color=BLUE_FIELD, fill_opacity=1)
    cabin = RoundedRectangle(width=0.74, height=0.48, corner_radius=0.07,
                             color=TEXT, stroke_width=3, fill_color=BLUE_FIELD, fill_opacity=1)
    cabin.move_to([0.2, 0.25, 0])
    return VGroup(hull, cabin).shift([x, 2.05, 0])


def tow_net(scale=1, color=TEXT):
    mesh = Polygon([-1.22, -0.55, 0], [-1.22, 0.55, 0], [1.09, 0.13, 0],
                   [1.09, -0.13, 0], color=color, stroke_width=4,
                   fill_color=TEAL_FIELD, fill_opacity=0.75)
    seams = VGroup(*[
        Line([-1.2, y, 0], [1.09, y * 0.24, 0], color=color, stroke_width=1.8)
        for y in (-0.34, 0, 0.34)
    ])
    ribs = VGroup(*[
        Line([-1.22 + 2.31 * f, -0.55 + 0.42 * f, 0],
             [-1.22 + 2.31 * f, 0.55 - 0.42 * f, 0], color=color, stroke_width=1.8)
        for f in (0.22, 0.44, 0.66, 0.85)
    ])
    return VGroup(mesh, seams, ribs).flip(UP).scale(scale)


def sorting_trays():
    trays = VGroup()
    for color, x in ((BLUE, -4.35), (GOLD, -1.35)):
        tray = Polygon([-1.25, 0.60, 0], [1.25, 0.60, 0], [0.95, -0.66, 0], [-0.95, -0.66, 0],
                       color=color, stroke_width=4, fill_color=color, fill_opacity=0.14)
        animal = fish(color, 0.77).move_to([0, 0.05, 0])
        trays.add(VGroup(tray, animal).move_to([x, -0.79, 0]))
    return trays


def tally_row(color, x, y, count):
    return VGroup(*[
        Line([x + i * 0.25, y - 0.19, 0], [x + i * 0.25, y + 0.19, 0],
             color=color, stroke_width=5)
        for i in range(count)
    ])


def stations(color=TEXT):
    """Schematic river reach and sampling stations, without a geographic scale."""
    points = np.array([[-1.45, -1.55, 0], [-0.68, -1.03, 0], [-0.77, -0.34, 0],
                       [0.31, 0.25, 0], [0.16, 0.88, 0], [1.15, 1.57, 0]])
    channel = VMobject().set_points_smoothly(points)
    outer = channel.copy().set_stroke(TEAL, width=29, opacity=0.5)
    inner = channel.copy().set_stroke(BLUE_FIELD, width=21, opacity=1)
    dots = VGroup(*[Dot(p, radius=0.085, color=color) for p in points])
    return VGroup(outer, inner, dots)


def crossed_counter(x, y):
    animals = VGroup(fish(BLUE, 0.46), fish(GOLD, 0.46)).arrange(DOWN, buff=0.15)
    ring = Circle(radius=0.72, color=RED, stroke_width=4)
    slash = Line(ring.get_corner(DL) * 0.70, ring.get_corner(UR) * 0.70,
                 color=RED, stroke_width=6)
    return VGroup(ring, animals, slash).move_to([x, y, 0])


def backing(width, height, x, y, color, opacity=1):
    return Rectangle(width=width, height=height, stroke_width=0, fill_color=color,
                     fill_opacity=opacity).move_to([x, y, 0])


def data_panel(geometry, values, ymax, color, fill_color, heading, show_years=False, compact=False):
    x0, x1, y0, y1 = geometry
    field = Rectangle(width=x1 - x0 + 0.69, height=y1 - y0 + 0.20, stroke_width=0,
                      fill_color=fill_color, fill_opacity=1)
    field.move_to([(x0 + x1) / 2 + 0.035, (y0 + y1) / 2, 0])
    mid = 150 if ymax == 350 else 1
    top = 300 if ymax == 350 else 2
    ticks = (0, top) if compact else (0, mid, top)
    years = (1988, 2005, 2022) if show_years else ()
    axes = Plot(geometry, (YEARS[0], YEARS[-1]), (0, ymax), xticks=years, yticks=ticks,
                color=color, size=28)
    axes.axes.set_stroke(width=2, opacity=0.66)
    axes.ticks.set_stroke(width=2, opacity=0.66)
    for label in axes.tick_labels[:len(years)]:
        label.shift(DOWN * 0.11)
    for label in axes.tick_labels[len(years):]:
        label.shift(LEFT * 0.11)
    title = T(heading, 30, color, weight=BOLD).move_to([x0, y1 + 0.38, 0], aligned_edge=LEFT)
    points = [axes.pt(year, value) for year, value in zip(YEARS, values)]
    trace = VMobject(color=color, stroke_width=5).set_points_as_corners(points).set_z_index(1)
    dots = VGroup(*[Dot(p, radius=0.075, color=color) for p in points]).set_z_index(1)
    panel = VGroup(field, axes, title)
    panel.field, panel.axes, panel.title, panel.trace, panel.dots = field, axes, title, trace, dots
    panel.values, panel.series_color = values, color
    return panel


def survey(view="full", complete=True):
    """One calendar mapping per layout, shared by both species and rebuilt at each cut."""
    if view == "full":
        left, right = -5.6, 5.95
        blue_y, gold_y = (0.61, 2.98), (-2.56, -0.34)
    elif view == "left":
        left, right = -5.77, 0.02
        blue_y, gold_y = (0.51, 2.81), (-2.51, -0.44)
    else:
        left, right = -2.62, 2.05
        blue_y, gold_y = (1.58, 2.83), (-0.30, 0.69)
    blue = data_panel((left, right, *blue_y), BLUE_INDEX, 350, BLUE, BLUE_FIELD,
                      "Blue catfish survey index" if view != "river" else "Blue catfish index",
                      compact=view != "full")
    gold = data_panel((left, right, *gold_y), WHITE_INDEX, 2.15, GOLD, GOLD_FIELD,
                      "White catfish survey index" if view != "river" else "White catfish index",
                      show_years=view != "river", compact=view != "full")
    if complete:
        for panel in (blue, gold):
            panel.add(panel.trace, panel.dots)
    graphs = VGroup(blue, gold)
    graphs.blue, graphs.gold = blue, gold
    return graphs


def divider(text="separate scales"):
    label = T(text, 28, TEXT).move_to([2.75, 0.03, 0])
    border = Line([-0.07, 0.03, 0], [1.12, 0.03, 0], color=GREY, stroke_width=2)
    return VGroup(border, label)


def callout(panel, index, radius=0.16):
    return Circle(radius=radius, color=panel.series_color, stroke_width=5).move_to(panel.dots[index]).set_z_index(2)


def prediction_marks(graphs):
    peak = graphs.blue.dots[7]
    ring = Circle(radius=0.28, color=TEXT, stroke_width=4).move_to(peak)
    dot = Dot(peak.get_center(), radius=0.13, color=BLUE)
    year = place_label(M("2019", 30, TEXT), ring, dirs=(UP,), buff=0.20)
    return VGroup(ring, dot, year).set_z_index(2)


def dim_series(graphs):
    for panel in (graphs.blue, graphs.gold):
        panel.trace.set_stroke(opacity=0.48)
        panel.dots.set_opacity(0.48)


def prediction_band():
    return backing(6.30, 0.55, 3.36, 0.04, "#315064")


def reading_window(panel, i, width=1.50):
    x0, x1 = panel.axes.x0, panel.axes.x1
    x = np.clip(panel.dots[i].get_x(), x0 + width / 2, x1 - width / 2)
    y0, y1 = panel.axes.y0, panel.axes.y1
    return backing(width, y1 - y0, x, (y0 + y1) / 2, panel.series_color, 0.33).set_z_index(0.5)


def show_segment(scene, panel, window, start, stop, seconds, positions, label_size=28):
    """Reveal measured points and straight segments in calendar order."""
    step = seconds / (stop - start + 1)
    for i in range(start, stop + 1):
        point = panel.dots[i]
        point.set_z_index(1)
        marks = [GrowFromCenter(point), Transform(window, reading_window(panel, i))]
        if i:
            line = Line(panel.dots[i - 1].get_center(), point.get_center(), color=panel.series_color, stroke_width=5)
            marks.insert(0, Create(line.set_z_index(1)))
        x, y = positions[i - start]
        number = M(f"{panel.values[i]:.2f}", label_size, TEXT).move_to([x, y, 0]).set_z_index(2)
        scene.play(AnimationGroup(*marks, lag_ratio=0.12), run_time=step)
        scene.add(number)


def time_bracket(graphs):
    x0, x1 = graphs.gold.axes.x0, graphs.gold.axes.x1
    label = T("use the full series", 32, TEXT, weight=BOLD).move_to([(x0 + x1) / 2, -3.51, 0])
    left = Line([x0, -3.40, 0], [label.get_left()[0] - 0.28, -3.40, 0], color=TEXT, stroke_width=3)
    right = Line([label.get_right()[0] + 0.28, -3.40, 0], [x1, -3.40, 0], color=TEXT, stroke_width=3)
    ends = VGroup(*[Line([x, -3.40, 0], [x, -3.24, 0], color=TEXT, stroke_width=3)
                    for x in (x0, x1)])
    return VGroup(left, right, ends, label)


def comparison_bar(label, color, x0, x1, y):
    bar = Line([x0, y, 0], [x1, y, 0], color=color, stroke_width=4)
    ends = VGroup(*[Line([x, y - 0.1, 0], [x, y + 0.1, 0], color=color, stroke_width=4)
                    for x in (x0, x1)])
    text = T(label, 30, TEXT).next_to(bar, UP, buff=0.18)
    return VGroup(bar, ends, text)


class S00Hook(SpokenScene):
    def construct(self):
        world = river()
        animals = river_fish()
        currents = river_currents()
        lens = VGroup(Circle(radius=0.65, color=TEXT, stroke_width=5),
                      Line([0.46, -0.46, 0], [1.14, -1.14, 0], color=TEXT, stroke_width=8))
        lens.move_to([-1.48, 0.66, 0])
        murk = Rectangle(width=7.2, height=3.8, stroke_width=0, fill_color="#765836",
                         fill_opacity=0.76).move_to([2.35, -0.10, 0])
        question = question_card("How can we tell if the populations changed?",
                                 y=2.94, color=TEXT, size=35, left=-3.25, max_w=9.05)
        self.add(world, currents, animals)
        self.at("followed ripples")
        self.play(currents.animate.shift(RIGHT * OPENING_CURRENT_SHIFT),
                  animals[0].animate.shift(LEFT * 0.66), animals[1].animate.shift(RIGHT * 0.76),
                  run_time=3.15, rate_func=linear)
        self.at("How can scientists")
        self.play(Create(lens), FadeIn(question), run_time=1.0)
        self.at("whether real blue")
        self.play(lens.animate.shift(RIGHT * 3.0), animals[0].animate.shift(LEFT * 0.48 + DOWN * 0.45),
                  animals[1].animate.shift(RIGHT * 1.28 + DOWN * 0.25), run_time=3.65, rate_func=linear)
        self.at("the river's record")
        self.play(lens.animate.shift(UP * 0.62 + RIGHT * 1.08), FadeOut(question), run_time=2.75)
        self.at("Murky water hides")
        label = T("murky water", 31, TEXT).move_to([2.3, -1.21, 0])
        self.play(FadeIn(murk), animals.animate.set_opacity(0.13), run_time=1.1)
        self.play(FadeOut(lens), FadeIn(label), run_time=0.65)
        self.finish()


class S01Title(TitleCard):
    LESSON = "People Change Habitats"
    TITLE = "Reading the River's Record"

    def construct(self):
        world = river()
        boat_glide = 0.18
        boat = vessel(TOW_START_X - boat_glide)
        title = T(self.TITLE, 52, TEXT, font=TITLE_FONT).move_to([0.75, 3.24, 0])
        lesson = T(self.LESSON, 28, TEXT).move_to([0.75, 2.51, 0])
        currents = river_currents().shift(RIGHT * OPENING_CURRENT_SHIFT)
        self.add(world, currents, boat)
        self.play(FadeIn(title), FadeIn(lesson), boat.animate.shift(RIGHT * boat_glide * 4 / 30),
                  run_time=4 / 15, rate_func=linear)
        self.play(boat.animate.shift(RIGHT * boat_glide * 21 / 30), run_time=21 / 15, rate_func=linear)
        self.play(FadeOut(title), FadeOut(lesson), boat.animate.shift(RIGHT * boat_glide * 5 / 30),
                  run_time=5 / 15, rate_func=linear)


class S02Tow(SpokenScene):
    def construct(self):
        world, boat = river(), vessel(TOW_START_X)
        net = tow_net().move_to([-4.2, -1.59, 0])
        cable = Line(net.get_right() + LEFT * 0.10, [-2.96, 1.94, 0], color=TEXT, stroke_width=3)
        rig = VGroup(boat, net, cable)
        map_bg = RoundedRectangle(width=4.0, height=4.35, corner_radius=0.22, stroke_width=0,
                                  fill_color=TEAL_FIELD, fill_opacity=1).move_to([4.38, -0.12, 0])
        map_art = stations().move_to([4.38, -0.48, 0])
        map_label = T("Survey stations", 30, TEXT).move_to([4.38, 1.60, 0])
        agency = T("Virginia Institute of Marine Science", 33, TEXT).move_to([0.0, 3.34, 0])
        self.add(world, boat)
        self.at("Virginia Institute")
        self.play(FadeIn(agency), run_time=0.55)
        self.at("repeat bottom toes")
        self.play(Create(cable), FadeIn(net), run_time=0.95)
        self.at("many places")
        self.play(FadeIn(map_bg), Create(map_art[0]), Create(map_art[1]), run_time=0.90)
        self.play(FadeIn(map_label), LaggedStart(*[GrowFromCenter(d) for d in map_art[2]], lag_ratio=0.35),
                  run_time=1.05)
        self.at("A boat pulls")
        self.play(rig.animate.shift(RIGHT * 2.02), FadeOut(agency), run_time=3.15, rate_func=linear)
        trays = sorting_trays()
        self.at("The catch is")
        self.play(FadeOut(cable), net.animate.shift(UP * 0.90), run_time=0.42)
        self.play(ReplacementTransform(net, trays), run_time=0.54)
        blue = tally_row(BLUE, -4.73, SORT_TALLY_Y, 4)
        gold = tally_row(GOLD, -1.59, SORT_TALLY_Y, 3)
        self.at("and counted")
        self.play(LaggedStart(*[Create(mark) for mark in (*blue, *gold)], lag_ratio=0.31), run_time=1.02)
        self.at("Repeating the method")
        self.play(FadeOut(VGroup(map_art, map_label)), run_time=0.30)
        clock = Circle(radius=0.62, color=TEXT, stroke_width=4).move_to([4.38, 0.82, 0])
        hand = Line(clock.get_center(), clock.get_center() + UP * 0.46, color=TEXT, stroke_width=5)
        loop = CurvedArrow([3.43, -1.15, 0], [5.31, -1.15, 0], angle=1.35, color=TEAL,
                           stroke_width=6, tip_length=0.22)
        repeat = T("Same tow method", 30, TEXT).move_to([4.38, -1.76, 0])
        self.play(Create(clock), Create(hand), run_time=0.58)
        self.play(Rotate(hand, -TAU, about_point=clock.get_center()), Create(loop),
                  FadeIn(repeat), run_time=2.2, rate_func=linear)
        self.finish()


class S03Index(SpokenScene):
    def construct(self):
        world, trays = river(), sorting_trays()
        blue_tally = tally_row(BLUE, -4.73, SORT_TALLY_Y, 4)
        gold_tally = tally_row(GOLD, -1.59, SORT_TALLY_Y, 3)
        reach = stations().move_to([-4.45, -0.27, 0])
        outline = DashedVMobject(RoundedRectangle(width=3.6, height=3.94, corner_radius=0.42)
                                 .move_to([-4.45, -0.28, 0]), num_dashes=32)
        outline.set_stroke(TEXT, width=2, opacity=0.72)
        area = T("Surveyed area", 30, TEXT).move_to([-4.45, 2.22, 0])
        calculation = boxed_label("Survey\ncalculation", TEAL, 32, box=(2.75, 1.35), min_size=28)
        calculation.move_to([0.04, 0.1, 0])
        year = T("One survey year", 32, TEXT).move_to([4.35, 2.22, 0])
        results = VGroup()
        for color, y, name in ((BLUE, 0.76, "Blue catfish index"), (GOLD, -0.64, "White catfish index")):
            dot = Dot([2.23, y, 0], radius=0.15, color=color)
            name = T(name, 30, color).next_to(dot, RIGHT, buff=0.24)
            tile = backing(4.92, 1.02, 4.03, y, BLUE_FIELD if color == BLUE else GOLD_FIELD)
            results.add(VGroup(dot, name, tile))
        self.add(world, trays, blue_tally, gold_tally)
        self.at("Those counts")
        self.play(FadeOut(trays), FadeOut(world.bed, world.bank, world.roots, world.reeds), run_time=0.32)
        self.play(FadeIn(reach), Create(outline), FadeIn(calculation.box), run_time=0.53)
        self.play(FadeIn(calculation.label), FadeIn(year), run_time=0.52)
        tally_targets = [(blue_tally, (0, 2, 3, 5), 0.23), (gold_tally, (1, 3, 4), -0.23)]
        self.at("survey index")
        self.play(*[
            mark.animate.move_to(reach[2][i].get_center() + shift * RIGHT)
            for tally, indexes, shift in tally_targets for mark, i in zip(tally, indexes)
        ], run_time=0.76)
        self.play(Transform(blue_tally, tally_row(BLUE, -2.53, 0.75, 4)), run_time=0.80)
        self.play(FadeOut(blue_tally, shift=RIGHT * 0.55), FadeIn(results[0][2]),
                  GrowFromCenter(results[0][0]), run_time=0.72)
        self.at("An index tracks")
        self.play(FadeIn(results[0][1]), Transform(gold_tally, tally_row(GOLD, -2.53, -0.61, 3)), run_time=0.95)
        self.play(FadeOut(gold_tally, shift=RIGHT * 0.55), FadeIn(results[1][2]),
                  GrowFromCenter(results[1][0]), run_time=0.72)
        self.play(FadeIn(results[1][1]), run_time=0.45)
        self.at("surveyed area")
        sampled_field = backing(3.52, 3.83, -4.45, -0.28, TEAL, 0.20)
        sampled_field.set_z_index(-0.5)
        world.set_z_index(-1)
        self.play(FadeIn(area), FadeIn(sampled_field), outline.animate.set_stroke(width=3), run_time=1.32)
        self.at("not a count")
        counter_panel = backing(4.92, 1.32, 4.03, -1.96, RED_FIELD)
        counter_icon = crossed_counter(2.27, -1.96).scale(0.82)
        counter_label = T("Whole-river count", 29, TEXT).move_to([4.63, -1.96, 0])
        self.play(FadeIn(counter_panel), GrowFromCenter(counter_icon), run_time=0.91)
        self.play(FadeIn(counter_label), run_time=0.66)
        self.at("consistent signal")
        self.play(FadeOut(counter_panel), FadeOut(counter_icon), FadeOut(counter_label), run_time=0.63)
        samples = VGroup(*[
            Dot(reach[2][i].get_center(), radius=0.20, color=TEAL)
            for i in (1, 3, 5)
        ])
        self.play(LaggedStart(*[GrowFromCenter(s) for s in samples], lag_ratio=0.46),
                  sampled_field.animate.set_fill(TEAL, opacity=0.42), run_time=2.45)
        self.finish()


class S04Separate(SpokenScene):
    def construct(self):
        world, animals = river(), river_fish()
        graphs = survey(complete=False)
        blue_name = T("Blue catfish", 31, BLUE).move_to([3.25, -1.15, 0])
        gold_name = T("White catfish", 31, GOLD).move_to([-1.9, -0.30, 0])
        self.add(world, animals)
        self.at("Keep blue catfish")
        self.play(animals[0].animate.shift(RIGHT * 0.55), FadeIn(blue_name), run_time=1.28)
        self.at("white catfish gold")
        self.play(animals[1].animate.shift(LEFT * 0.42), FadeIn(gold_name), run_time=1.22)
        self.at("matching the first")
        self.play(animals[0].animate.shift(LEFT * 1.08), animals[1].animate.shift(RIGHT * 0.85),
                  run_time=1.85, rate_func=linear)
        self.at("Build a separate trace")
        self.play(FadeOut(VGroup(world, animals, blue_name, gold_name)), run_time=0.47)
        self.play(FadeIn(graphs.blue.field), Create(graphs.blue.axes.axes),
                  FadeIn(graphs.blue.title), run_time=0.88)
        self.play(FadeIn(graphs.gold.field), Create(graphs.gold.axes.axes),
                  FadeIn(graphs.gold.title), FadeIn(graphs.gold.axes.tick_labels[:3]),
                  Create(graphs.gold.axes.ticks[:3]), run_time=0.88)
        first_record = VGroup(reading_window(graphs.blue, 0), reading_window(graphs.gold, 0))
        first_points = VGroup(graphs.blue.dots[0].copy(), graphs.gold.dots[0].copy()).set_z_index(1)
        self.play(FadeIn(first_record), LaggedStart(*[GrowFromCenter(p) for p in first_points], lag_ratio=0.35),
                  run_time=1.09)
        rule = divider()
        self.at("different math")
        ticks = VGroup(graphs.blue.axes.ticks, graphs.blue.axes.tick_labels)
        gold_y_ticks = VGroup(graphs.gold.axes.ticks[3:], graphs.gold.axes.tick_labels[3:])
        self.play(FadeIn(ticks, shift=UP * 0.13), FadeIn(gold_y_ticks, shift=DOWN * 0.13),
                  graphs.blue.field.animate.set_fill("#2C566C"), graphs.gold.field.animate.set_fill("#664C29"),
                  run_time=0.9)
        self.play(Create(rule[0]), FadeIn(rule[1]), run_time=0.76)
        self.at("Their heights cannot")
        arrow = DoubleArrow([5.27, -1.96, 0], [5.27, 2.72, 0], buff=0, color=GREY,
                            stroke_width=4, tip_length=0.19)
        slash = Line([4.95, 0.77, 0], [5.59, 1.20, 0], color=RED, stroke_width=7)
        self.play(FadeIn(arrow), FadeOut(first_record), run_time=0.62)
        self.play(Create(slash), run_time=0.47)
        self.play(FadeOut(VGroup(arrow, slash)), graphs.blue.field.animate.set_fill(BLUE_FIELD),
                  graphs.gold.field.animate.set_fill(GOLD_FIELD), run_time=1.68)
        self.finish()


class S05Series(SpokenScene):
    def construct(self):
        graphs = survey(complete=False)
        self.add(graphs, divider())
        blue, gold = graphs.blue, graphs.gold
        first_points = VGroup(blue.dots[0].copy(), gold.dots[0].copy()).set_z_index(1)
        self.add(first_points)
        blue_window = reading_window(blue, 0).set_fill(opacity=0)
        gold_window = reading_window(gold, 0).set_fill(opacity=0)
        self.add(blue_window, gold_window)
        self.at("full traces grow")
        show_segment(self, blue, blue_window, 0, 1, 2.23, [(-5.04, 1.07), (-4.60, 1.58)])
        self.at("blue index rises")
        show_segment(self, blue, blue_window, 2, 4, 2.62, [(-3.23, 1.02), (-1.52, 1.12), (0.17, 1.29)])
        self.at("jumps between years")
        late_step = 2.43 / 5
        show_segment(self, blue, blue_window, 5, 7, late_step * 3, [(1.82, 1.18), (3.02, 1.51), (3.97, 2.84)])
        show_segment(self, blue, blue_window, 8, 9, late_step * 2, [(4.59, 1.13), (5.74, 1.78)], label_size=26)
        self.at("white index is lower")
        show_segment(self, gold, gold_window, 0, 9, 3.10, [(-4.83, -2.28), (-4.12, -0.54), (-3.06, -0.86),
                                                         (-1.38, -1.92), (0.13, -1.90), (1.84, -1.74),
                                                         (3.29, -1.96), (4.50, -1.94), (5.21, -1.50), (5.64, -1.99)])
        self.at("Each dot is")
        one_year = callout(gold, 4, 0.17)
        source = scope_tag(SOURCE_NOTE, size=28, color=TEXT).shift(DOWN * 0.17)
        self.play(Create(one_year), Transform(gold_window, reading_window(gold, 4)),
                  FadeOut(blue_window), FadeIn(source), run_time=1.4)
        self.play(FadeOut(one_year), FadeOut(gold_window), run_time=0.92)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        graphs = survey()
        marks = prediction_marks(graphs)
        rule = divider()
        question = question_card(QUESTION, **QUESTION_STYLE)
        band = prediction_band().set_fill(BLUE_FIELD)
        self.add(graphs, rule)
        self.at("One blue point")
        blue, gold = graphs.blue, graphs.gold
        self.play(blue.trace.animate.set_stroke(opacity=0.48), gold.trace.animate.set_stroke(opacity=0.48),
                  blue.dots.animate.set_opacity(0.48), gold.dots.animate.set_opacity(0.48),
                  blue.field.animate.set_fill("#182B3B"), gold.field.animate.set_fill("#342B1E"),
                  GrowFromCenter(marks[1]), Create(marks[0]), run_time=1.55)
        self.play(FadeIn(marks[2]), run_time=0.53)
        self.at("Should that single point")
        self.play(FadeOut(rule), run_time=0.36)
        self.play(FadeIn(band), FadeIn(question), run_time=0.92)
        self.at("use the full series")
        full_history = backing(11.55, 2.30, 0.175, 1.795, BLUE, 0.20).set_z_index(0.5)
        blue.trace.set_z_index(1)
        blue.dots.set_z_index(1)
        marks.set_z_index(2)
        self.play(FadeIn(full_history), run_time=1.50)
        self.at("Make your prediction")
        self.play(FadeOut(full_history), band.animate.set_fill("#315064"),
                  Indicate(marks[0], color=BLUE, scale_factor=1.10), run_time=2.16, rate_func=linear)
        self.finish()


class S07Pause(PredictPause):
    """The locked 4.5-second pause holds the preceding shot still."""
    QUESTION = QUESTION
    CARD = QUESTION_STYLE

    def construct(self):
        graphs = survey()
        dim_series(graphs)
        graphs.blue.field.set_fill("#182B3B")
        graphs.gold.field.set_fill("#342B1E")
        self.add(graphs, prediction_marks(graphs), prediction_band(), question_card(self.QUESTION, **self.CARD))
        self.wait(self.narration_s)


class S08Reveal(SpokenScene):
    def construct(self):
        graphs = survey()
        dim_series(graphs)
        marks = prediction_marks(graphs)
        band = prediction_band()
        graphs.blue.field.set_fill("#182B3B")
        graphs.gold.field.set_fill("#342B1E")
        question = question_card(QUESTION, **QUESTION_STYLE)
        bracket = time_bracket(graphs)
        self.add(graphs, marks, band, question)
        self.at("Use the full series")
        self.play(FadeOut(question), FadeOut(band), marks[0].animate.scale(0.52),
                  graphs.blue.field.animate.set_fill(BLUE_FIELD), graphs.gold.field.animate.set_fill(GOLD_FIELD),
                  graphs.blue.trace.animate.set_stroke(opacity=1), graphs.gold.trace.animate.set_stroke(opacity=1),
                  graphs.blue.dots.animate.set_opacity(1), graphs.gold.dots.animate.set_opacity(1),
                  run_time=0.72, rate_func=linear)
        self.play(Create(bracket[0]), Create(bracket[1]), Create(bracket[2]), FadeIn(bracket[3]),
                  run_time=1.03)
        self.at("unusually high or low")
        early = callout(graphs.blue, 0, 0.12)
        sample_focus = reading_window(graphs.blue, 7, width=1.78)
        self.play(FadeIn(sample_focus), run_time=0.51)
        self.play(Transform(sample_focus, reading_window(graphs.blue, 0, width=1.78)),
                  Create(early), FadeOut(marks), run_time=1.43)
        self.at("A zero also means")
        empty = tow_net(0.70, BLUE).move_to([-4.44, 2.16, 0])
        explanation = T("None caught in\nthis survey", 28, TEXT, line_spacing=0.85).move_to([-1.79, 2.16, 0])
        inset = backing(5.65, 1.32, -2.71, 2.16, "#152A35")
        self.play(FadeOut(sample_focus), FadeIn(inset), Create(empty), Create(callout(graphs.blue, 1)),
                  run_time=1.02)
        self.at("none were caught")
        self.play(FadeIn(explanation), run_time=0.76)
        self.at("none lived anywhere")
        habitat = backing(2.5, 1.32, 2.10, 2.16, TEAL_FIELD).set_z_index(2)
        reach = DashedVMobject(Ellipse(width=2.12, height=0.98).move_to(habitat), num_dashes=22)
        reach.set_stroke(TEAL, width=2.0).set_z_index(2)
        hidden = VGroup(fish(BLUE, 0.35), fish(BLUE, 0.28, LEFT)).arrange(RIGHT, buff=0.34)
        hidden.move_to(reach).set_opacity(0.46).set_z_index(2)
        self.play(FadeIn(habitat), Create(reach), FadeIn(hidden, shift=RIGHT * 0.28), run_time=1.88)
        self.at("other years keep")
        self.play(FadeOut(VGroup(inset, empty, explanation, habitat, hidden, reach)), run_time=0.91)
        self.play(graphs.blue.field.animate.set_fill("#2C566C"), graphs.gold.field.animate.set_fill("#664C29"),
                  Indicate(bracket[3], color=BLUE, scale_factor=1.06), run_time=1.20)
        self.play(graphs.blue.field.animate.set_fill(BLUE_FIELD), graphs.gold.field.animate.set_fill(GOLD_FIELD),
                  run_time=0.85)
        self.finish()


class S09Compare(SpokenScene):
    def construct(self):
        graphs = survey()
        self.add(graphs, divider())
        blue_bar = comparison_bar("higher later", BLUE, -3.21, 3.96, 2.22)
        gold_bar = comparison_bar("below its early highs", GOLD, -2.58, 5.94, -1.35)
        blue_years = backing(7.17, 0.89, 0.375, 1.77, "#2C566C")
        gold_years = backing(8.52, 0.78, 1.68, -1.75, "#755027")
        self.at("Compare each fish")
        self.play(GrowFromPoint(blue_years, blue_years.get_left()),
                  Create(blue_bar[0]), Create(blue_bar[1]), run_time=1.82)
        self.at("blue index became")
        self.play(FadeIn(blue_bar[2]), graphs.blue.field.animate.set_fill("#284F65"), run_time=1.12)
        self.at("white index stayed")
        self.play(GrowFromPoint(gold_years, gold_years.get_left()),
                  Create(gold_bar[0]), Create(gold_bar[1]), run_time=1.33)
        self.play(FadeIn(gold_bar[2]), run_time=0.91)
        together = T("Community pattern", 34, TEXT, weight=BOLD).move_to([0, -3.45, 0])
        shared = backing(10.30, 0.59, 0, -3.45, TEAL_FIELD)
        self.at("That opposite pattern")
        self.play(FadeOut(VGroup(blue_bar[2], gold_bar[2])), run_time=0.30)
        brace_pair = VGroup(blue_bar[0], blue_bar[1], gold_bar[0], gold_bar[1])
        self.play(FadeOut(brace_pair), FadeIn(shared), run_time=0.95)
        self.play(FadeIn(together), run_time=0.78)
        self.at("An index tracks")
        self.play(FadeOut(blue_years), FadeOut(gold_years),
                  graphs.blue.field.animate.set_fill(BLUE_FIELD),
                  Indicate(together, color=TEAL, scale_factor=1.07), run_time=1.48)
        self.at("does not count")
        counter_panel = backing(4.94, 1.50, 0.78, 2.17, RED_FIELD).set_z_index(2)
        counter_icon = crossed_counter(-0.93, 2.17).scale(0.82).set_z_index(2)
        counter_label = T("Whole-river count", 28, TEXT).move_to([1.46, 2.17, 0]).set_z_index(2)
        self.play(FadeIn(counter_panel), GrowFromCenter(counter_icon), run_time=0.67)
        self.play(FadeIn(counter_label), run_time=0.65)
        self.finish()


def cause_path(label, icon, color, y):
    title = T(label, 29, color).move_to([3.70, y + 0.47, 0])
    icon.move_to([2.45, y - 0.20, 0])
    path = DashedLine([3.28, y - 0.20, 0], [4.72, y - 0.20, 0],
                      dash_length=0.13, color=color, stroke_width=4)
    why = T("?", 36, color, weight=BOLD).move_to([5.02, y - 0.20, 0])
    lane = backing(5.22, 1.30, 3.64, y + 0.11, color, 0.12)
    return VGroup(title, icon, path, why, lane)


class S10Cause(SpokenScene):
    def construct(self):
        full = survey()
        graphs = survey("left")
        rule = divider()
        self.add(full, rule)
        edge = Line([0.52, -2.67, 0], [0.52, 2.71, 0], color=GREY, stroke_width=3)
        boundary = T("pattern ≠ cause", 36, TEXT, weight=BOLD).move_to([3.60, 3.02, 0])
        self.at("survey shows a pattern")
        old_labels = VGroup(rule, *(part for panel in full for part in (panel.title, panel.axes.tick_labels)))
        self.play(FadeOut(old_labels), run_time=0.38)
        old_shapes = VGroup(*(VGroup(p.field, p.axes.axes, p.axes.ticks, p.trace, p.dots) for p in full))
        new_shapes = VGroup(*(VGroup(p.field, p.axes.axes, p.axes.ticks, p.trace, p.dots) for p in graphs))
        self.clear()
        self.add(old_shapes)
        self.play(ReplacementTransform(old_shapes, new_shapes), Create(edge), run_time=1.15)
        new_labels = VGroup(*(part for panel in graphs for part in (panel.title, panel.axes.tick_labels)))
        self.play(FadeIn(new_labels), FadeIn(boundary), run_time=0.62)

        prey = VGroup(fish(TEAL, 0.36), fish(TEAL, 0.27)).arrange(DOWN, buff=0.05)
        runoff = VGroup(*[
            Line([0.0, 0.0, 0], [0.33, -0.22, 0], color=RED, stroke_width=4)
            for _ in range(3)
        ]).arrange(RIGHT, buff=0.08)
        habitat = Polygon([-0.65, -0.23, 0], [0.62, -0.23, 0], [0.34, 0.24, 0], [-0.54, 0.24, 0],
                          color=GREEN, stroke_width=3, fill_color=GREEN, fill_opacity=0.30)
        routes = [
            cause_path("Shared prey", prey, TEAL, 1.75),
            cause_path("Pollution / runoff", runoff, RED, 0.22),
            cause_path("Habitat loss", habitat, GREEN, -1.31),
        ]
        white = fish(GOLD, 0.61, LEFT).move_to([5.13, -2.42, 0])
        white_label = T("White catfish", 28, GOLD).move_to([5.13, -3.03, 0])
        self.at("Shared prey makes")
        self.play(FadeIn(routes[0][4]), FadeIn(routes[0][1]), FadeIn(white), run_time=0.70)
        self.play(FadeIn(routes[0][0]), FadeIn(white_label), run_time=0.54)
        self.at("one possible explanation")
        self.play(Create(routes[0][2]), GrowFromCenter(routes[0][3]), run_time=1.25)

        self.at("Pollution")
        self.play(FadeIn(routes[1][4]), Create(runoff), FadeIn(routes[1][0]), run_time=0.65)
        self.at("habitat loss")
        self.play(FadeIn(routes[2][4]), Create(habitat), FadeIn(routes[2][0]), run_time=0.70)
        self.at("could also have affected")
        self.play(Create(routes[1][2]), GrowFromCenter(routes[1][3]), run_time=0.7)
        white_focus = backing(2.52, 1.30, 5.12, -2.60, GOLD_FIELD).set_z_index(-0.5)
        self.play(habitat.animate.stretch(0.57, 0), Create(routes[2][2]), GrowFromCenter(routes[2][3]),
                  FadeIn(white_focus), run_time=1.41)
        self.at("graph alone cannot")
        self.play(*[route[4].animate.set_fill(opacity=0.27) for route in routes],
                  *[Indicate(route[3], color=TEXT, scale_factor=1.12) for route in routes],
                  run_time=1.46)
        self.play(*[route[4].animate.set_fill(opacity=0.15) for route in routes],
                  Indicate(boundary, color=TEXT, scale_factor=1.04), run_time=0.96)
        self.finish()


def argument_block(y, heading, color, field_color):
    field = Rectangle(width=12.45, height=1.61, stroke_width=0,
                      fill_color=field_color, fill_opacity=1).move_to([0, y, 0])
    accent = Line([-6.05, y - 0.62, 0], [-6.05, y + 0.62, 0], color=color, stroke_width=6)
    title = T(heading, 30, color, weight=BOLD).move_to([-5.78, y, 0], aligned_edge=LEFT)
    return VGroup(field, accent, title)


class S11Claim(SpokenScene):
    def construct(self):
        surveyed = survey("left")
        self.add(surveyed)
        claim = argument_block(2.42, "CLAIM: pattern", BLUE, BLUE_FIELD)
        evidence = argument_block(0.12, "EVIDENCE: same years", TEAL, TEAL_FIELD)
        reasoning = argument_block(-2.20, "REASONING: may link", GOLD, GOLD_FIELD)
        slots = VGroup(claim, evidence, reasoning)
        self.at("A careful claim")
        self.play(FadeOut(VGroup(surveyed.blue.axes, surveyed.blue.title, surveyed.blue.trace, surveyed.blue.dots,
                                 surveyed.gold.axes, surveyed.gold.title, surveyed.gold.trace, surveyed.gold.dots)),
                  run_time=0.37)
        self.play(ReplacementTransform(surveyed.blue.field, claim[0]),
                  ReplacementTransform(surveyed.gold.field, evidence[0]), FadeIn(reasoning[0]), run_time=0.73)
        self.at("three parts")
        self.play(LaggedStart(*[FadeIn(VGroup(block[1], block[2])) for block in slots], lag_ratio=0.35),
                  run_time=1.23)

        pattern = VGroup(T("Blue higher later", 31, BLUE), T("White below early highs", 31, GOLD))
        pattern.arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([-0.25, 2.42, 0], aligned_edge=LEFT)
        rows = VGroup()
        for year in (1995, 2022):
            i = YEARS.index(year)
            row = VGroup(M(str(year), 30, TEXT).move_to([0.82, 0, 0]),
                         M(f"{BLUE_INDEX[i]:.2f}", 30, BLUE).move_to([2.28, 0, 0]),
                         M(f"{WHITE_INDEX[i]:.2f}", 30, GOLD).move_to([4.39, 0, 0]))
            rows.add(row)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.23, center=False).set_y(0.12)

        reason = VGroup(T("Shared prey", 31, TEXT), T("may", 31, GOLD, weight=BOLD),
                        T("link the changes", 31, TEXT)).arrange(RIGHT, buff=0.20)
        reason.move_to([-0.86, -2.20, 0], aligned_edge=LEFT)
        small_may = reason[1].copy()
        self.at("State the pattern")
        self.play(FadeIn(pattern), claim[0].animate.set_fill("#2A5169"), run_time=0.81)
        self.at("point to values")
        self.play(LaggedStart(*[FadeIn(row, shift=UP * 0.12) for row in rows], lag_ratio=0.5),
                  evidence[0].animate.set_fill("#235B60"),
                  run_time=1.35)
        self.at("explain a possible link")
        self.play(FadeIn(reason), reasoning[0].animate.set_fill("#654D2A"), run_time=1.12)
        self.at("Keep May")
        big_may = T("may", 62, GOLD, weight=BOLD).move_to([2.60, -2.20, 0])
        self.play(FadeOut(VGroup(reason[0], reason[2])), run_time=0.33)
        self.play(ReplacementTransform(reason[1], big_may), reasoning[0].animate.set_fill("#856134"),
                  run_time=1.25)
        self.at("cause remains uncertain")
        self.play(ReplacementTransform(big_may, small_may), reasoning[0].animate.set_fill("#654D2A"),
                  run_time=0.87)
        self.play(FadeIn(VGroup(reason[0], reason[2])), run_time=0.76)
        self.at("That small word")
        mark = Line(small_may.get_corner(DL) + DOWN * 0.11,
                    small_may.get_corner(DR) + DOWN * 0.11, color=GOLD, stroke_width=5)
        self.play(Create(mark), claim[0].animate.set_fill(BLUE_FIELD),
                  evidence[0].animate.set_fill(TEAL_FIELD), run_time=2.06)
        self.finish()


class S12Rule(SpokenScene):
    def construct(self):
        world = river()
        graphs = survey("river")
        animals = river_fish()
        animals[0].move_to([-0.80, -1.20, 0])
        animals[1].move_to([-2.95, -1.68, 0])
        self.add(world, animals)
        self.at("survey adds evidence")
        self.play(FadeIn(graphs.blue), run_time=0.83)
        self.play(FadeIn(graphs.gold), run_time=0.83)
        self.at("When people change")
        legend = VGroup(T("blue catfish", 28, BLUE), T("white catfish", 28, GOLD),
                        T("shared prey", 28, TEAL)).arrange(DOWN, aligned_edge=LEFT, buff=0.10)
        legend.move_to([4.88, -1.51, 0])
        self.play(FadeIn(legend), run_time=0.88)
        self.at("populations may rise")
        self.play(animals[0].animate.shift(RIGHT * 1.65 + UP * 0.12),
                  animals[1].animate.shift(RIGHT * 1.2 + DOWN * 0.14), run_time=2.26)
        pattern = T("Observed pattern", 31, TEXT, weight=BOLD).move_to([4.76, 2.85, 0])
        brace = VGroup(Line([2.62, -0.37, 0], [2.62, 2.72, 0], color=TEXT, stroke_width=4),
                       Line([2.45, -0.37, 0], [2.62, -0.37, 0], color=TEXT, stroke_width=4),
                       Line([2.45, 2.72, 0], [2.62, 2.72, 0], color=TEXT, stroke_width=4))
        self.at("Evidence shows the pattern")
        self.play(Create(brace), FadeIn(pattern), graphs.blue.field.animate.set_fill("#2C566C"),
                  graphs.gold.field.animate.set_fill("#664C29"), run_time=1.35)
        cause = T("Possible causes", 31, TEXT, weight=BOLD).move_to([4.76, 1.15, 0])
        self.at("Further tests")
        cause_area = backing(3.60, 2.25, 4.76, 0.47, "#192831")
        paths = VGroup()
        for x, color in ((3.78, TEAL), (4.76, RED), (5.74, GREEN)):
            route = DashedLine([x, 0.53, 0], [x, -0.13, 0], color=color,
                               stroke_width=4, dash_length=0.12)
            tip = Triangle(color=color, stroke_width=0, fill_color=color, fill_opacity=1)
            tip.scale(0.10).rotate(PI).move_to([x, -0.15, 0])
            why = T("?", 32, color, weight=BOLD).move_to([x, -0.42, 0])
            paths.add(VGroup(route, tip, why))
        self.play(FadeIn(cause_area), FadeIn(cause), run_time=0.67)
        self.play(LaggedStart(*[AnimationGroup(Create(path[0]), FadeIn(path[1]), FadeIn(path[2]), lag_ratio=0.25)
                                for path in paths], lag_ratio=0.32), run_time=1.79)
        self.at("protects that line")
        edge = Line([3.19, 1.85, 0], [6.34, 1.85, 0], color=TEXT, stroke_width=4)
        self.play(Create(edge), cause_area.animate.set_fill("#254750"),
                  graphs.blue.field.animate.set_fill(BLUE_FIELD),
                  graphs.gold.field.animate.set_fill(GOLD_FIELD), run_time=2.15)
        self.finish()


class S13End(EndCard):
    LINE = "Survey records show population patterns over time, not their causes."
