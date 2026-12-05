"""Building Language: Rules, Input, and Timing.

Gold: biological readiness. Teal: social input and language signals.
Blue: rule layers. Green: rule-built output and demonstrated learning gains.
Coral: the copying account and no reliable gains. Purple: timing.
Grey: people, tracks, and axes. The same silhouette, tower, and ages
anchor the schematic throughout.
"""

from bp_parts import *

PURPLE = "#A888E0"
CORAL = RED
SLATE = "#273646"
PERSON = "#3B495C"
DIM_BLUE = "#345369"
BRAIN = "#624A29"
RUNG_NAMES = ("Phoneme", "Morpheme", "Syntax", "Semantics", "Pragmatics")
QUESTION = "Who learned the sound difference?"
AGE_LEFT, AGE_RIGHT, AGE_Y = -5.3, 5.25, -2.79


def point(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, size=32, color=TEXT):
    return T(text, size, color).move_to(point(x, y))


def panel(x, y, width, height, color=SLATE, edge=None):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.22,
        fill_color=color, fill_opacity=1,
        stroke_color=edge or color, stroke_width=2 if edge else 0,
    ).move_to(point(x, y))


def diagram_panel():
    return panel(3.81, 0.16, 5.1, 5.13).set_z_index(-2)


def bezier(start, segments, color, fill=None, width=3):
    path = VMobject(color=color, stroke_width=width)
    path.start_new_path(point(*start))
    for first, second, end in segments:
        path.add_cubic_bezier_curve_to(point(*first), point(*second), point(*end))
    if fill:
        path.close_path().set_fill(fill, opacity=1)
    return path


def profile():
    """A facing profile with a distinct forehead, nose, chin, and shoulders."""
    return bezier((-1.83, -2.44), [
        ((-1.82, -1.91), (-1.41, -1.61), (-0.85, -1.36)),
        ((-0.64, -1.22), (-0.64, -1.02), (-0.66, -0.82)),
        ((-1.23, -0.49), (-1.68, 0.1), (-1.66, 0.94)),
        ((-1.63, 1.93), (-0.93, 2.69), (0.07, 2.68)),
        ((1.13, 2.68), (1.56, 1.93), (1.48, 0.89)),
        ((1.47, 0.55), (1.5, 0.44), (1.76, 0.11)),
        ((1.93, -0.12), (1.88, -0.21), (1.55, -0.28)),
        ((1.51, -0.54), (1.46, -0.69), (1.23, -0.85)),
        ((1.12, -0.98), (0.95, -1.05), (0.63, -1.01)),
        ((0.53, -1.21), (0.6, -1.4), (0.8, -1.56)),
        ((1.28, -1.81), (1.57, -2.1), (1.59, -2.44)),
        ((0.89, -2.66), (-0.98, -2.67), (-1.83, -2.44)),
    ], GREY, PERSON)


def child():
    silhouette = profile().shift(LEFT * 4.62)
    brain = bezier((-1.18, 0.83), [
        ((-1.32, 1.39), (-0.98, 1.9), (-0.54, 1.93)),
        ((-0.34, 2.22), (0.18, 2.25), (0.39, 2.03)),
        ((0.8, 2.08), (1.11, 1.71), (1.04, 1.38)),
        ((1.19, 1.12), (1, 0.82), (0.77, 0.77)),
        ((0.63, 0.52), (0.2, 0.46), (0.02, 0.66)),
        ((-0.26, 0.51), (-0.76, 0.54), (-1.18, 0.83)),
    ], GOLD, BRAIN, 3.5).shift(LEFT * 4.62)
    folds = VGroup(
        bezier((-0.83, 1.62), [((-0.48, 1.77), (-0.29, 1.57), (-0.27, 1.33))], GOLD),
        bezier((0.02, 1.96), [((0.22, 1.79), (0.21, 1.51), (0.03, 1.39))], GOLD),
        bezier((0.73, 1.63), [((0.53, 1.59), (0.43, 1.37), (0.48, 1.12))], GOLD),
        bezier((-0.76, 0.93), [((-0.61, 1.18), (-0.43, 1.21), (-0.19, 1.13))], GOLD),
    ).shift(LEFT * 4.62)
    eye = Ellipse(width=0.16, height=0.09, color=TEXT, fill_opacity=1, stroke_width=0)
    eye.move_to(point(-3.4, 0.66))
    return VGroup(silhouette, brain, folds, eye), brain


def adult():
    silhouette = profile().flip(UP, about_point=ORIGIN).shift(RIGHT * 4.56)
    eye = Ellipse(width=0.16, height=0.09, color=TEXT, fill_opacity=1, stroke_width=0)
    eye.move_to(point(3.34, 0.66))
    return VGroup(silhouette, eye)


def speech_marks():
    return VGroup(*[
        Arc(radius=r, start_angle=0.90 * PI, angle=0.20 * PI,
            arc_center=point(2.72, -0.42), color=TEAL, stroke_width=7)
        for r in (0.55, 1.15, 1.83, 2.59, 3.48, 4.46)
    ])


def word(text, x, y, color=BLUE, size=40):
    fills = {BLUE: "#376379", GREEN: "#38633D", TEAL: "#2F616B", CORAL: "#663937",
             GOLD: "#614D2A", PURPLE: "#4D396C"}
    tile = boxed_label(text, color=color, size=size, pad=0.21, fill_opacity=1)
    tile[0].set_fill(fills[color], 1)
    return tile.move_to(point(x, y))


def hook_picture():
    head, _ = child()
    return (
        head, adult(), speech_marks(), word("feet", 1.58, 1.56, TEAL, 46),
        word("foots", -1.55, 1.56, GREEN, 46),
    )


def rule_tower(shown=0, active=None):
    rungs, names = VGroup(), VGroup()
    for i, name in enumerate(RUNG_NAMES):
        y = -1.68 + 0.99 * i
        rungs.add(panel(-0.92, y, 3.04, 0.77,
                        BLUE if active == i else DIM_BLUE if i < shown else SLATE,
                        BLUE if i < shown else DIM_BLUE))
        names.add(label(name, -0.92, y, 31, BG if active == i else TEXT).set_z_index(2))
    return rungs, names


def light_rung(scene, rungs, names, index, previous=None):
    animations = [rungs[index].animate.set_fill(BLUE, 1).set_stroke(BLUE, 2)]
    if previous is not None:
        animations += [rungs[previous].animate.set_fill(DIM_BLUE, 1),
                       names[previous].animate.set_color(TEXT)]
    scene.play(*animations, run_time=0.41)
    names[index].set_color(BG)
    scene.play(FadeIn(names[index]), run_time=0.29)


def clear_example(scene, *parts, run_time=0.34):
    scene.play(*(FadeOut(part) for part in parts), run_time=run_time)


def example_tile(text, x=3.81, y=0.5, color=BLUE, size=44):
    return word(text, x, y, color, size)


class S00Hook(SpokenScene):
    def construct(self):
        head, grownup, waves, feet, foots = hook_picture()
        unknown = label("?", -1.55, 1.56, 74, GREEN)
        self.add(head, scope_tag())
        self.at("where do words")
        self.play(FadeIn(grownup), FadeIn(unknown, shift=UP * 0.32), run_time=1.32)
        self.at("a toddler hears")
        self.play(LaggedStart(*(Create(arc) for arc in waves), lag_ratio=0.32), run_time=1.02)
        self.at("adults say feet")
        self.play(FadeIn(feet), run_time=0.44)
        self.at("yet says foots")
        self.play(swap(unknown, foots, run_time=0.69))
        self.at("why do people")
        timing = word("Later start", 0, 0.00, PURPLE, 38)
        self.play(FadeOut(waves), run_time=0.31)
        self.play(FadeIn(timing), run_time=0.49)
        self.at("score lower")
        score = label("Lower average\ngrammar scores?", 0, -2.25, 34)
        score_card = panel(0, -2.25, 4.42, 1.33, "#4D396C", PURPLE)
        link = Arrow(point(0, -0.79), point(0, -1.49), buff=0, stroke_width=7, color=PURPLE)
        self.play(GrowArrow(link), GrowFromEdge(score_card, UP), run_time=0.91)
        self.play(FadeIn(score), run_time=0.55)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Language Acquisition and Thought"
    TITLE = "Building Language: Rules, Input, and Timing"

    def construct(self):
        head, grownup, _, feet, foots = hook_picture()
        self.add(head, grownup, feet, foots, scope_tag())
        title = fit_text(self.TITLE, max_w=11.7, size=43, font=TITLE_FONT).move_to(point(-0.35, 3.31))
        waves = speech_marks()
        self.play(FadeIn(title), LaggedStart(*(Create(arc) for arc in waves), lag_ratio=0.26),
                  run_time=1.32)
        self.wait(max(0.07, self.narration_s - self.elapsed()))


class S02FiveLayersBottom(SpokenScene):
    def construct(self):
        head, grownup, waves, feet, foots = hook_picture()
        rungs, names = rule_tower()
        board = diagram_panel()
        self.add(head, grownup, waves, feet, foots)
        self.at("every human language")
        self.play(FadeOut(grownup, shift=RIGHT * 0.25), FadeOut(waves),
                  FadeOut(feet), FadeOut(foots), run_time=0.60)
        self.play(LaggedStart(*(GrowFromEdge(rung, DOWN) for rung in rungs), lag_ratio=0.48),
                  FadeIn(board), run_time=2.46)

        self.at("first phonemes")
        light_rung(self, rungs, names, 0)
        phoneme = example_tile("/b/", y=1.10, size=59)
        bat = word("bat", 3.81, -0.69, BLUE, 77)
        self.at("minimal speech units")
        self.play(FadeIn(phoneme), run_time=0.64)
        self.play(FadeIn(bat), run_time=0.48)
        self.at("swapping b for p")
        next_phoneme = example_tile("/p/", y=1.10, size=59)
        pat = word("pat", 3.81, -0.69, GREEN, 77)
        self.play(swap(phoneme, next_phoneme, run_time=1.02))
        self.at("turns bat into pat")
        self.play(swap(bat, pat, run_time=0.73))

        self.at("second morphemes")
        clear_example(self, next_phoneme, pat)
        light_rung(self, rungs, names, 1, previous=0)
        walk = example_tile("walk", 2.62, 0.75, size=53)
        ending = example_tile("-ed", 5.13, 0.75, size=53)
        self.at("smallest meaning units")
        self.play(FadeIn(walk), run_time=0.67)
        self.at("walk plus its past")
        plus = label("+", 3.92, 0.75, 33)
        self.play(FadeIn(plus), FadeIn(ending), run_time=0.40)
        walked = example_tile("walked", y=0.75, color=GREEN, size=75)
        clear_example(self, plus, run_time=0.22)
        self.play(walk.animate.shift(RIGHT * 0.17), ending.animate.shift(LEFT * 0.17), run_time=0.44)
        clear_example(self, walk, ending, run_time=0.22)
        self.play(FadeIn(walked, scale=0.85), run_time=0.49)

        self.at("third syntax", lead=0.42)
        clear_example(self, walked)
        light_rung(self, rungs, names, 2, previous=1)
        coach = word("coach", 2.15, 1.26, BLUE, 29)
        verb = label("thanked", 3.81, 1.26, 30, BLUE)
        goalie = word("goalie", 5.47, 1.26, BLUE, 29)
        roles = VGroup()
        for x, name in ((2.31, "Coach"), (5.31, "Goalie")):
            icon = VGroup(
                Circle(radius=0.27, color=GREY, fill_color=GREY, fill_opacity=1)
                .move_to(point(x, -0.50)),
                panel(x, -1.11, 0.98, 0.53, PERSON, GREY),
            )
            roles.add(VGroup(icon, label(name, x, -1.77, 28)))
        action = Arrow(point(2.92, -0.87), point(4.70, -0.87), buff=0, color=BLUE, stroke_width=11)
        reverse = Arrow(point(4.70, -0.87), point(2.92, -0.87), buff=0, color=BLUE, stroke_width=11)
        self.at("orders words")
        self.play(FadeIn(VGroup(coach, verb, goalie, roles)), GrowArrow(action), run_time=0.81)
        self.at("swapping coach and goalie")
        self.play(coach.animate.shift(UP * 0.77), goalie.animate.shift(DOWN * 0.78),
                  FadeOut(action), run_time=0.33)
        self.play(coach.animate.set_x(5.47), goalie.animate.set_x(2.15), run_time=0.69)
        self.play(coach.animate.set_y(1.26), goalie.animate.set_y(1.26), run_time=0.35)
        self.at("flips who thanked whom")
        self.play(GrowArrow(reverse), run_time=0.75)
        self.finish()


def clock_picture():
    face = Circle(radius=0.87, color=BLUE, fill_color="#376379", fill_opacity=1, stroke_width=4)
    face.move_to(point(3.81, -0.48))
    hands = VGroup(Line(face.get_center(), face.get_center() + UP * 0.57, color=BLUE, stroke_width=7),
                   Line(face.get_center(), face.get_center() + LEFT * 0.49, color=BLUE, stroke_width=7))
    return VGroup(face, hands), hands


def salt_table():
    table = panel(3.81, -1.30, 3.84, 0.76, PERSON, GREY)
    plate = Ellipse(width=1.43, height=0.48, color=GREY, stroke_width=5,
                    fill_color="#607286", fill_opacity=1).move_to(point(4.63, -1.28))
    shaker = VGroup(
        panel(3.55, -0.76, 0.61, 0.68, TEXT),
        panel(3.55, -0.365, 0.70, 0.21, GREY),
        *(Dot(point(x, -0.35), radius=0.027, color=BG) for x in (3.37, 3.55, 3.73)),
    )
    return VGroup(table, plate, shaker)


def sign_examples():
    p = lambda x, y: point(3.81 + x, 0.1 + y)
    hand = Polygon(*[p(x, y) for x, y in [
        (-0.49, -0.57), (-0.66, -0.03), (-0.49, 0.05), (-0.29, -0.13),
        (-0.26, 0.62), (-0.09, 0.68), (0.02, 0.08), (0.11, 0.78),
        (0.29, 0.76), (0.32, 0.08), (0.49, 0.56), (0.65, 0.49),
        (0.57, -0.30), (0.32, -0.63),
    ]], color=TEAL, fill_color="#28545F", fill_opacity=1, stroke_width=4)
    location = VGroup(Circle(radius=0.63, color=TEAL, stroke_width=4).move_to(p(0, 0)),
                      Circle(radius=0.34, color=TEAL, stroke_width=4).move_to(p(0, 0)),
                      Dot(p(0, 0), radius=0.11, color=TEAL))
    face = VGroup(Circle(radius=0.66, color=TEAL, stroke_width=4).move_to(p(0, 0)),
                  Line(p(-0.41, 0.29), p(-0.13, 0.36), color=TEAL, stroke_width=4),
                  Line(p(0.13, 0.36), p(0.41, 0.29), color=TEAL, stroke_width=4),
                  Dot(p(-0.23, 0.11), radius=0.06, color=TEAL),
                  Dot(p(0.23, 0.11), radius=0.06, color=TEAL),
                  ArcBetweenPoints(p(-0.31, -0.16), p(0.31, -0.16), angle=1.25,
                                   color=TEAL, stroke_width=4))
    movement = CurvedArrow(p(-0.69, -0.39), p(0.64, 0.39), angle=-1.15,
                           color=TEAL, stroke_width=5)
    return [VGroup(icon, label(name, 3.81, -1.18, 34)) for name, icon in
            zip(("Handshape", "Location", "Facial cue", "Movement"), (hand, location, face, movement))]


class S03FiveLayersTop(SpokenScene):
    def construct(self):
        head, _ = child()
        rungs, names = rule_tower(3, active=2)
        self.add(diagram_panel(), head, *rungs, *names[:3])
        self.at("fourth semantics")
        light_rung(self, rungs, names, 3, previous=2)
        ending = example_tile("-ed", y=1.11)
        self.at("gives literal meaning")
        self.play(FadeIn(ending), run_time=0.63)
        clock, hands = clock_picture()
        self.at("the past ending")
        self.play(GrowFromCenter(clock), run_time=0.68)
        self.at("marks earlier time")
        past = place_label(T("Past time", 33, BLUE), clock, dirs=(DOWN,), buff=0.34)
        self.play(Rotate(hands, angle=PI / 3.2, about_point=clock[0].get_center()), FadeIn(past), run_time=1.0)

        self.at("fifth pragmatics")
        clear_example(self, ending, clock, past)
        light_rung(self, rungs, names, 4, previous=3)
        table = salt_table()
        self.at("uses social context")
        self.play(GrowFromEdge(table, DOWN), run_time=1.05)
        self.at("at dinner")
        arc = ArcBetweenPoints(point(2.18, 0.21), point(3.1, -0.40), angle=-0.95,
                               color=TEAL, stroke_width=5)
        self.play(Create(arc), table[2].animate.shift(UP * 0.40), run_time=0.66)
        ask = label("Can you pass the salt?", 3.81, 1.03, 31, TEAL)
        self.at("can you pass")
        self.play(FadeIn(ask), run_time=0.55)
        polite = label("Polite request", 3.81, 1.03, 35, TEAL)
        self.at("a polite request")
        self.play(swap(ask, polite, run_time=0.85))

        self.at("sign languages stack")
        clear_example(self, polite, table, arc)
        names[4].set_color(TEXT)
        rungs[4].set_fill(DIM_BLUE, 1)
        sign_link = Arrow(point(0.96, -1.95), point(0.96, 2.62), buff=0, color=TEAL, stroke_width=5)
        self.play(GrowArrow(sign_link), run_time=1.10)
        self.play(FadeIn(label("Spoken and signed", 3.81, 1.83, 31, TEAL)), run_time=0.42)
        signs = sign_examples()
        self.at("hand shapes")
        self.play(FadeIn(signs[0]), run_time=0.40)
        for phrase, before, after in zip(("locations", "facial cues", "and movements"), signs, signs[1:]):
            self.at(phrase)
            self.play(swap(before, after, run_time=0.52))
        self.finish()


def framework_badges():
    return (
        label("Competing frameworks", 3.81, 2.12, 30),
        VGroup(panel(3.81, 0.78, 4.22, 1.27, "#663937"),
               label("B. F. Skinner", 3.81, 1.05, 30),
               label("Copy and reward", 3.81, 0.48, 33, CORAL)),
        VGroup(panel(3.81, -1.00, 4.22, 1.27, "#614D2A"),
               label("Noam Chomsky", 3.81, -0.73, 30),
               label("Built-in readiness", 3.81, -1.30, 33, GOLD)),
    )


def plural_tiles():
    return (example_tile("foot", 2.80, 0.48, size=47), example_tile("-s", 5.03, 0.48, size=47),
            example_tile("foots", y=0.48, color=GREEN, size=70))


def overgeneralization():
    return word("Overgeneralization", 3.81, -1.12, GREEN, 35)


class S04RulesNotCopying(SpokenScene):
    def construct(self):
        head, brain = child()
        rungs, names = rule_tower(5)
        self.add(diagram_panel(), head, *rungs, *names)
        compare, skinner, chomsky = framework_badges()
        self.at("how do children")
        self.play(LaggedStart(*(rung.animate.set_fill("#466478", 1) for rung in rungs), lag_ratio=0.37),
                  run_time=1.57)
        self.play(FadeIn(compare), run_time=0.69)
        self.at("skinner proposed")
        self.play(GrowFromEdge(skinner[0], LEFT), run_time=0.46)
        self.play(FadeIn(skinner[1]), run_time=0.29)
        self.at("rewards reinforce")
        self.play(FadeIn(skinner[2], shift=UP * 0.16), run_time=1.11)
        self.at("children copy")
        self.play(skinner[0].animate.set_fill("#79443E", 1), run_time=0.68)
        self.at("chomsky countered")
        self.play(GrowFromEdge(chomsky[0], LEFT), run_time=0.45)
        self.play(FadeIn(chomsky[1]), run_time=0.29)
        self.at("biological readiness")
        self.play(brain.animate.set_fill("#98743A", 1), FadeIn(chomsky[2]), run_time=1.36)

        self.at("the child added")
        clear_example(self, compare, skinner, chomsky)
        self.play(rungs[1].animate.set_fill(BLUE, 1), names[1].animate.set_color(BG),
                  run_time=0.45)
        foot, ending, foots = plural_tiles()
        self.play(FadeIn(foot), run_time=0.43)
        self.at("usual plural ending")
        self.play(FadeIn(ending), run_time=0.38)
        self.play(foot.animate.shift(RIGHT * 0.25), ending.animate.shift(LEFT * 0.24), run_time=0.55)
        clear_example(self, foot, ending, run_time=0.22)
        self.play(FadeIn(foots), run_time=0.48)
        self.at("the plural is feet")
        feet = example_tile("feet", y=-0.99, color=TEAL, size=57)
        irregular = label("Irregular plural", 3.81, -1.98, 29, TEAL)
        self.play(FadeIn(feet, shift=UP * 0.26), FadeIn(irregular), run_time=0.72)
        self.at("saying foots is", lead=-0.45)
        self.play(FadeOut(feet), FadeOut(irregular), run_time=0.45)
        self.at("is overgeneralization")
        self.play(FadeIn(overgeneralization()), run_time=0.64)
        self.finish()


def social_input():
    return VGroup(*[
        Arc(radius=r, start_angle=0.77 * PI, angle=0.46 * PI, arc_center=point(-2.52, -0.66),
            color=TEAL, stroke_width=4.5)
        for r in (0.18, 0.36, 0.52)
    ])


def input_to_rules(waves, entry_rung):
    edge = entry_rung.get_left()
    junction = edge + LEFT * 0.22
    first = ArcBetweenPoints(point(-3.58, 1.56), junction, angle=0.42, color=GOLD, stroke_width=5)
    second = ArcBetweenPoints(waves[0].get_start(), junction, angle=-0.12, color=TEAL, stroke_width=5)
    merge = Arrow(junction, edge + RIGHT * 0.23, color=TEAL, buff=0, stroke_width=5, tip_length=0.13)
    return VGroup(first, second, merge)


def age_axis():
    axis = Line(point(AGE_LEFT, AGE_Y), point(AGE_RIGHT, AGE_Y), color=GREY, stroke_width=3)
    tick = lambda x: Line(point(x, AGE_Y - 0.10), point(x, AGE_Y + 0.10), color=GREY, stroke_width=3)
    return VGroup(axis, tick(AGE_LEFT), tick(AGE_RIGHT))


def sound_token(x, y, pattern, ink):
    fills = {TEAL: "#35636E", "#729DA5": "#30434E", "#77E6EB": "#347F8B"}
    stamp = panel(x, y, 1.87, 1.17, fills[ink], ink)
    bars = VGroup(*[
        Line(point(x + dx, y - amplitude), point(x + dx, y + amplitude), color=ink, stroke_width=10)
        for dx, amplitude in zip(np.linspace(-0.48, 0.48, 5), pattern)
    ])
    return VGroup(stamp, bars)


class S05GuidingIdeaTuning(SpokenScene):
    def construct(self):
        head, brain = child()
        rungs, names = rule_tower(5, active=1)
        board = diagram_panel()
        _, _, foots = plural_tiles()
        old = overgeneralization()
        brain.set_fill("#98743A", 1)
        for i, rung in enumerate(rungs):
            if i != 1:
                rung.set_fill("#466478", 1)
        self.add(head, board, *rungs, *names, foots, old)
        self.at("both accounts are")
        compare, skinner, chomsky = framework_badges()
        clear_example(self, foots, old, run_time=0.26)
        self.play(FadeIn(compare), FadeIn(skinner), FadeIn(chomsky),
                  rungs[1].animate.set_fill("#466478", 1), names[1].animate.set_color(TEXT), run_time=0.82)
        self.at("are broad frameworks", lead=-0.67)
        clear_example(self, compare, skinner, chomsky, run_time=0.57)
        core_label = label("Biological readiness", 3.81, 1.15, 33, GOLD)
        input_label = word("Live social input", 3.81, -0.11, TEAL, 33)
        input_label[1].set_color(TEXT)
        waves = social_input()
        links = input_to_rules(waves, rungs[3])
        self.at("human brains pair")
        self.play(brain.animate.set_fill("#AE8640", 1), run_time=1.04)
        self.at("biological readiness")
        self.play(FadeIn(core_label), run_time=0.65)
        self.at("live social input")
        self.play(LaggedStart(*(Create(w) for w in waves), lag_ratio=0.35),
                  GrowFromEdge(input_label[0], LEFT), run_time=0.74)
        self.play(FadeIn(input_label[1]), run_time=0.34)
        self.at("to build rule governed")
        self.play(LaggedStart(*(Create(link) for link in links), lag_ratio=0.46), run_time=0.99)
        self.play(LaggedStart(*(AnimationGroup(rung.animate.set_fill(BLUE, 1),
                                               name.animate.set_color(BG))
                                for rung, name in zip(rungs, names)), lag_ratio=0.32),
                  run_time=1.19)

        self.at("around six to eight")
        clear_example(self, core_label, input_label, links, waves)
        age = age_axis()
        marker = Dot(point(-4.32, AGE_Y), radius=0.125, color=PURPLE)
        early = label("6 to 8 months", -4.32, -3.33, 30, PURPLE)
        later = label("10 to 12 months", -0.75, -3.33, 30, PURPLE)
        self.play(Create(age), FadeIn(marker), FadeIn(early), run_time=1.0)
        cells = ((2.70, 0.90), (4.92, 0.90), (2.70, -1.11), (4.92, -1.11))
        shapes = ((.10, .28, .13, .22, .09), (.20, .13, .30, .12, .16),
                  (.08, .16, .30, .19, .08), (.25, .11, .15, .17, .24))
        tokens = [sound_token(x, y, shape, TEAL) for (x, y), shape in zip(cells, shapes)]
        self.at("babies distinguish unfamiliar")
        self.play(LaggedStart(*(FadeIn(token) for token in tokens), lag_ratio=0.26), run_time=1.56)
        self.at("by 10 to 12")
        elapsed_age = Line(point(-4.32, AGE_Y), point(-0.75, AGE_Y), color=PURPLE, stroke_width=10)
        closer = ((2.78, -1.11), (4.84, -1.11))
        self.play(marker.animate.set_x(-0.75), Create(elapsed_age),
                  swap(early, later, run_time=1.16),
                  *(Transform(token, sound_token(*xy, shape, "#729DA5"))
                    for token, xy, shape in zip(tokens[2:], closer, shapes[2:])), run_time=1.16)
        self.at("unfamiliar sounds become")
        unfamiliar = label("Unfamiliar sounds", 3.81, -1.98, 28)
        self.play(*(Transform(token, sound_token(*xy, shape, "#729DA5"))
                    for token, xy, shape in zip(tokens[2:], closer,
                                                ((.12, .18, .22, .16, .12), (.13, .17, .21, .17, .13)))),
                  FadeIn(unfamiliar), run_time=1.65)
        self.at("tune to native sounds")
        tuned = label("Tuning to native sounds", 3.81, 2.01, 31, TEAL)
        self.play(*(Transform(token, sound_token(*xy, shape, "#77E6EB"))
                    for token, xy, shape in zip(tokens[:2], cells, shapes)),
                  FadeIn(tuned), run_time=1.15)
        self.finish()


TRACK_LABELS = ("Live speaker", "Recorded video", "Audio only")
TRACK_Y = (1.13, -0.13, -1.39)


def study_track(index, complete=True, emphasized=False):
    y = TRACK_Y[index]
    track = panel(2.04, y, 8.61, 0.93, "#526579" if emphasized else SLATE).set_z_index(-1)
    name = label(TRACK_LABELS[index], 0, y, 32)
    name.align_to(point(-1.88, y), LEFT)
    dots = VGroup(*[
        RoundedRectangle(width=0.28, height=0.52, corner_radius=0.065,
                         stroke_width=0, fill_color=GREY, fill_opacity=1 if complete else 0.24)
        .move_to(point(x, y))
        for x in np.linspace(1.70, 5.86, 12)
    ])
    return track, name, dots


def study_heading():
    return label("12 Mandarin sessions", 2.03, 2.18, 34)


def prediction_question():
    card = question_card(QUESTION, y=3.18, left=-1.96, size=37, color=TEXT, max_w=8.10)
    card.add_to_back(panel(1.82, 3.18, 8.14, 0.76, "#3B5368"))
    return card


def prediction_picture():
    head, _ = child()
    return (head, study_heading(), *(part for i in range(3) for part in study_track(i, emphasized=True)),
            prediction_question())


class S06PredictKuhl(SpokenScene):
    def construct(self):
        head, _ = child()
        waves = social_input()
        self.add(head)
        self.at("does live interaction")
        self.play(LaggedStart(*(Create(wave) for wave in waves), lag_ratio=0.52), run_time=1.68)
        self.at("in 2003", lead=0.65)
        age = label("9-month-olds", 2.04, 2.18, 34)
        self.play(FadeOut(waves), run_time=0.44)
        tracks = [study_track(i, complete=False) for i in range(3)]
        self.play(LaggedStart(*(GrowFromEdge(track[0], LEFT) for track in tracks), lag_ratio=0.37), run_time=1.24)
        self.at("nine month olds")
        self.play(FadeIn(age), run_time=0.59)
        self.at("english speaking homes")
        english = label("English-speaking homes", 2.04, 0.42, 34)
        # The cohort label sits above the tracks, before the exposure labels appear.
        self.play(swap(age, english.move_to(age), run_time=0.63))
        self.at("12 short mandarin sessions")
        title = study_heading()
        self.play(swap(english, title, run_time=0.65))
        self.play(*(FadeIn(dots) for _, _, dots in tracks), run_time=0.52)
        self.at("one group met")
        self.play(FadeIn(tracks[0][1]), run_time=0.67)
        self.at("live speakers reading")
        self.play(LaggedStart(*(AnimationGroup(*(row[2][i].animate.set_fill(opacity=1) for row in tracks))
                                for i in range(6)), lag_ratio=0.33), run_time=1.45)
        self.at("recorded video")
        self.play(FadeIn(tracks[1][1]), run_time=0.52)
        self.at("or audio")
        self.play(FadeIn(tracks[2][1]), run_time=0.53)
        self.at("from the same speakers")
        self.play(LaggedStart(*(AnimationGroup(*(row[2][i].animate.set_fill(opacity=1) for row in tracks))
                                for i in range(6, 12)), lag_ratio=0.37), run_time=1.50)
        self.at("who learned the sound")
        self.play(FadeIn(prediction_question()), run_time=0.66)
        self.at("sound difference", lead=0)
        self.play(*(track.animate.set_fill("#526579", 1) for track, _, _ in tracks),
                  rate_func=linear, run_time=1.57)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(*prediction_picture())
        self.wait(float(os.environ["KX_DURATION"]))


BAR_LEFT, BAR_WIDTH = -1.58, 5.60


def accuracy_row(name, y, color):
    title = label(name, 0, y + 0.56, 31, color).align_to(point(BAR_LEFT, y), LEFT)
    track = panel(BAR_LEFT + BAR_WIDTH / 2, y, BAR_WIDTH, 0.42, "#4B5766")
    value = ValueTracker(0)
    inner_width = BAR_WIDTH - 0.12
    fill = always_redraw(lambda: Rectangle(width=max(0.001, inner_width * value.get_value() / 100),
                                           height=0.30, fill_color=color, fill_opacity=1, stroke_width=0)
                         .move_to(point(BAR_LEFT + 0.06 + inner_width * value.get_value() / 200, y)))
    number = counter("{:.1f}%", value, point(5.24, y), size=32, color=color)
    return title, track, value, fill, number


class S08RevealKuhl(SpokenScene):
    def construct(self):
        head, title, *tracks, question = prediction_picture()
        self.add(head, title, *tracks, question)
        self.at("only the live group")
        self.play(FadeOut(question), FadeOut(title), *(FadeOut(t) for t in tracks[3:]),
                  tracks[0].animate.set_fill("#436749", 1), run_time=0.48)
        live_title, live_track, live_value, live_fill, live_number = accuracy_row("Live speaker", 0.75, GREEN)
        self.play(FadeOut(VGroup(*tracks[:3])), run_time=0.26)
        board = panel(2.04, 0.2, 8.61, 5.20).set_z_index(-2)
        self.play(FadeIn(board), FadeIn(live_title), FadeIn(live_track), run_time=0.65)

        self.at("their listening accuracy")
        heading = label("Listening accuracy", 2.04, 2.31, 34)
        self.play(FadeIn(heading), run_time=0.64)
        self.at("65 .7 percent", lead=1.15)
        self.add(live_fill, live_number)
        self.play(live_value.animate.set_value(65.7), run_time=1.0)
        english_title, english_track, english_value, english_fill, english_number = accuracy_row("English-only", -0.98, TEXT)
        self.at("subtract the english", lead=0.35)
        self.play(FadeIn(english_title), FadeIn(english_track), run_time=0.68)
        equation_live = label("65.7%", -1.16, -2.81, 31, GREEN)
        self.at("56 .7 percent", lead=1.05)
        self.add(english_fill, english_number)
        self.play(english_value.animate.set_value(56.7), FadeIn(equation_live), run_time=0.95)
        subtract = label("− 56.7%", 0.42, -2.81, 31)
        self.play(FadeIn(subtract), run_time=0.43)
        self.at("9 percentage points")
        difference = word("= 9 percentage points", 3.83, -2.81, GREEN, 31)
        difference[1].set_color(TEXT)
        self.play(GrowFromEdge(difference[0], LEFT), run_time=0.53)
        self.play(FadeIn(difference[1]), run_time=0.35)
        self.at("those two groups were small")
        counts = []
        for total, y, ink in ((10, 0.09, GREEN), (11, -1.67, GREY)):
            count = label(f"{total} infants", 0.26, y, 30)
            infants = VGroup(*(Dot(point(x, y), radius=0.105, color=ink)
                                for x in np.linspace(2.31, 5.78, 11)[:total]))
            counts.append(VGroup(count, infants))
        self.play(LaggedStart(*(FadeIn(count, shift=RIGHT * 0.30) for count in counts), lag_ratio=0.52),
                  run_time=1.50)

        self.at("video and audio")
        # These recordings have no reliable gain. The percentage bars are a separate comparison.
        for number in (live_number, english_number, live_fill, english_fill):
            number.clear_updaters()
        clear_example(self, live_title, live_track, live_number, live_fill,
                      english_title, english_track, english_number, english_fill,
                      equation_live, subtract, difference, heading, *counts, run_time=0.42)
        remaining = VGroup(*(part for i in (1, 2) for part in study_track(i)))
        self.play(FadeIn(remaining), run_time=0.40)
        no_gain = VGroup(panel(2.04, 1.30, 7.59, 0.96, "#663937", CORAL),
                         label("No reliable gain", 2.04, 1.30, 36, CORAL))
        self.at("no reliable gain")
        self.play(GrowFromEdge(no_gain[0], LEFT), run_time=0.49)
        self.play(FadeIn(no_gain[1]), run_time=0.31)
        self.at("live versus recorded comparison")
        qualifier = VGroup(panel(2.04, 1.30, 7.59, 1.44, "#405263"),
                           label("Live versus recorded", 2.04, 1.61, 35))
        self.play(swap(no_gain, qualifier, run_time=0.82))
        self.at("repeated directly", lead=0.45)
        self.play(FadeIn(label("Comparison not directly repeated", 2.04, 0.99, 30)), run_time=0.67)
        self.finish()


# Johnson and Newport's group means, in age order, from the lesson's Table 3.
# Their spacing and thickness only shape a schematic ribbon, with no numeric
# axes and no suggestion of a measured curve between groups.
GRAMMAR_MEANS = (269.3, 256.0, 235.9, 210.3)
RIBBON_STOPS = (0.0, 0.34, 0.64, 1.0)
RIBBON_Y = -0.12
RIBBON_FILL = "#7459A2"


def responsiveness(age):
    i = min(int(np.searchsorted(RIBBON_STOPS, age, side="right")) - 1, len(GRAMMAR_MEANS) - 2)
    lo, hi = RIBBON_STOPS[i:i + 2]
    t = (age - lo) / (hi - lo)
    share = t * t * (3 - 2 * t)
    score = interpolate(GRAMMAR_MEANS[i], GRAMMAR_MEANS[i + 1], share)
    return (score - GRAMMAR_MEANS[-1]) / (GRAMMAR_MEANS[0] - GRAMMAR_MEANS[-1])


def timing_ribbon(end=1.0, height=1.0, flare=0.0):
    top, bottom = [], []
    for age in np.linspace(0.0, end, 101):
        x = interpolate(AGE_LEFT, AGE_RIGHT, age)
        half_height = height * (0.32 + 1.54 * responsiveness(age))
        top.append(point(x, RIBBON_Y + half_height))
        bottom.append(point(x, RIBBON_Y - half_height))
    ink = interpolate_color(ManimColor(RIBBON_FILL), ManimColor("#9875C9"), flare)
    return Polygon(*top, *reversed(bottom), fill_color=ink, fill_opacity=1, stroke_width=0)


def age_labels():
    return VGroup(label("Childhood", AGE_LEFT, -3.28, 30),
                  label("Adulthood", 3.60, -3.28, 30))


def timing_frame():
    return (panel(-0.10, 0.14, 12.1, 5.26).set_z_index(-2),
            age_axis(), age_labels(), timing_ribbon(),
            label("Sensitive period", -0.17, 3.18, 43, PURPLE), scope_tag())


class S09SensitivePeriod(SpokenScene):
    def construct(self):
        board, axis, ages, _, heading, tag = timing_frame()
        end = ValueTracker(0.001)
        height = ValueTracker(0.61)
        flare = ValueTracker(0.0)
        ribbon = always_redraw(lambda: timing_ribbon(end.get_value(), height.get_value(), flare.get_value()))
        self.add(board, axis, ribbon)
        self.at("timing shapes grammar")
        self.play(FadeIn(ages), FadeIn(tag), end.animate.set_value(0.08), run_time=1.06)
        self.at("a sensitive period")
        self.play(end.animate.set_value(0.34), run_time=1.35)
        self.play(FadeIn(heading), run_time=0.59)
        self.at("when the brain responds")
        self.play(height.animate.set_value(1.0), flare.animate.set_value(1.0), run_time=1.48)
        self.at("strongly to input")
        response = label("Stronger response to input", -2.45, 2.20, 31, PURPLE)
        self.play(FadeIn(response), run_time=0.71)

        self.at("speech sounds and grammar")
        sounds = word("Speech sounds", -2.39, 2.20, TEAL, 29)
        grammar = word("Grammar", 1.00, 2.20, BLUE, 29)
        self.play(swap(response, sounds, run_time=0.76))
        self.play(FadeIn(grammar), run_time=0.63)
        self.at("both depend on timing")
        self.play(flare.animate.set_value(0.0), run_time=1.37)

        self.at("later starters often")
        clear_example(self, sounds, grammar)
        self.play(end.animate.set_value(0.71), rate_func=linear, run_time=1.39)
        self.at("lower scores on second language")
        score = VGroup(panel(0.07, 2.21, 6.40, 0.75, "#4D396C", PURPLE),
                       label("Later start, lower average scores", 0.07, 2.21, 31))
        self.play(GrowFromEdge(score[0], LEFT), run_time=0.83)
        self.play(FadeIn(score[1]), run_time=0.45)
        self.at("scores fit a gradual taper")
        self.play(FadeOut(score), end.animate.set_value(1.0), rate_func=linear, run_time=1.62)
        self.finish()


class S10ReturnAndHandoff(SpokenScene):
    def construct(self):
        board, axis, ages, ribbon, heading, tag = timing_frame()
        self.add(board, axis, ages, ribbon, heading, tag)
        head, brain = child()
        rungs, names = rule_tower(5)
        example_board = diagram_panel()
        foot, ending, foots = plural_tiles()
        self.at("toddlers invent foots")
        reduced = ribbon.copy().stretch(0.046, 1, about_point=point(0, RIBBON_Y)).shift(DOWN * 2.55)
        self.play(Transform(ribbon, reduced), FadeOut(board), FadeOut(heading),
                  FadeIn(head), FadeIn(rungs), FadeIn(names), FadeIn(example_board),
                  run_time=1.07)
        self.play(FadeIn(foots), run_time=0.40)
        self.at("applying rules")
        self.play(swap(foots, VGroup(foot, ending), run_time=0.69),
                  rungs[1].animate.set_fill(BLUE, 1), names[1].animate.set_color(BG))
        self.at("not merely copying")
        self.play(foot.animate.shift(RIGHT * 0.26), ending.animate.shift(LEFT * 0.24), run_time=0.52)
        clear_example(self, foot, ending, run_time=0.23)
        result = plural_tiles()[2]
        self.play(FadeIn(result), run_time=0.57)

        self.at("gives children a way")
        cards = VGroup(example_tile("foot", 2.89, 0.30), example_tile("-s", 4.85, 0.30))
        self.play(result.animate.shift(UP * 1.15), run_time=0.48)
        self.at("to build messages")
        made = label("A form the child\nhas never heard", 3.81, -0.38, 34)
        self.play(FadeIn(made), run_time=0.89)
        self.at("rules they've picked up")
        clear_example(self, made)
        self.play(FadeIn(cards, shift=DOWN * 0.20), run_time=0.65)

        self.at("biological readiness starts")
        clear_example(self, result, cards)
        self.play(brain.animate.set_fill("#997638", 1), run_time=1.20)
        ready = label("Biological readiness", 3.81, 1.18, 32, GOLD)
        self.play(FadeIn(ready), run_time=0.46)
        self.at("live people supply input")
        live = label("Live social input", 3.81, 0.11, 32, TEAL)
        waves = social_input()
        path = input_to_rules(waves, rungs[3])
        self.play(LaggedStart(*(Create(w) for w in waves), lag_ratio=0.22),
                  FadeIn(live), run_time=0.85)
        self.play(LaggedStart(*(Create(link) for link in path), lag_ratio=0.36),
                  rungs[1].animate.set_fill("#42677B", 1), names[1].animate.set_color(TEXT), run_time=0.67)
        self.at("gradual window favors")
        timing = label("Sensitive period", 3.81, -0.99, 32, PURPLE)
        self.play(ribbon.animate.set_fill("#9471C4", 1), FadeIn(timing),
                  LaggedStart(*(rung.animate.set_fill("#42677B", 1)
                                for i, rung in enumerate(rungs) if i != 1), lag_ratio=0.22),
                  run_time=1.43)
        self.finish()


class S11End(EndCard):
    LINE = "Biological readiness and live social input build language across sensitive periods."
