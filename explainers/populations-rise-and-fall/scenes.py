"""Four Ways a Population Changes, with the Chesapeake Bay as the shared picture."""

from bp_parts import *
from bp_style import EndCard


# BLUE: crabs and additions. RED: losses and predators. TEAL: cold.
# GREEN: shelter. YELLOW: harvest. GREY: the Bay boundary, survey boat and estimates.
WATER = "#254959"
DEEP_WATER = "#183744"
DIM_WATER = "#182D38"
DIM_CHANNEL = "#0E2028"
SHORE = "#536775"
MUD = "#3B424C"
ESTIMATE = "#667E91"
TALL_BAR = "#9DAFBF"

QUESTION = "Which way will the population move?"
QUESTION_LAYOUT = {"y": -3.19, "left": -4.65, "size": 36}


def point(x, y):
    return np.array([x, y, 0.0])


def headline(text, color=TEXT):
    return T(text, 38, color, weight=BOLD).move_to(point(0, 3.20))


def area(coords, fill, stroke=None, width=0):
    return Polygon(*(point(x, y) for x, y in coords), fill_color=fill, fill_opacity=1,
                   stroke_color=stroke or fill, stroke_width=width)


def bay_water(scale=1):
    """Schematic estuary and its inner channel, in fixed screen coordinates."""
    coastline = [
        (-2.38, 2.45), (-0.82, 2.69), (0.65, 2.62), (1.92, 2.38),
        (2.29, 1.98), (1.50, 1.68), (2.40, 1.49), (3.20, 0.93),
        (3.28, 0.42), (2.75, 0.13), (3.43, -0.32), (3.70, -0.86),
        (3.17, -1.47), (3.75, -2.04), (3.53, -2.52), (1.79, -2.73),
        (0.23, -2.40), (-1.23, -2.53), (-2.78, -2.21), (-3.47, -1.75),
        (-3.11, -1.13), (-3.72, -0.62), (-3.83, 0.12), (-3.17, 0.55),
        (-3.65, 1.08), (-3.53, 1.57), (-2.61, 1.97),
    ]
    channel = [
        (-2.20, 1.64), (-1.08, 2.0), (0.55, 1.91), (1.20, 1.54),
        (1.01, 1.12), (2.15, 0.88), (2.50, 0.38), (2.05, -0.07),
        (2.58, -0.59), (2.62, -1.37), (3.02, -2.04), (1.63, -2.10),
        (0.23, -1.82), (-1.17, -1.93), (-2.40, -1.51), (-2.23, -0.95),
        (-3.02, -0.52), (-3.10, -0.03), (-2.40, 0.43), (-2.82, 1.08),
    ]
    edge = area(coastline, WATER, GREY, 3.3)
    inner = area(channel, DEEP_WATER, SHORE, 1.2)
    return VGroup(edge, inner).scale(scale, about_point=ORIGIN)


DOT_POSITIONS = [
    (-1.61, 1.05), (-0.64, 1.37), (0.32, 1.07), (1.55, 0.92), (2.41, 0.50),
    (-2.68, 0.27), (-1.46, 0.10), (-0.46, 0.24), (0.52, 0.10), (1.83, -0.03),
    (-1.86, -0.93), (-2.70, -0.38), (-0.72, -0.60), (0.46, -0.73),
    (-1.97, -0.38), (-1.37, -1.39), (-2.54, -1.18), (-0.55, -1.68),
]
INITIAL = tuple(range(12))
AFTER_FLOWS = (0, 2, 3, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17)


def crab_mark(index, scale=1):
    return Dot(point(*DOT_POSITIONS[index]) * scale, radius=0.135 * scale,
               color=BLUE, stroke_color=TEXT, stroke_width=1.1).set_z_index(2)


def crab_marks(indices, scale=1):
    return {i: crab_mark(i, scale) for i in indices}


def flow_arrow(side, width, scale=1, y=0):
    """Filled arrow with a fixed footprint on each side of the water."""
    if side == "add":
        start, end, color = -6.5, -4.05, BLUE
    else:
        start, end, color = 4.05, 6.5, RED
    shoulder = end - 0.60
    h = width / 2
    return area([
        (start, y - h), (shoulder, y - h), (shoulder, y - h * 1.52),
        (end, y), (shoulder, y + h * 1.52), (shoulder, y + h), (start, y + h),
    ], color).scale(scale, about_point=ORIGIN).set_z_index(2)


def flow_label(text, side, y=1.16):
    x, color = (-5.27, BLUE) if side == "add" else (5.27, RED)
    return T(text, 32, color, weight=BOLD).move_to(point(x, y)).set_z_index(3)


def balance(scale=1, add_width=0.46, loss_width=0.46):
    return VGroup(flow_arrow("add", add_width, scale), flow_arrow("loss", loss_width, scale))


def model_tag():
    return scope_tag("schematic", size=28, color=TEXT).move_to(point(5.38, -3.17))


def flow_focus(side):
    """Color the space behind one flow while the narrator compares the arrows."""
    x, color = (-5.32, "#235367") if side == "add" else (5.32, "#914340")
    return RoundedRectangle(width=2.68, height=1.82, corner_radius=0.20,
                            fill_color=color, fill_opacity=1, stroke_width=0).move_to(point(x, 0))


def prediction_card():
    label = question_card(QUESTION, color=YELLOW, **QUESTION_LAYOUT)
    backing = RoundedRectangle(width=label.width + 0.70, height=0.77, corner_radius=0.12,
                               fill_color="#4B3919", fill_opacity=1, stroke_width=0).move_to(label)
    return VGroup(backing, label)


def prediction_world(loss_width=1.05, dimmed=False):
    water = bay_water()
    dots = VGroup(*crab_marks(AFTER_FLOWS).values())
    if dimmed:
        water[0].set_fill(DIM_WATER)
        water[1].set_fill(DIM_CHANNEL)
        dots.set_opacity(0.38)
    arrows = balance(loss_width=loss_width)
    labels = VGroup(flow_label("additions", "add"), flow_label("losses", "loss"))
    return VGroup(water, dots, arrows, labels, model_tag())


def trace_arrows(scene, arrows, run_time=1.6):
    """Trace the current flows in their direction without moving the diagram."""
    traces = [ShowPassingFlash(Line(arrow.get_left() + RIGHT * 0.12,
                                    arrow.get_right() + LEFT * 0.22,
                                    color=TEXT, stroke_width=5).set_z_index(3),
                               time_width=0.60) for arrow in arrows]
    scene.play(LaggedStart(*traces, lag_ratio=0.25), run_time=run_time)


def survey_bars():
    """Both winters on one zero-based plot. Heights come from the survey estimates."""
    values = (367, 852)
    plot = Plot(box=(-5.78, 5.78, -2.02, 2.42), xr=(-2, 2), yr=(0, 852),
                yticks=[(0, "0")], size=28, stroke=3)
    bars, numbers, winters = VGroup(), VGroup(), VGroup()
    for x, value, winter in zip((-0.96, 0.96), values, ("1991–1992", "1992–1993")):
        base, top = plot.pt(x, 0), plot.pt(x, value)
        bar = Rectangle(width=2.54, height=top[1] - base[1], stroke_color=GREY,
                        stroke_width=3.2, fill_color=ESTIMATE, fill_opacity=1)
        bar.move_to((base + top) / 2)
        bars.add(bar)
        numbers.add(place_label(T(f"{value} million", 36, TEXT, weight=BOLD), bar, dirs=(UP,), buff=0.20))
        winters.add(Text(f"winter {winter}", font=FONT, font_size=28, color=TEXT)
                    .move_to(base + DOWN * 0.43))
    y = plot.pt(0, values[0] * 2)[1]
    double = DashedLine(point(-5.72, y), point(bars[1].get_left()[0] - 0.12, y),
                        color=GOLD, dash_length=0.13, stroke_width=3.6)
    double_label = T("734 million = twice 367", 30, YELLOW).move_to(point(-2.54, y + 0.39))
    title = T("Winter survey estimates", 38, TEXT, weight=BOLD).move_to(point(-2.07, 3.22))
    benchmark = area([(-5.78, -2.02), (bars[1].get_left()[0] - 0.12, -2.02),
                      (bars[1].get_left()[0] - 0.12, y), (-5.78, y)],
                     "#494031").set_z_index(-1)
    return plot, bars, numbers, winters, double, double_label, title, benchmark


def factor_icon(kind, position=ORIGIN, scale=1):
    if kind == "cold":
        bulb = Circle(radius=0.24, color=TEAL, fill_color=TEAL, fill_opacity=0.9, stroke_width=3)
        bulb.move_to(point(0, -0.48))
        tube = RoundedRectangle(width=0.24, height=1.15, corner_radius=0.11,
                                color=TEAL, stroke_width=3).move_to(point(0, 0.15))
        liquid = Line(point(0, -0.42), point(0, 0.31), color=TEAL, stroke_width=5)
        ticks = VGroup(*(Line(point(0.22, y), point(0.39, y), color=TEAL, stroke_width=2)
                         for y in (-0.04, 0.23, 0.50)))
        icon = VGroup(tube, liquid, bulb, ticks)
    elif kind == "shelter":
        icon = VGroup(*(ArcBetweenPoints(point(x, -0.46), point(x + dx, h),
                                        angle=angle, color=GREEN, stroke_width=7)
                        for x, dx, h, angle in [
                            (-0.30, -0.36, 0.30, -0.75), (-0.14, -0.21, 0.54, 0.45),
                            (0, -0.08, 0.75, 0.30), (0.15, 0.29, 0.62, -0.38),
                            (0.29, 0.43, 0.28, 0.70),
                        ]))
    elif kind == "predators":
        shell = Ellipse(width=1.05, height=0.61, fill_color=RED, fill_opacity=0.85,
                        stroke_color=RED, stroke_width=3)
        claws = VGroup(*(ArcBetweenPoints(point(sign * 0.40, 0.07), point(sign * 0.80, 0.43),
                                         angle=sign * 0.88, color=RED, stroke_width=8)
                         for sign in (-1, 1)))
        legs = VGroup(*(Line(point(sign * 0.32, -0.15), point(sign * x, -0.34),
                            color=RED, stroke_width=3)
                        for sign in (-1, 1) for x in (0.49, 0.64, 0.79)))
        icon = VGroup(legs, claws, shell)
    else:
        pot = RoundedRectangle(width=1.35, height=0.99, corner_radius=0.12, color=YELLOW,
                               fill_color=YELLOW, fill_opacity=0.12, stroke_width=3.5)
        mesh = VGroup(*(Line(point(x, -0.43), point(x, 0.43), color=YELLOW, stroke_width=1.5)
                        for x in (-0.43, -0.22, 0, 0.22, 0.43)),
                      *(Line(point(-0.59, y), point(0.59, y), color=YELLOW, stroke_width=1.5)
                        for y in (-0.24, 0, 0.24)))
        icon = VGroup(pot, mesh)
    return icon.scale(scale).move_to(position).set_z_index(3)


def labeled_factor(kind, position, scale=1, size=30):
    colors = {"cold": TEAL, "shelter": GREEN, "predators": RED, "harvest": YELLOW}
    art = factor_icon(kind, position, scale)
    label = T(kind, size, colors[kind]).next_to(art, DOWN, buff=0.18).set_z_index(4)
    return VGroup(art, label)


class S00Hook(SpokenScene):
    def construct(self):
        water = area([(-6.55, 1.50), (6.55, 1.50), (6.55, -2.30), (-6.55, -2.30)], WATER)
        shore = Line(point(-6.55, 1.50), point(6.55, 1.50), color=GREY, stroke_width=4)
        bed = area([(-6.55, -1.72), (-4.44, -1.91), (-2.28, -1.80), (-0.35, -1.91),
                    (1.51, -1.75), (3.84, -1.82), (6.55, -1.58), (6.55, -3.35),
                    (-6.55, -3.35)], MUD, SHORE, 2.5)
        wave_marks = VGroup(*(ArcBetweenPoints(point(x, y), point(x + 0.84, y), angle=-0.27,
                                               color=SHORE, stroke_width=2.5)
                              for y, xs in [(1.05, (-5.4, -1.5, 1.9, 4.6)),
                                            (-0.09, (-6.0, -3.2, 0.1, 3.7, 5.5)),
                                            (-1.17, (-4.9, -1.9, 2.0, 4.7))]
                              for x in xs))
        profile = VGroup(water, shore, bed, wave_marks)
        buried = VGroup(*(Dot(point(x, y), radius=0.135, color=BLUE)
                          for x, y in [(-5.15, -2.18), (-3.70, -2.15), (-2.55, -2.04),
                                       (-0.45, -2.16), (1.0, -2.06), (2.62, -2.02),
                                       (4.62, -1.92), (5.77, -1.86)]))
        boat = VGroup(
            area([(-1.04, 0.04), (1.10, 0.04), (0.78, -0.32), (-0.70, -0.32)], GREY),
            area([(-0.36, 0.04), (0.52, 0.04), (0.40, 0.57), (-0.20, 0.57)], GREY),
            area([(-0.12, 0.27), (0.38, 0.27), (0.31, 0.47), (-0.06, 0.47)], MUD),
        ).shift(point(-4.75, 1.81))
        dredge = area([(-0.43, -0.12), (0.38, -0.12), (0.24, 0.24), (-0.30, 0.24)],
                      MUD, GREY, 3).move_to(point(-5.75, -1.84))
        VGroup(profile, buried, boat, dredge).shift(DOWN * 0.35)
        tow = always_redraw(lambda: Line(boat.get_bottom() + LEFT * 0.33, dredge.get_top(),
                                         color=GREY, stroke_width=2.8))
        q = fit_text("How can the Bay’s crab estimate jump\nwhen the Bay has not grown?",
                     max_w=10.4, size=36, min_size=32, font=TITLE_FONT).move_to(point(0, 3.25))
        self.add(profile, buried)
        self.at("How can the")
        self.play(FadeIn(q), run_time=1.15)
        self.play(FadeIn(boat), FadeIn(dredge), FadeIn(tow), run_time=1.65)
        self.at("Watch a survey boat")
        self.play(boat.animate.shift(RIGHT * 4.72), dredge.animate.shift(RIGHT * 4.72),
                  run_time=3.40, rate_func=linear)
        self.at("Its dredge catches")
        caught = buried[3]
        catch_travel = RIGHT * 1.55
        self.play(boat.animate.shift(catch_travel), dredge.animate.shift(catch_travel),
                  MoveAlongPath(caught, Line(caught.get_center(), dredge.get_center() + catch_travel)),
                  rate_func=linear, run_time=2.82)
        self.at("Those catches become")
        outline = bay_water()
        self.play(FadeOut(profile), FadeOut(buried), FadeOut(boat), FadeOut(dredge),
                  FadeOut(tow), FadeOut(q), run_time=0.52)
        self.add(outline)
        rings = VGroup(*(Circle(radius=0.44, color=YELLOW, stroke_width=4,
                                 fill_color=YELLOW, fill_opacity=0.73).move_to(point(x, y))
                         for x, y in [(-1.75, 1.18), (-2.56, 0.05), (-0.30, 0.57),
                                      (1.33, -0.30), (-0.76, -1.25), (2.48, -1.90)]))
        self.play(LaggedStart(*(GrowFromCenter(ring) for ring in rings), lag_ratio=0.54), run_time=2.72)
        self.at("A moving estimate")
        estimate = chip("Bay-wide estimate", YELLOW, size=36, pad=0.16).move_to(point(0, 3.30))
        self.play(Transform(rings, rings.copy().scale(0.15).move_to(estimate)), run_time=1.50)
        self.play(FadeOut(rings), run_time=0.38)
        self.play(FadeIn(estimate), run_time=0.87)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Populations Rise and Fall"
    TITLE = "Four Ways a Population Changes"

    def construct(self):
        outline = bay_water().set_opacity(0.23)
        title = T(self.TITLE, 54, font=TITLE_FONT)
        lesson = T(self.LESSON, 30, color=TEXT)
        rule = Line(LEFT * 1.1, RIGHT * 1.1, color=GOLD, stroke_width=4)
        type_group = VGroup(lesson, title, rule).arrange(DOWN, buff=0.34)
        self.add(outline)
        self.play(FadeIn(type_group, shift=UP * 0.09), run_time=0.70)
        self.wait(1.30)


class S02Estimates(SpokenScene):
    def construct(self):
        plot, bars, numbers, winters, double, double_label, title, benchmark = survey_bars()
        outline = bay_water().set_opacity(0.23)
        self.add(outline)
        self.at("The earlier estimate")
        self.play(FadeOut(outline), Create(plot), run_time=0.78)
        self.play(GrowFromEdge(bars[0], DOWN), FadeIn(winters[0]), run_time=1.58)
        self.play(FadeIn(numbers[0]), run_time=0.54)
        self.at("The next estimate")
        self.play(GrowFromEdge(bars[1], DOWN), FadeIn(winters[1]), run_time=2.14)
        self.play(FadeIn(numbers[1]), run_time=0.68)
        self.at("These are estimates")
        self.play(FadeIn(title, shift=UP * 0.09), bars.animate.set_fill("#7C8FA0"), run_time=1.55)
        self.at("The survey pattern")
        self.play(GrowFromEdge(benchmark, DOWN), run_time=1.63)
        self.play(Create(double), FadeIn(double_label), run_time=1.41)
        self.at("So read height")
        self.play(FadeOut(benchmark), bars[0].animate.set_fill(ESTIMATE),
                  bars[1].animate.set_fill(TALL_BAR), run_time=2.49)
        self.finish()


class S03Population(SpokenScene):
    def construct(self):
        plot, bars, numbers, winters, double, double_label, title, benchmark = survey_bars()
        bars[1].set_fill(TALL_BAR)
        self.add(plot, bars, numbers, winters, double, double_label, title)
        water = bay_water()
        dots = crab_marks(INITIAL[:-1])
        heading = headline("Blue crab population")
        definition = caption("Same species, same place", size=34, y=-3.25)
        self.at("To explain the change")
        self.play(FadeOut(VGroup(plot, numbers, winters, double, double_label, title)), run_time=0.72)
        self.play(FadeOut(bars[0]), bars[1].animate.set_x(0), run_time=0.73)
        self.play(ReplacementTransform(bars[1], water[0]), run_time=1.27)
        self.play(FadeIn(water[1]), FadeIn(heading), run_time=1.07)
        self.at("A population is")
        self.play(LaggedStart(*(FadeIn(dot, scale=0.4) for dot in dots.values()), lag_ratio=0.13),
                  run_time=3.25)
        self.play(FadeIn(definition), run_time=1.08)
        self.at("Put the bay's crabs")
        self.play(water[0].animate.set_fill("#42738C"), water[1].animate.set_fill("#254E66"),
                  run_time=1.89)
        self.at("Now track what enters")
        arrival = crab_mark(11)
        arriving_at = arrival.get_center().copy()
        arrival.set_x(-5.60)
        departure = Dot(point(2.36, 0.84), radius=0.135, color=BLUE).set_z_index(2)
        self.play(FadeIn(arrival), FadeIn(departure), run_time=0.47)
        self.play(arrival.animate.move_to(arriving_at), departure.animate.set_x(5.65),
                  water[1].animate.set_fill(DEEP_WATER),
                  water[0].animate.set_stroke(TEXT, width=6), run_time=2.24, rate_func=linear)
        self.at("The boundary matters")
        self.play(FadeOut(departure), water[0].animate.set_fill(WATER).set_stroke(GREY, width=3.3),
                  run_time=1.88)
        self.play(FadeOut(heading), FadeOut(definition), run_time=0.96)
        self.finish()


class S04AdditionsLosses(SpokenScene):
    def construct(self):
        water = bay_water()
        dots = crab_marks(INITIAL)
        self.add(water, *dots.values())
        incoming = VGroup(flow_arrow("add", 0.30, y=0.44), flow_arrow("add", 0.30, y=-0.94))
        outgoing = VGroup(flow_arrow("loss", 0.30, y=0.44), flow_arrow("loss", 0.30, y=-0.94))
        births, arrivals = (flow_label(word, "add", y) for word, y in
                            [("births", 0.99), ("arrivals", -0.39)])
        deaths, departures = (flow_label(word, "loss", y) for word, y in
                              [("deaths", 0.99), ("departures", -0.39)])
        self.at("Births add")
        self.play(GrowFromEdge(incoming[0], LEFT), run_time=0.63)
        dots.update(crab_marks((12, 13)))
        self.play(LaggedStart(FadeIn(dots[12], scale=0.15), FadeIn(dots[13], scale=0.15),
                              lag_ratio=0.55), FadeIn(births), run_time=1.95)
        self.at("Arrivals add")
        self.play(GrowFromEdge(incoming[1], LEFT), run_time=0.51)
        dots.update(crab_marks((14, 15)))
        dest = [dots[i].get_center().copy() for i in (14, 15)]
        dots[14].move_to(point(-5.85, -0.94))
        dots[15].move_to(point(-6.33, -0.94))
        self.play(FadeIn(dots[14]), FadeIn(dots[15]), run_time=0.34)
        self.play(dots[14].animate.move_to(dest[0]), dots[15].animate.move_to(dest[1]),
                  FadeIn(arrivals), run_time=1.84, rate_func=linear)
        self.at("Deaths remove")
        self.play(GrowFromEdge(outgoing[0], LEFT),
                  LaggedStart(*(FadeOut(dots.pop(i), scale=0.12) for i in (1, 6)), lag_ratio=0.48),
                  run_time=1.11)
        self.play(FadeIn(deaths), run_time=0.54)
        self.at("Departures remove")
        self.play(GrowFromEdge(outgoing[1], LEFT), run_time=0.51)
        leaving = VGroup(dots.pop(4), dots.pop(9))
        self.play(leaving[0].animate.move_to(point(5.24, -0.90)),
                  leaving[1].animate.move_to(point(5.74, -0.94)),
                  rate_func=linear, run_time=1.64)
        self.play(FadeIn(departures), FadeOut(leaving), run_time=0.89)
        add, loss = balance()
        add_label, loss_label = flow_label("additions", "add"), flow_label("losses", "loss")
        self.at("Call births and arrivals")
        self.play(FadeOut(births), FadeOut(arrivals), run_time=0.44)
        self.play(ReplacementTransform(incoming, add), run_time=1.10)
        self.play(FadeIn(add_label), run_time=0.65)
        self.at("Call deaths and departures")
        self.play(FadeOut(deaths), FadeOut(departures), run_time=0.44)
        self.play(ReplacementTransform(outgoing, loss), run_time=1.10)
        self.play(FadeIn(loss_label), run_time=0.70)
        self.at("Population change is")
        formula = caption("Population change = additions − losses", size=34, y=-3.18)
        self.play(FadeIn(formula, shift=UP * 0.08), run_time=1.08)
        trace_arrows(self, (add, loss), run_time=1.72)
        self.at("Additions and losses can")
        flow_fields = VGroup(flow_focus("add"), flow_focus("loss"))
        self.play(FadeOut(formula), FadeIn(flow_fields), run_time=0.64)
        more = [crab_mark(i) for i in (16, 17)]
        dest = [dot.get_center().copy() for dot in more]
        more[0].move_to(point(-5.48, 0.0))
        more[1].move_to(point(-6.05, 0.0))
        self.play(*(FadeIn(dot) for dot in more), run_time=0.40)
        self.play(*(dot.animate.move_to(p) for dot, p in zip(more, dest)),
                  dots[5].animate.move_to(point(5.68, 0)), run_time=2.67, rate_func=linear)
        self.play(FadeOut(dots[5]), FadeOut(flow_fields), FadeIn(model_tag()), run_time=0.70)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        world = prediction_world(loss_width=0.46)
        self.add(world)
        water, dots, arrows, _, _ = world
        loss = arrows[1]
        self.at("Imagine the loss arrows")
        self.play(Transform(loss, flow_arrow("loss", 1.05)), run_time=2.76)
        self.at("addition arrows stay")
        self.play(GrowFromEdge(flow_focus("add"), LEFT), run_time=2.02)
        self.at("What should happen")
        self.play(FadeIn(prediction_card(), shift=UP * 0.08), run_time=1.92)
        self.at("Follow the arrows")
        self.play(GrowFromEdge(flow_focus("loss"), LEFT), run_time=2.29)
        self.at("Watch the balance")
        self.play(water[0].animate.set_fill(DIM_WATER), water[1].animate.set_fill(DIM_CHANNEL),
                  dots.animate.set_opacity(0.38), rate_func=linear, run_time=3.30)
        self.finish()


class S06Pause(Scene):
    def construct(self):
        self.camera.background_color = ManimColor(BG)
        self.add(flow_focus("add"), flow_focus("loss"), prediction_world(dimmed=True), prediction_card())
        self.wait(4.5)


class S07Reveal(SpokenScene):
    def construct(self):
        water, dots, arrows, labels, tag = prediction_world()
        add, loss = arrows
        self.add(water, dots, arrows, labels, tag)
        self.at("The number falls")
        self.play(LaggedStart(*(FadeOut(dot, scale=0.16) for dot in dots[-5:]), lag_ratio=0.34),
                  run_time=2.45)
        direction = headline("Population falls", RED)
        self.play(FadeIn(direction), run_time=0.83)
        self.at("Reverse the balance")
        self.play(FadeOut(direction), Transform(add, flow_arrow("add", 1.05)),
                  Transform(loss, flow_arrow("loss", 0.46)), run_time=0.65)
        regained = VGroup(*crab_marks(AFTER_FLOWS[-5:]).values())
        direction = headline("Population rises", BLUE)
        self.at("and the number rises")
        self.play(LaggedStart(*(FadeIn(dot, scale=0.2) for dot in regained),
                              lag_ratio=0.22, run_time=0.95),
                  FadeIn(direction, run_time=0.72))
        self.at("Match the arrows")
        self.play(FadeOut(direction), Transform(add, flow_arrow("add", 0.46)),
                  Transform(loss, flow_arrow("loss", 0.46)), run_time=1.65)
        direction = headline("Population stays steady")
        self.play(FadeIn(direction), run_time=0.96)
        self.at("This gives the rule")
        first = T("Populations rise when additions exceed losses,", 32, TEXT).move_to(point(0, -3.00))
        second = T("and fall when losses exceed additions.", 32, TEXT).move_to(point(0, -3.49))
        add_focus, loss_focus = flow_focus("add"), flow_focus("loss")
        self.play(FadeOut(direction), FadeOut(tag), run_time=0.48)
        self.at("Populations rise when")
        self.play(FadeIn(first, shift=UP * 0.07), FadeIn(add_focus), run_time=0.88)
        trace_arrows(self, (add,), run_time=1.24)
        self.at("and fall when")
        self.play(FadeIn(second, shift=UP * 0.07), FadeOut(add_focus), FadeIn(loss_focus), run_time=0.82)
        trace_arrows(self, (loss,), run_time=1.35)
        self.at("The dots show direction")
        self.play(FadeOut(first), FadeOut(second), FadeOut(loss_focus), run_time=0.58)
        self.play(FadeIn(tag), run_time=1.12)
        self.finish()


class S08LimitingFactor(SpokenScene):
    def construct(self):
        water, dots, arrows, labels, tag = prediction_world(loss_width=0.46)
        add, loss = arrows
        addition_label, loss_label = labels
        self.add(water, dots, arrows, labels, tag)
        heading = headline("Limiting factor")
        self.at("A limiting factor")
        self.play(FadeIn(heading), run_time=0.70)
        trace_arrows(self, (add, loss), run_time=2.50)

        self.at("A very cold winter")
        cold = labeled_factor("cold", point(0.2, 1.22), 0.97)
        deaths = flow_label("deaths", "loss")
        self.play(FadeOut(dots), FadeIn(cold[0], shift=DOWN * 0.25),
                  swap(loss_label, deaths), run_time=0.92)
        self.play(FadeIn(cold[1]), water[1].animate.set_fill("#1A3E48"),
                  Transform(loss, flow_arrow("loss", 0.98)), run_time=1.66)

        self.at("Better shelter")
        grass = labeled_factor("shelter", point(0.5, 1.02), 1.24)
        young = VGroup(*(Dot(point(x, y), radius=0.095, color=BLUE).set_z_index(2)
                         for x, y in [(-0.46, -0.47), (0.13, -0.56), (0.74, -0.53), (1.23, -0.42)]))
        self.play(FadeOut(cold), water[1].animate.set_fill(DEEP_WATER),
                  Transform(loss, flow_arrow("loss", 0.46)), run_time=0.58)
        self.play(GrowFromEdge(grass[0], DOWN), FadeIn(young, lag_ratio=0.20), run_time=1.25)
        self.play(FadeIn(grass[1]), Transform(loss, flow_arrow("loss", 0.27)), run_time=1.13)

        self.at("Heavy harvest")
        pot = labeled_factor("harvest", point(1.2, 1.09), 1.0)
        self.play(FadeOut(grass), FadeOut(young), Transform(loss, flow_arrow("loss", 0.46)),
                  swap(deaths, loss_label), run_time=0.83)
        self.play(FadeIn(pot[0], shift=DOWN * 0.24), run_time=0.70)
        self.play(FadeIn(pot[1]), run_time=0.47)
        harvested = VGroup(*(Dot(point(x, 1.13), radius=0.10, color=BLUE).set_z_index(4)
                             for x in (1.0, 1.40)))
        self.play(FadeIn(harvested), run_time=0.33)
        self.play(harvested.animate.move_to(point(5.14, 0)),
                  Transform(loss, flow_arrow("loss", 0.98)), run_time=1.53)

        self.at("Each factor matters")
        self.play(FadeOut(pot), FadeOut(harvested), run_time=0.51)
        examples = VGroup(*(factor_icon(kind, point(x, 0.24), 0.76) for kind, x in
                            [("cold", -1.66), ("shelter", -0.10), ("harvest", 1.67)]))
        self.play(LaggedStart(*(FadeIn(icon) for icon in examples), lag_ratio=0.34), run_time=1.73)
        self.at("Different factors can")
        trace_arrows(self, (loss,), run_time=1.39)
        self.play(FadeOut(examples), FadeOut(heading), Transform(loss, flow_arrow("loss", 0.46)),
                  FadeIn(dots), run_time=0.92)
        self.finish()


class S09Scope(SpokenScene):
    def construct(self):
        water, dots, arrows, labels, tag = prediction_world(loss_width=0.46)
        model = VGroup(water, dots, arrows)
        add, loss = arrows
        self.add(model, labels, tag)
        self.at("The balance tells")
        self.play(FadeOut(labels), model.animate.scale(0.82, about_point=ORIGIN), run_time=1.56)
        trace_arrows(self, (add, loss), run_time=2.51)
        self.at("It cannot identify")
        unknown = headline("What caused the change?")
        self.play(FadeIn(unknown, shift=UP * 0.10), run_time=1.68)
        self.at("Scientists need measurements")
        self.play(FadeOut(unknown), run_time=0.43)
        factors = VGroup(*(labeled_factor(kind, point(x, y), 0.82) for kind, x, y in [
            ("cold", -5.45, 1.85), ("shelter", -5.45, -1.32),
            ("predators", 5.45, 1.85), ("harvest", 5.45, -1.32),
        ]))
        self.play(LaggedStart(*(AnimationGroup(Create(icon[0]), FadeIn(icon[1]), lag_ratio=0.42)
                                for icon in factors), lag_ratio=0.67), run_time=4.25)
        measure = headline("Measure each factor")
        self.play(FadeIn(measure), run_time=0.87)
        self.at("The survey gives")
        pattern = caption("Survey estimates → pattern", size=34, y=-3.17)
        self.play(FadeIn(pattern, shift=UP * 0.09), run_time=1.45)
        self.at("Evidence about the arrows")
        bracket = VGroup(
            Line(point(-4.92, 2.88), point(4.92, 2.88), color=GREY, stroke_width=2.8),
            Line(point(-4.92, 2.88), point(-4.92, 2.71), color=GREY, stroke_width=2.8),
            Line(point(4.92, 2.88), point(4.92, 2.71), color=GREY, stroke_width=2.8),
        )
        link = Arrow(point(3.95, 2.88), point(3.95, 0.18), buff=0, tip_length=0.19,
                     color=GREY, stroke_width=2.5)
        measurement_fields = VGroup(*(RoundedRectangle(
            width=2.38, height=1.88, corner_radius=0.14, stroke_width=0,
            fill_color="#424957", fill_opacity=1,
        ).move_to(factor.get_center()) for factor in factors))
        self.play(FadeIn(measurement_fields), Create(bracket), run_time=1.22)
        self.play(GrowArrow(link), run_time=1.28)
        self.at("That extra evidence")
        evidence = caption("Factor measurements → test causes", size=34, y=-3.17)
        self.play(swap(pattern, evidence, run_time=1.15),
                  water[1].animate.set_fill("#316779"), run_time=1.15)
        self.play(loss.animate.set_fill("#FF9B91"), run_time=1.29)
        self.finish()


class S10Return(SpokenScene):
    def construct(self):
        plot, bars, numbers, winters, double, double_label, title, benchmark = survey_bars()
        water = bay_water(0.82)
        water[1].set_fill("#316779")
        self.add(water)
        self.at("Return to the winter bars")
        tall = bars[1].copy().set_x(0)
        self.play(FadeOut(water[1]), ReplacementTransform(water[0], tall),
                  Create(plot), run_time=0.78)
        self.play(ReplacementTransform(tall, bars[1]), GrowFromEdge(bars[0], DOWN), run_time=0.82)
        self.play(FadeIn(numbers), FadeIn(winters), FadeIn(title), run_time=0.83)
        self.at("If the estimates are")
        self.play(GrowFromEdge(benchmark, DOWN), Create(double), run_time=1.37)
        self.play(FadeIn(double_label), run_time=0.68)
        self.at("their jump means")
        mini = VGroup(flow_arrow("add", 0.88, 0.56).move_to(point(-0.82, -3.19)),
                      flow_arrow("loss", 0.40, 0.56).move_to(point(0.83, -3.19)))
        self.play(GrowFromEdge(mini[0], LEFT), GrowFromEdge(mini[1], LEFT), run_time=1.55)
        trace_arrows(self, mini, run_time=1.47)
        self.at("The bars alone")
        clues = VGroup(*(factor_icon(kind, point(-0.56, y), 0.46) for kind, y in [
            ("cold", 2.30), ("shelter", 1.64), ("predators", 0.98), ("harvest", 0.32),
        ]))
        question = T("?", 55, YELLOW, weight=BOLD).move_to(point(0.62, 1.32))
        self.play(FadeOut(double), FadeOut(double_label), FadeOut(benchmark), run_time=0.49)
        self.play(LaggedStart(*(FadeIn(icon) for icon in clues), lag_ratio=0.32), run_time=1.30)
        self.play(FadeIn(question), run_time=0.71)
        self.at("Keep the bay window")
        reminder = bay_water(0.30).move_to(point(0, -0.68))
        self.play(FadeOut(question), FadeOut(clues), run_time=0.51)
        self.play(FadeIn(reminder, scale=0.70), run_time=1.38)
        self.at("Every explanation")
        prompt = T("Which flow changed?", 38, TEXT, weight=BOLD).move_to(title)
        self.play(swap(title, prompt, run_time=0.92))
        trace_arrows(self, mini, run_time=1.86)
        self.at("and what evidence")
        self.play(swap(prompt, T("What evidence supports it?", 38, TEXT, weight=BOLD).move_to(title),
                       run_time=1.12))
        self.play(Indicate(mini, color=YELLOW, scale_factor=1.0), run_time=1.14)
        self.finish()


class S11End(EndCard):
    LINE = "Populations rise when additions exceed losses, and fall when losses exceed additions."
