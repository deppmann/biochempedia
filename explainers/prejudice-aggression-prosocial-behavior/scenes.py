"""Field day and the Bristol point-allocation task, in one illustrated world.

Color map: BLUE and RED are wristbands and schematic study tags. GOLD is
points. TEXT and neutral slate shades are people, surfaces, outlines and type.
"""

from bp_parts import *
from bp_style import EndCard
from layout_check import Checker


CLOTH = "#515B70"
CLOTH_DARK = "#343D50"
SKIN = "#A1A9B8"
HAIR = "#293244"
PAPER = "#343E50"
BOARD = "#525E73"
INK = "#151C29"

QUESTION = "Can we tell why?"
LEFT_TAG = -2.0
RIGHT_TAG = 2.0
CARD_Y = 0.97
TRACK_Y = -0.73
BLUE_SHOULDER = (-3.15, -0.22)


def p(x, y):
    return np.array([x, y, 0.0])


def line(a, b, color=TEXT, width=3):
    return Line(p(*a), p(*b), stroke_color=color, stroke_width=width).set_cap_style(CapStyleType.ROUND)


def panel(w, h, x, y, fill, edge=GREY, radius=0.17, stroke=2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, fill_color=fill, fill_opacity=1,
        stroke_color=edge, stroke_width=stroke,
    ).move_to(p(x, y))


def filled_path(start, segments, color, edge=GREY, stroke=2):
    shape = VMobject(fill_color=color, fill_opacity=1, stroke_color=edge, stroke_width=stroke)
    shape.start_new_path(p(*start))
    for first, second, end in segments:
        shape.add_cubic_bezier_curve_to(p(*first), p(*second), p(*end))
    return shape.close_path()


def band(color, x=0, y=0, height=0.68, loose=False):
    strap = panel(height * 1.42, height * 0.60, 0, 0, color, edge=color, radius=height * 0.14)
    seam = line((-height * 0.48, 0), (height * 0.43, 0), INK, 1.8)
    clasp = panel(height * 0.22, height * 0.27, height * 0.26, 0, INK, edge=color,
                  radius=height * 0.05, stroke=1.5)
    mark = VGroup(strap, seam, clasp)
    if loose:
        tail = filled_path((0.10, -0.04), [
            ((0.38, -0.04), (0.38, -0.64), (0.72, -0.49)),
            ((0.64, -0.80), (0.35, -0.75), (0.07, -0.24)),
            ((0.06, -0.17), (0.08, -0.07), (0.10, -0.04)),
        ], color, color)
        mark.add_to_back(tail)
    return mark.move_to(p(x, y))


def wrist(x, y, color=None, *, reverse=False, angle=0, size=1, skin=SKIN):
    palm = filled_path((-2.20, -0.38), [
        ((-1.50, -0.36), (-0.88, -0.36), (-0.52, -0.42)),
        ((-0.18, -0.54), (0.48, -0.51), (0.84, -0.40)),
        ((1.10, -0.35), (1.19, -0.17), (0.96, -0.13)),
        ((1.37, -0.10), (1.42, 0.11), (1.12, 0.15)),
        ((1.37, 0.24), (1.25, 0.46), (0.91, 0.40)),
        ((0.59, 0.39), (0.40, 0.40), (0.22, 0.39)),
        ((0.03, 0.46), (-0.20, 0.72), (-0.40, 0.59)),
        ((-0.52, 0.50), (-0.50, 0.39), (-0.36, 0.27)),
        ((-0.87, 0.32), (-1.55, 0.40), (-2.20, 0.37)),
        ((-2.30, 0.16), (-2.30, -0.16), (-2.20, -0.38)),
    ], skin, TEXT)
    sleeve = panel(1.47, 0.91, -1.59, -0.006, CLOTH, radius=0.12)
    fingers = VGroup(
        line((0.59, 0.15), (1.11, 0.15), HAIR, 1.9),
        line((0.54, -0.13), (0.94, -0.13), HAIR, 1.9),
        line((-0.35, 0.25), (0.04, 0.15), HAIR, 1.9),
    )
    arm = VGroup(palm, sleeve, fingers)
    if color:
        cuff = band(color, height=0.92).rotate(PI / 2).move_to(p(-0.68, -0.015))
        arm.add(cuff)
    if reverse:
        arm.flip(UP, about_point=ORIGIN)
    return arm.scale(size, about_point=ORIGIN).rotate(angle, about_point=ORIGIN).shift(p(x, y))


def eyebrows(x, y, annoyed=False):
    if annoyed:
        return VGroup(line((x - 0.44, y + 0.10), (x - 0.16, y), INK, 4),
                      line((x + 0.16, y), (x + 0.44, y + 0.10), INK, 4))
    return VGroup(line((x - 0.43, y + 0.02), (x - 0.18, y + 0.04), INK, 3),
                  line((x + 0.18, y + 0.04), (x + 0.43, y + 0.02), INK, 3))


def face(x, y, look=0, annoyed=False, skin=SKIN):
    head = Ellipse(width=1.57, height=1.73, color=TEXT, stroke_width=2,
                   fill_color=skin, fill_opacity=1).move_to(p(x, y))
    hair = filled_path((x - 0.71, y + 0.15), [
        ((x - 0.89, y + 0.60), (x - 0.46, y + 0.96), (x, y + 0.91)),
        ((x + 0.46, y + 0.93), (x + 0.82, y + 0.64), (x + 0.74, y + 0.25)),
        ((x + 0.54, y + 0.38), (x + 0.35, y + 0.49), (x + 0.16, y + 0.59)),
        ((x - 0.08, y + 0.43), (x - 0.46, y + 0.60), (x - 0.71, y + 0.15)),
    ], HAIR, HAIR)
    eyes = VGroup(*[
        Dot(p(x + offset + look * 0.055, y + 0.025), radius=0.067, color=INK)
        for offset in (-0.30, 0.30)
    ])
    mouth = line((x - 0.15, y - 0.39), (x + 0.15, y - 0.39), INK, 3)
    brow = eyebrows(x, y + 0.24, annoyed)
    portrait = VGroup(head, hair, eyes, mouth, brow)
    portrait.brow, portrait.eyes = brow, eyes
    return portrait


def student(x, y, look=0, annoyed=False):
    skin = SKIN if x < 0 else "#B5BAC5"
    torso = filled_path((x - 1.17, y - 2.13), [
        ((x - 1.16, y - 1.30), (x - 0.92, y - 0.94), (x - 0.38, y - 0.74)),
        ((x - 0.22, y - 0.93), (x + 0.22, y - 0.93), (x + 0.38, y - 0.74)),
        ((x + 0.93, y - 0.94), (x + 1.15, y - 1.29), (x + 1.17, y - 2.13)),
        ((x + 0.56, y - 2.25), (x - 0.56, y - 2.25), (x - 1.17, y - 2.13)),
    ], CLOTH, GREY)
    portrait = face(x, y, look, annoyed, skin)
    figure = VGroup(torso, portrait)
    figure.face = portrait
    return figure


def field():
    ground = Polygon(
        p(-6.58, -3.58), p(6.58, -3.58), p(6.58, 0.17), p(-6.58, 1.02),
        fill_color="#252E3E", fill_opacity=1, stroke_width=0,
    )
    chalk = Polygon(p(-1.68, -3.53), p(-1.37, -3.53), p(1.15, 0.74), p(1.03, 0.76),
                    stroke_width=0, fill_color="#B7BDCA", fill_opacity=1)
    bleachers = VGroup(
        panel(4.1, 0.23, -4.25, 2.87, CLOTH_DARK, stroke=1, radius=0.05),
        panel(4.65, 0.27, -4.03, 2.38, CLOTH_DARK, stroke=1, radius=0.05),
        panel(5.03, 0.29, -3.86, 1.84, CLOTH_DARK, stroke=1, radius=0.05),
        line((-5.75, 1.70), (-6.15, 1.09), CLOTH, 4),
        line((-2.25, 1.70), (-1.94, 1.09), CLOTH, 4),
    )
    return VGroup(ground, chalk, bleachers)


def bench():
    return VGroup(
        panel(0.57, 1.39, -3.60, -2.78, CLOTH_DARK),
        panel(0.57, 1.39, 3.60, -2.78, CLOTH_DARK),
        panel(10.50, 1.15, 0, -1.97, CLOTH, edge=GREY, radius=0.25),
        line((-4.97, -2.23), (4.97, -2.23), PAPER, 3),
    )


def draw_box():
    front = Polygon(p(-1.45, -1.08), p(1.45, -1.08), p(1.26, -2.10), p(-1.26, -2.10),
                    fill_color=CLOTH_DARK, fill_opacity=1, stroke_color=GREY, stroke_width=2)
    rim = panel(3.10, 0.68, 0, -1.03, BOARD, edge=TEXT, radius=0.22)
    inside = panel(2.74, 0.40, 0, -1.01, INK, edge=INK, radius=0.16)
    return VGroup(front, rim, inside)


def opening_wrists(wearing=False):
    left = wrist(-3.62, -0.19, BLUE if wearing else None, angle=-0.70, size=1.12)
    right = wrist(3.57, -0.17, RED if wearing else None, reverse=True, angle=0.68,
                  size=1.12, skin="#B5BAC5")
    return left, right


def bench_people(wearing=False):
    blue = student(-3.68, 0.58, 1)
    red = student(3.68, 0.58, -1)
    left = wrist(-2.83, -0.68, BLUE if wearing else None, angle=-0.39, size=0.71)
    right = wrist(2.95, -0.66, RED if wearing else None, reverse=True, angle=0.37,
                  size=0.71, skin="#B5BAC5")
    return blue, red, left, right


def sideline_people(annoyed=False):
    blue = student(-3.68, 1.23, 1, annoyed).set_z_index(1)
    red = student(3.68, 1.23, -1)
    left = wrist(0, 0, BLUE, size=0.78).shift(RIGHT * 1.61)
    left.rotate(-0.34, about_point=ORIGIN).shift(p(*BLUE_SHOULDER))
    right = wrist(2.91, -0.62, RED, reverse=True, angle=0.29, size=0.63, skin="#B5BAC5")
    return blue, red, left, right


def clipboard():
    board = panel(8.18, 5.80, 0, -0.10, BOARD, edge=TEXT, radius=0.30)
    lip = panel(2.20, 0.50, 0, 2.43, GREY, edge=TEXT, radius=0.13)
    grip = line((-0.73, 2.43), (0.73, 2.43), HAIR, 3)
    return VGroup(board, lip, grip)


def bench_clipboard():
    board = VGroup(clipboard(), slip(), token(-1.12, 0.13), token(0, 0.13), token(1.12, 0.13))
    return board.scale(0.43).rotate(-0.10).move_to(p(0.45, -1.68))


def slip():
    return panel(7.33, 4.83, 0, -0.17, PAPER, edge=GREY, radius=0.19)


def sign_up():
    rows = VGroup()
    for y in (1.03, 0.29, -0.45, -1.19):
        rule = line((-1.68, y - 0.20), (2.55, y - 0.20), GREY, 3)
        rows.add(VGroup(rule))
    rows[2].add(band(RED, -2.71, -0.45, height=0.50))
    return VGroup(slip(), rows)


def pencil():
    shaft = panel(1.55, 0.17, 0, 0, SKIN, edge=TEXT, radius=0.06, stroke=1.4)
    nib = Polygon(p(0.73, -0.085), p(0.99, 0), p(0.73, 0.085),
                  fill_color=TEXT, fill_opacity=1, stroke_width=0)
    return VGroup(shaft, nib).move_to(p(1.47, -1.76))


def token(x=0, y=0, radius=0.32):
    outer = Circle(radius=radius, stroke_color=GOLD, stroke_width=3,
                   fill_color=GOLD, fill_opacity=1)
    inner = Circle(radius=radius * 0.70, stroke_color=INK, stroke_width=2)
    return VGroup(outer, inner).move_to(p(x, y))


def point_track():
    return panel(5.05, 0.31, 0, TRACK_Y, INK, edge=GREY, radius=0.15)


def recipient(color, x):
    back = panel(2.36, 1.84, x, CARD_Y, CLOTH, edge=TEXT, radius=0.20)
    inset = panel(1.98, 1.46, x, CARD_Y, "#7A8499", edge=GREY, radius=0.14, stroke=1.5)
    return VGroup(back, inset, band(color, x, CARD_Y, height=0.84))


def allocation(right_color=RED, marker_x=0):
    return (
        clipboard(), slip(), point_track(), recipient(BLUE, LEFT_TAG),
        recipient(right_color, RIGHT_TAG), token(marker_x, TRACK_Y),
    )


def schematic():
    return scope_tag("Schematic", size=28, color=TEXT)


def heading(text):
    return fit_text(text, max_w=10.3, size=35, min_size=28, color=TEXT).move_to(p(0, 3.27))


def dot_card():
    card = panel(2.88, 2.29, 0, 0.90, CLOTH, edge=TEXT)
    coords = [(-0.84, 1.52), (-0.20, 1.57), (0.41, 1.51), (0.90, 1.24), (-0.51, 1.04),
              (0.15, 1.03), (0.55, 0.80), (-0.98, 0.66), (-0.27, 0.43), (0.31, 0.34),
              (0.88, 0.41), (-0.64, 0.21)]
    return VGroup(card, *[Dot(p(x, y), radius=0.06, color=TEXT) for x, y in coords])


def thought_bubble():
    cloud = filled_path((-1.86, 0.51), [
        ((-2.15, 1.00), (-1.83, 1.69), (-1.24, 1.73)),
        ((-1.32, 2.37), (-0.36, 2.71), (0.06, 2.29)),
        ((0.46, 2.71), (1.39, 2.52), (1.50, 1.93)),
        ((2.13, 1.79), (2.20, 0.92), (1.69, 0.58)),
        ((1.47, 0.12), (0.77, -0.01), (0.25, 0.24)),
        ((-0.33, -0.11), (-1.28, 0.02), (-1.36, 0.42)),
        ((-1.54, 0.34), (-1.71, 0.39), (-1.86, 0.51)),
    ], PAPER, TEXT, 2.7)
    trail = VGroup(
        Circle(radius=0.13, color=TEXT, stroke_width=2, fill_color=PAPER, fill_opacity=1).move_to(p(-2.03, 0.52)),
        Circle(radius=0.07, color=TEXT, stroke_width=2, fill_color=PAPER, fill_opacity=1).move_to(p(-2.30, 0.67)),
    )
    return VGroup(cloud, trail)


def sound_wave():
    points = [(-0.62, 1.15), (-0.44, 1.15), (-0.30, 1.39), (-0.13, 0.94), (0.03, 1.51),
              (0.22, 0.91), (0.37, 1.35), (0.49, 1.15), (0.62, 1.15)]
    return VMobject(stroke_color=TEXT, stroke_width=4).set_points_as_corners([p(x, y) for x, y in points])


def chooser(color=BLUE):
    return wrist(-4.18, -1.73, color, angle=0.42, size=0.91)


def study_choice_hand():
    return chooser(None).shift(p(0.74, 0.26))


def group_term(text):
    return caption(text, size=34, y=-2.55).set_x(1.65)


def bonus_pocket():
    pocket = panel(3.10, 0.74, 1.70, -2.06, INK, edge=TEXT, radius=0.16)
    label = T("Your bonus", 30, TEXT).move_to(p(5.22, -2.06))
    return pocket, label


def prediction_question():
    return question_card(QUESTION, y=3.27, color=TEXT, size=43).set_x(0)


def study_stack(x, y):
    return VGroup(*[
        panel(2.46, 1.65, x + dx, y + dy, PAPER, edge=GREY, radius=0.11)
        for dx, dy in ((-0.19, -0.18), (-0.09, -0.09), (0, 0))
    ])


def review_studies():
    return study_stack(-2.03, 0.35), study_stack(2.02, 0.35)


def review_bias_gauge():
    track = panel(5.40, 0.68, 0, 0.26, INK, edge=TEXT, radius=0.18)
    low = T("Lower bias", 28).move_to(p(-2.27, 1.00))
    high = T("Higher bias", 28).move_to(p(2.27, 1.00))
    # Positions are illustrative. The gauge has no numerical scale or study estimates.
    overall = line((0, 0.00), (0, 0.52), TEXT, 7).set_z_index(1)
    band = panel(2.60, 0.34, 0, 0.26, "#7A8499", edge="#7A8499", radius=0.13)
    context = T("Varies by context", 30).move_to(p(0, -0.66))
    return VGroup(track, low, high), overall, VGroup(band, context)


class S00Hook(SpokenScene):
    def construct(self):
        scenery, seat, box = field(), bench(), draw_box()
        left, right = opening_wrists()
        left.set_z_index(2)
        right.set_z_index(2)
        blue = band(BLUE, -0.69, -1.06, height=0.79, loose=True)
        red = band(RED, 0.73, -1.06, height=0.79, loose=True)
        blue.set_z_index(3)
        red.set_z_index(3)
        self.add(scenery, seat, box)
        self.at("could a wristband")
        self.play(FadeIn(left, shift=DL * 0.30), FadeIn(right, shift=DR * 0.30), run_time=1.05)
        self.at("who you favor")
        self.play(FadeIn(blue, shift=UP * 0.24), FadeIn(red, shift=UP * 0.24), run_time=1.13)
        self.at("students draw red or blue")
        self.play(blue.animate.shift(p(-1.44, 1.02)).rotate(-0.63),
                  red.animate.shift(p(1.43, 0.98)).rotate(0.63),
                  left.animate.shift(UP * 0.57), right.animate.shift(UP * 0.57), run_time=2.12)
        blue_student, red_student, left_bare, right_bare = bench_people()
        _, _, left_banded, right_banded = bench_people(wearing=True)
        self.at("a moment ago")
        self.play(FadeIn(blue_student), FadeIn(red_student),
                  Transform(left, left_bare.set_z_index(2)),
                  Transform(right, right_bare.set_z_index(2)),
                  blue.animate.shift(p(0.26, -0.57)), red.animate.shift(p(-0.30, -0.55)),
                  run_time=2.02)
        self.at("now those colors")
        self.play(Transform(blue, left_banded[-1].copy().set_z_index(3)),
                  Transform(red, right_banded[-1].copy().set_z_index(3)), run_time=2.0)
        board = bench_clipboard()
        self.at("to see what a team label changes")
        self.play(FadeOut(box, shift=LEFT * 0.48), FadeIn(board, shift=LEFT * 0.50), run_time=2.62)
        self.finish()


class S01Title(TitleCard):
    TITLE = "How Team Labels Shape Choices"
    LESSON = "Prejudice, Stereotypes, Aggression and Prosocial Behavior"

    def construct(self):
        seat = bench()
        blue, red, left, right = bench_people(wearing=True)
        ground, chalk, _ = field()
        board = bench_clipboard()
        title = fit_text(self.TITLE, max_w=11.7, size=52, min_size=40, font=TITLE_FONT).move_to(p(0, 2.69))
        lesson = fit_text(self.LESSON, max_w=11.7, size=28, min_size=28).move_to(p(0, 1.86))
        self.add(ground, chalk, seat, blue, red, left, right, board, title, lesson)
        self.play(board.animate.shift(UP * 0.27).rotate(0.10),
                  left.animate.rotate(0.14), right.animate.rotate(-0.14), run_time=1.05)
        self.wait(0.95)


class S02GroupLine(SpokenScene):
    def construct(self):
        blue, red, left, right = sideline_people()
        shoulder = p(*BLUE_SHOULDER)
        left.rotate(-0.44, about_point=shoulder)
        self.add(field(), blue, red)
        self.at("a blue band")
        self.play(FadeIn(left), run_time=1.30)
        self.at("a group you belong to")
        self.play(Rotate(left, angle=0.44, about_point=shoulder), run_time=1.20)
        ingroup = T("In-group", 34).move_to(p(-3.67, -1.72))
        outgroup = T("Out-group", 34).move_to(p(3.67, -1.72))
        self.at("psychologists call it")
        self.play(FadeIn(ingroup), run_time=0.74)
        self.at("to you the red team")
        self.play(FadeIn(right, shift=LEFT * 0.42), run_time=1.27)
        self.at("an out group")
        self.play(FadeIn(outgroup), run_time=0.73)
        self.at("automatically backing")
        self.play(FadeOut(ingroup), FadeOut(outgroup),
                  Rotate(left, angle=0.26, about_point=shoulder), run_time=1.18)
        self.at("a disputed call")
        self.play(Rotate(left, angle=0.28, about_point=shoulder), run_time=1.10)
        self.at("example of in group bias")
        self.play(FadeIn(caption("In-group bias", size=34, y=-2.76).set_x(-3.88)), run_time=0.66)
        self.finish()


class S03BeliefAndFeeling(SpokenScene):
    def construct(self):
        blue, red, left, right = sideline_people()
        left.rotate(0.54, about_point=p(*BLUE_SHOULDER))
        bias = caption("In-group bias", size=34, y=-2.76).set_x(-3.88)
        thought = thought_bubble().scale(0.75)
        emblem = band(RED, 0.15, 0.69, height=0.79)
        wave = sound_wave()
        self.add(field(), blue, red, left, right, bias)
        self.at("that team line")
        self.play(FadeOut(bias), Rotate(left, angle=-0.54, about_point=p(*BLUE_SHOULDER)), run_time=0.85)
        self.at("what someone believes")
        self.play(FadeIn(thought, scale=0.82), run_time=1.53)
        self.at("if a student assumes")
        self.play(thought.animate.scale(1 / 0.75),
                  FadeIn(emblem, shift=LEFT * 0.72), run_time=1.61)
        self.at("in red is loud")
        self.play(Create(wave), run_time=1.02)
        stereotype = group_term("Stereotype")
        self.at("a stereotype")
        self.play(FadeIn(stereotype), run_time=0.70)
        self.at("a belief stretched")
        self.play(wave.animate.stretch(2.30, 0).shift(UP * 0.31),
                  emblem.animate.scale(1.35).shift(DOWN * 0.13), run_time=2.27)
        self.at("feeling annoyed")
        self.play(FadeOut(VGroup(thought, wave, emblem, stereotype), scale=0.83),
                  Transform(blue.face.brow, eyebrows(-3.68, 1.47, True)), run_time=1.04)
        self.at("wearing red")
        self.play(right.animate.shift(p(-0.28, 0.16)).rotate(-0.14), run_time=0.58)
        self.at("prejudice")
        self.play(FadeIn(group_term("Prejudice")), run_time=0.62)
        self.finish()


def signup_wrist():
    return wrist(-1.92, -0.94, BLUE, angle=0.14, size=0.61)


class S04Action(SpokenScene):
    def construct(self):
        blue, red, left, right = sideline_people(annoyed=True)
        right.shift(p(-0.28, 0.16)).rotate(-0.14)
        prejudice = group_term("Prejudice")
        board, sheet, pen = clipboard(), sign_up(), pencil()
        signup = heading("Field-day sign-up")
        observer = face(-5.24, 1.05, 1, True)
        arm = signup_wrist()
        red_hand = wrist(4.57, -1.69, RED, reverse=True, angle=-0.15, size=0.82, skin="#B5BAC5")
        self.add(field(), blue, red, left, right, prejudice)
        self.at("what the student actually does")
        self.play(FadeOut(prejudice), run_time=0.33)
        self.play(FadeOut(VGroup(blue, red, left, right)),
                  FadeIn(VGroup(board, sheet, pen), shift=UP * 0.43), run_time=1.32)
        self.at("a separate question")
        self.play(FadeIn(signup), FadeIn(observer), run_time=0.88)
        self.at("keeping someone out")
        self.play(FadeIn(red_hand, shift=LEFT * 0.32), FadeIn(arm, shift=UP * 0.16), run_time=1.10)
        self.at("just because of their group")
        self.play(arm.animate.shift(p(0.06, 0.46)).rotate(-0.04), run_time=1.51)
        discrimination = heading("Discrimination")
        self.at("discrimination")
        self.play(swap(signup, discrimination, run_time=1.05))
        self.at("a student can feel annoyed")
        self.play(swap(discrimination, signup, run_time=1.24),
                  arm.animate.shift(p(-0.05, -0.66)), run_time=1.58)
        self.at("and still follow the same rules")
        self.play(pen.animate.shift(p(1.54, 0.07)).rotate(-0.16),
                  red_hand.animate.shift(LEFT * 0.57), arm.animate.shift(DOWN * 0.13), run_time=2.30)
        self.finish()


class S05TestTheLabel(SpokenScene):
    def construct(self):
        board, points, track, _, red, marker = allocation()
        marker.set_z_index(2)
        sheet, pen = sign_up(), pencil().shift(p(1.54, 0.07)).rotate(-0.16)
        signup = heading("Field-day sign-up")
        landscape = field()
        observer = face(-5.24, 1.05, 1, True)
        old_left = signup_wrist().shift(p(0.01, -0.33)).rotate(-0.04)
        old_right = wrist(4.00, -1.69, RED, reverse=True, angle=-0.15, size=0.82, skin="#B5BAC5")
        self.add(landscape, board, points, sheet, pen, signup, observer, old_left, old_right)
        self.at("a group label can tilt choices")
        self.play(FadeOut(VGroup(pen, observer, old_left, old_right)), FadeOut(signup), run_time=1.20)
        self.at("test behavior separately")
        self.play(FadeOut(sheet, shift=RIGHT * 1.16), FadeIn(marker, shift=UP * 0.20), run_time=1.43)
        self.at("to test the label itself")
        seat = VGroup(
            panel(1.28, 1.35, -5.21, -0.66, CLOTH, edge=GREY, radius=0.24),
            panel(0.94, 0.51, -5.21, -1.42, CLOTH_DARK, edge=GREY),
        )
        self.play(FadeOut(landscape), FadeIn(seat, shift=RIGHT * 0.42), run_time=1.62)
        dots = dot_card()
        study = heading("Bristol schoolboys")
        self.at("bristol gave")
        self.play(FadeIn(study), run_time=0.40)
        self.at("teenage boys tags")
        self.play(FadeIn(dots, shift=UP * 0.40), run_time=0.92)
        self.at("from a dot estimation task")
        tag = recipient(BLUE, 0)
        self.play(dots.animate.stretch(0.03, 0), run_time=0.64, rate_func=smooth)
        self.play(ReplacementTransform(dots, tag), FadeIn(schematic()), run_time=0.97)
        self.at("the boys chose")
        hand = chooser(None)
        self.play(FadeOut(study), FadeOut(seat), tag.animate.shift(LEFT * 2),
                  FadeIn(red, shift=LEFT * 0.54), FadeIn(track), FadeIn(hand, shift=RIGHT * 0.35),
                  run_time=1.37)
        spare = token(0.43, TRACK_Y, radius=0.26).set_z_index(2)
        self.at("splitting points between classmates")
        self.play(FadeIn(spare), run_time=0.26)
        self.play(marker.animate.move_to(p(LEFT_TAG, -0.48)),
                  spare.animate.move_to(p(RIGHT_TAG, -0.48)),
                  Transform(hand, study_choice_hand()), run_time=1.30)
        self.play(FadeIn(heading("Choice measured")), run_time=0.50)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        board, points, track, blue, red, marker = allocation()
        left_point = token(LEFT_TAG, -0.48)
        right_point = token(RIGHT_TAG, -0.48, radius=0.26)
        pocket, pocket_label = bonus_pocket()
        arm = chooser()
        bonus = token(2.68, -0.94, radius=0.25)
        extra = token(-1.35, -0.20, radius=0.26)
        prior_hand = study_choice_hand()
        self.add(board, points, track, blue, red, left_point, right_point, schematic(), prior_hand)
        self.at("imagine changing the rules")
        self.play(FadeOut(VGroup(left_point, right_point), shift=DOWN * 0.29),
                  FadeOut(prior_hand, shift=LEFT * 0.73), FadeIn(marker), run_time=1.26)
        self.at("you earn a bonus")
        self.play(FadeIn(pocket, shift=UP * 0.31), run_time=0.84)
        self.play(FadeIn(pocket_label), run_time=0.53)
        self.at("give points to someone in blue")
        self.play(marker.animate.move_to(p(LEFT_TAG, -0.48)), run_time=1.22)
        self.play(FadeIn(bonus, shift=DOWN * 0.20), run_time=0.42)
        self.play(bonus.animate.move_to(p(2.68, -2.06)), run_time=0.77)
        self.at("you happen to wear blue")
        self.play(FadeIn(arm, shift=RIGHT * 0.48), run_time=1.64)
        self.at("you give more points")
        extra.move_to(p(-0.17, TRACK_Y))
        self.play(FadeIn(extra), arm.animate.shift(p(0.65, 0.30)), run_time=0.82)
        self.play(extra.animate.move_to(p(-1.35, -0.20)), run_time=1.62)
        self.at("can we tell why")
        self.play(FadeIn(prediction_question(), shift=DOWN * 0.16),
                  arm.animate.shift(p(-0.44, -0.19)), run_time=1.94, rate_func=linear)
        self.finish()


def prediction_picture():
    board, points, track, blue, red, marker = allocation(RED, LEFT_TAG)
    marker.set_y(-0.48)
    pocket, label = bonus_pocket()
    bonus = token(2.68, -2.06, radius=0.25)
    extra = token(-1.35, -0.20, radius=0.26)
    arm = chooser().shift(p(0.21, 0.11))
    return board, points, track, blue, red, marker, schematic(), pocket, label, arm, bonus, extra


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = ManimColor(BG)
        self.camera.init_background()
        self.add(*prediction_picture(), prediction_question())
        layout = Checker(self)
        layout.sample()
        self.wait(4.5)
        layout.sample()
        layout.flush()


class S08ComparePairings(SpokenScene):
    def construct(self):
        picture = prediction_picture()
        _, _, _, blue, red, marker, _, pocket, bonus_label, arm, bonus, extra = picture
        question = prediction_question()
        self.add(*picture, question)
        self.at("you might just want")
        self.play(FadeOut(question), pocket.animate.shift(p(-0.85, 0.25)).rotate(0.18),
                  bonus.animate.shift(p(-1.45, 0.31)), run_time=0.67, rate_func=linear)
        self.play(bonus.animate.shift(p(-1.25, -0.23)), run_time=0.88)
        self.at("in the study")
        self.play(FadeOut(bonus_label), FadeOut(bonus), pocket.animate.rotate(-0.18).shift(p(0.85, -0.25)),
                  marker.animate.move_to(p(-0.43, TRACK_Y)),
                  extra.animate.move_to(p(0.43, TRACK_Y)), run_time=1.17)
        no_bonus = T("None kept", 30, TEXT).move_to(p(5.32, -2.06))
        self.at("kept none of the points")
        self.play(FadeIn(no_bonus), marker.animate.move_to(p(LEFT_TAG, -0.48)),
                  extra.animate.move_to(p(RIGHT_TAG, -0.48)), run_time=1.48)
        same = heading("Same group")
        self.at("sometimes both recipients")
        new_right = recipient(BLUE, RIGHT_TAG)
        self.play(FadeOut(VGroup(pocket, no_bonus, extra)),
                  marker.animate.move_to(p(0, TRACK_Y)), arm.animate.shift(p(-0.21, -0.11)),
                  FadeOut(red, shift=RIGHT * 0.86), blue.animate.shift(LEFT * 0.54), run_time=0.73)
        self.play(FadeIn(new_right, shift=LEFT * 1.10), blue.animate.shift(RIGHT * 0.54), run_time=0.78)
        self.at("the same tag")
        self.play(FadeIn(same), run_time=0.70)
        self.at("other times")
        self.play(FadeOut(same), new_right.animate.stretch(0.06, 0).shift(RIGHT * 0.84), run_time=0.54)
        self.play(ReplacementTransform(new_right, recipient(RED, RIGHT_TAG)), run_time=0.69)
        self.at("one boy from each group")
        self.play(FadeIn(heading("Mixed pair")), run_time=0.69)
        self.finish()


class S09ChoicesShift(SpokenScene):
    def construct(self):
        board, points, track, blue, right, marker = allocation(RED)
        mixed = heading("Mixed pair")
        arm = chooser()
        self.add(board, points, track, blue, right, marker, schematic(), arm, mixed)
        self.at("with two recipients")
        same = heading("Same group")
        same_right = recipient(BLUE, RIGHT_TAG)
        self.play(FadeOut(mixed), right.animate.stretch(0.06, 0).shift(RIGHT * 0.84), run_time=0.63)
        self.play(ReplacementTransform(right, same_right), run_time=0.70)
        self.play(FadeIn(same), run_time=0.56)
        even = heading("Near even on average")
        self.at("choices averaged near")
        self.play(swap(same, even, run_time=1.24),
                  marker.animate.shift(LEFT * 0.13), run_time=1.80)
        self.at("in a mixed pair")
        self.play(FadeOut(even), same_right.animate.stretch(0.06, 0).shift(RIGHT * 0.84),
                  marker.animate.move_to(p(0, TRACK_Y)), run_time=0.68)
        self.play(ReplacementTransform(same_right, recipient(RED, RIGHT_TAG)), run_time=0.70)
        self.at("choices shifted toward")
        self.play(marker.animate.shift(LEFT * 1.24), run_time=1.47)
        self.at("shared the chooser's tag")
        direction = heading("Toward the chooser’s group")
        self.play(FadeIn(direction), run_time=0.85)
        bracket = CubicBezier(p(-4.45, -0.98), p(-4.79, 0.66), p(-4.06, 1.47), p(-2.74, 1.22),
                              stroke_color=TEXT, stroke_width=5)
        self.at("a bear label could tilt")
        self.play(Create(bracket), arm.animate.shift(p(0.33, 0.16)), run_time=1.55)
        self.at("anonymous choice")
        self.play(FadeOut(bracket), arm.animate.shift(p(-0.33, -0.16)), run_time=0.90)
        self.finish()


class S10CheckTheScope(SpokenScene):
    def construct(self):
        board, points, track, blue, red, marker = allocation(RED, -1.24)
        arm, tag, result = chooser(), schematic(), heading("Toward the chooser’s group")
        self.add(board, points, track, blue, red, marker, arm, tag, result)
        sample = heading("Bristol schoolboys")
        self.at("the boys were all teenagers")
        self.play(swap(result, sample, run_time=1.56), FadeOut(arm, shift=LEFT * 0.34), run_time=1.64)
        self.at("one english city")
        point_slip = VGroup(points, track, blue, red, marker)
        self.play(point_slip.animate.scale(0.68).shift(UP * 0.40), run_time=1.22)
        self.at("describes a narrow sample")
        self.play(point_slip.animate.shift(UP * 0.25), run_time=1.42)
        overview = heading("Later review")
        self.at("a later review combined")
        self.play(swap(sample, overview, run_time=1.16), FadeOut(point_slip, shift=UP * 0.43),
                  FadeOut(tag), run_time=1.45)
        real, made = review_studies()
        real_label = T("Real groups", 30).move_to(p(-2.08, -1.05))
        made_label = T("Made-up groups", 30).move_to(p(1.98, -1.05))
        self.at("earlier tests across")
        self.play(FadeIn(real, shift=RIGHT * 0.66), FadeIn(real_label), run_time=1.05)
        self.at("and made up groups")
        self.play(FadeIn(made, shift=LEFT * 0.66), FadeIn(made_label), run_time=1.17)
        gauge, overall, context = review_bias_gauge()
        moderate = heading("Moderate overall bias")
        self.at("it found", lead=0.45)
        self.play(FadeOut(VGroup(real, made, real_label, made_label, overview)), run_time=0.47)
        self.play(FadeIn(gauge), FadeIn(schematic()), run_time=0.40)
        self.at("moderate tendency")
        self.play(FadeIn(overall), FadeIn(moderate), run_time=0.60)
        self.at("varied by context")
        self.play(FadeIn(context), run_time=0.72)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        board = clipboard()
        gauge, overall, context = review_bias_gauge()
        review_result = VGroup(gauge, overall, context, heading("Moderate overall bias"), schematic())
        self.add(board, review_result)
        self.at("back at field day")
        paper, rule, mark = slip(), point_track(), token(0, TRACK_Y, radius=0.36)
        self.play(FadeOut(review_result), run_time=0.30)
        self.play(FadeIn(VGroup(paper, rule, mark)), run_time=0.32)
        scenery, seat = field().set_z_index(-2), bench().set_z_index(-1)
        left, right = opening_wrists(wearing=True)
        board_with_slip = VGroup(board, paper, rule, mark)
        self.play(board_with_slip.animate.scale(0.61).rotate(-0.10).move_to(p(0.15, -1.36)),
                  FadeIn(VGroup(scenery, seat)), run_time=1.29)
        self.at("tell you who counts")
        self.play(FadeIn(left, shift=RIGHT * 0.32), FadeIn(right, shift=LEFT * 0.32), run_time=1.63)
        measured = T("Choice measured", 30).move_to(p(0.15, -0.83))
        self.at("the point splits")
        self.play(mark.animate.shift(p(-0.64, 0.064)), run_time=1.45)
        self.at("that simple line can matter")
        self.play(FadeIn(measured), run_time=0.89)
        thought = thought_bubble().scale(0.55).move_to(p(0.22, 2.11))
        feeling = face(3.02, 2.19, -1, True)
        self.at("how someone thinks")
        self.play(FadeIn(thought, scale=0.83), left.animate.shift(p(-0.39, -0.17)), run_time=0.76)
        self.at("or feels")
        self.play(FadeIn(feeling, scale=0.83), right.animate.shift(p(0.39, -0.17)), run_time=0.77)
        self.at("need evidence of that")
        self.play(FadeIn(T("Beliefs", 30).move_to(p(0.22, 1.02))),
                  FadeIn(T("Feelings", 30).move_to(p(3.02, 1.02))), run_time=0.64)
        self.finish()


class S12End(EndCard):
    LINE = "A mere team label tilts choices;\nbeliefs and feelings need separate evidence."
