"""Chapter 2: adaptation, reward and focused attention.

Colour map: GREY membranes and controls; GOLD messengers and baseline; BLUE
inhibition; ORANGE alerting and dopamine; TEAL drug tokens and answer reveal;
RED harm; PURPLE adaptation; GREEN attention.
"""

from bp_parts import *
from bp_style import EndCard

ORANGE = "#FF9F43"
PURPLE = "#A888E0"
LESSON_TITLE = "Altered States and Psychoactive Drugs"
FILM_TITLE = "Adaptation, Reward and Focused Attention"
QUESTION = "Withdrawal over. Treatment finished?"


def point(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, color=TEXT, size=32):
    return T(text, size, color).move_to(point(x, y))


def panel(x, y, width, height, color=GREY, opacity=0.30):
    return RoundedRectangle(
        corner_radius=0.24, width=width, height=height,
        stroke_color=color, stroke_width=2.4, fill_color=color, fill_opacity=opacity,
    ).move_to(point(x, y))


def membrane(y):
    return panel(-3.65, y, 4.8, 1.35, GREY, 0.39)


def synapse():
    """The same two membranes, cleft and receptor in every wide view."""
    upper = membrane(1.88)
    lower = membrane(-1.88)
    receptor = RoundedRectangle(
        width=1.42, height=0.77, corner_radius=0.16,
        stroke_color=BLUE, stroke_width=4, fill_color=BG, fill_opacity=1,
    ).move_to(point(-3.65, -1.22))
    transmitters = VGroup(*[
        Dot(point(x, y), radius=0.13, color=GOLD)
        for x, y in [(-5.4, 0.54), (-4.87, -0.27), (-4.29, 0.79), (-3.1, 0.47), (-2.5, -0.33), (-1.89, 0.38)]
    ])
    return VGroup(upper, lower, receptor, transmitters)


def token(x=-3.65, y=-0.82):
    return RoundedRectangle(
        width=0.55, height=0.32, corner_radius=0.13,
        stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.82,
    ).move_to(point(x, y))


def day_ring():
    center = point(-5.5, -1.88)
    ticks = VGroup(*[
        Line(
            center + 0.37 * np.array([np.cos(a), np.sin(a), 0]),
            center + 0.49 * np.array([np.cos(a), np.sin(a), 0]),
            color=GOLD, stroke_width=3,
        )
        for a in np.linspace(0, -TAU, 12, endpoint=False)
    ])
    return VGroup(Circle(0.53, color=GREY, stroke_width=2).move_to(center), ticks)


def gauge():
    """A chapter-one style baseline bar with a distinct signal marker."""
    box = panel(1.1, -0.02, 0.71, 4.85, GOLD, 0.19)
    fill = Rectangle(
        width=0.48, height=2.23, stroke_width=0, fill_color=GOLD, fill_opacity=0.82,
    ).move_to(point(1.1, -1.18))
    marker = Line(point(0.65, -0.06), point(1.55, -0.06), color=TEXT, stroke_width=4)
    return VGroup(box, fill, marker)


def pain_wave(amplitude=0.81, x=4.59, y=-0.47, width=2.95):
    phase = np.linspace(0, TAU * 2, 100)
    points = np.column_stack((x + width * (phase / (2 * TAU) - 0.5),
                              y + amplitude * np.sin(phase), np.zeros_like(phase)))
    points = np.vstack((points, points[0]))
    return VMobject(stroke_color=RED, stroke_width=6, fill_color=RED, fill_opacity=0.85).set_points_as_corners(points)


def beam(x=4.04, y=0.03, width=4.2, spread=4.55):
    return Polygon(
        point(x - width / 2, y + 0.31), point(x + width / 2, y + spread / 2),
        point(x + width / 2, y - spread / 2), point(x - width / 2, y - 0.31),
        stroke_color=GREEN, stroke_width=2, fill_color=GREEN, fill_opacity=0.34,
    )


def adaptation_arrow(start=point(-2.25, -0.1), end=point(-3.1, -0.1)):
    return Arrow(start, end, color=PURPLE, stroke_width=10, buff=0,
                 max_tip_length_to_length_ratio=0.3, max_stroke_width_to_length_ratio=13)


def timeline():
    plot = Plot(box=(0.15, 6.15, -2.12, 2.25), xr=(0, 1), yr=(-0.25, 1.05))
    # Normalize the lesson's schematic landmarks to the initial shift. No
    # elapsed time, signal strength or adaptation rate is measured here.
    days = [0, 0.14, 0.32, 0.53, 0.75, 1]
    shifts = [0, 1, 0.75, 0.49, 0.31, 0.24]

    def signal(t):
        return np.interp(t, days, shifts)

    return plot, signal, plot.hline(0, "baseline", TEXT, size=28)


def signal_area(plot, signal, end):
    times = np.linspace(0, max(end, 0.001), 50)
    points = [plot.pt(t, signal(t)) for t in times]
    return Polygon(*points, plot.pt(end, 0), fill_color=ORANGE, fill_opacity=0.52, stroke_width=0)


def cup(x, y, scale=1):
    body = Polygon(
        point(-0.58, 0.45), point(0.56, 0.45), point(0.42, -0.5), point(-0.42, -0.5),
        color=GOLD, stroke_width=4, fill_color=GOLD, fill_opacity=0.45,
    )
    handle = ArcBetweenPoints(point(0.54, 0.32), point(0.45, -0.22),
                              angle=-2.45, color=GOLD, stroke_width=4)
    return VGroup(body, handle).scale(scale).move_to(point(x, y))


def balance(position):
    """The off-centre marker can return along the same balance track."""
    field = panel(3.35, 0.22, 5.6, 4.8, GREY, 0.25)
    rail = RoundedRectangle(
        width=4.37, height=1.04, corner_radius=0.24,
        stroke_color=GREY, stroke_width=3, fill_color=GREY, fill_opacity=0.42,
    ).move_to(point(3.35, 0.27))
    zero = Dot(point(3.35, 0.27), radius=0.20, color=WHITE)
    marker = Circle(0.30, color=PURPLE, stroke_width=7).move_to(point(position, 0.27))
    return VGroup(field, rail, zero, marker, label("balance", 3.35, 1.5))


def imbalance(screen):
    """Fill the difference between the current signaling marker and balance."""
    def fill():
        x = screen[3].get_x()
        return Rectangle(
            width=max(0.001, 3.35 - x), height=0.83, stroke_width=0,
            fill_color=PURPLE, fill_opacity=0.76,
        ).move_to(point((x + 3.35) / 2, 0.27))

    return always_redraw(fill).set_z_index(1)


def brain():
    """A deep node inside a simplified cross-section, using the same scale at reveal."""
    outline = VMobject(stroke_color=GREY, stroke_width=4, fill_color=GREY, fill_opacity=0.37)
    outline.set_points_smoothly([
        point(x, y) for x, y in [
            (-5.79, -0.52), (-6.0, 0.83), (-5.2, 1.91), (-4.12, 2.40),
            (-2.95, 2.37), (-1.88, 1.9), (-1.14, 1.12), (-1.09, 0.20),
            (-1.75, -0.63), (-2.51, -0.82), (-2.86, -1.76), (-3.47, -1.72),
            (-3.56, -1.16), (-4.7, -1.07), (-5.79, -0.52),
        ]
    ])
    return outline


def reward_node():
    return VGroup(
        Circle(0.63, color=ORANGE, stroke_width=4, fill_color=ORANGE, fill_opacity=0.33).move_to(point(-3.46, 0.58)),
        Dot(point(-3.46, 0.58), radius=0.16, color=ORANGE),
    )


def loop(x, y, radius=0.7, color=ORANGE):
    center = point(x, y)
    return VGroup(*[
        Arc(
            radius=radius, start_angle=a, angle=-2.68,
            arc_center=center, color=color, stroke_width=7,
        ).add_tip(tip_length=0.23)
        for a in (PI / 2, -PI / 2)
    ])


def prediction():
    backdrop = balance(3.35)
    card = question_card(QUESTION, y=3.10, size=37)
    choices = VGroup()
    for x, text in ((-4.25, "yes"), (-2.65, "no")):
        tile = panel(x, 0.65, 1.45, 1.85, GREY, 0.82)
        marker = Circle(0.24, color=TEXT, stroke_width=3).move_to(point(x, 0.96))
        choices.add(VGroup(tile, marker, label(text, x, 0.24)))
    return backdrop, card, choices


def study_panel(left, right, colors=(GREEN, GREY)):
    frame = TwoPanel(left, right, colors=colors, top=2.15, bottom=-2.48, width=12.15, size=33)
    for side, color in zip(("left", "right"), colors):
        getattr(frame, f"{side}_frame").set_fill(color, opacity=0.32)
    return frame


def wide_study(color=GREEN):
    return panel(0, -0.05, 11.65, 5.38, color, 0.30)


def eye():
    edges = VGroup(*[
        ArcBetweenPoints(point(-5.75, 0.14), point(-3.05, 0.14),
                         angle=a, color=GREEN, stroke_width=7)
        for a in (1.40, -1.40)
    ])
    iris = Circle(0.44, color=GREEN, stroke_width=5, fill_color=GREEN, fill_opacity=0.65)
    iris.move_to(point(-4.42, 0.14))
    return VGroup(edges, iris)


def spotlight(spread, x=1.45):
    return beam(x=x, y=0.14, width=7.1, spread=spread)


def scenery():
    sun = Dot(point(3.67, 1.06), radius=0.37, color=GOLD)
    back = Polygon(point(0.7, -0.99), point(2.22, 1.01), point(3.77, -0.99),
                   color=GREEN, stroke_width=3, fill_color=GREEN, fill_opacity=0.62)
    front = Polygon(point(2.41, -0.99), point(4.0, 0.54), point(5.45, -0.99),
                    color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.65)
    return VGroup(sun, back, front).scale(0.60).move_to(point(3.10, 0.35))


def dental_chair():
    seat = Line(point(0.53, -1.48), point(3.4, -1.48), color=GREY, stroke_width=16)
    back = Line(point(3.31, -1.39), point(4.84, -0.45), color=GREY, stroke_width=16)
    base = Line(point(2.11, -1.55), point(2.11, -2.27), color=GREY, stroke_width=13)
    foot = Line(point(1.44, -2.31), point(2.78, -2.31), color=GREY, stroke_width=9)
    return VGroup(seat, back, base, foot)


def clock_face(x, angle=0, color=GREEN):
    center = point(x, -0.38)
    rim = Circle(0.96, color=color, stroke_width=4).move_to(center)
    minute = Line(center, center + 0.74 * (UP * np.cos(angle) + RIGHT * np.sin(angle)),
                  color=TEXT, stroke_width=5)
    hour = Line(center, center + 0.44 * LEFT, color=color, stroke_width=5)
    return VGroup(rim, hour, minute)


def clock_sweep(clock, angle, color):
    """Highlight the same interval on each clock as its minute hand moves."""
    center = clock[0].get_center()
    sweep = always_redraw(lambda: Sector(
        radius=0.92, start_angle=PI / 2 - angle.get_value(),
        angle=max(0.001, angle.get_value()), color=color, stroke_width=0, fill_opacity=0.89,
    ).move_arc_center_to(center).set_z_index(1))

    def turn(hand):
        end = center + 0.74 * (UP * np.cos(angle.get_value()) + RIGHT * np.sin(angle.get_value()))
        hand.put_start_and_end_on(center, end)

    clock[1:].set_z_index(2)
    clock[2].add_updater(turn)
    return sweep


def rating_bars(x, width, y, fraction, color):
    track = RoundedRectangle(
        width=width, height=0.27, corner_radius=0.12, fill_color=GREY,
        fill_opacity=0.40, stroke_width=0,
    ).move_to(point(x, y))
    fill = RoundedRectangle(
        width=width * fraction, height=0.27, corner_radius=0.12,
        fill_color=color, fill_opacity=0.95, stroke_width=0,
    ).move_to(point(x - width * (1 - fraction) / 2, y))
    return VGroup(track, fill)


class S00LinkAndQuestion(SpokenScene):
    def construct(self):
        syn, base, drug = synapse(), gauge(), token()
        self.add(syn, base, scope_tag(size=28))
        self.at("one dose")
        drug.set_y(0.73)
        self.play(FadeIn(drug), run_time=0.35)
        self.play(drug.animate.set_y(-0.82), base[2].animate.shift(UP * 1.47),
                  syn[1].animate.set_fill(BLUE, 0.53), run_time=1.36, rate_func=linear)

        self.at("what if doses")
        ring = day_ring()
        left_question = label("?", -1.88, -1.84, GOLD, 63).set_z_index(3)
        self.play(Create(ring[0]), FadeIn(left_question), run_time=0.35)
        self.play(
            LaggedStart(*[Create(tick) for tick in ring[1]], lag_ratio=0.16),
            Succession(*[
                AnimationGroup(
                    ApplyMethod(drug.set_y, y),
                    syn[1].animate.set_fill(color, opacity),
                )
                for y, color, opacity in [(0.73, GREY, 0.38), (-0.82, BLUE, 0.53)] * 2
            ]),
            run_time=1.8,
        )

        self.at("how can focused")
        rays, wave = beam(), pain_wave()
        self.play(FadeOut(left_question), Create(rays), Create(wave), run_time=0.93)
        self.at("ease pain")
        self.play(Transform(wave, pain_wave(0.22)), Transform(rays, beam(spread=3.95)), run_time=0.76)
        self.at("with no drug")
        right_question = label("?", 4.92, 0.94, GREEN, 63)
        self.play(FadeIn(right_question), run_time=0.52)

        self.at("both reveal")
        self.play(FadeOut(right_question), base[2].animate.shift(DOWN * 1.05),
                  syn[1].animate.set_fill(GREY, 0.39), run_time=1.75)
        self.at("conscious experience")
        self.play(rays.animate.set_fill(GREEN, 0.53), run_time=1.1)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = FILM_TITLE

    def construct(self):
        base = gauge()
        base[2].shift(UP * 0.42)
        world = VGroup(synapse(), base, beam(spread=3.95), pain_wave(0.22), token(), day_ring())
        world.set_opacity(0.23)
        cover = RoundedRectangle(
            width=12.4, height=2.35, corner_radius=0.29,
            stroke_width=0, fill_color=BG, fill_opacity=0.96,
        )
        title = fit_text(self.TITLE, max_w=11.5, size=51, min_size=37, font=TITLE_FONT)
        lesson = label(self.LESSON, 0, 0.7, GREY, 28)
        title.move_to(point(0, -0.02))
        rule = Line(point(-1.15, -0.67), point(1.15, -0.67), color=GOLD, stroke_width=4)
        self.add(world, cover, lesson, title)
        self.play(GrowFromCenter(rule), run_time=0.6)
        self.wait(1.4)


class S02Tolerance(SpokenScene):
    def construct(self):
        syn, drug, base = synapse(), token(), gauge()
        base[2].shift(UP * 0.42)
        plot, signal, baseline = timeline()
        baseline[1].shift(DOWN * 0.66)
        background = panel(3.25, 0.17, 6.26, 5.65, GREY, 0.30)
        progress = ValueTracker(0)
        curve = plot.live_curve(signal, progress, color=ORANGE, width=8)
        self.add(syn, drug, base, scope_tag(size=28))

        self.at("with repeated use")
        self.play(FadeOut(base), FadeIn(background), Create(plot.axes), run_time=0.65)
        self.play(Create(baseline[0]), run_time=0.34)
        area = always_redraw(lambda: signal_area(plot, signal, progress.get_value()))
        self.add(area, curve)
        self.at("over days")
        self.play(
            progress.animate.set_value(0.14),
            Succession(ApplyMethod(drug.set_y, 0.72), ApplyMethod(drug.set_y, -0.82)),
            run_time=1.25,
        )

        self.at("brain adjusts")
        arrow = adaptation_arrow(plot.pt(0.39, 0.83), plot.pt(0.46, 0.48))
        self.play(GrowArrow(arrow), progress.animate.set_value(0.36), run_time=0.83)
        self.play(
            FadeIn(label("brain adaptation", 3.46, 1.82, PURPLE)),
            FadeIn(baseline[1]), FadeIn(label("synaptic balance", 2.46, 2.57)),
            progress.animate.set_value(0.57), run_time=1.36,
        )

        self.at("tolerance means")
        self.play(progress.animate.set_value(0.82), FadeIn(label("tolerance", 3.15, -1.77, ORANGE, 36)),
                  run_time=1.41)
        self.at("has less effect")
        self.play(progress.animate.set_value(1), run_time=1.55, rate_func=linear)

        self.at("daily coffee")
        one = cup(-3.65, -2.95, scale=0.58)
        two = VGroup(cup(-4.27, -2.95, scale=0.58), cup(-3.03, -2.95, scale=0.58))
        self.play(FadeIn(one), FadeIn(label("possible example", -3.65, -3.50, GOLD, 29)), run_time=0.80)
        equal_shift = signal(1)
        boost = DashedLine(plot.pt(0.03, equal_shift), plot.pt(1, equal_shift),
                           color=GOLD, stroke_width=3, dash_length=0.14)
        response = Dot(plot.pt(0.14 * equal_shift, equal_shift), radius=0.11, color=GOLD)
        self.play(GrowFromCenter(response), run_time=0.58)
        self.at("may eventually need")
        self.play(Transform(one, two[0]), FadeIn(two[1]), run_time=0.78)
        self.at("for one cup's boost")
        self.play(Create(boost), response.animate.move_to(plot.pt(1, equal_shift)), run_time=1.0)
        self.finish()


class S03WithdrawalDependence(SpokenScene):
    def construct(self):
        syn, drug, screen = synapse(), token(), balance(3.35)
        arrow = adaptation_arrow()
        screen[2:4].set_z_index(2)
        self.add(syn, drug, screen, imbalance(screen), arrow, scope_tag(size=28))
        self.at("regular use stops")
        self.play(FadeOut(drug, shift=UP * 1.15), syn[1].animate.set_fill(PURPLE, 0.59), run_time=1.0)
        self.at("lingering adjustments")
        self.play(screen[3].animate.set_x(1.6),
                  Transform(arrow, adaptation_arrow(point(-1.82, -0.10), point(-3.21, -0.10))),
                  run_time=2.3, rate_func=linear)
        self.at("resulting symptoms")
        withdrawal = boxed_label("withdrawal", PURPLE, size=39, box=(4.74, 1.10),
                                 fill_opacity=0.68).move_to(point(3.35, -1.01))
        withdrawal.label.set_color(TEXT)
        self.play(FadeIn(withdrawal), screen[3].animate.set_x(1.94), run_time=1.5, rate_func=linear)
        self.at("called withdrawal")
        self.play(screen[3].animate.set_x(2.34), syn[1].animate.set_fill(PURPLE, 0.48), run_time=1.6)

        self.at("physical dependence")
        dependence = boxed_label("physical dependence", PURPLE, size=30).move_to(point(3.35, -0.75))
        condition = boxed_label("substance use disorder", RED, size=30).move_to(point(3.35, -1.73))
        condition.label.set_color(TEXT)
        self.play(swap(withdrawal, dependence), run_time=0.74)
        self.at("body adjusting")
        self.play(
            screen[3].animate.set_x(2.72), syn[1].animate.set_fill(PURPLE, 0.34),
            Transform(arrow, adaptation_arrow(point(-2.06, -0.1), point(-3.13, -0.1))),
            run_time=1.85,
        )
        self.at("a substance use disorder")
        self.play(FadeIn(condition), run_time=0.75)
        self.at("drug use that")
        self.play(FadeIn(label("distress or disrupted daily life", 3.35, -2.88, TEXT, 30)), run_time=1.17)
        self.at("disrupts daily life")
        self.play(condition.box.animate.set_fill(RED, opacity=0.54), run_time=1.4)
        self.finish()


class S04RewardCircuit(SpokenScene):
    def construct(self):
        syn, outline, node = synapse(), brain(), reward_node()
        illness = boxed_label("addiction", RED, size=35).move_to(point(3.28, 0.87))
        repeat = loop(3.28, -0.80, 0.91, RED)
        tag = scope_tag(size=28)
        self.add(syn, tag)
        self.at("addiction is")
        self.play(Create(repeat), run_time=1.18)
        self.at("compulsive form")
        self.play(FadeIn(illness), run_time=0.61)
        self.at("continuing despite harm")
        self.play(Rotate(repeat, -PI / 2, about_point=point(3.28, -0.80)), run_time=1.57)

        self.at("the reward circuit")
        self.play(FadeOut(syn, scale=1.12), FadeIn(outline, scale=0.82),
                  FadeOut(illness), FadeOut(repeat), run_time=0.51)
        self.play(GrowFromCenter(node), run_time=0.42)
        circuit = label("reward circuit", -3.46, 1.76, ORANGE, 32)
        dopamine = label("dopamine", -3.46, -0.49, ORANGE, 32)
        self.at("uses dopamine")
        self.play(FadeIn(circuit), Flash(node[1], color=ORANGE, flash_radius=0.68), run_time=0.64)
        self.at("a messenger")
        messenger = Dot(point(-3.46, 0.58), radius=0.13, color=ORANGE)
        self.add(messenger)
        self.play(messenger.animate.move_to(point(-2.35, 0.20)), FadeIn(dopamine), run_time=1.17)
        self.at("like eating")
        everyday = Circle(1.09, color=GOLD, stroke_width=6, fill_color=GOLD, fill_opacity=0.63)
        everyday.move_to(point(3.28, -0.15))
        everyday_label = label("everyday reward", 3.28, 1.58, GOLD)
        self.play(GrowFromCenter(everyday), run_time=0.86)
        self.play(FadeIn(everyday_label), run_time=0.48)
        self.at("many addictive drugs")
        drug = token(-5.06, 0.54)
        self.play(FadeIn(drug), run_time=0.33)
        self.play(drug.animate.move_to(point(-3.46, 0.58)), FadeOut(messenger),
                  node[0].animate.set_fill(ORANGE, 0.95).scale(1.32),
                  outline.animate.set_fill(ORANGE, 0.33), run_time=1.78)

        field = panel(3.37, 0.37, 5.76, 5.40, GREY, 0.28)
        axis_y = -1.53
        unit = 0.312
        orange_x, gold_x = 4.55, 2.42
        bar_outline = Rectangle(width=0.83, height=10 * unit, color=ORANGE, stroke_width=3)
        bar_outline.move_to(point(orange_x, axis_y + 5 * unit))
        reference = Rectangle(width=0.83, height=unit, color=GOLD, stroke_width=0,
                              fill_color=GOLD, fill_opacity=1).move_to(point(gold_x, axis_y + unit / 2))
        equation = fit_text("drug surge ÷ everyday signal", max_w=5.12, size=30, min_size=28)
        equation.move_to(point(3.37, 2.48))
        values = ValueTracker(2)

        def surge_fill():
            height = unit * values.get_value()
            return Rectangle(width=0.67, height=height - 0.08, stroke_width=0, fill_color=ORANGE,
                             fill_opacity=0.91).move_to(point(orange_x, axis_y + height / 2))

        self.at("divide a drug surge")
        self.play(FadeIn(field), FadeOut(everyday), FadeOut(everyday_label), run_time=0.43)
        self.play(Create(bar_outline), FadeIn(equation), run_time=0.66)
        self.at("everyday reward signal")
        ref_label = label("1", gold_x, -1.86, GOLD)
        self.play(GrowFromEdge(reference, DOWN), FadeIn(ref_label), run_time=1.04)
        self.at("the ratio can")
        readout = counter("{:.0f}×", values, at=point(3.07, 0.64), size=38, color=ORANGE)
        fill = always_redraw(surge_fill)
        self.add(fill, readout)
        range_label = label("reported range", 3.37, -2.61, ORANGE, 31)
        self.play(FadeIn(range_label), run_time=0.66)
        self.at("to 10", lead=0)
        self.play(values.animate.set_value(10), run_time=0.52, rate_func=linear)
        self.wait(1.60)
        fill.clear_updaters()
        readout.clear_updaters()
        habit = loop(3.37, 0.30, 1.15)
        repeat_signal = Dot(point(3.37, 0.30), radius=0.24, color=ORANGE)
        self.play(
            FadeOut(field), FadeOut(equation), FadeOut(bar_outline), FadeOut(readout),
            FadeOut(range_label), FadeOut(reference), FadeOut(ref_label), ReplacementTransform(fill, repeat_signal),
            run_time=0.48,
        )
        self.play(Create(habit), run_time=0.48)
        self.at("repeated drug use")
        self.play(Rotate(habit, -PI, about_point=point(3.37, 0.30)),
                  node[0].animate.set_fill(ORANGE, 0.55).scale(1 / 1.32), run_time=1.67)
        self.finish()


class S05PredictTreatment(SpokenScene):
    def construct(self):
        silhouette = brain()
        screen, card, choices = prediction()
        screen[3].set_x(1.6)
        screen[2:4].set_z_index(2)
        shift = imbalance(screen)
        compensation = Circle(0.8, color=PURPLE, stroke_width=10, stroke_opacity=0.78)
        compensation.move_to(point(-3.45, 0.54))
        drug = token(-5.11, 0.62)
        self.add(silhouette, screen, shift, drug, scope_tag(size=28))
        self.at("the reward circuit adapts")
        self.play(Create(compensation), silhouette.animate.set_fill(PURPLE, 0.58), run_time=2.36)
        self.at("now suppose")
        self.play(FadeOut(drug, shift=LEFT * 0.70), screen[0].animate.set_fill(PURPLE, 0.35), run_time=1.55)
        self.at("the first wave")
        self.play(screen[3].animate.set_x(3.35), FadeOut(compensation),
                  screen[0].animate.set_fill(GREY, 0.25), silhouette.animate.set_fill(GREY, 0.37),
                  run_time=3.10, rate_func=linear)
        self.remove(shift)
        self.at("is waiting out")
        self.play(FadeIn(card.question), run_time=0.83)
        self.at("enough to treat")
        for choice in choices:
            choice[0].set_fill(GREY, 0.09)
        self.play(FadeIn(choices), run_time=1.18)
        self.at("remain", lead=-0.20)
        self.play(*[choice[0].animate.set_fill(GREY, 0.82) for choice in choices],
                  run_time=1.16, rate_func=linear)
        self.finish()


class S06PredictPause(NarratedScene):
    def construct(self):
        screen, card, choices = prediction()
        self.add(brain(), screen, card, choices, scope_tag(size=28))
        self.wait(self.narration_s)


class S07RevealAndBridge(SpokenScene):
    def construct(self):
        screen, card, choices = prediction()
        silhouette, node = brain(), reward_node()
        self.at("now")
        choices[0].set_opacity(0.17)
        choices[1][0].set_fill(TEAL, 0.43)
        choices[1][1].set_stroke(TEAL).set_fill(TEAL, 1)
        self.add(silhouette, screen, card, choices, scope_tag(size=28))
        self.wait(1.60)
        self.play(FadeOut(choices, shift=DOWN * 0.15), FadeOut(card), run_time=0.33)

        self.at("reward circuit changes")
        self.play(GrowFromCenter(node), run_time=0.81)
        circuit = label("reward circuit", -3.47, 1.58, ORANGE)
        self.play(FadeIn(circuit), run_time=0.55)
        self.at("compulsive behavior")
        habit = loop(3.35, -1.15, 0.81)
        self.play(Create(habit), run_time=1.08)
        self.at("can outlast")
        self.play(Rotate(habit, -PI, about_point=point(3.35, -1.15)),
                  screen[0].animate.set_fill(ORANGE, 0.33), run_time=1.62, rate_func=linear)
        self.at("treating addiction")
        treatment = caption("treat circuits and behavior", size=33, color=TEAL)
        links = VGroup(
            Arrow(point(-3.47, -0.22), point(-1.80, -2.70), color=TEAL, stroke_width=5, buff=0),
            Arrow(point(2.50, -1.71), point(0.89, -2.70), color=TEAL, stroke_width=5, buff=0),
        )
        self.play(LaggedStart(*[GrowArrow(link) for link in links], lag_ratio=0.22), run_time=1.38)
        self.play(FadeIn(treatment), run_time=0.55)

        self.at("here is the broader rule")
        syn, base = synapse(), gauge()
        self.play(FadeOut(VGroup(circuit, treatment, links, habit, screen)), FadeOut(silhouette, scale=0.9),
                  FadeOut(node), FadeIn(syn, scale=1.10), FadeIn(base), run_time=1.25)
        self.at("repeated drugs reshape")
        drug = token(-3.65, 0.66)
        arrow = adaptation_arrow()
        self.play(FadeIn(drug), run_time=0.26)
        self.play(drug.animate.set_y(-0.82), GrowArrow(arrow), base[2].animate.shift(UP * 0.42), run_time=1.34)
        self.at("while focused attention")
        focus = beam(spread=3.95)
        self.play(Create(focus), run_time=0.85)
        self.play(FadeIn(label("focused attention", 4.16, 2.24, GREEN, 33)), run_time=0.62)
        self.at("without drugs")
        wave = pain_wave(0.64)
        self.play(Create(wave), run_time=0.85)
        self.at("within measurable limits")
        self.play(Transform(wave, pain_wave(0.22)), focus.animate.set_fill(GREEN, 0.53), run_time=1.33)
        self.finish()


class S08HypnosisDefinition(SpokenScene):
    def construct(self):
        syn, base, focus = synapse(), gauge(), beam(spread=3.95)
        wave = pain_wave(0.22)
        carried_label = label("focused attention", 4.16, 2.24, GREEN, 33)
        drug, arrow = token(), adaptation_arrow()
        focus.set_fill(GREEN, 0.53)
        base[2].shift(UP * 0.42)
        self.add(syn, base, focus, wave, carried_label, drug, arrow, scope_tag(size=28))

        self.at("movies portray")
        self.play(FadeOut(VGroup(syn, base, wave, carried_label, drug, arrow)), run_time=0.37)
        self.play(Transform(focus, wide_study(GREY)), run_time=0.80)
        closed_eye = ArcBetweenPoints(point(-1.55, 0.45), point(1.55, 0.45), angle=1.05,
                                     color=GREY, stroke_width=11)
        lashes = VGroup(*[
            Line(point(x, -0.07 + 0.16 * x * x), point(x * 1.06, -0.51 + 0.16 * x * x),
                 color=GREY, stroke_width=6)
            for x in (-0.82, 0, 0.82)
        ])
        asleep = label("sleep trance", 0, -1.38, TEXT, 36)
        self.at("sleep -like trance")
        self.play(Create(closed_eye), FadeIn(lashes), run_time=0.90)
        self.play(FadeIn(asleep), run_time=0.46)
        self.at("someone else's control")
        strike = Line(point(-1.58, -0.57), point(1.58, 0.96), color=RED, stroke_width=8)
        self.play(Create(strike), run_time=1.35)

        self.at("in hypnosis")
        awake_eye, lit_area = eye(), spotlight(4.68)
        self.play(FadeOut(VGroup(closed_eye, lashes, asleep, strike)), run_time=0.38)
        self.play(Transform(focus, lit_area), FadeIn(awake_eye), run_time=0.66)
        awake = label("awake and voluntary", -3.77, -1.27, GREEN, 34)
        target = Circle(0.62, color=GREEN, stroke_width=5).move_to(point(3.68, 0.14))
        distractors = VGroup(*[Dot(point(x, y), radius=0.16, color=GREY) for x, y in
                               [(1.2, -0.71), (3.0, 1.12), (4.42, -1.28), (4.52, 1.59)]])
        self.at("stay awake")
        self.play(FadeIn(awake), FadeIn(distractors), GrowFromCenter(target), run_time=1.42)
        self.at("noticing less")
        self.play(Transform(focus, spotlight(2.48)), distractors.animate.set_opacity(0.14), run_time=1.98)
        self.at("respond readily")
        prompt = Ellipse(width=1.02, height=0.84, color=TEXT, fill_opacity=0.72)
        prompt.move_to(point(-1.50, 0.14))
        self.play(FadeIn(prompt), run_time=0.27)
        self.play(prompt.animate.move_to(point(3.68, 0.14)), run_time=1.26, rate_func=linear)
        self.at("called suggestions")
        suggestion = label("suggestions", 2.82, 1.64, GREEN, 32)
        self.play(FadeIn(suggestion), FadeOut(prompt), target.animate.set_fill(GREEN, 0.84),
                  focus.animate.set_fill(GREEN, 0.49), run_time=1.37)
        self.at("volunteers stay awake")
        chair = dental_chair()
        self.play(FadeOut(VGroup(suggestion, distractors, target, prompt)), Create(chair), run_time=1.44)
        self.at("voluntary control")
        self.play(Transform(focus, spotlight(2.95)), run_time=1.08)
        self.at("picturing calm imagery")
        self.play(DrawBorderThenFill(scenery()), chair.animate.set_opacity(0.18), run_time=2.28)
        self.finish()


class S09HypnosisEvidence(SpokenScene):
    def construct(self):
        focus = spotlight(2.95)
        scene = VGroup(eye(), scenery(), dental_chair().set_opacity(0.18),
                       label("awake and voluntary", -3.77, -1.27, GREEN, 34))
        tag = scope_tag(size=28)
        self.add(focus, scene, tag)
        self.at("researchers score")
        field = wide_study()
        self.play(FadeOut(scene), run_time=0.30)
        self.play(Transform(focus, field), run_time=0.40)
        heading = label("suggestibility", 0, 1.70, GREEN, 42)
        self.at("score suggestibility")
        self.play(FadeIn(heading), run_time=0.60)
        self.at("how strongly people")
        guide = VGroup(*[
            Circle(r, color=GREEN, stroke_width=5, stroke_opacity=alpha, fill_opacity=alpha * 0.54)
            .move_to(point(0, -0.53))
            for r, alpha in [(0.36, 1), (0.73, 0.72), (1.12, 0.48), (1.51, 0.30)]
        ])
        self.play(LaggedStart(*[GrowFromCenter(ring) for ring in guide], lag_ratio=0.47), run_time=3.2)
        self.at("a review of 85")
        trials = label("85 lab pain trials", 0, 3.08, TEXT, 37)
        comparison = study_panel("direct suggestions", "no intervention")
        self.play(FadeOut(VGroup(focus, heading, guide)), run_time=0.33)
        self.play(FadeIn(trials), Create(comparison.left_frame), Create(comparison.right_frame), run_time=0.99)
        self.at("direct suggestions with")
        left = loop(-3.13, -0.42, 0.91, GREEN)
        self.play(FadeIn(comparison.left_head), Create(left), run_time=1.15)
        self.at("no intervention")
        right = Circle(0.91, color=GREY, stroke_width=5).move_to(point(3.13, -0.42))
        self.play(FadeIn(comparison.right_head), Create(right), run_time=1.52)

        self.at("the estimate for")
        estimate = wide_study()
        self.play(FadeOut(VGroup(trials, comparison, left, right)), FadeIn(estimate), run_time=0.82)
        self.at("highly suggestible")
        subgroup = label("high suggestibility", 0, 1.83, GREEN, 38)
        volunteer = label("healthy volunteers", 0, 1.13, TEXT, 29)
        self.play(FadeIn(subgroup), run_time=0.57)
        self.at("healthy volunteers was")
        self.play(FadeIn(volunteer), run_time=0.70)
        self.at("42 % less pain")
        number = label("42%", -2.46, -0.25, GREEN, 72)
        result = label("estimated pain\nreduction", 1.59, -0.25, TEXT, 37)
        bar = rating_bars(0, 5.63, -1.67, 0.42, GREEN)
        self.play(FadeIn(number), FadeIn(result), run_time=0.60)
        self.play(FadeIn(bar[0]), GrowFromEdge(bar[1], LEFT), run_time=1.15)

        self.at("expectations may affect")
        expectation = label("expectations may affect ratings", 0, 0.73, TEXT, 37)
        self.play(FadeOut(VGroup(subgroup, volunteer, number, result, bar)), run_time=0.29)
        self.play(FadeIn(expectation), run_time=1.06)
        self.at("these trials cannot")
        limit = boxed_label("lab trials only", GOLD, size=37).move_to(point(0, -0.81))
        self.play(FadeIn(limit), run_time=1.15)
        self.at("medical pain relief")
        self.play(limit.box.animate.set_fill(GOLD, 0.36), run_time=1.0)
        self.at("from hypnosis alone")
        self.play(estimate.animate.set_fill(GREEN, 0.23), run_time=0.78)
        self.finish()


class S10MeditationEvidence(SpokenScene):
    def construct(self):
        comparison = study_panel("mindfulness", "active control")
        left, right = clock_face(-3.13), clock_face(3.13, color=GREY)
        left_angle, right_angle = ValueTracker(0), ValueTracker(0)
        left_sweep = clock_sweep(left, left_angle, GREEN)
        right_sweep = clock_sweep(right, right_angle, GREY)
        self.add(comparison.left_frame, comparison.right_frame)
        self.at("mindfulness trains")
        self.play(Create(left[0]), FadeIn(comparison.left_head), run_time=1.14)
        self.play(Create(left[1]), Create(left[2]), run_time=0.52)
        self.at("attention without impulsive")
        self.add(left_sweep)
        self.play(left_angle.animate.set_value(PI * 0.83), comparison.left_frame.animate.set_fill(GREEN, 0.42),
                  run_time=3.03, rate_func=linear)
        self.at("an active control")
        self.play(FadeIn(comparison.right_head), Create(right), run_time=1.10)
        self.at("a different equally")
        self.add(right_sweep)
        self.play(right_angle.animate.set_value(PI * 0.83), comparison.right_frame.animate.set_fill(GREY, 0.42),
                  run_time=3.05, rate_func=linear)

        self.at("47 active control trials")
        field = wide_study()
        title = label("47 active-control trials", 0, 1.75, TEXT, 40)
        left_sweep.clear_updaters()
        right_sweep.clear_updaters()
        left[2].clear_updaters()
        right[2].clear_updaters()
        self.play(FadeOut(VGroup(comparison, left, right, left_sweep, right_sweep)), run_time=0.36)
        self.play(FadeIn(field), FadeIn(title), run_time=0.66)
        self.at("moderate evidence")
        modest = label("modest symptom improvements", 0, 0.66, GREEN, 34)
        self.play(FadeIn(modest), run_time=0.80)
        self.at("modest anxiety")
        outcomes = VGroup(*[
            boxed_label(text, GREEN, size=30, fill_opacity=0.20)
            for text in ("anxiety", "depression", "pain")
        ]).arrange(RIGHT, buff=0.47).move_to(point(0, -0.75))
        self.play(FadeIn(outcomes[0]), run_time=0.45)
        self.at("depression and pain")
        self.play(LaggedStart(FadeIn(outcomes[1]), FadeIn(outcomes[2]), lag_ratio=0.52), run_time=1.17)

        self.at("no clear advantage")
        head = label("no clear advantage", 0, 0.70, GOLD, 42)
        other = label("exercise or therapy", 0, -0.62, TEXT, 37)
        self.play(FadeOut(VGroup(title, modest, outcomes)), run_time=0.26)
        self.play(FadeIn(head), run_time=0.73)
        self.at("exercise or therapy")
        self.play(Transform(field, wide_study(GREY)), FadeIn(other), run_time=0.50)

        self.at("review")
        adverse = wide_study(RED)
        review = label("separate review", -2.41, 1.40, TEXT, 38)
        self.play(FadeOut(VGroup(head, other)), run_time=0.34)
        self.play(Transform(field, adverse), FadeIn(review), run_time=0.65)
        self.at("estimated about")
        at = point(3.0, -0.24)
        ring = Circle(1.37, color=GREY, stroke_width=22).move_to(at)
        wedge = Arc(radius=1.37, start_angle=PI / 2, angle=-0.08 * TAU, arc_center=at,
                    color=RED, stroke_width=22)
        amount = label("about 8%", 3.0, -0.24, TEXT, 34)
        self.play(Create(ring), run_time=0.58)
        self.at("8 percent")
        self.play(Create(wedge), FadeIn(amount), run_time=0.72)
        self.at("unwanted effects")
        self.play(FadeIn(label("unwanted effects", -2.41, 0.22, RED, 39)),
                  FadeIn(label("of participants", 3.0, -1.99, TEXT, 30)), run_time=1.02)
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        syn, base, focus = synapse(), gauge(), beam(spread=3.95)
        self.add(syn, base, scope_tag(size=28))
        self.at("whether altered by")
        drug = token(-3.65, 0.69)
        self.play(FadeIn(drug), run_time=0.32)
        self.play(drug.animate.set_y(-0.82), base[2].animate.shift(UP * 0.42), run_time=1.4)
        self.at("or trained attention")
        self.play(Create(focus), run_time=1.32)
        self.at("consciousness shifts")
        wave = pain_wave()
        self.play(Create(wave), run_time=0.91)
        self.at("real yet bounded")
        self.play(Transform(wave, pain_wave(0.22)), focus.animate.set_fill(GREEN, 0.57), run_time=1.92)

        self.at("fair comparisons")
        left = panel(3.53, 0.02, 1.12, 1.40, GREEN, 0.46)
        right = panel(5.02, 0.02, 1.12, 1.40, GREEN, 0.46)
        self.play(FadeOut(wave), FadeOut(drug), run_time=0.33)
        self.play(Create(left), run_time=0.46)
        self.play(Create(right), run_time=0.54)
        self.at("account for expectation")
        self.play(left.animate.set_fill(GREEN, 0.29), right.animate.set_fill(GREEN, 0.29), run_time=1.45)

        self.at("next test caffeine")
        capsules = VGroup(*[
            RoundedRectangle(width=1.80, height=0.83, corner_radius=0.41,
                             stroke_color=TEXT, stroke_width=4, fill_color=GREY, fill_opacity=0.70)
            .rotate(a).move_to(point(x, -0.25))
            for x, a in [(-4.72, PI / 7), (-2.65, -PI / 7)]
        ])
        self.play(GrowFromCenter(capsules[0]), FadeOut(syn[3]), run_time=1.05)
        self.at("neither volunteers")
        self.play(GrowFromCenter(capsules[1]), run_time=1.37)
        self.at("which capsules")
        self.play(FadeIn(label("?", -3.65, 0.75, GOLD, 63)),
                  capsules[0].animate.rotate(-PI / 7), capsules[1].animate.rotate(PI / 7), run_time=1.34)
        self.at("then design")
        self.play(Transform(focus, beam(spread=3.36)), left.animate.set_fill(GREEN, 0.44),
                  right.animate.set_fill(GREEN, 0.44), run_time=1.78)
        self.finish()


class S12End(EndCard):
    LINE = "Repeated drugs reshape brain balance;\nfocused attention shifts experience within limits."
