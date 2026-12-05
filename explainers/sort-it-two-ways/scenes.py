"""One Deck, Changing Rules — an overhead view of the same sorting table.

Color map: white paper, slate table, red and blue button clues, charcoal
shapes and holes, gold active rules and timing, and teal for the slow check.
"""
from bp_parts import *
from bp_style import EndCard


PAPER = "#FAF9F5"
MAT_PAPER = "#F2F1EB"
PAPER_EDGE = "#BBBDBE"
SHADOW = "#272C38"
CHARCOAL = "#252936"
LEFT_MAT, RIGHT_MAT = -3.52, 3.52
MAT_Y = -0.53
RULE_Y = 2.65
DECK_POS = (0, -1.93, 0)
TIMER_POS = (5.51, 3.23, 0)
QUESTION = "Same mat under one rule?"
QUESTION_LAYOUT = dict(y=3.14, size=40)
PAIR_SPECS = ((RED, "square", 2), (BLUE, "circle", 2))
PAIR_POS = ((-1.25, 0.22, 0), (1.25, 0.22, 0))
CLUE_GROUPS = ((RED, "circle"), (RED, "square"), (BLUE, "circle"), (BLUE, "square"))
DECK = tuple((color, shape, holes) for color, shape in CLUE_GROUPS for holes in (2, 2, 4, 4))
COLOR_LABELS = (("RED", RED), ("BLUE", BLUE))
SHAPE_LABELS = (("CIRCLE", TEXT), ("SQUARE", TEXT))
HOLE_LABELS = (("2 dots", TEXT), ("4 dots", TEXT))


def xy(x, y):
    return np.array([x, y, 0.0])


def paper(w, h, pos=ORIGIN, fill=PAPER, radius=0.11):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_width=0,
        fill_color=fill, fill_opacity=1,
    ).move_to(pos)


def tabletop():
    """Both sorting mats stay registered through every tabletop scene."""
    mats = VGroup()
    for x in (LEFT_MAT, RIGHT_MAT):
        center = xy(x, MAT_Y)
        shadow = paper(5.83, 5.26, center + xy(0.055, -0.10), SHADOW, 0.17)
        edge = paper(5.78, 5.28, center + DOWN * 0.045, PAPER_EDGE, 0.17)
        face = paper(5.78, 5.28, center, MAT_PAPER, 0.17)
        mats.add(VGroup(shadow, edge, face).set_z_index(-3))
    return mats


def button_face(color, shape, holes, size):
    if shape == "circle":
        symbol = Circle(radius=size / 2)
    else:
        symbol = RoundedRectangle(width=size, height=size, corner_radius=size * 0.09)
    symbol.set_fill(color, opacity=1).set_stroke(CHARCOAL, width=max(1.1, size * 2.3))
    offsets = ((-0.19, 0), (0.19, 0)) if holes == 2 else (
        (-0.19, 0.19), (0.19, 0.19), (-0.19, -0.19), (0.19, -0.19),
    )
    dots = VGroup(*(Dot(xy(x, y) * size, radius=size * 0.078, color=CHARCOAL)
                    for x, y in offsets[:holes]))
    result = VGroup(symbol, dots)
    result.symbol, result.holes = symbol, dots
    return result


def button_card(spec=None, pos=ORIGIN, w=1.82, h=2.12):
    edge = paper(w + 0.033, h + 0.035, pos, PAPER_EDGE, min(w, h) * 0.085)
    face = paper(w, h, pos, PAPER, min(w, h) * 0.085)
    card = VGroup(edge, face)
    if spec:
        card.clue = button_face(*spec, min(w, h) * 0.67).move_to(pos)
        card.add(card.clue)
    return card


def card_stack(count, w, h, pos, step=xy(0.027, 0.020)):
    return VGroup(*(button_card(pos=np.array(pos) + i * step, w=w, h=h)
                    for i in range(count))).move_to(pos)


def deck_at(pos=DECK_POS, top=PAIR_SPECS[0], count=16):
    stack = card_stack(count, 1.53, 1.12, pos, xy(0.024, 0.016))
    if top:
        stack[-1].add(button_face(*top, 0.73).move_to(stack[-1]))
    return stack


def hero():
    return button_card(PAIR_SPECS[0], xy(0, 0.42), 2.03, 2.43)


def hook_questions():
    return VGroup(*(T("?", 60, GOLD, weight=BOLD).move_to(xy(x, 0.64)).set_opacity(0.56)
                    for x in (LEFT_MAT, RIGHT_MAT)))


def mat_labels(specs):
    return VGroup(*(T(label, 34, color, weight=BOLD).move_to(xy(x, RULE_Y))
                    for (label, color), x in zip(specs, (LEFT_MAT, RIGHT_MAT))))


def predict_pair():
    return VGroup(*(button_card(spec, pos) for spec, pos in zip(PAIR_SPECS, PAIR_POS)))


def predict_question():
    return question_card(QUESTION, **QUESTION_LAYOUT)


def equation(parts):
    return VGroup(*(M(part, 39, GOLD if i == len(parts) - 1 else TEXT)
                    for i, part in enumerate(parts))).arrange(RIGHT, buff=0.23).move_to(xy(0, 2.80))


def split_stacks(count, y, w, h):
    return VGroup(*(card_stack(count, w / 2 - 0.065, h, xy(x, y))
                    for x in (-w / 4 - 0.19, w / 4 + 0.19)))


def scissors():
    handles = VGroup(*(Circle(radius=0.23, color=GOLD, stroke_width=6).move_to(xy(-0.55, y))
                       for y in (-0.30, 0.30)))
    blades = VGroup(Line(xy(-0.38, -0.19), xy(0.75, 0.33), color=CHARCOAL, stroke_width=9),
                    Line(xy(-0.38, 0.19), xy(0.75, -0.33), color=CHARCOAL, stroke_width=9))
    blade_edges = blades.copy().set_stroke(TEXT, width=13)
    return VGroup(blade_edges, blades, handles, Dot(xy(0, 0), radius=0.075, color=GOLD)).scale(1.4)


def four_stacks(with_clues=True):
    groups = VGroup()
    for index, spec in enumerate(CLUE_GROUPS):
        x = (index - 1.5) * 2.20
        # The upper two cards end up on top of each fan. Each face remains visible.
        cards = [button_card((*spec, 2 if row < 2 else 4) if with_clues else None,
                             xy(x, 1.19 - row * 0.77), w=1.56, h=0.86)
                 for row in range(4)]
        groups.add(VGroup(*reversed(cards)))
    return groups


def table_dishes():
    """Top-down dish shapes. Plate and bowl have the same outside diameter."""
    plate = VGroup(
        Circle(radius=0.93, color=CHARCOAL, stroke_width=2, fill_color=PAPER, fill_opacity=1),
        Circle(radius=0.69, color=GOLD, stroke_width=5),
    ).move_to(xy(-2.23, 0.29))
    bowl = VGroup(
        Circle(radius=0.93, color=CHARCOAL, stroke_width=2, fill_color=PAPER, fill_opacity=1),
        Circle(radius=0.58, color=GOLD, stroke_width=4, fill_color="#E4DDD0", fill_opacity=1),
        Circle(radius=0.37, stroke_width=0, fill_color=PAPER, fill_opacity=1),
    ).move_to(xy(0, 0.29))
    cup = VGroup(
        RoundedRectangle(width=0.55, height=0.45, corner_radius=0.16,
                         color=CHARCOAL, stroke_width=4, fill_color=PAPER, fill_opacity=1).shift(RIGHT * 0.55),
        Circle(radius=0.58, color=CHARCOAL, stroke_width=2, fill_color=PAPER, fill_opacity=1),
        Circle(radius=0.44, color=GOLD, stroke_width=4, fill_color="#E4DDD0", fill_opacity=1),
    ).move_to(xy(2.24, 0.29))
    return VGroup(plate, bowl, cup)


def dish_type_positions():
    return (xy(-4.84, 0.18), xy(-2.33, 0.18), xy(3.52, -0.44))


def clue_ring(clue, feature, color=GOLD):
    if feature == "shape":
        return clue.symbol.copy().scale(1.17).set_fill(opacity=0).set_stroke(color, width=5)
    if feature == "holes":
        return VGroup(*(Circle(radius=dot.width * 0.73, color=color, stroke_width=4).move_to(dot)
                        for dot in clue.holes))
    return Circle(radius=clue.symbol.width * 0.72, color=color, stroke_width=5).move_to(clue.symbol)


def flash_ring(ring, seconds):
    return Succession(Create(ring, run_time=seconds * 0.55), Wait(seconds * 0.23),
                      FadeOut(ring, run_time=seconds * 0.22))


def stopwatch(pos=TIMER_POS, angle=0.0):
    center = np.array(pos)
    rim = Circle(radius=0.39, color=GOLD, stroke_width=5).move_to(center)
    stem = Line(center + UP * 0.44, center + UP * 0.53, color=GOLD, stroke_width=5)
    hand = Line(center, center + UP * 0.25, color=GOLD, stroke_width=4)
    hand.rotate(angle, about_point=center)
    pin = Dot(center, radius=0.044, color=GOLD)
    label = scope_tag(size=28, color=TEXT).move_to(center + xy(0.17, -0.71))
    timer = VGroup(rim, stem, hand, pin, label)
    timer.hand, timer.center = hand, center
    return timer


def round_cards(rule=None, order=DECK):
    """Each position is assigned by the active rule, with eight real cards per mat."""
    cards = VGroup()
    used = [0, 0]
    for i, spec in enumerate(order):
        color, shape, _ = spec
        if rule is None:
            pos = xy(0, -1.78) + xy(0.019, 0.015) * (i - 7.5)
        else:
            side = int(color == BLUE) if rule == "Color" else int(shape == "square")
            j = used[side]
            used[side] += 1
            x = (LEFT_MAT, RIGHT_MAT)[side] + (j % 4 - 1.5) * 1.28
            pos = xy(x, 0.53 - 1.58 * (j // 4))
        cards.add(button_card(spec, pos, 1.13, 1.36))
    return cards


def deal(cards, targets, seconds):
    return LaggedStart(*(card.animate.move_to(target.get_center())
                         for card, target in zip(reversed(cards), reversed(targets))),
                       lag_ratio=0.22, run_time=seconds)


def rule_tag(label):
    return boxed_label(label, GOLD, size=32, box=(1.74, 0.63), pad=0.15).move_to(xy(0, 3.15))


def switch_labels():
    labels = []
    for x, color, shape in ((LEFT_MAT, COLOR_LABELS[0], "CIRCLE"), (RIGHT_MAT, COLOR_LABELS[1], "SQUARE")):
        row = VGroup(T(color[0], 32, color[1], weight=BOLD), T(shape, 32, TEXT, weight=BOLD))
        labels.append(row.arrange(RIGHT, buff=0.43).move_to(xy(x, RULE_Y)))
    return VGroup(*labels)


def lock_badge():
    label = boxed_label("same 16 cards", GOLD, size=30, pad=0.24).move_to(xy(0, 0.83))
    label.box.set_fill(CHARCOAL, opacity=1)
    body = paper(0.33, 0.24, xy(0, 1.58), GOLD, 0.04)
    shackle = Arc(radius=0.10, start_angle=0, angle=PI, color=GOLD, stroke_width=4).move_arc_center_to(xy(0, 1.67))
    return VGroup(label, shackle, body)


def adult_comparison():
    panel = TwoPanel("Steady", "Switch", colors=(CHARCOAL, CHARCOAL), top=0.35,
                     bottom=-1.45, width=4.56, gap=0.29, size=30)
    panel.shift(RIGHT * RIGHT_MAT)
    title = T("Adult steady vs switch", 31, CHARCOAL, weight=BOLD).move_to(xy(RIGHT_MAT, 1.02))
    marks = VGroup(*(T("?", 39, CHARCOAL).move_to(xy(x, -0.88))
                     for x in (RIGHT_MAT - 1.21, RIGHT_MAT + 1.21)))
    tag = scope_tag(size=28, color=CHARCOAL).move_to(xy(RIGHT_MAT, -1.91))
    return VGroup(title, panel, marks, tag)


def adapted_hole_cards():
    return VGroup(button_card(PAIR_SPECS[0], xy(-3.52, 0.27), 1.62, 1.83),
                  button_card((BLUE, "circle", 4), xy(3.52, 0.27), 1.62, 1.83))


def activity_chart():
    pos = xy(4.35, -1.70)
    backing = paper(3.71, 1.82, pos, CHARCOAL)
    heading = T("Predict and time", 30, TEXT, weight=BOLD).move_to(pos + UP * 0.54)
    tag = scope_tag(size=28, color=TEXT).move_to(pos + UP * 0.14)
    grid = VGroup(Rectangle(width=2.32, height=0.49, stroke_color=GOLD, stroke_width=2),
                  Line(UP * 0.245, DOWN * 0.245, color=GOLD, stroke_width=2)).move_to(pos + DOWN * 0.44)
    return VGroup(backing, heading, tag, grid)


class S00Hook(SpokenScene):
    def construct(self):
        mats, card, marks = tabletop(), hero(), hook_questions()
        self.add(mats, card)
        self.at("can one red")
        self.play(card.animate.shift(LEFT * 0.71).rotate(0.10), run_time=1.35)
        self.at("two different sorting")
        self.play(FadeIn(marks), card.animate.shift(RIGHT * 1.42).rotate(-0.20), run_time=1.67)
        self.at("place two paper")
        self.play(card.animate.shift(LEFT * 0.71).rotate(0.10), run_time=1.16)
        self.at("one deck of")
        stack = deck_at(top=None)
        self.play(FadeIn(stack, shift=UP * 0.28), run_time=1.16)
        self.at("then watch what")
        self.play(card.animate.shift(LEFT * 0.58).rotate(0.09), run_time=1.50)
        self.at("sorting rule flips")
        self.play(card.animate.shift(RIGHT * 0.58).rotate(-0.09), run_time=1.50)
        self.finish()


class S01Title(TitleCard):
    TITLE = "One Deck, Changing Rules"
    LESSON = "Sort It Two Ways"

    def construct(self):
        self.add(tabletop(), deck_at(top=None), hook_questions(), hero())
        title = T(self.TITLE, 54, TEXT, font=TITLE_FONT).move_to(xy(0, 3.22))
        self.play(FadeIn(title), run_time=0.34)
        self.wait(1.25)
        self.play(FadeOut(title), run_time=0.41)


class S02DeckSetup(SpokenScene):
    def construct(self):
        mats, card, marks = tabletop(), hero(), hook_questions()
        starter = deck_at(top=None)
        self.add(mats, starter, marks, card)
        self.at("an adult needs")
        self.play(FadeOut(marks), FadeOut(card, shift=LEFT * 0.9), run_time=0.39)
        whole = card_stack(11, 3.44, 1.72, xy(0, -0.07))
        self.play(ReplacementTransform(starter, whole), run_time=0.53)
        index_label = question_card("11 index cards", y=2.8, size=37)
        self.at("11 plain index")
        self.play(FadeIn(index_label), run_time=0.47)
        self.at("out of sight")
        full_cards = card_stack(8, 3.44, 1.72, xy(0, -0.07))
        labels = card_stack(3, 3.44, 1.72, xy(4.15, -1.85))
        self.play(ReplacementTransform(whole, full_cards), FadeIn(labels, shift=RIGHT * 0.32),
                  FadeOut(index_label), run_time=0.53)
        self.at("cut 8 cards")
        halves = split_stacks(8, -0.07, 3.44, 1.72)
        self.cut_stack(full_cards, halves, 1.12)
        eq = equation(("8", "× 2", "= 16 cards"))
        self.at("8 times 2")
        self.play(FadeIn(eq[0]), run_time=0.16)
        self.at("times 2 equals")
        self.play(FadeIn(eq[1]), run_time=0.26)
        self.at("equals 16 button")
        self.play(FadeIn(eq[2]), run_time=0.42)
        self.at("cut 3 cards")
        small_halves = split_stacks(3, -0.07, 3.44, 1.72)
        ready = deck_at(top=None)
        self.play(FadeOut(eq), ReplacementTransform(halves, ready),
                  labels.animate.move_to(xy(0, -0.07)), run_time=0.45)
        label_eq = equation(("3", "× 2", "= 6 labels"))
        self.cut_stack(labels, small_halves, 0.65, FadeIn(label_eq))
        self.at("then put the")
        shears = scissors().move_to(xy(0, 0.52))
        self.play(FadeOut(label_eq), FadeOut(small_halves), run_time=0.24)
        self.play(FadeIn(shears), run_time=0.24)
        self.at("scissors away")
        self.play(FadeOut(shears, shift=RIGHT * 0.65), run_time=0.58)
        self.finish()

    def cut_stack(self, whole, halves, seconds, *on_split):
        cut = Line(whole.get_top(), whole.get_bottom(), color=GOLD, stroke_width=4)
        self.play(Create(cut), run_time=seconds * 0.29)
        left, right = halves
        left.shift(RIGHT * 0.22)
        right.shift(LEFT * 0.22)
        self.remove(whole)
        self.add(halves)
        self.play(FadeOut(cut), left.animate.shift(LEFT * 0.22),
                  right.animate.shift(RIGHT * 0.22), *on_split, run_time=seconds * 0.71)


class S03ThreeClues(SpokenScene):
    def construct(self):
        blank, stacks = deck_at(top=None), four_stacks(with_clues=False)
        self.add(tabletop(), blank)
        self.at("next draw four")
        self.play(ReplacementTransform(blank, stacks), run_time=0.73)
        cues = ("four red circles", "four red squares", "four blue circles", "four blue squares")
        for stack, spec, cue in zip(stacks, CLUE_GROUPS, cues):
            self.at(cue)
            clues = [button_face(*spec, 0, 0.52).move_to(card) for card in reversed(stack)]
            self.play(LaggedStart(*(FadeIn(clue) for clue in clues), lag_ratio=0.22), run_time=0.68)
            for card, clue in zip(reversed(stack), clues):
                card.clue = clue
                self.remove(card.clue)
                card.add(card.clue)

        eq = equation(("4", "× 4", "= 16 cards"))
        self.at("four groups of")
        self.play(FadeIn(eq[0]), run_time=0.22)
        self.at("groups of four")
        self.play(FadeIn(eq[1]), run_time=0.25)
        self.play(FadeIn(eq[2]), *(stack.animate.set_x((i - 1.5) * 1.61)
                                  for i, stack in enumerate(stacks)), run_time=0.68)
        self.at("in each group")
        self.play(FadeOut(eq), run_time=0.24)
        self.play(*(stack.animate.set_x(x) for stack, x in zip(stacks, (-4.42, -1.47, 1.47, 4.42))),
                  run_time=0.55)
        self.at("draw two black")
        self.add_holes(stacks, 2, slice(2, 4), 1.38)
        self.at("and four dots")
        self.add_holes(stacks, 4, slice(0, 2), 1.38)
        self.at("every card now")
        deck = deck_at()
        self.play(ReplacementTransform(stacks, deck), run_time=0.42)
        large = button_card(PAIR_SPECS[0], xy(0, 0.23), 2.14, 2.52)
        self.play(FadeIn(large, shift=UP * 0.53), run_time=0.37)
        label = question_card("3 clues per card", y=2.74, size=38)
        self.at("holds three clues")
        self.play(FadeIn(label), flash_ring(clue_ring(large.clue, "color"), 0.45))
        self.play(flash_ring(clue_ring(large.clue, "shape"), 0.45))
        self.play(flash_ring(clue_ring(large.clue, "holes"), 0.49))
        self.play(FadeOut(label), FadeOut(large, shift=DOWN * 0.56), run_time=0.47)
        self.finish()

    def add_holes(self, stacks, count, rows, seconds):
        additions = []
        for stack in stacks:
            for card in stack[rows]:
                dots = button_face(RED, "square", count, 0.52).holes.move_to(card)
                additions.append((card, dots))
        self.play(LaggedStart(*(FadeIn(dots) for _, dots in additions), lag_ratio=0.25), run_time=seconds)
        for card, dots in additions:
            self.remove(dots)
            card.clue.holes.add(*dots)


class S04Categories(SpokenScene):
    def construct(self):
        deck = deck_at()
        self.add(tabletop(), deck)
        examples = VGroup(*(button_card(spec, xy(0, -1.55), 1.29, 1.46)
                            for spec in (DECK[4], DECK[0], DECK[8], DECK[12])))
        self.at("a group of things")
        self.add(examples)
        self.play(*(card.animate.move_to(xy(x, 0.28)) for card, x in
                    zip(examples, (-4.4, -2.65, 2.65, 4.4))), FadeOut(deck), run_time=2.15)
        category = question_card("category", y=2.76, size=37)
        self.at("is a category", lead=0.45)
        self.play(FadeIn(category), run_time=0.46)
        self.at("those three clues")
        self.play(FadeOut(category), run_time=0.34)
        red_square, blue_circle = examples[0], examples[2]
        self.play(MoveAlongPath(red_square, ArcBetweenPoints(red_square.get_center(), xy(4.42, 0.86), angle=-0.74)),
                  MoveAlongPath(blue_circle, ArcBetweenPoints(blue_circle.get_center(), xy(-4.42, -0.42), angle=-0.74)),
                  examples[3].animate.move_to(xy(2.65, -0.42)), run_time=1.15)
        self.at("different categories", lead=-1.0)
        self.play(ReplacementTransform(examples, deck), run_time=0.80)
        dishes = table_dishes()
        self.at("kitchen dishes", lead=0.77)
        self.play(ReplacementTransform(deck, dishes), run_time=0.73)
        size = question_card("size", y=2.76, size=37)
        self.at("group by size")
        self.play(FadeIn(size), dishes[0].animate.move_to(xy(-3.55, -0.29)),
                  dishes[1].animate.move_to(xy(-3.29, 0.38)),
                  dishes[2].animate.move_to(xy(3.52, -0.44)), run_time=1.27)
        kind = question_card("type", y=2.76, size=37)
        self.at("by type")
        self.play(swap(size, kind, 0.55),
                  *(dish.animate(run_time=1.23).move_to(pos)
                    for dish, pos in zip(dishes, dish_type_positions())))
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        dishes = table_dishes()
        for dish, pos in zip(dishes, dish_type_positions()):
            dish.move_to(pos)
        self.add(tabletop(), dishes)
        deck, pair = deck_at(), predict_pair()
        self.at("button cards work")
        self.play(ReplacementTransform(dishes, deck), run_time=1.42)
        red, blue = pair
        self.at("lift this red")
        self.play(FadeIn(red, shift=UP * 1.22), run_time=0.76)
        self.at("and this blue")
        self.play(FadeIn(blue, shift=UP * 1.22), FadeOut(deck), run_time=0.83)
        hues = mat_labels(COLOR_LABELS)
        self.at("color sends them")
        self.play(FadeIn(hues), red.animate.move_to(xy(-3.1, 0.22)),
                  blue.animate.move_to(xy(3.1, 0.22)), run_time=1.0)
        self.play(FadeOut(hues), red.animate.move_to(PAIR_POS[0]),
                  blue.animate.move_to(PAIR_POS[1]), run_time=1.51)
        shapes = mat_labels(SHAPE_LABELS)
        self.at("shape also sends")
        self.play(FadeIn(shapes),
                  MoveAlongPath(red, ArcBetweenPoints(red.get_center(), xy(3.23, 0.18), angle=-PI * 0.65)),
                  MoveAlongPath(blue, ArcBetweenPoints(blue.get_center(), xy(-3.23, 0.18), angle=-PI * 0.65)),
                  run_time=1.42)
        self.play(FadeOut(shapes), run_time=0.34)
        question = predict_question()
        self.at("can any rule")
        self.play(FadeIn(question), run_time=0.56)
        self.play(MoveAlongPath(red, ArcBetweenPoints(red.get_center(), PAIR_POS[0], angle=PI * 0.64)),
                  MoveAlongPath(blue, ArcBetweenPoints(blue.get_center(), PAIR_POS[1], angle=PI * 0.64)),
                  run_time=3.54, rate_func=linear)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(tabletop(), predict_pair(), predict_question())
        self.wait(4.5)


class S07Reveal(SpokenScene):
    def construct(self):
        pair, mats = predict_pair(), tabletop()
        self.add(mats, pair)
        yes = question_card("Yes", y=3.14, size=48)
        self.at("yes")
        self.add(yes)
        self.play(pair.animate.shift(UP * 0.68), run_time=0.75, rate_func=linear)
        self.at("look past color")
        self.play(FadeOut(yes), pair.animate.scale(1.12), run_time=0.95)
        labels = mat_labels(HOLE_LABELS)
        self.at("the third clue")
        self.play(FadeIn(labels, shift=DOWN * 0.10), run_time=0.66)
        self.at("both cards carry")
        self.play(pair.animate.scale(1.18), run_time=0.68)
        rings = VGroup(*(clue_ring(card.clue, "holes") for card in pair))
        self.play(flash_ring(rings, 1.34))
        self.at("under the buttonholes")
        self.play(pair.animate.scale(1.0 / (1.12 * 1.18)), run_time=0.75)
        self.at("share a category")
        self.play(pair[0].animate.move_to(xy(-4.57, 0.06)),
                  pair[1].animate.move_to(xy(-2.45, 0.06)), run_time=2.36)
        self.at("the rule you pick")
        marker = SurroundingRectangle(labels[0], color=GOLD, corner_radius=0.12, buff=0.17, stroke_width=4)
        self.play(Create(marker), mats[0][-1].animate.set_fill("#FFE4A2"), run_time=0.82)
        self.play(FadeOut(marker), mats[0][-1].animate.set_fill(MAT_PAPER), run_time=0.69)
        self.finish()


class S08FairTestRounds(SpokenScene):
    def construct(self):
        pair, old_labels = predict_pair(), mat_labels(HOLE_LABELS)
        pair[0].move_to(xy(-4.57, 0.06))
        pair[1].move_to(xy(-2.45, 0.06))
        self.add(tabletop(), pair, old_labels)
        cards = round_cards()
        timer = stopwatch()
        hues = mat_labels(COLOR_LABELS)
        self.at("now your child")
        self.play(ReplacementTransform(pair, cards), swap(old_labels, hues, 0.63),
                  FadeIn(timer), run_time=0.74)
        color_targets = round_cards("Color")
        self.at("sorts the deck")
        self.play(deal(cards, color_targets, 2.49),
                  Rotate(timer.hand, -TAU * 0.65, about_point=timer.center, rate_func=linear, run_time=2.49))
        shapes = mat_labels(SHAPE_LABELS)
        self.at("before moving cards")
        self.play(swap(hues, shapes, 0.78))
        prediction = question_card("?", y=0.54, size=68).move_to(xy(0, 0.54))
        self.at("pause to predict")
        self.play(FadeIn(prediction), run_time=0.70)
        self.at("test it then")
        shuffled_order = tuple(DECK[i] for i in (3, 10, 12, 5, 6, 8, 0, 15, 13, 2, 9, 4, 11, 1, 14, 7))
        shuffled = round_cards(order=shuffled_order)
        self.play(FadeOut(prediction), FadeOut(cards), FadeIn(shuffled), run_time=0.69)
        self.at("shuffle and time")
        self.play(Rotate(timer.hand, TAU * 0.65, about_point=timer.center), run_time=0.36)
        shape_targets = round_cards("Shape", shuffled_order)
        self.at("steady shape sort")
        self.play(deal(shuffled, shape_targets, 2.08),
                  Rotate(timer.hand, -TAU * 0.74, about_point=timer.center, rate_func=linear, run_time=2.08))
        self.at("the exact same 16")
        badge = lock_badge()
        ready = deck_at()
        self.play(ReplacementTransform(shuffled, ready), FadeIn(badge), run_time=1.06)
        self.at("deck size and clues")
        self.play(ready.animate.scale(1.21), run_time=1.08)
        self.at("rounds are easier")
        self.play(ready.animate.scale(1.0 / 1.21), FadeOut(badge), run_time=0.83)
        self.finish()


class S09MentalSet(SpokenScene):
    def construct(self):
        deck, timer = deck_at(), stopwatch(angle=-TAU * 0.74)
        shapes = mat_labels(SHAPE_LABELS)
        self.add(tabletop(), deck, timer, shapes)
        strips = switch_labels()
        self.at("round 3 flips")
        self.play(FadeOut(timer), swap(shapes, strips, 0.64), run_time=0.69)
        color, shape = rule_tag("Color"), rule_tag("Shape")
        current = None
        self.at("on every card")
        current = self.call_and_sort(current, color, DECK[0], LEFT_MAT, -1.00, 1.75)
        self.at("call color or shape")
        current = self.call_and_sort(current, shape, DECK[12], RIGHT_MAT, -1.00, 1.56)
        self.at("repeating one rule")
        current = self.call_and_sort(current, color, DECK[1], LEFT_MAT, -0.23, 1.70)
        mental_set = question_card("mental set", y=-3.45, size=36)
        self.at("a mental set")
        self.play(FadeIn(mental_set), run_time=0.48)
        self.at("readiness to keep using")
        current = self.call_and_sort(current, color, DECK[8], RIGHT_MAT, -0.23, 1.53)
        probe = button_card(PAIR_SPECS[0], xy(0, 0.30), 1.76, 2.06)
        self.play(swap(current, shape, 0.58), FadeIn(probe, shift=UP * 0.80), run_time=0.68)
        self.at("the old rule")
        dash = DashedLine(xy(-1.04, 0.40), xy(-3.10, 0.45), dash_length=0.16,
                          color=CHARCOAL, stroke_width=4).set_opacity(0.67)
        tip = Triangle(color=CHARCOAL, fill_opacity=0.67, stroke_width=0).scale(0.105)
        tip.rotate(PI / 2).move_to(xy(-3.17, 0.45))
        self.play(FadeOut(mental_set), Create(dash), FadeIn(tip), run_time=0.62)
        self.play(probe.animate.shift(LEFT * 0.12), run_time=0.80)
        self.at("check the new rule's")
        ring = clue_ring(probe.clue, "shape", TEAL)
        square_label = strips[1][1]
        highlight = SurroundingRectangle(square_label, color=TEAL, buff=0.15, corner_radius=0.12, stroke_width=4)
        self.play(FadeOut(dash), FadeOut(tip), Create(ring), Create(highlight), run_time=0.55)
        self.play(FadeOut(ring), run_time=0.20)
        self.play(probe.animate.move_to(xy(RIGHT_MAT, 0.86)), run_time=0.88)
        self.play(FadeOut(highlight), run_time=0.26)
        self.finish()

    def call_and_sort(self, old, new, spec, x, y, seconds):
        card = button_card(spec, xy(0, 0.35), 1.35, 1.55)
        show = [FadeIn(card, shift=UP * 0.62)]
        if old is None:
            show.append(FadeIn(new, run_time=0.40))
        elif old is not new:
            show.append(swap(old, new, 0.43))
        self.play(*show, run_time=seconds * 0.40)
        # The card follows the currently called clue.
        dest = xy(x + (1.48 if y < -0.5 else -1.48), y - 0.85)
        self.play(card.animate.scale(0.78).move_to(dest), run_time=seconds * 0.60)
        return new


class S10SwapAndAdapt(SpokenScene):
    def construct(self):
        mats, deck, timer = tabletop(), deck_at(), stopwatch()
        self.add(mats, deck, timer)
        adult = T("Adult", 33, TEXT, weight=BOLD).move_to(xy(3.0, RULE_Y))
        child = T("Child", 33, TEXT, weight=BOLD).move_to(xy(-2.5, RULE_Y))
        self.at("in round four")
        self.play(FadeIn(adult), run_time=0.51)
        self.at("swap roles so")
        self.play(FadeOut(adult), run_time=0.24)
        self.play(timer.animate.shift(LEFT * (timer.center[0] + 5.30)), run_time=0.90)
        self.at("child calls the")
        self.play(FadeIn(child), run_time=0.53)
        self.at("and times your")
        self.play(Rotate(timer.hand, -TAU * 0.45, about_point=timer.hand.get_start()), run_time=1.13)
        comparison = adult_comparison()
        self.at("compare your two")
        self.play(FadeIn(comparison[0]), Create(comparison[1]), FadeIn(comparison[3]), run_time=1.11)
        self.at("with each other")
        slots = comparison[1]
        self.play(slots.left_frame.animate.set_fill("#DFE5EC", opacity=1),
                  slots.right_frame.animate.set_fill("#DFE5EC", opacity=1),
                  LaggedStart(*(FadeIn(mark) for mark in comparison[2]), lag_ratio=0.5), run_time=0.99)
        self.at("your child's time")
        self.play(FadeOut(timer), FadeOut(child), run_time=0.65)
        young = question_card("Ages 5–7", y=2.89, size=39)
        eight = deck_at(top=None, count=8)
        self.at("ages five to seven")
        self.play(FadeOut(comparison), FadeIn(young), run_time=0.54)
        self.play(ReplacementTransform(deck, eight), run_time=1.07)
        eight_cards = question_card("Ages 5–7  ·  8 cards", y=2.89, size=39)
        self.at("use eight cards")
        self.play(swap(young, eight_cards, 0.53))
        young_card = button_card((RED, "square", 0), xy(0, 0.35), 1.62, 1.83)
        self.at("cards untimed")
        self.play(FadeIn(young_card, shift=UP * 0.35), run_time=0.95)
        older = question_card("Ages 8–10", y=2.89, size=39)
        self.at("ages eight to ten")
        self.play(swap(eight_cards, older, 0.73), FadeOut(eight), run_time=0.74)
        hole_pair = adapted_hole_cards()
        self.at("sort by buttonholes")
        self.play(FadeOut(young_card), FadeIn(hole_pair), FadeIn(mat_labels(HOLE_LABELS)), run_time=1.18)
        self.play(FadeOut(older), run_time=0.35)
        self.finish()


class S11Handoff(SpokenScene):
    def construct(self):
        deck, card = deck_at(), hero().scale(0.92).move_to(xy(0, 0.55))
        hole_pair, old_labels = adapted_hole_cards(), mat_labels(HOLE_LABELS)
        self.add(tabletop(), hole_pair, old_labels)
        self.at("from start to finish")
        self.play(ReplacementTransform(hole_pair, deck), FadeOut(old_labels), run_time=0.86)
        self.play(FadeIn(card, shift=UP * 0.79), run_time=0.66)
        self.at("every card keeps")
        self.play(flash_ring(clue_ring(card.clue, "color"), 0.88))
        self.play(flash_ring(clue_ring(card.clue, "shape"), 0.88))
        self.play(flash_ring(clue_ring(card.clue, "holes"), 1.23))
        hues = mat_labels(COLOR_LABELS)
        self.at("what belongs together")
        self.play(FadeIn(hues), card.animate.move_to(xy(LEFT_MAT, 0.25)), run_time=1.44)
        shapes = mat_labels(SHAPE_LABELS)
        self.at("the active rule")
        self.play(swap(hues, shapes, 0.68))
        self.play(card.animate.move_to(xy(RIGHT_MAT, 0.25)), run_time=1.72)
        self.at("gather your cards")
        self.play(FadeOut(shapes), card.animate.move_to(xy(0, 0.46)), run_time=1.10)
        timer, chart = stopwatch(), activity_chart()
        self.at("and timer")
        self.play(FadeIn(timer), run_time=0.62)
        self.at("make each prediction")
        self.play(FadeIn(chart[0]), FadeIn(chart[1]), FadeIn(chart[2]), run_time=0.81)
        self.at("and test what happens")
        self.play(card.animate.scale(0.49).move_to(deck[-1]), Create(chart[3]), run_time=1.78)
        self.finish()


class S12End(EndCard):
    LINE = "The rule you pick decides which things go together."
