"""Who Unlocks the Matter?

Colour map from the earlier film: pale blue pairs represent nitrogen gas, green
dots ammonium inside a nodule, teal dots fixed nitrogen, gold dots plant sugar,
purple rods bacteria, and white threads fungi. Grey locks depict locked matter
and dark grey arrows depict the one-way benefit in the pathogen example.
"""
from bp_parts import *  # noqa: F401,F403
from bp_style import EndCard, TitleCard


CREAM = "#FAF2DC"
INK = "#292C37"
PALE_BLUE = "#9DD9F3"
BLUE_INK = "#265B75"
PURPLE = "#B58CD9"
PURPLE_INK = "#5F397B"
AMMONIUM = "#85C97E"
TEAL_INK = "#14666B"
GOLD_INK = "#85530A"
ORANGE_M = "#F29E4C"
BROWN = "#A67C52"
SOIL = "#70513C"
DARK_GREY = "#667078"
STONE = "#455158"
LEAF = "#518357"
DEEP_LEAF = "#315A45"
SKY = "#E1EDF0"
EARTH = "#D8BA97"
PINK = "#D99383"
GUT_WALL = "#B66759"
RUST = "#983E30"

QUESTION = "Who can use nitrogen gas?"
OPTIONS = ("plants", "animals", "some microbes")
CHIPS_AT = (3.65, 0.55, 0)
QUESTION_STYLE = {"y": -3.13, "size": 33, "chip_size": 30, "color": GOLD_INK}


def p(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, color=INK, size=31):
    return T(text, size, color, weight=SEMIBOLD).move_to(p(x, y))


def stage(scene):
    config.background_color = CREAM
    scene.camera.background_color = ManimColor(CREAM)
    scene.add(scope_tag(color=STONE))


def slab(w, h, x, y, fill, stroke=None, radius=0.22):
    return RoundedRectangle(width=w, height=h, corner_radius=radius,
                            stroke_color=stroke or fill, stroke_width=2.5 if stroke else 0,
                            fill_color=fill, fill_opacity=1).move_to(p(x, y))


def path(points, color, width):
    return VMobject(stroke_color=color, stroke_width=width).set_points_smoothly(
        [p(*point) for point in points]
    )


def arrow(start, end, color, width=7):
    return Arrow(p(*start), p(*end), buff=0, color=color, stroke_width=width, tip_length=0.25)


def dot(x, y, color, edge, radius=0.105):
    return Dot(p(x, y), radius=radius, color=color).set_stroke(edge, width=1.65)


def nitrogen(x, y, scale=1):
    return VGroup(dot(x - 0.118 * scale, y, PALE_BLUE, BLUE_INK, 0.102 * scale),
                  dot(x + 0.118 * scale, y, PALE_BLUE, BLUE_INK, 0.102 * scale))


def rod(x, y, scale=1, angle=0.25):
    return slab(0.60 * scale, 0.24 * scale, x, y, PURPLE, PURPLE_INK,
                radius=0.11 * scale).rotate(angle)


def lock(x, y, scale=1, opened=False):
    shackle = Arc(radius=0.205, start_angle=0, angle=PI, color=DARK_GREY,
                  stroke_width=5).shift(UP * 0.08)
    if opened:
        shackle.rotate(-0.8, about_point=shackle.get_left()).shift(UP * 0.11 + RIGHT * 0.055)
    body = slab(0.59, 0.38, 0, -0.10, "#A8B0B2", STONE, radius=0.07)
    keyhole = dot(0, -0.09, STONE, STONE, 0.038)
    return VGroup(shackle, body, keyhole).scale(scale).shift(p(x, y))


def tracker(states, dim=False):
    rail = Line(p(-4.6, -3.35), p(3.12, -3.35), stroke_width=4, color=DARK_GREY)
    names = VGroup(label("locked", -5.32, -3.35, STONE, 28),
                   label("usable", 3.94, -3.35, TEAL_INK, 28))
    icons = VGroup(*[lock(*lock_slot(i, opened), 0.62, opened)
                     for i, opened in enumerate(states) if opened is not None])
    group = VGroup(rail, names, icons)
    if dim:
        rail.set_opacity(0.38)
        icons.set_opacity(0.48)
    return group, icons


def lock_slot(i, opened):
    return ((1.70 + 0.56 * i) if opened else (-4.05 + 0.56 * i), -3.29)


def unlock(scene, icon, index, duration=1.05):
    opened = lock(*lock_slot(index, False), 0.62, True)
    scene.play(Transform(icon, opened), run_time=0.32)
    scene.play(icon.animate.move_to(lock(*lock_slot(index, True), 0.62, True)), run_time=duration)


def field():
    sky = slab(13.12, 3.38, 0, 1.18, SKY, radius=0.28)
    soil = slab(13.12, 2.62, 0, -1.51, EARTH, radius=0.28)
    surface = Line(p(-6.37, -0.34), p(6.37, -0.34), stroke_width=5, color=BROWN)
    pockets = VGroup(*[Ellipse(width=w, height=h, fill_color=c, fill_opacity=1, stroke_width=0)
                       .rotate(a).move_to(p(x, y))
                       for x, y, w, h, a, c in [
                           (-5.55, -2.16, 1.0, 0.24, 0.13, "#E7CBA6"),
                           (-4.38, -1.05, 0.58, 0.18, -0.2, "#C7A783"),
                           (-1.2, -2.37, 0.67, 0.16, 0.17, "#C7A783"),
                           (1.75, -0.96, 0.67, 0.21, 0.2, "#E7CBA6"),
                           (2.18, -2.26, 0.90, 0.19, -0.12, "#C7A783"),
                           (4.93, -1.95, 0.94, 0.23, 0.17, "#E7CBA6"),
                       ]])
    return VGroup(sky, soil, surface, pockets)


def leaf(x, y, width, angle, color=LEAF, edge=DEEP_LEAF):
    left, tip = p(-0.50, 0), p(0.5, 0)
    shape = VMobject(fill_color=color, fill_opacity=1, stroke_color=edge, stroke_width=2.4)
    shape.start_new_path(left)
    shape.add_cubic_bezier_curve_to(p(-0.18, 0.36), p(0.22, 0.34), tip)
    shape.add_cubic_bezier_curve_to(p(0.21, -0.34), p(-0.20, -0.32), left)
    vein = Line(left * 0.7, tip * 0.67, color=edge, stroke_width=1.8)
    return VGroup(shape, vein).scale(width).rotate(angle).shift(p(x, y))


def soybean():
    stem = path([(-2.95, -0.36), (-3.01, 0.58), (-3.16, 1.46), (-3.15, 2.48)], DEEP_LEAF, 15)
    roots = VGroup(
        path([(-2.95, -0.34), (-3.11, -1.14), (-3.05, -1.85), (-3.3, -2.50)], SOIL, 10),
        path([(-3.10, -0.91), (-3.68, -1.21), (-4.05, -1.73), (-4.46, -1.93)], SOIL, 6),
        path([(-3.08, -1.23), (-2.5, -1.69), (-2.19, -2.02), (-1.94, -2.14)], SOIL, 6),
        path([(-3.05, -1.82), (-3.61, -2.03), (-3.90, -2.40)], SOIL, 4),
    )
    leaves = VGroup(*[leaf(x, y, w, a) for x, y, w, a in [
        (-3.76, 0.44, 1.64, 0.36), (-2.33, 0.91, 1.65, 0.39),
        (-3.91, 1.49, 1.76, -0.35), (-2.47, 1.94, 1.57, 0.44),
        (-3.34, 2.37, 1.07, -0.73),
    ]])
    nodules = VGroup(*[dot(x, y, PINK, GUT_WALL, r) for x, y, r in [
        (-3.75, -1.27, 0.18), (-2.52, -1.66, 0.23), (-3.58, -2.04, 0.13)]])
    return VGroup(stem, leaves, roots, nodules)


def deer():
    coat = "#A46E4B"
    legs = VGroup(*[path([(x, 0.63), (x - 0.12, 0.16), (x - 0.11, -0.28)], SOIL, 7)
                    for x in (-0.09, 0.16, 0.96, 1.15)])
    body = Ellipse(width=1.85, height=0.9, color=SOIL, fill_color=coat, fill_opacity=1).move_to(p(0.54, 0.74))
    neck = path([(0.98, 0.81), (1.24, 1.10), (1.42, 1.48)], coat, 26)
    head = Ellipse(width=0.75, height=0.44, color=SOIL, fill_color=coat,
                   fill_opacity=1).rotate(-0.2).move_to(p(1.65, 1.52))
    ear = leaf(1.29, 1.76, 0.5, -0.85, coat, SOIL)
    tail = leaf(-0.42, 0.96, 0.55, -0.60, coat, SOIL)
    return VGroup(legs, tail, body, neck, ear, head, dot(1.69, 1.60, INK, INK, 0.046))


def teen():
    clothes, skin = "#486783", "#B78260"
    pants = VGroup(*[path([(4.55, 0.57), (x, 0.22), (x, -0.26)], clothes, 13)
                     for x in (4.30, 4.80)])
    arms = VGroup(*[path([(x, 1.32), (x + offset, 0.98), (x + offset, 0.76)], skin, 10)
                    for x, offset in ((4.25, -0.19), (4.85, 0.19))])
    torso = slab(0.74, 0.88, 4.55, 1.03, "#698EAB", clothes)
    head = Ellipse(width=0.62, height=0.76, color=SOIL, fill_color=skin,
                   fill_opacity=1).move_to(p(4.56, 1.84))
    hair = Arc(radius=0.30, start_angle=0.21, angle=2.55, arc_center=p(4.53, 1.96),
               stroke_color=INK, stroke_width=10)
    return VGroup(pants, arms, torso, head, hair, dot(4.70, 1.91, INK, INK, 0.035))


def gut(scale=1):
    """Thick intestinal wall and open channel, reused across the film."""
    route = [(-2.05, 0.98), (-1.7, 1.39), (-0.28, 1.38), (1.45, 1.40),
             (2.02, 0.92), (2.04, 0.10), (1.65, -0.59), (0.78, -0.82), (0.54, -1.37)]
    boundary = path(route, GUT_WALL, 132)
    wall = path(route, PINK, 122)
    channel = path(route, "#F8DDC4", 58)
    return VGroup(boundary, wall, channel).scale(scale, scale_stroke=scale < 1)


def fiber(x, y, scale=1):
    return VGroup(path([(-0.98, -0.05), (-0.65, 0.30), (-0.31, -0.20),
                        (0.16, 0.23), (0.57, -0.17), (0.96, 0.11)], GOLD_INK, 7),
                  path([(-0.87, 0.14), (-0.46, -0.15), (0.00, 0.30), (0.41, -0.09),
                        (0.89, 0.28)], GOLD, 6)).scale(scale).shift(p(x, y))


def fallen_leaf():
    return leaf(0.1, -0.37, 2.3, 0.20, BROWN, SOIL)


def air_cloud():
    return VGroup(*[nitrogen(x, y, 1.35) for x, y in
                    [(-5.2, 1.82), (-4.23, 2.40), (-1.9, 2.48), (-0.86, 1.81),
                     (0.68, 2.43), (2.74, 2.24), (3.61, 1.29), (5.56, 0.57)]])


def predict_world():
    soil = slab(7.73, 5.3, -2.54, 0.18, EARTH, radius=0.32)
    roots = soybean()[2:].scale(1.75).move_to(p(-2.62, 0.24))
    # Strokes have screen-space widths, so thicken the roots in the close-up.
    for branch in roots[0]:
        branch.set_stroke(width=branch.get_stroke_width() * 1.7)
    return VGroup(soil, roots)


def root_focus(roots):
    return Circle(radius=0.61, color=RUST, stroke_width=11).move_to(roots[1][1][1])


def predict_card():
    q = question_card(QUESTION, OPTIONS, chips_at=CHIPS_AT, **QUESTION_STYLE)
    for option in q.chips:
        option[0].set_fill("#F4E6CC", opacity=1).set_stroke(STONE, width=2.5)
        option[1].set_color(INK)
    return q


def nodule():
    ring = Circle(radius=1.86, stroke_color=GUT_WALL, stroke_width=5,
                  fill_color="#F0B6A4", fill_opacity=1).move_to(p(2.74, -0.23))
    interior = Circle(radius=1.53, stroke_color="#D89380", stroke_width=3,
                      fill_color="#F7D2BA", fill_opacity=1).move_to(ring)
    cells = VGroup(*[Ellipse(width=0.44, height=0.29, stroke_color=GUT_WALL, stroke_width=2,
                             fill_color="#F9E3C8", fill_opacity=1).rotate(a).move_to(p(x, y))
                     for x, y, a in [(1.38, -0.44, -0.55), (1.56, -0.89, -0.45),
                                     (1.92, -1.24, -0.34), (2.31, -1.44, -0.20)]])
    return VGroup(ring, interior, cells)


def nodule_rods():
    return VGroup(*[rod(x, y, 0.84, a) for x, y, a in [
        (2.21, 0.67, 0.45), (2.94, 0.84, -0.38), (3.55, 0.47, 0.58),
        (2.61, 0.14, -0.38), (3.48, -0.43, -0.08), (2.65, -0.71, 0.65),
    ]])


def fixation_world():
    link = VGroup(Line(p(-2.32, -1.52), p(1.37, 1.11), color=GUT_WALL, stroke_width=2.5),
                  Line(p(-2.37, -1.84), p(0.98, -0.88), color=GUT_WALL, stroke_width=2.5))
    return VGroup(field(), soybean(), link, nodule(), nodule_rods())


NODULE_ROUTE = ((2.6, -0.30), (1.74, -0.70), (0.65, -1.27), (-0.65, -1.49), (-2.52, -1.66))
FIXED_ROUTE = ((-2.52, -1.66), (-3.13, -0.98), (-3.14, 0.21), (-3.15, 1.14), (-3.24, 2.29))
SUGAR_ROUTE = ((-2.61, 1.90), (-2.88, 1.34), (-2.84, 0.05), (-2.78, -1.09), (-2.52, -1.66))


def fixed_route():
    return path(FIXED_ROUTE, TEAL_INK, 17)


def trade_route():
    return VGroup(path(SUGAR_ROUTE, GOLD_INK, 17),
                  arrow((-2.36, 0.88), (-2.36, -0.93), GOLD_INK, width=9))


def question_mark():
    return VGroup(dot(5.68, 2.36, "#E7BE72", GOLD_INK, 0.43),
                  label("?", 5.68, 2.39, GOLD_INK, 51))


def nitrogen_statement(text, x, y):
    statement = label(text, x, y, "#FFFFFF", 35)
    backing = slab(statement.width + 0.60, 0.85, x, y, BLUE_INK, radius=0.21)
    return VGroup(backing, statement)


def flow(route, color, edge, duration, count=4, radius=0.103):
    """Send successive packets along a biological route once."""
    motion = path(route, color, 1)
    packets = [
        Succession(
            FadeIn(particle, run_time=0.18),
            MoveAlongPath(particle, motion, rate_func=linear, run_time=1.35),
            FadeOut(particle, run_time=0.19),
        )
        for particle in [dot(*route[0], color, edge, radius) for _ in range(count)]
    ]
    return LaggedStart(*packets, lag_ratio=0.32, run_time=duration)


def stubble():
    trunk = path([(-4.95, -0.33), (-2.76, -0.13), (-0.1, -0.21),
                  (2.66, 0.00), (4.6, 0.21)], SOIL, 29)
    twigs = VGroup(path([(-4.45, -0.27), (-4.81, 0.27), (-5.12, 0.73)], BROWN, 13),
                   path([(1.13, -0.13), (2.06, 0.42), (2.65, 0.79)], BROWN, 12),
                   path([(3.31, 0.08), (3.64, -0.29), (4.15, -0.42)], BROWN, 10))
    return VGroup(trunk, twigs, leaf(-5.31, 0.88, 1.48, 0.42, BROWN, SOIL),
                  leaf(2.67, 0.81, 1.29, 0.32, BROWN, SOIL))


def fungi():
    branches = [
        [(1.26, 0.00), (1.53, 0.66), (1.83, 1.13), (2.52, 1.43)],
        [(1.55, 0.69), (0.98, 1.13), (0.47, 1.23)],
        [(1.83, 1.13), (1.66, 1.53), (1.88, 1.88)],
        [(2.26, 1.34), (2.75, 1.30), (3.28, 1.52)],
    ]
    return VGroup(*[path(points, "#FFFFFF", 5).set_background_stroke(color=SOIL, width=10)
                    for points in branches])


def scissors(x, y):
    handles = VGroup(*[Circle(radius=0.094, stroke_color=GOLD_INK, stroke_width=3)
                       .move_to(p(x + d, y + 0.16)) for d in (-0.126, 0.126)])
    blades = VGroup(*[Line(p(x + d, y + 0.085), p(x - d, y - 0.23),
                           stroke_color=GOLD_INK, stroke_width=4) for d in (-0.113, 0.113)])
    return VGroup(handles, blades)


def acid(x, y):
    return slab(0.27, 0.25, x, y, "#DB974A", GOLD_INK, radius=0.050)


def vine():
    stalk = path([(-3.3, -2.55), (-3.53, -0.73), (-3.41, 0.9), (-3.15, 2.47)], SOIL, 24)
    branches = VGroup(*[path(points, SOIL, 8) for points in [
        [(-3.44, 0.76), (-4.19, 1.13), (-4.98, 1.66)],
        [(-3.31, 1.38), (-2.69, 1.57), (-1.92, 1.77)],
        [(-3.48, -0.54), (-4.12, -0.21), (-4.77, 0.29)],
    ]])
    fronds = VGroup(*[grape_leaf(x, y, tilt) for x, y, tilt in [
        (-4.79, 1.71, 0.36), (-2.07, 1.90, -0.35), (-4.94, 0.26, 0.53)]])
    grapes = VGroup(*[dot(x, y, "#8E6899", PURPLE_INK, 0.13) for x, y in [
        (-4.25, 0.94), (-3.96, 0.94), (-4.13, 0.71), (-3.85, 0.71),
        (-4.05, 0.49), (-4.19, 0.31),
    ]])
    tube = slab(0.84, 3.43, -3.47, -0.73, "#C8E4EE", BLUE_INK, radius=0.17)
    return VGroup(stalk, branches, fronds, grapes, tube)


def grape_leaf(x, y, angle, damaged=False):
    coords = [(0, -0.48), (-0.52, -0.56), (-0.74, -0.12), (-0.47, 0.03),
              (-0.77, 0.42), (-0.32, 0.48), (0.0, 0.89), (0.34, 0.47),
              (0.75, 0.42), (0.46, 0.03), (0.72, -0.12), (0.54, -0.52)]
    blade = Polygon(*[p(*c) for c in coords], fill_color=BROWN if damaged else LEAF,
                    fill_opacity=1, stroke_color=SOIL if damaged else DEEP_LEAF, stroke_width=3)
    if damaged:
        middle = blade.copy().scale(0.68).set_fill(LEAF, opacity=1).set_stroke(width=0)
        blade = VGroup(blade, middle)
    vein = Line(p(0, -0.37), p(0, 0.58), stroke_color=DEEP_LEAF, stroke_width=2.7)
    return VGroup(blade, vein).rotate(angle).shift(p(x, y))


def damaged_fronds():
    return VGroup(*[grape_leaf(x, y, tilt, True) for x, y, tilt in [
        (-4.79, 1.71, 0.36), (-2.07, 1.90, -0.35), (-4.94, 0.26, 0.53)]])


def blockage():
    return VGroup(*[rod(x, y, 0.68, a) for x, y, a in [
        (-3.54, -0.84, 0.36), (-3.37, -0.66, -0.44), (-3.46, -0.45, 0.2),
        (-3.55, -1.07, -0.3), (-3.37, -1.22, 0.31), (-3.45, -0.25, -0.33),
    ]])


def pathogen_link():
    return arrow((-1.48, 0.6), (2.14, 0.6), DARK_GREY, width=17)


def vine_stage():
    return slab(12.93, 5.58, 0, -0.05, "#ECEDD8", radius=0.34)


def xylella_sample():
    return rod(3.47, 0.60, 3.54, 0.15)


def blocked_water():
    return slab(0.60, 1.20, -3.47, -1.79, PALE_BLUE, BLUE_INK, radius=0.12)


def tagged_rod(x, y, scale=1):
    bacterium = rod(x, y, scale, 0)
    gene = slab(0.15 * scale, 0.18 * scale, x + 0.34 * scale, y, "#C56958",
                RUST, radius=0.035 * scale)
    return VGroup(bacterium, gene)


def glass():
    cup = Polygon(p(0.91, 1.70), p(2.40, 1.70), p(2.18, -0.94), p(1.15, -0.94),
                  fill_color="#ECF6F3", fill_opacity=1,
                  stroke_width=4, stroke_color=BLUE_INK)
    water = Polygon(p(1.01, 0.70), p(2.31, 0.70), p(2.16, -0.90), p(1.18, -0.90),
                    fill_color=PALE_BLUE, fill_opacity=0.86, stroke_width=0)
    return VGroup(cup, water)


def stomach():
    shape = VMobject(fill_color=PINK, fill_opacity=1, stroke_color=GUT_WALL, stroke_width=4)
    shape.start_new_path(p(4.61, 1.42))
    shape.add_cubic_bezier_curve_to(p(4.46, 0.52), p(5.03, 0.57), p(5.31, 0.49))
    shape.add_cubic_bezier_curve_to(p(6.30, 0.43), p(6.22, -0.80), p(5.42, -1.00))
    shape.add_cubic_bezier_curve_to(p(5.03, -1.15), p(4.63, -1.01), p(4.31, -1.42))
    shape.add_line_to(p(4.12, -1.18))
    shape.add_cubic_bezier_curve_to(p(4.46, -0.55), p(4.94, -0.79), p(4.91, -0.29))
    shape.add_cubic_bezier_curve_to(p(4.86, 0.04), p(4.23, 0.05), p(4.28, 1.40))
    shape.close_path()
    return shape


def e_coli_panels():
    return TwoPanel("Most strains: quiet", "Harmful strain", colors=(TEAL_INK, RUST),
                    top=2.89, bottom=-2.63, size=32)


def hand_on_panels():
    return VGroup(*[slab(4.11, 4.88, x, 0.30, fill, edge, radius=0.24)
                    for x, fill, edge in [
                        (-4.35, "#F2D7C7", GUT_WALL), (0, "#E1C3A3", SOIL),
                        (4.35, "#F5DCC9", GUT_WALL)
                    ]])


class S00Title(TitleCard):
    LESSON = "Microbes in Bodies and Ecosystems"
    TITLE = "Who Unlocks the Matter?"

    def construct(self):
        stage(self)
        plant = soybean().shift(RIGHT * 6.48)
        self.add(field(), plant)
        title = T(self.TITLE.replace(" the", "\nthe"), 62, INK, font=TITLE_FONT).move_to(p(-2.77, 1.12))
        lesson = label(self.LESSON, -2.77, -1.11, STONE, 28)
        self.play(FadeIn(title), FadeIn(lesson), run_time=0.85)
        self.wait(self.narration_s - self.elapsed())


class S01Question(SpokenScene):
    def construct(self):
        stage(self)
        self.add(field(), soybean(), deer(), teen())
        protein = nitrogen_statement("Protein needs nitrogen", 0.70, -1.38)
        dna = nitrogen_statement("DNA needs nitrogen", 0.70, -1.38)
        self.at("every protein")
        self.play(FadeIn(protein), run_time=0.75)
        self.at("every strand")
        self.play(swap(protein, dna, 0.75))
        gas = air_cloud()
        self.at("the air around you")
        self.play(FadeOut(dna), LaggedStart(*[FadeIn(g, shift=RIGHT * 0.32) for g in gas],
                                             lag_ratio=0.21), run_time=1.6)
        self.at("nitrogen gas")
        air = label("nitrogen gas", 0, 3.22, BLUE_INK)
        self.play(FadeIn(air), gas.animate.shift(LEFT * 0.08), run_time=0.72)
        breaths = VGroup(nitrogen(-1.39, 1.20, 1.75), nitrogen(2.61, 1.24, 1.75),
                         nitrogen(5.53, 1.42, 1.75))
        starts = [b.get_center() for b in breaths]
        destinations = [p(-2.40, 1.32), p(2.00, 1.39), p(4.89, 1.52)]
        self.at("why can't a soybean")
        self.play(LaggedStart(*[FadeIn(b) for b in breaths], lag_ratio=0.28), run_time=0.63)
        self.play(LaggedStart(*[b.animate.move_to(end) for b, end in zip(breaths, destinations)],
                              lag_ratio=0.26), run_time=1.16)
        self.at("single breath")
        puzzle = nitrogen_statement("Can they use it?", 1.39, -1.38)
        self.play(*[b.animate.move_to(start) for b, start in zip(breaths, starts)],
                  FadeIn(puzzle), run_time=0.67)
        self.play(FadeIn(question_mark()), FadeOut(breaths), run_time=0.62)
        self.finish()


class S02Locked(SpokenScene):
    def construct(self):
        stage(self)
        cloud = air_cloud().shift(LEFT * 0.08)
        animal = deer()
        person = teen()
        question = question_mark()
        self.add(field(), soybean(), animal, person, cloud,
                 label("nitrogen gas", 0, 3.22, BLUE_INK), question)
        gas_lock = lock(1.55, 2.40, 1.35)
        unusable = nitrogen_statement("Locked for plants and animals", 1.70, -1.83)
        self.at("gas is locked")
        self.play(FadeIn(gas_lock, shift=DOWN * 0.33), run_time=0.8)
        self.at("cannot build")
        self.play(FadeIn(unusable), Indicate(gas_lock[0], color=STONE, scale_factor=1), run_time=1.05)

        rail, _ = tracker((None, None, None))
        ground_leaf = fallen_leaf()
        dead_lock = lock(0.25, 0.36, 1.15)
        self.at("two other stores")
        self.play(FadeOut(unusable), FadeOut(animal), run_time=0.44)
        self.play(FadeIn(ground_leaf), FadeIn(rail),
                  TransformFromCopy(gas_lock, lock(*lock_slot(0, False), 0.62)),
                  run_time=0.91)
        self.at("dead leaf")
        self.play(FadeIn(dead_lock, shift=DOWN * 0.27), run_time=0.48)
        self.play(TransformFromCopy(dead_lock, lock(*lock_slot(1, False), 0.62)), run_time=0.62)
        self.play(FadeIn(label("dead leaf", 0.25, -1.43, SOIL)), run_time=0.41)

        inset = slab(3.7, 4.18, 4.38, 0.05, "#F6DBC7", GUT_WALL)
        intestine = gut(0.60).move_to(p(4.36, -0.12))
        tangle = fiber(4.36, 0.55, 0.72)
        fiber_lock = lock(4.33, -1.39, 1.10)
        self.at("the other is fiber")
        self.play(FadeOut(person), FadeOut(cloud[-3:]), FadeOut(question), run_time=0.30)
        self.play(FadeIn(inset, shift=LEFT * 0.35), FadeIn(intestine), Create(tangle), run_time=0.82)
        self.play(FadeIn(label("fiber", 4.34, 1.43, GOLD_INK)), run_time=0.48)
        self.at("cannot digest")
        self.play(FadeIn(fiber_lock, shift=DOWN * 0.17), run_time=0.47)
        self.play(TransformFromCopy(fiber_lock, lock(*lock_slot(2, False), 0.62)), run_time=0.76)
        self.finish()


class S03Predict(SpokenScene):
    def construct(self):
        stage(self)
        roots = predict_world()
        card = predict_card()
        self.at("so who")
        self.play(FadeIn(roots[0]), Create(roots[1][0]), run_time=1.28)
        self.play(FadeIn(card.question), FadeIn(roots[1][1]), run_time=0.87)
        self.at("make your guess")
        self.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.23) for c in card.chips],
                              lag_ratio=0.38), run_time=1.28)
        self.at("inside a soybean root")
        self.play(Create(root_focus(roots)), run_time=1.07)
        self.finish()


class S04Pause(PredictPause):
    def construct(self):
        stage(self)
        roots = predict_world()
        self.add(roots, root_focus(roots), predict_card())
        ring, run = countdown(self.SECONDS, center=(4.39, -2.03, 0), radius=0.99, color=GOLD_INK)
        ring[1].add_updater(lambda arc: arc.set_stroke(width=18))
        self.add(ring)
        self.play(run)


class S05Reveal(SpokenScene):
    def construct(self):
        stage(self)
        roots, card = predict_world(), predict_card()
        focus = root_focus(roots)
        self.add(roots, focus, card)
        answer = card.chips[2]
        self.at("some bacteria can")
        self.play(FadeOut(card.chips[0]), FadeOut(card.chips[1]), FadeOut(card.question),
                  answer[0].animate.set_fill("#E2C4EA").set_stroke(PURPLE_INK), run_time=0.75)
        world = fixation_world()
        rail, locks = tracker((False, False, False))
        self.at("they live inside")
        self.play(FadeOut(answer), run_time=0.22)
        self.play(FadeOut(roots), FadeOut(focus), FadeIn(world[:3]), FadeIn(rail), run_time=0.48)
        self.play(GrowFromPoint(world[3:5], p(-2.52, -1.66)), run_time=1.4)
        self.at("called nodules")
        self.play(FadeIn(label("root nodule", 2.77, 2.09, RUST)), run_time=0.52)
        gas = VGroup(*[nitrogen(x, y, 1.40) for x, y in
                       [(5.12, -0.02), (5.72, 0.59), (5.83, -0.47), (5.07, 0.95)]])
        pores = VGroup(*[slab(w, 0.30, x, y, "#E0EDF2", BLUE_INK, radius=0.15)
                         for w, x, y in [(0.91, 5.69, -0.93), (1.06, 5.53, -0.43)]])
        gas_in = arrow((5.91, 0.80), (3.90, 0.20), BLUE_INK, width=18)
        self.at("there they turn")
        self.play(FadeIn(pores), FadeIn(gas), run_time=0.42)
        self.play(GrowArrow(gas_in), gas.animate.shift(LEFT * 2.30 + DOWN * 0.20), run_time=1.07)
        green = VGroup(*[dot(x, y, AMMONIUM, DEEP_LEAF, 0.163) for x, y in
                         [(2.96, -0.18), (2.55, -0.27), (2.38, -0.61), (3.14, -0.60)]])
        ammonium = label("ammonium", 5.36, -1.73, DEEP_LEAF, 30)
        self.at("into ammonium")
        self.play(ReplacementTransform(gas, green), FadeOut(gas_in), FadeOut(pores), run_time=0.44)
        self.play(FadeIn(ammonium), green.animate.shift(LEFT * 0.63 + DOWN * 0.39), run_time=0.65)
        self.at("plant can use")
        self.play(FadeOut(ammonium), FadeOut(green),
                  flow(NODULE_ROUTE, TEAL, TEAL_INK, 0.88, count=3, radius=0.155),
                  run_time=0.88)
        fixed_lab = label("fixed nitrogen", -5.05, -0.80, TEAL_INK, 29)
        self.play(FadeIn(fixed_lab), Create(fixed_route()),
                  flow(FIXED_ROUTE, TEAL, TEAL_INK, 1.38, count=4, radius=0.14),
                  run_time=1.38)
        fix_lab = label("Nitrogen fixation", 0, 3.31, INK, 36)
        self.at("called nitrogen fixation")
        self.play(FadeIn(fix_lab), run_time=0.42)
        unlock(self, locks[0], 0, 1.15)
        self.finish()


class S06Trade(SpokenScene):
    def construct(self):
        stage(self)
        diagram = fixation_world()
        self.add(diagram, tracker((True, False, False))[0], fixed_route(),
                 label("root nodule", 2.77, 2.09, RUST),
                 label("fixed nitrogen", -5.05, -0.80, TEAL_INK, 29))
        rays = VGroup(*[arrow((x, 2.69), (x + 1.17, 1.89), GOLD_INK, width=11)
                        for x in (-5.68, -5.19, -4.69)])
        sunlit_leaves = soybean()[1]
        for blade in sunlit_leaves:
            blade[0].set_fill("#A3A653", opacity=1)
        unlit_leaves = soybean()[1]
        leaves = diagram[1][1]
        self.at("the plant pays")
        self.play(flow(FIXED_ROUTE, TEAL, TEAL_INK, 2.40), run_time=2.40)
        self.at("sugar made in the leaves")
        self.play(LaggedStart(*[GrowArrow(r) for r in rays], lag_ratio=0.29),
                  Transform(leaves, sunlit_leaves), run_time=1.2)
        self.play(FadeIn(label("plant sugar", -0.62, 2.58, GOLD_INK, 30)), run_time=0.60)
        self.at("runs down the stem")
        sugar = trade_route()
        self.play(Create(sugar[0]), GrowArrow(sugar[1]),
                  flow(SUGAR_ROUTE, GOLD, GOLD_INK, 2.7, count=5, radius=0.15),
                  run_time=2.7)
        self.at("each partner gets")
        nodule_exchange = arrow((3.65, -0.35), (2.10, -0.92), TEAL_INK, width=15)
        root_exchange = arrow((-1.26, -1.32), (0.72, -1.07), GOLD_INK, width=15)
        self.play(GrowArrow(nodule_exchange), GrowArrow(root_exchange),
                  diagram[3][1].animate.set_fill("#E8AF94"),
                  flow(FIXED_ROUTE, TEAL, TEAL_INK, 2.65, radius=0.15),
                  flow(SUGAR_ROUTE, GOLD, GOLD_INK, 2.65, radius=0.15), run_time=2.65)
        trade = VGroup(arrow((0.75, 2.40), (2.40, 2.40), GOLD_INK),
                       arrow((2.40, 2.68), (0.75, 2.68), TEAL_INK))
        self.at("a partnership in which")
        self.play(LaggedStart(*[GrowArrow(a) for a in trade], lag_ratio=0.36),
                  FadeOut(rays), Transform(leaves, unlit_leaves), run_time=1.05)
        self.at("both species benefit")
        self.play(FadeIn(label("both benefit", 4.55, 2.55, GOLD_INK)), run_time=0.77)
        self.at("called mutualism")
        self.play(FadeIn(label("Mutualism", 0, 3.48, INK, 36)), run_time=0.62)
        self.finish()


class S07Decomposers(SpokenScene):
    def construct(self):
        stage(self)
        plant = soybean()
        rail, locks = tracker((True, False, False))
        self.add(field(), plant, rail)
        stem = stubble()
        self.at("the soybean dies")
        self.play(plant[0].animate.set_color(SOIL), plant[1].animate.set_color(BROWN),
                  run_time=0.82)
        self.at("stem lies on the soil")
        self.play(ReplacementTransform(plant[:2], stem), FadeOut(plant[3]), run_time=1.6)
        rods = VGroup(*[rod(x, y, 1.18, a) for x, y, a in [
            (-4.35, 0.28, 0.46), (-3.55, 0.66, -0.1), (-2.94, 0.24, 0.45), (-2.42, 0.78, -0.2)]])
        threads = fungi()
        self.at("bacteria and fungi grow")
        self.play(LaggedStart(*[FadeIn(r, scale=0.65) for r in rods], lag_ratio=0.31),
                  run_time=0.98)
        self.play(LaggedStart(*[Create(f) for f in threads], lag_ratio=0.30), run_time=1.19)
        self.at("release enzymes")
        cuts = VGroup(scissors(-1.80, 1.57), scissors(-0.35, 1.43), scissors(0.79, 1.36))
        enzyme = label("enzymes", -3.52, 2.24, GOLD_INK)
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.45) for c in cuts], lag_ratio=0.25),
                  run_time=0.88)
        self.play(FadeIn(enzyme), run_time=0.4)
        positions = (-1.80, -0.35, 0.79)
        blocks = VGroup(*[slab(0.66, 0.56, x, 0.34, "#C08955", SOIL, radius=0.08)
                          for x in positions])
        self.at("large molecules")
        self.play(FadeIn(blocks), cuts.animate.shift(DOWN * 0.75), run_time=0.86)
        pieces = VGroup(*[VGroup(*[slab(0.225, 0.22, x + dx, 0.35 + dy, ORANGE_M,
                                         GOLD_INK, radius=0.045)
                                    for dx, dy in [(-0.19, -0.13), (0.0, 0.13), (0.19, -0.09)]])
                          for x in positions])
        self.at("into smaller ones")
        self.play(LaggedStart(*[ReplacementTransform(a, b) for a, b in zip(blocks, pieces)],
                              lag_ratio=0.28), FadeOut(cuts), FadeOut(enzyme), run_time=1.55)
        self.at("nutrients return")
        self.play(LaggedStart(*[q.animate.shift(DOWN * (1.64 + 0.16 * i))
                                for i, q in enumerate(pieces)], lag_ratio=0.42), run_time=2.18)
        self.at("these microbes are")
        self.play(FadeIn(label("Decomposers", 0, 3.30, INK, 36)), run_time=0.56)
        unlock(self, locks[1], 1, 1.3)
        self.finish()


class S08Gut(SpokenScene):
    def construct(self):
        stage(self)
        intestine = gut(1.35).shift(LEFT * 0.82 + DOWN * 0.34)
        backing = slab(10.76, 5.08, -0.82, 0.13, "#F7DFCC", radius=0.48)
        strand = fiber(-1.04, 1.44, 1.24)
        rail, locks = tracker((True, True, False))
        self.add(backing, rail)
        self.at("the third store")
        self.play(FadeIn(intestine), Create(strand), run_time=1.63)
        self.at("bacteria in your large intestine")
        rods = VGroup(*[rod(x, y, 0.87, a) for x, y, a in [
            (-3.32, 1.20, -0.06), (-2.46, 1.66, -0.32), (0.50, 1.44, -0.3),
            (1.86, 0.85, -0.61), (1.84, 0.24, 0.38)
        ]])
        gut_lab = label("large intestine", -0.86, 3.27, RUST)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rods], lag_ratio=0.28),
                  FadeIn(gut_lab), run_time=1.35)
        self.at("break fiber down")
        self.play(rods[1].animate.shift(RIGHT * 0.40), rods[2].animate.shift(LEFT * 0.35),
                  strand.animate.stretch(0.68, dim=0), run_time=0.88)
        self.at("by fermentation")
        self.play(FadeIn(label("Fermentation", -0.90, -0.04, INK, 36)), run_time=0.55)
        self.at("without oxygen")
        oxygen = Circle(radius=0.25, stroke_color=RUST, stroke_width=3).move_to(p(-5.08, -1.43))
        slash = Line(oxygen.get_corner(DL) + p(0.065, 0.065),
                     oxygen.get_corner(UR) - p(0.065, 0.065), stroke_color=RUST, stroke_width=4)
        no_oxygen = label("no oxygen needed", -2.93, -1.43, RUST, 28)
        self.play(Create(oxygen), Create(slash), FadeIn(no_oxygen), run_time=0.88)
        acids = VGroup(*[acid(x, y) for x, y in [(-1.68, 1.42), (-1.19, 1.51),
                                                (-0.70, 1.42), (-0.21, 1.51)]])
        self.at("make small acids")
        self.play(ReplacementTransform(strand, acids), run_time=0.75)
        self.play(FadeIn(label("small acids", -0.95, 2.46, GOLD_INK, 29)), run_time=0.40)
        self.at("body can absorb")
        self.play(LaggedStart(*[a.animate.shift(UP * (0.34 + 0.05 * i))
                                for i, a in enumerate(acids)], lag_ratio=0.25), run_time=0.90)
        self.at("for energy")
        unlock(self, locks[2], 2, 0.89)
        self.finish()


class S09Handon(SpokenScene):
    def construct(self):
        stage(self)
        panels = hand_on_panels().set_z_index(-3)
        self.add(panels, tracker((True, True, True))[0])
        self.at("three locked stores")
        root_tip = VGroup(path([(-3.08, -1.72), (-3.20, -0.91), (-3.20, -0.16)], SOIL, 19),
                          leaf(-3.27, -0.23, 0.75, 0.67),
                          leaf(-3.14, -0.63, 0.62, 0.64))
        soil = slab(3.8, 1.39, 0.0, -1.16, "#BC916D", radius=0.18)
        cutaway = nodule()
        pictures = VGroup(
            VGroup(root_tip, VGroup(cutaway, nodule_rods()).scale(0.47).move_to(p(-4.77, -0.46))),
            VGroup(soil, stubble().scale(0.29).move_to(p(0.0, -0.38))),
            gut(0.54).move_to(p(4.32, -0.44)),
        ).set_z_index(-1)
        titles = VGroup(label("Root nodule", -4.35, 2.12, RUST, 29),
                        label("Dead stem", 0, 2.12, SOIL, 29),
                        label("Gut fiber", 4.35, 2.12, RUST, 29))
        icons = VGroup(*[lock(x, 1.15, 1.26) for x in (-4.35, 0, 4.35)])
        self.play(LaggedStart(*[FadeIn(g) for g in pictures], lag_ratio=0.4), run_time=1.6)
        # Redraw the complete diagrams when one of their layers changes.
        self.add_foreground_mobjects(pictures)
        self.at("three microbes")
        self.play(FadeIn(titles), FadeIn(icons), run_time=0.48)
        self.play(LaggedStart(*[AnimationGroup(Transform(icon, lock(x, 1.15, 1.26, True)),
                                              panel.animate.set_fill(fill))
                                for icon, panel, x, fill in zip(icons, panels, (-4.35, 0, 4.35),
                                                               ("#EAC1AC", "#D2B698", "#EAC1AC"))],
                              lag_ratio=0.44), run_time=1.15)
        gas = nitrogen(-4.83, -0.45, 1.58)
        block = slab(1.24, 0.79, -0.67, -0.39, SOIL, STONE)
        tangle = fiber(3.93, -0.03, 0.68)
        inputs = VGroup(gas, block, tangle)
        self.at("takes matter apart")
        self.play(FadeIn(inputs), run_time=0.50)
        teal = VGroup(*[dot(-5.03 + 0.24 * i, -0.45, TEAL, TEAL_INK, 0.102)
                        for i in range(3)])
        nutrients = VGroup(*[dot(-0.92 + 0.23 * i, -0.57, ORANGE_M, GOLD_INK, 0.082)
                             for i in range(3)])
        acids = VGroup(*[acid(3.70 + 0.27 * i, -0.03).scale(0.69) for i in range(3)])
        self.play(LaggedStart(ReplacementTransform(gas, teal),
                              ReplacementTransform(block, nutrients),
                              ReplacementTransform(tangle, acids),
                              lag_ratio=0.30),
                  cutaway[1].animate.set_fill("#CD9AB5"), run_time=1.30)
        out = VGroup(arrow((-4.26, -0.50), (-3.34, -0.42), TEAL_INK, width=12),
                     arrow((-0.52, -0.79), (-0.18, -1.63), GOLD_INK, width=12),
                     arrow((3.81, 0.05), (3.81, 0.92), GOLD_INK, width=10)).set_z_index(1)
        self.at("handed on")
        self.play(LaggedStart(*[GrowArrow(a) for a in out], lag_ratio=0.28),
                  pictures[2][1].animate.set_stroke("#B36D64"), run_time=0.86)
        self.play(LaggedStart(teal.animate.shift(p(1.52, 0.05)),
                              nutrients.animate.shift(p(0.58, -1.00)),
                              acids.animate.shift(p(0.30, 0.26)),
                              lag_ratio=0.20), run_time=1.72)
        self.at("life depends on microbes")
        self.play(FadeIn(caption("Unlock, then hand it on", 35, INK, y=-2.55)),
                  *[panel.animate.set_stroke(TEAL_INK, width=8) for panel in panels],
                  run_time=0.92)
        self.finish()


class S10Pathogen(SpokenScene):
    def construct(self):
        stage(self)
        plant = vine()
        self.add(vine_stage(), plant)
        vine_lab = label("Grapevine", -3.75, 3.28, DEEP_LEAF, 34)
        self.at("look at a grapevine")
        self.play(FadeIn(vine_lab), run_time=0.62)
        cluster = blockage().set_z_index(1)
        xylella = label("Xylella", 3.30, 1.46, PURPLE_INK, 33)
        large_rod = xylella_sample()
        water_route = ((-3.47, -2.12), (-3.47, -1.38), (-3.47, -0.24), (-3.47, 0.66))
        self.at("bacterium called xylella")
        self.play(FadeIn(cluster[0]), GrowFromCenter(large_rod), run_time=0.65)
        self.play(FadeIn(xylella), run_time=0.45)
        self.at("water -carrying tubes")
        water = slab(0.60, 2.98, -3.47, -0.73, "#74B3D0", BLUE_INK, radius=0.13)
        self.add(water)
        self.bring_to_front(cluster[0], cluster[1])
        self.play(GrowFromEdge(water, DOWN),
                  flow(water_route, PALE_BLUE, BLUE_INK, 1.29, count=3, radius=0.10),
                  FadeIn(cluster[1]), run_time=1.29)
        self.at("blocks them")
        self.play(LaggedStart(*[FadeIn(r, scale=0.58) for r in cluster[2:]], lag_ratio=0.28),
                  Transform(water, blocked_water()), run_time=1.40)
        link = pathogen_link()
        self.at("the arrow runs one way")
        self.play(GrowArrow(link), FadeIn(tracker((True, True, True), dim=True)[0]), run_time=1.22)
        self.at("from vine to bacterium")
        benefit = path([(-1.44, 0.60), (0.24, 0.60), (2.08, 0.60)], "#9A719D", 10)
        self.play(Create(benefit),
                  Indicate(large_rod, color="#774697", scale_factor=1), run_time=1.24)
        self.play(FadeOut(benefit), run_time=0.40)
        self.at("causes disease")
        self.play(Transform(plant[2], damaged_fronds()), run_time=1.1)
        self.at("is a pathogen")
        self.play(FadeIn(label("Pathogen", 3.30, -0.32, RUST, 36)), run_time=0.64)
        self.finish()


class S11Host(SpokenScene):
    def construct(self):
        stage(self)
        plant = vine()
        plant[2].become(damaged_fronds())
        cluster = blockage()
        large_rod = xylella_sample()
        link = pathogen_link()
        vine_lab = label("Grapevine", -3.75, 3.28, DEEP_LEAF, 34)
        water = blocked_water()
        self.add(vine_stage(), plant, water, cluster, large_rod, link, vine_lab,
                 label("Xylella", 3.30, 1.46, PURPLE_INK, 33),
                 label("Pathogen", 3.30, -0.32, RUST, 36),
                 tracker((True, True, True), dim=True)[0])
        host = label("Host", -3.75, 3.28, DEEP_LEAF, 36)
        frame = SurroundingRectangle(plant, buff=0.20, corner_radius=0.30,
                                     stroke_color=DEEP_LEAF, stroke_width=3.2)
        self.at("the host is")
        host_back = slab(frame.width, frame.height, *frame.get_center()[:2], "#D5DFCA", radius=0.30)
        self.add(host_back)
        self.bring_to_front(plant, water, cluster, large_rod, link, vine_lab)
        self.play(FadeIn(host_back), Create(frame), swap(vine_lab, host, 0.76), run_time=1.08)
        self.at("lives in or on")
        self.play(LaggedStart(*[Indicate(r, color=PURPLE_INK, scale_factor=1)
                                for r in cluster[:3]], lag_ratio=0.24), run_time=1.27)

        tube_closeup = VGroup(
            slab(3.09, 1.52, 0.35, -1.20, "#C1E1ED", BLUE_INK, radius=0.25),
            slab(2.63, 0.69, 0.35, -1.20, "#A3D0E6", BLUE_INK, radius=0.25),
            *[rod(x, y, 0.82, a) for x, y, a in [(0.12, -1.26, 0.45),
                                                 (0.44, -1.13, -0.42),
                                                 (0.78, -1.23, 0.29)]],
        )
        self.at("here the pathogen")
        self.play(TransformFromCopy(VGroup(plant[4], water, cluster), tube_closeup),
                  run_time=1.24)
        self.at("grows inside its host")
        self.play(LaggedStart(*[Indicate(r, color=PURPLE_INK, scale_factor=1.1)
                                for r in tube_closeup[2:]], lag_ratio=0.25), run_time=1.00)
        self.at("and harms it")
        fronds = damaged_fronds()
        for blade in fronds:
            blade[0][0].set_fill("#956349")
            blade[0][1].scale(0.73)
        self.play(Transform(plant[2], fronds), FadeOut(tube_closeup),
                  Indicate(link, color=INK, scale_factor=1), run_time=1.30)
        back = arrow((2.25, -1.19), (-1.48, -1.19), "#897E73", width=14)
        self.at("the vine gives")
        self.play(GrowArrow(back), run_time=0.82)
        cross = VGroup(Line(p(-0.08, -1.53), p(0.51, -0.87), stroke_color=RUST, stroke_width=6),
                       Line(p(-0.08, -0.87), p(0.51, -1.53), stroke_color=RUST, stroke_width=6))
        self.at("gets nothing useful back")
        self.play(Create(cross), run_time=0.78)
        self.finish()


class S12Ecoli(SpokenScene):
    def construct(self):
        stage(self)
        panels = e_coli_panels()
        large = label("E. coli", 0, 3.32, PURPLE_INK, 38)
        left = gut(0.78).move_to(p(-3.39, -0.30))
        cup = glass()
        self.add(left)
        self.at("so is a kind")
        self.play(Create(panels.left_frame), run_time=1.18)
        self.at("a helper or a harm")
        self.play(Create(panels.right_frame), FadeIn(cup[0]), FadeIn(cup[1]), run_time=1.22)
        self.at("take e coli")
        self.play(FadeIn(large), run_time=0.64)
        quiet = VGroup(*[rod(x, y, 0.78, a) for x, y, a in [
            (-4.47, 0.68, 0.16), (-3.59, 0.84, -0.2), (-2.77, 0.68, 0.24),
            (-1.90, 0.37, -0.66), (-2.04, -0.42, 0.55),
        ]])
        self.at("most strains live")
        self.play(LaggedStart(*[FadeIn(r) for r in quiet], lag_ratio=0.27),
                  FadeIn(panels.left_head), run_time=1.3)
        self.at("your large intestine")
        self.play(FadeIn(label("large intestine", -3.34, -2.09, TEAL_INK, 28)), run_time=0.77)
        harmful = VGroup(*[tagged_rod(x, y, 0.64) for x, y in [(1.43, 0.37), (1.85, -0.11), (1.50, -0.48)]])
        self.at("other strains carry")
        self.play(cup[1].animate.set_fill("#81C1DA"), run_time=0.78)
        self.at("extra genes")
        self.play(LaggedStart(*[FadeIn(r) for r in harmful], lag_ratio=0.32),
                  FadeIn(label("extra genes", 1.81, -1.65, RUST, 28)), run_time=1.10)
        self.at("make them harmful")
        self.play(FadeIn(panels.right_head), panels.right_frame.animate.set_stroke(width=6),
                  run_time=0.66)
        belly = stomach()
        self.at("people who swallow")
        self.play(FadeIn(belly), run_time=0.75)
        travel = arrow((2.48, -0.03), (4.30, -0.03), RUST)
        carrier = tagged_rod(2.52, 0.08, 0.64)
        self.play(GrowArrow(travel), FadeIn(carrier), run_time=0.58)
        self.play(carrier.animate.move_to(p(5.33, -0.03)), run_time=1.04)
        self.at("get sick")
        face = VGroup(dot(5.15, -0.26, RUST, RUST, 0.045),
                      dot(5.52, -0.26, RUST, RUST, 0.045),
                      Arc(radius=0.15, start_angle=0.14, angle=PI - 0.30,
                          stroke_color=RUST, stroke_width=3).move_to(p(5.34, -0.53)))
        self.play(FadeIn(face),
                  FadeIn(caption("Which strain, and where it lives", 31, INK, y=-3.24)),
                  run_time=0.68)
        self.finish()


class S13Rule(SpokenScene):
    def construct(self):
        stage(self)
        left = slab(3.87, 5.35, -4.35, 0.21, "#F1DBC0", SOIL)
        right = slab(3.87, 5.35, 4.35, 0.21, "#E5E8D9", DEEP_LEAF)
        middle = slab(4.17, 5.35, 0, 0.21, "#F0DDE9", PURPLE_INK)
        ecoli_icons = VGroup(rod(-1.02, 0.58, 1.44, 0), tagged_rod(0.98, 0.58, 1.44)).set_z_index(1)
        locks = VGroup(*[lock(-4.91, y, 1.04) for y in (1.22, 0.38, -0.46)])
        self.at("here is the pattern")
        self.play(FadeIn(left), FadeIn(right), FadeIn(middle), FadeIn(locks), run_time=0.75)
        self.at("some microbes unlock")
        self.play(LaggedStart(*[Transform(k, lock(-4.91, y, 1.04, True))
                                for k, y in zip(locks, (1.22, 0.38, -0.46))],
                              lag_ratio=0.5), left.animate.set_fill("#E1C39F"), run_time=1.25)
        given = VGroup(*[arrow((-4.47, y), (-3.04, y), color, width=16)
                         for y, color in [(1.17, TEAL_INK), (0.33, GOLD_INK), (-0.51, GUT_WALL)]])
        self.at("hand it on")
        self.play(LaggedStart(*[GrowArrow(a) for a in given], lag_ratio=0.30), run_time=1.10)
        self.at("life depends")
        self.play(FadeIn(label("Unlock and hand on", -4.35, 2.26, SOIL, 28)),
                  FadeIn(label("Life depends\non them", -4.35, -1.64, SOIL, 28)), run_time=0.75)
        grape = vine()
        grape[2].become(damaged_fronds())
        grape.scale(0.45).move_to(p(3.82, 0.47))
        self.at("pathogens cause disease")
        self.play(FadeIn(grape), FadeIn(rod(5.62, 0.58, 0.95)), run_time=0.62)
        self.play(GrowArrow(arrow((4.57, 0.58), (5.18, 0.58), DARK_GREY)), run_time=0.62)
        self.play(FadeIn(label("Pathogen", 4.35, 2.26, RUST, 31)),
                  FadeIn(label("Disease in its host", 4.35, -1.64, RUST, 28)), run_time=0.62)
        self.at("whether a microbe helps")
        small_gut = gut(0.34).move_to(p(-1.02, -0.37))
        small_glass = glass().scale(0.48).move_to(p(0.98, -0.55))
        self.play(FadeIn(small_gut), FadeIn(small_glass), FadeIn(ecoli_icons),
                  FadeIn(label("E. coli", 0, 1.57, PURPLE_INK, 36)), run_time=0.80)
        self.play(ecoli_icons[0].animate.scale(0.38).move_to(p(-1.05, 0.08)),
                  ecoli_icons[1].animate.scale(0.42).move_to(p(0.98, -0.68)),
                  run_time=1.32)
        self.at("depend on its strain")
        self.play(FadeIn(label("Strain and place\ncan decide", 0, -1.83, PURPLE_INK, 29)), run_time=0.85)
        self.finish()


class S14End(EndCard):
    LINE = "Microbes that unlock matter feed life; pathogens cause disease in their hosts."
