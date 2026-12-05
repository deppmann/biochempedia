"""Mental Shortcuts and How to Check Them, staged on an ivory tabletop card."""

from bp_parts import *
from bp_style import EndCard

# Colour map from the shared palette: BLUE is the familiar cue, GOLD the pawn
# or reference point, and TEAL the information revealed by a deliberate check.
PAPER = "#F5EDD8"
PAPER_EDGE = "#C5B79A"
INK = "#252E38"
BLOCK = "#DDD2B8"
STREET = "#B0A68F"
PALE_BLUE = "#D5EAF0"
PALE_TEAL = "#CFE8E4"
TEAL_INK = "#14666D"
COVER = "#D7C8A8"

MAP_CENTER = np.array([-1.3, 0, 0])
JUNCTION = np.array([-4.03, -0.72, 0])
UPPER_LEFT = np.array([-4.03, 1.35, 0])
UPPER_RIGHT = np.array([1.07, 1.35, 0])
STORE = np.array([1.07, -0.72, 0])
DEAD_END = np.array([-1.55, -1.89, 0])
LONG = [JUNCTION, UPPER_LEFT, UPPER_RIGHT, STORE]
SHORT = [JUNCTION, STORE]
TRY = [JUNCTION, [-4.03, -1.89, 0], DEAD_END]
MAP_WIDTH = 9.5
CARD_HEIGHT = 5.55
INSIGHT_ANGLE = -0.105
SIDE_X = 5.05
SIDE_LABEL_Y = 2.2
PRICE_X = 2.51
SALE_X = 4.95
PRICE_Y = 0.18
QUESTION = "Feel like a bargain?"


def point(x, y):
    return np.array([x, y, 0])


def paper(width=11.8, height=CARD_HEIGHT, at=ORIGIN, fill=PAPER, border=PAPER_EDGE):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.2,
        stroke_color=border, stroke_width=2, fill_color=fill, fill_opacity=1,
    ).move_to(at)


def solid(width, height, at, fill, radius=0.12):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        stroke_width=0, fill_color=fill, fill_opacity=1,
    ).move_to(at)


def path(points, color, width=10):
    line = VMobject()
    line.set_points_as_corners(points)
    line.set_stroke(color, width=width)
    line.set_cap_style(CapStyleType.ROUND)
    line.joint_type = LineJointType.ROUND
    return line


def route(points, color):
    return path(points, color, 24)


def pawn(at):
    return VGroup(
        Circle(radius=0.41, stroke_width=5, stroke_color=INK, fill_color=GOLD, fill_opacity=1),
        Dot(radius=0.11, color=INK),
    ).move_to(at).set_z_index(4)


def grocery_bag():
    outline = Polygon(
        point(-0.34, 0.19), point(0.34, 0.19), point(0.25, -0.4), point(-0.25, -0.4),
        stroke_color=INK, stroke_width=3, fill_color=COVER, fill_opacity=1,
    )
    handle = Arc(radius=0.15, start_angle=0, angle=PI, arc_center=point(0, 0.19), color=INK)
    return VGroup(outline, handle).move_to(point(2.02, -0.72))


def map_card(pawn_at=JUNCTION, familiar=True, shorter=False, lift=False, angle=0):
    """Build the same streets, landmarks and pawn for every return to the map."""
    sheet = paper(MAP_WIDTH, CARD_HEIGHT, MAP_CENTER)
    blocks = VGroup(*[
        solid(w, h, point(x, y), BLOCK)
        for x, y, w, h in [
            (-4.88, 0.35, 0.59, 1.42), (-4.88, -1.65, 0.59, 1.09),
            (-2.25, 0.32, 2.59, 1.22), (-0.31, 0.32, 0.82, 1.22),
            (-2.71, 1.99, 1.93, 0.49), (-0.16, 1.99, 2.46, 0.49),
            (-2.8, -1.27, 1.94, 0.29), (-0.12, -1.44, 1.34, 0.65),
            (1.97, 0.61, 0.68, 0.85), (2.69, 1.85, 0.56, 0.69),
        ]
    ])
    streets = VGroup(
        path(LONG, STREET, 22), path(SHORT, STREET, 22), path(TRY, STREET, 18),
        path([point(-4.03, -0.72), point(-5.38, -0.72)], STREET, 14),
        path([point(1.07, 1.35), point(2.72, 1.35)], STREET, 14),
    )
    tag = scope_tag(size=28, color=INK).move_to(point(2.13, -2.21))
    base = VGroup(sheet, blocks, streets, grocery_bag(), tag)
    long_way = route(LONG, BLUE)
    if lift:
        long_way.shift(UP * 0.34)
    direct = route(SHORT, TEAL)
    token = pawn(pawn_at)
    carried = VGroup(base, *([long_way] if familiar else []), *([direct] if shorter else []), token)
    if angle:
        carried.rotate(angle, about_point=MAP_CENTER)
    return carried, base, long_way, direct, token


def travel(token, points):
    return MoveAlongPath(token, path(points, GOLD), rate_func=smooth)


def side_label(text, color=TEXT, y=SIDE_LABEL_Y):
    return fit_text(text, max_w=2.75, min_size=28, size=33, color=color).move_to(point(SIDE_X, y))


def step_strips():
    """The three ordered moves along the route that the algorithm follows."""
    strips = VGroup(*[
        boxed_label(label, color=INK, size=29, box=(2.62, 0.65), min_size=28).move_to(point(SIDE_X, y))
        for label, y in [("1  Up", 1.11), ("2  Across", 0.27), ("3  Down", -0.57)]
    ])
    for strip in strips:
        strip.box.set_fill(PAPER, opacity=1).set_stroke(PAPER_EDGE)
    return strips


def flip(scene, old, new, run_time=0.85):
    """Turn a card on its vertical axis, changing the picture on its reverse."""
    narrow = new.copy().stretch(0.035, 0)
    scene.play(old.animate.stretch(0.035, 0), run_time=run_time * 0.5, rate_func=rush_into)
    scene.remove(old)
    scene.add(narrow)
    scene.play(ReplacementTransform(narrow, new), run_time=run_time * 0.5, rate_func=rush_from)


def face_drawing():
    face = Ellipse(width=3.4, height=4.0, stroke_color=BLUE, stroke_width=8,
                   fill_color=PALE_BLUE, fill_opacity=1).move_to(point(0, 0.05))
    eyes = VGroup(Dot(point(-0.62, 0.51), radius=0.13, color=INK),
                  Dot(point(0.62, 0.51), radius=0.13, color=INK))
    nose = path([point(0, 0.4), point(-0.18, -0.25), point(0.19, -0.25)], INK, 4)
    smile = ArcBetweenPoints(point(-0.66, -0.63), point(0.66, -0.63), angle=0.9, color=INK, stroke_width=5)
    hair = Arc(radius=1.14, start_angle=0.3, angle=2.55, arc_center=point(0, 0.94),
              color=INK, stroke_width=9)
    return VGroup(face, VGroup(hair, eyes, nose, smile))


def attention_bracket():
    return RoundedRectangle(width=1.85, height=1.72, corner_radius=0.21,
                            stroke_color=TEAL, stroke_width=6,
                            fill_color=TEAL, fill_opacity=0.55).move_to(JUNCTION)


def working_memory():
    prompt = side_label("Working memory", TEAL)
    strip = paper(2.78, 0.84, point(SIDE_X, 1.17), fill=PALE_TEAL, border=TEAL)
    turns = VGroup(*[
        Arrow(d * -0.22, d * 0.22, buff=0, color=INK, stroke_width=5, max_tip_length_to_length_ratio=0.42)
        for d in (UP, RIGHT, DOWN)
    ]).arrange(RIGHT, buff=0.27).move_to(strip)
    return prompt, VGroup(strip, turns)


def brain_card():
    x = 4.94
    card = paper(2.7, 2.57, point(x, 0.02))
    vertices = [(-1.03, 0.11), (-0.97, 0.56), (-0.58, 0.77), (-0.08, 0.79),
                (0.36, 0.69), (0.73, 0.43), (0.88, 0.04), (0.62, -0.21),
                (0.34, -0.25), (0.34, -0.49), (0.02, -0.48), (-0.20, -0.23), (-0.74, -0.21)]
    brain = Polygon(*[point(a, b) for a, b in vertices], stroke_color=INK,
                    stroke_width=3.5, fill_color=BLOCK, fill_opacity=1)
    front = Polygon(*[point(a, b) for a, b in [
        (-1.03, 0.11), (-0.97, 0.56), (-0.58, 0.77), (-0.48, 0.53), (-0.55, 0.18), (-0.74, -0.21),
    ]], stroke_width=0, fill_color=TEAL, fill_opacity=1)
    icon = VGroup(brain, front).scale(0.85).move_to(point(x, 0.56))
    label = VGroup(T("Prefrontal", size=33, color=INK), T("cortex", size=33, color=INK))
    label.arrange(DOWN, buff=0.10).move_to(point(x, -0.69))
    return VGroup(card, icon), label


def street_memory(variant=0, vivid=False):
    """Street drawings are examples held in memory, with no frequency scale."""
    sheet = paper(10.2, CARD_HEIGHT, point(-0.47, 0))
    side = BLUE if vivid else STREET
    dark = "#377285" if vivid else "#998F7D"
    left = Polygon(point(-5.12, -1.65), point(-5.12, 1.1), point(-3.34, 2.2),
                   point(-1.31, 0.87), point(-1.31, -0.77),
                   stroke_color=INK, stroke_width=3, fill_color=side, fill_opacity=1)
    right = Polygon(point(0.15, -0.77), point(0.15, 0.81), point(2.22, 1.93),
                    point(4.16, 1.02), point(4.16, -1.65),
                    stroke_color=INK, stroke_width=3, fill_color=side, fill_opacity=1)
    street = Polygon(point(-5.12, -2.2), point(-2.23, -2.2), point(2.41, -2.2),
                     point(4.16, -2.2), point(0.15, -0.77), point(-1.31, -0.77),
                     stroke_width=0, fill_color=BLOCK, fill_opacity=1)
    windows = VGroup(*[
        solid(0.44, 0.72, point(x, y), dark, radius=0.06)
        for x, y in [(-4.36, 0.48), (-3.51, 0.72), (-2.61, 0.43),
                     (1.13, 0.34), (2.1, 0.55), (3.19, 0.38)]
    ])
    doorway = solid(0.62, 0.92, point([-3.8, 2.65, -2.85][variant], -0.8), dark)
    return VGroup(sheet, street, left, right, windows, doorway, pawn(point(-0.54, -1.56)).set_z_index(0))


def memory_fan():
    face = street_memory(2, vivid=True)
    back = paper(10.2, CARD_HEIGHT, point(-0.47, 0), fill=COVER).set_stroke(width=0)
    middle = paper(10.2, CARD_HEIGHT, point(-0.47, 0), fill=BLOCK).set_stroke(width=0)
    back.shift(RIGHT * 0.77 + UP * 0.11).rotate(-0.11, about_point=point(-3.2, 0))
    middle.shift(RIGHT * 0.42 + UP * 0.09).rotate(-0.055, about_point=point(-3.2, 0))
    tag = scope_tag(size=28, color=INK).move_to(point(3.51, -1.93))
    return back, middle, face, tag


def violin_case():
    outline = Polygon(point(-0.25, 1.12), point(0.16, 1.12), point(0.27, 0.81),
                      point(0.29, 0.15), point(0.48, -0.41), point(0.44, -0.91),
                      point(0.15, -1.11), point(-0.25, -1.11), point(-0.49, -0.91),
                      point(-0.53, -0.41), point(-0.33, 0.15), point(-0.35, 0.81),
                      stroke_color=INK, stroke_width=4, fill_color=BLUE, fill_opacity=1)
    handle = Arc(radius=0.17, start_angle=-PI / 2, angle=PI, arc_center=point(0.31, 0.05),
                 color=INK, stroke_width=4)
    return VGroup(outline, handle)


def student_card(side=False):
    center = point(4.55, 0) if side else ORIGIN
    sheet = paper(3.4 if side else 11.8, CARD_HEIGHT, center)
    # The illustration fits its final card at the same scale in both positions.
    head = Circle(radius=0.51, fill_color=COVER, fill_opacity=1,
                  stroke_width=3, stroke_color=INK).move_to(point(-0.36, 1.42))
    hair = Arc(radius=0.49, start_angle=0.12, angle=2.65, arc_center=point(-0.36, 1.53),
              color=INK, stroke_width=9)
    eyes = VGroup(Dot(point(-0.53, 1.43), 0.04, color=INK), Dot(point(-0.18, 1.43), 0.04, color=INK))
    coat = Polygon(point(-0.78, 0.82), point(0.02, 0.82), point(0.42, 0.4), point(0.37, -1.12),
                   point(-1.09, -1.12), point(-1.16, 0.4),
                   stroke_color=INK, stroke_width=3, fill_color=STREET, fill_opacity=1)
    legs = VGroup(path([point(-0.67, -1.1), point(-0.7, -2.0)], INK, 9),
                  path([point(-0.08, -1.1), point(0, -2.0)], INK, 9))
    arm = path([point(-0.14, 0.43), point(0.35, 0.03), point(0.65, 0.01)], INK, 5)
    person = VGroup(legs, coat, head, hair, eyes, arm).shift(center)
    case = violin_case().move_to(center + point(0.72, -0.64))
    return VGroup(sheet, person), case


def group_columns():
    """Equal membership units carry the same group sizes into the counting scene."""
    panels = TwoPanel("Music majors", "Engineering majors", colors=(TEXT, TEXT),
                      width=8.58, gap=0.34, top=2.08, bottom=-2.76, size=31)
    for frame in (panels.left_frame, panels.right_frame):
        frame.set_fill(PAPER, opacity=1).set_stroke(PAPER_EDGE, width=2)
    panels.left_head.set_color(INK)
    panels.right_head.set_color(INK)
    panels.shift(LEFT * 2.12)
    heading = T("Relative group sizes", size=32).move_to(point(-2.12, 2.79))
    membership = []
    for n, frame in [(1, panels.left_frame), (20, panels.right_frame)]:
        cells = VGroup(*[
            Square(side_length=0.43, stroke_color=INK, stroke_width=1.8,
                   fill_color=COVER, fill_opacity=1) for _ in range(n)
        ])
        cells.arrange_in_grid(rows=1 if n == 1 else 4, cols=1 if n == 1 else 5, buff=0.11)
        cells.move_to(point(frame.get_x(), -0.06))
        membership.append(cells)
    return panels, heading, membership


def jacket_art():
    jacket = Polygon(*[point(x, y) for x, y in [
        (-0.85, 1.92), (-0.39, 2.16), (0.39, 2.16), (0.85, 1.92), (1.48, 1.55),
        (1.96, -0.98), (1.22, -1.26), (0.93, 0.26), (0.93, -1.97),
        (-0.93, -1.97), (-0.93, 0.26), (-1.22, -1.26), (-1.96, -0.98), (-1.48, 1.55),
    ]], stroke_color=INK, stroke_width=4, fill_color=STREET, fill_opacity=1)
    collar = Polygon(point(-0.47, 2.10), point(0, 1.47), point(0.47, 2.10), point(0.30, 1.32),
                     point(0, 1.49), point(-0.30, 1.32),
                     stroke_color=INK, stroke_width=3, fill_color=BLOCK, fill_opacity=1)
    zipper = path([point(0, 1.47), point(0, -1.89)], INK, 3)
    pockets = VGroup(path([point(-0.69, -0.48), point(-0.37, -0.82)], INK, 4),
                     path([point(0.69, -0.48), point(0.37, -0.82)], INK, 4))
    return VGroup(jacket, collar, zipper, pockets).shift(LEFT * 2.6)


def price_tag(text, x, color):
    at = point(x, PRICE_Y)
    tag = Polygon(*[at + point(a, b) for a, b in [
        (-1.04, 0), (-0.65, 0.61), (1.04, 0.61), (1.04, -0.61), (-0.65, -0.61),
    ]], stroke_color=INK, stroke_width=2.5, fill_color=color, fill_opacity=1)
    eyelet = Circle(radius=0.105, stroke_width=2.5, stroke_color=INK,
                    fill_color=PAPER, fill_opacity=1).move_to(at + LEFT * 0.66)
    label = M(text, size=36, color=INK).move_to(at + RIGHT * 0.20)
    return VGroup(tag, eyelet, label)


def price_scene():
    sheet = paper(12.4)
    jacket = jacket_art()
    original = price_tag("$900", PRICE_X, BLUE)
    sale = price_tag("$550", SALE_X, GOLD)
    cover = paper(2.24, 1.47, point(PRICE_X, PRICE_Y), fill=COVER)
    prompt = question_card(QUESTION, y=1.75, size=37, color=TEXT).shift(RIGHT * 3.84)
    plaque = paper(5.17, 1.1, prompt.get_center(), fill=INK, border=INK)
    question = VGroup(plaque, prompt)
    return sheet, jacket, original, sale, cover, question


def anchor_wheel():
    center = point(0, 0.62)
    radius = 1.91
    disc = Circle(radius=radius, stroke_width=8, stroke_color=BLUE,
                  fill_color=PALE_BLUE, fill_opacity=1).move_to(center)
    marks = VGroup(*[
        Line(center + (radius - 0.25) * point(np.cos(a), np.sin(a)),
             center + (radius - 0.10) * point(np.cos(a), np.sin(a)),
             stroke_width=4, color=INK)
        for a in np.arange(20) * TAU / 20
    ])
    hub = Circle(radius=0.18, color=INK, stroke_width=3, fill_color=GOLD, fill_opacity=1).move_to(center)
    pointer = Triangle(stroke_color=INK, stroke_width=2, fill_color=GOLD, fill_opacity=1)
    pointer.scale_to_fit_height(0.36).rotate(PI).move_to(center + UP * 1.49)
    schematic = scope_tag(size=28, color=INK).move_to(point(4.64, 2.22))
    return VGroup(disc, marks, hub), pointer, schematic


def wheel_numbers():
    return VGroup(*[
        boxed_label(number, color=INK, size=44, pad=0.22, stroke=2.4, fill_opacity=0.06)
        .move_to(point(x, 1.83))
        for number, x in [("10", -2.75), ("65", 2.75)]
    ])


def estimate_cards(label, y=-2.02):
    return VGroup(*[
        VGroup(paper(4.15, 1.12, point(x, y), fill=PAPER),
               T(label, size=34, color=INK).move_to(point(x, y)))
        for x in (-2.75, 2.75)
    ])


class S00Hook(SpokenScene):
    def construct(self):
        _, base, familiar, shorter, token = map_card(familiar=False)
        self.add(base, token)
        self.at("why does a shortcut")
        self.play(Create(familiar), travel(token, [JUNCTION, UPPER_LEFT]), run_time=2.8)
        self.at("on saturday")
        self.play(travel(token, [UPPER_LEFT, UPPER_RIGHT]),
                  familiar.animate.set_stroke(width=32), run_time=3.4)
        self.at("a shorter route")
        shorter.set_stroke(width=29)
        self.play(Create(shorter), travel(token, [UPPER_RIGHT, STORE]), run_time=2.75)
        self.at("mental set")
        self.play(familiar.animate.shift(UP * 0.34), run_time=1.48)
        mental_set = side_label("Mental set", BLUE)
        self.play(FadeIn(mental_set, shift=DOWN * 0.13), run_time=0.55)
        self.at("when a simpler one fits")
        self.play(familiar.animate.set_stroke(width=24), shorter.animate.set_stroke(width=39), run_time=0.95)
        self.play(FadeOut(mental_set), shorter.animate.set_stroke(width=24), run_time=0.55)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Mental Shortcuts and How to Check Them"
    LESSON = "Problem Solving and Judgment"

    def construct(self):
        _, base, familiar, shorter, token = map_card(pawn_at=STORE, shorter=True, lift=True)
        title = T(self.TITLE.replace(" and ", "\nand ", 1), size=46, color=TEXT, font=TITLE_FONT)
        lesson = T(self.LESSON, size=28, color=TEAL)
        rule = Line(LEFT * 0.58, RIGHT * 0.58, color=GOLD, stroke_width=4)
        plate = paper(7.92, 2.38, point(2.16, 1.27), fill=BG, border=BG)
        title_group = VGroup(lesson, title, rule).arrange(DOWN, buff=0.19).move_to(plate)
        self.add(base, familiar, shorter, token)
        self.play(FadeIn(plate), run_time=0.25)
        self.play(FadeIn(title_group, run_time=0.40), familiar.animate.shift(DOWN * 0.34),
                  travel(token, [STORE, JUNCTION]), run_time=1.68)


class S02Strategies(SpokenScene):
    def construct(self):
        card, _, _, direct, token = map_card()
        self.add(card)
        self.at("trying routes")
        attempt = route(TRY, BLUE)
        self.play(Create(attempt), travel(token, TRY), run_time=1.45)
        self.at("trial and error")
        trial = side_label("Trial and error", BLUE)
        self.play(FadeIn(trial), travel(token, TRY[::-1]), run_time=1.15)
        self.play(FadeOut(attempt), run_time=0.82)
        self.at("an algorithm")
        algorithm = side_label("Algorithm", BLUE)
        strips = step_strips()
        self.play(swap(trial, algorithm, run_time=0.58))
        self.play(LaggedStart(*[FadeIn(strip, shift=DOWN * 0.14) for strip in strips],
                              lag_ratio=0.26), run_time=1.0)
        self.at("guarantee the right answer")
        self.play(travel(token, [JUNCTION, UPPER_LEFT]), strips[0].box.animate.set_fill(BLUE), run_time=1.02)
        self.play(travel(token, [UPPER_LEFT, UPPER_RIGHT]),
                  strips[1].box.animate.set_fill(BLUE), run_time=1.5)
        self.play(travel(token, [UPPER_RIGHT, STORE]),
                  strips[2].box.animate.set_fill(BLUE), run_time=1.36)
        self.at("working backward")
        self.play(FadeOut(strips), travel(token, [STORE, UPPER_RIGHT]), run_time=1.3)
        self.at("a heuristic")
        heuristic = side_label("Heuristic", BLUE)
        self.play(swap(algorithm, heuristic, run_time=0.64),
                  travel(token, [UPPER_RIGHT, UPPER_LEFT]), run_time=1.58)
        self.play(travel(token, [UPPER_LEFT, JUNCTION]), run_time=1.8)
        self.at("insight")
        insight = side_label("Insight", TEAL)
        self.play(swap(heuristic, insight, run_time=0.6),
                  Rotate(card, INSIGHT_ANGLE, about_point=MAP_CENTER), run_time=0.94)
        direct.rotate(INSIGHT_ANGLE, about_point=MAP_CENTER)
        self.play(Create(direct), MoveAlongPath(token, direct, rate_func=smooth), run_time=1.92)
        self.play(FadeOut(insight), run_time=0.25)
        self.finish()


class S03ThinkingModes(SpokenScene):
    def construct(self):
        card, base, old_familiar, old_direct, old_token = map_card(
            pawn_at=STORE, shorter=True, angle=INSIGHT_ANGLE)
        drawing = paper()
        face, details = face_drawing()
        self.add(card)
        self.at("you might recognize")
        self.play(FadeOut(base[-1]), run_time=0.25)
        flip(self, VGroup(*base[:-1], old_familiar, old_direct, old_token), drawing, run_time=0.8)
        self.play(FadeIn(face), Create(details), run_time=0.72)
        self.at("mental multiplication")
        problem = M("27 × 14", size=64, color=INK).move_to(point(0, 1.36))
        strips = VGroup(*[
            solid(3.7, 0.49, point(0, y), PALE_TEAL) for y in (0.39, -0.52, -1.43)
        ])
        self.play(FadeOut(face), FadeOut(details), run_time=0.3)
        self.play(FadeIn(problem), run_time=0.45)
        self.play(LaggedStart(*[FadeIn(row, shift=RIGHT * 0.55) for row in strips],
                              lag_ratio=0.56), run_time=2.5)
        self.at("fast and slow")
        self.play(LaggedStart(*[row.animate.set_fill(TEAL) for row in strips],
                              lag_ratio=0.46), run_time=1.15)
        self.at("dual -process framework")
        heading = T("Dual-process framework", size=37).move_to(point(0, 3.24))
        self.play(FadeIn(heading), FadeOut(problem), FadeOut(strips), run_time=0.48)
        _, base, familiar, direct, token = map_card(familiar=False)
        flip(self, drawing, VGroup(*base[:-1]), run_time=0.95)
        self.play(FadeIn(base[-1]), FadeIn(token), run_time=0.55)
        self.at("repeating the route")
        self.play(Create(familiar), travel(token, [JUNCTION, UPPER_LEFT]),
                  FadeOut(heading), run_time=1.6)
        self.play(travel(token, [UPPER_LEFT, JUNCTION]), run_time=1.63)
        self.at("slower checking")
        direct.set_stroke(width=39)
        self.play(Create(direct), token.animate.shift(RIGHT * 0.42), run_time=1.36)
        self.play(direct.animate.set_stroke(width=24), token.animate.move_to(JUNCTION), run_time=0.76)
        self.finish()


class S04Attention(SpokenScene):
    def construct(self):
        card, _, _, _, token = map_card(shorter=True)
        prompt, turns = working_memory()
        self.add(card)
        self.at("holding the root in mind")
        self.play(FadeIn(turns, shift=LEFT * 0.5), run_time=1.68)
        self.at("working memory")
        self.play(FadeIn(prompt), run_time=0.63)
        self.at("while you use it")
        self.play(travel(token, [JUNCTION, point(-2.15, -0.72)]), run_time=1.23)
        self.at("deliberate checking")
        self.play(travel(token, [point(-2.15, -0.72), JUNCTION]), run_time=1.45)
        self.at("relies on attention")
        bracket = attention_bracket()
        attention = side_label("Attention", TEAL)
        self.play(Create(bracket), swap(prompt, attention, run_time=0.84), FadeOut(turns), run_time=1.0)
        self.at("control supported by")
        brain, front = brain_card()
        self.play(FadeIn(brain, shift=RIGHT * 0.22), run_time=1.13)
        self.at("prefrontal cortex")
        self.play(FadeIn(front), FadeOut(attention), run_time=0.65)
        self.at("sleep loss")
        sleep = side_label("Sleep loss", y=1.85)
        stress = side_label("Stress arousal", y=1.85)
        state = side_label("Neurochemical\nstate", y=1.85)
        self.play(FadeIn(sleep), bracket.animate.set_fill(opacity=0.08), run_time=0.65)
        self.at("stress arousal")
        self.play(swap(sleep, stress, run_time=0.54))
        self.at("neurochemical state")
        self.play(swap(stress, state, run_time=0.72))
        self.at("constrain that control")
        self.play(bracket.animate.shift(RIGHT * 0.07).set_stroke(width=3.5), run_time=0.42)
        self.play(bracket.animate.shift(LEFT * 0.07).set_stroke(width=6).set_fill(opacity=0.55),
                  run_time=0.66)
        self.play(FadeOut(state), FadeOut(front), FadeOut(brain), run_time=0.73)
        self.finish()


class S05Availability(SpokenScene):
    def construct(self):
        card, base, familiar, direct, token = map_card(shorter=True)
        bracket = attention_bracket()
        self.add(card, bracket)
        self.at("fast shortcuts save effort")
        self.play(travel(token, [JUNCTION, UPPER_LEFT]), FadeOut(direct),
                  familiar.animate.set_stroke(width=30), run_time=1.65)
        self.at("deliberate checks")
        self.play(travel(token, [UPPER_LEFT, JUNCTION]), run_time=1.08)
        direct.set_stroke(width=34)
        self.play(Create(direct), travel(token, SHORT), run_time=1.76)
        self.at("shortcuts also shape")
        first = street_memory()
        edge_top = path([point(-5.47, 2.66), point(4.53, 2.66)], BLUE, 7)
        edge_left = path([point(-5.48, 2.5), point(-5.48, -2.5)], TEAL, 7)
        self.play(FadeOut(base[-1]), FadeOut(token), FadeOut(direct), run_time=0.31)
        self.play(ReplacementTransform(familiar, edge_top), ReplacementTransform(bracket, edge_left),
                  ReplacementTransform(VGroup(*base[:-1]), first), run_time=1.7)
        self.play(FadeOut(edge_top), FadeOut(edge_left), run_time=0.52)
        self.at("an event can feel common")
        second = street_memory(1)
        flip(self, first, second, run_time=1.4)
        self.at("a vivid example")
        back, middle, vivid, tag = memory_fan()
        flip(self, second, vivid, run_time=1.37)
        self.play(FadeIn(tag), run_time=0.42)
        self.at("availability heuristic")
        recall = T("Easy to recall", size=39, color=BLUE).move_to(point(0, 3.27))
        back.set_z_index(-2)
        middle.set_z_index(-1)
        self.play(FadeIn(recall), FadeIn(back, shift=RIGHT * 0.85),
                  FadeIn(middle, shift=RIGHT * 0.47), run_time=1.9)
        self.finish()


class S06Representativeness(SpokenScene):
    def construct(self):
        back, middle, vivid, tag = memory_fan()
        back.set_z_index(-2)
        middle.set_z_index(-1)
        recall = T("Easy to recall", size=39, color=BLUE).move_to(point(0, 3.27))
        self.add(back, middle, vivid, tag, recall)
        self.at("another shortcut judges")
        self.play(FadeOut(tag), FadeOut(recall), FadeOut(back, shift=LEFT * 0.7),
                  FadeOut(middle, shift=LEFT * 0.42), run_time=1.12)
        self.at("that's the representativeness")
        student, case = student_card()
        student[1].shift(LEFT * 0.82)
        flip(self, vivid, student, run_time=1.43)
        term = fit_text("Representativeness heuristic", max_w=11.6, size=38, min_size=28,
                        color=BLUE).move_to(point(0, 3.27))
        self.play(FadeIn(term), run_time=0.7)
        self.at("picture a quiet student")
        self.play(student[1].animate.shift(RIGHT * 0.82), run_time=0.97)
        self.at("carrying a violin case")
        self.play(FadeIn(case, shift=LEFT * 0.63), run_time=1.52)
        self.at("music might come to mind")
        side, side_case = student_card(side=True)
        panels, heading, members = group_columns()
        music = VGroup(panels.left_frame, panels.left_head)
        engineering = VGroup(panels.right_frame, panels.right_head)
        self.play(ReplacementTransform(student, side), FadeOut(term),
                  ReplacementTransform(case, side_case), run_time=1.05)
        self.play(FadeIn(music, shift=RIGHT * 0.45), run_time=0.74)
        guess = violin_case().scale(0.71).move_to(point(-4.35, -0.48))
        self.play(ReplacementTransform(side_case, guess, path_arc=-0.12), run_time=1.46)
        self.at("engineering majors outnumber")
        self.play(ReplacementTransform(guess, side_case, path_arc=0.12), run_time=1.08)
        self.play(FadeIn(engineering, shift=LEFT * 0.40), FadeIn(heading), run_time=0.99)
        self.at("20 to 1")
        self.play(LaggedStart(*[FadeIn(cell, shift=UP * 0.14) for cell in members[1]],
                              lag_ratio=0.047), run_time=1.03)
        self.play(FadeIn(members[0], shift=UP * 0.14), run_time=0.42)
        self.finish()


class S07GroupCounts(SpokenScene):
    def construct(self):
        panels, heading, members = group_columns()
        student, case = student_card(side=True)
        self.add(panels, heading, *members, student, case)
        self.at("overlooking those group sizes")
        neglect = T("Base-rate neglect", size=35, color=BLUE).move_to(point(4.53, 3.22))
        self.play(FadeOut(student), case.animate.move_to(point(4.55, 0.32)), run_time=1.2)
        self.at("base rate neglect")
        self.play(FadeIn(neglect), run_time=0.66)
        self.at("count violinists", lead=0.53)
        unit_size = 10
        music_cell = members[0][0]
        engineering_cells = members[1][:2]
        music_count = unit_size // 2
        engineering_count = unit_size * len(engineering_cells)
        example = T(f"Example · {unit_size} students per square", size=28).move_to(point(-2.12, -3.22))
        # The Music square is half filled. The Engineering squares are full units.
        music_fill = Rectangle(
            width=music_cell.width / 2 - 0.025, height=music_cell.height - 0.05,
            stroke_width=0, fill_color=TEAL, fill_opacity=1,
        ).move_to(music_cell.get_left() + RIGHT * (music_cell.width / 4 + 0.0125))
        tallies = VGroup(*[
            boxed_label(f"{count} violinists", size=30, color=INK, box=(2.94, 0.68), min_size=28)
            .move_to(point(frame.get_x(), -1.99))
            for count, frame in [(music_count, panels.left_frame), (engineering_count, panels.right_frame)]
        ])
        for tally in tallies:
            tally.box.set_fill(PALE_TEAL, opacity=1).set_stroke(TEAL, width=3)

        self.play(FadeOut(case), FadeOut(neglect), FadeIn(example), run_time=0.40)
        self.play(FadeIn(music_fill), FadeIn(tallies[0]), run_time=0.52)
        self.play(LaggedStart(*[cell.animate.set_fill(TEAL) for cell in engineering_cells], lag_ratio=0.36),
                  FadeIn(tallies[1]), run_time=0.70)

        self.at("among those violinists")
        fraction_paper = paper(4.04, 3.64, point(4.49, 0.02))
        numerator_back = solid(3.58, 1.30, point(4.49, 0.94), PALE_TEAL)
        denominator_back = solid(3.58, 1.30, point(4.49, -0.90), PAPER)
        numerator = T("Engineering\nviolinists", size=29, color=INK).move_to(point(4.02, 0.94))
        denominator = T("Violinists in\nboth majors", size=29, color=INK).move_to(point(4.02, -0.90))
        numerator_value = T(str(engineering_count), size=42, color=TEAL_INK).move_to(point(5.71, 0.94))
        denominator_value = T(str(music_count + engineering_count), size=42, color=INK).move_to(point(5.71, -0.90))
        rule = Line(point(2.88, 0.02), point(6.10, 0.02), color=INK, stroke_width=4)
        fraction = VGroup(fraction_paper, numerator_back, denominator_back, rule,
                          numerator, numerator_value, denominator, denominator_value)
        self.play(FadeIn(fraction), run_time=0.65)
        self.at("share in engineering")
        self.play(tallies[1].box.animate.set_fill(TEAL).set_stroke(TEAL_INK, width=5),
                  numerator_back.animate.set_fill(TEAL), numerator_value.animate.set_color(INK), run_time=0.75)
        self.at("divided by the total")
        self.play(tallies[0].box.animate.set_stroke(TEAL_INK, width=5),
                  denominator_back.animate.set_fill(PALE_TEAL), run_time=0.80)
        self.at("small share of a large group")
        self.play(panels.right_frame.animate.set_stroke(TEAL_INK, width=5),
                  tallies[0].box.animate.set_stroke(TEAL, width=3), run_time=0.95)
        self.at("contribute many cases")
        self.play(tallies[1].box.animate.set_stroke(TEAL_INK, width=7), run_time=0.65)
        self.at("engineering can still be")
        self.play(denominator_back.animate.set_fill(PAPER),
                  panels.right_frame.animate.set_stroke(PAPER_EDGE, width=2), run_time=0.85)
        self.finish()


class S08PredictPrice(SpokenScene):
    def construct(self):
        sheet, jacket, original, sale, cover, question = price_scene()
        student, case = student_card()
        self.add(student, case)
        self.at("a first impression")
        flip(self, VGroup(student, case), VGroup(sheet, jacket), run_time=2.45)
        self.at("jacket marked")
        self.play(FadeIn(original, shift=LEFT * 0.66), run_time=1.09)
        self.at("on sale for")
        self.play(FadeIn(sale, shift=LEFT * 0.35), run_time=1.21)
        self.at("cover the original price")
        # The blank card slides above the price. The price disappears into its
        # face as the card reaches it, leaving the other price available.
        cover.shift(UP * 1.51)
        self.play(FadeIn(cover, shift=DOWN * 0.25), FadeOut(original[2]), run_time=0.55)
        self.play(cover.animate.shift(DOWN * 1.51), run_time=1.34)
        self.remove(original)
        self.at("feel less like a bargain")
        self.play(FadeIn(question, shift=RIGHT * 0.64), run_time=2.19, rate_func=rush_into)
        self.finish()


class S09PredictPause(NarratedScene):
    def construct(self):
        sheet, jacket, _, sale, cover, question = price_scene()
        self.add(sheet, jacket, sale, cover, question)
        self.wait(self.narration_s)


class S10AnchorTest(SpokenScene):
    def construct(self):
        sheet, jacket, original, sale, cover, question = price_scene()
        self.add(sheet, jacket, sale, cover, question)
        self.at("it could")
        self.play(FadeOut(question[1]), run_time=0.20)
        self.play(FadeOut(question[0], shift=UP * 0.40), FadeOut(cover, shift=UP * 0.64), run_time=0.62)
        self.play(FadeIn(original, shift=UP * 0.19), run_time=0.76)
        self.at("anchoring is when")
        anchoring = T("Anchoring", size=42, color=BLUE).move_to(point(0, 3.21))
        self.play(FadeIn(anchoring), run_time=0.63)
        self.at("a starting number pulls")
        self.play(sale.animate.shift(LEFT * 0.18), run_time=1.44)
        self.at("a rigged wheel")
        wheel, pointer, tag = anchor_wheel()
        numbers = wheel_numbers()
        self.play(FadeOut(jacket), FadeOut(sale), FadeOut(original[0]), FadeOut(original[2]),
                  FadeOut(anchoring), run_time=0.39)
        self.play(ReplacementTransform(original[1], wheel[0]), FadeIn(wheel[1:]),
                  FadeIn(pointer), FadeIn(tag), run_time=1.37)
        self.at("either 10")
        center = wheel[0].get_center()
        self.play(Rotate(pointer, angle=PI * 0.30, about_point=center), FadeIn(numbers[0]), run_time=0.62)
        self.at("or 65")
        self.play(Rotate(pointer, angle=-PI * 0.60, about_point=center), FadeIn(numbers[1]), run_time=1.17)
        self.at("was the share")
        subject = T("African nations in the UN", size=36).move_to(point(0, 3.28))
        self.play(FadeIn(subject), run_time=0.7)
        choices = estimate_cards("Higher or lower?", y=-0.55)
        for own, x in zip(choices, (-4.05, 4.05)):
            own.shift(RIGHT * (x - own.get_x()))
        self.at("african nations")
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.53) for c in choices],
                              lag_ratio=0.64), run_time=1.94)
        self.at("above or below")
        self.play(choices[0].animate.move_to(point(-2.75, -2.02)),
                  choices[1].animate.move_to(point(2.75, -2.02)), run_time=1.95)
        self.at("participants answered")
        self.play(FadeOut(subject), FadeOut(tag), FadeOut(pointer), run_time=0.42)
        self.at("gave their own estimate")
        answers = estimate_cards("Your estimate")
        self.play(*[FadeOut(choice[1]) for choice in choices], run_time=0.27)
        self.play(*[choice[0].animate.stretch(0.035, 0) for choice in choices], run_time=0.43)
        narrow = [answer[0].copy().stretch(0.035, 0) for answer in answers]
        self.remove(*[choice[0] for choice in choices])
        self.add(*narrow)
        self.play(*[ReplacementTransform(edge, answer[0]) for edge, answer in zip(narrow, answers)],
                  run_time=0.50)
        self.play(*[FadeIn(answer[1]) for answer in answers], run_time=0.42)
        self.finish()


class S11AnchorCheck(SpokenScene):
    def construct(self):
        sheet, *_ = price_scene()
        wheel, _, _ = anchor_wheel()
        numbers = wheel_numbers()
        estimates = estimate_cards("Your estimate")
        self.add(sheet, wheel, numbers, estimates)
        self.at("middle estimate was")
        median = T("Middle estimates", size=36).move_to(point(0, 3.21))
        self.play(FadeIn(median), run_time=0.83)
        self.at("25 % after 10")
        result_left = M("25%", size=51, color=TEAL_INK).move_to(estimates[0])
        self.play(swap(estimates[0][1], result_left, run_time=1.42))
        self.at("45 % after 65")
        result_right = M("45%", size=51, color=TEAL_INK).move_to(estimates[1])
        self.play(swap(estimates[1][1], result_right, run_time=1.66))
        self.at("four other tasks", lead=0.72)
        replication = paper(10.5, CARD_HEIGHT)
        tasks = T("Four other tasks", size=38, color=INK).move_to(point(0, 1.93))
        task_chips = VGroup(*[
            VGroup(paper(1.83, 0.83, point(x, 0.86), fill=PALE_BLUE, border=BLUE),
                   Dot(point(x + 0.52, 0.86), radius=0.115, color=BLUE))
            for x in (-3.15, -1.05, 1.05, 3.15)
        ])
        shifts = VGroup(*[
            Arrow(chip.get_center() + LEFT * 0.58, chip.get_center() + RIGHT * 0.30,
                  buff=0, color=TEAL_INK, stroke_width=5, max_tip_length_to_length_ratio=0.26)
            for chip in task_chips
        ])
        samples = T("36 samples", size=35, color=INK).move_to(point(0, -0.28))
        # One shared set of samples, since each sample showed the four effects.
        sample_marks = VGroup(*[
            Dot(point((column - 5.5) * 0.52, -1.03 - row * 0.43), radius=0.105, color=TEAL_INK)
            for column in range(12) for row in range(3)
        ])
        self.play(FadeOut(VGroup(estimates[0][0], result_left), shift=LEFT * 0.75),
                  FadeOut(VGroup(estimates[1][0], result_right), shift=RIGHT * 0.75),
                  FadeOut(median), FadeOut(wheel), FadeOut(numbers),
                  ReplacementTransform(sheet, replication), run_time=0.38)
        self.play(FadeIn(tasks), LaggedStart(*[FadeIn(chip) for chip in task_chips], lag_ratio=0.2),
                  run_time=0.50)
        self.at("found anchoring")
        self.play(LaggedStart(*[GrowArrow(arrow) for arrow in shifts], lag_ratio=0.20), run_time=0.65)
        self.at("across 36 samples")
        self.play(FadeIn(samples), LaggedStart(*[FadeIn(mark) for mark in sample_marks], lag_ratio=0.08),
                  run_time=1.20)
        self.at("write your own estimate")
        write_card = paper(4.55, 3.55, point(-2.62, 0))
        estimate = T("Your estimate", size=38, color=INK).move_to(point(-2.62, 0.75))
        line = Line(point(-4.29, -0.73), point(-0.95, -0.73), color=TEAL, stroke_width=5)
        hidden = VGroup(
            paper(4.55, 3.55, point(2.62, 0), fill=PALE_BLUE, border=BLUE),
            T("Starting number", size=38, color=INK).move_to(point(2.62, 0.75)),
            M("?", size=56, color=INK).move_to(point(2.62, -0.55)),
        )
        self.play(FadeOut(tasks), FadeOut(task_chips), FadeOut(shifts),
                  FadeOut(samples), FadeOut(sample_marks), run_time=0.32)
        self.play(ReplacementTransform(replication, write_card), FadeIn(hidden),
                  run_time=0.62)
        self.play(FadeIn(estimate), Create(line), run_time=0.62)
        self.at("at that saturday turn")
        _, base, familiar, direct, token = map_card()
        self.play(FadeOut(hidden), FadeOut(estimate), FadeOut(line), run_time=0.34)
        flip(self, write_card, VGroup(*base[:-1], familiar, token), run_time=0.98)
        self.add(base[-1])
        self.at("check where")
        self.play(travel(token, [JUNCTION, JUNCTION + UP * 0.28]), run_time=0.29)
        self.play(travel(token, [JUNCTION + UP * 0.28, JUNCTION]), run_time=0.27)
        self.play(Create(direct), travel(token, SHORT), run_time=1.65)
        self.finish()


class S12End(EndCard):
    LINE = "Check the details your shortcut leaves out."
