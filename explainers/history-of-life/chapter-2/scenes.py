"""Floors and Brackets, chapter 2 of History of Life.

Chapter 1 palette: GREEN speciation, RED extinction, BLUE survivors, GREY extinct.
GOLD brackets and the oxidation band, TEAL fossil-floor flags, YELLOW highlights.
The zircon model uses navy for uranium and grey for lead.
"""
import math
import random
import runpy
from pathlib import Path

from bp_parts import *
from bp_style import EndCard, SITE_NAME, TitleCard


LESSON_TITLE = "History of Life: Transitions, Extinctions and Radiations"
NAVY = "#294D86"
ASH = "#BFB5A5"
ROCK = ("#6B513D", ASH, "#55483E", ASH, "#745B45")
CRYSTAL_FILL = "#164851"
DECAY_ORDER = random.Random(5).sample(range(16), 16)
QUESTION = "Predict: how old is the fossil bed?"
QUESTION_LAYOUT = {"left": -6.25, "y": -0.2, "max_w": 5.2, "size": 32}
CLOCK_CENTER = np.array([3.45, 1.25, 0])


def p(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, color=TEXT, size=32):
    return T(text, size, color).move_to(p(x, y))


def line(start, end, color=TEXT, width=4):
    return Line(start, end, color=color, stroke_width=width)


def rock_layer(x, w, bottom, top, color, seams=0):
    slab = Rectangle(width=w, height=top - bottom, stroke_color="#9C8872", stroke_width=2,
                     fill_color=color, fill_opacity=1).move_to(p(x, (top + bottom) / 2))
    marks = VGroup()
    for i in range(seams):
        y = bottom + (top - bottom) * (i + 1) / (seams + 1)
        offset = 0.10 + i * 0.09
        marks.add(line(p(x - w / 2 + offset, y), p(x + w / 2 - .18, y + .06), "#3E332D", 2))
    return VGroup(slab, marks)


def zircon_icon(x, y, width=.38):
    return Square(side_length=width / math.sqrt(2), stroke_color=TEAL, stroke_width=2,
                  fill_color=CRYSTAL_FILL, fill_opacity=1).rotate(PI / 4).move_to(p(x, y))


def shell(x, y, radius=.32, ghost=False):
    shape = Sector(radius=radius, angle=PI, color=TEXT, stroke_width=2,
                   fill_color=TEXT, fill_opacity=.92)
    ribs = VGroup(*[
        line(ORIGIN, p(radius * math.cos(a), radius * math.sin(a)), "#55483E", 2)
        for a in (PI / 4, PI / 2, 3 * PI / 4)
    ])
    group = VGroup(shape, ribs).move_to(p(x, y))
    if ghost:
        group.set_opacity(.27)
    return group


def bone(x, y, length=1.6):
    shaft = RoundedRectangle(width=length, height=.19 * length, corner_radius=.075 * length,
                             stroke_width=0, fill_color=TEXT, fill_opacity=1)
    knobs = VGroup(*[
        Dot(p(end * .46 * length, side * .096 * length), radius=.115 * length, color=TEXT)
        for end in (-1, 1) for side in (-1, 1)
    ])
    return VGroup(shaft, knobs).rotate(-.16).move_to(p(x, y))


def flag(x, y, height=1.05):
    pole = line(p(x, y), p(x, y + height), TEXT, 4)
    pennant = Polygon(p(x, y + height), p(x + .57 * height, y + .78 * height),
                       p(x, y + .56 * height), stroke_width=0, fill_color=TEAL, fill_opacity=1)
    return VGroup(pole, pennant)


def gold_bracket(x, bottom, top, arm=.45):
    bracket = VMobject(stroke_color=GOLD, stroke_width=8)
    return bracket.set_points_as_corners([p(x, bottom), p(x + arm, bottom),
                                           p(x + arm, top), p(x, top)])


class RockColumn:
    """The ash layers, fossil bed, and oldest shell share fixed coordinates."""
    def __init__(self, x=2.35, width=5.15, ash=(True, True)):
        edges = (-3.0, -1.15, -.75, 1.50, 1.90, 2.85)
        self.x, self.width, self.right = x, width, x + width / 2
        self.low, self.high, self.bed = -.95, 1.70, .26
        self.oldest = p(x - .29 * width, -.40)
        colors = (ROCK[0], ROCK[1] if ash[0] else ROCK[0], ROCK[2],
                  ROCK[3] if ash[1] else ROCK[4], ROCK[4])
        self.layers = VGroup(*[
            rock_layer(x, width, lo, hi, col, seams)
            for lo, hi, col, seams in zip(edges, edges[1:], colors, (3, 0, 0, 0, 1))
        ])
        self.shells = VGroup(shell(*self.oldest[:2]), shell(x - .17 * width, .95),
                             shell(x + .11 * width, .30), shell(x + .31 * width, .92))
        self.zircons = VGroup(*[
            VGroup(zircon_icon(x - .24 * width, y, .29), zircon_icon(x + .25 * width, y, .29))
            for y in (self.low, self.high)
        ])
        self.bone = bone(x, self.bed)
        self.bracket = gold_bracket(self.right + .18, self.low, self.high)

    def with_shells(self):
        return VGroup(self.layers, self.shells, self.zircons)

    def floor(self):
        x, y = self.oldest[:2]
        marker = flag(x - .60, y + .24)
        arrow = Arrow(p(x + .05, y + 1.13), p(x + .05, y + .30), buff=0,
                      color=YELLOW, stroke_width=5, tip_length=.18)
        return VGroup(marker, arrow)

    def ghosts(self):
        return VGroup(shell(self.x + .85, -1.51, .46, ghost=True),
                      shell(self.x - 1.1, -2.10, .46, ghost=True),
                      shell(self.x + .15, -2.61, .46, ghost=True))


def ash_label(pos, y):
    return label(f"ash {pos}", -3.52, y)


def floor_label():
    return label("oldest known fossil", -3.50, .12, TEAL)


def predict_backdrop():
    column = RockColumn()
    base = label("Undisturbed layers\nOldest at the bottom", -3.53, 1.62)
    mark = label("?", column.x + 1.15, -.36, YELLOW, 61)
    return column, base, mark


def burial_question():
    mark = label("?", -3.42, .32, YELLOW, 100)
    disc = Circle(radius=1.16, color=GOLD, stroke_width=4,
                  fill_color="#554624", fill_opacity=1).move_to(mark)
    return VGroup(disc, mark)


def older_rock(column):
    return Rectangle(width=column.width - .10, height=1.79, stroke_width=0,
                     fill_color="#439BA0", fill_opacity=.46).move_to(p(column.x, -2.07))


def ring_around(target, color=GOLD, buff=.14):
    return SurroundingRectangle(target, buff=buff, corner_radius=.09, color=color, stroke_width=5)


def crystal():
    """The same zoomed zircon and dot positions throughout the decay sequence."""
    x = -2.8
    corners = [(-2.25, 1.83), (0, 2.73), (2.25, 1.83), (2.25, -1.83), (0, -2.73), (-2.25, -1.83)]
    return Polygon(*[p(x + dx, y) for dx, y in corners], stroke_color=TEAL, stroke_width=5,
                   fill_color=CRYSTAL_FILL, fill_opacity=1)


def crystal_grid(decayed=0):
    return VGroup(*[
        Dot(p(-2.8 + .91 * (col - 1.5), .91 * (1.5 - row)), radius=.29,
            color=GREY if i in DECAY_ORDER[:decayed] else NAVY,
            stroke_color=GREY if i in DECAY_ORDER[:decayed] else BLUE, stroke_width=2.4)
        for i, (row, col) in enumerate((divmod(i, 4) for i in range(16)))
    ])


def lead_change(dots, start, end, time):
    return LaggedStart(*[
        dots[i].animate.set_fill(GREY).set_stroke(GREY, width=2.4)
        for i in DECAY_ORDER[start:end]
    ], lag_ratio=.29, run_time=time)


def half_life_clock():
    c = CLOCK_CENTER
    face = Circle(radius=1.43, stroke_color=TEXT, stroke_width=4,
                  fill_color="#263244", fill_opacity=1).move_to(c)
    marks = VGroup(*[
        line(c + 1.19 * p(math.sin(a), math.cos(a)), c + 1.34 * p(math.sin(a), math.cos(a)), TEXT, 3)
        for a in np.arange(12) * TAU / 12
    ])
    hand = line(c, c + UP * 1.08, GOLD, 7)
    hub = Dot(c, radius=.09, color=GOLD)
    return VGroup(face, marks), hand, hub


def turn(hand, time):
    return Rotate(hand, angle=-TAU, about_point=CLOCK_CENTER, rate_func=linear, run_time=time)


def hourglass(x, y, h, w, amount, color):
    """The filled triangular areas show the remaining and decayed fractions."""
    center = p(x, y)
    outline = VGroup(
        Polygon(p(x - w, y + h), p(x + w, y + h), center, color=TEXT, stroke_width=4),
        Polygon(p(x - w, y - h), p(x + w, y - h), center, color=TEXT, stroke_width=4),
    )

    def grains():
        fraction = float(np.clip(amount(), 0, 1))
        remaining = max(.0001, math.sqrt(fraction))
        return VGroup(
            Polygon(center, p(x - w * remaining, y + h * remaining),
                    p(x + w * remaining, y + h * remaining),
                    stroke_width=0, fill_color=color, fill_opacity=1),
            Polygon(p(x - w, y - h), p(x + w, y - h),
                    p(x + w * remaining, y - h * remaining), p(x - w * remaining, y - h * remaining),
                    stroke_width=0, fill_color=color, fill_opacity=.70),
        )

    return outline, grains


def parent_fraction(t):
    return 2 ** (-t)


class S00Title(TitleCard):
    TITLE = "Floors and Brackets"
    LESSON = LESSON_TITLE

    def construct(self):
        column = RockColumn()
        cutaway = VGroup(column.with_shells(), column.bracket, column.floor())
        cutaway.scale(.66).move_to(p(3.58, -.50))
        brand = label(SITE_NAME, -2.32, 2.13, TEAL, 28)
        lesson = label("History of Life\nTransitions, Extinctions and Radiations", -2.63, 1.16, TEXT, 28)
        title = T(self.TITLE, 46, TEXT, font=TITLE_FONT).move_to(p(-2.62, -.23))
        rule = line(p(-3.75, -.81), p(-1.49, -.81), GOLD)
        self.add(brand, lesson, cutaway, scope_tag(size=28))
        self.play(FadeIn(title, shift=UP * .12), GrowFromCenter(rule), run_time=.58)
        self.wait(self.narration_s - self.elapsed())


class S01Link(SpokenScene):
    def construct(self):
        timeline_art = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scenes.py"))
        axis = Arrow(p(-6.05, -.40), p(6.15, -.40), color=GREY, buff=0, stroke_width=5)
        today = label("Today", 5.77, -.90, TEXT, 28)
        flags = VGroup(*(timeline_art["flag_mob"](*f) for f in timeline_art["FLAGS"]))
        self.at("a timeline of life")
        self.add(axis, today, flags[0], scope_tag(size=28))
        self.at("puts dates on fossils")
        self.play(LaggedStart(*(FadeIn(f, shift=DOWN * .31) for f in flags[1:]), lag_ratio=.45),
                  run_time=1.50)

        ages, abundance = timeline_art["AGES"], timeline_art["VN"]
        plot = Plot(box=(-5.9, 5.95, -.27, 2.6), xr=(0, 540), yr=(0, 1))

        def abundance_at(t):
            return np.interp(540 - t, ages[::-1], abundance[::-1])

        drop = 540 - 66
        before = plot.curve(abundance_at, x1=drop - 1, color=BLUE, width=7, n=drop)
        after = plot.curve(abundance_at, x0=drop, color=BLUE, width=7, n=540 - drop + 1)
        cliff = line(before.get_end(), after.get_start(), RED, 8)
        date = label("66 Ma", cliff.get_x(), cliff.get_top()[1] + .48, RED, 33)
        self.at("the last great extinction", lead=.52)
        self.play(FadeOut(flags), run_time=.27)
        self.play(Create(before), run_time=.66)
        self.at("extinction", lead=.06)
        self.play(Create(cliff), run_time=.38)
        self.at("66 million years ago")
        self.play(Create(after), FadeIn(date), run_time=.55)

        self.at("but how can")
        column = RockColumn()
        self.play(FadeOut(VGroup(before, after, cliff, date, today)),
                  Transform(axis, line(p(column.right, -3.0), p(column.right, 2.85), GREY)),
                  FadeIn(column.layers[0], shift=DOWN * .40),
                  run_time=.35)
        self.remove(axis)
        self.play(LaggedStart(*(FadeIn(layer, shift=DOWN * .40) for layer in column.layers[1:]), lag_ratio=.25),
                  run_time=.88)
        self.at("a bone was buried")
        self.play(FadeIn(column.bone, scale=.76), run_time=.58)
        self.at("no one there")
        self.play(FadeIn(burial_question(), scale=.68), run_time=.57)
        self.finish()


class S02Minerals(SpokenScene):
    def construct(self):
        column = RockColumn()
        schematic = scope_tag(size=28)
        question = burial_question()
        self.add(column.layers, column.bone, schematic, question)
        self.at("fossils are rarely dated")
        bed_color = column.layers[2][0].get_fill_color()
        self.play(FadeOut(question), column.layers[2][0].animate.set_fill("#8F704C"),
                  Indicate(column.bone, color=YELLOW, scale_factor=1.10), run_time=1.52)
        self.play(column.layers[2][0].animate.set_fill(bed_color), run_time=.88)

        cone = Polygon(p(-6.48, -2.45), p(-5.46, -.80), p(-4.43, .55), p(-3.70, 2.45),
                       p(-3.15, 2.50), p(-2.52, .76), p(-1.41, -.70), p(-.58, -2.45),
                       stroke_color="#A48B75", stroke_width=4, fill_color=ROCK[0], fill_opacity=1)
        chamber = Ellipse(width=3.56, height=1.72, stroke_color=RED, stroke_width=4,
                          fill_color="#A34832", fill_opacity=1).move_to(p(-3.45, -1.20))
        vent = Polygon(p(-3.75, -1.15), p(-3.58, 2.47), p(-3.26, 2.48), p(-3.19, -1.14),
                       fill_color="#A34832", fill_opacity=1, stroke_width=0)
        crystals = VGroup(zircon_icon(-4.66, -1.26, .62), zircon_icon(-3.43, -1.27, 1.04),
                           zircon_icon(-2.24, -1.27, .59))
        mineral = label("zircon", -3.42, -2.94, TEAL, 34)
        self.at("often minerals")
        self.play(FadeIn(cone, shift=UP * .48), run_time=1.10)
        self.play(GrowFromCenter(chamber), FadeIn(vent), run_time=1.15)
        self.at("a favorite is")
        self.play(LaggedStart(*[GrowFromCenter(z) for z in crystals], lag_ratio=.38), run_time=.98)
        self.play(FadeIn(mineral), run_time=.46)
        self.at("crystallizes in molten")
        self.play(crystals[1].animate.scale(1.50),
                  chamber.animate.set_fill("#C05E3F"), vent.animate.set_fill("#C05E3F"), run_time=1.57)
        self.at("an eruption carries")
        destinations = [p(column.x - 1.25, column.high), p(column.x, column.high), p(column.x + 1.25, column.high)]
        flights = []
        for z, end, bend in zip(crystals, destinations, (-.30, .08, .28)):
            # Converge in the chamber, rise through the vent, then fan out above the cone.
            route = VMobject().start_new_path(z.get_center())
            route.add_cubic_bezier_curve_to(p(-3.42, -1.26), p(-3.42, -.85), p(-3.42, .50))
            route.add_line_to(p(-3.42, 2.55))
            route.add_cubic_bezier_curve_to(p(-3.42, 3.75), p(-1.44 + bend, 3.65), end)
            flights.append(crystal_flight(z, route))
        self.play(LaggedStart(*flights, lag_ratio=.24), FadeOut(mineral), run_time=1.59)
        self.at("volcanic ash")
        fresh_ash = column.layers[3][0].copy().set_fill("#D8CEBA").set_z_index(1)
        crystals.set_z_index(2)
        self.play(GrowFromEdge(fresh_ash, DOWN), run_time=.35)

        detail, gem = ash_detail()
        field, grains = detail
        ash_slab = column.layers[3][0].set_fill(fresh_ash.get_fill_color()).set_z_index(1)
        field[0].set_z_index(1)
        crystals[1].set_z_index(3)
        self.play(FadeOut(VGroup(cone, chamber, vent, outline_without(column.layers, 3),
                                 column.bone, crystals[0], crystals[2]), run_time=.60),
                  FadeOut(fresh_ash, run_time=.25),
                  ReplacementTransform(ash_slab, field[0], run_time=.66),
                  ReplacementTransform(crystals[1], gem, run_time=.76),
                  Succession(Wait(.66), FadeIn(grains, run_time=.19)))
        self.finish()


def crystal_flight(crystal_icon, route):
    original = crystal_icon.copy()
    final_scale = .27 / original.width

    def travel(mob, progress):
        scale = interpolate(1, final_scale, min(1, progress / .20))
        mob.become(original.copy().scale(scale).move_to(route.point_from_proportion(progress)))

    return UpdateFromAlphaFunc(crystal_icon, travel, rate_func=linear)


def outline_without(group, index):
    return VGroup(*(m for i, m in enumerate(group) if i != index))


def ash_detail():
    field = rock_layer(-2.8, 6.65, -1.85, 1.85, "#887963")
    rng = random.Random(29)
    grains = VGroup(*[
        Dot(p(x, y), radius=rng.uniform(.025, .11), color="#B7AA95")
        for x, y in [(rng.uniform(-5.97, .36), rng.uniform(-1.71, 1.71)) for _ in range(90)]
    ])
    gem = crystal().scale(.37).set_z_index(3)
    return VGroup(field, grains.set_z_index(2)), gem


class S03Zircon(SpokenScene):
    def construct(self):
        ash, small = ash_detail()
        schematic = scope_tag(size=28)
        self.add(ash, small, schematic)
        enclosure, dots = crystal(), crystal_grid()
        uranium = label("uranium (parent)", -2.8, 3.19, BLUE)
        first_lead = label("Almost no lead\nat the start", 3.30, -1.36, TEXT)
        self.at("as zircon crystallizes")
        self.play(ReplacementTransform(small, enclosure), FadeOut(ash), run_time=1.14)
        self.at("it takes up")
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=.075), run_time=1.10)
        self.play(FadeIn(uranium), run_time=.34)
        self.at("almost no lead")
        incoming = VGroup(*[Dot(p(3.80 + i * .65, .65 - i * .92), radius=.25, color=GREY) for i in range(3)])
        self.play(FadeIn(incoming), run_time=.23)
        routes = [
            VMobject().set_points_as_corners([d.get_center(), p(-.32, d.get_y()), p(1.2 + i * .32, d.get_y() + .47)])
            for i, d in enumerate(incoming)
        ]
        self.play(LaggedStart(*[MoveAlongPath(d, path) for d, path in zip(incoming, routes)], lag_ratio=.09),
                  run_time=1.09)
        self.play(FadeOut(incoming), FadeIn(first_lead), run_time=.50)
        self.at("comes from later decay")
        self.play(lead_change(dots, 0, 1, .74),
                  FadeIn(label("Lead from decay", 3.3, .46, TEXT)), run_time=.80)
        self.finish()


class S04Halflife(SpokenScene):
    def construct(self):
        enclosure, dots = crystal(), crystal_grid(decayed=1)
        clock, hand, hub = half_life_clock()
        schematic = scope_tag(size=28)
        self.add(enclosure, dots, schematic)
        self.at("each uranium atom")
        self.play(FadeIn(clock), GrowFromCenter(hand), FadeIn(hub), run_time=1.32)
        self.at("the same small chance")
        candidates = [dots[i] for i in DECAY_ORDER[1:4]]
        self.play(LaggedStart(*[Indicate(d, color=BLUE, scale_factor=1.18) for d in candidates], lag_ratio=.42),
                  run_time=1.65)
        self.at("decaying in any given year")
        self.play(lead_change(dots, 1, 2, .68))

        plot = Plot(box=(-5.83, .38, -1.89, 2.47), xr=(0, 3), yr=(0, 1),
                    xlabel="Time", ylabel="Parent remaining", color=TEXT, label_size=30)
        self.play(FadeOut(VGroup(enclosure, dots, schematic)), run_time=.40)
        self.play(FadeIn(plot), run_time=.82)
        self.at("half the parent atoms")
        tracker = ValueTracker(.001)
        live = plot.live_curve(parent_fraction, tracker, color=BLUE, width=8)
        dot = plot.dot(tracker.get_value, lambda: parent_fraction(tracker.get_value()), color=BLUE)
        shade = always_redraw(lambda: Polygon(
            *[plot.pt(x, parent_fraction(x)) for x in np.linspace(0, tracker.get_value(), 32)],
            plot.pt(tracker.get_value(), 0), plot.pt(0, 0), stroke_width=0,
            fill_color=CRYSTAL_FILL, fill_opacity=1).set_z_index(-1))
        self.add(shade, live, dot)
        self.play(turn(hand, 2.54), tracker.animate(run_time=2.54, rate_func=linear).set_value(1))
        self.at("the half life")
        definition = label("Half-life = time for half\nthe parent atoms to decay", 3.54, -1.20, TEXT, 29)
        self.play(FadeIn(label("One half-life", 3.52, -.57, GOLD)), FadeIn(definition), run_time=.64)
        self.at("constant for each isotope")
        self.play(tracker.animate.set_value(3), FadeIn(label("Not a straight line", -2.75, -3.04, BLUE)),
                  run_time=1.73, rate_func=linear)
        self.finish()


class S05Halving(SpokenScene):
    def construct(self):
        enclosure, dots = crystal(), crystal_grid()
        clock, hand, hub = half_life_clock()
        self.add(enclosure, dots, clock, hand, hub)
        self.at("watch the grid")
        half_lives = ValueTracker(0)
        glass, sand = hourglass(3.45, -1.63, .67, .51,
                               lambda: parent_fraction(half_lives.get_value()), GOLD)
        small_glass = VGroup(glass, sand()).rotate(PI)
        self.play(FadeIn(small_glass), run_time=.37)
        self.play(Rotate(small_glass, PI), run_time=.93)
        self.remove(small_glass)
        self.add(always_redraw(sand), glass)
        self.at("on average")
        average = label("Illustrative averages\nEach atom decays at random", -2.80, 3.22, TEXT, 28)
        self.play(FadeIn(average), run_time=.54)
        self.at("after one half life")
        self.play(turn(hand, 3.00),
                  half_lives.animate(run_time=3.00, rate_func=linear).set_value(1),
                  Succession(Wait(1.18), lead_change(dots, 0, 8, 1.82)))
        self.at("after the next")
        self.play(turn(hand, 2.58),
                  half_lives.animate(run_time=2.58, rate_func=linear).set_value(2),
                  Succession(Wait(.75), lead_change(dots, 8, 12, 1.83)))
        self.at("the crystal keeps time")
        self.play(FadeIn(label("Started when\nthe crystal formed", 3.45, -3.00, GOLD)), run_time=.63)
        self.play(Indicate(enclosure, color=TEAL, scale_factor=1.025), run_time=1.40)
        self.finish()


class S06Ratio(SpokenScene):
    def construct(self):
        enclosure, dots = crystal(), crystal_grid(decayed=12)
        self.add(enclosure, dots, scope_tag(size=28))
        self.at("suppose the crystal stayed closed")
        seal = enclosure.copy().scale(1.045).set_fill(opacity=0).set_stroke(GOLD, 4)
        lock_body = RoundedRectangle(width=.53, height=.40, corner_radius=.08, stroke_width=0,
                                     fill_color=GOLD, fill_opacity=1).move_to(p(-.45, .65))
        shackle = Arc(radius=.16, angle=PI, stroke_color=GOLD, stroke_width=5, arc_center=p(-.45, .84))
        self.play(Create(seal), Create(shackle), FadeIn(lock_body), run_time=1.09)
        self.play(FadeIn(label("Closed: nothing in or out", -2.81, -3.20, GOLD, 29)), run_time=.44)
        self.at("started with no lead")
        no_lead = label("No lead at the start", -2.81, 3.19)
        self.play(FadeIn(no_lead), run_time=.49)

        self.at("then the parent left")
        meter = boxed_label("Measure parent\nand daughter", TEAL, size=31, min_size=28).move_to(p(3.48, 1.73))
        ray = DashedLine(p(-.13, 1.68), p(1.30, 1.68), color=TEAL, stroke_width=4, dash_length=.16)
        self.play(FadeOut(no_lead), FadeIn(meter), Create(ray),
                  *[Indicate(dots[i], color=BLUE, scale_factor=1.16) for i in DECAY_ORDER[12:]], run_time=1.10)
        self.at("the lead built up")
        self.play(*[Indicate(dots[i], color=TEXT, scale_factor=1.13) for i in DECAY_ORDER[:12]], run_time=.95)
        self.at("count the half lives")
        ticks = VGroup(*[Circle(radius=.29, color=GOLD, stroke_width=4).move_to(p(x, -.50))
                         for x in (3.01, 3.95)])
        self.play(FadeIn(label("Half-lives passed", 3.48, .20)), FadeIn(ticks), run_time=.60)
        self.play(LaggedStart(*[m.animate.set_fill(GOLD, opacity=1) for m in ticks], lag_ratio=.4), run_time=.95)
        self.at("that count gives")
        arrow = Arrow(p(3.48, -1.05), p(3.48, -2.03), buff=0, color=GOLD, stroke_width=6)
        self.play(GrowArrow(arrow), run_time=.56)
        self.play(FadeIn(label("Age", 3.48, -2.63, GOLD, 48)), run_time=.53)
        self.finish()


class S07Column(SpokenScene):
    def construct(self):
        column = RockColumn()
        self.add(column.layers[0], scope_tag(size=28))
        self.at("now take a stack")
        self.play(LaggedStart(*[FadeIn(layer, shift=UP * .36) for layer in column.layers[1:]],
                              lag_ratio=.40), run_time=2.23)
        self.at("a bed of fossils")
        self.play(LaggedStart(*[GrowFromCenter(s) for s in column.shells], lag_ratio=.36), run_time=1.20)
        bed = label("Fossil bed", -3.52, column.bed)
        self.play(FadeIn(bed), run_time=.38)
        self.at("two layers of volcanic")
        lower, upper = (ring_around(column.layers[i], buff=.05) for i in (1, 3))
        self.play(Create(lower), run_time=.60)
        self.play(Create(upper), run_time=.60)
        ash = (ash_label("below", column.low), ash_label("above", column.high))
        self.play(*[FadeIn(m) for m in ash], run_time=.43)
        self.at("each ash can be dated")
        self.play(FadeOut(lower), FadeOut(upper),
                  LaggedStart(*[GrowFromCenter(z) for row in column.zircons for z in row], lag_ratio=.33),
                  run_time=1.08)
        self.at("by its zircons")
        self.play(*[Indicate(z, color=TEAL, scale_factor=1.35) for z in column.zircons], run_time=.86)
        self.finish()


class S08Predict(SpokenScene):
    def construct(self):
        column, rule, mark = predict_backdrop()
        tag = scope_tag(size=28)
        labels = VGroup(ash_label("below", column.low), ash_label("above", column.high),
                        label("Fossil bed", -3.52, column.bed))
        self.add(column.with_shells(), tag, labels)
        self.at("in undisturbed layers")
        self.play(FadeOut(labels), run_time=.36)
        upper = column.layers[4]
        top_ash = VGroup(column.layers[3], column.zircons[1])
        # Lift only the two younger layers so their order of deposition can be replayed.
        self.play(upper.animate.shift(UP * .72), top_ash.animate.shift(UP * .49), run_time=.91)
        self.at("younger ones settle")
        direction = Arrow(p(-.66, 2.83), p(-.66, 1.62), buff=0, color=YELLOW, stroke_width=5)
        self.play(GrowArrow(direction), top_ash.animate.shift(DOWN * .49), run_time=.91)
        self.play(upper.animate.shift(DOWN * .72), run_time=1.39)
        self.at("the oldest lies")
        bottom = ring_around(column.layers[0], GOLD, buff=.05)
        self.play(FadeOut(direction), Create(bottom), run_time=.78)
        self.play(FadeIn(rule), run_time=.62)
        self.at("how old then")
        self.play(FadeOut(bottom), FadeIn(mark, scale=.65), run_time=.48)
        card = question_card(QUESTION, **QUESTION_LAYOUT)
        self.play(FadeIn(card), run_time=.58)
        self.finish()


class S09Pause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_LAYOUT
    RING_AT = (-3.52, -1.97, 0)

    def backdrop(self):
        column, rule, mark = predict_backdrop()
        return VGroup(column.with_shells(), rule, mark, scope_tag(size=28))

    def construct(self):
        # Keep the carried picture still and use the entire five-second audio clip for the ring.
        self.add(self.backdrop(), question_card(self.QUESTION, **self.CARD))
        ring, run = countdown(self.SECONDS, center=self.RING_AT, radius=1.26)
        time_left = ValueTracker(self.SECONDS + .49)
        seconds = counter("{:.0f}", time_left, at=self.RING_AT, size=81, color=TEXT)
        self.add(ring, seconds)
        self.play(run, time_left.animate(rate_func=linear, run_time=self.SECONDS).set_value(.51))


class S10Reveal(SpokenScene):
    def construct(self):
        column, rule, mark = predict_backdrop()
        card = question_card(QUESTION, **QUESTION_LAYOUT)
        self.add(column.with_shells(), scope_tag(size=28), rule, mark, card)
        self.at("younger than the ash below")
        self.play(FadeOut(VGroup(rule, mark, card)), run_time=.30)
        lower = ring_around(column.layers[1], buff=.055)
        self.play(Create(lower), run_time=.61)
        self.play(FadeIn(label("Younger than this", -3.46, column.low, GOLD)), run_time=.45)
        self.at("older than the ash above")
        upper = ring_around(column.layers[3], buff=.055)
        self.play(Create(upper), run_time=.76)
        self.play(FadeIn(label("Older than this", -3.46, column.high, GOLD)), run_time=.48)
        self.at("the answer is")
        self.play(Create(column.bracket), run_time=1.08)
        self.at("not a single date")
        self.play(FadeOut(VGroup(upper, lower)),
                  FadeIn(label("A bracket, not a point", -3.48, .33, GOLD, 35)), run_time=.70)
        self.finish()


class S11Floor(SpokenScene):
    def construct(self):
        column = RockColumn()
        schematic = scope_tag(size=28)
        self.add(column.with_shells(), column.bracket, schematic)
        self.at("now look at the oldest")
        locator = Rectangle(width=column.width - .28, height=.50, stroke_color=YELLOW,
                            stroke_width=3, fill_color=GOLD, fill_opacity=.36).move_to(p(column.x, 1.20))
        self.play(FadeOut(column.bracket), FadeIn(locator), run_time=.46)
        self.play(locator.animate.move_to(p(column.x, -.42)), run_time=1.13)
        self.play(FadeOut(locator), Indicate(column.shells[0], color=YELLOW, scale_factor=1.27), run_time=.67)
        self.at("it shows the group")
        flag_marker, pointer = column.floor()
        self.play(FadeIn(flag_marker, shift=DOWN * .65), run_time=.69)
        datum = line(p(.17, -.67), p(4.53, -.67), TEAL, 5)
        self.play(GrowArrow(pointer), Create(datum), FadeIn(floor_label()), run_time=.72)
        self.at("it does not show")
        older = Arrow(p(5.44, -.81), p(5.44, -2.26), color=TEAL, buff=0, stroke_width=5)
        unknown = label("?", 5.44, -2.66, TEXT, 39)
        deep = older_rock(column)
        self.play(GrowArrow(older), GrowFromEdge(deep, UP), run_time=.82)
        self.at("when the group began")
        self.play(FadeIn(unknown), run_time=.56)
        self.finish()


class S12Floor2(SpokenScene):
    def construct(self):
        column = RockColumn()
        marker = column.floor()
        known = floor_label()
        older = Arrow(p(5.44, -.81), p(5.44, -2.26), color=TEAL, buff=0, stroke_width=5)
        unknown = label("?", 5.44, -2.66, TEXT, 39)
        deep = older_rock(column)
        datum = line(p(.17, -.67), p(4.53, -.67), TEAL, 5)
        self.add(column.with_shells(), deep, marker, datum, known, older, unknown, scope_tag(size=28))
        self.at("earlier members may")
        ghosts = column.ghosts()
        self.play(LaggedStart(*[FadeIn(g, scale=.65) for g in ghosts], lag_ratio=.62),
                  deep.animate.set_fill("#194C54", opacity=.63), FadeOut(unknown), run_time=2.75)
        self.at("or may not have been found")
        missed = label("Not preserved or\nnot yet found", -3.53, -1.83)
        self.play(FadeIn(missed), run_time=.69)
        self.play(LaggedStart(*[Indicate(g, color=GREY, scale_factor=1.14) for g in ghosts], lag_ratio=.36),
                  run_time=1.44)
        self.at("so a first fossil")
        min_age = label("Minimum age\nBy this time, at the latest", -3.53, .55, TEAL, 30)
        floor_band = Rectangle(width=column.width - .28, height=.43, stroke_width=0,
                               fill_color="#46969B", fill_opacity=.72).move_to(p(column.x, -.49))
        floor_band.set_z_index(1)
        column.shells.set_z_index(2)
        marker.set_z_index(2)
        datum.set_z_index(2)
        self.play(swap(known, min_age, run_time=.92), GrowFromEdge(floor_band, LEFT), run_time=.92)
        self.at("a minimum age")
        self.play(Indicate(marker[0][1], color=TEAL, scale_factor=1.18), run_time=1.03)
        self.at("the group may be older")
        self.play(older.animate.set_color(YELLOW), FadeOut(missed), run_time=.58)
        self.finish()


def oxygen_onset():
    """Zoom the chapter 1 timeline to 2,500–2,387 Ma."""
    x = lambda age: -5.85 + (2500 - age) * 11.7 / 113
    earlier, later = x(2460), x(2426)
    baseline = -1.17
    band = Rectangle(width=later - earlier, height=3.47, stroke_width=0,
                     fill_color=GOLD, fill_opacity=.40).move_to(p((earlier + later) / 2, baseline + 1.735))
    axis = Arrow(p(-6.08, baseline), p(6.20, baseline), color=GREY, buff=0,
                 stroke_width=4, tip_length=.21)
    return band, axis, earlier, later, baseline


class S13Goe(SpokenScene):
    def construct(self):
        band, axis, earlier, later, baseline = oxygen_onset()
        air = label("Oxygen in the air", -.2, 3.03, TEXT, 40)
        self.at("oxygen in the air")
        band.set_fill(opacity=.27)
        self.add(axis, band, scope_tag(size=28))
        self.play(FadeIn(air), band.animate.set_fill(opacity=.47), run_time=1.48)
        self.at("a different kind of date")
        self.play(band.animate.set_fill(opacity=.35), run_time=1.12)
        self.at("the start of the great")
        self.play(swap(air, label("Great Oxidation Event", -.2, 3.03, TEXT, 40), run_time=.92),
                  band.animate.set_fill(opacity=.62), run_time=.92)
        dates = VGroup(label("About 2,460 Ma", earlier, -2.65, GOLD, 28),
                       label("About 2,426 Ma", later, -2.65, GOLD, 28))
        rocks = VGroup(*[
            VGroup(rock_layer(x, 2.03, -2.25, baseline, ROCK[0], seams=1), zircon_icon(x, -1.70, .46))
            for x in (earlier, later)
        ])
        self.at("bracketed by dated volcanic")
        self.play(LaggedStart(*[FadeIn(r, shift=UP * .35) for r in rocks], lag_ratio=.36),
                  FadeIn(dates), run_time=1.28)
        arms = VGroup(gold_bracket(earlier + .34, baseline, 2.30, arm=-.34),
                      gold_bracket(later - .34, baseline, 2.30, arm=.34))
        onset = label("Onset bracketed from both sides", -.20, -3.48, TEXT, 30)
        self.at("from both sides", lead=.50)
        self.play(Create(arms[0], run_time=.76), Create(arms[1], run_time=.76), FadeIn(onset, run_time=.32))
        self.finish()


class S14C14(SpokenScene):
    def construct(self):
        years = ValueTracker(0)
        carbon_x, uranium_x, glass_y = -3.24, 3.24, .90
        uranium, uranium_grains = hourglass(uranium_x, glass_y, 1.82, 1.54,
                                           lambda: parent_fraction(years.get_value() / 704_000_000), BLUE)
        carbon, carbon_grains = hourglass(carbon_x, glass_y, 1.57, 1.38,
                                         lambda: parent_fraction(years.get_value() / 5730), GOLD)
        u_label = label("Uranium-235 to lead-207", uranium_x, -1.57, BLUE, 29)
        c_label = label("Carbon-14", carbon_x, -1.48, GOLD, 34)
        c_life = label("Half-life about 5,730 years", carbon_x, -2.00, TEXT, 29)
        self.add(always_redraw(uranium_grains), uranium, scope_tag(size=28))
        self.at("the clock must also fit")
        self.play(FadeIn(u_label), run_time=.62)
        self.play(FadeIn(always_redraw(carbon_grains)), Create(carbon), run_time=1.35)
        self.at("carbon 14")
        self.play(FadeIn(c_label), FadeIn(c_life), run_time=.47)
        start, end = p(-5.64, -2.62), p(-.84, -2.62)
        track = line(start, end, GREY, 7)
        fill = always_redraw(lambda: line(start, interpolate(start, end, max(.001, years.get_value() / 50_000)), GOLD, 7))
        self.at("decays quickly")
        self.add(track, fill)
        self.play(years.animate.set_value(50_000), run_time=4.60, rate_func=linear)
        self.at("too little is left")
        self.play(FadeIn(label("~50,000 years: too little left", carbon_x, -3.16, TEXT, 29)), run_time=.70)
        self.finish()


def ash_targets(column):
    x = column.right + .33
    return VGroup(*[
        Arrow(p(x, column.bed + gap), p(x, y), color=YELLOW, buff=0, stroke_width=5, tip_length=.21)
        for gap, y in ((.22, column.high), (-.22, column.low))
    ])


class S15Dino(SpokenScene):
    def construct(self):
        tag = scope_tag(size=28)
        fossil = bone(0, .67, length=5.10)
        self.at("so dinosaur bones")
        self.add(tag)
        self.play(FadeIn(fossil, scale=.81), run_time=.67)
        stamp = boxed_label("No carbon-14", RED, size=42, pad=.32, stroke=5).move_to(p(0, -1.43))
        self.at("not carbon dated")
        self.play(FadeIn(stamp, scale=1.12), run_time=.62)
        self.at("where volcanic ash")
        column = RockColumn()
        self.play(FadeOut(stamp), run_time=.27)
        self.play(Transform(fossil, column.bone),
                  LaggedStart(*[FadeIn(layer) for layer in column.layers], lag_ratio=.21),
                  run_time=1.34)
        self.bring_to_front(fossil)
        arrows = ash_targets(column)
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=.30), run_time=.73)
        self.at("slower clocks date")
        self.play(LaggedStart(*[GrowFromCenter(z) for z in column.zircons], lag_ratio=.30), run_time=1.04)
        occurs = label("Where ash occurs", column.x, 3.30, GOLD)
        self.play(FadeIn(occurs), run_time=.52)
        self.at("elsewhere other methods")
        other = RockColumn(x=-3.64, width=4.35, ash=(False, False))
        self.play(FadeIn(VGroup(other.layers, other.bone), shift=UP * .39), FadeOut(arrows), run_time=1.03)
        correlate = DashedLine(p(other.right + .10, column.bed), p(column.x - column.width / 2 - .10, column.bed),
                               color=GOLD, stroke_width=5, dash_length=.17)
        self.play(Create(correlate), run_time=.84)
        self.at("dated layers")
        self.play(FadeIn(label("Other methods", other.x, 3.30, TEXT)), run_time=.50)
        self.finish()


class S16Rule(SpokenScene):
    def construct(self):
        panels = TwoPanel("Bracket", "Floor", colors=(GOLD, TEAL), top=3.57, bottom=-3.05, size=40)
        bracket_col, floor_col = RockColumn(), RockColumn()
        left = VGroup(bracket_col.with_shells(), bracket_col.bracket)
        right = VGroup(floor_col.with_shells(), floor_col.ghosts(), floor_col.floor())
        panels.put(left, "left")
        panels.put(right, "right")
        self.at("two kinds of date")
        self.add(scope_tag(size=28))
        self.play(FadeIn(panels.left_frame), FadeIn(left[0], shift=UP * .28), run_time=1.12)
        self.play(FadeIn(panels.right_frame), FadeIn(right[0], shift=UP * .28), run_time=1.15)
        self.at("dated layers around")
        self.play(*[Indicate(bracket_col.layers[i][0], color=GOLD, scale_factor=1.015) for i in (1, 3)],
                  run_time=.86)
        self.play(Create(left[1]), bracket_col.layers[2][0].animate.set_fill("#927145"), run_time=.59)
        self.at("give a bracket")
        self.play(FadeIn(panels.left_head), run_time=.56)
        self.at("a group's oldest known")
        self.play(Indicate(floor_col.shells[0], color=YELLOW, scale_factor=1.20), run_time=.71)
        marker, pointer = right[2]
        self.play(FadeIn(marker, shift=DOWN * .34), GrowArrow(pointer), run_time=.65)
        self.at("gives a floor")
        self.play(FadeIn(right[1]), FadeIn(panels.right_head),
                  floor_col.layers[0][0].animate.set_fill("#437D7F"), run_time=.78)
        self.finish()


class S17End(EndCard):
    LINE = "Dated layers give a bracket; a first fossil gives a floor."
