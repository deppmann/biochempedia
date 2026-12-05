"""One tabletop follows the cards from a single rule to a shared attention pool."""

from bp_parts import *
from bp_style import EndCard

# Colour map: blue/orange are card colours, teal/purple distinguish the jobs,
# gold is the shared schematic pool, and red marks a clash or slip.
PURPLE = "#A888E0"
ORANGE = "#F4A04F"
TABLE = "#18212D"
PAPER = "#FAFAF7"
INK = "#19212B"
POOL_DARK = "#27251F"
BLUE_INK = "#174F68"
ORANGE_INK = "#733A17"
TABLE_CENTER = -2.12
COMPARE_CENTER = -2.55
MAT_W, MAT_H, MAT_Y = 8.08, 5.46, -0.18
POOL_X, POOL_Y, POOL_W, POOL_H = 5.48, -0.20, 1.56, 4.74
QUESTION = "Walking and humming feel easier?"
QUESTION_STYLE = dict(y=3.24, size=40, max_w=10.5, left=-5.95)
DECK = tuple((color, shape) for color in (BLUE, ORANGE) for shape in ("circle", "triangle") for _ in range(4))


def point(x, y):
    return np.array([x, y, 0.0])


def shape_mark(shape, color=INK, size=0.45, filled=False, stroke_color=None):
    style = dict(
        stroke_color=stroke_color or color, stroke_width=3.8,
        fill_color=color, fill_opacity=1 if filled else 0,
    )
    mark = Circle(**style) if shape == "circle" else Triangle(**style)
    return mark.scale_to_fit_height(size)


def splash(color):
    # The silhouette is the same in both colour boxes so shape is irrelevant there.
    outline = [
        (-0.38, 0.17), (-0.56, 0.43), (-0.26, 0.39), (-0.16, 0.62),
        (0.01, 0.41), (0.29, 0.50), (0.29, 0.23), (0.61, 0.19),
        (0.39, -0.04), (0.51, -0.34), (0.19, -0.28), (0.00, -0.53),
        (-0.12, -0.33), (-0.43, -0.43), (-0.35, -0.13), (-0.62, -0.06),
    ]
    fill = Polygon(
        *(point(x, y) for x, y in outline), fill_color=color, fill_opacity=1,
        stroke_color=BLUE_INK if color == BLUE else ORANGE_INK, stroke_width=2.6,
    )
    drops = VGroup(
        Dot(point(-0.63, 0.47), radius=0.06, color=color),
        Dot(point(0.57, 0.47), radius=0.075, color=color),
    )
    return VGroup(fill, drops).scale(0.68)


def card(color, shape, at, size=1.0):
    shadow = RoundedRectangle(
        width=0.96, height=0.78, corner_radius=0.10, stroke_width=0,
        fill_color=INK, fill_opacity=0.28,
    ).shift(point(0.037, -0.054))
    face = RoundedRectangle(
        width=0.96, height=0.78, corner_radius=0.10, stroke_color=INK,
        stroke_width=2.4, fill_color=WHITE, fill_opacity=1,
    )
    glyph = shape_mark(
        shape, color, 0.46, filled=True,
        stroke_color=BLUE_INK if color == BLUE else ORANGE_INK,
    ).move_to(face)
    return VGroup(shadow, face, glyph).scale(size).move_to(at).set_z_index(5)


class SortingMat(VGroup):
    """The same four boxes, landmarks, and central deck at a given table position."""

    def __init__(self, x=TABLE_CENTER):
        super().__init__()
        self.x = x
        self.center = point(x, MAT_Y)
        edge = RoundedRectangle(
            width=MAT_W + 0.10, height=MAT_H + 0.10, corner_radius=0.12,
            fill_color=INK, fill_opacity=1, stroke_width=0,
        ).move_to(self.center + DOWN * 0.06)
        sheet = RoundedRectangle(
            width=MAT_W, height=MAT_H, corner_radius=0.10,
            fill_color=PAPER, fill_opacity=1, stroke_color=INK, stroke_width=2,
        ).move_to(self.center)
        half_w, half_h = MAT_W / 2, MAT_H / 2
        grid = VGroup(
            Line(self.center + LEFT * half_w, self.center + RIGHT * half_w, color=INK, stroke_width=2.8),
            Line(self.center + UP * half_h, self.center + DOWN * half_h, color=INK, stroke_width=2.8),
        ).set_z_index(2)
        marks = VGroup(
            splash(BLUE).move_to(self.marker(-1, 1)),
            splash(ORANGE).move_to(self.marker(1, 1)),
            shape_mark("circle", size=0.73).move_to(self.marker(-1, -1)),
            shape_mark("triangle", size=0.73).move_to(self.marker(1, -1)),
        ).set_z_index(2)
        self.dot = Dot(self.center, radius=0.43, color=INK).set_z_index(3)
        self.deck = VGroup(
            card(ORANGE, "circle", self.center + point(0.08, -0.10), 0.69),
            card(BLUE, "triangle", self.center + point(0.04, -0.05), 0.69),
            card(BLUE, "circle", self.center, 0.69),
        )
        self.add(edge, sheet, grid, marks, self.dot, self.deck)

    def marker(self, side, row):
        return self.center + point(side * 3.03, row * 1.89)

    def slot(self, side, row):
        return self.center + point(side * 1.43, row * 1.30)

    def cue(self, row, color, sides=(-1, 1)):
        return VGroup(*[
            RoundedRectangle(
                width=3.83, height=2.52, corner_radius=0.10,
                stroke_color=color, stroke_width=6.5, fill_color=color, fill_opacity=0.22,
            ).move_to(self.center + point(side * 2.02, row * 1.365))
            for side in sides
        ]).set_z_index(1)


class AttentionPool(VGroup):
    """Two independently animated job bands bounded by one schematic pool."""

    def __init__(self, teal=0, purple=0, title=True, rim=3.5):
        super().__init__()
        self.center = point(POOL_X, POOL_Y)
        self.levels = (ValueTracker(teal), ValueTracker(purple))
        self.rim = RoundedRectangle(
            width=POOL_W, height=POOL_H, corner_radius=0.22,
            stroke_color=GOLD, stroke_width=rim, fill_color=POOL_DARK, fill_opacity=1,
        ).move_to(self.center)
        self.bands = VGroup(*[
            always_redraw(lambda tracker=tracker, color=color, side=side: self.band(tracker, color, side))
            for tracker, color, side in zip(self.levels, (TEAL, PURPLE), (-1, 1))
        ])
        self.labels = VGroup(
            place_label(T("attention pool", 30, GOLD, weight=BOLD), self.rim, dirs=(UP,), buff=0.27).shift(LEFT * 0.23),
            scope_tag(size=28, color=TEXT).set_x(POOL_X),
        )
        self.add(self.rim, self.bands)
        if title:
            self.add(self.labels)

    def band(self, tracker, color, side):
        level = tracker.get_value()
        height = max(0.014, (POOL_H - 0.37) * level)
        return RoundedRectangle(
            width=0.52, height=height, corner_radius=min(0.09, height / 2),
            stroke_width=0, fill_color=color, fill_opacity=min(1, 50 * level),
        ).move_to(self.center + point(side * 0.34, -POOL_H / 2 + 0.18 + height / 2))

    def load(self, teal, purple, seconds=None):
        if seconds is None:
            return [tracker.animate.set_value(value) for tracker, value in zip(self.levels, (teal, purple))]
        return AnimationGroup(*self.load(teal, purple), run_time=seconds)


def table(scene, mat=None, pool=None):
    scene.camera.background_color = TABLE
    mat = SortingMat() if mat is None else mat
    pool = AttentionPool() if pool is None else pool
    scene.add(mat, pool)
    return mat, pool


def heading(text, color=TEXT, x=TABLE_CENTER, size=38):
    return T(text, size, color, weight=BOLD).move_to(point(x, 3.23))


def turn(mat, color, shape, side, row, seconds, offset=ORIGIN):
    """Lift and turn the card, then place it in the box selected by the active rule."""
    obj = card(color, shape, mat.center, 0.76)
    lift = mat.center + point(-0.15, 0.53)
    target = mat.slot(side, row) + offset
    return obj, Succession(
        FadeIn(obj, target_position=mat.center, run_time=seconds * 0.23),
        obj.animate(run_time=seconds * 0.29).scale(1.19).move_to(lift),
        MoveAlongPath(obj, ArcBetweenPoints(lift, target, angle=0.32 * side), run_time=seconds * 0.48),
    )


def route(start, end, color, width=5):
    return Arrow(
        start, end, buff=0, stroke_width=width, color=color, tip_length=0.20,
        max_tip_length_to_length_ratio=0.25, max_stroke_width_to_length_ratio=15,
    ).set_z_index(4)


def ring_word(word, center, color=PURPLE):
    lab = T(word, 35, color)
    pill = boxed_label(
        word, color=color, size=35, box=(max(lab.width + 0.43, 1.66), 0.65),
        min_size=35, pad=0.17, stroke=3.2, fill_opacity=0.13, corner_radius=0.26,
    ).move_to(center)
    pill.label.set_color(TEXT)
    return pill


def wave(at, color=PURPLE, size=1.0):
    return VGroup(*[
        Arc(radius=r * size, start_angle=-0.9, angle=1.8,
            stroke_color=color, stroke_width=4.1, arc_center=at)
        for r in (0.23, 0.42, 0.62)
    ])


def ear_icon(at):
    ear = VMobject(stroke_color=PURPLE, stroke_width=6)
    ear.set_points_smoothly([point(*p) for p in [
        (-0.20, -0.36), (-0.41, -0.57), (-0.64, -0.46), (-0.68, -0.12),
        (-0.92, 0.24), (-0.81, 0.65), (-0.44, 0.74), (-0.17, 0.48), (-0.23, 0.12),
        (-0.45, -0.03), (-0.47, 0.15), (-0.36, 0.32),
    ]])
    return VGroup(ear, wave(point(0.01, 0.22))).move_to(at)


def knot_icon(at):
    lace = VMobject(stroke_color=TEAL, stroke_width=6)
    lace.set_points_smoothly([point(*p) for p in [
        (-0.68, -0.50), (-0.39, -0.32), (0.01, 0.08), (0.59, 0.41),
        (0.76, 0.18), (0.43, -0.04), (0.01, 0.08), (-0.57, 0.44),
        (-0.77, 0.20), (-0.46, -0.07), (0.01, 0.08), (0.44, -0.35), (0.65, -0.50),
    ]])
    return lace.move_to(at)


def footprint(at, side):
    sole = Ellipse(width=0.22, height=0.39, stroke_width=0, fill_color=TEAL, fill_opacity=1)
    toes = Ellipse(width=0.26, height=0.21, stroke_width=0, fill_color=TEAL, fill_opacity=1)
    toes.next_to(sole, UP, buff=0.04).shift(RIGHT * side * 0.025)
    return VGroup(sole, toes).rotate(-side * 0.20).move_to(at)


def note(at, scale=1.0):
    head = Ellipse(width=0.24, height=0.17, stroke_width=0, fill_color=PURPLE, fill_opacity=1)
    head.rotate(0.40)
    stem = Line(point(0.10, 0.03), point(0.10, 0.54), color=PURPLE, stroke_width=4)
    flag = CubicBezier(
        point(0.10, 0.54), point(0.15, 0.43), point(0.38, 0.43), point(0.31, 0.23),
        stroke_color=PURPLE, stroke_width=4,
    )
    return VGroup(head, stem, flag).scale(scale).move_to(at)


def comparison(mat=None):
    """Rebuild the exact picture used at the end of the question and during the pause."""
    mat = SortingMat(COMPARE_CENTER) if mat is None else mat
    card_sample = card(BLUE, "triangle", mat.slot(-1, 1), 0.96)
    dog = boxed_label(
        "dog", PURPLE, size=30, min_size=30, box=(1.45, 0.62), pad=0.16,
        fill_opacity=1, corner_radius=0.27,
    ).move_to(mat.slot(1, -1)).set_z_index(5)
    dog.box.set_fill(TABLE, 1)
    left = T("cards + words", 30, TEXT, weight=BOLD).move_to(point(COMPARE_CENTER, -3.32))
    path = VGroup(*[
        Line(point(2.1, -2.30), point(2.1, 1.07), color=GREY, stroke_width=2.3),
        Line(point(3.40, -2.30), point(3.40, 1.07), color=GREY, stroke_width=2.3),
    ])
    feet = VGroup(*[
        footprint(point(2.75 + side * 0.29, y), side)
        for side, y in [(-1, -1.83), (1, -1.02), (-1, -0.16), (1, 0.65)]
    ])
    music = VGroup(note(point(3.94, -1.43), 0.87), note(point(4.07, -0.31)), note(point(3.93, 0.76), 0.81))
    right = T("walking +\nhumming", 30, TEXT, weight=BOLD, line_spacing=0.8).move_to(point(3.10, 1.89))
    return mat, card_sample, dog, left, path, feet, music, right


def stopwatch(at):
    rim = Circle(radius=0.89, stroke_width=5, stroke_color=GOLD, fill_color=POOL_DARK, fill_opacity=1)
    crown = RoundedRectangle(
        width=0.34, height=0.15, corner_radius=0.045, stroke_width=0,
        fill_color=GOLD, fill_opacity=1,
    ).move_to(UP * 1.02)
    ticks = VGroup(*[
        Line(UP * 0.69, UP * 0.79, color=TEXT, stroke_width=2.5).rotate(i * TAU / 12, about_point=ORIGIN)
        for i in range(12)
    ])
    hand = Line(ORIGIN, UP * 0.59, color=GOLD, stroke_width=5)
    clock = VGroup(rim, crown, ticks, hand, Dot(radius=0.063, color=GOLD)).move_to(at).set_z_index(6)
    return clock, hand


def set_deck(mat):
    return VGroup(*[
        card(color, shape, mat.center + point(x, y), 0.84)
        for x, (color, shape) in zip((-1.75, -0.66, 0.66, 1.75), dict.fromkeys(DECK))
        for y in (1.76, 0.80, -0.80, -1.76)
    ])


class S00Hook(SpokenScene):
    def construct(self):
        mat, pool = table(self, pool=AttentionPool(0.21))
        self.add(heading("Two jobs, just as easy?", GOLD))
        first, flip_first = turn(mat, BLUE, "triangle", -1, 1, 1.68)
        second, flip_second = turn(mat, ORANGE, "circle", 1, 1, 1.66)
        self.at("sorting cards")
        self.play(flip_first, pool.load(0.48, 0), run_time=1.68)
        self.play(flip_second, pool.load(0.72, 0), run_time=1.66)
        self.at("can one brain")
        self.play(pool.load(0.57, 0.57), run_time=2.85)
        self.at("on one tabletop")
        self.play(
            first.animate.scale(0.62).move_to(mat.center),
            second.animate.scale(0.62).move_to(mat.center),
            run_time=1.08,
        )
        self.remove(first, second)
        deck = set_deck(mat)
        self.at("16 simple cards", lead=0.72)
        self.play(
            LaggedStart(*(FadeIn(c, target_position=mat.center) for c in deck), lag_ratio=0.055),
            FadeOut(mat.deck), run_time=2.25,
        )
        self.finish()


class S01Title(TitleCard):
    LESSON = "One Job or Two Jobs?"
    TITLE = "Sorting Cards: One Job or Two?"

    def construct(self):
        mat, pool = table(self, pool=AttentionPool(0.57, 0.57))
        # A title over the tabletop leaves the deck and pool visible during the reset.
        title = T(self.TITLE, 44, TEXT, font=TITLE_FONT)
        title.move_to(point(-0.62, 3.18))
        rule = Line(point(-2.54, 2.78), point(1.29, 2.78), color=GOLD, stroke_width=3.5)
        cards = set_deck(mat)
        self.remove(mat.deck)
        self.add(title, *cards)
        self.play(
            Create(rule), pool.load(0.25, 0.0),
            LaggedStart(*(c.animate.move_to(mat.center).scale(0.69) for c in reversed(cards)), lag_ratio=0.03),
            run_time=1.28,
        )
        self.remove(*cards)
        self.add(mat.deck)
        self.wait(0.72)


class S02OneRule(SpokenScene):
    def construct(self):
        mat, pool = table(self, pool=AttentionPool(0.25))
        self.at("start with")
        division = VGroup(*[
            RoundedRectangle(width=3.83, height=2.52, corner_radius=0.10, stroke_color=GREY, stroke_width=3)
            .move_to(mat.center + point(side * 2.02, row * 1.365))
            for side, row in [(-1, 1), (1, 1), (-1, -1), (1, -1)]
        ]).set_z_index(1)
        self.play(LaggedStart(*(Create(cell) for cell in division), lag_ratio=0.25), run_time=2.60)
        self.at("center stack", lead=0.55)
        self.play(
            FadeOut(division),
            mat.dot.animate.set_fill(GOLD, opacity=1).scale(1.13),
            run_time=0.55,
        )
        self.play(mat.dot.animate.set_fill(INK, opacity=1).scale(1 / 1.13), run_time=0.6)
        top, bottom = mat.cue(1, TEAL), mat.cue(-1, PURPLE)
        top_label, bottom_label = heading("top: color", TEAL), heading("bottom: shape", PURPLE)
        self.at("the top row", lead=0.55)
        self.play(FadeIn(top), run_time=0.47)
        self.play(FadeIn(top_label), run_time=0.46)
        self.at("the bottom sorts", lead=0.55)
        self.play(FadeOut(top), FadeIn(bottom), swap(top_label, bottom_label), run_time=0.94)
        self.at("every card carries", lead=0.6)
        sample = card(BLUE, "triangle", mat.center, 0.69)
        self.play(
            FadeOut(bottom), FadeOut(bottom_label), FadeIn(sample), run_time=0.30,
        )
        self.play(sample.animate.scale(2.0).move_to(mat.center + UP * 0.64), run_time=0.76)
        self.at("a color and")
        glyph = sample[2]
        self.play(glyph.animate.set_fill(BLUE, 0.53), run_time=0.46)
        self.at("a shape")
        self.play(glyph.animate.set_fill(BLUE, 1).set_stroke(BLUE_INK, width=7.5), run_time=0.43)
        self.at("one steady rule", lead=0.45)
        self.play(FadeOut(sample), FadeIn(top), run_time=0.38)
        cards, flips = zip(*[
            turn(mat, color, shape, side, 1, 0.88, point(dx, dy))
            for color, shape, side, dx, dy in [
                (BLUE, "triangle", -1, -0.32, 0.34), (ORANGE, "circle", 1, 0.32, 0.34),
                (BLUE, "circle", -1, 0.30, -0.32), (ORANGE, "triangle", 1, -0.30, -0.32),
            ]
        ])
        self.play(LaggedStart(*flips, lag_ratio=0.62), pool.load(0.72, 0), run_time=2.56)
        self.finish()


class S03TaskSwitching(SpokenScene):
    def construct(self):
        mat, pool = table(self, pool=AttentionPool(0.72))
        color_row, shape_row = mat.cue(1, TEAL), mat.cue(-1, PURPLE)
        self.add(color_row)
        flips = [
            turn(mat, BLUE, "circle", -1, 1, 1.60),
            turn(mat, ORANGE, "triangle", 1, -1, 1.55),
            turn(mat, ORANGE, "circle", 1, 1, 1.41),
        ]
        self.at("next alternate")
        self.play(flips[0][1], pool.load(0.58, 0), run_time=1.60)
        self.play(flips[1][1], FadeOut(color_row), FadeIn(shape_row), pool.load(0, 0.64), run_time=1.55)
        self.at("moving back and forth", lead=0.45)
        self.play(flips[2][1], FadeOut(shape_row), FadeIn(color_row), pool.load(0.68, 0), run_time=1.41)
        self.at("task switching")
        title = heading("task switching")
        self.play(FadeIn(title), run_time=0.60)
        self.at("pausing a puzzle")
        down = route(mat.center + point(0.36, 0.96), mat.center + point(0.36, -0.89), PURPLE)
        up = route(mat.center + point(-0.36, -0.89), mat.center + point(-0.36, 0.96), TEAL)
        self.play(GrowArrow(down), FadeOut(color_row), FadeIn(shape_row), pool.load(0.07, 0.62), run_time=1.48)
        self.at("then returning")
        self.play(FadeOut(down), GrowArrow(up), FadeOut(shape_row), FadeIn(color_row), pool.load(0.62, 0.08), run_time=1.30)
        self.at("last rule can hang", lead=0.45)
        sample = card(BLUE, "triangle", mat.center, 0.90)
        old_glow = color_row.copy().set_opacity(0.34)
        self.play(FadeOut(up), FadeIn(sample), run_time=0.40)
        self.play(
            Transform(color_row, old_glow), FadeIn(shape_row),
            sample.animate.move_to(mat.center + point(-0.72, 0.69)),
            pool.load(0.33, 0.38), run_time=0.82,
        )
        self.play(
            sample.animate.move_to(mat.slot(1, -1) + point(-0.09, 0.64)),
            FadeOut(color_row), pool.load(0.0, 0.74), run_time=1.66,
        )
        self.finish()


class S04ClashingCards(SpokenScene):
    def construct(self):
        mat, pool = table(self, pool=AttentionPool(0, 0.74))
        title = heading("task switching")
        self.add(title)
        center_y = MAT_Y
        left = point(mat.x - 2.18, center_y)
        right = point(mat.x + 2.18, center_y)
        blue_circle = card(BLUE, "circle", mat.center, 1.03)
        orange_triangle = card(ORANGE, "triangle", mat.center, 1.03)
        self.at("watch where each")
        self.play(FadeIn(blue_circle), run_time=0.51)
        self.play(blue_circle.animate.move_to(left), run_time=1.30)
        left_arrows = self.paths(mat, left, -1, -1, TEAL, PURPLE)
        left_label = T("same side", 30, INK, weight=BOLD).move_to(point(mat.x - 1.46, -2.40)).set_z_index(5)
        self.at("blue circles stay", lead=0.58)
        self.play(GrowArrow(left_arrows[0]), pool.load(0.66, 0.15), run_time=0.65)
        self.play(GrowArrow(left_arrows[1]), FadeIn(left_label), pool.load(0.15, 0.66), run_time=0.74)
        self.at("orange triangles stay", lead=0.65)
        self.play(FadeIn(orange_triangle), run_time=0.27)
        self.play(orange_triangle.animate.move_to(right), run_time=0.66)
        right_arrows = self.paths(mat, right, 1, 1, TEAL, PURPLE)
        right_label = left_label.copy().set_x(mat.x + 1.46)
        self.play(GrowArrow(right_arrows[0]), pool.load(0.66, 0.15), run_time=0.65)
        self.play(GrowArrow(right_arrows[1]), FadeIn(right_label), pool.load(0.15, 0.66), run_time=0.72)
        self.at("four blue triangles", lead=0.85)
        self.play(
            FadeOut(blue_circle), FadeOut(orange_triangle), FadeOut(left_arrows), FadeOut(right_arrows),
            FadeOut(left_label), FadeOut(right_label), FadeOut(pool), run_time=0.62,
        )
        blue = self.count_cards(mat, BLUE, "triangle", 1)
        orange = self.count_cards(mat, ORANGE, "circle", -1)
        equation = self.math_line(("4", "+", "4", "=", "8"))
        self.at("four blue triangles", lead=0.23)
        self.play(FadeIn(equation[0]), self.deal(blue, mat), run_time=0.75)
        self.at("plus four orange", lead=0.13)
        self.play(FadeIn(equation[1]), run_time=0.28)
        self.at("four orange circles", lead=0.14)
        self.play(FadeIn(equation[2]), self.deal(orange, mat), run_time=0.86)
        self.at("make eight cards", lead=0.16)
        self.play(FadeIn(equation[3]), FadeIn(equation[4]), run_time=0.54)
        ratio = self.math_line(("8", "÷", "16", "=", "½"))
        self.at("eight divided by", lead=0.47)
        self.play(swap(equation, ratio[0], run_time=0.57))
        self.play(FadeIn(ratio[1]), run_time=0.31)
        self.at("by sixteen", lead=0.10)
        self.play(FadeIn(ratio[2]), run_time=0.43)
        self.at("half the deck", lead=0.35)
        self.play(FadeIn(ratio[3]), FadeIn(ratio[4]), run_time=0.53)
        self.at("clashing cards point", lead=0.25)
        self.play(FadeOut(blue), FadeOut(orange), FadeOut(ratio), FadeOut(title), run_time=0.40)
        sample = card(BLUE, "triangle", mat.center, 1.16)
        clash = heading("clashing cards", RED)
        blue_routes = self.paths(mat, mat.center, -1, 1, RED, RED)
        orange_routes = self.paths(mat, mat.center, 1, -1, RED, RED)
        self.play(FadeIn(sample), FadeIn(clash), run_time=0.34)
        self.play(GrowArrow(blue_routes[0]), GrowArrow(blue_routes[1]), run_time=0.82)
        other = card(ORANGE, "circle", mat.center, 1.16)
        self.play(FadeOut(blue_routes), swap(sample, other), run_time=0.57)
        self.play(GrowArrow(orange_routes[0]), GrowArrow(orange_routes[1]), run_time=0.96)
        self.finish()

    @staticmethod
    def paths(mat, center, top_side, bottom_side, top_color, bottom_color):
        arrows = VGroup()
        for side, row, color in [(top_side, 1, top_color), (bottom_side, -1, bottom_color)]:
            target = mat.marker(side, row)
            direction = normalize(target - center)
            arrows.add(route(center + direction * 0.68, target - direction * 0.57, color))
        return arrows

    @staticmethod
    def count_cards(mat, color, shape, row):
        return VGroup(*[
            card(color, shape, mat.center + point(x, row * 1.22), 0.94)
            for x in (-1.82, -0.61, 0.61, 1.82)
        ])

    @staticmethod
    def deal(cards, mat):
        return LaggedStart(*(FadeIn(c, target_position=mat.center) for c in cards), lag_ratio=0.18)

    @staticmethod
    def math_line(tokens):
        line = VGroup(*[M(token, 52, GOLD if i == 4 else TEXT) for i, token in enumerate(tokens)])
        return line.arrange(RIGHT, buff=0.16).move_to(point(4.55, 0.35))


class S05GuidingIdeaDivided(SpokenScene):
    def construct(self):
        mat, pool = table(self, pool=AttentionPool(0.0, 0.71))
        color_row, shape_row = mat.cue(1, TEAL), mat.cue(-1, PURPLE)
        switching = heading("task switching")
        self.add(shape_row, switching)
        sample, flip = turn(mat, BLUE, "circle", -1, 1, 2.24)
        self.at("switching rules")
        self.play(flip, FadeOut(shape_row), FadeIn(color_row), pool.load(0.71, 0.0), run_time=2.24)
        self.at("doing two active jobs", lead=0.55)
        self.play(FadeIn(shape_row), pool.load(0.56, 0.56), run_time=1.95)
        self.at("divided attention")
        divided = heading("divided attention")
        self.play(swap(switching, divided, run_time=0.80))
        ear = ear_icon(point(3.34, 0.93))
        knot = knot_icon(point(3.34, -1.10))
        self.at("picture listening", lead=0.35)
        ear_panel = RoundedRectangle(
            width=1.97, height=1.56, corner_radius=0.20, stroke_width=2.8,
            stroke_color=PURPLE, fill_color=PURPLE, fill_opacity=0.28,
        ).move_to(ear)
        lace_panel = RoundedRectangle(
            width=1.97, height=1.56, corner_radius=0.20, stroke_width=2.8,
            stroke_color=TEAL, fill_color=TEAL, fill_opacity=0.28,
        ).move_to(knot)
        self.play(FadeIn(ear_panel), Create(ear), run_time=1.21)
        self.at("tying shoelaces", lead=0.4)
        self.play(FadeIn(lace_panel), Create(knot), run_time=0.87)
        self.play(
            ear_panel.animate.set_fill(PURPLE, 0.43), lace_panel.animate.set_fill(TEAL, 0.43),
            pool.load(0.72, 0.72), run_time=0.96,
        )
        self.at("both tests share")
        self.play(
            FadeOut(knot), FadeOut(ear), FadeOut(ear_panel), FadeOut(lace_panel),
            FadeOut(shape_row), FadeOut(color_row),
            pool.rim.animate.set_stroke(GOLD, width=8), run_time=1.04,
        )
        self.at("one brain has")
        self.play(pool.load(0.77, 0.84), run_time=1.65)
        self.play(pool.load(0.67, 0.75), pool.rim.animate.set_stroke(GOLD, width=3.5), run_time=1.15)
        self.finish()


class S06TwoSenses(SpokenScene):
    def construct(self):
        mat, pool = table(self, pool=AttentionPool(0.67, 0.75))
        divided = heading("divided attention")
        color_row = mat.cue(1, TEAL)
        self.add(divided)
        self.at("that limit holds")
        self.play(FadeIn(color_row), pool.load(0.55, 0.61), run_time=1.03)
        first, flip = turn(mat, BLUE, "triangle", -1, 1, 1.72)
        self.play(flip)
        self.at("eyes and hands", lead=0.38)
        sorting = heading("eyes + hands: color", TEAL)
        second, flip = turn(mat, ORANGE, "triangle", 1, 1, 1.72)
        self.play(swap(divided, sorting), flip, run_time=1.75)
        listen = T("ears + voice:\nanimals", 26, PURPLE, weight=BOLD, line_spacing=0.83).move_to(point(3.31, 1.77))
        self.at("ears listen to words", lead=0.34)
        self.play(FadeIn(listen), run_time=0.36)
        wave_in = wave(point(-6.58, -3.40), size=0.57)
        self.play(
            wave_in.animate.shift(RIGHT * 9.27),
            run_time=0.86,
        )
        self.play(FadeOut(wave_in), run_time=0.23)
        word_at = point(3.30, -0.10)
        cup = ring_word("cup", word_at)
        self.play(FadeIn(cup), run_time=0.37)
        self.at("call out animal")
        dog = ring_word("dog", word_at)
        next_blue, flip = turn(mat, BLUE, "circle", -1, 1, 1.50, point(-0.35, 0.35))
        self.play(swap(cup, dog, run_time=0.61), flip)
        self.at("hear an animal", lead=0.4)
        animal_at = point(3.32, -1.45)
        call = T("Animal", 33, PURPLE, weight=BOLD).move_to(animal_at)
        self.play(dog.box.animate.set_fill(PURPLE, opacity=0.38), FadeIn(call), run_time=0.57)
        next_orange, flip = turn(mat, ORANGE, "circle", 1, 1, 1.33, point(0.38, 0.33))
        self.play(flip)
        self.at("these separate body", lead=0.68)
        shoe = ring_word("shoe", word_at)
        self.play(swap(dog, shoe, run_time=0.53), FadeOut(call, run_time=0.23))
        # Two input routes remain distinct until the active-choice beat.
        card_line = route(point(2.24, 0.98), point(4.35, 0.98), TEAL)
        voice_line = route(point(2.24, -1.06), point(4.35, -1.06), PURPLE)
        self.play(GrowArrow(card_line), run_time=0.61)
        self.play(GrowArrow(voice_line), run_time=0.72)
        self.at("could work independently", lead=0.28)
        cloud = ring_word("cloud", word_at)
        self.play(swap(shoe, cloud, run_time=0.57))
        third, flip = turn(mat, BLUE, "circle", -1, 1, 1.58, point(0.37, -0.53))
        self.play(flip)
        self.at("yet both jobs", lead=0.35)
        frog = ring_word("frog", word_at)
        # The request badge is above the second route, so route the upper arrow above it as well.
        shared_card = VGroup(
            Line(point(2.24, 0.98), point(4.36, 0.98), color=TEAL, stroke_width=5),
            route(point(4.36, 0.98), point(4.65, 0.05), TEAL),
        ).set_z_index(4)
        shared_word = VGroup(
            Line(point(2.24, -1.06), point(4.36, -1.06), color=PURPLE, stroke_width=5),
            route(point(4.36, -1.06), point(4.65, -0.11), PURPLE),
        ).set_z_index(4)
        self.play(swap(cloud, frog), run_time=0.72)
        self.at("an active choice")
        active_card = SurroundingRectangle(third, color=TEAL, buff=0.15, corner_radius=0.12, stroke_width=4).set_z_index(4)
        self.play(
            FadeIn(active_card), frog.box.animate.set_fill(PURPLE, 0.37), FadeIn(call),
            run_time=0.54,
        )
        self.at("from one brain", lead=0.5)
        self.play(FadeOut(card_line), FadeOut(voice_line), run_time=0.29)
        self.play(
            Create(shared_card), Create(shared_word), pool.load(0.79, 0.83),
            pool.rim.animate.set_stroke(GOLD, width=7.5), run_time=1.47,
        )
        self.play(pool.rim.animate.set_stroke(GOLD, width=3.5), FadeOut(call), run_time=0.45)
        self.finish()


class S07Predict(SpokenScene):
    def construct(self):
        mat, pool = table(self, pool=AttentionPool(0.79, 0.83))
        self.at("now test that rule")
        self.play(
            mat.animate.shift(LEFT * (TABLE_CENTER - COMPARE_CENTER)), pool.load(0, 0),
            run_time=1.36,
        )
        # The mat translates as one piece. Rebuild from the comparison anchor for new cards.
        self.remove(mat)
        mat, sample, dog, left, path, feet, music, right = comparison()
        self.add(mat)
        self.at("picture walking down", lead=0.62)
        self.play(Create(path), run_time=0.65)
        self.play(LaggedStart(*(FadeIn(step, shift=UP * 0.20) for step in feet), lag_ratio=0.4), run_time=1.6)
        self.at("humming a tune", lead=0.36)
        self.play(LaggedStart(*(FadeIn(tone, shift=UP * 0.18) for tone in music), lag_ratio=0.24), run_time=1.15)
        self.at("that combines two jobs")
        self.play(FadeIn(right), run_time=0.51)
        self.at("might walking and humming", lead=0.68)
        q = question_card(QUESTION, **QUESTION_STYLE)
        self.play(FadeIn(q), run_time=0.64)
        self.at("than sorting cards", lead=0.65)
        self.play(FadeIn(sample, target_position=mat.center), run_time=1.16)
        self.at("checking new words", lead=0.10)
        self.play(
            FadeIn(dog, shift=LEFT * 1.34 + DOWN * 0.40, run_time=2.07, rate_func=linear),
            FadeIn(left, run_time=0.50),
        )
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        mat, *examples = comparison()
        table(self, mat=mat)
        self.add(*examples, question_card(QUESTION, **QUESTION_STYLE))
        self.wait(float(os.environ["KX_DURATION"]))


class S09Reveal(SpokenScene):
    def construct(self):
        mat, sample, dog, left, path, feet, music, right = comparison()
        _, pool = table(self, mat)
        q = question_card(QUESTION, **QUESTION_STYLE)
        self.add(sample, dog, left, path, feet, music, right, q)
        familiar = T("familiar\nroutines", 31, TEAL, weight=BOLD, line_spacing=0.8).move_to(right)
        corridor = RoundedRectangle(
            width=1.28, height=3.36, corner_radius=0.12, stroke_width=0,
            fill_color=TEAL, fill_opacity=0.34,
        ).move_to(point(2.75, -0.615)).set_z_index(-1)
        walked = ValueTracker(0)
        trail = always_redraw(lambda: RoundedRectangle(
            width=1.20, height=max(0.022, walked.get_value()),
            corner_radius=min(0.12, max(0.011, walked.get_value() / 2)),
            stroke_width=0, fill_color=TEAL, fill_opacity=0.55 if walked.get_value() > 0.02 else 0,
        ).move_to(point(2.75, -2.27 + max(0.022, walked.get_value()) / 2)).set_z_index(-0.5))
        self.at("it can feel smoother", lead=0)
        self.play(
            FadeOut(q, run_time=0.58), FadeIn(corridor, run_time=0.45, rate_func=linear),
            path.animate(run_time=0.80).set_stroke(TEAL, width=4.2),
        )
        self.add(trail)
        self.at("walking and humming are")
        self.play(swap(right, familiar), walked.animate.set_value(1.10), pool.load(0.29, 0.25), run_time=1.58)
        self.at("few fresh choices", lead=0.46)
        self.play(
            walked.animate.set_value(2.0),
            LaggedStart(*(step.animate.set_color(TEXT) for step in feet[:2]), lag_ratio=0.38),
            pool.load(0.25, 0.21), run_time=1.55,
        )
        self.at("combining two jobs", lead=0.4)
        self.play(
            walked.animate.set_value(3.27),
            LaggedStart(*(step.animate.set_color(TEXT) for step in feet[2:]), lag_ratio=0.34),
            LaggedStart(*(tone.animate.set_color(TEXT) for tone in music), lag_ratio=0.34),
            pool.load(0.32, 0.27), run_time=2.10,
        )
        self.at("routines carry the load", lead=0.18)
        self.play(
            music.animate.set_color(PURPLE), feet.animate.set_color(TEAL), pool.load(0.29, 0.24),
            FadeOut(corridor), run_time=1.48,
        )
        self.at("fresh choices on every", lead=0.4)
        cards_color = mat.cue(1, TEAL)
        fresh = heading("fresh choices", GOLD, x=mat.x)
        trail.clear_updaters()
        self.play(
            FadeOut(familiar), FadeOut(trail), FadeIn(fresh), FadeIn(cards_color),
            path.animate.set_stroke(GREY, width=2.3), run_time=0.59,
        )
        selected = SurroundingRectangle(sample, color=TEAL, buff=0.13, corner_radius=0.10, stroke_width=5).set_z_index(4)
        self.play(
            Create(selected), dog.box.animate.set_stroke(PURPLE, width=6),
            pool.load(0.76, 0.80), run_time=1.95,
        )
        self.play(pool.load(0.81, 0.87), pool.rim.animate.set_stroke(GOLD, width=6.5), run_time=1.45)
        self.finish()


class S10Observe(SpokenScene):
    def construct(self):
        self.camera.background_color = TABLE
        mat = SortingMat(COMPARE_CENTER)
        self.add(mat)
        clock, hand = stopwatch(point(4.40, 0.94))
        self.at("at the table")
        self.play(mat.animate.shift(RIGHT * (TABLE_CENTER - COMPARE_CENTER)), FadeIn(clock), run_time=0.95)
        self.remove(mat)
        mat = SortingMat()
        self.add(mat)
        time_label = heading("time each round")
        self.at("time each round")
        self.play(
            FadeIn(time_label), Rotate(hand, angle=-TAU / 3, about_point=clock[0].get_center()),
            run_time=1.78,
        )
        slip_title = heading("count slips")
        self.at("count sorting mistakes")
        self.play(
            swap(time_label, slip_title),
            Rotate(hand, angle=-TAU / 4, about_point=clock[0].get_center()), run_time=1.48,
        )
        self.at("on a shape turn", lead=0.52)
        turn_title = heading("shape turn", PURPLE)
        triangle_box = mat.cue(-1, PURPLE, sides=(1,))
        self.play(FadeIn(triangle_box), swap(slip_title, turn_title), run_time=0.76)
        self.at("a blue triangle", lead=0.4)
        sample = card(BLUE, "triangle", mat.center, 0.72)
        self.play(FadeIn(sample), run_time=0.24)
        raised = mat.center + point(0.1, 0.37)
        self.play(sample.animate.move_to(raised).scale(1.22), run_time=0.87)
        right_route = route(mat.center + point(0.54, -0.35), mat.slot(1, -1) + point(-0.41, 0.13), PURPLE)
        self.at("belongs with triangles")
        self.play(GrowArrow(right_route), run_time=0.85)
        self.at("but still matches")
        blue_target = mat.slot(-1, 1)
        under = VGroup(
            card(BLUE, "circle", blue_target + point(-0.46, -0.32), 0.87),
            card(BLUE, "circle", blue_target + point(0.42, 0.35), 0.87),
        )
        sample.set_z_index(7)
        slip = Line(point(3.54, -1.70), point(3.54, -0.94), color=RED, stroke_width=9)
        slip_label = T("slip", 31, RED, weight=BOLD).move_to(point(4.19, -1.32))
        self.play(FadeOut(right_route), FadeIn(under), run_time=0.35)
        self.play(MoveAlongPath(sample, ArcBetweenPoints(raised, blue_target, angle=0.22)), run_time=0.99)
        self.play(Create(slip), FadeIn(slip_label), run_time=0.34)
        self.at("finished piles hide", lead=0.45)
        match = T("matches the\nblue box", 31, TEXT, weight=BOLD, line_spacing=0.82).move_to(point(4.35, 2.12))
        detail = VGroup(*[c.copy().set_z_index(8) for c in under], sample.copy().set_z_index(9))
        self.play(FadeOut(triangle_box), FadeOut(turn_title), FadeOut(clock), run_time=0.54)
        self.add(detail)
        self.play(
            detail.animate(run_time=0.80).scale(1.40).move_to(point(4.31, 0.47)),
            FadeIn(match, run_time=0.40),
        )
        self.at("tally them as cards", lead=0.25)
        self.play(
            FadeOut(detail), FadeOut(match),
            slip.animate.set_stroke(RED, width=13), run_time=0.88,
        )
        self.play(slip.animate.set_stroke(RED, width=8), run_time=0.48)
        self.at("short 16 card rounds", lead=0.55)
        vary = heading("short runs vary")
        self.play(FadeOut(slip), FadeOut(slip_label), FadeIn(vary), run_time=0.50)
        # Different ring sweeps are illustrative, with no scores or target times.
        trials = VGroup(*[
            VGroup(
                Circle(radius=0.43, color=GREY, stroke_width=3).move_to(point(3.05 + i * 1.17, 0.35)),
                Arc(
                    radius=0.43, angle=-span, start_angle=PI / 2,
                    arc_center=point(3.05 + i * 1.17, 0.35), color=GOLD, stroke_width=6.5,
                ),
            ) for i, span in enumerate((2.10, 4.22, 3.16))
        ])
        self.play(
            LaggedStart(*(AnimationGroup(FadeIn(ring), Create(sweep)) for ring, sweep in trials), lag_ratio=0.47),
            FadeIn(scope_tag(size=28, color=TEXT)), run_time=2.63,
        )
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        mat, pool = table(self)
        clock, hand = stopwatch(point(3.47, 0.91))
        self.add(clock)
        self.at("treat every round")
        title = heading("a window into attention", GOLD)
        self.play(FadeIn(title), pool.load(0.47, 0.0), run_time=1.48)
        self.play(Rotate(hand, angle=-2.35, about_point=clock[0].get_center()), run_time=2.08)
        self.at("swap seats later")
        self.play(FadeOut(title), run_time=0.37)
        self.play(
            MoveAlongPath(clock, ArcBetweenPoints(clock.get_center(), point(-3.89, -0.14), angle=-0.29)),
            run_time=2.22,
        )
        self.at("without comparing adult")
        self.play(Rotate(hand, angle=-1.51, about_point=clock[0].get_center()), run_time=1.65)
        self.play(FadeOut(clock), run_time=0.48)
        self.at("whether switching rules", lead=0.68)
        top, bottom = mat.cue(1, TEAL), mat.cue(-1, PURPLE)
        color_sample, flip = turn(mat, BLUE, "circle", -1, 1, 1.00)
        self.play(FadeIn(top), flip, pool.load(0.66, 0), run_time=1.00)
        shape_sample, flip = turn(mat, ORANGE, "triangle", 1, -1, 0.87)
        self.play(FadeOut(top), FadeIn(bottom), flip, pool.load(0, 0.68), run_time=0.87)
        self.at("sorting while listening")
        dog = ring_word("dog", point(3.30, -0.10))
        self.play(FadeOut(bottom), FadeOut(shape_sample), FadeIn(top), FadeIn(dog), pool.load(0.49, 0.54), run_time=0.73)
        self.at("both jobs draw")
        next_card, flip = turn(mat, ORANGE, "circle", 1, 1, 1.28)
        self.play(flip, dog.box.animate.set_stroke(PURPLE, width=5), pool.load(0.71, 0.73), run_time=1.28)
        self.at("one limited pool")
        self.play(pool.rim.animate.set_stroke(GOLD, width=8.0), pool.load(0.80, 0.82), run_time=1.03)
        self.finish()


class S12End(EndCard):
    LINE = "One brain has limited attention, so two active jobs compete."
