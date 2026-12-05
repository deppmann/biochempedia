"""Try, Check, Change, seen from above on a single paper tabletop."""

from bp_parts import *
from bp_style import EndCard

# Gold: target and secret slip. Blue: throws, tries and steps. Grey: No.
# Orange: Warmer. Teal: Colder. Purple: Same and the three-try batches.
TABLE = "#202A35"
PAPER = "#FFF0D0"
PAPER_EDGE = "#D9C5A1"
INK = "#26303D"
BLUE_INK = "#146589"
BLUE_WASH = "#D1EAF1"
GOLD_INK = "#594416"
GOLD_WASH = "#F5D682"
ORANGE = "#FFAA65"
PURPLE = "#A888E0"
PURPLE_INK = "#7855AB"

CELL = 1.04
BOARD = np.array([-2.69, -0.075, 0])
RAIL = 3.55
SLIP = np.array([RAIL, -1.55, 0])
FIRST, TARGET, SECOND, THIRD = "A2", "B4", "E4", "D4"
CLUES = (("Warmer", ORANGE), ("Colder", TEAL), ("Same", PURPLE))
ROUND_ONE_MISSES = ("C2", "E4", "D3")
ROUND_ONE_TARGET = "E2"
MISS_FILL = "#C5C8CD"


def point(x, y):
    return np.array([x, y, 0])


def desk(scene):
    scene.camera.background_color = TABLE


def paper(at=BOARD, width=6.45, height=6.32):
    face = RoundedRectangle(corner_radius=0.12, width=width, height=height,
                            fill_color=PAPER, fill_opacity=1,
                            stroke_color=PAPER_EDGE, stroke_width=2).move_to(at)
    shadow = face.copy().set_fill("#111820", 0.65).set_stroke(width=0)
    return VGroup(shadow.shift(point(0.09, -0.10)), face)


def cell(address):
    return point(-4.73 + CELL * (ord(address[0]) - ord("A")), 1.80 - CELL * (int(address[1]) - 1))


def grid(n=5, coordinates=True):
    left, top, _ = cell("A1") + point(-CELL / 2, CELL / 2)
    side = CELL * n
    lines, labels = VGroup(), VGroup()
    for i in range(n + 1):
        x, y = left + i * CELL, top - i * CELL
        weight = 2.6 if i in (0, n) else 1.8
        lines.add(Line(point(x, top), point(x, top - side), color=INK, stroke_width=weight),
                  Line(point(left, y), point(left + side, y), color=INK, stroke_width=weight))
    if coordinates:
        for i in range(n):
            labels.add(M(chr(ord("A") + i), 28, INK).move_to(point(left + (i + 0.5) * CELL, top + 0.34)),
                       M(str(i + 1), 28, INK).move_to(point(left - 0.32, top - (i + 0.5) * CELL)))
    return VGroup(lines, labels)


def board():
    return VGroup(paper(), grid())


def folded_slip(at=SLIP, opened=False):
    height = 1.64 if opened else 1.20
    fold_y = 0.37 if opened else 0.10
    face = RoundedRectangle(corner_radius=0.10, width=2.58, height=height,
                            fill_color="#F2CA6C", fill_opacity=1, stroke_color=GOLD,
                            stroke_width=2).move_to(at)
    flap = Polygon(at + point(-1.24, fold_y), at + point(1.24, fold_y),
                   at + point(1.24, height / 2 - 0.08), at + point(-1.24, height / 2 - 0.08),
                   fill_color=GOLD, fill_opacity=1, stroke_width=0)
    crease = Line(at + point(-1.23, fold_y), at + point(1.23, fold_y), color=GOLD_INK, stroke_width=2)
    return VGroup(face, flap, crease)


def slip_code(address, at=SLIP):
    return T(address, 34, GOLD_INK, weight=BOLD).move_to(at + DOWN * 0.18)


def note(text, y, color=TEXT, size=32, x=RAIL):
    return T(text, size, color).move_to(point(x, y))


def heading(text):
    return note(text, 2.68, GOLD, 32)


def badge(text, color, y=0.1, *, filled=False, x=RAIL, width=2.66, stroke=2.5, tint=0.09):
    tag = boxed_label(text, color, size=31, min_size=28, pad=0.14, stroke=stroke,
                      box=(width, 0.65), fill_opacity=1 if filled else tint)
    if filled:
        tag.label.set_color(TABLE)
    return tag.move_to(point(x, y))


def tile(address, fill, border=None):
    return RoundedRectangle(corner_radius=0.09, width=0.86, height=0.86,
                            fill_color=fill, fill_opacity=1, stroke_width=2.5 if border else 0,
                            stroke_color=border or fill).move_to(cell(address))


def guess(address, number, *, corner=False):
    offset = point(-0.25, 0.25) if corner else ORIGIN
    numeral = T(str(number), 32, BLUE_INK, weight=BOLD).move_to(cell(address) + offset)
    return VGroup(tile(address, BLUE_WASH), numeral).set_z_index(2)


def add_guess(scene, address, number, seconds=0.58, *, corner=False):
    mark = guess(address, number, corner=corner)
    scene.play(FadeIn(mark[0]), run_time=seconds * 0.55)
    scene.play(FadeIn(mark[1]), run_time=seconds * 0.45)
    return mark


def goal(address=TARGET):
    return tile(address, GOLD_WASH, "#B68428").set_z_index(2)


def cross(address, color="#586371", delta=ORIGIN, size=0.28):
    center = cell(address) + delta
    return VGroup(*(Line(center + point(-size, -dy), center + point(size, dy),
                         stroke_width=4, color=color) for dy in (-size, size))).set_z_index(4)


def miss_cross(address):
    return cross(address, delta=point(0.13, -0.15), size=0.16)


def route(start, end):
    """Return the grid centres for an across-first, then vertical route."""
    a, b = ord(start[0]), ord(end[0])
    c, d = int(start[1]), int(end[1])
    dx, dy = (1 if b >= a else -1), (1 if d >= c else -1)
    return ([f"{chr(x)}{c}" for x in range(a, b + dx, dx)]
            + [f"{chr(b)}{y}" for y in range(c + dy, d + dy, dy)])


def distance(start, end=TARGET):
    return len(route(start, end)) - 1


def walker(address):
    return Dot(cell(address), radius=0.10, color=BLUE_INK).set_z_index(5)


def walk(scene, marker, addresses, seconds, tally=None, *, arrows=True):
    traces = VGroup()
    for start, end in zip(addresses, addresses[1:]):
        actions = [marker.animate.move_to(cell(end))]
        if arrows:
            arrow = Arrow(cell(start), cell(end), buff=0.12, stroke_width=5, color=BLUE_INK,
                          max_tip_length_to_length_ratio=0.17).set_z_index(3)
            traces.add(arrow)
            actions.append(GrowArrow(arrow))
        if tally is not None:
            actions.append(tally.animate.increment_value(1))
        scene.play(*actions, run_time=seconds / (len(addresses) - 1), rate_func=linear)
    return traces


def formula():
    return note("Steps = across + up/down", 2.65, TEXT, 32)


def equation(text, color=BLUE, y=1.46):
    return badge(text, color, y, filled=True, width=3.78)


def tally_at(value, y=0.65):
    return counter("{:.0f} steps", value, point(RAIL, y), size=33, color=BLUE)


def previous_count(address=FIRST):
    return badge(f"{address}: {distance(address)} steps", BLUE, 1.23, filled=True, width=3.78)


def example_marks():
    return VGroup(goal(), guess(FIRST, 1, corner=True))


def basket():
    center = point(-0.56, 0.10)
    body = Polygon(center + point(-0.62, 0.42), center + point(0.62, 0.42),
                   center + point(0.40, -0.65), center + point(-0.38, -0.65),
                   stroke_color=GOLD_INK, stroke_width=3, fill_color="#F0C45E", fill_opacity=1)
    rim = Ellipse(width=1.28, height=0.29, stroke_color=GOLD_INK,
                  fill_color="#BB8730", fill_opacity=1).move_to(center + UP * 0.43)
    return VGroup(body, rim)


def throw_arc(start, end, rise):
    """A schematic parabola with specified start, landing point and rise."""
    return ParametricFunction(lambda t: interpolate(start, end, t) + UP * (4 * rise * t * (1 - t)),
                              t_range=[0, 1, 0.025])


def animate_throw(scene, ball, path):
    trail = TracedPath(ball.get_center, stroke_color=BLUE_INK, stroke_width=7)
    scene.add(trail)
    scene.play(MoveAlongPath(ball, path), rate_func=linear, run_time=1.76)
    trail.update(0).clear_updaters()
    return trail


class S00Hook(SpokenScene):
    def construct(self):
        desk(self)
        page, hoop, scope = paper(), basket(), scope_tag(size=28, color=TEXT)
        start, short, basket_rim = point(-5.42, -0.43), point(-2.48, -0.43), point(-0.56, 0.58)
        ball = Dot(start, radius=0.22, color=BLUE_INK).set_z_index(5)
        self.add(page, hoop, scope, ball)
        self.at("a tossed ball")
        first = animate_throw(self, ball, throw_arc(start, short, 2.15))
        landing = Circle(radius=0.31, color=BLUE_INK, stroke_width=2.5).move_to(short)
        self.play(Create(landing), run_time=0.44)
        self.at("how does that")
        question = boxed_label("How does the miss help?", BLUE_INK, size=34, min_size=28,
                               box=(5.46, 0.82), pad=0.17, fill_opacity=1)
        question.label.set_color(PAPER)
        question.move_to(point(-2.65, -1.72))
        self.play(FadeIn(question), run_time=0.65)
        self.at("seeing where it landed")
        gap = DoubleArrow(short + RIGHT * 0.39, point(hoop.get_left()[0] - 0.13, short[1]),
                          buff=0, color=INK, stroke_width=4, tip_length=0.13)
        self.play(GrowArrow(gap), run_time=0.83)
        self.at("throw a bit harder")
        self.play(FadeOut(VGroup(ball, gap, question)), first.animate.set_stroke(opacity=0.35), run_time=0.26)
        next_ball = Dot(start, radius=0.22, color=BLUE_INK).set_z_index(5)
        self.add(next_ball)
        second = animate_throw(self, next_ball, throw_arc(start, basket_rim, 2.40))
        self.at("a paper grid")
        self.play(FadeOut(VGroup(hoop, first, second, next_ball, scope, landing)), run_time=0.46)
        lines, labels = grid()
        self.play(Create(lines), run_time=1.08)
        self.play(FadeIn(labels), run_time=0.42)
        self.play(FadeIn(folded_slip(), shift=LEFT * 0.70), run_time=0.73)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Try, Check, Change: Feedback on a Grid"
    LESSON = "Try, Check, Change"

    def construct(self):
        desk(self)
        self.add(board(), folded_slip())
        main, subtitle = self.TITLE.split(": ")
        title = note(main, 1.88, TEXT, 40)
        sub = note(subtitle, 1.11, GOLD, 32)
        rule = Line(point(2.30, 0.66), point(4.80, 0.66), color=GOLD, stroke_width=3)
        self.play(FadeIn(title), FadeIn(sub), GrowFromCenter(rule), run_time=0.38)
        self.wait(1.62)


class S02FeedbackAndSetup(SpokenScene):
    def construct(self):
        desk(self)
        field, secret = board(), folded_slip()
        self.add(field, secret)
        self.at("what just happened")
        mark = add_guess(self, "C3", 1, 0.64)
        self.at("after a try")
        definition = note("Feedback = clue after try", 2.68, TEXT, 34)
        self.play(FadeIn(definition), run_time=0.63)
        self.at("test feedback on")
        self.play(FadeOut(VGroup(mark, definition)), run_time=0.32)
        stack = VGroup(*(paper(BOARD + point(i * 0.19, -i * 0.13)) for i in (3, 2, 1))).set_z_index(-2)
        stack.save_state()
        for page in stack:
            page.move_to(field[0])
        self.add(stack)
        self.at("four five by five")
        self.play(Restore(stack), run_time=1.55)
        self.at("four by four for")
        alternate = grid(4)
        younger = note("4-by-4 for ages 5–7", 2.68, TEXT, 32)
        self.play(FadeOut(field[1]), run_time=0.32)
        self.play(Create(alternate[0]), FadeIn(younger), run_time=0.52)
        self.play(FadeIn(alternate[1]), run_time=0.30)
        self.at("out of sight", lead=0.92)
        self.play(FadeOut(VGroup(alternate, younger, stack)), run_time=0.44)
        self.play(FadeIn(field[1]), run_time=0.34)
        screen = RoundedRectangle(corner_radius=0.14, width=2.90, height=1.88,
                                  fill_color="#382F23", fill_opacity=0.95, stroke_width=0).move_to(SLIP)
        self.play(FadeIn(screen), Transform(secret, folded_slip(opened=True)), run_time=0.68)
        self.at("write one secret square")
        strokes = VGroup(Line(SLIP + LEFT * 0.45, SLIP + LEFT * 0.11),
                         Line(SLIP + RIGHT * 0.11, SLIP + RIGHT * 0.43))
        strokes.set_stroke("#B6A486", 9, opacity=0.70)
        self.play(Create(strokes), run_time=1.10)
        self.at("fold the slip")
        self.play(FadeOut(strokes), Transform(secret, folded_slip(at=SLIP + UP * 0.33)), run_time=0.76)
        self.play(FadeOut(screen), run_time=0.30)
        self.at("set it face down")
        self.play(secret.animate.move_to(folded_slip()), run_time=0.64)
        label = place_label(T("Secret slip", 30, GOLD), secret, dirs=(DOWN,), buff=0.25)
        self.play(FadeIn(label), run_time=0.45)
        self.finish()


class S03Round1YesNo(SpokenScene):
    def construct(self):
        desk(self)
        secret = folded_slip()
        self.add(board(), secret, scope_tag(size=28, color=TEXT))
        self.at("in round one")
        title = heading("Round 1: Yes or No")
        self.play(FadeIn(title), run_time=0.52)
        self.at("guesses without repeating")
        first_address = ROUND_ONE_MISSES[0]
        first = add_guess(self, first_address, 1, 0.82, corner=True)
        try_one = badge("Try 1", BLUE, 1.39, filled=True)
        self.play(FadeIn(try_one), run_time=0.44)
        self.at("no for misses")
        miss = badge("No", GREY, cell(first_address)[1], filled=True, x=1.39, width=1.17)
        self.play(FadeOut(try_one), FadeIn(miss), first[0].animate.set_fill(MISS_FILL), run_time=0.63)
        self.at("each no rules at")
        self.play(Create(miss_cross(first_address)), run_time=0.44)
        for number, address in enumerate(ROUND_ONE_MISSES[1:], 2):
            mark = add_guess(self, address, number, 0.62, corner=True)
            self.play(mark[0].animate.set_fill(MISS_FILL),
                      miss.animate.set_y(cell(address)[1]),
                      Create(miss_cross(address)), run_time=0.40)
        self.at("twenty -five squares")
        count = note("25 squares", 1.68, TEXT, 34)
        self.play(FadeOut(miss), FadeIn(count), run_time=0.58)
        self.at("allow one to")
        limit = note("1", 0.96, BLUE, 36)
        self.play(FadeIn(limit), run_time=0.31)
        self.at("to twenty -five tries")
        span = note("1 to 25 tries", 0.96, BLUE, 36)
        self.play(swap(limit, span, 0.59))
        fourth = add_guess(self, ROUND_ONE_TARGET, 4, 0.54)
        yes = badge("Yes!", GOLD, 0.15, filled=True)
        self.play(fourth[0].animate.set_fill(GOLD_WASH), FadeIn(yes), run_time=0.60)
        self.at("unfolding the slip")
        self.play(Transform(secret, folded_slip(opened=True)), run_time=0.75)
        self.play(FadeIn(slip_code(ROUND_ONE_TARGET)), run_time=0.57)
        self.finish()


def round_one_results():
    misses = VGroup()
    for number, address in enumerate(ROUND_ONE_MISSES, 1):
        mark = guess(address, number, corner=True)
        mark[0].set_fill(MISS_FILL)
        misses.add(mark, miss_cross(address))
    hit = guess(ROUND_ONE_TARGET, 4)
    hit[0].set_fill(GOLD_WASH)
    return VGroup(misses, hit, folded_slip(opened=True), slip_code(ROUND_ONE_TARGET),
                  heading("Round 1: Yes or No"), note("25 squares", 1.68, TEXT, 34),
                  note("1 to 25 tries", 0.96, BLUE, 36), badge("Yes!", GOLD, 0.15, filled=True),
                  scope_tag(size=28, color=TEXT))


def fresh_game(scene, previous_board, *previous_marks):
    field, secret = board(), folded_slip()
    scene.play(FadeOut(VGroup(previous_board[1], *previous_marks)), run_time=0.44)
    scene.play(FadeIn(field, shift=LEFT * 0.48), FadeIn(secret, shift=LEFT * 0.43), run_time=1.00)
    scene.remove(previous_board[0])


class S04GuidingIdeaAndSteps(SpokenScene):
    def construct(self):
        desk(self)
        old, previous = board(), round_one_results()
        self.add(old, previous)
        self.at("people check what")
        fresh_game(self, old, previous)
        prompt = badge("Try → Check → Change", BLUE, 1.48, width=4.98)
        self.play(FadeIn(prompt), run_time=0.75)
        self.at("change the next try")
        lit_prompt = badge("Try → Check → Change", BLUE, 1.48, width=4.98, filled=True)
        self.play(swap(prompt, lit_prompt, 0.76))
        self.at("round two gives")
        title = note("Round 2: Right-away clues", 2.68, GOLD, 30, x=4.15)
        self.play(FadeIn(title), run_time=0.67)
        self.at("feedback after every guess")
        loop = Arc(radius=0.20, start_angle=0.54, angle=TAU - 0.75, color=GOLD, stroke_width=3)
        loop.add_tip(tip_length=0.12)
        loop.scale_to_fit_height(title.height).move_to(point(1.24, 2.68))
        self.play(Create(loop), run_time=0.51)
        add_guess(self, FIRST, 1, 0.72, corner=True)
        self.play(FadeOut(lit_prompt), run_time=0.34)
        self.at("count grid steps")
        self.play(FadeOut(VGroup(title, loop)), run_time=0.31)
        rule = formula()
        self.play(FadeIn(rule), run_time=0.55)
        self.at("to the secret square")
        target, dot = goal(), walker(FIRST)
        self.play(FadeIn(target), GrowFromCenter(dot), run_time=0.72)
        path = route(FIRST, TARGET)
        self.at("add squares across")
        across_title = badge("Across", BLUE, 1.38, filled=True)
        self.play(FadeIn(across_title), run_time=0.39)
        across = walk(self, dot, path[:2], 0.63)
        self.at("squares up or down")
        vertical_title = badge("Up or down", BLUE, 1.38, filled=True)
        self.play(swap(across_title, vertical_title, 0.39))
        vertical = walk(self, dot, path[1:], 0.92)
        self.at("no diagonals")
        diagonal = DashedLine(cell(FIRST) + point(0.19, -0.23), cell(TARGET) + point(-0.18, 0.23),
                              color="#9A4E49", stroke_width=3)
        denial = cross("B3", "#9A4E49", point(-0.27, -0.07), 0.14)
        self.play(Create(diagonal), FadeIn(denial), run_time=0.47)
        self.play(FadeOut(VGroup(diagonal, denial)), run_time=0.38)
        self.play(FadeOut(VGroup(across, vertical, vertical_title, dot)), run_time=0.38)
        self.finish()


class S05StepsExample(SpokenScene):
    def construct(self):
        desk(self)
        target, first = example_marks()
        hidden = folded_slip()
        self.add(board(), formula(), target, hidden, scope_tag(size=28, color=TEXT))
        self.at("suppose b4 is")
        self.play(Transform(hidden, folded_slip(opened=True)), run_time=0.60)
        code = slip_code(TARGET)
        self.play(FadeIn(code), run_time=0.38)
        self.at("and try 1 is")
        self.play(FadeIn(first[0]), run_time=0.31)
        try_one = badge("Try 1: A2", BLUE, 1.46, filled=True, width=3.78)
        self.play(FadeIn(first[1]), FadeIn(try_one), run_time=0.42)
        self.at("start at 0")
        dot, count = walker(FIRST), ValueTracker(0)
        live = tally_at(count)
        self.play(GrowFromCenter(dot), FadeIn(live), FadeOut(try_one), run_time=0.45)
        path = route(FIRST, TARGET)
        self.at("1 across")
        across = equation("1 across")
        self.add(across)
        h1 = walk(self, dot, path[:2], 0.59, count)
        self.at("2 down", lead=0.28)
        down = equation("1 + 2")
        self.play(swap(across, down, 0.23))
        h2 = walk(self, dot, path[1:], 0.65, count)
        self.at("equals 3 steps", lead=-0.06)
        total = equation(f"1 + 2 = {distance(FIRST)}")
        self.play(swap(down, total, 0.51))
        self.at("any hit gets")
        self.play(FadeOut(VGroup(h1, h2, live, total, dot)),
                  target.animate.set_fill(GOLD), run_time=0.60)
        found = badge("Found it!", GOLD, 0.76, filled=True)
        self.play(FadeIn(found), run_time=0.56)
        self.at("otherwise try 1")
        start = badge("Start", BLUE, 0.76, filled=True)
        self.play(swap(found, start, 0.67),
                  target.animate.set_fill(GOLD_WASH), first[0].animate.set_fill("#9BD2E0"))
        self.at("compare later misses")
        self.play(FadeOut(VGroup(start, code)), Transform(hidden, folded_slip()),
                  first[0].animate.set_fill(BLUE_WASH), run_time=0.66)
        reference = previous_count()
        self.play(FadeIn(reference), run_time=0.58)
        prior = None
        for phrase, (word, color) in zip(("fewer steps earn", "more earn colder", "equal steps earn"), CLUES):
            self.at(phrase)
            tag = badge(word, color, 0.18, filled=True)
            self.play(FadeIn(tag) if prior is None else swap(prior, tag, 0.75), run_time=0.75)
            prior = tag
        self.finish()


def row_four():
    return Rectangle(width=5 * CELL - 0.15, height=CELL - 0.14, fill_color="#B2DCE6",
                     fill_opacity=0.53, stroke_width=0).move_to(cell("C4")).set_z_index(1)


def prediction_board():
    return VGroup(board(), row_four(), example_marks(), guess(SECOND, 2, corner=True))


def prediction_card():
    q = question_card("E4: Warmer, Colder,\nor Same?", size=35, max_w=5.7, color=TEXT)
    q.move_to(point(RAIL, 2.65))
    answers = VGroup(*(badge(word, color, y, width=3.15, stroke=6, tint=0.23)
                       for (word, color), y in zip(CLUES, (0.24, -0.67, -1.58))))
    for option in answers:
        option.label.set_color(TEXT)
    backing = RoundedRectangle(width=4.12, height=2.99, corner_radius=0.20,
                               fill_color="#405568", fill_opacity=1, stroke_width=0)
    backing.move_to(point(RAIL, -0.67)).set_z_index(-1)
    return q, answers, backing


class S06Predict(SpokenScene):
    def construct(self):
        desk(self)
        secret = folded_slip()
        self.add(board(), example_marks(), secret)
        self.at("3 steps away")
        prior = previous_count()
        self.play(FadeIn(prior), run_time=0.60)
        self.at("lands on e4")
        self.play(FadeIn(row_four()), run_time=0.54)
        add_guess(self, SECOND, 2, 0.58, corner=True)
        self.at("comparing try 2")
        q, answers, backing = prediction_card()
        self.play(FadeOut(secret), FadeIn(q), run_time=0.67)
        self.at("clue warmer")
        self.play(FadeIn(answers[0]), run_time=0.48)
        self.at("colder or same")
        self.play(FadeIn(answers[1]), run_time=0.42)
        self.at("or same", lead=-0.10)
        self.play(FadeIn(answers[2]), run_time=0.48)
        self.play(FadeIn(backing), run_time=max(0.35, self.narration_s + 0.37 - self.elapsed()),
                  rate_func=linear)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        desk(self)
        q, answers, backing = prediction_card()
        self.add(prediction_board(), previous_count(), q, answers, backing)
        self.wait(4.5)


class S08RevealAndClues(SpokenScene):
    def construct(self):
        desk(self)
        state = prediction_board()
        prior = previous_count()
        q, choices, backing = prediction_card()
        self.add(state, prior, q, *choices, backing)
        self.at("same")
        self.play(FadeOut(VGroup(q, choices[0], choices[1], backing)),
                  choices[2].box.animate.set_fill(PURPLE, 1),
                  choices[2].label.animate.set_color(TABLE), run_time=0.67)
        self.at("from zero on e4")
        dot, count = walker(SECOND), ValueTracker(0)
        live = tally_at(count, y=-0.50)
        self.play(GrowFromCenter(dot), FadeIn(live), run_time=0.58)
        self.at("three across plus", lead=0.35)
        across = equation("3", y=0.38)
        self.add(across)
        first_path = walk(self, dot, route(SECOND, TARGET), 1.11, count)
        self.at("zero up or down", lead=-0.13)
        zero = equation("3 + 0", y=0.38)
        self.play(swap(across, zero, 0.39))
        self.at("equals three steps")
        total = equation(f"3 + 0 = {distance(SECOND)}", y=0.38)
        self.play(swap(zero, total, 0.55))
        self.at("three equals three")
        equal = note(f"E4: {distance(SECOND)} steps = A2: {distance(FIRST)} steps", 2.59, PURPLE, 32)
        self.play(FadeIn(equal), state[3][0].animate.set_fill("#C9B6EC"), run_time=0.85)
        self.at("d4 takes", lead=0.39)
        e4_count = previous_count(SECOND)
        self.play(FadeOut(VGroup(dot, first_path, live, total, equal, choices[2])),
                  swap(prior, e4_count, 0.43), run_time=0.43)
        third = add_guess(self, THIRD, 3, 0.37, corner=True)
        next_dot = walker(THIRD)
        self.add(next_dot)
        self.at("two across and")
        two = equation("2", y=0.38)
        self.add(two)
        next_path = walk(self, next_dot, route(THIRD, TARGET), 0.79)
        self.at("zero down")
        new_total = equation(f"2 + 0 = {distance(THIRD)}", y=0.38)
        self.play(swap(two, new_total, 0.63))
        self.at("two steps is fewer")
        less = badge(f"{distance(THIRD)} steps < {distance(SECOND)} steps", BLUE, -0.52, filled=True, width=4.31)
        self.play(FadeIn(less), run_time=0.76)
        self.at("so warmer")
        warm = badge("Warmer", ORANGE, -1.58, filled=True)
        self.play(FadeIn(warm), run_time=0.60)
        self.at("colder means more")
        self.play(FadeOut(VGroup(*state[1:], third, e4_count, new_total, next_path, next_dot, less, warm)),
                  run_time=0.41)
        cold = badge("Colder", TEAL, -1.58, filled=True)
        self.play(FadeIn(cold), FadeIn(scope_tag(size=28, color=TEXT)), run_time=0.40)
        add_guess(self, "B3", 1, 0.46, corner=True)
        add_guess(self, "C3", 2, 0.46, corner=True)
        candidate, shift, ruled_out = colder_marks()
        self.at("ruling out squares")
        self.play(GrowArrow(shift), FadeIn(candidate), run_time=0.63)
        self.play(Create(ruled_out), run_time=0.78)
        self.finish()


def colder_marks():
    candidate = tile("D3", "#CEE2D9", "#28747A")
    start, end = (cell(address) + DOWN * 0.15 for address in ("B3", "C3"))
    move = Arrow(start, end, buff=0.16, stroke_width=5, color=BLUE_INK).set_z_index(3)
    return candidate, move, cross("D3", "#28747A")


def batch_bracket(addresses):
    left, right = cell(addresses[0]), cell(addresses[-1])
    y = left[1] - 0.45
    return VMobject(stroke_color=PURPLE_INK, stroke_width=4).set_points_as_corners([
        point(left[0] - 0.41, y + 0.15), point(left[0] - 0.41, y),
        point(right[0] + 0.41, y), point(right[0] + 0.41, y + 0.15),
    ])


def batch_arc(later, earlier):
    return CurvedArrow(cell(later) + point(0.33, 0.03), cell(earlier) + point(0.33, -0.07),
                       angle=-0.70, color=PURPLE_INK, stroke_width=4.5, tip_length=0.17).set_z_index(3)


def batch_icons():
    beats = VGroup(*(Dot(radius=0.10, color=PURPLE) for _ in range(3)))
    beats.arrange(RIGHT, buff=0.19).move_to(point(2.38, 0.39))
    clock = Circle(radius=0.24, color=PURPLE, stroke_width=3).move_to(point(4.75, 0.39))
    hands = VMobject(stroke_color=PURPLE, stroke_width=3).set_points_as_corners([
        clock.get_center() + UP * 0.14, clock.get_center(), clock.get_center() + RIGHT * 0.12,
    ])
    return beats, VGroup(clock, hands)


class S09Round3Batched(SpokenScene):
    def construct(self):
        desk(self)
        previous_board = board()
        previous_marks = (guess("B3", 1, corner=True), guess("C3", 2, corner=True),
                          *colder_marks(), badge("Colder", TEAL, -1.58, filled=True),
                          scope_tag(size=28, color=TEXT))
        self.add(previous_board, *previous_marks)
        self.at("round three uses")
        fresh_game(self, previous_board, *previous_marks)
        title = heading("Round 3: Batched clues")
        self.play(FadeIn(title), FadeIn(scope_tag(size=28, color=TEXT)), run_time=0.65)
        self.at("one clue every three")
        rule = note("3 tries = 1 clue", 1.58, PURPLE, 35)
        self.play(Write(rule), run_time=1.08)
        self.at("after start on")
        start = badge("Start", BLUE, 0.35, filled=True)
        first = add_guess(self, "D1", 1, 0.59)
        self.play(FadeIn(start), run_time=0.42)
        first_batch = ("B2", "C2", "D2")
        marks = VGroup()
        for phrase, address, number in zip(("mark tries two", "three and four", "and four"), first_batch, (2, 3, 4)):
            self.at(phrase)
            marks.add(add_guess(self, address, number, 0.42))
        bracket = batch_bracket(first_batch)
        self.play(Create(bracket), run_time=0.60)
        self.at("compare try fours steps")
        comparison = batch_arc("D2", "D1")
        neutral = badge("1 clue", PURPLE, 0.35, filled=True)
        self.play(Create(comparison), swap(start, neutral, 0.65), run_time=0.90)
        self.at("then try sevens with", lead=0.40)
        self.play(FadeOut(VGroup(first, *marks[:2], comparison, bracket, neutral)), run_time=0.27)
        second_batch = ("B4", "C4", "D4")
        later = VGroup(*(guess(address, number) for number, address in enumerate(second_batch, 5)))
        self.play(LaggedStart(*(FadeIn(mark) for mark in later), lag_ratio=0.40), run_time=0.72)
        bracket2 = batch_bracket(second_batch)
        comparison2 = batch_arc("D4", "D2")
        self.play(Create(bracket2), run_time=0.24)
        self.play(Create(comparison2), FadeIn(neutral), run_time=0.47)
        self.at("say found it immediately")
        self.play(FadeOut(VGroup(marks[2], later[0], later[2], bracket2, comparison2, neutral, rule)),
                  run_time=0.39)
        alternative = note("If this try hits", 1.49, TEXT, 33)
        found = badge("Found it!", GOLD, 0.35, filled=True)
        self.play(later[1][0].animate.set_fill(GOLD_WASH), FadeIn(found), FadeIn(alternative), run_time=0.67)
        self.at("batching changes how many")
        self.play(FadeOut(VGroup(later[1], found, alternative)), run_time=0.34)
        quantity, timing = batch_icons()
        self.play(LaggedStart(*(GrowFromCenter(dot) for dot in quantity), lag_ratio=0.36), run_time=0.68)
        self.play(FadeIn(note("How many", -0.16, TEXT, 29, x=2.38)), run_time=0.36)
        self.at("and when")
        self.play(Create(timing[0]), Create(timing[1]), run_time=0.56)
        self.play(FadeIn(note("When", -0.16, TEXT, 29, x=4.75)), run_time=0.44)
        self.finish()


MINI_X = (-4.82, -1.61, 1.61, 4.82)
MINI_Y = 1.54
MINI_SCALE = 0.414


def miniature(x):
    return VGroup(paper(), grid(coordinates=False)).scale(MINI_SCALE, about_point=BOARD).shift(
        point(x, MINI_Y) - BOARD
    )


def observation_sheet():
    page = paper(point(0, -1.70), width=12.38, height=2.20)
    title = note("Observation sheet", -1.06, INK, 34, x=0)
    keys = VGroup(*(note(f"R{i} tries", -1.70, INK, 28, x=x) for i, x in enumerate(MINI_X, 1)))
    boxes = VGroup(*(boxed_label("?", INK, size=29, min_size=28, pad=0.12,
                                 box=(1.08, 0.54), fill_opacity=0.05).move_to(point(x, -2.22))
                     for x in MINI_X))
    return VGroup(page, title, keys, boxes)


def sample_path(x, addresses):
    stops = [point(x, MINI_Y) + (cell(address) - BOARD) * MINI_SCALE for address in addresses]
    path = VMobject(stroke_color=BLUE_INK, stroke_width=4).set_points_as_corners(stops)
    markers = VGroup(*(Dot(p, radius=0.061, color=BLUE_INK) for p in stops))
    return VGroup(path, markers)


def comparison_world():
    grids = VGroup(*(miniature(x) for x in MINI_X))
    rounds = VGroup(*(note(f"R{i}", 3.17, GOLD, 30, x=x) for i, x in enumerate(MINI_X, 1)))
    paths = VGroup(sample_path(MINI_X[1], ("A2", "E4", "D4")),
                   sample_path(MINI_X[2], ("D1", "B2", "C2")))
    record = observation_sheet()
    summary = caption("Different paths, both fine", size=31, y=-3.31).set_x(0)
    return grids, rounds, paths, record, summary, scope_tag(size=28, color=TEXT)


class S10Round4SwapAndCompare(SpokenScene):
    def construct(self):
        desk(self)
        field, secret = board(), folded_slip()
        self.add(field, secret)
        self.at("in round four")
        title = heading("Round 4: Swap roles")
        child = badge("Child", BLUE, -1.56, x=2.42, width=1.66)
        adult = badge("Adult", TEXT, 1.44, x=2.42, width=1.66)
        self.play(FadeIn(title), secret.animate.move_to(point(5.38, 0.42)), run_time=0.55)
        self.play(FadeIn(child), FadeIn(adult), run_time=0.46)
        self.at("swap roles so")
        child_arc = ArcBetweenPoints(child.get_center(), adult.get_center(), angle=1.75)
        adult_arc = ArcBetweenPoints(adult.get_center(), child.get_center(), angle=1.75)
        self.play(MoveAlongPath(child, child_arc), MoveAlongPath(adult, adult_arc), run_time=0.99)
        self.at("child hides a square")
        self.play(secret.animate.move_to(point(2.42, 0.42)), run_time=1.03)
        self.at("gives right -of -way")
        added = add_guess(self, "D2", 1, 0.58)
        feedback = VGroup(*(Dot(radius=0.12, color=color) for _, color in CLUES))
        feedback.arrange(RIGHT, buff=0.22).move_to(point(2.42, -0.73))
        self.play(LaggedStart(*(GrowFromCenter(dot) for dot in feedback), lag_ratio=0.35), run_time=0.81)
        self.at("record each round")
        grids, rounds, paths, record, summary, scope = comparison_world()
        self.play(FadeOut(VGroup(added, title, secret, child, adult, feedback, field[1][1])), run_time=0.42)
        closeup = VGroup(field[0], field[1][0])
        self.play(ReplacementTransform(closeup, grids[0]), run_time=1.22)
        self.play(FadeIn(record, shift=UP * 0.31), FadeIn(rounds[0]), run_time=0.87)
        self.at("compare all four grids")
        self.play(LaggedStart(*(FadeIn(grid_copy, shift=DOWN * 0.28) for grid_copy in grids[1:]),
                              lag_ratio=0.40), run_time=1.24)
        self.play(FadeIn(VGroup(*rounds[1:], scope)), run_time=0.48)
        self.at("two players often")
        for path in paths:
            self.play(Create(path[0]), run_time=0.94)
            self.play(FadeIn(path[1]), run_time=0.34)
        self.at("try counts without")
        self.play(LaggedStart(*(box.box.animate.set_fill("#C8AB72", 0.26) for box in record[3]),
                              lag_ratio=0.20), run_time=0.92)
        self.at("without either being", lead=-0.25)
        self.play(FadeIn(summary), run_time=0.72)
        self.finish()


class S11HandoffReturn(SpokenScene):
    def construct(self):
        desk(self)
        grids, rounds, paths, record, summary, scope = comparison_world()
        for box in record[3]:
            box.box.set_fill("#C8AB72", 0.26)
        self.add(grids, rounds, paths, record, summary, scope)
        self.at("one round shows")
        self.play(FadeOut(VGroup(*grids[:3], rounds, paths, record, summary, scope)), run_time=0.42)
        enlarged = VGroup(paper(), grid(coordinates=False))
        self.play(ReplacementTransform(grids[3], enlarged), run_time=1.16)
        self.play(FadeIn(grid()[1]), FadeIn(folded_slip()), run_time=0.60)
        first = add_guess(self, "C3", 1, 0.68, corner=True)
        self.at("predict what a new")
        question = badge("Predict first", GOLD, 1.52, filled=True, width=3.64)
        query = note("?", 2.67, GOLD, 43)
        self.play(GrowFromCenter(query), run_time=0.60)
        self.play(FadeIn(question), run_time=0.59)
        self.at("checking what one attempt")
        check = badge("Check the clue", ORANGE, 1.52, filled=True, width=3.64)
        signal = Dot(point(RAIL, 0.75), radius=0.15, color=ORANGE)
        self.play(FadeOut(query), swap(question, check, 0.70),
                  first[0].animate.set_fill("#F5C9A1"), run_time=0.74)
        self.play(GrowFromCenter(signal), run_time=0.45)
        self.at("reshape the next move")
        marker = walker("C3")
        self.add(marker)
        changed = badge("Change the next try", BLUE, 1.52, filled=True, width=4.38)
        self.play(swap(check, changed, 0.61), FadeOut(signal), run_time=0.61)
        walk(self, marker, route("C3", "B3"), 0.76)
        add_guess(self, "B3", 2, 0.51, corner=True)
        self.finish()


class S12End(EndCard):
    LINE = "Feedback after a try guides how you change the next move."
