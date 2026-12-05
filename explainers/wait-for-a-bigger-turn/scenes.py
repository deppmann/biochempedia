"""Testing the Wait: Steady vs. Chance, staged on a single tabletop mat."""

from bp_parts import *

# BLUE: Take Now. GOLD: Wait and its prize. TEAL: timer.
# GREEN: STAR. RED: BLANK. TEXT: banks, comparison marks, and neutral labels.
MAT = "#334250"
PAPER = "#CBD6E0"
NOW, STAR_PAY, BLANK_PAY, SECONDS = 2, 3, 0, 30
WAIT_MEAN = (STAR_PAY + BLANK_PAY) / 2
LEFT_X, RIGHT_X = -3.65, 3.35
PILE_Y, NEAR_Y = 0.65, -0.15
TEMPTING_Y = 0.17
NOW_TRACK_Y, WAIT_TRACK_Y = -0.78, -2.28
PREDICT = "What changed the choice?"


def at_xy(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, size=34, color=TEXT, weight=NORMAL):
    return T(text, size, color, weight=weight).move_to(at_xy(x, y))


def tabletop():
    mat = RoundedRectangle(
        width=13.25, height=7.12, corner_radius=0.32,
        fill_color=MAT, fill_opacity=1, stroke_width=0,
    ).set_z_index(-10)
    tag = scope_tag(size=26, color=TEXT).shift(LEFT * 0.28 + UP * 0.03)
    return VGroup(mat, tag)


def token(color, side=1.18):
    return RoundedRectangle(
        width=side, height=side, corner_radius=side * 0.075,
        stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.92,
    )


def pile(count, color, x, y, side=1.18):
    squares = VGroup(*(token(color, side) for _ in range(count)))
    return squares.arrange(RIGHT, buff=side * 0.15).move_to(at_xy(x, y))


def options(near=False):
    blue = pile(NOW, BLUE, LEFT_X, NEAR_Y if near else PILE_Y)
    gold = pile(STAR_PAY, GOLD, RIGHT_X, PILE_Y)
    take = label("Take Now: 2", LEFT_X, 1.91, 36, BLUE, BOLD)
    wait_label = label("Wait: 30 s", RIGHT_X, 1.91, 36, GOLD, BOLD)
    return blue, gold, take, wait_label


def timer(progress, x=RIGHT_X, y=-2.15, radius=1.38, number=True, shaded=False):
    tracker = ValueTracker(progress)
    center = at_xy(x, y)
    instrument = dial(tracker, center, radius=radius, color=TEAL, fmt="", size=32)
    instrument.remove(instrument[3])
    if shaded:
        elapsed_wedge = always_redraw(lambda: Sector(
            radius=radius * 0.95, start_angle=PI, angle=-PI * max(0.001, tracker.get_value()),
            stroke_width=0, fill_color=TEAL, fill_opacity=0.75,
        ).shift(center))
        instrument.insert(0, elapsed_wedge)
    if number:
        instrument.add(label(f"{SECONDS} s", x, y - 0.47, 32, TEAL))
    return tracker, instrument


def choice_marker(x, y):
    return Dot(at_xy(x, y), radius=0.17, color=TEXT, stroke_color=MAT, stroke_width=3)


def bracket(left, right, y, color=TEXT):
    return VGroup(
        Line(at_xy(left, y), at_xy(right, y), color=color, stroke_width=3),
        *(Line(at_xy(x, y - 0.10), at_xy(x, y + 0.10), color=color, stroke_width=3)
          for x in (left, right)),
    )


def bank_cup(x, y, scale=1):
    rim = Ellipse(width=1.4, height=0.36, color=TEXT, stroke_width=3).shift(UP * 0.53)
    body = Polygon(
        at_xy(-0.68, 0.48), at_xy(-0.49, -0.63),
        at_xy(0.49, -0.63), at_xy(0.68, 0.48),
        stroke_width=0, fill_color=TEXT, fill_opacity=0.15,
    )
    outline = VMobject(stroke_color=TEXT, stroke_width=3).set_points_as_corners(
        [at_xy(-0.68, 0.48), at_xy(-0.49, -0.63), at_xy(0.49, -0.63), at_xy(0.68, 0.48)]
    )
    return VGroup(body, outline, rim).scale(scale).move_to(at_xy(x, y))


def banks(active):
    cups, names = VGroup(), VGroup()
    for number, x in ((1, -4.92), (2, -2.33)):
        cup = bank_cup(x, -1.52)
        name = label(f"Game {number} Bank", x, -2.61, 28)
        if number != active:
            body, outline, rim = cup
            body.set_fill(opacity=0.06)
            outline.set_stroke(opacity=0.46)
            rim.set_stroke(opacity=0.46)
            name.set_color("#B0BAC5")
        cups.add(cup)
        names.add(name)
    return VGroup(cups, names)


def track(count, color, y):
    slots = VGroup(*(RoundedRectangle(
        width=1.29, height=1.29, corner_radius=0.10,
        stroke_color=color, stroke_width=2, stroke_opacity=0.53, fill_opacity=0,
    ).move_to(at_xy(-2.35 + i * 1.48, y)) for i in range(count)))
    squares = VGroup(*(token(color, 1.11).move_to(slot) for slot in slots))
    return slots, squares


def equation(parts, y, x=0, size=43):
    return VGroup(*(M(text, size, color) for text, color in parts)).arrange(
        RIGHT, buff=0.20,
    ).move_to(at_xy(x, y))


def steady_equation():
    return equation([("3", GOLD), ("−", TEXT), ("2", BLUE), ("=", TEXT), ("1 token", GOLD)], 2.86)


def lock(x, y):
    shackle = Arc(radius=0.15, start_angle=0, angle=PI, arc_center=at_xy(x, y + 0.05),
                  stroke_color=TEXT, stroke_width=4)
    body = RoundedRectangle(width=0.46, height=0.32, corner_radius=0.055,
                            stroke_width=0, fill_color=TEXT, fill_opacity=1).move_to(at_xy(x, y - 0.08))
    return VGroup(shackle, body)


def disc(x, y, side, radius=1.22):
    color = {"star": GREEN, "blank": RED, "split": TEXT}[side]
    center = at_xy(x, y)
    cardboard = Circle(radius=radius, color=color, stroke_width=4,
                       fill_color=color, fill_opacity=0.24).move_to(center)
    if side == "blank":
        return VGroup(cardboard)
    if side == "star":
        icon = Star(outer_radius=radius * 0.60, inner_radius=radius * 0.29,
                    fill_color=GREEN, fill_opacity=1, stroke_width=0).move_to(center)
        return VGroup(cardboard, icon)

    halves = VGroup(
        Sector(radius=radius, start_angle=PI / 2, angle=PI,
               fill_color=GREEN, fill_opacity=0.35, stroke_width=0).shift(center),
        Sector(radius=radius, start_angle=-PI / 2, angle=PI,
               fill_color=RED, fill_opacity=0.35, stroke_width=0).shift(center),
    )
    seam = Line(center + DOWN * radius, center + UP * radius, color=TEXT, stroke_width=2.5)
    icon = Star(outer_radius=radius * 0.33, inner_radius=radius * 0.16,
                fill_color=GREEN, fill_opacity=1, stroke_width=0).move_to(center + LEFT * radius * 0.46)
    return VGroup(halves, cardboard.set_fill(opacity=0), seam, icon)


def turn_disc(scene, before, after, seconds):
    """Show a disc turning edge-on before the other face comes into view."""
    edge = 0.085
    scene.play(before.animate.stretch(edge, 0), run_time=seconds * 0.47, rate_func=smooth)
    scene.remove(before)
    scene.add(after.stretch(edge, 0))
    scene.play(after.animate.stretch(1 / edge, 0), run_time=seconds * 0.53, rate_func=smooth)


def outcomes():
    star = boxed_label("STAR: 3", GREEN, size=34, pad=0.25).move_to(at_xy(-2.40, -2.56))
    blank = boxed_label("BLANK: 0", RED, size=34, pad=0.25).move_to(at_xy(2.40, -2.56))
    disk = disc(0, 0.12, "split")
    arrows = VGroup(*(
        Arrow(at_xy(sign * 0.81, -0.91), tag.get_top() + UP * 0.13,
              buff=0, color=color, stroke_width=4, max_tip_length_to_length_ratio=0.14)
        for sign, color, tag in ((-1, GREEN, star), (1, RED, blank))
    ))
    return disk, arrows, star, blank


def chances():
    result = VGroup()
    for x, side, color in ((-3.12, "star", GREEN), (3.12, "blank", RED)):
        result.add(VGroup(
            disc(x, 0.12, side, radius=1.36),
            label(side.upper(), x, 1.87, 38, color, BOLD),
            label("About 1-in-2 chance", x, -1.68, 30, color),
        ))
    edge = RoundedRectangle(
        width=0.20, height=2.72, corner_radius=0.10,
        stroke_color=TEXT, stroke_width=3, fill_color=PAPER, fill_opacity=0.82,
    ).move_to(at_xy(0, 0.12))
    return result, edge


def mean_formula(unknown=False):
    parts = [
        ("(", TEXT), (str(STAR_PAY), GOLD), ("+", TEXT), (str(BLANK_PAY), RED),
        (")", TEXT), ("÷", TEXT), ("2", TEXT), ("=", TEXT), (f"{WAIT_MEAN:g}", GOLD),
    ]
    formula = equation(parts, 1.88, size=41)
    if unknown:
        prize = M("?", 41, GOLD).move_to(formula[1])
        formula.submobjects[1] = prize
    return formula


def payout_rule():
    return M("(STAR payout + BLANK payout) ÷ 2", 39).move_to(at_xy(0, 2.88))


def comparison():
    graph = Plot(box=(-4.72, 4.72, -2.35, 1.43), xr=(-4.72, 4.72), yr=(0, 3),
                 yticks=[(0, "0")], color=TEXT, size=28, stroke=3)
    bars, values, names = VGroup(), VGroup(), VGroup()
    for x, value, color, name in (
        (-2.30, WAIT_MEAN, GOLD, "Wait average"),
        (2.30, NOW, BLUE, "Take Now: sure 2"),
    ):
        base, top = graph.pt(x, 0), graph.pt(x, value)
        bar = Rectangle(width=2.65, height=top[1] - base[1],
                        stroke_width=0, fill_color=color, fill_opacity=0.92).move_to((base + top) / 2)
        bars.add(bar)
        values.add(M(f"{value:g}", 40, color).next_to(bar, UP, buff=0.06))
        names.add(label(name, x, -2.87, 34, color, BOLD))
    return graph, bars, values, names


def prize_question():
    return question_card("Can waiting beat 2?", y=0.45, color=GOLD, size=41).shift(LEFT * 1.49)


def scratch_pad():
    paper = RoundedRectangle(width=2.92, height=1.67, corner_radius=0.05,
                             fill_color=PAPER, fill_opacity=0.88, stroke_width=0).move_to(at_xy(-2.30, -1.34))
    rules = VGroup(*(Line(at_xy(-3.45, y), at_xy(-1.15, y), color=MAT, stroke_width=1.6)
                     for y in (-0.95, -1.31, -1.67)))
    return VGroup(paper, rules)


def predict_objects(progress=0.53, shorter=True):
    tracker, face = timer(progress, x=-3.10, y=-0.71, radius=1.95, number=not shorter)
    disk = disc(3.10, 0.16, "split", radius=1.52)
    length = label("Shorter wait" if shorter else "Same timer", -3.10, -1.81, 35, TEAL, BOLD)
    flip = label("Flip disc", 3.10, -1.81, 35, TEXT, BOLD)
    return tracker, face, disk, length, flip


def predict_heading():
    prompt = question_card(PREDICT, y=2.91, color=TEXT, size=47).shift(RIGHT * 0.5)
    backing = RoundedRectangle(
        width=8.5, height=0.97, corner_radius=0.20,
        stroke_width=0, fill_color="#151C29", fill_opacity=1,
    ).move_to(at_xy(0, 2.91))
    return VGroup(backing, prompt)


def result_badge(index, side):
    x = (index - 1.5) * 3.02
    color = GREEN if side == "star" else RED
    return VGroup(disc(x, 0.40, side, 1.10), label(side.upper(), x, -1.21, 32, color, BOLD))


class S00Hook(SpokenScene):
    def construct(self):
        blue, gold, take, wait_label = options()
        tracker, clock = timer(0.06, radius=1.60, shaded=True)
        self.add(tabletop(), blue, gold, take, wait_label, clock)

        self.at("when does waiting")
        question = label("?", 0, 0.32, 174, TEXT, BOLD)
        self.play(GrowFromCenter(question), tracker.animate.set_value(0.49),
                  run_time=3.40, rate_func=linear)
        self.at("ready right now")
        self.play(blue.animate.set_y(NEAR_Y), run_time=0.95)
        self.at("while three tokens")
        self.play(tracker.animate.set_value(0.87), run_time=2.97, rate_func=linear)
        self.at("the bigger pile looks")
        self.play(gold.animate.set_y(TEMPTING_Y), run_time=1.59)
        self.at("the answer depends")
        self.play(FadeOut(question), tracker.animate.set_value(0.94), run_time=1.95)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Testing the Wait: Steady vs. Chance"
    LESSON = "Wait for a Bigger Turn"

    def construct(self):
        blue, gold, _, _ = options(near=True)
        gold.set_y(TEMPTING_Y)
        tracker, clock = timer(0.94, radius=1.60, shaded=True)
        title = fit_text(self.TITLE, max_w=11.8, size=52, min_size=36,
                         max_lines=1, font=TITLE_FONT).move_to(at_xy(0, 2.43))
        self.add(tabletop(), blue, gold, clock, title)
        self.play(tracker.animate.set_value(1), run_time=self.narration_s, rate_func=linear)


class S02Terms(SpokenScene):
    def construct(self):
        blue, gold, take, wait_label = options(near=True)
        gold.set_y(TEMPTING_Y)
        tracker, clock = timer(1, radius=1.60, shaded=True)
        marker = choice_marker(-3.86, -1.50)
        sticker = Star(outer_radius=0.84, inner_radius=0.43, stroke_color=GOLD, stroke_width=4,
                       fill_color=GOLD, fill_opacity=0.90).move_to(at_xy(3.28, 0.47))
        halo = Circle(radius=1.07, color=GOLD, stroke_width=3).move_to(sticker)
        badge = VGroup(halo, sticker)
        incentive = label("Incentive: outside reward", 0, 2.91, 42, GOLD, BOLD)

        self.add(tabletop(), blue, gold, clock)
        self.at("explore that trade")
        self.play(blue.animate.set_y(PILE_Y), gold.animate.set_y(PILE_Y),
                  FadeIn(take), FadeIn(wait_label), run_time=1.65)
        self.at("two simple ideas")
        self.play(FadeOut(take), FadeOut(wait_label), FadeOut(blue), FadeOut(gold), FadeOut(clock),
                  FadeIn(marker), GrowFromCenter(badge), run_time=1.85)
        self.at("an incentive is")
        self.play(FadeIn(incentive), run_time=0.60)
        self.at("pulling a choice")
        end_handle, end = at_xy(0.18, 1.16), at_xy(2.05, 0.58)
        path = CubicBezier(marker.get_center(), at_xy(-1.4, -1.53), end_handle, end)
        arrow = ArrowTriangleFilledTip(length=0.22, color=GOLD)
        arrow.rotate(PI + angle_of_vector(end - end_handle))
        arrow.shift(end - arrow.tip_point)
        marker_path = path.copy().pointwise_become_partial(path, 0, 0.90)
        path.set_stroke(GOLD, 5)
        self.play(Create(path), run_time=1.31)
        self.play(FadeIn(arrow), MoveAlongPath(marker, marker_path), run_time=1.80)
        self.at("passing up a smaller")
        tracker, clock = timer(0.02)
        self.play(FadeOut(VGroup(badge, incentive, path, arrow)), FadeIn(blue), FadeIn(gold),
                  FadeIn(take), FadeIn(wait_label), FadeIn(clock),
                  marker.animate.move_to(at_xy(-4.90, -0.70)), run_time=1.23)
        self.at("for a bigger")
        route = CubicBezier(at_xy(-4.90, -0.70), at_xy(-2.55, -1.52), at_xy(0.52, -1.25), at_xy(3.35, -0.38))
        self.play(MoveAlongPath(marker, route), tracker.animate.set_value(0.99),
                  run_time=1.75, rate_func=linear)
        self.at("delay of gratification")
        delay = label("Delay of gratification", 0, 2.91, 42, GOLD, BOLD)
        self.play(FadeIn(delay), FadeOut(marker), run_time=0.72)
        self.finish()


class S03Game1Steady(SpokenScene):
    def construct(self):
        blue, gold, take, wait_label = options()
        tracker, clock = timer(0.99)
        bank = banks(1)
        measure = bracket(blue[0].get_left()[0], blue[0].get_right()[0], -0.23, BLUE)
        size = T("4 cm+", 30, BLUE).next_to(measure, DOWN, buff=0.20)
        delay = label("Delay of gratification", 0, 2.91, 42, GOLD, BOLD)
        title = label("Game 1: steady payout", 0, 2.91, 43, TEXT, BOLD)
        self.add(tabletop(), blue, gold, take, wait_label, clock, delay)

        self.at("game 1 tests")
        self.play(swap(delay, title, run_time=1.35))
        self.at("large paper squares")
        self.play(Create(measure), FadeIn(size), run_time=1.03)
        self.at("two cups")
        self.play(FadeOut(VGroup(measure, size)), FadeIn(bank, shift=UP * 0.18), run_time=0.80)
        self.at("and a 30 second")
        self.play(tracker.animate.set_value(0.06), run_time=1.30)
        self.at("each round")
        n_slots, now_row = track(NOW, BLUE, NOW_TRACK_Y)
        w_slots, wait_row = track(STAR_PAY, GOLD, WAIT_TRACK_Y)
        self.play(FadeOut(bank), FadeOut(take), FadeOut(wait_label),
                  FadeIn(n_slots), FadeIn(w_slots), run_time=0.82)
        self.at("taking now pays")
        self.play(Transform(blue, now_row, path_arc=-0.22), run_time=1.22)
        self.at("waiting 30 seconds")
        self.play(tracker.animate.set_value(1), run_time=1.58, rate_func=linear)
        self.at("three tokens every")
        self.play(Transform(gold, wait_row, path_arc=-0.26), run_time=0.80)
        self.at("every time")
        self.play(FadeOut(title), run_time=0.57)
        self.at("3 minus 2")
        math = steady_equation()
        self.play(FadeIn(math[0]), run_time=0.24)
        self.at("minus 2")
        self.play(FadeIn(math[1:3]), run_time=0.43)
        self.at("one extra token")
        self.play(FadeIn(math[3:]), run_time=0.55)
        self.play(FadeOut(clock), run_time=0.40)
        self.play(Circumscribe(gold[-1], color=GOLD, buff=0.17, stroke_width=5), run_time=1.54)
        self.finish()


class S04Game2FairTest(SpokenScene):
    def construct(self):
        blue, gold, take, wait_label = options()
        n_slots, now_row = track(NOW, BLUE, NOW_TRACK_Y)
        w_slots, wait_row = track(STAR_PAY, GOLD, WAIT_TRACK_Y)
        math = steady_equation()
        bank = banks(2)
        tracker, clock = timer(0.06)
        fair = label("Fair test: change one rule", 0, 2.91, 43, TEXT, BOLD)
        self.add(tabletop(), n_slots, w_slots, now_row, wait_row, math)

        self.at("next comes a fair")
        self.play(Succession(FadeOut(VGroup(n_slots, w_slots, math), run_time=0.58),
                             FadeIn(bank, run_time=0.57)),
                  Transform(now_row, blue), Transform(wait_row, gold), FadeIn(clock), run_time=1.15)
        self.play(FadeIn(fair), run_time=0.62)
        self.at("keep the timer")
        locks = VGroup(lock(4.97, -1.29), lock(LEFT_X, 1.75), lock(RIGHT_X, 1.75))
        self.play(GrowFromCenter(locks[0]), run_time=0.76)
        self.at("rounds and piles")
        self.play(LaggedStart(*(GrowFromCenter(g) for g in locks[1:]), lag_ratio=0.23), run_time=1.31)
        self.at("changing only one")
        self.play(FadeOut(locks), FadeOut(bank), run_time=1.46)
        self.at("bring out a flat")
        front = disc(0, -1.22, "star")
        back = disc(0, -1.22, "blank")
        self.play(FadeIn(front, shift=RIGHT * 0.78), run_time=0.98)
        diameter = T("About 6 cm", 28).next_to(front, DOWN, buff=0.21)
        self.play(FadeIn(diameter), run_time=0.41)
        self.at("marked star and")
        star_name = label("STAR", 0, 0.38, 32, GREEN, BOLD)
        blank_name = label("BLANK", 0, 0.38, 32, RED, BOLD)
        self.play(FadeIn(star_name), run_time=0.32)
        self.at("and blank")
        self.play(FadeOut(star_name), run_time=0.23)
        turn_disc(self, front, back, 0.77)
        self.play(FadeIn(blank_name), run_time=0.40)
        self.at("taking now still pays")
        sure = boxed_label("Sure: 2", BLUE, size=34).move_to(at_xy(LEFT_X, -1.32))
        connection = Arrow(at_xy(LEFT_X, -0.08), sure.get_top() + UP * 0.15, color=BLUE,
                           stroke_width=4, buff=0, max_tip_length_to_length_ratio=0.20)
        self.play(FadeOut(VGroup(fair, diameter, blank_name)), FadeIn(take), FadeIn(wait_label),
                  Create(connection), run_time=0.70)
        self.at("two sure tokens")
        self.play(FadeIn(sure), run_time=0.66)
        self.at("waiting 30 seconds")
        to_timer = Line(at_xy(RIGHT_X, -0.07), at_xy(RIGHT_X, -0.62), color=GOLD, stroke_width=5)
        to_disc = Arrow(at_xy(1.98, -1.30), at_xy(1.27, -1.30),
                        stroke_width=4, color=GOLD, buff=0, max_tip_length_to_length_ratio=0.20)
        self.play(Create(to_timer), tracker.animate.set_value(0.47), run_time=0.69, rate_func=linear)
        self.play(Create(to_disc), tracker.animate.set_value(1), run_time=0.81, rate_func=linear)
        self.at("a flip")
        self.play(FadeOut(VGroup(now_row, wait_row, take, wait_label, connection,
                                 sure, clock, to_timer, to_disc)), run_time=0.49)
        disk, arrows, star, blank = outcomes()
        self.play(back.animate.move_to(disk), run_time=0.29)
        turn_disc(self, back, disk, 0.82)
        self.at("star pays three")
        self.play(Create(arrows[0]), FadeIn(star, shift=DOWN * 0.08), run_time=0.68)
        self.at("blank pays zero")
        self.play(Create(arrows[1]), FadeIn(blank, shift=DOWN * 0.08), run_time=0.70)
        self.finish()


class S05GuidingIdeaAndMath(SpokenScene):
    def construct(self):
        disk, arrows, star, blank = outcomes()
        faces, edge = chances()
        principle = label("Prize and rule", 0, 2.92, 46, TEXT, BOLD)
        self.add(tabletop(), disk, arrows, star, blank)

        self.at("choosing now or later")
        self.play(GrowFromCenter(principle), run_time=2.21)
        self.at("a flat even disc")
        self.play(FadeOut(VGroup(arrows, star, blank, principle)), ReplacementTransform(disk, edge),
                  FadeIn(faces[0][0], shift=LEFT * 0.62), FadeIn(faces[1][0], shift=RIGHT * 0.62),
                  run_time=1.46)
        self.at("each side about")
        self.play(FadeIn(faces[0][1]), FadeIn(faces[1][1]), run_time=0.48)
        self.at("1 in 2 chance")
        self.play(FadeIn(faces[0][2]), FadeIn(faces[1][2]), run_time=0.97)
        self.at("with a fair flip")
        self.play(Indicate(edge, color=TEXT, scale_factor=1.16), run_time=0.85)
        self.at("average both payouts")
        instruction = payout_rule()
        self.play(FadeIn(instruction, shift=UP * 0.10), run_time=1.18)

        self.play(FadeOut(VGroup(faces, edge)), run_time=0.71)
        self.at("3 plus 0")
        formula = mean_formula()
        self.play(FadeIn(formula[:2]), run_time=0.17)
        self.at("plus 0")
        self.play(FadeIn(formula[2:5]), run_time=0.45)
        self.at("divided by 2")
        graph, bars, values, names = comparison()
        self.play(FadeIn(formula[5:7]), Create(graph), run_time=0.69)
        self.at("gives 1 .5")
        self.play(FadeIn(formula[7:]), GrowFromEdge(bars[0], DOWN), run_time=1.56)
        self.at("on average")
        self.play(FadeIn(values[0]), FadeIn(names[0]), run_time=0.78)
        self.at("taking now pays")
        self.play(GrowFromEdge(bars[1], DOWN), run_time=0.92)
        self.at("2 every time")
        self.play(FadeIn(values[1]), FadeIn(names[1]), run_time=0.69)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        graph, bars, values, names = comparison()
        instruction = payout_rule()
        formula = mean_formula()
        tracker, clock, disk, length, flip = predict_objects(progress=0.02)
        title = label("Game 2", 0, 2.91, 44, TEXT, BOLD)
        self.add(tabletop(), graph, bars, values, names, instruction, formula)

        self.at("suppose your child")
        self.play(FadeOut(VGroup(graph, bars, values, names, instruction, formula)),
                  FadeIn(clock), FadeIn(disk), run_time=1.35)
        self.play(FadeIn(title), run_time=0.57)
        self.at("shorter timer")
        self.play(tracker.animate.set_value(0.53), FadeIn(length), run_time=1.32, rate_func=linear)
        self.at("the flip")
        angled = disc(3.10, 0.16, "blank", radius=1.52)
        turn_disc(self, disk, angled, 0.55)
        turn_disc(self, angled, disc(3.10, 0.16, "split", radius=1.52), 0.68)
        self.play(FadeIn(flip), run_time=0.38)
        self.at("if your child switches")
        self.play(FadeOut(title), run_time=0.58)
        self.at("can you tell which")
        question = predict_heading()
        self.play(FadeIn(question[0], run_time=2.68, rate_func=linear),
                  FadeIn(question[1], run_time=0.88))
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        _, clock, disk, length, flip = predict_objects()
        self.add(tabletop(), clock, disk, length, flip, predict_heading())
        self.wait(4.5)


class S08RevealAndShortRuns(SpokenScene):
    def construct(self):
        tracker, clock, disk, length, flip = predict_objects()
        heading = predict_heading()
        timer_focus = Ellipse(width=4.40, height=2.70, stroke_width=0,
                              fill_color=TEAL, fill_opacity=0.27).move_to(at_xy(-3.10, 0.28))
        flip_focus = Circle(radius=1.77, stroke_width=0, fill_color=TEXT,
                            fill_opacity=0.20).move_to(disk)
        focus = VGroup(timer_focus, flip_focus)
        self.add(tabletop(), focus, clock, disk, length, flip, heading)

        self.at("either change could explain")
        self.play(FadeOut(focus, rate_func=lambda t: t ** 3), run_time=2.49)
        self.at("keep the timer the same")
        same_time = label("30 s", -3.10, -1.18, 32, TEAL)
        same_label = label("Same timer", -3.10, -1.81, 35, TEAL, BOLD)
        self.play(FadeOut(heading), swap(length, same_label, run_time=1.19),
                  tracker.animate.set_value(1), FadeIn(same_time), run_time=1.70)
        self.at("only the payout rule")
        front = disc(3.10, 0.16, "star", radius=1.52)
        turn_disc(self, disk, front, 1.68)
        self.at("in the flip game")
        strip_title = label("Flip outcomes", 0, 2.88, 43, TEXT, BOLD)
        first = result_badge(0, "star")
        self.play(FadeOut(VGroup(clock, same_time, same_label, flip, front)),
                  FadeIn(first), run_time=0.82)
        self.at("streaks still happen")
        second, third = (result_badge(i, "star") for i in (1, 2))
        self.play(FadeIn(strip_title), LaggedStart(FadeIn(second, shift=UP * 0.30),
                                                  FadeIn(third, shift=UP * 0.30), lag_ratio=0.65),
                  run_time=2.25)
        self.at("playing several rounds")
        fourth = result_badge(3, "blank")
        self.play(FadeIn(fourth, shift=UP * 0.30), run_time=1.02)
        self.at("one lucky flip")
        fifth = result_badge(3, "blank")
        self.play(FadeOut(first), run_time=0.34)
        self.play(*(badge.animate.shift(LEFT * 3.02) for badge in (second, third, fourth)), run_time=0.81)
        self.play(FadeIn(fifth, shift=LEFT * 0.36), run_time=0.55)
        self.at("short runs can still vary")
        sixth = result_badge(3, "star")
        self.play(FadeOut(second), run_time=0.35)
        self.play(*(badge.animate.shift(LEFT * 3.02) for badge in (third, fourth, fifth)), run_time=0.85)
        self.play(FadeIn(sixth, shift=LEFT * 0.36), run_time=0.66)
        self.finish()


class S09PrizeShift(SpokenScene):
    def construct(self):
        last_strip = VGroup(*(result_badge(i, face) for i, face in enumerate(("star", "blank", "blank", "star"))))
        strip_title = label("Flip outcomes", 0, 2.88, 43, TEXT, BOLD)
        self.add(tabletop(), last_strip, strip_title)

        graph, bars, values, names = comparison()
        symbolic = payout_rule()
        formula = mean_formula()
        self.at("counting several rounds")
        self.play(FadeOut(last_strip), FadeOut(strip_title), run_time=0.75)
        self.play(Create(graph), FadeIn(symbolic), run_time=0.72)
        self.play(GrowFromEdge(bars[0], DOWN), GrowFromEdge(bars[1], DOWN), run_time=1.14)
        self.play(FadeIn(formula), FadeIn(values), FadeIn(names), run_time=0.85)
        self.at("with three tokens for star")
        average_top = bars[0].get_top()[1]
        full_top = graph.pt(-2.30, STAR_PAY)[1]
        extra = Rectangle(width=bars[0].width, height=full_top - average_top,
                          stroke_width=0, fill_color=GOLD, fill_opacity=0.92)
        extra.move_to(at_xy(-2.30, (average_top + full_top) / 2))
        star_value = label("STAR: 3", -2.30, extra.get_y(), 34, BG, BOLD)
        star_name = label("STAR payout", -2.30, -2.87, 34, GOLD, BOLD)
        self.play(FadeOut(values[0]), run_time=0.25)
        self.play(GrowFromEdge(extra, DOWN), swap(names[0], star_name, run_time=1.08), run_time=1.08)
        self.play(FadeIn(star_value), run_time=0.50)
        self.at("zero token turns")
        self.play(FadeOut(star_value), run_time=0.28)
        self.play(extra.animate.stretch(0.001, 1, about_edge=DOWN),
                  Circumscribe(formula[3], color=RED, stroke_width=5, buff=0.13),
                  swap(star_name, names[0], run_time=1.23), run_time=1.23)
        self.remove(extra)
        self.play(FadeIn(values[0]), run_time=0.45)
        self.at("below two sure")
        level = DashedLine(at_xy(-3.91, bars[1].get_top()[1]), at_xy(0.81, bars[1].get_top()[1]),
                           color=BLUE, stroke_width=4, dash_length=0.12)
        self.play(Create(level), run_time=1.24)
        self.at("raise the star prize")
        unknown = mean_formula(unknown=True)
        self.play(swap(formula[1], unknown[1], run_time=1.40),
                  FadeOut(VGroup(formula[7:], level, bars[0], values[0])), run_time=1.40)
        self.at("can average more")
        question = prize_question()
        self.play(FadeOut(names[0]), FadeIn(question), run_time=0.86)
        self.at("the same chance")
        self.play(Circumscribe(formula[5:7], color=TEXT, stroke_width=4, buff=0.12), run_time=1.30)
        self.at("on scratch paper")
        self.play(FadeIn(scratch_pad(), shift=UP * 0.36), run_time=1.72)
        self.finish()


def balance():
    pivot = at_xy(0, 0.86)
    stand = VGroup(
        Polygon(at_xy(0, 0.82), at_xy(-0.48, -0.20), at_xy(0.48, -0.20),
                fill_color=TEXT, fill_opacity=0.18, stroke_color=TEXT, stroke_width=3),
        Line(at_xy(-0.82, -0.22), at_xy(0.82, -0.22), color=TEXT, stroke_width=4),
    )
    beam = Line(at_xy(-4.12, 0.86), at_xy(4.12, 0.86), color=TEXT, stroke_width=5)
    return stand, beam, pivot


class S10EvidenceAndReturn(SpokenScene):
    def construct(self):
        graph, bars, values, names = comparison()
        previous = VGroup(graph, bars[1], values[1], names[1], payout_rule(),
                          mean_formula(unknown=True)[:7], prize_question(), scratch_pad())
        self.add(tabletop(), previous)
        cup_centers = [at_xy(-2.73, -1.04), at_xy(-2.73, -2.30)]
        cups = VGroup(*(bank_cup(p[0], p[1], scale=0.71) for p in cup_centers))
        names = VGroup(label("Game 1 Bank", -4.84, -1.04, 30),
                       label("Game 2 Bank", -4.84, -2.30, 30))
        self.at("empty both cups")
        self.play(FadeOut(previous), run_time=0.25)
        self.play(FadeIn(cups, shift=RIGHT * 0.36), FadeIn(names), run_time=0.43)
        self.play(LaggedStart(*(Rotate(cup, -0.54, about_point=cup.get_center()) for cup in cups),
                              lag_ratio=0.37), run_time=0.52)
        self.at("straight rows to compare")
        rows = VGroup()
        tokens_out = []
        for center, colors in zip(cup_centers, ((BLUE, GOLD, GOLD), (BLUE, GOLD, BLUE))):
            row = VGroup(*(token(color, 0.67).move_to(center + RIGHT * (1.75 + i * 0.89))
                           for i, color in enumerate(colors)))
            rows.add(row)
            tokens_out.extend(FadeIn(square, shift=RIGHT * (square.get_x() - center[0]))
                              for square in row)
        self.play(LaggedStart(*tokens_out, lag_ratio=0.13), run_time=1.58)
        dots = VGroup(*(label("…", 1.78, p[1], 35) for p in cup_centers))
        self.at("what each rule produced")
        self.play(FadeIn(dots), run_time=0.62)
        stand, beam, pivot = balance()
        self.at("math and rules puzzle")
        self.play(Create(stand), GrowFromCenter(beam), run_time=1.62)
        self.at("willpower test")
        center = Dot(pivot, radius=0.085, color=TEXT)
        self.play(GrowFromCenter(center), run_time=0.52)
        self.at("changing plans")
        cues = VGroup(*(RoundedRectangle(
            width=4.33, height=0.98, corner_radius=0.16,
            fill_color=TEXT, fill_opacity=0.29, stroke_width=0,
        ).move_to(at_xy(0.33, p[1])).set_z_index(-1) for p in cup_centers))
        self.play(GrowFromEdge(cues[0], LEFT), run_time=1.63)
        self.at("responds to evidence")
        self.play(GrowFromEdge(cues[1], LEFT), run_time=1.65)
        self.at("smart choices weigh")
        prize_stack = pile(STAR_PAY, GOLD, -3.32, 1.60, side=0.66)
        prize = label("Prize size", -3.32, 2.67, 37, GOLD, BOLD)
        _, clock = timer(0.74, x=3.43, y=0.99, radius=0.52, number=False)
        flip = disc(2.18, 1.42, "split", radius=0.48)
        rule = label("Rule reliability", 3.04, 2.67, 37, TEXT, BOLD)
        self.play(FadeIn(prize_stack, shift=DOWN * 0.34),
                  Rotate(beam, 0.11, about_point=pivot), run_time=0.91)
        self.at("reward size")
        self.play(FadeIn(prize), run_time=0.55)
        self.at("how surely it pays")
        self.play(FadeIn(VGroup(clock, flip), shift=DOWN * 0.36), FadeIn(rule),
                  Rotate(beam, -0.11, about_point=pivot), run_time=0.80)
        self.finish()


class S11End(EndCard):
    LINE = "Whether waiting pays off depends on the prize and the rule."
