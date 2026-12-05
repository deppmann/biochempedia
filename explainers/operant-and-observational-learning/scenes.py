"""Operant conditioning, illustrated on a shared behavior track.

TEAL: voluntary actions and cumulative responses. GREEN: increasing behavior.
RED: decreasing behavior and unpleasant stimuli. GOLD: rewards or valued
privileges. BLUE: timing and schedule rules. PURPLE: biological constraints.
GREY: neutral references and diagram structure.
"""

from bisect import bisect_right
from itertools import accumulate

import numpy as np
from bp_parts import *
from bp_style import EndCard


PURPLE = "#A888E0"
PANEL = "#293746"
WELL = "#192633"
TEAL_PANEL = "#233b44"
BLUE_PANEL = "#27394c"
GREEN_WELL = "#294536"
RED_WELL = "#4b2d34"
STAGE_X, SLOT_X, METER_X = -4.21, 0.40, 4.59
PAIR_X = (-3.26, 3.26)
PAUSE_S = 4.5


def point(x, y):
    return np.array([x, y, 0.0])


def label(words, x, y, size=32, color=TEXT):
    return T(words, size, color, weight=MEDIUM, line_spacing=0.82).move_to(point(x, y))


def panel(w, h, x=0, y=0, color=GREY, fill=PANEL, radius=0.2, stroke=2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=radius, stroke_color=color,
        stroke_width=stroke, fill_color=fill, fill_opacity=1,
    ).move_to(point(x, y))


def path(coords, color=TEAL, width=5):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [point(x, y) for x, y in coords]
    )


def arrow(x0, x1, y=0, color=BLUE):
    return Arrow(point(x0, y), point(x1, y), buff=0, stroke_width=5,
                 max_tip_length_to_length_ratio=0.27, color=color)


def badge(words, x, y, color=TEXT, size=30):
    return boxed_label(words, color, size=size, pad=0.20, fill_opacity=0.13).move_to(point(x, y))


def belt(closed=False):
    """The same seat-belt parts are used in the hook, classification and return."""
    housing = panel(1.54, 1.38, 0, -0.62, TEAL, "#28505a", 0.24, 4)
    latch = panel(1.13, 0.27, 0, -0.41, TEAL, WELL, 0.09, 2)
    release = panel(0.76, 0.29, 0, -0.81, TEAL, "#397783", 0.08, 0)
    lower = panel(0.56, 0.62, 0, -1.48, TEAL, "#28505a", 0.07, 0)
    tongue = panel(0.93, 0.60, 0, 0.33, TEAL, "#91bdbf", 0.14, 3)
    hole = panel(0.52, 0.20, 0, 0.32, WELL, WELL, 0.07, 0)
    upper = panel(0.58, 0.94, 0, 1.00, TEAL, "#397783", 0.11, 2)
    clasp = VGroup(tongue, hole, upper)
    if closed:
        clasp.shift(DOWN * 0.64)
    base = VGroup(lower, housing, latch, release)
    icon = VGroup(clasp, base).shift(point(STAGE_X - 0.34, 0.12))
    icon.clasp = clasp
    return icon


def chime():
    center = point(STAGE_X + 0.21, 0.49)
    return VGroup(*[
        AnnularSector(inner_radius=r, outer_radius=r + 0.13,
                      start_angle=-0.96, angle=1.92, arc_center=center,
                      color=RED, stroke_width=0, fill_opacity=0.94)
        for r in (0.35, 0.70, 1.05, 1.40)
    ])


def chime_label():
    return label("buzzing chime", STAGE_X, 1.98, color=RED)


def meter(value=0):
    """Qualitative frequency meter with a single tracker for fill and pointer."""
    tracker = ValueTracker(value)
    x = METER_X
    neutral_y, extent = 0.04, 1.67
    back = panel(3.48, 4.94, x, 0.05, GREY, PANEL)
    up = panel(0.92, extent, x - 0.83, neutral_y + extent / 2 + 0.035, GREEN, GREEN_WELL, 0.12, 0)
    down = panel(0.92, extent, x - 0.83, neutral_y - extent / 2 - 0.035, RED, RED_WELL, 0.12, 0)
    mid = Line(point(x - 1.36, neutral_y), point(x - 0.30, neutral_y), color=GREY, stroke_width=3)
    up_arrow = Arrow(point(x + 0.65, 0.45), point(x + 0.65, 1.12), buff=0, color=GREEN, stroke_width=6)
    down_arrow = Arrow(point(x + 0.65, -0.38), point(x + 0.65, -1.05), buff=0, color=RED, stroke_width=6)

    def marker():
        v = tracker.get_value()
        y = neutral_y + v * extent
        col = GREEN if v > 0.01 else RED if v < -0.01 else GREY
        fill = Rectangle(width=0.73, height=max(0.035, abs(y - neutral_y)), stroke_width=0,
                         fill_color=col, fill_opacity=0.80).move_to(point(x - 0.83, (y + neutral_y) / 2))
        tip = Polygon(point(x - 1.23, y), point(x - 1.54, y + 0.13), point(x - 1.54, y - 0.13),
                      stroke_width=0, fill_color=TEXT, fill_opacity=1)
        return VGroup(fill, tip)

    diagram = VGroup(back, up, down, mid, up_arrow, down_arrow, always_redraw(marker))
    diagram.title = label("Action frequency", x, 2.04, size=28)
    diagram.more = label("more often", x + 0.65, 1.48, size=29, color=GREEN)
    diagram.less = label("less often", x + 0.65, -1.44, size=29, color=RED)
    diagram.tracker = tracker
    return diagram


def track(value=0):
    stage = panel(4.40, 4.94, STAGE_X, 0.05, TEAL, TEAL_PANEL)
    slot = panel(3.12, 4.94, SLOT_X, 0.05, GREY, PANEL)
    links = VGroup(arrow(-1.91, -1.24), arrow(2.07, 2.74))
    frequency = meter(value)
    return stage, slot, links, frequency


def signs(with_words=False):
    if with_words:
        return VGroup(badge("+  Add", SLOT_X, 0.70, TEXT), badge("−  Remove", SLOT_X, -0.70, TEXT))
    return VGroup(badge("+", SLOT_X, 0.70), badge("−", SLOT_X, -0.70))


def title_line(words, size=36, color=TEXT):
    return fit_text(words, max_w=12.1, size=size, min_size=28, color=color).move_to(point(0, 3.13))


def report_icon():
    sheet = panel(1.85, 2.62, STAGE_X, 0.18, TEAL, "#376975", 0.15, 3)
    rules = VGroup(*[
        Line(point(STAGE_X - 0.56, y), point(STAGE_X + x, y), color=TEAL, stroke_width=5)
        for y, x in [(0.73, 0.56), (0.35, 0.56), (-0.03, 0.08)]
    ])
    return VGroup(sheet, rules, path([(STAGE_X + 0.14, -0.53), (STAGE_X + 0.32, -0.71),
                                      (STAGE_X + 0.61, -0.38)], TEXT, 5))


def track_icon():
    lanes = VGroup(*[
        RoundedRectangle(width=w, height=h, corner_radius=h / 2.05, stroke_color=TEAL,
                         stroke_width=6, fill_color="#376975", fill_opacity=0.26)
        for w, h in [(3.20, 2.15), (2.67, 1.63), (2.14, 1.11)]
    ])
    return lanes.move_to(point(STAGE_X, 0.22))


def phone_icon(x, y, size=1.0, color=GOLD):
    shell = panel(0.77, 1.28, 0, 0, color, WELL, 0.15, 4)
    screen = panel(0.55, 0.81, 0, 0.06, color, color, 0.07, 0)
    key = Dot(point(0, -0.47), radius=0.05, color=color)
    return VGroup(shell, screen, key).scale(size).move_to(point(x, y))


def clock(x, y, radius=0.42, minute=0.6):
    c = point(x, y)
    face = Circle(radius, stroke_width=4, color=BLUE, fill_color=WELL, fill_opacity=1).move_to(c)
    short = Line(c, c + point(-0.31, 0.10) * radius, color=BLUE, stroke_width=5)
    long = Line(c, c + point(np.sin(minute), np.cos(minute)) * radius * 0.72, color=BLUE, stroke_width=5)
    g = VGroup(face, short, long)
    g.hand, g.pivot = long, c
    return g


def chime_case_icon():
    icon = belt()
    waves = chime()
    g = VGroup(icon, waves)
    g.clasp, g.waves = icon.clasp, waves
    return g


def matrix():
    cells = VGroup(*[
        panel(2.02, 1.74, x, y, col, fill, 0.13)
        for y, col, fill in [(0.93, GREEN, GREEN_WELL), (-0.93, RED, RED_WELL)]
        for x in (-0.67, 1.47)
    ])
    symbols = VGroup(label("+", -0.67, 2.13, color=TEXT), label("−", 1.47, 2.13, color=TEXT))
    return VGroup(cells, symbols), cells


def star(radius=0.20):
    return Star(n=5, outer_radius=radius, inner_radius=radius * 0.49,
                stroke_width=0, fill_color=GOLD, fill_opacity=1)


class S00Hook(SpokenScene):
    def construct(self):
        stage, slot, links, frequency = track()
        clasp, waves = belt(), chime()
        question = label("?", METER_X + 0.65, 0.05, 65, TEXT)
        self.add(stage, slot, links, frequency, clasp, question, scope_tag())
        self.at("why does stopping")
        self.play(stage.animate.set_fill("#4d323a"), FadeIn(waves), run_time=1.30)
        self.at("a sharp seat belt")
        sound = chime_label()
        self.play(stage.animate.set_fill("#633b44"), FadeIn(sound), run_time=0.78)
        self.at("chime beeps as soon")
        echo = chime().scale(0.68, about_point=point(STAGE_X + 0.21, 0.49)).set_opacity(0)
        self.add(echo)
        self.play(echo.animate.scale(1.48, about_point=point(STAGE_X + 0.21, 0.49)).set_opacity(0.85),
                  stage.animate.set_fill("#4d323a"), run_time=1.22)
        self.remove(echo)
        self.at("click the buckle")
        self.play(clasp.clasp.animate.shift(DOWN * 0.64), run_time=0.64)
        self.at("noise stops")
        minus = badge("−", SLOT_X, -0.70, RED, 34)
        self.play(FadeOut(sound), FadeIn(minus), FadeOut(waves, shift=RIGHT * 0.52),
                  stage.animate.set_fill(TEAL_PANEL), run_time=0.88)
        self.at("nothing pleasant was added")
        self.play(Indicate(minus, color=RED, scale_factor=1.08), run_time=1.23)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Operant Conditioning and Observational Learning"
    TITLE = "Operant Conditioning: Consequences and Timing"

    def construct(self):
        stage, slot, links, frequency = track()
        self.add(stage, slot, links, frequency, belt(closed=True), scope_tag(),
                 label("?", METER_X + 0.65, 0.05, 65), badge("−", SLOT_X, -0.70, RED, 34))
        title = fit_text(self.TITLE, max_w=12, size=44, min_size=32, font=TITLE_FONT).move_to(point(0, 3.14))
        self.play(FadeIn(title), run_time=0.27)
        self.wait(1.43)
        self.play(FadeOut(title), run_time=0.27)


class S02OperantTwoQuestions(SpokenScene):
    def construct(self):
        stage, slot, links, frequency = track()
        clasp, removed = belt(closed=True), badge("−", SLOT_X, -0.70, RED, 34)
        question = label("?", METER_X + 0.65, 0.05, 65)
        self.add(stage, slot, links, frequency, clasp, removed, question, scope_tag())
        self.at("operant conditioning")
        heading = title_line("Operant conditioning", 42)
        self.play(FadeIn(heading), run_time=0.70)
        self.at("consequences after a voluntary action")
        voluntary = label("Voluntary action", STAGE_X, 2.00, color=TEAL)
        consequence = label("Consequence", SLOT_X, 2.00)
        self.play(stage.animate.set_stroke(TEAL, width=4), FadeIn(voluntary), run_time=1.1)
        self.play(Indicate(links[0], color=BLUE, scale_factor=1.03), FadeIn(consequence),
                  slot.animate.set_fill("#3b4f62"), run_time=1.40)
        self.at("change how likely")
        self.play(Indicate(links[1], color=BLUE, scale_factor=1.04),
                  frequency[0].animate.set_fill("#3b4f62"), run_time=1.30)
        self.at("two questions sort")
        self.play(FadeOut(heading), FadeOut(question), FadeIn(frequency.title), run_time=0.74)
        self.at("does behavior rise")
        self.play(frequency.tracker.animate.set_value(0.62), FadeIn(frequency.more), run_time=0.83)
        self.at("or fall")
        self.play(frequency.tracker.animate.set_value(-0.62), FadeIn(frequency.less), run_time=1.03)
        self.at("was something added")
        added = badge("+", SLOT_X, 0.70, size=34)
        self.play(FadeIn(added), frequency.tracker.animate.set_value(0),
                  frequency[0].animate.set_fill(PANEL), slot.animate.set_fill(PANEL), run_time=0.78)
        self.at("or removed")
        self.play(Indicate(removed, color=RED, scale_factor=1.08),
                  slot.animate.set_fill("#3d4e5c"), run_time=0.92)
        self.at("positive means adding")
        add_words, remove_words = signs(with_words=True)
        positive = label("Positive", SLOT_X, 1.27, size=28)
        negative = label("Negative", SLOT_X, -0.04, size=28)
        self.play(swap(added, add_words, run_time=0.63), FadeIn(positive),
                  slot.animate.set_fill(PANEL), run_time=0.68)
        self.at("negative means removing")
        self.play(swap(removed, remove_words, run_time=0.67), FadeIn(negative), run_time=0.70)
        self.at("good or bad", lead=0.25)
        good_bad = label("not good / bad", SLOT_X, -1.67, size=28, color=RED)
        self.play(FadeIn(good_bad), run_time=0.33)
        self.wait(0.67)
        self.play(FadeOut(good_bad), run_time=0.40)
        self.finish()


class S03FourConsequences(SpokenScene):
    def construct(self):
        stage, slot, links, frequency = track()
        clasp = belt(closed=True)
        add_words, remove_words = signs(with_words=True)
        positive = label("Positive", SLOT_X, 1.27, size=28)
        negative = label("Negative", SLOT_X, -0.04, size=28)
        voluntary = label("Voluntary action", STAGE_X, 2.00, color=TEAL)
        consequence = label("Consequence", SLOT_X, 2.00)
        self.add(stage, slot, links, frequency, frequency.title, frequency.more, frequency.less,
                 clasp, voluntary, consequence, add_words, remove_words, positive, negative, scope_tag())
        grid, cells = matrix()
        self.at("reinforcement makes")
        self.play(FadeOut(VGroup(slot, links, add_words, remove_words, positive, negative, consequence)),
                  run_time=0.38)
        self.play(FadeIn(grid), run_time=0.72)
        self.at("more frequent")
        heading = title_line("Reinforcement increases behavior", color=GREEN)
        self.play(frequency.tracker.animate.set_value(0.70), FadeIn(heading), run_time=1.30)

        self.at("praise that increases")
        icon = report_icon()
        action = label("Clean report", STAGE_X, 2.00, color=TEAL)
        self.play(FadeOut(clasp), swap(voluntary, action, run_time=0.49), run_time=0.49)
        self.play(FadeIn(icon), cells[0].animate.set_stroke(GREEN, width=5).set_fill("#3d6149"), run_time=0.48)
        reward = label("Praise", -0.67, 0.93, 29, GOLD)
        self.play(FadeIn(reward, shift=RIGHT * 0.28), frequency.tracker.animate.set_value(0.91), run_time=0.83)
        self.at("is positive reinforcement")
        kind = title_line("Positive reinforcement", color=GREEN)
        self.play(swap(heading, kind, run_time=0.72), run_time=0.72)

        self.at("silencing the annoying chime")
        chime_icon = chime_case_icon()
        buckling = label("Buckling", STAGE_X, 2.00, color=TEAL)
        self.play(FadeOut(icon), FadeOut(kind), FadeOut(reward),
                  cells[0].animate.set_stroke(GREEN, width=2).set_fill(GREEN_WELL),
                  frequency.tracker.animate.set_value(0), swap(action, buckling, run_time=0.49), run_time=0.49)
        self.play(FadeIn(chime_icon), cells[1].animate.set_stroke(GREEN, width=5).set_fill("#3d6149"), run_time=0.40)
        self.play(chime_icon.clasp.animate.shift(DOWN * 0.64),
                  FadeOut(chime_icon.waves, shift=RIGHT * 0.50), run_time=0.58)
        self.at("strengthens buckling")
        self.play(frequency.tracker.animate.set_value(0.91), run_time=0.88)
        self.at("through negative reinforcement")
        neg_kind = title_line("Negative reinforcement", color=GREEN)
        self.play(FadeIn(neg_kind), run_time=0.82)

        self.at("punishment makes behavior")
        punishment = title_line("Punishment decreases behavior", color=RED)
        self.play(swap(neg_kind, punishment, run_time=0.85), FadeOut(chime_icon), FadeOut(buckling),
                  frequency.tracker.animate.set_value(0), cells[1].animate.set_stroke(GREEN, width=2).set_fill(GREEN_WELL), run_time=0.85)
        self.at("less frequent")
        self.play(frequency.tracker.animate.set_value(-0.72), run_time=1.25)

        self.at("extra laps that curb")
        lanes = track_icon()
        drill = label("Skipped drill", STAGE_X, 2.00, color=TEAL)
        self.play(FadeIn(drill), run_time=0.38)
        self.play(FadeIn(lanes), cells[2].animate.set_stroke(RED, width=5).set_fill("#643939"), run_time=0.40)
        extra = label("Extra lap", -0.67, -0.93, 28, RED)
        self.play(FadeIn(extra, shift=RIGHT * 0.24), frequency.tracker.animate.set_value(-0.91), run_time=0.55)
        self.at("are positive punishment")
        pos_penalty = title_line("Positive punishment", color=RED)
        self.play(swap(punishment, pos_penalty, run_time=0.78), run_time=0.78)

        self.at("lost phone privileges")
        late = label("Late arrival", STAGE_X, 2.00, color=TEAL)
        late_clock = clock(STAGE_X, 0.10, 1.32, minute=1.35)
        phone = phone_icon(1.30, -0.93, 0.76)
        self.play(FadeOut(lanes), FadeOut(pos_penalty), FadeOut(extra),
                  cells[2].animate.set_stroke(RED, width=2).set_fill(RED_WELL),
                  frequency.tracker.animate.set_value(0), swap(drill, late, run_time=0.50), run_time=0.50)
        self.play(FadeIn(late_clock), FadeIn(phone), cells[3].animate.set_stroke(RED, width=5).set_fill("#643939"), run_time=0.49)
        self.at("curb lateness")
        self.play(FadeOut(phone, shift=RIGHT * 0.45), frequency.tracker.animate.set_value(-0.91), run_time=0.81)
        self.at("are negative punishment")
        neg_penalty = title_line("Negative punishment", color=RED)
        self.play(FadeIn(neg_penalty), run_time=0.79)
        self.finish()


def tennis_player(x, y, arm_up=False):
    """The player, arm and racket at a common scale for all three steps."""
    shoulder = point(0.10, 0.45)
    wrist = point(0.47, 1.06) if arm_up else point(0.64, 0.32)
    head = Circle(0.20, color=TEAL, stroke_width=4,
                  fill_color=TEAL, fill_opacity=0.66).move_to(point(0, 0.89))
    torso = path([(0.05, 0.58), (-0.06, 0.08), (-0.40, -0.62)], TEAL, 9)
    leg = path([(-0.06, 0.08), (0.27, -0.33), (0.45, -0.62)], TEAL, 8)
    free_arm = path([(0.05, 0.48), (-0.36, 0.30), (-0.50, 0.65)], TEAL, 7)
    racket_arm = Line(shoulder, wrist, color=TEAL, stroke_width=7)
    racket_end = wrist + (point(0.10, 0.42) if arm_up else point(0.36, 0.25))
    handle = Line(wrist, racket_end, color=TEXT, stroke_width=5)
    racket = Ellipse(width=0.41, height=0.67, color=TEXT, stroke_width=3).rotate(-0.34)
    racket.move_to(racket_end + point(0.08, 0.20))
    return VGroup(head, torso, leg, free_arm, racket_arm, handle, racket).shift(point(x, y))


PAD_X = (-4.17, 0, 4.17)
PRAISE_Y = 2.12


def shaping_stage():
    court = panel(12.77, 5.25, 0, -0.03, TEAL, TEAL_PANEL)
    pads = VGroup(*[
        panel(3.24, 0.64, x, -1.47, TEAL, "#468896", 0.16, 3)
        for x in PAD_X
    ])
    links = VGroup(arrow(-2.39, -1.80, -1.47, TEAL), arrow(1.80, 2.39, -1.47, TEAL))
    target = VGroup(Circle(0.70, color=TEAL, stroke_width=4),
                    Circle(0.41, color=TEAL, stroke_width=4),
                    Dot(radius=0.13, color=TEAL)).move_to(point(PAD_X[2], 0.42))
    return court, pads, links, target


class S04Shaping(SpokenScene):
    def construct(self):
        stage, _, _, frequency = track(-0.91)
        grid, cells = matrix()
        cells[3].set_stroke(RED, width=5).set_fill("#643939")
        previous = VGroup(grid, frequency, frequency.title, frequency.more, frequency.less,
                          clock(STAGE_X, 0.10, 1.32, minute=1.35), label("Late arrival", STAGE_X, 2.00, color=TEAL),
                          title_line("Negative punishment", color=RED))
        self.add(stage, previous, scope_tag())
        court, pads, links, target = shaping_stage()
        goal = label("Full serve", PAD_X[2], -2.08, color=TEAL)
        self.at("you cannot reward")
        self.play(FadeOut(previous), ReplacementTransform(stage, court), run_time=0.58)
        self.play(Create(target), run_time=0.50)
        self.at("full serve before")
        player = tennis_player(PAD_X[0], -0.50)
        ball = Dot(point(PAD_X[0] - 0.50, 0.23), radius=0.13, color=GOLD)
        self.play(FadeIn(goal), FadeIn(player), FadeIn(ball),
                  Indicate(target, color=TEAL, scale_factor=1.12), run_time=1.25)
        self.at("shaping reinforces")
        heading = title_line("Shaping", 42)
        self.play(FadeIn(heading), GrowFromCenter(pads[0]), run_time=1.36)
        self.at("closer steps toward")
        self.play(LaggedStart(Create(links[0]), GrowFromCenter(pads[1]),
                              Create(links[1]), GrowFromCenter(pads[2]), lag_ratio=0.40), run_time=1.91)
        self.at("a tennis coach praises")
        self.play(Indicate(ball, color=GOLD, scale_factor=1.23), run_time=0.52)
        self.at("a clean ball toss")
        self.play(MoveAlongPath(ball, ArcBetweenPoints(ball.get_center(), point(PAD_X[0] - 0.10, 0.86),
                                                      angle=-2.18)), run_time=1.03)
        toss = label("Ball toss", PAD_X[0], -2.08, color=TEAL)
        praise = badge("Praise", PAD_X[0], PRAISE_Y, GOLD, 32)
        self.play(FadeIn(toss), FadeIn(praise, shift=DOWN * 0.16),
                  pads[0].animate.set_stroke(GREEN, width=5).set_fill(GREEN_WELL), run_time=0.70)
        self.at("once one step holds")
        self.play(MoveAlongPath(ball, ArcBetweenPoints(ball.get_center(), point(PAD_X[0] - 0.50, 0.23),
                                                      angle=0.60)), run_time=1.0)
        self.at("the coach rewards only")
        next_step = RIGHT * (PAD_X[1] - PAD_X[0])
        self.play(praise.animate.shift(next_step), player.animate.shift(next_step),
                  ball.animate.shift(next_step),
                  pads[0].animate.set_stroke(TEAL, width=3).set_fill("#468896"),
                  pads[1].animate.set_stroke(GREEN, width=5).set_fill(GREEN_WELL),
                  run_time=1.42)
        self.at("closer step toward")
        raised = tennis_player(PAD_X[1], -0.50, arm_up=True)
        self.play(Transform(player, raised), ball.animate.shift(UP * 0.92),
                  Indicate(target, color=TEAL, scale_factor=1.09), run_time=1.30)
        self.finish()


def action_strip():
    strip = panel(12.77, 3.85, 0, -0.10, TEAL, TEAL_PANEL)
    xs = np.linspace(-5.80, 5.80, 16)
    rail = Line(point(-6.03, -1.32), point(6.03, -1.32), color=GREY, stroke_width=3)
    ticks = VGroup(*[
        panel(0.51, 1.44, x, -0.52, TEAL, "#397783", 0.11, 2) for x in xs
    ])
    rewards = VGroup(*[star(0.34).move_to(point(xs[i], 0.78)) for i in (2, 6, 9, 14)])
    return strip, rail, ticks, rewards


def large_graph(ceiling=54):
    backing = panel(12.76, 5.95, 0, -0.03, GREY, PANEL)
    axes = Plot(box=(-5.91, 6.02, -2.30, 2.13), xr=(0, 62), yr=(0, ceiling),
                xlabel="time", ylabel="total responses", label_size=30, color=TEXT)
    return backing, axes


def timing_icons():
    return clock(2.44, 1.72, 0.44), VGroup(*[
        Line(point(x, 1.30), point(x, 1.72), color=TEAL, stroke_width=7)
        for x in (-3.36, -3.10, -2.84, -2.58, -2.32)
    ])


class S05SchedulesAndGuidingIdea(SpokenScene):
    def construct(self):
        court, pads, links, target = shaping_stage()
        pads[0].set_stroke(TEAL, width=3)
        pads[1].set_stroke(GREEN, width=5).set_fill(GREEN_WELL)
        last_step = VGroup(court, pads, links, target, title_line("Shaping", 42),
                           label("Full serve", PAD_X[2], -2.08, color=TEAL),
                           label("Ball toss", PAD_X[0], -2.08, color=TEAL),
                           tennis_player(PAD_X[1], -0.50, arm_up=True),
                           badge("Praise", PAD_X[1], PRAISE_Y, GOLD, 32),
                           Dot(point(PAD_X[1] - 0.50, 1.15), radius=0.13, color=GOLD))
        self.add(last_step, scope_tag())
        strip, rail, ticks, rewards = action_strip()
        self.at("in daily life")
        self.play(FadeOut(last_step), run_time=0.37)
        self.play(FadeIn(strip), Create(rail), run_time=0.53)
        self.at("rewards rarely follow")
        self.play(LaggedStart(*[GrowFromCenter(t) for t in ticks[:8]], lag_ratio=0.26), run_time=1.44)
        self.play(FadeIn(rewards[0], shift=DOWN * 0.20), run_time=0.44)
        self.at("a reinforcement schedule")
        heading = title_line("Reinforcement schedule", 42)
        self.play(FadeIn(heading), FadeIn(rewards[1], shift=DOWN * 0.20), run_time=0.65)
        self.at("sets which actions earn")
        self.play(LaggedStart(*[GrowFromCenter(t) for t in ticks[8:]], lag_ratio=0.25), run_time=1.43)
        self.play(FadeIn(rewards[2], shift=DOWN * 0.20), FadeIn(rewards[3], shift=DOWN * 0.20), run_time=0.57)
        self.at("consequences and their timing")
        connect = VGroup(*[
            Line(point(r.get_x(), 0.24), point(r.get_x(), 0.47), color=GOLD, stroke_width=6)
            for r in rewards
        ])
        self.play(Create(connect),
                  LaggedStart(*[ticks[i].animate.set_fill("#697c53") for i in (2, 6, 9, 14)], lag_ratio=0.26),
                  run_time=2.57)
        self.at("within biological limits", lead=0.46)
        bounds = label("Biological limits", 0, -2.63, 34, PURPLE)
        self.play(FadeIn(bounds), run_time=0.33)
        self.wait(1.53)
        self.play(FadeOut(bounds), run_time=0.27)
        backing, axes = large_graph()
        self.play(FadeOut(VGroup(rail, ticks, rewards, connect, heading)),
                  ReplacementTransform(strip, backing), run_time=0.65)
        self.play(Create(axes.axes), run_time=0.60)
        self.play(FadeIn(axes.xlabel), FadeIn(axes.ylabel), run_time=0.30)
        self.at("ratio rules count")
        dial_face, counted = timing_icons()
        count_words = badge("Ratio  ·  Count", -2.82, 0.74, BLUE, 32)
        time_words = badge("Interval  ·  Time", 2.44, 0.74, BLUE, 32)
        self.play(LaggedStart(*[GrowFromCenter(t) for t in counted], lag_ratio=0.20), run_time=0.83)
        self.play(FadeIn(count_words), run_time=0.45)
        self.at("interval rules track time")
        self.play(FadeIn(dial_face), run_time=0.35)
        self.play(Rotate(dial_face.hand, -1.55, about_point=dial_face.pivot),
                  FadeIn(time_words), run_time=1.38)
        self.at("fixed rules stay constant")
        fixed = badge("Fixed  ·  Set", -2.82, -0.46, GOLD, 32)
        self.play(FadeIn(fixed), run_time=0.54)
        self.play(Indicate(counted, color=TEAL, scale_factor=1.14), run_time=1.02)
        self.at("variable rules shift unpredictably")
        variable = badge("Variable  ·  Unpredictable", 2.44, -0.46, GOLD, 32)
        self.play(FadeIn(variable), Rotate(dial_face.hand, -2.35, about_point=dial_face.pivot), run_time=1.52)
        self.at("around an average")
        self.play(FadeOut(VGroup(dial_face, counted, count_words, time_words, fixed, variable)), run_time=0.76)
        self.finish()


def comparison(left, right, ceiling=76):
    """The plotting area stays registered through ratio, prediction and reveal."""
    pair = TwoPanel(left, right, colors=(BLUE, BLUE), top=2.47, bottom=-2.77,
                    gap=0.40, width=12.64, size=32)
    for frame in [pair.left_frame, pair.right_frame]:
        frame.set_fill(BLUE_PANEL, opacity=1)
    plots = tuple(
        Plot(box=(x - 2.63, x + 2.63, -1.95, 1.12), xr=(0, 62), yr=(0, ceiling),
             xlabel="time", ylabel="total responses", label_size=28, color=TEXT)
        for x in PAIR_X
    )
    return pair, plots


# Deterministic schematic examples of the response patterns in the lesson.
# The curves use a shared time domain. Each event contributes one vertical
# step. Count-based rewards index responses; timed rewards search for the
# first response at or after availability, then reset the waiting period.
DEMO = (1.2, 3.0, 4.7, 6.6, 8.5, 11.4, 14.0, 15.2, 16.4, 17.6, 18.8,
        20.0, 21.2, 22.4, 23.6, 24.8, 26.0, 27.2, 28.4, 29.6, 30.8, 32.0,
        33.2, 34.4, 35.6, 36.8, 48, 50, 52, 54, 56, 58, 60)
FIXED_RATIO = tuple(accumulate([0.76] * 10 + ([4.05] + [0.76] * 9) * 6))
VARIABLE_RATIO = tuple(accumulate([0.86, 0.99, 0.79, 1.02, 0.84] * 15))
FIXED_RATIO_PRIZES = FIXED_RATIO[9::10]
VARIABLE_RATIO_PRIZES = tuple(VARIABLE_RATIO[i - 1] for i in accumulate([6, 14, 7, 12, 4, 17, 8]))
FIXED_INTERVAL = tuple(t for start in (0.0, 20.5, 41.0) for t in
                       (start + d for d in (5.8, 10.0, 13.2, 15.4, 17.1, 18.3, 19.1, 19.8, 20.5)))
VARIABLE_INTERVAL = tuple(accumulate([1.52, 1.66, 1.36, 1.62] * 11))
EXTINCTION = tuple(accumulate([0.63] * 12 + [0.87, 1.14, 1.5, 2.1, 2.9, 4.2, 6.2, 8.9, 12.6]))


def timed_rewards(responses, intervals):
    availability, rewards = [], []
    last_reward = 0
    for wait in intervals:
        ready = last_reward + wait
        index = bisect_right(responses, ready)
        if index == len(responses):
            break
        last_reward = responses[index]
        availability.append(ready)
        rewards.append(last_reward)
    return availability, rewards


FI_MARKS, FI_PRIZES = timed_rewards(FIXED_INTERVAL, [20, 20, 20])
VI_MARKS, VI_PRIZES = timed_rewards(VARIABLE_INTERVAL, [11, 22, 7, 15])


def response_trace(plot, clock_value, responses, rewards=(), available=(), fill=True):
    """Draw a cumulative step function from the actual schematic event times."""
    def visible():
        t = clock_value.get_value()
        n = bisect_right(responses, t)
        coords = [plot.pt(0, 0)]
        for i, x in enumerate(responses[:n]):
            coords.extend((plot.pt(x, i), plot.pt(x, i + 1)))
        coords.append(plot.pt(t, n))
        ink = VMobject(stroke_color=TEAL, stroke_width=5.6).set_points_as_corners(coords)
        area = Polygon(*coords, plot.pt(t, 0), stroke_width=0, fill_color=TEAL,
                       fill_opacity=0.51 if fill else 0)
        timing = VGroup(*[
            Line(plot.pt(x, 0) + DOWN * 0.12, plot.pt(x, 0) + UP * 0.15, color=BLUE, stroke_width=4)
            for x in available if x <= t
        ])
        reward_ticks = VGroup(*[
            Line(plot.pt(x, bisect_right(responses, x)) + DOWN * 0.070,
                 plot.pt(x, bisect_right(responses, x)) + UP * 0.16, color=GOLD, stroke_width=5.5)
            for x in rewards if x <= t
        ])
        pen = Dot(plot.pt(t, n), radius=0.074, color=TEAL)
        return VGroup(area, timing, ink, reward_ticks, pen)
    return always_redraw(visible)


def start_trace(scene, plot, responses, rewards=(), available=(), fill=True):
    tracker = ValueTracker(0)
    trace = response_trace(plot, tracker, responses, rewards, available, fill)
    scene.add(trace)
    return tracker, trace


def complete_trace(plot, responses, rewards=(), available=(), fill=True):
    return response_trace(plot, ValueTracker(62), responses, rewards, available, fill)


RATIO_LABELS = ("Fixed ratio", "Variable ratio")
OVEN_LABELS = ("Oven  ·  20-min timer", "Inbox  ·  email reply")
QUESTION_PANEL = "#384b5e"
INTERVAL_LABELS = ("Fixed interval", "Variable interval")


class S06RatioCurves(SpokenScene):
    def construct(self):
        backing, axes = large_graph(ceiling=37)
        self.add(backing, axes, scope_tag())
        self.at("on a cumulative graph")
        time, demo = start_trace(self, axes, DEMO)
        self.play(time.animate.set_value(5.1), backing.animate.set_fill("#354d60"),
                  run_time=1.30, rate_func=linear)
        self.at("the line steps up")
        self.play(time.animate.set_value(14.6), run_time=2.23, rate_func=linear)
        self.at("steeper slopes mean")
        faster = label("faster", -2.76, -0.04, 32, TEAL)
        self.play(time.animate.set_value(36.8), FadeIn(faster), run_time=1.72, rate_func=linear)
        pause = label("pause", 2.30, 1.26, 32, TEAL)
        self.play(time.animate.set_value(47.6), FadeIn(pause), run_time=0.97, rate_func=linear)

        self.at("a fixed ratio rule")
        pair, (left, right) = comparison(*RATIO_LABELS)
        self.play(FadeOut(VGroup(backing, axes.axes, axes.xlabel, axes.ylabel, faster, pause, demo)), run_time=0.37)
        self.play(FadeIn(pair.left_frame), FadeIn(pair.right_frame), FadeIn(left), FadeIn(right), run_time=0.62)
        self.play(FadeIn(pair.left_head), run_time=0.43)
        example_a = label("Gift card every 10 books", PAIR_X[0], 2.99, 31, GOLD)
        self.at("gift card every")
        a, _ = start_trace(self, left, FIXED_RATIO, FIXED_RATIO_PRIZES)
        self.play(FadeIn(example_a), a.animate.set_value(16), run_time=2.08, rate_func=linear)
        self.at("brings bursts and pauses")
        self.play(a.animate.set_value(62), run_time=2.66, rate_func=linear)

        self.at("a variable ratio rule")
        self.play(FadeIn(pair.right_head), run_time=0.57)
        self.at("a slot machine")
        example_b = label("Slot machine", PAIR_X[1], 2.99, 31, GOLD)
        b, _ = start_trace(self, right, VARIABLE_RATIO, VARIABLE_RATIO_PRIZES)
        self.play(FadeIn(example_b), b.animate.set_value(20), run_time=1.27, rate_func=linear)
        self.at("tends to keep responding")
        self.play(b.animate.set_value(62), run_time=2.58, rate_func=linear)
        self.finish()


def interval_clocks(minutes=(0.70, 0.70)):
    return VGroup(*[clock(x - 1.59, -2.43, 0.23, minute=m)
                    for x, m in zip(PAIR_X, minutes)])


def interval_prediction():
    pair, plots = comparison(*OVEN_LABELS, ceiling=48)
    pair.left_frame.set_fill(QUESTION_PANEL)
    pair.right_frame.set_fill(QUESTION_PANEL)
    clocks = interval_clocks()
    prompt = badge("Which speeds up?  Which stays steady?", 0, 3.10, GOLD, 34)
    markers = VGroup(*[
        Circle(0.14, color=GOLD, stroke_width=4).move_to(point(x, -3.32)) for x in PAIR_X
    ])
    return pair, plots, clocks, prompt, markers


class S07PredictInterval(SpokenScene):
    def construct(self):
        pair, (left, right) = comparison(*RATIO_LABELS)
        fixed = complete_trace(left, FIXED_RATIO, FIXED_RATIO_PRIZES)
        variable = complete_trace(right, VARIABLE_RATIO, VARIABLE_RATIO_PRIZES)
        examples = VGroup(label("Gift card every 10 books", PAIR_X[0], 2.99, 31, GOLD),
                          label("Slot machine", PAIR_X[1], 2.99, 31, GOLD))
        self.add(pair, left, right, fixed, variable, examples, scope_tag())
        nxt, _, clocks, prompt, markers = interval_prediction()
        self.at("interval schedules reward")
        self.play(FadeOut(VGroup(fixed, variable, examples, pair.left_head, pair.right_head)), run_time=0.55)
        self.play(FadeIn(clocks), pair.left_frame.animate.set_fill("#3a5164"),
                  pair.right_frame.animate.set_fill("#3a5164"), run_time=0.74)
        time_ticks = VGroup(*[
            Line(p.pt(26, 0) + DOWN * 0.12, p.pt(26, 0) + UP * 1.69, color=BLUE, stroke_width=9)
            for p in (left, right)
        ])
        self.at("the first response after")
        self.play(Create(time_ticks), *[Rotate(c.hand, -1.0, about_point=c.pivot) for c in clocks],
                  run_time=0.79)
        response_ticks = VGroup(*[
            Line(p.pt(34, 0) + UP * 0.04, p.pt(34, 0) + UP * 1.43, color=TEAL, stroke_width=10)
            for p in (left, right)
        ])
        payoff = VGroup(*[star(0.35).move_to(p.pt(34, 0) + UP * 1.78) for p in (left, right)])
        self.play(LaggedStart(Create(response_ticks), FadeIn(payoff), lag_ratio=0.41), run_time=1.54)
        self.at("compare checking an oven")
        self.play(FadeIn(nxt.left_head), Rotate(clocks[0].hand, -1.02, about_point=clocks[0].pivot),
                  pair.right_frame.animate.set_fill(BLUE_PANEL), run_time=1.24)
        self.at("minute timer")
        self.play(Indicate(time_ticks[0], color=BLUE, scale_factor=1.15), run_time=0.79)
        self.at("refreshing an inbox")
        self.play(FadeIn(nxt.right_head), Rotate(clocks[1].hand, -2.02, about_point=clocks[1].pivot),
                  pair.left_frame.animate.set_fill(BLUE_PANEL), pair.right_frame.animate.set_fill("#3a5164"),
                  run_time=1.77)
        self.at("unpredictable email reply")
        self.play(FadeOut(VGroup(response_ticks, payoff, time_ticks)),
                  pair.right_frame.animate.set_fill(BLUE_PANEL), run_time=0.85)
        self.play(Rotate(clocks[0].hand, 2.02, about_point=clocks[0].pivot),
                  Rotate(clocks[1].hand, 3.02, about_point=clocks[1].pivot), run_time=0.80)
        self.at("which routine speeds up")
        self.play(FadeIn(prompt), pair.left_frame.animate.set_fill("#304255"),
                  pair.right_frame.animate.set_fill("#304255"), run_time=0.93)
        self.at("which stays steady")
        self.play(Create(markers), run_time=0.47)
        self.at("steady", lead=0)
        self.play(pair.left_frame.animate.set_fill(QUESTION_PANEL),
                  pair.right_frame.animate.set_fill(QUESTION_PANEL), run_time=1.40, rate_func=linear)
        self.finish()


class S08PredictPause(Scene):
    def construct(self):
        self.camera.background_color = ManimColor(BG)
        self.camera.init_background()
        pair, plots, clocks, prompt, markers = interval_prediction()
        self.add(pair, *plots, clocks, prompt, markers, scope_tag())
        self.wait(PAUSE_S)


class S09RevealInterval(SpokenScene):
    def construct(self):
        pair, (left, right), clocks, prompt, markers = interval_prediction()
        self.add(pair, left, right, clocks, prompt, markers, scope_tag())
        heads, _ = comparison(*INTERVAL_LABELS)
        self.at("the oven timer")
        self.play(FadeOut(VGroup(prompt, markers)),
                  pair.left_frame.animate.set_stroke(BLUE, width=5).set_fill("#3a5164"),
                  pair.right_frame.animate.set_fill(BLUE_PANEL), run_time=0.71)
        self.at("fixed interval schedule")
        self.play(swap(pair.left_head, heads.left_head, run_time=0.8),
                  Rotate(clocks[0].hand, -1.2, about_point=clocks[0].pivot),
                  pair.left_frame.animate.set_fill("#304759"), run_time=1.28)
        self.at("checks typically speed up")
        a, _ = start_trace(self, left, FIXED_INTERVAL, FI_PRIZES, FI_MARKS)
        self.play(a.animate.set_value(21.5), pair.left_frame.animate.set_fill("#395566"),
                  Rotate(clocks[0].hand, -TAU, about_point=clocks[0].pivot), run_time=2.26, rate_func=linear)
        self.at("bending the line upward")
        self.play(a.animate.set_value(62), run_time=3.02, rate_func=linear)
        self.at("the inbox illustrates")
        self.play(pair.left_frame.animate.set_stroke(BLUE, width=2.5).set_fill(BLUE_PANEL),
                  pair.right_frame.animate.set_stroke(BLUE, width=5).set_fill("#3a5164"), run_time=0.81)
        self.at("variable interval schedule")
        self.play(swap(pair.right_head, heads.right_head, run_time=0.86),
                  Rotate(clocks[1].hand, -2.0, about_point=clocks[1].pivot),
                  pair.right_frame.animate.set_fill("#304759"), run_time=1.42)
        self.at("unpredictable replies tend")
        b, _ = start_trace(self, right, VARIABLE_INTERVAL, VI_PRIZES, VI_MARKS)
        self.play(b.animate.set_value(62), run_time=4.00, rate_func=linear)
        self.finish()


def vending_machine(x=3.31, y=0.83):
    shell = panel(1.67, 2.29, x, y, GREY, "#344150", 0.16, 4)
    glass = panel(1.22, 1.08, x, y + 0.38, GREY, WELL, 0.08, 2)
    tray = panel(0.89, 0.32, x, y - 0.68, GREY, WELL, 0.08, 2)
    shelves = VGroup(*[
        Line(point(x - 0.49, y + d), point(x + 0.49, y + d), color=GREY, stroke_width=3)
        for d in (0.19, 0.53)
    ])
    return VGroup(shell, glass, tray, shelves)


def raccoon_paws(x, y, token_position, rub=0):
    """Keep the shoulders in the torso as the two paws slide along the token."""
    arms = VGroup()
    for shoulder_y, side in [(-0.30, 1), (-0.55, -1)]:
        shoulder = point(x + 0.05, y + shoulder_y)
        wrist = token_position + point(side * rub, side * 0.18)
        elbow = (shoulder + wrist) / 2 + point(0.09, -0.10)
        arms.add(path([shoulder[:2], elbow[:2], wrist[:2]], TEAL, 11))
    return arms


def raccoon(x, y, token_position):
    """A large stylized raccoon. The forepaws move locally while rubbing."""
    tail = Ellipse(width=2.04, height=0.77, color=TEAL, stroke_width=4,
                   fill_color="#376975", fill_opacity=1).rotate(-0.52).move_to(point(x - 0.93, y - 0.80))
    tail_stripe = VGroup(*[
        Line(point(x + dx, y + dy), point(x + dx + 0.22, y + dy + 0.40), color=WELL, stroke_width=10)
        for dx, dy in [(-1.60, -0.71), (-1.28, -0.88), (-0.96, -1.06)]
    ])
    body = Ellipse(width=1.25, height=1.86, color=TEAL, stroke_width=4,
                   fill_color="#376975", fill_opacity=1).rotate(-0.13).move_to(point(x, y - 0.56))
    ears = VGroup(*[
        Circle(0.25, color=TEAL, stroke_width=3, fill_color="#52908e", fill_opacity=1)
        .move_to(point(x + dx, y + 1.00)) for dx in (-0.50, 0.50)
    ])
    head = Ellipse(width=1.52, height=1.16, color=TEAL, stroke_width=4,
                   fill_color="#6b929a", fill_opacity=1).move_to(point(x + 0.10, y + 0.53))
    mask = VGroup(*[
        Ellipse(width=0.53, height=0.32, color=WELL, stroke_width=0, fill_color=WELL, fill_opacity=1)
        .rotate(ang).move_to(point(x + dx, y + 0.58)) for dx, ang in [(-0.21, -0.28), (0.40, 0.28)]
    ])
    eyes = VGroup(*[Dot(point(x + dx, y + 0.59), radius=0.05, color=TEXT) for dx in (-0.18, 0.39)])
    nose = Dot(point(x + 0.20, y + 0.34), radius=0.095, color=WELL)
    arms = raccoon_paws(x, y, token_position)
    g = VGroup(tail, tail_stripe, body, ears, head, mask, eyes, nose, arms)
    g.arms = arms
    return g


def drop_station():
    fill = Polygon(point(1.66, -0.30), point(3.69, -0.30), point(3.38, -1.55),
                   point(1.97, -1.55), stroke_width=0, fill_color=WELL, fill_opacity=1)
    sides = path([(1.66, -0.30), (1.97, -1.55), (3.38, -1.55), (3.69, -0.30)], GREY, 5)
    rim = Ellipse(width=2.05, height=0.55, color=GREY, stroke_width=4,
                  fill_color="#405266", fill_opacity=1).move_to(point(2.68, -0.30))
    return VGroup(fill, sides, rim)


def limit_arc(x, y, radius, start=0.14, angle=2.22):
    arc = Arc(radius=radius, start_angle=start, angle=angle, arc_center=point(x, y),
              stroke_color=PURPLE, stroke_width=6)
    arc.add_tip(tip_length=0.20)
    return arc


class S10ExtinctionAndBiology(SpokenScene):
    def construct(self):
        pair, (left, right) = comparison(*INTERVAL_LABELS, ceiling=48)
        pair.right_frame.set_stroke(BLUE, width=5).set_fill("#304759")
        clocks = interval_clocks((-0.50, -1.30))
        old = VGroup(pair, left, right, clocks,
                     complete_trace(left, FIXED_INTERVAL, FI_PRIZES, FI_MARKS),
                     complete_trace(right, VARIABLE_INTERVAL, VI_PRIZES, VI_MARKS))
        scope = scope_tag()
        self.add(old, scope)
        self.at("when rewards stop")
        backing, axes = large_graph()
        self.play(FadeOut(old), run_time=0.42)
        self.play(FadeIn(backing), FadeIn(axes), run_time=0.47)
        extinguish = label("Extinction", 0, 3.30, 39)
        self.at("extinction gradually weakens")
        time, extinction = start_trace(self, axes, EXTINCTION)
        self.play(FadeIn(extinguish), time.animate.set_value(18), run_time=1.96, rate_func=linear)
        self.at("broken vending machine")
        machine = vending_machine()
        none = label("No rewards", 3.31, 2.32, 32, GOLD)
        self.play(FadeIn(machine), time.animate.set_value(30), run_time=1.09, rate_func=linear)
        self.play(FadeIn(none), time.animate.set_value(37), run_time=0.82, rate_func=linear)
        self.at("how long responding lasts")
        self.play(time.animate.set_value(62), run_time=3.50, rate_func=linear)
        self.at("still rewards cannot train")
        self.play(FadeOut(VGroup(backing, axes, extinction, extinguish, machine, none)), run_time=0.47)

        stage = panel(12.77, 5.26, 0, 0.05, TEAL, TEAL_PANEL)
        token = Dot(point(-2.12, -0.42), radius=0.20, color=GOLD)
        x, y = -3.18, -0.24
        learner = raccoon(x, y, token.get_center())
        container = drop_station()
        self.play(FadeIn(stage), FadeIn(learner), run_time=0.77)
        self.play(FadeIn(container), FadeIn(token), run_time=0.81)
        reach = point(-1.75, -0.42)
        self.play(token.animate.move_to(reach), Transform(learner.arms, raccoon_paws(x, y, reach)),
                  run_time=1.19)
        self.at("biological constraints are inherited")
        bio = title_line("Biological constraint", 42, PURPLE)
        limit = limit_arc(-1.00, -0.42, 1.23, 0.06, 2.75)
        self.play(Create(limit), FadeIn(bio), run_time=1.53)
        self.at("a raccoon's rubbing tendency")
        rubbing = label("Rubbing", -1.32, -1.86, 33, PURPLE)
        first_rub = point(-1.89, -0.25)
        self.play(
            FadeIn(rubbing), token.animate.move_to(first_rub),
            Transform(learner.arms, raccoon_paws(x, y, first_rub, rub=0.12)), run_time=1.15,
        )
        second_rub = point(-1.75, -0.48)
        self.play(
            token.animate.move_to(second_rub),
            Transform(learner.arms, raccoon_paws(x, y, second_rub, rub=-0.12)), run_time=1.13,
        )
        self.at("dropping objects")
        withdrawn = point(-2.05, -0.30)
        self.play(token.animate.move_to(withdrawn),
                  Transform(learner.arms, raccoon_paws(x, y, withdrawn)), run_time=0.90)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        stage, slot, links, frequency = track()
        clasp, waves = belt(), chime()
        sound = chime_label()
        self.add(stage, slot, links, frequency, frequency.title, clasp, waves, sound, scope_tag())
        self.at("track what follows")
        action = label("Voluntary action", STAGE_X, -1.99, color=TEAL)
        self.play(FadeIn(action), Indicate(links[0], color=BLUE, scale_factor=1.04), run_time=1.50)
        self.at("added or removed")
        operations = VGroup(badge("+", -0.32, 1.38), badge("−", 1.12, 1.38))
        self.play(LaggedStart(*[FadeIn(m) for m in operations], lag_ratio=0.43), run_time=1.0)
        self.at("whether a habit grows")
        self.play(frequency.tracker.animate.set_value(0.58), FadeIn(frequency.more), run_time=1.03)
        self.at("or fades")
        self.play(frequency.tracker.animate.set_value(-0.56), FadeIn(frequency.less), run_time=1.13)
        self.at("from a seat belt chime")
        self.play(clasp.clasp.animate.shift(DOWN * 0.64), frequency.tracker.animate.set_value(0), run_time=0.64)
        self.play(FadeOut(sound), FadeOut(waves, shift=RIGHT * 0.52), run_time=0.56)
        self.at("timed rewards")
        schedule = clock(SLOT_X, -0.17, 0.63)
        self.play(FadeIn(schedule), run_time=0.47)
        self.play(Rotate(schedule.hand, -1.70, about_point=schedule.pivot), run_time=1.01)
        self.at("timing steer behavior")
        self.play(frequency.tracker.animate.set_value(0.91), Indicate(operations[1], color=TEXT, scale_factor=1.10),
                  run_time=1.44)
        self.at("as far as biology allows")
        limit = limit_arc(SLOT_X, -0.39, 1.05, 3.55, 2.31)
        self.play(Create(limit), run_time=1.06)
        self.finish()


class S12End(EndCard):
    LINE = "Consequences and their timing shape voluntary behavior within biological limits."
