"""When Ink and Letters Clash — a tabletop film about selective attention."""

from bp_parts import *
from bp_style import EndCard

# Blue: ink clue and solid-square baseline. Red: printed word and mismatched
# color naming. Green: rule. Purple: mismatched-ink word reading. Gold: time
# and differences. Activity sheets use the actual, darker marker inks.
PURPLE = "#A888E0"
PAPER = "#FBF8F1"
PAPER_SHADOW = "#282C36"
CHARCOAL = "#242937"
AXIS_INK = "#505669"
DARK_GOLD = "#8C5A12"
INK_RED, INK_BLUE, INK_GREEN, INK_PURPLE = "#BA2637", "#1755B8", "#147044", "#673CB2"
MARKER_INKS = (INK_RED, INK_BLUE, INK_GREEN, INK_PURPLE)
COLOR_NAMES = ("RED", "BLUE", "GREEN", "PURPLE")

CARD_AT = (-3.26, -0.16, 0)
GRID_AT = (-1.67, -0.12, 0)
STOPWATCH_AT = (4.48, -0.18, 0)
GATE_X = 4.04
INK_Y, WORD_Y = 0.78, -0.95
COLOR_NAMING = (110.3, 63.3)
WORD_READING = (43.3, 41.0)
PREDICTION = "Will the name still pull?"

# Each row contains every ink once. The word offset rotates by row, so every
# one of the twelve ordered word/ink mismatches appears exactly once.
INK_ROWS = ((1, 2, 3, 0), (3, 0, 1, 2), (0, 3, 2, 1))


def point(x, y):
    return np.array([x, y, 0.0])


def paper(at=CARD_AT, width=5.52, height=5.20):
    face = RoundedRectangle(
        width=width, height=height, corner_radius=0.19,
        stroke_width=0, fill_color=PAPER, fill_opacity=1,
    ).move_to(at)
    shadow = face.copy().set_fill(PAPER_SHADOW).shift(DOWN * 0.096 + RIGHT * 0.085)
    return VGroup(shadow, face)


def color_card():
    word = T("RED", 126, INK_BLUE, weight=BOLD).move_to(CARD_AT)
    return paper(), word


def timer(at=STOPWATCH_AT, radius=0.93, hand=False):
    center = np.array(at)
    rim = Circle(radius=radius, color=GOLD, stroke_width=5).move_to(center)
    neck = Line(center + UP * radius * 1.08, center + UP * radius * 1.25, color=GOLD, stroke_width=5)
    crown = Line(neck.get_end() + LEFT * radius * 0.19,
                 neck.get_end() + RIGHT * radius * 0.19, color=GOLD, stroke_width=6)
    body = VGroup(rim, neck, crown)
    if not hand:
        return body
    needle = Line(center, center + UP * radius * 0.69, color=GOLD, stroke_width=5)
    hub = Dot(center, radius=0.068, color=GOLD)
    return VGroup(body, needle, hub), needle


def swatch(at, color=BLUE, width=1.15, height=0.71):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.10,
        fill_color=color, fill_opacity=1, stroke_width=0,
    ).move_to(at)


def word_outline(at, width=2.4):
    return T("RED", 41, RED, weight=BOLD).set_fill(opacity=0).set_stroke(RED, width=width).move_to(at)


def lane(x0, x1, y, color, width=5):
    half = 0.024 * width
    tip = max(0.24, half + 0.11)
    shoulder = x1 - 0.36
    return Polygon(point(x0, y - half), point(shoulder, y - half), point(shoulder, y - tip),
                   point(x1, y), point(shoulder, y + tip), point(shoulder, y + half),
                   point(x0, y + half), fill_color=color, fill_opacity=1, stroke_width=0)


def clues():
    return swatch(point(0.32, INK_Y)), word_outline(point(0.32, WORD_Y))


def split_clue_world():
    return (*color_card(), *clues(), timer(), scope_tag(size=28))


def clue_lanes(strong=False):
    return (
        lane(1.14, 3.55, INK_Y, BLUE),
        lane(1.14, 5.41 if strong else 3.55, WORD_Y, RED, width=17 if strong else 5),
    )


def clue_labels():
    return (
        T("ink color", 32, BLUE).move_to(point(2.34, 1.46)),
        T("printed word", 32, RED).move_to(point(2.34, -1.99)),
    )


def gate(picture=False, opened=False):
    hinge = point(GATE_X, 1.41)
    upper_tip = point(GATE_X + 1.14, 1.41) if opened else point(GATE_X, 0.27)
    upper = Line(hinge, upper_tip, color=GREEN, stroke_width=14)
    lower = Line(point(GATE_X, -0.35), point(GATE_X, -1.55), color=GREEN, stroke_width=14)
    label = boxed_label("opposite rule" if picture else "ink color", GREEN, size=31, pad=0.19)
    label.move_to(point(GATE_X, 2.16))
    return upper, lower, label


def passed_gate():
    ink, outline = clues()
    ink.move_to(point(5.53, INK_Y))
    outline.move_to(point(3.23, WORD_Y))
    return (*color_card(), ink, outline, *gate(opened=True), scope_tag(size=28))


def open_ink_gate(scene, upper, ink, duration):
    scene.play(Rotate(upper, PI / 2, about_point=upper.get_start()), run_time=0.45)
    scene.play(ink.animate.move_to(point(5.53, INK_Y)), run_time=duration)


def square_sheet(words=False, at=GRID_AT, step_x=1.99, step_y=1.32, text_size=43):
    # A spot's diameter matches the nominal cap height of the printed names.
    dot_radius = text_size * 0.005
    rows = VGroup()
    for r, row in enumerate(INK_ROWS):
        cells = VGroup()
        for c, ink in enumerate(row):
            center = np.array(at) + point((c - 1.5) * step_x, (1 - r) * step_y)
            color = MARKER_INKS[ink]
            if words:
                name = (ink - r - 1) % len(COLOR_NAMES)
                mark = T(COLOR_NAMES[name], text_size, color, weight=BOLD,
                         font="Avenir Next Condensed").move_to(center)
            else:
                mark = Dot(center, radius=dot_radius, color=color)
            cells.add(mark)
        rows.add(cells)
    return rows


def scan_rows(scene, rows, hand, duration, angle):
    pointer = Triangle(color=DARK_GOLD, fill_opacity=1, stroke_width=0).scale(0.105)
    pointer.set_z_index(2)
    paths = [
        Line(row[0].get_center() + DOWN * 0.59, row[-1].get_center() + DOWN * 0.59)
        for row in rows
    ]
    for path in paths:
        progress = path.copy().set_stroke(GOLD, width=23)
        path.shift(UP * 0.04)
        pointer.move_to(path.get_start())
        scene.add(pointer)
        scene.play(Create(progress), MoveAlongPath(pointer, path),
                   Rotate(hand, angle / len(paths), about_point=hand.get_start()),
                   run_time=duration / len(paths), rate_func=linear)
        scene.remove(pointer, progress)


def clock_example(complete=False):
    origin = point(0.0, 0.02)
    clock, hand = timer(origin, 2.30, hand=True)
    angle = PI / 2 - 1.04
    delta = -1.52
    hand.rotate(-1.04 + (delta if complete else 0), about_point=origin)
    direction = point(np.cos(angle), np.sin(angle))
    baseline = Line(origin + 1.91 * direction, origin + 2.13 * direction,
                    color=GOLD, stroke_width=5)
    extra = Arc(radius=1.91, start_angle=angle, angle=delta, arc_center=origin,
                color=GOLD, stroke_width=12)
    label = T("Baseline", 34, GOLD, weight=BOLD).move_to(point(3.91, 1.18))
    effect = T("Interference", 38, TEXT, weight=BOLD).move_to(point(-4.43, 0.32))
    caveat = T("One slip ≠ proof", 32, TEXT).move_to(point(-4.43, -0.57))
    return clock, hand, baseline, extra, label, effect, caveat, scope_tag("schematic example", size=28)


def chart_paper():
    return paper(at=point(0, -0.03), width=12.32, height=6.36)


def chart_axes():
    axes = Plot(
        box=(-4.78, 0.66, -2.05, 1.99), xr=(0, 5.44), yr=(0, 120),
        yticks=(0, 30, 60, 90, 120), ylabel="Seconds", color=AXIS_INK, size=28, label_size=29,
    )
    axes.ylabel.shift(UP * 0.13)
    return axes


def chart_title(reading=False):
    title = "Word reading" if reading else "Stroop: color naming"
    return T(title, 41, CHARCOAL, weight=BOLD).move_to(point(2.65, 2.48))


def chart_bar(axes, index, reading=False):
    values = WORD_READING if reading else COLOR_NAMING
    names = ("Mismatched\nink", "Black ink") if reading else ("Mismatched\nwords", "Solid\nsquares")
    colors = (PURPLE, CHARCOAL) if reading else (RED, BLUE)
    x = (1.25, 3.68)[index]
    foot, head = axes.pt(x, 0), axes.pt(x, values[index])
    bar = Rectangle(
        width=1.42, height=head[1] - foot[1], fill_color=colors[index], fill_opacity=1,
        stroke_color=WHITE, stroke_width=2.5 if reading and index == 1 else 0,
    ).move_to((foot + head) / 2)
    label = VGroup(*[T(line, 29, CHARCOAL, weight=SEMIBOLD) for line in names[index].splitlines()])
    label.arrange(DOWN, buff=0.07).move_to(foot + DOWN * 0.19, aligned_edge=UP)
    return VGroup(bar, label)


def gap_bracket(axes, values):
    low, high = (axes.pt(5.08, value) for value in reversed(values))
    return VGroup(
        Line(low + LEFT * 0.16, low + RIGHT * 0.16, color=DARK_GOLD, stroke_width=4),
        Line(low, high, color=DARK_GOLD, stroke_width=4),
        Line(high + LEFT * 0.16, high + RIGHT * 0.16, color=DARK_GOLD, stroke_width=4),
    )


def gap_fill(axes):
    low, high = (axes.pt(1.25, value) for value in reversed(COLOR_NAMING))
    return Rectangle(width=1.42, height=high[1] - low[1], stroke_width=0,
                     fill_color=GOLD, fill_opacity=1).move_to((low + high) / 2)


def rise_from_bottom(bar):
    bar.save_state()
    bar.stretch_to_fit_height(0.001, about_edge=DOWN)
    return Restore(bar)


def formula(text, y, size=38, color=CHARCOAL):
    return T(text, size, color, weight=SEMIBOLD).move_to(point(3.18, y))


def difference_terms(reading=False):
    text = "Mismatched time\n− black-ink time" if reading else "Word time − square time"
    return formula(text, 1.17, 32)


def chart_equation(values):
    first, second = values
    expression = formula(f"{first:g} s − {second:g} s", 0.14, 41)
    result = formula(f"= {round(first - second, 1):g} s", -1.04, 55, DARK_GOLD)
    return expression, result


def recorded_chart(reading=False):
    axes = chart_axes()
    dataset = WORD_READING if reading else COLOR_NAMING
    return (chart_paper(), axes, chart_title(reading), chart_bar(axes, 0, reading),
            chart_bar(axes, 1, reading), gap_bracket(axes, dataset))


def animate_bars(scene, axes, reading=False):
    first, second = chart_bar(axes, 0, reading), chart_bar(axes, 1, reading)
    values = WORD_READING if reading else COLOR_NAMING
    equation, result = chart_equation(values)
    first_value = formula(f"{values[0]:g} s", 0.14, 41)
    scene.at("43 .3" if reading else "110 .3")
    scene.play(rise_from_bottom(first[0]), FadeIn(first_value), run_time=0.93)
    scene.play(FadeIn(first[1]), run_time=0.24)
    scene.at("minus 41" if reading else "minus 63")
    scene.play(rise_from_bottom(second[0]), swap(first_value, equation, 0.73), run_time=0.79)
    scene.play(FadeIn(second[1]), run_time=0.25)
    return equation, result


def sun(at, radius=0.25):
    disk = Dot(at, radius=radius * 0.64, color=GOLD)
    rays = VGroup(*[
        Line(np.array(at) + radius * 0.83 * point(np.cos(a), np.sin(a)),
             np.array(at) + radius * 1.27 * point(np.cos(a), np.sin(a)), color=GOLD, stroke_width=3.5)
        for a in np.arange(8) * TAU / 8
    ])
    return VGroup(disk, rays)


def moon(at, radius=0.25, color=INK_BLUE):
    disk = Circle(radius=radius)
    cut = Circle(radius=radius * 0.79).shift(point(radius * 0.50, radius * 0.38))
    return Difference(disk, cut, fill_color=color, fill_opacity=1, stroke_width=0).move_to(at)


def picture_sheet():
    rows = VGroup()
    for r, row in enumerate(("SMSM", "MSSM", "SMMS")):
        icons = VGroup()
        for c, item in enumerate(row):
            at = np.array(CARD_AT) + point((c - 1.5) * 1.17, (1 - r) * 1.42)
            icons.add(sun(at, 0.36) if item == "S" else moon(at, 0.39))
        rows.add(icons)
    return rows


def picture_rule(flipped=False):
    sun_y, moon_y = -0.48, -1.76
    sources = VGroup(sun(point(1.48, sun_y), 0.34), moon(point(1.48, moon_y), 0.34, BLUE))
    arrows = VGroup(lane(2.14, 4.39, sun_y, GREEN), lane(2.14, 4.39, moon_y, GREEN))
    sun_dest, moon_dest = (moon_y, sun_y) if flipped else (sun_y, moon_y)
    label = boxed_label("Picture rule", GREEN, size=30, pad=0.19).move_to(point(3.37, 0.48))
    return sources, arrows, sun(point(5.10, sun_dest), 0.34), moon(point(5.10, moon_dest), 0.34, BLUE), label


def prediction():
    question = question_card(PREDICTION, y=2.53, size=37, color=TEXT, max_w=5.9)
    question.question.set_x(3.20)
    choices = VGroup(
        boxed_label("Yes", size=31, box=(1.70, 0.76), pad=0.16),
        boxed_label("No", size=31, box=(1.70, 0.76), pad=0.16),
    ).arrange(RIGHT, buff=0.34).move_to(point(3.36, 1.48))
    for choice in choices:
        choice.box.set_fill(PAPER, 1).set_stroke(PAPER)
        choice.label.set_color(CHARCOAL)
    question.add(choices)
    question.chips = choices
    return question


def picture_timer():
    return timer(point(5.99, -2.97), 0.52)


def flipped_rule_focus():
    return RoundedRectangle(width=4.84, height=2.45, corner_radius=0.20, stroke_width=0,
                            fill_color="#315042", fill_opacity=1).move_to(point(3.34, -1.17)).set_z_index(-1)


def predict_world():
    return paper(), picture_sheet(), picture_timer(), *picture_rule(flipped=True), prediction(), flipped_rule_focus()


def marker(color, x):
    barrel = RoundedRectangle(width=1.06, height=0.26, corner_radius=0.10,
                              fill_color=PAPER, fill_opacity=1, stroke_width=0)
    cap = RoundedRectangle(width=0.46, height=0.27, corner_radius=0.09,
                           fill_color=color, fill_opacity=1, stroke_width=0).next_to(barrel, LEFT, buff=-0.10)
    return VGroup(barrel, cap).move_to(point(x, -2.98)).rotate(0.12)


def activity_pair():
    left, right = point(-3.24, 0.24), point(3.24, 0.24)
    return (
        paper(left, 6.12, 4.72), paper(right, 6.12, 4.72),
        square_sheet(at=left, step_x=1.49, step_y=1.17, text_size=30),
        square_sheet(words=True, at=right, step_x=1.49, step_y=1.17, text_size=30),
    )


class S00Hook(SpokenScene):
    def construct(self):
        card, word = color_card()
        stopwatch = timer()
        self.add(card, word, stopwatch)
        self.at("why can blue")
        word.set_z_index(2)
        focus = SurroundingRectangle(word, buff=0.36, corner_radius=0.14,
                                     color=INK_BLUE, stroke_width=0)
        focus.set_fill("#C8DAF5", opacity=1).set_z_index(1)
        self.play(GrowFromEdge(focus, LEFT), run_time=1.47)
        self.at("your eyes take in")
        self.play(focus.animate.set_fill("#E6EDF9"), run_time=1.15)
        self.at("the letters together")
        self.play(focus.animate.set_stroke(INK_BLUE, width=3), run_time=0.57)
        self.at("if you read")
        self.play(focus.animate.set_fill("#F4CED0").set_stroke(INK_RED, width=3), run_time=1.49)
        self.at("different answers")
        ink, outline = clues()
        tag = scope_tag(size=28)
        self.play(
            FadeOut(focus),
            FadeIn(ink, shift=ink.get_center() - word.get_center()),
            FadeIn(outline, shift=outline.get_center() - word.get_center()),
            FadeIn(tag),
            run_time=1.56,
        )
        self.at("the rule asks for")
        self.play(ink.animate.scale(1.55).shift(RIGHT * 0.30),
                  rate_func=there_and_back, run_time=1.48)
        self.finish()


class S01Title(TitleCard):
    TITLE = "When Ink and Letters Clash"
    LESSON = "Color Words Gone Wrong"

    def construct(self):
        self.add(*split_clue_world())
        heading = T(self.TITLE, 55, font=TITLE_FONT).move_to(point(0, 3.16))
        self.play(FadeIn(heading), run_time=0.44)
        self.wait(1.12)
        self.play(FadeOut(heading), run_time=0.44)


class S02ParallelClues(SpokenScene):
    def construct(self):
        card, word, ink, outline, clock, tag = split_clue_world()
        self.add(card, word, ink, outline, clock, tag)
        blue_path, red_path = clue_lanes()
        self.at("those two clues arrive")
        self.play(FadeOut(clock), GrowFromEdge(blue_path, LEFT), GrowFromEdge(red_path, LEFT),
                  run_time=1.88)
        self.at("or in parallel")
        self.play(FadeIn(VGroup(*clue_labels())), run_time=0.54)
        self.at("reading is a strong habit")
        self.play(Transform(red_path, lane(1.14, 4.50, WORD_Y, RED, width=12)), run_time=1.31)
        self.at("pull you towards")
        self.play(Transform(red_path, clue_lanes(strong=True)[1]), run_time=1.49)
        self.at("researchers still debate")
        disc = Dot(point(2.30, 2.75), radius=0.64, color=GOLD)
        question = T("?", 67, CHARCOAL, weight=BOLD).move_to(disc)
        self.play(GrowFromCenter(disc), run_time=0.83)
        self.play(FadeIn(question), run_time=0.31)
        self.finish()


class S03SelectiveAttention(SpokenScene):
    def construct(self):
        card, word = color_card()
        ink, outline = clues()
        blue_path, red_path = clue_lanes(strong=True)
        lanes = VGroup(blue_path, red_path, *clue_labels())
        tag = scope_tag(size=28)
        self.add(card, word, ink, outline, lanes, tag)
        self.at("both clues arrive together")
        self.play(Transform(blue_path, lane(1.14, 5.56, INK_Y, BLUE, width=10)),
                  Transform(red_path, lane(1.14, 5.56, WORD_Y, RED, width=17)), run_time=1.50)
        self.at("leaves some pull")
        self.play(Transform(red_path, lane(1.14, 6.08, WORD_Y, RED, width=23)), run_time=1.61)
        self.at("to say blue")
        upper, lower, label = gate()
        self.play(FadeOut(lanes), run_time=0.32)
        self.play(GrowFromCenter(upper), GrowFromCenter(lower), run_time=0.51)
        self.at("follow the ink rule", lead=0.30)
        self.play(FadeIn(label), run_time=0.20)
        open_ink_gate(self, upper, ink, 0.90)
        self.at("holding back the word", lead=0.05)
        self.play(outline.animate.move_to(point(3.23, WORD_Y)).set_stroke(width=3.4), run_time=1.27)
        self.play(outline.animate.set_stroke(width=2.4), run_time=0.50)
        self.at("that choice is called")
        self.play(FadeIn(caption("Selective attention", size=39, y=-3.32)), run_time=1.25)
        self.finish()


class S04BaselineAndInterference(SpokenScene):
    def construct(self):
        card, word, *clue_diagram = passed_gate()
        attention = caption("Selective attention", size=39, y=-3.32)
        clock, hand = timer(hand=True)
        self.add(card, word, *clue_diagram, attention)
        self.at("measure that pull")
        self.play(FadeOut(VGroup(word, *clue_diagram, attention)), run_time=0.47)
        self.play(Transform(card, paper(GRID_AT, 8.88)), FadeIn(clock), run_time=1.42)
        self.at("time a player")
        spots = square_sheet()
        self.play(LaggedStart(*[FadeIn(row, shift=UP * 0.09) for row in spots], lag_ratio=0.27),
                  run_time=0.60)
        self.at("naming plane spots")
        scan_rows(self, spots, hand, 2.50, -TAU * 0.57)
        self.at("a baseline")
        baseline = T("Baseline", 36, GOLD, weight=BOLD).move_to(point(4.48, -1.65))
        self.play(FadeIn(baseline), run_time=0.53)
        self.at("then time them")
        self.play(FadeOut(baseline), Rotate(hand, TAU * 0.57, about_point=hand.get_start()), run_time=0.64)
        self.at("naming ink colors")
        words = square_sheet(words=True)
        morph_rows = [
            Succession(
                AnimationGroup(*[ShrinkToCenter(dot) for dot in dots], run_time=0.36),
                FadeIn(labels, run_time=0.55),
            )
            for dots, labels in zip(spots, words)
        ]
        self.play(LaggedStart(*morph_rows, lag_ratio=0.71),
                  Rotate(hand, -0.65, about_point=hand.get_start()), run_time=2.17)
        self.at("matching sizes")
        scan_rows(self, words, hand, 3.37, -TAU * 0.59)
        self.at("added time or errors")
        example, example_hand, mark, extra, label, effect, caveat, tag = clock_example()
        self.play(FadeOut(words), run_time=0.28)
        self.play(FadeOut(card), Transform(clock, example), run_time=0.69)
        # Switch to the actual components of the close-up before animating its hand.
        self.remove(clock)
        self.add(example)
        self.play(Create(mark), FadeIn(label), FadeIn(tag), run_time=0.44)
        self.play(Create(extra), Rotate(example_hand, -1.52, about_point=example_hand.get_start()),
                  run_time=1.10, rate_func=linear)
        self.at("interference", lead=-0.02)
        self.play(FadeIn(effect), run_time=0.42)
        self.at("one slip alone")
        self.play(FadeIn(caveat), run_time=1.06)
        self.finish()


class S05StroopInkMath(SpokenScene):
    def construct(self):
        dial_example, _, mark, arc, baseline, effect, caveat, tag = clock_example(complete=True)
        axes = chart_axes()
        self.add(dial_example, mark, arc, baseline, effect, caveat, tag)
        self.at("in 1935")
        self.play(FadeOut(VGroup(mark, arc, baseline, effect, caveat, tag)), run_time=0.34)
        self.play(FadeOut(dial_example), FadeIn(chart_paper()), run_time=0.86)
        year = formula("1935", 1.14, 60)
        self.play(FadeIn(year), run_time=0.57)
        self.at("john ridley")
        self.play(Create(axes.axes), run_time=1.02)
        self.play(FadeIn(VGroup(axes.ticks, axes.tick_labels, axes.ylabel)), run_time=0.62)
        self.at("college students naming colors")
        self.play(FadeIn(chart_title()), run_time=0.54)
        self.at("on 100 item cards")
        items = formula("100 items per card", 1.14, 38)
        self.play(swap(year, items, run_time=0.87))
        self.at("subtract the solid square")
        self.play(swap(items, difference_terms(), run_time=0.91))
        self.at("from the average")
        square = Square(side_length=0.69, fill_color=INK_BLUE, fill_opacity=1, stroke_width=0)
        square.move_to(point(4.40, -1.05))
        self.play(GrowFromCenter(square), run_time=0.91)
        self.at("naming ink on mismatched")
        word = T("RED", 55, INK_BLUE, weight=BOLD).move_to(point(2.01, -1.05))
        self.play(FadeIn(word), run_time=0.75)
        self.at("that's 110", lead=0.40)
        self.play(FadeOut(VGroup(word, square)), run_time=0.33)
        equation, result = animate_bars(self, axes)
        self.at("the gap was")
        self.play(Create(gap_bracket(axes, COLOR_NAMING)), rise_from_bottom(gap_fill(axes)), run_time=0.78)
        self.at("47 seconds")
        self.play(FadeIn(result), run_time=0.72)
        self.finish()


class S05bStroopEffect(SpokenScene):
    def construct(self):
        card, axes, title, first, second, gap = recorded_chart()
        fill = gap_fill(axes)
        subtraction = difference_terms()
        equation, result = chart_equation(COLOR_NAMING)
        self.add(card, axes, title, first, second, gap, fill, subtraction, equation, result)
        self.at("divide those")
        division = formula("Extra time ÷ starting time", 1.17, 32)
        self.play(swap(subtraction, division, run_time=0.80),
                  FadeOut(VGroup(equation, result)), run_time=0.80)
        self.at("47 seconds")
        extra = round(COLOR_NAMING[0] - COLOR_NAMING[1], 1)
        baseline = COLOR_NAMING[1]
        numerator = formula(f"{extra:g}", 0.24, 45, DARK_GOLD)
        rule = Line(point(2.24, -0.24), point(4.12, -0.24), color=AXIS_INK, stroke_width=4)
        self.play(FadeIn(numerator), GrowFromCenter(rule), run_time=0.65)
        self.at("by 63 .3")
        denominator = formula(f"{baseline:g}", -0.77, 45, INK_BLUE)
        self.play(FadeIn(denominator), run_time=0.80)
        self.at("the starting time")
        self.play(Indicate(second[0], color=INK_BLUE, scale_factor=1.0), run_time=1.52)
        self.at("about 74")
        percent = formula(f"{extra:g} ÷ {baseline:g} ≈ {extra / baseline:.0%}", -0.23, 46)
        self.play(swap(VGroup(numerator, denominator, rule), percent, run_time=1.10))
        self.at("ink naming slowdown")
        self.play(gap.animate.set_stroke(width=7), fill.animate.set_fill(YELLOW), run_time=1.54)
        self.at("is the stroup effect", lead=0.10)
        effect = formula("Stroop effect", -0.23, 51)
        self.play(FadeOut(division), swap(percent, effect, run_time=1.30), run_time=1.30)
        self.at("found that slowdown")
        self.play(gap.animate.set_stroke(width=4), FadeOut(fill), run_time=0.41)
        fill = gap_fill(axes)
        self.play(rise_from_bottom(fill), run_time=0.96)
        self.at("selective attention chooses")
        self.play(FadeOut(VGroup(axes, title, first, second, gap, fill, effect)), run_time=0.44)
        compact, word = color_card()
        self.play(Transform(card, compact), FadeIn(word), run_time=0.57)
        ink, outline = clues()
        upper, lower, label = gate(opened=True)
        self.play(FadeIn(VGroup(ink, outline, upper, lower, label, scope_tag(size=28))), run_time=0.32)
        self.at("one clue", lead=0.04)
        self.play(ink.animate.move_to(point(5.53, INK_Y)), run_time=0.94)
        self.at("holding a competing")
        self.play(outline.animate.move_to(point(3.23, WORD_Y)), run_time=1.18)
        self.finish()


class S06StroopWordFlip(SpokenScene):
    def construct(self):
        compact, word, *diagram = passed_gate()
        self.add(compact, word, *diagram)
        self.at("for word reading")
        self.play(FadeOut(VGroup(*diagram)), run_time=0.41)
        self.play(Transform(compact, chart_paper()), run_time=0.60)
        axes, title = chart_axes(), chart_title(reading=True)
        self.play(Succession(FadeOut(word, run_time=0.27), Create(axes.axes, run_time=0.60)),
                  FadeIn(title, run_time=0.76))
        self.play(FadeIn(VGroup(axes.ticks, axes.tick_labels, axes.ylabel)), run_time=0.44)
        self.at("read 100 color words")
        items = formula("100 words per card", 1.14, 38)
        self.play(FadeIn(items), run_time=0.72)
        self.at("subtract the black ink")
        subtraction = difference_terms(reading=True)
        self.play(swap(items, subtraction, run_time=0.87))
        self.at("mismatched ink average")
        self.play(Indicate(subtraction, color=INK_PURPLE, scale_factor=1.0), run_time=1.40)
        equation, result = animate_bars(self, axes, reading=True)
        self.at("or 2 .3")
        self.play(GrowFromCenter(gap_bracket(axes, WORD_READING)), FadeIn(result), run_time=0.78)
        self.at("no clear evidence")
        note = formula("Slowdown unclear", -0.23, 44)
        self.play(swap(VGroup(subtraction, equation, result), note, run_time=1.16))
        self.at("mismatched ink slowed", lead=0.05)
        self.play(Indicate(note, color=INK_PURPLE, scale_factor=1.0), run_time=1.06)
        self.finish()


class S07PredictPictures(SpokenScene):
    def construct(self):
        chart, *data = recorded_chart(reading=True)
        note = formula("Slowdown unclear", -0.23, 44)
        self.add(chart, *data, note)
        self.at("what if your child")
        self.play(FadeOut(VGroup(*data, note)), run_time=0.59)
        card, word = color_card()
        clock = picture_timer()
        self.play(Transform(chart, card), FadeIn(clock), FadeIn(word), run_time=1.22)
        self.at("picture 12 suns")
        self.play(FadeOut(word), run_time=0.35)
        pictures = picture_sheet()
        self.play(LaggedStart(*[FadeIn(row, shift=UP * 0.14) for row in pictures],
                              lag_ratio=0.58), run_time=1.55)
        self.at("first name each picture")
        sources, arrows, sun_dest, moon_dest, tag = picture_rule()
        self.play(FadeIn(sources), FadeIn(tag), run_time=0.40)
        self.play(LaggedStart(*[GrowFromEdge(a, LEFT) for a in arrows], lag_ratio=0.18),
                  FadeIn(sun_dest), FadeIn(moon_dest), run_time=0.85)
        self.at("flip the rule")
        sun_start, moon_start = sun_dest.get_center(), moon_dest.get_center()
        self.play(MoveAlongPath(sun_dest, ArcBetweenPoints(sun_start, moon_start, angle=-1.36)),
                  MoveAlongPath(moon_dest, ArcBetweenPoints(moon_start, sun_start, angle=-1.36)),
                  run_time=1.47)
        self.at("say moon for sun")
        beam = RoundedRectangle(width=4.77, height=0.99, corner_radius=0.20, stroke_width=0,
                                fill_color="#335243", fill_opacity=1).set_z_index(-1)
        beam.move_to(point(3.35, arrows[0].get_y()))
        self.play(GrowFromEdge(beam, LEFT), run_time=0.70)
        self.at("and sun for moon", lead=0.05)
        self.play(beam.animate.set_y(arrows[1].get_y()), run_time=0.75)
        self.at("usual picture name")
        q = prediction()
        self.play(FadeOut(beam), FadeIn(q.question), run_time=0.74)
        self.at("still pull you away")
        self.play(FadeIn(q.chips), run_time=0.91)
        self.at("from the new rule", lead=0.05)
        self.play(GrowFromEdge(flipped_rule_focus(), LEFT), run_time=1.70, rate_func=linear)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        # The supplied 4.5-second silent clip holds the entire prediction frame.
        self.camera.background_color = ManimColor(BG)
        self.add(*predict_world())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S09PredictReveal(SpokenScene):
    def construct(self):
        card, pictures, clock, sources, arrows, dest_sun, dest_moon, rule, q, rule_focus = predict_world()
        self.at("yes", lead=0)
        yes = q.chips[0]
        yes.box.set_fill("#327240", 1).set_stroke(GREEN)
        yes.label.set_color(PAPER)
        self.add(card, pictures, clock, sources, arrows, dest_sun, dest_moon, rule, q, rule_focus)
        self.at("seeing a sun")
        focus = pictures[0][0]
        self.remove(pictures)
        remainder = VGroup(*[icon for row in pictures for icon in row if icon is not focus])
        self.add(remainder, focus)
        self.play(FadeOut(VGroup(remainder, clock, sources, arrows, dest_sun, dest_moon, rule, q, rule_focus)),
                  run_time=0.41)
        self.play(focus.animate.scale(3.35).move_to(CARD_AT), run_time=1.22)
        tag = scope_tag(size=28)
        self.at("usual name to mind", lead=-0.45)
        sun_path = lane(0.25, 3.47, WORD_Y, GOLD, width=9)
        sun_name = T("sun", 38, GOLD, weight=BOLD).move_to(point(1.70, -1.59))
        self.play(GrowFromEdge(sun_path, LEFT), FadeIn(tag), run_time=1.00)
        self.play(FadeIn(sun_name), run_time=0.23)
        self.at("the rule asks for moon")
        moon_path = lane(0.25, 3.47, INK_Y, BLUE, width=8)
        moon_name = T("moon", 38, BLUE, weight=BOLD).move_to(point(1.70, 1.49))
        self.play(GrowFromEdge(moon_path, LEFT), run_time=0.90)
        self.play(FadeIn(moon_name), run_time=0.27)
        self.at("the names compete")
        upper, lower, label = gate(picture=True)
        self.play(GrowFromCenter(upper), GrowFromCenter(lower), run_time=0.51)
        self.play(FadeIn(label), run_time=0.28)
        self.play(Rotate(upper, PI / 2, about_point=upper.get_start()),
                  Transform(sun_path, lane(0.25, 3.88, WORD_Y, GOLD, width=9)), run_time=0.59)
        self.play(Transform(moon_path, lane(0.25, 5.68, INK_Y, BLUE, width=8)), run_time=1.18)
        self.at("reading experience affects")
        paths = VGroup(focus, upper, lower, label, sun_path, sun_name, moon_path, moon_name, tag)
        self.play(FadeOut(paths), run_time=0.48)
        _, word = color_card()
        self.play(FadeIn(word), run_time=0.82)
        self.at("compare each player's")
        rounds = VGroup(paper(point(3.81, -0.17), 2.76, 2.54), paper(point(3.21, 0.31), 2.76, 2.54))
        marks = VGroup(*[Dot(point(2.49 + i * 0.48, 0.31), radius=0.13, color=color)
                         for i, color in enumerate(MARKER_INKS)])
        self.play(LaggedStart(*[FadeIn(sheet, shift=LEFT * 0.18) for sheet in rounds], lag_ratio=0.45),
                  run_time=0.91)
        self.play(FadeIn(marks), run_time=0.42)
        self.at("does not measure")
        self.play(FadeOut(marks), FadeOut(rounds), run_time=0.45)
        for phrase, metric, y in (("measure eyesight", "Eyesight", 1.12),
                                  ("intelligence", "Intelligence", 0.0),
                                  ("or reading development", "Reading development", -1.12)):
            self.at(phrase)
            cross = VGroup(*[Line(point(-0.15, -0.15 * slope), point(0.15, 0.15 * slope),
                                  color=RED, stroke_width=6) for slope in (-1, 1)]).move_to(point(0.79, y))
            metric_label = T(metric, 38, TEXT, weight=SEMIBOLD).move_to(point(1.28, y), aligned_edge=LEFT)
            self.play(Create(cross), FadeIn(metric_label), run_time=0.50)
        self.finish()


class S10ReturnHandoff(SpokenScene):
    def construct(self):
        card, word = color_card()
        self.add(card, word)
        self.at("playful table puzzle")
        first, second, spots, words = activity_pair()
        self.play(FadeOut(word), Transform(card, first), FadeIn(second), run_time=0.80)
        self.play(FadeIn(spots), FadeIn(words), run_time=0.83)
        self.at("four washable markers")
        markers = VGroup(*[marker(color, x) for x, color in zip((-4.79, -2.94, -1.09, 0.76), MARKER_INKS)])
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.19) for m in markers], lag_ratio=0.31), run_time=1.22)
        self.at("and a timer")
        clock = timer(point(5.55, -3.08), radius=0.48)
        self.play(Create(clock), run_time=1.02)
        self.at("clues call for different")
        printed_red = words[0][0]
        self.remove(words)
        remaining_words = VGroup(*[item for row in words for item in row if item is not printed_red])
        self.add(remaining_words, printed_red)
        self.play(FadeOut(VGroup(card, spots, markers, clock, remaining_words)), run_time=0.50)
        new_card, large_red = color_card()
        self.play(Transform(second, new_card), Transform(printed_red, large_red), run_time=0.77)
        ink, outline = clues()
        self.play(FadeIn(VGroup(ink, outline, scope_tag(size=28))), run_time=0.49)
        self.at("use the one", lead=0.42)
        upper, lower, label = gate()
        self.play(GrowFromCenter(upper), GrowFromCenter(lower), run_time=0.53)
        self.play(FadeIn(label), run_time=0.23)
        self.at("the rule asks for")
        open_ink_gate(self, upper, ink, 0.89)
        self.at("let the other wait")
        self.play(outline.animate.move_to(point(3.23, WORD_Y)), run_time=1.02)
        self.finish()


class S11End(EndCard):
    LINE = "Follow the clue the rule asks for while holding the other back."
