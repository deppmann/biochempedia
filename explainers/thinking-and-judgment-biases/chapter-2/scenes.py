"""How Shortcuts Bend Judgment • Chapter 2."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from bp_parts import *
from bp_style import EndCard


# COLOR MAP: amber = shortcuts and prototypes; blue = slower checks;
# green = gains and supporting clues; coral = traps and losses; white = neutral.
AMBER = GOLD
CORAL = RED
WHITE = TEXT
_chapter_one = spec_from_file_location(
    "judgment_biases_chapter_one", Path(__file__).resolve().parents[1] / "scenes.py"
)
chapter_one = module_from_spec(_chapter_one)
_chapter_one.loader.exec_module(chapter_one)

WELL = "#1D232D"
LESSON_TITLE = "Thinking, Problem Solving and Judgment Biases"
FILM_TITLE = "How Shortcuts Bend Judgment"
PAPER_1981 = "Published data (1981)"
PAPER_2020 = "Published data (2020)"


def pt(x, y):
    return np.array([x, y, 0.0])


def slab(width, height, color=WELL, edge=None, radius=0.2):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        fill_color=color, fill_opacity=1,
        stroke_color=edge or color, stroke_width=2.4 if edge else 0,
    )


def workbench():
    return chapter_one.workbench()[0]


def source_tag(text="schematic"):
    return scope_tag(text, size=28, color=WHITE)


def mode_bars(fast_value=0.97):
    fast, fast_level = chapter_one.signal_bar("fast", AMBER, 1.27, fast_value)
    slow, _ = chapter_one.signal_bar("slow", BLUE, -0.37, 0.72)
    return VGroup(fast, slow), fast_level


def yogurt():
    left, right = chapter_one.yogurt_pair()
    cups = VGroup(VGroup(*left[:3]), VGroup(*right[:3]))
    bars = VGroup(left[3], right[3])
    return cups, bars


def balance(angle=0):
    """The pan pivots are on the same beam, with both pans kept upright."""
    axle = pt(0, 0.15)
    stand = Polygon(pt(-0.95, -1.99), pt(0.95, -1.99), pt(0.18, 0.01), pt(-0.18, 0.01),
                    fill_color="#536175", fill_opacity=1, stroke_color=WHITE, stroke_width=2.5)
    foot = slab(3.0, 0.22, "#536175", WHITE, 0.1).move_to(pt(0, -2.06))
    span = 2.65 * pt(np.cos(angle), np.sin(angle))
    beam = Line(axle - span, axle + span, color=WHITE, stroke_width=8)
    pans = VGroup()
    for pin in (axle - span, axle + span):
        pan = slab(2.45, 0.24, "#536175", WHITE, radius=0.12).move_to(pin + DOWN * 0.94)
        lines = VGroup(*[
            Line(pin, pan.get_top() + side * 0.96 * RIGHT, color=WHITE, stroke_width=2.5)
            for side in (-1, 1)
        ])
        pans.add(VGroup(lines, pan))
    pivot = Dot(axle, radius=0.15, color=AMBER)
    return VGroup(stand, foot, beam, pans, pivot)


def opening_balance(angle):
    scale = balance(angle)
    return scale.scale(0.82, about_point=scale[4].get_center()).shift(LEFT * 1.1)


def shark_clip():
    screen = slab(3.32, 1.83, "#3B3027", AMBER)
    water = Polygon(pt(-1.5, -0.14), pt(-0.65, 0.01), pt(0.29, -0.23),
                    pt(1.5, -0.06), pt(1.5, -0.72), pt(-1.5, -0.72),
                    stroke_width=0, fill_color="#745337", fill_opacity=1)
    fin = Polygon(pt(-0.68, -0.27), pt(0.47, -0.27), pt(0.22, 0.56), pt(-0.17, 0.33),
                  color=AMBER, fill_opacity=1, stroke_width=0)
    play = Triangle(color=WHITE, fill_opacity=1, stroke_width=0).rotate(-PI / 2)
    play.scale_to_fit_height(0.3).move_to(pt(-1.17, 0.52))
    return VGroup(screen, water, fin, play)


def car_icon():
    body = slab(1.9, 0.54, "#69778A", WHITE, 0.12)
    roof = Polygon(pt(-0.69, 0.16), pt(-0.41, 0.63), pt(0.38, 0.63), pt(0.72, 0.16),
                   color=WHITE, stroke_width=2.4, fill_color="#475468", fill_opacity=1)
    wheels = VGroup(*[Dot(pt(x, -0.26), radius=0.17, color=WELL, stroke_color=WHITE, stroke_width=2)
                      for x in (-0.57, 0.57)])
    return VGroup(roof, body, wheels)


def lens(radius):
    rim = Circle(radius=radius, color=BLUE, stroke_width=7, fill_color=BLUE, fill_opacity=0.06)
    start = radius * pt(0.71, -0.71)
    handle = Line(start, start * 1.63, color=BLUE, stroke_width=12)
    return VGroup(rim, handle)


def student():
    head = Circle(radius=0.34, color=WHITE, stroke_width=0, fill_opacity=1).move_to(UP * 1.66)
    jersey = Polygon(pt(-0.81, 0.83), pt(-0.46, 1.2), pt(0.46, 1.2), pt(0.81, 0.83),
                     pt(0.54, 0.45), pt(0.37, 0.62), pt(0.41, -0.21), pt(-0.41, -0.21),
                     pt(-0.37, 0.62), pt(-0.54, 0.45), color=AMBER, fill_opacity=0.8, stroke_width=2)
    legs = VGroup(*[slab(0.29, 1.35, "#68798D", radius=0.1).move_to(pt(x, -0.81))
                    for x in (-0.21, 0.21)])
    shoes = VGroup(*[slab(0.46, 0.24, WHITE, radius=0.09).move_to(pt(x, -1.52))
                     for x in (-0.31, 0.31)])
    return VGroup(legs, head, jersey, shoes).shift(UP * 0.15)


def hoop():
    post = Line(pt(1.1, -1.65), pt(1.1, 1.12), color=WHITE, stroke_width=5)
    backboard = slab(1.82, 1.12, "#4A5567", WHITE, 0.06).move_to(pt(0.56, 1.18))
    rim = Ellipse(width=1.06, height=0.27, color=AMBER, stroke_width=5).move_to(pt(0.17, 0.7))
    net = VGroup(*[Line(pt(x, 0.64), pt(0.17 + (x - 0.17) * 0.52, 0.20),
                        color=GREY, stroke_width=2) for x in (-0.31, -0.07, 0.17, 0.41, 0.65)])
    return VGroup(post, backboard, net, rim)


def student_grid():
    players = VGroup()
    others = VGroup()
    for row in range(10):
        for col in range(10):
            color = AMBER if col == 0 else BLUE
            x = -3.4 if col == 0 else -1.55 + (col - 1) * 0.52
            y = 1.16 - row * 0.37
            head = Dot(pt(x, y + 0.10), radius=0.074, color=color)
            torso = slab(0.30, 0.17, color, radius=0.065).move_to(pt(x, y - 0.043))
            (players if col == 0 else others).add(VGroup(head, torso))
    return players, others


def student_headings():
    return VGroup(T("10 basketball", 32, AMBER).move_to(pt(-3.4, 1.79)),
                  T("90 other activities", 32, BLUE).move_to(pt(0.53, 1.79)))


def phone():
    shell = slab(2.63, 3.78, "#596779", WHITE, 0.28)
    screen = slab(2.27, 3.04, WELL, radius=0.17).shift(UP * 0.05)
    speaker = slab(0.55, 0.08, WHITE, radius=0.03).shift(UP * 1.67)
    home = slab(0.55, 0.08, WHITE, radius=0.03).shift(DOWN * 1.64)
    return VGroup(shell, screen, speaker, home).move_to(pt(3.78, 0.12))


def battery_review(at):
    card = boxed_label("1-star battery", CORAL, size=33).move_to(at)
    card.box.set_fill("#351F28", 1)
    return card


def separate_choices(alternate=False):
    """The two simultaneous decisions and their four options."""
    base = VGroup()
    options = []
    for y, title, color, sure, gamble, zero in (
        (1.28, "Gain", GREEN, "Sure +$240", "25%: +$1,000", "75%: $0"),
        (-1.28, "Loss", CORAL, "Sure −$750", "75%: −$1,000", "25%: $0"),
    ):
        board = slab(11.72, 2.22, WELL, color).move_to(pt(0, y))
        heading = T(title, 35, color, weight=BOLD).move_to(pt(-4.58, y))
        base.add(VGroup(board, heading))
        options.extend((
            boxed_label(sure, color, size=34, box=(3.3, 0.88)).move_to(pt(-1.47, y)),
            boxed_label(zero if alternate else gamble, color, size=34, box=(3.78, 0.88)).move_to(pt(2.9, y)),
        ))
    return base, options


# Each row contains the odds, net-payoff operands, and their shared result.
PAIRS = (
    (("25% gain", ("240", "+ 0", "= +$240"), GREEN),
     ("75% loss", ("240", "− 1,000", "= −$760"), CORAL)),
    (("25% gain", ("1,000", "− 750", "= +$250"), GREEN),
     ("75% loss", ("0", "− 750", "= −$750"), CORAL)),
)


def equation(parts, center, size=34, result_color=WHITE):
    terms = VGroup(*[
        M(part, size, result_color if index == len(parts) - 1 else WHITE)
        for index, part in enumerate(parts)
    ])
    return terms.arrange(RIGHT, buff=0.22).move_to(center)


def combined_panels():
    panels = TwoPanel("Popular pair", "Other pair", colors=(AMBER, BLUE),
                      width=12.26, gap=0.36, top=2.38, bottom=-2.32, size=36)
    for frame in (panels.left_frame, panels.right_frame):
        frame.set_fill(WELL, 1)
    return panels


def combined_row(side, index):
    odds, parts, color = PAIRS[side][index]
    x = (-3.155, 3.155)[side]
    y = (0.85, -0.98)[index]
    label = T(odds, 30, color).move_to(pt(x, y))
    return VGroup(label, equation(parts, pt(x, y - 0.57), result_color=color)).set_z_index(2)


def combined_picture():
    return VGroup(combined_panels(), *[combined_row(side, row) for side in range(2) for row in range(2)])


def picked():
    return T("73% picked", 33, AMBER, weight=BOLD).move_to(pt(-3.155, 3.08))


def row_outline(side, row, color):
    x = (-3.155, 3.155)[side]
    y = (0.85, -0.98)[row]
    return RoundedRectangle(width=5.56, height=1.43, corner_radius=0.14,
                            stroke_color=color, stroke_width=3.5).move_to(pt(x, y - 0.29)).set_z_index(1)


def calculation_focus(side, row):
    return row_outline(side, row, "#46566B").set_fill("#343F50", 1)


def response_bar():
    return slab(7.60, 0.33, "#505E72", GREY, 0.14).move_to(pt(-0.77, -3.61))


def response_question():
    return question_card("Which pair will most pick?", y=-3.12, size=34, color=WHITE)


def response_fill():
    return slab(7.54, 0.27, BLUE, radius=0.12).move_to(response_bar())


def replication_header():
    return T("1979 risk choices", 42, WHITE, weight=BOLD).move_to(pt(0, 1.77))


class S00LinkAndQuestion(SpokenScene, TitleCard):
    LESSON = LESSON_TITLE
    TITLE = FILM_TITLE

    def construct(self):
        cups, bars = yogurt()
        for cup, color in zip(cups, (GREEN, CORAL)):
            cup[1].set_stroke(color, width=5)
        cups[1][0][0].set_fill("#985E62")
        modes, fast_level = mode_bars(0.82)
        bench = workbench().set_z_index(-2)
        scale = opening_balance(0.13).shift(DOWN * 0.26)
        hint = VGroup(*chapter_one.handoff_scale())
        question = T("?", 100, AMBER, weight=BOLD).move_to(pt(-1.1, 1.6))
        left, right = (VGroup(cup, bar) for cup, bar in zip(cups, bars))
        self.add(bench, source_tag(), left, right, modes, hint)
        self.at("Fast shortcuts")
        self.play(fast_level.animate.set_value(0.97), run_time=1.55)
        self.at("a vivid clip", lead=0.35)
        self.play(left.animate.shift(LEFT * 0.58), right.animate.shift(RIGHT * 0.64),
                  run_time=0.93)
        self.play(FadeOut(left), FadeOut(right), FadeOut(hint), run_time=0.31)
        self.add(scale)
        self.play(scale.animate.shift(UP * 0.26), run_time=0.64)
        self.at("pull judgment")
        self.play(GrowFromCenter(question), Transform(scale, opening_balance(0.025)), run_time=1.42)
        self.at("steer how")
        self.play(Transform(scale, opening_balance(-0.105)), run_time=2.0)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = FILM_TITLE

    def construct(self):
        modes, _ = mode_bars()
        self.add(workbench(), source_tag(), opening_balance(-0.105), modes)
        title = fit_text(self.TITLE, max_w=11.8, size=48, min_size=36, font=TITLE_FONT)
        title.move_to(pt(0, 3.24))
        self.play(FadeIn(title, shift=UP * 0.11), run_time=0.35)
        self.wait(self.narration_s - self.elapsed())


class S02Availability(SpokenScene):
    def construct(self):
        bench, scale = workbench(), opening_balance(-0.105)
        tipped = opening_balance(0.20)
        modes, _ = mode_bars()
        left_pin = scale[2].get_start()
        card_gap = 0.42
        clip = shark_clip().scale_to_fit_width(1.72).move_to(pt(-5.15, 1.30))
        recalled = clip.copy().scale_to_fit_width(2.25).next_to(left_pin, UP, buff=card_gap)
        recalled[0].set_fill("#694727")
        recalled[1].set_fill("#B07B3E")
        one_example = clip.copy().next_to(left_pin, UP, buff=card_gap)
        vivid = recalled.copy().scale_to_fit_width(2.30).next_to(left_pin, UP, buff=card_gap + 0.34)
        name = T("Availability heuristic", 40, AMBER, weight=BOLD).move_to(pt(-1.5, 3.12))
        right_pan = tipped[3][1][1]
        car = car_icon().scale_to_fit_width(1.25).stretch_to_fit_height(0.52)
        car.next_to(right_pan, UP, buff=0)
        driving = T("driving", 32).next_to(tipped[2].get_end(), UP, buff=0.32)
        check = lens(1.26).move_to(pt(-1.55, 0.92))
        yearly = T("yearly counts", 35, BLUE, weight=BOLD).move_to(pt(0, 3.12))
        self.add(bench, source_tag(), scale, modes)
        self.at("First")
        self.play(FadeOut(modes), GrowFromCenter(clip), run_time=0.97)
        self.at("availability heuristic")
        self.play(FadeIn(name), run_time=0.85)
        self.at("how easily")
        self.play(Transform(clip, recalled), run_time=1.95)
        self.at("Memory is")
        self.play(Transform(clip, one_example), run_time=1.35)
        self.at("Vivid clips stick")
        self.play(Transform(clip, vivid), run_time=1.85)
        self.at("After shark videos")
        self.play(Transform(scale, tipped),
                  clip.animate.next_to(tipped[2].get_start(), UP, buff=card_gap), run_time=1.8)
        self.at("than driving", lead=0.6)
        self.play(FadeIn(car), run_time=0.45)
        self.play(FadeIn(driving), run_time=0.63)
        self.at("Real yearly counts", lead=0.35)
        self.play(FadeOut(driving), FadeOut(name), FadeOut(clip), FadeOut(car), run_time=0.45)
        self.play(FadeIn(check), Transform(scale, balance()), run_time=0.65)
        self.play(check.animate.shift(RIGHT * 2.7), FadeIn(yearly), run_time=1.3)
        self.play(FadeOut(check), FadeOut(yearly), run_time=0.4)
        self.finish()


class S03Representativeness(SpokenScene):
    def construct(self):
        scale, person, basket = balance(), student().move_to(pt(-1.9, 0.06)), hoop().move_to(pt(2.0, 0.02))
        tag = source_tag()
        prototype = T("Prototype match", 36, AMBER).move_to(pt(0, 3.13))
        name = T("Representativeness heuristic", 42, AMBER, weight=BOLD).move_to(pt(0, 3.13))
        groups, headings = student_grid(), student_headings()
        for group in groups:
            group.set_z_index(2)
        player_focus = slab(0.85, 3.89, "#694C2D").move_to(pt(-3.4, -0.50))
        other_focus = slab(4.72, 3.89, "#294F64").move_to(pt(0.53, -0.50))
        example = source_tag("made-up example")
        math = equation(("90", "÷ 10", "= 9×"), pt(0, 3.10), size=41, result_color=BLUE)
        markers = VGroup(*[T("Tall students?", 32, BLUE).move_to(pt(x, 3.08)) for x in (-3.4, 0.53)])
        self.add(workbench(), tag, scale)
        self.at("A tall teen")
        self.play(FadeOut(scale), FadeIn(person, shift=UP * 0.32), run_time=0.83)
        self.at("fits your typical", lead=0.35)
        self.play(Create(basket), person[-1].animate.set_fill(AMBER), run_time=1.05)
        self.at("or prototype")
        self.play(FadeIn(prototype), basket[1].animate.set_fill("#48667A"), run_time=1.05)
        self.at("Judging by that match")
        self.play(person[0].animate.set_fill("#BC9660"), person[2].animate.set_fill("#F0C66B", opacity=1),
                  basket[1].animate.set_fill("#86633C"), run_time=1.5)
        self.at("representativeness heuristic")
        self.play(swap(prototype, name, run_time=1.0))
        self.at("Say ten students", lead=0.85)
        self.play(FadeOut(VGroup(person, basket, name)), swap(tag, example), run_time=0.65)
        self.play(LaggedStart(*[FadeIn(icon) for icon in groups[0]], lag_ratio=0.15),
                  FadeIn(headings[0]), run_time=1.72)
        self.at("ninety do not", lead=0.28)
        rows = [VGroup(*groups[1][i:i + 9]) for i in range(0, 90, 9)]
        self.play(LaggedStart(*[FadeIn(row) for row in rows], lag_ratio=0.18),
                  FadeIn(headings[1]), run_time=1.65)
        self.at("ninety divided")
        self.play(FadeIn(math[0]), FadeIn(other_focus), run_time=0.6)
        self.at("by ten")
        self.play(FadeIn(math[1]), FadeIn(player_focus), run_time=0.62)
        self.at("gives nine times")
        self.play(FadeIn(math[2]), other_focus.animate.set_fill("#38667A"), run_time=1.12)
        self.at("Now count tall")
        self.play(FadeOut(math), FadeOut(player_focus), FadeOut(other_focus), run_time=0.52)
        self.play(LaggedStart(*[FadeIn(marker) for marker in markers], lag_ratio=0.5), run_time=1.38)
        self.finish()


class S04ConfirmationBias(SpokenScene):
    def construct(self):
        groups, headings = student_grid(), student_headings()
        markers = VGroup(*[T("Tall students?", 32, BLUE).move_to(pt(x, 3.08)) for x in (-3.4, 0.53)])
        tag = source_tag("made-up example")
        handset = phone()
        hunch = T("your hunch", 28).move_to(handset[1])
        gate = VGroup(*[slab(1.38, 0.34, AMBER, radius=0.08).move_to(pt(-0.1, y))
                        for y in (-1.57, 1.57)])
        bias = T("Confirmation bias", 41, AMBER, weight=BOLD).move_to(pt(-0.1, 3.13))
        good = boxed_label("praise", GREEN, size=33).move_to(pt(-4.42, 0.87))
        bad = battery_review(pt(-4.42, -0.8))
        bad.set_z_index(2)
        excluded = slab(4.85, 1.12, "#56343B").move_to(pt(-3.35, -0.80))
        barrier = slab(0.26, 1.05, CORAL, radius=0.09).move_to(pt(0.52, -0.8))
        log = slab(10.5, 0.18, BLUE, radius=0.08).move_to(pt(0, -2.12))
        self.add(workbench(), tag, *groups, headings, markers)
        self.at("Once a guess")
        self.play(FadeOut(VGroup(*groups, headings, markers)), swap(tag, source_tag()), run_time=0.65)
        self.play(FadeIn(handset, shift=LEFT * 0.45), run_time=0.68)
        self.play(FadeIn(hunch), run_time=0.44)
        self.at("confirmation bias")
        self.play(GrowFromCenter(gate), FadeIn(bias), run_time=1.35)
        self.at("seek supporting clues")
        self.play(FadeIn(good, shift=RIGHT * 0.2), run_time=0.64)
        self.play(good.animate.move_to(pt(1.37, 0.87)), run_time=0.89)
        self.at("skip opposing ones")
        self.play(GrowFromCenter(barrier), FadeIn(bad, shift=RIGHT * 0.3), run_time=1.24)
        self.at("Reading only phone")
        accepted = good.copy().move_to(pt(3.78, 0.89))
        self.play(swap(good, accepted, run_time=1.22))
        good = accepted
        self.at("while skipping")
        self.play(bad.animate.move_to(pt(-1.12, -0.8)), FadeIn(excluded), run_time=0.9, rate_func=rush_into)
        self.play(bad.animate.shift(LEFT * 0.82), run_time=0.72, rate_func=rush_from)
        self.at("flaws")
        self.play(excluded.animate.set_fill("#794348"), barrier.animate.set_fill("#DB5047"), run_time=1.18)
        self.at("hunt for counter")
        self.play(bad.animate.shift(RIGHT * 0.66), excluded.animate.set_fill("#472F38"), run_time=1.53)
        self.at("clues against your")
        self.play(Indicate(bad[0], color=CORAL, scale_factor=1.0), run_time=1.02)
        self.at("log every result")
        self.play(FadeOut(gate), FadeOut(bias), FadeOut(handset), FadeOut(hunch), FadeOut(excluded),
                  barrier.animate.shift(DOWN * 0.74).set_opacity(0), GrowFromCenter(log), run_time=0.63)
        self.play(good.animate.move_to(pt(-2.75, -1.17)),
                  bad.animate.move_to(pt(2.75, -1.17)), run_time=0.86)
        self.finish()


class S05GuidingIdeaFraming(SpokenScene):
    def construct(self):
        glass = lens(1.07).move_to(pt(-4.05, 0.95))
        slow = T("slow check", 35, BLUE).move_to(pt(0, 3.13))
        cues = VGroup(*[
            boxed_label(word, AMBER, size=30, box=(w, 0.72)).move_to(pt(x, -0.85))
            for word, w, x in (("recall", 2.0, -4.18), ("match", 2.0, -0.72),
                               ("supporting clues", 3.7, 3.55))
        ])
        cups, bars = yogurt()
        framing = T("Framing effect", 44, WHITE, weight=BOLD).move_to(pt(-0.92, 3.10))
        log = slab(10.5, 0.18, BLUE, radius=0.08).move_to(pt(0, -2.12))
        reviews = VGroup(boxed_label("praise", GREEN, size=33).move_to(pt(-2.75, -1.17)),
                         battery_review(pt(2.75, -1.17)))
        self.add(workbench(), source_tag(), log, reviews)
        self.at("Fast impressions")
        self.play(FadeOut(VGroup(log, reviews)), run_time=0.47)
        self.play(LaggedStart(*[FadeIn(cue) for cue in cues], lag_ratio=0.23), run_time=0.86)
        self.at("surface cues")
        self.play(FadeIn(glass), FadeIn(slow), run_time=0.51)
        self.play(glass.animate.shift(RIGHT * 7.3), run_time=1.12)
        self.at("Wording can shift", lead=0.65)
        self.play(FadeOut(VGroup(glass, slow, cues)), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(cup, shift=UP * 0.20) for cup in cups], lag_ratio=0.35),
                  run_time=1.55)
        self.at("numbers stay the same")
        self.play(LaggedStart(*[GrowFromEdge(bar, LEFT) for bar in bars], lag_ratio=0.2),
                  run_time=1.25)
        self.at("the framing effect")
        self.play(FadeIn(framing), run_time=1.36)
        self.at("Slow checks use")
        self.play(FadeIn(glass.move_to(pt(4.45, -0.32))), run_time=0.85)
        self.play(FadeIn(slow.move_to(pt(4.15, 1.14))), run_time=0.72)
        self.at("add up outcomes")
        self.play(Indicate(bars, color=BLUE, scale_factor=1.0), run_time=1.3)
        self.at("evidence against")
        self.play(FadeOut(glass), FadeOut(slow), run_time=1.18)
        self.finish()


def staged_options(side):
    """The selected components of a combined pair before summing them."""
    if side == 0:
        top, lower = "Sure +$240", "75%: −$1,000"
    else:
        top, lower = "25%: +$1,000", "Sure −$750"
    x = (-3.155, 3.675)[side]
    return VGroup(
        boxed_label(top, GREEN, size=34, box=(3.78, 0.88)).move_to(pt(x, 0.61)),
        boxed_label(lower, CORAL, size=34, box=(3.78, 0.88)).move_to(pt(x, -1.08)),
    )


class S06MoneySeparate(SpokenScene):
    def construct(self):
        tag = source_tag()
        data = source_tag(PAPER_1981)
        cups, bars = yogurt()
        framing = T("Framing effect", 44, WHITE, weight=BOLD).move_to(pt(-0.92, 3.10))
        decisions, options = separate_choices()
        _, alternatives = separate_choices(alternate=True)
        cohort = T("150 students · two choices each", 37, WHITE).move_to(pt(0, 3.14))
        self.add(workbench(), tag, cups, bars, framing)
        self.at("In 1981")
        self.play(FadeOut(VGroup(cups, bars, framing)), swap(tag, data), run_time=1.0)
        self.at("Tversky and Kahneman")
        self.play(LaggedStart(*[FadeIn(panel[0]) for panel in decisions], lag_ratio=0.26),
                  run_time=1.65)
        self.at("150 students", lead=0.28)
        self.play(FadeIn(cohort), run_time=1.02)
        self.at("two choices at once")
        self.play(LaggedStart(*[FadeIn(panel[1]) for panel in decisions], lag_ratio=0.35),
                  run_time=1.1)
        self.at("Take")
        self.play(FadeIn(options[0], shift=UP * 0.12), run_time=1.25)
        self.at("25 % shot")
        self.play(FadeIn(options[1], shift=UP * 0.12), run_time=1.45)
        self.at("Lose")
        self.play(FadeIn(options[2], shift=UP * 0.12), run_time=1.22)
        self.at("risk losing")
        self.play(FadeIn(options[3], shift=UP * 0.12), run_time=1.75)
        self.at("gamble otherwise", lead=0.3)
        self.play(Indicate(options[1][0], color=GREEN, scale_factor=1.0),
                  Indicate(options[3][0], color=CORAL, scale_factor=1.0), run_time=0.96)
        self.at("pays zero")
        self.play(swap(options[1], alternatives[1]), swap(options[3], alternatives[3]),
                  run_time=0.80)
        self.finish()


class S07MoneyMath(SpokenScene):
    def construct(self):
        decisions, original = separate_choices()
        _, alternates = separate_choices(alternate=True)
        cohort = T("150 students · two choices each", 37, WHITE).move_to(pt(0, 3.14))
        panels = combined_panels()
        left, right = staged_options(0), staged_options(1)
        selections = picked()
        gain, loss = (combined_row(0, row) for row in range(2))
        gain_focus, loss_focus = (calculation_focus(0, row) for row in range(2))
        bench = workbench()
        self.add(bench, source_tag(PAPER_1981), decisions, cohort,
                 original[0], alternates[1], original[2], alternates[3])
        self.at("73 % chose")
        self.play(FadeOut(cohort), run_time=0.5)
        self.play(FadeIn(selections), run_time=0.67)
        self.at("the sure gain")
        self.play(Indicate(original[0][0], color=AMBER, scale_factor=1.04), run_time=0.74)
        self.at("loss gamble")
        self.play(swap(alternates[3], original[3], run_time=0.58),
                  swap(alternates[1], original[1], run_time=0.58))
        self.play(Indicate(original[3][0], color=AMBER, scale_factor=1.04), run_time=1.31)
        self.at("Add that pair")
        self.play(FadeOut(decisions), run_time=0.30)
        self.play(
            original[0].animate.move_to(left[0]), original[1].animate.move_to(right[0]),
            original[2].animate.set_y(-0.37), original[3].animate.set_y(-1.62),
            run_time=0.34,
        )
        self.play(original[2].animate.set_x(right[1].get_x()),
                  original[3].animate.set_x(left[1].get_x()), run_time=0.66)
        self.play(original[2].animate.move_to(right[1]),
                  original[3].animate.move_to(left[1]), run_time=0.29)
        self.remove(*original)
        self.add(*left, *right)
        self.bring_to_back(bench, panels)
        self.play(swap(left[1], loss[0], run_time=0.43))
        self.at("240 minus")
        self.play(FadeIn(loss[1][0]), FadeIn(loss_focus), run_time=0.62)
        self.at("minus 1000")
        self.play(FadeIn(loss[1][1]), run_time=0.88)
        self.at("gives minus 760")
        self.play(FadeIn(loss[1][2]), loss_focus.animate.set_fill("#60343D"), run_time=1.17)
        self.at("Add zero instead", lead=0.55)
        self.play(swap(left[0], gain[0], run_time=0.42), FadeOut(loss_focus), run_time=0.46)
        self.play(FadeIn(gain_focus), run_time=0.42)
        self.play(LaggedStart(FadeIn(gain[1][0]), FadeIn(gain[1][1]), lag_ratio=0.46), run_time=0.96)
        self.at("keep 240")
        self.play(FadeIn(gain[1][2]), gain_focus.animate.set_fill("#3E593D"), run_time=1.05)
        self.play(FadeOut(gain_focus), run_time=0.68)
        self.finish()


class S07bOtherPair(SpokenScene):
    def construct(self):
        right = staged_options(1)
        gain, loss = (combined_row(1, row) for row in range(2))
        gain_focus, loss_focus = (calculation_focus(1, row) for row in range(2))
        self.add(workbench(), source_tag(PAPER_1981), combined_panels(),
                 combined_row(0, 0), combined_row(0, 1), picked(), *right)
        self.at("the other pair")
        self.play(right.animate.shift(LEFT * 0.52), run_time=0.57)
        self.play(swap(right[0], gain[0], run_time=0.56))
        self.at("1000 minus")
        self.play(FadeIn(gain[1][0]), FadeIn(gain_focus), run_time=0.55)
        self.at("minus 750 gives")
        self.play(FadeIn(gain[1][1]), run_time=0.8)
        self.at("gives 250")
        self.play(FadeIn(gain[1][2]), gain_focus.animate.set_fill("#3E593D"), run_time=1.04)
        self.at("0 minus 750", lead=0.52)
        self.play(swap(right[1], loss[0], run_time=0.53), FadeOut(gain_focus), run_time=0.54)
        self.play(FadeIn(loss[1][0]), FadeIn(loss_focus), run_time=0.48)
        self.at("minus 750 gives minus")
        self.play(FadeIn(loss[1][1]), run_time=0.96)
        self.at("gives minus 750")
        self.play(FadeIn(loss[1][2]), loss_focus.animate.set_fill("#60343D"), run_time=1.3)
        self.play(FadeOut(loss_focus), run_time=0.58)
        self.finish()


def prediction_cohort():
    return T("86 different students", 35, WHITE).move_to(pt(0, 3.13))


class S08Predict(SpokenScene):
    def construct(self):
        popularity = picked()
        cohort = prediction_cohort()
        gain = equation(("250", "− 240", "= $10"), pt(-0.5, -3.20), result_color=BLUE)
        loss = equation(("760", "− 750", "= $10"), pt(-0.5, -3.20), result_color=BLUE)
        highlights = [
            VGroup(*[row_outline(side, row, BLUE).set_fill("#243B49", 1) for side in range(2)])
            for row in range(2)
        ]
        worse = VGroup(*[row_outline(0, row, CORAL).set_fill("#57343D", 1) for row in range(2)])
        self.add(workbench(), combined_picture(), source_tag(PAPER_1981), popularity)
        self.at("For the gains")
        self.play(FadeIn(highlights[0]), run_time=0.94)
        self.at("250 minus 240")
        self.play(LaggedStart(FadeIn(gain[0]), FadeIn(gain[1]), lag_ratio=0.62), run_time=1.49)
        self.at("is $10")
        self.play(FadeIn(gain[2]), highlights[0][1].animate.set_fill("#38687C"), run_time=1.0)
        self.at("For the losses")
        self.play(FadeOut(VGroup(highlights[0], gain)), run_time=0.42)
        self.play(FadeIn(highlights[1]), run_time=0.82)
        self.at("760 minus 750")
        self.play(LaggedStart(FadeIn(loss[0]), FadeIn(loss[1]), lag_ratio=0.65), run_time=1.55)
        self.at("also 10")
        self.play(FadeIn(loss[2]), highlights[1][1].animate.set_fill("#385062"), run_time=0.94)
        self.at("The popular pair")
        self.play(FadeOut(VGroup(highlights[1], loss)), run_time=0.6)
        self.at("worse either way")
        self.play(LaggedStart(*[FadeIn(outline) for outline in worse], lag_ratio=0.5),
                  run_time=1.58)
        self.at("86 different students")
        self.play(FadeOut(VGroup(worse, popularity)), run_time=0.56)
        self.play(FadeIn(cohort), run_time=0.79)
        self.at("saw the combined")
        self.play(Indicate(cohort, color=BLUE, scale_factor=1.08), run_time=1.15)
        self.at("Which pair will", lead=0.15)
        self.play(FadeIn(response_question()), run_time=0.63)
        self.at("most pick", lead=0.05)
        self.play(GrowFromEdge(response_bar(), LEFT), run_time=1.53, rate_func=linear)
        self.finish()


class S09PredictPause(Scene):
    def construct(self):
        from layout_check import Checker

        self.camera.background_color = ManimColor(BG)
        self.add(workbench(), combined_picture(), source_tag(PAPER_1981),
                 prediction_cohort(), response_question(), response_bar())
        layout = Checker(self)
        layout.sample()
        self.wait(4.5)
        layout.sample()
        layout.flush()


def result_labels():
    return VGroup(T("0% worse", 30, CORAL).move_to(pt(-3.6, -3.16)),
                  T("100% better", 30, BLUE).move_to(pt(0.9, -3.16)))


def result_cohort():
    return T("86 of 86", 38, BLUE, weight=BOLD).move_to(pt(0, 3.13))


class S10Reveal(SpokenScene):
    def construct(self):
        question, cohort = response_question(), prediction_cohort()
        track, fill = response_bar(), response_fill()
        answers, count = result_labels(), result_cohort()
        more = T("$10 more either way", 37, BLUE, weight=BOLD).move_to(pt(0, 3.13))
        self.add(workbench(), combined_picture(), source_tag(PAPER_1981), cohort, question, track)
        self.at("All 86")
        self.play(FadeOut(question), GrowFromEdge(fill, LEFT), run_time=0.36,
                  rate_func=linear)
        self.at("chose the better")
        self.play(FadeIn(answers), swap(cohort, count), run_time=1.12)
        self.at("With the outcome")
        self.play(LaggedStart(*[Create(row_outline(side, row, BLUE))
                                for row in range(2) for side in range(2)], lag_ratio=0.38),
                  run_time=2.45)
        self.at("paid $10")
        self.play(swap(count, more, run_time=0.96))
        self.finish()


def replication_segments():
    return VGroup(*[
        slab(0.37, 0.83, WELL, "#617185", 0.09).move_to(pt(-5.19 + i * 0.43, -0.20))
        for i in range(17)
    ])


def handoff_pictures():
    cards = VGroup(*[slab(2.98, 3.55, WELL, WHITE, 0.2).move_to(pt(x, -0.53))
                     for x in (-4.35, -0.92)])
    questions = VGroup(*[T("?", 86, WHITE).move_to(card) for card in cards])
    checklist = slab(3.6, 3.55, WELL, BLUE, 0.2).move_to(pt(3.46, -0.53))
    rows = VGroup()
    for y in (0.35, -0.52, -1.39):
        box = Square(side_length=0.34, color=BLUE, stroke_width=3.4).move_to(pt(2.35, y))
        line = Line(pt(2.82, y), pt(4.74, y), color=GREY, stroke_width=3)
        rows.add(VGroup(box, line))
    return cards, questions, checklist, rows


class S11ReplicationHandoff(SpokenScene):
    def construct(self):
        data = source_tag(PAPER_1981)
        current_data = source_tag(PAPER_2020)
        scene_result = VGroup(
            combined_picture(), response_bar(), response_fill(), result_labels(),
            T("$10 more either way", 37, BLUE, weight=BOLD).move_to(pt(0, 3.13)),
            *[row_outline(side, row, BLUE) for row in range(2) for side in range(2)],
        )
        title = replication_header()
        countries = T("19 countries", 34, BLUE).move_to(pt(0, 0.82))
        segments = replication_segments()
        total = T("16 of 17 items", 40, BLUE, weight=BOLD).move_to(pt(-1.75, -0.90))
        smaller = T("smaller average shifts", 30, WHITE).move_to(pt(-1.75, -1.73))
        variation = T("∿", 85, BLUE).move_to(pt(4.17, -0.25))
        country_label = T("varies by country", 30, WHITE).move_to(pt(4.17, -1.11))
        wave_tag = T("schematic", 28, GREY).move_to(pt(4.17, -1.75))
        cards, questions, checklist, rows = handoff_pictures()
        outbreak = T("Outbreak wording", 36, WHITE).move_to(pt(-2.63, 1.78))
        fair_test = T("Test your hunch", 36, BLUE).move_to(pt(3.46, 1.78))
        self.add(workbench(), data, scene_result)
        self.at("and colleagues retested")
        self.play(FadeOut(scene_result), FadeOut(data), run_time=0.50)
        self.play(LaggedStart(*[FadeIn(segment) for segment in segments], lag_ratio=0.10),
                  run_time=0.90)
        self.at("1979 risk choices")
        self.play(FadeIn(title, shift=UP * 0.13), run_time=1.12)
        self.at("across 19 countries", lead=0.3)
        self.play(FadeIn(countries), run_time=1.13)
        self.at("in 2020")
        self.play(FadeIn(current_data), run_time=0.67)
        self.at("16 of 17 items", lead=1.1)
        self.play(LaggedStart(*[segment.animate.set_fill(BLUE).set_stroke(BLUE)
                                for segment in segments[:16]], lag_ratio=0.15),
                  FadeIn(total), run_time=1.0)
        self.at("smaller average shifts")
        self.play(FadeIn(smaller), run_time=1.10)
        self.at("country differences")
        self.play(FadeIn(variation), run_time=0.55)
        self.play(FadeIn(country_label), FadeIn(wave_tag), run_time=0.76)
        self.at("Next check outbreak")
        self.play(FadeOut(VGroup(title, countries, segments, total, smaller, variation,
                                 country_label, wave_tag)), swap(current_data, source_tag()), run_time=0.67)
        self.play(FadeIn(cards, shift=UP * 0.16), run_time=0.72)
        self.play(FadeIn(outbreak), FadeIn(questions), run_time=0.63)
        self.at("design a fair test")
        self.play(FadeIn(checklist, shift=UP * 0.15), run_time=0.80)
        self.play(FadeIn(fair_test), run_time=0.68)
        self.at("Pause count")
        self.play(LaggedStart(*[Create(row) for row in rows], lag_ratio=0.34), run_time=1.88)
        self.finish()


class S12End(EndCard):
    LINE = "Check real counts, combined math, and evidence against your hunch."
