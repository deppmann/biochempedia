"""Distress, Context, and Disorder, staged on an overhead consultation desk."""

import os

import numpy as np
from bp_parts import *
from bp_style import EndCard, TitleCard

# Color map. TEAL: case folders. GOLD: context and influences. TEXT: disruption.
# BLUE: shared manuals. PLUM: social judgment. People and furniture use neutral tones.
PLUM = "#BE8CB5"
DARK_PLUM = "#4B3148"
DESK = BG
SHADOW = "#080B10"
SLATE = "#293341"
SLATE_LIGHT = "#526577"
PAPER = "#354759"
NEUTRAL = "#B4C3CE"
INK = "#18232E"
TEAL_COVER = "#236971"
TEAL_PAPER = "#23474F"
AMBER_PAPER = "#634A31"
AMBER_INK = "#FFE1A4"
WHITE_PAPER = "#DAE3E9"
BLUE_COVER = "#274761"
BLUE_PAPER = "#355773"
SKIN = ("#D7AD92", "#AE816B", "#DABBA7")
HAIR = ("#463E41", "#2B2730", "#63524F")
CASE_X = (-3.25, 3.25)
QUESTION = "Same risk, different stress?"
PAUSE_SECONDS = 4.5


def pt(x, y):
    return np.array([x, y, 0.0])


def rect(w, h, x, y, color, radius=0.12, edge=None):
    box = RoundedRectangle(
        width=w, height=h, corner_radius=min(radius, w / 3, h / 3),
        fill_color=color, fill_opacity=1, stroke_color=edge or color,
        stroke_width=1.5 if edge else 0,
    )
    return box.move_to(pt(x, y))


def line(a, b, color=NEUTRAL, width=2.6):
    return Line(pt(*a), pt(*b), color=color, stroke_width=width).set_cap_style(CapStyleType.ROUND)


def paper(w, h, x=0, y=0, color=PAPER, edge=None):
    """A paper sheet with a cut corner, in the same top-down desk perspective."""
    l, r, b, t = x - w / 2, x + w / 2, y - h / 2, y + h / 2
    fold = min(0.25, h / 4, w / 4)
    sheet = Polygon(pt(l, b), pt(r, b), pt(r, t - fold), pt(r - fold, t), pt(l, t),
                    color=edge or color, stroke_width=1.6 if edge else 0,
                    fill_color=color, fill_opacity=1)
    corner = Polygon(pt(r - fold, t), pt(r, t - fold), pt(r - fold, t - fold),
                     stroke_width=0, fill_color=edge or TEXT, fill_opacity=0.28)
    return VGroup(sheet, corner)


def label(words, x, y, size=32, color=TEXT, weight="SEMIBOLD"):
    return T(words, size=size, color=color, weight=weight, line_spacing=0.8).move_to(pt(x, y))


def folder(x, y=0.1):
    shadow = rect(5.91, 5.58, x + 0.035, y - 0.09, SHADOW, radius=0.23)
    tab = rect(1.52, 0.42, x - 1.87, y + 2.68, TEAL_COVER, radius=0.15)
    cover = rect(5.8, 5.42, x, y, TEAL_COVER, radius=0.19)
    insert = paper(5.37, 4.98, x, y + 0.015, TEAL_PAPER)
    spine = line((x - 2.67, y - 2.25), (x - 2.67, y + 2.26), TEAL, 2.2)
    return VGroup(shadow, tab, cover, insert, spine)


def face(index=0, awake=False):
    skin, hair = SKIN[index], HAIR[index]
    head = Dot(ORIGIN, radius=0.38, color=skin)
    hairline = Arc(radius=0.31, start_angle=0.13, angle=2.9,
                   arc_center=pt(0, 0.05), color=hair, stroke_width=8 if index != 1 else 11)
    if index == 1:
        hairline.shift(LEFT * 0.025)
    eyes = VGroup()
    for xx in (-0.12, 0.12):
        if awake:
            eyes.add(Ellipse(width=0.13, height=0.09, stroke_width=0, fill_color=WHITE,
                             fill_opacity=1).move_to(pt(xx, 0.055)))
        eyes.add(Dot(pt(xx, 0.055), radius=0.029 if awake else 0.025, color=INK))
    mouth = ArcBetweenPoints(pt(-0.077, -0.13), pt(0.077, -0.13), angle=0.49,
                             color=hair, stroke_width=2.0)
    return VGroup(head, hairline, eyes, mouth)


def person(x, y, index=0, size=1.0, gesture=None):
    shirt = [SLATE_LIGHT, "#647A80", "#697589"][index]
    torso = rect(0.86, 0.70, 0, -0.56, shirt, radius=0.30)
    neck = rect(0.22, 0.25, 0, -0.28, SKIN[index], radius=0.035)
    figure = VGroup(torso, neck, face(index))
    arm = VGroup()
    if gesture == "wave":
        arm = VGroup(line((0.28, -0.52), (0.57, -0.53), shirt, 7),
                     line((0.57, -0.53), (0.72, -0.02), SKIN[index], 6))
    elif gesture == "point":
        arm = VGroup(line((0.29, -0.54), (0.80, -0.37), shirt, 7),
                     line((0.80, -0.37), (0.99, -0.32), SKIN[index], 4))
    figure.add(arm).scale(size, about_point=ORIGIN).shift(pt(x, y))
    figure.arm = arm
    return figure


def bed(x, y, index):
    frame = rect(2.77, 3.85, 0, 0, SLATE_LIGHT, radius=0.22)
    mattress = rect(2.53, 3.60, 0, 0, SLATE, radius=0.19)
    pillow = rect(1.76, 1.18, 0, 1.08, NEUTRAL, radius=0.18)
    head = face(index, awake=True).scale(1.31).move_to(pt(0, 1.03))
    blanket = rect(2.39, 2.21, 0, -0.56, "#778E9B", radius=0.14)
    seam = line((-0.98, 0.31), (0.98, 0.31), WHITE_PAPER, 3.0)
    hands = VGroup(*[Dot(pt(xx, 0.43), radius=0.11, color=SKIN[index]) for xx in (-0.47, 0.47)])
    return VGroup(frame, mattress, pillow, head, blanket, seam, hands).shift(pt(x, y))


def clock(x, y):
    dial = Circle(radius=0.77, stroke_color=NEUTRAL, stroke_width=2.4,
                  fill_color=SLATE, fill_opacity=1).move_to(pt(x, y))
    ticks = VGroup()
    for k in range(12):
        angle = k * TAU / 12
        direction = np.array([np.sin(angle), np.cos(angle), 0])
        ticks.add(Line(pt(x, y) + (0.57 if k % 3 == 0 else 0.62) * direction,
                       pt(x, y) + 0.68 * direction, color=NEUTRAL, stroke_width=2))
    hour = line((x, y), (x + 0.41, y), WHITE_PAPER, 4.0)
    minute = line((x, y), (x, y + 0.50), WHITE_PAPER, 3.0)
    second = line((x, y), (x, y + 0.55), GOLD, 5.5)
    elapsed = Sector(
        radius=0.66, start_angle=PI / 2, angle=-0.01,
        stroke_width=0, fill_color="#71654B", fill_opacity=1,
        arc_center=pt(x, y),
    )
    pin = Dot(pt(x, y), radius=0.046, color=WHITE_PAPER)
    display = M("3 a.m.", size=32, color=TEXT).move_to(pt(x, y - 1.17))
    body = VGroup(dial, elapsed, ticks, hour, minute, second, pin)
    return body, display, second


def original_cases(with_clocks=False):
    """Keep the original bed, clock and folder landmarks fixed at every return."""
    folders = VGroup(*(folder(x) for x in CASE_X))
    beds = VGroup(*(bed(x - 0.92, 0.24, i) for i, x in enumerate(CASE_X)))
    clocks = [clock(x + 1.35, 1.23) for x in CASE_X] if with_clocks else []
    return folders, beds, clocks


def note(text, x, y, color=AMBER_PAPER, w=2.6, h=1.16, size=30):
    sheet = paper(w, h, x, y, color)
    words = label(text, x, y, size, INK if color == WHITE_PAPER else AMBER_INK)
    return sheet, words


def assessment_cases():
    folders, beds, _ = original_cases()
    folders.shift(UP * 0.14)
    for i, bed_view in enumerate(beds):
        bed_view.scale(0.72).move_to(pt((-1, 1)[i] * 4.92, 0.59))
    return folders, beds


def case_notes():
    return (
        note("Sudden\nloss", CASE_X[0] + 1.41, -1.60, w=2.32),
        note("Missed\nclasses", CASE_X[1] + 1.41, -1.60, WHITE_PAPER, w=2.32),
    )


def turn_clocks(scene, clocks, radians, seconds):
    animations = []
    for body, _, hand in clocks:
        center = body[0].get_center()
        angle = np.arctan2(hand.get_vector()[1], hand.get_vector()[0]) - PI / 2
        animations.extend((
            Rotate(hand, radians, about_point=center),
            Transform(body[1], Sector(
                radius=0.66, start_angle=PI / 2, angle=angle + radians,
                stroke_width=0, fill_color="#71654B", fill_opacity=1, arc_center=center,
            )),
        ))
    scene.play(*animations, run_time=seconds, rate_func=linear)


def fold_clocks(scene, clocks, beds):
    scene.play(*(FadeOut(display) for _, display, _ in clocks), run_time=0.26)
    scene.play(*(FadeOut(body, shift=(beds[i].get_center() - body.get_center()) * 0.43,
                         scale=0.36)
                 for i, (body, _, _) in enumerate(clocks)), run_time=0.94)


def slide_note(scene, parts, shift=UP * 0.45, seconds=0.7):
    sheet, words = parts
    scene.play(FadeIn(sheet, shift=shift), run_time=seconds)
    scene.play(FadeIn(words), run_time=0.28)


def classroom(x, y, size=1.0):
    """A school doorway and a chair with an unoccupied seat."""
    frame = rect(0.98, 1.50, -0.53, 0.11, SLATE_LIGHT, radius=0.06)
    opening = rect(0.73, 1.29, -0.53, 0.035, INK, radius=0.035)
    glass = rect(0.35, 0.46, -0.54, 0.37, "#526877", radius=0.025)
    sill = line((-1.12, -0.67), (0.0, -0.67), SLATE_LIGHT, 2.7)
    door = VGroup(frame, opening, glass, sill)
    chair = VGroup(
        rect(0.64, 0.52, 0.64, 0.15, "#7C8E9A", radius=0.08),
        line((0.39, -0.07), (0.39, -0.38), INK, 3.2),
        line((0.88, -0.07), (0.88, -0.38), INK, 3.2),
        rect(0.81, 0.15, 0.64, -0.37, SLATE_LIGHT, radius=0.044),
        line((0.36, -0.41), (0.28, -0.69), INK, 3.2),
        line((0.92, -0.41), (1.0, -0.69), INK, 3.2),
    )
    return tuple(g.scale(size, about_point=ORIGIN).shift(pt(x, y)) for g in (door, chair))


def school_record(x=3.75, y=0.0):
    sheet = paper(4.55, 4.64, x, y, WHITE_PAPER)
    door, chair = classroom(x, y + 0.31, 1.45)
    words = label("Missed classes", x, y - 1.70, 32, INK)
    return sheet, door, chair, words


def assessment(opened=False):
    width, height = (7.65, 5.20) if opened else (6.7, 3.80)
    page = paper(width, height, 0, 0, SLATE)
    marker = label("?", -2.1, 0.26, 88, color=GOLD)
    words = label("Underlying\ndysfunction", 0.57, 0.20, 39)
    return page, marker, words


def thought(x=0, y=0):
    cloud = Ellipse(width=1.42, height=0.86, stroke_color=NEUTRAL, stroke_width=3,
                    fill_color=SLATE_LIGHT, fill_opacity=1).move_to(pt(x, y))
    return VGroup(cloud, Dot(pt(x - 0.46, y - 0.54), radius=0.082, color=NEUTRAL),
                  Dot(pt(x - 0.64, y - 0.69), radius=0.045, color=NEUTRAL))


def hand(x, y):
    fingers = VGroup(*[rect(0.16, h, xx, yy, SKIN[2], radius=0.055)
                       for xx, yy, h in [(-0.28, 0.28, 0.62), (-0.075, 0.36, 0.73),
                                         (0.13, 0.32, 0.64), (0.33, 0.23, 0.47)]])
    palm = rect(0.75, 0.60, 0.025, -0.12, SKIN[2], radius=0.18)
    thumb = rect(0.18, 0.47, -0.38, -0.04, SKIN[2], radius=0.08).rotate(0.66)
    wrist = rect(0.40, 0.27, 0.09, -0.47, SLATE_LIGHT, radius=0.05)
    return VGroup(wrist, fingers, thumb, palm).shift(pt(x, y))


def body_outline():
    outline = Polygon(pt(-0.37, 1.08), pt(-0.70, 0.87), pt(-0.91, -0.07), pt(-0.70, -0.18),
                      pt(-0.45, 0.39), pt(-0.44, -0.04), pt(-0.51, -1.42), pt(-0.18, -1.42),
                      pt(0, -0.46), pt(0.18, -1.42), pt(0.51, -1.42), pt(0.44, -0.04),
                      pt(0.45, 0.39), pt(0.70, -0.18), pt(0.91, -0.07), pt(0.70, 0.87),
                      pt(0.37, 1.08), color=WHITE_PAPER, stroke_width=3,
                      fill_color=SLATE, fill_opacity=1)
    head = Circle(radius=0.37, stroke_color=WHITE_PAPER, stroke_width=3,
                  fill_color=SLATE, fill_opacity=1).move_to(pt(0, 1.55))
    return VGroup(outline, head)


def biology_desk():
    page = paper(10.25, 5.47, 0, 0.04, AMBER_PAPER)
    outline = body_outline().shift(pt(0, 0.27))
    left = line((-1.59, -1.70), (-1.59, 2.17), GOLD, 5)
    right = line((1.59, -1.70), (1.59, 2.17), GOLD, 5)
    rail = VGroup(line((-1.59, 2.17), (1.59, 2.17), GOLD, 4),
                  line((-1.59, -1.70), (1.59, -1.70), GOLD, 4))
    title = label("Biomedical model", 0, -2.14, 35, AMBER_INK)
    tabs = (
        note("Genes", -3.27, 1.02, w=2.94, h=0.83),
        note("Brain circuits", 3.27, 1.02, w=2.94, h=0.83),
        note("Sleep\nregulation", 3.27, -0.60, w=2.94, h=1.15),
    )
    for sheet, _ in tabs:
        sheet[0].set_fill("#483625").set_stroke(GOLD, width=1.6)
    return page, outline, left, right, rail, title, tabs


def influence_desk():
    page = paper(11.40, 5.86, 0, 0.02, SLATE)
    photo = paper(3.03, 2.61, 0, -0.74, TEAL_PAPER, TEAL)
    portrait = person(0, -0.35, 2, size=1.55)
    hinges = VGroup(
        line((-2.33, -0.73), (-1.60, -0.73), GOLD, 3),
        line((0, 0.66), (0, 1.16), GOLD, 3),
        line((1.60, -0.73), (2.33, -0.73), GOLD, 3),
    )
    positions = [(-3.82, -0.73), (0, 1.84), (3.82, -0.73)]
    return page, photo, portrait, hinges, positions


def influence_leaf(words, pos):
    x, y = pos
    sheet = paper(3.42 if x == 0 else 3.12, 1.49, x, y, AMBER_PAPER, GOLD)
    return sheet, label(words, x, y, 30, AMBER_INK)


def facade(x, y, width=2.9, color=SLATE_LIGHT):
    body = rect(width, 1.45, x, y - 0.18, color, radius=0.06)
    roof = Polygon(pt(x - width * 0.55, y + 0.54), pt(x, y + 1.15),
                   pt(x + width * 0.55, y + 0.54), stroke_width=0,
                   fill_color=NEUTRAL, fill_opacity=1)
    windows = VGroup(*[rect(0.34, 0.49, x + s * width * 0.30, y - 0.05, INK, radius=0.024)
                       for s in (-1, 1)])
    door = rect(0.56, 0.78, x, y - 0.50, INK, radius=0.05)
    step = line((x - 0.49, y - 0.92), (x + 0.49, y - 0.92), WHITE_PAPER, 2.7)
    return VGroup(body, roof, windows, door, step)


def sibling_desk():
    """Return the same siblings, fixed risk tabs, school and question across all three beats."""
    folders = VGroup(folder(-3.31), folder(3.31))
    siblings = VGroup(person(-4.20, 1.25, 0, size=1.24),
                      person(4.20, 1.25, 1, size=1.24))
    risk = VGroup(*(boxed_label("Similar inherited risk", color=AMBER_INK, size=30, pad=0.24,
                                stroke=1.5, fill_opacity=0.16).move_to(pt(x, 2.30))
                    for x in (-3.52, 3.52)))
    school = facade(0, -0.13, width=2.89)
    flaps = VGroup(*(paper(2.46, 1.65, x, -0.79, AMBER_PAPER, GOLD) for x in (-2.88, 2.88)))
    prompt = question_card(QUESTION, y=-3.20, size=42, color=AMBER_INK).move_to(pt(0, -3.20))
    question = VGroup(paper(7.75, 0.84, 0, -3.20, AMBER_PAPER), prompt)
    return folders, siblings, risk, school, flaps, question


def school_page(side):
    x = side * 3.46
    page = paper(4.65, 2.92, x, -1.03, "#38434E" if side < 0 else DARK_PLUM,
                 NEUTRAL if side < 0 else PLUM)
    landing = line((x - 1.87, -1.74), (x + 1.87, -1.74), NEUTRAL if side < 0 else PLUM, 2.2)
    pupil = person(x + (0.92 if side < 0 else 1.33), -0.60, 0 if side < 0 else 1, size=0.81)
    if side < 0:
        peers = VGroup(person(x - 0.75, -0.53, 2, gesture="wave", size=0.95))
    else:
        peers = VGroup(person(x - 1.39, -0.53, 2, gesture="point", size=0.83),
                       person(x - 0.33, -0.49, 0, gesture="point", size=0.83))
    words = label("Supportive school" if side < 0 else "Months of bullying",
                  x, -2.10, 29, TEXT)
    return page, landing, pupil, peers, words


def manual(name=None, x=0, y=0, opened=True):
    """An unfilled manual, with no sample diagnoses or code numbers."""
    book = rect(7.05, 5.25, x, y, BLUE_COVER, radius=0.21, edge=BLUE)
    if opened:
        paper_left = paper(3.12, 4.72, x - 1.65, y, BLUE_PAPER)
        paper_right = paper(3.12, 4.72, x + 1.65, y, BLUE_PAPER)
        spine = rect(0.13, 4.62, x, y, BLUE_COVER, radius=0.03)
        rules = VGroup(*(line((x + sign * 0.49, y + i), (x + sign * 2.73, y + i),
                              "#6E91A9", 2.2)
                         for sign in (-1, 1) for i in (-1.47, -0.93, -0.39, 0.15)))
        book = VGroup(book, paper_left, paper_right, spine, rules)
    title = label(name, x, y + 1.04, 48) if name else None
    return book, title


def blank_slip(x, y, w=2.42, h=1.70):
    sheet = paper(w, h, x, y, WHITE_PAPER)
    return VGroup(sheet, *(line((x - w * 0.32, y + i * h), (x + w * 0.32, y + i * h),
                                SLATE_LIGHT, 2.1) for i in (-0.22, 0.0, 0.22)))


def hospital(x, y):
    building = facade(x, y, width=2.42)
    cross = VGroup(rect(0.15, 0.61, x, y + 0.30, WHITE_PAPER, radius=0.025),
                   rect(0.61, 0.15, x, y + 0.30, WHITE_PAPER, radius=0.025))
    return VGroup(building, cross)


def interview_world():
    book = manual(opened=False)[0].scale(0.54).move_to(pt(-4.30, -0.51))
    title = label("DSM-5-TR", -4.30, -0.12, 34)
    page = paper(6.30, 5.62, 2.37, 0, AMBER_PAPER, GOLD)
    heading = label("Cultural Formulation\nInterview", 2.37, 2.10, 37, AMBER_INK)
    portrait = person(-4.30, 1.76, 2, size=1.09)
    return book, title, page, heading, portrait


def interview_prompt(text, y):
    card = paper(4.46, 1.03, 2.69, y, "#483625", GOLD)
    prompt = label(text, 2.69, y + 0.17, 29, AMBER_INK)
    response = VGroup(line((1.02, y - 0.22), (4.33, y - 0.22), NEUTRAL, 2.6),
                      line((1.02, y - 0.35), (3.49, y - 0.35), NEUTRAL, 2.0))
    return card, prompt, response


def voice_bubble(x, y):
    bubble = rect(0.82, 0.47, x, y, WHITE_PAPER, radius=0.18)
    tip = Polygon(pt(x - 0.31, y - 0.16), pt(x - 0.39, y - 0.33), pt(x - 0.10, y - 0.16),
                  stroke_width=0, fill_color=WHITE_PAPER, fill_opacity=1)
    rules = VGroup(line((x - 0.23, y + 0.062), (x + 0.22, y + 0.062), SLATE_LIGHT, 2),
                   line((x - 0.23, y - 0.069), (x + 0.09, y - 0.069), SLATE_LIGHT, 2))
    return VGroup(tip, bubble, rules)


class S00Hook(SpokenScene):
    def construct(self):
        folders, beds, clocks = original_cases(with_clocks=True)
        self.add(folders, beds, *(m for body, display, _ in clocks for m in (body, display)))
        self.at("both are wide awake")
        turn_clocks(self, clocks, -TAU * 0.126, 2.35)

        self.at("what makes one case")
        turn_clocks(self, clocks, -TAU * 0.126, 2.30)

        self.at("it's 3 in the morning")
        self.play(*(body.animate.scale(1.15) for body, _, _ in clocks), run_time=0.54)
        turn_clocks(self, clocks, -TAU * 0.125, 0.68)
        self.at("both people have racing thoughts", lead=0.14)
        fold_clocks(self, clocks, beds)
        thoughts = VGroup(*(thought(x + 1.23, 0.46) for x in CASE_X))
        self.play(FadeIn(thoughts, shift=UP * 0.23), run_time=0.59)

        left, right = case_notes()
        self.at("one is grieving", lead=0.48)
        self.play(FadeOut(thoughts), FadeIn(VGroup(*left), shift=RIGHT * 0.57), run_time=0.61)
        self.at("the other has barely slept", lead=0.78)
        self.play(FadeIn(VGroup(*right), shift=LEFT * 0.70), run_time=0.68)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Distress, Context, and Disorder"
    LESSON = "How clinicians tell distress from disorder"

    def construct(self):
        folders, beds, _ = original_cases()
        miniature = VGroup(folders, beds, *(VGroup(*parts) for parts in case_notes()))
        self.add(miniature)
        title = fit_text(self.TITLE, max_w=11.5, size=53, min_size=38,
                         font=TITLE_FONT).move_to(pt(0, 0.63))
        lesson = fit_text(self.LESSON, max_w=11.5, size=30, min_size=28).move_to(pt(0, -0.33))
        sheet = paper(12.04, 2.32, 0, 0.13, SLATE, edge=TEAL)
        self.play(miniature.animate.shift(DOWN * 0.47), FadeIn(sheet, shift=UP * 0.23),
                  run_time=0.34)
        self.play(FadeIn(title), FadeIn(lesson), run_time=0.32)
        self.wait(0.67)
        self.play(FadeOut(title), FadeOut(lesson), run_time=0.24)
        self.play(FadeOut(sheet, shift=UP * 0.24), miniature.animate.shift(UP * 0.47),
                  run_time=0.38)
        self.wait(max(1 / 15, self.narration_s - self.elapsed()))


class S02WhatToLookFor(SpokenScene):
    def construct(self):
        folders, beds, _ = original_cases()
        left, right = case_notes()
        self.add(folders, beds, *left, *right)
        page, marker, words = assessment()
        record, door, chair, record_label = school_record(x=1.19)
        context = paper(3.0, 3.0, -2.79, -0.13, AMBER_PAPER, GOLD)
        context_words = label("Sudden loss", -2.79, -0.20, 34, AMBER_INK)
        _, close_beds = assessment_cases()

        self.at("mental health professionals")
        self.play(folders.animate.shift(UP * 0.14),
                  *(b.animate.scale(0.72).move_to(close) for b, close in zip(beds, close_beds)),
                  run_time=1.15)
        self.at("called clinicians")
        self.play(FadeOut(left[1]), run_time=0.23)
        self.play(GrowFromPoint(context, left[0].get_center()),
                  FadeOut(left[0]), run_time=0.82)
        self.at("what's happening around")
        self.play(FadeIn(context_words), run_time=0.60)
        self.at("how daily life")
        self.play(FadeOut(VGroup(*right), shift=UP * 0.38), run_time=0.25)
        self.play(FadeIn(VGroup(record, record_label), shift=UP * 0.38), run_time=0.40)
        self.play(FadeIn(door, shift=UP * 0.24), run_time=0.45)
        self.play(FadeIn(chair, shift=UP * 0.25, scale=0.58), run_time=0.57)

        self.at("they also look")
        self.play(FadeOut(VGroup(context, context_words, record, record_label, door, chair),
                          shift=UP * 0.6), run_time=0.62)
        self.play(FadeIn(page, shift=UP * 0.18), run_time=0.51)
        self.at("underlying dysfunction", lead=-0.16)
        self.play(FadeIn(marker, shift=UP * 0.19), run_time=0.58)
        self.play(FadeIn(words), run_time=0.42)

        self.at("a problem in how")
        self.play(Transform(page, assessment(opened=True)[0]),
                  marker.animate.set_color(AMBER_INK), run_time=1.24)
        self.at("mind or body works")
        self.play(marker.animate.set_color(GOLD), run_time=0.74)
        self.finish()


class S03Definition(SpokenScene):
    def construct(self):
        folders, beds = assessment_cases()
        page, marker, words = assessment(opened=True)
        definition = paper(10.83, 5.42, 0, 0, SLATE)
        title = label("Psychological disorder", 0, 1.92, 42)
        left_x, right_x = -3.65, 3.65
        symbols = (thought(left_x, 0.37), face(2).scale(1.65).move_to(pt(0, 0.34)), hand(right_x, 0.32))
        traits = (label("Thinking", left_x, -0.75, 30), label("Managing emotions", 0, -0.75, 30),
                  label("Behavior", right_x, -0.75, 30))
        usual, usual_label = note("Usually", -3.16, -0.97, w=2.12, h=1.05, size=33)
        effect, effect_label = note("Distress or daily difficulty", 1.52, -0.97, WHITE_PAPER,
                                    w=6.02, h=1.05, size=32)
        connection = line((-2.01, -0.97), (-1.56, -0.97), GOLD, 3)
        record, door, chair, record_label = school_record(x=1.56)
        self.add(folders, beds, page, marker, words)

        self.at("a psychological disorder")
        self.play(FadeOut(marker), FadeOut(words), run_time=0.30)
        self.play(ReplacementTransform(page, definition), run_time=0.72)

        self.at("a serious disturbance", lead=0.95)
        self.play(FadeIn(title), FadeIn(symbols[0], scale=0.58), run_time=0.48)
        self.play(FadeIn(traits[0]), run_time=0.24)
        self.at("managing emotions", lead=0.56)
        self.play(FadeIn(symbols[1], scale=0.63), run_time=0.44)
        self.play(FadeIn(traits[1]), run_time=0.27)
        self.at("or behavior", lead=0.46)
        self.play(FadeIn(VGroup(symbols[2], traits[2]), shift=RIGHT * 0.31), run_time=0.56)
        self.at("reflects such a problem")
        for symbol, trait in zip(symbols, traits):
            self.play(FadeOut(trait), FadeOut(symbol, shift=DOWN * 0.26, scale=0.65), run_time=0.52)

        self.at("disorder usually brings", lead=-0.13)
        slide_note(self, (usual, usual_label), shift=DOWN * 0.35)
        self.at("significant distress", lead=0.14)
        self.play(Create(connection), FadeIn(effect, shift=RIGHT * 0.23), run_time=0.83)
        self.play(FadeIn(effect_label), run_time=0.40)

        self.at("months of missed classes", lead=0.55)
        self.play(FadeOut(VGroup(title, usual_label, effect_label, connection)),
                  run_time=0.30)
        self.play(FadeOut(VGroup(definition, usual, effect), shift=LEFT * 0.65),
                  FadeOut(folders[0]), FadeOut(beds[0]),
                  FadeIn(record, shift=RIGHT * 0.30), run_time=0.82)
        self.play(FadeIn(door), FadeIn(chair, shift=UP * 0.23), run_time=0.61)
        self.play(FadeIn(record_label), run_time=0.36)
        self.at("a clinician reason")
        self.play(door[2].animate.set_fill("#718896"), run_time=1.11)
        self.finish()


class S04Biology(SpokenScene):
    def construct(self):
        folders, beds = assessment_cases()
        record, door, chair, record_label = school_record(x=1.56)
        door[2].set_fill("#718896")
        page, outline, left, right, rail, title, tabs = biology_desk()
        self.add(folders[1], beds[1], record, door, chair, record_label)

        self.at("what might contribute")
        self.play(FadeOut(record_label), FadeOut(VGroup(door, chair)), run_time=0.45)
        self.play(FadeOut(record, shift=RIGHT * 0.45, scale=0.65), run_time=0.68)
        self.play(FadeOut(folders[1]), FadeOut(beds[1]), FadeIn(page, shift=UP * 0.33), run_time=0.77)
        self.play(FadeIn(outline), run_time=0.58)

        self.at("a narrow biomedical model")
        self.play(FadeIn(left, shift=RIGHT * 1.55), FadeIn(right, shift=LEFT * 1.55),
                  run_time=1.25)
        self.play(Create(rail), run_time=0.65)
        self.play(FadeIn(title), run_time=0.37)
        self.at("in the brain or body")
        self.play(Indicate(outline[1], color=AMBER_INK, scale_factor=1.04, run_time=1.05))

        self.at("biology matters")
        self.play(outline[0].animate.set_fill(BLUE_COVER), run_time=1.22)
        self.at("genes brain circuits", lead=0.38)
        slide_note(self, tabs[0], shift=LEFT * 0.24, seconds=0.31)
        self.at("brain circuits and", lead=0.20)
        slide_note(self, tabs[1], shift=RIGHT * 0.24, seconds=0.32)
        self.at("body's sleep regulation")
        slide_note(self, tabs[2], shift=RIGHT * 0.25, seconds=0.66)
        self.at("can all shape")
        self.play(outline[1].animate.set_fill(BLUE_COVER), run_time=1.03)
        self.finish()


class S05InteractingInfluences(SpokenScene):
    def construct(self):
        bio_page, outline, left, right, rail, old_title, tabs = biology_desk()
        outline.set_fill(BLUE_COVER)
        page, photo, portrait, hinges, positions = influence_desk()
        title = label("Biopsychosocial model", 0, 3.24, 36)
        leaves = [influence_leaf(t, pos) for t, pos in
                  zip(("Biology", "Thoughts", "Social\nsurroundings"), positions)]
        examples = [influence_leaf(t, pos)[1] for t, pos in
                    zip(("Inherited\ntemperament", "Harsh\nself-criticism", "Stress at home"), positions)]
        self.add(bio_page, outline, left, right, rail, old_title, *(m for pair in tabs for m in pair))

        self.at("clinicians weigh the context")
        self.play(FadeOut(old_title), *(FadeOut(words) for _, words in tabs), run_time=0.46)
        self.play(FadeOut(rail), FadeOut(tabs[0][0], shift=LEFT * 0.23),
                  FadeOut(tabs[1][0], shift=RIGHT * 0.23), FadeOut(tabs[2][0], shift=RIGHT * 0.23),
                  left.animate.shift(LEFT * 0.45), right.animate.shift(RIGHT * 0.45), run_time=0.88)
        self.at("the disruption to daily life")
        self.play(FadeOut(outline), FadeOut(left), FadeOut(right),
                  ReplacementTransform(bio_page, page), run_time=1.05)
        self.at("what might be contributing")
        self.play(FadeIn(photo, shift=UP * 0.36), run_time=1.02)
        self.play(FadeIn(portrait), run_time=0.52)

        self.at("in the biosecosocial model")
        self.play(FadeIn(title), run_time=0.75)
        self.at("biology thoughts", lead=0.38)
        self.play(Create(hinges[0]), FadeIn(leaves[0][0], shift=LEFT * 0.27), run_time=0.43)
        self.play(FadeIn(leaves[0][1]), run_time=0.29)
        self.at("thoughts and social", lead=0.20)
        self.play(Create(hinges[1]), FadeIn(leaves[1][0], shift=UP * 0.24), run_time=0.42)
        self.play(FadeIn(leaves[1][1]), run_time=0.24)
        self.at("social surroundings", lead=0.13)
        self.play(Create(hinges[2]), FadeIn(leaves[2][0], shift=RIGHT * 0.25), run_time=0.46)
        self.play(FadeIn(leaves[2][1]), run_time=0.27)
        self.at("can work together", lead=-0.12)
        self.play(photo.animate.set_stroke(TEAL, width=3.0), run_time=0.88)

        self.at("a student's mood")
        self.play(portrait.animate.scale(1.10), run_time=0.94)
        self.at("inherited temperament")
        self.play(swap(leaves[0][1], examples[0], run_time=0.78),
                  leaves[0][0][0].animate.set_fill("#795B3C"), run_time=0.81)
        self.at("harsh self -criticism")
        self.play(swap(leaves[1][1], examples[1], run_time=0.78),
                  leaves[1][0][0].animate.set_fill("#795B3C"), run_time=0.81)
        self.at("stress at home")
        self.play(swap(leaves[2][1], examples[2], run_time=0.72),
                  leaves[2][0][0].animate.set_fill("#795B3C"), run_time=0.74)
        self.at("at home", lead=-0.29)
        self.play(photo.animate.set_fill("#2D535A"), run_time=0.64)
        self.finish()


class S06Predict(SpokenScene):
    def construct(self):
        folders, siblings, risk, school, flaps, question = sibling_desk()
        model = label("Diathesis–stress model", 0, -0.30, 39)
        vulnerability = label("Diathesis means vulnerability", 0, -1.32, 33, AMBER_INK)
        panel = paper(7.42, 2.45, 0, -0.70, AMBER_PAPER)
        self.add(folders)
        self.at("an inherited risk")
        self.play(FadeIn(siblings[0], shift=UP * 0.23), run_time=1.30)
        self.play(FadeIn(siblings[1], shift=UP * 0.23), run_time=1.30)
        self.at("stress someone faces")
        self.play(FadeIn(panel, shift=UP * 0.31), run_time=1.36)

        self.at("that's the diathesis")
        self.play(FadeIn(model), run_time=0.62)
        self.at("where a diathesis")
        self.play(FadeIn(vulnerability, shift=UP * 0.18), run_time=0.65)

        self.at("say two siblings")
        self.play(FadeOut(VGroup(model, vulnerability)), run_time=0.29)
        self.play(FadeOut(panel, shift=DOWN * 0.30), run_time=0.58)
        self.at("a similar risk")
        self.play(FadeIn(risk, shift=UP * 0.27), run_time=1.10)

        self.at("could changing schools")
        self.play(FadeIn(school, shift=UP * 0.42), run_time=0.75)
        self.play(FadeIn(question, shift=UP * 0.24), run_time=0.83)
        self.at("without changing that")
        flaps[0].shift(LEFT * 1.27 + DOWN * 0.45)
        flaps[1].shift(RIGHT * 1.27 + DOWN * 0.45)
        self.play(FadeIn(flaps), run_time=0.91)
        self.at("that inherited risk", lead=-0.32)
        self.play(flaps[0].animate.shift(RIGHT * 1.27 + UP * 0.45),
                  flaps[1].animate.shift(LEFT * 1.27 + UP * 0.45),
                  run_time=1.83, rate_func=linear)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = DESK
        self.add(*sibling_desk())
        self.wait(float(os.environ.get("KX_DURATION", PAUSE_SECONDS)))


class S08RiskAndStress(SpokenScene):
    def construct(self):
        folders, siblings, risk, school, flaps, question = sibling_desk()
        self.add(folders, siblings, risk, school, flaps, question)
        left = school_page(-1)
        right = school_page(1)

        self.at("the inherited risk")
        self.play(FadeOut(question), run_time=0.25)
        self.at("while school life changes")
        self.play(school.animate.shift(UP * 0.37), run_time=1.15)

        self.at("1 sibling enters")
        self.play(FadeOut(flaps[0], shift=LEFT * 0.39),
                  FadeIn(left[0], shift=LEFT * 0.42), run_time=0.81)
        self.play(FadeIn(left[1]), FadeIn(left[2], shift=LEFT * 0.30), run_time=0.56)
        self.at("supportive school", lead=0.10)
        self.play(FadeIn(left[3], shift=RIGHT * 0.20), run_time=0.57)
        self.play(FadeIn(left[4]), run_time=0.29)

        self.at("faces months of bullying", lead=0.28)
        self.play(FadeOut(flaps[1], shift=RIGHT * 0.39),
                  FadeIn(right[0], shift=RIGHT * 0.42), run_time=0.80)
        self.play(FadeIn(right[1]), FadeIn(right[2]), FadeIn(right[3], shift=RIGHT * 0.21),
                  run_time=0.61)
        self.play(FadeIn(right[4]), run_time=0.30)

        self.at("their experiences differ")
        self.play(VGroup(*left).animate.shift(LEFT * 0.24), run_time=0.71)
        self.play(VGroup(*right).animate.shift(RIGHT * 0.24), run_time=0.71)
        self.at("similar starting vulnerability")
        self.play(*(tab.box.animate.set_stroke(GOLD, width=2.9) for tab in risk), run_time=1.02)
        self.at("very different outcomes")
        self.play(school.animate.set_opacity(0.68), run_time=0.78)
        self.finish()


class S09SharedManuals(SpokenScene):
    def construct(self):
        folders, siblings, risk, school, _, _ = sibling_desk()
        for tab in risk:
            tab.box.set_stroke(GOLD, width=2.9)
        school.shift(UP * 0.37).set_opacity(0.68)
        left = VGroup(*school_page(-1)).shift(LEFT * 0.24)
        right = VGroup(*school_page(1)).shift(RIGHT * 0.24)
        book, dsm = manual("DSM-5-TR")
        cover = book[0]
        pages = VGroup(*book[1:])
        _, icd = manual("ICD-11", opened=False)
        slips = VGroup(*(blank_slip(x, -0.82) for x in (-4.90, 4.90)))
        hospitals = VGroup(*(hospital(x, -0.46) for x in (-4.87, 4.87)))
        shared_page = paper(4.60, 2.71, 0, -0.66, BLUE_PAPER)
        ledger = Ledger([], top_left=(-1.68, 0.26), title="Shared ledger", width=3.36, size=31)
        ledger[0].set_color(TEXT)
        codes = [blank_slip(x, -1.83, w=1.38, h=0.75) for x in (-4.87, 4.87)]
        self.add(folders, siblings, risk, school, left, right)

        self.at("when clinicians assess")
        self.play(FadeOut(left, shift=RIGHT * 0.57), FadeOut(right, shift=LEFT * 0.57),
                  FadeOut(school), run_time=0.84)
        self.play(FadeOut(risk), run_time=0.25)
        self.play(FadeOut(folders), FadeOut(siblings),
                  FadeIn(cover, shift=UP * 0.51), run_time=0.86)
        self.at("shared manuals give")
        self.play(FadeIn(pages[0], shift=LEFT * 0.55), run_time=0.57)
        self.play(FadeIn(VGroup(*pages[1:]), shift=RIGHT * 0.55), run_time=0.62)
        self.at("common criteria")
        self.play(FadeIn(slips[0], shift=LEFT * 0.84), run_time=0.85)
        self.play(FadeIn(slips[1], shift=RIGHT * 0.84), run_time=0.85)

        self.at("the dsm -5t -r", lead=0.67)
        self.play(FadeIn(dsm), run_time=0.50)
        self.at("gives clinics shared criteria")
        self.play(*(slip[0][0].animate.set_fill(TEXT) for slip in slips), run_time=0.78)
        self.play(FadeOut(slips[0], shift=RIGHT * 0.74), FadeOut(slips[1], shift=LEFT * 0.74),
                  run_time=0.87)
        self.at("the icd 11", lead=0.77)
        self.play(FadeOut(dsm), run_time=0.23)
        self.play(FadeOut(pages, scale=0.61), run_time=0.62)
        self.play(FadeIn(icd), run_time=0.42)
        self.at("helps health systems")
        self.play(FadeIn(hospitals, shift=UP * 0.31), run_time=0.81)
        self.play(FadeIn(shared_page), FadeIn(ledger), run_time=0.74)
        self.at("code and track", lead=0.16)
        self.play(*(FadeIn(code, shift=DOWN * 0.27) for code in codes), run_time=0.43)
        self.play(codes[0].animate.move_to(pt(-0.87, -0.92)), run_time=0.91)
        self.play(codes[1].animate.move_to(pt(0.87, -0.92)), run_time=0.91)
        self.finish()


class S10CulturalContext(SpokenScene):
    def construct(self):
        old, old_title = manual("ICD-11", opened=False)
        book, title, page, heading, portrait = interview_world()
        prompts = [interview_prompt(text, y) for text, y in
                   [("How is it described?", 0.83), ("What contributed?", -0.51),
                    ("Where is support?", -1.85)]]
        bubble = voice_bubble(-3.26, 1.67)
        self.add(old, old_title)

        self.at("clinicians also ask")
        self.play(FadeOut(old_title), run_time=0.40)
        self.play(ReplacementTransform(old, book), run_time=0.82)
        self.play(FadeIn(title), run_time=0.43)
        self.at("what distress means")
        self.play(FadeIn(portrait, shift=UP * 0.20), run_time=0.86)
        self.at("the person and their community")
        self.play(FadeIn(bubble), run_time=0.61)
        self.play(FadeIn(page, shift=RIGHT * 0.42), run_time=1.22)

        self.at("cultural formulation interview")
        self.play(FadeIn(heading), run_time=0.79)
        for phrase, prompt, y in zip(
            ("how people describe", "what they think caused", "where they turn"),
            prompts, (0.83, -0.51, -1.85),
        ):
            sheet, question, response = prompt
            self.at(phrase, lead=0.34)
            self.play(bubble.animate.move_to(pt(-1.50, y)), FadeIn(sheet, shift=UP * 0.20),
                      run_time=0.68)
            self.play(FadeIn(question), run_time=0.30)
            self.play(Create(response), run_time=0.56)

        self.at("those answers help")
        self.play(FadeOut(bubble), run_time=0.41)
        self.at("use the manual in context", lead=0.45)
        self.play(VGroup(page, heading, *(m for p in prompts for m in p)).animate.shift(LEFT * 0.44),
                  run_time=1.42)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        folders, beds, clocks = original_cases(with_clocks=True)
        left, _ = case_notes()
        x = CASE_X[1] + 1.28
        school = paper(2.53, 2.33, x, -1.49, WHITE_PAPER)
        door, chair = classroom(x, -1.04, 0.77)
        words = label("Missed\nclasses", x, -2.06, 28, INK)
        self.add(folders, beds, *(m for body, display, _ in clocks for m in (body, display)))

        self.at("both clocks still show")
        turn_clocks(self, clocks, -TAU * 0.21, 1.65)
        self.at("intense grief", lead=1.72)
        self.play(FadeIn(VGroup(*left), shift=UP * 0.38), run_time=0.70)
        self.at("expected response after")
        self.play(left[0][0].animate.set_fill("#967744"),
                  left[1].animate.set_color("#FFF2D5"), run_time=0.94)

        self.at("months of missed classes", lead=1.30)
        self.play(FadeIn(VGroup(school, words), shift=UP * 0.42), run_time=0.70)
        self.at("missed classes", lead=0.25)
        self.play(FadeIn(door), run_time=0.57)
        self.at("reason to ask")
        self.play(FadeIn(chair, shift=UP * 0.22, scale=0.49), run_time=0.72)
        self.at("daily life has changed")
        self.play(school.animate.stretch(1.07, 1, about_point=school.get_top()),
                  words.animate.shift(DOWN * 0.11), run_time=0.87)

        self.at("the sleepless night")
        turn_clocks(self, clocks, -TAU * 0.14, 1.17)
        self.at("one clue in each")
        fold_clocks(self, clocks, beds)
        self.finish()


class S12End(EndCard):
    LINE = "Clinical assessment weighs context, daily disruption, and underlying dysfunction."
