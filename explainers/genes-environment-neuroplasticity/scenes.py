"""Same DNA, Different Lives. All diagrams are schematic.

Color map: gold DNA, blue shared settings, teal individual experience,
green gene activity, purple epigenetic tags, red buildup or limits,
and grey people and anatomy.
"""
import os

from bp_parts import *

PURPLE = "#A888E0"
FILM_TITLE = "Same DNA, Different Lives"
LESSON_TITLE = "Genetics, Environment and Neuroplasticity"
PREDICTION = "What experience might differ?"
TWIN_X = (-2.45, 2.45)
QUESTION_STYLE = {"y": 2.25, "size": 40, "color": TEXT}


def p(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, *, size=32, color=TEXT):
    return T(text, size, color).move_to(p(x, y))


def panel(width, height, center, color=BLUE, opacity=0.22):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.22, stroke_color=color,
        stroke_width=2.5, fill_color=color, fill_opacity=opacity,
    ).move_to(center)


def trace(points, color, width=4):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(points)


def link(start, end, color=GREY):
    return Arrow(start, end, buff=0, color=color, stroke_width=4, max_tip_length_to_length_ratio=0.23)


def silhouette(x, bottom, height=3.15):
    """Person pictogram with head and torso anchored to the same centerline."""
    head = Circle(radius=0.48, stroke_color=TEXT, stroke_width=2.5,
                  fill_color=GREY, fill_opacity=0.88).move_to(p(0, 1.08))
    body = Polygon(
        p(-0.28, 0.49), p(-0.66, 0.34), p(-0.89, -0.42), p(-0.59, -0.49),
        p(-0.39, -0.07), p(-0.37, -1.02), p(-0.30, -1.55), p(-0.05, -1.55),
        p(0, -0.83), p(0.05, -1.55), p(0.30, -1.55), p(0.37, -1.02),
        p(0.39, -0.07), p(0.59, -0.49), p(0.89, -0.42), p(0.66, 0.34),
        p(0.28, 0.49), stroke_color=TEXT, stroke_width=2.3,
        fill_color=GREY, fill_opacity=0.85,
    )
    person = VGroup(body, head).set_height(height).move_to(p(x, bottom), aligned_edge=DOWN)
    person.head = head
    return person


def dna_strip(x=-0.65, y=-2.98, width=9.05, matches=None):
    """A segmented schematic strip. Matching segments are gold in both strips."""
    active = [True] * 8 if matches is None else matches
    base = panel(width, 0.40, p(x, y), GOLD, opacity=0.19)
    step = (width - 0.24) / len(active)
    segments = VGroup(*(
        RoundedRectangle(
            width=step - 0.07, height=0.22, corner_radius=0.045,
            stroke_width=0, fill_color=GOLD if match else GREY,
            fill_opacity=0.91 if match else 0.48,
        ).move_to(p(x - (width - 0.24) / 2 + step * (i + 0.5), y))
        for i, match in enumerate(active)
    ))
    return VGroup(base, *segments)


def house_twins():
    """The opening frame shared by the hook, title, prediction, and handoff."""
    house = Polygon(
        p(-6.18, -2.36), p(-6.18, 1.88), p(-4.16, 2.99), p(4.16, 2.99), p(6.18, 1.88),
        p(6.18, -2.36), stroke_color=BLUE, stroke_width=3,
        fill_color=BLUE, fill_opacity=0.31,
    )
    twins = VGroup(*(silhouette(x, -1.98) for x in TWIN_X))
    return house, twins, dna_strip(), scope_tag(size=28, color=TEXT)


def prediction_card():
    card = question_card(PREDICTION, **QUESTION_STYLE)
    card.question.set_x(0)
    card.question.set_z_index(2)
    card.backing = boxed_label(PREDICTION, size=40, pad=0.29).box
    card.backing.move_to(card.question).set_stroke(TEAL, width=2.5).set_fill(BG, opacity=0.90)
    card.add_to_back(card.backing.set_z_index(1))
    return card


def violin(center):
    outline = VMobject(stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.42)
    outline.start_new_path(p(0, 0.55))
    outline.add_cubic_bezier_curve_to(p(-0.50, 0.62), p(-0.46, 0.20), p(-0.30, 0.13))
    outline.add_cubic_bezier_curve_to(p(-0.19, -0.06), p(-0.53, -0.09), p(-0.49, -0.43))
    outline.add_cubic_bezier_curve_to(p(-0.45, -0.87), p(0.45, -0.87), p(0.49, -0.43))
    outline.add_cubic_bezier_curve_to(p(0.53, -0.09), p(0.19, -0.06), p(0.30, 0.13))
    outline.add_cubic_bezier_curve_to(p(0.46, 0.20), p(0.50, 0.62), p(0, 0.55))
    neck = RoundedRectangle(
        width=0.17, height=0.87, corner_radius=0.06, color=TEAL,
        stroke_width=2, fill_color=TEAL, fill_opacity=0.85,
    ).move_to(p(0, 0.66))
    strings = VGroup(*(Line(p(x, -0.47), p(x, 0.93), color=TEXT, stroke_width=1.6)
                       for x in (-0.048, 0.048)))
    bridge = Line(p(-0.22, -0.15), p(0.22, -0.15), color=TEAL, stroke_width=4)
    bow = Line(p(0.61, -0.64), p(0.94, 0.86), color=TEAL, stroke_width=4)
    return VGroup(outline, neck, strings, bridge, bow).move_to(center)


def note(x, y, color=TEAL):
    head = Ellipse(width=0.29, height=0.20, color=color, stroke_width=0,
                   fill_opacity=1).rotate(0.25).move_to(p(x, y))
    stem = trace([p(x + 0.13, y), p(x + 0.13, y + 0.49),
                  p(x + 0.36, y + 0.36)], color, 3.4)
    return VGroup(head, stem)


def sports(center):
    field = Ellipse(width=1.87, height=0.77, stroke_color=TEAL, stroke_width=3)
    midfield = Line(UP * 0.38, DOWN * 0.38, color=TEAL, stroke_width=2)
    ball = Circle(radius=0.42, stroke_color=TEAL, stroke_width=3.5,
                  fill_color=BG, fill_opacity=1).shift(UP * 0.46)
    seams = VGroup(
        ArcBetweenPoints(p(-0.35, 0.23), p(0.30, 0.75), angle=-0.9, color=TEAL, stroke_width=2.5),
        ArcBetweenPoints(p(-0.37, 0.62), p(0.36, 0.31), angle=1.0, color=TEAL, stroke_width=2.5),
    )
    return VGroup(field, midfield, ball, seams).move_to(center)


def interests():
    fiddle = violin(p(-4.68, -0.15))
    field = sports(p(4.68, -0.15))
    return tuple(VGroup(
        panel(2.45, 3.13, p(sign * 4.72, -0.04), TEAL).set_fill(BG, opacity=0.73), icon,
    ) for sign, icon in zip((-1, 1), (fiddle, field)))


def books(center):
    return VGroup(*(
        RoundedRectangle(width=w, height=0.31, corner_radius=0.06, stroke_color=BLUE,
                         stroke_width=3, fill_color=BLUE, fill_opacity=0.52)
        for w in (1.10, 1.38, 1.56)
    )).arrange(DOWN, buff=0.06).move_to(center)


def school(center):
    walls = panel(1.55, 0.91, p(0, -0.23), BLUE, 0.42)
    roof = Polygon(p(-0.88, 0.28), p(0, 0.83), p(0.88, 0.28),
                   color=BLUE, fill_color=BLUE, fill_opacity=0.55, stroke_width=3)
    door = Rectangle(width=0.28, height=0.45, stroke_width=0,
                     fill_color=BG, fill_opacity=0.85).move_to(p(0, -0.46))
    windows = VGroup(*(Square(side_length=0.22, stroke_width=0, fill_color=TEXT,
                              fill_opacity=0.75).move_to(p(x, -0.16)) for x in (-0.45, 0.45)))
    return VGroup(walls, roof, door, windows).move_to(center)


def brain(center, width=2.35):
    """A head-on brain pictogram with space for the handoff's network."""
    shape = VMobject(stroke_color=TEXT, stroke_width=3.2, fill_color=GREY, fill_opacity=0.46)
    shape.start_new_path(p(0, 0.68))
    for a, b, c in (
        ((-0.28, 1.04), (-0.79, 0.91), (-0.83, 0.58)),
        ((-1.20, 0.54), (-1.25, 0.12), (-1.05, -0.09)),
        ((-1.19, -0.48), (-0.79, -0.70), (-0.48, -0.61)),
        ((-0.31, -0.83), (-0.10, -0.79), (0, -0.61)),
        ((0.10, -0.79), (0.31, -0.83), (0.48, -0.61)),
        ((0.79, -0.70), (1.19, -0.48), (1.05, -0.09)),
        ((1.25, 0.12), (1.20, 0.54), (0.83, 0.58)),
        ((0.79, 0.91), (0.28, 1.04), (0, 0.68)),
    ):
        shape.add_cubic_bezier_curve_to(p(*a), p(*b), p(*c))
    divider = Line(p(0, 0.58), p(0, -0.49), color=GREY, stroke_width=2.5)
    return VGroup(shape, divider).set_width(width).move_to(center)


class S00Hook(SpokenScene, TitleCard):
    TITLE = FILM_TITLE
    LESSON = LESSON_TITLE

    def construct(self):
        house, twins, dna, scope = house_twins()
        question = label("Same DNA, different lives?", 0, 2.25, size=43)
        fiddle, field = interests()
        first_note = note(-4.66, 0.99)
        second_note = note(4.42, 0.94)
        mark = VGroup(
            Circle(radius=0.94, color=TEAL, stroke_width=3, fill_color=BG, fill_opacity=0.85).move_to(p(0, -0.1)),
            label("?", 0, -0.10, size=88),
        )
        initial_dna = dna.copy().set_opacity(0.35)
        self.add(house, twins, initial_dna, question, scope)

        self.at("sharing one house", lead=0.43)
        self.play(house.animate.set_stroke(width=6).set_fill(opacity=0.36), run_time=0.8)
        self.at("nearly identical", lead=-0.24)
        self.play(Transform(initial_dna, dna), run_time=0.72)
        self.at("one becomes", lead=0.45)
        self.play(FadeIn(fiddle[0]), DrawBorderThenFill(fiddle[1]), run_time=1.05)
        self.at("quiet violinist", lead=-0.30)
        self.play(FadeIn(first_note, shift=UP * 0.28), run_time=1.0)
        self.at("the other loves", lead=0.46)
        self.play(FadeIn(field[0]), DrawBorderThenFill(field[1]), run_time=1.1)
        self.at("struggles to match", lead=0.40)
        self.play(FadeIn(second_note), run_time=0.35)
        self.play(Rotate(second_note, 0.27), run_time=0.6)
        self.at("produce different lives", lead=1.55)
        self.play(FadeOut(first_note), FadeOut(second_note), FadeIn(mark[0]), run_time=0.59)
        self.play(FadeIn(mark[1]), run_time=0.36)
        self.play(mark[1].animate.set_color(GOLD), run_time=0.9)
        self.finish()


class S01Title(TitleCard):
    TITLE = FILM_TITLE
    LESSON = LESSON_TITLE

    def construct(self):
        house, twins, dna, scope = house_twins()
        house.set_stroke(width=6).set_fill(opacity=0.36)
        title = T(self.TITLE, 51, TEXT, font=TITLE_FONT).move_to(p(0, 2.25))
        self.add(house, twins, dna, scope, *interests())
        self.play(FadeIn(title), run_time=0.28)
        self.wait(self.narration_s - self.elapsed())


def comparison():
    frames = TwoPanel("Identical (MZ)", "Fraternal (DZ)", colors=(BLUE, BLUE),
                      width=12.36, top=2.60, bottom=-2.34, gap=0.44, size=33)
    for box in (frames.left_frame, frames.right_frame):
        box.set_fill(BLUE, opacity=0.26)
    return frames


def egg(x, y):
    return Ellipse(width=0.68, height=0.84, stroke_color=GOLD, stroke_width=3,
                   fill_color=GOLD, fill_opacity=0.40).move_to(p(x, y))


class S02TwinsCompare(SpokenScene):
    def construct(self):
        house, twins, dna, scope = house_twins()
        house.set_stroke(width=6).set_fill(opacity=0.36)
        fiddle, field = interests()
        self.add(house, twins, dna, scope, fiddle, field)
        title = label("Behavioral genetics", 0, 3.39, size=37)
        frames = comparison()
        left, right = -3.2, 3.2
        shared_pair = VGroup(*(silhouette(left + dx, -1.72, 1.98) for dx in (-1.22, 1.22)))
        sibling_pair = VGroup(silhouette(right - 1.22, -1.72, 1.98), silhouette(right + 1.22, -1.72, 1.68))
        single = egg(left, 0.98)
        split_paths = VGroup(*(link(p(left + 0.31 * k, 0.78), p(left + 0.98 * k, 0.33), GOLD)
                               for k in (-1, 1)))
        two_eggs = VGroup(*(egg(right + dx, 0.98) for dx in (-1.22, 1.22)))
        separate_paths = VGroup(*(link(p(right + dx, 0.49), p(right + dx, 0.32), GOLD)
                                  for dx in (-1.22, 1.22)))
        label_all = label("Virtually all DNA", left, -1.54, color=GOLD)
        variable = label("Genes that vary", right, -1.43, color=GOLD)
        half = label("About half match on average", right, -1.98, size=29)
        all_dna = VGroup(*(dna_strip(left, y, 4.52) for y in (0.72, -0.13)))
        latter = [True, False, True, True, False, False, True, False]
        dz_dna = VGroup(dna_strip(right, 0.72, 4.52), dna_strip(right, -0.13, 4.52))
        matching_dna = VGroup(*(dna_strip(right, y, 4.52, latter) for y in (0.72, -0.13)))

        self.at("behavioral genetics")
        self.play(FadeIn(title), FadeOut(fiddle), FadeOut(field), run_time=0.65)
        self.at("genes and surroundings", lead=0.28)
        self.play(Indicate(dna, scale_factor=1, color=GOLD), run_time=0.8)
        self.play(Indicate(house, scale_factor=1, color=BLUE), run_time=0.85)
        self.at("differences across people", lead=0.15)
        self.play(Indicate(twins, scale_factor=1, color=TEXT), run_time=1.2)
        self.at("identical or monozygotic", lead=0.40)
        self.play(FadeOut(house), FadeOut(twins), FadeIn(frames.left_frame), FadeIn(frames.right_frame),
                  FadeIn(single), run_time=0.59)
        self.play(FadeIn(frames.left_head), run_time=0.55)
        self.at("twins split from one", lead=0.55)
        self.play(Create(split_paths), FadeIn(shared_pair, shift=DOWN * 0.16), run_time=1.42)
        self.at("sharing virtually all", lead=0.40)
        self.play(FadeOut(single), FadeOut(split_paths), FadeOut(shared_pair), run_time=0.31)
        self.play(LaggedStart(*(FadeIn(row, shift=RIGHT * 0.36) for row in all_dna), lag_ratio=0.35),
                  run_time=0.85)
        self.play(FadeIn(label_all), run_time=0.30)
        self.at("fraternal or dizygotic", lead=0.5)
        self.play(FadeIn(frames.right_head), DrawBorderThenFill(two_eggs), run_time=1.0)
        self.at("twins come from two", lead=0.32)
        self.play(Create(separate_paths), FadeIn(sibling_pair, shift=DOWN * 0.16), run_time=1.32)
        self.at("sharing about half", lead=0.47)
        self.play(FadeOut(two_eggs), FadeOut(separate_paths), FadeOut(sibling_pair), run_time=0.30)
        self.play(FadeIn(dz_dna), FadeIn(variable), run_time=0.48)
        self.play(Transform(dz_dna, matching_dna), run_time=0.75)
        self.play(FadeIn(half), run_time=0.48)
        self.finish()


class S03PredictShared(SpokenScene):
    def construct(self):
        house, twins, dna, scope = house_twins()
        stack = books(p(-4.65, -0.23))
        local_school = school(p(4.65, -0.23))
        shared = label("Shared environment", 0, 2.25, size=43, color=BLUE)
        q = prediction_card()
        self.add(house, twins, dna, scope)

        self.at("home conditions")
        self.play(Indicate(house, scale_factor=1, color=BLUE), run_time=0.92)
        self.at("household books", lead=0.50)
        self.play(DrawBorderThenFill(stack), run_time=0.65)
        self.at("a local school", lead=0.48)
        self.play(DrawBorderThenFill(local_school), run_time=0.68)
        self.at("form a shared", lead=0.28)
        self.play(FadeIn(shared), run_time=0.52)
        self.at("making siblings alike", lead=0.27)
        self.play(*(Indicate(twin.head, color=BLUE, scale_factor=1) for twin in twins), run_time=1.6)
        self.at("now look at", lead=0.37)
        self.play(FadeOut(stack), FadeOut(local_school), FadeOut(shared), run_time=0.72)
        self.at("in one home", lead=0.22)
        self.play(Indicate(dna, scale_factor=1, color=GOLD), run_time=1.0)
        self.at("what kind of experience", lead=0.36)
        self.play(FadeIn(q.question), run_time=0.63)
        self.at("why they differ", lead=-1.36)
        self.play(FadeIn(q.backing), run_time=0.40)
        self.finish()


class S04PredictPause(PredictPause):
    """Rebuild the previous frame and hold it without a countdown."""

    def construct(self):
        self.add(*house_twins(), prediction_card())
        self.wait(float(os.environ["KX_DURATION"]))


def experience_paths():
    return VGroup(*(
        CubicBezier(p(sign * 3.44, -0.69), p(sign * 3.76, -0.98),
                    p(sign * 4.10, -0.95), p(sign * 4.46, -0.37),
                    stroke_color=TEAL, stroke_width=7)
        for sign in (-1, 1)
    ))


def friends(center):
    return VGroup(silhouette(-0.25, -0.54, 1.15), silhouette(0.35, -0.54, 0.96)).move_to(center)


def teacher(center):
    board = panel(1.12, 0.73, p(0.25, 0.13), TEAL, 0.36)
    person = silhouette(-0.46, -0.5, 1.14)
    return VGroup(board, person).move_to(center)


def illness(center):
    thermometer = RoundedRectangle(width=0.22, height=1.14, corner_radius=0.10,
                                   color=TEAL, stroke_width=3)
    bulb = Circle(radius=0.20, color=TEAL, stroke_width=2, fill_opacity=0.8).shift(DOWN * 0.48)
    fluid = Line(DOWN * 0.44, UP * 0.19, color=TEAL, stroke_width=5)
    return VGroup(thermometer, bulb, fluid).rotate(-0.29).move_to(center)


class S05RevealNonshared(SpokenScene):
    def construct(self):
        house, twins, dna, scope = house_twins()
        paths = experience_paths()
        nonshared = label("Nonshared environment", 0, 2.25, size=41, color=TEAL)
        shared = label("Shared environment", 0, 2.25, size=41, color=BLUE)
        reading = ValueTracker(0.52)
        gauge = dial(reading, p(0, -0.40), radius=1.20, color=RED, fmt="")
        gauge.remove(gauge[3])
        error = label("Measurement error", 0, 2.25, size=41)
        imperfect = label("Imperfect reading", 0, -1.30, size=28)
        positions = (p(-4.64, 0.26), p(4.64, 0.26))
        examples = [
            (friends(positions[0]), label("Separate friends", -4.38, 1.30, size=30)),
            (teacher(positions[1]), label("Different teacher", 4.32, 1.30, size=30)),
            (illness(positions[0]), label("Illness", -4.65, 1.30, size=30)),
        ]
        q = prediction_card()
        self.add(house, twins, dna, scope, q)

        self.at("unique experiences")
        self.play(swap(q, nonshared, run_time=0.58), run_time=0.58)
        self.play(Create(paths), run_time=1.24)
        self.at("shared home conditions", lead=0.45)
        self.play(FadeOut(paths), swap(nonshared, shared, run_time=0.68), run_time=0.68)
        self.play(house.animate.set_stroke(width=6).set_fill(opacity=0.39), run_time=1.15)
        self.at("more alike", lead=0.44)
        self.play(*(Indicate(twin.head, scale_factor=1, color=BLUE) for twin in twins), run_time=1.25)
        self.at("differences point to", lead=0.50)
        self.play(house.animate.set_stroke(width=3).set_fill(opacity=0.31), run_time=0.46)
        self.play(swap(shared, nonshared, run_time=0.60), Create(paths), run_time=0.87)
        self.at("measurement error", lead=0.30)
        self.play(FadeOut(paths), swap(nonshared, error, run_time=0.62), FadeIn(gauge), run_time=0.62)
        self.at("imperfect readings", lead=0.36)
        self.play(FadeIn(imperfect), reading.animate.set_value(0.33), run_time=0.65)
        self.play(reading.animate.set_value(0.67), run_time=0.80)
        self.play(reading.animate.set_value(0.49), run_time=0.74)
        self.at("separate friends", lead=0.43)
        self.play(FadeOut(gauge), FadeOut(imperfect), swap(error, nonshared, run_time=0.50), run_time=0.50)
        icon, name = examples[0]
        self.play(FadeIn(paths), FadeIn(icon), FadeIn(name), run_time=0.48)
        for cue, (icon, name), (next_icon, next_name) in zip(
            ("a different teacher", "or an illness"), examples, examples[1:]
        ):
            self.at(cue, lead=0.32)
            self.play(FadeOut(icon), FadeOut(name), run_time=0.20)
            self.play(FadeIn(next_icon), FadeIn(next_name), run_time=0.42)
        self.at("pull twins apart", lead=0.28)
        self.play(*(path.animate.set_stroke(width=11) for path in paths), run_time=1.10)
        self.finish()


class S06Heritability(SpokenScene):
    def construct(self):
        house, twins, dna, scope = house_twins()
        self.add(house, twins, dna, scope)
        setting = panel(6.32, 4.86, p(-3.04, 0.15), BLUE, 0.34)
        formula = panel(5.55, 4.86, p(3.22, 0.15), BLUE, 0.18)
        students = VGroup(*(silhouette(x, -1.63, height) for x, height in
                            ((-5.42, 1.92), (-3.91, 2.55), (-2.38, 2.19), (-0.88, 1.62))))
        context = label("One group, one setting", -3.04, 2.13, size=32, color=BLUE)
        title = label("Heritability", 0, 3.13, size=43)
        old_pairs = VGroup(
            VGroup(silhouette(1.63, -0.72, 1.45), silhouette(2.65, -0.72, 1.45)),
            VGroup(silhouette(3.74, -0.72, 1.45), silhouette(4.74, -0.72, 1.23)),
        )
        old_names = VGroup(label("Identical", 2.14, -1.26, size=29), label("Fraternal", 4.24, -1.26, size=29))
        numerator = label("Variation tracking\ngenetic differences", 3.22, 0.88, size=34)
        denominator = label("Total trait variation", 3.22, -0.88, size=34)
        fraction_bar = Line(p(0.99, 0.00), p(5.45, 0.00), color=TEXT, stroke_width=4)
        shortest = min(students, key=lambda student: student.height)
        tallest = max(students, key=lambda student: student.height)
        brace_x = shortest.get_right()[0]
        height_brace = BraceBetweenPoints(p(brace_x, shortest.get_top()[1]),
                                          p(brace_x, tallest.get_top()[1]), direction=RIGHT, buff=0.12, color=TEXT)
        height_bars = VGroup(*(Rectangle(
            width=0.55, height=s.height, stroke_color=BLUE, stroke_width=2,
            fill_color=BLUE, fill_opacity=0.70,
        ).move_to(s.get_bottom(), aligned_edge=DOWN) for s in students))
        genetic_component = panel(4.70, 1.36, p(3.22, 0.88), GOLD, 0.34)
        setting.set_z_index(-2)
        height_bars.set_z_index(-1)

        self.at("comparing identical")
        self.play(FadeOut(house), FadeOut(twins), FadeIn(setting), FadeIn(formula), run_time=0.62)
        self.play(LaggedStart(*(FadeIn(pair) for pair in old_pairs), lag_ratio=0.5), run_time=1.0)
        self.play(FadeIn(old_names), run_time=0.45)
        self.at("raised together", lead=0.28)
        self.play(LaggedStart(*(FadeIn(s, shift=UP * 0.20) for s in students), lag_ratio=0.35), run_time=1.8)
        self.at("estimate heritability", lead=0.28)
        self.play(FadeIn(title), run_time=0.6)
        self.at("is the fraction", lead=0.43)
        self.play(FadeOut(old_pairs), FadeOut(old_names), run_time=0.34)
        self.play(Create(fraction_bar), FadeIn(denominator), run_time=0.96)
        self.at("across a group", lead=0.28)
        self.play(FadeIn(context), run_time=0.58)
        self.at("tracks genetic differences", lead=0.36)
        self.play(FadeIn(genetic_component), FadeIn(numerator, shift=UP * 0.13), run_time=0.85)
        self.at("think of height", lead=0.40)
        self.play(LaggedStart(*(GrowFromEdge(bar, DOWN) for bar in height_bars), lag_ratio=0.22),
                  GrowFromCenter(height_brace), run_time=1.19)
        self.play(LaggedStart(*(Indicate(s.head, scale_factor=1, color=BLUE) for s in students),
                              lag_ratio=0.52), run_time=1.64)
        self.finish()


def possibilities():
    """Gold inheritance feeding a fan of schematic possible outcomes."""
    paths = VGroup()
    outcomes = VGroup()
    for x, y, color in [(-5.0, 0.91, TEAL), (-3.14, 1.63, GREEN),
                        (0, 1.89, GREEN), (3.14, 1.63, TEAL), (5.0, 0.91, TEAL)]:
        paths.add(CubicBezier(p(-0.65, -2.59), p(-0.65, -0.94), p(x, -0.85), p(x, y - 0.27),
                              stroke_color=color, stroke_width=8))
        outcomes.add(Circle(radius=0.26, stroke_color=color, stroke_width=3,
                            fill_color=color, fill_opacity=0.76).move_to(p(x, y)))
    return paths, outcomes


def gate(impaired=False):
    """Two halves of one enzyme gate, constricted in the altered case."""
    color = GREY if impaired else GREEN
    gap = 0.22 if impaired else 0.64
    halves = VGroup()
    for sign in (1, -1):
        y = sign * (gap / 2)
        halves.add(Polygon(
            p(-1.68, y), p(-1.34, y + sign * 0.62), p(-0.40, y + sign * 0.62),
            p(-0.06, y), p(-0.61, y), p(-0.80, y + sign * 0.15), p(-1.17, y + sign * 0.15),
            stroke_color=color, stroke_width=3.5, fill_color=color, fill_opacity=0.62,
        ))
    return halves


def altered_copies():
    bars = VGroup()
    for x in (-2.22, 2.22):
        bars.add(Polygon(
            p(x - 1.93, -3.24), p(x + 1.93, -3.24), p(x + 1.93, -2.78),
            p(x + 0.22, -2.78), p(x, -3.00), p(x - 0.22, -2.78), p(x - 1.93, -2.78),
            stroke_color=GOLD, stroke_width=3, fill_color=GOLD, fill_opacity=0.48,
        ))
    return bars, label("Altered PAH copies", 0, -2.40, size=31, color=GOLD)


def pathway(impaired=False):
    """The same enzyme, substrate lane and brain geometry in both PKU scenes."""
    frame = panel(12.28, 4.63, p(0, 0.19), GREY, 0.31)
    input_name = label("Phenylalanine", -4.22, 1.93, size=33)
    enzyme_name = label("PAH enzyme", -0.87, 1.93, size=31, color=TEXT if impaired else GREEN)
    left_feed = link(p(-5.52, 0), p(-1.84, 0), GREY)
    brainward = link(p(0.18, 0), p(2.72, 0), GREY)
    arrows = VGroup(left_feed, brainward)
    return frame, arrows, gate(impaired), brain(p(4.56, 0.0)), input_name, enzyme_name


BUILDUP = ((3.31, -0.89), (3.81, -0.94), (4.31, -1.02), (4.83, -0.99),
           (5.22, -0.88), (3.50, -1.25), (4.04, -1.32), (4.58, -1.36))


def substrate(at, color=TEXT):
    return RoundedRectangle(width=0.27, height=0.27, corner_radius=0.07,
                            stroke_color=color, stroke_width=2, fill_color=color,
                            fill_opacity=0.85).move_to(at)


def toxicity_label():
    return label("Toxic buildup", 4.41, 1.93, size=32, color=RED)


class S07GuidingIdeaPku(SpokenScene):
    def construct(self):
        dna = dna_strip()
        scope = scope_tag(size=28, color=TEXT)
        paths, outcomes = possibilities()
        summary = label("Range of possibilities", 0, 2.94, size=45)
        frame, arrows, enzyme, gray_brain, substrate_name, enzyme_name = pathway()
        pku = label("Phenylketonuria (PKU)", 0, 3.13, size=41)
        copies, copy_name = altered_copies()
        weak_gate = gate(impaired=True)
        weak_gate_name = label("PAH enzyme", -0.87, 1.93, size=31)
        build_name = toxicity_label()
        self.add(dna, scope)

        self.at("genes set a range")
        self.play(LaggedStart(*(Create(path) for path in paths), lag_ratio=0.23), run_time=2.0)
        self.play(FadeIn(summary), run_time=0.54)
        self.at("while environments shape", lead=0.35)
        self.play(LaggedStart(*(GrowFromCenter(dot) for dot in outcomes), lag_ratio=0.39), run_time=1.68)
        self.at("gene activity unfold", lead=0.45)
        self.play(*(Indicate(dot, color=GREEN, scale_factor=1.22) for dot in outcomes if dot.get_color() == ManimColor(GREEN)),
                  run_time=1.18)
        self.at("take phenylketonuria", lead=0.45)
        self.play(FadeOut(paths), FadeOut(outcomes), FadeOut(summary), run_time=0.35)
        self.play(FadeIn(frame), FadeIn(pku), FadeIn(arrows), FadeIn(gray_brain), FadeIn(enzyme), run_time=0.49)
        self.wait(0.60)
        demo_tokens = VGroup(substrate(p(-2.46, -0.14)), substrate(p(-2.94, 0.15)))
        self.play(FadeIn(demo_tokens), run_time=0.24)
        self.play(demo_tokens.animate.shift(RIGHT * 1.94), run_time=0.65)
        self.play(FadeOut(demo_tokens, scale=0.2), run_time=0.33)
        self.at("two inherited", lead=0.36)
        self.play(FadeOut(dna), run_time=0.33)
        self.play(LaggedStart(*(DrawBorderThenFill(bar) for bar in copies), lag_ratio=0.52), run_time=1.3)
        self.play(FadeIn(copy_name), run_time=0.46)
        self.at("impair the enzyme", lead=0.46)
        self.play(Transform(enzyme, weak_gate), FadeIn(enzyme_name), run_time=0.66)
        self.play(swap(enzyme_name, weak_gate_name, run_time=0.59), run_time=0.59)
        self.at("breaks down phenylalanine", lead=0.60)
        tokens = VGroup(*(substrate(p(x, y)) for x, y in
                          ((-5.14, 0.50), (-4.61, 0.29), (-4.1, 0.52), (-3.57, 0.29), (-3.11, 0.51),
                           (-2.66, 0.31), (-2.16, 0.50), (-1.68, 0.29))))
        passing = substrate(p(-2.01, -0.27))
        self.play(FadeIn(substrate_name), FadeIn(tokens), FadeIn(passing), run_time=0.43)
        self.play(passing.animate.move_to(p(-0.88, 0)), run_time=0.7)
        self.play(FadeOut(passing, scale=0.23), run_time=0.42)
        self.at("can then build up", lead=0.62)
        self.play(LaggedStart(*(token.animate.move_to(p(*end)).set_color(RED)
                                for token, end in zip(tokens, BUILDUP)), lag_ratio=0.11),
                  run_time=1.82)
        self.play(FadeIn(build_name), run_time=0.40)
        self.finish()


def diet_intake():
    plate = Polygon(p(-0.60, 0.55), p(0, 0.72), p(0.60, 0.55), p(0.49, -0.11),
                    p(0, -0.63), p(-0.49, -0.11), stroke_color=TEAL, stroke_width=4,
                    fill_color=TEAL, fill_opacity=0.75)
    check = trace([p(-0.25, 0.07), p(-0.06, -0.12), p(0.28, 0.26)], BG, 5)
    return VGroup(plate, check).move_to(p(-4.90, -0.21)), link(p(-4.13, 0), p(-1.84, 0), GREY)


class S08PkuDiet(SpokenScene):
    def construct(self):
        frame, arrows, enzyme, gray_brain, substrate_name, enzyme_name = pathway(impaired=True)
        copies, copy_name = altered_copies()
        scope = scope_tag(size=28, color=TEXT)
        pku = label("Phenylketonuria (PKU)", 0, 3.13, size=41)
        build_name = toxicity_label()
        buildup = VGroup(*(substrate(p(*xy), RED) for xy in BUILDUP))
        self.add(frame, arrows, enzyme, gray_brain, substrate_name, enzyme_name, copies, copy_name,
                 scope, build_name, buildup, pku)

        check = trace([p(-0.42, 0.04), p(-0.10, -0.25), p(0.44, 0.41)], TEAL, 8).move_to(p(-4.95, -0.54))
        screening = label("Newborn screening", 0, 3.13, size=40, color=TEAL)
        diet_name = label("Low-phenylalanine diet", 0, 3.13, size=40, color=TEAL)
        diet_shield, limited_feed = diet_intake()
        outcome = boxed_label("Severe disability prevented", TEAL, 30, box=(5.67, 0.66),
                              min_size=30, fill_opacity=0.39).move_to(p(2.91, -1.68))
        outcome.label.set_color(TEXT)
        caveat = boxed_label("Modest differences may remain", TEXT, 30, box=(5.67, 0.66),
                             min_size=30, fill_opacity=0.12).move_to(outcome)
        reduced = label("Less buildup", 4.41, 1.93, size=32, color=TEAL)
        same_gene = label("Same altered PAH copies", 0, -2.40, size=31, color=GOLD)
        intake_focus = panel(2.37, 1.36, p(-2.95, 0.03), TEAL, 0.42).set_z_index(-1)

        self.at("if newborn screening")
        self.play(swap(pku, screening, run_time=0.61), Create(check), run_time=0.81)
        self.at("a lifelong low", lead=0.54)
        self.play(FadeOut(check), run_time=0.26)
        self.play(FadeIn(diet_shield, shift=RIGHT * 0.55),
                  Transform(arrows[0], limited_feed), run_time=0.60)
        self.play(swap(screening, diet_name, run_time=0.69), run_time=0.69)
        self.at("prevents severe", lead=0.31)
        self.play(LaggedStart(*(FadeOut(token, scale=0.35) for token in buildup[2:]),
                              lag_ratio=0.25), run_time=1.7)
        self.play(swap(build_name, reduced, run_time=0.50), run_time=0.50)
        self.play(FadeIn(outcome), gray_brain[0].animate.set_fill(opacity=0.80), run_time=0.70)
        self.at("modest cognitive differences", lead=0.39)
        self.play(swap(outcome, caveat, run_time=0.85), run_time=0.85)
        self.at("can still remain", lead=0.30)
        self.play(Indicate(gray_brain[0], color=GREY, scale_factor=1), run_time=0.9)
        self.at("less phenylalanine comes", lead=0.50)
        small_input = VGroup(substrate(p(-3.98, 0.37)), substrate(p(-3.43, 0.47)))
        frame.set_z_index(-2)
        self.play(FadeIn(intake_focus), FadeIn(small_input, shift=RIGHT * 0.25), run_time=0.55)
        self.play(small_input.animate.shift(RIGHT * 1.42), run_time=1.20)
        self.at("so less builds", lead=0.40)
        self.play(FadeOut(intake_focus), FadeOut(small_input), Indicate(buildup[0], scale_factor=1.12, color=RED),
                  Indicate(buildup[1], scale_factor=1.12, color=RED), run_time=1.03)
        self.at("the altered gene", lead=0.36)
        self.play(swap(copy_name, same_gene, run_time=0.80),
                  copies.animate.set_fill(opacity=0.82), run_time=0.92)
        self.finish()


SEQ_X, SEQ_Y = 0.0, -1.32


def letter_strip():
    """A representative unchanging sequence, shown as text on the schematic strip."""
    width = 5.1
    frame = panel(width, 0.62, p(SEQ_X, SEQ_Y), GOLD, 0.24)
    backing = panel(width - 0.22, 0.36, p(SEQ_X, SEQ_Y), BG, 0.91).set_stroke(width=0)
    letters = VGroup(*(label(base, x, SEQ_Y, size=29, color=GOLD)
                       for base, x in zip("ACTGTAGC", np.linspace(-2.10, 2.10, 8))))
    return VGroup(frame, backing, letters)


def variant_pool(x, y, variants):
    return VGroup(*(RoundedRectangle(
        width=0.38, height=0.42, corner_radius=0.09, stroke_color=GOLD,
        stroke_width=2, fill_color=GOLD, fill_opacity=0.95 if variant else 0.11,
    ).move_to(p(x + (i - 2) * 0.49, y)) for i, variant in enumerate(variants)))


def reader(center):
    return VGroup(
        panel(1.03, 0.42, center, GREEN, 0.63),
        trace([center + p(-0.36, -0.13), center + p(-0.36, -0.30),
               center + p(0.36, -0.30), center + p(0.36, -0.13)], GREEN, 3.5),
    )


class S09TwoClocksExpression(SpokenScene):
    def construct(self):
        dna = dna_strip()
        scope = scope_tag(size=28, color=TEXT)
        q = caption("How do surroundings shift traits?", size=38, y=3.33)
        frame, feeds, enzyme, gray_brain, substrate_name, enzyme_name = pathway(impaired=True)
        diet_shield, limited_feed = diet_intake()
        copies, copy_name = altered_copies()
        copies.set_fill(opacity=0.82)
        gray_brain[0].set_fill(opacity=0.80)
        copy_name.become(label("Same altered PAH copies", 0, -2.40, size=31, color=GOLD))
        reduced = label("Less buildup", 4.41, 1.93, size=32, color=TEAL)
        residue = VGroup(*(substrate(p(*xy), RED) for xy in BUILDUP[:2]))
        treated = VGroup(frame, limited_feed, feeds[1], enzyme, gray_brain, substrate_name,
                         enzyme_name, diet_shield, copies, copy_name, reduced, residue)
        upper_box = panel(12.26, 2.96, p(0, 1.40), BLUE, 0.29)
        lower_box = panel(12.26, 2.32, p(0, -1.46), TEAL, 0.19)
        upper = label("Across generations", 0, 2.44, size=35, color=BLUE)
        lower = label("During one lifetime", -3.81, -2.27, size=29, color=TEAL)
        pools = [
            variant_pool(-4.31, 1.34, (1, 0, 0, 1, 0)),
            variant_pool(0, 1.34, (1, 1, 0, 0, 1)),
            variant_pool(4.31, 1.34, (1, 1, 1, 0, 1)),
        ]
        arrows = VGroup(link(p(-2.86, 1.34), p(-1.42, 1.34), GOLD),
                        link(p(1.42, 1.34), p(2.86, 1.34), GOLD))
        parents = label("Parents", -4.31, 0.60, size=28)
        offspring = label("Offspring", 0, 0.60, size=28)
        later = label("Later generation", 4.31, 0.60, size=28)
        selection = label("Natural selection", 0, 2.44, size=35, color=BLUE)
        practice = violin(p(-4.80, -1.35)).set_height(1.13)
        practice_cue = link(p(-4.04, -1.32), p(-2.75, -1.32), TEAL)
        strip = letter_strip()
        unchanged = label("Same DNA letters", 0, -2.08, size=30, color=GOLD)
        expression = label("Gene expression", -3.81, -2.15, size=30, color=TEAL)
        scanner = reader(p(-1.86, -0.65))
        products = VGroup(*(substrate(p(x, y), GREEN) for x, y in
                            ((3.66, -1.36), (4.11, -1.20), (4.53, -1.39))))
        protein = place_label(T("Protein", 30, TEXT), products, dirs=(DOWN,), buff=0.25)
        output_panel = panel(2.72, 1.70, p(4.11, -1.44), GREEN, 0.37)
        self.add(treated, scope)

        self.at("how can surroundings")
        self.play(FadeIn(q), run_time=0.55)
        self.at("without rewriting", lead=0.42)
        self.play(Indicate(copies, color=GOLD, scale_factor=1), run_time=1.20)
        self.at("variants that affect", lead=0.42)
        self.play(FadeOut(treated), FadeOut(q), run_time=0.35)
        self.play(FadeIn(upper_box), FadeIn(upper), FadeIn(pools[0]), FadeIn(dna), run_time=0.35)
        self.play(FadeIn(parents), run_time=0.37)
        self.at("survival and reproduction", lead=0.25)
        self.play(Create(arrows[0]), run_time=0.95)
        self.play(FadeIn(pools[1], shift=RIGHT * 0.18), FadeIn(offspring), run_time=0.67)
        self.at("less common across", lead=0.40)
        self.play(Create(arrows[1]), run_time=0.63)
        self.play(FadeIn(pools[2], shift=RIGHT * 0.18), FadeIn(later), run_time=0.91)
        self.at("natural selection", lead=0.31)
        self.play(swap(upper, selection, run_time=0.70), run_time=0.70)
        self.at("learning a skill", lead=0.45)
        self.play(FadeIn(lower_box), DrawBorderThenFill(practice), FadeIn(lower), run_time=0.76)
        self.play(Create(practice_cue), FadeIn(strip), run_time=0.98)
        self.at("letter's unchanged", lead=0.34)
        self.play(FadeIn(unchanged), strip[0].animate.set_fill(opacity=0.50), run_time=0.85)
        self.at("surroundings influence", lead=0.40)
        self.play(swap(lower, expression, run_time=0.70), FadeIn(scanner),
                  lower_box.animate.set_fill(opacity=0.37), run_time=0.90)
        self.at("cells read genes", lead=0.42)
        self.play(scanner.animate.move_to(p(2.05, -0.65)), run_time=1.26)
        self.play(scanner.animate.move_to(p(0.43, -0.65)), run_time=0.66)
        self.at("such as proteins", lead=0.48)
        self.play(FadeIn(output_panel),
                  LaggedStart(*(GrowFromCenter(token) for token in products), lag_ratio=0.25), run_time=0.67)
        self.play(FadeIn(protein), run_time=0.40)
        self.finish()


def bookmark(x, y):
    return Polygon(
        p(x - 0.105, y), p(x - 0.105, y + 0.38), p(x + 0.105, y + 0.38),
        p(x + 0.105, y), p(x, y + 0.10), stroke_color=PURPLE, stroke_width=2.2,
        fill_color=PURPLE, fill_opacity=0.86,
    )


def package(x, y, tight):
    """A schematic winding strip, with evenly spaced or crowded folds."""
    spacing = 0.32 if tight else 0.82
    corners = [p(x - 2.04, y), p(x - spacing * 2.5, y)]
    ribbon = VMobject(stroke_color=GOLD, stroke_width=12)
    ribbon.set_points_as_corners(corners)
    for i in range(5):
        a = x + (i - 2.5) * spacing
        turn = 0.65 * (-1) ** i
        ribbon.add_cubic_bezier_curve_to(
            p(a + spacing * 0.18, y + turn), p(a + spacing * 0.82, y + turn),
            p(a + spacing, y),
        )
    ribbon.add_line_to(p(x + 2.04, y))
    return ribbon


class S10Epigenetics(SpokenScene):
    def construct(self):
        strip = letter_strip()
        dna = dna_strip()
        scope = scope_tag(size=28, color=TEXT)
        carried_reader = reader(p(0.43, -0.65))
        carried_label = label("Same DNA letters", 0, -2.08, size=30, color=GOLD)
        strip[0].set_fill(opacity=0.50)
        frame = panel(12.26, 5.16, p(0, 0.20), PURPLE, 0.23).set_z_index(-2)
        title = label("Epigenetics", 0, 3.18, size=43)
        tags = VGroup(*(bookmark(x, -1.01) for x in (-1.5, 0.30, 1.50)))
        tag_name = boxed_label("Chemical tags", PURPLE, 32, box=(4.95, 0.68), min_size=32,
                               fill_opacity=0.42).move_to(p(0, 0.04))
        loose = package(-3.11, 1.0, tight=False)
        tight = package(3.11, 1.0, tight=True)
        loose_name = label("Looser packaging", -3.11, 1.96, size=31)
        tight_name = label("Tighter packaging", 3.11, 1.96, size=31)
        scanning = reader(p(-4.58, 0.19))
        blocked = label("Harder to read", 4.30, -0.08, size=32, color=RED)
        output = VGroup(*(substrate(p(x, -0.22), GREEN) for x in (-4.91, -4.45, -3.99)))
        active = boxed_label("Gene active", GREEN, 35, box=(4.9, 1.28), min_size=35,
                             fill_opacity=0.48).move_to(p(-3.1, 1.26))
        quiet = boxed_label("Gene quiet", TEXT, 35, box=(4.9, 1.28), min_size=35,
                            fill_opacity=0.10).move_to(p(3.1, 1.26))
        packing_panels = VGroup(*(panel(4.96, 1.94, p(x, 1.40), GOLD, 0.26) for x in (-3.11, 3.11)))
        active.label.set_color(TEXT)
        tag_name.label.set_color(TEXT)
        self.add(dna, scope, strip, carried_label, carried_reader)

        self.at("epigenetics studies")
        self.play(FadeIn(frame), run_time=0.64)
        self.bring_to_front(strip, carried_label, carried_reader)
        self.play(FadeIn(title), run_time=0.65)
        self.at("keep genes active", lead=0.34)
        self.play(carried_reader.animate.shift(LEFT * 2.27), FadeIn(active), run_time=1.0)
        self.play(carried_reader.animate.set_color(GREY), FadeIn(quiet), run_time=0.66)
        self.at("without changing", lead=0.33)
        self.play(FadeOut(carried_reader), strip[0].animate.set_fill(opacity=0.69), run_time=1.14)
        self.at("small chemical tags", lead=0.47)
        self.play(FadeOut(active), FadeOut(quiet), run_time=0.44)
        self.play(LaggedStart(*(FadeIn(tag, shift=DOWN * 0.30) for tag in tags), lag_ratio=0.5),
                  run_time=1.03)
        self.play(FadeIn(tag_name), run_time=0.46)
        self.at("or looser packaging", lead=1.20)
        self.play(FadeIn(packing_panels[0]), Create(loose), run_time=0.71)
        self.play(FadeIn(packing_panels[1]), Create(tight), run_time=0.67)
        self.play(FadeIn(loose_name), FadeIn(tight_name), run_time=0.52)
        self.at("act like bookmarks", lead=0.25)
        self.play(*(Indicate(tag, color=PURPLE, scale_factor=1.1) for tag in tags), run_time=0.83)
        self.at("packaging can make", lead=0.80)
        self.play(FadeOut(tag_name), FadeIn(scanning), run_time=0.43)
        self.play(scanning.animate.shift(RIGHT * 1.36), FadeIn(output), run_time=0.72)
        self.play(scanning.animate.move_to(p(2.22, 0.08)), run_time=1.06)
        self.play(scanning.animate.set_color(RED), FadeIn(blocked), run_time=0.85)
        self.finish()


def neural_branches():
    """An unlabelled schematic inside the head, revealed on the handoff."""
    branches = (
        ((-1.55, 0.22), (-1.0, 0.05), (-0.62, -0.37), (-0.22, -0.18)),
        ((-1.0, 0.05), (-0.69, 0.47), (-0.26, 0.60)),
        ((-0.62, -0.37), (-1.10, -0.61)),
        ((0.19, 0.15), (0.62, -0.09), (1.09, 0.24), (1.49, 0.11)),
        ((0.62, -0.09), (0.84, -0.56), (1.19, -0.64)),
        ((1.09, 0.24), (0.81, 0.56), (0.85, 0.81)),
    )
    return VGroup(*(trace([p(*xy) for xy in branch], TEAL, 3.6) for branch in branches))


class S11ReturnHandoff(SpokenScene):
    def construct(self):
        house, twins, dna, scope = house_twins()
        self.add(house, twins, dna, scope)
        tags = VGroup(*(bookmark(x, -2.77) for x in (-3.5, -2.78, 1.70, 2.50, 3.20)))
        fiddle, field = interests()
        heads = VGroup(*(brain(twin.head.get_center(), width=0.74) for twin in twins))
        routes = VGroup(*(
            CubicBezier(p(sign * 4.04, 0.13), p(sign * 3.77, 0.08), p(sign * 3.65, 1.24), p(sign * 2.97, 0.96),
                        stroke_color=TEAL, stroke_width=6)
            for sign in (-1, 1)
        ))
        q = question_card("How much can experience\nrewire the brain?", y=2.86, size=42, color=TEXT)
        closeup = brain(p(0, -0.24), width=5.92)
        wiring = neural_branches().shift(DOWN * 0.24).scale(1.40, about_point=p(0, -0.24))
        closeup_frame = panel(12.28, 4.70, p(0, -0.24), GREY, 0.32)

        self.at("back to our twins")
        self.play(*(Indicate(twin.head, scale_factor=1, color=TEXT) for twin in twins), run_time=1.0)
        self.at("inherited DNA opens", lead=0.50)
        self.play(dna[0].animate.set_fill(opacity=0.66), run_time=1.6)
        self.at("while daily surroundings", lead=0.52)
        self.play(FadeIn(fiddle), FadeIn(field), run_time=1.10)
        self.play(LaggedStart(*(Create(path) for path in routes), lag_ratio=0.35), run_time=0.92)
        self.at("and gene activity", lead=0.48)
        self.play(dna[0].animate.set_fill(opacity=0.19),
                  LaggedStart(*(FadeIn(tag, shift=DOWN * 0.13) for tag in tags), lag_ratio=0.28),
                  run_time=1.18)
        self.at("raises a second puzzle", lead=0.53)
        self.play(*(twin.head.animate.set_fill(BG, opacity=1) for twin in twins),
                  LaggedStart(*(FadeIn(b) for b in heads), lag_ratio=0.63), run_time=1.28)
        self.at("as experience shapes", lead=0.53)
        self.bring_to_front(heads[0])
        self.play(AnimationGroup(
            FadeOut(house), FadeOut(twins), FadeOut(fiddle), FadeOut(field), FadeOut(routes),
            FadeOut(heads[1]), FadeOut(tags), FadeIn(closeup_frame.set_z_index(-1)), run_time=0.79,
        ), Transform(heads[0], closeup, run_time=1.68))
        self.at("rewire the brain", lead=0.54)
        self.play(LaggedStart(*(Create(branch) for branch in wiring), lag_ratio=0.26),
                  FadeIn(q), run_time=1.22)
        self.finish()


class S12End(EndCard):
    LINE = "Genes set a range of possibilities; environments guide what unfolds."
