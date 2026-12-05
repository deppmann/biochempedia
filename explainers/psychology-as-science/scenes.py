"""From Hunch to Evidence, Chapter 1 of Psychology as an Empirical Science.

Amber = hunches; coral = bias and failed claims; teal = testing and measurement;
blue = sample data; purple = broader perspectives; gold = supported or updated claims.
"""

from bp_parts import *

AMBER = "#E99B46"
PURPLE = "#A888E0"
LIGHT_BLUE = "#9CDCEB"
SLATE = "#1B2330"
PREDICTION = "Did sugar raise hyperactivity?"
CHOICES = ("raised activity", "no overall effect")
CARD = dict(y=3.15, color=TEXT, size=42, chip_size=34, max_w=11.5)
CHOICES_AT = (3.52, 0.0, 0)
US, WESTERN = 68, 96
ORIGINALS, REPLICATED = 97, 35
ORIGINAL_EFFECT, REPEATED_EFFECT = 0.403, 0.197


def at_xy(x, y):
    return np.array([x, y, 0.0])


def sign(text, x, y, size=34, color=TEXT):
    return T(text, size, color, weight=BOLD).move_to(at_xy(x, y))


def heading(text, color=TEXT):
    return sign(text, 0, 3.15, 40, color)


def plate(w, h, color, x=0, y=0, fill=0.29, stroke=3):
    return RoundedRectangle(width=w, height=h, corner_radius=0.24, stroke_width=stroke,
                            stroke_color=color, fill_color=color, fill_opacity=fill).move_to(at_xy(x, y))


def bench(scope="schematic"):
    """The fixed working surface and lower-right scope mark."""
    surface = plate(12.7, 5.45, SLATE, y=-0.03, fill=0.78, stroke=5)
    return VGroup(surface, scope_tag(scope, size=26, color=TEXT))


def hunch_cloud(x=-3.92, y=0, width=3.9):
    cloud = VMobject(color=AMBER, stroke_width=4, fill_color=AMBER, fill_opacity=0.33)
    cloud.set_points_smoothly([at_xy(*p) for p in [
        (-1.85, -0.25), (-1.58, 0.63), (-0.9, 0.85), (-0.37, 1.49),
        (0.60, 1.4), (1.02, 0.92), (1.72, 0.69), (1.95, -0.03),
        (1.67, -0.74), (0.92, -1.06), (0.28, -1.36), (-0.54, -1.22),
        (-1.29, -1.08), (-1.85, -0.25),
    ]])
    cloud.scale_to_fit_width(width).move_to(at_xy(x, y))
    return cloud


def gate(x=0, y=0, height=4.4, closed=True):
    """Two sliding teal doors, with a slot to pass an object between them."""
    w = 0.93 * height / 4.4
    left = plate(w, height, TEAL, x=x - 0.68 * height / 4.4, y=y, fill=0.42, stroke=4)
    right = left.copy().move_to(at_xy(x + 0.68 * height / 4.4, y))
    if not closed:
        left.shift(LEFT * 0.52 * height / 4.4)
        right.shift(RIGHT * 0.52 * height / 4.4)
    return VGroup(left, right)


def hidden_shield():
    shield = Polygon(at_xy(-0.70, 0.60), at_xy(0, 0.84), at_xy(0.70, 0.60),
                     at_xy(0.60, -0.43), at_xy(0, -0.84), at_xy(-0.60, -0.43),
                     color=TEAL, stroke_width=4, fill_color="#173840", fill_opacity=1)
    band = RoundedRectangle(width=0.95, height=0.30, corner_radius=0.13,
                            color=TEXT, fill_color=TEXT, fill_opacity=1, stroke_width=0)
    return VGroup(shield, band)


def check_mark(x, y, color):
    return VGroup(
        Line(at_xy(x - 0.22, y - 0.14), at_xy(x - 0.04, y - 0.32), stroke_width=7, color=color),
        Line(at_xy(x - 0.04, y - 0.32), at_xy(x + 0.32, y + 0.24), stroke_width=7, color=color),
    )


def sugar_motes():
    return VGroup(*[Dot(at_xy(x, y), radius=r, color=AMBER) for x, y, r in
                    [(-4.65, 0.36, 0.14), (-4.18, -0.45, 0.18), (-3.61, 0.48, 0.13),
                     (-3.25, -0.22, 0.21), (-3.92, 0.17, 0.17)]])


def hook_picture():
    return (hunch_cloud(), sugar_motes(), gate(), hidden_shield(),
            sign("?", 3.6, 0.12, 188, GOLD), sign("hidden test", 0, -2.47, 28, TEAL))


def person(x, y, size=1.0, color=TEXT, walking=False):
    """Simple silhouette, in a walking pose for observable action."""
    head = Dot(UP * 0.9, radius=0.26, color=color)
    body = VGroup(
        Line(UP * 0.58, DOWN * 0.18, color=color, stroke_width=15),
        Line(at_xy(-0.38, -0.03), at_xy(0.28, 0.51 if walking else 0.05), color=color, stroke_width=10),
        Line(DOWN * 0.14, at_xy(-0.40, -0.82), color=color, stroke_width=11),
        Line(DOWN * 0.14, at_xy(0.43 if walking else 0.28, -0.70 if walking else -0.82),
             color=color, stroke_width=11),
    )
    return VGroup(head, body).scale(size).move_to(at_xy(x, y))


def thought():
    profile = VMobject(color=TEAL, stroke_width=5, fill_color=TEAL, fill_opacity=0.27)
    profile.set_points_as_corners([at_xy(*p) for p in
        [(-0.55, -0.95), (-0.50, -0.43), (-0.85, 0.27), (-0.68, 0.87),
         (-0.19, 1.09), (0.43, 0.98), (0.73, 0.53), (0.73, 0.24),
         (1.02, -0.09), (0.71, -0.26), (0.66, -0.61), (0.19, -0.70),
         (0.18, -0.95), (-0.55, -0.95)]])
    nodes = VGroup(*[Dot(at_xy(x, y), radius=0.11, color=TEAL) for x, y in
                     [(-0.39, 0.38), (-0.02, 0.61), (0.35, 0.42)]])
    return VGroup(profile, nodes).scale(1.30).move_to(at_xy(3.91, 0.22))


def ruler(w=5.8, h=0.74, x=0, y=-0.3):
    body = plate(w, h, TEAL, x=x, y=y, fill=0.41)
    ticks = VGroup(*[Line(at_xy(x + i * w / 20, y + h / 2 - 0.07),
                          at_xy(x + i * w / 20, y + (0.02 if i % 2 == 0 else 0.12)),
                          stroke_width=3, color=TEAL) for i in range(-9, 10)])
    return VGroup(body, ticks)


def stopwatch(x, y, radius=1.10):
    base = Circle(radius=1.10, color=TEAL, fill_color=TEAL, fill_opacity=0.31, stroke_width=5)
    crown = Line(UP * 1.27 + LEFT * 0.26, UP * 1.27 + RIGHT * 0.26, color=TEAL, stroke_width=7)
    ticks = VGroup(*[Line(UP * 0.86, UP * 0.97, color=TEAL, stroke_width=4)
                     .rotate(k * TAU / 12, about_point=ORIGIN) for k in range(12)])
    hand = Line(ORIGIN, UP * 0.72, color=TEXT, stroke_width=6)
    g = VGroup(base, crown, ticks, hand).scale(radius / 1.10, about_point=ORIGIN).shift(at_xy(x, y))
    return g, hand


def shield_arch(a, b):
    return AnnularSector(inner_radius=2.10, outer_radius=2.35, start_angle=a,
                         angle=b, arc_center=at_xy(-3.89, 0), color=RED,
                         stroke_width=2, fill_opacity=0.80)


def all_traps():
    return VGroup(shield_arch(0.16, 1.10), shield_arch(1.96, 1.18), shield_arch(3.75, 1.94))


def calibration(x, y):
    meter = plate(3.94, 0.88, RED, x=x, y=y, fill=0.16)
    bar = Rectangle(width=0.8, height=0.58, color=RED, fill_color=RED, fill_opacity=0.87, stroke_width=0)
    bar.move_to(at_xy(x - 1.81, y), aligned_edge=LEFT)
    limit = DashedLine(at_xy(x + 0.35, y - 0.68), at_xy(x + 0.35, y + 0.68),
                       color=TEXT, stroke_width=4, dash_length=0.15)
    return meter, bar, limit


def return_arrow(x, y, radius=1.8, color=GOLD):
    a = Arc(radius=radius, arc_center=at_xy(x, y), start_angle=-0.17, angle=TAU * 0.86,
            color=color, stroke_width=8).add_tip(tip_length=0.28)
    return a


class S00Hook(SpokenScene):
    def construct(self):
        cloud, motes, doors, shield, query, hidden = hook_picture()
        ask = heading("Sugar causes hyperactivity?", AMBER)
        self.add(bench(), doors, cloud, motes, query, ask)
        self.at("many adults")
        self.play(motes.animate.shift(RIGHT * 0.55), run_time=2.15)
        self.at("make children")
        self.play(cloud.animate.stretch(1.12, 0, about_edge=LEFT),
                  motes.animate.shift(RIGHT * 0.35), run_time=1.15)
        self.at("scientists hide")
        self.play(DrawBorderThenFill(shield), run_time=0.88)
        self.play(FadeIn(hidden), run_time=0.4)
        self.at("does that hunch")
        self.play(Indicate(query, scale_factor=1.10, color=GOLD), run_time=0.95)
        self.at("you use your mind")
        self.play(motes.animate.shift(RIGHT * 0.32), run_time=1.15)
        self.at("clash with lab data")
        self.play(cloud.animate.become(hunch_cloud()), motes.animate.become(sugar_motes()),
                  run_time=1.48)
        self.at("how does psychology")
        self.play(Indicate(query, scale_factor=1.10, color=GOLD), run_time=1.35)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Psychology as an Empirical Science"
    TITLE = "From Hunch to Evidence"

    def construct(self):
        self.add(bench(), *hook_picture())
        title = T(self.TITLE, size=59, font=TITLE_FONT).move_to(at_xy(0, 3.16))
        self.play(FadeIn(title, shift=UP * 0.12), run_time=0.40)
        self.wait(self.narration_s - self.elapsed())


class S02EmpiricalScience(SpokenScene):
    def construct(self):
        cloud, motes, doors, shield, query, hidden = hook_picture()
        self.add(bench(), cloud, motes, doors, shield, query, hidden)
        walker = person(-3.94, 0.30, 1.56, TEAL, walking=True)
        mind = thought()
        actions = plate(4.24, 4.62, TEAL, x=-3.94, fill=0.22)
        thoughts = plate(4.24, 4.62, TEAL, x=3.91, fill=0.22)
        behavior = place_label(sign("behavior", 0, 0, color=TEAL), walker, dirs=(DOWN,), buff=0.40)
        mental = place_label(sign("mental processes", 0, 0, color=TEAL), mind, dirs=(DOWN,), buff=0.40)
        self.at("psychology is")
        self.play(FadeOut(shield), FadeOut(hidden), FadeOut(motes), FadeOut(cloud), FadeOut(query),
                  Transform(doors, gate(closed=False)), run_time=0.95)
        self.play(FadeIn(actions), FadeIn(thoughts), run_time=0.34)
        self.play(FadeIn(walker, shift=LEFT * 0.40), FadeIn(mind, shift=RIGHT * 0.40), run_time=1.05)
        self.at("of behavior")
        self.play(FadeIn(behavior), run_time=0.45)
        self.at("mental processes")
        self.play(FadeIn(mental), run_time=0.65)
        node = Circle(radius=1.12, color=TEAL, fill_color=TEAL, fill_opacity=0.43, stroke_width=6)
        describe = sign("describe", 0, 0, 30, TEXT)
        explain = sign("explain", 0, 0, 30, TEXT)
        predict = sign("predict", 0, 0, 30, TEXT)
        apply = sign("apply", 0, 0, 30, TEXT)
        self.at("it aims")
        self.play(FadeOut(doors), Create(node), run_time=0.53)
        self.play(FadeIn(describe), run_time=0.35)
        self.at("explain")
        self.play(swap(describe, explain, 0.55))
        self.at("predict")
        self.play(swap(explain, predict, 0.55))
        self.at("apply findings")
        self.play(swap(predict, apply, 0.60))
        self.at("action and thought")
        self.play(Indicate(walker, scale_factor=1.08, color=TEAL),
                  Indicate(mind, scale_factor=1.08, color=TEAL), run_time=1.20)
        self.at("empirical means")
        self.play(*[FadeOut(o) for o in (node, apply, behavior, mental, walker, mind, actions, thoughts)], run_time=0.55)
        watch, hand = stopwatch(3.15, 0.4, radius=1.55)
        measure = ruler(w=6.20, h=1.24, x=-2.60, y=0.20)
        self.play(DrawBorderThenFill(measure), FadeIn(watch, shift=LEFT * 0.42),
                  FadeIn(heading("Empirical", TEAL)), run_time=1.42)
        self.at("observation and measurement")
        self.play(Rotate(hand, angle=-PI * 1.23, about_point=at_xy(3.15, 0.4)),
                  FadeIn(sign("Systematic observation and measurement", 0, -1.82, 36, TEAL)),
                  run_time=1.35)
        self.at("intuition or guesswork")
        guess = hunch_cloud(x=-4.85, y=1.85, width=1.75)
        guess.set_opacity(0.46)
        self.play(FadeIn(guess), run_time=0.50)
        self.play(guess.animate.shift(LEFT * 0.31).set_opacity(0.26), run_time=0.68)
        self.finish()


class S03JudgmentTraps(SpokenScene):
    def construct(self):
        cloud = hunch_cloud()
        arches = all_traps()
        doors = gate(x=5.42, height=3.06)
        self.add(bench(), cloud, doors)
        self.at("feel reliable")
        self.play(cloud.animate.set_fill(AMBER, opacity=0.49), run_time=1.45)
        hazard = plate(4.50, 4.66, RED, x=2.10, fill=0.17)
        self.at("three judgment traps")
        self.play(FadeIn(heading("Judgment traps", RED)), FadeIn(hazard), run_time=0.72)
        backward = CurvedArrow(at_xy(3.64, -0.49), at_xy(0.43, -0.49), angle=-PI / 2,
                               color=RED, stroke_width=7, tip_length=0.28)
        surprise = sign("!", 2.02, 0.52, 108, AMBER)
        check = check_mark(2.02, 0.52, RED).scale(2.3)
        hindsight = sign("hindsight bias", 2.15, 1.61, 37, RED)
        self.at("hindsight bias", lead=0.62)
        self.play(Create(arches[0]), FadeIn(surprise), run_time=0.60)
        self.play(FadeIn(hindsight), run_time=0.55)
        self.at("outcomes feel obvious")
        self.play(Create(backward), run_time=0.90)
        self.play(swap(surprise, check, 0.75))
        self.at("confirmation bias", lead=0.70)
        self.play(FadeOut(hindsight), FadeOut(backward), FadeOut(check),
                  Create(arches[1]), run_time=0.63)
        filter_shape = Polygon(at_xy(1.29, 0.99), at_xy(2.93, 0.99), at_xy(2.41, -0.12),
                               at_xy(2.41, -1.26), at_xy(1.87, -1.26), at_xy(1.87, -0.12),
                               color=RED, fill_color=RED, fill_opacity=0.46, stroke_width=5)
        conf = sign("confirmation bias", 2.10, 1.64, 33, RED)
        matches = VGroup(*[Dot(at_xy(x, y), radius=0.18, color=AMBER)
                           for x, y in [(0.58, 0.43), (0.81, 0.96), (1.09, 0.08)]])
        counters = VGroup(*[Dot(at_xy(x, y), radius=0.19, color=BLUE)
                            for x, y in [(3.22, 0.75), (3.49, 0.26), (3.88, 0.62)]])
        self.play(FadeIn(conf), FadeIn(filter_shape), FadeIn(matches), FadeIn(counters), run_time=0.70)
        self.at("matching clues")
        accepted = ((2.11, 0.11), (2.16, -0.40), (2.15, -0.92))
        self.play(Rotate(filter_shape, angle=0.19, about_point=at_xy(2.14, -0.89)),
                  *[dot.animate.move_to(at_xy(x, y)) for dot, (x, y) in zip(matches, accepted)],
                  run_time=1.36)
        self.at("overlooks clues")
        self.play(counters.animate.shift(RIGHT * 0.17 + DOWN * 1.58), run_time=1.38)
        self.at("overconfidence", lead=0.66)
        self.play(FadeOut(conf), FadeOut(filter_shape), FadeOut(matches), FadeOut(counters),
                  Create(arches[2]), run_time=0.62)
        box, gauge, line = calibration(2.14, 0.12)
        over = sign("overconfidence", 2.15, 1.61, 37, RED)
        self.play(FadeIn(box), FadeIn(gauge), FadeIn(line), FadeIn(over), run_time=0.74)
        self.at("beliefs feel")
        self.play(gauge.animate.stretch_to_fit_width(3.54).align_to(gauge, LEFT),
                  run_time=1.65)
        self.at("objective checks")
        self.play(Indicate(line, scale_factor=1.06, color=TEXT), run_time=1.10)
        self.finish()


def test_bed():
    bed = plate(5.48, 4.97, TEAL, x=-0.35, fill=0.18, stroke=0)
    rails = VGroup(*[Line(at_xy(-2.89, y), at_xy(2.19, y), color=TEAL, stroke_width=3)
                     for y in (-2.49, 2.49)])
    return VGroup(bed, rails)


def test_paths():
    return VGroup(
        Arrow(at_xy(0.8, 0.28), at_xy(2.05, 1.32), buff=0, color=GOLD, stroke_width=6),
        Arrow(at_xy(0.8, -0.25), at_xy(2.05, -1.32), buff=0, color=RED, stroke_width=6),
    )


class S04ToolsAndIdea(SpokenScene):
    def construct(self):
        cloud, arches = hunch_cloud(), all_traps()
        doors = gate(x=5.42, height=3.06)
        self.add(bench(), cloud, arches, doors)
        self.at("to escape")
        self.play(FadeOut(arches, shift=LEFT * 0.24), run_time=0.60)
        field = test_bed().set_z_index(1)
        cloud.set_z_index(2)
        doors.set_z_index(2)
        self.play(FadeIn(field), Transform(doors, gate(closed=False)), run_time=0.68)
        token = plate(1.34, 1.12, AMBER, x=-3.92, fill=0.62).set_z_index(3)
        self.at("researchers add")
        self.play(ReplacementTransform(cloud, token), run_time=0.80)
        self.play(token.animate.move_to(ORIGIN), run_time=1.06)
        definition = heading("Operational definition", TEAL)
        self.at("operational definition")
        self.play(FadeIn(definition), run_time=0.75)
        measuring = ruler(w=4.72, h=1.16, x=-0.31, y=0.03).set_z_index(3)
        self.at("turns an idea")
        self.play(FadeOut(token), DrawBorderThenFill(measuring), run_time=1.50)
        self.at("repeatable measurement")
        self.play(Indicate(measuring, scale_factor=1.08, color=TEAL), run_time=1.15)
        falsifiable = heading("Falsifiable test", TEAL)
        paths = test_paths().set_z_index(3)
        supported = boxed_label("supported", GOLD, 32, pad=0.33).move_to(at_xy(4.15, 1.40))
        against = boxed_label("counts against", RED, 32, pad=0.33).move_to(at_xy(4.35, -1.40))
        self.at("falsifiable claim")
        self.play(swap(definition, falsifiable, 0.75), FadeOut(measuring), run_time=0.82)
        self.at("measured result")
        self.play(Create(paths[0]), FadeIn(supported), run_time=1.10)
        self.at("count against it")
        self.play(Create(paths[1]), FadeIn(against), run_time=1.35)
        self.at("psychology turns")
        self.play(FadeOut(paths), FadeOut(supported), FadeOut(against), FadeOut(falsifiable),
                  FadeIn(token.move_to(at_xy(-3.9, 0))), run_time=0.85)
        self.play(token.animate.move_to(ORIGIN), run_time=1.33)
        claim = plate(1.35, 1.12, GOLD, x=3.55, fill=0.56)
        mark = check_mark(3.55, 0, TEXT)
        self.at("falsifiable claims")
        self.play(token.animate.move_to(at_xy(3.55, 0)), run_time=1.16)
        self.at("updates them")
        self.play(ReplacementTransform(token, claim), Create(return_arrow(3.55, 0, 1.25).set_z_index(3)), run_time=1.20)
        self.play(Create(mark), run_time=0.58)
        self.finish()


def tumbler(x, y):
    cup = Polygon(at_xy(-0.59, 0.66), at_xy(0.59, 0.66), at_xy(0.43, -0.72), at_xy(-0.43, -0.72),
                  color=TEAL, fill_color=TEAL, fill_opacity=0.42, stroke_width=5)
    lip = Line(at_xy(-0.66, 0.67), at_xy(0.66, 0.67), color=TEAL, stroke_width=7)
    return VGroup(cup, lip).scale(1.18).move_to(at_xy(x, y))


def blinded_picture():
    """The same unmarked cups and divider across the question, pause and answer."""
    divider = gate(x=-1.35, y=-0.02, height=3.55, closed=False)
    tray = plate(3.45, 3.33, TEAL, x=-4.53, y=0.08, fill=0.21)
    left, right = tumbler(-5.40, -0.43), tumbler(-3.71, -0.43)
    child = person(0.95, -0.30, 1.20, TEAL)
    return divider, tray, left, right, child


def prediction_card():
    return question_card(PREDICTION, CHOICES, chips_at=CHOICES_AT, **CARD)


class S05PredictSugar(SpokenScene):
    def construct(self):
        doors = gate(closed=False)
        field = test_bed()
        self.add(bench(), field, doors)
        prompt = heading("Sugar causes hyperactivity?", AMBER)
        token = plate(1.34, 1.12, AMBER, x=-4.5, fill=0.52)
        self.at("now test")
        self.play(FadeIn(prompt), FadeIn(token), run_time=0.64)
        self.play(token.animate.move_to(ORIGIN), run_time=1.76)
        reports = boxed_label("16 reports", BLUE, 36, pad=0.34).move_to(at_xy(-3.85, 0))
        studies = boxed_label("23 double-blind\nstudies", TEAL, 34, pad=0.35).move_to(at_xy(3.98, 0))
        self.at("pooled 16 reports", lead=0.48)
        self.play(FadeOut(field), run_time=0.45)
        self.play(FadeIn(reports), run_time=0.67)
        self.at("23 controlled studies")
        self.play(FadeIn(studies), FadeOut(token), run_time=1.42)
        divider, tray, left, right, child = blinded_picture()
        self.at("neither children", lead=0.62)
        self.play(FadeOut(reports), FadeOut(studies), FadeOut(prompt), run_time=0.42)
        self.play(Transform(doors, divider), FadeIn(tray), run_time=0.44)
        left.shift(UP * 1.05)
        right.shift(UP * 1.05)
        self.play(FadeIn(left, shift=DOWN * 0.35), FadeIn(right, shift=DOWN * 0.35),
                  FadeIn(child), run_time=1.25)
        self.at("who got sugar")
        shield = hidden_shield().scale(0.52).move_to(at_xy(divider.get_x(), 0.55))
        self.play(FadeIn(shield), run_time=0.66)
        q = prediction_card()
        self.at("in those tests")
        self.play(FadeOut(shield), FadeIn(q.question), run_time=0.70)
        self.at("raise hyperactivity")
        self.play(FadeIn(q.chips[0]), run_time=0.58)
        self.at("no overall effect")
        self.play(FadeIn(q.chips[1]), left.animate.shift(DOWN * 1.05),
                  right.animate.shift(DOWN * 1.05), run_time=2.31, rate_func=linear)
        self.finish()


class S06PredictPause(PredictPause):
    def construct(self):
        self.add(bench(), *blinded_picture(), prediction_card())
        self.wait(self.narration_s)


def party_balloon(x, y):
    balloon = Ellipse(width=1.52, height=2.02, color=AMBER, fill_color=AMBER,
                      fill_opacity=0.45, stroke_width=5).move_to(at_xy(x, y))
    knot = Polygon(at_xy(x, y - 0.97), at_xy(x - 0.13, y - 1.18), at_xy(x + 0.13, y - 1.18),
                   color=AMBER, fill_color=AMBER, fill_opacity=1, stroke_width=0)
    string = CubicBezier(at_xy(x, y - 1.18), at_xy(x - 0.36, y - 1.58),
                         at_xy(x + 0.36, y - 1.60), at_xy(x + 0.1, y - 1.94), color=AMBER, stroke_width=4)
    return VGroup(balloon, knot, string)


class S07RevealSugar(SpokenScene):
    def construct(self):
        divider, tray, left, right, child = blinded_picture()
        q = prediction_card()
        self.add(bench(), divider, tray, left, right, child, q.question, q.chips)
        self.at("in controlled studies")
        self.play(Transform(divider, gate(x=divider.get_x(), y=divider.get_y(), height=divider.height)),
                  run_time=1.12, rate_func=linear)
        self.at("no overall effect")
        self.play(q.chips[0][0].animate.set_stroke(RED).set_fill(RED, opacity=0.14),
                  q.chips[0][1].animate.set_color(RED),
                  q.chips[1][0].animate.set_stroke(GOLD).set_fill(GOLD, opacity=0.20),
                  q.chips[1][1].animate.set_color(GOLD), run_time=0.82)
        result = heading("No overall effect detected", GOLD)
        self.at("on behavior or thinking")
        self.play(FadeOut(divider), FadeOut(tray), FadeOut(child), FadeOut(q.chips),
                  swap(q.question, result, 0.98),
                  left.animate.move_to(at_xy(-0.88, -0.56)), right.animate.move_to(at_xy(0.88, -0.56)), run_time=1.52)
        possible = sign("small effect possible", -3.49, 1.15, 34, GOLD)
        some = sign("effects on some children", 3.43, 1.15, 34, GOLD)
        dotlines = VGroup(*[DashedLine(at_xy(x - 0.99, 0.65), at_xy(x + 0.99, 0.65),
                                      color=GOLD, dash_length=0.12, stroke_width=4) for x in (-3.49, 3.43)])
        self.at("a small sugar effect")
        self.play(FadeIn(possible), Create(dotlines[0]), run_time=1.00)
        self.at("effects on some children")
        self.play(FadeIn(some), Create(dotlines[1]), run_time=1.02)
        self.at("could not be ruled out")
        self.play(Indicate(dotlines, color=GOLD, scale_factor=1.12), run_time=1.1)
        lens = Circle(radius=1.80, color=RED, fill_color=RED, fill_opacity=0.25, stroke_width=9)
        lens.add(Line(at_xy(1.27, -1.27), at_xy(1.86, -1.86), color=RED, stroke_width=14))
        lens.shift(at_xy(-0.55, 0.03))
        expectation = sign("Expected sugar rush", 3.28, 1.50, 36, RED)
        self.at("parents may see")
        self.play(*[FadeOut(o) for o in (result, possible, some, dotlines, left, right)], run_time=0.50)
        self.play(DrawBorderThenFill(lens), FadeIn(expectation), run_time=1.24)
        self.at("party excitement")
        balloon = party_balloon(-2.56, 0.23).scale(1.21)
        self.play(FadeIn(balloon, shift=RIGHT * 0.68), run_time=0.65)
        self.play(lens.animate.shift(LEFT * 1.22), run_time=1.28)
        self.finish()


def timeline():
    return Line(at_xy(-5.56, -0.34), at_xy(5.56, -0.34), color=TEAL, stroke_width=8).set_z_index(1)


def milestone(x, date, name):
    panel = plate(5.34, 4.75, PURPLE, x=x, y=-0.02, fill=0.24)
    title = sign(name, x, 1.20, 36, PURPLE)
    dot = Circle(radius=0.18, color=PURPLE, fill_color=PURPLE, fill_opacity=1,
                 stroke_width=0).move_to(at_xy(x, -0.34)).set_z_index(2)
    year = sign(date, x, -0.88, 34, PURPLE)
    return VGroup(panel, dot, year, title)


def historical_milestones():
    return (milestone(-3.00, "1905", "Mary Whiton Calkins"),
            milestone(3.00, "1920", "Francis Cecil Sumner"))


def doctorate_label():
    return sign("First Black U.S.\npsychology doctorate", 3.00, -1.78, 32, TEXT)


def sample_outline():
    return plate(11.32, 2.78, BLUE, x=0, y=-0.10, fill=0.13, stroke=3)


class S08LabsAndBreadth(SpokenScene):
    def construct(self):
        initial = gate(closed=False)
        self.add(bench(), initial)
        line = timeline()
        self.at("wilhelm")
        lab = plate(3.57, 4.30, TEAL, x=-4.17, y=-0.02, fill=0.22)
        self.play(FadeIn(lab), Transform(initial, line), run_time=0.87)
        self.remove(initial)
        self.add(line)
        hand = ValueTracker(0.25)
        # The dial is a schematic clock; the number displayed is the historical date.
        clock = dial(hand, at_xy(-4.17, 0.50), radius=1.42, color=TEAL, fmt="1879", size=38)
        wundt = sign("Wundt\nLeipzig", -4.20, -1.41, 32, TEAL)
        self.at("opened his")
        self.play(FadeIn(clock), run_time=0.55)
        self.play(hand.animate.set_value(0.79), FadeIn(wundt), run_time=2.05)
        basic_track = Arrow(at_xy(-1.72, 0.52), at_xy(5.27, 1.08), buff=0,
                            color=TEAL, stroke_width=8, tip_length=0.27)
        applied_track = Arrow(at_xy(-1.72, -1.30), at_xy(5.27, -2.02), buff=0,
                              color=GOLD, stroke_width=8, tip_length=0.27)
        basic = sign("Basic research", 2.05, 1.55, 40, TEAL)
        applied = sign("Applied research", 2.14, -0.86, 40, GOLD)
        basic_card = plate(7.66, 1.95, TEAL, x=1.80, y=1.18, fill=0.23)
        applied_card = plate(7.66, 1.95, GOLD, x=1.80, y=-1.46, fill=0.20)
        self.at("basic research")
        self.play(FadeIn(basic_card), Create(basic_track), run_time=1.17)
        self.play(FadeIn(basic), run_time=0.51)
        self.at("applied research")
        self.play(FadeIn(applied_card), Create(applied_track), run_time=1.15)
        self.play(FadeIn(applied), run_time=0.67)
        self.at("solve problems")
        self.play(Indicate(applied_track, color=GOLD, scale_factor=1.02), run_time=0.96)
        calkins, sumner = historical_milestones()
        self.at("mary", lead=0.55)
        self.play(*[FadeOut(o) for o in (basic, basic_track, basic_card, applied, applied_track,
                                       applied_card, wundt, clock, lab)], run_time=0.55)
        self.play(FadeIn(calkins[0]), GrowFromCenter(calkins[1]), run_time=0.52)
        self.play(FadeIn(calkins[2]), FadeIn(calkins[3]), run_time=0.53)
        apa = sign("First woman\nAPA president", -3.00, -1.78, 32, TEXT)
        self.at("first woman")
        self.play(FadeIn(apa), run_time=0.95)
        self.at("lead the american")
        self.play(Indicate(calkins[1], scale_factor=1.58, color=PURPLE), run_time=1.10)
        self.at("francis cecil sumner", lead=0.50)
        self.play(FadeOut(apa), FadeIn(sumner[0]), GrowFromCenter(sumner[1]), run_time=0.50)
        self.play(FadeIn(sumner[2]), FadeIn(sumner[3]), run_time=0.65)
        doctorate = doctorate_label()
        self.at("first african")
        self.play(FadeIn(doctorate), run_time=1.15)
        self.at("psychology doctorate")
        self.play(Indicate(sumner[1], scale_factor=1.58, color=PURPLE), run_time=1.20)
        self.finish()


def grow_fill(rect, edge):
    """Reveal a data rectangle along its measuring axis, at fixed thickness."""
    axis = 0 if np.array_equal(edge, LEFT) else 1
    anchor = rect.get_critical_point(edge).copy()
    rect.stretch(0.001, axis, about_point=anchor)
    return rect.animate.stretch(1000, axis, about_point=anchor)


def sample_segment(a, b, color):
    x0, width = -5.55, 11.10
    w = (b - a) * width / 100
    fill = Rectangle(width=w, height=2.56, color=color, fill_color=color, fill_opacity=0.89, stroke_width=0)
    fill.move_to(at_xy(x0 + width * (a + b) / 200, -0.10))
    return fill


def sample_parts():
    return VGroup(sample_segment(0, US, BLUE), sample_segment(US, WESTERN, LIGHT_BLUE),
                  sample_segment(WESTERN, 100, PURPLE))


class S09WeirdSamples(SpokenScene):
    def construct(self):
        line = timeline()
        world = bench()
        marks = VGroup(*historical_milestones(), doctorate_label())
        self.add(world, line, marks)
        frame = sample_outline()
        self.at("who get studied")
        self.play(FadeOut(marks), run_time=0.43)
        self.play(FadeOut(line), FadeIn(frame, scale=0.91), run_time=1.34)
        self.at("weird is short")
        name = heading("WEIRD samples", BLUE)
        self.play(FadeIn(name), run_time=0.5)
        labels = VGroup(*[sign(s, 0, 0, 30, TEXT) for s in
                         ("Western", "Educated", "Industrialized", "Rich", "Democratic")])
        labels.arrange(RIGHT, buff=0.43).move_to(at_xy(0, 0.14))
        for phrase, label in zip(("western educated", "educated industrialized", "industrialized rich",
                                  "rich and democratic", "democratic"), labels):
            self.at(phrase, lead=0.12)
            self.play(FadeIn(label, shift=UP * 0.12), run_time=0.45)
        self.at("one survey of top journals")
        computed = scope_tag("computed (Arnett 2008)", size=26, color=TEXT)
        self.play(FadeOut(labels), swap(world[1], computed, 0.85), run_time=0.90)
        parts = sample_parts()
        self.play(grow_fill(parts[0], LEFT), run_time=0.70)
        self.at("96 of participants", lead=0.93)
        self.play(grow_fill(parts[1], LEFT), run_time=0.80)
        us = sign("68% United States", -1.73, -0.06, 36, BG)
        western = sign("28% other\nWestern\nindustrialized", 3.55, -0.06, 30, BG)
        self.play(FadeIn(us), FadeIn(western), run_time=0.62)
        self.at("western industrialized nations")
        brace = BraceBetweenPoints(at_xy(-5.55, 1.45), at_xy(5.106, 1.45),
                                   direction=UP, color=BLUE, buff=0.11)
        total = sign("96% Western industrialized", -0.23, 2.27, 35, BLUE)
        self.play(GrowFromCenter(brace), FadeIn(total), run_time=1.04)
        self.at("100 minus", lead=0.47)
        self.play(FadeOut(us), FadeOut(western), FadeOut(total), FadeOut(brace), run_time=0.46)
        whole = M("100%", 46, TEXT).move_to(at_xy(-3.31, 2.05))
        minus = M("− 96%", 46, BLUE).move_to(at_xy(-0.87, 2.05))
        equals = M("= 4%", 46, PURPLE).move_to(at_xy(1.48, 2.05))
        self.play(FadeIn(whole), run_time=0.52)
        self.at("minus 96")
        self.play(FadeIn(minus), run_time=0.62)
        rest = sign("4% rest of world", 3.75, -2.05, 32, PURPLE)
        leader = Line(at_xy(5.33, -1.51), at_xy(5.33, -1.76), color=PURPLE, stroke_width=4)
        self.at("just 4")
        self.play(FadeIn(equals), grow_fill(parts[2], LEFT), Create(leader), FadeIn(rest), run_time=0.65)
        self.finish()


def replication_tray():
    return plate(6.78, 4.79, TEAL, x=-2.53, y=-0.04, fill=0.13)


def replication_tiles(count=0):
    """One tile per original positive effect. Position within the grid is illustrative."""
    tiles = VGroup()
    for i in range(ORIGINALS):
        row, col = divmod(i, 11)
        color = GOLD if i < count else BLUE
        opacity = 0.91 if i < count else (0.29 if count else 0.76)
        tile = RoundedRectangle(width=0.44, height=0.37, corner_radius=0.052,
                                fill_color=color, fill_opacity=opacity, stroke_width=0)
        tiles.add(tile.move_to(at_xy(-2.53 + (col - 5) * 0.53, 1.90 - row * 0.48)))
    return tiles


class S10ReplicationMath(SpokenScene):
    def construct(self):
        world = bench("computed (Arnett 2008)")
        frame, bars = sample_outline(), sample_parts()
        self.add(world, frame, bars)
        tray, tiles = replication_tray(), replication_tiles()
        arrow = return_arrow(3.52, 0.18, 1.50, TEAL)
        topic = heading("Replication", TEAL)
        self.at("claims also need")
        self.play(FadeOut(bars), ReplacementTransform(frame, tray),
                  swap(world[1], scope_tag("computed (2015 benchmark)", size=26, color=TEXT), 1.00),
                  run_time=1.22)
        self.at("replication")
        self.play(Create(arrow), FadeIn(topic), run_time=0.97)
        self.at("repeating a study")
        self.play(Rotate(arrow, angle=TAU * 0.58, about_point=at_xy(3.52, 0.18)), run_time=2.33)
        year = sign("2015 benchmark", 3.52, 0.18, 32, TEAL)
        self.at("in 2015")
        self.play(FadeIn(year), run_time=0.8)
        self.at("retested 97 effects")
        self.play(LaggedStart(*[FadeIn(tile, shift=LEFT * 0.14) for tile in tiles],
                              lag_ratio=0.019), run_time=2.53)
        original = sign("97 positive originals", 3.65, -2.16, 30, BLUE)
        qualified = sign("35 met both criteria", 3.65, -1.98, 30, GOLD)
        self.play(FadeIn(original), run_time=0.48)
        self.at("35 met the cutoff")
        self.play(FadeOut(arrow), FadeOut(year), swap(original, qualified, 1.02),
                  LaggedStart(*[tile.animate.set_fill(GOLD if i < REPLICATED else BLUE,
                                                      opacity=0.91 if i < REPLICATED else 0.29)
                                for i, tile in enumerate(tiles)], lag_ratio=0.008), run_time=2.05)
        divide = M("35 ÷ 97", 53, TEXT).move_to(at_xy(2.98, 1.09))
        hundred = M("× 100", 51, TEXT).move_to(at_xy(2.98, 0.14))
        rate = M(f"≈ {100 * REPLICATED / ORIGINALS:.1f}%", 54, GOLD).move_to(at_xy(2.98, -0.91))
        self.at("35 divided by")
        self.play(FadeIn(divide, shift=UP * 0.15), run_time=1.07)
        self.at("times 100")
        self.play(FadeIn(hundred, shift=UP * 0.15), run_time=0.76)
        self.at("gives about")
        self.play(FadeIn(rate, shift=UP * 0.15), run_time=1.51)
        self.finish()


def effect_chart():
    axes = Plot(box=(1.05, 5.98, -1.88, 2.05), xr=(0, 5), yr=(0, 0.45),
                color=GREY, stroke=3)
    bars = VGroup()
    for x, effect, color in ((1.33, ORIGINAL_EFFECT, BLUE), (3.63, REPEATED_EFFECT, GOLD)):
        bottom = axes.pt(x, 0)
        top = axes.pt(x, effect)
        bar = Rectangle(width=1.82, height=top[1] - bottom[1], fill_color=color,
                        fill_opacity=0.82, stroke_width=0)
        bars.add(bar.move_to(bottom, aligned_edge=DOWN))
    return axes, bars


def sample_ring(x, y):
    c = at_xy(x, y)
    west_arc = Arc(radius=0.69, start_angle=PI / 2, angle=-TAU * WESTERN / 100,
                   arc_center=c, color=BLUE, stroke_width=15)
    world_arc = Arc(radius=0.69, start_angle=PI / 2 - TAU * WESTERN / 100,
                    angle=-TAU * (100 - WESTERN) / 100, arc_center=c, color=PURPLE, stroke_width=15)
    return VGroup(west_arc, world_arc)


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        world = bench("computed")
        tray, tiles = replication_tray(), replication_tiles(REPLICATED)
        self.add(world, tray, tiles)
        chart, bars = effect_chart()
        effect_title = heading("Average effect strength", BLUE)
        first_x, second_x = (bar.get_center()[0] for bar in bars)
        old = sign(f"{ORIGINAL_EFFECT:.3f}", first_x, 2.01, 33, BLUE)
        new = sign(f"{REPEATED_EFFECT:.3f}", second_x, 0.32, 33, GOLD)
        orig = sign("Original", first_x, -2.32, 28, BLUE)
        repeated = sign("Repeat", second_x, -2.32, 28, GOLD)
        self.at("average effect strength")
        self.play(Create(chart), FadeIn(effect_title), run_time=0.88)
        self.at("fell from")
        self.play(grow_fill(bars[0], DOWN), FadeIn(orig), run_time=1.03)
        self.play(FadeIn(old), run_time=0.46)
        self.at("to 0 .197")
        self.play(grow_fill(bars[1], DOWN), FadeIn(repeated), run_time=1.43)
        self.play(FadeIn(new), run_time=0.48)
        num = M(f"{REPEATED_EFFECT:.3f}", 40, GOLD).move_to(at_xy(-4.20, 0.55))
        den = M(f"÷ {ORIGINAL_EFFECT:.3f}", 40, BLUE).move_to(at_xy(-1.45, 0.55))
        half = M("≈ ½", 53, GOLD).move_to(at_xy(-2.76, -0.65))
        self.at("divide the new average")
        self.play(FadeOut(tiles), FadeIn(num), run_time=0.88)
        self.at("by the old")
        self.play(FadeIn(den), run_time=0.65)
        self.at("roughly half")
        self.play(FadeIn(half), run_time=0.45)
        scene_tag = scope_tag("schematic", size=26, color=TEXT)
        measure = gate(x=-0.80, y=0.32, height=3.56, closed=False)
        cloud = hunch_cloud(x=-4.39, y=0.23, width=2.45)
        ring = sample_ring(1.46, 0.92)
        gauge = dial(ValueTracker(REPLICATED / ORIGINALS), at_xy(3.64, 0.47),
                     radius=1.25, color=GOLD, fmt="{:.1f}%", size=30)
        self.at("updating earlier claims")
        self.play(*[FadeOut(o) for o in (tray, num, den, half, chart, bars, old, new, orig, repeated, effect_title)],
                  swap(world[1], scene_tag, 0.87), run_time=0.87)
        self.play(FadeIn(cloud), FadeIn(measure), run_time=0.63)
        self.at("repeat tests show")
        self.play(FadeIn(ring), FadeIn(gauge), run_time=0.79)
        loop = ArcBetweenPoints(at_xy(4.79, -1.01), at_xy(-3.08, -1.24), angle=-PI / 4,
                                color=GOLD, stroke_width=8).add_tip(tip_length=0.26)
        checked = plate(2.05, 1.64, GOLD, x=-4.39, y=0.23, fill=0.50)
        self.at("weaker effects")
        self.play(Create(loop), ReplacementTransform(cloud, checked), run_time=1.16)
        mark = check_mark(-4.39, 0.23, TEXT).scale(1.45)
        correction = heading("Self-correction", GOLD)
        self.at("self correction")
        self.play(FadeIn(correction), Create(mark), run_time=0.98)
        self.at("next multiple lenses")
        self.play(FadeOut(gauge), FadeOut(ring), FadeOut(loop), FadeOut(correction), run_time=0.51)
        silhouette = person(3.57, 0.10, 0.95, TEXT)
        lenses = VGroup(*[Circle(radius=0.99, color=c, fill_color=c, fill_opacity=0.14,
                                 stroke_width=5).move_to(at_xy(x, y))
                          for c, x, y in ((BLUE, 3.03, 0.58), (TEAL, 4.11, 0.58), (PURPLE, 3.57, -0.34))])
        self.play(FadeIn(silhouette), LaggedStart(*[Create(l) for l in lenses], lag_ratio=0.38),
                  run_time=2.31)
        self.finish()


class S12End(EndCard):
    LINE = "Psychology tests hunches with measurable claims\nand updates when evidence disagrees."
