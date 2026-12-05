"""Risk, Evidence, and Judgment — a set of working cards on one tabletop.

Palette: BLUE is the offered option or first cue, GOLD is the movable pawn,
reference point or provisional judgment, and TEAL is a comparison or check.
Ivory is the card stock, with dark ink and the shared house fonts.
"""
from bp_parts import *
from bp_style import EndCard

IVORY = "#E6DCC8"
INK = "#182432"
PANEL = "#253749"
RULE = "#506577"
PAPER_SHADOW = "#635F5C"
DARK_TEAL = "#12656C"
DARK_BLUE = "#215D77"
DARK_GOLD = "#765509"

STUDY_CHOICE = "Chance of loss"
QUESTION = "Would most take the bet?"
STEP_WIDTH = 0.90
NEAR_STEP = 0.06
FAR_STEP = 2.05
CALCULATION_COIN_X = -5.55


def point(x, y):
    return np.array([x, y, 0.0])


def stock(width, height, color, x=0, y=0, radius=0.19):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        stroke_width=0, fill_color=color, fill_opacity=1,
    ).move_to(point(x, y))


def tabletop():
    shadow = stock(12.1, 6.22, PAPER_SHADOW, y=-0.16)
    sheet = stock(12.1, 6.22, IVORY, y=-0.04)
    return VGroup(shadow, sheet).set_z_index(-10)


def pawn(x, y, radius=0.30):
    centre = point(x, y)
    rim = Circle(radius, color=INK, stroke_width=3, fill_color=GOLD, fill_opacity=1)
    face = Circle(radius * 0.69, color="#F3CC72", stroke_width=2.2)
    notch = Line(UP * radius * 0.42, UP * radius * 0.64, color=INK, stroke_width=3)
    return VGroup(rim, face, notch).move_to(centre).set_z_index(4)


def strip(words, x, y, color=BLUE, width=4.25, height=0.77, size=31):
    card = boxed_label(
        words, color, size, box=(width, height), pad=0.20, min_size=28,
        fill_opacity=1, stroke=2.6,
    )
    card.box.set_fill(INK, opacity=1)
    card.label.set_color(TEXT)
    return card.move_to(point(x, y))


def highlighted_strip(words, x, y, color=TEAL, **kwargs):
    card = strip(words, x, y, color, **kwargs)
    card.box.set_fill(color, opacity=1)
    card.label.set_color(INK)
    return card


def turn_strips(scene, *pairs, duration=1.1):
    """Turn the stock edge-on while its two faces change in sequence."""
    scene.play(*(FadeOut(old.label) for old, _ in pairs), run_time=duration * 0.18)
    scene.play(*(old.box.animate.stretch(0.045, 1) for old, _ in pairs), run_time=duration * 0.30)
    scene.play(*(ReplacementTransform(old.box, new.box) for old, new in pairs),
               run_time=duration * 0.30)
    scene.play(*(FadeIn(new.label) for _, new in pairs), run_time=duration * 0.22)


def path(points, color, width=5):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(points)


def choice_fork():
    joint = point(0, -0.53)
    return VGroup(
        Line(point(0, -2.42), joint, color=DARK_BLUE, stroke_width=13),
        path((joint, point(-2.65, 0.25), point(-3.15, 1.06)), DARK_BLUE, 13),
        path((joint, point(2.65, 0.25), point(3.15, 1.06)), DARK_BLUE, 13),
    )


def fork_strips(loss=True):
    noun = "loss" if loss else "gain"
    return (
        strip(f"Sure {noun}", -3.15, 1.63),
        strip(f"Chance of {noun}", 3.15, 1.63),
    )


def outcome_rows():
    return strip("Gain gamble", 0.6, 0.58, width=7.65), strip("Sure gain", 0.6, -0.56, width=7.65)


def small_scope(x, y, dark=False):
    return scope_tag(size=28, color=TEXT if dark else DARK_BLUE).move_to(point(x, y))


class S00Hook(SpokenScene):
    def construct(self):
        fork = choice_fork()
        token = pawn(0, -2.42, 0.43)
        scope = small_scope(4.62, -2.52)
        sure, gamble = fork_strips()
        tracks = fork.copy().set_color("#A59D92").set_stroke(width=18)
        self.add(tabletop(), tracks, fork[0], token)
        self.at("first impressions")
        self.play(token.animate.move_to(point(0, -0.53)), run_time=1.55)
        self.play(Create(fork[1]), run_time=0.70)
        self.play(Create(fork[2]), run_time=0.65)
        self.at("why gamble")
        self.play(FadeIn(sure, shift=DOWN * 0.28), run_time=0.64)
        self.play(FadeIn(gamble, shift=DOWN * 0.28), FadeIn(scope), run_time=0.86)
        self.at("a study offered")
        gain_sure, gain_gamble = fork_strips(False)
        turn_strips(self, (sure, gain_sure), (gamble, gain_gamble), duration=1.65)
        self.at("the loss version")
        loss_sure, loss_gamble = fork_strips()
        turn_strips(self, (gain_sure, loss_sure), (gain_gamble, loss_gamble), duration=1.34)
        self.at("the money was")
        hypothetical = T("Hypothetical money", 31, INK).move_to(point(0, 2.43))
        self.play(Write(hypothetical), run_time=1.35)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Problem Solving and Judgment"
    TITLE = "Risk, Evidence, and Judgment"

    def construct(self):
        fork = choice_fork()
        token = pawn(0, -0.53, 0.43)
        scope = small_scope(4.62, -2.52)
        sure, gamble = fork_strips()
        hypothetical = T("Hypothetical money", 31, INK).move_to(point(0, 2.43))
        title = T(self.TITLE, 49, INK, font=TITLE_FONT).move_to(point(0, 1.68))
        lesson = T(self.LESSON, 28, DARK_TEAL).move_to(point(0, 2.42))
        gain_row, sure_row = outcome_rows()
        tracks = fork.copy().set_color("#A59D92").set_stroke(width=18)
        self.add(tabletop(), tracks, fork, token, scope, sure, gamble, hypothetical)
        self.play(FadeOut(fork, tracks, scope, hypothetical, sure.label, gamble.label), run_time=0.25)
        self.play(
            token.animate.rotate(-PI / 2).move_to(point(CALCULATION_COIN_X, -1.47)),
            ReplacementTransform(gamble.box, gain_row.box),
            ReplacementTransform(sure.box, sure_row.box),
            run_time=0.56,
        )
        self.play(FadeIn(title, lesson, gain_row.label, sure_row.label), run_time=0.49)
        self.wait(0.65)


def calculation():
    return stock(10.30, 5.35, PANEL, x=0.20, y=-0.17).set_z_index(-4)


def gamble_tab(loss=False):
    return strip("Loss gamble" if loss else "Gain gamble", 0.55, 1.84, width=3.7)


def math_term(words, x, width):
    shade = stock(width, 0.85, "#3B5D68", x, 0.28, radius=0.12)
    expression = M(words, 37, TEXT).move_to(shade)
    return VGroup(shade, expression)


def formula_terms(loss=False):
    return (
        math_term("80% ×", -2.67, 1.91),
        math_term("(−4,000)" if loss else "4,000", -0.48, 2.23),
        math_term("+ 20% ×", 1.83, 2.18),
        math_term("0", 3.53, 0.80),
    )


def average(amount):
    return strip(f"Gamble average {amount}", -2.17, -1.40, TEAL, width=5.08, size=29)


def sure_choice(amount="", loss=False):
    words = f"Sure {'loss' if loss else 'gain'} {amount}".rstrip()
    return strip(words, 2.80, -1.40, width=4.45)


def choice_share(loss=False):
    if loss:
        result = strip("92% chose gamble", -2.17, -2.28, "#F3CC72", width=4.60, height=0.76, size=33)
        result.box.set_fill(BG, opacity=1).set_stroke(width=4)
        return result
    return strip("80% chose sure", 2.80, -2.28, GOLD, width=3.75, height=0.66, size=29)


class S02ExpectedValue(SpokenScene):
    def construct(self):
        old_gain, old_sure = outcome_rows()
        token = pawn(CALCULATION_COIN_X, -1.47, 0.43).rotate(-PI / 2)
        tab, panel = gamble_tab(), calculation()
        title = T("Expected value", 40, TEAL).move_to(point(0.55, 0.91))
        rule = M("Add (probability × outcome)", 34, TEXT).move_to(point(0.55, -0.12))
        terms = formula_terms()
        result = M("= 3,200", 49, TEAL).move_to(point(0.55, -0.65))
        sure = sure_choice()
        self.add(tabletop(), token, old_gain, old_sure)
        self.at("expected value")
        self.play(FadeIn(panel), FadeOut(old_gain.label, old_sure), run_time=0.38)
        self.play(ReplacementTransform(old_gain.box, tab.box), run_time=0.55)
        self.play(FadeIn(tab.label), FadeIn(title, shift=UP * 0.12), run_time=0.58)
        self.at("the sum")
        self.play(Write(rule), run_time=2.03)
        self.at("for the gain gamble")
        self.play(FadeOut(rule, title), run_time=0.72)
        self.at("multiply")
        self.play(FadeIn(terms[0], shift=UP * 0.20), run_time=0.86)
        self.at("by 4")
        self.play(FadeIn(terms[1], shift=UP * 0.20), run_time=0.90)
        self.at("add 20")
        self.play(FadeIn(terms[2], shift=UP * 0.20), run_time=0.95)
        self.at("times zero")
        self.play(FadeIn(terms[3]), run_time=0.48)
        self.at("that gives an average")
        self.play(token.animate.move_to(point(CALCULATION_COIN_X, -0.65)), run_time=1.03)
        self.at("gain of 3")
        self.play(Write(result), run_time=1.04)
        self.play(FadeIn(sure, shift=RIGHT * 0.22), run_time=0.47)
        self.finish()


class S03ChoiceResults(SpokenScene):
    def construct(self):
        panel = calculation()
        gain_tab, loss_tab = gamble_tab(), gamble_tab(True)
        gain_terms, loss_terms = formula_terms(), formula_terms(True)
        result = M("= 3,200", 49, TEAL).move_to(point(0.55, -0.65))
        gain_average, loss_average = average("+3,200"), average("−3,200")
        sure_gain, sure_loss = sure_choice("+3,000"), sure_choice("−3,000", True)
        sure_preview = sure_choice().label
        gain_share, loss_share = choice_share(), choice_share(True)
        token = pawn(CALCULATION_COIN_X, -0.65, 0.43).rotate(-PI / 2)
        self.add(tabletop(), token, panel, gain_tab, *gain_terms, result, sure_gain.box, sure_preview)
        self.at("80 percent took")
        self.play(swap(sure_preview, sure_gain.label, 0.54), FadeIn(gain_share, run_time=0.54))
        self.play(FadeOut(result), FadeIn(gain_average), run_time=0.62)
        self.at("for losses")
        self.play(FadeOut(gain_share, sure_gain, gain_average, *gain_terms), run_time=0.38)
        turn_strips(self, (gain_tab, loss_tab), duration=0.95)
        self.at("multiply 80")
        self.play(FadeIn(loss_terms[0], shift=UP * 0.20), run_time=1.05)
        self.at("negative 4")
        self.play(FadeIn(loss_terms[1], shift=UP * 0.20), run_time=1.17)
        self.at("and add")
        self.play(FadeIn(loss_terms[2], shift=UP * 0.20), run_time=1.22)
        self.at("times zero")
        self.play(FadeIn(loss_terms[3]), run_time=0.62)
        self.at("that averages")
        self.play(FadeIn(loss_average.box), run_time=0.52)
        self.play(FadeIn(loss_average.label), run_time=0.51)
        self.at("sure loss of", lead=0.08)
        self.play(FadeIn(sure_loss), run_time=0.68)
        self.at("yet 92")
        self.play(FadeIn(loss_share), run_time=0.32)
        self.finish()


def subjective_value(x):
    """Schematic v(x): diminishing sensitivity on both sides, steeper below zero.

    The lesson specifies shape, not fitted parameters. Logarithmic compression
    illustrates both bends, with the same horizontal scale for gains and losses.
    """
    magnitude = np.log1p(3 * abs(x))
    return magnitude if x >= 0 else -1.65 * magnitude


def plot_surface():
    return stock(11.35, 5.63, PANEL, y=-0.05).set_z_index(-4)


def prospect_graph():
    plot = Plot(box=(-4.90, 4.90, -2.16, 2.08), xr=(-3, 3), yr=(-4.0, 2.8))
    # The reference point is interior to both axes.
    plot.remove(plot.axes)
    origin = plot.pt(0, 0)
    x_axis = Line(plot.pt(-3, 0), plot.pt(3, 0), color=GREY, stroke_width=3)
    y_axis = Line(plot.pt(0, -4), plot.pt(0, 2.8), color=GREY, stroke_width=3)
    curve = plot.curve(subjective_value, color=BLUE, width=7, n=301)
    reference = pawn(*origin[:2], radius=0.145)
    start = T("Starting point", 28, "#F3CC72").move_to(point(-1.33, 0.93))
    value = place_label(T("Subjective value", 30, TEXT), y_axis, dirs=(UP,), buff=0.19)
    losses = T("Losses", 30).move_to(point(-4.10, -0.13))
    gains = T("Gains", 30).move_to(point(4.10, -0.13))
    scope = small_scope(4.43, 2.42, dark=True)
    return plot, VGroup(x_axis, y_axis), curve, reference, VGroup(start, value, losses, gains, scope)


def equal_step(plot, x):
    x0, x1 = x, x + STEP_WIDTH
    a = plot.pt(x0, subjective_value(x0))
    b = plot.pt(x1, subjective_value(x1))
    corner = point(b[0], a[1])
    return VGroup(
        path((a, corner, b), "#8CE5DF", 8),
        Dot(a, radius=0.095, color=TEAL),
        Dot(b, radius=0.095, color=TEAL),
    )


def step_meter(tracker):
    """Project the step's vertical change onto an unnumbered horizontal readout."""
    left, y, width = 1.13, -1.75, 3.88
    panel = stock(4.56, 1.70, "#314A59", x=3.05, y=-1.37)
    track = stock(width, 0.49, "#141F2B", x=left + width / 2, y=y, radius=0.10)
    key = T("Change in value", 30).move_to(point(3.07, -1.04))
    term = T("Diminishing sensitivity", 30).move_to(key)

    def magnitude():
        x = tracker.get_value()
        delta = abs(subjective_value(x + STEP_WIDTH) - subjective_value(x))
        length = (width - 0.06) * delta / abs(subjective_value(-STEP_WIDTH))
        return stock(length, 0.43, "#8CE5DF", x=left + 0.03 + length / 2, y=y, radius=0.08)

    return VGroup(panel, track), always_redraw(magnitude), key, term


def travel_step(scene, tracker, target, seconds):
    scene.play(tracker.animate.set_value(target), run_time=seconds, rate_func=linear)


class S04ReferencePoint(SpokenScene):
    def construct(self):
        panel, surface = calculation(), plot_surface()
        loss_tab, terms = gamble_tab(True), formula_terms(True)
        left, right = average("−3,200"), sure_choice("−3,000", True)
        share = choice_share(True)
        token = pawn(CALCULATION_COIN_X, -0.65, 0.43).rotate(-PI / 2)
        plot, axes, curve, reference, labels = prospect_graph()
        start, value, losses, gains, scope = labels
        self.add(tabletop(), panel, token, loss_tab, *terms, left, right, share)
        self.at("prospect theory starts")
        self.play(
            FadeOut(loss_tab, *terms, share, left.label, right.label),
            ReplacementTransform(panel, surface), run_time=0.92,
        )
        self.play(
            ReplacementTransform(VGroup(left.box, right.box), axes[0]),
            ReplacementTransform(token, reference), run_time=0.92,
        )
        self.at("reference point")
        self.play(FadeIn(start), run_time=0.86)
        self.at("the position you")
        self.play(Create(axes[1]), run_time=1.17)
        self.play(FadeIn(value), run_time=0.75)
        self.at("a gain or loss")
        self.play(Create(curve), run_time=2.22)
        self.play(FadeIn(losses, gains, scope), run_time=0.70)
        self.at("each extra dollar")
        x = ValueTracker(NEAR_STEP)
        step = always_redraw(lambda: equal_step(plot, x.get_value()))
        meter, bar, key, term = step_meter(x)
        self.play(FadeIn(step, meter, key), run_time=0.47)
        self.add(bar)
        travel_step(self, x, 1.45, 4.02)
        self.at("that's called diminishing")
        self.play(swap(key, term, 1.00), x.animate.set_value(FAR_STEP), run_time=1.95)
        self.finish()


def no_loss_fork(plot):
    card = strip(STUDY_CHOICE, -3.55, 1.67, width=3.63, size=29)
    root, joint = point(-3.52, 1.18), point(-3.52, 0.96)
    zero = plot.pt(0, 0)
    arms = VGroup(
        Line(root, joint, color=GOLD, stroke_width=4.5),
        path((joint, point(-2.49, 0.61), zero + point(-0.19, 0.17)), GOLD, 4.5),
        path((joint, point(-4.31, 0.78), point(-4.69, 0.57)), GOLD, 4.5),
    )
    return card, arms


def weight_tab(stated=False):
    return highlighted_strip("Stated chance" if stated else "Weight in choice",
                             3.08, -1.31, width=4.32, height=1.05, size=32)


class S05WhyGamble(SpokenScene):
    def construct(self):
        plot, axes, curve, token, labels = prospect_graph()
        x = ValueTracker(FAR_STEP)
        step = always_redraw(lambda: equal_step(plot, x.get_value()))
        meter, bar, key, term = step_meter(x)
        self.add(tabletop(), plot_surface(), axes, curve, token, labels, step, meter, term, bar)
        self.at("the first dollars")
        self.play(swap(term, key, 1.05), x.animate.set_value(NEAR_STEP), run_time=2.35)
        self.at("a sure gain")
        travel_step(self, x, FAR_STEP, 2.86)
        self.at("the first lost")
        step.clear_updaters()
        x.set_value(-0.94)
        loss_step = always_redraw(lambda: equal_step(plot, x.get_value()))
        self.play(FadeOut(step), run_time=0.33)
        self.play(FadeIn(loss_step), run_time=0.48)
        travel_step(self, x, -2.78, 1.62)
        self.at("so a chance")
        chance, arms = no_loss_fork(plot)
        loss_step.clear_updaters()
        bar.clear_updaters()
        self.play(FadeOut(loss_step, meter, key, bar), FadeIn(chance, shift=RIGHT * 0.30), run_time=0.64)
        self.play(Create(arms[0]), run_time=0.24)
        self.play(Create(arms[1]), Create(arms[2]), run_time=0.68)
        stated, weight = weight_tab(True), weight_tab()
        self.at("losing nothing")
        self.play(FadeIn(stated), run_time=0.49)
        self.at("prospect theory also", lead=0.30)
        self.play(swap(stated, weight, 0.49))
        self.at("stated chances")
        self.play(FadeOut(chance, arms), run_time=0.68)
        self.finish()


def coin_frame(edge_on=False):
    coin = pawn(0, 0.50, 0.97).rotate(-PI / 2)
    if edge_on:
        coin.stretch(0.25, 0).move_to(point(0, 0.04))
    return coin


def payoff(gain, x=None, y=0.50, width=3.60):
    if x is None:
        x = 3.32 if gain else -3.32
    return strip("+$100" if gain else "−$100", x, y, BLUE, width=width, height=0.93, size=42)


def coin_terms():
    return (
        M("½ × $100", 33).move_to(point(-3.08, -1.86)),
        M("+ ½ × (−$100)", 33).move_to(point(0.18, -1.86)),
        M("= $0", 36, TEAL).move_to(point(3.13, -1.86)),
    )


def coin_question():
    return question_card(QUESTION, y=1.97, size=43, max_w=9.9).shift(RIGHT * 0.5)


def coin_world():
    return VGroup(tabletop(), plot_surface(), coin_frame(True), payoff(False), payoff(True), *coin_terms(), coin_question())


class S06PredictCoin(SpokenScene):
    def construct(self):
        _, axes, curve, reference, labels = prospect_graph()
        surface = plot_surface()
        weight = weight_tab()
        self.add(tabletop(), surface, axes, curve, reference, labels, weight)
        self.at("check a judgment")
        self.play(FadeOut(weight), run_time=0.78)
        fork = choice_fork().set_color(BLUE)
        self.play(FadeOut(labels, curve), run_time=0.42)
        self.play(
            ReplacementTransform(axes, fork),
            reference.animate.move_to(point(0, -0.53)).scale(1.9),
            run_time=1.93,
        )
        self.at("asking what would")
        check = T("What would change your mind?", 36, TEAL).move_to(point(0, 2.04))
        self.play(Write(check), run_time=1.83)
        self.at("on a fair coin")
        coin = coin_frame()
        self.play(FadeOut(check, fork), ReplacementTransform(reference, coin), run_time=1.27)
        self.at("heads wins")
        heads, tails = payoff(True), payoff(False)
        self.play(FadeIn(heads, shift=RIGHT * 0.36), run_time=1.48)
        self.at("tails loses")
        self.play(FadeIn(tails, shift=LEFT * 0.36), run_time=1.54)
        first, second, zero = coin_terms()
        self.at("half times 100")
        self.play(Write(first), run_time=1.13)
        self.at("plus half")
        self.play(Write(second), run_time=1.91)
        self.at("gives zero")
        self.play(Write(zero), run_time=0.73)
        self.at("would most people")
        self.play(FadeIn(coin_question()), run_time=0.81)
        self.at("take the bet", lead=0)
        self.play(coin.animate.stretch(0.25, 0), run_time=1.19, rate_func=linear)
        self.play(coin.animate.move_to(point(0, 0.04)), run_time=0.49, rate_func=linear)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(coin_world())
        self.wait(4.5)


def outcome_guides(plot, extent):
    guides = VGroup()
    for x in (-extent, extent):
        base, end = plot.pt(x, 0), plot.pt(x, subjective_value(x))
        guides.add(stock(0.27, abs(end[1] - base[1]), TEAL,
                         base[0], (base[1] + end[1]) / 2, radius=0.055))
    return guides


def comparison_rules():
    return VGroup(
        Line(point(-0.27, -2.30), point(-0.27, 2.13), color=RULE, stroke_width=4),
        Line(point(0.27, -2.30), point(0.27, 2.13), color=RULE, stroke_width=4),
    )


class S08LossAversion(SpokenScene):
    def construct(self):
        world = coin_world()
        table, surface, coin, tails, heads, first, second, zero, question = world
        plot, axes, curve, reference, labels = prospect_graph()
        no_bet = strip("Most reject the bet", 0, 1.97, GOLD, width=6.35, height=0.83, size=37)
        self.add(*world)
        self.at("most people reject")
        self.play(FadeOut(question, run_time=0.20), coin.animate.stretch(4, 0).shift(DOWN * 0.39), run_time=0.42)
        self.play(FadeIn(no_bet), run_time=0.48)
        self.play(FadeOut(no_bet, first, second, zero), run_time=0.48)
        payoff_y = -2.24
        loss_card = payoff(False, -1.70, payoff_y, 2.20)
        gain_card = payoff(True, 1.70, payoff_y, 2.20)
        self.play(ReplacementTransform(tails, loss_card), ReplacementTransform(heads, gain_card), run_time=0.82)
        self.play(Create(axes), Create(curve), ReplacementTransform(coin, reference), run_time=0.79)
        self.play(FadeIn(labels), run_time=0.32)
        self.at("losing a given amount")
        extent = 1.34
        offset = plot.pt(extent, 0)[0]
        self.play(
            loss_card.animate.move_to(point(-offset, payoff_y)),
            gain_card.animate.move_to(point(offset, payoff_y)),
            run_time=0.97,
        )
        guides = outcome_guides(plot, extent)
        self.play(GrowFromEdge(guides[0], UP), run_time=0.75)
        self.at("winning the same amount")
        self.play(GrowFromEdge(guides[1], DOWN), run_time=1.06)
        self.at("that's loss aversion")
        term = highlighted_strip("Loss aversion", 3.12, -1.14, width=4.13, height=1.06, size=34)
        self.play(FadeIn(term), run_time=1.64)
        self.at("the bend shows")
        loss_trace = plot.curve(subjective_value, -3, -0.10, color="#8CE5DF", width=15)
        gain_trace = plot.curve(subjective_value, 0.10, 3, color="#8CE5DF", width=15)
        self.play(Create(loss_trace), run_time=1.45)
        self.play(Create(gain_trace), run_time=1.45)
        self.play(FadeOut(loss_trace, gain_trace), run_time=0.56)
        self.at("the steeper slope")
        self.play(guides[0].animate.stretch(1.85, 0).set_fill("#8CE5DF"), run_time=1.52)
        self.at("looms larger", lead=0.05)
        self.play(FadeOut(axes, labels, curve, reference, term, loss_card, gain_card), run_time=0.44)
        self.play(ReplacementTransform(guides, comparison_rules()), run_time=1.00)
        self.finish()


def study_card(words, x, y, color=BLUE, size=30):
    return strip(words, x, y, color, width=4.65, height=1.01, size=size)


def ruled_sheet(x, y, w=3.78, h=2.13, color="#38656D"):
    body = stock(w, h, color, x, y)
    rules = VGroup(*[
        Line(point(x - w * 0.34, y + dy), point(x + w * 0.34, y + dy),
             color="#A9CFD1", stroke_width=2.2)
        for dy in (-h * 0.25, 0, h * 0.25)
    ])
    return VGroup(body, rules)


def final_totals():
    frame = stock(9.15, 4.62, DARK_TEAL, y=-0.04)
    title = T("Final totals", 38).move_to(point(0, 1.64))
    arms = path((point(-2.26, 0.24), point(-2.26, 0.61), point(2.26, 0.61), point(2.26, 0.24)), TEAL)
    arms.add(Line(point(0, 0.61), point(0, 1.12), color=TEAL, stroke_width=5))
    sure = VGroup(
        stock(3.88, 1.80, INK, -2.26, -0.80),
        T("Sure gain", 29, BLUE).move_to(point(-2.26, -0.40)),
        M("3,000", 39).move_to(point(-2.26, -1.06)),
    )
    gamble = VGroup(
        stock(3.88, 1.80, INK, 2.26, -0.80),
        T("Gain gamble", 29, BLUE).move_to(point(2.26, -0.40)),
        M("4,000 or 0", 39).move_to(point(2.26, -1.06)),
    )
    start = T("Starting total = 0", 28).move_to(point(0, -2.00))
    return VGroup(frame, title, arms, sure, gamble, start)


class S09Replication(SpokenScene):
    def construct(self):
        centre_rules = comparison_rules()
        self.add(tabletop(), plot_surface(), centre_rules)
        title = T("1979 choice tasks", 35).move_to(point(-2.88, 1.82))
        gain = study_card("Gain choice", -2.88, 0.57)
        loss = study_card("Loss choice", -2.88, -0.77)
        self.at("researchers retested")
        self.play(FadeIn(gain, shift=RIGHT * 0.63), run_time=0.93)
        self.play(FadeIn(loss, shift=RIGHT * 0.63), run_time=0.94)
        self.play(Write(title), run_time=0.91)
        self.at("with adults across")
        stack = VGroup(*[ruled_sheet(2.76 + 0.11 * i, 0.40 + 0.20 * i) for i in range(4)])
        countries = study_card("19 countries", 2.89, -1.38, TEAL)
        self.play(FadeIn(stack, shift=LEFT * 1.05), run_time=1.12)
        self.play(FadeIn(countries, shift=UP * 0.18), run_time=0.81)
        self.at("most patterns returned", lead=0.55)
        combined = study_card("Combined results", 2.89, 0.64, TEAL)
        self.play(FadeOut(countries), ReplacementTransform(stack, combined.box), run_time=0.27)
        self.play(FadeIn(combined.label), run_time=0.34)
        self.at("with smaller average")
        smaller = highlighted_strip("Smaller average shifts", 2.89, -0.63, width=4.56, height=0.91, size=29)
        self.play(FadeIn(smaller, shift=UP * 0.10), run_time=0.61)
        self.at("choices varied across")
        variation = T("Variation in choices", 35).move_to(title)
        a = strip("Across countries", -2.88, 0.57, TEAL, width=4.56, height=0.91)
        b = strip("Within groups", -2.88, -0.77, TEAL, width=4.56, height=0.91)
        self.play(swap(title, variation, 0.75), swap(gain, a, 0.75))
        self.at("and within groups")
        self.play(swap(loss, b, 0.75))
        self.at("to check a choice")
        self.play(FadeOut(centre_rules, variation, combined, smaller, a, b), run_time=0.57)
        frame, heading, fork, sure, gamble, start = final_totals()
        self.play(FadeIn(frame, heading, fork, start), run_time=0.52)
        self.at("compare the final totals")
        self.play(FadeIn(sure, gamble), run_time=0.48)
        self.wait(2.0)
        self.finish()


def deadline_file():
    body = stock(9.15, 4.62, PANEL, y=-0.04)
    tab = stock(4.25, 0.65, PANEL, x=-2.45, y=2.27, radius=0.19)
    title = T("Missed deadline", 33).move_to(point(-2.45, 2.30))
    return VGroup(body, tab, title)


def evidence_prompt():
    return strip("What would change my mind?", 1.60, -1.57, TEAL, width=5.62, height=0.90, size=32)


class S10BeliefCheck(SpokenScene):
    def construct(self):
        totals = final_totals()
        file = deadline_file()
        surface = plot_surface()
        self.add(tabletop(), surface, totals)
        blame = strip("Coworker to blame", 1.61, 1.12, GOLD, width=4.75, height=0.89, size=33)
        rumor = strip("Rumor", 1.61, 0.09, width=4.21)
        support = highlighted_strip("Supporting clues", -2.05, -0.67, BLUE, width=4.00, size=29)
        contrary = strip("Contrary clues", -2.05, -1.65, TEAL, width=4.00, size=29)
        self.at("we tend to favor")
        self.play(FadeOut(*totals[1:]), ReplacementTransform(totals[0], file[0]), run_time=0.40)
        self.play(FadeIn(file[1], file[2], blame, rumor), run_time=0.49)
        self.at("supporting clues")
        support.move_to(point(1.61, -0.87))
        self.play(FadeIn(support, shift=RIGHT * 2.05), run_time=1.23)
        self.at("overlook contrary ones")
        self.play(FadeIn(contrary, shift=LEFT * 0.34), run_time=0.45)
        self.play(contrary.animate.shift(LEFT * 0.30).set_opacity(0.65), run_time=0.64)
        self.at("that's confirmation bias")
        confirmation = highlighted_strip("Confirmation bias", -2.57, -0.03,
                                         width=3.61, height=1.13, size=29)
        self.play(FadeIn(confirmation, shift=UP * 0.25), run_time=1.15)
        self.at("your own explanations")
        explanations = strip("My explanations", 1.61, -0.87, width=4.21, size=30)
        self.play(FadeOut(confirmation, contrary, support), run_time=0.59)
        self.play(FadeIn(explanations, shift=RIGHT * 0.62), run_time=1.10)
        self.at("after its original evidence", lead=0.15)
        rumor.label.generate_target()
        rumor.label.target.align_to(rumor.box, LEFT).shift(RIGHT * 0.28).set_color("#BBC2CD")
        discredited = T("Discredited", 28, TEXT).move_to(rumor)
        discredited.align_to(rumor.box, RIGHT).shift(LEFT * 0.28)
        self.play(MoveToTarget(rumor.label), rumor.box.animate.set_stroke(GREY), run_time=0.39)
        self.play(FadeIn(discredited), run_time=0.42)
        self.at("that's belief perseverance")
        perseverance = T("Belief\nperseverance", 35, "#8CE5DF", line_spacing=0.9).move_to(point(-2.57, 0.37))
        self.play(FadeIn(perseverance), run_time=0.58)
        self.at("decide in advance")
        prompt = evidence_prompt()
        self.play(FadeOut(perseverance, rumor, discredited, explanations), run_time=0.58)
        self.play(FadeIn(prompt, shift=UP * 0.32), run_time=0.64)
        self.play(prompt.animate.move_to(point(1.60, -0.17)), run_time=0.81)
        self.finish()


def prediction_diagram():
    forecast = strip("Forecast", -3.19, 1.22, width=3.22, size=33)
    actual = strip("Actual result", 3.19, 1.22, GOLD, width=3.58, size=33)
    a, b = point(-3.19, 0.09), point(3.19, 0.09)
    measure = VGroup(
        Line(a, b, color=TEAL, stroke_width=6),
        Line(a + DOWN * 0.16, a + UP * 0.26, color=TEAL, stroke_width=6),
        Line(b + DOWN * 0.16, b + UP * 0.26, color=TEAL, stroke_width=6),
    )
    return forecast, actual, measure


class S11ConfidenceCheck(SpokenScene):
    def construct(self):
        surface, file = plot_surface(), deadline_file()
        blame = strip("Coworker to blame", 1.61, 1.12, GOLD, width=4.75, height=0.89, size=33)
        prompt = evidence_prompt().move_to(point(1.60, -0.17))
        forecast, actual, measure = prediction_diagram()
        term = T("Overconfidence", 37, TEXT).move_to(point(0, 2.19))
        self.add(tabletop(), surface, *file, blame, prompt)
        self.at("feeling more certain")
        self.play(FadeOut(blame, prompt, file[1], file[2]), run_time=0.32)
        self.play(FadeIn(term, forecast), run_time=0.42)
        self.at("than your accuracy")
        self.play(FadeIn(actual), run_time=0.69)
        self.at("is overconfidence")
        self.play(Create(measure), run_time=0.90)
        self.at("before making a prediction")
        self.play(FadeOut(actual, measure, term), forecast.animate.move_to(point(0, 1.22)), run_time=1.21)
        reasons = strip("Reasons I could miss", 0, -0.06, TEAL, width=5.10, height=0.90, size=34)
        self.at("list reasons")
        self.play(FadeIn(reasons, shift=UP * 0.39), run_time=1.49)
        self.at("to test the prompt")
        panels = TwoPanel("List obstacles", "Neutral task", colors=(TEAL, BLUE),
                          top=1.96, bottom=-2.28, width=10.32, size=33)
        self.play(FadeOut(file[0], forecast, reasons), run_time=0.45)
        self.play(Create(panels.left_frame), Create(panels.right_frame), run_time=0.63)
        self.at("randomly assign people")
        assignment = T("Random assignment", 30, TEXT).move_to(point(0, 2.37))
        left_sheet = ruled_sheet(0, 0, w=3.39, h=2.28)
        right_sheet = ruled_sheet(0, 0, w=3.39, h=2.28, color="#386179")
        panels.put(left_sheet, "left")
        panels.put(right_sheet, "right")
        self.play(FadeIn(assignment, panels.left_head), FadeIn(left_sheet, shift=LEFT * 0.57), run_time=0.88)
        self.at("or to an equally")
        self.play(FadeIn(panels.right_head), FadeIn(right_sheet, shift=RIGHT * 0.57), run_time=1.34)
        self.at("neutral task", lead=-0.40)
        self.play(FadeOut(left_sheet, right_sheet, assignment), run_time=0.59)
        left_slot = strip("Prediction error", -2.68, 0.38, TEAL, width=3.86, height=0.91)
        right_slot = strip("Prediction error", 2.68, 0.38, BLUE, width=3.86, height=0.91)
        left_track = stock(3.86, 0.61, INK, -2.68, -0.61)
        right_track = stock(3.86, 0.61, INK, 2.68, -0.61)
        left_bar = stock(1.42, 0.43, TEAL, radius=0.08).move_to(left_track).align_to(left_track, LEFT).shift(RIGHT * 0.10)
        right_bar = stock(2.96, 0.43, BLUE, radius=0.08).move_to(right_track).align_to(right_track, LEFT).shift(RIGHT * 0.10)
        schematic = T("Schematic", 30, TEXT).move_to(assignment)
        self.at("compare how far", lead=0.24)
        self.play(
            FadeIn(left_slot, right_slot, left_track, right_track, schematic),
            GrowFromEdge(left_bar, LEFT), GrowFromEdge(right_bar, LEFT), run_time=1.28,
        )
        self.finish()


class S12End(EndCard):
    LINE = "Compare outcomes and seek evidence that could change your mind."
