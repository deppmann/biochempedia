"""Why Real Counts Wander, chapter 2 of Predicting Traits with Punnett Squares.

Chapter 1 palette: purple for P and purple flowers, cream for p and white
flowers, teal for the Punnett grid and paths, gold for predictions and
questions, grey for neutral structure. Text uses the shared house colors.
"""
from bp_parts import *
from bp_style import EndCard


PURPLE = "#B07CFF"
CREAM = "#FFF1D0"
LESSON_TITLE = "Predicting Traits with Punnett Squares"
FILM_TITLE = "Why Real Counts Wander"
GRID_CENTER = np.array([-3.51, 0.20, 0])
CELL = 2.06
SLOT_Y = -1.77
SHORT_RUN = 8
PREDICTED_SHARE = 1 / 4
QUESTION = "What determines the next flower?"

# One precomputed run of the Pp × Pp cross. Each digit is the phenotype
# of one draw from the four boxes (0 = purple, 1 = white).
OUTCOMES = tuple(map(int, "001000001011000100000000010000100000000100000100"
                          "010011000100110010011000100100010000010000000100"))
RUNNING_WHITE = np.cumsum(OUTCOMES) / np.arange(1, len(OUTCOMES) + 1)
SHORT_CELLS = (0, 1, 3, 2, 0, 2, 1, 0, 3)

# Counts from the lesson. The ratio exercise stays on the lesson page.
MENDEL = (
    ("Seed shape", 5474, 1850),
    ("Seed color", 6022, 2001),
    ("Flower color", 705, 224),
    ("Pod shape", 882, 299),
    ("Unripe pod color", 428, 152),
    ("Flower position", 651, 207),
    ("Stem length", 787, 277),
)


def flower(kind, center=ORIGIN, scale=1.0):
    """The five-petal flower carried over from Chapter 1."""
    color = CREAM if kind else PURPLE
    petals = VGroup()
    for angle in np.linspace(0, TAU, 5, endpoint=False):
        offset = 0.31 * scale * np.array([np.cos(angle), np.sin(angle), 0])
        petals.add(
            Ellipse(width=0.54 * scale, height=0.82 * scale, stroke_color=color,
                    stroke_width=3, fill_color=color, fill_opacity=0.78)
            .rotate(angle).move_to(np.array(center) + offset)
        )
    return VGroup(petals, Dot(center, radius=0.12 * scale, color=GOLD))


def punnett_square():
    """The same field, allele positions and cell contents in every cross scene."""
    c, s = GRID_CENTER, CELL
    field = Rectangle(width=2 * s, height=2 * s, stroke_width=0,
                      fill_color=TEAL, fill_opacity=0.24).move_to(c).set_z_index(-3)
    lines = VGroup(
        Rectangle(width=2 * s, height=2 * s, stroke_color=TEAL, stroke_width=5).move_to(c),
        Line(c + UP * s, c + DOWN * s, color=TEAL, stroke_width=4),
        Line(c + LEFT * s, c + RIGHT * s, color=TEAL, stroke_width=4),
    )
    centers = [c + h * s / 2 + v * s / 2 for v in (UP, DOWN) for h in (LEFT, RIGHT)]
    parents = VGroup()
    for letter, direction in zip("Pp", (LEFT, RIGHT)):
        color = PURPLE if letter == "P" else CREAM
        parents.add(boxed_label(letter, color, size=34, box=(0.63, 0.67), pad=0.13)
                    .move_to(c + direction * s / 2 + UP * (s + 0.57)))
        parents.add(boxed_label(letter, color, size=34, box=(0.63, 0.67), pad=0.13)
                    .move_to(c - direction[0] * UP * s / 2 + LEFT * (s + 0.57)))
    pairs = VGroup(*(
        T(pair, 41, CREAM, weight=BOLD, t2c={"P": PURPLE, "p": CREAM})
        .move_to(center + UP * 0.38)
        for pair, center in zip(("PP", "Pp", "Pp", "pp"), centers)
    ))
    blooms = VGroup(*(flower(i == 3, center + DOWN * 0.39, 0.53)
                      for i, center in enumerate(centers)))
    square = VGroup(field, lines, parents, pairs, blooms)
    square.centers = centers
    square.blooms = blooms
    return square


def slot_position(index):
    if index <= SHORT_RUN:
        return np.array([0.43 + 0.66 * index, SLOT_Y, 0])
    return np.array([5.71 - 0.66 * (index - SHORT_RUN - 1), SLOT_Y - 0.68, 0])


def flower_row(filled=0, total=SHORT_RUN, next_slot=False):
    slots = VGroup()
    for index in range(total):
        at = slot_position(index)
        if index < filled:
            scale = 0.45 if index == SHORT_RUN and next_slot else 0.37
            slots.add(flower(OUTCOMES[index], at, scale))
        else:
            radius = 0.32 if index == SHORT_RUN and next_slot else 0.225
            color = BG if index == SHORT_RUN and next_slot else GREY
            slots.add(Circle(radius=radius, stroke_color=color, stroke_width=3).move_to(at))
    return slots


def row_trays(total=SHORT_RUN):
    return VGroup(*(RoundedRectangle(width=0.57, height=0.78, corner_radius=0.10,
                                     stroke_width=0, fill_color=GREY, fill_opacity=0.43)
                    .move_to(slot_position(i)).set_z_index(-1) for i in range(total)))


def landing_frame(square, index):
    return RoundedRectangle(width=1.83, height=1.83, corner_radius=0.16,
                            stroke_color=TEAL, stroke_width=5, fill_color=BG,
                            fill_opacity=0.88).move_to(square.centers[index]).set_z_index(-2)


def select(scene, square, index, via=(), seconds=1.15):
    """Follow the grid gutter before framing the chosen box."""
    points = [square.centers[i] + RIGHT * 0.72 + UP * 0.70 for i in (*via, index)]
    marker = Dot(radius=0.14, color=TEAL).move_to(points[0])
    frame = landing_frame(square, index)
    arrival = [FadeIn(marker, run_time=0.18)]
    for point in points[1:]:
        arrival.append(marker.animate(run_time=0.3).move_to(point))
    scene.play(Succession(*arrival), run_time=seconds * 0.60)
    scene.play(FadeOut(marker), FadeIn(frame), run_time=seconds * 0.40)
    return frame


def sow(scene, square, row, index, seconds=1.0):
    """Copy the selected phenotype into its offspring slot."""
    result = flower_row(index + 1, index + 1, next_slot=True)[index]
    origin = square.blooms[SHORT_CELLS[index]] if index < len(SHORT_CELLS) else None
    if origin is None:
        scene.play(GrowFromCenter(result), run_time=seconds)
    else:
        entry = Succession(Wait(seconds * 0.40), FadeIn(result, run_time=seconds * 0.60))
        # The travelling copy follows the gutter and fades as the slot fills.
        token = Dot(radius=0.13, color=CREAM if OUTCOMES[index] else PURPLE)
        start = origin.get_center() + RIGHT * 0.72
        gutter = np.array([GRID_CENTER[0] + CELL + 0.30, SLOT_Y - 0.52, 0])
        path = VMobject().set_points_as_corners([start, [start[0], gutter[1], 0], gutter,
                                                 result.get_center()])
        token.move_to(start)
        travel = Succession(FadeIn(token, run_time=seconds * 0.13),
                            MoveAlongPath(token, path, run_time=seconds * 0.73),
                            FadeOut(token, run_time=seconds * 0.14))
        scene.play(travel, entry, FadeOut(row[index]), run_time=seconds)
        scene.add(result)
        row.submobjects[index] = result
        scene.add(row)


def prediction_label():
    return VGroup(T("Predicted ratio", 30, GOLD), M("3 purple : 1 white", 34, GOLD)
                  ).arrange(DOWN, buff=0.21).move_to([3.05, 0.87, 0])


def prediction_choices():
    """The four equally available outcomes, pictured above the separate sample row."""
    field = RoundedRectangle(width=4.10, height=0.97, corner_radius=0.13,
                             stroke_color=GOLD, stroke_width=2.8,
                             fill_color=GOLD, fill_opacity=0.28).move_to([3.05, -0.26, 0])
    blooms = VGroup(*(flower(i == 3, [1.65 + 0.93 * i, -0.26, 0], 0.62) for i in range(4)))
    return VGroup(field, blooms)


def share_bar_frame():
    boxes, labels = VGroup(), VGroup()
    for x, name, color in [(1.73, "Purple", PURPLE), (4.70, "White", CREAM)]:
        boxes.add(RoundedRectangle(width=1.68, height=2.46, corner_radius=0.13,
                                   stroke_color=color, stroke_width=3, fill_color=color,
                                   fill_opacity=0.11).move_to([x, 0.51, 0]))
        labels.add(T(name, 29, color).move_to([x, -1.07, 0]))
    return VGroup(boxes, labels)


def bar_fills(white_share, total):
    """Two equal-height scales, reading fractions from the same outcomes."""
    def fill(x, share, color):
        height = max(0.001, 2.27 * share)
        return Rectangle(width=1.49, height=height, stroke_width=0,
                         fill_color=color, fill_opacity=0.87 if share else 0
                         ).move_to([x, -0.62 + height / 2, 0])

    return always_redraw(lambda: VGroup(
        fill(1.73, (1 - white_share.get_value()) if total.get_value() else 0, PURPLE),
        fill(4.70, white_share.get_value() if total.get_value() else 0, CREAM),
    ))


def white_rail(white_share):
    y, left, right = -3.02, 0.40, 5.86
    point = lambda share: np.array([interpolate(left, right, share), y, 0])
    rail = Line(point(0), point(1), stroke_width=4, color=GREY)
    target = Triangle(stroke_width=0, fill_color=GOLD, fill_opacity=1).scale(0.15)
    target.rotate(PI).move_to(point(PREDICTED_SHARE) + UP * 0.27)
    label = T("White share", 28, CREAM).move_to([3.95, -3.47, 0])
    percent = T("25%", 28, GOLD).move_to(point(PREDICTED_SHARE) + DOWN * 0.45)
    dot = always_redraw(lambda: Dot(point(white_share.get_value()), radius=0.16,
                                   fill_color=CREAM, stroke_color=BG, stroke_width=2))
    return VGroup(rail, target, label, percent), dot


def predict_choices():
    # Two routes approach the empty slot from different directions.
    from_row = Arrow([2.80, -1.16, 0], [5.47, -1.245, 0], buff=0.05,
                     color=GOLD, stroke_width=5, tip_length=0.20)
    from_square = VGroup(
        Line([-1.19, 0.77, 0], [6.18, 0.77, 0], color=TEAL, stroke_width=5),
        Line([6.18, 0.77, 0], [6.18, -0.72, 0], color=TEAL, stroke_width=5),
        Arrow([6.18, -0.72, 0], [6.11, -1.42, 0], buff=0,
              color=TEAL, stroke_width=5, tip_length=0.21),
    )
    force = VGroup(from_row, boxed_label("Force a balance?", GOLD, 29,
                                        box=(3.62, 0.68), fill_opacity=0.30)
                   .move_to([4.20, -0.55, 0]))
    same = VGroup(from_square, boxed_label("Same chance map?", TEAL, 29,
                                           box=(3.83, 0.68), fill_opacity=0.30)
                  .move_to([2.81, 1.31, 0]))
    question = question_card(QUESTION, y=2.37, size=34, max_w=5.9).move_to([3.14, 2.48, 0])
    question.add_to_back(RoundedRectangle(width=6.17, height=0.86, corner_radius=0.15,
                                           stroke_width=0, fill_color=GOLD, fill_opacity=0.31)
                         .move_to(question))
    return force, same, question


def predict_trays():
    trays = row_trays(SHORT_RUN + 1)
    trays[-1].stretch_to_fit_width(0.71).stretch_to_fit_height(1.10)
    trays[-1].set_fill(GOLD, opacity=0.91)
    return trays


def predict_world():
    square = punnett_square()
    row = flower_row(SHORT_RUN, SHORT_RUN + 1, next_slot=True)
    rail, dot = white_rail(ValueTracker(RUNNING_WHITE[SHORT_RUN - 1]))
    force, same, question = predict_choices()
    return square, row, predict_trays(), rail, dot, force, same, question


def running_plot():
    plot = Plot(box=(-5.68, 6.02, -2.77, 1.92), xr=(1, len(OUTCOMES)), yr=(-0.04, 0.45),
                xticks=(1, 24, 48, 72, 96), yticks=((0, "0%"), (0.25, "25%"), (0.4, "40%")),
                color=GREY, size=28, stroke=4)
    field = Rectangle(width=11.70, height=4.69, stroke_width=0,
                      fill_color=TEAL, fill_opacity=0.20).move_to([0.17, -0.425, 0])
    target = plot.hline(PREDICTED_SHARE, color=GOLD)
    title = T("White share", 32, CREAM, weight=BOLD).move_to([-4.38, 3.17, 0])
    note = T("Computed example", 28, TEXT).move_to([3.96, 3.17, 0])
    return plot, field, target, title, note


def running_curve(plot):
    return plot.curve(lambda n: RUNNING_WHITE[round(n) - 1], color=CREAM, width=6, n=len(OUTCOMES))


def outcome_stream(n_exact):
    n = int(n_exact + 0.00001)
    progress = n_exact - n
    return VGroup(*(Dot([5.78 - (n - 1 - i + progress) * 0.48, -3.55, 0],
                         radius=0.158, color=CREAM if OUTCOMES[i] else PURPLE)
                    for i in range(max(0, n - 23), n)))


def mendel_panel():
    """Seven dominant-to-recessive ratios, plotted at full precision."""
    left, right = -2.53, 2.48
    y_top, y_bottom = 1.81, -2.55
    x = lambda ratio: interpolate(left, right, (ratio - 2.74) / (3.24 - 2.74))
    field = Rectangle(width=right - left, height=5.12, stroke_width=0,
                      fill_color=TEAL, fill_opacity=0.22).move_to([(left + right) / 2, -0.38, 0]).set_z_index(-2)
    axis = Line([left, 2.30, 0], [right, 2.30, 0], color=GREY, stroke_width=4)
    target = Line([x(3), -2.91, 0], [x(3), 2.44, 0], color=GOLD, stroke_width=3)
    mark = M("3 : 1", 33, GOLD).move_to([x(3), 2.92, 0])
    heading = T("Mendel’s counts", 36, TEXT, weight=BOLD).move_to([-4.54, 2.92, 0])
    names, guides, dots = VGroup(), VGroup(), VGroup()
    for (trait, dominant, recessive), y in zip(MENDEL, np.linspace(y_top, y_bottom, len(MENDEL))):
        names.add(T(trait, 29).move_to([-6.22, y, 0], aligned_edge=LEFT))
        guides.add(Rectangle(width=right - left, height=0.43, stroke_width=0,
                             fill_color=TEAL, fill_opacity=0.22)
                   .move_to([(left + right) / 2, y, 0]).set_z_index(-1))
        dots.add(Dot([x(dominant / recessive), y, 0], radius=0.16, color=CREAM,
                     stroke_color=BG, stroke_width=2))
    span = (min(dot.get_x() for dot in dots), max(dot.get_x() for dot in dots))
    return field, axis, target, mark, heading, names, guides, dots, span


def reading_guide():
    words = ("Counts", "Ratios", "Group sizes")
    ledger = Ledger([(word, "", TEXT) for word in words], top_left=(3.14, 1.12),
                    row_h=1.24, key_w=3.1, width=4.0, size=29)
    for row in ledger.rows:
        row.add(RoundedRectangle(width=0.79, height=0.60, corner_radius=0.09,
                                 stroke_color=TEAL, stroke_width=3, fill_opacity=0.55,
                                 fill_color=TEAL).move_to([6.0, row[0].get_y(), 0]))
    return ledger


def scope_icons():
    cloud = VGroup(*(Circle(radius=r, stroke_width=0, fill_color=GREY, fill_opacity=0.62)
                     .move_to([x, y, 0])
                     for x, y, r in [(-0.25, 0, 0.24), (0.02, 0.12, 0.31), (0.30, -0.02, 0.22)]))
    rain = VGroup(*(Line([x, -0.36, 0], [x - 0.09, -0.54, 0], color=GREY, stroke_width=3)
                    for x in (-0.23, 0.05, 0.32)))
    soil = VGroup(
        Polygon([-0.50, 0.29, 0], [0.50, 0.29, 0], [0.37, -0.36, 0], [-0.37, -0.36, 0],
                color=GREY, stroke_width=3, fill_color=GREY, fill_opacity=0.23),
        *[Line([-a, y, 0], [a, y, 0], color=GREY, stroke_width=3)
          for a, y in [(0.45, 0.05), (0.41, -0.17)]],
    )
    lost = VGroup(
        Ellipse(width=0.53, height=0.34, stroke_color=GREY, stroke_width=3,
                fill_color=GREY, fill_opacity=0.27).rotate(-0.45).shift(UP * 0.21 + LEFT * 0.15),
        DashedLine([-0.04, -0.01, 0], [0.30, -0.38, 0], color=GREY, stroke_width=3),
    )
    return [
        (icon.move_to([x, 1.61, 0]), T(word, 28, TEXT).move_to([x, 0.87, 0]))
        for icon, x, word in [(VGroup(cloud, rain), 0.77, "Weather"),
                              (soil, 2.98, "Soil"), (lost, 5.20, "Lost seeds")]
    ]


def schematic_rail(y, name, sample_count):
    left, right = 2.65, 6.03
    point = lambda share: np.array([interpolate(left, right, share / 0.40), y, 0])
    base = RoundedRectangle(width=right - left, height=0.59, corner_radius=0.07,
                            stroke_color=GREY, stroke_width=2, fill_color=GREY, fill_opacity=0.30)
    base.move_to([(left + right) / 2, y, 0]).set_z_index(-2)
    gold = Line(point(PREDICTED_SHARE) + DOWN * 0.37, point(PREDICTED_SHARE) + UP * 0.37,
                stroke_width=5, color=GOLD)
    label = T(name, 28).move_to([0.01, y, 0], aligned_edge=LEFT)

    def marker():
        share = np.interp(sample_count.get_value(), np.arange(1, len(OUTCOMES) + 1), RUNNING_WHITE)
        width = point(share)[0] - left
        bar = Rectangle(width=width, height=0.46, stroke_width=0, fill_color=CREAM,
                        fill_opacity=0.87).move_to([left + width / 2, y, 0]).set_z_index(-1)
        dot = Dot(point(share), radius=0.15, color=CREAM, stroke_color=BG, stroke_width=2)
        return VGroup(bar, dot)

    return VGroup(base, gold, label), always_redraw(marker)


class S00Link(SpokenScene, TitleCard):
    LESSON = LESSON_TITLE
    TITLE = FILM_TITLE

    def construct(self):
        square = punnett_square()
        row = flower_row()
        title = T(self.TITLE, 44, font=TITLE_FONT).move_to([3.10, 2.35, 0])
        lesson = T(self.LESSON, 28, TEAL).move_to([3.10, 1.69, 0])
        prediction = prediction_label()
        outcomes = prediction_choices()
        self.add(square[0], square[1], title, lesson)
        self.at("the first film")
        self.play(LaggedStart(*(FadeIn(m) for m in square[2:]), lag_ratio=0.35), run_time=2.4)

        self.at("why might their")
        self.play(FadeOut(title), FadeOut(lesson), run_time=0.45)
        self.play(LaggedStart(*(Create(slot) for slot in row), lag_ratio=0.22), run_time=1.7)
        self.play(FadeIn(prediction), run_time=0.65)

        self.at("a square gives")
        self.play(FadeIn(outcomes[0]), run_time=0.71)
        self.play(LaggedStart(*(GrowFromCenter(bloom) for bloom in outcomes[1]),
                              lag_ratio=0.43), run_time=2.14)

        self.at("a real group records")
        self.play(LaggedStart(*(FadeIn(tray) for tray in row_trays()),
                              lag_ratio=0.36), run_time=3.94)
        self.finish()


class S01Title(TitleCard):
    LESSON = LESSON_TITLE
    TITLE = FILM_TITLE

    def construct(self):
        square, row = punnett_square(), flower_row()
        prediction = VGroup(prediction_label(), prediction_choices())
        title = T(self.TITLE, 46, font=TITLE_FONT).move_to([3.10, 0.97, 0])
        rule = Line([1.49, 0.39, 0], [4.71, 0.39, 0], color=GOLD, stroke_width=4)
        self.add(square, row_trays(), row, prediction)
        self.play(FadeOut(prediction), run_time=0.34)
        self.play(FadeIn(title), GrowFromCenter(rule), run_time=0.62)
        self.wait(0.64)
        self.play(FadeOut(title), FadeOut(rule), run_time=0.40)


class S02Chance(SpokenScene):
    def construct(self):
        square, row = punnett_square(), flower_row()
        self.add(square, row_trays(), row)
        paper = RoundedRectangle(width=2.26, height=2.05, corner_radius=0.13,
                                 stroke_color=GREY, stroke_width=3,
                                 fill_color=GREY, fill_opacity=0.43).move_to([3.0, 0.64, 0])
        rules = VGroup(*(Line([2.22, y, 0], [3.78, y, 0], color=GREY, stroke_width=3)
                         for y in (1.09, 0.64, 0.19)))
        cross = Line(paper.get_corner(DL) + DL * 0.04, paper.get_corner(UR) + UR * 0.04,
                     color=GOLD, stroke_width=6)
        packing = T("Packing list", 30, TEXT).move_to([3.0, 2.21, 0])
        new_chance = T("New chance each time", 37, TEAL, weight=BOLD).move_to([3.06, 2.21, 0])

        self.at("think of the square")
        self.play(FadeIn(paper), LaggedStart(*(Create(l) for l in rules), lag_ratio=0.2),
                  run_time=1.35)

        self.at("not a packing list")
        self.play(Create(cross), FadeIn(packing), run_time=0.65)
        self.play(FadeOut(paper), FadeOut(rules), FadeOut(cross), FadeOut(packing), run_time=0.65)

        self.at("for every new offspring")
        frame = select(self, square, SHORT_CELLS[0], via=(2, 3, 1), seconds=2.9)

        self.at("the parent's allele")
        sow(self, square, row, 0, seconds=1.65)

        self.at("then the process")
        self.play(FadeOut(frame), run_time=0.56)
        self.play(square[0].animate.set_fill(TEAL, opacity=0.44), FadeIn(new_chance), run_time=0.95)
        self.play(square[0].animate.set_fill(TEAL, opacity=0.24), run_time=0.59)

        self.at("earlier flowers")
        frame = select(self, square, SHORT_CELLS[1], via=(0, 2, 3), seconds=2.0)
        sow(self, square, row, 1, seconds=1.45)
        self.play(FadeOut(frame), run_time=0.47)

        self.at("the map resets")
        self.play(LaggedStart(*(FadeIn(landing_frame(square, i), remover=True) for i in range(4)),
                              lag_ratio=0.36), run_time=1.80)
        self.play(FadeOut(new_chance), run_time=0.55)
        self.finish()


class S03SmallRun(SpokenScene):
    def construct(self):
        square, row = punnett_square(), flower_row(2)
        white_share, count = ValueTracker(0), ValueTracker(2)
        bars = share_bar_frame()
        fills = bar_fills(white_share, count)
        rail, dot = white_rail(white_share)
        note = T("Computed example", 33, TEXT, weight=BOLD).move_to([3.15, 2.38, 0])
        self.add(square, row_trays(), row)

        self.at("watch a small")
        self.play(FadeIn(bars), FadeIn(rail), run_time=0.90)
        self.play(FadeIn(fills), FadeIn(dot), FadeIn(note), run_time=0.72)

        self.at("several selectors land")
        for i in range(2, 5):
            frame = select(self, square, SHORT_CELLS[i], seconds=0.48)
            sow(self, square, row, i, seconds=0.53)
            self.play(FadeOut(frame), count.animate.set_value(i + 1),
                      white_share.animate.set_value(RUNNING_WHITE[i]), run_time=0.44)

        self.at("an uneven group")
        self.play(bars[0][0].animate.set_stroke(width=6), run_time=0.76)

        self.at("that does not make")
        self.play(bars[0][0].animate.set_stroke(width=3), run_time=0.36)
        self.play(LaggedStart(*(FadeIn(landing_frame(square, i), remover=True) for i in range(4)),
                              lag_ratio=0.25), run_time=1.50)

        self.at("a small group")
        for i in range(5, SHORT_RUN):
            frame = select(self, square, SHORT_CELLS[i], seconds=0.41)
            sow(self, square, row, i, seconds=0.56)
            self.play(FadeOut(frame), count.animate.set_value(i + 1),
                      white_share.animate.set_value(RUNNING_WHITE[i]), run_time=0.43)

        self.at("another short run")
        self.play(FadeOut(note), FadeOut(bars), FadeOut(fills), run_time=1.16)
        self.play(Indicate(square[1], color=TEAL, scale_factor=1), run_time=0.89)
        self.finish()


class S04Predict(SpokenScene):
    def construct(self):
        square, row, trays, rail, dot, force, same, question = predict_world()
        self.add(square, trays[:-1], row[:-1], rail, dot)

        self.at("the short row")
        purples = [tray for i, tray in enumerate(trays[:-1]) if not OUTCOMES[i]]
        self.play(LaggedStart(*(tray.animate.set_fill(PURPLE, opacity=0.71) for tray in purples),
                              lag_ratio=0.24), run_time=1.55)
        self.play(*(tray.animate.set_fill(GREY, opacity=0.43) for tray in purples), run_time=1.11)

        self.at("the next slot")
        self.play(FadeIn(trays[-1]), GrowFromCenter(row[-1]), run_time=1.33)

        self.at("does the earlier run")
        self.play(GrowArrow(force[0]), run_time=0.95)
        self.play(FadeIn(force[1]), run_time=0.52)

        self.at("or does the same")
        route = [square.centers[i] + RIGHT * 0.72 + UP * 0.70 for i in (0, 1, 3, 2, 0)]
        marker = Dot(route[0], radius=0.14, color=TEAL)
        path = VMobject().set_points_as_corners(route)
        self.play(FadeIn(marker), LaggedStart(*(Create(part) for part in same[0]), lag_ratio=0.6),
                  run_time=1.20)
        self.play(MoveAlongPath(marker, path, rate_func=linear), FadeIn(same[1]), run_time=1.50)
        self.play(FadeOut(marker), run_time=0.52)

        self.at("make your prediction")
        self.play(FadeIn(question.question), run_time=0.62)
        self.play(FadeIn(question[0]), run_time=1.53)
        self.finish()


class S05Pause(PredictPause):
    def construct(self):
        # The script supplies 4.5 seconds. Hold the picture for that exact pause.
        self.add(*predict_world())
        self.wait(self.narration_s)


class S06Reveal(SpokenScene):
    def construct(self):
        square, row, trays, rail, dot, force, same, question = predict_world()
        white_share = ValueTracker(RUNNING_WHITE[SHORT_RUN - 1])
        rail, dot = white_rail(white_share)
        self.add(square, trays, row, rail, dot, force, same, question)
        note = T("Separate chance", 37, TEAL, weight=BOLD).move_to([3.15, 2.39, 0])

        self.at("the same chance map")
        self.play(FadeOut(force), FadeOut(question), same[0].animate.set_stroke(width=8), run_time=0.80)
        self.play(FadeOut(same), run_time=0.55)
        frame = select(self, square, SHORT_CELLS[SHORT_RUN], via=(1, 0, 2), seconds=1.36)

        self.at("the next result")
        sow(self, square, row, SHORT_RUN, seconds=2.23)
        self.play(FadeOut(frame), trays[-1].animate.set_fill(GREY, opacity=0.43)
                  .stretch_to_fit_width(0.57).stretch_to_fit_height(0.78),
                  row[SHORT_RUN].animate.scale(0.37 / 0.45, about_point=slot_position(SHORT_RUN)),
                  white_share.animate.set_value(RUNNING_WHITE[SHORT_RUN]), run_time=0.85)

        self.at("each offspring is")
        bars = share_bar_frame()
        self.play(FadeIn(note), FadeIn(bars), run_time=0.90)
        fills = bar_fills(white_share, ValueTracker(SHORT_RUN + 1))
        self.play(FadeIn(fills), run_time=0.95)

        self.at("the group may move")
        extra = VGroup(*(flower(OUTCOMES[i], slot_position(i), 0.32) for i in range(9, 12)))
        for i in (0, 1):
            self.play(GrowFromCenter(extra[i]), white_share.animate.set_value(RUNNING_WHITE[9 + i]),
                      run_time=1.27)

        self.at("before later results")
        self.play(GrowFromCenter(extra[2]), white_share.animate.set_value(RUNNING_WHITE[11]),
                  run_time=1.35)
        self.finish()


class S07Larger(SpokenScene):
    def construct(self):
        square = punnett_square()
        row = flower_row(9, 9)
        extra = VGroup(*(flower(OUTCOMES[i], slot_position(i), 0.32) for i in range(9, 12)))
        count = ValueTracker(12)
        white_share = ValueTracker(RUNNING_WHITE[11])
        rail, dot = white_rail(white_share)
        note = T("Separate chance", 37, TEAL, weight=BOLD).move_to([3.15, 2.39, 0])
        trays = row_trays(9)
        bars = share_bar_frame()
        fills = bar_fills(white_share, count)
        plot, field, target, title, computed = running_plot()
        data_x = np.arange(1, len(OUTCOMES) + 1)
        share = lambda n: np.interp(n, data_x, RUNNING_WHITE)
        white_share.add_updater(lambda tracker: tracker.set_value(share(count.get_value())))
        self.add(white_share, square, trays, row, extra, rail, dot, note, bars, fills)
        full_curve = running_curve(plot)
        curve = always_redraw(lambda: full_curve.copy().pointwise_become_partial(
            full_curve, 0, (count.get_value() - 1) / (len(OUTCOMES) - 1)))
        cursor = plot.dot(count.get_value, lambda: share(count.get_value()), color=CREAM, radius=0.13)
        cursor.set_z_index(2)
        stream = always_redraw(lambda: outcome_stream(count.get_value()))
        self.at("now extend the computed")
        self.play(FadeOut(note), FadeOut(rail), FadeOut(dot), run_time=0.85)
        settled_stream = outcome_stream(count.get_value())
        bloom_to_dot = [ReplacementTransform(bloom, marker)
                        for bloom, marker in zip([*row, *extra], settled_stream)]
        self.play(*bloom_to_dot, FadeOut(trays), run_time=1.45)
        self.remove(*settled_stream)
        self.add(stream)

        self.at("more flower slots")
        self.play(count.animate.set_value(24), run_time=3.0, rate_func=linear)
        fills.clear_updaters()
        self.play(FadeOut(square), FadeOut(bars), FadeOut(fills), run_time=0.46)
        self.remove(white_share)
        self.play(FadeIn(field), Create(plot), Create(target), FadeIn(title), FadeIn(computed),
                  run_time=0.66)
        self.add(curve, cursor)

        self.at("the observed share")
        self.play(count.animate.set_value(48), run_time=4.40, rate_func=linear)

        self.at("with more separate outcomes")
        self.play(count.animate.set_value(72), run_time=5.45, rate_func=linear)

        self.at("the curve approaches")
        self.play(count.animate.set_value(len(OUTCOMES)), run_time=4.05, rate_func=linear)
        self.finish()


class S08Mendel(SpokenScene):
    def construct(self):
        plot, old_field, old_target, title, computed = running_plot()
        old_curve = running_curve(plot)
        stream = outcome_stream(len(OUTCOMES))
        cursor = plot.dot(lambda: len(OUTCOMES), lambda: RUNNING_WHITE[-1], color=CREAM, radius=0.13)
        cursor.clear_updaters()
        cursor.set_z_index(2)
        self.add(old_field, plot, old_target, old_curve, stream, cursor, title, computed)
        field, axis, target, mark, heading, names, guides, dots, _ = mendel_panel()

        self.at("mendel tested the pattern")
        self.play(FadeOut(plot, shift=LEFT * 0.65), FadeOut(old_field, shift=LEFT * 0.65),
                  FadeOut(old_curve, shift=LEFT * 0.65), FadeOut(stream, shift=LEFT * 0.65),
                  FadeOut(cursor, shift=LEFT * 0.65), FadeOut(title), FadeOut(computed), run_time=1.18)
        self.play(FadeIn(field), Create(axis), ReplacementTransform(old_target, target), run_time=1.28)
        self.play(FadeIn(heading), FadeIn(mark), run_time=0.70)

        self.at("he counted offspring")
        self.play(LaggedStart(*(AnimationGroup(FadeIn(name), FadeIn(guide))
                                for name, guide in zip(names, guides)), lag_ratio=0.31), run_time=4.5)

        self.at("place each dominant")
        entries = []
        for dot in dots:
            start = np.array([-2.53, dot.get_y(), 0])
            length = dot.get_x() - start[0]
            path = Rectangle(width=length, height=0.31, stroke_width=0,
                             fill_color=CREAM, fill_opacity=0.76)
            path.move_to(start + RIGHT * length / 2).set_z_index(-1)
            entries.append(Succession(
                AnimationGroup(GrowFromPoint(dot, start), GrowFromEdge(path, LEFT)),
                FadeOut(path),
            ))
        self.play(LaggedStart(*entries[:4], lag_ratio=0.45), run_time=4.48)

        self.at("the rows gather")
        self.play(LaggedStart(*entries[4:], lag_ratio=0.50), run_time=3.55)
        self.finish()


class S09Evidence(SpokenScene):
    def construct(self):
        field, axis, target, mark, heading, names, guides, dots, span = mendel_panel()
        self.add(field, axis, target, mark, heading, names, guides, dots)
        lower_left = [span[0] - 0.19, -2.99, 0]
        lower_right = [span[1] + 0.19, -2.99, 0]
        spread = VGroup(Line(lower_left, lower_right, stroke_width=4, color=CREAM),
                        Line(lower_left, np.array(lower_left) + UP * 0.15, stroke_width=4, color=CREAM),
                        Line(lower_right, np.array(lower_right) + UP * 0.15, stroke_width=4, color=CREAM))
        band = Rectangle(width=span[1] - span[0], height=4.83, stroke_width=0,
                         fill_color=CREAM, fill_opacity=0.25)
        band.move_to([(span[0] + span[1]) / 2, -0.38, 0]).set_z_index(-1)
        glow = Rectangle(width=0.23, height=5.12, stroke_width=0,
                         fill_color=GOLD, fill_opacity=0.84)
        glow.move_to([target.get_x(), -0.38, 0]).set_z_index(-1)
        ledger = reading_guide()
        self.add(ledger)

        self.at("that spread")
        self.play(GrowFromCenter(band), Create(spread), run_time=2.28)

        self.at("a prediction is useful")
        self.play(FadeIn(glow), run_time=2.35)

        self.at("even without an exact")
        self.play(FadeOut(glow), run_time=1.82)

        self.at("no single row")
        self.play(FadeOut(spread), FadeOut(band), run_time=2.65)

        self.at("compare counts")
        self.play(ledger.reveal(0), run_time=0.80)
        self.at("ratios")
        self.play(ledger.reveal(1), run_time=0.57)
        self.at("group sizes")
        self.play(ledger.reveal(2), run_time=0.83)
        self.finish()


class S10Scope(SpokenScene):
    def construct(self):
        field, axis, target, mark, heading, names, guides, dots, _ = mendel_panel()
        ledger = reading_guide()
        self.add(field, axis, target, mark, heading, names, guides, dots, *ledger.rows)
        square = punnett_square()
        one_gene = T("One-gene model", 31, TEAL, weight=BOLD).move_to([-3.51, -2.50, 0])
        outside = T("Outside this model", 32, TEXT, weight=BOLD).move_to([2.98, 2.64, 0])
        complex_traits = T("More complex inheritance", 28).move_to([3.0, 0.20, 0])
        icons = scope_icons()
        small_count, large_count = ValueTracker(4), ValueTracker(64)
        small_rail, small_dot = schematic_rail(-1.55, "Small group", small_count)
        large_rail, large_dot = schematic_rail(-2.45, "Large group", large_count)
        schematic = scope_tag("Schematic", size=28, color=TEXT)
        target_text = T("Target", 28, GOLD).move_to([4.76, -0.92, 0])

        self.at("the square remains")
        self.play(FadeOut(axis), FadeOut(target), FadeOut(mark), FadeOut(heading), FadeOut(names),
                  FadeOut(guides), FadeOut(dots), FadeOut(VGroup(*ledger.rows)), run_time=0.80)
        self.play(ReplacementTransform(field, square[0]), Create(square[1]),
                  FadeIn(square[2]), FadeIn(square[3]), FadeIn(square[4]), run_time=1.32)
        self.play(FadeIn(one_gene), FadeIn(outside), run_time=0.65)

        self.at("whether soil")
        self.play(LaggedStart(*(AnimationGroup(Create(icon), FadeIn(label), lag_ratio=0.40)
                                for icon, label in icons), lag_ratio=0.51), run_time=2.15)
        self.at("and more complex")
        self.play(FadeIn(complex_traits), run_time=0.88)

        self.at("within its scope")
        self.play(FadeIn(small_rail[0]), Create(small_rail[1]), FadeIn(small_rail[2]),
                  FadeIn(target_text), FadeIn(schematic), run_time=1.27)
        self.add(small_dot)
        self.play(small_count.animate.set_value(8), run_time=3.20, rate_func=linear)

        self.at("larger groups usually")
        self.play(FadeIn(large_rail[0]), Create(large_rail[1]), FadeIn(large_rail[2]), run_time=1.10)
        self.add(large_dot)
        self.play(large_count.animate.set_value(96), small_count.animate.set_value(12),
                  run_time=3.52, rate_func=linear)
        self.finish()


class S11End(EndCard):
    LINE = "Larger groups usually come closer to a Punnett square’s predicted ratio."
