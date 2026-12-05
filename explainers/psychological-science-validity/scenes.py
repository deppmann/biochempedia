"""What Makes a Fair Test? A schematic hallway and its timing records.

Color map: BLUE for old-age words, GOLD for neutral words, TEAL for timing
and recorded evidence, RED for bias and confounds, TEXT for people and
shared procedures, and GREY and slate for the hallway.
"""

from bp_parts import *


START_X = -4.65
FINISH_X = 4.7
FLOOR_Y = -1.55
CARD_X = 2.8
CARD_Y = 0.15
CARD_W = 3.55
CARD_H = 1.32
COIN_W = 1.06
COIN_EDGE = 0.22
WALL = "#171E2B"
FLOOR = "#344258"
EDGE = "#576980"
PAPER = "#29364A"
QUESTION = "Would another flip help?"


def point(x, y):
    return np.array([x, y, 0.0])


def panel(x, y, w, h, edge=EDGE, fill=PAPER, stroke=2.4):
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.16, stroke_color=edge,
        stroke_width=stroke, fill_color=fill, fill_opacity=1,
    ).move_to(point(x, y))


def label(text, x, y, color=TEXT, size=34):
    return T(text, size, color).move_to(point(x, y))


def hallway(show_finish_mark=True):
    """A fixed doorway, card rack, start mark and timing threshold."""
    wall = Rectangle(width=13.24, height=6.8, stroke_width=0,
                     fill_color=WALL, fill_opacity=1)
    floor = Polygon(
        point(-6.6, -1.43), point(6.6, -1.43), point(6.6, -3.4), point(-6.6, -3.4),
        stroke_width=0, fill_color=FLOOR, fill_opacity=1,
    )
    door = panel(-5.85, 0.04, 1.22, 3.20, EDGE, "#222D40")
    inset = panel(-5.85, 0.04, 0.92, 2.86, "#374760", "#131A27", stroke=1.8)
    rack = VGroup(
        panel(-5.02, -0.97, 0.74, 0.63, EDGE, "#222D40"),
        *[Line(point(x, -1.14), point(x, -0.80), color=EDGE, stroke_width=2)
          for x in (-5.20, -4.84)],
    )
    marks = VGroup(Line(point(START_X, -1.45), point(START_X + 0.4, -2.68),
                        color=GREY, stroke_width=5))
    if show_finish_mark:
        marks.add(Line(point(FINISH_X, -1.45), point(FINISH_X + 0.4, -2.68),
                       color=TEAL, stroke_width=5))
    return VGroup(wall, floor, door, inset, rack, marks).set_z_index(-5)


def person(x, y=FLOOR_Y, scale=1, phase=0, turn=1):
    """A single schematic stride pose, anchored where the foot meets the floor."""
    stride = 0.35 * np.sin(phase)
    lift = 0.15 * np.cos(phase)
    head = Circle(radius=0.22, stroke_width=0, fill_color=TEXT, fill_opacity=1)
    head.move_to(point(0.06 * turn, 1.73))
    trunk = Line(point(-0.03, 0.92), point(0.04 * turn, 1.37),
                 color=TEXT, stroke_width=19)
    limbs = VGroup(
        VMobject(color=TEXT, stroke_width=6).set_points_as_corners([
            point(-0.04, 0.98), point(-0.04 - stride * 0.56, 0.51),
            point(-0.07 - stride, max(0, -lift)),
        ]),
        VMobject(color=TEXT, stroke_width=7).set_points_as_corners([
            point(0.03, 0.98), point(0.04 + stride * 0.60, 0.48),
            point(0.08 + stride, max(0, lift)),
        ]),
        VMobject(color=TEXT, stroke_width=7).set_points_as_corners([
            point(0.01, 1.34), point(-stride * 0.49, 1.04),
            point(-stride * 0.66 + 0.11 * turn, 0.84),
        ]),
    )
    return VGroup(limbs, trunk, head).scale(scale, about_point=ORIGIN).shift(point(x, y))


def walk(walker, start, end, duration, steps=2, scale=1):
    def stride(mob, alpha):
        x = interpolate(start, end, alpha)
        mob.become(person(x, scale=scale, phase=TAU * steps * alpha))

    return UpdateFromAlphaFunc(walker, stride, run_time=duration, rate_func=linear)


def card(text, color, x, y=CARD_Y, height=CARD_H):
    return boxed_label(text, color, size=36, min_size=32, pad=0.28,
                       box=(CARD_W, height), fill_opacity=0.15).move_to(point(x, y))


def card_back(x, y, width=CARD_W, height=CARD_H):
    back = panel(x, y, width, height, GREY, PAPER)
    fold = Line(point(x - width * 0.31, y), point(x + width * 0.31, y),
                color=EDGE, stroke_width=3)
    return VGroup(back, fold)


def condition_cards():
    return card("Old-age words", BLUE, -CARD_X), card("Neutral words", GOLD, CARD_X)


def instruction_sheet():
    sheet = boxed_label("Shared instructions", TEXT, size=36, box=(5.0, 0.86),
                        pad=0.25, fill_opacity=0.10).move_to(point(0, 2.05))
    branches = VMobject(color=GREY, stroke_width=3).set_points_as_corners([
        point(-CARD_X, 1.04), point(-CARD_X, 1.38),
        point(CARD_X, 1.38), point(CARD_X, 1.04),
    ])
    return VGroup(sheet, branches)


def changed_instructions():
    return boxed_label("Different instructions", RED, size=32, box=(4.35, 0.88),
                       pad=0.26, fill_opacity=0.18).move_to(point(CARD_X, 1.51))


def original_instructions():
    return boxed_label("Original instructions", TEXT, size=32, box=(4.35, 0.88),
                       pad=0.26, fill_opacity=0.10).move_to(point(-CARD_X, 1.51))


def coin(x=0, y=0.15, edge=False):
    face = Ellipse(width=COIN_EDGE if edge else COIN_W, height=1.25, stroke_width=3,
                   stroke_color=GOLD, fill_color="#AB793E", fill_opacity=1)
    return face.move_to(point(x, y))


def flip(mob, times=2, end_edge=False, height=0.64):
    center = mob.get_center()
    width = mob.width

    def turn(obj, alpha):
        start = np.arccos(np.clip(width / COIN_W, 0, 1))
        end = TAU * times + (np.arccos(COIN_EDGE / COIN_W) if end_edge else 0)
        w = max(COIN_EDGE, COIN_W * abs(np.cos(interpolate(start, end, alpha))))
        obj.stretch_to_fit_width(w).move_to(center + UP * height * np.sin(PI * alpha))

    return UpdateFromAlphaFunc(mob, turn, rate_func=linear)


def predict_question():
    question = question_card(QUESTION, y=3.04, color=TEXT, size=47)
    return question.move_to(point(0, 3.04))


def stopwatch(x, y, radius=1.06):
    center = point(x, y)
    face = Circle(radius=radius, stroke_color=TEAL, stroke_width=5,
                  fill_color="#18323D", fill_opacity=1).move_to(center)
    crown = RoundedRectangle(width=0.46 * radius, height=0.24 * radius,
                             corner_radius=0.05, color=TEAL, stroke_width=0,
                             fill_color=TEAL, fill_opacity=1)
    crown.next_to(face, UP, buff=0.09 * radius)
    return VGroup(face, crown)


def timer_hand(x, y, radius=0.68):
    return Line(point(x, y), point(x, y + radius), color=TEAL, stroke_width=5)


def procedure_strip():
    track = panel(0, 1.65, 11.1, 2.10, EDGE, WALL)
    words = card("Word task", BLUE, -2.9, 1.25, height=0.98)
    timer = stopwatch(2.9, 1.46, 0.74)
    return track, words, timer


def timing_gates(reveal=False):
    gates = VGroup()
    beams = VGroup()
    for x in (START_X, FINISH_X):
        gates.add(panel(x, -1.08, 0.26, 1.16, TEAL, "#19333C"))
        if reveal:
            beams.add(Line(point(x, -0.75), point(x + 0.54, -2.37),
                           color=TEAL, stroke_width=5))
    return gates, beams


def averages():
    """The same arithmetic layout for both historical group comparisons."""
    board = TwoPanel("Old-age average", "Neutral average", top=2.75,
                     bottom=-0.15, gap=1.40, width=11.38, size=37)
    for frame, fill in ((board.left_frame, "#203746"), (board.right_frame, "#39332C")):
        frame.set_fill(fill, opacity=1)
    minus = label("−", 0, 1.05, size=57)
    return board, minus


def timing_result(old, neutral, detail=None):
    old_age = M(f"{old:.2f} s", 62, BLUE).move_to(point(-3.195, 1.02))
    control = M(f"{neutral:.2f} s", 62, GOLD).move_to(point(3.195, 1.02))
    difference = old - neutral
    sign = "+" if difference >= 0 else "−"
    suffix = f"   {detail}" if detail else ""
    delta = boxed_label(f"{sign}{abs(difference):.2f} s{suffix}", TEAL, size=47,
                        min_size=36, box=(5.4, 0.84)).move_to(point(0, -0.81))
    return old_age, control, delta


def cup(x, y, color=GREY):
    return Polygon(point(x - 1.16, y + 1.22), point(x + 1.16, y + 1.22),
                   point(x + 0.75, y - 1.22), point(x - 0.75, y - 1.22),
                   stroke_color=color, stroke_width=4,
                   fill_color="#6B5435" if color == GOLD else "#425671", fill_opacity=1)


class S00Hook(SpokenScene):
    def construct(self):
        world = hallway()
        walker = person(START_X)
        back = card_back(-2.9, 1.64)
        bingo = card("bingo", BLUE, -2.9, 1.64)
        timer = stopwatch(FINISH_X, 1.42, 0.88)
        self.add(world, walker, back)
        self.at("can words")
        self.play(Succession(back.animate.stretch_to_fit_width(0.14),
                             FadeOut(back, run_time=0.10),
                             GrowFromCenter(bingo, run_time=0.28)),
                  walk(walker, START_X, -1.2, 2.65, steps=2),
                  FadeIn(timer, run_time=0.55))
        self.at("in 1996")
        year = label("1996", 0.9, 2.57, size=44)
        self.play(FadeIn(year, shift=UP * 0.14), run_time=0.65)
        self.at("unscrambled sentences")
        old = card("Old-age words", BLUE, -2.9, 1.64)
        self.play(swap(bingo, old, 1.15))
        self.at("walked down a hallway")
        self.play(walk(walker, -1.2, FINISH_X, 2.12, steps=3))
        self.at("those given old age words")
        self.play(FadeOut(year), old.animate.shift(DOWN * 0.90), run_time=0.70)
        self.at("took longer")
        result = label("Reported slower", 2.55, 2.74, BLUE, 33)
        self.play(FadeIn(result, shift=UP * 0.14), run_time=0.93)
        self.at("neutral words")
        neutral = card("Neutral words", GOLD, 0.98, 0.74)
        self.play(FadeIn(neutral, shift=RIGHT * 0.35), run_time=0.90)
        self.finish()


class S01Title(TitleCard):
    TITLE = "What Makes a Fair Test?"
    LESSON = "Psychology as Science: Design, Control and Validity"

    def construct(self):
        walker = person(4.36)
        carried = card_back(4.99, -0.46, width=0.43, height=0.29)
        carried[0].set_fill(BLUE, opacity=1).set_stroke(BLUE)
        title = fit_text(self.TITLE, size=64, color=TEXT, font=TITLE_FONT, min_size=48)
        title.move_to(point(0, 1.43))
        self.add(hallway(), walker, carried)
        self.play(FadeIn(title, run_time=0.45),
                  walk(walker, 4.36, 5.93, 2, steps=1),
                  carried.animate(run_time=2, rate_func=linear).shift(RIGHT * 1.57))


class S02Measure(SpokenScene):
    def construct(self):
        track, words, fixed_timer = procedure_strip()
        timer_y = 1.42
        timer = stopwatch(FINISH_X, timer_y, 0.88)
        task = card("Old-age words", BLUE, -3.08, 1.36)
        walker = person(START_X)
        tiles = VGroup(*[
            boxed_label(letter, BLUE, size=30, box=(0.55, 0.60), pad=0.07)
            for letter in "bingo"
        ])
        for tile, x, y in zip(tiles, (-4.6, -3.14, -3.87, -2.41, -1.68),
                              (1.51, 2.04, 0.58, 1.13, 1.45)):
            tile.move_to(point(x, y))

        self.add(hallway(), task, timer)
        self.at("researchers predicted")
        self.play(FadeOut(task, shift=UP * 0.24), run_time=0.51)
        self.play(LaggedStart(*[FadeIn(tile, shift=UP * 0.22) for tile in tiles],
                              lag_ratio=0.22), run_time=2.4)
        self.at("a specific prediction")
        self.play(FadeIn(walker, shift=RIGHT * 0.25), run_time=0.65)
        self.play(walk(walker, START_X, -1.0, 2.06, steps=2))
        self.at("a hypothesis")
        hyp = label("Hypothesis", 0, 2.91, size=43)
        self.play(FadeIn(hyp, shift=UP * 0.14), run_time=1.2)
        self.at("operational definitions")
        op = label("Operational definitions", 0, 2.91, size=43)
        self.play(swap(hyp, op, 1.0), FadeOut(walker), run_time=1.0)
        self.play(FadeIn(walker, shift=RIGHT * 0.20), run_time=0.72)
        self.at("the word task")
        self.play(tiles[1].animate.set_x(-3.83), tiles[2].animate.set_x(-3.12), run_time=0.58)
        self.play(*[tile.animate.move_to(point(-4.54 + 0.71 * i, 1.36))
                    for i, tile in enumerate(tiles)], run_time=0.66)
        self.at("the timer measures")
        hand = timer_hand(FINISH_X, timer_y, 0.56)
        self.add(hand)
        self.play(walk(walker, START_X, FINISH_X, 1.03, steps=3),
                  Rotate(hand, 1.58 * PI, about_point=point(FINISH_X, timer_y)))
        self.at("outcome")
        self.play(FadeOut(tiles), FadeOut(op), run_time=0.27)
        self.play(FadeIn(track), FadeIn(words, shift=RIGHT * 0.28),
                  ReplacementTransform(timer, fixed_timer), FadeOut(hand), FadeOut(walker),
                  run_time=0.64)
        self.remove(track, words, fixed_timer)
        self.add(track, words, fixed_timer)
        self.finish()


class S03Construct(SpokenScene):
    def construct(self):
        track, words, timer = procedure_strip()
        walker = person(START_X)
        pivot = timer[0].get_center()
        hand = timer_hand(pivot[0], pivot[1], radius=0.46)
        self.add(hallway(), track, words, timer, walker)
        self.at("another team")
        self.add(hand)
        self.play(walk(walker, START_X, FINISH_X, 3.07, steps=4),
                  Rotate(hand, 1.58 * PI, about_point=pivot), run_time=3.07)
        self.at("whether the words")
        idea = card("Ideas about aging?", BLUE, -2.9, height=words.box.height).move_to(words)
        self.play(FadeOut(walker), swap(words, idea, 1.40), run_time=1.4)
        self.at("a separate question")
        time = label("Walking time", 2.35, -0.60, TEAL, 34)
        measure = VGroup(timer, hand)
        self.play(measure.animate.scale(1.10).shift(LEFT * 0.55 + UP * 0.06), run_time=1.16)
        self.play(FadeIn(time, shift=UP * 0.15), run_time=0.66)
        self.at("construct validity")
        bracket = VMobject(color=TEXT, stroke_width=3).set_points_as_corners([
            point(-4.68, 1.89), point(-4.68, 2.02),
            point(-1.12, 2.02), point(-1.12, 1.89),
        ])
        validity = place_label(T("Construct validity", 35, TEXT), bracket,
                               dirs=(UP,), buff=0.10)
        self.play(Create(bracket), run_time=1.15)
        self.play(FadeIn(validity), run_time=1.05)
        self.at("capture the idea")
        self.play(idea.box.animate.set_fill(BLUE, opacity=0.26), run_time=1.48)
        self.finish()


class S04Design(SpokenScene):
    def construct(self):
        walker = person(START_X)
        observed = Dot(point(START_X, 0.77), radius=0.15, color=TEAL)
        self.add(hallway(), walker)
        self.at("watching people walk")
        self.play(FadeIn(observed), run_time=0.31)
        self.play(walk(walker, START_X, 2.55, 2.92, steps=3),
                  observed.animate(rate_func=linear).shift(RIGHT * 7.2), run_time=2.92)
        self.at("when two measurements")
        record = panel(0, 0.70, 11.9, 3.85, EDGE, WALL)
        left = card("Word exposure", BLUE, -2.96, 0.30)
        right = card("Walking time", TEAL, 2.96, 0.30)
        self.play(FadeOut(walker), FadeOut(observed), FadeIn(record), run_time=0.45)
        self.play(FadeIn(left, shift=RIGHT * 0.26), FadeIn(right, shift=RIGHT * 0.26),
                  run_time=1.35)
        self.at("that's a correlation")
        bracket = VMobject(color=TEXT, stroke_width=3).set_points_as_corners([
            point(-2.96, 1.10), point(-2.96, 1.49),
            point(2.96, 1.49), point(2.96, 1.10),
        ])
        corr = label("Schematic correlation", 0, 1.99, size=35)
        self.play(Create(bracket), FadeIn(corr, shift=UP * 0.12), run_time=0.95)
        self.at("leaves the cause open")
        unknown = label("Cause?", 0, -0.72, size=35)
        self.play(FadeIn(unknown, shift=UP * 0.15), run_time=1.5)
        old, neutral = condition_cards()
        left_back = card_back(-CARD_X, CARD_Y)
        right_back = card_back(CARD_X, CARD_Y)
        self.at("an experiment tests")
        self.play(FadeOut(VGroup(bracket, corr, unknown)), FadeOut(record),
                  FadeOut(left), FadeOut(right), run_time=0.42)
        self.add(left_back, right_back)
        self.at("changing which words")
        self.play(left_back.animate.stretch_to_fit_width(0.16),
                  right_back.animate.stretch_to_fit_width(0.16), run_time=0.44)
        self.remove(left_back, right_back)
        self.play(GrowFromCenter(old.box), GrowFromCenter(neutral.box), run_time=0.46)
        self.play(FadeIn(old.label), FadeIn(neutral.label), run_time=0.52)
        self.finish()


class S05Comparison(SpokenScene):
    def construct(self):
        old, neutral = condition_cards()
        sheet = instruction_sheet()
        chance = coin()
        self.add(hallway(), old)
        self.at("the control group")
        self.play(FadeIn(neutral, shift=LEFT * 0.50), run_time=1.65)
        control = label("Control group", CARD_X, -1.01, GOLD, 31)
        self.play(FadeIn(control, shift=UP * 0.15), run_time=0.82)
        self.at("a matched comparison")
        self.play(FadeOut(control), FadeIn(sheet[0], shift=DOWN * 0.24), run_time=1.25)
        self.at("the instructions and")
        self.play(Create(sheet[1]), run_time=1.20)
        self.at("hallway the same")
        first, last = person(-2.55, -2.79, 0.64), person(2.55, -2.79, 0.64)
        self.play(FadeIn(first, shift=RIGHT * 0.27), FadeIn(last, shift=RIGHT * 0.27),
                  run_time=1.05)
        self.at("random assignment")
        self.play(FadeIn(chance, shift=UP * 0.18), run_time=0.62)
        self.at("uses chance")
        self.play(flip(chance), first.animate.shift(LEFT * 0.68),
                  last.animate.shift(RIGHT * 0.68), run_time=1.82)
        self.at("tends to balance")
        third = person(-0.53, -2.79, 0.64)
        fourth = person(0.53, -2.79, 0.64)
        self.add(third, fourth)
        self.play(third.animate.shift(LEFT * 1.52), fourth.animate.shift(RIGHT * 1.52),
                  run_time=1.68)
        self.at("though chance can")
        example = label("Possible uneven mix", 0, -3.14, size=31)
        self.play(flip(chance, times=1), fourth.animate.shift(LEFT * 2.97),
                  FadeIn(example, shift=UP * 0.10), run_time=1.83)
        self.play(FadeOut(VGroup(first, last, third, fourth, example), shift=RIGHT * 0.65),
                  run_time=0.71)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        old, neutral = condition_cards()
        sheet = instruction_sheet()
        original = original_instructions()
        tab = changed_instructions()
        chance = coin()
        question = predict_question()
        timer = stopwatch(FINISH_X, -2.12, 0.85)
        self.add(hallway(), old, neutral, sheet, chance)
        self.at("a fair test")
        self.play(FadeIn(timer, shift=LEFT * 0.55), run_time=0.82)
        self.at("measures the intended idea")
        self.play(timer.animate.shift(LEFT * 4.70), run_time=1.95)
        self.at("keeps other causes")
        self.play(sheet[1].animate.set_stroke(TEXT, width=4.0), run_time=1.63)
        self.at("suppose the neutral group")
        self.play(FadeOut(timer), FadeOut(sheet), run_time=0.67)
        self.play(FadeIn(original, shift=LEFT * 0.45), run_time=0.72)
        self.at("different instructions")
        self.play(FadeIn(tab, shift=LEFT * 0.42), run_time=1.43)
        self.at("could flipping the coin")
        self.play(flip(chance, times=2, end_edge=True, height=1.60), run_time=2.43)
        self.at("comparison fair", lead=-0.32)
        self.play(FadeIn(question, shift=UP * 0.60, rate_func=linear), run_time=1.51)
        self.finish()


class S07Think(NarratedScene):
    def construct(self):
        self.add(hallway(), *condition_cards(), original_instructions(), changed_instructions(),
                 coin(edge=True), predict_question())
        self.wait(self.narration_s)


class S08Confounds(SpokenScene):
    def construct(self):
        old, neutral = condition_cards()
        original = original_instructions()
        tab = changed_instructions()
        chance = coin(edge=True)
        left = person(-CARD_X, -2.70, 0.69)
        right = person(CARD_X, -2.70, 0.69)
        self.add(hallway(), old, neutral, original, tab, chance, left, right)
        self.at("the new groups")
        self.play(flip(chance, times=1), left.animate(path_arc=0.28).shift(RIGHT * 2 * CARD_X),
                  right.animate(path_arc=0.28).shift(LEFT * 2 * CARD_X), run_time=2.23)
        self.at("that's a confound")
        confound = label("Confound", 0, 2.97, RED, 46)
        timer = stopwatch(0, -0.74, 0.94)
        self.play(FadeOut(left), FadeOut(right), FadeOut(chance), FadeIn(confound),
                  run_time=0.75)
        self.play(FadeIn(timer, shift=UP * 0.75), run_time=1.80)
        self.at("alongside the words")
        word_path = Arrow(point(2.18, -0.71), point(1.11, -0.86), buff=0.03,
                          color=GOLD, stroke_width=7)
        inst_path = Arrow(point(0.43, 1.52), point(0.13, 0.66), buff=0.04,
                          color=RED, stroke_width=7)
        self.play(GrowArrow(word_path), neutral.box.animate.set_fill(GOLD, opacity=0.33),
                  run_time=1.48)
        self.at("either could change")
        self.play(GrowArrow(inst_path), tab.box.animate.set_fill(RED, opacity=0.37),
                  run_time=1.10)
        marks = VGroup(label("?", -0.31, 0.63, RED, 29), label("?", 1.23, -1.30, GOLD, 29))
        self.play(FadeIn(marks), run_time=0.65)
        self.at("internal validity")
        self.play(FadeOut(VGroup(marks, word_path, inst_path, original, tab, confound)),
                  neutral.box.animate.set_fill(GOLD, opacity=0.15), run_time=0.69)
        shared = instruction_sheet()
        valid = label("Internal validity", 0, 3.03, size=46)
        self.play(FadeIn(shared[0], shift=DOWN * 0.26), run_time=0.78)
        self.play(Create(shared[1]), FadeIn(valid, shift=UP * 0.12), run_time=1.03)
        self.at("the factor we changed")
        self.play(old.box.animate.set_stroke(BLUE, width=5),
                  neutral.box.animate.set_stroke(GOLD, width=5), run_time=1.41)
        self.finish()


class S09Expectations(SpokenScene):
    def construct(self):
        staff = person(-3.66, -1.55, 1.72)
        walker = person(-0.64, -1.55, 1.49)
        words = card_back(-2.73, 0.10, 0.75, 0.5)
        words[0].set_stroke(BLUE).set_fill("#264457", opacity=1)
        hint = boxed_label("Study hint", RED, size=33, box=(3.08, 0.89),
                           pad=0.25, fill_opacity=0.15).move_to(point(-2.52, 2.34))
        self.add(hallway(), staff, walker, words)
        self.at("hints about the study")
        self.play(words.animate.move_to(point(-1.30, 0.10)), run_time=1.19)
        self.play(FadeIn(hint, shift=RIGHT * 0.33), run_time=0.87)
        self.at("act the part")
        self.play(Transform(walker, person(-0.64, -1.55, 1.49, phase=-0.9, turn=-1)),
                  run_time=0.97)
        self.at("demand characteristics")
        demand = boxed_label("Demand characteristics", TEXT, size=37, box=(5.65, 0.99),
                             pad=0.30).move_to(point(1.53, 2.34))
        demand.box.set_stroke(RED).set_fill("#683A43", opacity=1)
        self.play(swap(hint, demand, 1.45))
        self.at("if expectations affect")
        self.play(FadeOut(VGroup(demand, words)), run_time=0.56)
        timer = stopwatch(4.30, 2.25, 0.70)
        finger = Line(point(5.08, 3.31), point(4.54, 3.19), color=RED, stroke_width=17)
        self.play(FadeIn(timer, shift=LEFT * 0.62), FadeIn(finger, shift=LEFT * 0.38),
                  staff.animate.shift(RIGHT * 1.41), run_time=1.25)
        self.at("a researcher clicks")
        self.play(walk(walker, -0.64, FINISH_X, 1.43, steps=3, scale=1.49),
                  finger.animate.shift(LEFT * 0.20 + DOWN * 0.12), run_time=1.43)
        self.at("experimenter expectancy bias")
        bias = label("Experimenter expectancy bias", -0.98, 2.85, RED, 39)
        self.play(FadeIn(bias, shift=UP * 0.13), run_time=1.11)
        self.play(FadeOut(finger, shift=RIGHT * 0.17), run_time=0.63)
        self.finish()


class S09bBlinding(SpokenScene):
    def construct(self):
        old, neutral = condition_cards()
        left = card_back(-CARD_X, CARD_Y)
        right = card_back(CARD_X, CARD_Y)
        participant = person(-CARD_X, -2.44, 0.78)
        staff = person(0, -2.44, 0.78)
        scorer = person(4.7, -2.44, 0.78)
        record = stopwatch(4.70, 1.94, 0.74)
        self.add(hallway(show_finish_mark=False), old, neutral)
        self.at("double blinding")
        self.play(FadeOut(old, shift=LEFT * 0.22), FadeOut(neutral, shift=RIGHT * 0.22),
                  run_time=0.45)
        self.play(FadeIn(left, shift=RIGHT * 0.50), FadeIn(right, shift=LEFT * 0.50),
                  run_time=1.15)
        self.at("participants")
        par = label("Participant", -CARD_X, -2.82, size=31)
        self.play(FadeIn(participant), FadeIn(par), run_time=1.16)
        self.at("interacting staff")
        researcher = label("Staff", 0, -2.82, size=31)
        self.play(FadeIn(staff), FadeIn(researcher), run_time=0.96)
        self.at("and scorers")
        score = label("Scorer", 4.7, -2.82, size=31)
        self.play(FadeIn(scorer), FadeIn(score), FadeIn(record),
                  right.animate.move_to(point(2.68, 0.15)), run_time=1.39)
        self.at("in a treatment study")
        self.play(FadeOut(VGroup(participant, staff, scorer, record, par, researcher, score)),
                  run_time=0.52)
        left_cup, right_cup = cup(-CARD_X, 0.41), cup(CARD_X, 0.41)
        self.play(ReplacementTransform(left, left_cup), ReplacementTransform(right, right_cup),
                  run_time=0.93)
        self.at("matched placebo")
        back = cup(CARD_X, 0.41, GOLD)
        placebo = label("Placebo", CARD_X, -1.17, GOLD, 34)
        self.play(right_cup.animate.stretch_to_fit_width(0.20), run_time=0.83)
        self.remove(right_cup)
        self.play(GrowFromCenter(back), run_time=0.76)
        self.at("inactive substitute")
        self.play(FadeIn(placebo, shift=UP * 0.14), run_time=0.96)
        self.at("both groups")
        self.play(FadeOut(placebo), back.animate.stretch_to_fit_width(0.23), run_time=0.67)
        self.remove(back)
        right_cup = cup(CARD_X, 0.41)
        self.play(GrowFromCenter(right_cup), run_time=0.58)
        self.play(left_cup.animate.shift(RIGHT * 1.30),
                  right_cup.animate.shift(LEFT * 1.30), run_time=1.51)
        self.remove(left_cup, right_cup)
        self.finish()


class S10Stopwatch(SpokenScene):
    def construct(self):
        staff = person(-3.07, FLOOR_Y, 1.53)
        helper = person(4.37, FLOOR_Y, 1.59, turn=-1)
        walker = person(0.55)
        back = card_back(-4.47, 0.27, 1.26, 0.77)
        watch = stopwatch(3.64, 0.39, 0.54)
        year = label("1996", 0, 2.97, size=46)
        self.add(hallway(), staff)
        self.at("in 1996")
        self.play(FadeIn(year, shift=UP * 0.14), run_time=0.66)
        self.at("the task researcher")
        self.play(FadeIn(back, shift=RIGHT * 0.37), run_time=1.65)
        self.at("a separate helper")
        self.play(FadeIn(helper, shift=LEFT * 0.24), FadeIn(walker), run_time=0.80)
        self.play(FadeIn(watch, shift=DOWN * 0.34), run_time=0.65)
        self.at("hidden stopwatch")
        self.play(watch.animate.shift(DOWN * 1.05 + RIGHT * 0.19), run_time=1.49)
        self.at("subtract the neutral")
        self.play(FadeOut(VGroup(staff, helper, back, watch, walker, year)), run_time=0.60)
        board, minus = averages()
        self.play(FadeIn(board.right_frame), FadeIn(board.right_head, shift=UP * 0.14),
                  run_time=1.14)
        self.at("old age group's average")
        self.play(FadeIn(board.left_frame), FadeIn(board.left_head, shift=UP * 0.14),
                  FadeIn(minus), run_time=1.45)
        a, b, c = timing_result(8.28, 7.30, "Slower")
        self.at("8 .28")
        self.play(FadeIn(a, shift=UP * 0.19), run_time=0.73)
        self.at("7 .30")
        self.play(FadeIn(b, shift=UP * 0.19), run_time=0.73)
        self.at("0 .98 seconds")
        self.play(FadeIn(c), run_time=1.52)
        self.finish()


class S11Infrared(SpokenScene):
    def construct(self):
        board, minus = averages()
        staff = person(-3.07, FLOOR_Y, 1.53)
        walker = person(0.55)
        back = card_back(-4.16, 2.25, 2.65, 1.10)
        back[0].set_fill("#394D66", opacity=1)
        view = card("bingo", BLUE, 2.18, 1.27)
        year = label("2012", 0, 2.97, size=46)
        self.add(hallway(), staff, year)
        self.at("in 2012")
        self.play(FadeIn(back, shift=RIGHT * 0.95), run_time=1.13)
        self.at("experimenters were blind")
        self.play(back.animate.shift(RIGHT * 1.05 + DOWN * 0.11), run_time=1.76)
        self.at("some students")
        self.play(FadeIn(walker, shift=RIGHT * 0.28), run_time=0.66)
        self.at("recognize the theme")
        self.play(FadeIn(view, shift=LEFT * 0.29), run_time=1.43)
        self.at("hidden infrared beams")
        gates, beams = timing_gates(reveal=True)
        self.play(FadeOut(VGroup(view, staff, back, walker, year)), FadeIn(gates), run_time=0.68)
        walker = person(START_X)
        self.add(walker)
        self.play(Create(beams), walk(walker, START_X, FINISH_X, 2.10, steps=4), run_time=2.10)
        self.play(FadeOut(VGroup(beams, walker)), run_time=0.37)
        a, b, c = timing_result(6.27, 6.39)
        self.at("6 .27")
        self.play(FadeOut(gates), FadeIn(board), FadeIn(minus), FadeIn(a, shift=UP * 0.16),
                  run_time=0.82)
        self.at("6 .39")
        self.play(FadeIn(b, shift=UP * 0.17), run_time=0.98)
        self.at("negative 0 .12")
        self.play(FadeIn(c), run_time=1.68)
        self.at("the test found")
        verdict = label("No significant difference", 0, 0.74, TEAL, 53)
        low_verdict = label("No significant difference", 0, -1.99, TEAL, 48)
        self.play(FadeIn(low_verdict, shift=UP * 0.14), run_time=0.56)
        self.play(FadeOut(VGroup(board, minus, a, b, c)), run_time=0.44)
        self.play(ReplacementTransform(low_verdict, verdict), run_time=0.82)
        self.finish()


class S12Payoff(SpokenScene):
    def construct(self):
        verdict = label("No significant difference", 0, 0.74, TEAL, 53)
        gates, beams = timing_gates(reveal=True)
        self.add(hallway(), verdict)
        self.at("the delay failed")
        self.play(verdict.animate.move_to(point(0, 2.46)), FadeIn(gates), run_time=1.45)
        self.at("blinded automated timing")
        walker = person(START_X)
        self.add(walker)
        self.play(walk(walker, START_X, FINISH_X, 2.47, steps=4), Create(beams),
                  run_time=2.47)
        self.at("what produced the original gap")
        self.play(FadeOut(VGroup(walker, beams, verdict)), run_time=0.61)
        timer = stopwatch(0, 0.67)
        timer[0].set_fill(opacity=0).set_stroke(GREY, width=4)
        timer[1].set_fill(GREY, opacity=1)
        timer.add(label("?", 0, 0.67, TEXT, 55))
        self.play(FadeIn(timer, shift=RIGHT * 0.30), run_time=1.04)
        self.at("to credit the words")
        self.play(timer.animate.scale(0.60).move_to(point(0, 2.34)), run_time=0.67)
        old = card("Old-age words", BLUE, -2.44, 0.74, height=0.94)
        neutral = card("Neutral words", GOLD, -2.44, -0.42, height=0.94)
        self.play(FadeIn(old, shift=RIGHT * 0.24), FadeIn(neutral, shift=RIGHT * 0.24),
                  run_time=1.18)
        self.at("measure that fits")
        self.play(old.animate.shift(RIGHT * 2.12), neutral.animate.shift(RIGHT * 2.12),
                  run_time=1.37)
        self.at("a comparison that rules")
        self.play(old.animate.shift(RIGHT * 2.08), neutral.animate.shift(RIGHT * 2.08),
                  FadeOut(timer),
                  run_time=2.17)
        self.finish()


class SEnd(EndCard):
    LINE = "Measure the idea and rule out rival causes."
