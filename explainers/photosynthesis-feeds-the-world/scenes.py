"""What Becomes a Tree? — a single landscape, from seed to food web.

Colour map from the earlier film: gold = light energy, teal = carbon dioxide,
blue = water, green = sugar, brown = wood. Green foliage and neutral oxygen
retain their earlier colours as well.
"""
from bp_parts import *
from bp_style import EndCard


BROWN = "#A9754F"
SOIL = "#72523C"
LEAF = "#6DAA57"
OXYGEN = "#C9D6E5"
BARK = "#754A38"
ROOT = "#D19767"
CANOPY = "#315E45"
SHADE = "#244834"
LEAF_INK = "#203D31"
TOKEN_GREEN = GREEN
TREE_X = 0.65
GROUND = -1.86


def xy(x, y):
    return np.array([x, y, 0.0])


def silhouette(start, curves, fill, edge=None, stroke=0):
    shape = VMobject(fill_color=fill, fill_opacity=1, stroke_color=edge or fill, stroke_width=stroke)
    shape.start_new_path(xy(*start))
    for c1, c2, end in curves:
        shape.add_cubic_bezier_curve_to(xy(*c1), xy(*c2), xy(*end))
    return shape.close_path()


def leaf_picture(width=1, angle=0):
    leaf = silhouette((-1, 0), [
        ((-0.64, 0.52), (0.18, 0.61), (1, 0.20)),
        ((0.42, -0.44), (-0.42, -0.47), (-1, 0)),
    ], LEAF)
    vein = Line(xy(-0.79, 0.02), xy(0.68, 0.15), color=LEAF_INK, stroke_width=2.2)
    return VGroup(leaf, vein).set_width(width).rotate(angle)


def wood_layer(width, color):
    x, y = TREE_X, GROUND
    return silhouette((x - width, y), [
        ((x - width * 0.50, y + 0.48), (x - width * 0.36, 0.13), (x - width * 0.42, 1.12)),
        ((x - width * 0.30, 1.35), (x + width * 0.30, 1.35), (x + width * 0.42, 1.12)),
        ((x + width * 0.33, 0.23), (x + width * 0.46, y + 0.50), (x + width, y)),
        ((x + width * 0.73, y - 0.20), (x - width * 0.70, y - 0.23), (x - width, y)),
    ], color)


def tree_picture():
    roots = VGroup(*[
        CubicBezier(xy(TREE_X, -1.65), xy(TREE_X + dx * 0.20, -2.18),
                    xy(TREE_X + dx * 0.64, -2.02), xy(TREE_X + dx, end),
                    stroke_width=stroke, color=ROOT)
        for dx, end, stroke in [(-1.65, -2.49, 4.2), (-0.75, -2.57, 3), (0.62, -2.55, 3.5), (2.42, -2.28, 4)]
    ])
    limbs = VGroup(
        CubicBezier(xy(0.66, -0.43), xy(0.43, 0.27), xy(-0.14, 0.67), xy(-0.81, 1.19), color=BROWN, stroke_width=14),
        CubicBezier(xy(0.70, -0.02), xy(1.05, 0.45), xy(1.32, 0.78), xy(2.12, 1.25), color=BROWN, stroke_width=12),
    )
    trunk = VGroup(wood_layer(0.83, BARK), wood_layer(0.66, BROWN), wood_layer(0.41, "#C08D62"))
    bark_line = CubicBezier(xy(0.63, -1.81), xy(0.78, -0.93), xy(0.54, -0.18), xy(0.65, 0.81),
                           color="#E0AD75", stroke_width=2.8)
    crown = silhouette((-1.61, 1.20), [
        ((-2.02, 2.05), (-1.40, 2.55), (-0.58, 2.49)),
        ((-0.15, 3.30), (1.03, 3.39), (1.62, 2.79)),
        ((2.70, 2.89), (3.36, 2.17), (2.95, 1.65)),
        ((3.15, 0.87), (2.33, 0.49), (1.51, 0.76)),
        ((1.01, 0.28), (0.12, 0.33), (-0.41, 0.64)),
        ((-0.99, 0.46), (-1.42, 0.73), (-1.61, 1.20)),
    ], CANOPY)
    inner = silhouette((-1.50, 1.52), [
        ((-1.33, 2.07), (-0.49, 2.23), (-0.04, 1.99)),
        ((0.62, 2.43), (1.06, 2.58), (1.84, 2.27)),
        ((2.24, 2.38), (2.70, 2.07), (2.73, 1.71)),
        ((2.22, 1.20), (1.45, 1.48), (0.77, 1.14)),
        ((-0.09, 0.91), (-0.85, 1.14), (-1.50, 1.52)),
    ], SHADE)
    leaves = VGroup(
        leaf_picture(0.91, 0.17).move_to(xy(-0.87, 1.19)),
        leaf_picture(1.04, 0.47).move_to(xy(0.53, 2.17)),
        leaf_picture(0.88, -0.35).move_to(xy(1.81, 1.72)),
        leaf_picture(0.56, -0.13).move_to(xy(2.34, 2.26)),
    )
    tree = VGroup(roots, limbs, trunk, bark_line, crown, inner, leaves)
    tree.wood = trunk
    tree.leaf = leaves[0]
    return tree


def soil_picture():
    land = silhouette((-6.49, -2.65), [
        ((-6.49, -2.40), (-6.49, -2.14), (-6.49, -1.93)),
        ((-4.18, -1.77), (-2.75, -1.96), (0.03, -1.91)),
        ((2.01, -1.84), (3.82, -1.83), (6.49, -1.94)),
        ((6.49, -2.17), (6.49, -2.40), (6.49, -2.65)),
        ((2.39, -2.73), (-2.58, -2.72), (-6.49, -2.65)),
    ], SOIL)
    seam = CubicBezier(xy(-6.28, -2.27), xy(-2.30, -2.20), xy(1.52, -2.47), xy(6.30, -2.29),
                       color=BARK, stroke_width=2.5)
    return VGroup(land, seam)


def soil_gauge(tracker):
    center = xy(-4.47, -1.12)
    frame = RoundedRectangle(width=3.62, height=0.62, corner_radius=0.14, stroke_color=ROOT,
                             stroke_width=2.5, fill_color="#261C21", fill_opacity=1).move_to(center)
    left = center + LEFT * 1.61

    def gauge_fill():
        width = 3.22 * tracker.get_value()
        return RoundedRectangle(width=width, height=0.30, corner_radius=0.08, stroke_width=0,
                                fill_color=ROOT, fill_opacity=1).move_to(left + RIGHT * width / 2)

    title = place_label(T("Soil mass", 30), frame, dirs=(UP,), buff=0.23)
    return VGroup(frame, always_redraw(gauge_fill), title)


def seed_picture():
    seed = Ellipse(width=0.54, height=0.33, fill_color=BROWN, fill_opacity=1,
                   stroke_color=ROOT, stroke_width=2.8).rotate(-0.30).move_to(xy(-2.20, -1.72))
    seam = Line(xy(-2.29, -1.72), xy(-2.12, -1.69), color=ROOT, stroke_width=2)
    return VGroup(seed, seam)


def tree_world(gauge=None, seed=False, grown=False, new_leaf=False):
    tree = tree_picture()
    world = VGroup(soil_picture().set_z_index(-2), tree)
    if grown:
        world.add(wood_growth())
    if new_leaf:
        world.add(*new_growth())
    if seed:
        world.add(seed_picture())
    if gauge is not None:
        world.add(soil_gauge(gauge))
    return world, tree


def token(color, at, width=0.44, height=0.36):
    return RoundedRectangle(width=width, height=height, corner_radius=0.075,
                            stroke_width=2, stroke_color=color, fill_color=color,
                            fill_opacity=0.85).move_to(at)


def drop(at):
    shape = silhouette((0, 0.24), [
        ((0.07, 0.12), (0.18, 0.01), (0.18, -0.06)),
        ((0.18, -0.28), (-0.18, -0.28), (-0.18, -0.06)),
        ((-0.18, 0.01), (-0.07, 0.12), (0, 0.24)),
    ], BLUE)
    return shape.move_to(at)


def wire(*points, color, width=5):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(points)


def flow(packet, path):
    """A single transfer, with a visible pulse along the travelled path."""
    trail = path.copy().set_stroke(width=43, opacity=0.80)
    pulse = ShowPassingFlash(trail, time_width=0.63, rate_func=linear)
    return AnimationGroup(pulse, MoveAlongPath(packet, path, rate_func=linear), lag_ratio=0)


def light_packet(at):
    return Circle(radius=0.28, fill_color=GOLD, fill_opacity=1, stroke_width=0).move_to(at)


def lane_label(text, color, x, y, size=31):
    return T(text, size, color, weight=SEMIBOLD).move_to(xy(x, y))


def wood_growth():
    """Draw bark around the existing trunk, leaving the crown and roots fixed."""
    band = wood_layer(1.06, BROWN).set_stroke(ROOT, width=3)
    band.set_z_index(-1)
    # Keep the new layer in front of the soil and behind the existing tree.
    return band


def new_growth():
    wood = wood_layer(1.19, BARK).set_stroke(ROOT, width=3).set_z_index(-1)
    leaf = leaf_picture(1.12, 0.44).move_to(xy(2.79, 1.38))
    return wood, leaf


def predict_questions():
    matter = question_card("Which paths carry matter\nthat can enter the trunk?", y=2.57,
                           color=TEXT, size=29, left=-6.25, max_w=4.22)
    energy = question_card("Which path carries\nonly energy?", y=1.35,
                           color=TEXT, size=29, left=-6.25, max_w=4.22)
    backing = RoundedRectangle(width=4.73, height=2.48, corner_radius=0.18,
                               stroke_width=0, fill_color="#273638", fill_opacity=1).move_to(xy(-4.18, 1.96))
    return VGroup(backing, matter, energy)


def prediction_paths(width=18):
    routes = (
        wire(xy(-6.15, 0.39), xy(-2.49, 0.39), color=TEAL, width=width),
        wire(xy(-6.15, -1.15), xy(-4.16, -1.15), xy(-2.47, -0.85), color=BLUE, width=width),
        wire(xy(6.12, 2.44), xy(4.87, 2.44), xy(4.08, 1.39), color=GOLD, width=width),
    )
    marks = tuple(lane_label("?", color, x, y, size=49) for color, x, y in
                  [(TEAL, -1.73, 0.39), (BLUE, -1.73, -0.85), (GOLD, 3.54, 1.34)])
    beads = (token(TEAL, routes[0].get_end(), 0.69, 0.54),
             drop(routes[1].get_end()).scale(1.35), light_packet(routes[2].get_end()))
    return routes, marks, beads


def leaf_inset():
    """A close view of the same leaf, with room for matter to enter from the left."""
    outline = silhouette((-6.12, 0.60), [
        ((-5.34, 2.03), (-3.45, 2.13), (-1.97, 0.98)),
        ((-2.71, -0.95), (-4.91, -1.18), (-6.12, 0.60)),
    ], LEAF_INK, LEAF, 3)
    name = lane_label("Leaf", TEXT, -4.03, 2.58, 32)
    return VGroup(outline, name)


def word_equation():
    words = VGroup(
        T("Carbon dioxide", 31, TEAL), T("+", 31, TEXT), T("Water", 31, BLUE),
        T("→", 37, TEXT), T("Sugar", 31, TOKEN_GREEN), T("+", 31, TEXT), T("Oxygen", 31, OXYGEN),
    ).arrange(RIGHT, buff=0.26).move_to(xy(0, -3.50))
    light = T("Light energy", 28, GOLD).next_to(words[3], UP, buff=0.17)
    return VGroup(words, light)


def guiding_rule():
    first = T("Light powers sugar-building\nfrom carbon dioxide\nand water;", 28, TEXT,
              line_spacing=0.80).move_to(xy(-6.45, 2.13), aligned_edge=LEFT)
    second = T("conditions limit its speed.", 28, TEXT).move_to(xy(-6.45, 0.80), aligned_edge=LEFT)
    return VGroup(first, second)


def rule_tab():
    return boxed_label("Conditions limit speed", TEXT, 28, pad=0.17).move_to(xy(-4.52, -3.28))


class S00Hook(SpokenScene):
    def construct(self):
        mass = ValueTracker(1)
        world, tree = tree_world(mass, seed=True)
        full = tree.copy()
        anchor = xy(TREE_X, GROUND)
        tree.scale(0.22, about_point=anchor)
        tag = scope_tag("Size change schematic", size=28, color=TEXT)
        self.add(world, tag)

        self.at("A seed can")
        self.play(Transform(tree, full.copy().scale(0.76, about_point=anchor)),
                  run_time=3.6, rate_func=rate_functions.ease_out_cubic)
        self.at("What becomes the wood")
        question = T("What becomes\nthe wood?", 43, TEXT, font=TITLE_FONT).move_to(xy(-4.29, 1.90))
        self.play(FadeIn(question), run_time=0.7)

        self.at("Watch one tiny seed")
        self.play(Transform(tree, full.copy().scale(0.90, about_point=anchor)), run_time=3.0)
        self.at("tree gains layer after layer")
        self.play(Transform(tree, full), run_time=1.75)
        self.play(Circumscribe(tree.wood, color=ROOT, buff=0.22, fade_out=True),
                  run_time=0.8)

        self.at("soil gauge barely moves")
        gauge_face = world[-1][0]
        self.play(mass.animate.set_value(0.96), gauge_face.animate.set_fill("#754A38"), run_time=1.45)
        self.play(gauge_face.animate.set_fill("#261C21"), run_time=0.77)
        self.at("Something outside the soil")
        # The open question is anchored to wood and points into the air.
        trace = wire(xy(-3.32, 0.91), xy(-2.63, 0.37), xy(-1.74, -0.35), xy(-0.35, -0.35),
                     color=TEXT, width=3)
        self.play(Create(trace), ShowPassingFlash(trace.copy().set_stroke(width=42, opacity=0.77),
                                                  time_width=0.55), run_time=2.6, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    TITLE = "What Becomes a Tree?"
    LESSON = "Photosynthesis Feeds the World"

    def construct(self):
        world, _ = tree_world(ValueTracker(0.96), seed=True)
        first, second = self.LESSON.split(" ", maxsplit=1)
        lesson = VGroup(T(first, 28), T(second, 28)).arrange(DOWN, buff=0.15)
        title = T(self.TITLE.replace("Becomes a", "Becomes\na"), 43, TEXT, font=TITLE_FONT)
        rule = Line(LEFT * 0.62, RIGHT * 0.62, color=GOLD, stroke_width=4)
        group = VGroup(lesson, title, rule).arrange(DOWN, buff=0.30).move_to(xy(-4.20, 1.64))
        self.add(world, scope_tag("Size change schematic", size=28, color=TEXT))
        self.play(FadeIn(group), run_time=0.50)
        self.wait(max(0.05, self.narration_s - self.elapsed()))


class S02Sort(SpokenScene):
    def construct(self):
        world, tree = tree_world()
        self.add(world)
        tray = RoundedRectangle(width=3.90, height=1.67, corner_radius=0.20, stroke_color=TEAL,
                                stroke_width=3, fill_color=LEAF_INK, fill_opacity=1).move_to(xy(-4.30, -0.19))
        matter = place_label(T("MATTER", 33, TEXT, weight=BOLD), tray, dirs=(UP,), buff=0.24)
        blocks = VGroup(token(TEAL, xy(-5.25, -0.16), 0.84, 0.73),
                        token(BLUE, xy(-3.43, -0.16), 0.84, 0.73))

        self.at("Start by sorting")
        self.play(Create(tray), run_time=1.1)
        self.play(FadeIn(matter), run_time=0.55)
        self.at("Matter has mass")
        self.play(LaggedStart(FadeIn(blocks[0], shift=UP * 0.31),
                              FadeIn(blocks[1], shift=DOWN * 0.31), lag_ratio=0.58), run_time=2.65)

        shell = RoundedRectangle(width=2.31, height=1.33, corner_radius=0.25, stroke_color=TEXT,
                                 stroke_width=3, fill_color="#27383B", fill_opacity=1).move_to(xy(4.73, -0.52))
        rollers = VGroup(*[
            RegularPolygon(n=8, radius=0.29, fill_color=BG, fill_opacity=1, color=TEXT, stroke_width=3)
            .move_to(xy(x, -0.52)) for x in (4.30, 5.16)
        ])
        belt = Line(xy(4.23, -0.19), xy(5.22, -0.19), color=GREY, stroke_width=4)
        wire_to_machine = wire(xy(5.91, 2.22), xy(4.73, 0.69), xy(4.73, 0.15), color=GOLD)
        energy = lane_label("ENERGY", GOLD, 4.45, 2.68, 33)
        self.at("Energy can move")
        self.play(Create(wire_to_machine), FadeIn(VGroup(shell, belt, rollers)), run_time=1.45)
        self.play(FadeIn(energy), run_time=0.50)
        spark = light_packet(wire_to_machine.get_start())
        self.play(flow(spark, wire_to_machine), run_time=2.0, rate_func=linear)
        self.remove(spark)

        self.at("Sunlight reaches the leaf")
        leaf_ray = wire(xy(-6.08, 2.49), xy(-3.80, 1.96), tree.leaf.get_center() + LEFT * 0.25,
                        color=GOLD, width=4.4)
        spark = light_packet(leaf_ray.get_start())
        self.play(Create(leaf_ray), run_time=0.55)
        self.play(flow(spark, leaf_ray), run_time=2.0, rate_func=linear)
        self.play(FadeOut(spark), FadeOut(leaf_ray), run_time=0.40)

        self.at("It powers the building")
        spark = light_packet(wire_to_machine.get_start())
        self.play(flow(spark, wire_to_machine), run_time=1.50, rate_func=linear)
        self.remove(spark)
        new_blocks = VGroup(token(TEAL, xy(-4.35, -0.34), 0.59, 0.44),
                            token(BLUE, xy(-4.35, 0.23), 0.59, 0.44))
        self.play(shell.animate.set_fill("#61716D"), Rotate(rollers[0], PI * 1.5), Rotate(rollers[1], PI * 1.5),
                  LaggedStart(*[FadeIn(t, shift=DOWN * 0.49) for t in new_blocks], lag_ratio=0.65),
                  run_time=3.45, rate_func=linear)
        self.play(shell.animate.set_fill("#27383B"), run_time=1.1)
        self.finish()


class S03Inputs(SpokenScene):
    def construct(self):
        world, tree = tree_world()
        self.add(world)
        leaf = leaf_inset()
        water_course = wire(xy(2.12, -2.39), xy(0.81, -1.71), xy(0.70, -0.17),
                            tree.leaf.get_center(), color=BLUE, width=4)
        water = drop(water_course.get_start()).scale(1.7)

        self.at("Water enters through roots")
        self.play(Create(water_course), run_time=0.7)
        self.play(flow(water, water_course), run_time=2.55, rate_func=linear)
        leaf[0].set_z_index(-1)
        self.play(FadeIn(leaf[0]), run_time=0.65)

        self.at("Carbon dioxide enters leaves")
        entry = wire(xy(-6.17, 1.96), xy(-5.16, 1.63), xy(-4.82, 0.73), color=TEAL, width=4)
        co2 = token(TEAL, entry.get_start(), width=0.82, height=0.65)
        self.play(FadeIn(leaf[1]), Create(entry), run_time=0.7)
        self.play(flow(co2, entry), run_time=1.8, rate_func=linear)
        water_block = token(BLUE, xy(-4.07, 0.05), width=0.54, height=0.44)
        self.play(ReplacementTransform(water, water_block), FadeOut(water_course),
                  FadeOut(entry), run_time=0.83)

        self.at("Light arrives")
        ray = wire(xy(-2.05, 2.63), xy(-2.40, 1.95), xy(-3.24, 1.26), color=GOLD, width=4.5)
        spark = light_packet(ray.get_start())
        self.play(Create(ray), run_time=0.65)
        self.play(flow(spark, ray), run_time=1.70, rate_func=linear)

        self.at("plant uses the light")
        self.play(FadeOut(ray), FadeOut(spark), run_time=0.48)
        sugar = token(TOKEN_GREEN, xy(-3.94, 0.57), width=1.73, height=0.93)
        self.play(ReplacementTransform(VGroup(co2, water_block), sugar), run_time=3.1)
        sugar_name = boxed_label("SUGAR", TOKEN_GREEN, 29, pad=0.18, fill_opacity=0.06).move_to(xy(-3.94, -1.16))
        self.play(FadeIn(sugar_name), run_time=0.62)

        self.at("Oxygen leaves")
        path = wire(xy(-3.36, 0.50), xy(-2.18, -0.44), xy(-1.67, -0.93), color=OXYGEN, width=4)
        oxygen = token(OXYGEN, path.get_start(), 0.63, 0.49)
        self.play(Create(path), run_time=0.60)
        self.play(flow(oxygen, path), run_time=1.46, rate_func=linear)
        self.play(FadeOut(path), FadeOut(oxygen), FadeOut(sugar_name), run_time=0.60)

        self.at("The word equation is a summary")
        equation = word_equation()
        self.play(FadeIn(equation[0]), run_time=0.66)
        self.play(FadeIn(equation[1]), run_time=0.60)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        world, _ = tree_world()
        self.add(world)
        routes, marks, beads = prediction_paths(width=5)
        backing, matter, energy = predict_questions()

        self.at("Now predict")
        self.play(LaggedStart(*[Create(route) for route in routes], lag_ratio=0.25), run_time=2.0)
        self.at("Which paths carry matter")
        self.play(FadeIn(backing), FadeIn(matter), run_time=0.55)
        self.play(LaggedStart(*[FadeIn(m) for m in marks], lag_ratio=0.29), run_time=1.60)
        self.at("Which path carries only energy")
        self.play(FadeIn(energy), run_time=0.70)
        self.play(*[ShowPassingFlash(route.copy().set_stroke(width=26), time_width=0.63)
                    for route in routes], run_time=1.67)
        self.at("Follow each color")
        for bead, route in zip(beads, routes):
            bead.move_to(route.get_start())
        self.play(*[flow(bead, route) for bead, route in zip(beads, routes)],
                  run_time=2.90, rate_func=linear)
        self.play(*[route.animate.set_stroke(width=18) for route in routes], run_time=0.56)
        self.finish()


class S05Pause(Scene):
    def construct(self):
        self.camera.background_color = BG
        world, _ = tree_world()
        routes, marks, beads = prediction_paths()
        self.add(world, *routes, *marks, *beads, *predict_questions())
        self.wait(4.5)


class S06Reveal(SpokenScene):
    def construct(self):
        world, tree = tree_world()
        routes, marks, beads = prediction_paths()
        questions = predict_questions()
        self.add(world, *routes, *marks, *beads, *questions)

        self.at("The teal carbon dioxide")
        self.play(FadeOut(VGroup(*questions, *marks)), run_time=0.46)
        sink = tree.leaf.get_center()
        teal = wire(beads[0].get_center(), xy(-1.39, 0.39), sink + LEFT * 0.29, color=TEAL)
        blue = wire(beads[1].get_center(), xy(0.23, -0.85), xy(0.05, 0.51),
                    sink + RIGHT * 0.27, color=BLUE)
        matter = lane_label("Matter", TEXT, -4.36, -0.32)
        self.play(Create(teal), Create(blue), run_time=0.80)
        self.play(FadeIn(matter), flow(beads[0], teal), flow(beads[1], blue),
                  run_time=2.72, rate_func=linear)

        self.at("The gold light path")
        gold = wire(beads[2].get_center(), xy(2.67, 1.89), xy(0.90, 1.73), sink + xy(0.63, 0.32), color=GOLD)
        energy = lane_label("Energy", GOLD, 4.67, 0.85)
        self.play(Create(gold), run_time=0.65)
        self.play(FadeIn(energy), flow(beads[2], gold), run_time=1.95, rate_func=linear)

        self.at("Light powers sugar building")
        sugar = token(TOKEN_GREEN, sink, width=0.98, height=0.63)
        self.play(ReplacementTransform(VGroup(*beads[:2]), sugar),
                  FadeOut(VGroup(*routes, teal, blue, gold, beads[2], matter, energy)), run_time=1.30)
        rule = guiding_rule()
        self.play(FadeIn(rule[0]), run_time=0.75)
        self.at("Conditions limit its speed")
        self.play(FadeIn(rule[1]), sugar.animate.stretch(1.37, dim=0), run_time=0.82)
        underline = Line(xy(-6.43, 0.36), xy(-2.59, 0.36), color=TEXT, stroke_width=3)
        self.play(GrowFromEdge(underline, LEFT), run_time=0.9)

        self.at("The first half explains")
        band = wood_growth()
        self.play(sugar.animate.move_to(xy(-0.05, -0.62)), run_time=1.27)
        # Start with sugar and grow the added wood out from the existing trunk.
        self.play(GrowFromEdge(band, DOWN), FadeOut(sugar), run_time=1.64)

        self.at("The second half reminds us")
        self.play(Indicate(rule[1], color=TEXT, scale_factor=1.03), run_time=1.15)
        tab = rule_tab()
        self.play(swap(VGroup(*rule, underline), tab, run_time=2.4))
        self.at("run faster", lead=-0.5)
        self.play(FadeOut(tab), run_time=0.50)
        self.finish()


def cell_outline(x, y, width, height, hue=LEAF):
    return RoundedRectangle(width=width, height=height, corner_radius=height * 0.34,
                            stroke_color=hue, stroke_width=4,
                            fill_color=LEAF_INK, fill_opacity=1).move_to(xy(x, y))


def chloroplast(x, y, width, tilt):
    outer = Ellipse(width=width, height=width * 0.54, fill_color=CANOPY, fill_opacity=1,
                    stroke_color=LEAF, stroke_width=3.2)
    patch = RoundedRectangle(width=width * 0.38, height=width * 0.21, corner_radius=0.08,
                             fill_color=LEAF, fill_opacity=1, stroke_width=0)
    return VGroup(outer, patch).rotate(tilt).move_to(xy(x, y))


class S07Chloroplast(SpokenScene):
    def construct(self):
        world, tree = tree_world(grown=True)
        self.add(world)
        leaf = leaf_inset()

        self.at("In plants and algae")
        self.play(TransformFromCopy(tree.leaf, leaf[0]), run_time=1.13)
        cell = cell_outline(-4.14, 0.55, 4.20, 2.66)
        organs = VGroup(chloroplast(-5.11, 0.34, 1.09, -0.25),
                        chloroplast(-3.81, 1.16, 1.31, 0.15),
                        chloroplast(-3.18, 0.10, 1.07, -0.16))
        self.at("this work happens inside")
        self.play(ReplacementTransform(leaf[0], cell), run_time=0.91)
        self.play(LaggedStart(*[GrowFromCenter(o) for o in organs], lag_ratio=0.34), run_time=1.55)

        self.at("Chloroplasts are green parts")
        chl = place_label(T("Chloroplasts", 33), cell, dirs=(UP,), buff=0.34)
        self.play(FadeIn(chl), run_time=0.62)
        self.play(LaggedStart(*[Indicate(o, color=LEAF, scale_factor=1.35) for o in organs], lag_ratio=0.55),
                  run_time=2.55)

        self.at("Chlorophyll inside them")
        pigment = place_label(T("Chlorophyll", 33), cell, dirs=(UP,), buff=0.34)
        focus = chloroplast(-4.16, 0.55, 3.14, -0.12)
        self.play(swap(chl, pigment, run_time=0.85), FadeOut(VGroup(*organs[1:])),
                  Transform(organs[0], focus), run_time=1.12)
        path = wire(xy(-6.30, -0.64), xy(-5.64, -0.20), organs[0][1].get_center(), color=GOLD, width=4.2)
        spark = light_packet(path.get_start())
        self.play(Create(path), run_time=0.42)
        self.play(flow(spark, path), run_time=1.53, rate_func=linear)
        self.play(FadeOut(spark), FadeOut(path),
                  organs[0][1].animate.set_fill(color=TOKEN_GREEN).scale(1.38), run_time=0.64)

        self.at("Roots which sit in darkness")
        self.play(FadeOut(VGroup(cell, organs, pigment)), run_time=0.53)
        root_cell = cell_outline(4.81, -0.87, 2.56, 1.55, ROOT).set_fill("#322A2A")
        root_caption = place_label(T("Root cell", 31), root_cell, dirs=(UP,), buff=0.33)
        self.play(TransformFromCopy(tree[0][3], root_cell), run_time=1.36)
        self.play(FadeIn(root_caption), run_time=0.55)
        root_note = place_label(T("Usually no\nchloroplasts", 28), root_cell, dirs=(UP,), buff=0.97)
        self.play(FadeIn(root_note), root_cell.animate.set_fill("#211C24"), run_time=1.45)

        self.at("Photosynthetic bacteria")
        self.play(FadeOut(VGroup(root_cell, root_caption, root_note)), run_time=0.56)
        body = cell_outline(4.80, -0.09, 2.34, 1.05, LEAF).set_fill(CANOPY)
        flagellum = CubicBezier(xy(5.88, -0.18), xy(6.11, -0.48), xy(6.47, 0.22), xy(6.38, -0.26),
                                color=LEAF, stroke_width=4)
        bacterium = VGroup(body, flagellum)
        self.play(GrowFromCenter(body), Create(flagellum), run_time=1.0)
        bac_name = lane_label("Photosynthetic\nbacterium", TEXT, 4.82, 1.20, 29)
        bac_note = lane_label("No chloroplast", TEXT, 4.82, -1.13, 28)
        self.play(FadeIn(bac_name), run_time=0.57)
        self.play(FadeIn(bac_note), run_time=0.62)
        self.finish()


def route_cell():
    outer = cell_outline(-4.46, 0.08, 2.55, 1.43, LEAF)
    core = Ellipse(width=1.47, height=0.80, stroke_width=2.5, stroke_color=LEAF,
                   fill_color=CANOPY, fill_opacity=1).move_to(outer)
    name = place_label(T("Use now", 31), outer, dirs=(UP,), buff=0.30)
    return outer, core, name


def starch_store():
    outline = cell_outline(3.72, -2.28, 2.42, 0.83, ROOT).set_fill(BG)
    stack = VGroup(*[token(TOKEN_GREEN, xy(3.08 + 0.64 * i, -2.27), 0.50, 0.43) for i in range(3)])
    label = lane_label("Starch", TOKEN_GREEN, 3.72, -3.30)
    return outline, stack, label


class S08Routes(SpokenScene):
    def construct(self):
        world, tree = tree_world(grown=True)
        source = tree.leaf.get_center()
        sugar = token(TOKEN_GREEN, source, width=0.64, height=0.49)
        self.add(world)

        self.at("Sugar does not have")
        self.play(GrowFromCenter(sugar), run_time=0.83)
        use_path = wire(source + LEFT * 0.43, xy(-2.56, 0.13), xy(-4.46, 0.08), color=TOKEN_GREEN)
        store_path = wire(source + DOWN * 0.32, xy(0.41, -0.63), xy(0.71, -1.79),
                          xy(2.25, -2.29), xy(3.70, -2.28), color=TOKEN_GREEN)
        build_path = wire(source + RIGHT * 0.43, xy(0.64, 0.61), xy(1.35, -0.69), color=TOKEN_GREEN)
        paths = VGroup(use_path, store_path, build_path)
        self.play(LaggedStart(*[Create(p) for p in paths], lag_ratio=0.25), run_time=2.3)

        self.at("Some is used now")
        shell, core, name = route_cell()
        packet = sugar.copy().move_to(use_path.get_start())
        self.play(FadeIn(shell), FadeIn(core), run_time=0.62)
        self.play(flow(packet, use_path), run_time=1.55, rate_func=linear)
        self.play(FadeOut(packet), GrowFromCenter(core.copy().set_fill(TOKEN_GREEN).set_stroke(LEAF_INK)),
                  FadeIn(name), run_time=1.17)

        self.at("Some is linked into starch")
        store, stack, starch = starch_store()
        packet = sugar.copy().move_to(store_path.get_start())
        self.play(FadeIn(store), run_time=0.45)
        self.play(flow(packet, store_path), run_time=1.41, rate_func=linear)
        self.play(ReplacementTransform(packet, stack), store.animate.set_fill("#40654A"), run_time=0.60)
        self.play(FadeIn(starch), run_time=0.41)

        self.at("Some is rebuilt into wood")
        packet = sugar.copy().move_to(build_path.get_start())
        self.play(flow(packet, build_path), run_time=1.25, rate_func=linear)
        wood, new_leaf = new_growth()
        branch = wire(build_path.get_end(), xy(1.96, 0.58), new_leaf.get_center(), color=TOKEN_GREEN)
        self.play(GrowFromEdge(wood, DOWN), flow(packet, branch), run_time=1.57)
        self.play(GrowFromCenter(new_leaf), FadeOut(packet), run_time=0.54)
        self.play(FadeIn(lane_label("Build wood\nand leaves", TEXT, 4.69, -0.62, 29)), run_time=0.58)

        self.at("starts with the same green")
        self.play(Circumscribe(sugar, shape=Circle, color=TOKEN_GREEN, buff=0.13, fade_out=True),
                  run_time=1.03)
        self.play(LaggedStart(*[ShowPassingFlash(p.copy().set_stroke(width=39), time_width=0.63)
                                for p in paths], lag_ratio=0.27), run_time=1.98)
        self.finish()


def meadow_clover():
    stem = VGroup(
        Line(xy(-5.00, -1.90), xy(-5.06, -0.82), color=LEAF, stroke_width=5),
        Line(xy(-5.02, -1.48), xy(-5.58, -1.16), color=LEAF, stroke_width=4),
        Line(xy(-5.01, -1.46), xy(-4.37, -1.16), color=LEAF, stroke_width=4),
    )
    leaves = VGroup(
        leaf_picture(0.87, -0.12).move_to(xy(-5.60, -1.02)),
        leaf_picture(0.82, 1.08).move_to(xy(-5.03, -0.72)),
        leaf_picture(0.85, 0.29).move_to(xy(-4.41, -1.02)),
    )
    return VGroup(stem, leaves)


def rabbit_picture():
    fur = "#C6A890"
    body = Ellipse(width=1.43, height=0.96, fill_color=fur, fill_opacity=1, stroke_width=0).move_to(xy(-2.60, -1.35))
    head = Circle(radius=0.40, fill_color=fur, fill_opacity=1, stroke_width=0).move_to(xy(-3.05, -0.99))
    ears = VGroup(*[
        Ellipse(width=0.25, height=0.88, fill_color=fur, fill_opacity=1, stroke_width=0)
        .rotate(angle).move_to(xy(x, -0.45)) for x, angle in [(-3.29, 0.24), (-2.96, -0.08)]
    ])
    tail = Circle(radius=0.23, fill_color=TEXT, fill_opacity=1, stroke_width=0).move_to(xy(-1.89, -1.27))
    eye = Dot(xy(-3.17, -0.91), radius=0.051, color=BG)
    return VGroup(tail, body, ears, head, eye)


def fox_picture():
    fur = "#C46C45"
    tail = silhouette((5.18, -1.52), [
        ((5.23, -1.81), (5.96, -1.95), (6.40, -0.95)),
        ((5.72, -1.43), (5.42, -1.15), (5.18, -1.52)),
    ], fur)
    body = Ellipse(width=1.65, height=0.83, fill_color=fur, fill_opacity=1, stroke_width=0).move_to(xy(4.79, -1.40))
    head = Polygon(xy(3.55, -1.33), xy(3.91, -0.98), xy(3.94, -0.53),
                   xy(4.24, -0.81), xy(4.51, -0.48), xy(4.54, -1.30),
                   fill_color=fur, fill_opacity=1, stroke_width=0)
    muzzle = Polygon(xy(3.55, -1.33), xy(3.91, -1.11), xy(4.41, -1.32), xy(4.03, -1.46),
                     fill_color="#F0C7A8", fill_opacity=1, stroke_width=0)
    eye = Dot(xy(3.99, -1.04), color=BG, radius=0.055)
    return VGroup(tail, body, head, muzzle, eye)


def vent_picture():
    rock = Polygon(xy(3.62, 0.55), xy(3.84, 1.34), xy(4.42, 1.70), xy(5.27, 1.79),
                   xy(5.94, 1.47), xy(6.28, 0.56), fill_color="#42404A", fill_opacity=1, stroke_width=0)
    opening = ArcBetweenPoints(xy(4.21, 0.55), xy(5.82, 0.55), angle=-2.95,
                               fill_color=BG, fill_opacity=1, stroke_width=0)
    vent = Polygon(xy(4.70, 0.50), xy(4.86, 0.99), xy(5.19, 0.99), xy(5.29, 0.50),
                   fill_color=GREY, fill_opacity=1, stroke_width=0)
    return VGroup(rock, opening, vent)


class S09Foodweb(SpokenScene):
    def construct(self):
        world, _ = tree_world(grown=True, new_leaf=True)
        clover = meadow_clover()
        rabbit = rabbit_picture()
        fox = fox_picture()
        self.add(world)

        self.at("That stored chemical energy")
        self.play(LaggedStart(Create(clover[0]), GrowFromEdge(clover[1], DOWN), lag_ratio=0.41), run_time=2.00)
        clover_name = lane_label("Clover", TEXT, -5.04, 0.20)
        self.play(FadeIn(clover_name), run_time=0.52)
        energy = token(TOKEN_GREEN, xy(-5.04, -3.19), 0.52, 0.40)
        self.play(TransformFromCopy(clover[1][1], energy), run_time=1.23)

        self.at("A rabbit eats clover")
        eat_clover = wire(xy(-5.04, -3.19), xy(-2.69, -3.19), color=TOKEN_GREEN, width=4)
        self.play(FadeIn(rabbit), Create(eat_clover), run_time=0.65)
        self.play(flow(energy, eat_clover),
                  FadeIn(lane_label("Rabbit", TEXT, -2.69, 0.46)), run_time=0.93, rate_func=linear)
        self.at("a fox eats the rabbit")
        eat_rabbit = wire(xy(-2.69, -3.19), xy(4.81, -3.19), color=TOKEN_GREEN, width=4)
        self.play(FadeIn(fox), Create(eat_rabbit), run_time=0.57)
        self.play(flow(energy, eat_rabbit),
                  FadeIn(lane_label("Fox", TEXT, 4.81, 0.02)), run_time=1.78, rate_func=linear)

        self.at("Both depend on energy")
        origin = wire(xy(-6.14, 2.13), xy(-5.06, -0.42), color=GOLD, width=5)
        spark = light_packet(origin.get_start())
        self.play(FadeOut(clover_name), run_time=0.28)
        self.play(Create(origin), run_time=0.62)
        self.play(flow(spark, origin), run_time=2.0, rate_func=linear)
        self.play(FadeOut(spark), run_time=0.37)

        self.at("Almost every food web")
        producer = lane_label("Producer", TOKEN_GREEN, -4.48, 1.37, 30)
        self.play(FadeIn(producer), run_time=0.55)
        highlight = wire(eat_clover.get_start(), eat_rabbit.get_end(), color=TOKEN_GREEN, width=43)
        self.play(ShowPassingFlash(highlight, time_width=0.63), run_time=2.18, rate_func=linear)

        self.at("A few communities")
        cave = vent_picture()
        self.play(FadeIn(cave[0]), run_time=0.63)
        self.play(FadeIn(cave[1]), GrowFromEdge(cave[2], DOWN), run_time=0.7)
        self.play(FadeIn(lane_label("Chemical energy", TEXT, 4.89, 2.15, 29)), run_time=0.65)
        emissions = VGroup(*[Dot(xy(5.02 + dx, 1.10 + dy), radius=0.072, color=OXYGEN)
                             for dx, dy in [(-0.17, 0.13), (0.21, 0.05), (0.03, 0.29)]])
        self.play(LaggedStart(*[FadeIn(d, shift=UP * 0.24) for d in emissions], lag_ratio=0.3), run_time=1.12)
        self.finish()


class S10Return(SpokenScene):
    def construct(self):
        world, tree = tree_world(ValueTracker(0.96), seed=True)
        self.add(world, scope_tag("Size change schematic", size=28, color=TEXT))

        self.at("Return to the tree")
        self.play(Indicate(tree.wood, color=ROOT, scale_factor=1.15), run_time=1.63)
        self.at("Its soil did not need")
        ground = world[0][0]
        self.play(ground.animate.set_fill("#99714D"), run_time=0.92)
        self.wait(0.58)
        self.play(ground.animate.set_fill(SOIL), run_time=1.15)

        sink = tree.leaf.get_center()
        carbon_path = wire(xy(-6.14, 1.30), xy(-3.22, 0.78), sink + LEFT * 0.30, color=TEAL, width=5)
        water_path = wire(xy(2.18, -2.38), xy(0.84, -1.79), xy(0.66, -0.14),
                          sink + RIGHT * 0.26, color=BLUE, width=5)
        carbon = token(TEAL, carbon_path.get_start(), 0.64, 0.55)
        water = drop(water_path.get_start())
        self.at("Matter arrived mainly")
        self.play(Create(carbon_path), run_time=0.74)
        self.play(flow(carbon, carbon_path), run_time=1.57, rate_func=linear)
        self.at("with water also supplying")
        self.play(Create(water_path), run_time=0.60)
        self.play(flow(water, water_path), run_time=2.07, rate_func=linear)

        self.at("Light supplied the energy")
        energy_path = wire(xy(6.13, 2.38), xy(4.02, 1.84), xy(2.41, 1.93), sink + xy(0.63, 0.32), color=GOLD, width=5)
        spark = light_packet(energy_path.get_start())
        self.play(Create(energy_path), run_time=0.62)
        self.play(flow(spark, energy_path), run_time=1.41, rate_func=linear)
        sugar = token(TOKEN_GREEN, sink, 0.89, 0.62)
        self.play(ReplacementTransform(VGroup(carbon, water), sugar), FadeOut(spark), run_time=0.89)

        self.at("Light supplies the energy")
        energy = lane_label("Energy", GOLD, 4.78, 0.67, 34)
        self.play(FadeIn(energy), run_time=0.52)
        self.play(ShowPassingFlash(energy_path.copy().set_stroke(width=43), time_width=0.7), run_time=1.47)
        self.at("Carbon dioxide and water supply")
        matter = lane_label("Matter", TEXT, -4.48, 1.83, 34)
        self.play(FadeIn(matter), run_time=0.52)
        self.play(*[ShowPassingFlash(p.copy().set_stroke(width=42), time_width=0.66)
                    for p in (carbon_path, water_path)], run_time=1.82)

        self.at("The plant then used")
        band = wood_growth()
        self.play(sugar.animate.move_to(xy(-0.01, -0.65)), run_time=1.30)
        self.play(GrowFromEdge(band, DOWN), FadeOut(sugar), run_time=1.48)
        _, leaf = new_growth()
        self.play(GrowFromCenter(leaf), run_time=0.82)
        self.finish()


class S11End(EndCard):
    LINE = "Light supplies the energy; carbon dioxide and water supply the matter."
