"""Habits and Divided Attention, staged on the café tabletop."""
from bp_parts import *
from bp_style import EndCard

# TEAL: goal and deliberate selection. PURPLE: competing word or conversation.
# GOLD_ORANGE: unexpected road hazard. IVORY: paper, props and neutral labels.
# INK_BLUE: the actual stimulus color, independent of the diagram's colors.
PURPLE = "#A888E0"
GOLD_ORANGE = "#F4AA50"
IVORY = "#F4E8D1"
INK_BLUE = "#205AC4"
WORD_PURPLE = "#8968B0"
WOOD = "#625250"
WOOD_EDGE = "#352E38"
TABLE_INSET = "#302A34"
GLASS = "#213748"
ROAD = "#51596C"
ICE = "#A9DDE6"

CARD_AT = (-4.04, 0.14)
RESPONSE_AT = (4.95, 0.03)
CONFLICT_AT = (-3.76, 0.40)
SQUARES_AT = (0.37, 0.40)
TIMER_AT = (4.48, 0.78)
WORD_HOME = (-0.32, 1.24)
WORD_FORWARD = (1.84, 1.24)
INK_HOME = (-0.28, -0.98)
INK_FORWARD = (1.60, -0.98)
TASK_APPROACH = ((2.22, 0.79), (2.22, -0.86))
TASK_TARGETS = ((1.91, 0.49), (2.53, -0.56))
NUMBER_AT = (-2.88, 2.25)
WALK_START = (-5.08, -0.77)
THRESHOLD = (0.70, -0.77)
QUESTION = "Where is rehearsal harder?"
CONFLICT_SECONDS = 110.3
SQUARE_SECONDS = 63.3
VOICE_AT = (4.00, 1.03)
VOICE_HEARD_AT = (2.66, 0.03)
MINI_CAR_AT = (-5.06, 1.28)
SPEECH_INPUT_Y = -1.22
MINI_CAR_AT = (-5.06, 1.28)
SPEECH_INPUT_Y = -1.19


def pt(x, y):
    return np.array([x, y, 0.0])


def panel(width, height, at, color, radius=0.18):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        stroke_width=0, fill_color=color, fill_opacity=1,
    ).move_to(pt(*at))


def path(points, color, width=4):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [pt(*point) for point in points]
    )


def tabletop():
    """Match the wood surface and its landmarks in Selective Attention and Awareness."""
    rim = Polygon(pt(-6.54, -2.96), pt(6.54, -2.96), pt(6.28, 2.77), pt(-6.28, 2.77),
                  stroke_width=0, fill_color=WOOD_EDGE, fill_opacity=1)
    face = Polygon(pt(-6.52, -2.68), pt(6.52, -2.68), pt(6.26, 2.77), pt(-6.26, 2.77),
                   stroke_width=0, fill_color=WOOD, fill_opacity=1)
    edge = path([(-6.25, 2.74), (6.25, 2.74)], "#AD8D75", 3.1)
    window = panel(12.48, 1.04, (0, 3.14), GLASS, 0.07)
    mullion = panel(0.13, 1.04, (-2.67, 3.14), WOOD_EDGE, 0.025)
    return VGroup(window, mullion, rim, face, edge).set_z_index(-20)


def corners(at, width, height, color=TEAL, arm=0.37, vertical_arm=None):
    """Open corners frame the active goal without suggesting a solid barrier."""
    x, y = at
    marks = VGroup()
    for sx, sy in [(-1, 1), (1, 1), (1, -1), (-1, -1)]:
        a, b = x + sx * width / 2, y + sy * height / 2
        marks.add(path([(a - sx * arm, b), (a, b),
                        (a, b - sy * (vertical_arm or arm))], color, 5))
    return marks


def scope():
    return scope_tag("schematic", size=28, color=IVORY).shift(LEFT * 0.24 + UP * 0.03).set_z_index(10)


def stimulus(at=CARD_AT):
    face = panel(4.14, 4.35, at, IVORY)
    word = T("RED", 105, INK_BLUE, weight=BOLD).move_to(face).shift(UP * 0.13)
    swatch = panel(0.53, 0.24, (at[0], at[1] - 1.43), INK_BLUE, 0.07)
    return VGroup(face, word), swatch


def response(at=RESPONSE_AT):
    return panel(2.52, 1.88, at, IVORY, 0.19)


def strip(at, color, width=3.33, height=0.78, tapered=True):
    x, y = at
    a, b, h = x - width / 2, x + width / 2, height / 2
    if not tapered:
        return panel(width, height, at, color)
    return Polygon(
        pt(a, y + h), pt(b - 0.4, y + h), pt(b, y), pt(b - 0.4, y - h),
        pt(a, y - h), pt(a - 0.08, y), stroke_width=0, fill_color=color, fill_opacity=1,
    )


def word_strip(at=WORD_FORWARD):
    ribbon = strip(at, WORD_PURPLE)
    word = T("RED", 32, IVORY, weight=BOLD).move_to(pt(at[0] - 0.10, at[1]))
    return VGroup(ribbon, word)


def naming_goal():
    return corners(CARD_AT, 4.61, 4.80)


def goal_label():
    return T("Name the ink", 34, TEAL, weight=BOLD).move_to(pt(CARD_AT[0] - 0.36, 3.23))


def processing_labels():
    return (
        T("Automatic processing", 32, IVORY).move_to(pt(1.48, 2.03)),
        T("Controlled processing", 32, IVORY).move_to(pt(1.48, -1.79)),
    )


def stimulus_connections():
    word = Polygon(pt(-2.06, 1.38), pt(0.45, 1.53), pt(0.45, 0.95), pt(-2.06, 1.10),
                   fill_color=WORD_PURPLE, fill_opacity=1, stroke_width=0)
    ink = Polygon(pt(-3.68, -1.35), pt(0.14, -1.25), pt(0.14, -0.71), pt(-3.68, -1.22),
                  fill_color=TEAL, fill_opacity=1, stroke_width=0)
    return word, ink


def test_sheet(at, squares=False):
    """Sample rows, drawn abstractly so the paper is not mistaken for the full list."""
    x, y = at
    paper = panel(3.44, 4.20, at, IVORY)
    colors = [INK_BLUE, "#B64043", "#34745E", "#8451A5"]
    rows = VGroup()
    for row in range(6):
        for col in range(4):
            cell = (x - 1.15 + 0.77 * col, y + 1.27 - 0.50 * row)
            w, h = (0.30, 0.30) if squares else (0.44, 0.13)
            rows.add(panel(w, h, cell, colors[(row + col) % len(colors)], 0.018))
    return VGroup(paper, rows)


def cost_sheet(at, squares=False):
    return test_sheet(at, squares=squares).stretch_to_fit_height(3.85).shift(UP * 0.25)


def stopwatch(initial=0):
    """The running timer and its face are driven by the same elapsed value."""
    center = pt(*TIMER_AT)
    clock = ValueTracker(initial)
    face = Circle(radius=1.19, stroke_width=4, stroke_color=IVORY,
                  fill_color=TABLE_INSET, fill_opacity=1).move_to(center)
    crown = panel(0.44, 0.23, (TIMER_AT[0], TIMER_AT[1] + 1.35), IVORY, 0.04)
    ticks = VGroup(*[
        Line(center + 0.88 * unit, center + 1.02 * unit, color=IVORY, stroke_width=3)
        for unit in (UP, RIGHT, DOWN, LEFT)
    ])

    def hands():
        angle = max(0.001, TAU * clock.get_value() / 120)
        rim = Sector(radius=1.04, start_angle=PI / 2 - angle, angle=angle,
                     color="#6CAFB6", fill_opacity=1, stroke_width=0).shift(center)
        tip = center + 0.89 * pt(np.sin(angle), np.cos(angle))
        hand = Line(center, tip, stroke_width=5, color=IVORY)
        return VGroup(rim, hand, Dot(center, radius=0.063, color=TEAL))

    return VGroup(face, crown, always_redraw(hands), ticks), clock


def cost_labels():
    conflict = T("Conflict", 30, IVORY).move_to(pt(CONFLICT_AT[0], -1.67))
    squares = T("Squares", 30, IVORY).move_to(pt(SQUARES_AT[0], -1.67))
    explanation = caption("Conflict − squares = extra time", 32, IVORY, y=-3.22).shift(RIGHT * 0.9)
    return conflict, squares, explanation


def cost_result():
    difference = CONFLICT_SECONDS - SQUARE_SECONDS
    equation = f"{CONFLICT_SECONDS:.1f} s − {SQUARE_SECONDS:.1f} s = {difference:.1f} s"
    formula = M(equation, 41, IVORY).move_to(pt(-1.83, -2.34))
    mean = T("Mean time per card", 29, IVORY).move_to(pt(4.40, -2.34))
    return formula, mean


def work_area():
    return corners((2.11, 0.12), 4.25, 4.18, arm=0.53, vertical_arm=2.09).set_z_index(-1)


def task_strips(positions=TASK_TARGETS):
    return tuple(
        VGroup(strip(at, IVORY, width=4.48, height=1.04),
               T(label, 32, TABLE_INSET, weight=BOLD).move_to(pt(*at)))
        for at, label in zip(positions, ("Task A", "Task B"))
    )


def hallway():
    face = Polygon(
        pt(-6.14, -0.77), pt(0.80, -0.77), pt(0.80, -1.70), pt(-6.14, -1.70),
        stroke_width=0, fill_color=ROAD, fill_opacity=1,
    )
    edge = path([(-6.14, -0.77), (0.80, -0.77)], IVORY, 4.4)
    return VGroup(face, edge)


STEP_TOP = [(0.80, -0.77), (1.53, -0.77), (1.53, -1.02), (2.27, -1.02),
            (2.27, -1.27), (3.01, -1.27), (3.01, -1.52), (3.75, -1.52),
            (3.75, -1.77), (4.49, -1.77), (4.49, -2.02), (5.91, -2.02)]
LAST_ICE_STEP = (3.29, -1.52)


def stairs():
    side = Polygon(
        *[pt(*point) for point in STEP_TOP], pt(5.91, -2.48), pt(0.80, -2.48),
        stroke_width=0, fill_color="#436675", fill_opacity=1,
    )
    frost = VGroup(*[
        Polygon(pt(x + 0.05, y - 0.01), pt(x + 0.64, y - 0.01),
                pt(x + 0.43, y - 0.16), pt(x + 0.20, y - 0.11),
                stroke_width=0, fill_color=ICE, fill_opacity=1)
        for x, y in STEP_TOP[::2]
    ])
    top = path(STEP_TOP, ICE, 5)
    return VGroup(side, top, frost)


def number_strip():
    x, y = NUMBER_AT
    base = panel(6.45, 1.12, NUMBER_AT, IVORY)
    places = VGroup(*[
        panel(0.47, 0.43, (x + 0.69 * (i - 3), y), "#535765", 0.09)
        for i in range(7)
    ])
    band = panel(5.46, 0.27, (x, y), "#A4A1A4", 0.06)
    marker = panel(0.12, 0.38, (x + 0.21, y), "#545062", 0.03)
    return base, places, VGroup(band, marker)


def rehearsal_goal():
    return corners(NUMBER_AT, 6.86, 1.58)


def walker(at, stride=0.0, balance=0.0):
    """Side view, with a walking stride or outstretched balancing arms."""
    x, y = at
    hip, shoulder = pt(x, y + 0.71), pt(x + 0.05, y + 1.22)
    front = pt(x + 0.23 + stride, y + 0.06)
    back = pt(x - 0.27 - stride, y + 0.06 + 0.20 * abs(stride))
    legs = VGroup(
        Line(hip, back, stroke_width=15, color="#BBC2CC"),
        Line(hip, front, stroke_width=15, color=IVORY),
        Line(front, front + RIGHT * 0.16, stroke_width=7, color=IVORY),
        Line(back, back + RIGHT * 0.14, stroke_width=7, color="#A9A8BA"),
    )
    coat = Polygon(
        hip + LEFT * 0.37, hip + RIGHT * 0.37, shoulder + RIGHT * 0.25 + UP * 0.06,
        shoulder + LEFT * 0.24 + UP * 0.06, stroke_width=0, fill_color="#D9DACA", fill_opacity=1,
    )
    arms = VGroup(
        path([(shoulder[0] - 0.08, shoulder[1]),
              (x - 0.28 - balance, y + 0.91 + 0.53 * balance),
              (x - 0.36 - 1.7 * balance - stride * 0.45, y + 0.73 + 1.14 * balance)], "#D9DACA", 13),
        path([(shoulder[0] + 0.04, shoulder[1] + 0.01),
              (x + 0.25 + balance, y + 0.98 + 0.37 * balance),
              (x + 0.34 + 1.7 * balance + stride * 0.45, y + 0.79 + 0.82 * balance)], "#D9DACA", 13),
    )
    head = Circle(radius=0.244, fill_color=IVORY, fill_opacity=1, stroke_width=0).move_to(pt(x + 0.10, y + 1.51))
    hair = Arc(radius=0.24, start_angle=0.31, angle=2.77, arc_center=head.get_center(),
               stroke_color=WOOD_EDGE, stroke_width=5)
    person = VGroup(legs, arms, coat, head, hair)
    return person.scale(1.31, about_point=pt(x, y))


def walk_to(figure, poses, run_time):
    return Succession(*[
        Transform(figure, walker(at, stride, balance), rate_func=linear)
        for at, stride, balance in poses
    ], run_time=run_time, rate_func=linear)


def prediction_question():
    card = question_card(QUESTION, size=34, color=TABLE_INSET, y=-2.23, left=-5.78)
    paper = panel(card.question.width + 0.58, 0.69, tuple(card.get_center()[:2]), IVORY, 0.14)
    return VGroup(paper, card)


def memory_backing():
    return panel(6.85, 1.55, NUMBER_AT, "#406268", 0.22).set_z_index(-2)


def balance_backing():
    return panel(11.47, 5.65, (-0.43, 0.28), "#426063", 0.22).set_z_index(-2)


def road():
    asphalt = Polygon(
        pt(-6.20, -2.72), pt(0.94, -2.72), pt(-0.99, 2.58), pt(-4.50, 2.58),
        fill_color=ROAD, fill_opacity=1, stroke_width=0,
    )
    edges = VGroup(
        path([(-6.20, -2.72), (-4.50, 2.58)], "#B5C4CC", 4),
        path([(0.94, -2.72), (-0.99, 2.58)], "#B5C4CC", 4),
    )
    lane = VGroup(*[
        path([(-2.74, y), (-2.74, y + 0.31)], "#ACC1CA", 4)
        for y in [-2.48, -1.62, -0.76, 0.10, 0.96, 1.82]
    ])
    return VGroup(asphalt, edges, lane)


def rear_car(at=(-2.74, 1.38), scale=1.0):
    x, y = at
    body = panel(2.25 * scale, 0.94 * scale, at, "#25293A", 0.15 * scale)
    window = panel(1.41 * scale, 0.34 * scale, (x, y + 0.36 * scale), "#7C8D9B", 0.10 * scale)
    lamps = VGroup(*[
        panel(0.39 * scale, 0.20 * scale, (x + sign * 0.69 * scale, y - 0.16 * scale), RED, 0.055 * scale)
        for sign in (-1, 1)
    ])
    return VGroup(body, window), lamps


def driver():
    at = (-2.74, -1.61)
    wheel = Circle(radius=0.57, color=IVORY, stroke_width=6).move_to(pt(-2.74, -0.77))
    shoulders = panel(2.45, 0.76, (-2.74, -2.08), TEAL, 0.35)
    head = Circle(radius=0.51, fill_color=IVORY, fill_opacity=1, stroke_width=0).move_to(pt(*at))
    arms = VGroup(
        path([(-3.63, -2.11), (-3.86, -1.58), (-3.27, -0.87)], TEAL, 13),
        path([(-1.85, -2.11), (-1.62, -1.58), (-2.21, -0.87)], TEAL, 13),
    )
    return VGroup(wheel, arms, shoulders, head)


def voice_wave(at=VOICE_AT, scale=1.0):
    x, y = at
    points = [(-1.69, 0), (-1.22, 0), (-0.98, 0.32), (-0.72, -0.39),
              (-0.40, 0.70), (-0.06, -0.69), (0.28, 0.43), (0.59, -0.27),
              (0.87, 0.17), (1.14, 0), (1.69, 0)]
    wave = VMobject(stroke_color=PURPLE, stroke_width=6)
    return wave.set_points_smoothly([pt(x + a * scale, y + b * scale) for a, b in points])


def voice_tab(at=VOICE_AT):
    return panel(4.47, 2.22, at, "#4D3E60", 0.24)


def driving_goal():
    return corners((0, -0.05), 12.84, 5.70, arm=0.52)


def driving_backing():
    return panel(12.35, 5.67, (0, -0.04), "#3D595C", 0.27).set_z_index(-2)


def mini_driver():
    return driver().scale(0.50).move_to(pt(-5.06, 0.08))


def gaze(person, car):
    origin = person[-1].get_top()
    target = car[0].get_bottom()
    return Polygon(origin, target + LEFT * 0.51, target + RIGHT * 0.51,
                   fill_color="#B6B8BD", fill_opacity=0.79, stroke_width=0).set_z_index(1)


def reply():
    return strip((4.52, -0.43), PURPLE, width=1.44, height=0.65, tapered=False)


def mini_road():
    return VGroup(
        panel(2.42, 1.56, (-5.06, 1.04), ROAD),
        path([(-5.94, 0.48), (-5.94, 1.59)], "#B5C4CC", 3.5),
        path([(-4.18, 0.48), (-4.18, 1.59)], "#B5C4CC", 3.5),
    )


def hazard_route(blocked=False):
    end = -2.36 if blocked else -2.53
    return Polygon(pt(-3.85, 1.45), pt(end, 0.86), pt(end, 0.37), pt(-3.85, 0.86),
                   stroke_width=0, fill_color=GOLD_ORANGE, fill_opacity=0.28 if blocked else 1)


def hazard_stop():
    return VGroup(path([(-2.35, 0.75), (-2.10, 0.50)], GOLD_ORANGE, 6),
                  path([(-2.35, 0.50), (-2.10, 0.75)], GOLD_ORANGE, 6))


def bottleneck():
    at = (0.52, 0.14)
    field = panel(5.46, 4.44, at, "#24474D", 0.27)
    goal = corners(at, 5.67, 4.64, arm=0.49)
    label = T("Central bottleneck", 37, IVORY, weight=BOLD).move_to(pt(at[0], 1.76))
    return field, goal, label


class S00Hook(SpokenScene):
    def construct(self):
        card, _ = stimulus((CARD_AT[0] - 0.52, CARD_AT[1] - 0.30))
        goal = naming_goal()
        tab = response()
        word = word_strip(WORD_HOME)
        label = goal_label()
        self.add(tabletop(), card, tab)
        self.at("attention has", lead=0)
        self.play(Create(goal), card.animate.shift(pt(0.52, 0.30)), run_time=2.35)
        self.at("why is blue")
        self.play(tab.animate.move_to(pt(3.68, RESPONSE_AT[1])), run_time=1.62)
        self.at("red printed in blue")
        self.play(Indicate(card[1], scale_factor=1.21, color=INK_BLUE), run_time=2.02)
        self.at("name the ink color")
        self.play(FadeIn(label, shift=UP * 0.09), tab.animate.move_to(pt(*RESPONSE_AT)), run_time=1.36)
        self.at("for a fluent reader")
        self.play(FadeIn(word, shift=RIGHT * 0.43), FadeIn(scope()), run_time=1.0)
        self.at("can pull the answer")
        self.play(word.animate.move_to(word_strip().get_center()), run_time=2.05)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Selective and Divided Attention"
    TITLE = "Habits and Divided Attention"

    def construct(self):
        card, _ = stimulus()
        word = word_strip()
        title = T(self.TITLE, 43, IVORY, font=TITLE_FONT).move_to(pt(0, 3.18))
        matte = panel(title.width + 0.56, 0.84, (0, 3.18), BG, 0.14)
        self.add(tabletop(), card, naming_goal(), response(), word, scope())
        self.play(FadeIn(VGroup(matte, title)),
                  word.animate.shift(LEFT * 0.27), run_time=0.66)
        self.wait(0.84)
        self.play(FadeOut(VGroup(matte, title)), run_time=0.50)


class S02AutomaticControlled(SpokenScene):
    def construct(self):
        card, swatch = stimulus()
        goal = naming_goal()
        word = word_strip(WORD_HOME)
        color = strip(INK_HOME, TEAL)
        label = goal_label()
        automatic, controlled = processing_labels()
        self.add(tabletop(), card, goal, label, response(), scope())
        self.at("reading a familiar word")
        self.play(FadeIn(word, shift=RIGHT * 0.56), run_time=0.65)
        self.at("is fast and takes")
        self.play(word.animate.move_to(word_strip().get_center()), run_time=1.42)
        self.at("automatic processing")
        self.play(FadeIn(automatic, shift=UP * 0.12), run_time=0.7)
        self.at("deliberately naming the ink")
        self.play(FadeIn(swatch), run_time=0.67)
        self.at("takes active focus")
        self.play(FadeIn(color, shift=RIGHT * 0.4), run_time=1.30)
        self.at("controlled processing")
        self.play(FadeIn(controlled, shift=DOWN * 0.10), run_time=0.52)
        self.play(color.animate.move_to(strip(INK_FORWARD, TEAL).get_center()), run_time=1.72)
        self.at("both responses come")
        word_link, ink_link = stimulus_connections()
        word_link.set_z_index(-1)
        self.play(GrowFromEdge(word_link, LEFT), run_time=1.42)
        self.at("keep the color goal")
        self.play(GrowFromEdge(ink_link, LEFT), goal.animate.set_stroke(width=7), run_time=1.63)
        self.finish()


class S03StroopSetup(SpokenScene):
    def construct(self):
        card, swatch = stimulus()
        word, color = word_strip(), strip(INK_FORWARD, TEAL)
        goal = naming_goal().set_stroke(width=7)
        label = goal_label()
        automatic, controlled = processing_labels()
        tab, marker = response(), scope()
        answer = T("Blue", 46, INK_BLUE, weight=BOLD).move_to(tab).set_z_index(2)
        executive = T("Executive control", 37, IVORY).move_to(pt(1.45, 2.34))
        sheet = test_sheet(CONFLICT_AT)
        dial, clock = stopwatch()
        word_link, ink_link = stimulus_connections()
        word_link.set_z_index(-1)
        self.add(tabletop(), card, swatch, word_link, ink_link, word, color, label,
                 automatic, controlled, goal, tab, marker)
        self.at("executive control", lead=0)
        self.play(FadeOut(controlled), swap(automatic, executive), run_time=0.85)
        self.at("keep the goal active")
        guide = Arrow(pt(-1.66, -2.12), pt(-0.74, -1.07), buff=0, color=TEAL, stroke_width=6)
        self.play(GrowArrow(guide),
                  FadeOut(ink_link), color.animate.shift(pt(1.22, 0.47)), run_time=1.25)
        self.at("suppress the competing habit")
        self.play(word.animate.shift(UP * 0.28 + LEFT * 0.28), FadeOut(word_link), FadeOut(guide),
                  FadeOut(color, shift=RIGHT * 0.88 + UP * 0.42), run_time=1.26)
        self.play(FadeIn(answer), run_time=0.55)
        self.at("measured the cost")
        self.play(FadeOut(VGroup(answer, tab, word, swatch, goal, label, executive, marker)),
                  run_time=0.73)
        self.play(ReplacementTransform(card[0], sheet[0]), FadeOut(card[1]), run_time=1.18)
        self.play(FadeIn(sheet[1], shift=DOWN * 0.13), run_time=0.85)
        self.at("timed college students")
        self.play(FadeIn(dial, shift=LEFT * 0.80), run_time=1.04)
        self.at("naming ink colors")
        self.play(clock.animate.set_value(45), run_time=2.0, rate_func=linear)
        self.at("hundred items each")
        count = T("100 items per card", 32, IVORY).move_to(pt(CONFLICT_AT[0], -2.17))
        self.play(FadeIn(count, shift=DOWN * 0.12), run_time=0.85)
        self.finish()


class S04StroopCost(SpokenScene):
    def construct(self):
        sheet = test_sheet(CONFLICT_AT)
        neutral = cost_sheet(SQUARES_AT, squares=True)
        dial, clock = stopwatch(45)
        count = T("100 items per card", 32, IVORY).move_to(pt(CONFLICT_AT[0], -2.17))
        conflict, squares, explanation = cost_labels()
        x = M(f"{CONFLICT_SECONDS:.1f} s", 37, IVORY).move_to(pt(CONFLICT_AT[0], -2.18))
        y = M(f"{SQUARE_SECONDS:.1f} s", 37, IVORY).move_to(pt(SQUARES_AT[0], -2.18))
        self.add(tabletop(), sheet, dial, count)
        self.at("find the extra time")
        self.play(FadeOut(count), Transform(sheet, cost_sheet(CONFLICT_AT)),
                  FadeIn(neutral, shift=LEFT * 0.31), run_time=1.32)
        self.at("subtract the time")
        self.play(FadeIn(explanation), run_time=0.75)
        self.at("solid color squares")
        square_mark = corners(tuple(neutral.get_center()[:2]), 3.66, 4.03, color=IVORY)
        self.play(FadeIn(squares), Create(square_mark),
                  neutral.animate(rate_func=there_and_back).scale(1.045), run_time=0.88)
        self.at("conflicting words")
        conflict_mark = corners(tuple(sheet.get_center()[:2]), 3.66, 4.03, color=PURPLE)
        self.play(FadeIn(conflict), FadeOut(square_mark), Create(conflict_mark),
                  sheet.animate(rate_func=there_and_back).scale(1.055), run_time=1.14)
        self.at("the average for")
        self.play(clock.animate.set_value(CONFLICT_SECONDS), run_time=2.32, rate_func=linear)
        self.at("110 .3 seconds", lead=0.04)
        self.play(FadeIn(x), run_time=0.48)
        self.at("the squares averaged")
        self.play(FadeOut(conflict_mark), clock.animate.set_value(SQUARE_SECONDS),
                  run_time=1.17, rate_func=linear)
        self.at("63 .3 seconds", lead=0.04)
        self.play(FadeIn(y), run_time=0.5)
        self.at("the difference was")
        formula, mean = cost_result()
        self.play(FadeOut(VGroup(conflict, squares, explanation)), run_time=0.37)
        self.play(FadeOut(x, shift=LEFT * 0.52), FadeOut(y, shift=LEFT * 1.10),
                  run_time=0.48)
        self.play(FadeIn(formula), FadeIn(mean), run_time=0.87)
        self.finish()


class S05SharedEffort(SpokenScene):
    def construct(self):
        sheet, comparator = cost_sheet(CONFLICT_AT), cost_sheet(SQUARES_AT, squares=True)
        dial, _ = stopwatch(SQUARE_SECONDS)
        formula, mean = cost_result()
        self.add(tabletop(), sheet, comparator, dial, formula, mean)
        underline_y = sheet.get_bottom()[1] - 0.22
        underline = Line(pt(sheet.get_left()[0], underline_y), pt(sheet.get_right()[0], underline_y),
                         color=TEAL, stroke_width=12)
        self.at("covers the whole list", lead=0.32)
        self.play(Create(underline), sheet.animate(rate_func=there_and_back).scale(1.055),
                  run_time=0.62)
        self.at("now take the effort")
        self.play(FadeOut(VGroup(dial, formula, mean, underline, sheet[1], comparator[1])), run_time=0.74)
        upper, lower = task_strips(((-3.24, TASK_APPROACH[0][1]), (-3.24, TASK_APPROACH[1][1])))
        self.play(ReplacementTransform(sheet[0], upper[0]),
                  ReplacementTransform(comparator[0], lower[0]), run_time=1.40)
        self.at("across two jobs")
        area = work_area()
        self.play(Create(area), FadeIn(upper[1]), FadeIn(lower[1]), FadeIn(scope()), run_time=1.27)
        self.at("divided attention")
        heading = T("Divided attention", 41, IVORY, font=TITLE_FONT).move_to(pt(0.00, 3.21))
        self.play(FadeIn(heading),
                  upper.animate.shift(RIGHT * 1.75), lower.animate.shift(RIGHT * 1.75),
                  run_time=1.71)
        self.at("two tasks need deliberate")
        self.play(upper.animate.shift(RIGHT * 3.71), lower.animate.shift(RIGHT * 3.71),
                  run_time=1.75)
        self.at("at the same time", lead=0.10)
        self.play(upper.animate.shift(pt(-0.13, -0.30)),
                  lower.animate.shift(pt(0.13, 0.30)), run_time=0.63)
        self.at("they compete for", lead=0.25)
        self.play(upper.animate.shift(LEFT * 0.18), lower.animate.shift(RIGHT * 0.18),
                  run_time=0.82)
        self.at("same limited capacity")
        capacity = T("Limited capacity", 34, IVORY).move_to(pt(2.11, 1.83))
        self.play(FadeIn(capacity), run_time=0.76)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        upper, lower = task_strips()
        area = work_area()
        rehearsal = rehearsal_goal()
        heading = T("Divided attention", 41, IVORY, font=TITLE_FONT).move_to(pt(0.00, 3.21))
        capacity = T("Limited capacity", 34, IVORY).move_to(pt(2.11, 1.83))
        base, places, cover = number_strip()
        flat, ice = hallway(), stairs()
        hiker = walker(WALK_START)
        self.add(tabletop(), upper, lower, area, heading, capacity, scope())
        self.at("imagine rehearsing", lead=0)
        self.play(FadeOut(VGroup(heading, capacity, upper[1])),
                  ReplacementTransform(upper[0], base),
                  swap(area, rehearsal), run_time=1.25)
        self.play(FadeIn(places), FadeIn(cover), run_time=0.65)
        self.at("walking along an empty hallway")
        self.play(ReplacementTransform(lower[0], flat), FadeOut(lower[1]),
                  FadeIn(hiker, shift=RIGHT * 0.30), run_time=1.10)
        self.play(walk_to(hiker, [
            ((-4.55, -0.77), 0.14, 0), ((-3.82, -0.77), -0.16, 0),
            ((-3.04, -0.77), 0.15, 0),
        ], 1.98))
        self.at("hallway leads to")
        self.play(FadeIn(ice, shift=LEFT * 0.35), run_time=1.15)
        self.play(walk_to(hiker, [
            ((-2.32, -0.77), -0.14, 0), ((-1.39, -0.77), 0.13, 0),
            ((-0.44, -0.77), -0.13, 0), (THRESHOLD, 0, 0),
        ], 2.65))
        self.at("the number stays the same")
        self.play(FadeIn(memory_backing()), run_time=1.32)
        self.at("your goal of keeping it")
        self.play(rehearsal.animate.set_stroke(width=7), run_time=1.20)
        self.at("where is it harder", lead=0.05)
        self.play(FadeIn(prediction_question(), shift=RIGHT * 0.45),
                  rate_func=linear, run_time=2.38)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(tabletop(), hallway(), stairs(), walker(THRESHOLD),
                 *number_strip(), rehearsal_goal().set_stroke(width=7), memory_backing(),
                 prediction_question(), scope())
        self.wait(4.5)


class S08Reveal(SpokenScene):
    def construct(self):
        flat, ice = hallway(), stairs()
        base, places, cover = number_strip()
        hiker = walker(THRESHOLD)
        goal = rehearsal_goal().set_stroke(width=7)
        question = prediction_question()
        memory = memory_backing()
        self.add(tabletop(), flat, ice, hiker, base, places, cover, goal, memory, question, scope())
        self.at("on the icy stairs", lead=0)
        self.play(FadeOut(question, run_time=0.24),
                  ice[0].animate(run_time=0.88).set_fill("#657C8D"),
                  ice[1].animate(run_time=0.88).set_stroke(width=8))
        self.play(FadeOut(hiker), run_time=0.28)
        hiker = walker(WALK_START)
        self.at("walking along the level hallway")
        self.play(FadeIn(hiker), run_time=0.44)
        self.play(walk_to(hiker, [
            ((-4.23, -0.77), 0.15, 0), ((-3.31, -0.77), -0.14, 0),
            ((-2.36, -0.77), 0.16, 0), ((-1.41, -0.77), -0.13, 0),
            ((-0.47, -0.77), 0.13, 0), (THRESHOLD, 0, 0),
        ], 4.10))
        self.at("keeping your balance")
        self.play(walk_to(hiker, [
            ((1.13, -0.77), 0.10, 0.12), ((1.77, -1.02), -0.11, 0.40),
            ((2.42, -1.27), 0.09, 0.59), ((2.84, -1.27), 0.01, 0.59),
        ], 3.01))
        self.at("that leaves less capacity")
        balance = corners((-0.43, 0.28), 11.47, 5.65, arm=0.52)
        self.play(Transform(goal, balance), ReplacementTransform(memory, balance_backing()),
                  run_time=1.63)
        self.at("to rehearse the number")
        self.play(cover[0].animate.set_fill("#777284"), run_time=0.88)
        self.at("digits can slip away")
        self.play(cover.animate.shift(RIGHT * 0.36),
                  Transform(hiker, walker(LAST_ICE_STEP, -0.06, 0.51)), run_time=1.48)
        self.at("number stays the same")
        self.play(cover[0].animate.set_fill("#A4A1A4"), run_time=0.84)
        self.finish()


class S09DifferentSenses(SpokenScene):
    def construct(self):
        flat, ice = hallway(), stairs()
        base, places, cover = number_strip()
        cover.shift(RIGHT * 0.36)
        ice[0].set_fill("#657C8D")
        ice[1].set_stroke(width=8)
        goal = corners((-0.43, 0.28), 11.47, 5.65, arm=0.52)
        balance_field = balance_backing()
        hiker = walker(LAST_ICE_STEP, -0.06, 0.51)
        pavement, person = road(), driver()
        car, lamps = rear_car()
        hazard = corners((-2.74, 1.45), 2.57, 1.57, GOLD_ORANGE)
        speech, voice = voice_tab(), voice_wave()
        self.add(tabletop(), flat, ice, hiker, base, places, cover, goal, balance_field, scope())
        self.at("sharing capacity", lead=0)
        self.play(FadeOut(VGroup(ice, hiker, goal, balance_field)),
                  ReplacementTransform(flat[0], pavement[0]), FadeOut(flat[1]), run_time=2.26)
        self.play(Create(pavement[1]), Create(pavement[2]), run_time=0.65)
        self.at("tasks use different senses")
        self.play(FadeOut(VGroup(places, cover)), ReplacementTransform(base, speech), run_time=1.67)
        self.at("imagine a driver")
        self.play(FadeIn(person, shift=UP * 0.30), FadeIn(car), run_time=1.37)
        self.at("brake lights")
        self.play(FadeIn(lamps), Create(hazard), run_time=0.77)
        self.at("composing a reply")
        self.play(Create(voice), speech.animate.set_fill("#7C6398"), run_time=2.23)
        self.at("the eyes take in")
        sight = Polygon(pt(-2.74, -0.42), pt(-3.55, 0.86), pt(-1.93, 0.86),
                        fill_color="#A2AEBE", fill_opacity=0.94, stroke_width=0)
        self.play(GrowFromEdge(sight, DOWN), run_time=1.12)
        self.at("the ears hear")
        self.play(FadeOut(sight), speech.animate.move_to(pt(*VOICE_HEARD_AT)),
                  Transform(voice, voice_wave(VOICE_HEARD_AT)), run_time=1.72)
        self.at("deliberate judgment")
        self.play(Create(driving_goal()), FadeIn(driving_backing()), run_time=1.62)
        self.finish()


class S10CentralBottleneck(SpokenScene):
    def construct(self):
        pavement, person = road(), driver()
        car, lamps = rear_car()
        hazard = corners((-2.74, 1.45), 2.57, 1.57, GOLD_ORANGE)
        speech, wave = voice_tab(VOICE_HEARD_AT).set_fill("#7C6398"), voice_wave(VOICE_HEARD_AT)
        goal, background = driving_goal(), driving_backing()
        field, focus, label = bottleneck()
        road_mini = mini_road()
        mini_car, mini_lamps = rear_car(MINI_CAR_AT, scale=0.64)
        mini_hazard = corners(MINI_CAR_AT, 1.77, 1.06, GOLD_ORANGE, arm=0.22)
        mini_person = mini_driver()
        speech_input = strip((-4.35, SPEECH_INPUT_Y), "#463957", width=3.57, height=1.21)
        input_wave = voice_wave((-4.55, SPEECH_INPUT_Y), scale=0.66)
        route = hazard_route()
        tab = response((4.88, -0.43))
        self.add(tabletop(), pavement, person, car, lamps, hazard, speech, wave, goal, background, scope())
        self.at("a central bottleneck", lead=0)
        self.play(
            ReplacementTransform(pavement, road_mini), ReplacementTransform(person, mini_person),
            FadeOut(background),
            ReplacementTransform(car, mini_car), ReplacementTransform(lamps, mini_lamps),
            Transform(hazard, mini_hazard), ReplacementTransform(speech, speech_input),
            ReplacementTransform(wave, input_wave), Transform(goal, focus),
            run_time=1.85,
        )
        self.play(FadeIn(field), FadeIn(route, shift=RIGHT * 0.20), run_time=0.73)
        field.set_z_index(-1)
        self.play(FadeIn(label), FadeIn(tab, shift=LEFT * 0.20), run_time=0.75)
        moving_voice = strip((-2.48, -0.92), PURPLE, width=2.82, height=0.70)
        self.at("works out what to say")
        self.play(FadeIn(moving_voice, shift=RIGHT * 0.22), run_time=0.67)
        self.play(moving_voice.animate.shift(RIGHT * 2.84 + UP * 0.47), run_time=2.00)
        self.at("available to pick up")
        self.play(moving_voice.animate.shift(RIGHT * 2.92 + UP * 0.01), run_time=1.71)
        self.at("a driver in conversation")
        self.play(ReplacementTransform(moving_voice, reply()), run_time=1.76)
        self.at("look straight at an object")
        self.play(GrowFromEdge(gaze(mini_person, mini_car), DOWN), run_time=0.90)
        self.at("still miss it")
        self.play(Transform(route, hazard_route(blocked=True)), Create(hazard_stop()), run_time=0.45)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        field, focus, label = bottleneck()
        field.set_z_index(-1)
        mini_car, mini_lamps = rear_car(MINI_CAR_AT, scale=0.64)
        mini_hazard = corners(MINI_CAR_AT, 1.77, 1.06, GOLD_ORANGE, arm=0.22)
        mini_person = mini_driver()
        sight = gaze(mini_person, mini_car)
        speech_input = strip((-4.35, SPEECH_INPUT_Y), "#463957", width=3.57, height=1.21)
        input_wave = voice_wave((-4.55, SPEECH_INPUT_Y), scale=0.66)
        moving_voice = reply()
        tab = response((4.88, -0.43))
        card, swatch = stimulus()
        word = word_strip(WORD_HOME)
        color = strip(INK_FORWARD, TEAL)
        pavement, route, stop = mini_road(), hazard_route(blocked=True), hazard_stop()
        goal_text = goal_label()
        self.add(tabletop(), pavement, mini_car, mini_lamps, mini_hazard, mini_person, sight,
                 speech_input, input_wave, field, focus, label, route, stop, moving_voice, tab, scope())
        self.at("back at the cafe table", lead=0)
        self.play(FadeOut(VGroup(label, field, pavement, mini_car, mini_lamps, mini_hazard,
                                 mini_person, sight, input_wave, stop, moving_voice)), run_time=0.24)
        self.play(FadeIn(card), run_time=0.24)
        self.play(
            ReplacementTransform(speech_input, word[0]),
            ReplacementTransform(route, color),
            Transform(focus, naming_goal()),
            tab.animate.move_to(pt(*RESPONSE_AT)), run_time=1.24,
        )
        self.at("the blue ink and")
        self.play(FadeIn(swatch), run_time=0.7)
        self.at("printed word still offer")
        self.play(FadeIn(word[1]), run_time=0.42)
        self.play(word.animate.shift(RIGHT * 1.62), run_time=1.31)
        self.at("naming the ink takes focus")
        self.play(FadeIn(goal_text), color.animate.shift(RIGHT * 1.24 + UP * 0.52), run_time=1.55)
        self.at("word prompts a competing")
        self.play(word.animate.shift(RIGHT * 0.55), run_time=0.75)
        self.play(FadeOut(color, shift=RIGHT * 0.78 + UP * 0.42), run_time=0.65)
        answer = T("Blue", 46, INK_BLUE, weight=BOLD).move_to(tab).set_z_index(2)
        self.play(FadeIn(answer), run_time=0.48)
        self.at("two jobs need that focus")
        self.play(FadeOut(VGroup(card, swatch, tab, answer, word[1], goal_text)), run_time=0.57)
        upper, lower = task_strips(((-2.62, TASK_TARGETS[0][1]), (-2.62, TASK_TARGETS[1][1])))
        self.play(ReplacementTransform(word[0], upper[0]), FadeIn(lower),
                  Transform(focus, work_area()), run_time=0.94)
        self.at("draw on the same")
        self.play(FadeIn(upper[1]), run_time=0.25)
        self.play(upper.animate.shift(RIGHT * (TASK_TARGETS[0][0] + 2.62)),
                  lower.animate.shift(RIGHT * (TASK_TARGETS[1][0] + 2.62)), run_time=1.5)
        capacity = T("Limited capacity", 34, IVORY).move_to(pt(2.11, 1.83))
        self.play(FadeIn(capacity), run_time=0.56)
        self.finish()


class S12End(EndCard):
    LINE = "Deliberate tasks compete for the same limited attention."
