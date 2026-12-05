"""A school noticeboard that becomes a model, a test, and a study record.

Colour map from the chapter script: blue traits, purple beliefs, amber actions,
green surroundings and feedback, white people, and grey measures and labels.
"""

import os

from bp_parts import *
from bp_style import EndCard

PURPLE = "#A888E0"
AMBER = GOLD
BOARD = "#242C37"
BOARD_RIM = "#485463"
PAPER = "#343E4C"
INK = "#C1CBD7"
PORTRAIT = (-4.55, 1.04)
SECOND_PLAYER = (-2.36, 1.04)
PROFILE = (2.00, 1.04)
COACH_NOTE = (1.15, -1.68)
LOOP_TOP = (0, 1.54)
LOOP_LEFT = (-3.80, -1.54)
LOOP_RIGHT = (3.80, -1.54)
QUESTION = "What would count against it?"


def p(x, y):
    return np.array([x, y, 0.0])


def label(text, pos, size=32, color=TEXT, width=10.6):
    return fit_text(text, max_w=width, size=size, color=color, min_size=28).move_to(p(*pos))


def paper(pos, w, h, color=GREY, fill=None, stroke=2.4):
    tint = fill or interpolate_color(ManimColor(PAPER), ManimColor(color), 0.17)
    return RoundedRectangle(
        width=w, height=h, corner_radius=min(0.18, h * 0.24),
        stroke_color=color, stroke_width=stroke, fill_color=tint, fill_opacity=1,
    ).move_to(p(*pos))


def noticeboard():
    frame = paper((0, 0), 13.15, 7.2, BOARD_RIM, BOARD, 4)
    liner = paper((0, 0), 12.91, 6.96, BOARD, BOARD, 0)
    return VGroup(frame, liner)


def note(text, color, pos, w=3.25, h=1.08, size=32):
    card = boxed_label(text, color=color, size=size, min_size=28, box=(w, h),
                       fill_opacity=1).move_to(p(*pos))
    card[0].set_fill(interpolate_color(ManimColor(PAPER), ManimColor(color), 0.20))
    card[1].set_color(TEXT)
    return card


def bracket(x1, x2, y, depth, color=INK):
    return VMobject(stroke_color=color, stroke_width=3.5).set_points_as_corners([
        p(x1, y - depth), p(x1, y), p(x2, y), p(x2, y - depth),
    ])


def portrait(pos, other=False):
    mount = paper((0, 0), 1.70, 2.14, INK, "#414A56")
    head = Circle(radius=0.29, stroke_width=0, fill_color=TEXT, fill_opacity=1).move_to(p(0, 0.29))
    shoulders = ArcBetweenPoints(p(-0.56, -0.61), p(0.56, -0.61), angle=-PI)
    shoulders.close_path().set_stroke(width=0).set_fill(TEXT, opacity=1)
    band = Line(p(-0.20, 0.40), p(0.20, 0.40), color=BOARD_RIM, stroke_width=4)
    pin = Dot(p(0, 0.87), radius=0.075, color=TEXT)
    return VGroup(mount, head, shoulders, pin, *([band] if other else [])).move_to(p(*pos))


def trait_profile():
    sheet = paper(PROFILE, 5.56, 2.14, BLUE, "#3B6380")
    crease = Line(p(3.94, 0.17), p(3.94, 1.91), color=BLUE, stroke_width=2.3, stroke_opacity=0.60)
    marks = VGroup()
    for i, (first, second) in enumerate([(2.43, 2.57), (1.44, 1.30), (2.83, 2.75)]):
        y = 1.58 - 0.53 * i
        rail = Line(p(-0.15, y), p(3.69, y), color=BLUE, stroke_width=2, stroke_opacity=0.48)
        a = Dot(p(first, y + 0.083), radius=0.087, color=BLUE)
        b = Circle(radius=0.085, color=TEXT, stroke_width=2.3).move_to(p(second, y - 0.083))
        marks.add(VGroup(rail, a, b))
    return VGroup(sheet, crease, marks)


def goal_sketch(pos, w=5.00, h=2.19, miss=False):
    """The amber practice sketch is diagrammatic, with a ball path inside the card."""
    x, y = pos
    sheet = paper(pos, w, h, AMBER, "#4F4230")
    gx, gy = x + w * 0.34, y - h * 0.27
    goal_w, goal_h = w * 0.21, h * 0.41
    goal = bracket(gx - goal_w / 2, gx + goal_w / 2, gy + goal_h, goal_h, AMBER)
    baseline = Line(p(gx - goal_w / 2 - 0.10, gy), p(gx + goal_w / 2 + 0.10, gy),
                    color=AMBER, stroke_width=2.5)
    net = VGroup(*[Line(p(gx - goal_w / 2 + k * goal_w / 4, gy + 0.06),
                        p(gx - goal_w / 2 + k * goal_w / 4, gy + goal_h - 0.06),
                        color=AMBER, stroke_width=1.5, stroke_opacity=0.45) for k in (1, 2, 3)])
    start = p(x - w * 0.38, y - h * 0.22)
    end = p(x + w * 0.40, y + h * 0.26) if miss else p(gx, gy + goal_h * 0.40)
    path = CubicBezier(start, p(x - w * 0.16, y + h * 0.55), p(x + w * 0.15, y + h * 0.35), end)
    trace = DashedVMobject(path.copy().set_stroke(AMBER, width=3), num_dashes=13, dashed_ratio=0.52)
    ball = Dot(end, radius=0.13, color=AMBER)
    return VGroup(sheet, goal, baseline, net, trace, ball), path


def response_tab(pos):
    return paper(pos, 2.28, 0.84, INK, "#788596")


def hook_picture():
    shot, path = goal_sketch((-2.83, -1.60), miss=True)
    shot[0].set_fill("#775D36")
    return portrait(PORTRAIT), portrait(SECOND_PLAYER, other=True), trait_profile(), shot, path


def coaching_note():
    return paper(COACH_NOTE, 2.50, 0.92, GREEN, "#43573C")


class S00Hook(SpokenScene):
    def construct(self):
        player, teammate, traits, miss, path = hook_picture()
        left = response_tab((1.46, -1.68))
        right = response_tab((3.96, -1.68))
        profile_fill = traits[0].get_fill_color()
        traits[0].set_fill("#29475B")
        miss_fill = miss[0].get_fill_color()
        miss[0].set_fill("#4F4230")
        self.add(noticeboard(), player, teammate, traits, miss, left, right)

        self.at("describe lasting tendencies")
        self.play(traits[0].animate.set_fill(profile_fill), run_time=1.35)
        self.at("handle setbacks differently")
        self.play(left.animate.shift(LEFT * 0.46), right.animate.shift(RIGHT * 0.87), run_time=1.47)
        self.at("picture two players")
        replay = miss[-1].copy().move_to(path.get_start())
        trace = miss[-2].copy()
        self.remove(miss[-2], miss[-1])
        self.add(replay)
        self.play(miss[0].animate.set_fill(miss_fill), Create(trace), MoveAlongPath(replay, path), run_time=1.62)
        self.at("the feedback they receive")
        self.play(FadeOut(right, shift=RIGHT * 0.30), FadeOut(left), run_time=0.50)
        coach = coaching_note().rotate(-0.20)
        self.play(GrowFromEdge(coach, RIGHT), run_time=0.88)
        self.at("shape what they do")
        self.play(Rotate(coach, 0.09), run_time=0.56)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Personality: Trait, Social-Cognitive and Classic Views"
    TITLE = "Beliefs, Loops, and Testable Theories"

    def construct(self):
        player, teammate, traits, miss, _ = hook_picture()
        VGroup(player, teammate, traits).shift(DOWN * 0.28)
        coach = coaching_note()
        title = fit_text(self.TITLE, max_w=11.5, size=53, min_size=40, font=TITLE_FONT).move_to(p(0, 2.52))
        lesson = label(self.LESSON, (0, 3.16), size=28, color=INK)
        self.add(noticeboard(), player, teammate, traits, miss, coach)
        self.play(FadeIn(title, shift=UP * 0.10), FadeIn(lesson), run_time=0.78)
        self.wait(1.20)


def loop_card(text, pos, color):
    return note(text, color, pos, w=3.46, h=1.25, size=35)


def triangle_cards():
    return (
        loop_card("Feedback", LOOP_TOP, GREEN),
        loop_card("Confidence", LOOP_LEFT, PURPLE),
        loop_card("Practice", LOOP_RIGHT, AMBER),
    )


def triangle_links():
    return VGroup(
        DoubleArrow(p(-1.16, 0.80), p(-2.89, -0.77), buff=0.03, color=INK, stroke_width=5),
        DoubleArrow(p(1.16, 0.80), p(2.89, -0.77), buff=0.03, color=INK, stroke_width=5),
        DoubleArrow(p(-1.89, -1.54), p(1.89, -1.54), buff=0.03, color=INK, stroke_width=5),
    )


def loop_name():
    return label("Reciprocal determinism", (0, 2.83), size=42)


class S02Loop(SpokenScene):
    def construct(self):
        player, teammate, traits, miss, _ = hook_picture()
        coach = coaching_note()
        praise = loop_card("Coach’s praise", (-0.45, 1.45), GREEN)
        practice = loop_card("Practice", (3.84, -1.15), AMBER)
        confidence = loop_card("Confidence", (-3.84, -1.15), PURPLE)
        self.add(noticeboard(), player, teammate, traits, miss, coach)

        self.at("a coach's praise")
        self.play(FadeOut(VGroup(teammate, traits, miss)), player.animate.move_to(p(-3.84, 1.15)),
                  Transform(coach, praise[0]), run_time=0.72)
        self.play(FadeIn(praise[1]), run_time=0.30)
        shot, path = goal_sketch((3.83, 0.75), 3.92, 1.63)
        shot[-1].move_to(path.get_start())
        self.at("prompt harder practice")
        self.play(FadeOut(player), GrowFromEdge(practice[0], UP), FadeIn(shot), run_time=0.42)
        first = Arrow(p(1.42, 1.20), p(2.83, -0.41), buff=0.04, stroke_width=5, color=GREEN)
        self.play(FadeIn(practice[1]), MoveAlongPath(shot[-1], path), run_time=0.64)
        self.play(FadeOut(shot), run_time=0.23)
        self.play(Create(first), run_time=0.60)
        self.at("build confidence", lead=0.06)
        self.play(GrowFromEdge(confidence[0], RIGHT), run_time=0.51)
        to_belief = Arrow(p(1.94, -0.95), p(-1.95, -0.95), buff=0, color=AMBER, stroke_width=5)
        self.play(Create(to_belief), FadeIn(confidence[1]), run_time=1.28)
        to_action = Arrow(p(-1.95, -1.38), p(1.94, -1.38), buff=0, color=PURPLE, stroke_width=5)
        self.at("shape how the player")
        self.play(Create(to_action), practice[0].animate.set_fill("#79613A"), run_time=1.50)
        self.at("the player practices can")
        back = Arrow(p(3.51, -0.43), p(1.42, 1.43), buff=0.04, stroke_width=5, color=AMBER)
        self.play(FadeOut(first), Create(back), run_time=1.24)
        self.at("the coach's feedback")
        feedback = loop_card("Feedback", (-0.45, 1.45), GREEN)[1]
        self.play(swap(praise[1], feedback, 0.70))
        self.at("beliefs like confidence")
        self.play(confidence[0].animate.set_fill("#776098"), run_time=0.92)
        self.at("actions like practice")
        self.play(practice[0].animate.set_fill("#665333"), run_time=0.70)
        self.at("surroundings like feedback")
        self.play(coach.animate.set_fill("#4F6846"), run_time=0.71)

        final_feedback, final_confidence, final_practice = triangle_cards()
        links = triangle_links()
        self.at("change one another")
        self.play(FadeOut(VGroup(back, to_belief, to_action)), run_time=0.27)
        self.play(Transform(coach, final_feedback[0]), Transform(feedback, final_feedback[1]),
                  Transform(confidence[0], final_confidence[0]), Transform(confidence[1], final_confidence[1]),
                  Transform(practice[0], final_practice[0]), Transform(practice[1], final_practice[1]),
                  run_time=0.75)
        self.play(LaggedStart(*(Create(edge) for edge in links), lag_ratio=0.55), run_time=2.18)
        self.at("that reciprocal determinism")
        self.play(FadeIn(loop_name(), shift=UP * 0.13), run_time=0.82)
        self.finish()


def schematic():
    return scope_tag("Schematic", size=28, color=INK).move_to(p(5.12, -3.03))


def lectern(pos):
    x, y = pos
    sheet = paper(pos, 5.0, 3.36, AMBER, "#4F4230")
    stand = Polygon(p(x-0.86, y+0.32), p(x+0.86, y+0.32),
                    p(x+0.61, y-1.02), p(x-0.61, y-1.02),
                    stroke_color=AMBER, stroke_width=4, fill_color=AMBER, fill_opacity=0.19)
    top = Line(p(x-1.00, y+0.36), p(x+1.00, y+0.36), color=AMBER, stroke_width=8)
    mic = VMobject(stroke_color=AMBER, stroke_width=4).set_points_as_corners([
        p(x+0.45, y+0.53), p(x+0.45, y+0.86), p(x+0.06, y+1.09),
    ])
    button = Dot(p(x+0.06, y+1.09), radius=0.09, color=AMBER)
    return VGroup(sheet, stand, top, mic, button)


def belief_rail():
    base = paper((0, -0.12), 11.0, 4.30, PURPLE, "#443952")
    line = Line(p(-4.12, -0.12), p(4.12, -0.12), color=PURPLE, stroke_width=8)
    ends = VGroup(Dot(line.get_start(), radius=0.12, color=PURPLE),
                  Dot(line.get_end(), radius=0.12, color=PURPLE))
    rail = VGroup(line, ends)
    marker = Dot(p(3.10, -0.12), radius=0.22, color=TEXT, stroke_width=5, stroke_color=PURPLE)
    head = label("Locus of control", (0, 1.28), size=43, color=PURPLE)
    actions = label("My actions", (-3.69, -1.17), size=34)
    outside = label("Outside forces", (3.62, -1.17), size=34)
    return base, rail, marker, head, actions, outside, schematic()


class S03Beliefs(SpokenScene):
    def construct(self):
        feedback, confidence, practice = triangle_cards()
        self.add(noticeboard(), feedback, confidence, practice)
        links, name = triangle_links(), loop_name()
        self.add(links, name)
        large = paper((-3.05, 0.02), 5.39, 4.32, PURPLE, "#443952")
        rail = Line(p(-3.05, -1.38), p(-3.05, 0.89), color=PURPLE, stroke_width=8)
        marker = Dot(p(-3.05, 0.64), radius=0.22, color=TEXT, stroke_color=PURPLE, stroke_width=5)
        self.at("believing you can")
        self.play(FadeOut(VGroup(feedback, practice, links, name, confidence[1])),
                  Transform(confidence[0], large), run_time=0.92)
        shot, _ = goal_sketch((2.93, 0.02), 5.0, 3.36)
        tag = schematic()
        self.at("a specific task")
        self.play(FadeIn(shot, shift=LEFT * 0.26), Create(rail), FadeIn(tag), run_time=0.84)
        self.add(marker)
        head = label("Self-efficacy", (-3.05, 1.54), size=40, color=PURPLE)
        self.at("self efficacy")
        self.play(FadeIn(head), run_time=0.60)
        self.at("trust your shot")
        self.play(shot[0].animate.set_fill("#775D36"), shot[-1].animate.set_fill(TEXT), run_time=0.76)
        self.at("doubt your public speaking")
        podium = lectern((2.93, 0.02))
        self.play(swap(shot, podium, 0.94), marker.animate.move_to(p(-3.05, -0.98)), run_time=1.31)

        base, horizontal, dot, name, actions, outside, _ = belief_rail()
        dot.move_to(p(-3.10, -0.12))
        self.at("how much")
        self.play(FadeOut(VGroup(podium, rail, marker, head)), run_time=0.29)
        self.play(Transform(confidence[0], base), run_time=0.53)
        self.play(Create(horizontal), FadeIn(dot), run_time=0.53)
        self.at("depend on your actions")
        self.play(FadeIn(actions), dot.animate(rate_func=linear).move_to(p(-0.28, -0.12)), run_time=1.34)
        self.at("outside forces")
        self.play(FadeIn(outside), dot.animate(rate_func=linear).move_to(p(3.10, -0.12)), run_time=1.35)
        self.at("locus of control")
        self.play(FadeIn(name), run_time=0.65)
        self.finish()


def self_concept():
    return portrait((-4.09, 0.92)), note("Self-concept", PURPLE, (-4.09, -1.42), 3.48, 1.14, 34)


def freud_page():
    return paper((2.27, 0.14), 6.54, 5.28, INK)


def denial_cover():
    cover = note("Denial", INK, (2.27, -0.38), 4.26, 2.07, 43)
    cover[0].set_fill("#617286")
    return cover


class S04ClassicViews(SpokenScene):
    def construct(self):
        base, rail, dot, name, actions, outside, tag = belief_rail()
        self.add(noticeboard(), base, rail, dot, name, actions, outside, tag)
        player, concept = self_concept()
        self.at("your beliefs about")
        self.play(FadeOut(VGroup(rail, dot, name, actions, outside, tag)), run_time=0.46)
        self.play(Transform(base, concept[0]), FadeIn(player, shift=DOWN * 0.20), run_time=1.17)
        self.at("self concept")
        self.play(FadeIn(concept[1]), run_time=0.76)
        self.play(VGroup(base, concept[1]).animate.shift(UP * 0.28), run_time=0.69)
        page = freud_page()
        proposal = label("Freud’s proposal", (2.27, 1.88), color=INK, size=34)
        childhood = label("Childhood", (2.27, 0.89), size=36)
        drives = label("Inner drives", (2.27, 0.05), size=36)
        conflicts = label("Unconscious conflicts", (2.27, -0.79), size=36)
        self.at("freud looked at", lead=0.62)
        self.play(GrowFromEdge(page, LEFT), run_time=0.60)
        self.play(FadeIn(proposal), FadeIn(childhood, shift=RIGHT * 0.13), run_time=0.52)
        self.at("inner drives")
        self.play(FadeIn(drives, shift=RIGHT * 0.13), run_time=0.62)
        self.at("conflicts outside awareness")
        self.play(FadeIn(conflicts, shift=RIGHT * 0.13), run_time=0.87)
        psychodynamic = note("Psychodynamic view", INK, (2.27, -1.78), 5.18, 0.80, 32)
        psychodynamic[0].set_fill("#53657A")
        self.at("his psychodynamic view")
        self.play(FadeIn(psychodynamic, shift=UP * 0.12), run_time=0.79)

        self.at("he called ways")
        self.play(FadeOut(VGroup(childhood, drives, conflicts, psychodynamic)), run_time=0.43)
        bad_news = note("Bad news", INK, (2.27, -0.38), 3.76, 1.57, 37)
        self.play(FadeIn(bad_news, shift=DOWN * 0.35), run_time=0.85)
        cover = denial_cover()
        self.at("block threatening")
        self.play(FadeOut(bad_news[1]), run_time=0.32)
        self.play(GrowFromEdge(cover[0], UP), FadeOut(bad_news[0]), run_time=0.93)
        defense = note("Defense mechanisms", INK, (2.27, -1.91), 5.18, 0.78, 32)
        defense[0].set_fill("#53657A")
        self.at("defense mechanisms")
        self.play(FadeIn(defense), run_time=0.65)
        self.at("denial means refusing")
        self.play(FadeIn(cover[1]), run_time=0.57)
        self.play(cover[0].animate.set_fill("#708396"), run_time=1.12)
        self.finish()


def self_outline(pos, color):
    head = Circle(radius=0.43, color=color, stroke_width=4, fill_color=color, fill_opacity=0.35).move_to(p(0, 0.49))
    shoulders = ArcBetweenPoints(p(-1.20, -0.90), p(1.20, -0.90), angle=-PI, color=color, stroke_width=4)
    shoulders.close_path().set_fill(color, opacity=0.35)
    return VGroup(head, shoulders).move_to(p(*pos))


def rogers_picture(aligned=False):
    base = paper((0, 0.10), 10.40, 4.92, PURPLE, "#443952")
    title = label("Rogers’s proposal", (0, 2.12), size=35, color=PURPLE)
    real = self_outline((-1.46 if aligned else -2.72, 0.00), TEXT)
    ideal = self_outline((0.12 if aligned else 2.72, 0.00), PURPLE)
    names = VGroup(note("Real self", TEXT, (-2.18 if aligned else -2.74, 1.42), 2.88, 0.69, 34),
                   note("Ideal self", PURPLE, (2.12 if aligned else 2.74, 1.42), 2.88, 0.69, 34))
    acceptance = bracket(-3.68, 3.68, -1.44, -0.48, GREEN)
    accept_label = label("Acceptance", (0, -1.87), size=34, color=GREEN)
    return base, title, real, ideal, names, acceptance, accept_label


class S05Rogers(SpokenScene):
    def construct(self):
        player, concept = self_concept()
        concept.shift(UP * 0.28)
        flap = denial_cover()
        flap[0].set_fill("#708396")
        defense = note("Defense mechanisms", INK, (2.27, -1.91), 5.18, 0.78, 32)
        defense[0].set_fill("#53657A")
        freud = VGroup(freud_page(), flap, label("Freud’s proposal", (2.27, 1.88), color=INK, size=34),
                       defense)
        self.add(noticeboard(), player, concept, freud)
        base, title, real, ideal, names, accept, accept_label = rogers_picture()

        self.at("rogers focused on")
        self.play(FadeOut(freud, shift=RIGHT * 0.55), FadeOut(player),
                  FadeOut(concept[1]), run_time=0.73)
        self.play(Transform(concept[0], base), run_time=1.10)
        self.at("choices and growth")
        self.play(LaggedStart(GrowFromCenter(real), GrowFromCenter(ideal), lag_ratio=0.48), run_time=1.51)
        self.at("humanistic view")
        self.play(FadeIn(title), run_time=0.55)
        self.at("he compared how")
        self.play(LaggedStart(FadeIn(names[0]), FadeIn(names[1]), lag_ratio=0.56), run_time=1.69)
        self.at("a closer match")
        self.play(real.animate.move_to(p(-1.46, 0.00)), ideal.animate.move_to(p(0.12, 0.00)),
                  names[0].animate.shift(RIGHT * 0.56), names[1].animate.shift(LEFT * 0.62), run_time=1.91)
        self.at("people accept you")
        self.play(Create(accept), run_time=1.10)
        self.play(FadeIn(accept_label), run_time=0.66)
        self.finish()


def test_page():
    page = paper((0, -0.16), 11.25, 5.62, INK)
    claim = paper((0, 0.82), 9.90, 1.40, INK, "#293440")
    evidence = paper((0, -1.61), 9.90, 1.38, INK, "#293440")
    claim_label = label("Claim", (-3.80, 0.82), size=35)
    question = label("Evidence against?", (-2.71, -1.61), size=35)
    heading = label("Falsifiability", (-3.75, 2.10), size=38)
    return page, claim, evidence, claim_label, question, heading


def practice_claim():
    return note("Praise", GREEN, (-0.79, 0.82), 2.56, 0.82), note("Practice", AMBER, (2.49, 0.82), 2.82, 0.82)


class S06Test(SpokenScene):
    def construct(self):
        base, title, real, ideal, names, acceptance, accept_label = rogers_picture(aligned=True)
        self.add(noticeboard(), base, title, real, ideal, names, acceptance, accept_label)
        page, claim, evidence, claim_label, question, heading = test_page()

        self.at("how do we test")
        self.play(FadeOut(VGroup(base, title, real, ideal, names, acceptance, accept_label),
                          shift=LEFT * 0.72), run_time=0.82)
        self.play(GrowFromEdge(page, LEFT), run_time=1.44)
        self.at("a scientific explanation", lead=0.45)
        self.play(GrowFromEdge(claim, LEFT), run_time=0.88)
        self.play(FadeIn(claim_label), run_time=0.69)
        self.at("what observation could")
        self.play(FadeIn(evidence, shift=UP * 0.88), run_time=1.20)
        self.play(FadeIn(question), run_time=0.56)
        self.at("called falsifiability")
        original_fill = evidence.get_fill_color()
        self.play(FadeIn(heading, shift=RIGHT * 0.13),
                  evidence.animate.set_fill("#43566B"), run_time=0.94)

        hidden = note("Hidden conflicts", INK, (0.83, 0.82), 4.40, 0.88, 35)
        growth = note("Personal growth", INK, (0.83, 0.82), 4.40, 0.88, 35)
        hidden[0].set_fill("#596C87")
        growth[0].set_fill("#596C87")
        self.at("about hidden conflicts")
        self.play(FadeIn(hidden, shift=UP * 0.18), run_time=0.79)
        self.at("or personal growth")
        self.play(swap(hidden, growth, 0.85))
        self.at("hard to test")
        self.play(FadeOut(growth, shift=DOWN * 0.16), evidence.animate.set_fill(original_fill), run_time=0.82)
        self.at("try a claim about practice")
        praise, practice = practice_claim()
        self.play(FadeIn(praise, shift=RIGHT * 0.32), run_time=0.63)
        self.play(FadeIn(practice, shift=LEFT * 0.32), run_time=0.70)
        self.finish()


def comparison():
    panels = TwoPanel("Praise", "Ordinary feedback", colors=(GREEN, GREEN),
                      width=11.86, gap=0.57, top=1.99, bottom=-2.55, size=37)
    for frame in (panels.left_frame, panels.right_frame):
        frame.set_fill("#354652", opacity=1)
    for heading in (panels.left_head, panels.right_head):
        heading.set_z_index(1)
    pads = VGroup()
    labels = VGroup()
    inserts = VGroup()
    for side in ("left", "right"):
        x = panels.area(side)[0][0]
        pads.add(paper((x, -0.54), 4.47, 2.53, INK, "#35424F"))
        labels.add(label("Practice time", (x, 0.22), size=35, color=AMBER))
        inserts.add(paper((x, -0.77), 3.78, 0.73, AMBER, "#202730"))
    q = question_card(QUESTION, y=2.80, size=43, max_w=11.6, color=TEXT).move_to(p(0, 2.80))
    question_back = paper((0, 2.80), 9.76, 0.97, INK, "#536579")
    return panels, pads, labels, inserts, VGroup(question_back, q)


class S07Predict(SpokenScene):
    def construct(self):
        old = VGroup(*test_page(), *practice_claim())
        self.add(noticeboard(), old)
        panels, pads, labels, inserts, q = comparison()
        self.at("suppose we predict")
        self.play(FadeOut(old), run_time=0.62)
        self.play(GrowFromEdge(panels.left_frame, LEFT), run_time=0.91)
        self.at("after praise than")
        self.play(FadeIn(panels.left_head), run_time=0.54)
        self.play(GrowFromEdge(panels.right_frame, RIGHT), run_time=0.84)
        self.at("ordinary feedback")
        self.play(FadeIn(panels.right_head), run_time=0.58)
        self.at("both sets of players")
        self.play(GrowFromEdge(pads[0], UP), GrowFromEdge(pads[1], UP), run_time=1.43)
        self.at("same chance to practice")
        self.play(GrowFromEdge(inserts[0], LEFT), GrowFromEdge(inserts[1], LEFT), run_time=1.17)
        question_fill = q[0].get_fill_color()
        q[0].set_fill(BOARD)
        self.at("when we compare", lead=0.55)
        self.play(FadeIn(labels), FadeIn(q), run_time=0.68)
        self.at("against the prediction", lead=0)
        self.play(q[0].animate.set_fill(question_fill), rate_func=linear, run_time=1.90)
        self.finish()


class S08Think(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(noticeboard(), *comparison())
        self.wait(float(os.environ.get("KX_DURATION", "4.5")))


def closed_records():
    records = VGroup(*(paper((x, -1.23), 4.47, 0.27, INK, PAPER) for x in (-3.1075, 3.1075)))
    left = label("Praise", (-4.55, 1.28), size=37, color=GREEN).set_z_index(1)
    right = label("Ordinary feedback", (3.87, 1.28), size=37, color=GREEN).set_z_index(1)
    return records, left, right


def result_strip(slot, fraction):
    width = (slot.width - 0.28) * fraction
    x = slot.get_left()[0] + 0.14 + width / 2
    return paper((x, slot.get_y()), width, 0.45, AMBER, AMBER, 0)


class S09Answer(SpokenScene):
    def construct(self):
        panels, pads, labels, inserts, q = comparison()
        self.add(noticeboard(), panels, pads, labels, inserts, q)
        self.at("if the praised players")
        self.play(FadeOut(q, shift=UP * 0.18), rate_func=linear, run_time=0.55)
        fills = VGroup(*(result_strip(slot, 0.77) for slot in inserts))
        tag = schematic()
        self.at("just as long")
        self.play(GrowFromEdge(fills[0], LEFT), GrowFromEdge(fills[1], LEFT), FadeIn(tag), run_time=0.34)
        self.at("or less")
        self.play(Transform(fills[0], result_strip(inserts[0], 0.43)), run_time=0.64)
        self.at("the prediction misses")
        self.play(inserts[0].animate.set_stroke(TEXT, width=4.5), run_time=0.66)
        criterion = note("Praise ≤ ordinary → prediction fails", INK, (0, 2.80), 8.60, 0.93, 36)
        self.at("write that down")
        self.play(FadeIn(criterion), run_time=0.51)
        records, left, right = closed_records()
        self.at("the claim")
        self.play(FadeOut(VGroup(panels.left_frame, panels.right_frame, labels, inserts, fills, tag, criterion)),
                  run_time=0.38)
        self.play(Transform(pads, records), Transform(panels.left_head, left),
                  Transform(panels.right_head, right), run_time=0.80)
        self.finish()


def study_sheet():
    base = paper((0, -0.17), 11.54, 5.75, INK)
    confidence = note("Confidence across tasks", PURPLE, (-2.80, 1.69), 5.11, 0.88, 33)
    performance = note("Job performance", AMBER, (2.80, 1.69), 4.26, 0.88, 33)
    return base, confidence, performance


RULER_HALF_WIDTH = 4.52
RULER_Y = -0.91


def ruler_point(r):
    return p(RULER_HALF_WIDTH * r, RULER_Y)


def correlation_ruler():
    back = paper((0, -1.22), 10.52, 2.89, INK, "#293440")
    axis = Line(ruler_point(-1), ruler_point(1), color=INK, stroke_width=5)
    ticks = VGroup(*(Line(ruler_point(r) + DOWN * 0.19, ruler_point(r) + UP * 0.19,
                         color=INK, stroke_width=3) for r in (-1, 0, 1)))
    values = VGroup(*(M(s, 32).move_to(ruler_point(r) + DOWN * 0.55)
                      for r, s in [(-1, "−1"), (0, "0"), (1, "+1")]))
    head = label("Correlation", (0, -0.14), size=36, color=INK)
    return back, axis, ticks, values, head


def correlation_meaning(text):
    meaning = note(text, INK, (0, -2.17), 7.64, 0.73, 33)
    meaning[0].set_fill("#536579")
    return meaning


class S10WorkStudy(SpokenScene):
    def construct(self):
        records, left, right = closed_records()
        self.add(noticeboard(), records, left, right)
        base, confidence, performance = study_sheet()
        pages = VGroup(
            paper((-0.70, -0.02), 9.92, 4.47, INK, "#4E5967").rotate(0.09),
            paper((0.48, -0.22), 10.50, 4.92, INK, "#44515E").rotate(-0.065),
            paper((0.02, -0.31), 9.91, 4.67, INK, PAPER),
        )
        self.at("confidence across many tasks")
        self.play(FadeOut(VGroup(left, right, records)), run_time=0.38)
        self.play(LaggedStart(*(GrowFromEdge(sheet, DOWN) for sheet in pages), lag_ratio=0.33), run_time=1.31)
        early_conf = label("Confidence across tasks", (-2.16, 1.05), size=34, color=PURPLE)
        self.play(FadeIn(early_conf), run_time=0.72)
        efficacy = note("Generalized self-efficacy", PURPLE, (0, -0.55), 7.73, 1.09, 41)
        efficacy[0].set_fill("#5B4775")
        self.at("generalized self efficacy")
        self.play(FadeIn(efficacy, shift=UP * 0.18), run_time=0.91)
        self.at("relates to job performance")
        early_job = label("Job performance", (2.62, 1.05), size=34, color=AMBER)
        self.play(FadeOut(efficacy), FadeIn(early_job),
                  pages[-1].animate.set_fill("#544B41"), run_time=0.92)
        self.at("combined studies")
        self.play(FadeOut(VGroup(early_conf, early_job)), run_time=0.34)
        self.play(Transform(pages[-1], base), FadeOut(pages[0], shift=RIGHT * 0.54),
                  FadeOut(pages[1], shift=LEFT * 0.42), run_time=0.77)
        meta = label("Meta-analysis", (0, 0.68), size=38)
        self.at("meta analysis")
        self.play(FadeIn(meta), FadeIn(confidence), FadeIn(performance), run_time=0.65)

        back, axis, ticks, values, head = correlation_ruler()
        self.at("they used a", lead=0.36)
        self.play(GrowFromEdge(back, LEFT), run_time=0.67)
        self.at("correlation to describe")
        self.play(Create(axis), FadeIn(head), run_time=0.95)
        self.play(Create(ticks), FadeIn(values[0]), run_time=0.86)
        zero = correlation_meaning("No straight-line link")
        positive = correlation_meaning("Perfect positive link")
        self.at("zero means no straight line")
        self.play(FadeIn(values[1]), run_time=0.53)
        self.play(FadeIn(zero, shift=UP * 0.17), run_time=0.86)
        self.at("at positive one")
        self.play(FadeIn(values[2]), FadeOut(zero), run_time=0.68)
        self.at("the two scores rise")
        self.play(FadeIn(positive, shift=UP * 0.27), run_time=1.58)
        self.finish()


def workplace():
    return note("Workplace conditions", GREEN, (0, -0.53), 5.40, 1.08, 34)


class S11ReadLink(SpokenScene):
    def construct(self):
        base, confidence, performance = study_sheet()
        meta = label("Meta-analysis", (0, 0.68), size=38)
        back, axis, ticks, values, head = correlation_ruler()
        ideal = correlation_meaning("Perfect positive link")
        self.add(noticeboard(), base, confidence, performance, meta, back, axis, ticks, values, head, ideal)

        corrected = correlation_meaning("Corrected for measurement error")
        self.at("corrected for measurement error")
        self.play(swap(ideal, corrected, 1.17))
        self.at("in both measures")
        self.play(confidence[0].animate.set_fill("#5A4776"), performance[0].animate.set_fill("#655332"),
                  run_time=0.84)
        estimate = label("Estimated correlation", (0, -0.14), size=36, color=INK)
        result = Dot(ruler_point(0.23), radius=0.15, color=TEXT, stroke_color=BLUE, stroke_width=4)
        reading = M("+0.23", 32, color=TEXT).move_to(ruler_point(0.23) + DOWN * 0.55)
        self.at("the estimate was")
        self.play(swap(head, estimate, 0.76), FadeOut(corrected))
        self.at("positive 0")
        self.play(GrowFromCenter(result), run_time=0.59)
        self.play(FadeIn(reading), run_time=0.63)
        span = bracket(ruler_point(0.23)[0], ruler_point(1)[0], -0.51, 0.24, color=BLUE).set_stroke(width=10)
        self.at("well short of a perfect link")
        self.play(Create(span), run_time=1.28)

        self.at("workplace conditions", lead=0.62)
        self.play(FadeOut(VGroup(back, axis, ticks, values, estimate, result, reading, span, meta),
                          shift=DOWN * 0.25), run_time=0.45)
        context = workplace()
        self.play(FadeIn(context), run_time=0.55)
        start, end = p(2.52, 0.98), p(-2.51, 0.98)
        path = CubicBezier(start, p(1.98, 0.45), p(-1.89, 0.45), end).set_stroke(INK, width=4)
        dashed = DashedVMobject(path, num_dashes=12, dashed_ratio=0.52)
        tip = ArrowTriangleFilledTip(length=0.21, color=INK)
        tip.shift(end - tip.get_tip_point())
        tip.rotate(2.30, about_point=end)
        arrow = VGroup(dashed, tip)
        self.at("doing well")
        self.play(performance[0].animate.set_fill("#8E713A"), run_time=0.58)
        self.at("can build confidence")
        self.play(Create(dashed), confidence[0].animate.set_fill("#795D9D"), run_time=1.26)
        self.play(FadeIn(tip), run_time=0.23)
        self.at("cannot tell us which")
        self.play(FadeOut(arrow, shift=DOWN * 0.22), confidence[0].animate.set_fill(study_sheet()[1][0].get_fill_color()),
                  performance[0].animate.set_fill(study_sheet()[2][0].get_fill_color()), run_time=1.25)
        self.finish()


class S12Return(SpokenScene):
    def construct(self):
        base, confidence, performance = study_sheet()
        context = workplace()
        player, teammate, traits, _, _ = hook_picture()
        self.add(noticeboard().set_z_index(-2), base, confidence, performance, context)
        self.at("similar trait scores")
        self.play(FadeOut(VGroup(confidence, performance, context)), run_time=0.39)
        self.add(VGroup(player, teammate, traits).set_z_index(-1))
        self.play(FadeOut(base, shift=DOWN * 0.42), run_time=0.78)
        feedback = note("Feedback", GREEN, (-3.93, -0.88), 3.04, 1.10, 34)
        beliefs = note("Beliefs", PURPLE, (0, -0.88), 3.04, 1.10, 34)
        practice = note("Practice", AMBER, (3.93, -0.88), 3.04, 1.10, 34)
        self.at("different feedback")
        self.play(FadeIn(feedback, shift=RIGHT * 0.34), run_time=0.62)
        self.at("and beliefs")
        self.play(FadeIn(beliefs, shift=UP * 0.35), run_time=0.61)
        arrow1 = Arrow(p(-2.29, -0.88), p(-1.64, -0.88), buff=0, color=INK, stroke_width=5)
        arrow2 = Arrow(p(1.64, -0.88), p(2.29, -0.88), buff=0, color=INK, stroke_width=5)
        self.at("shape what the players")
        self.play(FadeIn(practice, shift=LEFT * 0.27), run_time=0.55)
        self.play(LaggedStart(Create(arrow1), Create(arrow2), lag_ratio=0.60), run_time=0.87)
        blank = paper((0, -2.50), 10.94, 1.21, INK, "#303B48")
        blank_label = label("Evidence against?", (-3.14, -2.50), size=35)
        self.at("looking for evidence")
        self.play(FadeIn(blank, shift=UP * 0.50), run_time=0.77)
        self.play(FadeIn(blank_label), run_time=0.55)
        self.finish()


class S13End(EndCard):
    LINE = "Test personality claims with observations that could prove them wrong."
