"""The same paper-ball lane carries the experiment from claim to repeat test.

White is plain paper, gold marks the star, amber is the basket, blue is
the shared setup and turn order, red shows possible bias, and teal is the tally.
"""
from bp_parts import *
from bp_style import EndCard

AMBER = "#F2AB5B"
SLATE = "#394657"
WALL = "#1A2331"
PAPER = "#F7F5EF"
CREASE = "#ABB7C6"
INK = "#18232F"
TEAL_BOARD = "#172F39"

PLAIN_HOME = np.array([-3.88, -1.78, 0.0])
STAR_HOME = np.array([-2.62, -1.78, 0.0])
LINE_X = -1.92
ONE_STEP_X = 0.35
RIM_X = 4.80
RIM_Y = -0.67
BALL_RADIUS = 0.43
QUESTION = "Can expecting luck shift the score?"
CHOICES = ("Yes", "No")
QUESTION_STYLE = dict(y=2.45, size=43, chip_size=30)

TALLY_X = -4.24
TALLY_Y = 1.76


def p(x, y):
    return np.array([x, y, 0.0])


def star_mark(radius=0.22):
    return Star(
        n=5, outer_radius=radius, inner_radius=0.47 * radius,
        fill_color=GOLD, fill_opacity=1, stroke_color="#785519", stroke_width=2,
    )


def paper_ball(pos, starred=False):
    angles = np.arange(12) * TAU / 12 + 0.08
    r = BALL_RADIUS * np.array([1.01, 0.94, 1.04, 0.95, 1.0, 0.93, 1.08, 0.96, 1.02, 0.96, 1.05, 0.92])
    edge = Polygon(
        *[p(a * np.cos(t), a * np.sin(t)) for a, t in zip(r, angles)],
        stroke_color=CREASE, stroke_width=2.6, fill_color=PAPER, fill_opacity=1,
    )
    folds = VGroup(
        VMobject().set_points_as_corners([p(-0.34, 0.02), p(-0.21, 0.19), p(-0.28, 0.31)]),
        VMobject().set_points_as_corners([p(0.20, -0.30), p(0.29, -0.13), p(0.37, -0.08)]),
        VMobject().set_points_as_corners([p(-0.23, -0.25), p(-0.11, -0.29), p(-0.06, -0.38)]),
    ).set_stroke(CREASE, width=2.1)
    ball = VGroup(edge, folds)
    ball.mark = star_mark()
    if starred:
        ball.add(ball.mark)
    return ball.move_to(pos)


def scrap(pos, starred=False):
    page = Polygon(
        p(-0.56, -0.66), p(0.56, -0.66), p(0.56, 0.40),
        p(0.30, 0.66), p(-0.56, 0.66),
        fill_color=PAPER, fill_opacity=1, stroke_color=CREASE, stroke_width=2.4,
    )
    corner = Polygon(p(0.30, 0.66), p(0.30, 0.40), p(0.56, 0.40),
                     fill_color=CREASE, fill_opacity=1, stroke_width=0)
    sheet = VGroup(page, corner).move_to(pos)
    sheet.mark = star_mark(0.30).move_to(sheet)
    if starred:
        sheet.add(sheet.mark)
    return sheet


def basket():
    back = Ellipse(width=2.84, height=0.77, stroke_color=AMBER,
                   stroke_width=5, fill_color="#623F29", fill_opacity=1).move_to(p(RIM_X, RIM_Y))
    front = VMobject().set_points_as_corners([
        p(3.40, -0.67), p(3.78, -2.43), p(4.04, -2.59),
        p(5.56, -2.59), p(5.82, -2.43), p(6.20, -0.67),
    ])
    front.append_points(CubicBezier(p(6.20, -0.67), p(5.92, -1.19),
                                   p(3.68, -1.19), p(3.40, -0.67)).get_points())
    front.set_fill("#A76034", 1).set_stroke(AMBER, 4)
    rim = CubicBezier(p(3.40, -0.67), p(3.68, -1.19), p(5.92, -1.19), p(6.20, -0.67),
                     stroke_color=AMBER, stroke_width=7)
    ribs = VGroup(*[
        Line(p(x, -1.13), p(RIM_X + (x - RIM_X) * 0.78, -2.30), color=AMBER, stroke_width=2)
        for x in (3.93, 4.35, 4.80, 5.25, 5.67)
    ]).set_stroke(opacity=0.43)
    bands = VGroup(*[
        CubicBezier(p(3.63 + i * 0.055, y), p(4.26, y - 0.20),
                    p(5.34, y - 0.20), p(5.97 - i * 0.055, y), stroke_color=AMBER, stroke_width=2)
        for i, y in enumerate((-1.47, -1.82, -2.15))
    ]).set_stroke(opacity=0.50)
    return VGroup(VGroup(back).set_z_index(1), VGroup(front, ribs, bands, rim).set_z_index(4))


def floor_tape(x=LINE_X, color=BLUE):
    return Polygon(
        p(x - 0.11, -2.52), p(x + 0.14, -2.52), p(x + 0.63, -0.90), p(x + 0.43, -0.90),
        fill_color=color, fill_opacity=0.91, stroke_width=0,
    )


def line_label(x=LINE_X, wording="shared line: 2 steps"):
    return place_label(T(wording, 30, BLUE), floor_tape(x), dirs=(DOWN,), buff=0.25)


def distance_steps():
    """Show the two equal distances measured back from the basket to the tape."""
    steps = VGroup()
    for step, x in enumerate((2.19, -0.24), start=1):
        strip = RoundedRectangle(width=2.31, height=0.47, corner_radius=0.10,
                                 fill_color=BLUE, fill_opacity=1, stroke_width=0).move_to(p(x, -2.28))
        steps.add(VGroup(strip, M(str(step), 29, INK).move_to(strip)))
    return steps


def lane(tape=True, tag=True):
    wall = RoundedRectangle(width=13.32, height=6.21, corner_radius=0.24,
                            fill_color=WALL, fill_opacity=1, stroke_width=0).move_to(p(0, -0.13))
    floor = Polygon(
        p(-6.60, -3.30), p(6.60, -3.30), p(6.60, -0.48), p(5.87, 0.19), p(-6.60, 0.19),
        fill_color=SLATE, fill_opacity=1, stroke_width=0,
    )
    baseboard = Line(p(-1.66, 0.20), p(5.87, 0.20), stroke_color="#586473", stroke_width=2)
    corner = Line(p(5.87, 0.20), p(6.60, -0.48), stroke_color="#586473", stroke_width=2)
    skirting = Line(p(5.87, 0.20), p(5.87, 2.60), stroke_color="#303B4A", stroke_width=2)
    rug_edge = Line(p(-6.45, -3.27), p(4.38, -3.27), stroke_color="#667484", stroke_width=1.7)
    basket_shadow = Ellipse(width=3.23, height=0.44, fill_color=INK,
                            fill_opacity=0.64, stroke_width=0).move_to(p(RIM_X, -2.52))
    room = VGroup(wall, floor, baseboard, corner, skirting, rug_edge, basket_shadow).set_z_index(-5)
    room.add(basket())
    room.tape = floor_tape()
    room.line_label = line_label()
    if tape:
        room.add(room.tape, room.line_label)
    if tag:
        room.add(scope_tag("schematic", size=26, color=TEXT))
    return room


def arc_path(start, end, lift):
    """Schematic flight interpolated through a quadratic, with lift above the endpoint chord."""
    return ParametricFunction(
        lambda t: interpolate(start, end, t) + UP * (4 * lift * t * (1 - t)),
        t_range=(0, 1, 0.025),
    )


def toss(scene, ball, outcome, seconds=1.8, starred=False, lift=2.25, settling=None):
    """Move the same ball through a shot and reset it for the next attempt."""
    home = ball.get_center().copy()
    score = outcome in ("in", "rim-in")
    rim_contact = outcome.startswith("rim")
    contact = p(3.53 if rim_contact else RIM_X, RIM_Y + 0.43)
    path = arc_path(home, contact, lift)
    guide = path.copy().set_stroke(GOLD if starred else PAPER, width=3.2, opacity=0.56)
    ball.set_z_index(3)
    scene.play(MoveAlongPath(ball, path, rate_func=linear), Create(guide, rate_func=linear),
               run_time=seconds * 0.52)
    landing = p(RIM_X, -1.94) if score else p(2.15, -2.25)
    after = arc_path(contact, landing, 0.63 if rim_contact else 0.12)
    scene.play(MoveAlongPath(ball, after, rate_func=linear), FadeOut(guide),
               run_time=seconds * 0.31)
    motions = [FadeOut(ball)]
    if settling is not None:
        motions.append(settling)
    scene.play(*motions, run_time=seconds * 0.17)
    ball.move_to(home)
    return ball


def restore_ball(scene, ball, seconds=0.25):
    scene.play(FadeIn(ball), run_time=seconds)


def scorecard(names=("Plain", "Star"), order=None, x=TALLY_X, y=TALLY_Y):
    board = RoundedRectangle(
        width=4.70, height=3.00, corner_radius=0.22, stroke_color=TEAL,
        stroke_width=2.8, fill_color=TEAL_BOARD, fill_opacity=1,
    ).move_to(p(x, y))
    title = T("Tally", 36, TEAL, weight=SEMIBOLD).move_to(p(x, y + 1.04))
    rule = Line(p(x - 2.05, y + 0.68), p(x + 2.05, y + 0.68), color=TEAL, stroke_width=2.3)
    divider = Line(p(x, y + 0.52), p(x, y - 1.23), color=TEAL, stroke_width=2).set_opacity(0.65)
    labels = VGroup(*[
        fit_text(name, max_w=1.81, size=32, min_size=28, color=color, max_lines=1).move_to(p(x + dx, y + 0.40))
        for name, color, dx in zip(names, (PAPER, GOLD if names[1] == "Star" else PAPER), (-1.09, 1.09))
    ])
    card = VGroup(board, title, rule, divider, labels)
    card.x, card.y = x, y
    if order is not None:
        for row, results in enumerate(order):
            for col, result in enumerate(results):
                card.add(tally_result(card, col, row, result))
    return card


def tally_result(card, col, row, text):
    scored = text == "In"
    cell = RoundedRectangle(width=1.65, height=0.48, corner_radius=0.10, stroke_width=0,
                            fill_color=TEAL if scored else "#465668", fill_opacity=1)
    cell.move_to(p(card.x + (-1.09, 1.09)[col], card.y - 0.25 - 0.61 * row))
    word = T(text, 30, INK if scored else TEXT, weight=SEMIBOLD).move_to(cell)
    return VGroup(cell, word)


def round_badge(wording):
    return boxed_label(wording, BLUE, size=31, pad=0.23).move_to(p(1.03, 2.77))


def math_panel(width, height, at):
    panel = RoundedRectangle(width=width, height=height, corner_radius=0.22, stroke_color=TEAL,
                             stroke_width=2.8, fill_color="#244F5B", fill_opacity=1)
    return panel.move_to(at)


def trajectory_arrow(start, end, lift, spread, color, opacity=1):
    path = arc_path(start, end, lift)
    samples = np.array([path.point_from_proportion(t) for t in np.linspace(0, 0.93, 42)])
    tangent = np.gradient(samples, axis=0)
    normal = np.stack((-tangent[:, 1], tangent[:, 0], np.zeros(len(tangent))), axis=1)
    normal /= np.linalg.norm(normal, axis=1)[:, None]
    offset = normal * np.linspace(0.04, spread, len(samples))[:, None]
    wing = 1.85 * offset[-1]
    vertices = [*(samples + offset), samples[-1] + wing, end, samples[-1] - wing,
                *(samples - offset)[::-1]]
    return Polygon(*vertices, fill_color=color, fill_opacity=opacity, stroke_width=0)


def emphasis(scene, shape, color=BLUE, seconds=1.10, buff=0.17):
    scene.play(Circumscribe(shape, color=color, buff=buff, time_width=0.8, fade_out=True),
               run_time=seconds)


def check_badge(label, pos):
    check = VMobject().set_points_as_corners([p(-0.17, 0), p(-0.04, -0.14), p(0.20, 0.16)])
    check.set_stroke(BLUE, width=5)
    text = T(label, 30, BLUE, weight=SEMIBOLD)
    return VGroup(check, text).arrange(RIGHT, buff=0.20).move_to(pos)


def choice_card():
    card = question_card(QUESTION, CHOICES, **QUESTION_STYLE)
    for option in card.chips:
        option[0].stretch_to_fit_width(1.85).stretch_to_fit_height(0.80)
        option[0].set_fill("#46596D", opacity=1)
    card.chips.arrange(RIGHT, buff=0.38).next_to(card.question, DOWN, buff=0.32)
    return card


def predict_world():
    return VGroup(lane(), paper_ball(PLAIN_HOME), paper_ball(STAR_HOME, True))


def opaque_cup(x, name):
    y = -1.68
    back = Ellipse(width=1.10, height=0.39, fill_color=INK, fill_opacity=1,
                   stroke_color=BLUE, stroke_width=3).move_to(p(x, y + 0.61)).set_z_index(2)
    body = VMobject().set_points_as_corners([
        p(x - 0.55, y + 0.61), p(x - 0.39, y - 0.47), p(x - 0.28, y - 0.54),
        p(x + 0.28, y - 0.54), p(x + 0.39, y - 0.47), p(x + 0.55, y + 0.61),
    ])
    rim = CubicBezier(p(x + 0.55, y + 0.61), p(x + 0.44, y + 0.37),
                     p(x - 0.44, y + 0.37), p(x - 0.55, y + 0.61))
    body.append_points(rim.get_points())
    body.set_fill("#286786", 1).set_stroke(BLUE, 3.2).set_z_index(4)
    name = T(name, 28, TEXT, weight=SEMIBOLD).move_to(p(x, y - 1.11))
    return VGroup(back, body, name)


def thrower():
    """Side-on shoulder and profile, with room for both release heights."""
    shoulder = p(-3.84, -0.57)
    body = Polygon(p(-4.69, -2.52), p(-4.55, -1.09), p(-4.44, -0.55),
                   p(-4.22, -0.36), p(-3.80, -0.36), p(-3.59, -0.66), p(-3.48, -2.52),
                   fill_color="#32617B", fill_opacity=1, stroke_color=BLUE, stroke_width=2.4)
    head = Circle(radius=0.38, stroke_color="#E8BF9F", stroke_width=2.4,
                  fill_color="#C99976", fill_opacity=1).move_to(p(-4.05, 0.05))
    nose = Polygon(p(-3.72, 0.12), p(-3.59, 0.01), p(-3.75, -0.04),
                   fill_color="#C99976", fill_opacity=1, stroke_width=0)
    return VGroup(body, head, nose), shoulder


def throwing_arm(shoulder, elbow, palm):
    upper = Line(shoulder, elbow, stroke_color=BLUE, stroke_width=15)
    forearm = Line(elbow, palm, stroke_color="#E5BA97", stroke_width=12)
    hand = Dot(palm, radius=0.115, color="#E5BA97")
    return VGroup(upper, forearm, hand).set_z_index(2)


class S00Hook(SpokenScene):
    def construct(self):
        room = lane(tape=False)
        plain = paper_ball(PLAIN_HOME)
        starred = paper_ball(p(-0.65, 0.81), True)
        self.add(room, plain, starred)
        self.at("does drawing")
        toss(self, starred, "in", seconds=2.60, starred=True, lift=1.20)

        self.at("lands a basket", lead=0.26)
        self.play(Flash(p(RIM_X, RIM_Y), color=AMBER, flash_radius=0.55, line_length=0.18, num_lines=6),
                  run_time=0.87)
        starred.move_to(STAR_HOME)
        restore_ball(self, starred, 0.36)
        self.at("is lucky", lead=0.22)
        question = T("?", 88, GOLD, font=TITLE_FONT).move_to(p(RIM_X, 1.09))
        self.play(Indicate(starred.mark, color=YELLOW, scale_factor=1.25), run_time=0.67)
        self.play(FadeIn(question, shift=UP * 0.34), run_time=0.57)

        self.at("a claim is")
        claim = T("“The star helps it score”", 43, TEXT, weight=SEMIBOLD).move_to(p(-1.98, 2.18))
        self.play(FadeIn(claim), run_time=0.87)
        self.at("test it instead")
        self.play(FadeOut(claim), FadeOut(question), run_time=0.55)
        emphasis(self, VGroup(plain, starred), GOLD, seconds=0.92)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Turning a Claim Into a Fair Test"
    LESSON = "Fair Test of a Claim"

    def construct(self):
        self.add(lane(tape=False, tag=False), paper_ball(PLAIN_HOME), paper_ball(STAR_HOME, True))
        title = fit_text(self.TITLE, max_w=11.8, size=58, min_size=50, max_lines=2, font=TITLE_FONT)
        title.move_to(p(-0.28, 1.53))
        rule = Line(p(-1.39, 0.82), p(0.83, 0.82), color=GOLD, stroke_width=4.2)
        self.play(FadeIn(title), GrowFromCenter(rule), run_time=0.44)
        self.wait(1.56)


class S02OneFeature(SpokenScene):
    def construct(self):
        room = lane(tape=False)
        plain, starred = paper_ball(PLAIN_HOME), paper_ball(STAR_HOME, True)
        self.add(room, plain, starred)
        sheets = VGroup(scrap(p(-4.65, -0.83)), scrap(p(-2.73, -0.83)))
        self.at("testing a claim")
        self.play(ReplacementTransform(VGroup(plain, starred), sheets), run_time=1.18)
        self.at("changing one feature", lead=0.10)
        mark = sheets[1].mark.move_to(sheets[1])
        self.play(DrawBorderThenFill(mark), run_time=1.00)
        self.remove(mark)
        sheets[1].add(mark)

        self.at("crumple equal", lead=0.24)
        pair = VGroup(paper_ball(p(-4.65, -1.76)), paper_ball(p(-2.73, -1.76), True))
        self.play(ReplacementTransform(sheets, pair), run_time=1.24)
        near, far = floor_tape(ONE_STEP_X, RED), floor_tape(-4.22, RED)
        unfair = T("unfair distance gap", 34, RED, weight=SEMIBOLD).move_to(p(-1.55, 1.61))
        gap_labels = VGroup(
            line_label(-4.22, "3 steps").set_color(RED),
            line_label(ONE_STEP_X, "1 step").set_color(RED),
        )
        self.at("put both behind", lead=1.48)
        self.play(GrowFromCenter(near), GrowFromCenter(far), run_time=0.28)
        self.play(FadeIn(unfair), FadeIn(gap_labels), run_time=0.27)
        self.wait(1.20)
        self.play(FadeOut(unfair), FadeOut(gap_labels), Uncreate(near), Uncreate(far), run_time=0.36)
        self.play(GrowFromCenter(room.tape), run_time=0.35)
        self.play(pair[0].animate.move_to(PLAIN_HOME), pair[1].animate.move_to(STAR_HOME), run_time=0.45)
        self.at("two steps back", lead=0.02)
        self.play(FadeIn(room.line_label), run_time=0.44)
        steps = distance_steps()
        self.play(FadeIn(steps[0]), run_time=0.47)
        self.at("neither ball", lead=0.31)
        self.play(FadeIn(steps[1]), run_time=0.49)
        self.at("small crumpling")
        self.play(FadeOut(steps), pair[0].animate.scale(1.9).move_to(p(-4.79, 0.98)),
                  pair[1].animate.scale(1.9).move_to(p(-2.57, 0.98)), run_time=0.82)
        self.at("or throwing differences", lead=-0.06)
        self.play(pair[0].animate.stretch(0.89, 0), pair[1].animate.rotate(-0.12), run_time=0.86)
        self.at("can still remain", lead=-0.15)
        self.play(Transform(pair[0], paper_ball(PLAIN_HOME)),
                  Transform(pair[1], paper_ball(STAR_HOME, True)), run_time=0.90)
        self.finish()


class S03CountRounds(SpokenScene):
    def construct(self):
        room = lane()
        plain, starred = paper_ball(PLAIN_HOME), paper_ball(STAR_HOME, True)
        self.add(room, plain, starred)
        self.at("matching the line")
        emphasis(self, room.tape, seconds=1.05, buff=0.09)
        self.at("one lucky bounce", lead=0.87)
        toss(self, starred, "rim-in", seconds=2.28, starred=True)
        restore_ball(self, starred, 0.23)

        table = scorecard()
        self.at("toss each ball", lead=0.48)
        self.play(FadeIn(table, shift=RIGHT * 0.24), run_time=0.38)
        toss(self, plain, "in", seconds=1.20, lift=1.86)
        restore_ball(self, plain, 0.17)
        toss(self, starred, "rim-out", seconds=1.23, starred=True, lift=1.89)
        restore_ball(self, starred, 0.17)

        batch_back = math_panel(4.60, 1.93, p(0.96, 2.38))
        batch = paired_round_marks(10, p(0.96, 2.07), rows=2)
        self.play(FadeIn(batch_back), run_time=0.34)
        self.play(reveal_pairs(batch), run_time=0.89)
        tries = T("10 tries each", 33, TEXT, weight=SEMIBOLD).move_to(p(0.96, 2.80))
        self.at("10 tries each", lead=0.12)
        self.play(FadeIn(tries), run_time=0.65)
        self.at("10 rounds times", lead=0.44)
        self.play(FadeOut(tries), FadeOut(batch), FadeOut(batch_back), run_time=0.30)
        terms = VGroup(
            T("10 rounds", 32, BLUE, weight=SEMIBOLD),
            T("× 2 tosses per round", 32, TEXT),
            T("= 20 tosses", 32, TEAL, weight=SEMIBOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.23).move_to(p(1.36, 2.05))
        calculation = math_panel(5.67, 2.52, p(1.38, 2.05))
        result_fill = RoundedRectangle(width=4.73, height=0.55, corner_radius=0.10,
                                       fill_color=TEAL, fill_opacity=1, stroke_width=0)
        result_fill.move_to(p(1.38, terms[2].get_y()))
        terms[2].set_color(INK)
        self.play(FadeIn(calculation), FadeIn(terms[0]), run_time=0.43)
        self.at("2 tosses per", lead=0.04)
        self.play(FadeIn(terms[1]), run_time=0.46)
        self.at("20 tosses", lead=0.02)
        self.play(GrowFromCenter(result_fill), FadeIn(terms[2]), run_time=0.51)
        self.at("mark each in")
        self.play(FadeOut(terms), FadeOut(result_fill), FadeOut(calculation), run_time=0.25)
        self.play(FadeIn(tally_result(table, 0, 0, "In")), run_time=0.42)
        self.play(FadeIn(tally_result(table, 1, 0, "Miss")), run_time=0.47)
        self.finish()


class S04OrderEffect(SpokenScene):
    def construct(self):
        room = lane()
        plain, starred = paper_ball(PLAIN_HOME), paper_ball(STAR_HOME, True)
        table = scorecard(order=(("In", "Miss"),))
        self.add(room, plain, starred, table)
        self.at("throw order can", lead=0.60)
        earlier = trajectory_arrow(p(-0.37, -1.69), p(4.73, -0.26), 1.34, 0.14, PAPER, opacity=0.74)
        self.play(DrawBorderThenFill(earlier), run_time=1.54)
        start, end = p(-0.46, -0.76), p(4.73, 0.10)
        warm = trajectory_arrow(start, end, 1.99, 0.17, RED)
        tired = trajectory_arrow(start, end + DOWN * 0.41, 0.86, 0.17, RED)
        smaller = trajectory_arrow(start, end + DOWN * 0.31, 1.20, 0.09, RED)

        self.at("warm up aim", lead=0.34)
        self.play(DrawBorderThenFill(warm), run_time=1.16)
        self.at("tire an arm", lead=-0.12)
        self.play(Transform(warm, tired), run_time=1.24)
        self.at("later throws", lead=-0.45)
        self.play(warm.animate.set_fill(opacity=0.72), run_time=0.91)
        self.at("order effect", lead=0.17)
        tag = boxed_label("order effect", RED, size=34, pad=0.25).move_to(p(1.47, 1.85))
        tag.box.set_fill("#68353A", 1)
        self.play(FadeIn(tag), run_time=0.59)

        self.at("switch which ball", lead=0.20)
        self.play(FadeOut(tag), run_time=0.30)
        odd, even = round_badge("Round 1 · odd: plain first"), round_badge("Round 2 · even: star first")
        start_at = p(-2.25, -0.64)
        self.play(FadeIn(odd), MoveAlongPath(plain, arc_path(PLAIN_HOME, start_at, 0.70)), run_time=0.94)
        self.play(MoveAlongPath(plain, arc_path(start_at, PLAIN_HOME, 0.70)), run_time=0.52)
        self.at("sharing early", lead=0.82)
        self.play(swap(odd, even, run_time=0.65), starred.animate.move_to(start_at), run_time=0.74)
        self.play(starred.animate.move_to(STAR_HOME), run_time=0.81)
        self.at("can reduce the", lead=0.40)
        self.play(Transform(warm, smaller), run_time=1.06)
        self.play(FadeOut(earlier), FadeOut(warm), run_time=0.58)
        self.finish()


class S05GuidingIdea(SpokenScene):
    def construct(self):
        room = lane()
        table = scorecard(order=(("In", "Miss"),))
        turn = round_badge("Round 2 · even: star first")
        plain, starred = paper_ball(PLAIN_HOME), paper_ball(STAR_HOME, True)
        self.add(room, table, turn, plain, starred)
        self.at("put those habits")
        emphasis(self, VGroup(plain, starred), GOLD, seconds=1.36)

        self.at("a fair test", lead=0.27)
        star_result = tally_result(table, 1, 1, "In")
        plain_result = tally_result(table, 0, 1, "Miss")
        toss(self, starred, "in", starred=True, seconds=1.79, settling=FadeIn(star_result))
        restore_ball(self, starred, 0.21)
        self.at("changing one feature", lead=-0.18)
        self.play(Indicate(starred.mark, color=YELLOW, scale_factor=1.25), run_time=0.75)
        self.at("holding everything else", lead=0.32)
        one = check_badge("one line", p(0.55, 1.73))
        self.play(FadeIn(one), run_time=0.38)
        emphasis(self, room.tape, seconds=1.08, buff=0.09)

        self.at("counting repeated tries", lead=0.22)
        self.play(FadeOut(one), run_time=0.20)
        toss(self, plain, "rim-out", seconds=1.48,
             settling=FadeIn(plain_result))
        restore_ball(self, plain, 0.20)
        count = check_badge("repeated counts", p(0.22, 1.73))
        self.play(FadeIn(count), run_time=0.36)

        self.at("uneven distance", lead=0.40)
        steps = distance_steps()
        self.play(LaggedStart(*[FadeIn(step) for step in steps], lag_ratio=0.40), run_time=0.90)
        self.at("lucky bounces", lead=0.48)
        self.play(FadeOut(steps), FadeOut(count), run_time=0.32)
        toss(self, starred, "rim-out", starred=True, seconds=1.20, lift=1.68)
        restore_ball(self, starred, 0.22)
        self.at("lopsided order", lead=0.27)
        alternating = check_badge("alternating order", p(1.05, 1.74))
        self.play(FadeIn(alternating), run_time=0.45)
        emphasis(self, turn, seconds=0.75, buff=0.12)
        self.play(FadeOut(alternating), FadeOut(turn), FadeOut(table),
                  FadeOut(star_result), FadeOut(plain_result), run_time=0.34)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        world = predict_world()
        _, plain, starred = world
        self.add(world)
        self.at("one detail stays")
        close_plain = paper_ball(p(-4.88, 1.63)).scale(2.18)
        close_star = paper_ball(p(-2.36, 1.63), True).scale(2.18)
        self.play(Transform(plain, close_plain), Transform(starred, close_star), run_time=1.56)

        self.at("both balls match", lead=0.15)
        self.play(Transform(plain, paper_ball(PLAIN_HOME)),
                  Transform(starred, paper_ball(STAR_HOME, True)), run_time=0.91)
        self.at("line is shared", lead=0.10)
        steps = distance_steps()
        self.play(FadeIn(steps), run_time=0.69)
        self.at("turns alternate", lead=0.04)
        turn = round_badge("Plain first → star first")
        self.play(FadeOut(steps), FadeIn(turn), run_time=0.54)

        self.at("your child can", lead=0.08)
        the_star = paper_ball(p(-3.63, 1.43), True).scale(2.48)
        self.play(FadeOut(turn), Transform(starred, the_star), run_time=1.02)
        self.at("has the star", lead=0.05)
        self.play(Indicate(starred.mark, color=YELLOW, scale_factor=1.19), run_time=0.83)
        card = choice_card()
        self.at("could expecting", lead=0.29)
        self.play(Transform(starred, paper_ball(STAR_HOME, True)), FadeIn(card.question), run_time=0.61)
        self.at("shift the score", lead=-0.84)
        self.play(FadeIn(card.chips), run_time=0.82)
        self.finish()


class S07PredictPause(PredictPause):
    QUESTION = QUESTION
    OPTIONS = CHOICES
    SECONDS = 4.5

    def construct(self):
        self.add(predict_world(), choice_card())
        self.wait(self.SECONDS)


class S08RevealNopeek(SpokenScene):
    def construct(self):
        world, card = predict_world(), choice_card()
        _, plain, starred = world
        self.add(world, card)
        self.at("yes")
        yes = card.chips[0]
        self.play(yes[0].animate.set_fill(BLUE, opacity=1).set_stroke(BLUE), 
                  yes[1].animate.set_color(INK), run_time=0.20, rate_func=linear)

        self.at("expecting luck", lead=0.21)
        person, shoulder = thrower()
        person.shift(LEFT * 0.52)
        shoulder = shoulder + LEFT * 0.52
        arm = throwing_arm(shoulder, p(-3.51, -1.24), p(-2.92, -1.46))
        aim = DashedLine(p(-1.92, -1.49), p(RIM_X, RIM_Y - 0.08), color=BLUE,
                         dash_length=0.21, stroke_width=3.1).set_stroke(opacity=0.72)
        self.play(FadeOut(plain), run_time=0.21)
        self.play(FadeIn(person), FadeIn(arm), starred.animate.move_to(p(-2.46, -1.41)), run_time=0.62)
        self.play(Create(aim), run_time=1.12)
        self.play(FadeOut(aim), FadeOut(person), FadeOut(arm), starred.animate.move_to(STAR_HOME), run_time=0.56)
        restore_ball(self, plain, 0.21)

        self.at("for ages 8", lead=0.24)
        self.play(FadeOut(card), run_time=0.31)
        sheets = VGroup(scrap(p(-4.65, -0.74)), scrap(p(-2.78, -0.74)))
        self.play(ReplacementTransform(VGroup(plain, starred), sheets), run_time=0.92)
        self.at("hide the star", lead=0.23)
        mark = sheets[1].mark.move_to(sheets[1])
        self.play(DrawBorderThenFill(mark), run_time=0.57)
        sheet_center = sheets[1].get_center()
        flap = Polygon(p(0, -0.66), p(0.56, -0.66), p(0.56, 0.40), p(0.30, 0.66),
                       p(0, 0.66), fill_color=CREASE, fill_opacity=1, stroke_width=0).shift(sheet_center)
        self.play(FadeIn(flap), run_time=0.27)
        self.play(Rotate(flap, PI, axis=UP, about_point=sheet_center), run_time=0.66)
        self.remove(mark)
        self.add(VGroup(sheets, flap))
        a, b = paper_ball(PLAIN_HOME), paper_ball(STAR_HOME)
        self.play(ReplacementTransform(VGroup(sheets, flap), VGroup(a, b)), run_time=0.66)

        self.at("matching cups", lead=0.52)
        cup_x = (-5.55, -4.19)
        cup_a, cup_b = opaque_cup(cup_x[0], "Cup A"), opaque_cup(cup_x[1], "Cup B")
        cups = VGroup(cup_a, cup_b)
        homes = tuple(p(x, -1.35) for x in cup_x)
        a.set_z_index(3)
        b.set_z_index(3)
        self.play(FadeIn(cups, shift=RIGHT * 0.43), run_time=0.64)
        self.play(MoveAlongPath(a, arc_path(a.get_center(), homes[0], 0.99)),
                  MoveAlongPath(b, arc_path(b.get_center(), homes[1], 0.99)), run_time=1.00)
        self.remove(a, b)

        self.at("return balls to", lead=0.47)
        tally = scorecard(("Cup A", "Cup B"))
        self.play(FadeIn(tally), run_time=0.40)
        for i, (ball, home) in enumerate(zip((a, b), homes)):
            ready = p(-2.55, -0.99)
            self.add(ball.move_to(home))
            self.play(MoveAlongPath(ball, arc_path(home, ready, 0.88)), run_time=0.39)
            toss(self, ball, ("rim-out", "in")[i], seconds=1.02, lift=1.55,
                 settling=FadeIn(tally_result(tally, i, 0, ("Miss", "In")[i])))
            returned = p(-2.55, -0.99)
            self.add(ball.move_to(returned))
            self.play(MoveAlongPath(ball, arc_path(returned, home, 0.89)), run_time=0.43)
            self.remove(ball)

        self.at("reveal the star", lead=0.04)
        self.play(cup_b[1].animate.shift(UP * 0.74), cup_b[0].animate.shift(UP * 0.74), run_time=0.76)
        hidden = star_mark(0.34).move_to(p(cup_x[1], -2.19))
        self.play(DrawBorderThenFill(hidden), run_time=0.65)
        self.at("only you know", lead=0.62)
        background = math_panel(3.80, 0.85, p(0.53, 2.64))
        tag = VGroup(background, T("no-peek test", 34, TEXT, weight=SEMIBOLD).move_to(background))
        self.play(FadeIn(tag), run_time=0.58)
        self.finish()


def score_plot():
    board = RoundedRectangle(width=4.91, height=3.52, corner_radius=0.22,
                             stroke_color=TEAL, stroke_width=2.8, fill_color=TEAL_BOARD, fill_opacity=1)
    board.move_to(p(TALLY_X, 1.76)).set_z_index(-1)
    plot = Plot(box=(-5.94, -2.21, 0.58, 2.68), xr=(0, 3), yr=(0, 10),
                xticks=((0.82, "A"), (2.12, "B")), yticks=(0, 5, 10), color=TEXT, size=28, stroke=2.1)
    label = T("made-up counts", 37, TEAL, weight=SEMIBOLD).move_to(p(-4.11, 3.17))
    bars, values = VGroup(), VGroup()
    for x, count in ((0.82, 6), (2.12, 5)):
        base, top = plot.pt(x, 0), plot.pt(x, count)
        bars.add(Rectangle(width=0.92, height=top[1] - base[1], stroke_width=0,
                           fill_color=TEAL, fill_opacity=1).move_to((base + top) * 0.5))
        values.add(M(str(count), 32, TEXT).next_to(top, UP, buff=0.12))
    return VGroup(board, plot, label), bars, values


def paired_round_marks(count, at, rows=5):
    """Each compact pair contains the same two attempts, with first throw alternating."""
    pairs = VGroup()
    for i in range(count):
        colors = (PAPER, GOLD) if i % 2 == 0 else (GOLD, PAPER)
        marks = VGroup(*[
            arc_path(p(0, 0), p(0.26, 0), 0.13).set_stroke(color, 4.2) for color in colors
        ]).arrange(RIGHT, buff=0.07)
        pairs.add(marks)
    return pairs.arrange_in_grid(rows=rows, buff=(0.23, 0.16), flow_order="dr").move_to(at)


def reveal_pairs(pairs):
    return LaggedStart(*[Succession(Create(pair[0]), Create(pair[1])) for pair in pairs], lag_ratio=0.26)


class S09CloseScores(SpokenScene):
    def construct(self):
        room = lane()
        plot, bars, numbers = score_plot()
        plain = paper_ball(PLAIN_HOME)
        self.add(room, plain)
        self.at("even careful tests")
        self.play(FadeIn(plot, shift=RIGHT * 0.17), run_time=0.82)
        self.at("6 to 5", lead=0.35)
        self.play(GrowFromEdge(bars[0], DOWN), run_time=0.40)
        self.play(FadeIn(numbers[0]), GrowFromEdge(bars[1], DOWN), run_time=0.40)
        self.play(FadeIn(numbers[1]), run_time=0.31)
        tries_back = math_panel(3.75, 0.84, p(1.01, 2.77))
        tries = VGroup(tries_back, T("10 tries each", 32, TEXT).move_to(tries_back))
        self.at("10 tries each", lead=0.18)
        self.play(FadeIn(tries), run_time=0.52)

        equation = VGroup(
            M("6", 40, BLUE), M("− 5", 40, BLUE), M("=", 40), T("1 basket", 40, weight=SEMIBOLD)
        ).arrange(RIGHT, buff=0.21).move_to(p(0.98, 2.53))
        equation_back = math_panel(5.34, 1.09, p(0.98, 2.53))
        self.at("6 minus 5", lead=0.44)
        self.play(FadeOut(tries), run_time=0.26)
        self.play(FadeIn(equation_back), FadeIn(equation[0]), run_time=0.33)
        self.at("minus 5", lead=0.10)
        self.play(FadeIn(equation[1]), run_time=0.52)
        self.at("is one basket", lead=0.08)
        self.play(FadeIn(equation[2]), run_time=0.25)
        self.play(FadeIn(equation[3]), run_time=0.40)

        self.at("similar options", lead=0.08)
        toss(self, plain, "rim-in", seconds=1.38, lift=1.68)
        restore_ball(self, plain, 0.17)
        self.at("that close by", lead=0.25)
        toss(self, plain, "rim-out", seconds=1.40, lift=1.68)
        restore_ball(self, plain, 0.18)

        self.at("10 fresh paired", lead=0.38)
        self.play(FadeOut(equation), FadeOut(equation_back), run_time=0.24)
        sheet = RoundedRectangle(width=4.54, height=2.55, corner_radius=0.21,
                                 stroke_color=TEAL, stroke_width=2.6, fill_color=TEAL_BOARD, fill_opacity=1)
        sheet.move_to(p(0.90, 2.10))
        repeat = VGroup(T("Repeat", 33, TEAL, weight=SEMIBOLD), T("10 paired rounds", 30, TEXT))
        repeat.arrange(DOWN, buff=0.12).move_to(p(0.90, 2.79))
        marks = paired_round_marks(10, p(0.90, 1.65))
        starred = paper_ball(STAR_HOME, True)
        self.play(FadeIn(VGroup(sheet, repeat)), FadeIn(starred), run_time=0.42)
        self.play(reveal_pairs(marks), run_time=2.56)
        self.finish()


def young_chart():
    board = RoundedRectangle(width=4.75, height=3.73, corner_radius=0.22,
                             stroke_color=TEAL, stroke_width=2.8, fill_color=TEAL_BOARD, fill_opacity=1)
    board.move_to(p(TALLY_X, 1.27))
    heading = T("6 paired rounds", 32, TEAL, weight=SEMIBOLD).move_to(p(TALLY_X, 2.75))
    icons = VGroup(paper_ball(p(TALLY_X - 1.02, 2.16)).scale(0.46),
                   star_mark(0.22).move_to(p(TALLY_X + 1.02, 2.16)))
    rule = Line(p(TALLY_X - 2.06, 1.91), p(TALLY_X + 2.06, 1.91), color=TEAL, stroke_width=2)
    divider = Line(p(TALLY_X, 1.83), p(TALLY_X, -0.42), color=TEAL, stroke_width=2)
    rows = VGroup(*[
        Line(p(TALLY_X - 1.98, 1.83 - r * 0.37), p(TALLY_X + 1.98, 1.83 - r * 0.37),
             color=TEAL, stroke_width=1.3).set_opacity(0.27)
        for r in range(1, 6)
    ])
    return VGroup(board, heading, icons, rule, divider, rows)


class S10SecondClaim(SpokenScene):
    def construct(self):
        room = lane()
        plain, starred = paper_ball(PLAIN_HOME), paper_ball(STAR_HOME, True)
        self.add(room, plain, starred)
        self.at("second claim", lead=0.76)
        self.play(starred.animate.move_to(p(-5.65, -2.32)), run_time=0.89)
        self.at("use the plain", lead=0.54)
        self.play(FadeOut(starred), run_time=0.35)
        person, shoulder = thrower()
        low = p(-2.75, -1.13)
        high = p(-2.85, 0.64)
        arm = throwing_arm(shoulder, p(-3.23, -1.42), p(-2.99, -1.34))
        self.play(FadeIn(person), FadeIn(arm), plain.animate.move_to(low), run_time=0.82)

        low_label = T("underhand", 35, BLUE, weight=SEMIBOLD).move_to(p(-3.90, 1.64))
        high_label = T("overhand", 35, BLUE, weight=SEMIBOLD).move_to(low_label)
        self.at("scoop underhand", lead=0.37)
        release = throwing_arm(shoulder, p(-3.30, -0.95), p(-2.78, -0.83))
        self.play(Transform(arm, release), FadeIn(low_label), plain.animate.shift(UP * 0.36), run_time=0.57)
        toss(self, plain, "in", seconds=0.92, lift=1.60)
        self.at("throw overhand", lead=0.22)
        plain.move_to(high)
        upper = throwing_arm(shoulder, p(-3.44, 0.42), p(-3.15, 0.51))
        self.play(Transform(arm, upper), swap(low_label, high_label, run_time=0.54),
                  FadeIn(plain), run_time=0.54)
        push = throwing_arm(shoulder, p(-3.23, 0.04), p(-2.80, 0.49))
        self.play(Transform(arm, push), plain.animate.shift(RIGHT * 0.20), run_time=0.28)
        toss(self, plain, "rim-out", seconds=0.91, lift=1.06)

        under = scorecard(("Underhand", "Overhand"))
        odd, even = round_badge("Odd: underhand first"), round_badge("Even: overhand first")
        self.play(FadeOut(high_label), FadeOut(person), FadeOut(arm), FadeIn(odd), run_time=0.24)
        self.play(FadeIn(under), run_time=0.28)
        self.at("your shoulder", lead=-0.73)
        self.play(swap(odd, even, run_time=0.30))
        self.at("for ages 5", lead=0.20)
        self.play(FadeOut(under), FadeOut(even), run_time=0.20)
        plain.move_to(PLAIN_HOME)
        starred.move_to(STAR_HOME)
        self.play(FadeIn(plain), FadeIn(starred), run_time=0.51)

        self.at("one large step", lead=0.39)
        closer = p(ONE_STEP_X - LINE_X, 0)
        self.play(FadeOut(room.line_label), run_time=0.27)
        self.play(room.tape.animate.shift(closer), plain.animate.shift(closer),
                  starred.animate.shift(closer), run_time=0.65)
        self.play(FadeIn(line_label(ONE_STEP_X, "1 large step")), run_time=0.37)
        self.at("six paired rounds", lead=0.29)
        chart = young_chart()
        self.play(FadeIn(chart), run_time=0.40)
        marks = VGroup()
        # Each row is one paired round. Blank cells are misses.
        for row, outcomes in enumerate(((1, 0), (0, 1), (1, 1), (0, 0), (1, 0), (0, 1))):
            for col, scored in enumerate(outcomes):
                if scored:
                    marks.add(Circle(radius=0.105, color=TEAL, stroke_width=4).move_to(
                        p(TALLY_X + (-1.02, 1.02)[col], 1.65 - row * 0.37)
                    ))
        self.at("one circle per", lead=0.21)
        self.play(LaggedStart(*[Create(mark) for mark in marks], lag_ratio=0.21), run_time=1.55)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        room = lane()
        table = scorecard()
        plain, starred = paper_ball(PLAIN_HOME), paper_ball(STAR_HOME, True)
        self.add(room, table, plain, starred)
        self.at("record each basket")
        toss(self, plain, "rim-in", seconds=1.73, lift=1.78,
             settling=FadeIn(tally_result(table, 0, 0, "In")))
        restore_ball(self, plain, 0.20)
        self.at("even when it", lead=-0.25)
        toss(self, starred, "rim-out", seconds=1.60, starred=True, lift=1.93,
             settling=FadeIn(tally_result(table, 1, 0, "Miss")))
        restore_ball(self, starred, 0.21)
        self.at("compare options", lead=-0.34)
        emphasis(self, table[4], TEAL, seconds=1.15, buff=0.14)

        self.at("hold the setup", lead=0.17)
        steps = distance_steps()
        self.play(FadeIn(steps), run_time=0.64)
        self.at("vary just one", lead=0.12)
        self.play(FadeOut(steps), Indicate(starred.mark, color=YELLOW, scale_factor=1.27), run_time=0.90)

        self.at("when repeated counts", lead=0.37)
        toss(self, starred, "in", seconds=1.68, starred=True, lift=1.93,
             settling=FadeIn(tally_result(table, 1, 1, "In")))
        restore_ball(self, starred, 0.18)
        toss(self, plain, "in", seconds=1.61, lift=1.78,
             settling=FadeIn(tally_result(table, 0, 1, "In")))
        restore_ball(self, plain, 0.19)
        self.at("a fair test", lead=0.26)
        self.play(Circumscribe(room.tape, color=BLUE, buff=0.09, fade_out=True),
                  Circumscribe(table[0], color=TEAL, buff=0.08, fade_out=True), run_time=0.93)
        self.finish()


class S12End(EndCard):
    LINE = "Change one thing, keep the rest steady, and count what happens."
