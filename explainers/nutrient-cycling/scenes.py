"""The Loop Inside the Line, a schematic watershed and its nitrogen budget."""

from bp_parts import *

# Gold: boundary. Blue: inputs. Red: outputs. Grey: internal transfers.
# Teal: nitrogen. Green: trees. Gold also denotes phosphorus if it is shown.
PAPER = "#F8F4E8"
INK = "#263738"
GOLD = "#8E601B"
BLUE = "#215C99"
RED = "#A7322F"
GREY = "#53626A"
TEAL = "#08797A"
GREEN = "#315E42"
PALE_TEAL = "#A5D5C0"
TEAL_WASH = "#D9E8DE"
SOIL = "#CCAD84"
BEDROCK = "#A59281"
BARK = "#73503A"
WATER = "#75A6BD"

DEPOSITION, FIXATION = 8, 6
STREAM_LOSS, GAS_LOSS = 3, 2
INPUTS = DEPOSITION + FIXATION
OUTPUTS = STREAM_LOSS + GAS_LOSS
GAIN = INPUTS - OUTPUTS
RECYCLING = 90
QUESTION = "Stop, or go somewhere?"
QUESTION_STYLE = dict(color=PAPER, size=38, y=-3.28)
SILENT_PAUSE = 5.0


def use_paper(scene):
    config.background_color = PAPER
    scene.camera.background_color = config.background_color


def p(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, size=30, color=INK):
    return T(text, size, color, weight=MEDIUM).move_to(p(x, y))


def note(text="Schematic"):
    return scope_tag(text, size=28, color=GREY)


def filled(points, color):
    return Polygon(*(p(*xy) for xy in points), stroke_width=0, fill_color=color, fill_opacity=1)


def path(points, color=GREY, width=5):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(points)


def arrow(start, end, color=GREY, width=7, tip=0.23):
    return Arrow(start, end, buff=0, color=color, stroke_width=width, tip_length=tip,
                 max_tip_length_to_length_ratio=0.45, max_stroke_width_to_length_ratio=40)


def bent_arrow(points, color=GREY, width=7, tip=0.28):
    return VGroup(path(points[:-1], color, width), arrow(*points[-2:], color, width, tip))


# The bedrock, mouth and stand keep the same coordinates in each full-size watershed.
SURFACE = [(-6.35, 0.31), (-5.73, 0.46), (-5.12, 0.24), (-4.52, -0.02),
           (-3.83, -0.20), (-3.24, -0.44), (-2.65, -0.53), (-2.12, -0.49),
           (-1.52, -0.32), (-0.97, -0.15), (-0.43, -0.26), (0.16, -0.43),
           (0.87, -0.51), (1.64, -0.69), (2.35, -0.74), (3.19, -0.85)]
STAND = [(-5.81, 0.43, 1.48), (-5.03, 0.20, 1.81), (-4.21, -0.10, 1.46),
         (-3.44, -0.36, 1.30), (-2.56, -0.52, 1.17), (-1.61, -0.34, 1.50),
         (-0.73, -0.20, 1.87), (0.07, -0.40, 1.48), (0.88, -0.52, 1.30),
         (1.68, -0.69, 1.32), (2.47, -0.75, 1.26)]
STREAM = [p(-1.16, -0.40), p(-0.40, -0.42), p(0.46, -0.57), p(1.38, -0.66),
          p(2.28, -0.82), p(3.19, -0.85), p(4.20, -1.07), p(5.30, -1.07), p(6.39, -1.24)]


def tree(x, y, height):
    trunk_h = height * 0.34
    trunk = Rectangle(width=0.13, height=trunk_h, stroke_width=0,
                      fill_color=BARK, fill_opacity=1).move_to(p(x, y + trunk_h / 2))
    foliage = filled([(x - 0.37, y + 0.19 * height), (x - 0.22, y + 0.49 * height),
                      (x - 0.29, y + 0.45 * height), (x, y + height),
                      (x + 0.29, y + 0.45 * height), (x + 0.22, y + 0.49 * height),
                      (x + 0.37, y + 0.19 * height)], GREEN)
    return VGroup(trunk, foliage)


def fallen_tree(x, y, height):
    stump = filled([(x - 0.10, y), (x + 0.10, y), (x + 0.07, y + 0.24),
                    (x - 0.07, y + 0.24)], BARK)
    length = 0.34 + 0.16 * height
    log = RoundedRectangle(width=length, height=0.14, corner_radius=0.07,
                           stroke_width=0, fill_color=BARK, fill_opacity=1)
    log.rotate(-0.14).move_to(p(x + 0.10 + length / 2, y + 0.045))
    return VGroup(stump, log)


def valley(stand="forest", diagram=False, pale=False):
    """One side view, with alternate vegetation and a subdued background for diagrams."""
    rock = filled(SURFACE + [(3.19, -2.54), (-6.35, -2.54)], BEDROCK)
    seam = [(0.92 * x + 0.13, -1.57 + 0.07 * y) for x, y in reversed(SURFACE[1:-1])]
    soil = filled(SURFACE + [(3.19, -1.76), *seam, (-6.35, -1.55)], SOIL)
    turf = filled(SURFACE + [(x, y - 0.10) for x, y in reversed(SURFACE)], GREEN)
    cut = [stand == "cut" or (stand == "half" and x > -2.0) for x, _, _ in STAND]
    drawn_trees = VGroup(*(fallen_tree(*site) if felled else tree(*site)
                           for site, felled in zip(STAND, cut)))
    water = path(STREAM[:6] if diagram else STREAM, WATER, 10)
    if diagram:
        drawn_trees.set_opacity(0.55 if stand == "cut" else 0.26)
        water.set_stroke(opacity=0.40)
        turf.set_opacity(0.48)
    if pale:
        for part in (rock, soil, turf, drawn_trees, water):
            part.set_opacity(0.42)
    world = VGroup(rock, soil, turf, water, drawn_trees)
    world.trees, world.water = drawn_trees, water
    world.logs = VGroup(*(item[1] for item, felled in zip(drawn_trees, cut) if felled))
    return world


def boundary():
    outline = RoundedRectangle(width=9.91, height=5.12, corner_radius=0.30,
                               stroke_color=GOLD, stroke_width=4.5).move_to(p(-1.60, -0.17))
    return DashedVMobject(outline, num_dashes=67, dashed_ratio=0.60)


def nitrogen(at=ORIGIN, size=0.32):
    return RoundedRectangle(width=size, height=size, corner_radius=size * 0.18, stroke_width=0,
                            fill_color=TEAL, fill_opacity=1).move_to(at)


def passing(points, seconds, count=3, size=0.34):
    """A finite packet of nitrogen moving only along the transfer being discussed."""
    route = path(points)
    trips = []
    for _ in range(count):
        token = nitrogen(points[0], size * 1.38)
        trips.append(Succession(FadeIn(token, run_time=0.12),
                                MoveAlongPath(token, route, rate_func=linear, run_time=1.0),
                                FadeOut(token, run_time=0.12)))
    return LaggedStart(*trips, lag_ratio=0.29, run_time=seconds)


def balance(initial=0, schematic=False, show_stock=False):
    value = ValueTracker(initial)

    def signed():
        total = round(value.get_value())
        return f"{total:+d}".replace("-", "−") if total else "0"

    readout = Readout([("N", signed, "{:s}", TEXT)], at=p(4.98, 2.16), size=32,
                      widest=["−99"], color=GOLD)
    unit = label("kg N per hectare", 4.98, 1.33, size=28)
    contents = VGroup(readout, unit)
    if schematic:
        contents.add(label("Schematic balance", 5.12, 0.87, size=28, color=GREY))
    if show_stock:
        left, center_y, width, height = 3.64, -2.16, 2.66, 0.76
        track = Rectangle(width=width, height=height, stroke_width=0, fill_color=TEAL_WASH,
                          fill_opacity=1).move_to(p(left + width / 2, center_y))

        def stock_fill():
            length = max(width * value.get_value() / (4 * GAIN), 0.001)
            return Rectangle(width=length, height=height, stroke_width=0, fill_color=TEAL,
                             fill_opacity=1).move_to(p(left + length / 2, center_y))

        contents.add(track, always_redraw(stock_fill))
    return contents, value


RAIN = [p(-6.10, 3.14), p(-6.10, 1.24)]
FIX = [p(-0.48, 3.14), p(-0.48, 1.24)]
GAS = [p(1.97, -0.15), p(1.97, 3.04)]
OUT = STREAM[4:]


def inputs():
    rain = arrow(*RAIN, BLUE, 11)
    fix = arrow(*FIX, BLUE, 11)
    return VGroup(rain, label(f"{DEPOSITION} deposition", -4.21, 2.89, color=BLUE)), VGroup(
        fix, label(f"{FIXATION} fixation", 0.80, 3.22, color=BLUE))


def outputs():
    return (VGroup(bent_arrow(OUT, RED, 10), label(f"{STREAM_LOSS} stream", 4.86, -0.38, color=RED)),
            VGroup(arrow(*GAS, RED, 8), label(f"{GAS_LOSS} gas (denitrification)", 4.37, 2.82, 28, RED)))


SOIL_AT = p(-4.41, -1.67)
AMMONIUM_AT = p(0.72, -1.67)
TREES_AT = p(0.72, 0.95)
LEAVES_AT = p(-4.41, 0.95)


def pool(text, at, color=TEAL, width=3.08):
    result = boxed_label(text, color, size=30, min_size=28, box=(width, 0.74), pad=0.17)
    result.box.set_fill(PALE_TEAL if text == "Nitrate" else PAPER, 1)
    return result.move_to(at)


def cycle(mineral="Ammonium", cut=False, thick=False):
    soil = pool("Soil organic N", SOIL_AT)
    ammonium = pool(mineral, AMMONIUM_AT, width=3.12)
    trees = pool("Trees left on site" if cut else "Trees", TREES_AT, GREEN, width=3.05)
    leaves = pool("Falling leaves", LEAVES_AT, GREY, width=2.77)
    routes = [
        [soil.get_right() + RIGHT * 0.13, ammonium.get_left() + LEFT * 0.13],
        [ammonium.get_top() + UP * 0.15, trees.get_bottom() + DOWN * 0.15],
        [trees.get_left() + LEFT * 0.13, leaves.get_right() + RIGHT * 0.13],
        [leaves.get_bottom() + DOWN * 0.15, soil.get_top() + UP * 0.15],
    ]
    arrows = VGroup(*(arrow(*route, GREY, 15 if thick else 8, 0.29 if thick else 0.22) for route in routes))
    nodes = VGroup(soil, ammonium, trees, leaves)
    token_routes = []
    for start, end in routes:
        inset = 0.28 * normalize(end - start)
        token_routes.append([start + inset, end - inset])
    return nodes, arrows, token_routes


def broken_loop(mineral="Ammonium"):
    nodes, arrows, routes = cycle(mineral, cut=True)
    arrows[1].set_opacity(0.19)
    return nodes, arrows, routes


def taken_up_block():
    return VGroup(Line(p(0.50, -0.38), p(0.94, -0.38), stroke_color=RED, stroke_width=7),
                  Line(p(0.72, -0.56), p(0.72, -0.20), stroke_color=RED, stroke_width=7)).rotate(PI / 4)


def process_chip(text, at, color=GREY, size=29):
    result = boxed_label(text, PAPER, size=size, min_size=28, pad=0.19, stroke=0)
    result.box.set_fill(color, 1)
    return result.move_to(at)


def predict_question():
    card = question_card(QUESTION, **QUESTION_STYLE)
    backing = SurroundingRectangle(card, color=GOLD, stroke_width=0, buff=0.17,
                                   fill_color=GOLD, fill_opacity=1, corner_radius=0.12)
    return VGroup(backing, card)


def predict_world():
    nodes, arrows, _ = broken_loop()
    return VGroup(valley("cut", diagram=True), boundary(), arrows, nodes, taken_up_block(), note())


PILE = [p(-0.24, -0.88), p(0.27, -0.88), p(0.78, -0.88), p(1.29, -0.88)]


def soil_particles():
    return VGroup(*(Dot(at + p(0, -0.28), radius=0.10, color=BARK) for at in PILE))


DRAIN_POINTS = [p(2.57, -1.67), p(2.83, -1.67), p(3.18, -1.32), p(3.90, -1.16), p(6.27, -1.16)]


def drain():
    inlet = VMobject(stroke_color=GREY, stroke_width=16, joint_type=LineJointType.ROUND)
    inlet.set_points_as_corners(DRAIN_POINTS[:3])
    tip = ArrowTriangleFilledTip(start_angle=0, length=0.38, width=0.38, color=RED)
    tip.shift(DRAIN_POINTS[-1] - tip.tip_point)
    outlet = VMobject(stroke_color=RED, stroke_width=26, joint_type=LineJointType.ROUND,
                      cap_style=CapStyleType.ROUND)
    outlet.set_points_as_corners([*DRAIN_POINTS[2:-1], tip.base])
    outlet.add(tip)
    return VGroup(inlet, outlet)


class S00Title(TitleCard):
    LESSON = "Nutrient Cycling"
    TITLE = "The Loop Inside the Line"

    def construct(self):
        use_paper(self)
        world = valley(pale=True)
        lesson = label(self.LESSON.upper(), -0.52, 3.27, 28, GREY)
        title = T(self.TITLE, 54, INK, font=TITLE_FONT).move_to(p(-0.52, 2.53))
        rule = Line(p(-1.60, 1.97), p(0.56, 1.97), color=GOLD, stroke_width=4)
        self.add(world, note())
        self.play(FadeIn(lesson), run_time=0.30)
        self.play(Write(title), Create(rule), run_time=1.15)
        self.finish()


class WatershedScene(SpokenScene):
    def setup(self):
        super().setup()
        use_paper(self)


class S01Question(WatershedScene):
    def construct(self):
        world = valley("half")
        self.add(world, note())
        self.at("where does the nitrogen")
        question = T("?", 182, TEAL, weight=BOLD).move_to(p(3.98, 0.95))
        n_mark = pool("N", p(2.47, 0.09), width=0.73)
        self.play(FadeIn(question), passing(STREAM[3:], 3.10, 3, 0.42))
        self.at("cut a forest")
        self.play(FadeIn(label("Cut forest", 0.81, 0.84, color=BARK)), run_time=0.55)
        self.at("keep it from growing")
        self.play(world.logs.animate.set_fill(GOLD), run_time=0.93)
        self.at("its stream carries")
        self.play(FadeIn(n_mark), passing(STREAM[3:], 3.32, 7, 0.46))
        self.finish()


class S02Boundary(WatershedScene):
    def construct(self):
        cut = valley("half")
        self.add(cut, note())
        self.at("nobody added fertilizer")
        self.play(passing(STREAM[3:], 2.12, 4, 0.38))
        self.at("the logs stayed")
        self.play(passing(STREAM[3:], 1.78, 4, 0.44), cut.logs.animate.set_fill(GOLD))
        self.at("to find the source")
        self.play(Transform(cut.trees, valley().trees), run_time=1.2)
        self.at("keep accounts")
        readout, _ = balance()
        self.play(FadeIn(readout), run_time=0.75)
        self.at("draw a line")
        self.play(Create(boundary()), run_time=1.55)
        self.play(FadeIn(label("Boundary", -1.60, 2.74, 31, GOLD)), run_time=0.45)
        self.finish()


class S03PoolFlux(WatershedScene):
    def construct(self):
        world = valley()
        readout, _ = balance()
        outline_name = label("Boundary", -1.60, 2.74, 31, GOLD)
        self.add(world, boundary(), outline_name, readout, note())
        nodes, _, _ = cycle("Soil ammonium\nand nitrate")
        soil, mineral, trees, _ = nodes
        self.at("inside the line")
        subdued = valley(diagram=True)
        self.play(FadeOut(outline_name), Transform(world, subdued), run_time=0.75)
        self.at("nitrogen sits")
        self.play(GrowFromCenter(soil.box), GrowFromCenter(mineral.box), run_time=0.64)
        self.play(FadeIn(soil.label), FadeIn(mineral.label), run_time=0.31)
        self.at("and the trees")
        self.play(GrowFromCenter(trees.box), run_time=0.40)
        self.play(FadeIn(trees.label), run_time=0.25)
        self.at("a pool is like")
        amount = caption("Pool = amount (kg per hectare)", color=INK, y=-3.22)
        self.play(FadeIn(amount), soil.box.animate.set_fill(PALE_TEAL), run_time=0.80)
        self.play(mineral.box.animate.set_fill(PALE_TEAL), trees.box.animate.set_fill(PALE_TEAL), run_time=0.62)
        self.at("a flux is a transfer")
        route = [mineral.get_top() + UP * 0.34, trees.get_bottom() + DOWN * 0.34]
        transfer = arrow(*route)
        rate = caption("Flux = kg per hectare per year", color=INK, y=-3.22)
        self.play(GrowArrow(transfer), swap(amount, rate, 0.62), run_time=0.68)
        self.play(passing(route, 2.5, 3, 0.36))
        self.finish()


class S04Inputs(WatershedScene):
    def construct(self):
        rain, fix = inputs()
        self.add(valley(), boundary(), note("Illustrative rates"))
        self.at("nitrogen crosses the line")
        self.play(GrowArrow(rain[0]), run_time=0.77)
        self.play(passing(RAIN, 0.83, 3, 0.42))
        self.at("in two ways")
        self.play(GrowArrow(fix[0]), run_time=1.01)
        self.play(passing(RAIN, 1.34, 4, 0.44))
        self.at("rain and snow")
        self.play(passing(RAIN, 1.02, 4, 0.44))
        self.at("8 kilograms")
        rate = caption("kg N per hectare per year", color=INK, y=-3.22)
        self.play(FadeIn(rain[1]), FadeIn(rate), passing(RAIN, 2.90, 5, 0.42))
        self.at("microbes fix", lead=0.30)
        self.play(FadeIn(fix[1]), passing(FIX, 1.82, 4, 0.45))
        self.finish()


class S05Outputs(WatershedScene):
    def construct(self):
        stream, gas = outputs()
        self.add(valley(), boundary(), *inputs(), note("Illustrative rates"),
                 caption("kg N per hectare per year", color=INK, y=-3.22))
        self.at("it leaves in two ways")
        self.play(Create(stream[0]), run_time=1.16)
        self.at("the stream carries", lead=0.42)
        self.play(FadeIn(stream[1]), passing(OUT, 2.0, 3, 0.35))
        self.at("microbes release")
        self.play(GrowArrow(gas[0]), run_time=0.63)
        self.play(FadeIn(gas[1]), passing(GAS, 1.85, 3, 0.35))
        self.finish()


class S06Rule(WatershedScene):
    def construct(self):
        rain, fix = inputs()
        stream, gas = outputs()
        self.add(valley(diagram=True), boundary(), rain, fix, stream, gas, note("Illustrative rates"))
        self.at("the store changes")
        self.play(passing(OUT, 2.75, 5, 0.48), passing(RAIN, 2.50, 4, 0.44))
        self.at("change in stock")
        rule = caption("Change in stock = inputs − outputs", size=32, color=INK, y=-3.22)
        self.play(FadeIn(rule), run_time=0.64)
        terms = VGroup(T(str(INPUTS), 38, BLUE), T("−", 38, INK), T(str(OUTPUTS), 38, RED),
                       T(f"= +{GAIN}", 38, TEAL)).arrange(RIGHT, buff=0.19).move_to(p(4.98, 0.44))
        self.at("inputs minus outputs")
        self.play(LaggedStart(*(FadeIn(term) for term in terms[:3]), lag_ratio=0.6), run_time=1.75)
        readout, value = balance(show_stock=True)
        self.at("this forest gains")
        self.play(FadeIn(terms[3]), FadeIn(readout), FadeOut(gas), run_time=0.84)
        self.at("9 kilograms")
        year = label("Year 1", 4.98, -0.13, size=28)
        self.remove(stream[1])
        self.play(FadeIn(year), value.animate.set_value(GAIN), run_time=1.12)
        self.at("per hectare each year")
        year2 = label("Year 2", 4.98, -0.13, size=28)
        self.play(swap(year, year2, 0.72), value.animate.set_value(GAIN * 2), run_time=1.42)
        self.at("the line and the year")
        year3 = label("Year 3", 4.98, -0.13, size=28)
        self.play(swap(year2, year3, 0.76), value.animate.set_value(GAIN * 3), run_time=1.38)
        self.play(FadeOut(terms), FadeOut(stream[0]), run_time=0.65)
        self.finish()


class S07Loop(WatershedScene):
    def construct(self):
        nodes, arrows, routes = cycle()
        soil, ammonium, trees, leaves = nodes
        self.add(valley(diagram=True), boundary(), note())
        self.at("but most nitrogen")
        self.play(GrowFromCenter(soil.box), GrowFromCenter(ammonium.box), run_time=0.62)
        self.play(FadeIn(soil.label), FadeIn(ammonium.label), run_time=0.44)
        self.at("never crosses the line")
        self.play(GrowArrow(arrows[0]), run_time=0.68)
        self.play(passing(routes[0], 1.6, 3, 0.35))
        self.at("decomposers release it")
        decomposers = process_chip("Decomposers", p(-1.83, -0.70))
        self.play(FadeIn(decomposers), passing(routes[0], 3.65, 5, 0.45))
        self.at("trees take it up")
        self.play(FadeOut(decomposers), GrowArrow(arrows[1]), FadeIn(trees), run_time=0.67)
        self.play(passing(routes[1], 0.50, 2, 0.31))
        self.at("grow leaves")
        self.play(FadeIn(leaves), GrowArrow(arrows[2]), run_time=0.53)
        self.at("drop them again")
        self.play(GrowArrow(arrows[3]), passing(routes[2], 1.03, 2), run_time=1.03)
        self.play(passing(routes[3], 0.65, 2))
        self.finish()


class S08Size(WatershedScene):
    def construct(self):
        nodes, arrows, routes = cycle()
        self.add(valley(diagram=True), boundary(), arrows, nodes, note("Illustrative rates"))
        self.at("that loop moves")
        self.play(arrows.animate.set_stroke(width=15), run_time=1.1)
        self.at("90 kg")
        loop_rate = label(f"{RECYCLING} kg N per hectare per year", -1.57, 2.86, 32, GREY)
        self.play(FadeIn(loop_rate), passing(routes[0], 2.55, 5, 0.34))
        self.at("biggest flux in the valley")
        base = -2.11
        high = 3.22
        bar_x = (4.36, 5.80)
        bars = VGroup(*(Rectangle(width=0.82, height=high * rate / RECYCLING,
                                  stroke_width=0, fill_color=color, fill_opacity=1)
                        .move_to(p(x, base + high * rate / RECYCLING / 2))
                        for x, rate, color in zip(bar_x, (RECYCLING, INPUTS), (GREY, BLUE))))
        baseline = Line(p(3.72, base), p(6.45, base), color=INK, stroke_width=2.5)
        loop_value = label(str(RECYCLING), bar_x[0], base + high + 0.34, 34, GREY)
        self.play(Create(baseline), GrowFromEdge(bars[0], DOWN),
                  FadeIn(label("Loop", bar_x[0], -2.53, 28)), run_time=1.35)
        self.play(FadeIn(loop_value), run_time=0.37)
        self.at("all the inputs together", lead=1.07)
        rain = inputs()[0][0]
        fix_end = p(FIX[1][0], nodes[2].get_top()[1] + 0.16)
        fix = arrow(FIX[0], fix_end, BLUE, 11)
        bundled = arrow(*RAIN, BLUE, 5)
        self.play(FadeOut(loop_rate), run_time=0.25)
        self.play(GrowArrow(rain), GrowArrow(fix), run_time=0.32)
        self.play(ReplacementTransform(VGroup(rain, fix), bundled),
                  GrowFromEdge(bars[1], DOWN), FadeIn(label("Inputs", bar_x[1], -2.53, 28)), run_time=0.79)
        self.play(FadeIn(label(str(INPUTS), bar_x[1], base + high * INPUTS / RECYCLING + 0.33, 34, BLUE)),
                  FadeIn(label(str(INPUTS), -5.49, 2.94, 30, BLUE)), run_time=0.40)
        self.finish()


class S09Cancel(WatershedScene):
    def construct(self):
        nodes, arrows, routes = cycle(thick=True)
        readout, value = balance(GAIN * 3, show_stock=True)
        self.add(valley(diagram=True), boundary(), arrows, nodes, readout, note())
        self.at("the counter never sees it")
        self.play(passing(routes[0], 2.35, 4, 0.43))
        self.at("nitrogen leaving one pool")
        self.play(passing(routes[0], 1.86, 4, 0.36),
                  nodes[0].box.animate.set_fill(PALE_TEAL))
        self.at("enters another pool")
        self.play(nodes[1].box.animate.set_fill(PALE_TEAL), passing(routes[1], 1.25, 3, 0.34))
        self.play(passing(routes[2], 1.43, 4, 0.34))
        self.at("in the sum")
        ledger_plate = RoundedRectangle(width=3.01, height=1.98, corner_radius=0.12, stroke_width=0,
                                        fill_color=TEAL_WASH, fill_opacity=1).move_to(p(4.97, -0.12))
        ledger = Ledger([("Soil", "−1", TEAL), ("Ammonium", "+1", TEAL), ("Sum", "0", INK)],
                        top_left=(3.64, 0.50), row_h=0.62, key_w=2.27, width=2.80, size=28)
        for row in ledger.rows:
            row[1].set_color(INK)
        self.play(FadeIn(ledger_plate), ledger.reveal(0), run_time=0.52)
        self.play(ledger.reveal(1), run_time=0.52)
        self.at("transfers cancel")
        self.play(ledger.reveal(2), run_time=0.62)
        self.at("canceling is bookkeeping")
        self.play(value.animate.set_value(GAIN * 4), run_time=1.52)
        self.at("the loop is small", lead=0.65)
        self.play(passing(routes[3], 1.45, 4, 0.41), arrows.animate.set_stroke(width=20))
        self.finish()


class S10Predict(WatershedScene):
    def construct(self):
        world = valley(diagram=True)
        nodes, arrows, _ = cycle()
        cut_nodes, _, _ = broken_loop()
        self.add(world, boundary(), arrows, nodes, note())
        self.at("now cut the trees")
        replacement = valley("cut", diagram=True)
        self.play(Transform(world.trees, replacement.trees), run_time=1.23)
        self.at("keep new plants from growing")
        stop = taken_up_block()
        self.play(arrows[1].animate.set_opacity(0.19), FadeIn(stop), run_time=0.64)
        self.play(swap(nodes[2], cut_nodes[2], 0.78), run_time=0.78)
        self.at("does the loop simply stop")
        self.play(FadeIn(predict_question()), run_time=0.78)
        self.finish()


class S11Pause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_STYLE
    SECONDS = SILENT_PAUSE
    RING_AT = (5.68, -1.96, 0)

    def backdrop(self):
        use_paper(self)
        return predict_world()

    def construct(self):
        self.add(self.backdrop(), predict_question())
        radius = 0.76
        ring, empty = countdown(self.SECONDS, center=self.RING_AT, radius=radius, color=GOLD)
        tracker = empty.mobject
        tracker.set_value(0)
        sector = always_redraw(lambda: Sector(radius=radius - 0.05, start_angle=PI / 2,
                                               angle=max(tracker.get_value(), 0.001) * TAU,
                                               color=GOLD, fill_opacity=1, stroke_width=0)
                               .shift(self.RING_AT))
        self.add(ring[0], sector, ring[1])
        self.play(tracker.animate.set_value(1), run_time=self.SECONDS, rate_func=linear)


class S12Reveal(WatershedScene):
    def construct(self):
        nodes, arrows, routes = broken_loop()
        ammonium = nodes[1]
        stop = taken_up_block()
        self.add(valley("cut", diagram=True), boundary(), arrows, nodes, stop, note())
        self.at("it goes somewhere")
        self.play(passing(routes[0], 2.15, 3, 0.36))
        self.at("decomposers keep releasing")
        decomposers = process_chip("Decomposers", p(-2.40, -0.70))
        self.play(FadeIn(decomposers), passing(routes[0], 1.9, 4, 0.43))
        self.at("no roots take it up")
        pile = VGroup(*(nitrogen(point, size=0.41) for point in PILE))
        self.play(FadeIn(soil_particles()),
                  LaggedStart(*(GrowFromPoint(token, token.get_center() + LEFT * 0.43) for token in pile),
                              lag_ratio=0.38), run_time=2.05)
        self.at("microbes turn the extra ammonium")
        nitrate = cycle("Nitrate", cut=True)[0][1]
        self.play(swap(ammonium, nitrate, 1.13), FadeOut(decomposers), run_time=1.20)
        self.at("which soil holds weakly")
        self.play(pile.animate.shift(p(1.27, 0.08)), run_time=1.38)
        self.finish()


class S13Leak(WatershedScene):
    def construct(self):
        nodes, arrows, _ = broken_loop("Nitrate")
        stop = taken_up_block()
        particles = soil_particles()
        pile = VGroup(*(nitrogen(point + p(1.27, 0.08), size=0.41) for point in PILE))
        readout, value = balance(GAIN, schematic=True)
        self.add(valley("cut", diagram=True), boundary(), arrows, nodes, stop, note(), particles, pile)
        self.at("the loop breaks open")
        outlet = drain()
        self.play(Create(outlet[0]), FadeOut(VGroup(arrows[1], arrows[2], stop)), run_time=1.03)
        self.at("spills across the line")
        self.play(Create(outlet[1]), FadeOut(VGroup(pile, particles)), run_time=1.55)
        self.at("nitrate pours out")
        self.play(FadeIn(label("Stream nitrate", 4.93, -0.42, color=RED)),
                  passing(DRAIN_POINTS, 1.97, 5, 0.36))
        self.at("the counter turns negative")
        self.play(FadeIn(readout), run_time=0.40)
        self.play(value.animate.set_value(-GAIN), run_time=1.28)
        self.finish()


def comparison_valley(stand):
    world = valley(stand)
    world.remove(world.water)
    stream = arrow(p(1.52, -0.78), p(5.76, -1.31), RED,
                   width=23 if stand == "cut" else 5, tip=0.48 if stand == "cut" else 0.24)
    return world, stream


class S14Hubbard(WatershedScene):
    def construct(self):
        panels = TwoPanel("Cut, regrowth suppressed", "Uncut reference", colors=(RED, GREEN),
                          top=2.30, bottom=-2.61, gap=0.40, width=12.70, size=30)
        title = label("Hubbard Brook, New Hampshire", -0.08, 3.11, 35)
        pin_dot = Dot(radius=0.095, color=RED)
        pin = VGroup(pin_dot, filled([(-0.075, -0.045), (0.075, -0.045), (0, -0.18)], RED))
        pin = place_label(pin, title, dirs=(LEFT,), buff=0.19)
        cut, strong = comparison_valley("cut")
        uncut, weak = comparison_valley("forest")
        for side, group in (("left", VGroup(cut, strong)), ("right", VGroup(uncut, weak))):
            panels.put(group, side)
            group.stretch(1.27, 1)
            group.shift(UP * (-1.43 - group.get_bottom()[1]))
        self.add(panels.left_frame, cut)
        self.at("and colleagues saw this")
        self.play(FadeIn(title), FadeIn(pin), run_time=1.03)
        self.at("in new hampshire")
        self.play(FadeIn(panels.right_frame), FadeIn(uncut), run_time=1.04)
        self.at("the stream from their cut watershed")
        self.play(FadeIn(panels.left_head), FadeIn(panels.right_head), run_time=0.69)
        self.play(GrowArrow(strong), GrowArrow(weak), run_time=1.25)
        self.at("nitrate and calcium")
        self.play(FadeIn(label("Nitrate and calcium", -3.25, -1.91, 29, RED)),
                  passing([strong.get_start(), strong.get_end()], 2.13, 5, 0.26),
                  passing([weak.get_start(), weak.get_end()], 2.13, 1, 0.21))
        self.play(FadeIn(note("Schematic · direction only")), run_time=0.57)
        self.finish()


class S15Meaning(WatershedScene):
    def construct(self):
        nodes, arrows, _ = broken_loop("Nitrate")
        outlet = drain()
        outline = boundary()
        self.add(valley("cut", diagram=True), outline, nodes, arrows[0], arrows[3], outlet, note())
        self.at("rain brought in")
        rain = inputs()[0][0]
        self.play(GrowArrow(rain), run_time=0.62)
        rain_label = label("Rain input unchanged", -3.28, 2.88, 31, BLUE)
        self.play(FadeIn(rain_label), passing(RAIN, 2.0, 4, 0.35))
        self.at("the forest's own recycled nitrogen")
        self.play(passing(DRAIN_POINTS, 2.87, 6, 0.36))
        self.at("a store changes only")
        self.play(FadeIn(caption("The loop leaked out", size=33, color=RED, y=-3.22)),
                  outline.animate.set_stroke(width=8),
                  outlet[1].animate.set_stroke(width=29, family=False), run_time=1.24)
        self.at("the broken loop crossed it")
        self.play(passing(DRAIN_POINTS, 2.2, 5, 0.36))
        self.finish()


class S16End(EndCard):
    LINE = "Stores change only across the boundary; a broken loop can cross it."
