"""The same paper tabletop, seen from both seats and in close-up."""

from bp_parts import *
from bp_style import EndCard


# Colour map: dark slate table, cream mats, tan divider, white hands and clues.
# Big square: TEAL. Small square: CORAL (house RED). Circle: GOLD.
# Triangle: BLUE. Long strip: PURPLE (the shared reference palette).
SLATE = "#19232E"
CREAM = "#F0E4CB"
PAPER_EDGE = "#BAAE96"
CARDBOARD = "#C5976A"
INK = "#253747"
CORAL = RED
PURPLE = "#A888E0"
CHECK = "#286445"

LEFT_SEAT, RIGHT_SEAT = -3.33, 3.33
MAT_Y = -0.36
MAT_W, MAT_H = 5.54, 5.46
CLOSE_W = 9.65
HEADER_Y = 3.14
QUESTION = "Which way should it point?"
SHORT_CLUE = "Triangle next to square"
BORDER = {
    TEAL: "#237278",
    CORAL: "#A84139",
    GOLD: "#866224",
    BLUE: "#296C89",
    PURPLE: "#664C9E",
}


def pt(x, y):
    return np.array([x, y, 0.0])


def on_table(scene, *objects):
    scene.camera.background_color = SLATE
    scene.add(*objects)


def mat(x=0, close=False):
    return RoundedRectangle(
        width=CLOSE_W if close else MAT_W,
        height=MAT_H,
        corner_radius=0.12,
        fill_color=CREAM,
        fill_opacity=1,
        stroke_color=PAPER_EDGE,
        stroke_width=2.2,
    ).move_to(pt(x, MAT_Y))


def divider(flat=False):
    """Cardboard with a narrow visible end face, hinged at the table."""
    height = 0.28 if flat else 5.10
    foot = -2.83
    a, b = pt(-0.38, foot), pt(0.24, foot + 0.22)
    c, d = b + UP * height, a + UP * (height + 0.18)
    rim = pt(0.15, 0.07)

    front = Polygon(a, b, c, d, fill_color=CARDBOARD, fill_opacity=1,
                    stroke_color="#836045", stroke_width=2.5)
    end = Polygon(b, b + rim, c + rim, c, fill_color="#9E724E", fill_opacity=1,
                  stroke_color="#836045", stroke_width=2.2)
    top = Polygon(d, c, c + rim, d + rim, fill_color="#E4BD93", fill_opacity=1,
                  stroke_color="#9E724E", stroke_width=2)
    return VGroup(front, end, top)


def tabletop(flat=False):
    return mat(LEFT_SEAT), mat(RIGHT_SEAT), divider(flat)


def pigment(color):
    return dict(fill_color=color, fill_opacity=1, stroke_color=BORDER[color], stroke_width=2.7)


def square(color, size, center):
    return Square(side_length=size, **pigment(color)).move_to(center)


def strip(center, length=2.22, width=0.56):
    return Rectangle(width=width, height=length, **pigment(PURPLE)).move_to(center)


def triangle(angle=0, scale=1):
    shape = Polygon(pt(0, 0.70), pt(-0.65, -0.42), pt(0.65, -0.42), **pigment(BLUE))
    shape.scale(scale).rotate(angle)
    return shape


def paper_set(x, scale=1, turn=PI / 2):
    """The five cut-paper pieces in the lesson's example arrangement."""
    big = square(TEAL, 1.58, pt(x - 0.22, -0.61))
    tip = triangle(turn)
    tip.next_to(big, LEFT, buff=0)
    disk = Circle(radius=0.56, **pigment(GOLD)).move_to(pt(x - 0.22, 1.03))
    long = strip(pt(x + 1.36, -0.64))
    small = square(CORAL, 0.99, pt(x + 1.36, -1.68))
    return VGroup(big, tip, disk, long, small).scale(scale, about_point=pt(x, MAT_Y))


def land(pieces, height=0.55, duration=2.25):
    """Set pieces down in order, with their destinations fixed on the paper."""
    moves = [FadeIn(piece, shift=DOWN * height, run_time=duration) for piece in pieces]
    return LaggedStart(*moves, lag_ratio=0.28)


def heading(label, x=0, size=36, color=TEXT):
    return fit_text(label, size=size, min_size=28, color=color, max_w=11.6).move_to(pt(x, HEADER_Y))


def bubble(label, x=0):
    return boxed_label(label, size=33, min_size=28, pad=0.16, fill_opacity=0.08).move_to(pt(x, HEADER_Y))


def next_to_picture(position):
    """The same close view for every reading of the short clue."""
    paper = mat(close=True)
    big = square(TEAL, 2.48, pt(0, -0.58))
    tip = triangle(scale=1.25)
    tip.next_to(big, LEFT if position == "left" else RIGHT, buff=0.76 if position == "gap" else 0)
    return paper, big, tip


def cross_square(tip, destination):
    """Lift the paper triangle around the square as it moves to the other side."""
    start = tip.get_center()
    end = destination.get_center()
    arch = UP * 3.0
    return MoveAlongPath(tip, CubicBezier(start, start + arch, end + arch, end))


def check_above(tip):
    p = tip.get_top() + UP * 0.23
    return VMobject(stroke_color=CHECK, stroke_width=7).set_points_as_corners(
        [p + pt(-0.26, 0.17), p + pt(-0.08, 0), p + pt(0.27, 0.34)]
    )


def contact_picture():
    """Shared, pixel-matched staging for the clue, thinking pause and reveal."""
    table = tabletop()
    squares = VGroup(*(square(TEAL, 1.92, pt(x, -0.40)) for x in (LEFT_SEAT, RIGHT_SEAT)))
    dots = VGroup(*(Dot(big.get_left(), radius=0.084, color=WHITE, stroke_color=INK, stroke_width=2.7)
                    .set_z_index(3) for big in squares))
    return table, squares, dots


def predict_card():
    card = question_card(QUESTION, y=HEADER_Y, size=39, color=TEXT).move_to(pt(0, HEADER_Y))
    backing = SurroundingRectangle(card, buff=0.16, corner_radius=0.12, stroke_width=0,
                                   fill_color="#3A5368", fill_opacity=1)
    return VGroup(backing, card)


def contact_edges(squares):
    return VGroup(*(Rectangle(width=0.52, height=big.height, stroke_width=0,
                              fill_color="#154C58", fill_opacity=1)
                    .move_to(big.get_left() + RIGHT * 0.26) for big in squares))


def contact_focus(dots):
    return VGroup(*(Circle(radius=0.53, stroke_width=0, fill_color="#154C58", fill_opacity=0.76)
                    .move_to(dot) for dot in dots))


def anchored_triangle(contact, angle):
    # The upper-pointing template has a right vertex at the pivot. Rotating
    # counterclockwise keeps the whole triangle to the left of the square.
    shape = Polygon(pt(-0.62, 1.17), pt(-1.24, 0), ORIGIN, **pigment(BLUE))
    return shape.rotate(angle, about_point=ORIGIN).shift(contact)


def end_markers(long, size):
    return VGroup(*(Square(side_length=size, stroke_color=BORDER[CORAL], stroke_width=4,
                           fill_color="#EAC0AB", fill_opacity=0.85).move_to(point)
                    for point in (long.get_top() + DOWN * 0.35, long.get_bottom() + UP * 0.27)))


def dinner():
    plate = VGroup(Circle(radius=1.28, stroke_color=INK, stroke_width=7,
                          fill_color="#FFFAED", fill_opacity=1),
                   Circle(radius=0.96, color=PAPER_EDGE, stroke_width=5))
    cup = VGroup(
        RoundedRectangle(width=1.25, height=1.10, corner_radius=0.18, stroke_color=INK, stroke_width=7,
                         fill_color="#FFFAED", fill_opacity=1),
        Arc(radius=0.36, start_angle=-PI / 2, angle=PI, color=INK, stroke_width=7).shift(RIGHT * 0.625),
    )
    return plate.move_to(pt(-1.80, MAT_Y)), cup.move_to(pt(2.08, MAT_Y + 0.64))


def folded_card():
    """The fold reads as a standing card. Only the blank outside faces the listener."""
    x, y = LEFT_SEAT, 0.13
    back = Polygon(pt(x - 1.12, y - 0.78), pt(x + 0.97, y - 0.67),
                   pt(x + 0.70, y + 0.86), pt(x - 0.87, y + 0.69),
                   fill_color="#FFFAEC", fill_opacity=1, stroke_color=INK, stroke_width=3)
    fold = Polygon(pt(x - 1.12, y - 0.78), pt(x - 1.41, y - 0.41), pt(x - 0.87, y + 0.69),
                   fill_color="#D3C4A7", fill_opacity=1, stroke_color=INK, stroke_width=3)
    return VGroup(fold, back)


def pointing_hand(tip, left=True, angle=0):
    """White diagram hand with the index fingertip at the given point."""
    outline = [
        (-1.64, -0.27), (-1.30, -0.28), (-1.11, -0.47), (-0.63, -0.46),
        (-0.48, -0.34), (-0.40, -0.14), (-0.52, 0.08), (-0.12, -0.02),
        (0.0, 0.02), (-0.03, 0.16), (-0.19, 0.23), (-0.86, 0.37),
        (-1.17, 0.36), (-1.35, 0.24), (-1.64, 0.21),
    ]
    glove = Polygon(*(pt(x, y) for x, y in outline), stroke_color=INK, stroke_width=3.6,
                    fill_color="#FFFEF8", fill_opacity=1).round_corners(radius=0.075)
    palm = VMobject(stroke_color=INK, stroke_width=2.6).set_points_as_corners(
        [pt(-1.05, 0.04), pt(-0.87, -0.15), pt(-0.58, -0.20)]
    )
    cuff = Line(pt(-1.39, -0.27), pt(-1.39, 0.23), color=INK, stroke_width=3)
    hand = VGroup(glove, palm, cuff)
    if not left:
        hand.stretch(-1, 0, about_point=ORIGIN)
    return hand.scale(1.36, about_point=ORIGIN).rotate(angle, about_point=ORIGIN).shift(tip)


def gap_bracket(a, b, y):
    return VMobject(stroke_color=INK, stroke_width=4).set_points_as_corners(
        [pt(a, y + 0.15), pt(a, y), pt(b, y), pt(b, y + 0.15)]
    )


class S00Hook(SpokenScene):
    def construct(self):
        left, right, screen = tabletop()
        mark = heading("?", size=56, color=WHITE)
        pieces = paper_set(LEFT_SEAT)
        on_table(self, left, right, screen, mark)

        self.at("Can two people")
        self.play(Indicate(mark, color=WHITE, scale_factor=1.08),
                  land(pieces[:2], height=0.68), run_time=3.65)
        self.at("build two different")
        self.play(land(pieces[2:4], height=0.65), run_time=2.52)
        self.at("Place five paper shapes")
        self.play(FadeOut(mark), land(pieces[4:], height=0.64), run_time=2.15)
        self.at("cardboard divider between")
        self.play(screen[0].animate.set_fill("#E0B486"), run_time=0.75)
        self.play(FadeOut(pieces), FadeOut(left), run_time=1.35)
        self.at("Watch how true words")
        right_pieces = paper_set(0, 1.24, turn=0).shift(UP * 0.25)
        self.play(Transform(right, mat(close=True)), FadeOut(screen), run_time=0.9)
        self.play(land(right_pieces, height=0.36), run_time=1.74)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Same Facts, Different Picture"
    TITLE = "Same Facts, Different Picture"

    def construct(self):
        pieces = paper_set(0, 1.24, turn=0).shift(UP * 0.25)
        title = T(self.TITLE, 50, font=TITLE_FONT).move_to(pt(0, HEADER_Y))
        on_table(self, mat(close=True), pieces, title)
        self.play(pieces.animate.shift(DOWN * 0.25), run_time=1.30)
        self.wait(0.70)


class S02RoutineAndDivider(SpokenScene):
    def construct(self):
        left, right, screen = tabletop()
        close = mat(close=True)
        plate, cup = dinner()
        on_table(self, close)

        self.at("At dinner")
        self.play(Create(plate), run_time=1.0)
        self.at("put the cup")
        self.play(FadeIn(cup, shift=LEFT * 0.32), run_time=0.65)
        self.at("works because everyone")
        self.play(cup.animate.shift(LEFT * 1.10 + DOWN * 0.64), run_time=2.3)
        self.at("Behind a divider")
        self.play(FadeOut(plate), FadeOut(cup), Transform(close, left),
                  FadeIn(right), FadeIn(screen), run_time=1.15)
        self.at("partner cannot see")
        self.play(FadeOut(close), run_time=1.12)
        self.at("they build only")
        _, big, tip = next_to_picture("left")
        self.play(Transform(right, mat(close=True)), FadeOut(screen), run_time=0.85)
        self.play(FadeIn(big, shift=DOWN * 0.30), run_time=0.6)
        self.play(FadeIn(tip, shift=RIGHT * 0.4), run_time=0.68)
        self.at("Brief phrases like")
        clue = heading(SHORT_CLUE)
        self.play(FadeIn(clue), run_time=0.35)
        self.at("next to fit")
        self.play(cross_square(tip, next_to_picture("right")[2]), run_time=0.72)
        self.at("several spots")
        self.play(tip.animate.move_to(next_to_picture("gap")[2]), run_time=0.86)
        self.finish()


class S03MissingDetails(SpokenScene):
    def construct(self):
        paper, big, tip = next_to_picture("gap")
        clue = heading(SHORT_CLUE)
        on_table(self, paper, big, tip, clue)

        self.at("None of those layouts")
        self.play(cross_square(tip, next_to_picture("left")[2]), run_time=0.83)
        left_check = check_above(tip)
        self.play(Create(left_check), run_time=0.37)
        self.at("the clue because")
        self.play(FadeOut(left_check), run_time=0.38)
        self.at("because every single")
        self.play(cross_square(tip, next_to_picture("right")[2]), run_time=0.98)
        right_check = check_above(tip)
        self.play(Create(right_check), run_time=0.48)
        self.at("truly next to")
        self.play(FadeOut(right_check), tip.animate.move_to(next_to_picture("gap")[2]), run_time=0.50)
        gap_check = check_above(tip)
        self.play(Create(gap_check), run_time=0.48)
        self.at("the square", lead=0)
        self.wait(0.52)
        self.play(FadeOut(gap_check), run_time=0.32)

        self.at("The brief phrase left out")
        side = heading("Which side?")
        self.play(swap(clue, side, run_time=0.57))
        self.at("which side")
        arrows = VGroup(
            Arrow(pt(-1.43, -2.20), pt(-3.03, -2.20), buff=0, color=INK, stroke_width=6),
            Arrow(pt(1.43, -2.20), pt(3.03, -2.20), buff=0, color=INK, stroke_width=6),
        )
        self.play(GrowArrow(arrows[0]), GrowArrow(arrows[1]),
                  cross_square(tip, next_to_picture("left")[2]), run_time=0.91)
        self.at("how much space")
        spacing = heading("How much space?")
        gap = gap_bracket(tip.get_right()[0] - 0.76, big.get_left()[0], -2.02)
        self.play(swap(side, spacing, run_time=0.56),
                  Succession(FadeOut(arrows, run_time=0.22), Create(gap, run_time=0.54)),
                  tip.animate.shift(LEFT * 0.76), run_time=0.78)
        self.at("which way to turn")
        turn = heading("Which turn?")
        rotation = CurvedArrow(pt(-3.94, -1.48), pt(-3.92, 0.24), angle=-1.3, color=INK, stroke_width=5)
        self.play(swap(spacing, turn, run_time=0.58),
                  Succession(FadeOut(gap, run_time=0.25), Create(rotation, run_time=0.42)))
        self.at("Without those details")
        self.play(Rotate(tip, angle=-PI / 2), run_time=1.46)
        self.at("listener must guess")
        self.play(FadeOut(rotation), FadeOut(turn), run_time=0.48)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        _, close_square, _ = next_to_picture("gap")
        close = mat(close=True)
        (left, right, screen), squares, dots = contact_picture()
        on_table(self, close, close_square)

        self.at("Now sharpen the clue")
        self.play(Transform(close, right), Transform(close_square, squares[1]),
                  FadeIn(left), FadeIn(screen), FadeIn(squares[0]), run_time=1.55)
        self.remove(close, close_square, squares[0])
        self.add(right, squares)
        self.at("Touch the triangle")
        clue = heading("Touch the triangle to the\nbig square’s left edge", size=32)
        self.play(FadeIn(clue), run_time=0.58)
        self.at("square's left edge")
        edges = contact_edges(squares)
        self.play(LaggedStart(*(GrowFromEdge(edge, LEFT) for edge in edges), lag_ratio=0.38),
                  FadeIn(dots), run_time=1.80)
        self.at("no space between them")
        focus = contact_focus(dots)
        self.play(FadeOut(edges), GrowFromCenter(focus[0]), GrowFromCenter(focus[1]), run_time=1.12)
        self.at("Can you tell which way")
        self.play(swap(clue, predict_card(), run_time=0.75))
        self.at("clue alone", lead=-1.35)
        self.remove(*focus)
        self.finish()


class S05PredictPause(Scene):
    def construct(self):
        table, squares, dots = contact_picture()
        on_table(self, *table, squares, dots, predict_card())
        self.wait(4.5)


class S06RevealAndIdea(SpokenScene):
    def construct(self):
        table, squares, dots = contact_picture()
        question = predict_card()
        on_table(self, *table, squares, dots, question)

        self.at("Different pictures are still possible", lead=0)
        self.remove(question)
        edges = contact_edges(squares)
        self.play(LaggedStart(*(GrowFromEdge(edge, LEFT) for edge in edges), lag_ratio=0.55), run_time=2.84)
        self.at("which way the triangle points")
        self.play(*(ShrinkToCenter(edge) for edge in edges), run_time=2.10)
        left_tip = anchored_triangle(dots[0].get_center(), PI / 2)
        right_tip = anchored_triangle(dots[1].get_center(), 0)
        self.at("points it left")
        self.play(FadeIn(left_tip, shift=RIGHT * 0.52), run_time=0.69)
        self.at("points it up")
        self.play(FadeIn(right_tip, shift=DOWN * 0.45), run_time=0.73)
        self.at("True words still leave gaps")
        checking = bubble("Which way does it point?", RIGHT_SEAT - 0.36)
        self.play(FadeIn(checking), run_time=0.62)
        self.at("specific clues")
        answer = bubble("It points left", RIGHT_SEAT - 0.36)
        self.play(swap(checking, answer, run_time=0.78))
        self.at("partners build matching")
        self.play(Rotate(right_tip, angle=PI / 2, about_point=dots[1].get_center()), run_time=1.14)
        self.finish()


class S07FourRules(SpokenScene):
    def construct(self):
        (left, right, screen), squares, dots = contact_picture()
        a, b = (anchored_triangle(dot.get_center(), PI / 2) for dot in dots)
        answer = bubble("It points left", RIGHT_SEAT - 0.36)
        on_table(self, left, right, screen, squares, a, b, dots, answer)

        self.at("A four -rule checklist")
        self.play(FadeOut(answer), FadeOut(dots), run_time=1.43)
        self.at("Name the side")
        side = bubble("Side", -2.21)
        right_edge = squares[1].get_right()
        switched = triangle(-PI / 2, scale=0.94).next_to(right_edge, RIGHT, buff=0)
        self.play(FadeIn(side),
                  Succession(FadeOut(b, run_time=0.31), FadeIn(switched, shift=LEFT * 0.20, run_time=0.47)),
                  run_time=0.77)
        self.at("spacing and turn")
        spacing = bubble("Spacing")
        self.play(FadeIn(spacing), switched.animate.shift(RIGHT * 0.53), run_time=0.61)
        self.at("and turn")
        turn = bubble("Turn", 2.21)
        self.play(FadeIn(turn), Rotate(switched, PI / 2), run_time=0.85)
        self.at("The fourth rule")
        self.play(FadeOut(VGroup(squares, a, switched)), FadeOut(VGroup(side, spacing, turn)),
                  FadeOut(left), run_time=0.72)
        self.play(Transform(right, mat(close=True)), FadeOut(screen), run_time=0.66)
        long = strip(pt(0, -0.31), length=3.44, width=0.83)
        small = square(CORAL, 1.36, pt(-1.89, -0.31))
        self.at("checking question")
        self.play(FadeIn(long, shift=UP * 0.25), run_time=0.52)
        self.at("whenever a clue")
        self.play(FadeIn(small, shift=RIGHT * 0.47), run_time=0.87)
        self.at("mean two things")
        top, bottom = end_markers(long, small.width)
        self.play(LaggedStart(FadeIn(top), FadeIn(bottom), lag_ratio=0.45), run_time=1.19)
        self.at("The listener can ask")
        query = bubble("Top end or bottom end?")
        self.play(FadeIn(query), run_time=0.66)
        self.at("before placing the square")
        self.play(small.animate.shift(RIGHT * 0.66), run_time=1.47)
        self.at("bottom end", lead=-0.45)
        self.wait(0.26)  # Let the last word finish before revealing the answer.
        self.play(swap(query, bubble("Bottom end"), run_time=0.40), FadeOut(top), run_time=0.40)
        self.play(FadeOut(bottom), small.animate.move_to(long.get_bottom() + UP * 0.27), run_time=0.46)
        self.finish()


class S08Gestures(SpokenScene):
    def construct(self):
        left, right, screen = tabletop()
        folded = folded_card()
        on_table(self, left, right, screen)

        self.at("Speakers also make hand movements")
        self.play(Transform(screen, divider(flat=True)), run_time=0.83)
        self.play(FadeIn(folded, shift=UP * 0.22), run_time=0.79)
        self.at("while talking to show")
        self.play(FadeOut(left), FadeOut(folded), FadeOut(screen),
                  Transform(right, mat(close=True)), run_time=0.84)
        self.at("show size")
        h1 = pointing_hand(pt(-0.48, -0.20))
        h2 = pointing_hand(pt(0.48, -0.20), left=False)
        self.play(FadeIn(h1), FadeIn(h2), run_time=0.47)
        self.play(h1.animate.shift(LEFT * 1.32 + UP * 0.20),
                  h2.animate.shift(RIGHT * 1.32 + UP * 0.20), run_time=1.52)
        self.at("Those movements are called")
        gestures = heading("Co-speech gestures")
        self.play(FadeIn(gestures), run_time=0.48)
        self.play(h1.animate.shift(RIGHT * 0.90), h2.animate.shift(LEFT * 0.90), run_time=0.75)
        self.at("holding two hands apart")
        self.play(h1.animate.shift(LEFT * 0.90), h2.animate.shift(RIGHT * 0.90), run_time=0.91)
        self.at("for a wide box")
        wide = heading("Wide box")
        self.play(swap(gestures, wide, run_time=0.56))

        self.at("Hands moving in the air")
        self.play(FadeOut(wide), h1.animate.shift(RIGHT * 1.25 + UP * 0.85),
                  h2.animate.shift(LEFT * 1.25 + UP * 0.85), run_time=1.00)
        self.at("visible clues for gaps")
        gap = gap_bracket(-0.55, 0.55, 0.46)
        self.play(Create(gap), run_time=0.67)
        long = strip(pt(0, -0.77), length=3.0).rotate(PI / 2)
        self.at("slant", lead=0.15)
        self.play(FadeOut(gap), FadeIn(long), run_time=0.20)
        self.play(Rotate(long, angle=-PI / 6),
                  Transform(h1, pointing_hand(pt(-0.68, 0.89), angle=-PI / 6)),
                  Transform(h2, pointing_hand(pt(0.68, 0.11), left=False, angle=-PI / 6)),
                  run_time=0.61)
        self.at("touching corners", lead=0.0)
        big = square(TEAL, 1.38, pt(0.66, -1.48))
        corner = big.get_corner(UL)
        tip = triangle(-3 * PI / 4, scale=0.75)
        tip.shift(corner - tip.get_vertices()[0] + UL * 0.43)
        self.play(FadeOut(long), run_time=0.19)
        self.play(FadeIn(big), FadeIn(tip), run_time=0.36)
        self.play(tip.animate.shift(DR * 0.43),
                  Transform(h1, pointing_hand(pt(-0.02, 0.77))),
                  Transform(h2, pointing_hand(pt(0.02, 0.77), left=False)), run_time=1.02)
        self.finish()


class S09Perspective(SpokenScene):
    def construct(self):
        left, right, screen = tabletop()
        flat = divider(flat=True)
        speaker_old = heading("Speaker", LEFT_SEAT, size=33)
        listener_old = heading("Listener", RIGHT_SEAT, size=33)
        speaker = heading("Speaker", RIGHT_SEAT, size=33)
        listener = heading("Listener", LEFT_SEAT, size=33)
        on_table(self, left, right, flat, speaker_old, listener_old)

        self.at("Even with clear habits")
        self.play(Transform(flat, screen), run_time=1.63)
        self.at("a picture inside one mind")
        self.play(swap(speaker_old, listener, run_time=0.93),
                  swap(listener_old, speaker, run_time=0.93))
        self.at("cannot jump straight")
        pieces = paper_set(RIGHT_SEAT)
        self.play(land(pieces, height=0.43), run_time=2.72)

        self.at("Seeing a finished mat")
        close_pieces = paper_set(0, 1.24)
        self.play(FadeOut(left), FadeOut(flat), FadeOut(listener), Transform(right, mat(close=True)),
                  Transform(pieces, close_pieces), speaker.animate.set_x(0), run_time=1.75)
        self.at("turns and gaps")
        tip, disk = pieces[1], pieces[2]
        gap = gap_bracket(pieces[0].get_right()[0], pieces[3].get_left()[0], -1.21)
        self.play(Indicate(tip, color=BLUE, scale_factor=1.03), Create(gap), run_time=1.17)
        self.at("from the speaker's seat")
        self.play(FadeOut(gap), Indicate(disk, color=GOLD, scale_factor=1.04), run_time=1.05)

        self.at("Swapping rolls behind")
        self.play(Transform(right, mat(RIGHT_SEAT)), Transform(pieces, paper_set(RIGHT_SEAT)),
                  speaker.animate.set_x(RIGHT_SEAT), FadeIn(left), FadeIn(flat), FadeIn(listener), run_time=1.05)
        self.at("the divider lets")
        self.play(FadeOut(pieces), FadeOut(right), FadeOut(speaker), run_time=0.79)
        self.at("child test what")
        self.play(Transform(left, mat(close=True)), FadeOut(flat), listener.animate.set_x(0), run_time=1.10)
        self.at("listener cannot see")
        unknown = T("?", 96, INK, weight=BOLD).move_to(pt(0, MAT_Y))
        self.play(FadeIn(unknown), run_time=0.53)
        self.play(Indicate(unknown, color=INK, scale_factor=1.06), run_time=0.95)
        self.finish()


class S10ScoreWording(SpokenScene):
    def construct(self):
        left, right, screen = tabletop()
        on_table(self, left, right, screen)

        self.at("Wording can also change")
        self.play(Transform(screen, divider(flat=True)), run_time=0.77)
        self.at("how a score sounds")
        self.play(FadeOut(left), FadeOut(screen), Transform(right, mat(close=True)), run_time=0.89)
        pieces = paper_set(0, 1.24)
        self.play(land(pieces, height=0.40), run_time=1.42)
        matched = heading("4 of 5 matched")
        missed = heading("1 of 5 missed")
        small = pieces[4].set_z_index(2)
        matches = pieces[:4]
        match_colors = (TEAL, BLUE, GOLD, PURPLE)

        def mute(color):
            return interpolate_color(ManimColor(color), ManimColor(CREAM), 0.58)

        self.at("4 out of 5 shapes matched")
        self.play(FadeIn(matched), small.animate.set_fill(mute(CORAL)),
                  LaggedStart(*(piece.animate.set_stroke(width=5.5) for piece in matches), lag_ratio=0.22),
                  run_time=1.43)
        self.at("in spot and turn")
        self.play(Indicate(pieces[1], color=BLUE, scale_factor=1.04), run_time=0.96)

        five = M("5", 42).move_to(pt(-1.19, HEADER_Y))
        minus = M("− 4", 42).move_to(pt(-0.28, HEADER_Y))
        equals = M("= 1", 42).move_to(pt(0.93, HEADER_Y))
        self.at("5 minus 4", lead=0.35)
        self.play(FadeOut(matched), run_time=0.22)
        self.play(FadeIn(five), run_time=0.31)
        self.at("minus 4")
        self.play(FadeIn(minus), run_time=0.38)
        self.at("leaves 1")
        self.play(FadeIn(equals), small.animate.set_fill(CORAL).set_stroke(width=5.5),
                  *(piece.animate.set_fill(mute(color)).set_stroke(width=2.7)
                    for piece, color in zip(matches, match_colors)), run_time=0.91)
        self.at("5 shapes missed")
        self.play(swap(VGroup(five, minus, equals), missed, run_time=0.66))

        self.at("Both describe the same round")
        self.play(swap(missed, matched, run_time=0.59),
                  small.animate.set_fill(mute(CORAL)).set_stroke(width=2.7),
                  *(piece.animate.set_fill(color).set_stroke(width=5.5)
                    for piece, color in zip(matches, match_colors)),
                  run_time=0.93)
        self.at("naming matches or misses")
        self.play(swap(matched, missed, run_time=0.68),
                  small.animate.set_fill(CORAL).set_stroke(width=5.5),
                  *(piece.animate.set_fill(mute(color)).set_stroke(width=2.7)
                    for piece, color in zip(matches, match_colors)),
                  run_time=1.07)
        self.at("though reactions vary")
        self.play(small.animate.set_stroke(width=2.7),
                  *(piece.animate.set_fill(color) for piece, color in zip(matches, match_colors)), run_time=1.12)
        self.finish()


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        left, right, screen = tabletop()
        close = mat(close=True)
        previous = paper_set(0, 1.24)
        old_score = heading("1 of 5 missed")
        on_table(self, close, previous, old_score)

        self.at("A mismatch can reflect")
        self.play(FadeOut(old_score), Transform(close, left), Transform(previous, paper_set(LEFT_SEAT)),
                  FadeIn(right), FadeIn(screen), run_time=1.48)
        self.at("unclear clue")
        tip = previous[1]
        self.play(tip.animate.shift(LEFT * 0.36), run_time=0.80)
        self.at("a different reading")
        self.play(Rotate(tip, -PI / 2, about_point=tip.get_center()), run_time=0.83)
        self.at("a simple slip")
        self.play(Transform(tip, paper_set(LEFT_SEAT)[1]), run_time=1.28)

        self.at("Sharing a picture takes")
        self.play(FadeOut(previous), run_time=1.27)
        self.at("true facts")
        other = paper_set(RIGHT_SEAT)
        self.play(land(other[:2], height=0.55), run_time=2.05)
        self.at("specific words")
        self.play(land(other[2:4], height=0.58), run_time=1.37)
        self.at("checking questions")
        query = bubble("Top end or bottom end?", RIGHT_SEAT - 0.38)
        self.play(FadeIn(query), run_time=0.75)
        self.at("visible clues")
        self.play(FadeOut(query), FadeIn(other[4], shift=UP * 0.90), run_time=1.64)

        self.at("Set up the divider")
        self.play(screen[0].animate.set_fill("#E0B486"), run_time=0.88)
        self.at("five shapes to test")
        self.play(FadeOut(other), run_time=0.68)
        self.at("four rounds together")
        rounds = VGroup(*(Dot(pt(x, MAT_Y), radius=0.24, color=BLUE, stroke_color=INK, stroke_width=3.5)
                          for x in (1.63, 2.76, 3.89, 5.02)))
        self.play(LaggedStart(*(GrowFromCenter(mark) for mark in rounds), lag_ratio=0.52), run_time=1.70)
        self.finish()


class S12End(EndCard):
    LINE = "Specific clues help partners build matching pictures from true words."
