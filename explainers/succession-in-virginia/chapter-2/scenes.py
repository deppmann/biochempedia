"""Why Succession Stays Open, chapter two of Succession in Virginia.

Chapter one's colour map continues here: gold for light, brown for soil, green
for early plants, teal for pines, orange for hardwoods, red for disturbance,
and blue for evidence and explanatory links. All the landscapes are schematic.
"""
from bp_parts import *  # noqa: F401,F403


SOIL = "#9A6B45"
EARLY = "#78C66B"
ORANGE = "#F29E4C"
LIGHT = GOLD
MAPLE = "#E88256"  # a second hardwood tone within the orange family

FIELD_GROUND = -1.35
GROUND = -1.53
PATCH_X = (-4.725, -1.575, 1.575, 4.725)
FIELD, FLOOD, STORM, FIRE = range(4)
INITIAL = ("field", "meadow", "closed", "pine")
AFTER = ("mown", "flooded", "gap", "burned")
REVEALED = ("mown", "flooded", "regrowth", "burned")
LATER = ("young pine", "meadow", "regrowth", "mixed")


def point(x, y):
    return np.array([x, y, 0.0])


def hardwood(x, base, height, radius, color=ORANGE):
    """Chapter one's three-lobed hardwood crown and brown trunk."""
    trunk = Line(point(x, base), point(x, base + height * 0.81),
                 color=SOIL, stroke_width=7)
    crown = VGroup(*[
        Circle(radius=radius * scale, stroke_color=color, stroke_width=2.7,
               fill_color=color, fill_opacity=0.52)
        .move_to(point(x + radius * dx, base + height + radius * dy))
        for dx, dy, scale in ((-0.51, -0.10, 0.72), (0.0, 0.17, 0.90), (0.55, -0.10, 0.72))
    ])
    return VGroup(trunk, crown)


def pine(x, base, height, width):
    """Chapter one's stacked triangular crowns."""
    trunk = Line(point(x, base), point(x, base + height * 0.7), color=SOIL, stroke_width=6)
    crowns = VGroup()
    for frac, scale in ((0.42, 1.0), (0.62, 0.78), (0.79, 0.56)):
        y = base + height * frac
        half = width * scale / 2
        crowns.add(Polygon(point(x - half, y), point(x + half, y),
                           point(x, y + height * 0.34),
                           stroke_color=TEAL, stroke_width=2.8, fill_color=TEAL, fill_opacity=0.5))
    return VGroup(trunk, crowns)


def grass(x, base, width, height, count=8, stroke=4.5):
    return VGroup(*[
        Line(point(px, base),
             point(px + (0.045 if i % 2 else -0.045),
                   base + height * (0.72 + 0.25 * ((i * 5) % 7) / 6)),
             color=EARLY, stroke_width=stroke)
        for i, px in enumerate(np.linspace(x - width / 2, x + width / 2, count))
    ])


def soil(x, ground, width, depth, opacity=0.65, color=SOIL):
    return Rectangle(width=width, height=depth, stroke_width=0,
                     fill_color=color, fill_opacity=opacity).move_to(point(x, ground - depth / 2))


def old_field():
    """The young field carried from the first film, on its original baseline."""
    ground = soil(0, FIELD_GROUND, 12.6, 1.15, 0.66)
    grassland = VGroup(grass(-4.7, FIELD_GROUND, 2.2, 1.0),
                       grass(-1.6, FIELD_GROUND, 2.2, 1.45),
                       grass(1.4, FIELD_GROUND, 2.1, 1.2))
    seedlings = VGroup(pine(3.3, FIELD_GROUND, 1.65, 0.72), pine(4.6, FIELD_GROUND, 2.0, 0.86))
    return ground, grassland, seedlings


def canopy(x, base, stage, wide=False):
    spacing = 1.52 if wide else 0.95
    radius = 0.78 if wide else 0.55
    outer = VGroup(hardwood(x - spacing, base, 3.17, radius),
                   hardwood(x + spacing, base, 3.26, radius))
    middle = hardwood(x, base, 3.34, radius)
    young = VGroup(hardwood(x - 0.30, base, 0.57, 0.20),
                   hardwood(x + 0.36, base, 0.43, 0.17))
    if stage == "closed":
        return VGroup(outer, middle)
    if stage == "regrowth":
        young = VGroup(hardwood(x - 0.30, base, 1.59, 0.36),
                       hardwood(x + 0.36, base, 1.17, 0.27))
    return VGroup(outer, young)


def patch_plants(i, stage):
    x = PATCH_X[i]
    if stage in ("closed", "gap", "regrowth"):
        return canopy(x, GROUND, stage)
    if stage in ("pine", "burned"):
        heights = (3.20, 3.65, 2.95) if stage == "pine" else (3.20, 2.1, 2.95)
        return VGroup(*[pine(x + dx, GROUND, h, w) for dx, h, w in
                        zip((-0.92, 0, 0.91), heights, (1.16, 1.42, 1.09))])
    if stage == "mixed":
        return VGroup(pine(x - 0.92, GROUND, 3.20, 1.16),
                      hardwood(x, GROUND, 2.4, 0.52), pine(x + 0.91, GROUND, 2.95, 1.09))
    if stage in ("field", "mown", "young pine"):
        height = {"field": 0.86, "mown": 0.33, "young pine": 0.54}[stage]
        trees = (0.95, 1.2) if stage != "young pine" else (1.9, 2.85)
        return VGroup(grass(x - 0.42, GROUND, 1.94, height),
                      pine(x + 0.64, GROUND, trees[0], 0.42),
                      pine(x + 1.04, GROUND, trees[1], 0.48))
    height = 1.32 if stage == "meadow" else 0.7
    return VGroup(grass(x - 0.14, GROUND, 2.32, height, count=13),
                  hardwood(x - 0.76, GROUND, 2.05, 0.45),
                  pine(x + 0.91, GROUND, 1.13, 0.46))


def remains(i):
    x = PATCH_X[i]
    roots = VGroup(*[
        ArcBetweenPoints(point(x + dx, GROUND - 0.07), point(x + dx * 1.20, GROUND - depth),
                         angle=0.58 * (-1 if dx < 0 else 1), color="#D0A377", stroke_width=3.4)
        for dx, depth in ((-0.79, 0.82), (-0.26, 0.57), (0.32, 0.84), (0.74, 0.66))[:(3, 2, 4, 3)[i]]
    ])
    seeds = VGroup(*[
        Ellipse(width=0.15, height=0.09, color="#D0A377", stroke_width=1.5, fill_opacity=0.86)
        .rotate((-1) ** j * 0.4).move_to(point(x + dx, GROUND - 0.32 - j % 2 * 0.35))
        for j, dx in enumerate((0.9, -0.56, 0.18, -1.05)[:(4, 3, 2, 1)[i]])
    ])
    return VGroup(roots, seeds)


def landscape(stages=INITIAL, legacies=False):
    beds = VGroup(*[
        soil(x, GROUND, 3.15, 1.34, 0.80, color)
        for x, color in zip(PATCH_X, (SOIL, "#896C55", "#A67852", "#8A5E43"))
    ])
    divisions = VGroup(*[
        DashedLine(point(x, -2.87), point(x, 2.53), dash_length=0.12,
                   dashed_ratio=0.34, stroke_width=2, stroke_opacity=0.45, color=GREY)
        for x in (-3.15, 0, 3.15)
    ])
    plants = VGroup(*[patch_plants(i, stage) for i, stage in enumerate(stages)])
    marks = VGroup(*[remains(i) for i in range(len(PATCH_X))]) if legacies else VGroup()
    world = VGroup(beds, divisions, plants, marks)
    world.beds, world.divisions, world.plants, world.legacies = beds, divisions, plants, marks
    return world


def patch_outline(i, color=RED, fill=0):
    x = PATCH_X[i]
    corners = (point(x - 1.48, -2.83), point(x + 1.48, -2.83),
               point(x + 1.48, 2.49), point(x - 1.48, 2.49))
    return Polygon(*corners, stroke_color=color, stroke_width=3.7,
                   fill_color=color, fill_opacity=fill)


def schematic():
    return scope_tag("schematic", size=28, color=TEXT)


def wind(i):
    x = PATCH_X[i]
    return VGroup(*[
        ArcBetweenPoints(point(x - 1.47 + 0.12 * j, y), point(x + 0.25, y + 0.31),
                         angle=(-1) ** j * 0.62, color=RED, stroke_width=4)
        for j, y in enumerate((1.2, 1.64, 2.10))
    ])


def floodwater(i, height):
    x = PATCH_X[i]
    top = GROUND + height
    return Polygon(point(x - 1.46, GROUND), point(x + 1.46, GROUND),
                   point(x + 1.46, top), point(x + 0.78, top - 0.12),
                   point(x + 0.11, top + 0.08), point(x - 0.52, top - 0.11),
                   point(x - 1.46, top), fill_color=BLUE, fill_opacity=0.48,
                   stroke_color=RED, stroke_width=2.3)


def flame_front(x, y, scale=1):
    tongues = VGroup(*[
        Polygon(point(-0.23, 0), point(-0.30, 0.38 * h), point(-0.04, 0.94 * h),
                point(0.11, 0.49 * h), point(0.27, 0.61 * h), point(0.26, 0.10 * h),
                stroke_color=RED, stroke_width=2.4, fill_color=RED, fill_opacity=0.66)
        .shift(point(0.28 * i, 0)) for i, h in enumerate((0.76, 1.0, 0.69))
    ])
    return tongues.scale(scale).move_to(point(x, y), aligned_edge=DOWN)


def mower(x):
    body = RoundedRectangle(width=0.93, height=0.36, corner_radius=0.07, stroke_color=RED,
                            fill_color=RED, fill_opacity=0.65).move_to(point(x, GROUND + 0.31))
    wheels = VGroup(*[Circle(0.11, color=TEXT, fill_color=BG, fill_opacity=1).move_to(point(x + d, GROUND + 0.12))
                      for d in (-0.31, 0.31)])
    handle = Line(point(x - 0.4, GROUND + 0.44), point(x - 0.73, GROUND + 0.91), color=RED, stroke_width=4)
    return VGroup(body, wheels, handle)


def light_comparison():
    panels = TwoPanel("Unbroken canopy", "Storm gap", colors=(ORANGE, ORANGE),
                      top=2.96, bottom=-2.62, gap=0.70, size=32)
    base = -2.15
    centers = (-3.3, 3.3)
    forests = VGroup(canopy(centers[0], base, "closed", wide=True),
                     canopy(centers[1], base, "gap", wide=True))
    beds = VGroup(*[soil(x, base, 5.64, 0.35, 0.82) for x in centers])
    values = [ValueTracker(0.001) for _ in centers]
    meters = VGroup()
    for meter_x, tracker in zip((-5.56, 5.56), values):
        # The blank scale conveys relative light without inventing a percentage.
        gauge = dial(tracker, point(meter_x, -1.85), radius=0.64, color=LIGHT, fmt=" ", size=28)
        meters.add(VGroup(gauge[0], gauge[1], gauge[2]))
    return panels, forests, beds, meters, values


def meter_focus():
    return VGroup(*[
        RoundedRectangle(width=1.53, height=1.14, corner_radius=0.12, stroke_width=0,
                         fill_color=GREY, fill_opacity=0.59).move_to(point(x, -1.68)).set_z_index(-1)
        for x in (-5.56, 5.56)
    ])


def prediction_question():
    mark = T("?", 49, LIGHT, weight=BOLD).move_to(point(0, 0.12))
    question = question_card("Which patch receives more light at ground level?", y=-3.21, size=33)
    return VGroup(mark, question)


def time_loop(x, y, scale=1.0, color=BLUE):
    return CurvedArrow(point(x + 0.36 * scale, y + 0.16 * scale),
                       point(x + 0.38 * scale, y - 0.16 * scale),
                       angle=1.64 * PI, color=color, stroke_width=3.8, tip_length=0.15)


def model_prediction():
    label = T("Oak–hickory forest", 34, ORANGE, weight=BOLD).move_to(point(0, 2.33))
    arrow = DashedLine(point(0, 1.96), point(0, 0.87), color=BLUE, stroke_width=4,
                       dash_length=0.13).add_tip(tip_length=0.17)
    return label, arrow


def route(x, y, scale=1.0):
    base = y - 0.64 * scale
    icons = VGroup(grass(x - 1.62 * scale, base, 0.96 * scale, 0.86 * scale, 5),
                   pine(x, base, 1.97 * scale, 0.95 * scale),
                   hardwood(x + 1.62 * scale, base, 1.28 * scale, 0.43 * scale))
    arrows = VGroup(*[
        Arrow(point(x + a * scale, y), point(x + b * scale, y), color=BLUE,
              buff=0, stroke_width=3.8, tip_length=0.16 * scale)
        for a, b in ((-1.02, -0.56), (0.55, 1.0))
    ])
    return icons, arrows


SUMMARY_X = -3.45
PLOT_X = 3.45
SOURCE_Y = 0.37


def summary_card():
    shell = RoundedRectangle(width=5.20, height=4.64, corner_radius=0.20, stroke_color=BLUE,
                             stroke_width=3.5, fill_color=BLUE, fill_opacity=0.22)
    shell.move_to(point(SUMMARY_X, SOURCE_Y))
    title = T("Regional summary", 34, BLUE, weight=BOLD).move_to(point(SUMMARY_X, 2.11))
    icons, arrows = route(SUMMARY_X, 0.03, scale=1.04)
    label = T("Schematic pattern", 28, TEXT).move_to(point(SUMMARY_X, -1.33))
    return shell, title, icons, arrows, label


def plot_frame(x=PLOT_X, y=SOURCE_Y, size=3.55):
    fill = Square(size, stroke_width=0, fill_color=BLUE, fill_opacity=0.27)
    fill.move_to(point(x, y))
    edge = Polygon(fill.get_corner(UL), fill.get_corner(UR), fill.get_corner(DR), fill.get_corner(DL),
                   stroke_color=BLUE, stroke_width=3.7, fill_opacity=0)
    stakes = VGroup(*[Dot(fill.get_corner(c), radius=0.065, color=TEXT) for c in (UL, UR, DL, DR)])
    return VGroup(fill, edge, stakes)


def plot_plants(snapshot, x=PLOT_X, y=SOURCE_Y, size=3.55, pine_growth=1, oak_growth=1):
    base = y - 0.36 * size
    plants = {
        "early": ("grass", "grass", "pine"),
        "middle": ("grass", "pine", "pine"),
        "late": ("grass", "pine", "oak"),
    }
    icons = VGroup()
    for i, (dx, kind) in enumerate(zip((-0.28, 0, 0.28), plants[snapshot])):
        px = x + dx * size
        if kind == "grass":
            icons.add(grass(px, base, 0.20 * size, 0.32 * size, 4, stroke=3.7))
        elif kind == "pine":
            icons.add(pine(px, base, (0.55 if i == 1 else 0.42) * size * pine_growth, 0.24 * size))
        else:
            icons.add(hardwood(px, base, 0.46 * size * oak_growth, 0.10 * size * oak_growth))
    return icons


def held_back_plot():
    return plot_plants("late", pine_growth=1.15, oak_growth=0.67)


def plot_title():
    return T("Same place, repeated record", 28, BLUE, weight=BOLD).move_to(point(PLOT_X, 2.72))


def quadrat(i):
    x, y, r = PATCH_X[i], -0.48, 1.43
    return Polygon(point(x - r, y - r), point(x + r, y - r),
                   point(x + r, y + r), point(x - r, y + r),
                   stroke_color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=0.15)


def species_token(kind, x, y, size=1):
    if kind == "grass":
        icon = grass(x, y - 0.34 * size, 0.75 * size, 0.66 * size, 5)
    elif kind == "pine":
        icon = pine(x, y - 0.35 * size, 0.74 * size, 0.55 * size)
    else:
        icon = hardwood(x, y - 0.36 * size, 0.50 * size, 0.24 * size)
    return icon


class S00Hook(SpokenScene):
    def construct(self):
        ground, grassland, seedlings = old_field()
        sunlight = VGroup(*[
            Polygon(point(x - 0.42, 2.67), point(x + 0.42, 2.67),
                    point(x + 0.18, FIELD_GROUND), point(x - 0.18, FIELD_GROUND),
                    fill_color=LIGHT, fill_opacity=0.20, stroke_width=0)
            for x in (-4.7, -2.4, 0.0, 2.4, 4.7)
        ])
        self.add(sunlight, ground, grassland, seedlings)
        self.at("The first film")
        self.play(grassland.animate.stretch(1.14, 1, about_edge=DOWN),
                  seedlings.animate.stretch(1.32, 1, about_edge=DOWN), run_time=2.15)
        self.at("changing the conditions")
        self.play(sunlight[-1].animate.set_fill(opacity=0.06), run_time=1.52)
        self.at("Why does a whole landscape", lead=0.45)
        question = fit_text("Why does succession stay open?", 11, 47, LIGHT, font=TITLE_FONT)
        question.move_to(point(0, 3.05))
        self.play(Write(question), run_time=2.1)
        self.at("Pull back from")
        world = landscape()
        self.play(FadeOut(question), FadeOut(sunlight), Transform(ground, world.beds[0]),
                  Transform(VGroup(grassland, seedlings), world.plants[0]), run_time=1.8)
        self.remove(ground, grassland, seedlings)
        self.add(world.beds[0], world.plants[0])
        reveal = VGroup(*world.beds[1:], *world.plants[1:], world.divisions)
        self.play(LaggedStart(*[FadeIn(m) for m in reveal], lag_ratio=0.14),
                  FadeIn(schematic()), run_time=1.9)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Succession in Virginia"
    TITLE = "Why Succession Stays Open"

    def construct(self):
        self.add(landscape())
        title = fit_text(self.TITLE, 11.5, 53, font=TITLE_FONT).move_to(point(0, 3.19))
        lesson = T(self.LESSON, 28, TEAL, weight=BOLD).move_to(point(0, -3.32))
        self.play(FadeIn(title), FadeIn(lesson), run_time=0.43)
        self.wait(1.1)
        self.play(FadeOut(title), FadeOut(lesson), run_time=0.43)


class S02Patchwork(SpokenScene):
    def construct(self):
        world = landscape()
        self.add(world, schematic())
        self.at("Different patches carry")
        outlines = [patch_outline(i, BLUE) for i in range(4)]
        self.play(LaggedStart(*[ShowPassingFlash(o, time_width=0.85) for o in outlines],
                             lag_ratio=0.26), run_time=2.6)

        self.at("A storm opens")
        gust = wind(STORM)
        middle = world.plants[STORM][1]
        self.play(Create(gust), Rotate(middle, angle=-0.50, about_point=point(PATCH_X[STORM], GROUND)),
                  run_time=1.2)
        young = patch_plants(STORM, "gap")[1]
        scars = [remains(i) for i in range(4)]
        self.play(FadeOut(gust), FadeOut(middle, shift=DOWN * 0.46 + RIGHT * 0.45),
                  FadeIn(young), Create(scars[STORM]), run_time=1.45)

        self.at("Flood water covers")
        water = floodwater(FLOOD, 0.14)
        self.add(water)
        self.play(Transform(water, floodwater(FLOOD, 1.23)), run_time=1.0)
        self.play(FadeOut(water, shift=DOWN * 0.21),
                  Transform(world.plants[FLOOD], patch_plants(FLOOD, "flooded")),
                  Create(scars[FLOOD]), run_time=1.35)

        self.at("Fire crosses a third")
        front = flame_front(PATCH_X[FIRE] - 1, GROUND)
        self.play(FadeIn(front), run_time=0.32)
        self.play(front.animate.shift(RIGHT * 1.9),
                  Transform(world.plants[FIRE], patch_plants(FIRE, "burned")), run_time=1.38)
        self.play(FadeOut(front), Create(scars[FIRE]), run_time=0.65)

        self.at("People keep mowing")
        machine = mower(PATCH_X[FIELD] - 1.04)
        self.play(FadeIn(machine), run_time=0.32)
        self.play(machine.animate.shift(RIGHT * 1.75),
                  Transform(world.plants[FIELD][0], patch_plants(FIELD, "mown")[0]),
                  run_time=1.45)
        self.play(FadeOut(machine), Create(scars[FIELD]), run_time=0.66)

        self.at("Each disturbance removes")
        self.play(LaggedStart(*[ShowPassingFlash(patch_outline(i), time_width=0.75)
                                for i in (STORM, FLOOD, FIRE, FIELD)], lag_ratio=0.31),
                  run_time=3.05)
        terms = VGroup(*[T(term, 30, "#E7B889", weight=BOLD) for term in ("Soil", "Roots", "Seeds")])
        terms.arrange(RIGHT, buff=0.85).move_to(point(0, 3.17))
        self.at("different soil")
        self.play(FadeIn(terms[0]), run_time=0.46)
        self.at("roots and seeds")
        self.play(FadeIn(terms[1]), run_time=0.35)
        self.at("and seeds")
        self.play(FadeIn(terms[2]), run_time=0.42)
        self.finish()


class S03Predict(SpokenScene):
    def construct(self):
        world = landscape(AFTER, legacies=True)
        self.add(world)
        panels, forests, beds, meters, _ = light_comparison()
        focus = patch_outline(STORM)
        self.at("Compare an unbroken")
        self.play(Create(focus), run_time=0.5)
        self.play(FadeOut(world, scale=1.07), FadeOut(focus),
                  FadeIn(VGroup(forests, beds), scale=0.9), run_time=1.26)
        self.play(FadeIn(panels), run_time=0.86)
        self.at("Which patch will")
        question = prediction_question()
        self.play(FadeIn(question), run_time=1.24)
        self.at("light at ground")
        self.play(LaggedStart(*[FadeIn(meter) for meter in meters], lag_ratio=0.23), run_time=1.63)
        self.at("Watch the two light meters")
        focus = meter_focus()
        self.play(FadeIn(focus), run_time=0.9)
        self.at("then make your prediction")
        self.play(*[backing.animate.set_fill(opacity=0.72) for backing in focus], run_time=1.85)
        self.wait(max(0.07, self.narration_s + 0.06 - self.elapsed()))
        self.play(FadeOut(focus), run_time=0.22)
        self.finish()


class S04Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        panels, forests, beds, meters, _ = light_comparison()
        self.add(forests, beds, panels, meters, prediction_question())
        self.wait(4.5)


class S05Reveal(SpokenScene):
    def construct(self):
        panels, forests, beds, meters, values = light_comparison()
        self.add(forests, beds, panels, meters)
        self.at("The gap meter")
        beam = Polygon(point(2.68, 2.14), point(3.90, 2.14), point(4.26, -2.13),
                       point(2.33, -2.13), fill_color=LIGHT, fill_opacity=0.20, stroke_width=0)
        beam.set_z_index(-1)
        self.add(beam)
        self.play(beam.animate.set_fill(opacity=0.41), values[1].animate.set_value(0.87), run_time=2.05)

        self.at("Saplings already waiting")
        young = forests[1][1]
        self.play(Indicate(young, color=LIGHT, scale_factor=1.08), run_time=1.1)
        self.at("grow faster in")
        self.play(Transform(young, canopy(3.3, -2.15, "regrowth", wide=True)[1]), run_time=2.26)
        self.at("older trees remain")
        self.play(Indicate(forests[1][0], color=ORANGE, scale_factor=1.02), run_time=1.65)

        self.at("forest now holds")
        world = landscape(REVEALED, legacies=True)
        self.play(FadeOut(panels), FadeOut(meters), FadeOut(beam), run_time=0.5)
        self.play(FadeOut(forests[0]), FadeOut(beds[0]),
                  Transform(forests[1], world.plants[STORM]),
                  Transform(beds[1], world.beds[STORM]), run_time=1.34)
        self.remove(forests, beds)
        self.add(world.beds[STORM], world.plants[STORM])
        neighbors = VGroup(world.divisions, world.legacies)
        for i in (FIELD, FLOOD, FIRE):
            neighbors.add(world.beds[i], world.plants[i])
        self.play(FadeIn(neighbors), run_time=1.06)
        self.at("disturbance can redirect")
        outline = patch_outline(STORM, fill=0.19)
        self.play(FadeIn(outline), run_time=1.7)
        self.at("without resetting")
        self.play(FadeOut(outline), FadeIn(schematic()), run_time=1.75)
        self.finish()


class S06Scale(SpokenScene):
    def construct(self):
        world = landscape(REVEALED, legacies=True)
        self.add(world, schematic())
        self.at("Storms insects floods")
        marks = []
        for i, x in enumerate((PATCH_X[STORM], PATCH_X[FIRE] + 0.69, PATCH_X[FLOOD], PATCH_X[FIRE], PATCH_X[FIELD])):
            circle = Circle(1.03, stroke_color=RED, stroke_width=5.3, fill_color=RED, fill_opacity=0.48)
            circle.move_to(point(x, 0.3 + 0.5 * (i % 2)))
            marks.append(Succession(GrowFromCenter(circle), FadeOut(circle, scale=1.18)))
        self.play(LaggedStart(*marks, lag_ratio=0.54), run_time=5.4)

        self.at("Some patches change quickly")
        self.play(Transform(world.plants[FIELD], patch_plants(FIELD, "young pine")), run_time=2.0)
        self.at("Others remain similar")
        slow = patch_outline(STORM, BLUE, fill=0.10)
        self.play(FadeIn(slow), run_time=1.12)
        self.play(Transform(world.plants[FLOOD], patch_plants(FLOOD, "meadow")), run_time=1.75)
        self.at("Together they form")
        loop = time_loop(-1.86, 3.10, scale=1.05)
        histories = place_label(T("Different histories", 33, BLUE, weight=BOLD), loop, dirs=(RIGHT,), buff=0.38)
        self.play(FadeOut(slow), Create(loop), FadeIn(histories), run_time=1.25)
        self.play(Transform(world.plants[FIRE], patch_plants(FIRE, "mixed")), run_time=2.6)
        self.finish()


class S07Climax(SpokenScene):
    def construct(self):
        world = landscape(LATER, legacies=True)
        self.add(world)
        self.at("Older models called")
        focus = patch_outline(STORM, BLUE)
        self.play(Create(focus), run_time=0.87)
        base = -1.95
        forest = VGroup(hardwood(-2.25, base, 2.67, 0.79), hardwood(0, base, 1.72, 0.59),
                        hardwood(2.24, base, 2.69, 0.79))
        bed = soil(0, base, 9.90, 1.08, 0.77)
        self.play(FadeOut(VGroup(world, focus), scale=1.07), FadeIn(VGroup(bed, forest), scale=0.94),
                  run_time=1.65)
        self.at("climax community")
        title = T("Climax community · model late stage", 34, BLUE, weight=BOLD)
        title.move_to(point(0, 3.28))
        self.play(FadeIn(title), run_time=1.1)

        self.at("For most of Virginia")
        self.play(Indicate(forest, color=ORANGE, scale_factor=1.03), run_time=2.05)
        self.at("Oak Hickory Forest")
        label, predict = model_prediction()
        self.play(FadeIn(label), run_time=0.95)
        self.at("useful as a prediction")
        bottom = bed.get_bottom()[1]
        bounds = Polygon(point(-4.95, bottom), point(4.95, bottom), point(4.95, 1.68), point(-4.95, 1.68),
                         fill_color=BLUE, fill_opacity=0.18, stroke_color=BLUE, stroke_width=3)
        bounds.set_z_index(-2)
        self.play(FadeIn(bounds), Create(predict), run_time=1.48)

        self.at("It is not a claim")
        self.play(FadeOut(bounds), Rotate(forest[1], angle=-1.18, about_point=point(0, base)), run_time=1.25)
        sapling = hardwood(0, base, 0.88, 0.29)
        loop = time_loop(-1.53, bottom - 0.4, scale=0.72, color=LIGHT)
        note = place_label(T("Not a finish line", 28, LIGHT), loop, dirs=(RIGHT,), buff=0.23)
        self.play(GrowFromPoint(sapling, point(0, base)), Create(loop), FadeIn(note), run_time=1.55)
        self.finish()


class S08Path(SpokenScene):
    def construct(self):
        label, stem = model_prediction()
        base = -2.25
        x = 3.33
        branches = [Arrow(point(0, 0.88), point(sign * x, 0.15), color=BLUE,
                          stroke_width=4, tip_length=0.18, buff=0.04) for sign in (-1, 1)]
        shaded = Polygon(point(-5.97, 0.06), point(-0.64, 0.06),
                         point(-0.64, -2.55), point(-5.97, -2.55),
                         fill_color=GREY, fill_opacity=0.16, stroke_width=0)
        oak_stand = VGroup(hardwood(-4.77, base, 1.68, 0.62), hardwood(-1.88, base, 1.68, 0.62))
        left_bed = soil(-x, base, 5.32, 0.44, 0.78)
        right_bed = soil(x, base, 5.32, 0.44, 0.78)
        maple = hardwood(-x, base, 0.64, 0.28, MAPLE)
        self.add(label, stem)
        self.at("Without fire")
        self.play(GrowArrow(branches[0]), FadeIn(VGroup(shaded, left_bed, oak_stand)), run_time=1.38)
        self.at("red maple can")
        self.add(maple)
        self.play(Transform(maple, hardwood(-x, base, 1.56, 0.53, MAPLE)), run_time=1.67)
        can = boxed_label("Red maple can mix in", ORANGE, size=29, min_size=28)
        can.move_to(point(-x, -3.15))
        self.play(FadeIn(can), run_time=0.71)

        self.at("Elsewhere disturbance")
        fire = flame_front(x, base, scale=0.88)
        mix = VGroup(grass(1.63, base, 1.17, 0.75),
                     pine(3.12, base, 1.9, 0.92), hardwood(4.76, base, 1.36, 0.51))
        self.play(GrowArrow(branches[1]), FadeIn(right_bed), FadeIn(fire), run_time=1.12)
        self.play(FadeOut(fire), LaggedStart(*[GrowFromPoint(m, m.get_bottom()) for m in mix],
                                            lag_ratio=0.18), run_time=1.53)
        may = boxed_label("Disturbance may favor species", RED, size=29, min_size=28)
        may.move_to(point(x, -3.15))
        self.play(FadeIn(may), run_time=0.68)

        self.at("The result depends")
        factors = VGroup(T("Disturbance", 29, RED), T("Nearby organisms", 29, TEXT),
                         T("Conditions that remain", 29, "#E7B889")).arrange(RIGHT, buff=0.92)
        factors.move_to(point(0, 3.12))
        self.play(FadeIn(factors[0]), Indicate(branches[1], color=RED, scale_factor=1.03), run_time=1.72)
        self.at("nearby organisms")
        self.play(FadeIn(factors[1]), Indicate(mix, color=TEAL, scale_factor=1.03), run_time=1.2)
        self.at("conditions that remain")
        self.play(FadeIn(factors[2]), Indicate(VGroup(left_bed, right_bed), color=SOIL, scale_factor=1),
                  run_time=1.15)
        self.finish()


class S09Evidence(SpokenScene):
    def construct(self):
        specimens = []
        for x, y, stage, index in ((-4.38, 0.58, "meadow", FLOOD), (-1.55, 0.10, "field", FIELD),
                                    (1.23, -0.32, "pine", FIRE), (4.23, -0.72, "closed", STORM)):
            frame = RoundedRectangle(corner_radius=0.13, width=2.64, height=2.27,
                                     stroke_color=BLUE, stroke_width=2.8, fill_color=BLUE, fill_opacity=0.22)
            frame.move_to(point(x, y))
            picture = patch_plants(index, stage).scale(0.47).move_to(point(x, y - 0.19))
            specimens.append(VGroup(frame, picture))
        self.add(specimens[0])
        self.at("How can ecologists")
        self.play(LaggedStart(*[FadeIn(card) for card in specimens[1:]], lag_ratio=0.48), run_time=2.9)

        self.at("One source presents")
        shell, title, icons, arrows, label = summary_card()
        stack = VGroup(*[
            VMobject(stroke_color=BLUE, stroke_opacity=0.5, stroke_width=2.5)
            .set_points_as_corners([point(-0.80, 2.44 + d), point(-0.80 + d, 2.44 + d),
                                    point(-0.80 + d, -1.89 + d), point(-0.80, -1.89 + d)])
            for d in (0.33, 0.61)
        ])
        self.play(LaggedStart(*[FadeOut(c, target_position=shell.get_center()) for c in specimens],
                             lag_ratio=0.12), FadeIn(stack), FadeIn(shell), run_time=1.6)
        self.play(FadeIn(title), run_time=0.75)

        self.at("the usual piedmont")
        self.play(LaggedStart(FadeIn(icons[0]), GrowArrow(arrows[0]), FadeIn(icons[1]),
                              GrowArrow(arrows[1]), FadeIn(icons[2]), lag_ratio=0.55),
                  run_time=3.2)
        self.at("summary gives a pattern")
        self.play(FadeOut(stack), FadeIn(label), run_time=1.0)
        self.play(LaggedStart(*[Indicate(a, color=BLUE, scale_factor=1.09) for a in arrows],
                             lag_ratio=0.42), run_time=1.4)
        self.finish()


class S10Plot(SpokenScene):
    def construct(self):
        self.add(*summary_card())
        frame = plot_frame()
        title = plot_title()
        plants = plot_plants("early")
        self.at("Another source marks")
        self.play(FadeIn(frame[0]), Create(frame[1]), run_time=1.1)
        self.play(LaggedStart(*[GrowFromCenter(stake) for stake in frame[2]], lag_ratio=0.28),
                  FadeIn(plants), run_time=1.22)
        self.at("returns to the exact")
        self.play(Transform(plants, plot_plants("middle")), run_time=1.4)
        self.play(FadeIn(title), run_time=0.65)

        self.at("At Glacier Bay")
        glaciers = T("Glacier Bay", 28, TEXT).move_to(point(PLOT_X, -1.82))
        self.play(FadeIn(glaciers), run_time=0.83)
        self.at("resurveys found that plots")
        self.play(Transform(plants, plot_plants("late", oak_growth=0.67)), run_time=1.55)
        minis = VGroup(*[
            VGroup(plot_frame(x, -2.86, 0.95), plot_plants(snap, x, -2.86, 0.95))
            for x, snap in ((1.98, "early"), (3.45, "late"), (4.92, "middle"))
        ])
        varied = T("Timing varied", 28, BLUE, weight=BOLD).move_to(point(PLOT_X, -1.84))
        self.play(FadeOut(glaciers), run_time=0.37)
        self.play(FadeIn(varied),
                  LaggedStart(*[FadeIn(p, shift=UP * 0.13) for p in minis], lag_ratio=0.28),
                  run_time=1.49)

        self.at("Early arrivals sometimes")
        earlier, later = plants[1], plants[2]
        self.play(frame[0].animate.set_fill(opacity=0.43),
                  Transform(earlier, held_back_plot()[1]), run_time=2.0)
        self.play(Indicate(later, color=LIGHT, scale_factor=1.07), run_time=1.05)
        self.at("One plot gives detail")
        self.play(LaggedStart(*[FadeOut(p) for p in minis], lag_ratio=0.24),
                  FadeOut(varied), frame[0].animate.set_fill(opacity=0.27), run_time=1.9)
        self.finish()


class S11Compare(SpokenScene):
    def construct(self):
        summary = summary_card()
        plot = plot_frame()
        sample = held_back_plot()
        self.add(*summary, plot, sample, plot_title())
        self.at("Use each source")
        self.play(summary[0].animate.set_fill(opacity=0.35), plot[0].animate.set_fill(opacity=0.38),
                  run_time=2.35)

        self.at("A regional summary")
        broad = T("Broad tendency", 30, TEXT, weight=BOLD).move_to(summary[4])
        self.play(swap(summary[4], broad, run_time=1.16), plot[0].animate.set_fill(opacity=0.19),
                  LaggedStart(*[Indicate(a, color=LIGHT, scale_factor=1.05) for a in summary[3]],
                              lag_ratio=0.36), run_time=2.25)
        self.at("A dated plot tests")
        detail = T("One place in detail", 30, BLUE).move_to(point(PLOT_X, -1.87))
        self.play(FadeIn(detail), plot[0].animate.set_fill(opacity=0.42), summary[0].animate.set_fill(opacity=0.22),
                  run_time=2.45)

        self.at("Agreement can strengthen")
        model = boxed_label("Model scope", LIGHT, size=32, min_size=28, pad=0.24,
                            fill_opacity=0.36)
        model.box.stretch_to_fit_height(1.19)
        model.move_to(point(0, -3.11))
        feeds = [
            Arrow(point(x * 0.83, -2.18), point(x * 0.24, -2.46), color=BLUE,
                  buff=0, stroke_width=3.8, tip_length=0.17)
            for x in (SUMMARY_X, PLOT_X)
        ]
        self.play(LaggedStart(*[GrowArrow(a) for a in feeds], lag_ratio=0.28),
                  plot[0].animate.set_fill(opacity=0.30), run_time=0.88)
        self.play(FadeIn(model), run_time=0.59)
        self.play(model.box.animate.stretch_to_fit_width(5.74), run_time=1.42)
        self.at("Differences reveal where")
        self.play(model.box.animate.stretch_to_fit_width(2.78), run_time=2.30)
        self.finish()


class S12Biodiversity(SpokenScene):
    def construct(self):
        world = landscape(LATER, legacies=True)
        self.add(world)
        self.at("Succession also changes")
        measure = T("Species count", 31, LIGHT, weight=BOLD).move_to(point(-4.1, -3.36))
        label = T("Sampled patch", 31, BLUE, weight=BOLD).move_to(point(PATCH_X[STORM], 3.19))
        patch = quadrat(FIELD)
        self.play(FadeIn(patch), run_time=1.3)
        kinds = ("grass", "pine", "oak")
        tallies = [species_token(kind, -1.34 + i * 1.34, -3.36, size=0.93)
                   for i, kind in enumerate(kinds)]
        self.at("variety of living")
        self.play(FadeIn(measure), LaggedStart(*[GrowFromCenter(token) for token in tallies[:2]],
                                              lag_ratio=0.34), run_time=1.85)

        self.at("A species count can rise", lead=0.45)
        self.play(Transform(patch, quadrat(FLOOD)), run_time=0.6)
        self.play(GrowFromCenter(tallies[2]), run_time=0.45)
        self.at("fall between")
        self.play(Transform(patch, quadrat(STORM)), FadeOut(VGroup(*tallies[:2])), run_time=1.0)

        self.at("Scientists must name")
        self.play(Indicate(measure, color=LIGHT, scale_factor=1.06), run_time=1.40)
        self.at("the patch they sampled")
        self.play(FadeIn(label), run_time=0.65)
        self.play(patch.animate.set_fill(opacity=0.26), run_time=1.58)
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        world = landscape(LATER, legacies=True)
        self.add(world, schematic())
        self.at("what stage comes next")
        old = fit_text("What stage comes next?", 10.5, 38, TEXT, font=TITLE_FONT)
        old.move_to(point(0, 3.16))
        self.play(Write(old), run_time=1.35)

        prompts = (("Ask what changed", "What changed?", FIELD, RED),
                   ("what remained", "What remained?", FLOOD, "#E7B889"),
                   ("what evidence tracks", "What evidence?", STORM, BLUE))
        active = VGroup()
        for phrase, words, i, color in prompts:
            self.at(phrase, lead=0.28)
            if i == FIELD:
                self.play(FadeOut(old), run_time=0.22)
            x = PATCH_X[i]
            prompt = fit_text(words, 4.5, 30, color, font=TITLE_FONT).move_to(point(x, 3.18))
            arrow = Arrow(point(x, 2.85), point(x, 2.27), color=color,
                          stroke_width=4, tip_length=0.16, buff=0.05)
            outline = patch_outline(i, color, fill=0.15)
            self.play(FadeIn(prompt), GrowArrow(arrow), FadeIn(outline), run_time=0.56)
            active.add(prompt, arrow, outline)

        self.at("This connects succession")
        self.play(FadeOut(active), run_time=0.59)
        routes = VGroup(*[
            CurvedArrow(point(a, y), point(b, y), angle=angle, color=LIGHT,
                        stroke_width=4, tip_length=0.22)
            for a, b, y, angle in ((-6.02, -3.68, 1.45, -0.79), (-2.87, -0.51, 0.92, 0.68),
                                  (0.56, 2.60, 1.10, 0.93))
        ])
        self.play(LaggedStart(*[Create(a) for a in routes], lag_ratio=0.42), run_time=1.61)
        self.at("room for different routes")
        needles = world.plants[FIELD][2]
        saplings = world.plants[STORM][1]
        self.play(needles.animate.scale(1.10, about_edge=DOWN),
                  saplings.animate.scale(1.28, about_edge=DOWN), run_time=1.64)
        self.finish()


class S14End(EndCard):
    LINE = "Disturbance can redirect succession, leaving a patchwork of stages."
