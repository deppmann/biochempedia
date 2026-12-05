"""One community-center pinboard for Thinking Skills Across Adulthood."""

from bp_parts import *
from bp_style import EndCard

# House concept colors: GOLD = quick responses, TEAL = accumulated knowledge,
# VIOLET = study context, RED (coral) = dementia. Cream is the paper stock.
VIOLET = "#A888E0"
CREAM = "#F3E9D4"
INK = "#242833"
BOARD = "#1A1D25"
RAIL = "#C6C4BC"
RULE = "#A59E8E"
GOLD_WASH = "#E5C87E"
TEAL_WASH = "#CEEBE2"
VIOLET_WASH = "#E0D4EF"
CORAL_WASH = "#F6D4C9"

LEFT_CARD, RIGHT_CARD = -2.98, 2.98
RAIL_Y = -2.83
RAIL_LABEL_Y = -3.34
QUESTION = "Which birth years?"
SURVEY = (("Ages 75–79", 9), ("Ages 80–84", 18))


def point(x, y):
    return np.array([x, y, 0])


def age_x(age):
    return (age - 41.5) * 0.21


TEENS, THIRTY, FIFTY, SIXTY_FIVE = map(age_x, (18, 30, 50, 65))


def piece(x, y, width, height, color, radius=0.08):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        stroke_width=0, fill_color=color, fill_opacity=1,
    ).move_to(point(x, y))


def words(text, x, y, size=34, color=INK, width=10.8, font=FONT):
    return fit_text(
        text, max_w=width, size=size, min_size=28,
        color=color, font=font, weight=BOLD, max_lines=3,
    ).move_to(point(x, y))


def board(tag_x=4.91):
    field = piece(0, -0.01, 13.02, 7.24, BOARD, 0.22)
    tag = scope_tag(size=28, color=TEXT).move_to(point(tag_x, -3.31))
    return VGroup(field, tag)


def age_rail():
    rail = piece(0, RAIL_Y, 11.94, 0.10, RAIL, 0.045)
    ticks = VGroup(*[piece(age_x(age), RAIL_Y, 0.07, 0.23, RAIL) for age in (20, 40, 60)])
    labels = VGroup(*[words(str(age), age_x(age), RAIL_LABEL_Y, 28, TEXT) for age in (20, 40, 60)])
    return VGroup(rail, ticks, labels)


def age_marker(x, color):
    stem = piece(x, -2.49, 0.07, 0.55, color, 0.035)
    return VGroup(stem, Dot(point(x, RAIL_Y), radius=0.10, color=color))


def paper(x, y, width, height, accent, stock=CREAM):
    sheet = piece(x, y, width, height, stock, 0.13)
    clip_y = y + height / 2 - 0.12
    tab = piece(x, clip_y, min(0.83, width / 3), 0.28, accent)
    clip = piece(x, clip_y, 0.32, 0.11, INK, 0.04)
    return VGroup(sheet, tab, clip)


def line(x1, y1, x2, y2, color=RULE, stroke=3):
    return Line(point(x1, y1), point(x2, y2), color=color, stroke_width=stroke)


def portrait(x, y, width, height, person):
    """A picture in a photo mount. The same person keeps the same features."""
    skin, hair, shirt, ground = (
        ("#BB8062", "#525666", "#466772", "#B8CBC9"),
        ("#E3AC85", "#634836", "#6F5688", "#D9D2E7"),
        ("#905B49", "#2A2731", "#367679", "#CADDD9"),
        ("#D99F79", "#7F5038", "#896444", "#E9D6AD"),
        ("#E4B197", "#777C8B", "#466778", "#CBDCE7"),
        ("#A76D54", "#34343C", "#8D5F74", "#E3CEDA"),
        ("#C78D6D", "#352A2C", "#61677F", "#D2D5E8"),
    )[person]
    matte = piece(x, y, width, height, ground)
    shoulders = Ellipse(width=0.73 * width, height=0.36 * height, stroke_width=0,
                        fill_color=shirt, fill_opacity=1).move_to(point(x, y - 0.27 * height))
    neck = piece(x, y - 0.13 * height, 0.16 * width, 0.24 * height, skin)
    hair_shape = Ellipse(width=0.42 * width, height=0.55 * height, stroke_width=0,
                         fill_color=hair, fill_opacity=1).move_to(point(x - 0.015 * width, y + 0.14 * height))
    face = Ellipse(width=0.34 * width, height=0.42 * height, stroke_width=0,
                   fill_color=skin, fill_opacity=1).move_to(point(x + 0.015 * width, y + 0.075 * height))
    fringe = Ellipse(width=0.34 * width, height=0.14 * height, stroke_width=0,
                     fill_color=hair, fill_opacity=1).rotate(0.14 if person % 2 else -0.19)
    fringe.move_to(point(x - 0.03 * width, y + 0.253 * height))
    eye_y = y + 0.1 * height
    eyes = VGroup(*[Dot(point(x + dx * width, eye_y), radius=width * 0.016, color=INK)
                    for dx in (-0.041, 0.096)])
    smile = Arc(radius=width * 0.064, start_angle=3.77, angle=1.11, color=INK,
                stroke_width=max(1.3, width * 0.7)).move_to(point(x + 0.037 * width, y - 0.021 * height))
    return VGroup(matte, shoulders, neck, hair_shape, face, fringe, eyes, smile)


def pencil(x, y, scale=1):
    """The pencil is anchored at its graphite point, with the hand at the far end."""
    hand = VGroup(
        piece(1.18, 0.52, 1.0, 0.51, "#BC8369", 0.20).rotate(0.35),
        piece(1.02, 0.35, 0.57, 0.25, "#D7A086", 0.10).rotate(0.3),
    )
    body = piece(0.73, 0.21, 1.14, 0.17, GOLD, 0.03).rotate(0.27)
    tip = Polygon(point(0, 0), point(0.23, 0.15), point(0.28, 0.01),
                  stroke_width=0, fill_color="#9F784E", fill_opacity=1)
    graphite = Polygon(point(0, 0), point(0.09, 0.061), point(0.11, 0.003),
                       stroke_width=0, fill_color=INK, fill_opacity=1)
    finger = piece(0.91, 0.26, 0.39, 0.19, "#D7A086", 0.09).rotate(0.34)
    return VGroup(hand, body, tip, graphite, finger).scale(scale, about_point=ORIGIN).shift(point(x, y))


def neighbor():
    x = LEFT_CARD
    flash = paper(x, 0, 5.28, 4.62, GOLD)
    face = portrait(x, 0.45, 4.31, 2.64, 0)
    name = words("Name", x - 1.48, -1.32, 32)
    blank = line(x - 0.73, -1.45, x + 1.88, -1.45, INK, 3)
    field = piece(x, -1.36, 4.37, 0.69, CREAM)
    card = VGroup(flash, face, field, name, blank)
    card.field = field
    return card


def vocabulary(compact=False):
    x = RIGHT_CARD
    y, height = (1.16, 2.26) if compact else (0, 4.62)
    card = paper(x, y, 5.28, height, TEAL, TEAL_WASH)
    if compact:
        return card, words("Vocabulary", x, 1.43, 37), words("Map  ·  Harbor  ·  Compass", x, 0.70, 29)
    title = words("Vocabulary", x, 1.48, 41, font=TITLE_FONT)
    entries = VGroup(*[words(entry, x, ey, 38, font=TITLE_FONT)
                       for entry, ey in (("Map", 0.51), ("Harbor", -0.35), ("Compass", -1.21))])
    return card, title, entries


def checklist():
    x = RIGHT_CARD
    card = paper(x, -1.30, 5.28, 2.05, TEAL, TEAL_WASH)
    title = words("Daily tasks", x, -0.79, 33)
    ticks = []
    for dx in (-1.45, 0, 1.45):
        a = x + dx
        box = piece(a, -1.62, 0.63, 0.59, CREAM)
        check = VMobject(color=INK, stroke_width=4).set_points_as_corners(
            [point(a - 0.19, -1.61), point(a - 0.04, -1.75), point(a + 0.20, -1.47)])
        ticks.append(VGroup(box, check))
    return card, title, VGroup(*ticks)


def strategy_card():
    x = LEFT_CARD
    card = paper(x, 0, 5.28, 4.62, GOLD)
    grid = VGroup()
    for row in range(4):
        for col in range(4):
            shade = "#D5C9AF" if (row + col) % 2 == 0 else "#E7D9BB"
            grid.add(piece(x + (col - 1.5) * 0.73, 0.09 + (1.5 - row) * 0.73,
                           0.69, 0.69, shade, 0.04))
    selected = piece(x - 0.365, -0.275, 0.48, 0.48, GOLD, 0.10)
    pieces = VGroup(
        Dot(point(x - 1.095, 0.455), radius=0.23, color=INK),
        Dot(point(x + 0.365, 1.185), radius=0.23, color=INK),
        Triangle(stroke_width=0, fill_color=GOLD, fill_opacity=1).scale(0.23).move_to(point(x + 1.095, -1.005)),
    )
    return card, VGroup(grid, pieces).shift(DOWN * 0.24), selected.shift(DOWN * 0.24)


def fluid_label():
    return words("Fluid intelligence", LEFT_CARD, 1.73, 34)


def crossword():
    x = RIGHT_CARD
    step = 0.75
    cells = VGroup()
    for col, row in ((-1, 0), (0, 0), (1, 0), (2, 0), (0, 1), (0, -1), (0, -2), (1, -2)):
        cells.add(piece(x + col * step, 0.18 + row * step, 0.69, 0.69,
                        "#B8DCD3" if row == 0 and col < 2 else CREAM, 0.025))
    letters = [words(letter, x + col * step, 0.18, 38)
               for col, letter in zip((-1, 0, 1), "MAP")]
    return cells, letters


def symbol(x, y, shape, size, color=INK):
    if shape == "circle":
        mob = Circle(radius=size / 2, stroke_width=0, fill_color=color, fill_opacity=1)
    elif shape == "triangle":
        mob = Triangle(stroke_width=0, fill_color=color, fill_opacity=1).scale(size / 2)
    else:
        mob = piece(0, 0, size * 0.77, size * 0.77, color, 0.04).rotate(PI / 4)
    return mob.move_to(point(x, y))


def task_symbols(x, y, spacing=0.64, size=0.34, colors=(INK, INK, INK)):
    return VGroup(*[symbol(x + i * spacing, y, shape, size, color)
                    for i, shape, color in zip((-1, 0, 1), ("triangle", "circle", "diamond"), colors)])


def age_card(x, accent, stock=CREAM, width=2.78):
    return paper(x, 0, width, 4.43, accent, stock)


def vocabulary_peak(x, source, age):
    card = age_card(x, TEAL, TEAL_WASH)
    title = words("Vocabulary", x, 1.32, 32, width=2.42)
    leaf = VGroup(*[line(x - 0.72, y, x + end, y, INK, 3)
                    for y, end in ((0.55, 0.73), (0.18, 0.50), (-0.19, 0.65))])
    detail = words(source, x, -0.86, 28, width=2.44)
    landmark = words(age, x, -1.72, 35, width=2.44, font=TITLE_FONT)
    return card, VGroup(title, leaf), detail, landmark


def group_card(x, people, include_last=True):
    card = age_card(x, VIOLET)
    a, b, c = people
    faces = VGroup(
        portrait(x - 0.65, 0.70, 1.11, 1.34, a),
        portrait(x + 0.65, 0.70, 1.11, 1.34, b),
    )
    last = portrait(x, -0.65, 1.11, 1.20, c)
    if include_last:
        faces.add(last)
    return card, faces, last


RETESTED = (1, 2, 3)
FRESH = (4, 5, 6)


def school_record(x, y, alternate=False):
    card = piece(x, y, 2.18, 0.68, VIOLET)
    if alternate:
        marks = VGroup(*[piece(x + dx, y, 0.22, 0.20, INK, 0.025) for dx in (-0.52, 0, 0.52)])
    else:
        marks = VGroup(line(x - 0.57, y + 0.11, x + 0.52, y + 0.11, INK, 3),
                       line(x - 0.57, y - 0.11, x + 0.28, y - 0.11, INK, 3))
    return VGroup(card, marks)


def test_slip(x, y):
    return VGroup(piece(x, y, 1.85, 0.56, GOLD_WASH), task_symbols(x, y, 0.49, 0.20))


def comparison_group(x, people, title, include_last=True):
    card, faces, _ = group_card(x, people, include_last)
    label = words(title, x, 1.65, 33, width=2.40)
    test = test_slip(x, -1.56)
    return card, faces, label, test


def facedown_tab():
    return VGroup(
        piece(TEENS, 2.68, 2.45, 0.60, VIOLET_WASH),
        line(TEENS - 0.85, 2.68, TEENS + 0.85, 2.68, INK, 2),
    )


def birth_question():
    return question_card(QUESTION, y=3.20, color=TEXT, size=43).move_to(point(0, 3.20))


def results_paper(accent=VIOLET, stock=CREAM):
    return paper(0, 0.03, 11.24, 4.72, accent, stock)


def direction_flap(x, angle, fill):
    y = -0.18
    face = piece(x, y, 2.42, 1.43, fill, 0.11)
    arrow = Arrow(LEFT * 0.70, RIGHT * 0.70, buff=0, color=INK, stroke_width=6,
                  max_tip_length_to_length_ratio=0.19).rotate(angle).move_to(point(x, y))
    return VGroup(face, arrow)


class S00Hook(SpokenScene):
    def construct(self):
        name = neighbor()
        pen = pencil(LEFT_CARD + 0.79, -1.05)
        slip, title, entries = vocabulary()
        self.add(board(5.44), age_rail(), name, pen)
        self.at("change on separate")
        self.play(pen.animate.shift(LEFT * 0.29 + DOWN * 0.19), run_time=1.9)
        self.at("why can names")
        self.play(pen.animate.shift(DOWN * 0.19), name.field.animate.set_fill(GOLD), run_time=0.78)
        self.at("picture someone")
        self.play(pen.animate.shift(UP * 0.25 + RIGHT * 0.23),
                  name.field.animate.set_fill(CREAM), run_time=1.25)
        self.at("yet still has")
        self.play(GrowFromEdge(slip, LEFT), run_time=0.85)
        self.at("rich vocabulary")
        self.play(FadeIn(title), LaggedStartMap(FadeIn, entries, lag_ratio=0.35), run_time=1.40)
        self.at("remembering a familiar")
        self.play(pen.animate.shift(DOWN * 0.15 + LEFT * 0.12),
                  name.field.animate.set_fill(GOLD), run_time=1.1)
        self.at("knowing many words")
        self.play(slip[0].animate.set_fill(TEAL), name.field.animate.set_fill(CREAM), run_time=1.0)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Adolescence, Adulthood and Aging"
    TITLE = "Thinking Skills Across Adulthood"

    def construct(self):
        self.add(board())
        card = results_paper(GOLD)
        tabs = VGroup(piece(-4.55, 2.24, 0.76, 0.27, GOLD), piece(4.55, 2.24, 0.76, 0.27, TEAL))
        title = words(self.TITLE.replace(" Across", "\nAcross"), 0, 0.27, 62, width=10.1, font=TITLE_FONT)
        lesson = words(self.LESSON, 0, -0.99, 31, color=INK)
        pen = pencil(3.54, -1.66, 0.64)
        self.play(FadeIn(card, shift=UP * 0.28), FadeIn(tabs, shift=UP * 0.32), run_time=0.38)
        self.play(FadeIn(title, shift=UP * 0.12), FadeIn(lesson), FadeIn(pen, shift=DOWN * 0.23), run_time=0.45)
        self.wait(self.narration_s - self.elapsed())


class S02TwoSkills(SpokenScene):
    def construct(self):
        name = neighbor()
        pen = pencil(LEFT_CARD + 0.61, -1.22)
        slip, vocab_title, entries = vocabulary()
        slip[0].set_fill(TEAL)
        card, grid, selected = strategy_card()
        fluid = fluid_label()
        self.add(board(), name, pen, slip, vocab_title, entries)
        self.at("pick a task")
        self.play(FadeOut(name), FadeOut(pen), run_time=0.38)
        self.add(card)
        self.play(GrowFromEdge(grid, UP), run_time=1.03)
        self.at("figuring out a new")
        self.play(FadeIn(selected), run_time=0.84)
        self.at("uses fluid intelligence")
        self.play(FadeIn(fluid), run_time=0.75)
        self.at("ability to process")
        hand = pencil(LEFT_CARD - 1.05, -0.62, 0.66)
        possible = [grid[0][i] for i in (5, 6, 9, 10)]
        self.play(FadeIn(hand, shift=RIGHT * 0.34),
                  *[square.animate.set_fill("#957A4B") for square in possible], run_time=0.92)
        self.at("solve unfamiliar problems")
        self.play(selected.animate.shift(RIGHT * 0.73 + UP * 0.73),
                  hand.animate.shift(RIGHT * 0.73 + UP * 0.73),
                  card[0].animate.set_fill(GOLD_WASH),
                  possible[0].animate.set_fill("#D5C9AF"),
                  possible[2].animate.set_fill("#E7D9BB"),
                  possible[3].animate.set_fill("#D5C9AF"), run_time=1.35)
        self.at("using words you know")
        self.play(FadeOut(hand), grid.animate.scale(0.88), card[0].animate.set_fill(CREAM),
                  selected.animate.set_opacity(0.73), run_time=0.62)
        cells, letters = crossword()
        self.at("solve a crossword")
        self.play(FadeOut(vocab_title), FadeOut(entries), slip[0].animate.set_fill(TEAL_WASH), run_time=0.31)
        self.play(GrowFromEdge(cells, LEFT), run_time=0.73)
        self.at("crystallized intelligence")
        label = words("Crystallized intelligence", RIGHT_CARD, 1.58, 34, width=4.85)
        self.play(FadeIn(label), run_time=0.46)
        self.at("accumulated knowledge")
        scribe = pencil(RIGHT_CARD - 0.95, 0.47, 0.59)
        self.add(scribe)
        self.play(LaggedStartMap(Write, VGroup(*letters), lag_ratio=0.48),
                  scribe.animate.shift(RIGHT * 1.50), run_time=1.34)
        self.play(FadeOut(scribe), run_time=0.24)
        self.finish()


class S03PeakAges(SpokenScene):
    def construct(self):
        rail = age_rail()
        heading = words("Highest average scores", 0, 3.15, 43, TEXT)
        strategy, strategy_grid, strategy_piece = strategy_card()
        strategy_grid.scale(0.88)
        strategy_grid[0][6].set_fill("#957A4B")
        strategy_piece.shift(RIGHT * 0.73 + UP * 0.73).set_opacity(0.73)
        fluid = fluid_label()
        slip, _, _ = vocabulary()
        cells, letters = crossword()
        crystal = words("Crystallized intelligence", RIGHT_CARD, 1.58, 34, width=4.85)
        tasks = VGroup(strategy, strategy_grid, strategy_piece, fluid, slip, cells, *letters, crystal)
        self.add(board(5.23), tasks)
        self.at("tests show different")
        self.play(FadeIn(heading, shift=DOWN * 0.22), run_time=0.85)
        coding = age_card(TEENS, GOLD, width=2.34)
        symbols = task_symbols(TEENS, 0.07, 0.61, 0.35, (INK, "#80601B", INK))
        copy = task_symbols(TEENS, -0.54, 0.61, 0.35, (INK, INK, INK))
        self.at("timed symbol task", lead=0.60)
        self.play(FadeOut(tasks, shift=DOWN * 0.23), FadeIn(rail), run_time=0.40)
        self.play(GrowFromEdge(coding, DOWN), run_time=0.68)
        self.play(FadeIn(symbols), FadeIn(copy), run_time=0.62)
        coding_label = words("Timed symbol\ncoding", TEENS, 1.26, 30, width=2.08)
        self.play(FadeIn(coding_label), run_time=0.48)
        self.at("late teens")
        late = words("Late teens", TEENS, -1.55, 35, width=2.10, font=TITLE_FONT)
        late_marker = age_marker(TEENS, GOLD)
        self.play(FadeIn(late), GrowFromEdge(late_marker, UP), run_time=0.60)
        memory = age_card(THIRTY, RAIL, width=2.34)
        row = task_symbols(THIRTY, 0.15)
        cover = piece(THIRTY, 0.15, 2.13, 0.60, "#9B9DA9")
        mem_title = words("Working\nmemory tasks", THIRTY, 1.26, 30, width=2.08)
        self.at("two online tasks")
        self.play(GrowFromEdge(memory, DOWN), run_time=0.8)
        self.play(FadeIn(row), FadeIn(mem_title), run_time=0.63)
        self.at("holding information")
        self.play(GrowFromEdge(cover, UP), run_time=1.20)
        self.at("mind briefly")
        self.play(FadeOut(cover, shift=UP * 0.26), run_time=0.67)
        self.at("near 30")
        thirty = words("Near 30", THIRTY, -1.55, 36, width=2.10, font=TITLE_FONT)
        thirty_marker = age_marker(THIRTY, RAIL)
        self.play(FadeIn(thirty), GrowFromEdge(thirty_marker, UP), run_time=0.59)
        ref = vocabulary_peak(FIFTY, "Reference scores", "Near 50")
        online = vocabulary_peak(SIXTY_FIVE, "Online samples", "Near 65")
        self.at("vocabulary peaked")
        self.play(FadeOut(VGroup(coding, symbols, copy, coding_label, late, late_marker,
                                 memory, row, mem_title, thirty, thirty_marker)), run_time=0.37)
        self.play(GrowFromEdge(ref[0], DOWN), FadeIn(ref[1]), run_time=0.57)
        self.at("near 50")
        self.play(FadeIn(ref[3]), GrowFromEdge(age_marker(FIFTY, TEAL), UP), run_time=0.52)
        self.at("published reference scores")
        self.play(FadeIn(ref[2]), run_time=0.46)
        self.at("and near 65")
        self.play(GrowFromEdge(online[0], DOWN), FadeIn(online[1]), run_time=0.53)
        self.play(FadeIn(online[3]), GrowFromEdge(age_marker(SIXTY_FIVE, TEAL), UP), run_time=0.37)
        self.at("online samples")
        self.play(FadeIn(online[2]), run_time=0.53)
        self.finish()


class S04OneTime(SpokenScene):
    def construct(self):
        ref = VGroup(*vocabulary_peak(FIFTY, "Reference scores", "Near 50"))
        online = VGroup(*vocabulary_peak(SIXTY_FIVE, "Online samples", "Near 65"))
        earlier, earlier_faces, _ = group_card(FIFTY, RETESTED)
        later, later_faces, _ = group_card(SIXTY_FIVE, FRESH)
        peak = words("Highest average scores", 0, 3.15, 43, TEXT)
        markers = VGroup(age_marker(FIFTY, TEAL), age_marker(SIXTY_FIVE, TEAL))
        self.add(board(5.44), age_rail(), markers, peak, ref, online)
        self.at("scores compare people")
        self.remove(peak, ref, online)
        self.add(earlier, later)
        self.play(FadeIn(earlier_faces, shift=UP * 0.16), markers.animate.set_color(VIOLET), run_time=0.70)
        self.play(FadeIn(later_faces, shift=UP * 0.16), run_time=0.72)
        self.at("at one time")
        date = words("One test date", 3.08, 2.79, 34)
        tab = piece(3.08, 2.79, 5.04, 0.60, CREAM)
        self.play(FadeIn(tab, shift=DOWN * 0.22), FadeIn(date, shift=DOWN * 0.22), run_time=0.63)
        self.at("that is a cross")
        cross = words("Cross-sectional\nstudy", -3.34, 0.97, 43, INK, width=4.66)
        cross_paper = piece(-3.34, 0.97, 5.11, 1.6, CREAM)
        self.play(FadeIn(cross_paper, shift=DOWN * 0.21), FadeIn(cross), run_time=0.8)
        self.at("different schooling")
        first = school_record(FIFTY, -1.65)
        second = school_record(SIXTY_FIVE, -1.65, alternate=True)
        self.play(FadeIn(first, shift=DOWN * 0.20), run_time=0.48)
        self.play(FadeIn(second, shift=DOWN * 0.20), run_time=0.48)
        self.at("scores can differ")
        copies = VGroup(school_record(-4.78, -0.68), school_record(-1.90, -0.68, alternate=True))
        self.play(TransformFromCopy(VGroup(first, second), copies), run_time=1.44)
        self.at("a difference linked", lead=-0.24)
        cohort = words("Cohort effect", -3.34, 0.97, 40, INK, width=4.66)
        self.play(cross_paper.animate.set_fill(VIOLET_WASH), swap(cross, cohort, 0.49), run_time=0.49)
        self.at("growing up in different eras")
        backing = piece(-3.34, -0.68, 5.11, 1.17, VIOLET_WASH).set_z_index(1)
        copies.set_z_index(2)
        self.play(GrowFromEdge(backing, UP), copies[0].animate.shift(RIGHT * 0.25),
                  copies[1].animate.shift(LEFT * 0.25), run_time=0.93)
        self.finish()


class S05FollowingPeople(SpokenScene):
    def construct(self):
        card, faces, last = group_card(FIFTY, RETESTED)
        retained = VGroup(card, faces)
        other, other_faces, _ = group_card(SIXTY_FIVE, FRESH)
        first = school_record(FIFTY, -1.65)
        second = school_record(SIXTY_FIVE, -1.65, alternate=True)
        date = VGroup(piece(3.08, 2.79, 5.04, 0.60, CREAM), words("One test date", 3.08, 2.79, 34))
        rail = age_rail()
        markers = VGroup(age_marker(FIFTY, VIOLET), age_marker(SIXTY_FIVE, VIOLET))
        field, original_tag = board(5.44)
        self.add(field, original_tag, rail, markers, retained, other, other_faces, first, second, date)
        self.at("longitudinal study")
        self.play(FadeOut(VGroup(other, other_faces, first, second, date), shift=UP * 0.22),
                  FadeOut(rail), FadeOut(markers), FadeOut(original_tag), run_time=0.66)
        heading = words("Longitudinal study", -3.0, 2.83, 42, TEXT, width=6.17)
        earlier_visit = words("Earlier visit", FIFTY, RAIL_LABEL_Y, 28, TEXT)
        later_visit = words("Return visit", SIXTY_FIVE, RAIL_LABEL_Y, 28, TEXT)
        visit_track = line(FIFTY, RAIL_Y, SIXTY_FIVE, RAIL_Y, RAIL, 3)
        earlier_dot = Dot(point(FIFTY, RAIL_Y), radius=0.09, color=RAIL)
        later_dot = Dot(point(SIXTY_FIVE, RAIL_Y), radius=0.09, color=RAIL)
        self.at("the same people")
        visit_tag = scope_tag(size=28, color=TEXT).move_to(point(-4.91, -3.31))
        self.play(FadeIn(heading), FadeIn(earlier_dot), FadeIn(earlier_visit), FadeIn(visit_tag), run_time=0.74)
        self.at("tests them again")
        visits = VGroup(earlier_dot, earlier_visit, visit_track, later_dot, later_visit)
        self.play(retained.animate.shift(RIGHT * (SIXTY_FIVE - FIFTY)), Create(visit_track),
                  FadeIn(later_dot), FadeIn(later_visit), run_time=1.47)
        self.at("remember test strategies")
        task_x = -3
        sheet = paper(task_x, 0, 5.4, 4.62, GOLD)
        prompt = task_symbols(task_x, 0.55, 1.18, 0.49)
        answers = task_symbols(task_x, -0.58, 1.18, 0.49)
        self.play(FadeIn(sheet, shift=UP * 0.24), run_time=0.56)
        self.play(FadeIn(prompt), FadeIn(answers), run_time=0.56)
        scratch = pencil(task_x - 1.36, -0.95, 0.71)
        self.at("improve with practice")
        practice = words("Practice", task_x, 1.62, 39)
        self.play(FadeIn(scratch), FadeIn(practice), run_time=0.45)
        self.play(scratch.animate.shift(RIGHT * 2.41), run_time=0.94)
        self.at("healthier volunteers")
        test = test_slip(SIXTY_FIVE, -1.56)
        self.play(FadeOut(VGroup(sheet, prompt, answers, scratch, practice, heading)),
                  FadeOut(visits), FadeIn(test), run_time=0.62)
        self.at("also tend to stay", lead=0)
        self.play(FadeOut(last, shift=LEFT * 2.22), run_time=1.09)
        dropout = boxed_label("Selective dropout", color=INK, size=39, box=(4.86, 0.89),
                              pad=0.24, fill_opacity=1, stroke=0).move_to(point(0.65, -0.65))
        dropout.box.set_fill(CREAM)
        self.play(FadeIn(dropout), run_time=0.56)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        world = board(-4.91)
        right, right_faces, retested, right_test = comparison_group(SIXTY_FIVE, RETESTED, "Retested", False)
        left, left_faces, fresh, left_test = comparison_group(TEENS, FRESH, "First visit")
        tab = facedown_tab()
        self.add(world, right, right_faces, right_test)
        self.at("thinking skills change")
        self.play(FadeIn(retested), run_time=0.63)
        self.at("how we measure them")
        resting_test = right_test.copy()
        self.play(right_test.animate.scale(1.29).shift(UP * 0.65), run_time=1.12)
        self.at("to check for practice", lead=0.14)
        self.play(FadeIn(left, shift=RIGHT * 0.54), FadeIn(left_faces, shift=RIGHT * 0.54), run_time=0.82)
        self.at("add a group", lead=0)
        self.play(FadeIn(fresh), run_time=0.55)
        self.at("for the first time")
        self.play(FadeIn(left_test), Transform(right_test, resting_test), run_time=0.69)
        self.at("which birth years", lead=0)
        self.play(FadeIn(birth_question()), run_time=0.62)
        self.at("fair comparison", lead=-0.85)
        self.play(GrowFromEdge(tab, DOWN), run_time=0.92, rate_func=linear)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(
            board(-4.91),
            *comparison_group(SIXTY_FIVE, RETESTED, "Retested", False),
            *comparison_group(TEENS, FRESH, "First visit"),
            facedown_tab(), birth_question(),
        )
        self.wait(float(os.environ["KX_DURATION"]))


class S08ComparePractice(SpokenScene):
    def construct(self):
        world = board(-4.91)
        left = comparison_group(TEENS, FRESH, "First visit")
        right = comparison_group(SIXTY_FIVE, RETESTED, "Retested", False)
        tab, question = facedown_tab(), birth_question()
        self.add(world, *right, *left, tab, question)
        self.at("match birth years", lead=-0.13)
        strip = boxed_label("Same birth years", color=INK, size=35, box=(9.27, 0.68),
                            min_size=28, pad=0.19, fill_opacity=1, stroke=0)
        strip.box.set_fill(VIOLET)
        strip.move_to(point(0, 2.81))
        self.play(FadeOut(question), FadeOut(tab, scale=0.65), run_time=0.30, rate_func=linear)
        self.play(FadeIn(strip), run_time=0.45)
        self.at("one group has taken")
        prior = test_slip(2.15, -1.56)
        self.play(GrowFromEdge(prior, UP), run_time=0.84)
        self.at("the test before")
        previous = words("Earlier test", 2.15, -0.93, 30, TEXT, width=2.40)
        self.play(FadeIn(previous), run_time=0.60)
        self.at("one study found")
        self.play(FadeOut(VGroup(*left, *right, *strip, prior, previous)), run_time=0.5)
        self.play(GrowFromEdge(results_paper(), UP), run_time=0.70)
        self.at("memory and reasoning")
        subject = words("Memory and reasoning", 0, 1.46, 43)
        self.play(FadeIn(subject), run_time=0.59)
        self.at("before about age")
        age = words("Before about 65", 0, 0.80, 31)
        self.play(FadeIn(age), run_time=0.53)
        self.at("retested scores")
        retested = words("Retested", -3.55, -0.19, 40)
        self.play(FadeIn(retested), run_time=0.49)
        self.at("held steady")
        flat = direction_flap(-0.24, 0, GOLD_WASH)
        self.play(GrowFromEdge(flat, LEFT), run_time=0.58)
        self.at("or rose")
        up = direction_flap(2.67, PI / 6, GOLD_WASH)
        self.play(GrowFromEdge(up, LEFT), run_time=0.73)
        self.at("fresh scores declined")
        self.play(FadeOut(flat), FadeOut(up), FadeOut(retested), run_time=0.38)
        fresh = words("First visit", -3.55, -0.19, 40)
        self.play(FadeIn(fresh), GrowFromEdge(direction_flap(1.17, -PI / 6, VIOLET_WASH), LEFT), run_time=0.73)
        self.at("practice hid decline")
        self.play(FadeIn(words("Practice hid decline", 0, -1.62, 37)), run_time=0.76)
        self.finish()


class S09DailyLife(SpokenScene):
    def construct(self):
        self.add(board())
        self.at("measuring change")
        name = neighbor()
        pen = pencil(LEFT_CARD + 0.55, -1.13)
        self.play(FadeIn(name, shift=UP * 0.17), FadeIn(pen), run_time=1.05)
        self.at("checking what it does")
        self.play(pen.animate.shift(DOWN * 0.26), name.field.animate.set_fill(GOLD), run_time=1.1)
        self.at("recall can slow")
        self.play(pen.animate.shift(UP * 0.22 + LEFT * 0.20),
                  name.field.animate.set_fill(CREAM), run_time=0.96)
        slip, label, entries = vocabulary(compact=True)
        self.at("while vocabulary")
        self.play(GrowFromEdge(slip, LEFT), run_time=0.52)
        self.play(FadeIn(label), FadeIn(entries), run_time=0.45)
        check, title, ticks = checklist()
        self.at("daily independence")
        self.play(GrowFromEdge(check, UP), run_time=0.55)
        self.play(FadeIn(title), LaggedStartMap(FadeIn, ticks, lag_ratio=0.3), run_time=1.02)
        self.at("dementia is a term", lead=0.34)
        self.play(FadeOut(VGroup(name, pen, slip, label, entries, check, title, ticks)), run_time=0.43)
        dementia = results_paper(RED, CORAL_WASH)
        self.play(GrowFromEdge(dementia, UP), run_time=0.65)
        self.play(FadeIn(words("Dementia", 0, 1.52, 56, font=TITLE_FONT)), run_time=0.49)
        self.at("memory and thinking")
        memory = words("Memory", -2.62, 0.47, 39)
        thinking = words("Thinking", 2.62, 0.47, 39)
        self.play(FadeIn(memory, shift=DOWN * 0.15), FadeIn(thinking, shift=DOWN * 0.15), run_time=0.80)
        self.at("disrupt daily tasks")
        flap = piece(0, -0.98, 8.58, 1.30, CREAM, 0.13)
        activity = words("Daily tasks disrupted", 0, -0.98, 44)
        self.play(GrowFromEdge(flap, UP), run_time=0.67)
        self.play(FadeIn(activity), run_time=0.67)
        self.finish()


def survey_row(y, ages, share):
    """The filled width is the reported percent of the common 100% band."""
    left = -4.47
    total = 7.91
    backing = piece(0, y + 0.17, 9.66, 1.03, "#E3B6A4").set_z_index(1)
    title = words(ages, -4.47, y + 0.47, 32).align_to(point(left, 0), LEFT).set_z_index(2)
    track = piece(left + total / 2, y, total, 0.36, "#AF9990", 0.04).set_z_index(2)
    width = total * share / 100
    fill = piece(left + width / 2, y, width, 0.36, RED, 0.04).set_z_index(3)
    value = words(f"{share}%", 4.21, y, 43, font=TITLE_FONT).set_z_index(2)
    return backing, title, track, fill, value


def survey_titles():
    return (words("2016 U.S. survey", 0, 1.58, 43, font=TITLE_FONT),
            words("Estimated dementia prevalence", 0, 0.94, 31))


def survey_snapshot():
    return words("One survey date", 0, -2.02, 30)


class S10Survey(SpokenScene):
    def construct(self):
        self.add(board(), results_paper(RED, CORAL_WASH))
        old_label = words("Dementia", 0, 1.52, 56, font=TITLE_FONT)
        date, subtitle = survey_titles()
        self.add(old_label)
        self.at("national united states survey")
        self.play(swap(old_label, date, 0.86))
        self.at("estimated how common")
        self.play(FadeIn(subtitle), run_time=0.94)
        top = survey_row(-0.14, *SURVEY[0])
        bottom = survey_row(-1.49, *SURVEY[1])
        self.at("the estimate was")
        self.play(FadeIn(top[2], shift=UP * 0.12), run_time=0.49)
        self.at("9 percent")
        self.play(GrowFromEdge(top[3], LEFT), FadeIn(top[4]), run_time=0.78)
        self.at("ages 75")
        self.play(GrowFromEdge(top[0], UP), FadeIn(top[1]), run_time=0.79)
        self.at("it was 18")
        self.play(FadeIn(bottom[2]), run_time=0.43)
        self.play(GrowFromEdge(bottom[3], LEFT), FadeIn(bottom[4]), run_time=0.79)
        self.at("ages 80")
        self.play(GrowFromEdge(bottom[0], DOWN), FadeIn(bottom[1]), run_time=0.79)
        self.at("those are age groups")
        self.play(VGroup(*top).animate.shift(DOWN * 0.10),
                  VGroup(*bottom).animate.shift(UP * 0.11), run_time=1.11)
        self.at("at one time")
        self.play(FadeIn(survey_snapshot()), run_time=0.72)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        survey = VGroup(results_paper(RED, CORAL_WASH), *survey_titles(), survey_snapshot(),
                        *survey_row(-0.24, *SURVEY[0]), *survey_row(-1.38, *SURVEY[1]))
        self.add(board(), survey)
        name = neighbor()
        pen = pencil(LEFT_CARD + 0.58, -1.12)
        self.at("back to that pause")
        self.play(FadeOut(survey, shift=UP * 0.24, scale=0.94), run_time=0.41)
        self.play(FadeIn(name, shift=UP * 0.17), FadeIn(pen), run_time=0.68)
        self.at("recall can take longer")
        self.play(pen.animate.shift(DOWN * 0.24), run_time=0.81)
        full, title, entries = vocabulary()
        self.at("while knowledge stays strong")
        self.play(GrowFromEdge(full, LEFT), run_time=0.58)
        self.play(FadeIn(title), run_time=0.43)
        self.play(LaggedStartMap(FadeIn, entries, lag_ratio=0.38), run_time=1.50)
        self.at("different schedules")
        self.play(pen.animate.shift(UP * 0.19 + LEFT * 0.20),
                  entries.animate.set_color("#244D52"), run_time=1.15)
        self.at("which skill was measured")
        self.play(FadeOut(VGroup(full, title, entries)), run_time=0.38)
        slip, label, compact_entries = vocabulary(compact=True)
        self.play(FadeIn(slip), FadeIn(label), FadeIn(compact_entries), run_time=0.63)
        self.at("how it was tested")
        task = test_slip(LEFT_CARD, -2.88)
        task[0].set_fill(CREAM)
        self.play(FadeIn(task, shift=UP * 0.15), run_time=0.64)
        self.at("daily tasks changed")
        check, checklist_title, ticks = checklist()
        self.play(GrowFromEdge(check, UP), run_time=0.57)
        self.play(FadeIn(checklist_title), LaggedStartMap(FadeIn, ticks, lag_ratio=0.2), run_time=0.6)
        self.finish()


class S12End(EndCard):
    LINE = "Thinking skills age differently, so check what the study measured."
