"""Human Research Ethics: Beyond the Permission Slip.

White: protocol and records. Grey: study timeline and neutral context.
Blue: independent review. Teal: voluntary choice and understanding.
Gold: benefits and privacy. Purple: fairness and post-study safeguards.
Red: pressure, harm, or a failed safeguard.
"""

import os

from bp_parts import *
from bp_style import EndCard
from layout_check import Checker


PURPLE = "#A888E0"
TRACK_FILL = "#303948"
PAPER_FILL = "#344052"
BLUE_FILL = "#243d4b"
TEAL_FILL = "#244346"
GOLD_FILL = "#4a3d2a"
PURPLE_FILL = "#39304e"
RED_FILL = "#492b31"
RED_ACTIVE = "#652f39"
TEAL_ACTIVE = "#2c5b60"
GOLD_ACTIVE = "#655130"
PURPLE_ACTIVE = "#5b476f"
TRACK_Y = -2.43
ZONE_X = (-4.24, 0, 4.24)
GATE_X = (-4.80, -1.60, 1.60, 4.80)
GATE_LABELS = (
    "Significant value",
    "No honest alternative",
    "Pain and distress check",
    "Prompt debriefing",
)
QUESTION = "Which gate stops it?"


def at_xy(x, y):
    return np.array([x, y, 0.0])


def panel(width, height, color, fill, x=0, y=0, radius=0.22, stroke=3):
    return RoundedRectangle(
        width=width, height=height, corner_radius=radius,
        stroke_color=color, stroke_width=stroke, fill_color=fill, fill_opacity=1,
    ).move_to(at_xy(x, y))


def mark(points, color, width=5):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [at_xy(x, y) for x, y in points]
    )


def check(color=TEAL, size=0.65):
    return mark([(0, 0.24), (0.22, 0), (0.65, 0.52)], color, 7).scale(size / 0.65)


def cross(color=RED):
    return VGroup(
        Line(DL * 0.25, UR * 0.25, color=color, stroke_width=6),
        Line(UL * 0.25, DR * 0.25, color=color, stroke_width=6),
    )


def person(color=TEXT, height=1.64):
    head = Circle(radius=0.32, color=color, fill_opacity=0.9, stroke_width=0)
    shoulders = RoundedRectangle(
        width=1.26, height=0.76, corner_radius=0.34,
        stroke_width=0, fill_color=color, fill_opacity=0.82,
    )
    return VGroup(head, shoulders).arrange(DOWN, buff=0.13).scale_to_fit_height(height)


def shield(color, width=2.8, height=3.5, fill_opacity=0):
    return Polygon(
        at_xy(-0.5 * width, 0.5 * height), at_xy(0.5 * width, 0.5 * height),
        at_xy(0.5 * width, -0.10 * height), at_xy(0.34 * width, -0.33 * height),
        at_xy(0, -0.5 * height), at_xy(-0.34 * width, -0.33 * height),
        at_xy(-0.5 * width, -0.10 * height),
        stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=fill_opacity,
    )


def lock(color=GOLD):
    loop = Arc(radius=0.39, start_angle=0, angle=PI, color=color, stroke_width=7)
    loop.shift(UP * 0.20)
    base = panel(1.14, 0.72, color, GOLD_FILL, y=-0.15, radius=0.12)
    keyhole = Dot(radius=0.074, color=color).move_to(DOWN * 0.12)
    return VGroup(loop, base, keyhole)


def track(active=(), *, historical=False):
    """The fixed floor of the study. Its landmarks never move between scenes."""
    sections = VGroup()
    names = ("", "1920", "") if historical else ("BEFORE", "DURING", "AFTER")
    for index, (x, name) in enumerate(zip(ZONE_X, names)):
        color = active[index] if index < len(active) else GREY
        plate = panel(4.08, 0.76, color, TRACK_FILL, x, TRACK_Y, radius=0.13, stroke=2.5)
        label = T(name, 28, TEXT, weight=BOLD).move_to(plate) if name else VGroup()
        sections.add(VGroup(plate, label))
    return sections


def light_zone(section, color):
    return section[0].animate.set_stroke(color, width=4.5).set_fill(
        {BLUE: BLUE_FILL, TEAL: TEAL_FILL, PURPLE: PURPLE_FILL}[color]
    )


def schematic():
    return scope_tag("schematic", size=28, color=TEXT)


def protocol(x=0, y=0.40, scale=1.0, signed=False):
    sheet = panel(2.86, 3.74, TEXT, PAPER_FILL, radius=0.24)
    rules = VGroup(*[
        Line(at_xy(-0.91, row), at_xy(right, row), color=GREY, stroke_width=4)
        for row, right in [(0.96, 0.89), (0.58, 0.64), (0.20, 0.85), (-0.18, 0.43)]
    ])
    signature = panel(1.18, 0.66, TEAL, TEAL_FILL, x=-0.31, y=-1.08, radius=0.10)
    tick = check(size=0.44).move_to(signature)
    if not signed:
        tick.set_stroke(opacity=0)
    paper = VGroup(sheet, rules, signature, tick).scale(scale).move_to(at_xy(x, y))
    paper.tick = tick
    return paper


def hook_world():
    return track(), protocol(signed=True), schematic()


def choice_gate(x=3.62):
    opening = panel(3.64, 3.54, TEAL, TEAL_FILL, x, 0.35, stroke=0)
    frame = mark([(x - 1.82, 2.12), (x + 1.82, 2.12),
                  (x + 1.82, -1.42), (x - 1.82, -1.42)], TEAL, 3)
    fork = mark([(x - 0.79, -0.36), (x, -0.36), (x, 0.56), (x + 0.76, 0.56)], TEAL)
    exit_path = mark([(x, -0.36), (x, -0.72), (x + 0.76, -0.72)], TEAL)
    return VGroup(opening, frame, fork, exit_path)


def reward():
    box = panel(1.53, 0.96, RED, RED_FILL, y=-0.27, radius=0.10)
    lid = panel(1.75, 0.34, RED, RED_FILL, y=0.33, radius=0.08)
    tie = mark([(0, -0.73), (0, 0.54), (-0.42, 0.88), (0, 0.54), (0.42, 0.88)], RED, 5)
    return VGroup(box, lid, tie).move_to(at_xy(-0.28, -0.13))


def balance(color=GOLD):
    fulcrum = mark([(-0.50, -0.66), (0.50, -0.66), (0, 0.36), (-0.50, -0.66)], color)
    beam = Line(LEFT * 1.16, RIGHT * 1.16, color=color, stroke_width=6).shift(UP * 0.36)
    pans = VGroup(*[Line(at_xy(x - 0.39, -0.13), at_xy(x + 0.39, -0.13),
                          color=color, stroke_width=6) for x in (-0.77, 0.77)])
    hangers = VGroup(*[Line(at_xy(x, 0.36), at_xy(x, -0.13), color=color, stroke_width=3)
                      for x in (-1.16, 1.16)])
    return fulcrum, VGroup(beam, pans, hangers)


def pillars():
    columns = VGroup()
    for x, color, fill in zip((-4.05, 0, 4.05), (TEAL, GOLD, PURPLE),
                              (TEAL_FILL, GOLD_FILL, PURPLE_FILL)):
        columns.add(panel(3.61, 3.55, color, fill, x, 0.03, radius=0.17))
    labels = [
        T("Respect for\nPersons", 30, TEAL, weight=BOLD, line_spacing=0.79),
        T("Beneficence", 30, GOLD, weight=BOLD),
        T("Justice", 30, PURPLE, weight=BOLD),
    ]
    for column, label in zip(columns, labels):
        label.move_to(at_xy(column.get_x(), 1.24))
    return columns, labels


def review_gate():
    """Fixed location of the IRB in BEFORE, used again when the film returns."""
    shell = panel(3.50, 3.73, BLUE, BLUE_FILL, -4.36, 0.31)
    heading = T("IRB", 29, BLUE, weight=BOLD).move_to(at_xy(-4.36, 1.64))
    membership = T("(5+ members)", 29, BLUE, weight=BOLD).move_to(at_xy(-4.36, 1.11))
    seats = VGroup(*[
        panel(0.43, 0.75, BLUE, BLUE_FILL, x=-5.54 + 0.59 * i, y=0.31, radius=0.12)
        for i in range(5)
    ])
    doors = VGroup(*[
        panel(0.40, 0.56, BLUE, TRACK_FILL, x, -0.72, radius=0.06)
        for x in (-4.57, -4.12)
    ])
    return shell, heading, membership, seats, doors


def choice_ribbon():
    return panel(3.69, 0.40, TEAL, TEAL_FILL, 0, -1.68, radius=0.15)


def data_card(x, y, marked=False):
    sheet = panel(1.27, 1.57, TEXT, PAPER_FILL, radius=0.12)
    if not marked:
        return sheet.move_to(at_xy(x, y))
    lines = VGroup(*[
        Line(at_xy(-0.36, level), at_xy(0.36, level), color=GREY, stroke_width=3)
        for level in (0.36, 0.05, -0.26)
    ])
    return VGroup(sheet, lines).move_to(at_xy(x, y))


def folder():
    back = panel(2.63, 2.87, GOLD, GOLD_FILL, 0, 0.35)
    tab = panel(0.95, 0.34, GOLD, GOLD_FILL, -0.67, 1.94, radius=0.10)
    front = panel(2.88, 2.22, GOLD, GOLD_FILL, 0, 0.01)
    return VGroup(back, tab, front)


def ballot():
    body = panel(3.80, 1.38, GOLD, GOLD_FILL, 3.18, -0.46)
    lid = panel(4.08, 0.47, GOLD, GOLD_FILL, 3.18, 0.43, radius=0.11)
    slit = Line(at_xy(2.35, 0.43), at_xy(4.01, 0.43), stroke_color=BG, stroke_width=9)
    return VGroup(body, lid, slit)


def checkpoint(index):
    x = GATE_X[index]
    frame = panel(2.92, 3.62, PURPLE, PURPLE_FILL, x, 0.29)
    number = T(str(index + 1), 40, PURPLE, weight=BOLD).move_to(at_xy(x, 1.66))
    title = checkpoint_label(index)
    portal = panel(1.62, 1.14, PURPLE, BG, x, -0.78, radius=0.28)
    return VGroup(frame, number, title, portal)


def checkpoint_label(index, words=None, color=TEXT):
    return fit_text(
        words or GATE_LABELS[index], max_w=2.58, size=28, min_size=28,
        max_lines=3, color=color, weight=BOLD,
    ).move_to(at_xy(GATE_X[index], 0.61))


def completed_check(index):
    return check(size=0.60).move_to(at_xy(GATE_X[index], -0.78))


def checkpoint_world(checked=()):
    rail = track()
    gates = VGroup(*(checkpoint(index) for index in range(4)))
    for index in checked:
        gates[index][3].set_fill(TEAL_ACTIVE)
    checks = VGroup(*(completed_check(index) for index in checked))
    return rail, gates, checks


def prediction():
    words = question_card(QUESTION, y=2.97, size=43, color=TEXT).shift(RIGHT * 0.5)
    banner = panel(7.2, 0.84, GREY, TRACK_FILL, 0, 2.97, stroke=2)
    return VGroup(banner, words)


def infant(fearful=False):
    wrap = shield(GREY, width=2.52, height=2.66, fill_opacity=0.24).move_to(at_xy(-2.46, -0.45))
    head_x = -2.87 if fearful else -2.46
    head = Circle(radius=0.76, stroke_color=TEXT, stroke_width=4, fill_color=PAPER_FILL,
                  fill_opacity=1).move_to(at_xy(head_x, 0.83))
    eyes = VGroup(*[Dot(at_xy(head_x + dx, 0.98), radius=0.065, color=TEXT)
                    for dx in (-0.23, 0.23)])
    mouth = (Ellipse(width=0.36, height=0.27, color=TEXT, stroke_width=4)
             if fearful else ArcBetweenPoints(LEFT * 0.18, RIGHT * 0.18, angle=0.7,
                                               color=TEXT, stroke_width=4))
    mouth.move_to(at_xy(head_x, 0.60))
    if fearful:
        eyes.add(teardrop(head_x - 0.37, 0.60))
    return VGroup(wrap, head, eyes, mouth)


def teardrop(x, y):
    return Polygon(at_xy(x, y + 0.24), at_xy(x - 0.08, y), at_xy(x + 0.09, y),
                   color=BLUE, fill_opacity=0.9, stroke_width=0)


def rat():
    tail = CubicBezier(at_xy(3.67, -0.37), at_xy(4.80, -0.84), at_xy(5.36, -0.53),
                       at_xy(5.05, 0.18), color=TEXT, stroke_width=5)
    body = Ellipse(width=2.45, height=1.28, color=TEXT, stroke_width=0,
                   fill_color=TEXT, fill_opacity=0.93).move_to(at_xy(3.06, -0.15))
    head = Polygon(at_xy(1.22, -0.05), at_xy(2.10, 0.55), at_xy(2.81, 0.03),
                   at_xy(2.11, -0.59), fill_color=TEXT, fill_opacity=0.93, stroke_width=0)
    ear = Circle(radius=0.27, color=TEXT, fill_color=PAPER_FILL, fill_opacity=1,
                 stroke_width=4).move_to(at_xy(2.15, 0.48))
    eye = Dot(at_xy(1.91, 0.14), radius=0.061, color=BG)
    return VGroup(tail, body, head, ear, eye)


def historical_world():
    return track(historical=True), infant(), rat()


class S00Hook(SpokenScene):
    def construct(self):
        rail, paper, tag = hook_world()
        self.add(rail, paper.shift(DOWN * 0.28), tag)
        paper.tick.set_stroke(opacity=0)
        self.at("everyone signs")
        self.play(paper.animate.shift(UP * 0.28), run_time=0.60)
        self.play(paper.tick.animate.set_stroke(opacity=1), run_time=0.82)

        self.at("no physical harm")
        safety = shield(TEAL, 2.02, 2.13, 0.37).move_to(at_xy(3.53, 0.51))
        safe_label = place_label(T("No physical harm", 30, TEAL), safety, dirs=(DOWN,), buff=0.28)
        self.play(DrawBorderThenFill(safety), run_time=1.02)
        self.play(FadeIn(safe_label), run_time=0.44)

        self.at("is the study ethical", lead=0.40)
        warning = RoundedRectangle(width=3.35, height=4.22, corner_radius=0.42,
                                   color=RED, stroke_width=5).move_to(paper)
        question = question_card("Is the study ethical?", y=3.03, size=44, color=TEXT).shift(RIGHT * 0.5)
        self.play(Create(warning), FadeOut(safety), FadeOut(safe_label), run_time=0.68)
        self.play(FadeIn(question, shift=UP * 0.15), run_time=0.55)

        pressure = T("Hidden pressure", 30, RED, weight=BOLD).move_to(at_xy(-4.26, 1.18))
        privacy = T("Privacy gaps", 30, GOLD, weight=BOLD).move_to(at_xy(4.25, 1.18))
        distress = T("Emotional distress", 30, RED, weight=BOLD).move_to(at_xy(4.25, -0.43))
        self.at("hidden pressure")
        self.play(FadeIn(pressure, shift=RIGHT * 0.24), run_time=0.54)
        self.at("privacy gaps")
        self.play(FadeIn(privacy, shift=LEFT * 0.24), run_time=0.53)
        self.at("emotional distress")
        self.play(FadeIn(distress, shift=LEFT * 0.24), run_time=0.69)

        self.at("paperwork alone")
        self.play(FadeOut(pressure), FadeOut(privacy), FadeOut(distress), FadeOut(question),
                  warning.animate.set_stroke(width=3.2, opacity=0.40), run_time=1.48)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Ethics in Psychological Research"
    TITLE = "Human Research Ethics: Beyond the Permission Slip"

    def construct(self):
        rail, paper, tag = hook_world()
        self.add(rail, tag)
        self.add(paper.set_opacity(0.25))
        title_panel = panel(11.90, 2.90, GREY, BG, 0, 0.49, stroke=0)
        lesson = T(self.LESSON.upper(), 28, TEAL, weight=BOLD).move_to(at_xy(0, 1.37))
        first_line, second_line = self.TITLE.split(": ")
        title = T(f"{first_line}:\n{second_line}", 48, TEXT, font=TITLE_FONT,
                  line_spacing=0.84).move_to(at_xy(0, 0.31))
        rule = Line(LEFT * 1.02, RIGHT * 1.02, color=GOLD, stroke_width=4).shift(DOWN * 0.82)
        self.add(title_panel)
        self.play(FadeIn(lesson), FadeIn(title), GrowFromCenter(rule),
                  run_time=0.46)
        self.wait(1.37)
        self.play(FadeOut(lesson), FadeOut(title), FadeOut(rule), run_time=0.17)


class S02Pressure(SpokenScene):
    def construct(self):
        rail, paper, tag = hook_world()
        gate = choice_gate()
        pupil = person(TEAL, 1.65).move_to(at_xy(0.85, -0.25))
        self.add(rail, paper, tag)
        self.at("even a signed yes")
        self.play(paper.animate.scale(0.68).move_to(at_xy(-4.55, 0.46)),
                  FadeIn(gate, shift=RIGHT * 0.24), FadeIn(pupil), run_time=1.60)
        threat = Arrow(at_xy(-2.97, -0.25), at_xy(-0.48, -0.25), buff=0,
                       color=RED, stroke_width=10, max_tip_length_to_length_ratio=0.23)
        label = T("Threat", 33, RED, weight=BOLD).move_to(at_xy(-1.72, 0.62))
        self.at("come from pressure", lead=0.0)
        self.play(GrowArrow(threat), FadeIn(label), run_time=0.62)
        coercion = T("Coercion", 44, RED).move_to(at_xy(0, 2.75))
        self.at("coercion threatens")
        self.play(FadeIn(coercion), run_time=0.55)
        self.at("for refusing", lead=0.35)
        self.play(pupil.animate.shift(RIGHT * 0.43), threat.animate.shift(RIGHT * 0.39),
                  run_time=0.82)
        self.at("an oversized reward", lead=0.58)
        self.play(FadeOut(threat), FadeOut(label), FadeOut(coercion),
                  FadeOut(gate[2]), FadeOut(gate[3]), run_time=0.46)
        prize = reward().move_to(at_xy(2.72, -0.32)).scale(0.68)
        self.play(GrowFromCenter(prize), run_time=0.68)
        self.at("pressure people to say yes", lead=0.65)
        self.play(prize.animate.shift(RIGHT * 1.43),
                  pupil.animate.shift(RIGHT * 1.10), run_time=1.88)
        undue = T("Undue influence", 44, RED).move_to(at_xy(0, 2.75))
        self.at("that kind of pressure", lead=0.0)
        self.play(FadeIn(undue), prize.animate.shift(RIGHT * 0.50),
                  pupil.animate.shift(RIGHT * 0.49), run_time=1.64)
        self.finish()


class S03Belmont(SpokenScene):
    def construct(self):
        rail = track()
        paper = protocol(-4.55, 0.46, 0.68, signed=True)
        self.add(rail, schematic(), paper)
        columns, labels = pillars()
        date = T("1979 Belmont Report", 44, TEXT, font=TITLE_FONT).move_to(at_xy(0, 2.80))
        self.at("to catch flaws early")
        self.play(paper.animate.move_to(at_xy(-4.24, 0.71)),
                  light_zone(rail[0], BLUE), run_time=1.88)
        self.at("human research ethics")
        self.play(FadeOut(paper), GrowFromEdge(columns[0], DOWN), run_time=1.65)
        self.at("follows three")
        self.play(GrowFromEdge(columns[1], DOWN), GrowFromEdge(columns[2], DOWN), run_time=1.00)
        self.at("1979 belmont report", lead=0)
        self.play(FadeIn(date), run_time=0.84)

        adult = person(TEAL).move_to(at_xy(-4.69, -0.12))
        minor = person(TEAL, 0.72).move_to(at_xy(-3.35, -0.31))
        protection = shield(TEAL, 1.16, 1.30).move_to(minor).shift(DOWN * 0.05)
        self.at("respect for", lead=0.77)
        self.play(FadeIn(adult), FadeIn(labels[0]), run_time=0.97)
        self.at("protects groups")
        self.play(FadeIn(minor), Create(protection),
                  columns[0].animate.set_fill(TEAL_ACTIVE), run_time=1.16)

        base, beam = balance()
        base.shift(DOWN * 0.38)
        beam.shift(DOWN * 0.38)
        risk_pan, benefit_pan = beam[1]
        risk = panel(0.47, 0.30, RED, RED_FILL, radius=0.07).next_to(risk_pan, UP, buff=0.025)
        benefit = panel(0.40, 0.32, GOLD, GOLD_FILL, radius=0.07).next_to(benefit_pan, UP, buff=0.025)
        self.at("beneficence minimizes", lead=0.73)
        self.play(FadeIn(base), FadeIn(beam), FadeIn(risk), FadeIn(benefit), FadeIn(labels[1]),
                  run_time=0.92)
        self.at("possible harm")
        self.play(risk.animate.scale(0.42, about_point=risk.get_bottom()), run_time=0.48)
        self.play(Rotate(VGroup(beam, risk, benefit), -0.20, about_point=at_xy(0, -0.02)),
                  run_time=0.62)
        self.at("maximizes benefits", lead=0.44)
        self.play(benefit.animate.scale(1.50, about_point=benefit_pan.get_center()),
                  columns[1].animate.set_fill(GOLD_ACTIVE), run_time=1.10)

        justice_base, justice_beam = balance(PURPLE)
        justice_scale = VGroup(justice_base, justice_beam).move_to(at_xy(4.05, -0.46))
        weights = VGroup(*[
            panel(0.42, 0.29, PURPLE, PURPLE_FILL, x, -0.27, radius=0.07)
            for x in (3.28, 4.82)
        ])
        self.at("justice shares", lead=0.72)
        self.play(FadeIn(justice_scale), FadeIn(labels[2]), run_time=0.79)
        self.play(FadeIn(weights, shift=UP * 0.33),
                  columns[2].animate.set_fill(PURPLE_ACTIVE), run_time=1.13)
        self.finish()


class S04Irb(SpokenScene):
    def construct(self):
        rail = track((BLUE, GREY, GREY))
        columns, labels = pillars()
        for column, color in zip(columns, (TEAL_ACTIVE, GOLD_ACTIVE, PURPLE_ACTIVE)):
            column.set_fill(color)
        shell, heading, membership, seats, doors = review_gate()
        paper = protocol(-0.52, 0.32, 0.83)
        risk = panel(0.84, 0.74, RED, RED_FILL, 2.56, -0.66)
        self.add(rail, schematic(), columns, *labels)
        self.at("researchers care deeply")
        self.play(*(FadeOut(label) for label in labels), run_time=0.31)
        self.play(FadeOut(columns[1]), FadeOut(columns[2]),
                  ReplacementTransform(columns[0], shell), run_time=0.93)
        self.play(FadeIn(paper, shift=LEFT * 0.45), run_time=0.92)
        self.at("underestimate risks")
        self.play(GrowFromCenter(risk), run_time=1.02)
        self.at("an independent", lead=0.58)
        self.play(FadeIn(seats), FadeIn(doors), FadeIn(heading), FadeOut(risk), run_time=1.47)
        self.at("checks covered studies", lead=0.70)
        self.play(paper.animate.shift(LEFT * 0.83), run_time=1.87)
        low_risk = boxed_label("Some low-risk studies exempt", color=TEXT, size=29,
                               fill_opacity=0.09).move_to(at_xy(2.85, -1.12))
        detour = CurvedArrow(at_xy(0.30, -0.47), at_xy(4.96, -0.47), angle=-0.31,
                             color=GREY, stroke_width=3.5)
        self.at("some low risk", lead=0.45)
        self.play(Create(detour), run_time=0.64)
        self.play(FadeIn(low_risk), run_time=0.55)
        self.at("federal rules require")
        self.play(FadeOut(low_risk), FadeOut(detour), run_time=0.52)
        self.at("at least five members", lead=0)
        self.play(FadeIn(membership),
                  *[seat.animate.set_fill(BLUE, opacity=0.77) for seat in seats], run_time=1.26)
        self.finish()


class S05ConsentAssent(SpokenScene):
    def construct(self):
        rail = track((BLUE, GREY, GREY))
        rail[0][0].set_fill(BLUE_FILL)
        shell, heading, membership, seats, doors = review_gate()
        for seat in seats:
            seat.set_fill(BLUE, opacity=0.77)
        paper = protocol(-1.35, 0.32, 0.83)
        self.add(rail, schematic(), shell, heading, membership, seats, doors, paper)
        self.at("ethical studies protect people")
        self.play(doors[0].animate.shift(LEFT * 0.48), doors[1].animate.shift(RIGHT * 0.48),
                  run_time=1.30)
        self.at("before during", lead=0.20)
        self.play(light_zone(rail[0], BLUE), run_time=0.54)
        self.at("during and after")
        self.play(light_zone(rail[1], TEAL), paper.animate.move_to(at_xy(0, 0.32)), run_time=0.82)
        self.at("after through")
        self.play(light_zone(rail[2], PURPLE), run_time=0.56)
        self.at("outside review", lead=0.05)
        self.play(shell.animate.set_stroke(width=5.5), run_time=0.78)
        self.at("free choice")
        self.play(paper.tick.animate.set_stroke(opacity=1), run_time=0.66)
        self.at("harm limits")
        limits = shield(TEAL, width=2.95, height=3.10, fill_opacity=0.43)
        limits.move_to(at_xy(3.94, 0.22))
        limits_label = T("Harm limits", 31, TEXT, weight=BOLD).move_to(limits)
        self.play(DrawBorderThenFill(limits), FadeIn(limits_label), run_time=0.96)

        ribbon = choice_ribbon()
        consent = T("Informed consent", 33, TEAL, weight=BOLD).move_to(at_xy(3.86, 1.88))
        understanding = person(TEAL, 1.72).move_to(at_xy(3.87, 0.11))
        self.at("informed consent", lead=0.65)
        self.play(FadeOut(limits), FadeOut(limits_label), run_time=0.30)
        self.play(FadeIn(consent), run_time=0.44)
        self.at("understanding a study", lead=0.46)
        self.play(FadeIn(understanding), run_time=0.75)
        self.at("choosing freely")
        self.play(GrowFromEdge(ribbon, LEFT), run_time=1.46)
        self.at("from start to finish", lead=0.10)
        tracer = Line(at_xy(-1.64, -1.68), at_xy(-1.27, -1.68),
                      color=TEAL, stroke_width=7)
        self.play(FadeIn(tracer), run_time=0.27)
        self.play(tracer.animate.shift(RIGHT * 2.91), run_time=1.26, rate_func=linear)

        self.at("covered child studies")
        self.play(FadeOut(understanding), FadeOut(consent), FadeOut(tracer), FadeOut(paper),
                  FadeOut(shell), FadeOut(seats), FadeOut(doors), FadeOut(heading),
                  FadeOut(membership), run_time=0.64)
        minor = person(TEAL, 1.52).move_to(at_xy(-4.44, 0.16))
        minor_shield = shield(TEAL, 2.04, 2.52).move_to(minor).shift(DOWN * 0.12)
        permission = boxed_label("Parent or guardian permission", TEAL, size=30,
                                 pad=0.28, fill_opacity=0.20).move_to(at_xy(0, 1.50))
        assent = boxed_label("Assent (own yes)", TEAL, size=31,
                             pad=0.28, fill_opacity=0.20).move_to(at_xy(0, 0.15))
        self.play(FadeIn(minor), Create(minor_shield), run_time=0.63)
        self.at("parent or guardian", lead=0.47)
        self.play(FadeIn(permission, shift=DOWN * 0.20), run_time=0.56)
        self.at("with assent", lead=0.44)
        self.play(FadeIn(assent, shift=UP * 0.27), run_time=0.63)
        own_yes = check(size=0.68).move_to(at_xy(3.52, 0.16))
        self.at("own yes", lead=0.92)
        self.play(Create(own_yes), permission.animate.shift(DOWN * 0.15),
                  assent.animate.shift(UP * 0.13), run_time=0.78)
        qualifier = T("Exceptions or waivers", 30, TEXT).move_to(at_xy(0, -0.76))
        self.at("exceptions can apply", lead=0.17)
        self.play(FadeIn(qualifier), run_time=0.74)
        self.finish()


class S06Privacy(SpokenScene):
    def construct(self):
        rail = track((BLUE, TEAL, PURPLE))
        self.add(rail, schematic(), choice_ribbon())
        papers = folder()
        self.at("privacy promises")
        self.play(DrawBorderThenFill(papers), run_time=1.17)
        layout = TwoPanel("Confidential", "Anonymous", colors=(GOLD, GOLD),
                          top=2.56, bottom=-1.35, width=12.28)
        layout.left_frame.set_fill(GOLD_FILL, opacity=0.77)
        layout.right_frame.set_fill(GOLD_FILL, opacity=0.77)
        self.at("need exact words", lead=0)
        self.play(FadeOut(papers), FadeIn(layout.left_frame), FadeIn(layout.right_frame),
                  run_time=0.82)
        record = data_card(-4.55, 0.12, marked=True)
        identity = person(GOLD, 1.54).move_to(at_xy(-1.17, 0.14))
        key = lock().scale(0.68).move_to(at_xy(-2.88, 0.12))
        self.at("confidentiality protects", lead=0.73)
        self.play(FadeIn(layout.left_head), FadeIn(record), FadeIn(key), run_time=1.08)
        self.at("the research team")
        team = T("Research team", 29, GOLD).move_to(at_xy(-2.87, 1.26))
        self.play(FadeIn(team), run_time=0.70)
        self.at("link to a person", lead=0.61)
        link = VGroup(*[
            Line(at_xy(a, 0.12), at_xy(b, 0.12), color=GOLD, stroke_width=4)
            for a, b in [(-3.82, -3.34), (-2.42, -1.89)]
        ])
        self.play(Create(link), FadeIn(identity),
                  layout.left_frame.animate.set_fill(GOLD_ACTIVE, opacity=0.80), run_time=1.37)

        box = ballot()
        slip = data_card(3.18, 1.22).scale(0.78)
        self.at("anonymous records", lead=0.82)
        self.play(FadeIn(layout.right_head), FadeIn(slip), DrawBorderThenFill(box), run_time=1.06)
        self.at("no direct identifiers")
        self.play(slip.animate.shift(DOWN * 0.67), run_time=1.23, rate_func=linear)
        self.at("like names", lead=0.44)
        self.play(FadeOut(slip, shift=DOWN * 0.62),
                  box[0].animate.set_fill(GOLD_ACTIVE), run_time=1.00)
        self.finish()


class S07Deception(SpokenScene):
    def construct(self):
        rail, gates, _ = checkpoint_world()
        paper = protocol(0, 0.38, 0.78)
        cover = boxed_label("Cover story", TEXT, size=30, pad=0.24,
                            fill_opacity=0.17).move_to(at_xy(0, 2.78))
        paper.shift(DOWN * 0.25)
        self.add(rail, schematic(), paper)
        self.at("full details")
        self.play(paper.animate.shift(UP * 0.25), run_time=1.18)
        self.at("change behavior", lead=0)
        self.play(paper[1].animate.set_stroke(GREY, width=5.5), run_time=0.63)
        self.at("a cover story", lead=0.61)
        self.play(FadeIn(cover), run_time=0.62)
        self.at("kind of deception", lead=0.77)
        self.play(FadeOut(cover), run_time=0.34)
        self.play(paper.animate.scale(0.46).move_to(at_xy(-4.80, 3.05)), run_time=0.80)

        self.at("three gates check", lead=0.71)
        self.play(FadeIn(gates[0], shift=UP * 0.29), run_time=1.04)
        self.at("significant value", lead=0.25)
        self.play(gates[0][3].animate.set_fill(PURPLE_FILL), run_time=0.81)
        self.at("no workable honest alternative", lead=0.76)
        self.play(FadeIn(gates[1], shift=UP * 0.29), run_time=1.04)
        self.at("and no reasonably", lead=0.65)
        self.play(FadeIn(gates[2], shift=UP * 0.29), run_time=0.78)
        self.play(FadeOut(paper), run_time=0.46)
        pain = checkpoint_label(2, "Physical pain")
        distress = checkpoint_label(2, "Severe emotional distress")
        safety = checkpoint_label(2)
        self.at("physical pain", lead=0.43)
        self.play(swap(gates[2][2], pain, run_time=0.65))
        self.at("severe emotional distress", lead=0.35)
        self.play(swap(pain, distress, run_time=0.67))
        self.at("emotional distress", lead=-1.22)
        self.play(swap(distress, safety, run_time=0.62))

        self.at("debriefing explains", lead=0.68)
        self.play(FadeIn(gates[3], shift=UP * 0.28), light_zone(rail[2], PURPLE), run_time=1.18)
        self.at("soon as feasible", lead=0.27)
        self.play(gates[3][0].animate.set_fill(PURPLE_ACTIVE),
                  gates[3][3].animate.set_fill(PURPLE_FILL), run_time=0.94)
        withdrawal = CurvedArrow(at_xy(5.26, -0.78), at_xy(4.30, -0.78), angle=0.70,
                                 color=PURPLE, stroke_width=5)
        self.at("take back their data", lead=0.72)
        self.play(Create(withdrawal), gates[3][3].animate.set_fill(PURPLE_ACTIVE), run_time=1.22)
        self.finish()


class S08Predict(SpokenScene):
    def construct(self):
        rail, gates, _ = checkpoint_world()
        self.add(rail, gates, schematic())
        cover = boxed_label("Cover story", TEXT, size=31).move_to(at_xy(0, 2.94))
        self.at("test those gates")
        self.play(FadeIn(cover, shift=DOWN * 0.20), run_time=1.09)
        self.at("suppose a cover story")
        self.play(cover.box.animate.set_stroke(TEXT, width=4.0), run_time=0.73)
        self.at("the value and safety", lead=0.15)
        self.play(Create(completed_check(0)),
                  gates[0][3].animate.set_fill(TEAL_ACTIVE), run_time=0.58)
        self.at("safety checks")
        self.play(Create(completed_check(2)),
                  gates[2][3].animate.set_fill(TEAL_ACTIVE), run_time=0.67)
        self.at("prompt debriefing", lead=0.31)
        self.play(Create(completed_check(3)),
                  gates[3][3].animate.set_fill(TEAL_ACTIVE), run_time=1.14)
        honest = boxed_label("Honest version", TEAL, size=31).move_to(cover)
        self.at("yet an honest version")
        self.play(swap(cover, honest, run_time=1.02))
        self.at("works just as well")
        self.play(honest.box.animate.set_fill(TEAL, opacity=0.28), run_time=0.98)
        self.at("which gate stops it", lead=0.70)
        self.play(FadeOut(honest), run_time=0.32)
        self.play(FadeIn(prediction(), shift=UP * 0.34),
                  run_time=2.24, rate_func=linear)
        self.finish()


class S09PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        rail, gates, checks = checkpoint_world((0, 2, 3))
        self.add(rail, gates, checks, schematic(), prediction())
        # The supplied, silent audio defines the exact uninterrupted thinking time.
        layout = Checker(self)
        layout.sample()
        self.wait(float(os.environ["KX_DURATION"]))
        layout.flush()


class S10Reveal(SpokenScene):
    def construct(self):
        passed = (0, 2, 3)
        rail, gates, checks = checkpoint_world(passed)
        query = prediction()
        gate = gates[1]
        self.at("the second")
        gate[0].set_stroke(RED, width=4.7).set_fill(RED_FILL)
        gate[1].set_color(RED)
        self.add(rail, gates, checks, schematic(), query)
        self.play(FadeOut(query), run_time=0.62)
        self.at("all four gates")
        self.play(*(p[3].animate.set_stroke(width=5.5) for p in gates),
                  *(gates[index][0].animate.set_fill(PURPLE_ACTIVE) for index in passed),
                  run_time=1.75)
        result = checkpoint_label(1, "Honest option works", RED)
        self.at("a workable honest method", lead=0.26)
        self.play(swap(gate[2], result, run_time=1.10),
                  gate[0].animate.set_fill(RED_ACTIVE))
        door = panel(1.49, 0.98, RED, RED_FILL, GATE_X[1], -0.78, radius=0.17)
        self.at("gate closes", lead=0.39)
        self.play(GrowFromEdge(door, UP), run_time=0.61)
        self.play(Create(cross().move_to(door)), run_time=0.52)
        cover = boxed_label("Cover story", TEXT, size=32, pad=0.25).move_to(at_xy(-1.61, 3.12))
        self.at("even a low risk", lead=0.29)
        self.play(FadeIn(cover), run_time=0.69)
        turn = CurvedArrow(at_xy(-1.61, 2.39), at_xy(-4.73, 2.39), angle=-0.24,
                           color=RED, stroke_width=5)
        self.at("fails review")
        self.play(Create(turn), run_time=0.81)
        self.at("deception is unnecessary")
        self.play(cover.animate.move_to(at_xy(-4.72, 3.12)), run_time=1.11)
        honest = boxed_label("Honest study", TEAL, size=32, pad=0.25).move_to(cover)
        self.at("forcing a redesign", lead=0.80)
        self.play(swap(cover, honest, run_time=0.70))
        self.finish()


class S11LittleAlbert(SpokenScene):
    def construct(self):
        rail, child, animal = historical_world()
        now = track()
        self.add(now, schematic(), child)
        self.at("in 1920")
        self.play(*(FadeOut(section[1]) for section in now), run_time=0.30)
        self.remove(now)
        self.add(rail[0][0], rail[1][0], rail[2][0])
        self.play(FadeIn(rail[1][1], shift=LEFT * 0.48), run_time=0.57)
        names = T("Watson and Rayner", 31, TEXT).move_to(at_xy(0, 2.81))
        albert = T("Albert B.", 30, TEXT).move_to(at_xy(-2.46, 2.03))
        self.at("watson and rayner")
        self.play(FadeIn(names), run_time=0.72)
        self.at("albert b", lead=0.40)
        self.play(FadeIn(albert), run_time=0.59)
        self.at("showed no fear", lead=0.50)
        self.play(FadeIn(animal, shift=LEFT * 0.28), run_time=1.25)

        pairings = T("Seven rat-noise pairings", 38, TEXT, weight=BOLD).move_to(names)
        bar = panel(1.40, 0.17, GREY, PAPER_FILL, 0.25, 0.57, radius=0.06).rotate(0.68)
        waves = VGroup(*[
            Arc(radius=radius, start_angle=-0.56, angle=1.12, color=RED, stroke_width=4)
            .shift(at_xy(0.65, 0.77))
            for radius in (0.22, 0.44, 0.68)
        ])
        self.at("after seven pairings", lead=0.48)
        self.play(swap(names, pairings, run_time=0.72), FadeIn(bar), run_time=0.72)
        self.at("with noise", lead=0.26)
        self.play(LaggedStart(*(Create(wave) for wave in waves), lag_ratio=0.25), run_time=0.49)
        self.play(FadeOut(bar), FadeOut(waves), FadeOut(pairings), run_time=0.32)
        self.at("he cried", lead=0.0)
        self.play(Transform(child, infant(fearful=True)), run_time=1.01)

        missing = [
            boxed_label("No independent\nreview", BLUE, size=29, pad=0.19).move_to(at_xy(-4.36, 2.91)),
            boxed_label("No documented\nconsent", TEAL, size=29, pad=0.19).move_to(at_xy(0, 2.91)),
            boxed_label("No comparison\ninfant", PURPLE, size=29, pad=0.19).move_to(at_xy(4.36, 2.91)),
        ]
        self.at("no independent review", lead=0.39)
        self.play(FadeIn(missing[0]), run_time=0.68)
        self.at("documented consent", lead=0.35)
        self.play(FadeIn(missing[1]), run_time=0.68)
        self.at("comparison infant", lead=0.35)
        self.play(FadeIn(missing[2]), run_time=0.68)
        self.at("he left", lead=0.56)
        exit_frame = panel(2.22, 3.04, GREY, TRACK_FILL, -4.62, -0.06)
        self.play(FadeOut(animal), FadeOut(albert), *(FadeOut(label) for label in missing),
                  FadeIn(exit_frame), run_time=0.54)
        self.play(FadeOut(child, shift=LEFT * 0.90), run_time=0.72)
        no_reversal = T("No reversal attempted", 38, TEXT).move_to(at_xy(-0.13, 1.18))
        self.at("any reversal attempt", lead=0.31)
        self.play(FadeIn(no_reversal), run_time=0.79)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        old_rail, child, _ = historical_world()
        rail = track((BLUE, TEAL, PURPLE))
        exit_frame = panel(2.22, 3.04, GREY, TRACK_FILL, -4.62, -0.06)
        no_reversal = T("No reversal attempted", 38, TEXT).move_to(at_xy(-0.13, 1.18))
        self.add(old_rail, exit_frame, no_reversal, schematic())
        empty = panel(2.52, 2.55, GREY, TRACK_FILL, 2.92, 0.09)
        single = T("One case", 34, TEXT).move_to(at_xy(-2.46, 2.03))
        comparison = T("No comparison", 34, TEXT).move_to(at_xy(2.92, 1.92))
        self.at("one case without")
        self.play(FadeOut(exit_frame), FadeOut(no_reversal), run_time=0.31)
        self.play(FadeIn(child), FadeIn(single), run_time=0.55)
        self.at("a comparison cannot", lead=0.15)
        self.play(DrawBorderThenFill(empty), FadeIn(comparison), run_time=0.78)
        limit = caption("One case cannot establish a cause", size=31, y=2.99).shift(RIGHT * 0.90)
        self.at("cannot prove", lead=0.20)
        self.play(FadeIn(limit, run_time=0.50))
        paper = protocol(y=0.55, scale=0.85, signed=True)
        self.at("yet safety cannot")
        self.play(FadeOut(child), FadeOut(single), FadeOut(empty), FadeOut(comparison),
                  FadeOut(limit), FadeOut(old_rail[1][1]), run_time=0.40)
        self.remove(old_rail)
        self.add(rail)
        self.play(FadeIn(paper, shift=UP * 0.24), run_time=1.38)
        self.at("sign slips are", lead=0.37)
        protection = shield(TEXT, 3.54, 3.90, fill_opacity=0.20).move_to(at_xy(0, 0.62))
        protection.set_z_index(-1)
        self.play(DrawBorderThenFill(protection),
                  paper[0].animate.set_fill(BG), run_time=1.31)
        shell, heading, membership, seats, _ = review_gate()
        for seat in seats:
            seat.set_fill(BLUE, opacity=0.77)
        self.at("outside review", lead=0.34)
        self.play(FadeIn(shell), FadeIn(heading), FadeIn(membership), FadeIn(seats),
                  light_zone(rail[0], BLUE), run_time=0.91)
        self.at("ongoing choice", lead=0.25)
        self.play(GrowFromEdge(choice_ribbon(), LEFT), light_zone(rail[1], TEAL), run_time=0.75)
        self.at("strict harm limits", lead=0.40)
        privacy = lock().scale(0.85).move_to(at_xy(2.50, 0.41))
        debrief_frame = panel(2.92, 3.62, PURPLE, PURPLE_FILL, GATE_X[3], 0.29)
        debrief_title = VGroup(*(T(word, 28, TEXT, weight=BOLD) for word in GATE_LABELS[3].split()))
        debrief_title.arrange(DOWN, buff=0.15).move_to(debrief_frame)
        debrief = VGroup(debrief_frame, debrief_title)
        self.play(FadeIn(privacy), FadeIn(debrief), light_zone(rail[2], PURPLE), run_time=0.93)
        self.at("protect people", lead=0.12)
        self.play(protection.animate.set_stroke(TEXT, width=6),
                  paper[0].animate.set_fill(PAPER_FILL), run_time=0.98)

        self.at("next what protects", lead=0.52)
        route = panel(8.97, 0.56, GREY, TRACK_FILL, -1.52, -3.28, radius=0.13, stroke=2)
        animal_question = T("?", 31, GOLD, weight=BOLD).move_to(at_xy(-5.29, -3.28))
        animal_label = T("Animal research", 28, TEXT, weight=BOLD).move_to(at_xy(-1.67, -3.28))
        self.play(GrowFromEdge(route, LEFT), run_time=0.94)
        self.play(FadeIn(animal_question), FadeIn(animal_label), run_time=0.76)
        self.finish()


class S13End(EndCard):
    LINE = "Outside review, free ongoing choice, and strict harm limits protect participants."
