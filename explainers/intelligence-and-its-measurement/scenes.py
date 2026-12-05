"""What IQ Scores Measure, staged on one testing desk.

Gold: observed scores. Blue: tasks and abilities. Teal: age-peer scales.
Purple: measurement uncertainty. Orange: barriers unrelated to the skill.
"""

import math
import os

from bp_parts import *
from bp_style import EndCard


PURPLE = "#A888E0"
ORANGE = "#F4A075"
DESK = "#171C27"
PAPER = "#21303E"
BLUE_PAPER = "#234458"
TEAL_PAPER = "#214648"
GOLD_PAPER = "#494131"
PURPLE_PAPER = "#3A3053"
ACTIVE_GOLD = "#67532E"
RULER_FACE = "#31656A"
ACTIVE_TEAL = "#45898C"
WORK_PAPER = "#53416D"

A, B = 108, 104
IQ_MEAN, IQ_SD = 100, 15
RELIABILITY = 0.96
ERROR_SHARE = round(1 - RELIABILITY, 2)
SEM = round(IQ_SD * math.sqrt(ERROR_SHARE))
MARGIN = 2 * SEM


def desk():
    return RoundedRectangle(
        width=13.15, height=7.18, corner_radius=0.22,
        fill_color=DESK, fill_opacity=1, stroke_color="#353F50", stroke_width=1.5,
    )


def paper(x, y, width, height, edge=BLUE, fill=BLUE_PAPER):
    return RoundedRectangle(
        width=width, height=height, corner_radius=0.18, stroke_color=edge,
        stroke_width=2, fill_color=fill, fill_opacity=1,
    ).move_to([x, y, 0])


def title(text, y=3.07, color=TEXT, size=39):
    return fit_text(text, max_w=11.7, size=size, min_size=28, color=color).move_to([0, y, 0])


def schematic():
    return scope_tag(size=28, color=TEXT).shift(LEFT * 0.26 + UP * 0.20)


def hierarchy_tag():
    return schematic().move_to([0, -3.27, 0])


def unfold(tab, edge, seconds):
    return Succession(
        GrowFromEdge(tab.box, edge, run_time=seconds * 0.74),
        FadeIn(tab.label, run_time=seconds * 0.26),
    )


def line(a, b, color, width=4):
    return Line([*a, 0], [*b, 0], color=color, stroke_width=width)


def ticks_bracket(x0, x1, y, color, half_tick=0.13):
    return VGroup(
        line((x0, y), (x1, y), color),
        line((x0, y - half_tick), (x0, y + half_tick), color),
        line((x1, y - half_tick), (x1, y + half_tick), color),
    )


def score_slips(small=False):
    slips, rules = VGroup(), VGroup()
    y = 2.19 if small else -0.06
    for x, name, score in [(-3.06, "Roommate A", A), (3.06, "Roommate B", B)]:
        w, h = (4.55, 1.25) if small else (5.17, 4.55)
        body = paper(x, y, w, h, GOLD, GOLD_PAPER)
        if small:
            label = T(name, 29).move_to([x - 0.65, y, 0])
            number = M(str(score), 44, GOLD).move_to([x + 1.37, y, 0])
        else:
            label = T(name, 35).move_to([x, y + 1.39, 0])
            number = M(str(score), 100, GOLD).move_to([x, y - 0.16, 0])
            rules.add(line((x - 1.1, y - 1.32), (x + 1.1, y - 1.32), GOLD, 5))
        slips.add(VGroup(body, label, number))
    return slips, rules


def transit_map(x, y, scale=1):
    stations = [
        (-1.82, -0.62), (-1.13, -0.62), (-0.47, 0.07), (0.34, 0.07), (1.7, 0.07),
        (-0.47, 0.85), (-0.47, -0.76), (0.34, -0.78), (1.20, 0.86), (1.77, 0.86),
    ]
    points = [np.array([x + u * scale, y + v * scale, 0]) for u, v in stations]
    routes = VGroup()
    for indices, color in [([0, 1, 2, 3, 4], BLUE), ([5, 2, 6], "#6B9EC5"), ([7, 3, 8, 9], "#8DCFE0")]:
        routes.add(VMobject(stroke_color=color, stroke_width=5).set_points_as_corners([points[i] for i in indices]))
    dots = VGroup(*[Dot(p, radius=0.09 * scale, color=TEXT) for p in points])
    return VGroup(routes, dots), [points[i] for i in range(5)]


def task_sheet(hierarchy=False):
    if hierarchy:
        y, h, map_y, map_scale = -1.79, 2.12, -1.78, 0.76
    else:
        y, h, map_y, map_scale = -0.12, 5.2, 0.46, 1.23
    panels = VGroup(*[paper(x, y, 5.61, h) for x in (-3.06, 3.06)])
    transit, route = transit_map(-3.06, map_y, map_scale)
    prompt = T("Define “primary source”", 32 if hierarchy else 35).move_to(
        [3.06, -1.79 if hierarchy else 0.91, 0]
    )
    answer = paper(3.06, -0.50, 3.8, 1.40, "#83A9C0", PAPER)
    rules = VGroup(*[line((1.61, y), (4.51, y), "#7397AC", 2.5) for y in (-0.29, -0.72)])
    tabs = VGroup(
        *[boxed_label(name, BLUE, size=32, min_size=28, box=(5.3, 0.83)).move_to([x, 0.13 if hierarchy else -1.97, 0])
          for x, name in [(-3.06, "Fluid intelligence"), (3.06, "Crystallized intelligence")]]
    )
    return panels, transit, route, prompt, VGroup(answer, rules), tabs


def hierarchy_top():
    left, right, crown = -3.06, 3.06, 1.82
    links = VGroup(
        line((left, -0.63), (left, -0.40), BLUE, 3),
        line((right, -0.63), (right, -0.40), BLUE, 3),
    )
    bracket = VGroup(
        line((left, 0.71), (left, 1.25), BLUE),
        line((right, 0.71), (right, 1.25), BLUE),
        line((left, 1.25), (right, 1.25), BLUE),
        line((0, 1.25), (0, crown), BLUE),
    )
    top = boxed_label("General intelligence g", BLUE, size=38, box=(6.45, 1.02)).move_to([0, 2.47, 0])
    score_tabs = VGroup(*[boxed_label("Score", GOLD, size=28, box=(2.2, 0.42))
                         .move_to([x, -3.28, 0]) for x in (left, right)])
    return links, bracket, top, score_tabs


def foldout(heading, terms):
    sheet = paper(0, -0.12, 12.04, 5.26, BLUE, PAPER)
    heading = title(heading, y=1.81, color=BLUE, size=43)
    flaps = VGroup(*[
        boxed_label(term, BLUE, size=34, min_size=28, box=(3.5, 2.64), fill_opacity=0.32)
        .move_to([x, -0.53, 0])
        for x, term in zip((-3.88, 0, 3.88), terms)
    ])
    return sheet, heading, flaps


def debate_stack():
    names = VGroup(
        paper(0, -0.41, 10.18, 1.91, "#6B9EC5", PAPER),
        paper(0, -1.32, 10.96, 1.92, BLUE, BLUE_PAPER),
        paper(0, 0.91, 11.4, 2.56, BLUE, BLUE_PAPER),
        T("Sternberg", 31, BLUE).move_to([-3.25, -0.77, 0]),
        T("Emotional intelligence", 31, BLUE).move_to([-2.28, -1.72, 0]),
        T("General intelligence", 35).move_to([-2.21, 0.9, 0]),
        T("Personality", 35).move_to([2.86, 0.9, 0]),
        T("?", 58, BLUE).move_to([3.50, -1.19, 0]),
    )
    return names


def norm_ruler():
    board = paper(0, -0.74, 11.75, 3.84, TEAL, TEAL_PAPER)
    scale = Plot(box=(-5.12, 5.12, -1.51, 0), xr=(IQ_MEAN - 2 * IQ_SD, IQ_MEAN + 2 * IQ_SD),
                 yr=(0, 1), xticks=[IQ_MEAN + k * IQ_SD for k in range(-2, 3)],
                 color=TEAL, size=30, stroke=5)
    scale.tick_labels.set_color(TEXT)
    ticks = [VGroup(tick, label) for tick, label in zip(scale.ticks, scale.tick_labels)]
    return board, scale, scale.axes[0], ticks


def ruler_face(scale):
    return paper(0, -1.75, scale.x1 - scale.x0 + 1.03, 0.91, TEAL, RULER_FACE)


def sd_span(scale, fill=ACTIVE_TEAL):
    start, stop = (scale.pt(x, 0)[0] for x in (IQ_MEAN, IQ_MEAN + IQ_SD))
    return paper((start + stop) / 2, -0.86, stop - start, 0.86, fill, fill)


def deviation_heading():
    return title("Deviation IQ", y=2.87, size=36)


def work_strip(text, y=-0.16, color=TEXT, size=50, fill=WORK_PAPER):
    backing = paper(0, y, 10.5, 1.30 if y > 1 else 1.85,
                    TEAL if y > 1 else PURPLE, fill)
    return VGroup(backing, equation(text, y=y, size=size, color=color))


def calculation_step(old, new, seconds):
    return Succession(
        FadeOut(old, shift=DOWN * 0.23, run_time=seconds * 0.36),
        FadeIn(new, shift=DOWN * 0.23, run_time=seconds * 0.64),
    )


def norm_heading(text="Age-group scores"):
    return title(text, y=0.68, color=TEXT, size=39)


def deviation_marker(scale):
    x = scale.pt(IQ_MEAN + IQ_SD, 0)[0]
    dot = Dot([x, -1.06, 0], radius=0.155, color=GOLD)
    pin = line((x, -1.18), (x, -1.45), GOLD)
    return VGroup(dot, pin)


def equation(text, y=-0.16, size=46, color=TEXT):
    return fit_text(text, max_w=9.7, size=size, min_size=28, color=color, font=MONO).move_to([0, y, 0])


def test_forms(matched=False):
    forms = VGroup(
        paper(0, 0.83, 10.66, 2.03),
        paper(0, -1.54, 10.66, 2.03),
    )
    tracks = VGroup(*[line((-4.24, y), (4.24, y), "#76A7BB", 4) for y in (0.50, -1.64)])
    names = VGroup(T("Test form", 32).move_to([-3.8, 1.25, 0]),
                   T("Matched form", 32).move_to([-3.59, -1.09, 0]))
    tabs = VGroup(*[
        RoundedRectangle(width=0.38, height=0.38, corner_radius=0.07, stroke_width=0,
                         fill_color=GOLD, fill_opacity=1).move_to([x, y, 0])
        for x, y in [(1.15 if matched else 0.15, 0.50), (1.38 if matched else 3.88, -1.64)]
    ])
    return forms, tracks, names, tabs


def sleep_icon():
    bed = VGroup(line((-1.1, -0.45), (1.06, -0.45), TEXT, 7),
                 line((-1.1, -0.68), (-1.1, 0.52), TEXT, 7),
                 line((1.06, -0.68), (1.06, -0.01), TEXT, 7))
    pillow = RoundedRectangle(width=0.69, height=0.26, corner_radius=0.12, color=TEXT,
                              stroke_width=5, fill_opacity=0.26).move_to([-0.62, -0.23, 0])
    blanket = RoundedRectangle(width=1.20, height=0.40, corner_radius=0.13, color=TEXT,
                               stroke_width=5, fill_opacity=0.26).move_to([0.42, -0.24, 0])
    return VGroup(bed, pillow, blanket).scale(2).move_to([0, -1.65, 0])


def distraction_icon():
    bell = Arc(radius=0.5, start_angle=0, angle=PI, color=TEXT, stroke_width=7, fill_opacity=0.26)
    base = line((-0.6, 0), (0.6, 0), TEXT, 7)
    clapper = Dot([0, -0.21, 0], color=TEXT, radius=0.075)
    sound = VGroup(line((-1.06, 0.33), (-0.77, 0.19), TEXT, 5),
                   line((1.06, 0.33), (0.77, 0.19), TEXT, 5),
                   line((0, 0.9), (0, 0.67), TEXT, 5))
    return VGroup(bell, base, clapper, sound).scale(2).move_to([0, -1.65, 0])


def calculation_face():
    return paper(0, -0.14, 11.5, 4.86, PURPLE, PURPLE_PAPER)


def calculation_heading():
    return title("Standard error of measurement", y=1.46, color=TEXT, size=40)


def share_caption():
    return title("Random error share = 0.04", y=-1.55, color=PURPLE, size=33)


def score_intervals():
    board = paper(0, -0.18, 12.1, 5.25, TEAL, PAPER)
    scale = Plot(box=(-5.40, 5.40, -2.13, 0), xr=(96, 116), yr=(0, 1),
                 color=TEAL, stroke=3)
    rows = VGroup()
    markers = VGroup()
    for score, y, dy in [(A, 0.75, 0.86), (B, -0.89, -0.86)]:
        row = paper(0, y, 11.36, 0.91, TEAL_PAPER, TEAL_PAPER)
        x = scale.pt(score, 0)[0]
        tick = line((x, -2.25), (x, -2.01), TEAL, 3)
        mark = Dot([x, y, 0], radius=0.16, color=GOLD).set_z_index(2)
        number = M(str(score), 38, GOLD).move_to([x, y + dy, 0])
        rows.add(row)
        markers.add(VGroup(tick, mark, number))
    return board, scale, VGroup(*rows, scale.axes[0]), markers


def overlap_question():
    question = question_card("Will the bands overlap?", y=3.06, color=TEXT, size=43)
    question.move_to([0, 3.06, 0])
    plate = paper(0, 3.06, 9.0, 0.77, TEAL, RULER_FACE)
    return VGroup(plate, question)


def uncertainty_band(scale, score, y, label_offset=0.86):
    x0, x1 = (scale.pt(score + k * MARGIN, 0)[0] for k in (-1, 1))
    strip = RoundedRectangle(
        width=x1 - x0, height=0.76, corner_radius=0.10, stroke_color=PURPLE,
        stroke_width=2, fill_color=PURPLE, fill_opacity=0.68,
    ).move_to([(x0 + x1) / 2, y, 0])
    ends = VGroup(*[M(str(score + k * MARGIN), 37, PURPLE).move_to([x, y + label_offset, 0])
                    for k, x in zip((-1, 1), (x0, x1))])
    return strip, ends


def shared_span(scale):
    x0 = scale.pt(A - MARGIN, 0)[0]
    x1 = scale.pt(B + MARGIN, 0)[0]
    width = x1 - x0
    fill = Rectangle(width=width, height=0.88, stroke_width=0, fill_color=PURPLE, fill_opacity=0.52)
    fill.move_to([(x0 + x1) / 2, -0.07, 0])
    edges = VGroup(*[line((x, -0.51), (x, 0.37), PURPLE, 3) for x in (x0, x1)])
    return VGroup(fill, edges)


def overlap_result():
    label = title("The scores cannot separate ability", color=TEXT)
    return VGroup(paper(0, 3.07, 11.6, 0.76, PURPLE, PURPLE_PAPER), label)


class S00Hook(SpokenScene):
    def construct(self):
        self.add(desk())
        slips, rules = score_slips()
        question = title("Can four points tell you who’s smarter?", size=40)
        bracket = ticks_bracket(-0.69, 0.69, -3.10, GOLD)
        gap = M("4 points", 31, GOLD).move_to([0, -2.77, 0])
        self.at("Can four points")
        self.play(LaggedStart(FadeIn(slips[0], shift=RIGHT * 0.58), FadeIn(slips[1], shift=LEFT * 0.58),
                              lag_ratio=0.24, run_time=0.70),
                  FadeIn(question, run_time=0.65))
        self.play(Create(bracket), FadeIn(gap), run_time=0.60)
        self.at("two roommates")
        self.play(*[s[0].animate.set_stroke(GOLD, width=4) for s in slips], run_time=1.50)
        self.at("here are their")
        examples = title("Example scores", color=GOLD, size=37)
        self.play(swap(question, examples, 1.50))
        self.at("one scored 108")
        self.play(GrowFromCenter(rules[0]), slips[0][0].animate.set_fill(ACTIVE_GOLD), run_time=1.57)
        self.at("the other scored 104")
        self.play(GrowFromCenter(rules[1]), slips[0][0].animate.set_fill(GOLD_PAPER),
                  slips[1][0].animate.set_fill(ACTIVE_GOLD), run_time=1.55)
        self.at("look at what")
        self.play(FadeOut(bracket), FadeOut(gap), FadeOut(examples),
                  *[s[0].animate.set_stroke(GOLD, width=2).set_fill(GOLD_PAPER) for s in slips], run_time=1.65)
        self.finish()


class S01Title(TitleCard):
    TITLE = "What IQ Scores Measure"
    LESSON = "Intelligence and Its Measurement"

    def construct(self):
        slips, rules = score_slips()
        self.add(desk(), slips, rules)
        heading = T(self.TITLE, 55, font=TITLE_FONT).move_to([0, 3.05, 0])
        self.play(FadeIn(heading), run_time=0.40)
        self.wait(1.45)
        self.play(FadeOut(heading), run_time=0.15)


class S02Tasks(SpokenScene):
    def construct(self):
        slips, rules = score_slips()
        panels, transit, points, prompt, answer, tabs = task_sheet()
        self.add(desk(), slips, rules)
        self.at("an intelligence test")
        self.play(FadeOut(slips, shift=UP * 0.46), FadeOut(rules, shift=UP * 0.46), run_time=0.85)
        self.play(GrowFromEdge(panels[0], RIGHT), run_time=1.34)
        self.play(FadeIn(transit), run_time=1.12)
        self.at("decoding an unfamiliar")
        trace = VMobject(stroke_color=TEXT, stroke_width=8).set_points_as_corners(points)
        self.play(Create(trace), run_time=2.35, rate_func=linear)
        self.at("fluid intelligence")
        self.play(FadeOut(trace), unfold(tabs[0], UP, 1.45))
        self.at("reasoning through a new problem")
        self.play(panels[0].animate.set_fill("#2A5064"), run_time=1.35)
        self.at("defining history terms", lead=0.70)
        self.play(GrowFromEdge(panels[1], LEFT), run_time=0.97)
        self.play(FadeIn(prompt), run_time=0.55)
        self.play(GrowFromEdge(answer, DOWN), run_time=0.85)
        self.at("crystallized intelligence", lead=0.10)
        self.play(unfold(tabs[1], UP, 1.37))
        self.at("knowledge and language")
        self.play(panels[1].animate.set_fill("#2A5064"), run_time=1.75)
        self.finish()


class S03Hierarchy(SpokenScene):
    def construct(self):
        panels, transit, _, prompt, answer, tabs = task_sheet()
        lower_panels, lower_transit, _, lower_prompt, _, upper_tabs = task_sheet(hierarchy=True)
        links, bracket, top, scores = hierarchy_top()
        panels.set_fill("#2A5064")
        self.add(desk(), panels, transit, prompt, answer, tabs)
        self.at("John Carroll grouped")
        self.play(FadeOut(VGroup(answer, prompt, *tabs)), run_time=0.43)
        self.play(Transform(panels, lower_panels), Transform(transit, lower_transit), run_time=1.59)
        self.play(FadeIn(lower_prompt), Create(links), *[unfold(tab, DOWN, 1.10) for tab in upper_tabs])
        self.at("scores on diverse tasks")
        self.play(*[unfold(tab, DOWN, 1.40) for tab in scores])
        self.at("high or low together")
        self.play(*[tab.box.animate.shift(UP * 0.08).set_fill(GOLD, opacity=0.35) for tab in scores],
                  *[tab.label.animate.shift(UP * 0.08) for tab in scores], run_time=1.15)
        self.at("his model calls that shared pattern")
        self.play(Create(bracket), GrowFromEdge(top.box, DOWN), run_time=1.74)
        self.at("general intelligence")
        self.play(FadeIn(top.label), run_time=1.08)
        self.at("puts it at the top")
        self.play(top.box.animate.set_fill(BLUE, 0.25), FadeIn(hierarchy_tag()), run_time=0.95)
        self.finish()


class S04Broader(SpokenScene):
    def construct(self):
        panels, transit, _, prompt, _, tabs = task_sheet(hierarchy=True)
        links, bracket, top, scores = hierarchy_top()
        top.box.set_fill(BLUE, 0.25)
        scores.shift(UP * 0.08)
        for tab in scores:
            tab.box.set_fill(GOLD, opacity=0.35)
        tag = hierarchy_tag()
        self.add(desk(), panels, transit, prompt, tabs, links, bracket, top, scores, tag)
        sternberg, name, flaps = foldout("Sternberg", ["Analytical", "Creative", "Practical"])
        emotion, emotion_name, emotion_flaps = foldout("Emotional intelligence", ["Perceive", "Understand", "Manage"])
        self.at("Sternberg's model")
        self.play(FadeOut(VGroup(transit, prompt, tabs, links, bracket, top, scores, tag)), run_time=0.55)
        self.play(FadeOut(panels, shift=DOWN * 0.30), run_time=0.46)
        self.play(GrowFromEdge(sternberg, DOWN), run_time=1.19)
        self.play(FadeIn(name), run_time=0.44)
        self.at("analytical reasoning")
        self.play(unfold(flaps[0], LEFT, 1.50))
        self.at("creativity")
        self.play(unfold(flaps[1], LEFT, 0.91))
        self.at("practical judgment")
        self.play(unfold(flaps[2], LEFT, 1.67))
        self.at("emotional intelligence", lead=0.43)
        self.play(FadeOut(VGroup(sternberg, name, flaps), shift=DOWN * 0.25), run_time=0.54)
        self.play(FadeIn(emotion, shift=UP * 0.34), run_time=0.64)
        self.play(FadeIn(emotion_name), run_time=0.42)
        self.at("perceiving")
        self.play(unfold(emotion_flaps[0], LEFT, 1.00))
        self.at("understanding")
        self.play(unfold(emotion_flaps[1], LEFT, 0.95))
        self.at("managing emotions")
        self.play(unfold(emotion_flaps[2], LEFT, 1.72))
        self.at("researchers debate")
        stack = debate_stack()
        self.play(FadeOut(VGroup(emotion, emotion_name, emotion_flaps), shift=DOWN * 0.27), run_time=0.65)
        self.play(FadeIn(VGroup(stack[0], stack[1]), shift=UP * 0.61), run_time=1.05)
        self.play(FadeIn(VGroup(stack[3], stack[4], stack[7])), run_time=0.90)
        self.at("from general intelligence")
        self.play(FadeIn(stack[2], shift=DOWN * 0.35), run_time=1.00)
        self.play(FadeIn(stack[5]), run_time=0.43)
        self.at("and personality")
        self.play(FadeIn(stack[6]), run_time=0.79)
        self.finish()


class S05Norms(SpokenScene):
    def construct(self):
        stack = debate_stack()
        slips, _ = score_slips()
        board, scale, axis, ticks = norm_ruler()
        self.add(desk(), stack)
        self.at("to turn task performance")
        self.play(FadeOut(stack[3:]), run_time=0.29)
        self.play(FadeOut(stack[:3]), run_time=0.44)
        self.play(FadeIn(slips, shift=UP * 0.40), run_time=1.18)
        self.play(FadeOut(slips[0], shift=LEFT * 0.75), FadeOut(slips[1], shift=RIGHT * 0.75), run_time=1.18)
        self.at("compare it with scores")
        self.play(GrowFromEdge(board, LEFT), run_time=1.13)
        self.play(FadeIn(norm_heading()), run_time=0.41)
        face = ruler_face(scale)
        self.at("on the deviation IQ scale", lead=1.80)
        self.play(GrowFromEdge(face, LEFT), run_time=0.35)
        self.play(Create(axis), run_time=0.38)
        self.at("the average is 100", lead=3.05)
        self.play(FadeIn(ticks[2], shift=UP * 0.13),
                  face.animate.set_fill("#43818A"), run_time=0.43)
        self.at("one standard deviation", lead=1.45)
        x0, x1 = (scale.pt(x, 0)[0] for x in (IQ_MEAN, IQ_MEAN + IQ_SD))
        bracket = ticks_bracket(x0, x1, -0.62, TEXT, half_tick=0.10)
        label = title("1 standard deviation", y=-0.13, size=32)
        measured = sd_span(scale)
        span = M("15", 35, TEXT).move_to([(x0 + x1) / 2, -1.00, 0])
        self.play(GrowFromEdge(measured, LEFT), Create(bracket), run_time=0.95)
        self.play(FadeIn(label), FadeIn(span), run_time=0.45)
        self.at("spans 15 points", lead=1.05)
        self.play(FadeIn(ticks[3]), face.animate.set_fill(RULER_FACE), run_time=0.81)
        self.play(LaggedStart(*[FadeIn(ticks[k]) for k in [1, 4, 0]], lag_ratio=0.24), run_time=1.05)
        self.finish()


class S06Deviation(SpokenScene):
    def construct(self):
        board, scale, axis, ticks = norm_ruler()
        x0, x1 = (scale.pt(x, 0)[0] for x in (IQ_MEAN, IQ_MEAN + IQ_SD))
        face = ruler_face(scale)
        measured = sd_span(scale)
        bracket = ticks_bracket(x0, x1, -0.62, TEXT, half_tick=0.10)
        measure = title("1 standard deviation", y=-0.13, size=32)
        span = M("15", 35).move_to([(x0 + x1) / 2, -1.00, 0])
        heading = norm_heading()
        self.add(desk(), board, face, axis, *ticks, heading, measured, bracket, measure, span)
        self.at("call the distance")
        self.play(FadeOut(measure), FadeOut(span), FadeOut(bracket), run_time=0.60)
        self.play(FadeOut(measured, shift=LEFT * 0.34), run_time=0.60)
        z = M("z", 39, TEXT).move_to([(x0 + x1) / 2, -0.10, 0])
        self.play(GrowFromEdge(measured, LEFT), face.animate.set_fill("#43818A"), run_time=1.57)
        self.play(Create(bracket), FadeIn(z), run_time=1.12)
        self.at("deviation IQ equals")
        eq_label = deviation_heading()
        expr = work_strip("100 + 15 × z", y=1.85, fill=TEAL_PAPER)
        self.play(FadeIn(expr[0], shift=UP * 0.28), FadeIn(eq_label), face.animate.set_fill(RULER_FACE), run_time=0.68)
        self.play(AddTextLetterByLetter(expr[1]), run_time=2.31)
        self.at("one standard deviation above average", lead=0.45)
        one = M("1", 39, TEXT).move_to(z)
        self.play(swap(z, one, 0.80), bracket.animate.set_color(GOLD), run_time=0.80)
        marker = deviation_marker(scale)
        pin_start = marker.copy().shift(LEFT * (x1 - x0))
        self.add(pin_start)
        self.play(Transform(pin_start, marker), run_time=1.48)
        self.at("gives 100 plus")
        example = work_strip("100 + 15 × 1", y=1.85, fill=RULER_FACE)
        self.play(calculation_step(expr, example, 1.71))
        self.at("or 115")
        result = work_strip("115", y=1.85, color=GOLD, fill=GOLD_PAPER)
        self.play(calculation_step(example, result, 1.57))
        self.finish()


class S07Reliability(SpokenScene):
    def construct(self):
        board, scale, axis, ticks = norm_ruler()
        x0, x1 = (scale.pt(x, 0)[0] for x in (IQ_MEAN, IQ_MEAN + IQ_SD))
        bracket = ticks_bracket(x0, x1, -0.62, GOLD, half_tick=0.10)
        one = M("1", 39, TEXT).move_to([(x0 + x1) / 2, -0.10, 0])
        marker = deviation_marker(scale)
        result = VGroup(deviation_heading(), work_strip("115", y=1.85, color=GOLD, fill=GOLD_PAPER))
        face = ruler_face(scale)
        measured = sd_span(scale)
        heading = norm_heading()
        slips, _ = score_slips(small=True)
        self.add(desk(), board, face, axis, *ticks, heading, measured, bracket, one, marker, result)
        self.at("an IQ score compares")
        self.play(FadeOut(VGroup(measured, bracket, one, result)), FadeOut(marker, shift=RIGHT * 0.7), run_time=0.61)
        self.play(FadeIn(slips, shift=DOWN * 0.37), run_time=1.33)
        peer = norm_heading("Age peers")
        self.at("with age peers")
        self.play(swap(heading, peer, 0.75))
        self.at("within a margin of error", lead=0.10)
        x = scale.pt(A, 0)[0]
        band = paper(x, -1.05, 2.13, 0.42, PURPLE, PURPLE).set_fill(PURPLE, 0.55)
        dot = Dot([x, -1.05, 0], radius=0.13, color=GOLD).set_z_index(2)
        self.play(GrowFromCenter(band), FadeIn(dot), run_time=1.32)
        forms, tracks, names, tabs = test_forms()
        self.at("sleep or distractions", lead=0.50)
        self.remove(board, face, axis, *ticks, peer, band, dot, *slips)
        self.add(forms[0], tracks[0], names[0], tabs[0])
        bed = sleep_icon()
        self.play(FadeIn(bed), tabs[0].animate.shift(LEFT * 1.15), run_time=1.35)
        self.at("distractions", lead=-0.65)
        bell = distraction_icon()
        self.play(swap(bed, bell, 0.61))
        self.play(tabs[0].animate.shift(RIGHT * 1.11), run_time=1.20)
        self.at("reliability measures")
        tag = schematic()
        self.play(FadeOut(bell), FadeIn(title("Reliability", color=BLUE)), FadeIn(tag), run_time=0.83)
        self.at("consistent scores")
        self.play(FadeIn(VGroup(forms[1], tracks[1], names[1], tabs[1]), shift=DOWN * 0.75), run_time=1.55)
        self.at("repeat sessions or matched versions")
        self.play(tabs[0].animate.set_x(1.15), tabs[1].animate.set_x(1.38), run_time=2.52)
        self.finish()


class S08Error(SpokenScene):
    def construct(self):
        forms, tracks, names, tabs = test_forms(matched=True)
        carried = VGroup(forms, tracks, names, tabs, title("Reliability", color=BLUE))
        tag = schematic()
        face = calculation_face()
        header = calculation_heading()
        self.add(desk(), carried, tag)
        self.at("the typical random margin")
        self.play(FadeOut(carried, shift=DOWN * 0.33), FadeOut(tag), run_time=0.55)
        self.play(GrowFromEdge(face, DOWN), run_time=1.23)
        self.at("standard error of measurement")
        abbreviation = work_strip("SEM", color=TEXT, size=56)
        self.play(FadeIn(header), FadeIn(abbreviation, shift=UP * 0.24), run_time=1.35)
        self.at("multiply the standard deviation")
        formula = work_strip("SEM = SD × √(1 − reliability)", size=40)
        self.play(calculation_step(abbreviation, formula, 2.33))
        self.at("square root of 1 minus reliability")
        self.play(formula[0].animate.set_fill("#614D80"), run_time=1.82)
        self.at("reliability of 1")
        perfect = work_strip("SEM = SD × √(1 − 1)", size=45)
        self.play(calculation_step(formula, perfect, 0.99))
        self.at("no error")
        zero = work_strip("SEM = 0", size=55)
        self.play(calculation_step(perfect, zero, 1.32))
        self.at("this made up test has")
        example = work_strip("SEM = 15 × √(1 − 0.96)", size=45)
        self.play(calculation_step(zero, example, 2.16))
        self.at("1 minus that leaves")
        simplified = work_strip("15 × √0.04")
        self.play(calculation_step(example, simplified, 2.38))
        self.play(FadeIn(share_caption()), run_time=1.05)
        self.finish()


class S09Predict(SpokenScene):
    def construct(self):
        face = calculation_face()
        header = calculation_heading()
        expression = work_strip("15 × √0.04")
        share = share_caption()
        self.add(desk(), face, header, expression, share)
        self.at("the square root of that error share")
        root = work_strip("√0.04 = 0.20")
        self.play(FadeOut(share), calculation_step(expression, root, 2.81))
        self.at("15 times", lead=0.90)
        product = equation("15 × 0.20 = 3", size=50)
        self.play(swap(root[1], product, 0.74))
        self.at("double that")
        doubled = work_strip("2 × 3 = 6")
        self.play(calculation_step(VGroup(root[0], product), doubled, 1.31))
        self.at("approximate 95", lead=-0.54)
        band = work_strip("≈95% band: ±6 points", size=48)
        self.play(calculation_step(doubled, band, 1.83))
        board, _, rows, markers = score_intervals()
        self.at("plus or minus 6", lead=-0.58)
        self.play(FadeOut(VGroup(face, header, band), shift=UP * 0.50), run_time=0.52)
        self.play(FadeIn(VGroup(board, rows, markers), shift=UP * 0.23), run_time=0.84)
        self.at("will those bands overlap")
        self.play(FadeIn(overlap_question(), shift=UP * 0.26), run_time=3.18, rate_func=linear)
        self.finish()


class S10Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        board, _, rows, markers = score_intervals()
        self.add(desk(), board, rows, markers, overlap_question())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


class S11Overlap(SpokenScene):
    def construct(self):
        board, scale, rows, markers = score_intervals()
        question = overlap_question()
        self.add(desk(), board, rows, markers, question)
        band_a, ends_a = uncertainty_band(scale, A, 0.75)
        band_b, ends_b = uncertainty_band(scale, B, -0.89, label_offset=-0.86)
        self.at("add and subtract 6")
        self.remove(question)
        self.play(GrowFromPoint(band_a, markers[0][1].get_center()), run_time=2.31, rate_func=linear)
        self.at("108 spans")
        self.play(band_a.animate.set_fill("#C8B0F5", opacity=0.94), run_time=0.93)
        self.at("102 to")
        self.play(FadeIn(ends_a[0]), band_a.animate.set_fill(PURPLE, opacity=0.68), run_time=0.65)
        self.at("114")
        self.play(FadeIn(ends_a[1]), run_time=0.85)
        self.at("104 spans", lead=0.64)
        self.play(GrowFromPoint(band_b, markers[1][1].get_center()), run_time=2.06)
        self.at("98 to")
        self.play(FadeIn(ends_b[0]), band_b.animate.set_fill("#C8B0F5", opacity=0.94), run_time=0.65)
        self.at("110")
        self.play(FadeIn(ends_b[1]), band_b.animate.set_fill(PURPLE, opacity=0.68), run_time=0.85)
        self.at("the bands overlap")
        common = shared_span(scale)
        self.play(GrowFromEdge(common, UP), run_time=1.23)
        self.at("the gap is smaller")
        b, a = (scale.pt(score, 0)[0] for score in (B, A))
        gap = paper((b + a) / 2, 2.68, a - b, 0.23, GOLD, GOLD)
        gap_label = M("4 points", 31, GOLD).move_to([(b + a) / 2, 3.12, 0])
        margin_end = scale.pt(A + MARGIN, 0)[0]
        margin = paper((a + margin_end) / 2, 2.68, margin_end - a, 0.23, PURPLE, PURPLE)
        margin_label = M("6 points", 31, PURPLE).move_to([(a + scale.pt(A + MARGIN, 0)[0]) / 2, 3.12, 0])
        self.play(GrowFromEdge(gap, LEFT), FadeIn(gap_label), run_time=0.69)
        self.play(GrowFromEdge(margin, LEFT), FadeIn(margin_label), run_time=1.19)
        self.at("these scores cannot separate")
        self.play(FadeOut(VGroup(gap, gap_label, margin, margin_label)), run_time=0.44)
        self.play(FadeIn(overlap_result(), shift=UP * 0.23), run_time=1.56)
        self.finish()


class S12Validity(SpokenScene):
    def construct(self):
        board, scale, rows, markers = score_intervals()
        band_a, ends_a = uncertainty_band(scale, A, 0.75)
        band_b, ends_b = uncertainty_band(scale, B, -0.89, label_offset=-0.86)
        prior = VGroup(board, rows, band_a, band_b, ends_a, ends_b, markers, shared_span(scale))
        result = overlap_result()
        self.add(desk(), prior, result)
        self.at("validity is how well")
        self.play(FadeOut(prior, shift=DOWN * 0.32), FadeOut(result), run_time=0.71)
        panels = TwoPanel("Reasoning scores", "College coursework", colors=(BLUE, BLUE),
                          top=2.16, bottom=-2.66, gap=2.10, width=12.52, size=34)
        panels.left_frame.set_fill(BLUE_PAPER, 1)
        panels.right_frame.set_fill(BLUE_PAPER, 1)
        left = VGroup(panels.left_frame, panels.left_head)
        right = VGroup(panels.right_frame, panels.right_head)
        left_x = panels.left_frame.get_x()
        right_x = panels.right_frame.get_x()
        stem = VGroup(*[line((left_x - 1.56, y), (left_x + 1.20, y), "#8CADBF", 3)
                        for y in (0.86, 0.64, 0.42)])
        grid = VGroup()
        for row, y in enumerate((-0.48, -1.51)):
            for col, dx in enumerate((-0.92, 0, 0.92)):
                if (row + col) % 2:
                    symbol = Circle(radius=0.24, color=BLUE, stroke_width=4)
                else:
                    symbol = Square(side_length=0.48, color=BLUE, stroke_width=4)
                grid.add(symbol.move_to([left_x + dx, y, 0]))
        heading = title("Validity", color=BLUE)
        self.play(GrowFromEdge(panels.left_frame, LEFT), FadeIn(heading), run_time=1.41)
        self.play(FadeIn(panels.left_head), run_time=0.49)
        self.play(Create(stem), Create(grid), run_time=1.45)
        self.at("evidence that reasoning scores")
        self.play(FadeIn(right, shift=LEFT * 0.34), run_time=1.05)
        right_print = VGroup(*[
            line((right_x - 1.52, y), (right_x + end, y), "#8CADBF", 3)
            for y, end in [(0.73, 1.4), (0.40, 1.4), (0.07, 0.62), (-0.64, 1.4), (-0.97, 1.4), (-1.30, 0.62)]
        ])
        self.play(Create(right_print), run_time=0.82)
        link = Arrow([-0.91, -0.03, 0], [0.91, -0.03, 0], buff=0, stroke_width=5,
                     color=BLUE, max_tip_length_to_length_ratio=0.20)
        self.at("predict college coursework", lead=-1.00)
        self.play(GrowArrow(link), run_time=1.08)
        evidence = title("Evidence for use", color=BLUE)
        self.at("supports that use", lead=-0.20)
        self.play(swap(heading, evidence, 1.10))
        self.at("fair testing reduces barriers")
        fair = title("Fair testing", color=TEXT)
        self.play(FadeOut(VGroup(right, right_print, link)), swap(evidence, fair, 0.85), run_time=0.85)
        overlay = boxed_label("Inaccessible print", ORANGE, size=31, min_size=28, box=(4.35, 1.14), fill_opacity=1)
        overlay.box.set_fill("#61412F", 1)
        overlay.move_to([left_x, 0.63, 0])
        self.play(FadeOut(stem), run_time=0.34)
        self.play(FadeIn(overlay), run_time=0.65)
        self.at("unrelated to the skill")
        self.play(overlay.box.animate.set_fill("#845236"), run_time=1.15)
        self.at("inaccessible print", lead=-0.25)
        self.play(FadeOut(overlay, shift=UP * 0.24), run_time=0.58)
        self.play(FadeIn(stem), run_time=0.28)
        closing_board = paper(0, -0.18, 12.1, 5.25, PURPLE, PAPER)
        self.play(FadeOut(VGroup(left, stem, grid, fair), shift=DOWN * 0.22), run_time=0.40)
        strip, _ = uncertainty_band(scale, A, -0.10)
        strip.set_height(0.96)
        dot = Dot([scale.pt(A, 0)[0], -0.10, 0], radius=0.19, color=GOLD).set_z_index(2)
        self.play(FadeIn(closing_board), GrowFromPoint(strip, dot.get_center()), FadeIn(dot), run_time=0.55)
        self.finish()


class S13End(EndCard):
    LINE = "Read IQ as standing among age peers, with an error margin."
