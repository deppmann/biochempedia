"""From Glance to Memory, staged on one overhead workbench.

Amber is fleeting sensory detail, cyan is selection and working memory,
mint is a lasting trace and its associations, and ivory is equipment and text.
The timing of the flash, afterimages, and clock is schematic.
"""

from bp_parts import *
from bp_style import EndCard


AMBER = GOLD
CYAN = BLUE
MINT = "#8DE1BA"
IVORY = "#F4F0E6"
BENCH = "#202B3A"
AMBER_INK = "#674D2A"
CYAN_INK = "#275167"
MINT_INK = "#2C5B4E"
NEUTRAL_INK = "#414A58"

DISPLAY_AT = (0, 0.55, 0)
GRID_ROWS = ("Q7MT", "4HL2", "R9BK")
ROW_Y = (2.02, 0.55, -0.92)
XS = (-2.61, -0.87, 0.87, 2.61)
TRAY_XS = (-3.45, -1.15, 1.15, 3.45)
TRAY_Y = -0.30
PATCH_AT = (0, -2.78, 0)
WORK_AT = (0, -0.25, 0)
PAIR_AT = (0, 0.1, 0)
PAIR_BACK = (0, 1.40, 0)
PREDICT_FILL = "#39677D"
PREDICT_COMPARE_FILL = "#396E85"
STUDY_X = {"sentence": -3.05, "case": 3.05}
FORMULA_X = {"sentence": -3.65, "case": 1.03}
RATIO = {"sentence": 81, "case": 15}
PROMPTS = {"sentence": "Fits the sentence?", "case": "Capital letters?"}
TASKS = {"sentence": "Sentence fit", "case": "Letter case"}


def plate(w, h, at=ORIGIN, color=GREY, surface=NEUTRAL_INK, radius=0.2, stroke=2.2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_color=color,
        stroke_width=stroke, fill_color=surface, fill_opacity=1,
    ).move_to(at)


def workbench():
    return plate(12.66, 6.94, surface=BENCH, radius=0.33, stroke=1.5)


def display():
    return plate(8.65, 5.08, DISPLAY_AT, AMBER, AMBER_INK, radius=0.31, stroke=3)


def grid():
    """The same twelve positions in the flash, the cue, and the closing callback."""
    cells, letters = VGroup(), VGroup()
    for y, row in zip(ROW_Y, GRID_ROWS):
        cell_row, letter_row = VGroup(), VGroup()
        for x, sign in zip(XS, row):
            at = (x, y, 0)
            cell_row.add(plate(1.48, 1.17, at, AMBER, "#795D32", stroke=1.4))
            letter_row.add(M(sign, 47, IVORY).move_to(at))
        cells.add(cell_row)
        letters.add(letter_row)
    return cells, letters


def afterimage():
    return VGroup(*[
        RoundedRectangle(
            width=1.21, height=0.66, corner_radius=0.14, stroke_width=0,
            fill_color=AMBER, fill_opacity=0.69,
        ).move_to((x, ROW_Y[1], 0))
        for x in XS
    ])


def focus(w, h, at=ORIGIN):
    """Open-sided attention bracket. Its width and position show what is selected."""
    ends = VGroup()
    lip = min(0.30, w / 4)
    for sign in (-1, 1):
        x = sign * w / 2
        end = VMobject(stroke_color=CYAN, stroke_width=5)
        end.set_points_as_corners([
            (x - sign * lip, h / 2, 0), (x, h / 2, 0),
            (x, -h / 2, 0), (x - sign * lip, -h / 2, 0),
        ])
        ends.add(end)
    return ends.move_to(at)


def schematic():
    return scope_tag("schematic", size=28, color=IVORY).move_to((4.85, -2.94, 0))


def code_strip(at=WORK_AT, w=6.65, h=1.58):
    return plate(w, h, at, CYAN, CYAN_INK, radius=0.23, stroke=3)


def recalled_strip():
    at = (0, -2.78, 0)
    return VGroup(
        plate(3.75, 0.83, at, AMBER, AMBER_INK),
        M("4  H  L", 32, IVORY).move_to(at),
    )


def tone_ripple():
    return VGroup(*[
        Arc(radius=r, start_angle=-0.9, angle=1.8, arc_center=(4.52, 0.55, 0),
            color=IVORY, stroke_width=3.6)
        for r in (0.46, 0.82, 1.18, 1.54)
    ])


def sound_trace():
    # Discrete schematic waveform marks, with no calibrated axes or durations.
    heights = (0.27, 0.56, 0.92, 1.56, 2.05, 1.32, 2.38, 1.63, 0.97, 0.58, 0.25)
    return VGroup(*[
        RoundedRectangle(
            width=0.28, height=h, corner_radius=0.10, stroke_width=0,
            fill_color=AMBER, fill_opacity=0.88,
        ).move_to(((i - 5) * 0.49, 0.55, 0))
        for i, h in enumerate(heights)
    ])


def work_area():
    return plate(11.98, 6.48, (0, -0.04, 0), CYAN, "#233745", radius=0.32, stroke=2.4)


def passcode():
    return VGroup(
        code_strip(),
        VGroup(*[
            RoundedRectangle(width=0.97, height=0.65, corner_radius=0.14,
                             stroke_width=0, fill_color=IVORY, fill_opacity=0.87)
            .move_to((x, WORK_AT[1], 0)) for x in XS
        ]),
    )


def image_tile():
    at = (0, -0.35, 0)
    body = plate(3.35, 2.65, at, CYAN, CYAN_INK, radius=0.25, stroke=3)
    hills = Polygon((-1.25, -1.13, 0), (-0.39, 0.00, 0), (0.14, -0.61, 0),
                    (0.53, -0.14, 0), (1.25, -1.13, 0),
                    fill_color=CYAN, fill_opacity=0.67, stroke_width=0)
    sun = Dot((0.75, 0.34, 0), radius=0.19, color=IVORY)
    return VGroup(body, hills, sun)


def prediction(highlighted=False):
    upper = code_strip((0, 0.56, 0), w=8.10)
    lower = code_strip((0, -1.43, 0), w=8.10)
    if highlighted:
        upper.set_fill(PREDICT_COMPARE_FILL)
        lower.set_fill(PREDICT_COMPARE_FILL)
    digits = VGroup(*[M(s, 64, IVORY).move_to((x, 0.56, 0))
                      for x, s in zip(XS, "1776")])
    year = M("1776", 64, IVORY).move_to(lower)
    question = question_card("Same memory load?", y=2.25, color=IVORY, size=43)
    question.shift(RIGHT * 0.5)
    question.add_to_back(plate(8.10, 1.07, (0, 2.25, 0), IVORY, "#566576"))
    return upper, lower, digits, year, question


def capacity_tray():
    body = plate(9.72, 3.14, (0, TRAY_Y, 0), CYAN, CYAN_INK, radius=0.39, stroke=3)
    circle = Circle(radius=0.61)
    diamond = Square(side_length=0.94).rotate(PI / 4)
    triangle = Triangle().set_height(1.21)
    hexagon = RegularPolygon(n=6, radius=0.65)
    shapes = VGroup(circle, diamond, triangle, hexagon)
    for x, shape in zip(TRAY_XS, shapes):
        shape.set_fill(IVORY, 0.88).set_stroke(width=0).move_to((x, TRAY_Y, 0))
    label = T("About four chunks", 40, CYAN).move_to((0, 2.13, 0))
    return body, shapes, label


def year_tile(at=WORK_AT):
    box = code_strip(at, w=4.08, h=2.45)
    return VGroup(box, M("1776", 67, IVORY).move_to(box))


def word_tile(at=WORK_AT, color=CYAN, word="chair"):
    surface = MINT_INK if color == MINT else CYAN_INK
    box = plate(3.80, 2.28, at, color, surface, radius=0.24, stroke=3)
    return VGroup(box, T(word, 55, IVORY, weight=BOLD).move_to(box))


def chair_icon():
    """A familiar chair, seen from the side."""
    return VGroup(
        Line((-0.53, 0.65, 0), (-0.53, -0.63, 0)),
        Line((-0.53, 0, 0), (0.57, 0, 0)),
        Line((0.46, 0, 0), (0.46, -0.63, 0)),
    ).set_stroke(MINT, width=10)


def encoding_pair(at=PAIR_AT, spacing=2.52):
    x, y, _ = at
    word = word_tile((x - spacing, y, 0), MINT)
    box = plate(3.80, 2.28, (x + spacing, y, 0), MINT, MINT_INK, radius=0.24, stroke=3)
    example = VGroup(box, chair_icon().move_to(box))
    link = Line(word.get_right() + RIGHT * 0.11, box.get_left() + LEFT * 0.11,
                color=MINT, stroke_width=8)
    return word, example, link


def divider():
    return Line((0, -2.20, 0), (0, 1.48, 0), color=GREY, stroke_width=2)


def task_plate(kind, center=None, width=5.06):
    x = STUDY_X[kind] if center is None else center
    return plate(width, 3.23, (x, -0.45, 0), IVORY, NEUTRAL_INK, radius=0.28)


def task_prompt(kind):
    return T(PROMPTS[kind], 34, IVORY).move_to((STUDY_X[kind], 0.47, 0))


def study_word(kind):
    x = STUDY_X[kind]
    at = (x, -0.66, 0) if kind == "case" else (-2.18, -0.69, 0)
    label = boxed_label("CHAIR" if kind == "case" else "chair", IVORY, size=35, pad=0.23)
    label.box.set_fill(CYAN_INK, 1).set_stroke(CYAN, 2.6)
    return label.move_to(at)


def sentence_prompt():
    return VGroup(
        T("Sit on the", 29, IVORY).move_to((-4.40, -0.67, 0)),
        Line((-3.16, -1.42, 0), (-1.20, -1.42, 0), color=IVORY, stroke_width=3),
        T(".", 35, IVORY).move_to((-0.80, -0.85, 0)),
    )


def test_pair_focus():
    return focus(11.65, 3.63, (0, -0.45, 0))


def result_card(kind, aligned=False):
    x = FORMULA_X[kind] if aligned else STUDY_X[kind]
    width = 3.82 if aligned else 5.06
    body = task_plate(kind, x, width)
    heading = T(TASKS[kind], 35, IVORY).move_to((x, 0.54, 0))
    score = M(f"{RATIO[kind]}%", 67, IVORY).move_to((x, -0.69, 0))
    return body, heading, score


def yes_items():
    return caption("Yes items only", size=31, color=IVORY, y=-2.65).shift(RIGHT * 0.9)


def formula(y=2.24):
    labels = [
        T("Sentence rate", 36, IVORY).move_to((FORMULA_X["sentence"], y, 0)),
        T("case rate", 36, IVORY).move_to((FORMULA_X["case"], y, 0)),
    ]
    numbers = [
        M(f"{RATIO[kind]}%", 45, IVORY).move_to((FORMULA_X[kind], y, 0))
        for kind in ("sentence", "case")
    ]
    divide = M("÷", 48, IVORY).move_to((-1.32, y, 0))
    value = RATIO["sentence"] / RATIO["case"]
    equals = M(f"= {value:g}", 45, IVORY).move_to((4.39, y, 0))
    return labels, numbers, divide, equals


def ratio_focus(w=11.42, y=2.50):
    return focus(w, 0.92, (0.15, y, 0))


def timing_clock():
    c = (3.23, -0.52, 0)
    ring = Circle(radius=1.12, color=IVORY, stroke_width=4).move_to(c)
    hand = Line(c, (3.23, 0.25, 0), color=CYAN, stroke_width=6)
    short = Line(c, (2.79, -0.22, 0), color=IVORY, stroke_width=5)
    pivot = Dot(c, radius=0.07, color=IVORY)
    return VGroup(ring, short, hand, pivot), hand


def study_page():
    page = plate(7.26, 5.08, (-1.75, 0.55, 0), AMBER, AMBER_INK, radius=0.23, stroke=3)
    lines = VGroup(*[
        RoundedRectangle(
            width=width, height=0.12, corner_radius=0.05, stroke_width=0,
            fill_color=AMBER, fill_opacity=0.63,
        ).align_to((-4.65, 0, 0), LEFT).set_y(y)
        for width, y in ((5.65, 2.27), (4.83, 1.73), (3.56, 1.19),
                         (1.63, 0.17), (1.84, -0.35), (5.25, -1.13), (3.31, -1.65))
    ])
    VGroup(page, lines).stretch_to_fit_height(3.58).set_y(1.30)
    return page, lines


class S00Hook(SpokenScene):
    def construct(self):
        panel = display()
        cells, letters = grid()
        tag = schematic()
        self.add(workbench(), panel, tag, cells, letters)
        self.at("why can you", lead=0)
        self.play(FadeOut(letters), FadeOut(cells), run_time=0.38)

        self.at("a grid of letters")
        self.play(FadeIn(cells), run_time=1.06)
        self.at("digits flashes")
        self.play(FadeIn(letters), run_time=0.20)
        self.at("and vanishes")
        self.play(FadeOut(letters), FadeOut(cells), panel.animate.set_fill("#554125"),
                  run_time=0.58)

        self.at("you feel as though")
        ghost, _ = grid()
        ghost.set_opacity(0.25)
        self.play(Succession(FadeIn(ghost, run_time=0.35),
                             FadeOut(ghost, run_time=1.65)),
                  panel.animate.set_fill(AMBER_INK), run_time=2.0)
        self.at("can name only a few", lead=0.37)
        self.play(FadeIn(recalled_strip(), shift=DOWN * 0.42), run_time=1.55)
        self.finish()


class S01Title(TitleCard):
    TITLE = "From Glance to Memory"
    LESSON = "Sensory memory,\nworking memory and encoding"

    def construct(self):
        panel = display()
        strip = recalled_strip()
        title = T(self.TITLE, 49, IVORY, font=TITLE_FONT).move_to((0, 0.96, 0))
        rule = Line((-1.15, 0.38, 0), (1.15, 0.38, 0), color=AMBER, stroke_width=3)
        lesson = VGroup(*[T(line, 30, IVORY) for line in self.LESSON.splitlines()])
        lesson.arrange(DOWN, buff=0.16).next_to(rule, DOWN, buff=0.30)
        self.add(workbench(), panel, schematic(), strip)
        self.play(FadeOut(strip, shift=LEFT * 1.10), FadeIn(title), run_time=0.52)
        self.play(FadeIn(lesson), GrowFromCenter(rule), run_time=0.40)
        self.wait(0.58)
        self.play(FadeOut(VGroup(title, lesson, rule)), run_time=0.34)
        self.finish()


class S02PartialReport(SpokenScene):
    def construct(self):
        panel = display()
        cells, letters = grid()
        self.add(workbench(), panel, schematic())
        self.at("tested what was")
        self.play(FadeIn(cells), run_time=1.70)
        self.at("after the flash", lead=0.32)
        self.play(Succession(FadeIn(letters, run_time=0.20),
                             FadeOut(letters, run_time=0.25)))
        self.play(FadeOut(cells), panel.animate.set_fill("#534025"), run_time=0.72)

        self.at("a later tone")
        ripple = tone_ripple()
        self.play(LaggedStart(*[Create(arc) for arc in ripple], lag_ratio=0.30),
                  run_time=1.44)
        self.at("which row to report")
        blank_row = grid()[0][1]
        for cell in blank_row:
            cell.set_fill("#977747").set_stroke(opacity=0.76)
        bracket = focus(7.05, 1.40, (0, ROW_Y[1], 0))
        self.play(FadeIn(bracket, shift=LEFT * 0.65), FadeIn(blank_row),
                  FadeOut(ripple), run_time=1.75)
        self.at("they didn't know")
        self.play(panel.animate.set_fill(AMBER_INK), run_time=1.56)
        self.at("row sampled what")
        self.play(FadeOut(blank_row), FadeIn(afterimage()), run_time=1.45)
        self.finish()


class S03SensoryTrace(SpokenScene):
    def construct(self):
        panel = display()
        bracket = focus(7.05, 1.40, (0, ROW_Y[1], 0))
        trace = afterimage()
        wing_rows = VGroup(grid()[0][0], grid()[0][2]).set_opacity(0.29)
        self.add(workbench(), panel, schematic(), bracket, trace)
        self.at("that fleeting visual trace", lead=0)
        self.play(FadeIn(wing_rows), run_time=0.78)
        self.at("sensory memory")
        label = T("Sensory memory", 34, IVORY).move_to((0, -2.84, 0))
        self.play(FadeIn(label), run_time=0.55)
        self.at("it fades within")
        self.play(FadeOut(wing_rows), trace.animate.set_opacity(0.49),
                  panel.animate.set_fill("#544027"), run_time=1.55)
        self.at("while reporting takes")
        self.play(FadeOut(label), trace.animate.set_opacity(0.29),
                  panel.animate.set_fill(AMBER_INK), run_time=1.48)

        self.at("attention can select")
        patch = plate(1.55, 0.89, (XS[2], 0.55, 0), CYAN, CYAN_INK)
        self.play(Transform(bracket, focus(1.93, 1.17, (XS[2], 0.55, 0))),
                  FadeIn(patch), run_time=1.43)
        self.at("for further processing")
        self.play(Transform(bracket, focus(1.93, 1.17, PATCH_AT)),
                  patch.animate.move_to(PATCH_AT), FadeOut(trace), run_time=1.82)

        self.at("a sound leaves")
        sound = sound_trace()
        self.play(LaggedStart(*[GrowFromCenter(bar) for bar in sound], lag_ratio=0.10),
                  run_time=0.95)
        self.at("own trace for")
        self.play(FadeOut(sound), run_time=1.69)
        self.finish()


class S03IntoWorkspace(NarratedScene):
    def construct(self):
        bench = workbench()
        panel = display()
        patch = plate(1.55, 0.89, PATCH_AT, CYAN, CYAN_INK)
        bracket = focus(1.93, 1.17, PATCH_AT)
        tag = schematic()
        self.add(bench, panel, tag, patch, bracket)

        self.play(panel.animate.scale(0.68).move_to((0, 1.63, 0)),
                  patch.animate.move_to((0, -1.51, 0)),
                  bracket.animate.move_to((0, -1.51, 0)), run_time=1.70)
        self.play(FadeOut(panel, shift=UP * 0.72), FadeOut(tag),
                  patch.animate.move_to(WORK_AT), bracket.animate.move_to(WORK_AT),
                  run_time=1.42)
        area = work_area()
        area.set_z_index(-1)
        bench.set_z_index(-2)
        self.play(GrowFromCenter(area), run_time=1.24)
        self.play(Transform(patch, code_strip()),
                  Transform(bracket, focus(7.13, 1.94, WORK_AT)), run_time=1.42)
        self.finish()


class S04WorkingMemory(SpokenScene):
    def construct(self):
        strip = code_strip()
        bracket = focus(7.13, 1.94, WORK_AT)
        markers = passcode()[1]
        label = T("Working memory", 43, IVORY).move_to((0, 2.38, 0))
        self.add(workbench(), work_area(), strip, bracket)
        self.at("selected information can", lead=0)
        self.play(FadeIn(label, run_time=0.52), FadeIn(markers, run_time=1.25))

        self.at("it holds information")
        self.play(markers.animate.set_fill(CYAN), run_time=1.32)
        self.at("lets you rearrange")
        arranged = markers.copy()
        for cell, x in zip(arranged, (-1.89, -0.66, 0.66, 1.89)):
            cell.set_x(x).set_fill(IVORY)
        self.play(Transform(markers, arranged), run_time=1.05)

        self.at("silently repeat a")
        code = VGroup(strip, markers)
        self.play(FadeOut(bracket), run_time=0.24)
        track = VMobject()
        track.set_points_smoothly([WORK_AT, (1.12, 0.14, 0), (0.24, 0.69, 0),
                                   (-1.10, 0.20, 0), WORK_AT])
        self.play(MoveAlongPath(code, track), run_time=1.56, rate_func=smooth)
        self.at("turn an image")
        image = image_tile()
        self.play(swap(code, image, run_time=0.40), run_time=0.40)
        self.play(Rotate(image, angle=-PI / 3), run_time=1.74)

        self.at("attention helps coordinate")
        image_focus = focus(4.46, 4.43, image.get_center())
        self.play(FadeIn(image_focus, shift=RIGHT * 0.58), run_time=1.48)
        self.finish()


class S04ResetCode(NarratedScene):
    def construct(self):
        label = T("Working memory", 43, IVORY).move_to((0, 2.38, 0))
        area = work_area()
        image = image_tile().rotate(-PI / 3)
        bracket = focus(4.46, 4.43, image.get_center())
        self.add(workbench(), area, label, image, bracket)
        self.play(Rotate(image, angle=PI / 3), FadeOut(label),
                  Transform(bracket, focus(3.79, 2.98, image.get_center())), run_time=1.26)
        strip = code_strip()
        self.play(FadeOut(VGroup(*image[1:])), Transform(image[0], strip),
                  Transform(bracket, focus(7.13, 1.94, WORK_AT)), run_time=1.38)
        upper, lower, *_ = prediction()
        self.play(Transform(image[0], upper), FadeOut(bracket), run_time=1.29)
        self.play(GrowFromEdge(lower, UP), run_time=1.89)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        upper, lower, digits, year, question = prediction()
        self.add(workbench(), work_area(), upper, lower)
        self.at("holding the digits")
        self.play(LaggedStart(*[FadeIn(d) for d in digits], lag_ratio=0.85),
                  upper.animate.set_fill(PREDICT_FILL), run_time=2.63)
        self.at("now recognize them")
        self.play(lower.animate.set_fill(PREDICT_FILL), run_time=1.46)
        self.at("familiar year")
        self.play(FadeIn(year), run_time=1.15)

        self.at("you still have")
        self.play(
            LaggedStart(*[Indicate(d, color=CYAN, scale_factor=1.03, run_time=0.36)
                          for d in digits], lag_ratio=0.80),
            upper.animate.set_fill(CYAN_INK), lower.animate.set_fill(CYAN_INK),
            run_time=1.63,
        )
        self.at("same order")
        self.play(Indicate(year, color=CYAN, scale_factor=1.03), run_time=0.78)
        self.at("do they take up", lead=0.54)
        self.play(FadeIn(question), run_time=0.34)
        self.at("same space", lead=0.08)
        self.play(upper.animate.set_fill(PREDICT_COMPARE_FILL),
                  lower.animate.set_fill(PREDICT_COMPARE_FILL), run_time=1.66, rate_func=linear)
        self.finish()


class S06PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(workbench(), work_area(), *prediction(highlighted=True))
        self.wait(4.5)


class S07Chunking(SpokenScene):
    def construct(self):
        upper, lower, digits, year, question = prediction(highlighted=True)
        tray, shapes, label = capacity_tray()
        slots = VGroup(*[
            plate(2.00, 1.87, (x, TRAY_Y, 0), surface="#172D3C", stroke=0)
            for x in TRAY_XS
        ])
        chunk_box = code_strip(slots[0].get_center(), w=1.79, h=1.57).set_fill(PREDICT_FILL)
        chunk_text = M("1776", 38, IVORY).move_to(chunk_box).set_z_index(1)
        chunk = VGroup(chunk_box, chunk_text)
        digits.set_z_index(1)
        tag = schematic()
        self.add(workbench(), work_area(), upper, lower, digits, year, question)
        self.at("a familiar year", lead=0)
        self.play(FadeOut(question), FadeOut(lower), FadeOut(year), run_time=0.43, rate_func=linear)
        self.play(Transform(upper, tray), FadeIn(slots), FadeIn(tag),
                  *[digit.animate.move_to(slot) for digit, slot in zip(digits, slots)],
                  run_time=1.02)

        self.at("one meaningful unit")
        self.play(*[Transform(digit, glyph) for digit, glyph in zip(digits, chunk_text)],
                  run_time=0.94)
        self.remove(digits)
        self.add(chunk_text)
        self.at("called a chunk")
        self.play(FadeIn(chunk_box), run_time=0.48)

        self.at("when people can neither", lead=0.67)
        self.play(FadeOut(chunk), FadeOut(slots), run_time=0.56)
        self.play(LaggedStart(*[FadeIn(shape, shift=DOWN * 0.33) for shape in shapes],
                              lag_ratio=0.52, run_time=3.22),
                  FadeIn(label, run_time=0.38))
        self.finish()


class S07FromDigitsToWord(NarratedScene):
    def construct(self):
        tray, shapes, label = capacity_tray()
        tag = schematic()
        self.add(workbench(), work_area(), tray, shapes, label, tag)
        self.play(FadeOut(VGroup(tray, shapes), shift=LEFT * 0.96),
                  FadeOut(label), FadeOut(tag), run_time=1.14)
        year = year_tile().shift(LEFT * 1.65)
        bracket = focus(4.59, 2.83, year.get_center())
        self.play(FadeIn(year), FadeIn(bracket), run_time=0.79)
        self.play(VGroup(year, bracket).animate.shift(RIGHT * 3.03), run_time=1.37)
        self.play(Rotate(year, angle=-PI / 5), FadeOut(bracket), run_time=0.64)
        self.play(FadeOut(year, shift=RIGHT * 0.81), run_time=0.62)
        word = word_tile()
        self.play(FadeIn(word, shift=RIGHT * 0.66),
                  FadeIn(focus(4.28, 2.68, WORK_AT)), run_time=1.38)
        self.finish()


class S08Encoding(SpokenScene):
    def construct(self):
        word = word_tile()
        bracket = focus(4.28, 2.68, WORK_AT)
        self.add(workbench(), work_area(), word, bracket)
        mint_word, example, link = encoding_pair()

        self.at("grouping digits changes", lead=0)
        self.play(word.animate.move_to(mint_word),
                  Transform(bracket, focus(4.28, 2.68, mint_word.get_center())), run_time=2.02)
        self.at("encoding is the process")
        self.play(FadeIn(example, shift=LEFT * 0.60), run_time=1.48)
        self.at("turning information into")
        self.play(FadeOut(bracket), run_time=0.32)
        self.play(Create(link), run_time=0.79)
        self.at("lasting trace")
        self.play(Transform(word[0], mint_word[0]), run_time=1.11)

        self.at("attention selects what")
        self.play(word[0].animate.set_stroke(CYAN, width=4.5), run_time=0.93)
        self.at("encoding shapes what")
        shift = UP * (PAIR_BACK[1] - PAIR_AT[1])
        self.play(word[0].animate.set_stroke(MINT, width=3).shift(shift),
                  VGroup(word[1], example, link).animate.shift(shift), run_time=1.52)
        self.at("think about how")
        self.play(FadeIn(word_tile((0, -1.40, 0)), shift=DOWN * 0.33), run_time=1.45)
        self.finish()


class S09OrientingTasks(SpokenScene):
    def construct(self):
        pair = VGroup(*encoding_pair(PAIR_BACK))
        foreground = word_tile((0, -1.40, 0))
        boundary = divider()
        self.add(workbench(), work_area(), pair, foreground)
        self.at("asked people to judge")
        self.play(FadeOut(pair), FadeOut(foreground), run_time=1.05)
        self.play(Create(boundary), run_time=0.88)
        case_plate = task_plate("case")
        case_word = study_word("case")
        case_bracket = focus(2.69, 1.12, case_word.get_center())
        self.play(FadeIn(case_plate), run_time=1.36)

        self.at("some questions directed")
        self.play(FadeIn(case_word, shift=LEFT * 0.58),
                  case_plate.animate.set_fill("#3D5260"), run_time=1.42)
        self.at("capital letters")
        case_prompt = task_prompt("case")
        self.play(FadeIn(case_prompt), FadeIn(case_bracket, shift=LEFT * 0.32), run_time=1.05)
        self.at("others asked whether")
        self.play(FadeOut(VGroup(case_plate, case_word, case_prompt)),
                  FadeOut(case_bracket), run_time=0.54)
        sent_plate = task_plate("sentence")
        sent_prompt = task_prompt("sentence")
        sentence = sentence_prompt()
        sent_word = study_word("sentence")
        self.play(FadeIn(sent_plate), FadeIn(sent_prompt), FadeIn(sentence), run_time=0.86)
        self.at("fit a sentence")
        sent_bracket = focus(2.13, 1.00, sent_word.get_center())
        self.play(FadeIn(sent_word, shift=DOWN * 0.30), FadeIn(sent_bracket), run_time=1.10)
        self.at("think about meaning")
        self.play(sent_plate.animate.set_fill("#3D5260"), run_time=1.23)
        self.finish()


class S09ToTest(NarratedScene):
    def construct(self):
        sent = task_plate("sentence").set_fill("#3D5260")
        case = task_plate("case")
        sw, cw = study_word("sentence"), study_word("case")
        sw_focus = focus(2.13, 1.00, sw.get_center())
        prompts = VGroup(task_prompt("sentence"), sentence_prompt())
        case_prompts = VGroup(task_prompt("case"), cw)
        self.add(workbench(), work_area(), divider(), sent, prompts, sw, sw_focus)
        self.play(FadeIn(case, shift=LEFT * 0.44), FadeIn(case_prompts, shift=LEFT * 0.44),
                  FadeOut(sw_focus), run_time=1.37)
        self.play(FadeOut(VGroup(prompts, sw)), run_time=0.36)
        self.play(sent.animate.stretch(0.08, dim=0), run_time=0.71)
        self.play(Transform(sent, task_plate("sentence")), FadeOut(case_prompts), run_time=0.67)
        self.play(case.animate.stretch(0.08, dim=0), run_time=0.49)
        self.play(Transform(case, task_plate("case")), run_time=0.98)
        self.play(FadeIn(test_pair_focus()), run_time=1.04)
        self.finish()


class S10Recognition(SpokenScene):
    def construct(self):
        sb, sh, ss = result_card("sentence")
        cb, ch, cs = result_card("case")
        framing = test_pair_focus()
        scope = yes_items()
        self.add(workbench(), work_area(), divider(), sb, cb, framing)

        self.at("on a surprise test", lead=0)
        self.play(FadeIn(sh), FadeIn(ch), run_time=1.36)
        self.at("got a yes answer")
        self.play(FadeIn(scope), sb.animate.set_fill("#536579"),
                  cb.animate.set_fill("#536579"), run_time=1.55)
        self.at("81", lead=0.24)
        self.play(sb.animate.set_fill(CYAN_INK), FadeIn(ss), run_time=1.10)
        self.at("15 for case")
        self.play(cb.animate.set_fill(CYAN_INK), FadeIn(cs), run_time=1.10)

        self.at("divide sentence recognition")
        labels, numbers, divide, equals = formula()
        self.play(FadeOut(framing), FadeIn(labels[0]), FadeIn(divide), run_time=0.92)
        self.at("by case recognition")
        self.play(FadeIn(labels[1]), run_time=0.70)
        self.at("81 divided by", lead=0.76)
        self.play(swap(labels[0], numbers[0], run_time=0.55),
                  Indicate(ss, color=CYAN, scale_factor=1.025), run_time=0.55)
        self.at("15 is 5", lead=1.08)
        self.play(swap(labels[1], numbers[1], run_time=0.32),
                  Indicate(cs, color=CYAN, scale_factor=1.025), run_time=0.32)
        self.at("5 .4", lead=1.58)
        self.play(FadeIn(equals), run_time=0.28, rate_func=linear)
        self.finish()


class S10ReadRatio(NarratedScene):
    def construct(self):
        sb, sh, ss = result_card("sentence")
        cb, ch, cs = result_card("case")
        for card in (sb, cb):
            card.set_fill(CYAN_INK)
        _, numbers, divide, equals = formula()
        boundary = divider()
        self.add(workbench(), work_area(), boundary, sb, sh, ss, cb, ch, cs,
                 *numbers, divide, equals, yes_items())
        self.play(FadeOut(boundary), run_time=0.55)
        left = result_card("sentence", aligned=True)
        right = result_card("case", aligned=True)
        left[0].set_fill(CYAN_INK)
        right[0].set_fill(CYAN_INK)
        self.play(*(Transform(a, b) for a, b in zip((sb, sh, ss, cb, ch, cs), left + right)),
                  run_time=2.37)
        band = ratio_focus(w=10.94, y=2.24)
        self.play(FadeIn(band), run_time=0.60)
        self.play(Transform(band, ratio_focus()),
                  VGroup(*numbers, divide, equals).animate.shift(UP * 0.26), run_time=1.96)
        self.finish()


class S11Scope(SpokenScene):
    def construct(self):
        sb, sh, ss = result_card("sentence", aligned=True)
        cb, ch, cs = result_card("case", aligned=True)
        for card in (sb, cb):
            card.set_fill(CYAN_INK)
        _, numbers, divide, equals = formula(y=2.50)
        scope = yes_items()
        band = ratio_focus()
        self.add(workbench(), work_area(), sb, sh, ss, cb, ch, cs,
                 *numbers, divide, equals, band, scope)
        self.at("sentence recognition was")
        self.play(band.animate.set_stroke(width=7.5),
                  sb.animate.set_fill("#3B687E"), cb.animate.set_fill("#3B687E"),
                  run_time=1.34)
        self.at("times the case rate")
        self.play(Indicate(equals, color=CYAN, scale_factor=1.035), run_time=1.29)

        self.at("sentence judgments also")
        self.play(FadeOut(VGroup(cb, ch, cs, ss, band, *numbers, divide, equals, scope)),
                  run_time=0.75)
        self.at("took slightly longer")
        clock, hand = timing_clock()
        test = task_plate("case", 3.23, 4.20)
        self.play(FadeIn(test), FadeIn(clock, shift=LEFT * 0.36),
                  VGroup(sb, sh).animate.shift(RIGHT * 0.92), run_time=1.16)
        self.at("leaving room for")
        self.play(Rotate(hand, angle=-TAU * 0.31, about_point=hand.get_start()), run_time=1.82)

        self.at("what helps")
        self.play(FadeOut(clock), FadeOut(VGroup(sb, sh)), run_time=0.97)
        blank = plate(7.82, 4.44, (0, -0.10, 0), IVORY, NEUTRAL_INK, radius=0.32)
        self.play(Transform(test, blank), run_time=1.19)
        self.at("what the test asks")
        head = T("Test demands", 44, IVORY).move_to((0, 0.92, 0))
        mark = T("?", 112, CYAN).move_to((0, -0.66, 0))
        self.play(FadeIn(head), GrowFromCenter(mark), run_time=1.52)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        panel = display()
        cells, letters = grid()
        page, details = study_page()
        tag = schematic()
        self.add(workbench(), panel, cells, letters, tag)
        self.at("try linking a new word", lead=0)
        self.play(FadeOut(letters), FadeOut(cells), run_time=0.40)
        self.play(Transform(panel, page), FadeIn(details), FadeOut(tag), run_time=0.71)

        mint_word, example, link = encoding_pair((0, -1.97, 0), spacing=2.92)
        word = word_tile(mint_word.get_center())
        bracket = focus(4.26, 2.70, word.get_center())
        self.play(FadeIn(word, shift=DOWN * 0.14), FadeIn(bracket), run_time=0.64)
        self.at("an example")
        self.play(FadeIn(example), FadeOut(bracket), run_time=0.65)

        self.at("that adds meaning")
        self.play(Transform(word[0], mint_word[0]), Create(link), run_time=1.35)

        self.at("like the fading grid")
        self.play(details.animate.set_opacity(0.16),
                  panel.animate.set_fill("#473A2C"), run_time=2.50)

        self.at("what stays with you")
        final_pair = VGroup(*encoding_pair()).scale(1.27)
        target_word, target_example, target_link = final_pair
        self.play(FadeOut(panel), FadeOut(details), run_time=0.57)
        self.play(Transform(word, target_word), Transform(example, target_example),
                  Transform(link, target_link), run_time=1.55)
        self.finish()


class S13End(EndCard):
    LINE = "Attention selects details that encoding can make last."
